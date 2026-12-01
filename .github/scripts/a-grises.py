"""Pasa a escala de grises todos los colores de los SVG que recibe."""
import re
import sys


def gris(r, g, b):
    return round(0.299 * r + 0.587 * g + 0.114 * b)


def hexa(m):
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    v = gris(*bytes.fromhex(h))
    return "#%02x%02x%02x" % (v, v, v)


def rgb(m):
    v = gris(*map(int, m.groups()))
    return "rgb(%d, %d, %d)" % (v, v, v)


for ruta in sys.argv[1:]:
    with open(ruta, encoding="utf-8") as f:
        s = f.read()
    s = re.sub(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", hexa, s)
    s = re.sub(r"rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)", rgb, s)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(s)
