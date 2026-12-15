"""Registros de publicaciones a partir de los recolectores gratuitos existentes.

Los nulos son deliberados: un z-score de nivel FRED no mide sorpresa y un
calendario de terceros no acredita por sí solo una cifra ante la fuente oficial.
"""
import datetime as dt
import re


VALUE = re.compile(r"^\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:[.,]\d+)?)\s*(%|K|M|B)?\s*$", re.I)
SCALE = {None: 1, "%": 1, "K": 1_000, "M": 1_000_000, "B": 1_000_000_000}
BLS_CPI = {"CPI": {"m/m": "CUSR0000SA0", "a/a": "CUUR0000SA0"},
           "Core CPI": {"m/m": "CUSR0000SA0L1E", "a/a": "CUUR0000SA0L1E"}}
BLS_EMPLEO = {"Nonfarm Payrolls": ("cambio (K)", "CES0000000001", "K", 1.5),
              "Unemployment Rate": ("nivel", "LNS14000000", "%", 0.05)}


def preconsenso_cpi(row, capturas):
    """Devuelve versiones previas de la misma variante y horario, con su procedencia."""
    if row.get("pais") != "EE. UU." or row.get("variante") not in BLS_CPI.get(row.get("evento"), {}):
        return [], None
    momento = row.get("momento_utc")
    if not momento:
        return [], None
    titulo = f"{row['evento']} {'m/m' if row['variante'] == 'm/m' else 'y/y'}"
    versiones = []
    for c in capturas or []:
        if (c.get("fuente") != "ForexFactory (tercero)" or c.get("pais") != "USD"
                or c.get("evento") != titulo or c.get("momento_utc") != momento
                or c.get("fecha_ny") != row.get("fecha_ny")):
            continue
        try:
            capturado = dt.datetime.fromisoformat(c["capturado_utc"].replace("Z", "+00:00"))
            publicado = dt.datetime.fromisoformat(momento.replace("Z", "+00:00"))
        except (KeyError, TypeError, ValueError):
            continue
        if capturado < publicado:
            versiones.append({"consenso": c.get("consenso"), "anterior": c.get("anterior"),
                              "capturado_utc": c["capturado_utc"], "fuente": c["fuente"]})
    versiones.sort(key=lambda x: x["capturado_utc"])
    ultimas = [v for v in versiones if v["capturado_utc"] == versiones[-1]["capturado_utc"]] if versiones else []
    elegido = ultimas[0] if len(ultimas) == 1 and measure(ultimas[0]["consenso"]) else None
    return versiones, elegido


def preconsenso_exacto(row, capturas):
    """Vincula consenso Nasdaq previo solo a evento único con nombre y hora exactos."""
    if row.get("repetido") or row.get("pais") is None or not row.get("momento_utc"):
        return [], None
    versiones = []
    for c in capturas or []:
        if (c.get("fuente") != "Nasdaq (tercero)" or
                any(c.get(k) != row.get(k) for k in ("pais", "evento", "fecha_ny", "momento_utc")) or
                c.get("ordinal") != 0):
            continue
        try:
            capturado = dt.datetime.fromisoformat(c["capturado_utc"].replace("Z", "+00:00"))
            evento = dt.datetime.fromisoformat(row["momento_utc"].replace("Z", "+00:00"))
            if capturado >= evento or capturado.tzinfo is None or evento.tzinfo is None:
                continue
        except (KeyError, TypeError, ValueError):
            continue
        versiones.append({"consenso": c.get("consenso"), "anterior": c.get("anterior"),
                          "capturado_utc": c["capturado_utc"], "fuente": c["fuente"]})
    versiones.sort(key=lambda x: x["capturado_utc"])
    ultimas = [v for v in versiones if v["capturado_utc"] == versiones[-1]["capturado_utc"]] if versiones else []
    elegido = ultimas[0] if len(ultimas) == 1 and measure(ultimas[0]["consenso"]) else None
    return versiones, elegido


def measure(raw):
    """Convierte un valor simple del calendario en (número, unidad); rechaza rangos."""
    if raw is None:
        return None
    m = VALUE.fullmatch(str(raw).replace("\u2212", "-"))
    if not m:
        return None
    unit = (m.group(2) or "").upper() or None
    number = m.group(1)
    if re.fullmatch(r"[+-]?\d{1,3}(?:,\d{3})+(?:\.\d+)?", number):
        number = number.replace(",", "")
    else:
        number = number.replace(",", ".")
    return float(number) * SCALE[unit], unit


def cotejo_bls(row, arbitro):
    """Vincula una fila a un único cotejo oficial BLS del período publicado."""
    event, variant = row.get("evento"), row.get("variante")
    if row.get("pais") != "EE. UU.":
        return None
    if variant in BLS_CPI.get(event, {}):
        serie, unidad, tolerancia = BLS_CPI[event][variant], "%", 0.05
    elif event in BLS_EMPLEO and variant == BLS_EMPLEO[event][0]:
        _, serie, unidad, tolerancia = BLS_EMPLEO[event]
    else:
        return None
    try:
        release = dt.date.fromisoformat(row["fecha_ny"])
        previous = release.replace(day=1) - dt.timedelta(days=1)
        period = previous.strftime("%Y-%m")
    except (KeyError, TypeError, ValueError):
        return None
    actual = measure(row.get("publicado"))
    matches = []
    for a in arbitro or []:
        if (a.get("evento") != f"{event} ({variant})" or a.get("periodo_bls") != period
                or a.get("veredicto") != "OK"):
            continue
        reported = measure(a.get("nasdaq"))
        if actual is None or reported != actual or actual[1] != unidad:
            continue
        try:
            official = float(a["bls"])
        except (KeyError, TypeError, ValueError):
            continue
        if abs(official - actual[0] / SCALE[unidad]) <= tolerancia:
            matches.append((a, official, period))
    return (matches[0][1], matches[0][2], serie) if len(matches) == 1 else None


def veredicto_macro(evento, sorpresa, unidad, regimen):
    """Heurística explícita para SLOWDOWN; describe presión macro, no retorno de activos."""
    if regimen != "SLOWDOWN" or sorpresa is None:
        return None, None
    if evento in BLS_CPI and unidad == "pp":
        umbral, orientacion, motivo = 0.1, -1, "inflación frente al consenso"
    elif evento == "Nonfarm Payrolls" and unidad == "K":
        umbral, orientacion, motivo = 25_000, 1, "empleo frente al consenso"
    elif evento == "Unemployment Rate" and unidad == "pp":
        umbral, orientacion, motivo = 0.1, -1, "desempleo frente al consenso"
    else:
        return None, None
    presion = sorpresa * orientacion
    estado = "neutral" if abs(sorpresa) < umbral else ("favorable" if presion > 0 else "desfavorable")
    return estado, (f"Heurística v1 para SLOWDOWN: {motivo}; umbral {umbral:g} {unidad}. "
                    "Evalúa el diagnóstico macro, no predice la reacción bursátil.")


def macro_releases(calendar, regimen=None):
    """Normaliza publicaciones sin atribuirles una verificación oficial inexistente."""
    out = []
    published = (calendar or {}).get("publicados", [])
    for p in published:
        # El feed puede arrastrar un "actual" anterior para eventos aún futuros.
        instante = p.get("momento_utc")
        captura = (calendar or {}).get("generado_utc")
        if instante and captura:
            try:
                evento_utc = dt.datetime.fromisoformat(instante.replace("Z", "+00:00"))
                captura_utc = dt.datetime.fromisoformat(captura.replace("Z", "+00:00"))
                if evento_utc > captura_utc:
                    continue
            except (TypeError, ValueError):
                continue
        actual, consensus = measure(p.get("publicado")), measure(p.get("consenso"))
        ambiguous = bool(p.get("repetido") and not p.get("variante"))
        bls = cotejo_bls(p, calendar.get("arbitro_bls")) if calendar else None
        if bls and sum(q.get("evento") == p.get("evento") and
                       q.get("variante") == p.get("variante") and
                       q.get("fecha_ny") == p.get("fecha_ny") and
                       measure(q.get("publicado")) == actual for q in published) != 1:
            bls = None
        capturas = (calendar or {}).get("consensos_prepublicacion")
        if p.get("evento") in BLS_CPI:
            versiones, previo = preconsenso_cpi(p, capturas)
        else:
            versiones, previo = preconsenso_exacto(p, capturas)
        premedida = measure(previo["consenso"]) if previo else None
        predelta = ((bls[0] * SCALE[premedida[1]] - premedida[0])
                    if bls and premedida and actual and premedida[1] == actual[1] else None)
        comparable = (not ambiguous and actual is not None and consensus is not None
                      and actual[1] == consensus[1])
        delta = actual[0] - consensus[0] if comparable else None
        unit = actual[1] if comparable else None
        # El juicio requiere cifra BLS y consenso prepublicación de la misma unidad.
        verdict, reason = veredicto_macro(p.get("evento"), predelta,
                                           "pp" if unit == "%" else unit,
                                           regimen) if bls and previo else (None, None)
        out.append({
            "evento": p.get("evento"), "variante": p.get("variante"),
            "requiere_desambiguacion": ambiguous, "pais": p.get("pais"),
            "fecha": p.get("fecha_ny"), "hora_ba": p.get("hora_ba"),
            "publicado": p.get("publicado") or None,
            "consenso": p.get("consenso") or None,
            "anterior": p.get("anterior") or None,
            "anterior_revisado": None,
            "historial_consensos_prepublicacion": versiones,
            "consenso_prepublicacion": previo["consenso"] if previo else None,
            "capturado_prepublicacion_utc": previo["capturado_utc"] if previo else None,
            "fuente_consenso_prepublicacion": previo["fuente"] if previo else None,
            "sorpresa_prepublicacion": round(predelta, 6) if predelta is not None else None,
            "publicado_oficial": bls[0] if bls else None,
            "periodo_observacion": bls[1] if bls else None,
            "sorpresa": round(delta, 6) if delta is not None else None,
            "unidad_sorpresa": "pp" if unit == "%" else unit,
            "sorpresa_pct": (round(delta / consensus[0] * 100, 2)
                              if comparable and consensus[0] > 0 else None),
            "z_sorpresa": None, "veredicto": verdict, "justificacion": reason,
            "tipo_veredicto": "HEURISTICO_CONDICIONAL_V1" if verdict else None,
            "fuente_resultado": "Calendario económico (tercero)",
            "fuente_primaria_url": ("https://api.bls.gov/publicAPI/v1/timeseries/data/"
                                    + bls[2] if bls else None),
            "verificacion": ("COTEJADO_BLS" if bls else
                             "PENDIENTE_VARIANTE" if ambiguous else "PENDIENTE_FUENTE_PRIMARIA"),
            "generado_utc": calendar.get("generado_utc"),
            "ultima_consulta_exitosa_utc": None,
        })
    return out


def historial_observado(capturas):
    """Etiqueta versiones capturadas sin atribuir revisiones a una fuente oficial."""
    vistos = set()
    out = []
    for captura in capturas or []:
        clave = (captura.get("fecha_ny"), captura.get("pais"),
                 captura.get("evento"), captura.get("momento_utc"),
                 captura.get("ordinal"))
        fila = dict(captura)
        fila["estado_observacion"] = ("Cambio observado" if clave in vistos
                                      else "Primera observación")
        vistos.add(clave)
        out.append(fila)
    return out


def earnings_intelligence(results, sec=None):
    """Expone EPS de Nasdaq sin confundirlo con resultados oficiales SEC."""
    out = []
    sec_rows = {(r.get("ticker"), r.get("fecha_resultado"), r.get("trimestre_nasdaq")): r
                for r in (sec or {}).get("filas", [])}
    for day in (results or {}).get("publicados", []):
        for row in day.get("filas", []):
            fecha = row.get("fecha") or day.get("fecha")
            official = sec_rows.get((row.get("simbolos", "").split("/")[0], fecha,
                                     row.get("trimestre"))) or {}
            out.append({
                "empresa": row.get("empresa"), "ticker": row.get("simbolos"),
                "fecha": fecha,
                "horario": row.get("horario"), "periodo": row.get("trimestre"),
                "eps_publicado": row.get("eps_publicado"),
                "eps_consenso": row.get("eps_consenso"),
                "eps_sorpresa_pct": row.get("sorpresa_pct"),
                "eps_gaap_sec": official.get("eps_diluido_gaap"),
                "ingresos_publicados": official.get("ingresos_usd_gaap"), "ingresos_consenso": None,
                "ingresos_sorpresa_pct": None, "guidance": None,
                "veredicto": None, "justificacion": None,
                "fuente_eps": "Nasdaq (tercero)",
                "fuente_ingresos": "SEC XBRL US-GAAP" if official.get("ingresos_usd_gaap") is not None else None,
                "fuente_primaria_url": official.get("filing_url"),
                "sec_accession": official.get("accession"),
                "periodo_fin_sec": official.get("periodo_fin"),
                "verificacion": ("SEC_XBRL_PERIODO_FILING_MATCH" if official else "PENDIENTE_SEC"),
                "nota_comparabilidad": ("EPS Nasdaq y EPS diluido GAAP pueden diferir; la sorpresa EPS usa solo Nasdaq."
                                        if official else None),
                "generado_utc": results.get("generado_utc"),
                "ultima_consulta_exitosa_utc": (sec or {}).get("generado_utc") if sec is not None else None,
            })
    return out
