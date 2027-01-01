"""Ventana EVO: los ultimos 12 meses de cada serie, hasta el corte. Se corre sola un dia por corte.

Usa la base diaria de fred-arbitro (que sigue sumando dias despues de 2026) y las series oficiales de hist/.
Las fuentes oficiales llegan con rezago: los dias que faltan hasta el corte se completan con el cierre de la
watchlist de esas ruedas, y el dato oficial los reemplaza en cuanto aparece.
"""
import csv, datetime as dt, json, os

from anio import CARPETA, SERIES

COLA = 10  # dias corridos que puede completar la watchlist detras de un dato oficial
MIN = 120
BTC_CORTE = "2026-12-04"
# serie -> (simbolo de la watchlist, encadenar por variacion)
SESION = {"SP500": ("SPY", True), "VIXCLS": ("VIX", False), "DGS2": ("US02Y", False), "DGS10": ("US10Y", False),
          "DGS30": ("US30Y", False), "DXY": ("DXY", False), "BTC": ("BTCUSDT", False), "ORO": ("XAUUSD", False)}


def _leer(p):
    d = {}
    if os.path.exists(p):
        with open(p, newline="", encoding="utf-8") as f:
            for x in csv.DictReader(f):
                try:
                    d.setdefault(x.get("serie") or "", {})[x["fecha"]] = float(x["valor"])
                except (TypeError, ValueError):
                    continue
    return d


def _json(p):
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def completar(d, ses, cadena):
    """Agrega las ruedas posteriores al ultimo dato oficial, si no pasaron mas de COLA dias."""
    if not d or not ses:
        return d
    ult = max(d)
    tope = (dt.date.fromisoformat(ult) + dt.timedelta(days=COLA)).isoformat()
    nuevos = {f: v for f, v in ses.items() if ult < f <= tope}
    if cadena:
        if not ses.get(ult):
            return d
        nuevos = {f: d[ult] * v / ses[ult] for f, v in nuevos.items()}
    return {**d, **nuevos}


def armar(d, corte):
    """(base, [[fecha, valor, media de 365 dias]]) de los 12 meses que terminan en el corte."""
    fin = dt.date.fromisoformat(corte)
    ini = (fin - dt.timedelta(days=365)).isoformat()
    p = sorted((dt.date.fromisoformat(f).toordinal(), f, v) for f, v in d.items() if f <= corte)
    filas = [[f, round(v, 3), round(sum(w := [z for o, _, z in p if t - 365 < o <= t]) / len(w), 3)]
             for t, f, v in p if f > ini]
    previos = [v for _, f, v in p if f <= ini]
    return (previos[-1], filas) if previos and len(filas) >= MIN else None


def cargar(raiz, fred, H, corte):
    base = _leer(os.path.join(fred, "base-2026/base_2026.csv"))
    if not base:
        return None
    c = _json(os.path.join(raiz, CARPETA, "pantalla.json")) or {}
    S = {}
    for k, (sid, nombre, corto, dec, pb, nota) in SERIES.items():
        d = {**base.get(sid, {})}
        if sid == "CBBTCUSD" and "BTCUSDT" in base:  # FRED quedo corrida un dia: desde ahi, cierre de Binance
            d = {**{f: v for f, v in d.items() if f < BTC_CORTE}, **{f: v for f, v in base["BTCUSDT"].items() if f >= BTC_CORTE}}
        if sid != "CBBTCUSD":
            d.update(_leer(os.path.join(fred, "hist", sid + ".csv")).get("", {}))
        ult = max(d, default="")
        d.update({f: float(v) for f, v in (c.get("cierres", {}).get(k) or {}).items() if f > ult})
        d.update({f: float(v) for f, v in (c.get("correcciones", {}).get(k) or {}).items()})
        d = {f: v for f, v in d.items() if f <= corte}
        if k in SESION:
            sym, cadena = SESION[k]
            d = completar(d, {f: v for f, v in zip(H["fechas"], H["sym"].get(sym) or []) if v is not None}, cadena)
        r = armar(d, corte)
        if not r:
            continue
        S[k] = {"n": nombre, "c": corto, "dec": dec, "b": r[0], "d": r[1], **({"pb": 1} if pb else {}), **({"nota": nota} if nota else {})}
    if not S:
        return None
    ini = (dt.date.fromisoformat(corte) - dt.timedelta(days=365)).isoformat()
    hitos = sorted((c.get("hitos") or []) + (_json(os.path.join(raiz, "hitos.json")) or []), key=lambda h: h["f"])
    return {"hasta": corte, "series": S, "hitos": [h for h in hitos if ini < h["f"] <= corte]}
