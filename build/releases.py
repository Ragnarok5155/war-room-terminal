"""Registros de publicaciones a partir de los recolectores gratuitos existentes.

Los nulos son deliberados: un z-score de nivel FRED no mide sorpresa y un
calendario de terceros no acredita por sí solo una cifra ante la fuente oficial.
"""
import re


VALUE = re.compile(r"^\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:[.,]\d+)?)\s*(%|K|M|B)?\s*$", re.I)
SCALE = {None: 1, "%": 1, "K": 1_000, "M": 1_000_000, "B": 1_000_000_000}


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


def macro_releases(calendar):
    """Normaliza publicaciones sin atribuirles una verificación oficial inexistente."""
    out = []
    for p in (calendar or {}).get("publicados", []):
        actual, consensus = measure(p.get("publicado")), measure(p.get("consenso"))
        ambiguous = bool(p.get("repetido") and not p.get("variante"))
        comparable = (not ambiguous and actual is not None and consensus is not None
                      and actual[1] == consensus[1])
        delta = actual[0] - consensus[0] if comparable else None
        unit = actual[1] if comparable else None
        out.append({
            "evento": p.get("evento"), "variante": p.get("variante"),
            "requiere_desambiguacion": ambiguous, "pais": p.get("pais"),
            "fecha": p.get("fecha_ny"), "hora_ba": p.get("hora_ba"),
            "publicado": p.get("publicado") or None,
            "consenso": p.get("consenso") or None,
            "anterior": p.get("anterior") or None,
            "anterior_revisado": None,
            "sorpresa": round(delta, 6) if delta is not None else None,
            "unidad_sorpresa": "pp" if unit == "%" else unit,
            "sorpresa_pct": (round(delta / consensus[0] * 100, 2)
                              if comparable and consensus[0] > 0 else None),
            "z_sorpresa": None, "veredicto": None, "justificacion": None,
            "fuente_resultado": "Calendario económico (tercero)",
            "fuente_primaria_url": None,
            "verificacion": ("PENDIENTE_VARIANTE" if ambiguous else "PENDIENTE_FUENTE_PRIMARIA"),
            "generado_utc": calendar.get("generado_utc"),
            "ultima_consulta_exitosa_utc": None,
        })
    return out


def earnings_intelligence(results):
    """Expone EPS de Nasdaq sin confundirlo con resultados oficiales SEC."""
    out = []
    for day in (results or {}).get("publicados", []):
        for row in day.get("filas", []):
            out.append({
                "empresa": row.get("empresa"), "ticker": row.get("simbolos"),
                "fecha": row.get("fecha") or day.get("fecha"),
                "horario": row.get("horario"), "periodo": row.get("trimestre"),
                "eps_publicado": row.get("eps_publicado"),
                "eps_consenso": row.get("eps_consenso"),
                "eps_sorpresa_pct": row.get("sorpresa_pct"),
                "ingresos_publicados": None, "ingresos_consenso": None,
                "ingresos_sorpresa_pct": None, "guidance": None,
                "veredicto": None, "justificacion": None,
                "fuente_eps": "Nasdaq (tercero)", "fuente_primaria_url": None,
                "verificacion": "PENDIENTE_SEC",
                "generado_utc": results.get("generado_utc"),
                "ultima_consulta_exitosa_utc": None,
            })
    return out
