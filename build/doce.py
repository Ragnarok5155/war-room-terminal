"""Ultimos 12 meses: rango de cada dato clave, que tan raro fue el movimiento del dia y linea del semaforo.

Historia: series oficiales (fred-arbitro/hist) y las de la pantalla 2026. Lo que falta hasta el corte
se completa con las sesiones guardadas en entrada/. Si no hay historia suficiente, el dato no aparece.
"""
import csv, datetime as dt, os

MIN = 120  # dias minimos para mostrar una frecuencia
MIN_R, MIN_D = 40, 300  # un rango pide 40 datos repartidos en 300 dias (hay series semanales)
# clave: (nombre, serie de la pantalla 2026, csv oficial, simbolo de la watchlist, encadenar por variacion)
SERIES = {
    "SP500": ("S&P 500", "SP500", None, "SPY", True),
    "BTC": ("Bitcoin", "BTC", None, "BTCUSDT", False),
    "ORO": ("Oro", "ORO", None, "XAUUSD", False),
    "DXY": ("Dólar", "DXY", None, "DXY", False),
    "US10Y": ("Tesoro a 10 años", None, "DGS10", "US10Y", False),
    "VIX": ("VIX", None, "VIXCLS", "VIX", False),
    "VVIX": ("VVIX", None, "VVIX", "VVIX", False),
    "VXN": ("VXN", None, "VXNCLS", "VXN", False),
    "SKEW": ("SKEW", None, "SKEW", "SKEW", False),
    **{k: (k, None, k, None, False) for k in
       ("BAMLC0A0CM", "BAMLH0A1HYBB", "BAMLH0A2HYB", "BAMLH0A0HYM2", "BAMLH0A3HYC")},
}
# series del tablero oficial: punto de 12 meses en la ventana Macro
OFICIALES = ("DGS2", "DGS10", "DGS30", "T10Y2Y", "T10Y3M", "T10YIE", "THREEFYTP10", "DFF", "SOFR", "EFFR", "VIXCLS",
             "VXNCLS", "OVXCLS", "WALCL", "WTREGEN", "RRPONTSYD", "NFCI", "STLFSI4", "DCOILBRENTEU", "DCOILWTICO",
             "DTWEXBGS", "MORTGAGE30US", "NASDAQCOM", "JGB10", "JGB30", "JGB40")
SERIES.update({k: (k, None, k, None, False) for k in OFICIALES})
# derivadas: (serie a, serie b, factor)
RESTAS = {"CCC_BB": ("BAMLH0A3HYC", "BAMLH0A1HYBB", 100), "REAL10": ("DGS10", "T10YIE", 1),
          "BRENT_WTI": ("DCOILBRENTEU", "DCOILWTICO", 1)}
RAROS = ("SP500", "BTC", "ORO", "DXY", "US10Y", "VIX")
TASAS = {"US10Y"}  # el movimiento se mide en puntos basicos


def _csv(p):
    if not os.path.exists(p):
        return {}
    out = {}
    with open(p, newline="", encoding="utf-8") as f:
        for x in csv.DictReader(f):
            try:
                out[x["fecha"]] = float(x["valor"])
            except (TypeError, ValueError):
                continue
    return out


def _serie(k, anio, fred, H, corte):
    _, de_anio, archivo, sym, cadena = SERIES[k]
    d = {}
    if de_anio and anio:
        d = {f: v for f, v, *_ in (anio["series"].get(de_anio) or {}).get("d", [])}
    if archivo:
        d.update(_csv(os.path.join(fred, "hist", archivo + ".csv")))
    d = {f: v for f, v in d.items() if f <= corte}
    vs = H["sym"].get(sym) if sym else None
    if d and vs:
        ult = max(d)
        ses = {f: v for f, v in zip(H["fechas"], vs) if v is not None}
        if cadena:
            ancla = ses.get(ult)
            if ancla:
                d.update({f: d[ult] * v / ancla for f, v in ses.items() if f > ult})
        else:
            d.update({f: v for f, v in ses.items() if f > ult})
    desde = (dt.date.fromisoformat(corte) - dt.timedelta(days=365)).isoformat()
    return sorted((f, v) for f, v in d.items() if f >= desde)


def _rango(s):
    mn, mx = min(s, key=lambda x: x[1]), max(s, key=lambda x: x[1])
    return {"f": s[-1][0], "v": round(s[-1][1], 4), "mn": round(mn[1], 4), "fmn": mn[0],
            "mx": round(mx[1], 4), "fmx": mx[0], "n": len(s)}


def _alcanza(s):
    return len(s) >= MIN_R and (dt.date.fromisoformat(s[-1][0]) - dt.date.fromisoformat(s[0][0])).days >= MIN_D


def _raro(k, s, sy, corte):
    """Frecuencia del movimiento de hoy entre los dias de los ultimos 12 meses, contando hoy."""
    if not sy or not isinstance(sy.get("chg"), (int, float)) or sy["chg"] == 0:
        return None
    pb = k in TASAS
    mov = (lambda a, b: (b - a) * 100) if pb else (lambda a, b: (b / a - 1) * 100)
    previos = [mov(a[1], b[1]) for a, b in zip(s, s[1:]) if b[0] < corte]
    if len(previos) < MIN:
        return None
    hoy = sy["chg"]
    if pb:
        v = next((x for f, x in reversed(s) if f == corte), None)
        if v is None:
            return None
        hoy = v - v / (1 + hoy / 100)
        hoy *= 100
    r = previos + [hoy]
    veces = sum(x <= hoy for x in r) if hoy < 0 else sum(x >= hoy for x in r)
    tope = max(sorted(abs(x) for x in r)[int(len(r) * .97)], abs(hoy)) * 1.02
    N = 25
    bins = [0] * N
    idx = lambda x: min(N - 1, max(0, int((x + tope) / (2 * tope) * N)))
    for x in r:
        bins[idx(x)] += 1
    return {"k": k, "n": SERIES[k][0], "h": round(hoy, 2), "pb": int(pb), "veces": veces, "dias": len(r),
            "b": bins, "i": idx(hoy)}


def semaforo(anio, H):
    """Tramos [desde, hasta, color] desde la primera lectura. Un dia sin informe conserva el color anterior."""
    t = [list(x) for x in (anio or {}).get("semaforo", []) if x[2]]
    for f, x in zip(H["fechas"], H["sem"]):
        if not x or (t and f <= t[-1][1]):
            continue
        if t:
            t[-1][1] = (dt.date.fromisoformat(f) - dt.timedelta(days=1)).isoformat()
        if t and t[-1][2] == x["color"]:
            t[-1][1] = f
        else:
            t.append([f, f, x["color"]])
    return t


def cargar(data, H, fred, corte):
    anio = data.get("anio")
    sy = {s["sym"]: s for s in (data.get("metricas") or {}).get("simbolos", [])}
    S = {k: _serie(k, anio, fred, H, corte) for k in SERIES}
    for k, (a, b, m) in RESTAS.items():
        db = dict(S[b])
        S[k] = [(f, (v - db[f]) * m) for f, v in S[a] if f in db]
    # liquidez neta (miles de millones): balance semanal de la Fed menos TGA y repo inverso del mismo dia
    tga, rrp = dict(S["WTREGEN"]), dict(S["RRPONTSYD"])
    S["LIQ_NETA"] = [(f, v / 1000 - tga[f] / 1000 - rrp[f]) for f, v in S["WALCL"] if f in tga and f in rrp]
    rangos = {k: _rango(s) for k, s in S.items() if _alcanza(s)}
    raros = [r for r in (_raro(k, S[k], sy.get(SERIES[k][3]), corte) for k in RAROS) if r]
    raros.sort(key=lambda r: r["veces"] / r["dias"])
    return {"rangos": rangos, "raros": raros, "sem": semaforo(anio, H)}
