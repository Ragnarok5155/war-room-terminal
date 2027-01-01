#!/usr/bin/env python3
"""WAR ROOM TERMINAL — build.

Junta los insumos del dia (carpeta entrada/AAAA-MM-DD) y las salidas de los
recolectores (fred-arbitro, edgar-arbitro, cripto-radar, ken-french-arbitro)
en un solo contrato `hoy.json`, y lo incrusta en el terminal (docs/index.html).

Uso:
  python build/build.py --entrada entrada/2026-12-11 \
      --fred ../fred-arbitro --cripto ../cripto-radar --kf ../ken-french-arbitro

Nunca inventa valores: si un insumo falta, el modulo queda marcado FALTA.
"""
import csv, argparse, datetime as dt, glob, json, os, re, sys

import markdown
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from releases import macro_releases, earnings_intelligence, historial_observado
import calendario as cal_nasdaq
import anio, doce, vivo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "0.2.0"
MD = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])


# ---------------------------------------------------------------- utilidades
def leer(path):
    if path.lower().endswith(".docx"):
        from docx2md import convertir
        return convertir(path)
    with open(path, encoding="utf-8") as f:
        return f.read()


def jload(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def md_html(texto):
    MD.reset()
    html = MD.convert(texto)
    # enlaces externos siempre en pestaña nueva
    return html.replace("<a href=", '<a target="_blank" rel="noopener" href=')


def split_frontmatter(texto):
    """Devuelve (dict_frontmatter, cuerpo). Tolera comentarios dentro del bloque."""
    if not texto.startswith("---"):
        return {}, texto
    fin = texto.find("\n---", 3)
    if fin == -1:
        return {}, texto
    bloque = texto[3:fin]
    cuerpo = texto[fin + 4:]
    try:
        fm = yaml.safe_load(bloque) or {}
    except yaml.YAMLError:
        fm = {}  # respaldo línea por línea: un frontmatter roto no debe perder los escalares buenos
        for ln in bloque.splitlines():
            m = re.match(r"^([a-z][a-z0-9_]*):\s*(.*)$", ln)
            if not m or not m.group(2):
                continue
            try:
                fm[m.group(1)] = yaml.safe_load(m.group(2))
            except yaml.YAMLError:
                fm[m.group(1)] = m.group(2)
    return fm, cuerpo


def buscar(carpeta, patron):
    """Primero el .md; si no existe, el mismo nombre exportado como .md.docx."""
    for p in (patron, patron + ".docx", patron.replace(".md", ".docx")):
        hits = sorted(glob.glob(os.path.join(carpeta, p)))
        if hits:
            return hits[0]
    return None


LINK_PRIVADO = re.compile(r"\[([^\]]+)\]\((https?://(?:chatgpt\.com|chat\.openai\.com|drive\.google\.com|docs\.google\.com)[^)]*)\)")
TAG_INTERNO = re.compile(r"\s*`?\[(?:acta|inf|met|cg|pan|arb|ins|crit)[^\]]*\]`?|\s*\[(?:arb|met|pan|cg|acta|inf|ins)(?:[ ,][^\]]*)?\]")
NOTA_PRIVADA = re.compile(r"\*\*Nota de lectura privada:?\*\*.*", re.S)


def limpiar(texto):
    """Quita enlaces a espacios privados (ChatGPT, Drive) y etiquetas internas de trazabilidad."""
    return NOTA_PRIVADA.sub("", TAG_INTERNO.sub("", LINK_PRIVADO.sub(r"\1", texto)))


# Series oficiales cuyo nombre se publica distinto del que trae el recolector,
# para que no se confundan con indicadores propios de nombre parecido.
DESC_SERIE = {"NFCI": "NFCI · condiciones financieras (Chicago Fed)"}

# Frases que delatan umbrales, contadores o reglas propias: no se publican.
REGLA = re.compile(r"[<>≥≤]\s?\d|×\s?\d|\b\d/\d\b|umbral|criterio|regla|gatillo|contador|banda\b|\bpb de margen", re.I)
REF_INTERNA = re.compile(r"`[^`]*\.(?:md|json|csv|py|yml)`|\b[\w/-]+\.(?:md|json|csv)\b|github\.com\S*|\bárbitro\b|\bradar\b|\bcommit\b|\bworkflow\b", re.I)


def sin_reglas(texto):
    """Quita, frase por frase, las que mencionan umbrales o referencias internas."""
    out = []
    for parrafo in texto.split("\n\n"):
        if parrafo.lstrip().startswith("|"):
            continue  # tablas: casi siempre llevan reglas o fuentes
        frases = re.split(r"(?<=[.;])\s+(?=[A-ZÁÉÍÓÚ¿(*])", parrafo)
        keep = [f for f in frases if not REGLA.search(f) and not REF_INTERNA.search(f)]
        if keep:
            out.append(" ".join(keep))
    return "\n\n".join(out)


def secciones(texto, nivel="## "):
    """Divide en [(titulo, bloque)] por encabezados del nivel dado."""
    partes = re.split(r"^(?=" + re.escape(nivel) + r")", texto, flags=re.M)
    out = []
    for p in partes:
        if p.startswith(nivel):
            t = p.split("\n", 1)[0][len(nivel):].strip()
            out.append((t, p))
    return out


def fecha(s):
    if not s:
        return None
    try:
        return dt.date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def dias_habiles(desde, hasta):
    """Dias habiles entre dos fechas (desde < hasta → positivo)."""
    if not desde or not hasta:
        return None
    signo = 1
    if desde > hasta:
        desde, hasta, signo = hasta, desde, -1
    n, d = 0, desde
    while d < hasta:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n * signo


def frescura(obs, corte, tolerancia=1):
    """OK / REZAGO / ATRASADO / FALTA respecto de la fecha de corte del informe."""
    o = fecha(obs)
    if not o:
        return {"estado": "FALTA", "obs": None, "rezago": None}
    r = dias_habiles(o, corte)
    if r is None:
        est = "FALTA"
    elif r <= tolerancia:
        est = "OK"
    elif r <= tolerancia + 2:
        est = "REZAGO"
    else:
        est = "ATRASADO"
    return {"estado": est, "obs": o.isoformat(), "rezago": r}


NUM = re.compile(r"[−\-]?[\d.,]+")


def num(s):
    """'46,508.65 USDT' → 46508.65 ; '−0.88%' → -0.88 ; '—' → None."""
    if s is None:
        return None
    s = str(s).strip().replace("−", "-")
    m = NUM.search(s)
    if not m or s in ("—", "-"):
        return None
    t = m.group(0).replace(",", "")
    try:
        return float(t)
    except ValueError:
        return None


def tablas_md(texto):
    """Itera (h2, h3, cabecera, filas) de las tablas markdown del texto."""
    h2 = h3 = None
    lineas = texto.splitlines()
    i = 0
    while i < len(lineas):
        ln = lineas[i]
        if ln.startswith("## "):
            h2, h3 = ln[3:].strip(), None
        elif ln.startswith("### "):
            h3 = ln[4:].strip()
        elif ln.startswith("|") and i + 1 < len(lineas) and re.match(r"^\|[\s\-:|]+\|$", lineas[i + 1].strip()):
            cab = [c.strip() for c in ln.strip().strip("|").split("|")]
            filas, j = [], i + 2
            while j < len(lineas) and lineas[j].startswith("|"):
                filas.append([c.strip() for c in lineas[j].strip().strip("|").split("|")])
                j += 1
            yield h2, h3, cab, filas
            i = j
            continue
        i += 1


def seccion(texto, titulo_regex):
    """Texto de la seccion ## cuyo titulo matchea, hasta la proxima ## ."""
    m = re.search(r"^## " + titulo_regex + r".*$", texto, re.M)
    if not m:
        return ""
    resto = texto[m.end():]
    n = re.search(r"^## ", resto, re.M)
    return resto[: n.start()] if n else resto


# ------------------------------------------------------------- manuales (TV)
TAPE = ["SPY", "QQQ", "IWM", "DIA", "VIX", "MOVE", "DXY", "US02Y", "US10Y", "US30Y",
        "XAUUSD", "SI1!", "CL1!", "BRN1!", "HG1!", "USDJPY", "EURUSD", "HYG", "TLT",
        "BTCUSDT", "ETHUSDT", "SOLUSDT", "MSTR", "COIN"]


# Bloques de la watchlist que son acciones o ETF de acciones: en el resto, "sube" no significa lo mismo.
GRUPOS_ACCIONES = {"Equities cripto", "Índices EE.UU.", "Factores", "Sectores EE.UU.", "Emergentes", "Asia desarrollada",
                   "Tech temático", "Defensa y materiales estratégicos", "Megacaps", "Líderes sectoriales"}


def parse_metricas(path):
    texto = leer(path)
    cap = re.search(r"\*\*Captura:\*\*\s*([\d-]+ [\d:]+)", texto)
    simbolos = {}
    orden_grupos = []
    for h2, h3, cab, filas in tablas_md(texto):
        if not h2 or "Símbolo" not in cab[0]:
            continue
        bloque = {"Precio y volumen": "pv", "Performance": "perf",
                  "Técnicos": "tec", "Riesgo": "risk"}.get(h2)
        if not bloque:
            continue
        for f in filas:
            sym = f[0]
            s = simbolos.setdefault(sym, {"sym": sym, "grupo": h3})
            if bloque == "pv" and h3 not in orden_grupos:
                orden_grupos.append(h3)
            s[bloque] = dict(zip(cab[1:], f[1:]))
    for s in simbolos.values():
        pv = s.get("pv", {})
        s["last"] = pv.get("Último")
        s["chg"] = num(pv.get("Chg%"))
        s["volr"] = num(pv.get("Vol/Prom"))
    tape = []
    for t in TAPE:
        if t in simbolos and simbolos[t].get("last"):
            s = simbolos[t]
            tape.append({"sym": t, "last": re.sub(r"\s+[A-Z]+(\s*/\s*[A-Z]+)?$", "", s["last"]), "chg": s["chg"]})
    return {
        "captura": cap.group(1) if cap else None,
        "grupos": orden_grupos,
        "grupos_acciones": [g for g in orden_grupos if g in GRUPOS_ACCIONES],
        "simbolos": list(simbolos.values()),
        "tape": tape,
    }


REGIMENES = r"(EXPANSI[OÓ]N|EXPANSION|SLOWDOWN|CONTRACTION|CONTRACCI[OÓ]N|RECOVERY|NEUTRAL|RECESSION|GOLDILOCKS|REFLATION|STAGFLATION)"


def regimen_kpi(t):
    out = {}
    m = re.search(r"R[ÉE]GIMEN ACTUAL", t, re.I)
    if m:
        ventana = t[m.end(): m.end() + 500]
        r = re.search(REGIMENES, ventana)
        sc = re.search(r"Score[^\d\-−]{0,12}([-−]?\d+(?:\.\d+)?)", ventana)
        if r:
            out["mri"] = {"regimen": r.group(1), "score": float(sc.group(1).replace("−", "-")) if sc else None}
            # Sólo resultados: conf, health y amplitud son componentes internos del MRI
            # y no se publican (ni en la página ni en el payload ni en el histórico).
            for k, rx in {"desde": r"Desde ([^·|\n]+)"}.items():
                mm = re.search(rx, t)
                if mm:
                    out["mri"][k] = mm.group(1).strip()
            vec = re.search(r"VECTOR RAW:?\**\s*\|?\s*([^\n|]+)", t)
            if vec:
                v = re.sub(r"\s*(RAW|EMA)\s+", " ", vec.group(1).strip(" *`")).strip()
                # Sólo la dirección: el tiempo estimado al próximo umbral (~NW) es método y no se publica.
                v = re.split(r"[`—]", v)[0]
                v = re.sub(r"~?\s*\d+\s*[WM]\b", "", v).strip(" ·-")
                out["mri"]["vector"] = v
    m = re.search(r"FCI \*{0,2}(-?\d+\.\d+) ?([▲▼→])?\*{0,2} — percentil \*{0,2}(\d+)", t)
    if m:
        out["fci"] = {"nivel": float(m.group(1)), "dir": m.group(2) or "", "pct": int(m.group(3))}
        r = re.search(r"RÉGIMEN: ([^*|\n]+)", t)
        if r:
            out["fci"]["regimen"] = r.group(1).strip()
        f = re.search(r"Data as of (\d{4}-\d{2}-\d{2})", t)
        if f:
            out["fci"]["data_as_of"] = f.group(1)
    return out


def parse_regimen(path):
    t = leer(path)
    return regimen_kpi(t)


def parse_coinglass(path):
    fm, cuerpo = split_frontmatter(leer(path))
    orderflow = fm.get("doc") == "orderflow"
    out = _cg(fm, cuerpo)
    if orderflow:
        out.update(cvd_detalle(cuerpo))
    return out


def _simbolo(s):
    """'Broadcom (AVGO)' -> ('Broadcom', 'AVGO'); 'RTX' -> ('RTX', 'RTX')."""
    m = re.match(r"(.+?)\s*\(([A-Z.]+)\)", s.strip())
    return (m[1], m[2]) if m else (s.strip(), s.strip())


def _fecha_larga(s):
    m = re.search(r"(\d{1,2}) de (\w+)", s)
    if not m or m[2].lower() not in MESES_ES:
        return s.strip()
    return f"{int(m[1]):02d}/{MESES_ES.index(m[2].lower()) + 1:02d}"


MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
            "octubre", "noviembre", "diciembre"]


# Significado público de cada lectura. Es texto fijo: la frase del archivo puede traer medidas del método.
TRADER_LECTURAS = {
    "Respaldo completo": "todas las lecturas apuntan al mismo lado",
    "Sigue en pie": "se mantiene, con respaldo parcial",
    "Sin confirmar": "apareció, pero el precio todavía no la confirmó",
    "Dirección clara, momento malo": "la dirección es clara, pero el precio ya recorrió mucho en poco tiempo",
    "Recorrido hecho": "el precio ya llegó adonde apuntaba la idea; queda poco por capturar",
    "Va perdiendo": "el precio se movió en contra desde que apareció, sin llegar a descartarla",
    "Al borde": "cerca de quedar descartada",
    "Debilitada": "perdió casi todo su respaldo",
}


TRADER_NIVELES = ("Cómo usar los niveles: una compra se confirma si el precio supera su nivel y se descarta si la acción cierra por debajo "
                  "del otro; en una venta es al revés. Para descartar hace falta el cierre del día, no alcanza con un toque. "
                  "Una idea descartada ya no tiene validez. Las ruedas que quedan son días de mercado contados desde el cierre del corte: "
                  "en una idea confirmada, hasta que termina su seguimiento; en una sin confirmar, el plazo para confirmarse. Pasado ese plazo, la idea vence.")


def _quedan(txt):
    """Ruedas que le quedan a la idea: hasta el fin del seguimiento o, sin confirmar, para confirmarse."""
    m = re.search(r"(?:El seguimiento termina en|Si no se confirma en) (\d+) ruedas?\b", txt)
    return int(m[1]) if m else None


def _accion(x):
    return x["n"] if x["n"] == x["s"] else f"{x['n']} ({x['s']})"


def parse_trader(path):
    """Resultado publicable del Trader: ideas, lectura y tablero.

    Lista cerrada a propósito: se publican los niveles de confirmación y descarte (pedido de Elías, 28/12/2026),
    pero los argumentos con sus medidas, los objetivos y el registro del archivo NO se copian. Un campo nuevo
    del insumo no se publica solo."""
    fm, cuerpo = split_frontmatter(leer(path))
    if fm.get("doc") != "trader":
        raise ValueError("no es un archivo del Trader")
    out = {"fecha": fecha(fm.get("fecha")).isoformat(), "validado": fm.get("validado") is True,
           "n": fm.get("acciones_leidas"), "ideas": [], "opuestas": [], "cerradas": [], "tablero": []}
    detalle = {}
    for tit, blq in re.findall(r"^### (.+?)\n(.*?)(?=^#{2,3} |\Z)", cuerpo, re.M | re.S):
        nombre, sym = _simbolo(tit.split(" · ")[0])
        co = re.search(r"\*\*Para contrastar\.\*\*\s*(.+?\.)(?:\s|$)", blq)
        detalle[sym] = {"mirar": co[1].rstrip(".") if co else None, "quedan": _quedan(blq)}
        if "no toma partido" in tit:
            lados = []
            for lado, tipo, txt in re.findall(r"^\*\*Por la (compra|venta), (.+?)\.\*\* (.+)$", blq, re.M):
                cf = re.search(r"(?:al superar|al perder|si el precio supera|si el precio baja de) (\d+,\d+)", txt)
                ds = re.search(r"Se descarta si cierra por (?:debajo|encima) de (\d+,\d+)", txt)
                lados.append({"lado": lado, "tipo": tipo, "nc": cf[1] if cf else None, "nd": ds[1] if ds else None,
                              "conf": "Ya se confirmó" in txt, "quedan": _quedan(txt)})
            out["opuestas"].append({"n": nombre, "s": sym, "mirar": detalle[sym]["mirar"], "lados": lados})
    for h2, _, cab, filas in tablas_md(cuerpo):
        c = {k: i for i, k in enumerate(cab)}
        if h2 == "Todas las ideas abiertas" and {"Acción", "Idea", "Apareció", "Precio", "Nivel que la confirma", "Nivel que la descarta", "Lectura"} <= set(c):
            for f in filas:
                nombre, sym = _simbolo(f[c["Acción"]])
                lado, _, tipo = f[c["Idea"]].partition(", ")
                d = f[c["Apareció"]]
                out["ideas"].append({"n": nombre, "s": sym, "lado": lado.lower(), "tipo": tipo, "hoy": d == "hoy",
                                     "desde": ddmm(out["fecha"]) if d == "hoy" else _fecha_larga(d), "precio": f[c["Precio"]],
                                     "nc": f[c["Nivel que la confirma"]].split(" ")[0], "nd": f[c["Nivel que la descarta"]].split(" ")[0],
                                     "conf": "ya confirmada" in f[c["Nivel que la confirma"]], "lectura": f[c["Lectura"]],
                                     **detalle.get(sym, {})})
        elif h2 == "Tablero completo" and {"Acción", "Precio", "Tendencia diaria", "Situación"} <= set(c):
            for f in filas:
                nombre, sym = _simbolo(f[c["Acción"]])
                g = lambda k: f[c[k]] if k in c else None
                out["tablero"].append({"n": nombre, "s": sym, "precio": g("Precio"), "hoy": g("Cambio hoy"), "mes": g("Cambio en el mes"),
                                       "dia": g("Tendencia diaria"), "fondo": g("Tendencia de fondo"),
                                       "rel": (g("Contra el mercado en tres meses") or "").replace(" puntos", "") or None,
                                       "sit": g("Situación")})
    for t, lado, d, txt in re.findall(r"^- \*\*(.+?), (compra|venta) del (.+?):\*\* (.+)$", seccion(cuerpo, "Ideas que se cerraron hoy"), re.M):
        nombre, sym = _simbolo(t)
        out["cerradas"].append({"n": nombre, "s": sym, "lado": lado, "desde": _fecha_larga(d),
                                "fin": "descartada" if txt.startswith("descartada") else "terminó su plazo"})
    for lado in ("compra", "venta"):
        m = re.search(rf"\*\*Ideas de {lado}, por sector:\*\*\s*(.+)", cuerpo)
        out[f"sectores_{lado}"] = m[1].strip() if m else None
    m = re.search(r"Cuidado con el volumen:\*\*\s*(\d+ de \d+)", cuerpo)
    out["vol_bajo"] = m[1] if m else None
    if not out["tablero"]:
        raise ValueError("el archivo del Trader no trae el tablero")
    usadas = {x["lectura"] for x in out["ideas"]}
    out["leyenda"] = [[k, v] for k, v in TRADER_LECTURAS.items() if k in usadas]
    out["tend"] = {k: sum(x["dia"] == k for x in out["tablero"]) for k in ("alcista", "bajista", "sin definir")}
    return out


def _monto(s):
    """'+420.8M', '−303K', '-1.25B' -> número; None si no es un monto."""
    m = re.fullmatch(r"([+\-−]?)\$?([\d.,]+)([KMB]?)", str(s).strip())
    if not m:
        return None
    try:
        v = float(m.group(2).replace(",", "")) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(3)]
    except ValueError:
        return None
    return round(-v if m.group(1) in ("-", "−") else v, 2)


def cvd_detalle(cuerpo):
    """Tablas de CVD de la captura: serie de barras de 4 h y neto por mercado y ventana.

    Si la captura no las trae (formato anterior), devuelve vacío y la ventana las omite."""
    serie, mercados = [], {}
    for h2, h3, cab, filas in tablas_md(cuerpo):
        if "CVD" not in (h2 or "") or not h3:
            continue
        col = {c: i for i, c in enumerate(cab)}
        if h3.startswith("Serie 4H") and {"Barra", "Cambio", "Δ fut", "Δ spot", "Taker buy"} <= set(col):
            for f in filas:
                m = re.match(r"(\d{2})-(\d{2}) (\d{2}:\d{2})(\*?)$", f[0]) if len(f) == len(cab) else None
                if m:
                    serie.append({"t": f"{m[2]}/{m[1]} {m[3]}", "wip": bool(m[4]), "px": _monto(f[col["Cambio"]].rstrip("%")),
                                  "fut": _monto(f[col["Δ fut"]]), "spot": _monto(f[col["Δ spot"]]),
                                  "tb": _monto(f[col["Taker buy"]].rstrip("%"))})
            continue
        w = re.match(r"(15m|1H|4H)\b", h3)
        if w and {"Exchange", "Tipo", "Delta"} <= set(col):
            for f in filas:
                if len(f) != len(cab) or f[0].endswith("total"):
                    continue
                n = f"{f[0]} {'perp' if f[1] == 'Perp' else 'spot'}"
                mercados.setdefault(n, {"n": n})[w[1].lower()] = _monto(f[col["Delta"]])
    out = {}
    if serie:
        out["cvd_serie_4h"] = serie
    if mercados:
        out["cvd_mercados"] = sorted(mercados.values(), key=lambda e: (e["n"].endswith("spot"), e["n"]))
    return out


def _cg(fm, cuerpo):
    for k in ("anomalias", "schema", "viewport", "doc"):
        fm.pop(k, None)
    for k in [k for k in fm if k.startswith("x0_")]:  # cotejos internos de la captura: no se publican
        fm.pop(k, None)
    fm = {k: (v.isoformat() if isinstance(v, (dt.date, dt.datetime)) else v) for k, v in fm.items()}
    # La captura cambia a veces la forma de estos dos campos; se llevan a la forma habitual.
    mv = fm.get("muros_neto_por_venue")
    if isinstance(mv, str):  # "Binance Perp +200000000 (nota); OKX Spot -2020000"
        fm["muros_neto_por_venue"] = {
            m.group(1).lower().replace(" ", "_"): int(m.group(2))
            for m in re.finditer(r"(?:^|;)\s*([A-Za-z][A-Za-z ]*?)\s+([+-]?\d+)\b", mv)}
    ls = fm.get("long_short_global")
    if isinstance(ls, (int, float)) and 0 < ls < 10:  # cociente largos/cortos, no porcentaje
        largos = round(100 * ls / (1 + ls), 2)
        fm["long_short_global"] = f"{largos}/{round(100 - largos, 2)}"
    return {"kpi": fm}


SEM_RX = re.compile(r"(?:\*\*\s*(🔴|🟠|🟡|🟢)\s*([^*]+?)\*\*)|(?:(🔴|🟠|🟡|🟢)\s*\*\*\s*([^*]+?)\*\*)")
SEM_COLOR = {"🔴": "rojo", "🟠": "naranja", "🟡": "amarillo", "🟢": "verde"}
# secciones del informe que SÍ se publican; §1 (inventario), §2 (arbitraje) y §10 (brechas) son proceso interno
LECTURA_OK = re.compile(r"^§\s*(0|3|4|5|6|7|8|9|11)\b")


def semaforo(texto):
    m = SEM_RX.search(texto)
    if not m:
        return None
    emo, etq = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
    etq = etq.strip().rstrip(".")
    vec = re.search(r"vector\s*([↑↓→↗↘])", etq, re.I)
    return {"color": SEM_COLOR[emo], "etiqueta": re.split(r",", etq)[0].strip(),
            "vector": vec.group(1) if vec else None}


def parse_informe(path):
    t = limpiar(leer(path))
    out = {}
    s0 = seccion(t, r"§\s*0")
    out["semaforo"] = semaforo(s0 or t)
    out["resumen_html"] = md_html(sin_reglas(s0.strip())) if s0 else None
    s11 = seccion(t, r"§\s*11")
    if s11:
        s11 = re.split(r"\n\*\*Fuentes de trabajo", s11)[0]
        out["veredicto_html"] = md_html(sin_reglas(s11.strip()))
    # respaldo si falta la lectura pública: solo §0 y §11 filtrados
    partes = []
    if s0:
        partes.append("## Resumen\n\n" + sin_reglas(s0.strip()))
    if s11:
        partes.append("## Postura\n\n" + sin_reglas(s11.strip()))
    out["lectura_html"] = md_html("\n\n".join(partes)) if partes else None
    out["lectura_publica"] = False
    return out


ACTA_OK = re.compile(r"^A(2|3|4|5|6|7|10)\b")


def parse_acta(path):
    t = limpiar(leer(path))
    partes = [b for tt, b in secciones(t) if ACTA_OK.match(tt)]
    titulo = re.search(r"^# (.+)$", t, re.M)
    cab = f"# {titulo.group(1).strip()}\n\n" if titulo else ""
    return {"html": md_html(cab + "\n\n".join(partes)) if partes else md_html(t)}


def parse_docx(path):
    import docx
    d = docx.Document(path)
    # Los .docx exportados ya traen sintaxis markdown dentro de los parrafos.
    texto = "\n\n".join(p.text for p in d.paragraphs if p.text.strip())
    return {"html": md_html(texto)}


# --------------------------------------------------------------- recolectores
def btc_binance(series, ruta, corte):
    """La serie de Bitcoin de FRED figura corrida un día desde el 04/12/2026: se usa el cierre UTC de Binance."""
    s = next((x for x in series if x.get("id") == "CBBTCUSD"), None)
    if not s or not os.path.exists(ruta):
        return
    with open(ruta, newline="", encoding="utf-8") as f:
        d = sorted((x["fecha"], float(x["valor"])) for x in csv.DictReader(f) if x["serie"] == "BTCUSDT" and x["fecha"] <= corte.isoformat())
    if len(d) < 60:
        return
    v = [x[1] for x in d][-366:]
    c = [(b / a - 1) * 100 for a, b in zip(v, v[1:])]
    m = sum(c) / len(c)
    sd = (sum((x - m) ** 2 for x in c) / len(c)) ** .5
    s.update({"desc": "Bitcoin (cierre de Binance)", "fecha_obs": d[-1][0], "nivel": d[-1][1], "cambio": c[-1],
              "z": (c[-1] - m) / sd if sd else None, "percentil_1a": 100 * sum(x <= v[-1] for x in v) / len(v),
              "frescura": frescura(d[-1][0], corte)["estado"]})


def parse_fred(base, corte):
    est = jload(os.path.join(base, "estado/estado.json"))
    cal = jload(os.path.join(base, "estado/calendario.json"))
    consensos = jload(os.path.join(base, "hist/consensos_prepublicacion.json"))
    publicaciones = jload(os.path.join(base, "hist/publicaciones_observadas.json"))
    bls_historial = jload(os.path.join(base, "hist/bls_observaciones.json"))
    eventos = jload(os.path.join(base, "estado/eventos.json"))
    res = jload(os.path.join(base, "estado/resultados.json"))
    sec_results = jload(os.path.join(base, "estado/earnings_sec.json"))
    edg = jload(os.path.join(base, "edgar-arbitro/estado/ultimo.json"))
    out = {}
    if est:
        series = []
        for s in est.get("series", []):
            d = {k: s.get(k) for k in (
                "id", "bloque", "desc", "unidad", "fecha_obs", "nivel", "cambio", "z",
                "percentil_1a", "frescura", "estado_fuente")}
            # El nombre que trae el recolector puede chocar con el de un indicador propio.
            # Se renombra acá, una sola vez, y no hace falta tocarlo en cada corte.
            if d.get("id") in DESC_SERIE:
                d["desc"] = DESC_SERIE[d["id"]]
            series.append(d)
        btc_binance(series, os.path.join(base, "base-2026/base_2026.csv"), corte)
        obs = max((s["fecha_obs"] for s in series if s.get("fecha_obs")), default=None)
        out["fred"] = {
            "generado_utc": est.get("generado_utc"),
            "series": series,
            "correlacion": est.get("correlacion_acciones_tasas"),
            "fallos": est.get("fallos", []),
            "fresh": frescura(obs, corte),
        }
    if cal:
        out["calendario"] = {
            "generado_utc": cal.get("generado_utc"),
            "publicados": cal.get("publicados", []),
            "discursos": cal.get("discursos", []),
            "arbitro_bls": cal.get("arbitro_bls", []),
            "consensos_prepublicacion": (consensos or {}).get("capturas", []),
            "publicaciones_observadas": (publicaciones or {}).get("capturas", []),
            "agenda": cal.get("agenda", []),
            "fresh": frescura(cal.get("fecha_ny"), corte),
        }
        # La captura propia del calendario manda: trae la fecha real de cada publicación.
        C = out["calendario"]
        filas, faltan, corr = cal_nasdaq.publicaciones(base, corte, C["consensos_prepublicacion"])
        if filas:
            C["publicados"] = filas
            C["fresh"] = frescura(max(f["fecha_ny"] for f in filas), corte)
        C["sin_valor"] = faltan
        C["proximos"] = cal_nasdaq.proximos(C["agenda"], corte)
        C["feriados"] = cal_nasdaq.feriados((eventos or {}).get("dias_habiles"), corte)
        # Si el recolector ya guardó fechas verificadas, su historial no se vuelve a filtrar.
        desvio = {} if cal.get("fechas_nasdaq") == "verificadas" else corr
        sirve = lambda f: cal_nasdaq.fecha_confiable(f, desvio, corte, dias_habiles)
        C["publicaciones_observadas"] = [x for x in C["publicaciones_observadas"] if sirve(x.get("fecha_ny"))]
        if eventos:
            eventos["eventos"] = [e for e in eventos.get("eventos", []) if sirve((e.get("clave") or [None])[0])]
    if eventos:
        out["eventos_verificados"] = {
            "generado_utc": eventos.get("generado_utc"),
            "dias_habiles": eventos.get("dias_habiles", []),
            "agenda": eventos.get("agenda", []),
            "cobertura_agenda": eventos.get("cobertura_agenda"),
            "convencion_dias": eventos.get("convencion_dias"),
            "eventos": eventos.get("eventos", []),
            "minimo_z": eventos.get("minimo_z"),
            "nota": eventos.get("nota"),
            "fresh": frescura((eventos.get("generado_utc") or "")[:10] or None, corte),
        }
    if res:
        out["resultados"] = {
            "generado_utc": res.get("generado_utc"),
            "publicados": res.get("publicados", []),
            "agenda": res.get("agenda", []),
            "fresh": frescura(res.get("fecha_ny"), corte),
        }
    if sec_results:
        out["earnings_sec"] = sec_results
    if bls_historial:
        out["bls_historial"] = bls_historial
    if edg:
        out["edgar"] = {
            "checked_at_utc": edg.get("checked_at_utc"),
            "companies": f'{edg.get("companies_ok")}/{edg.get("companies_total")}',
            "new": edg.get("new", []),
            "recent": edg.get("recent", []),
            "errors": edg.get("errors", []),
            "fresh": frescura(edg.get("session_ny"), corte),
        }
    return out


def parse_cripto(base, corte):
    p = os.path.join(base, f"datos/{corte.isoformat()}.json")
    if not os.path.exists(p):
        cand = sorted(glob.glob(os.path.join(base, "datos/20*.json")))
        cand = [c for c in cand if os.path.basename(c)[:10] <= corte.isoformat()]
        p = cand[-1] if cand else None
    d = jload(p) if p else None
    if not d:
        return {}
    oi = d.get("interes_abierto", {})
    return {"radar": {
        "fecha": d.get("fecha"),
        "generado_utc": d.get("generado_utc"),
        "globales": d.get("globales"),
        "altseason": d.get("altseason"),
        "miedo_codicia": d.get("miedo_codicia"),
        "top": (d.get("top") or {}).get("monedas", []),
        "rsi": d.get("rsi"),
        "okx": d.get("derivados_okx", []),
        "largo_corto": d.get("largo_corto"),
        "oi": {
            "coingecko": (oi.get("coingecko_agregado") or {}).get("interes_abierto_perpetuos_usd"),
            "por_exchange": (oi.get("coingecko_agregado") or {}).get("por_exchange", []),
            "hyperliquid": (oi.get("hyperliquid") or {}).get("interes_abierto_total_usd"),
            "hyperliquid_mayores": (oi.get("hyperliquid") or {}).get("mayores", []),
            "deribit_btc": (oi.get("deribit") or {}).get("interes_abierto_btc_usd"),
        },
        "dvol": d.get("volatilidad_implicita"),
        "fresh": frescura(d.get("fecha"), corte, tolerancia=0),
    }}


def parse_kf(base, corte):
    wr = jload(os.path.join(base, "estado/war_room.json"))
    ul = jload(os.path.join(base, "estado/ultimo.json"))
    if not wr:
        return {}
    md = None
    p = os.path.join(base, "estado/ultimo.md")
    if os.path.exists(p):
        sec = seccion(leer(p), r"Últimos meses publicados")
        md = md_html(re.sub(r"^FF3 y FF5[^\n]*\n", "", sec.strip(), flags=re.M)) if sec else None
    vigente = wr.get("valid_until_utc", "")[:10] >= corte.isoformat()
    return {"kf": {
        "verdict": wr.get("verdict"),
        "integrity": wr.get("integrity"),
        "latest_month": wr.get("latest_month_by_dataset"),
        "valid_until_utc": wr.get("valid_until_utc"),
        "last_success_at_utc": wr.get("last_success_at_utc"),
        "datasets": (ul or {}).get("datasets"),
        "html": md,
        "fresh": {"estado": "OK" if vigente and wr.get("integrity") == "COMPLETA" else "ATRASADO",
                  "obs": wr.get("last_success_at_utc", "")[:10], "rezago": None},
    }}


# --- proyecciones de la Fed y estrechos marítimos ---------------------------
ESTRECHOS = [("Strait of Hormuz", "Ormuz"), ("Bab el-Mandeb Strait", "Bab el-Mandeb"), ("Suez Canal", "Suez"),
             ("Cape of Good Hope", "Buena Esperanza"), ("Bosporus Strait", "Bósforo"), ("Kerch Strait", "Kerch"),
             ("Panama Canal", "Panamá"), ("Malacca Strait", "Malaca"), ("Taiwan Strait", "Taiwán"),
             ("Gibraltar Strait", "Gibraltar"), ("Dover Strait", "Dover"), ("Oresund Strait", "Øresund")]


def parse_contexto(base, corte):
    out = {}
    fed = jload(os.path.join(base, "estado/fed_proyecciones.json"))
    if fed and (fed.get("proyeccion") or {}).get("medianas"):
        # La proyección es trimestral: lo que envejece es la consulta, no la fecha de la reunión.
        leido = min(fecha(fed["leido_utc"][:10]), corte)
        out["fed_proy"] = {"proyeccion": fed["proyeccion"], "anterior": fed.get("anterior"),
                           "fresh": {**frescura(leido.isoformat(), corte, 3), "obs": fed["proyeccion"]["fecha"]}}
    est = jload(os.path.join(base, "estado/estrechos.json"))
    if est and est.get("estrechos"):
        por = {x["nombre"]: x for x in est["estrechos"]}
        filas = [{"nombre": n, **{k: por[i].get(k) for k in ("total", "petroleros", "semanal")}} for i, n in ESTRECHOS if i in por]
        # PortWatch publica una vez por semana, con varios días de demora.
        out["estrechos"] = {"filas": filas, "obs": est["ultimo_dato"], "cita": est["fuente"],
                            "fresh": frescura(est["ultimo_dato"], corte, 8)}
    inf = parse_inflacion(os.path.join(base, "inflacion/aportes.csv"), corte)
    if inf:
        out["inflacion"] = inf
    return out


INFL = ("total", "nucleo", "vivienda", "otros_servicios", "alimentos", "bienes", "energia")


def parse_inflacion(ruta, corte):
    """Últimos 60 meses: [mes, total, núcleo, y el aporte de cada grupo en puntos]. Un mes sin dato queda como hueco."""
    if not os.path.exists(ruta):
        return None
    filas = []
    with open(ruta, newline="", encoding="utf-8") as f:
        for x in csv.DictReader(f):
            filas.append([x["mes"]] + [float(x[k]) if x.get(k) else None for k in INFL])
    if not filas:
        return None
    a, m = (int(z) for z in filas[-1][0].split("-"))
    desde = f"{a - 5}-{m:02d}"
    fin = dt.date(a + m // 12, m % 12 + 1, 1) - dt.timedelta(days=1)
    # Sale una vez por mes, a mediados del siguiente: hasta unos 34 días hábiles es lo normal.
    return {"filas": [x for x in filas if x[0] > desde], "obs": filas[-1][0],
            "fresh": {**frescura(fin.isoformat(), corte, 34), "obs": fin.isoformat()}}


# ------------------------------------------------------------ contexto mensual
def _n(v, d=0, suf=""):
    return (fmt(v, d) + suf) if isinstance(v, (int, float)) else None


def _usd(v, d=1):
    if not isinstance(v, (int, float)):
        return None
    a = abs(v)
    for div, u in ((1e12, " T"), (1e9, " B"), (1e6, " M")):
        if a >= div:
            return ("−" if v < 0 else "") + "US$" + fmt(a / div, d) + u
    return ("−" if v < 0 else "") + "US$" + fmt(a, 0)


def _sg(v, d=0, suf=""):
    if not isinstance(v, (int, float)):
        return None
    return ("+" if v > 0 else "") + fmt(v, d) + suf


def _lineas(filas):
    return [f"- {n}: {v}" for n, v in filas if v not in (None, "")]


def _cripto_extra(data):
    """Derivados, libro y on-chain para la versión texto."""
    m = (data.get("cg_mercado") or {}).get("kpi") or {}
    f = (data.get("cg_flow") or {}).get("kpi") or {}
    o = (data.get("cg_onchain") or {}).get("kpi") or {}
    ls = m.get("long_short_global")
    if isinstance(ls, (int, float)):
        ls = fmt(ls, 2) + "% largos"
    elif isinstance(ls, str) and re.fullmatch(r"\s*[\d.]+\s*/\s*[\d.]+\s*", ls):
        a_, b_ = (float(x) for x in ls.split("/"))
        ls = f"{fmt(a_, 2)}% largos / {fmt(b_, 2)}% cortos"
    else:
        ls = None
    L = _lineas([
        ("Interés abierto total", _usd(m.get("oi_total")) and f"{_usd(m.get('oi_total'))} ({_sg(m.get('oi_total_24h_pct'), 2, '%') or '—'} 24 h)"),
        ("Interés abierto BTC", _usd(m.get("oi_btc_total")) and f"{_usd(m.get('oi_btc_total'))} ({_sg(m.get('oi_btc_24h_pct'), 2, '%') or '—'} 24 h)"),
        ("Largos/cortos global", ls),
        ("Prima Coinbase", _sg(m.get("coinbase_premium_pct"), 2, "%")),
        ("ETF spot, última fila publicada", _sg(m.get("etf_flujo_ultimo_dia_btc"), 0, " BTC") and
         f"{_sg(m.get('etf_flujo_ultimo_dia_btc'), 0, ' BTC')} ({ddmm(str(m['etf_ultimo_dia'])) if m.get('etf_ultimo_dia') else '—'})"),
    ])
    for w in ("15m", "1h", "4h"):
        ven = f.get(f"cvd_{w}_ventana")
        partes = [f"{n} {_usd(f.get(k), 2)}" for n, k in (("futuros", f"cvd_{w}_futuros"), ("spot", f"cvd_{w}_spot"))
                  if isinstance(f.get(k), (int, float))]
        if partes:
            rango = ""
            if isinstance(ven, str) and "/" in ven:
                d0, d1 = ven.split("/")
                rango = f", del {ddmm(d0[:10])} {d0[11:16]} al {ddmm(d1[:10])} {d1[11:16]} UTC"
            L.append(f"- CVD BTC (barras de {w.replace('m', ' min').replace('h', ' h')}{rango}): " + " · ".join(partes))
    for n, k in (("futuros agregado ±1%", "futagg_imbalance_1pct"), ("spot agregado ±1%", "spotagg_imbalance_1pct"),
                 ("Coinbase spot ±1%", "coinbase_imbalance_1pct"), ("Binance perpetuo ±1%", "binance_imbalance_1pct"),
                 ("agregado ±0,5%", "agregado_imbalance_05pct")):
        me, mi, ma = (f.get(f"libro_{k}_{s}") for s in ("mediana", "min", "max"))
        if all(isinstance(v, (int, float)) for v in (me, mi, ma)):
            L.append(f"- Libro BTC, {n}: desbalance compra − venta {_sg(me, 1, '%')} de mediana (entre {_sg(mi, 1, '%')} y {_sg(ma, 1, '%')})"
                     + (", cambió de signo: sin dirección clara" if mi < 0 < ma else ""))
    b5, a5 = f.get("libro_agregado_bids_05pct"), f.get("libro_agregado_asks_05pct")
    if isinstance(b5, (int, float)) and isinstance(a5, (int, float)):
        L.append(f"- Libro BTC agregado ±0,5%: compra {_usd(b5)} · venta {_usd(a5)}")
    b50, a50 = f.get("libro_agregado_paso50_bids_btc"), f.get("libro_agregado_paso50_asks_btc")
    if isinstance(b50, (int, float)) and isinstance(a50, (int, float)):
        L.append(f"- Libro BTC agregado ±{_n(f.get('libro_agregado_paso50_rango_pct'), 2) or '—'}%: compra {_n(b50)} BTC · venta {_n(a50)} BTC")
    lq = (data.get("cg_liq") or {}).get("kpi") or {}
    pa = [(n, lq.get(k)) for n, k in (("BTC", "liq_btc_24h"), ("ETH", "liq_eth_24h"),
          ("Acciones tokenizadas", "liq_acciones_tokenizadas_24h"), ("Metales", "liq_metales_24h"))]
    pa = [(n, v) for n, v in pa if isinstance(v, (int, float))]
    if pa:
        L.append("- Liquidaciones 24 h por activo: " + " · ".join(f"{n} {_usd(v)}" for n, v in pa))
    if isinstance(lq.get("liq_4h_long"), (int, float)) and isinstance(lq.get("liq_4h_short"), (int, float)):
        L.append(f"- Liquidaciones últimas 4 h: largos {_usd(lq['liq_4h_long'])} · cortos {_usd(lq['liq_4h_short'])}")
    mv = [(n, v) for n, v in (f.get("muros_neto_por_venue") or {}).items() if isinstance(v, (int, float))]
    if mv:
        L.append("- Muros del libro, neto compra − venta por mercado: " + " · ".join(f"{n} {_usd(v)}" for n, v in mv))
    if isinstance(f.get("muro_cercano_bid_precio"), (int, float)) or isinstance(f.get("muro_cercano_ask_precio"), (int, float)):
        L.append(f"- Muro más cercano: compra {_n(f.get('muro_cercano_bid_precio')) or '—'} ({_usd(f.get('muro_cercano_bid_usd')) or '—'}) · "
                 f"venta {_n(f.get('muro_cercano_ask_precio')) or '—'} ({_usd(f.get('muro_cercano_ask_usd')) or '—'})")
    flw = data.get("cg_flow") or {}
    if flw.get("cvd_serie_4h"):
        L += ["", "CVD BTC por barra de 4 h (hora de Buenos Aires; compras menos ventas a mercado):", "",
              "| Barra | BTC | Futuros | Spot | Compras a mercado |", "|---|---:|---:|---:|---:|"]
        L += [f"| {x['t']}{' (en curso)' if x.get('wip') else ''} | {_sg(x.get('px'), 2, '%') or '—'} | {_usd(x.get('fut')) or '—'} | "
              f"{_usd(x.get('spot')) or '—'} | {_n(x.get('tb'), 1, '%') or '—'} |" for x in flw["cvd_serie_4h"]]
    if flw.get("cvd_mercados"):
        L += ["", "CVD BTC por mercado (neto de cada ventana; las fechas de cada ventana están arriba):", "",
              "| Mercado | Barras de 15 min | Barras de 1 h | Barras de 4 h |", "|---|---:|---:|---:|"]
        L += [f"| {x['n']} | " + " | ".join(_usd(x.get(w)) or "—" for w in ("15m", "1h", "4h")) + " |" for x in flw["cvd_mercados"]]
    if o:
        L += ["", f"On-chain BTC (dato del {ddmm(str(o['oc_fecha_dato'])) if o.get('oc_fecha_dato') else '—'}):", ""]
        L += _lineas([
            ("Direcciones activas", _n(o.get("oc_active_addresses"))),
            ("Direcciones en ganancia", _n(o.get("oc_addresses_in_profit_pct"), 1, "%")),
            ("Direcciones en pérdida", _n(o.get("oc_addresses_in_loss"))),
            ("Ballenas (≥1.000 BTC)", _n(o.get("oc_whales"))),
            ("Oferta sin mover hace 1 año o más", _n(o.get("oc_supply_1y_plus"), 2, "%")),
        ])
    return L


def _js_objeto(nombre):
    """Objeto de textos de la plantilla (glosario, nombres de eventos), para que las dos versiones digan lo mismo."""
    try:
        with open(os.path.join(ROOT, "site/terminal.html"), encoding="utf-8") as f:
            g = re.search(r"const " + nombre + r"=(\{.*?\});?,?\n", f.read(), re.S)
        return json.loads(re.sub(r'([{,])\s*([A-Za-z_]\w*|\d+(?:\.\d+)?):(?=\s*")', r'\1"\2":', g[1])) if g else {}
    except (OSError, ValueError):
        return {}


def _evento(s, evt, evc):
    """Nombre del evento en español, igual que en la página."""
    s = str(s or "—")
    if s in evt:
        return evt[s]
    m = re.match(r"^CFTC (.+) speculative net positions$", s)
    if m:
        return f"Apuesta neta de especuladores: {evc.get(m[1], m[1])}"
    m = re.match(r"^(\d+)-(Year|Month|Week) (Note|Bill|Bond) Auction$", s)
    return f"Subasta del Tesoro a {m[1]} { {'Year': 'años', 'Month': 'meses', 'Week': 'semanas'}[m[2]] }" if m else s


def _cripto_detalle(data):
    """Derivados, liquidaciones, order flow y on-chain: el resto de lo que muestran DER, LIQ, FLW y ONC."""
    K = lambda k: (data.get(k) or {}).get("kpi") or {}
    m, q, f, o = K("cg_mercado"), K("cg_liq"), K("cg_flow"), K("cg_onchain")
    es = lambda v: isinstance(v, (int, float))
    L = []
    der = _lineas([
        ("Prima Coinbase, media de 30 días", _sg(m.get("coinbase_premium_30d_pct"), 2, "%")),
        ("Prima Coinbase, días seguidos en negativo", _n(m.get("coinbase_racha_negativa_dias"))),
        ("Prima Coinbase, percentil de un año", _n(m.get("coinbase_premium_percentil_1y"))),
        ("Volumen 24 h, futuros / spot", _usd(m.get("vol_futuros_24h")) and f"{_usd(m.get('vol_futuros_24h'))} / {_usd(m.get('vol_spot_24h')) or '—'}"),
        ("RSI promedio del mercado", _n(m.get("avg_rsi"), 1)),
        ("Interés abierto en opciones", _usd(m.get("options_oi"))),
        ("ETF de BTC, días con salidas en las últimas 10 ruedas", _n(m.get("etf_dias_negativos_ultimos_10"))),
        ("ETF de BTC, fondo con mayor salida", m.get("etf_fondo_mayor_salida")),
    ] + [(f"Interés abierto en {n}", _usd(((data.get("radar") or {}).get("oi") or {}).get(k))) for n, k in
         (("perpetuos, según CoinGecko", "coingecko"), ("Hyperliquid", "hyperliquid"), ("Deribit, BTC", "deribit_btc"))])
    if der:
        L += ["", "### Derivados, detalle", ""] + der
    if q:
        rg = lambda k: str(q.get(k)) if q.get(k) else None
        iman = lambda l: rg(f"liqlevels_iman_{l}_rango") and f"{rg(f'liqlevels_iman_{l}_rango')} ({_sg(q.get(f'liqlevels_iman_{l}_dist_pct'), 2, '%') or '—'} del precio, fuerza {_n(q.get(f'liqlevels_iman_{l}_fuerza')) or '—'})"
        L += ["", "### Liquidaciones, detalle", ""] + _lineas([
            ("Totales 1 h / 4 h / 12 h / 24 h", " / ".join(_usd(q.get(f"liq_{h}_total")) or "—" for h in ("1h", "4h", "12h", "24h"))),
            ("24 h, largos / cortos", _usd(q.get("liq_24h_long")) and f"{_usd(q.get('liq_24h_long'))} / {_usd(q.get('liq_24h_short')) or '—'}"),
            ("Precio de BTC en la captura", _n(q.get("btc_precio"))),
            (f"Zona que atrae el precio arriba (liquida cortos, vista {q.get('liqlevels_vista') or '—'})", iman("short")),
            ("Zona que atrae el precio abajo (liquida largos)", iman("long")),
            ("Primer nivel de liquidación arriba / abajo", es(q.get("liqmap_primer_arriba_dist_pct")) and f"{_sg(q.get('liqmap_primer_arriba_dist_pct'), 2, '%')} / {_sg(q.get('liqmap_primer_abajo_dist_pct'), 2, '%') or '—'}" or None),
            ("Abierto en el mapa", _usd(q.get("liqmap_total_abierto")) and f"{_usd(q.get('liqmap_total_abierto'))}, {_n(q.get('liqmap_shorts_pct')) or '—'}% son cortos arriba del precio"),
            ("Ratio de cercanía, arriba / abajo", _n(q.get("liqmap_ratio_cercania"), 2)),
            ("Liquidado en el mapa, 24 h", _usd(q.get("liqmap_liquidado_24h")) and f"{_usd(q.get('liqmap_liquidado_24h'))} (largos {_usd(q.get('liqmap_liquidado_24h_longs')) or '—'}, cortos {_usd(q.get('liqmap_liquidado_24h_shorts')) or '—'})"),
            ("Orden más grande", _usd(q.get("liq_orden_mayor_usd")) and f"{_usd(q.get('liq_orden_mayor_usd'))}, {q.get('liq_orden_mayor_lado') or '—'}, {q.get('liq_orden_mayor_venue') or '—'}"),
            ("Operadores liquidados, 24 h", _n(q.get("liq_traders_24h"))),
        ])
        if es(q.get("liq_24h_total")) and q["liq_24h_total"]:
            L += _lineas([("Parte del total de 24 h", ", ".join(f"{n} {fmt(q[k] / q['liq_24h_total'] * 100, 1)}%" for n, k in
                          (("BTC", "liq_btc_24h"), ("ETH", "liq_eth_24h"), ("acciones tokenizadas", "liq_acciones_tokenizadas_24h"), ("metales", "liq_metales_24h")) if es(q.get(k))))])
    if f:
        LE = {"Both buying": "compran futuros y spot", "Both selling": "venden futuros y spot"}
        L += ["", "### Order flow, detalle", ""] + _lineas(
            [("Mercados incluidos en el CVD", f.get("cvd_mercados_seleccionados"))]
            + [(f"Compras a mercado, barras de {w}", _n(f.get(f"cvd_{w}_taker_buy_pct"), 1, "%") and _n(f.get(f"cvd_{w}_taker_buy_pct"), 1, "%") + (f"; {LE.get(f.get(f'cvd_{w}_lectura'), f.get(f'cvd_{w}_lectura'))}" if f.get(f"cvd_{w}_lectura") else "")) for w in ("15m", "1h", "4h")]
            + [("Muro más cercano, distancia al precio", es(f.get("muro_cercano_bid_dist_pct")) and f"compra {_sg(f.get('muro_cercano_bid_dist_pct'), 2, '%')}, venta {_sg(f.get('muro_cercano_ask_dist_pct'), 2, '%') or '—'}" or None),
               ("Relación de muros, compra : venta", f.get("muros_bid_ask_ratio")),
               ("Muros abiertos", _n(f.get("muros_abiertos")) and f"{_n(f.get('muros_abiertos'))}; en 1 h se colocaron {_n(f.get('muros_colocados_1h')) or '—'} y se cancelaron {_n(f.get('muros_cancelados_1h')) or '—'}"),
               ("Footprint", f.get("footprint_senal") and f"{f['footprint_senal']}; nivel con más volumen en 15 min {_n(f.get('footprint_15m_poc')) or '—'}, delta de la barra {_n(f.get('footprint_15m_delta_barra'), 1) or '—'}")])
        bk = [(n, k) for n, k in (("Futuros, agregado", "futagg"), ("Spot, agregado", "spotagg"), ("Coinbase spot", "coinbase"), ("Binance perpetuo", "binance")) if es(f.get(f"libro_{k}_bid_depth_1pct"))]
        if bk:
            mu = lambda k, l: es(f.get(f"libro_{k}_muro_{l}_precio")) and f"{_n(f[f'libro_{k}_muro_{l}_precio'])} ({_usd(f.get(f'libro_{k}_muro_{l}_usd')) or '—'})" or "—"
            L += ["", "| Libro a ±1% | Compra | Venta | Muro de compra | Muro de venta |", "|---|---:|---:|---:|---:|"]
            L += [f"| {n} | {_usd(f.get(f'libro_{k}_bid_depth_1pct')) or '—'} | {_usd(f.get(f'libro_{k}_ask_depth_1pct')) or '—'} | {mu(k, 'bid')} | {mu(k, 'ask')} |" for n, k in bk]
    if o:
        pc = lambda k: f"percentil {_n(o[k])} en 4 años" if es(o.get(k)) else None
        j = lambda *x: "; ".join(y for y in x if y) or None
        L += ["", "### On-chain, detalle", ""] + _lineas([
            ("Direcciones activas, cambio diario", _sg(o.get("oc_active_addresses_1d_pct"), 2, "%")),
            ("Direcciones nuevas", j(_n(o.get("oc_new_addresses")), _sg(o.get("oc_new_addresses_1d_pct"), 2, "% en el día"))),
            ("Direcciones en ganancia", pc("oc_addresses_in_profit_percentil_4y")),
            ("Direcciones en pérdida", j(_sg(o.get("oc_addresses_in_loss_1d_pct"), 2, "% en el día"), pc("oc_addresses_in_loss_percentil_4y"))),
            ("Oferta muy líquida", j(_n(o.get("oc_highly_liquid_supply"), 0, " BTC"), pc("oc_highly_liquid_percentil_4y"))),
            ("Direcciones que depositan / retiran en exchanges", _n(o.get("oc_exchange_deposit_addresses")) and f"{_n(o.get('oc_exchange_deposit_addresses'))} / {_n(o.get('oc_exchange_withdrawal_addresses')) or '—'}"),
        ])
    return L


def _inusuales_ia(data):
    """Ventana MOV: series oficiales con z fuerte y símbolos que se movieron más que en sus sesiones previas."""
    L = []
    fz = sorted((x for x in (data.get("fred") or {}).get("series") or [] if isinstance(x.get("z"), (int, float)) and abs(x["z"]) >= 1.5), key=lambda x: -abs(x["z"]))
    if fz:
        L += ["Series oficiales con el movimiento más fuerte frente a lo habitual (z): " + "; ".join(f"{x['desc']} {fmt(x['z'], 1)} ({ddmm(x['fecha_obs'])})" for x in fz) + ".", ""]
    hs, rs = (data.get("hist") or {}).get("sym") or {}, []
    for s in (data.get("metricas") or {}).get("simbolos") or []:
        c = [float(v) if isinstance(v, (int, float)) else None for v in hs.get(s["sym"]) or []]
        d = [(b / a - 1) * 100 if a and b is not None else None for a, b in zip(c, c[1:])]
        pv = [abs(x) for x in d[:-1] if x is not None]
        if not d or d[-1] is None or len(pv) < 10:
            continue
        p = int(sum(x < abs(d[-1]) for x in pv) / len(pv) * 100 + .5)
        if p >= 85:
            rs.append((p, abs(d[-1]), s["sym"], d[-1], len(pv)))
    rs.sort(key=lambda x: (-x[0], -x[1]))
    if rs:
        L += ["Símbolos de la watchlist con un movimiento inusual (percentil frente a sus sesiones anteriores): "
              + "; ".join(f"{s} {sg(v, 2)}, percentil {p} de {n} sesiones" for p, _, s, v, n in rs[:10]) + ".", ""]
    return L


def _fichas_ia(data):
    """Ventana DES: lo que la ficha de cada símbolo agrega a la watchlist."""
    S, ya = (data.get("metricas") or {}).get("simbolos") or [], {"Último", "Chg%", "Vol/Prom", "Tech", "MA", "Osc", "RSI (14)"}
    cols = []
    for g in ("pv", "tec", "risk"):
        for s in S:
            cols += [(g, k) for k in (s.get(g) or {}) if k not in ya and (g, k) not in cols]
    if not cols:
        return []
    L = ["## Fichas de los símbolos: volumen, indicadores y riesgo", "", "Formato numérico de TradingView. Los cierres de las últimas sesiones de cada símbolo están en el JSON (`hist.sym`, con fechas en `hist.fechas`).", "",
         "| Símbolo | " + " | ".join(k for _, k in cols) + " |", "|---|" + "---|" * len(cols)]
    L[-2] = L[-2][:-1] + "| Máximo de la ventana | Mínimo de la ventana |"
    L[-1] += "---|---|"
    H = data.get("hist") or {}
    ext = lambda s, g: (lambda p: f"{_n(g(p)[0], 2)} ({ddmm(g(p)[1])})" if p else "—")([(float(v), f) for v, f in zip((H.get("sym") or {}).get(s) or [], H.get("fechas") or []) if isinstance(v, (int, float))])
    for s in S:
        v = [str((s.get(g) or {}).get(k) or "—") for g, k in cols]
        if any(x != "—" for x in v):
            L.append(f"| {s['sym']} | " + " | ".join(v) + f" | {ext(s['sym'], max)} | {ext(s['sym'], min)} |")
    return L + [""]


def _fuentes_ia(data):
    """Ventana SRC y glosario de la página."""
    L = []
    if data.get("fuentes"):
        L += ["## Fuentes y frescura", "", "| Fuente | Estado | Fecha del dato | Nota |", "|---|---|---|---|"]
        L += [f"| {x['nombre']} | {x.get('estado') or '—'} | {ddmm(x['obs']) if re.match(r'\d{4}-\d\d-\d\d', str(x.get('obs') or '')) else '—'} | {x.get('nota') or '—'} |" for x in data["fuentes"]] + [""]
    glo = _js_objeto("GLO")
    if glo:
        L += ["## Glosario", ""] + [f"- **{k}:** {v}" for k, v in sorted(glo.items(), key=lambda e: e[0].lower())] + [""]
    return L


def _agenda_empresas_ia(data):
    """Agenda de resultados completa, con las empresas chicas."""
    A = [x for p in (data.get("resultados") or {}).get("agenda") or [] for x in p.get("filas") or []]
    P = [x for p in (data.get("resultados") or {}).get("publicados") or [] for x in p.get("filas") or []]
    v = lambda x: fmt(x, 2) if isinstance(x, (int, float)) else "—"
    if not A and not P:
        return []
    L = ["## Resultados y agenda de todas las empresas", "", "Ganancia por acción en dólares, según Nasdaq.", "",
         "| Fecha | Empresa | Símbolo | Valor de mercado | Publicado | Se esperaba | Hace un año |", "|---|---|---|---:|---:|---:|---:|"]
    L += [f"| {ddmm(x['fecha'])} | {x.get('empresa')} | {x.get('simbolos')} | {_usd(x.get('cap_usd')) or '—'} | {v(x.get('eps_publicado'))} | {v(x.get('eps_consenso'))} | {v(x.get('eps_anio_anterior'))} |" for x in P + A]
    return L + [""]


def _cripto_institucional(data):
    """ETF, CME, reservas y opciones (CoinGlass institucional) para la versión texto."""
    i = (data.get("cg_inst") or {}).get("kpi") or {}
    if not i:
        return []
    m = (data.get("cg_mercado") or {}).get("kpi") or {}
    L = ["## Cripto institucional", "", f"ETF spot de BTC (última fila publicada: {ddmm(str(m['etf_ultimo_dia'])) if m.get('etf_ultimo_dia') else '—'}):", ""]
    L += _lineas([
        ("Flujo diario", _sg(i.get("etf_flujo_diario_btc"), 0, " BTC") and
         f"{_sg(i.get('etf_flujo_diario_btc'), 0, ' BTC')} ({_usd(i.get('etf_flujo_diario_usd'), 2) or '—'})"),
        ("Activos netos", _usd(i.get("etf_net_assets_usd"), 2)),
        ("Flujo neto acumulado", _usd(i.get("etf_total_net_inflow_usd"), 2)),
        ("Volumen diario", _usd(i.get("etf_volumen_diario_usd"), 2)),
        ("IBIT", isinstance(i.get("etf_ibit_precio"), (int, float)) and f"US${fmt(i['etf_ibit_precio'], 2)} ({_sg(i.get('etf_ibit_24h_pct'), 2, '%') or '—'} 24 h), rotación {_n(i.get('etf_ibit_turnover_pct'), 2, '%') or '—'}" or None),
    ])
    au = sorted(((k, v) for k, v in (i.get("etf_aum_por_fondo") or {}).items() if isinstance(v, (int, float))), key=lambda e: -e[1])
    tot = sum(v for _, v in au)
    if au and tot:
        L += ["", "| Fondo | AUM | Participación |", "|---|---:|---:|"]
        L += [f"| {k} | {_usd(v, 2)} | {fmt(v / tot * 100, 1)}% |" for k, v in au]
        L += ["", f"Participación sobre {_usd(tot, 2)} en {len(au)} fondos."]
    if i.get("cot_fecha_dato"):
        L += ["", f"CME, posiciones COT de la CFTC (reporte semanal, dato del {ddmm(str(i['cot_fecha_dato']))}; en contratos, largos − cortos):", ""]
        L += _lineas([
            ("Fondos apalancados, neto", _sg(i.get("cot_levfunds_neto")) and f"{_sg(i.get('cot_levfunds_neto'))} (largos {_n(i.get('cot_levfunds_long')) or '—'}, cortos {_n(i.get('cot_levfunds_short')) or '—'})"),
            ("Gestores de activos, neto", _sg(i.get("cot_assetmgr_neto")) and f"{_sg(i.get('cot_assetmgr_neto'))} (largos {_n(i.get('cot_assetmgr_long')) or '—'}, cortos {_n(i.get('cot_assetmgr_short')) or '—'})"),
            ("Operadores en el reporte", _n(i.get("cot_traders_total"))),
            ("Interés abierto", _n(i.get("cot_oi_contratos")) and f"{_n(i.get('cot_oi_contratos'))} ({_sg(i.get('cot_oi_cambio')) or '—'} en la semana)"),
        ])
    filas = [(n, k) for n, k in (("Coinbase", "coinbase"), ("Binance", "binance")) if isinstance(i.get(f"bal_{k}_btc"), (int, float))]
    if filas:
        L += ["", "Reservas de BTC en exchanges" + (f" (total {_n(i.get('bal_total_btc'))} BTC)" if isinstance(i.get("bal_total_btc"), (int, float)) else "") + ":",
              "", "| Exchange | Saldo BTC | 24 h | 7 d | 30 d |", "|---|---:|---:|---:|---:|"]
        L += [f"| {n} | {_n(i.get(f'bal_{k}_btc'))} | {_sg(i.get(f'bal_{k}_24h')) or '—'} | {_sg(i.get(f'bal_{k}_7d')) or '—'} | {_sg(i.get(f'bal_{k}_30d')) or '—'} |"
              for n, k in filas]
    bp = sorted(((k, v) for k, v in (i.get("bal_por_exchange") or {}).items() if isinstance(v, (int, float))), key=lambda e: -e[1])
    if len(bp) > len(filas):
        L += ["", f"Saldo en BTC de los {len(bp)} exchanges con mayor reserva: " + " · ".join(f"{k} {_n(v)}" for k, v in bp)]
    if isinstance(i.get("opt_oi_call_pct"), (int, float)):
        L += ["", "Opciones BTC:", ""]
        L += _lineas([
            ("Interés abierto calls / puts", f"{fmt(i['opt_oi_call_pct'], 2)}% / {_n(i.get('opt_oi_put_pct'), 2, '%') or '—'} ({_n(i.get('opt_oi_calls_btc')) or '—'} / {_n(i.get('opt_oi_puts_btc')) or '—'} BTC)"),
            ("Volumen 24 h en calls", _n(i.get("opt_vol24h_call_pct"), 2, "%") and f"{_n(i.get('opt_vol24h_call_pct'), 2, '%')} ({_n(i.get('opt_vol24h_calls_btc')) or '—'} BTC)"),
            ("Contrato con mayor interés abierto", i.get("opt_strike_mayor_oi") and f"{_opt(i['opt_strike_mayor_oi'])} ({_n(i.get('opt_strike_mayor_oi_btc')) or '—'} BTC)"),
            ("Contrato con mayor volumen", i.get("opt_strike_mayor_vol") and f"{_opt(i['opt_strike_mayor_vol'])} ({_n(i.get('opt_strike_mayor_vol_btc')) or '—'} BTC)"),
        ])
    if isinstance(i.get("eth_etf_flujo_ultimo_dia_eth"), (int, float)) or isinstance(i.get("eth_etf_aum_total"), (int, float)):
        L += ["", f"ETF spot de ETH (última fila publicada {i.get('eth_etf_ultimo_dia') or 'n/d'}):", ""]
        if isinstance(i.get("eth_etf_flujo_ultimo_dia_eth"), (int, float)):
            L.append(f"- Flujo del día: {_sg(i['eth_etf_flujo_ultimo_dia_eth'], 0, ' ETH')}")
        if isinstance(i.get("eth_etf_aum_total"), (int, float)):
            L.append(f"- Activos totales: {_usd(i['eth_etf_aum_total'], 2)}")
        if isinstance(i.get("eth_etf_etha_precio"), (int, float)) or isinstance(i.get("eth_etf_etha_aum"), (int, float)):
            L.append(f"- ETHA: US${_n(i.get('eth_etf_etha_precio'), 2) or '—'} ({_sg(i.get('eth_etf_etha_24h_pct'), 2, '%') or '—'} 24 h), activos {_usd(i.get('eth_etf_etha_aum'), 2) or '—'}")
        if isinstance(i.get("eth_etf_dias_negativos_ultimos_10"), (int, float)):
            L.append(f"- Días con salidas en las últimas 10 ruedas: {int(i['eth_etf_dias_negativos_ultimos_10'])}")
        if i.get("eth_etf_fondo_mayor_salida") and isinstance(i.get("eth_etf_fondo_mayor_salida_eth"), (int, float)):
            L.append(f"- Mayor salida del día: {i['eth_etf_fondo_mayor_salida']} ({_sg(i['eth_etf_fondo_mayor_salida_eth'], 0, ' ETH')})")
    eq = [(n, k) for n, k in (("SPY", "spy"), ("QQQ", "qqq"), ("DIA", "dia"), ("IWM", "iwm"), ("NVDA", "nvda"), ("MU", "mu"), ("GOOGL", "googl"), ("SNDK", "sndk"))
          if isinstance(i.get(f"eq_{k}_pct"), (int, float))]
    if eq or isinstance(i.get("eq_breadth_up"), (int, float)):
        L += ["", "Renta variable según CoinGlass:", ""]
        L += [f"- {n}: {('US$' + fmt(i[f'eq_{k}_precio'], 2) + ' ') if isinstance(i.get(f'eq_{k}_precio'), (int, float)) else ''}({_sg(i[f'eq_{k}_pct'], 2, '%')})"
              + (f", perpetuo {_sg(i['eq_nvda_perp_pct'], 2, '%')}" if k == "nvda" and isinstance(i.get("eq_nvda_perp_pct"), (int, float)) else
                 f", después de hora {_sg(i['eq_nvda_afterhours_pct'], 2, '%')}" if k == "nvda" and isinstance(i.get("eq_nvda_afterhours_pct"), (int, float)) else "")
              for n, k in eq]
        if isinstance(i.get("eq_breadth_up"), (int, float)):
            L.append(f"- Acciones que suben / bajan: {_n(i['eq_breadth_up'])} / {_n(i.get('eq_breadth_down'))} (relación {_n(i.get('eq_breadth_ratio'), 2) or '—'})")
    L.append("")
    return L


_MES = {"JAN": "01", "FEB": "02", "MAR": "03", "APR": "04", "MAY": "05", "JUN": "06",
        "JUL": "07", "AUG": "08", "SEP": "09", "OCT": "10", "NOV": "11", "DEC": "12"}


def _opt(c):
    """'Deribit BTC-25DEC26-40000-P' → 'Put BTC US$40.000, vence 25/12/26 (Deribit)'."""
    m = re.match(r"^(\S+)\s+([A-Z]+)-(\d{1,2})([A-Z]{3})(\d{2})-(\d+)-([CP])$", str(c or ""))
    b = re.match(r"^(\S+)\s+([A-Z]+)-(\d{2})(\d{2})(\d{2})-(\d+)-([CP])$", str(c or ""))  # Binance: AAMMDD
    if b:
        return f"{'Put' if b[7] == 'P' else 'Call'} {b[2]} US${fmt(int(b[6]), 0)}, vence {b[5]}/{b[4]}/{b[3]} ({b[1]})"
    if not m:
        return str(c)
    return (f"{'Put' if m[7] == 'P' else 'Call'} {m[2]} US${fmt(int(m[6]), 0)}, "
            f"vence {m[3].zfill(2)}/{_MES.get(m[4], m[4])}/{m[5]} ({m[1]})")


def fmt(v, d=1):
    """Número en formato es-AR."""
    s = f"{abs(v):,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if v < 0 else "") + s


def sg(v, d=1, suf="%"):
    return ("+" if v > 0 else "") + fmt(v, d) + suf


def ddmm(f):
    return f"{f[8:10]}/{f[5:7]}"


def historia(root, corte, dias=45):
    """Series diarias a partir de todas las carpetas entrada/AAAA-MM-DD hasta el corte."""
    carpetas = []
    for c in sorted(glob.glob(os.path.join(root, "20??-??-??"))):
        f = fecha(os.path.basename(c))
        if f and corte - dt.timedelta(days=dias) <= f <= corte:
            carpetas.append((f.isoformat(), c))
    H = {"fechas": [f for f, _ in carpetas], "sym": {}, "cg": {}, "mri": [], "fci": [], "sem": []}
    CGK = ["btc_precio", "btc_24h_pct", "fear_greed", "btc_funding_pct", "oi_btc_total",
           "coinbase_premium_pct", "etf_ultimo_dia", "etf_flujo_ultimo_dia_btc"]
    LQK = ["liq_24h_total", "liq_24h_long_pct"]
    n = len(carpetas)
    for k in CGK + LQK:
        H["cg"][k] = [None] * n
    for i, (f, c) in enumerate(carpetas):
        p = buscar(c, "metricas_*.md")
        if p:
            try:
                for s in parse_metricas(p)["simbolos"]:
                    v = num(s.get("last"))
                    if v is not None:
                        H["sym"].setdefault(s["sym"], [None] * n)[i] = v
            except Exception:
                pass
        for pat, keys in (("coinglass-mercado_*.md", CGK), ("coinglass-liquidaciones_*.md", LQK)):
            p = buscar(c, pat)
            if p:
                try:
                    fm, _ = split_frontmatter(leer(p))
                    for k in keys:
                        v = fm.get(k)
                        H["cg"][k][i] = v.isoformat() if isinstance(v, (dt.date, dt.datetime)) else v
                except Exception:
                    pass
        p = buscar(c, "regimen-macro_*.md")
        r = regimen_kpi(leer(p)) if p else {}
        H["mri"].append(r.get("mri"))
        H["fci"].append(r.get("fci", {}).get("nivel") if r.get("fci") else None)
        p = buscar(c, "analisis_macro_*.md")
        sem = None
        if p:
            t = leer(p)
            sem = semaforo(seccion(t, r"§\s*0") or t)
        else:
            p = buscar(c, "lectura_*.md")
            if p:
                fm, _ = split_frontmatter(leer(p))
                if fm.get("semaforo") in SEM_COLOR.values():
                    sem = {"color": fm["semaforo"], "etiqueta": str(fm.get("etiqueta", "")), "vector": fm.get("vector")}
        H["sem"].append(sem)
    return H


def _extremos(fs, vs):
    pares = [(f, v) for f, v in zip(fs, vs) if isinstance(v, (int, float))]
    if len(pares) < 2:
        return None
    ini, fin = pares[0], pares[-1]
    mx = max(pares, key=lambda x: x[1])
    mn = min(pares, key=lambda x: x[1])
    return {"ini": ini, "fin": fin, "max": mx, "min": mn, "chg": (fin[1] / ini[1] - 1) * 100 if ini[1] else None}


# --- mercados de predicción (Kalshi + Polymarket) ---------------------------
PRED_NORM = ["cut50plus", "cut25", "hold", "hike25", "hike50plus"]


def _pv(o):
    """Probabilidad publicable de una opción: prob, prob_medio o '<1' como 0,5."""
    for k in ("prob", "prob_medio"):
        v = o.get(k)
        if isinstance(v, (int, float)):
            return float(v)
    return 0.5 if str(o.get("prob_texto") or "") == "<1" else None


def _pred_lim(corte):
    """Una captura de fin de semana pertenece al corte del viernes anterior."""
    d = corte + dt.timedelta(days=1)
    while d.weekday() >= 5:
        d += dt.timedelta(days=1)
    return d - dt.timedelta(days=1)


def _pred_leer(path):
    fm, _ = split_frontmatter(leer(path))
    if fm.get("doc") != "prediccion" or not fecha(fm.get("fecha")):
        return None
    return fm


def _pred_clave(fm):
    """Valores comparables día a día (para 'vs ayer' y la serie)."""
    v = fm.get("vista") or {}
    c = {"fed": {}, "rec": {}, "cpi": {}}
    for f in v.get("senda_fed") or []:
        r = str(f.get("reunion"))
        c["fed"][r] = {"k": f.get("kalshi") or {}, "p": f.get("polymarket") or {},
                       "ak": f.get("acumulada_kalshi_pb"), "ap": f.get("acumulada_polymarket_pb")}
    for r in v.get("recesion") or []:
        if isinstance(r.get("prob"), (int, float)):
            c["rec"][f'{r.get("anio")}_{str(r.get("fuente"))[:1]}'] = float(r["prob"])
    for x in ((v.get("distribuciones") or {}).get("cpi_yoy") or {}).get("rangos") or []:
        if isinstance(x.get("polymarket"), (int, float)):
            c["cpi"][str(x.get("lo") if x.get("lo") is not None else f'<={x.get("hi")}')] = float(x["polymarket"])
    return c


def _rn(v, d=1):
    return round(float(v), d) if isinstance(v, (int, float)) else None


MESES3 = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
OPCIONES = {"hike25": "suba de 25 pb", "hike50plus": "suba de 50 pb o más", "hold": "sin cambios", "cut25": "recorte de 25 pb",
            "cut50plus": "recorte de 50 pb o más", "si": "sí"}


def pred_nombre(b):
    """Nombre del mercado y de la opción en palabras, sin códigos internos."""
    m = re.match(r"^Fed (\d{4})-(\d{2})", b["mercado"])
    mercado = f"Fed {MESES3[int(m.group(2)) - 1]} {m.group(1)[2:]}" if m else b["mercado"]
    o = b["opcion"]
    m = re.match(r"^(>=|>|<=|<)(-?[\d.]+)$", o)
    if not m:
        return mercado, OPCIONES.get(o, o)
    v = float(m.group(2))
    if b["mercado"] == "Nóminas":
        cifra = f"{fmt(v / 1000, 0)} mil puestos" if v else "0 puestos"
    else:
        cifra = f"{fmt(v, 1)}%"
    return mercado, {">=": f"{cifra} o más", ">": f"más de {cifra}", "<=": f"{cifra} o menos", "<": f"menos de {cifra}"}[m.group(1)]


def fed_fin_anio(mercados):
    """Contratos sobre el techo del rango de la Fed a fin de un año, por plataforma.
    Devuelve {año: {"k"|"p": {"sobre": {nivel: prob. de quedar por encima}, "vol": US$}}}."""
    out = {}
    for m in mercados or []:
        cod = str(m.get("contrato") or "")
        k, p = re.match(r"kxfedfundsyear-(\d{2})jan01$", cod), re.match(r"what-will-the-fed-rate-be-at-the-end-of-(\d{4})$", cod)
        ops = [(o, _pv(o)) for o in m.get("opciones") or []]
        if k:
            anio, lado = 2000 + int(k.group(1)) - 1, "k"
            sobre = {float(o["umbral"]): v for o, v in ops if o.get("tipo") == "arriba" and v is not None}
        elif p:
            anio, lado = int(p.group(1)), "p"
            total = sum(v for _, v in ops if v is not None)
            if not total or any(v is None for _, v in ops):
                continue
            # cada opción es un nivel del techo; se normaliza porque la suma no da 100
            niv = [(float(o["umbral"] if "umbral" in o else o["hi"]), v / total * 100) for o, v in ops]
            sobre = {n: sum(v for q, v in niv if q > n) for n, _ in niv}
        else:
            continue
        if sobre:
            out.setdefault(anio, {})[lado] = {"sobre": sobre, "vol": m.get("volumen_usd")}
    return out


def rango_fed(mediana):
    """Rango objetivo cuyo punto medio, a un decimal, es la mediana publicada (4,6 → 4,50–4,75)."""
    piso = round((mediana - 0.125) * 4) / 4
    return (piso, piso + 0.25) if abs(piso + 0.125 - mediana) < 0.06 else None


def fed_vs_mercado(proy, fin):
    """Probabilidad de mercado de terminar por debajo, en, o por encima del rango mediano de la Fed."""
    for anio in sorted(fin or {}):
        med = (proy.get("medianas") or {}).get(str(anio))
        rg = rango_fed(med) if med is not None else None
        if not rg:
            continue
        r = {"anio": anio, "mediana": med, "rango": list(rg)}
        for lado, x in fin[anio].items():
            a, b = x["sobre"].get(rg[0]), x["sobre"].get(rg[1])
            if a is None or b is None or b > a:     # sin esos escalones, o precios incoherentes
                continue
            r[lado] = {"debajo": round(100 - a, 1), "en": round(a - b, 1), "encima": round(b, 1), "vol": x["vol"]}
        if "k" in r or "p" in r:
            return r
    return None


def curvas(H, corte):
    """Curvas de hoy, de hace una semana y de hace un mes con las sesiones guardadas."""
    out = {}
    for pais, syms, plazos in (("us", ["US03MY", "US06MY", "US02Y", "US10Y", "US30Y"], ["3M", "6M", "2Y", "10Y", "30Y"]),
                               ("jp", ["JP03MY", "JP10Y", "JP30Y", "JP40Y"], ["3Y", "10Y", "30Y", "40Y"])):
        filas = [(fecha(f), [(H["sym"].get(s) or [None] * len(H["fechas"]))[i] for s in syms]) for i, f in enumerate(H["fechas"])]
        filas = [(f, v) for f, v in filas if all(isinstance(x, (int, float)) for x in v)]
        if not filas or filas[-1][0] != corte:
            continue
        c = {"plazos": plazos, "hoy": filas[-1][1]}
        for clave, dias, margen in (("sem", 7, 4), ("mes", 30, 6)):
            meta = corte - dt.timedelta(days=dias)
            prev = [(f, v) for f, v in filas if meta - dt.timedelta(days=margen) <= f <= meta]
            if prev:
                f, v = prev[-1]
                c[clave] = {"fecha": f.isoformat(), "v": v, "pb": [round((a - b) * 100, 1) for a, b in zip(c["hoy"], v)]}
        out[pais] = c
    return out


def parse_prediccion(raiz, corte):
    """Captura más reciente (≤ corte o su fin de semana), la anterior y la serie de 10 días."""
    lim = _pred_lim(corte)
    archivos = glob.glob(os.path.join(raiz, "20??-??-??", "prediccion_*.md")) + \
        glob.glob(os.path.join(raiz, "archivo", "prediccion", "prediccion_*.md"))
    por_fecha = {}
    for p in archivos:
        try:
            fm = _pred_leer(p)
        except Exception:
            fm = None
        if not fm:
            continue
        f = fecha(fm["fecha"])
        if f > lim:
            continue
        prev = por_fecha.get(f)
        # a igual fecha manda la captura real sobre la reconstruida
        if prev is None or (prev.get("reconstruido") and not fm.get("reconstruido")):
            por_fecha[f] = fm
    if not por_fecha:
        return None
    fechas = sorted(por_fecha)
    act = por_fecha[fechas[-1]]
    ant = por_fecha[fechas[-2]] if len(fechas) > 1 else None
    v = act.get("vista") or {}
    ca, cb = _pred_clave(act), (_pred_clave(ant) if ant else None)

    senda = []
    for f in v.get("senda_fed") or []:
        r = str(f.get("reunion"))
        fila = {"reunion": r}
        for lado, kk in (("k", "kalshi"), ("p", "polymarket")):
            pr = f.get(kk) or {}
            fila[lado] = {n: _rn(pr.get(n)) for n in PRED_NORM}
            fila["d" + lado] = _rn(f.get(f"delta_{kk}_pb"))
            fila["a" + lado] = _rn(f.get(f"acumulada_{kk}_pb"))
            fila["parcial_" + lado] = bool(f.get(f"parcial_{kk}"))
            prev = (cb or {}).get("fed", {}).get(r)
            if prev:
                h, ph = pr.get("hike25"), prev[lado].get("hike25")
                fila["vs_" + lado] = {
                    "hike25": _rn(h - ph) if isinstance(h, (int, float)) and isinstance(ph, (int, float)) else None,
                    "acum": _rn(fila["a" + lado] - prev["a" + lado]) if fila["a" + lado] is not None and isinstance(prev["a" + lado], (int, float)) else None}
        senda.append(fila)

    dist = {}
    for clave, d in (v.get("distribuciones") or {}).items():
        filas = []
        for x in (d or {}).get("rangos") or []:
            filas.append({"lo": x.get("lo"), "hi": x.get("hi"),
                          "p": _rn(x.get("polymarket")), "k": _rn(x.get("kalshi")),
                          "pt": x.get("polymarket_texto"), "kt": x.get("kalshi_texto")})
        dist[clave] = {"kalshi_derivado": bool((d or {}).get("kalshi_derivado")), "rangos": filas}

    rec = []
    for r in v.get("recesion") or []:
        k = f'{r.get("anio")}_{str(r.get("fuente"))[:1]}'
        p = _rn(r.get("prob"))
        pv = (cb or {}).get("rec", {}).get(k)
        rec.append({"anio": r.get("anio"), "fuente": r.get("fuente"), "prob": p, "metodo": r.get("metodo"),
                    "criterio": r.get("criterio"), "vs": _rn(p - pv) if p is not None and pv is not None else None})

    def pts(lista):
        return [{"lo": x.get("lo"), "hi": x.get("hi"), "nivel": x.get("umbral"), "fuente": x.get("fuente"),
                 "prob": _rn(x.get("prob")), "texto": x.get("prob_texto")} for x in lista or []]
    btc = {k: pts((v.get("btc") or {}).get(k)) for k in ("fin_de_anio", "maximo", "minimo")}

    brechas = []
    for b in act.get("brechas") or []:
        vals = [b.get("prob_kalshi"), b.get("prob_polymarket")]
        if isinstance(b.get("brecha_pts"), (int, float)) and all(isinstance(x, (int, float)) and 0 <= x <= 100 for x in vals):
            brechas.append({"par": b.get("par"), "opcion": str(b.get("opcion")), "metodo": b.get("metodo"),
                            "k": _rn(b.get("prob_kalshi")), "p": _rn(b.get("prob_polymarket")),
                            "brecha": _rn(b.get("brecha_pts")), "criterio_distinto": bool(b.get("criterio_distinto")),
                            "normalizado": bool(b.get("normalizado"))})
    nombres = {"K4": "Tasa Fed a fin de año", "K5": "CPI interanual", "K6": "CPI núcleo interanual", "K7": "CPI mensual",
               "K8": "Nóminas", "K9": "Desempleo", "K11": "Recesión EE. UU. año en curso", "K12": "Recesión EE. UU. año siguiente"}
    for b in brechas:
        k = str(b["par"]).split("/")[0]
        if k in ("K1", "K2", "K3") and len(senda) >= int(k[1]):
            b["mercado"] = "Fed " + senda[int(k[1]) - 1]["reunion"]
        else:
            b["mercado"] = nombres.get(k, b["par"])
        b["mercado_txt"], b["opcion_txt"] = pred_nombre(b)
    brechas.sort(key=lambda b: -abs(b["brecha"]))

    serie = []
    for f in fechas[-10:]:
        c = _pred_clave(por_fecha[f])
        ult = c["fed"].get(sorted(c["fed"])[-1]) if c["fed"] else {}
        pri = c["fed"].get(sorted(c["fed"])[0]) if c["fed"] else {}
        serie.append({"fecha": f.isoformat(), "reconstruido": bool(por_fecha[f].get("reconstruido")),
                      "acum_k": _rn(ult.get("ak")), "acum_p": _rn(ult.get("ap")),
                      "prox_hike_k": _rn((pri.get("k") or {}).get("hike25")),
                      "prox_hike_p": _rn((pri.get("p") or {}).get("hike25")),
                      "rec_sig_p": next((val for kk, val in sorted(c["rec"].items(), reverse=True) if kk.endswith("_p")), None)})

    vol = {}
    for m in act.get("mercados") or []:
        if m.get("id") and isinstance(m.get("volumen_usd"), (int, float)):
            vol[m["id"]] = m["volumen_usd"]
    return {
        "fecha": fechas[-1].isoformat(),
        "captura_utc": act.get("captura_utc_inicio").isoformat() if isinstance(act.get("captura_utc_inicio"), dt.datetime) else act.get("captura_utc_inicio"),
        "reconstruido": bool(act.get("reconstruido")),
        "anterior": ({"fecha": fechas[-2].isoformat(), "reconstruido": bool(ant.get("reconstruido"))} if ant else None),
        "lecturas": {"kalshi": act.get("lecturas_kalshi_ok"), "polymarket": act.get("lecturas_polymarket_ok")},
        "senda_fed": senda, "distribuciones": dist, "recesion": rec, "btc": btc,
        "sp500": [{"lo": x.get("lo"), "hi": x.get("hi"), "prob": _rn(x.get("prob")), "texto": x.get("prob_texto")} for x in v.get("sp500") or []],
        "brechas": brechas[:14], "brecha_max": _rn((act.get("derivados") or {}).get("brecha_max_abs_pts")),
        "anomalias": len(act.get("anomalias") or []),
        "serie": serie, "volumen": vol, "fed_fin_anio": fed_fin_anio(act.get("mercados")),
        "fresh": frescura(fechas[-1].isoformat(), corte, 1),
    }


def parse_memoria(path):
    """Hilos y tesis públicos de memoria/memoria.md (solo resultados, sin métodos)."""
    if not os.path.exists(path):
        return None
    t = leer(path)
    out = {"hilos": [], "tesis": []}
    m = re.search(r"Último corte:\s*(\d{2}/\d{2}/\d{4})", t)
    out["corte"] = m.group(1) if m else None
    sec = lambda nombre: (re.search(r"## " + nombre + r"[^\n]*\n(.*?)(?=\n## |\Z)", t, re.S) or [None, ""])[1]
    for ln in sec("Hilos").splitlines():
        h = re.match(r"\s*(\d+)\.\s+\*\*(.+?)\*\*\s*·\s*([^·—]+?)(?:\s*·\s*([^—]+?))?\s*—\s*(.+)$", ln)
        if h:
            out["hilos"].append({"n": int(h.group(1)), "tema": h.group(2).strip(), "estado": h.group(3).strip(),
                                 "fecha": (h.group(4) or "").strip() or None, "texto": h.group(5).strip()})
    for ln in sec("Tesis").splitlines():
        s = re.match(r"\s*-\s+\*\*(?:(T\d+)\s*·\s*)?(.+?)\*\*\s*—\s*(.+)$", ln)
        if not s:
            continue
        cuerpo = s.group(3).strip()
        est, _, txt = cuerpo.partition(":")
        f = re.match(r"(.*?)\s+el\s+(\d{2}/\d{2})\s*$", est.strip())
        out["tesis"].append({"id": s.group(1), "titulo": s.group(2).strip(),
                             "estado": (f.group(1) if f else est).strip(), "fecha": f.group(2) if f else None,
                             "texto": txt.strip() if txt else ""})
    return out if (out["hilos"] or out["tesis"]) else None


def contexto_mes(H):
    """Narrativa factual del período, calculada; sin modelo de lenguaje."""
    fs = H["fechas"]
    if len(fs) < 3:
        return None
    fr = []
    S = H["sym"]

    def e(sym):
        return _extremos(fs, S.get(sym, []))

    # régimen
    mri = [(f, m) for f, m in zip(fs, H["mri"]) if m]
    if len(mri) >= 2:
        ult = mri[-1][1]["regimen"]
        cambio = None
        for j in range(len(mri) - 1, 0, -1):
            if mri[j - 1][1]["regimen"] != mri[j][1]["regimen"]:
                cambio = j
                break
        sc0, sc1 = mri[0][1].get("score"), mri[-1][1].get("score")
        scs = f" El score fue de {fmt(sc0)} a {fmt(sc1)}." if sc0 is not None and sc1 is not None else ""
        if cambio is not None:
            prev = mri[cambio - 1][1]["regimen"]
            fr.append({"t": "Régimen", "txt": f"El MRI pasó de {prev} a {ult} en la lectura del {ddmm(mri[cambio][0])} y lleva {len(mri) - cambio} sesiones así.{scs}"})
        else:
            fr.append({"t": "Régimen", "txt": f"El MRI se mantuvo en {ult} en las {len(mri)} lecturas del período.{scs}"})
    fci = [(f, v) for f, v in zip(fs, H["fci"]) if v is not None]
    if len(fci) >= 2:
        d = fci[-1][1] - fci[0][1]
        fr.append({"t": "Condiciones", "txt": f"El FCI fue de {fmt(fci[0][1], 2)} a {fmt(fci[-1][1], 2)}: condiciones financieras {'más tensas' if d < 0 else 'más laxas' if d > 0 else 'sin cambio'}."})
    sem = [s for s in H["sem"] if s]
    if sem:
        rojos = sum(1 for s in sem if s["color"] == "rojo")
        primero = next(f for f, s in zip(fs, H["sem"]) if s)
        fr.append({"t": "Semáforo", "txt": f"El semáforo del informe estuvo en rojo en {rojos} de {len(sem)} lecturas disponibles desde el {ddmm(primero)}."})
    # acciones
    eq = [(x, e(x)) for x in ("SPY", "QQQ", "IWM") if e(x)]
    if eq:
        txt = ", ".join(f"{x} {sg(v['chg'])}" for x, v in eq)
        spy = e("SPY")
        dd_txt = ""
        if spy:
            dd = (spy["fin"][1] / spy["max"][1] - 1) * 100
            dd_txt = f" SPY está {fmt(dd)}% bajo su máximo del período ({ddmm(spy['max'][0])})." if dd < -0.5 else " SPY cierra cerca de su máximo del período."
        fr.append({"t": "Acciones", "txt": f"En la ventana: {txt}.{dd_txt}"})
    # tasas y dólar
    partes = []
    for x, nom in (("US02Y", "2 años"), ("US10Y", "10 años")):
        v = e(x)
        if v:
            partes.append(f"el {nom} {sg((v['fin'][1] - v['ini'][1]) * 100, 0, ' pb')} hasta {fmt(v['fin'][1], 2)}%")
    for x in ("DXY", "USDJPY"):
        v = e(x)
        if v:
            partes.append(f"{x} {sg(v['chg'])}")
    if partes:
        fr.append({"t": "Tasas y dólar", "txt": "Rendimientos: " + "; ".join(partes) + "."})
    # commodities
    cm = [(nom, e(x)) for x, nom in (("XAUUSD", "oro"), ("CL1!", "WTI"), ("HG1!", "cobre")) if e(x)]
    if cm:
        txt = ", ".join(f"{n} {sg(v['chg'])}" for n, v in cm)
        fr.append({"t": "Materias primas", "txt": txt[0].upper() + txt[1:] + "."})
    v = e("VIX")
    if v:
        fr.append({"t": "Volatilidad", "txt": f"El VIX se movió entre {fmt(v['min'][1], 2)} ({ddmm(v['min'][0])}) y {fmt(v['max'][1], 2)} ({ddmm(v['max'][0])}); cierra en {fmt(v['fin'][1], 2)}."})
    # cripto
    cg = H["cg"]
    b = _extremos(fs, cg["btc_precio"]) or e("BTCUSDT")
    if b:
        t = f"BTC {sg(b['chg'])} en la ventana: de US${fmt(b['ini'][1], 0)} a US${fmt(b['fin'][1], 0)}, con máximo de US${fmt(b['max'][1], 0)} el {ddmm(b['max'][0])} y mínimo de US${fmt(b['min'][1], 0)} el {ddmm(b['min'][0])}."
        fg = [v for v in cg["fear_greed"] if isinstance(v, (int, float))]
        if fg:
            t += f" Miedo/codicia promedio {fmt(sum(fg) / len(fg), 0)}, mínimo {fmt(min(fg), 0)}."
        fr.append({"t": "Cripto", "txt": t})
    etf = {}
    for d, v in zip(cg["etf_ultimo_dia"], cg["etf_flujo_ultimo_dia_btc"]):
        if d and isinstance(v, (int, float)):
            etf[str(d)[:10]] = v
    if len(etf) >= 3:
        tot = sum(etf.values())
        neg = sum(1 for v in etf.values() if v < 0)
        fr.append({"t": "Flujos ETF", "txt": f"ETF de BTC: {sg(tot, 0, ' BTC')} netos en {len(etf)} días publicados; {neg} con salidas."})
    lq = [(v, p) for v, p in zip(cg["liq_24h_total"], cg["liq_24h_long_pct"]) if isinstance(v, (int, float))]
    if len(lq) >= 3:
        tot = sum(v for v, _ in lq)
        lp = [p for _, p in lq if isinstance(p, (int, float))]
        fr.append({"t": "Liquidaciones", "txt": f"Liquidaciones capturadas: US${fmt(tot / 1e9, 2)} B en {len(lq)} sesiones" + (f", {fmt(sum(lp) / len(lp), 0)}% de largos en promedio." if lp else ".")})
    # mayores movimientos
    excl = re.compile(r"^(US|JP)\d|/|^M2SL$|^CPC$")
    mov = []
    for sym, vs in S.items():
        if excl.search(sym):
            continue
        x = _extremos(fs, vs)
        if x and x["chg"] is not None and x["ini"][0] == fs[0]:
            mov.append((sym, round(x["chg"], 2)))
    mov.sort(key=lambda z: z[1])
    return {"desde": fs[0], "hasta": fs[-1], "n": len(fs), "frases": fr,
            "peores": mov[:5], "mejores": mov[-5:][::-1]}


# ----------------------------------------------------------------------- main
URL_SITIO = "https://ragnarok5155.github.io/war-room-terminal/"


def verif_eps(e):
    """Estado de reconciliación del EPS de un tercero contra el filing de la SEC.
    Vale para cualquier empresa: no hay casos escritos a mano."""
    sec, pub = e.get("eps_gaap_sec"), e.get("eps_publicado")
    if sec is None:
        return "sin confirmar (tercero)"
    if pub is not None and round(sec, 2) != round(pub, 2):
        return f"SEC difiere ({sec})"
    return "SEC coincide"


def _html_tablas_md(html):
    """Convierte encabezados h3 y tablas simples de HTML a markdown (versión para IA)."""
    out = []
    for m in re.finditer(r"<h3>(.*?)</h3>|<table>(.*?)</table>", html or "", re.S):
        if m.group(1):
            out += [f"### {re.sub(r'<[^>]+>', '', m.group(1)).strip()}", ""]
            continue
        filas = [[re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)]
                 for tr in re.findall(r"<tr>(.*?)</tr>", m.group(2), re.S)]
        filas = [[fmt(float(c), len(c.split(".")[1])) if re.fullmatch(r"-?\d+\.\d+", c) else c for c in f] for f in filas if f]
        if not filas:
            continue
        out.append("| " + " | ".join(filas[0]) + " |")
        out.append("|" + "---|" * len(filas[0]))
        out += ["| " + " | ".join(f) + " |" for f in filas[1:]]
        out.append("")
    return out


def _radar_ia(data):
    """Ventana RDR más los datos del radar que usan VOL y DER."""
    R = data.get("radar") or {}
    if not R:
        return []
    g = R.get("globales") or {}
    mc = R.get("miedo_codicia") or {}
    fg = [f"{(mc.get(k) or {}).get('valor')} ({n})" for k, n in (("coinmarketcap", "CoinMarketCap"), ("alternative_me", "alternative.me"))
          if isinstance((mc.get(k) or {}).get("valor"), (int, float))]
    rsi = R.get("rsi") or {}
    rsim = {r.get("simbolo"): r.get("rsi_4h") for r in rsi.get("por_moneda") or []}
    L = [f"## Cripto radar · top 20 (datos del {ddmm(R['fecha'])})" if R.get("fecha") else "## Cripto radar · top 20", ""]
    L += _lineas([
        ("Capitalización total", _usd(g.get("market_cap_total_usd"), 2)),
        ("Volumen 24 h", _usd(g.get("volumen_24h_usd"), 2)),
        ("Dominancia BTC / ETH", f"{fmt(g['dominancia_btc_pct'], 2)}% / {fmt(g['dominancia_eth_pct'], 2)}%"
         if isinstance(g.get("dominancia_btc_pct"), (int, float)) and isinstance(g.get("dominancia_eth_pct"), (int, float)) else None),
        ("Miedo/codicia", " · ".join(fg) if fg else None),
        ("Alt season", (R.get("altseason") or {}).get("valor") if isinstance(R.get("altseason"), dict) else None),
        ("RSI 4 h promedio", _n(rsi.get("promedio"), 1)),
    ])
    for s, x in (R.get("dvol") or {}).items():
        if isinstance(x.get("valor"), (int, float)):
            L.append(f"- DVOL {s}, volatilidad implícita: {fmt(x['valor'], 2)} (cierre previo {fmt(x['ultimo_cierre'], 2)})"
                     if isinstance(x.get("ultimo_cierre"), (int, float)) else f"- DVOL {s}, volatilidad implícita: {fmt(x['valor'], 2)}")
    for s, x in (R.get("largo_corto") or {}).items():
        if isinstance(x.get("ratio"), (int, float)):
            L.append(f"- Cuentas largas por corta {s} (OKX): {fmt(x['ratio'], 2)}"
                     + (f", hace 24 h {fmt(x['ratio_hace_24h'], 2)}" if isinstance(x.get("ratio_hace_24h"), (int, float)) else ""))
    for x in R.get("okx") or []:
        if isinstance(x.get("interes_abierto_usd"), (int, float)):
            L.append(f"- OKX {x.get('simbolo')}: interés abierto {_usd(x['interes_abierto_usd'], 2)}"
                     + (f", funding anualizado {fmt(x['funding_anualizado_pct'], 2)}%" if isinstance(x.get("funding_anualizado_pct"), (int, float)) else ""))
    top = R.get("top") or []
    if top:
        L += ["", "| # | Activo | Precio (USD) | 24 h | 7 d | 30 d | RSI 4 h | Capitalización |", "|---|---|---|---|---|---|---|---|"]
        for r in top:
            p = r.get("precio_usd")
            L.append(f"| {r.get('puesto')} | {r.get('simbolo')} ({r.get('nombre')}) | "
                     f"{fmt(p, 4 if isinstance(p, (int, float)) and p < 10 else 2) if isinstance(p, (int, float)) else '—'} | "
                     + " | ".join(sg(r[k], 2) if isinstance(r.get(k), (int, float)) else "—" for k in ("cambio_24h_pct", "cambio_7d_pct", "cambio_30d_pct"))
                     + f" | {fmt(rsim[r['simbolo']], 1) if isinstance(rsim.get(r.get('simbolo')), (int, float)) else '—'}"
                     f" | {_usd(r.get('market_cap_usd'), 2) or '—'} |")
    L.append("")
    return L


def _edgar_ia(data):
    """Ventana FIL: presentaciones SEC de los emisores seguidos."""
    E = data.get("edgar") or {}
    if not E:
        return []
    todas = (E.get("new") or []) + (E.get("recent") or [])
    L = ["## Presentaciones SEC EDGAR", ""]
    chk = f"Emisores revisados: {E['companies']}" if E.get("companies") else "Emisores revisados"
    L.append(chk + f" · presentaciones nuevas hoy: {len(E.get('new') or [])}.")
    if todas:
        L += ["", "| Prioridad | Ticker | Empresa | Formulario | Aviso | Presentado | Motivo | Documento |", "|" + "---|" * 8]
        it = _js_objeto("ITEM")
        for r in todas:
            L.append(f"| {r.get('priority') or '—'} | {r.get('ticker') or '—'} | {r.get('name') or '—'} | {r.get('form') or '—'} | "
                     f"{', '.join(it[x] for x in re.split(r'[,; ]+', str(r.get('items') or '')) if x in it) or '—'} | "
                     f"{ddmm(r['filed']) if r.get('filed') else '—'} | {r.get('reason') or '—'} | {r.get('url') or '—'} |")
    else:
        L.append("Sin presentaciones en la ventana.")
    L.append("")
    return L


def _kf_ia(data):
    """Ventana FAC: factores de Kenneth French."""
    K = data.get("kf") or {}
    if not K:
        return []
    L = ["## Factores · Ken French (retornos mensuales en %)", ""]
    lm = K.get("latest_month") or {}
    L.append(f"Último mes publicado: {lm.get('ff5') or lm.get('ff3') or '—'} · integridad {K.get('integrity') or '—'}. "
             "Fuente: biblioteca de Kenneth French (Dartmouth).")
    L.append("")
    L += _html_tablas_md(K.get("html"))
    return L


# Muchos lectores de IA cortan los textos largos: lo que explica el día va primero y las tablas extensas, al final.
ORDEN_IA = ("Lectura del día", "¿Qué tan raro", "Evolución de 12 meses", "Cotizaciones", "Hilos y tesis", "Contexto del mes", "Agenda",
            "Series oficiales (FRED)", "De dónde viene la inflación", "Curvas", "Mediana de tasa", "Mercados de predicción",
            "Publicaciones macro", "Cripto", "Flujos diarios", "Tráfico", "Resultados de empresas grandes", "Presentaciones SEC", "Lista X curada")
FINAL_IA = ("Trader", "Watchlist", "Fichas", "Resultados y agenda", "Resultados empresariales", "Factores", "Eventos vinculados", "Historial de publicaciones",
            "Versiones observadas", "Fuentes y frescura", "Glosario", "Informe anual", "Informe semestral")


def _ordenar_ia(txt):
    """Ordena las secciones (##) y agrega un índice. Una sección que no figura en las listas va al medio."""
    cab, *sec = re.split(r"(?m)^(?=## )", txt)

    def clave(s):
        tit = s[3:].split("\n", 1)[0]
        for i, k in enumerate(ORDEN_IA):
            if tit.startswith(k):
                return i
        for i, k in enumerate(FINAL_IA):
            if tit.startswith(k):
                return 100 + i
        return 50
    sec = sorted((s.strip() for s in sec), key=clave)
    ind = "; ".join(s[3:].split("\n", 1)[0].strip() for s in sec)
    return cab.strip() + "\n\n**Secciones, de lo esencial al detalle:** " + ind + ".\n\n" + "\n\n".join(sec)


def _regimen_ia(data):
    """Historia del semáforo, régimen y condiciones financieras, arriba de todo."""
    L, T = [], (data.get("doce") or {}).get("sem") or []
    if len(T) > 1:
        n = lambda a, b: (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days + 1
        u = T[-1]
        L += [f"En {u[2]} desde el {ddmm(u[0])} ({n(u[0], u[1])} días). Desde la primera lectura, el {ddmm(T[0][0])}/{T[0][0][:4]}, estuvo en {u[2]} "
              f"{sum(n(a, b) for a, b, c in T if c == u[2])} de {n(T[0][0], u[1])} días. Tramos: "
              + "; ".join(f"{c} {ddmm(a)}" + (f" a {ddmm(b)}" if a != b else "") for a, b, c in T) + ".", ""]
    reg = data.get("regimen") or {}
    mri, fci = reg.get("mri") or {}, reg.get("fci") or {}
    if mri:
        L += [f"**Régimen macro (MRI, indicador propio):** {mri.get('regimen')} · score {fmt(mri.get('score'))}. Negativo: la economía pierde fuerza.", ""]
    if fci.get("nivel") is not None:
        L += [f"**Condiciones financieras (FCI, indicador propio):** {fmt(fci['nivel'], 2)} {fci.get('dir', '')} (dato del {ddmm(fci['data_as_of']) if fci.get('data_as_of') else '—'}). "
              "Cuando baja, conseguir dinero es más difícil o más caro.", ""]
    return L


def _doce_ia(data):
    """Frecuencia del movimiento del día, evolución de 12 meses e hitos."""
    L, raros = [], (data.get("doce") or {}).get("raros") or []
    if raros:
        L += ["## ¿Qué tan raro fue el día?", "", "Días de los últimos 12 meses, contando hoy, con un movimiento igual o mayor en el mismo sentido. Del más raro al más común:", ""]
        L += [f"- {r['n']}: {sg(r['h'], 0, ' pb') if r['pb'] else sg(r['h'], 2)} · {r['veces']} de {r['dias']} días"
              + (f", 1 de cada {int(r['dias'] / r['veces'] + .5)}" if r["veces"] > 1 else ", el mayor del período") for r in raros] + [""]
        L += _inusuales_ia(data)
    vv = data.get("vivo") or {}
    if vv.get("series"):
        L += ["## Evolución de 12 meses", "", "| Serie | Último | Fecha | Cambio en 12 meses | Mínimo | Máximo | Media de 12 meses |", "|---|---|---|---|---|---|---|"]
        for s in vv["series"].values():
            u, mn, mx = s["d"][-1], min(s["d"], key=lambda x: x[1]), max(s["d"], key=lambda x: x[1])
            ch = sg((u[1] - s["b"]) * 100, 0, " pb") if s.get("pb") else sg((u[1] / s["b"] - 1) * 100, 1)
            L.append(f"| {s['n']} | {_n(u[1], s['dec'])} | {ddmm(u[0])} | {ch} | {_n(mn[1], s['dec'])} ({ddmm(mn[0])}) | {_n(mx[1], s['dec'])} ({ddmm(mx[0])}) | {_n(u[2], s['dec'])} |")
        if vv.get("hitos"):
            L += ["", "Hechos que movieron el período:"] + [f"- {ddmm(h['f'])}/{h['f'][:4]} · **{h['t']}.** {h['x']}." for h in vv["hitos"]]
        L.append("")
    return L


def _grandes_ia(data):
    """Resultados y agenda de empresas de US$10.000 millones o más, o que están en la watchlist."""
    R = data.get("resultados") or {}
    if not R:
        return []
    wl = {s["sym"] for s in (data.get("metricas") or {}).get("simbolos") or []}
    gr = lambda k: [x for p in R.get(k) or [] for x in p.get("filas") or [] if (x.get("cap_usd") or 0) >= 1e10 or x.get("simbolos") in wl]
    v = lambda x: fmt(x, 2) if isinstance(x, (int, float)) else "—"
    L = ["## Resultados de empresas grandes", "", "Valen US$10.000 millones o más, o están en la watchlist. Ganancia por acción en dólares.", ""]
    pu, ag = gr("publicados"), gr("agenda")
    L += [f"- {ddmm(x['fecha'])} · publicó {x['empresa']} ({x['simbolos']}): {v(x.get('eps_publicado'))}, se esperaba {v(x.get('eps_consenso'))}." for x in pu] or ["- Ninguna publicó entre ayer y hoy."]
    L += [f"- {ddmm(x['fecha'])} · publica {x['empresa']} ({x['simbolos']}): se espera {v(x.get('eps_consenso'))}; hace un año, {v(x.get('eps_anio_anterior'))}." for x in ag] or ["- Ninguna tiene fecha en los próximos días."]
    return L + [""]


def _etf_ia(data):
    """Flujo neto de los ETF de Bitcoin por rueda, con las sesiones guardadas."""
    cg, d = (data.get("hist") or {}).get("cg") or {}, {}
    for f, v in zip(cg.get("etf_ultimo_dia") or [], cg.get("etf_flujo_ultimo_dia_btc") or []):
        if f and isinstance(v, (int, float)):
            d[str(f)[:10]] = v
    if len(d) < 3:
        return []
    fs = sorted(d)
    return ["## Flujos diarios de los ETF de Bitcoin (en BTC)", "",
            f"Desde el {ddmm(fs[0])}: neto de {sg(sum(d.values()), 0, '')} BTC en {len(fs)} ruedas. Últimas 5 ruedas: {sg(sum(d[f] for f in fs[-5:]), 0, '')} BTC.", "",
            "; ".join(f"{ddmm(f)} {sg(d[f], 0, '')}" for f in fs) + ".", ""]


def texto_ia(data, lectura_md, x_md, extra=""):
    """Versión en texto plano del corte, para que una IA pueda leer el link."""
    m = data["meta"]; inf = data.get("informe") or {}; sem = inf.get("semaforo") or {}
    c = dt.date.fromisoformat(m["corte"]).strftime("%d/%m/%Y")
    L = [f"# WAR ROOM TERMINAL · corte {c}", "",
         "Terminal diario de mercados financieros (macro, crédito, tasas, acciones y cripto), en español. "
         "Este texto es la versión para lectura por IA de la página publicada. Las cifras son del corte indicado; "
         "algunas series oficiales llegan con días de rezago y se marca su fecha. No es asesoramiento financiero.", ""]
    if sem:
        col = (sem.get("color") or "").capitalize()
        L += [f"**Semáforo de régimen:** {(col + ' · ') if col else ''}{sem.get('etiqueta','')} {sem.get('vector') or ''}".rstrip(), ""]
    L += _regimen_ia(data)
    L += _doce_ia(data)
    tape = (data.get("metricas") or {}).get("tape") or []
    if tape:
        L += ["## Cotizaciones del cierre", "", "| Símbolo | Último | Var. % |", "|---|---|---|"]
        L += [f"| {t['sym']} | {t['last']} | {sg(t.get('chg'), 2)} |" for t in tape]
        L.append("")
    met = data.get("metricas") or {}
    if met.get("simbolos"):
        RT = {"strong buy": "Compra fuerte", "buy": "Compra", "neutral": "Neutral", "sell": "Venta", "strong sell": "Venta fuerte"}
        rt = lambda v: RT.get(str(v or "").strip().lower(), str(v or "—").strip() or "—")
        L += [f"## Watchlist completa (TradingView · {len(met['simbolos'])} símbolos en {len(met.get('grupos') or [])} bloques)", "",
              "Calificación técnica de TradingView al cierre: «Técnico» resume medias móviles y osciladores; las dos columnas siguientes son cada componente. "
              "Es una señal de terceros, no una recomendación del terminal.", ""]
        acc = sorted(x["chg"] for x in met["simbolos"] if x["grupo"] in GRUPOS_ACCIONES and isinstance(x.get("chg"), (int, float)))
        if acc:
            mediana = (acc[(len(acc) - 1) // 2] + acc[len(acc) // 2]) / 2
            L += [f"Acciones y ETF de acciones de la lista en el día: suben {sum(v > 0 for v in acc)} de {len(acc)}, "
                  f"bajan {sum(v < 0 for v in acc)}; variación mediana {sg(mediana, 2)}. No mide la amplitud del mercado.", ""]
        orden = ["Compra fuerte", "Compra", "Neutral", "Venta", "Venta fuerte"]
        cuenta = {k: [] for k in orden}
        for x in met["simbolos"]:
            c = rt((x.get("tec") or {}).get("Tech"))
            if c in cuenta:
                cuenta[c].append(x["sym"])
        sin = len(met["simbolos"]) - sum(len(v) for v in cuenta.values())
        L.append("Resumen por calificación técnica: " + " · ".join(f"{k} {len(v)}" for k, v in cuenta.items()) + (f" · sin calificación {sin}" if sin else "") + ".")
        for k in ("Compra fuerte", "Compra"):
            if cuenta[k]:
                L.append(f"- {k}: " + ", ".join(cuenta[k]) + ".")
        L.append("")
        for g in met.get("grupos") or []:
            filas = [x for x in met["simbolos"] if x.get("grupo") == g]
            if not filas:
                continue
            L += [f"### {g}", "", "| Símbolo | Último | Día | 1 sem. | 1 mes | 3 meses | En el año | 1 año | Vol. / promedio | Técnico | Medias | Osciladores | RSI 14 |", "|---|" + "---|" * 12]
            for x in filas:
                t, pf = x.get("tec") or {}, x.get("perf") or {}
                L.append(f"| {x['sym']} | {re.sub(r'\s+[A-Z]+(\s*/\s*[A-Z]+)?$', '', str(x.get('last') or '—'))} | {sg(x['chg'], 2) if isinstance(x.get('chg'), (int, float)) else '—'} | "
                         + " | ".join(str(pf.get(k) or "—") for k in ("1S", "1M", "3M", "YTD", "1A")) + f" | {_n(x.get('volr'), 2, '×') or '—'} | "
                         f"{rt(t.get('Tech'))} | {rt(t.get('MA'))} | {rt(t.get('Osc'))} | {t.get('RSI (14)') or '—'} |")
            L.append("")
    td = data.get("trader") or {}
    if td.get("tablero"):
        co, ve = ([x for x in td["ideas"] if x["lado"] == k] for k in ("compra", "venta"))
        L += [f"## Trader · lectura técnica de {td.get('n') or len(td['tablero'])} acciones de EE. UU. ({ddmm(td['fecha'])})", "",
              ("" if td["validado"] else "**Indicador sin validar:** todavía no se midió si sus ideas ganan dinero. ")
              + "Mira solo precios: no usa datos macro ni sentimiento, así que sirve para contrastar y puede contradecir a la Lectura. "
              "No gobierna el semáforo. No es una recomendación de compra ni de venta.", "",
              f"- Ideas abiertas: {len(co)} de compra y {len(ve)} de venta" + (f"; {len(td['opuestas'])} acciones con ideas opuestas, sin veredicto" if td["opuestas"] else ""),
              f"- Tendencia diaria: {td['tend']['alcista']} alcistas, {td['tend']['bajista']} bajistas y {td['tend']['sin definir']} sin definir"]
        for k, n in (("sectores_compra", "Compra por sector"), ("sectores_venta", "Venta por sector")):
            if td.get(k):
                L.append(f"- {n}: {td[k]}")
        if td.get("vol_bajo"):
            L.append(f"- Volumen: {td['vol_bajo']} acciones operaron con volumen bajo, lo que les resta peso a las señales del día")
        L += ["", "| Acción | Idea | Tipo | Apareció | Precio | Se confirma en | Se descarta en | Ruedas que quedan | Estado | Lectura | Qué mirar |", "|---|---|---|---|---:|---:|---:|---:|---|---|---|"]
        L += [f"| {_accion(x)} | {x['lado']} | {x['tipo']} | {x['desde']}{' (hoy)' if x['hoy'] else ''} | {x['precio']} | {x['nc']} | {x['nd']} | {x.get('quedan') or '—'} | "
              f"{'confirmada' if x['conf'] else 'sin confirmar'} | {x['lectura']} | {x.get('mirar') or '—'} |" for x in co + ve]
        L.append("")
        L += [TRADER_NIVELES, ""]
        if td["leyenda"]:
            L += ["Qué significa cada lectura: " + "; ".join(f"**{a}**, {b}" for a, b in td["leyenda"]) + ".", ""]
        if td["opuestas"]:
            L += ["Ideas opuestas, sin veredicto: " + "; ".join(_accion(x) + "".join(f", {l['lado']} ({l['tipo']}): se confirma en {l['nc'] or '—'}{' (ya confirmada)' if l['conf'] else ''} y se descarta en {l['nd'] or '—'}, quedan {l['quedan'] or '—'} ruedas" for l in x["lados"]) + (f", mirar {x['mirar'][0].lower() + x['mirar'][1:]}" if x.get("mirar") else "") for x in td["opuestas"]) + ".", ""]
        if td["cerradas"]:
            L += ["Ideas que se cerraron en el día: " + "; ".join(f"{_accion(x)}, {x['lado']} del {x['desde']}, {x['fin']}" for x in td["cerradas"]) + ".", ""]
        L += ["Tablero del Trader, de la más fuerte a la más débil frente al mercado en tres meses:", "",
              "| Acción | Precio | Día | Mes | Tendencia diaria | Tendencia de fondo | Contra el mercado, 3 meses (puntos) | Situación |", "|---|---:|---:|---:|---|---|---:|---|"]
        L += [f"| {_accion(x)} | " + " | ".join(str(x.get(k) or "—") for k in ("precio", "hoy", "mes", "dia", "fondo", "rel", "sit")) + " |" for x in td["tablero"]]
        L.append("")
    series = (data.get("fred") or {}).get("series") or []
    if series:
        ult = max((x.get("fecha_obs") or "" for x in series), default="")
        L += ["## Series oficiales (FRED)", "",
              f"FRED publica cada serie con uno o más días hábiles de rezago; la fecha es la de mercado del dato. Último dato disponible: {ddmm(ult) if ult else '—'}.", "",
              "Posición: 0 es el mínimo de 12 meses y 100 el máximo. Cambio: contra el dato anterior.", "",
              "| Serie | Nivel | Cambio | Fecha del dato | Mínimo 12 meses | Máximo 12 meses | Posición |", "|---|---|---|---|---|---|---:|"]
        rg = (data.get("doce") or {}).get("rangos") or {}
        for x in series:
            if x.get("nivel") is None:
                continue
            un = x.get("unidad")
            niv = lambda v: (fmt(v / 1000, 1) + " mil M" if un == "mm_usd" else fmt(v, 1) + " mil M" if un == "bn_usd"
                             else f"{fmt(v, 0 if un == 'pb' or abs(v) >= 10000 else 2)}{'%' if un == 'pct' else ' pb' if un == 'pb' else ''}")
            q = rg.get("BTC" if x["id"] == "CBBTCUSD" else x["id"])
            pos = (x["nivel"] - q["mn"]) / (q["mx"] - q["mn"]) * 100 if q and q["mx"] > q["mn"] else None
            cb = x.get("cambio")
            uni = {"pct": " pb", "pb": " pb", "precio": "%", "mm_usd": " mil M", "bn_usd": " mil M"}.get(un, "")
            dc = 0 if uni == " pb" else 1 if uni else 2
            L.append(f"| {x.get('desc')} | {niv(x['nivel'])} | {sg(round(cb, dc) + 0.0, dc, uni) if isinstance(cb, (int, float)) else '—'} | {ddmm(x['fecha_obs'])} | "
                     + (f"{niv(q['mn'])} ({ddmm(q['fmn'])}) | {niv(q['mx'])} ({ddmm(q['fmx'])}) | {max(0, min(100, round(pos)))} |" if pos is not None else "— | — | — |"))
        L.append("")
    macro = (data.get("macro_releases") or {}).get("eventos") or []
    if macro:
        L += ["## Publicaciones macroeconómicas recientes", "",
              "| Fecha BA | País | Evento | Publicado | Consenso | Anterior | Sorpresa | Consenso previo | Sorpresa previa | Veredicto | Verificación |",
              "|" + "---|" * 11]
        evt, evc = _js_objeto("EVT"), _js_objeto("EVC")
        for e in sorted(macro, key=lambda x: (x.get("fecha") or "", bool(x.get("consenso"))), reverse=True):
            val = e["sorpresa"]
            uni = e.get("unidad_sorpresa") or ""
            sorpresa = f"{val / {'K': 1e3, 'M': 1e6, 'B': 1e9}.get(uni, 1):+.4g} {uni}".strip() if val is not None else "—"
            orig = e.get("evento") or "—"
            nombre = _evento(orig, evt, evc)
            if nombre != orig:
                nombre += f" ({orig})"
            if e.get('variante'):
                nombre += f" ({e['variante']})"
            elif e.get('requiere_desambiguacion'):
                nombre += " (la fuente no aclara si es mensual o anual)"
            cotejo = "Cotejado con BLS" if e.get("verificacion") == "COTEJADO_BLS" else "Pendiente de fuente oficial"
            pre = e.get("sorpresa_prepublicacion")
            pretexto = f"{pre:+g} pp" if pre is not None else "-"
            L.append(f"| {e.get('hora_ba') or '-'} | {e.get('pais') or '—'} | {nombre} | "
                     f"{e.get('publicado') or '—'} | {e.get('consenso') or '—'} | {e.get('anterior') or '—'} | "
                     f"{sorpresa} | {e.get('consenso_prepublicacion') or '-'} | {pretexto} | "
                     f"{e.get('veredicto') or '—'}: {e.get('justificacion') or 'sin clasificación'} | {cotejo} |")
        L.append("")
    sv = (data.get("calendario") or {}).get("sin_valor") or []
    if sv:
        L += ["Se publicaron después y su valor todavía no está en este calendario: "
              + "; ".join(f"{x['evento']} ({ddmm(x['fecha_ny'])}, consenso {x.get('consenso') or '—'})" for x in sv) + ".", ""]
    verified = data.get("eventos_verificados") or {}
    if verified.get("eventos"):
        L += ["## Eventos vinculados y reacción observada", "",
              "Una reacción de precios no demuestra causalidad.", "",
              "| Fecha NY | Evento | Sorpresa | Z histórico | Revisiones oficiales | BTC 15m / 1h / 24h |",
              "|---|---|---:|---:|---|---|"]
        for e in verified.get("eventos", [])[-20:]:
            k = e.get("clave") or []
            btc = (e.get("reaccion_mercado") or {}).get("BTC") or {}
            changes = [f"{btc[h]['cambio']:+.2f}%" if btc.get(h) else "pendiente" for h in ("15m", "1h", "24h")]
            L.append(f"| {k[0] if k else '-'} | {k[2] if len(k)>2 else '-'} | "
                     f"{fmt(e['sorpresa']) if e.get('sorpresa') is not None else '-'} {e.get('unidad') or ''} | "
                     f"{fmt(e['z_sorpresa']) if e.get('z_sorpresa') is not None else '-'} "
                     f"(n={e.get('n_historial_previo', 0)}) | {len(e.get('revisiones_oficiales') or [])} "
                     f"({e.get('estado_revision') or 'pendiente'}) | {' / '.join(changes)} |")
        L.append("")
    historial_pub = (data.get("macro_releases") or {}).get("historial_observado") or []
    if historial_pub:
        L += ["## Historial de publicaciones observadas", "",
              "| Observado UTC | Fecha NY | Evento | Publicado | Anterior | Estado |",
              "|---|---|---|---|---|---|"]
        for h in historial_pub[-20:]:
            L.append(f"| {h.get('observado_utc') or '-'} | {h.get('fecha_ny') or '-'} | "
                     f"{h.get('pais') or '-'} · {h.get('evento') or '-'} | "
                     f"{h.get('publicado') or '-'} | {h.get('anterior') or '-'} | "
                     f"{h['estado_observacion']} |")
        L.append("")
    bls = (data.get("macro_releases") or {}).get("bls_observaciones") or []
    if bls:
        L += ["## Versiones observadas de series oficiales BLS", "",
              "Fuente primaria: BLS.", "",
              f"Última consulta exitosa: {data['macro_releases'].get('ultima_consulta_bls_utc') or '-'}.", "",
              "| Serie | Período | Valor | Estado | Observado UTC |",
              "|---|---|---:|---|---|"]
        ultimos = {}
        for b in bls:
            if b.get("periodo") >= ultimos.get(b.get("serie"), {}).get("periodo", ""):
                ultimos[b.get("serie")] = b
        for b in sorted(ultimos.values(), key=lambda x: x["serie"]):
            L.append(f"| {b['serie']} | {b['periodo']} | {b['valor']} | {b['estado']} | {b['observado_utc']} |")
        cambios = [b for b in bls if b.get("estado") == "Cambio oficial observado"]
        if cambios:
            L += ["", "### Cambios oficiales detectados", ""]
            for b in cambios[-20:]:
                L.append(f"- {b['serie']} {b['periodo']}: {b.get('valor_previo') or '—'} → {b['valor']} "
                         f"(observado {b['observado_utc']}).")
        L.append("")
    earnings = (data.get("earnings_intelligence") or {}).get("publicados") or []
    if earnings:
        L += ["## Resultados empresariales recientes", "",
              "| Fecha | Empresa | EPS Nasdaq | Consenso EPS | Sorpresa EPS | EPS GAAP SEC | Verificación | Ingresos SEC USD | Filing |",
              "|---|---|---|---|---|---|---|---|---|"]
        for e in earnings[:20]:
            L.append(f"| {e.get('fecha') or '—'} | {e.get('ticker') or '—'} | "
                     f"{e['eps_publicado'] if e.get('eps_publicado') is not None else '—'} | "
                     f"{e['eps_consenso'] if e.get('eps_consenso') is not None else '—'} | "
                     f"{str(e['eps_sorpresa_pct']) + '%' if e.get('eps_sorpresa_pct') is not None else '—'} | "
                      f"{e['eps_gaap_sec'] if e.get('eps_gaap_sec') is not None else '—'} | "
                      f"{verif_eps(e)} | "
                      f"{e['ingresos_publicados'] if e.get('ingresos_publicados') is not None else '—'} | "
                      f"{e.get('fuente_primaria_url') or 'Pendiente SEC'} |")
        L += ["",
              "El EPS, el consenso y la sorpresa vienen de un tercero. Mientras la columna "
              "Verificación no diga «SEC coincide», esas cifras no están reconciliadas con el "
              "filing de la empresa y no sostienen por sí solas que haya superado lo esperado.",
              ""]
    L += _grandes_ia(data)
    L += _edgar_ia(data)
    L += _kf_ia(data)
    k = {}
    for cg in ("cg_mercado", "cg_liq", "cg_flow"):
        k.update((data.get(cg) or {}).get("kpi") or {})
    if k:
        L += ["## Cripto", ""]
        filas = [("BTC (US$)", k.get("btc_precio")), ("BTC 24 h %", k.get("btc_24h_pct")),
                 ("Dominancia BTC %", k.get("btc_dominance_pct")), ("Miedo/codicia", k.get("fear_greed")),
                 ("Funding BTC %", k.get("btc_funding_pct")), ("Liquidaciones 24 h (US$)", k.get("liq_24h_total")),
                 ("Liquidaciones 24 h, % largos", k.get("liq_24h_long_pct")),
                 ]
        dec = {"BTC (US$)": 0, "Miedo/codicia": 0, "Funding BTC %": 4}
        def num_es(n, v):
            if isinstance(v, (int, float)) and abs(v) >= 1e6:
                return ("−" if v < 0 else "") + "US$" + fmt(abs(v) / 1e6, 1) + " M"
            return fmt(v, dec.get(n, 2)) if isinstance(v, (int, float)) else str(v)
        L += [f"- {n}: {num_es(n, v)}" for n, v in filas if v is not None]
        L += _cripto_extra(data)
        L += _cripto_detalle(data)
        L.append("")
    L += _cripto_institucional(data)
    L += _etf_ia(data)
    L += _radar_ia(data)
    cal = data.get("calendario") or {}
    if cal.get("proximos") or cal.get("feriados"):
        L += ["## Agenda próxima (hora de Buenos Aires)", ""]
        L += [f"- {e['cuando']} · {e['pais']} · {e['evento']} · importancia {e['importancia']} (consenso {e.get('consenso') or '—'}, anterior {e.get('anterior') or '—'})" for e in cal.get("proximos") or []]
        L += [f"- {ddmm(f)} · Feriado: la bolsa de Nueva York no abre" for f in cal.get("feriados") or []]
        L.append("")
    cv = data.get("curvas") or {}
    if cv:
        L += ["## Curvas de rendimientos: hoy, hace una semana y hace un mes", "",
              "| País | Plazo | Hoy % | Cambio 1 semana (pb) | Cambio 1 mes (pb) |", "|---|---|---:|---:|---:|"]
        for pais, c in cv.items():
            for i, pl in enumerate(c["plazos"]):
                L.append(f"| {'EE. UU.' if pais == 'us' else 'Japón'} | {pl} | {fmt(c['hoy'][i], 3)} | "
                         + " | ".join(sg(c[k]["pb"][i], 1, "") if c.get(k) else "—" for k in ("sem", "mes")) + " |")
        L.append("")
    ip = data.get("inflacion") or {}
    if ip:
        u = dict(zip(("mes",) + INFL, ip["filas"][-1]))
        NG = (("vivienda", "Vivienda"), ("otros_servicios", "Otros servicios"), ("alimentos", "Alimentos"), ("bienes", "Bienes"), ("energia", "Energía"))
        L += [f"## De dónde viene la inflación de EE. UU. (IPC, {u['mes'][5:]}/{u['mes'][:4]})", "",
              f"IPC de 12 meses: {_n(u['total'], 1)}%. Núcleo, sin alimentos ni energía: {_n(u['nucleo'], 1)}%. Las columnas de grupos son el aporte de cada uno en puntos y suman el total. "
              "Cálculo propio con índices y pesos oficiales de BLS. Octubre de 2025 y de 2026 no existen: BLS no relevó precios durante el cierre del gobierno.", "",
              "| Mes | Total % | Núcleo % | " + " | ".join(n for _, n in NG) + " |", "|---|---:|---:|" + "---:|" * len(NG)]
        for x in reversed(ip["filas"][-13:]):
            q = dict(zip(("mes",) + INFL, x))
            L.append(f"| {q['mes'][5:]}/{q['mes'][:4]} | {_n(q['total'], 1)} | {_n(q['nucleo'], 1) or '—'} | " + " | ".join(_n(round(q[k], 1) + 0.0, 1) for k, _ in NG) + " |")
        L.append("")
    es = data.get("estrechos") or {}
    if es:
        L += [f"## Tráfico por estrechos marítimos (semana al {ddmm(es['obs'])})", "",
              "Barcos por día, media de 7 días. Comparación contra la media de los 365 días previos y contra la misma semana de hace un año.", "",
              "| Estrecho | Barcos/día | vs 12 meses | vs hace un año | Petroleros/día | vs 12 meses |", "|---|---:|---:|---:|---:|---:|"]
        for x in es["filas"]:
            t, q = x.get("total") or {}, x.get("petroleros") or {}
            L.append(f"| {x['nombre']} | {_n(t.get('d7'), 1) or '—'} | " + " | ".join(sg(t[k], 1, "%") if isinstance(t.get(k), (int, float)) else "—" for k in ("vs_media", "vs_anio"))
                     + f" | {_n(q.get('d7'), 1) or '—'} | {sg(q['vs_media'], 1, '%') if isinstance(q.get('vs_media'), (int, float)) else '—'} |")
        L += ["", f"Fuente: {es['cita']}. Medias de elaboración propia. Cuenta barcos con señal AIS: los que la apagan no aparecen.", ""]
    fp = data.get("fed_proy") or {}
    if fp:
        p, an = fp["proyeccion"], fp.get("anterior") or {}
        L += [f"## Mediana de tasa de la Fed (proyección del {ddmm(p['fecha'])})", ""]
        L += [f"- Fin de {a}: {fmt(v, 1)}%" + (f" (anterior {fmt(an['medianas'][a], 1)}%)" if a in (an.get("medianas") or {}) else "") for a, v in p["medianas"].items()]
        L.append(f"- Largo plazo: {fmt(p['largo_plazo'], 1)}%" + (f" (anterior {fmt(an['largo_plazo'], 1)}%)" if an.get("largo_plazo") is not None else ""))
        fm_ = fp.get("mercado")
        if fm_:
            L.append(f"- El mercado frente al rango mediano de la Fed a fin de {fm_['anio']} ({fmt(fm_['rango'][0], 2)}–{fmt(fm_['rango'][1], 2)}%): " + "; ".join(
                f"{n}, por debajo {fmt(fm_[k]['debajo'], 0)}%, en el rango {fmt(fm_[k]['en'], 0)}%, por encima {fmt(fm_[k]['encima'], 0)}%" + (f" (volumen {fmt(fm_[k]['vol'] / 1000, 0)} mil dólares)" if fm_[k].get("vol") else "") for k, n in (("k", "Kalshi"), ("p", "Polymarket")) if k in fm_) + ".")
        L.append("")
    frases = (data.get("mes") or {}).get("frases") or []
    if frases:
        L += [f"## Contexto del mes ({data['mes'].get('n')} sesiones)", ""]
        L += [f"- **{f['t']}.** {f['txt']}" for f in frases]
        for k, n in (("peores", "Los que más bajaron"), ("mejores", "Los que más subieron")):
            if data["mes"].get(k):
                L.append(f"- **{n} de la watchlist en la ventana.** " + ", ".join(f"{s} {sg(v, 1)}" for s, v in data["mes"][k]) + ".")
        h_ = data.get("hist") or {}
        mr = [f"{ddmm(f)} {m['regimen']} {_n(m.get('score'), 1) or ''}".rstrip() for f, m in zip(h_.get("fechas") or [], h_.get("mri") or []) if m and m.get("regimen")]
        if mr:
            L.append("- **MRI por sesión.** " + "; ".join(mr) + ".")
        L.append("")
    mem = data.get("memoria") or {}
    if mem.get("tesis") or mem.get("hilos"):
        L += ["## Hilos y tesis en seguimiento", ""]
        L += [f"- Hilo **{h['tema']}** · {h['estado']}" + (f" · {h['fecha']}" if h.get("fecha") else "") + f" — {h['texto']}" for h in mem.get("hilos", [])]
        L += [f"- Tesis **{(s['id'] + ' · ') if s.get('id') else ''}{s['titulo']}** · {s['estado']}" + (f" el {s['fecha']}" if s.get("fecha") else "") + (f" — {s['texto']}" if s.get("texto") else "") for s in mem.get("tesis", [])]
        L += [""]
    pr = data.get("prediccion") or {}
    _pf = lambda v, d=1: fmt(v, d) if isinstance(v, (int, float)) else "n/d"
    _ps = lambda v, d=1, suf="": sg(v, d, suf) if isinstance(v, (int, float)) else "n/d"
    _pp = lambda v, d=0: fmt(v, d) + "%" if isinstance(v, (int, float)) else "n/d"

    def _rng(x, div=1, suf="%", d=1):
        f = lambda v: fmt(v / div, d)
        if x.get("lo") is None:
            return f"hasta {f(x['hi'])}{suf}"
        if x.get("hi") is None:
            return f"{f(x['lo'])}{suf} o más"
        return f"{f(x['lo'])}{suf}" if x["lo"] == x["hi"] else f"{f(x['lo'])}–{f(x['hi'])}{suf}"
    if pr.get("senda_fed"):
        ant = pr.get("anterior") or {}
        L += [f"## Mercados de predicción (Kalshi y Polymarket · captura {ddmm(pr['fecha'])}"
              + (" · reconstruida" if pr.get("reconstruido") else "") + ")", "",
              "Cada par de cifras es Kalshi / Polymarket. pb acumulados: movimiento esperado de la tasa sumado desde la próxima reunión (probabilidad × puntos básicos)."
              + (f" «vs anterior» compara con la captura del {ddmm(ant['fecha'])}" + (", reconstruida desde los gráficos de cada plataforma (precisión ±1-2 puntos)." if ant.get("reconstruido") else ".") if ant else ""), ""]
        ef = next((x["nivel"] for x in (data.get("fred") or {}).get("series") or [] if x["id"] == "EFFR"), None)
        if isinstance(ef, (int, float)):
            cam = []
            for f in pr["senda_fed"]:
                v = [x for x in (f.get("ak"), f.get("ap")) if isinstance(x, (int, float))]
                if v:
                    cam.append(f"{fmt(ef + sum(v) / len(v) / 100, 2)}% tras la reunión de {f['reunion'][5:7]}/{f['reunion'][:4]}")
            if cam:
                L += [f"Camino esperado de la tasa de la Fed (tasa efectiva de hoy más lo que esperan Kalshi y Polymarket, en promedio): {fmt(ef, 2)}% hoy; " + "; ".join(cam) + ".", ""]
        L.append("Senda de la Fed:")
        for f in pr["senda_fed"]:
            vs = ""
            if f.get("vs_k") or f.get("vs_p"):
                vs = (f" Vs anterior: suba de 25 pb {_ps((f.get('vs_k') or {}).get('hike25'), 1, ' pts')} / {_ps((f.get('vs_p') or {}).get('hike25'), 1, ' pts')};"
                      f" acumulado {_ps((f.get('vs_k') or {}).get('acum'), 1, ' pb')} / {_ps((f.get('vs_p') or {}).get('acum'), 1, ' pb')}.")
            L.append(f"- Reunión {f['reunion']}: suba de 25 pb {_pf(f['k'].get('hike25'), 0)}% / {_pf(f['p'].get('hike25'), 0)}%,"
                     f" sin cambios {_pf(f['k'].get('hold'), 0)}% / {_pf(f['p'].get('hold'), 0)}%,"
                     f" recorte de 25 pb {_pf(f['k'].get('cut25'), 1)}% / {_pf(f['p'].get('cut25'), 1)}%;"
                     f" pb acumulados {_pf(f.get('ak'))} / {_pf(f.get('ap'))}." + vs)
        ser = [x for x in pr.get("serie") or [] if isinstance(x.get("acum_k"), (int, float))]
        if len(ser) > 1:
            L.append("- Serie de pb acumulados hasta la última reunión (Kalshi): " + ", ".join(
                f"{ddmm(x['fecha'])} {_pf(x['acum_k'])}" + ("*" if x.get("reconstruido") else "") for x in ser) + ". * = reconstruido.")
        L.append("")
        DN = {"cpi_yoy": ("CPI interanual", 1, "%", 1), "cpi_core_yoy": ("CPI núcleo interanual", 1, "%", 1), "cpi_mom": ("CPI mensual", 1, "%", 1),
              "desempleo": ("Desempleo", 1, "%", 1), "nominas": ("Nóminas", 1000, " mil", 0)}
        dl = []
        for k, (nom, div, suf, d) in DN.items():
            rr = (pr.get("distribuciones") or {}).get(k, {}).get("rangos") or []
            rr = [x for x in rr if max([v for v in (x.get("k"), x.get("p")) if isinstance(v, (int, float))] or [0]) > 0]
            if rr:
                dl.append(f"- {nom}: " + "; ".join(f"{_rng(x, div, suf, d)} {_pp(x.get('k'))} / {_pp(x.get('p'))}" for x in rr) + ".")
        if dl:
            L += ["Próximo dato, probabilidad por resultado (en Kalshi se deriva de sus escalones «por encima de X»):"] + dl + [""]
        rs = [r for r in pr.get("recesion") or [] if r.get("prob") is not None]
        if rs:
            L.append("Recesión en EE. UU. (las plataformas usan reglas distintas):")
            L += [f"- {r['anio']}, {r['fuente']}: {_pf(r['prob'])}%" + (f" (vs anterior {_ps(r['vs'], 1, ' pts')})" if isinstance(r.get("vs"), (int, float)) else "")
                  + f". Regla: {r.get('criterio') or 'n/d'}." for r in rs]
            L.append("")
        bt = pr.get("btc") or {}
        fy = [x for x in bt.get("fin_de_anio") or [] if isinstance(x.get("prob"), (int, float)) and x["prob"] >= 1]
        mn = [x for x in bt.get("minimo") or [] if isinstance(x.get("prob"), (int, float))]
        sp = [x for x in pr.get("sp500") or [] if isinstance(x.get("prob"), (int, float)) and x["prob"] >= 1]
        if fy or mn or sp:
            L.append("Mercados (Kalshi, rangos con 1% o más):")
            if fy:
                L.append("- BTC al cierre del año: " + "; ".join(f"{_rng(x, 1000, ' mil US$', 0)} {_pf(x['prob'])}%" for x in fy) + ".")
            if mn:
                L.append("- BTC por debajo de, en algún momento del año: " + "; ".join(f"{fmt(x['nivel'] / 1000, 0)} mil US$ {_pf(x['prob'], 0)}%" for x in mn if isinstance(x.get("nivel"), (int, float))) + ".")
            if sp:
                L.append("- S&P 500 al cierre del año: " + "; ".join(f"{_rng(x, 1, '', 0)} {_pf(x['prob'], 0)}%" for x in sp) + ".")
            L.append("")
        top = (pr.get("brechas") or [])[:8]
        L.append("- Mayores brechas entre plataformas: " + ("; ".join(
            f"{b['mercado_txt']}, {b['opcion_txt']}: Kalshi {_pf(b['k'])}% / Polymarket {_pf(b['p'])}% ({_ps(b['brecha'], 1, ' pts')}"
            + (", reglas de resolución distintas" if b.get("criterio_distinto") else "") + ")" for b in top) if top else "ninguna") + ".")
        L += ["- Son probabilidades publicadas por cada plataforma, no pronósticos propios ni recomendaciones.", ""]
    if lectura_md:
        L += ["## Lectura del día", "", re.sub(r"(?m)^## ", "### ", lectura_md.strip()), ""]
    if x_md:
        x = re.sub(r"(?m)^# .*\n", "", x_md, count=1).strip()
        L += ["## Lista X curada (redes sociales, con contraste)", "", re.sub(r"(?m)^## ", "### ", x), ""]
    L += _agenda_empresas_ia(data) + _fichas_ia(data) + _fuentes_ia(data)
    L = _ordenar_ia("\n".join(L) + ("\n\n" + extra.strip() if extra else "")).split("\n")
    L += ["", "---", f"Página interactiva: {URL_SITIO} · Versión texto: {URL_SITIO}hoy.md · Generado {m['generado_utc']}"]
    # "USD" en lugar de "US$": muchos lectores de IA toman dos "$" como una fórmula matemática y pegan el texto
    return re.sub(r"US\$(?![\s\d−\-+])", "USD", re.sub(r"US\$\s?(?=[\d−\-+])", "USD ", "\n".join(L)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", help="carpeta entrada/AAAA-MM-DD (por defecto, la mas reciente)")
    ap.add_argument("--fred", default=os.path.join(ROOT, "_src/fred-arbitro"))
    ap.add_argument("--cripto", default=os.path.join(ROOT, "_src/cripto-radar"))
    ap.add_argument("--kf", default=os.path.join(ROOT, "_src/ken-french-arbitro"))
    ap.add_argument("--out", default=os.path.join(ROOT, "docs"))
    a = ap.parse_args()

    entrada = a.entrada or sorted(glob.glob(os.path.join(ROOT, "entrada/20??-??-??")))[-1]
    corte = fecha(os.path.basename(os.path.normpath(entrada)))
    if not corte:
        sys.exit(f"La carpeta de entrada debe llamarse AAAA-MM-DD: {entrada}")

    data = {"meta": {
        "producto": "WAR ROOM TERMINAL",
        "version": VERSION,
        "corte": corte.isoformat(),
        "generado_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
    }, "fuentes": []}

    def fuente(fid, nombre, tipo, archivo, fresh, nota=""):
        data["fuentes"].append({"id": fid, "nombre": nombre, "tipo": tipo, "nota": nota, **fresh})

    # --- manuales
    manual = {
        "metricas": ("metricas_*.md", "TradingView · watchlist"),
        "mercado": ("mercado_*.md", "Paneles · mercado"),
        "regimen": ("regimen-macro_*.md", "Paneles · régimen"),
        "riesgo": ("riesgo-credito_*.md", "Paneles · riesgo"),
        "cg_mercado": ("coinglass-mercado_*.md", "CoinGlass · mercado"),
        "cg_liq": ("coinglass-liquidaciones_*.md", "CoinGlass · liquidaciones"),
        "cg_flow": ("coinglass-orderflow_*.md", "CoinGlass · order flow"),
        "cg_onchain": ("coinglass-onchain_*.md", "CoinGlass · on-chain"),
        "cg_inst": ("coinglass-institucional_*.md", "CoinGlass · institucional"),
        "trader": ("trader_*.md", "Trader · acciones EE. UU."),
        "informe": ("analisis_macro_*.md", "War Room · informe"),
        "lectura": ("lectura_*.md", "War Room · lectura pública"),
        "x": ("x-curado_*.md", "Lista X · curada"),
    }
    for fid, (patron, nombre) in manual.items():
        p = buscar(entrada, patron)
        x_crudo = False
        if fid == "x" and not p:
            p = buscar(entrada, "x-analisis_*.docx") or buscar(entrada, "*An*lisis*.docx")
            x_crudo = bool(p)
        if not p:
            fuente(fid, nombre, "manual", None, {"estado": "FALTA", "obs": None, "rezago": None})
            continue
        try:
            if fid == "metricas":
                data[fid] = parse_metricas(p)
            elif fid == "regimen":
                data[fid] = parse_regimen(p)
            elif fid.startswith("cg_"):
                data[fid] = parse_coinglass(p)
            elif fid == "informe":
                data[fid] = parse_informe(p)
            elif fid == "trader":
                data[fid] = parse_trader(p)
            elif fid == "lectura":
                fm, cuerpo = split_frontmatter(leer(p))
                cuerpo = re.sub(r"^\s*# .*\n", "", cuerpo, count=1)
                data[fid] = {"html": md_html(limpiar(cuerpo)), "fm": fm, "md": limpiar(cuerpo)}
            elif fid in ("mercado", "riesgo"):
                data[fid] = {}  # solo se registra su frescura: el panel no se publica
            elif fid == "x":
                data[fid] = {"html": md_html(limpiar(leer(p))), "curado": not x_crudo, "md": limpiar(leer(p))}
            else:
                data[fid] = {}
            obs = corte.isoformat()
            if fid == "trader":
                obs = data[fid]["fecha"]
            if fid.startswith("cg_"):
                obs = data[fid]["kpi"].get("fecha") or obs
            fuente(fid, nombre, "manual", os.path.basename(p), frescura(obs, corte, 0),
                   "sin curar: falta x-curado" if fid == "x" and x_crudo else "")
        except Exception as e:  # un insumo roto no tumba el terminal
            fuente(fid, nombre, "manual", os.path.basename(p),
                   {"estado": "ERROR", "obs": None, "rezago": None}, f"{type(e).__name__}: {e}")

    # --- recolectores
    for fid, (fn, base, nombre) in {
        "repos_fred": (parse_fred, a.fred, None),
        "repos_cripto": (parse_cripto, a.cripto, None),
        "repos_kf": (parse_kf, a.kf, None),
        "repos_contexto": (parse_contexto, a.fred, None),
    }.items():
        if not os.path.isdir(base):
            continue
        data.update(fn(base, corte))

    for k, nombre, archivo in [
        ("fred", "FRED · 38 series", "fred-arbitro/estado/estado.json"),
        ("calendario", "Calendario económico", "fred-arbitro/estado/calendario.json"),
        ("resultados", "Resultados · Nasdaq", "fred-arbitro/estado/resultados.json"),
        ("edgar", "SEC EDGAR · 33 emisores", "edgar-arbitro/estado/ultimo.json"),
        ("radar", "Mercado cripto", "cripto-radar/datos/AAAA-MM-DD.json"),
        ("kf", "Ken French · factores", "ken-french-arbitro/estado/war_room.json"),
        ("fed_proy", "Fed · proyecciones (FRED)", "fred-arbitro/estado/fed_proyecciones.json"),
        ("estrechos", "IMF PortWatch · estrechos", "fred-arbitro/estado/estrechos.json"),
        ("inflacion", "BLS · inflación por grupo", "fred-arbitro/inflacion/aportes.csv"),
    ]:
        if k in data:
            fuente(k, nombre, "auto", archivo, data[k]["fresh"])
        else:
            fuente(k, nombre, "auto", archivo, {"estado": "FALTA", "obs": None, "rezago": None})

    # Contrato de publicaciones: los campos sin respaldo permanecen nulos.
    data["macro_releases"] = {
        "eventos": macro_releases(data.get("calendario"),
                                  ((data.get("regimen") or {}).get("mri") or {}).get("regimen")),
        "historial_observado": historial_observado(
            (data.get("calendario") or {}).get("publicaciones_observadas", [])),
        "bls_observaciones": (data.get("bls_historial") or {}).get("capturas", []),
        "ultima_consulta_bls_utc": (data.get("bls_historial") or {}).get("ultima_consulta_exitosa_utc"),
        "fresh": (data.get("calendario") or {}).get("fresh", {"estado": "FALTA"}),
    }
    data.pop("bls_historial", None)
    data["earnings_intelligence"] = {
        "publicados": earnings_intelligence(data.get("resultados"), data.get("earnings_sec")),
        "agenda": (data.get("resultados") or {}).get("agenda", []),
        "fresh": (data.get("resultados") or {}).get("fresh", {"estado": "FALTA"}),
        "sec_errores": (data.get("earnings_sec") or {}).get("errores", []),
        "sec_consulta_utc": (data.get("earnings_sec") or {}).get("generado_utc"),
    }
    data.pop("earnings_sec", None)

    lec = data.get("lectura") or {}
    if lec.get("html"):
        data.setdefault("informe", {})
        data["informe"]["lectura_html"] = lec["html"]
        data["informe"]["lectura_publica"] = True
        fm = lec.get("fm") or {}
        # sin informe del día, el semáforo puede venir del encabezado de la lectura
        # con lectura pública, el resumen y la postura salen SIEMPRE de ella (texto ya curado)
        r = seccion(lec["md"], r"Resumen")
        if r:
            data["informe"]["resumen_html"] = md_html(r.strip())
        v = seccion(lec["md"], r"Postura")
        if v:
            data["informe"]["veredicto_html"] = md_html(re.sub(r"\*No es asesoramiento financiero\.\*", "", v).strip())
        # semáforo: el color manda el informe; etiqueta y vector, el encabezado de la lectura
        if fm.get("semaforo") in SEM_COLOR.values():
            sem = data["informe"].get("semaforo") or {}
            data["informe"]["semaforo"] = {"color": sem.get("color") or fm["semaforo"],
                                           "etiqueta": str(fm.get("etiqueta") or sem.get("etiqueta") or fm["semaforo"]).strip(),
                                           "vector": fm.get("vector") or sem.get("vector")}
    lectura_md = lec.get("md") or ""
    data.pop("lectura", None)
    x_md = (data.get("x") or {}).pop("md", "")

    raiz = os.path.dirname(os.path.normpath(entrada))
    H = historia(raiz, corte)
    data["hist"] = H
    data["mes"] = contexto_mes(H)
    data["curvas"] = curvas(H, corte)
    data["memoria"] = parse_memoria(os.path.join(ROOT, "memoria", "memoria.md"))
    try:
        pr = parse_prediccion(raiz, corte)
    except Exception as e:  # un insumo roto no tumba el terminal
        pr = None
        fuente("prediccion", "Kalshi + Polymarket", "manual", None,
               {"estado": "ERROR", "obs": None, "rezago": None}, f"{type(e).__name__}: {e}")
    else:
        if pr:
            fin = pr.pop("fed_fin_anio")
            data["prediccion"] = pr
            if data.get("fed_proy"):
                data["fed_proy"]["mercado"] = fed_vs_mercado(data["fed_proy"]["proyeccion"], fin)
            fuente("prediccion", "Kalshi + Polymarket", "manual", None, pr["fresh"],
                   "reconstruido" if pr["reconstruido"] else "")
        else:
            fuente("prediccion", "Kalshi + Polymarket", "manual", None, {"estado": "FALTA", "obs": None, "rezago": None})

    data["anio"], anio_ia = anio.cargar(raiz, a.fred, split_frontmatter, md_html)
    if not data["anio"]:
        data.pop("anio")
    largo = historia(raiz, corte, 370)
    data["doce"] = doce.cargar(data, largo, a.fred, corte.isoformat())
    data["vivo"] = vivo.cargar(raiz, a.fred, largo, corte.isoformat())
    if not data["vivo"]:
        data.pop("vivo")

    os.makedirs(a.out, exist_ok=True)
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(a.out, "hoy.json"), "w", encoding="utf-8") as f:
        f.write(js)
    plantilla = leer(os.path.join(ROOT, "site/terminal.html"))
    html = plantilla.replace("/*__DATA__*/null", js.replace("</", "<\\/"))
    # versión para IA: texto oculto a la vista pero legible sin JavaScript
    ia = texto_ia(data, lectura_md, x_md, anio_ia)
    with open(os.path.join(a.out, "hoy.md"), "w", encoding="utf-8") as f:
        f.write(ia)
    with open(os.path.join(a.out, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(f"# WAR ROOM TERMINAL\n\n> Terminal diario de mercados financieros en español. Se actualiza cada día hábil.\n\n"
                f"- [Corte del día en texto]({URL_SITIO}hoy.md): va de lo esencial al detalle. Primero el semáforo y su historia, la lectura del día, qué tan raro fue cada movimiento, la evolución de 12 meses, cotizaciones, hilos y tesis, agenda, series oficiales con su rango de 12 meses, inflación por grupo, curvas, Fed y mercados de predicción. Después cripto, flujos de ETF, estrechos marítimos, empresas grandes, SEC EDGAR y la lista X curada. Al final las tablas largas: trader, watchlist completa, factores de Ken French, historiales e informes de 2026.\n"
                f"- [Datos del corte en JSON]({URL_SITIO}hoy.json): las mismas cifras, estructuradas. Claves útiles: `vivo.series` (12 series diarias de 12 meses: fecha, valor y media de un año), `doce.rangos` (mínimo y máximo de 12 meses de cada serie), `doce.raros` (frecuencia del movimiento del día), `doce.sem` (tramos del semáforo), `inflacion.filas` (mes, total, núcleo, vivienda, otros servicios, alimentos, bienes y energía), `fred.series` (series oficiales), `prediccion` (Kalshi y Polymarket).\n\n"
                f"Cómo citarlo: cada cifra con su fecha. Las series oficiales llegan con rezago. La lista X son publicaciones de redes, no datos confirmados. No es asesoramiento financiero.\n")
    bloque = ('<article id="ia-texto" aria-label="Versión en texto del corte" '
              'style="position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:normal;border:0">'
              + md_html(ia) + '</article>')
    html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<link rel="alternate" type="text/markdown" href="hoy.md">', 1)
    i = html.rfind("</body>")
    html = html[:i] + bloque + "\n" + html[i:] if i >= 0 else html + bloque
    with open(os.path.join(a.out, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    # archivo historico del dia
    os.makedirs(os.path.join(a.out, "archivo"), exist_ok=True)
    with open(os.path.join(a.out, "archivo", f"{corte.isoformat()}.html"), "w", encoding="utf-8") as f:
        f.write(html)

    # límite del archivo histórico: últimas 30 páginas
    viejos = sorted(glob.glob(os.path.join(a.out, "archivo", "20??-??-??.html")))[:-30]
    for v in viejos:
        os.remove(v)

    print(f"corte {corte} · {len(js)/1024:.0f} KB")
    for s in data["fuentes"]:
        print(f'  {s["estado"]:9} {s["tipo"]:6} {s["id"]:11} obs={s["obs"]} {s["nota"]}')


if __name__ == "__main__":
    main()
