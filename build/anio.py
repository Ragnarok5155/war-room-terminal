"""Pantalla 2026: series diarias del anio, semaforo, hitos y los dos informes en su edicion publica.

Lee entrada/informes-2026/ (repo privado) y base-2026/ de fred-arbitro. Si falta la carpeta,
la base o los dos informes, devuelve None y la pantalla no aparece: el corte diario sigue igual.
"""
import csv, datetime as dt, json, os, re

CARPETA = "informes-2026"
INI, FIN = "2026-01-01", "2026-12-31"
# clave: (serie, nombre, corto, decimales, en puntos basicos, nota)
SERIES = {
    "SP500": ("SP500", "S&P 500", "S&P 500", 0, 0, None),
    "NASDAQCOM": ("NASDAQCOM", "Nasdaq Composite", "Nasdaq", 0, 0, None),
    "VIXCLS": ("VIXCLS", "VIX", "VIX", 1, 0, None),
    "HY": ("BAMLH0A0HYM2", "High yield, %", "HY", 2, 1, None),
    "CCC": ("BAMLH0A3HYC", "CCC y peor, %", "CCC", 2, 1, None),
    "DGS2": ("DGS2", "Tesoro 2 años, %", "2 años", 2, 1, None),
    "DGS10": ("DGS10", "Tesoro 10 años, %", "10 años", 2, 1, None),
    "DGS30": ("DGS30", "Tesoro 30 años, %", "30 años", 2, 1, None),
    "DXY": ("DXY_CALC", "Dólar, DXY", "DXY", 1, 0, "DXY calculado con tipos de cambio oficiales"),
    "WTI": ("DCOILWTICO", "WTI al contado, US$", "WTI", 1, 0, None),
    "BTC": ("CBBTCUSD", "Bitcoin, US$", "Bitcoin", 0, 0, None),
    "ORO": ("PAXG", "Oro, US$", "Oro", 0, 0, "Oro: precio de PAXG, token respaldado por una onza"),
}
# Secciones de cada edicion publica y su etiqueta en los botones.
INFORMES = {
    "anual": ("Informe anual 2026", [
        ("El año en una página", "Resumen"), ("Los cuatro trimestres", "Trimestres"),
        ("Activo por activo", "Activos"), ("Las fuerzas del año", "Fuerzas"),
        ("Primer semestre contra segundo", "1S y 2S"), ("Refugios y coberturas", "Refugios"),
        ("Perspectiva 2027", "2027"), ("Veredicto", "Veredicto")]),
    "semestral": ("Informe semestral, julio a diciembre", [
        ("El semestre en una página", "Resumen"), ("Boletín de junio", "Boletín"),
        ("Mes a mes", "Meses"), ("Semáforo", "Semáforo"), ("Tesis", "Tesis"), ("Planes", "Planes"),
        ("Pronóstico: enero a junio de 2027", "Pronóstico"), ("Veredicto", "Veredicto")]),
}


def _ord(s):
    return dt.date.fromisoformat(s).toordinal()


def series(ruta, cierres, correcciones):
    """Series de 2026 con su media de 365 dias. `cierres` solo agrega dias que la base no tiene;
    `correcciones` reemplaza un dato oficial que se comprobo corrido de fecha."""
    crudo = {}
    with open(ruta, newline="", encoding="utf-8") as f:
        for x in csv.DictReader(f):
            crudo.setdefault(x["serie"], {})[x["fecha"]] = float(x["valor"])
    out = {}
    for k, (sid, nombre, corto, dec, pb, nota) in SERIES.items():
        d = dict(crudo.get(sid, {}))
        ult = max(d, default="")
        d.update({a: float(v) for a, v in (cierres.get(k) or {}).items() if a > ult})
        d.update({a: float(v) for a, v in (correcciones.get(k) or {}).items()})
        previos = [a for a in d if a < INI]
        p = sorted((_ord(a), a, v) for a, v in d.items() if a <= FIN)
        if not previos or not any(a >= INI for a in d):
            continue
        filas = []
        for t, a, v in p:
            if a < INI:
                continue
            w = [z for o, _, z in p if t - 365 < o <= t]
            filas.append([a, round(v, 3), round(sum(w) / len(w), 3)])
        out[k] = {"n": nombre, "c": corto, "dec": dec, "b": d[max(previos)], "d": filas}
        if pb:
            out[k]["pb"] = 1
        if nota:
            out[k]["nota"] = nota
    return out


def cargar(raiz, fred, split_fm, md_html):
    """(bloque para hoy.json, texto para la version IA) o (None, '')."""
    dir_ = os.path.join(raiz, CARPETA)
    base = os.path.join(fred, "base-2026/base_2026.csv")
    cfg = os.path.join(dir_, "pantalla.json")
    if not (os.path.exists(base) and os.path.exists(cfg)):
        return None, ""
    with open(cfg, encoding="utf-8") as f:
        c = json.load(f)
    infs, ia = {}, []
    for k, (titulo, secs) in INFORMES.items():
        p = os.path.join(dir_, f"publico-{k}.md")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            fm, t = split_fm(f.read())
        t = re.sub(r"^\s*# .*\n", "", t, count=1).strip()
        prov = fm.get("estado") != "final"
        html = md_html(re.sub(r"\[([^\]\n]+)\](?!\()", r'<span class="prov">\1</span>', t))
        nota = '<p class="mute">Cierre provisorio. Lo subrayado se completa con el dato oficial.</p>' if prov else ""
        corto = dict(secs)
        tit = re.findall(r"^## (.+)$", t, re.M)
        infs[k] = {"t": titulo, "toc": [corto.get(x.strip(), x.strip()) for x in tit],
                   "html": f"<h1>{titulo}</h1>{nota}{html}"}
        ia.append(f"## {titulo}\n\n" + ("Cierre provisorio.\n\n" if prov else "") + re.sub(r"^## ", "### ", t, flags=re.M))
    S = series(base, c.get("cierres") or {}, c.get("correcciones") or {})
    if not infs or not S:
        return None, ""
    hasta = max(x["d"][-1][0] for x in S.values())
    return {"hasta": hasta, "series": S, "semaforo": c["semaforo"], "hitos": c["hitos"], "informes": infs}, "\n\n".join(ia)
