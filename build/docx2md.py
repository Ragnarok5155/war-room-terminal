#!/usr/bin/env python3
"""Convierte un .docx exportado (con encabezados y tablas de Word) a markdown.

Respeta el orden del documento: encabezados → '#', tablas → tablas con '|',
listas → '- '. Si el primer párrafo es un frontmatter aplanado
('schema: 2 doc: mercado fecha: ...'), lo reconstruye como bloque YAML.
"""
import re, sys

import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

FM_KEY = re.compile(r"(?<!\S)([a-z][a-z0-9_]*):(?=\s|$)")


def _celda(c):
    return " ".join(c.text.split()).replace("|", "\\|")


def _tabla(t):
    filas = [[_celda(c) for c in r.cells] for r in t.rows]
    if not filas:
        return ""
    n = max(len(f) for f in filas)
    filas = [f + [""] * (n - len(f)) for f in filas]
    out = ["| " + " | ".join(filas[0]) + " |", "|" + "---|" * n]
    out += ["| " + " | ".join(f) + " |" for f in filas[1:]]
    return "\n".join(out)


def _frontmatter(texto):
    partes = FM_KEY.split(texto)
    # partes = [pre, k1, v1, k2, v2, ...]
    lineas = []
    for i in range(1, len(partes) - 1, 2):
        k, v = partes[i], partes[i + 1].strip()
        if v.startswith("+") and re.match(r"^\+[\d.]+$", v):
            v = v[1:]
        lineas.append(f"{k}: {v}" if v else f"{k}:")
    return "---\n" + "\n".join(lineas) + "\n---\n"


def convertir(path):
    d = docx.Document(path)
    bloques, fm_hecho = [], False
    for el in d.element.body.iterchildren():
        tag = el.tag.rsplit("}", 1)[-1]
        if tag == "tbl":
            bloques.append(_tabla(Table(el, d)))
            continue
        if tag != "p":
            continue
        p = Paragraph(el, d)
        t = p.text.strip()
        if not t:
            continue
        if not fm_hecho and not bloques and t.startswith("schema:"):
            bloques.append(_frontmatter(t))
            fm_hecho = True
            continue
        estilo = (p.style.name or "").lower() if p.style is not None else ""
        m = re.match(r"heading (\d)", estilo)
        if m:
            bloques.append("#" * int(m.group(1)) + " " + t)
        elif estilo.startswith("title"):
            bloques.append("# " + t)
        elif "list" in estilo:
            bloques.append("- " + t)
        else:
            bloques.append(t)
    return "\n\n".join(bloques) + "\n"


if __name__ == "__main__":
    sys.stdout.write(convertir(sys.argv[1]))
