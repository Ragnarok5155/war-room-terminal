#!/usr/bin/env python3
"""WAR ROOM TERMINAL — verificador del corte.

Bloquea la publicación si:
  1. la plantilla visual cambió sin sellar (candado sha256),
  2. el build no corresponde al último corte o le faltan bloques,
  3. la página publicada contiene referencias internas o reglas propias,
  4. la Lectura o la Lista X no respetan plantilla, límites o reglas,
  5. la memoria pasa sus límites,
  6. un informe de 2026 está en borrador, incompleto, largo o con reglas propias.

Uso:
  python build/verificar.py            verifica el último corte
  python build/verificar.py --sellar   recalcula el candado tras un cambio de diseño aprobado
"""
import glob, hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import REGLA, REF_INTERNA, split_frontmatter  # noqa: E402
from anio import CARPETA, INFORMES  # noqa: E402

PLANTILLA = os.path.join(ROOT, "site/terminal.html")
CANDADO = os.path.join(ROOT, "operacion/candado.sha256")
LECTURA_SECCIONES = ["Resumen", "Cuadrante macro", "Acciones y amplitud", "Cripto",
                     "Qué cambió hoy", "Escenarios", "Postura"]
PROHIBIDO_PAGINA = [r"github\.com/Ragnarok", r"\b(?!hoy\.md\b)[\w-]+\.md\b", r"árbitro", r"umbral", r"gatillo",
                    r"chatgpt\.com", r"drive\.google", r"isFailed", r"_primitives",
                    r"\[(?:arb|met|pan|cg|acta|inf|ins)[ ,\]]", r"lectura privada",
                    r"\bRAW\b", r"\bEMA\b", r"z-score requiere", r"desvío típico", r"\|z\| ?≥", r"cotejo coincide", r"línea base", r"~\s?\d+\s?W\b"]
# En los informes se cuenta el plan (postura, activo, plazo, resultado), nunca su receta.
RECETA = re.compile(r"\bstop\b|invalidaci|puntaje|ponderaci|\bz-score|tamaño de (?:la )?posici|% (?:de la cartera|del libro)|"
                    r"\b(?:entrada|salida|objetivo|compra|venta)s? (?:en|a|de|desde|hasta) (?:US\$ ?)?\d", re.I)
LIM = {"lectura": 750, "x": 700, "mem_chars": 6000, "hilos": 6, "tesis": 5, "bitacora": 10, "anual": 1800, "semestral": 1500}

fallas, avisos = [], []


def ok(msg):
    print(f"  OK     {msg}")


def falla(msg):
    fallas.append(msg)
    print(f"  FALLA  {msg}")


def aviso(msg):
    avisos.append(msg)
    print(f"  AVISO  {msg}")


def sha(path):
    data = open(path, "rb").read()
    # Git normaliza CRLF a LF: el sello debe coincidir en Windows y Linux.
    if path == PLANTILLA:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def palabras(t):
    return len(re.findall(r"\w+", re.sub(r"<!--.*?-->", "", t, flags=re.S)))


def secciones_md(t):
    return [m.group(1).strip() for m in re.finditer(r"^## (.+)$", t, re.M)]


def bloque(t, titulo):
    m = re.search(r"^## " + re.escape(titulo) + r".*$", t, re.M)
    if not m:
        return ""
    resto = t[m.end():]
    n = re.search(r"^## ", resto, re.M)
    return resto[: n.start()] if n else resto


def sellar():
    open(CANDADO, "w").write(sha(PLANTILLA) + "  site/terminal.html\n")
    print("Candado actualizado:", open(CANDADO).read().strip())


def main():
    if "--sellar" in sys.argv:
        sellar()
        return

    carpetas = sorted(glob.glob(os.path.join(ROOT, "entrada/20??-??-??")))
    if not carpetas:
        sys.exit("No hay carpetas en entrada/")
    dia = carpetas[-1]
    fecha = os.path.basename(dia)
    print(f"Verificación del corte {fecha}\n")

    # 1 · identidad visual
    print("1 · Identidad visual")
    if not os.path.exists(CANDADO):
        falla("falta operacion/candado.sha256 (correr --sellar tras aprobar el diseño)")
    elif open(CANDADO).read().split()[0] != sha(PLANTILLA):
        falla("site/terminal.html cambió y no está sellado: un corte no puede tocar el diseño")
    else:
        ok("plantilla intacta (candado coincide)")

    # Un `return` solo al final de su línea devuelve undefined en JavaScript y deja
    # la ventana muerta. El verificador no ejecuta la página, así que al menos se
    # cubre esa forma del error, que ya dejó la ventana FIL en blanco una vez.
    if os.path.exists(PLANTILLA):
        huerfanos = len(re.findall(r"^[ \t]*return[ \t]*$", open(PLANTILLA, encoding="utf-8").read(), re.M))
        (falla(f"{huerfanos} `return` sin expresión en la plantilla: la ventana renderiza undefined")
         if huerfanos else ok("sin `return` huérfanos en la plantilla"))

    # 2 · build
    print("2 · Build")
    hoy = os.path.join(ROOT, "docs/hoy.json")
    idx = os.path.join(ROOT, "docs/index.html")
    if not (os.path.exists(hoy) and os.path.exists(idx)):
        falla("faltan docs/hoy.json o docs/index.html: correr build/build.py")
        d = {}
    else:
        d = json.load(open(hoy, encoding="utf-8"))
        corte = d.get("meta", {}).get("corte")
        (ok if corte == fecha else falla)(f"corte del build {corte} vs carpeta {fecha}")
        faltan = [k for k in ("meta", "fuentes", "hist", "mes", "macro_releases", "earnings_intelligence") if k not in d]
        (falla(f"bloques ausentes en hoy.json: {faltan}") if faltan else ok("bloques del contrato presentes"))
        macro = (d.get("macro_releases") or {}).get("eventos") or []
        historial = (d.get("macro_releases") or {}).get("historial_observado") or []
        if any(x.get("fuente") != "Nasdaq (tercero)" or not x.get("observado_utc") or
               x.get("estado_observacion") not in ("Primera observación", "Cambio observado")
               for x in historial):
            falla("historial de publicaciones: procedencia o estado incompleto")
        bls = (d.get("macro_releases") or {}).get("bls_observaciones") or []
        if bls and (not (d["macro_releases"].get("ultima_consulta_bls_utc")) or
                    any(x.get("fuente") != "BLS API v1" or
                        x.get("fuente_url") != "https://api.bls.gov/publicAPI/v1/timeseries/data/" + str(x.get("serie")) or
                        x.get("estado") not in ("Primera observación", "Cambio oficial observado") or
                        not x.get("observado_utc") for x in bls)):
            falla("historial BLS: procedencia o consulta incompleta")
        earnings = (d.get("earnings_intelligence") or {}).get("publicados") or []
        if any(x.get("z_sorpresa") is not None or x.get("verificacion") not in
               ("PENDIENTE_FUENTE_PRIMARIA", "PENDIENTE_VARIANTE", "COTEJADO_BLS")
               for x in macro):
            falla("publicaciones macro: z-score o estado de verificación inválido")
        if any((x.get("publicado_oficial") is None or not x.get("periodo_observacion") or
                not str(x.get("fuente_primaria_url") or "").startswith("https://api.bls.gov/"))
               for x in macro if x.get("verificacion") == "COTEJADO_BLS"):
            falla("publicaciones macro: cotejo BLS incompleto")
        if any(x.get("publicado_oficial") is not None or x.get("fuente_primaria_url") is not None
               for x in macro if x.get("verificacion") != "COTEJADO_BLS"):
            falla("publicaciones macro: dato BLS atribuido sin cotejo")
        if any(x.get("sorpresa_prepublicacion") is not None and
               (x.get("verificacion") != "COTEJADO_BLS" or not x.get("consenso_prepublicacion") or
                not x.get("capturado_prepublicacion_utc")) for x in macro):
            falla("publicaciones macro: sorpresa previa sin respaldo temporal y oficial")
        if any(x.get("veredicto") is not None and
               (x.get("tipo_veredicto") != "HEURISTICO_CONDICIONAL_V1" or
                x.get("verificacion") != "COTEJADO_BLS" or
                x.get("sorpresa_prepublicacion") is None or not x.get("justificacion"))
               for x in macro):
            falla("publicaciones macro: veredicto sin cotejo y consenso previo")
        if any(x.get("requiere_desambiguacion") and x.get("sorpresa") is not None for x in macro):
            falla("publicaciones macro: sorpresa calculada para variante ambigua")
        if any((x.get("ingresos_publicados") is not None or x.get("eps_gaap_sec") is not None or
                 x.get("fuente_primaria_url") is not None) and
               (x.get("verificacion") != "SEC_XBRL_PERIODO_FILING_MATCH" or
                not x.get("sec_accession") or not x.get("periodo_fin_sec") or
                not str(x.get("fuente_primaria_url") or "").startswith("https://www.sec.gov/Archives/"))
               for x in earnings):
            falla("resultados empresariales: dato oficial sin filing SEC coincidente")
        if any(x.get("verificacion") not in ("PENDIENTE_SEC", "SEC_XBRL_PERIODO_FILING_MATCH") or
               x.get("ingresos_consenso") is not None or x.get("ingresos_sorpresa_pct") is not None
               for x in earnings):
            falla("resultados empresariales: procedencia o sorpresa de ingresos inválida")
        pr = d.get("prediccion")
        if pr:
            vals = [x for f in pr.get("senda_fed", []) for lado in ("k", "p") for x in (f.get(lado) or {}).values() if x is not None]
            vals += [b[c] for b in pr.get("brechas", []) for c in ("k", "p") if b.get(c) is not None]
            vals += [r["prob"] for r in pr.get("recesion", []) if r.get("prob") is not None]
            fuera = [x for x in vals if not 0 <= x <= 100]
            (falla(f"predicción: probabilidades fuera de 0-100: {fuera[:5]}") if fuera
             else ok(f"predicción {pr.get('fecha')}" + (" (reconstruida)" if pr.get("reconstruido") else "") + f": {len(pr.get('senda_fed', []))} reuniones, serie de {len(pr.get('serie', []))} días"))
        malas = [f["id"] for f in d.get("fuentes", []) if f["estado"] in ("ERROR",)]
        if malas:
            falla(f"fuentes con error de lectura: {malas}")
        sin = [f["id"] for f in d.get("fuentes", []) if f["estado"] != "OK"]
        if sin:
            aviso(f"fuentes no al día (se publican marcadas): {sin}")
        else:
            ok("todas las fuentes al día")
        if "/*__DATA__*/null" in open(idx, encoding="utf-8").read():
            falla("index.html sin datos incrustados")

    # 3 · contenido publicado
    print("3 · Contenido publicado")
    if os.path.exists(idx):
        pag = open(idx, encoding="utf-8").read()
        datos = pag[pag.find("const D="):]
        hall = [p for p in PROHIBIDO_PAGINA if re.search(p, datos, re.I)]
        (falla(f"referencias prohibidas en la página: {hall}") if hall else ok("sin referencias internas ni reglas"))
    md = os.path.join(ROOT, "docs/hoy.md")
    if not os.path.exists(md):
        falla("falta docs/hoy.md (versión para IA)")
    else:
        txt = open(md, encoding="utf-8").read()
        # La versión para IA tiene que ser la del día: si quedó vieja, el lector
        # externo resume un corte que ya no corre.
        mfe = re.search(r"corte (\d{2})/(\d{2})/(\d{4})", txt)
        if not mfe:
            falla("docs/hoy.md sin fecha de corte en el título")
        elif f"{mfe.group(3)}-{mfe.group(2)}-{mfe.group(1)}" != fecha:
            falla(f"versión IA desactualizada: dice {mfe.group(1)}/{mfe.group(2)}, el corte es {fecha}")
        else:
            ok(f"versión IA del día ({mfe.group(1)}/{mfe.group(2)})")
        hall = [p for p in PROHIBIDO_PAGINA if re.search(p, txt, re.I)]
        (falla(f"referencias prohibidas en la versión IA: {hall}") if hall else ok(f"versión IA sin referencias internas ({len(txt.split())} palabras)"))

    # 4 · textos del editor
    print("4 · Textos del día")
    lp = glob.glob(os.path.join(dia, "lectura_*.md"))
    if not lp:
        aviso("no hay lectura del día: se publicará la versión breve")
    else:
        fm, t = split_frontmatter(open(lp[0], encoding="utf-8").read())
        secs = secciones_md(t)
        orden = [s for s in secs if s in LECTURA_SECCIONES]
        (ok("lectura con las 7 secciones en orden") if orden == LECTURA_SECCIONES
         else falla(f"lectura: secciones {secs}, se esperan {LECTURA_SECCIONES}"))
        n = palabras(t)
        (ok(f"lectura {n} palabras") if n <= LIM["lectura"] else falla(f"lectura {n} palabras (máx. {LIM['lectura']})"))
        malas = [ln.strip()[:90] for ln in t.splitlines() if REGLA.search(ln) or REF_INTERNA.search(ln)]
        (falla(f"lectura con reglas o referencias internas: {malas[:3]}") if malas else ok("lectura sin reglas ni referencias internas"))
        pesos = [int(x) for x in re.findall(r"\|\s*(\d{1,3})%\s*\|", bloque(t, "Escenarios"))]
        if pesos:
            (ok("escenarios suman 100%") if sum(pesos) == 100 else falla(f"escenarios suman {sum(pesos)}%"))
        if "No es asesoramiento financiero" not in t:
            falla("lectura sin el cierre 'No es asesoramiento financiero'")
        if fm and fm.get("semaforo") not in (None, "rojo", "naranja", "amarillo", "verde"):
            falla(f"semáforo inválido en la lectura: {fm.get('semaforo')}")

    xp = glob.glob(os.path.join(dia, "x-curado_*.md"))
    if not xp:
        aviso("no hay lista X curada del día")
    else:
        t = open(xp[0], encoding="utf-8").read()
        secs = secciones_md(t)
        req = ["Lo que movió el día", "Contradicciones abiertas"]
        (ok("lista X con secciones obligatorias") if all(r in secs for r in req)
         else falla(f"lista X sin secciones obligatorias {req}"))
        n = palabras(t)
        (ok(f"lista X {n} palabras") if n <= LIM["x"] else falla(f"lista X {n} palabras (máx. {LIM['x']})"))
        malas = [ln.strip()[:90] for ln in t.splitlines() if REF_INTERNA.search(ln)]
        (falla(f"lista X con referencias internas: {malas[:3]}") if malas else ok("lista X sin referencias internas"))

    # 5 · memoria
    print("5 · Memoria")
    mp = os.path.join(ROOT, "memoria/memoria.md")
    if not os.path.exists(mp):
        falla("falta memoria/memoria.md")
    else:
        t = open(mp, encoding="utf-8").read()
        c = len(t)
        (ok(f"memoria {c} caracteres") if c <= LIM["mem_chars"] else falla(f"memoria {c} caracteres (máx. {LIM['mem_chars']})"))
        hilos = len(re.findall(r"^\d+\.\s", bloque(t, "Hilos"), re.M))
        tesis = len(re.findall(r"^- ", bloque(t, "Tesis"), re.M))
        bit = len(re.findall(r"^- ", bloque(t, "Bitácora"), re.M))
        for nom, v, lim in (("hilos", hilos, LIM["hilos"]), ("tesis", tesis, LIM["tesis"]), ("sesiones en bitácora", bit, LIM["bitacora"])):
            (ok(f"{v} {nom}") if v <= lim else falla(f"{v} {nom} (máx. {lim})"))
        ult = re.search(r"Último corte:\s*(\d{2})/(\d{2})/(\d{4})", t)
        if ult and f"{ult.group(3)}-{ult.group(2)}-{ult.group(1)}" != fecha:
            msg = f"la memoria dice último corte {ult.group(1)}/{ult.group(2)}, la carpeta es {fecha}"
            # si el editor ya escribió la lectura del día, la memoria tiene que estar al día
            falla(msg + ": actualizar memoria/memoria.md") if lp else aviso(msg)
        estados = re.findall(r"^\d+\.\s\*\*[^*]+\*\*\s·\s(\w+)", bloque(t, "Hilos"), re.M)
        raros = [e for e in estados if e not in ("abierto", "girado", "cerrado")]
        if raros:
            falla(f"estados de hilo inválidos: {raros} (solo abierto, girado, cerrado)")

    # 6 · informes de 2026 (edición pública)
    dir_ = os.path.join(ROOT, "entrada", CARPETA)
    if os.path.isdir(dir_):
        print("6 · Informes 2026")
        for k, (_, secs) in INFORMES.items():
            p = os.path.join(dir_, f"publico-{k}.md")
            if not os.path.exists(p):
                aviso(f"falta la edición pública del informe {k}")
                continue
            fm, t = split_frontmatter(open(p, encoding="utf-8").read())
            est, n = fm.get("estado"), palabras(t)
            (ok(f"{k}: {est}") if est in ("provisorio", "final") else falla(f"{k}: estado {est!r}, no se publica (provisorio o final)"))
            if est == "final" and re.search(r"\[[^\]\n]+\](?!\()", t):
                falla(f"{k}: figura como final y quedan cifras entre corchetes")
            (ok(f"{k}: secciones completas") if secciones_md(t) == [s for s, _ in secs]
             else falla(f"{k}: secciones {secciones_md(t)}"))
            (ok(f"{k}: {n} palabras") if n <= LIM[k] else falla(f"{k}: {n} palabras (máx. {LIM[k]})"))
            malas = [ln.strip()[:90] for ln in t.splitlines() if REGLA.search(ln) or REF_INTERNA.search(ln)]
            (falla(f"{k} con reglas o referencias internas: {malas[:3]}") if malas else ok(f"{k}: sin reglas ni referencias internas"))
            malas = [ln.strip()[:90] for ln in t.splitlines() if RECETA.search(ln)]
            (falla(f"{k} con niveles o tamaños de un plan: {malas[:3]}") if malas else ok(f"{k}: planes sin receta"))
            if "No es asesoramiento financiero" not in t:
                falla(f"{k} sin el cierre 'No es asesoramiento financiero'")
        # Solo se exige con la base a mano: en un corte local los recolectores no están.
        if d.get("fuentes") and any(f["id"] == "fred" and f["estado"] != "FALTA" for f in d["fuentes"]) and not d.get("anio"):
            falla("hay informes de 2026 y la pantalla no se construyó")

    print()
    if fallas:
        print(f"RESULTADO: FALLA · {len(fallas)} problema(s). No publicar.")
        sys.exit(1)
    print(f"RESULTADO: OK · {len(avisos)} aviso(s). Listo para publicar.")


if __name__ == "__main__":
    main()
