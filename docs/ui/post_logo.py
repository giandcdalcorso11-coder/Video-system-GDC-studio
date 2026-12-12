#!/usr/bin/env python3
"""Dopo gen_ui.py: sostituisce il <text class="ck">CIAK</text> del logo animato (textLength + lengthAdjust,
che Safari schiaccia) con tracciati vettoriali dalle stesse lettere Jost 700. Uso: python3 post_logo.py"""
import re, glob, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
here = os.path.dirname(os.path.abspath(__file__))
f = TTFont(os.path.join(here, "font", "Jost-700.ttf")); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
def path(txt, x, y, size, tl):
    k = size / upm; adv = [gs[cmap[ord(c)]].width for c in txt]; sx = tl / (sum(adv) * k)
    pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip(".")); cx = x
    for c, a in zip(txt, adv):
        gs[cmap[ord(c)]].draw(TransformPen(pen, (k * sx, 0, 0, -k, cx, y))); cx += a * k * sx
    return pen.getCommands()
rx = re.compile(r'<text class="ck"([^>]*?) x="([\d.]+)" y="([\d.]+)" font-size="([\d.]+)" textLength="([\d.]+)" lengthAdjust="spacingAndGlyphs"([^>]*)>CIAK</text>')
for p in glob.glob(os.path.join(here, "*.html")):
    s = open(p, encoding="utf-8").read()
    n = rx.subn(lambda m: '<path class="ck"%s%s d="%s"/>' % (m.group(1), m.group(6), path("CIAK", float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)))), s)
    if n[1]: open(p, "w", encoding="utf-8").write(n[0]); print(os.path.basename(p), n[1], "logo convertiti")
