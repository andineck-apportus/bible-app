#!/usr/bin/env python3
"""Baut die Probe «Lesefluss» (app/lesefluss/) nach build/bible/lesen.html. Die Seite liegt neben der App und neben «Eintauchen»
und lädt dieselben Pakete (b/…, l/de/…, z/…) und dieselbe Schrift, dazu eigene Pakete für Menschen, Orte und Zeit (w/…, scripts/lesefluss_welt.py). Sie braucht die Zwischendaten von scripts/build_zoom.py.

Aufruf:  python3 scripts/build_zoom.py        einmal, baut App, Pakete und build/zoom-daten.json
         python3 scripts/build_lesefluss.py   danach, in Sekunden, nach jeder Änderung an app/lesefluss/
Prüfen:  node scripts/test_lesefluss.cjs
"""
import json
import pathlib
import sys

import lesefluss_welt

ROOT = pathlib.Path(__file__).resolve().parents[1]
QUELLE, ZWISCHEN = ROOT / "app/lesefluss", ROOT / "build/zoom-daten.json"
if not ZWISCHEN.is_file():
    sys.exit("FEHLER: build/zoom-daten.json fehlt; zuerst python3 scripts/build_zoom.py")
d = json.loads(ZWISCHEN.read_text(encoding="utf-8"))
lesefluss_welt.baue(d)   # Menschen, Orte, Zeit und Hintergrund: w/welt, w/buecher, w/<BUCH>
lies = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
daten = {"nav": d["nav"], "sums": d["sums"], "sections": d["sections"], "videos": lies("app/zoom/videos.json"),
         "bp": {k: v for k, v in lies("app/zoom/bibleproject.json").items() if k != "source"}}
seite = (QUELLE / "template.html").read_text(encoding="utf-8")
for marke, inhalt in (("/*__STIL__*/", (QUELLE / "stil.css").read_text(encoding="utf-8")),
                      ("/*__SKRIPT__*/", (QUELLE / "welt.js").read_text(encoding="utf-8") + (QUELLE / "seite.js").read_text(encoding="utf-8")),
                      ("/*__DATEN__*/null", json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))):
    assert seite.count(marke) == 1, marke
    seite = seite.replace(marke, inhalt)
ziel = ROOT / "build/bible/lesen.html"
ziel.write_text(seite, encoding="utf-8")
print(f"PASS: {ziel.relative_to(ROOT)} ({len(seite) // 1000} kB)")
