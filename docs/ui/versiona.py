#!/usr/bin/env python3
"""Dopo gen_ui.py (e a ogni cambio di versione): aggiunge ?v=rNN a tokens.css, componenti.css e ciak-ui.js nelle schermate,
così Safari non usa copie vecchie. La versione è quella di docs/dashboard.html (PAGE_VERSION)."""
import re, glob, os
here = os.path.dirname(os.path.abspath(__file__))
v = re.search(r'PAGE_VERSION = "dashboard (r\d+)"', open(os.path.join(here, "..", "dashboard.html"), encoding="utf-8").read()).group(1)
rx = re.compile(r'((?:src|href)="(?:tokens\.css|componenti\.css|ciak-ui\.js))(?:\?v=r\d+)?"')
for p in glob.glob(os.path.join(here, "*.html")):
    s = open(p, encoding="utf-8").read(); n = rx.sub(lambda m: m.group(1) + "?v=" + v + '"', s)
    if n != s: open(p, "w", encoding="utf-8").write(n)
print("schermate versionate", v)
