"""Publicaciones macro del día a partir de las capturas del calendario de Nasdaq.

Desde el 16/12/2026 la fuente entrega cada jornada con la fecha del día siguiente.
La fecha real no se supone: se mide en cada captura contra los horarios que
ForexFactory anunció antes de la publicación. Una captura sin referencia hereda el
corrimiento de la anterior; si las referencias se contradicen, no se publica.
"""
import datetime as dt
import glob
import html
import json
import os
import re
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
BA = dt.timezone(dt.timedelta(hours=-3))
PAISES = {"United States": ("EE. UU.", "USD"), "Euro Zone": ("Eurozona", "EUR"), "Germany": ("Alemania", "EUR"),
          "France": ("Francia", "EUR"), "Italy": ("Italia", "EUR"), "Spain": ("España", "EUR"), "Japan": ("Japón", "JPY")}
MONEDA = {"USD": "EE. UU.", "EUR": "Eurozona", "JPY": "Japón"}
SESIONES = 2          # jornadas publicadas que se muestran
RECIENTE = 5          # días hábiles que se conserva un evento con su reacción


def _txt(v):
    return re.sub(r"\s+", " ", html.unescape(v or "").replace("\xa0", " ")).strip()


def _tokens(t):
    t = re.sub(r"\b(m/m|y/y|q/q|flash|final|prelim|revised|french|german|italian|spanish)\b", " ", t.lower())
    t = t.replace("philly", "philadelphia")
    return set(re.findall(r"[a-z]{3,}", t))


def _parecido(a, b):
    a, b = _tokens(a), _tokens(b)
    return len(a & b) / len(a | b) if a and b else 0


def leer_capturas(base, corte):
    """{fecha del archivo: filas} de los días cercanos al corte."""
    out = {}
    for p in glob.glob(os.path.join(base, "respaldo/nasdaq/economicevents_*.json")):
        m = re.search(r"(\d{4}-\d{2}-\d{2})\.json$", p)
        try:
            d = dt.date.fromisoformat(m.group(1))
            if not corte - dt.timedelta(days=14) <= d <= corte + dt.timedelta(days=1):
                continue
            with open(p, encoding="utf-8-sig") as f:
                out[d] = ((json.load(f).get("data") or {}).get("rows")) or []
        except (AttributeError, ValueError, OSError):
            continue
    return out


def corrimientos(capturas, referencias):
    """{fecha del archivo: días a sumar para llegar a la fecha real} (None = no confiable)."""
    refs = []
    for r in referencias or []:
        if not str(r.get("fuente", "")).startswith("ForexFactory") or not r.get("momento_utc"):
            continue
        t = dt.datetime.fromisoformat(r["momento_utc"].replace("Z", "+00:00")).astimezone(NY)
        refs.append((t.date(), t.strftime("%H:%M"), r.get("pais"), r.get("evento") or ""))
    out, previo = {}, None
    for d in sorted(capturas):
        votos = set()
        for f in capturas[d]:
            pais = PAISES.get(f.get("country"))
            if not pais:
                continue
            for dia, hora, moneda, evento in refs:
                if (abs((dia - d).days) <= 1 and hora == (f.get("gmt") or "").strip() and moneda == pais[1]
                        and _parecido(evento, _txt(f.get("eventName"))) >= 0.6):
                    votos.add((dia - d).days)
        if len(votos) == 1:
            previo = out[d] = votos.pop()
        else:
            out[d] = None if votos else previo
    return out


def publicaciones(base, corte, referencias):
    """Devuelve (filas publicadas, salidas sin valor capturado, corrimientos)."""
    capturas = leer_capturas(base, corte)
    corr = corrimientos(capturas, referencias)
    dias = {}
    for d, filas in capturas.items():
        if corr.get(d) is None:
            continue
        real = d + dt.timedelta(days=corr[d])
        if real > corte:
            continue
        lista = []
        for f in filas:
            valor = _txt(f.get("actual"))
            if f.get("country") not in PAISES or not valor:
                continue
            m = re.fullmatch(r"(\d{1,2}):(\d{2})", (f.get("gmt") or "").strip())
            t = dt.datetime(real.year, real.month, real.day, int(m.group(1)), int(m.group(2)), tzinfo=NY) if m else None
            lista.append({"fecha_ny": real.isoformat(), "pais": PAISES[f["country"]][0], "evento": _txt(f.get("eventName")),
                          "hora_ba": t.astimezone(BA).strftime("%d/%m %H:%M") if t else "todo el día",
                          "momento_utc": t.astimezone(dt.timezone.utc).isoformat() if t else None,
                          "publicado": valor, "consenso": _txt(f.get("consensus")), "anterior": _txt(f.get("previous"))})
        if lista:
            dias[real] = lista
    ultimos = sorted(dias)[-SESIONES:]
    filas = [f for d in ultimos for f in dias[d]]
    for f in filas:
        f["repetido"] = sum((g["fecha_ny"], g["pais"], g["evento"]) == (f["fecha_ny"], f["pais"], f["evento"]) for g in filas) > 1
    filas.sort(key=lambda f: f["momento_utc"] or f["fecha_ny"])
    faltan = {}
    if ultimos:
        for r in referencias or []:
            if (str(r.get("fuente", "")).startswith("ForexFactory")
                    and ultimos[-1].isoformat() < (r.get("fecha_ny") or "") <= corte.isoformat()):
                faltan[(r["fecha_ny"], r.get("evento"))] = {
                    "fecha_ny": r["fecha_ny"], "pais": MONEDA.get(r.get("pais"), r.get("pais")), "evento": r.get("evento"),
                    "consenso": r.get("consenso") or None, "anterior": r.get("anterior") or None}
    return filas, list(faltan.values()), corr


def fecha_confiable(fecha_ny, corr, corte, habiles):
    """Un evento guardado sirve si su fecha no estaba corrida y sigue siendo reciente."""
    try:
        d = dt.date.fromisoformat(str(fecha_ny)[:10])
    except ValueError:
        return False
    if corr.get(d, 0) != 0:
        return False
    n = habiles(d, corte)
    return n is not None and 0 <= n <= RECIENTE


def proximos(agenda, corte):
    """Agenda posterior al corte, en hora de Buenos Aires."""
    out = []
    for a in agenda or []:
        try:
            t = dt.datetime.fromisoformat(a["momento_utc"].replace("Z", "+00:00")).astimezone(BA)
        except (KeyError, ValueError, AttributeError):
            continue
        if t.date() > corte:
            out.append({"momento_utc": a["momento_utc"], "cuando": a.get("fecha_ba"), "pais": MONEDA.get(a.get("moneda"), a.get("moneda")),
                        "evento": a.get("evento"), "importancia": {"High": "alta", "Medium": "media"}.get(a.get("importancia"), "baja"),
                        "consenso": a.get("consenso") or None, "anterior": a.get("anterior") or None})
    return sorted(out, key=lambda x: x["momento_utc"])


def feriados(dias_habiles, corte):
    """Días de semana sin sesión de NYSE dentro del tramo que informa el recolector."""
    dias = sorted(d for d in dias_habiles or [] if d > corte.isoformat())
    if len(dias) < 2:
        return []
    d, fin, out = dt.date.fromisoformat(dias[0]), dt.date.fromisoformat(dias[-1]), []
    while d < fin:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in dias:
            out.append(d.isoformat())
    return out
