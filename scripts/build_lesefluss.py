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

import build_source_map
import lesefluss_welt

ROOT = pathlib.Path(__file__).resolve().parents[1]
QUELLE, ZWISCHEN = ROOT / "app/lesefluss", ROOT / "build/zoom-daten.json"
if not ZWISCHEN.is_file():
    sys.exit("FEHLER: build/zoom-daten.json fehlt; zuerst python3 scripts/build_zoom.py")
d = json.loads(ZWISCHEN.read_text(encoding="utf-8"))
lesefluss_welt.baue(d)   # Menschen, Orte, Zeit und Hintergrund: w/welt, w/buecher, w/<BUCH>
lies = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))


def arbeitsweise():
    """Wie wir arbeiten: alle Prozesse mit allen Fassungen (data/processes/) und der Quellenkatalog, für die Seiten #/arbeit."""
    P = {}
    for p in sorted((ROOT / "data/processes").glob("PROC-*.json")):
        x = json.loads(p.read_text(encoding="utf-8"))
        assert x["current"] in [v["version"] for v in x["versions"]], p.name
        P[x["id"][5:]] = {"n": x["names"]["de"], "g": x["group"], "z": x["purpose_de"], "c": x["current"], "v": x["versions"]}
    Q = [{k: x.get(k) for k in ("title", "url", "area", "layer", "rights", "license", "use", "why")} for x in build_source_map.catalog()]
    lesefluss_welt.schreib("arbeit", {"p": P, "q": Q})


arbeitsweise()


def zaehlung():
    """Wo die Verszählung deutscher Bibeln (wie im Hebräischen) von der Bezugszählung (KJV) abweicht: je Buch und Kapitel [von, bis, Kapitel, Versatz].
    Quelle: TVTMS (data/versification/). Nötig, damit ein Verweis in der Lutherbibel den richtigen Vers öffnet."""
    out = {}
    for i, b in enumerate(d["nav"]["books"]):
        p = ROOT / f"data/versification/VRS-TVTMS-{b['code']}.json"
        if i >= 39 or not p.is_file():
            continue
        paare = {}
        for e in json.loads(p.read_text(encoding="utf-8"))["entries"]:
            if "Hebrew" not in e["source_type"] or e["action"] != "Renumber verse" or e.get("standard_sub") or not e.get("source_ref") or not e.get("standard_ref"):
                continue
            von, nach = (tuple(map(int, e[k].split(".")[1:])) for k in ("standard_ref", "source_ref"))
            if von != nach:
                paare.setdefault(von, nach)
        for (c, v), (c2, v2) in sorted(paare.items()):
            L = out.setdefault(b["code"], {}).setdefault(str(c), [])
            if L and L[-1][1] == v - 1 and L[-1][2:] == [c2, v2 - v]:
                L[-1][1] = v
            else:
                L.append([v, v, c2, v2 - v])
    assert out["MIC"]["5"] == [[1, 1, 4, 13], [2, 15, 5, -1]] and out["MAL"]["4"][0][2:] == [3, 18] and out["PSA"]["51"][0][2:] == [51, 2], "Verszählung"
    return out


daten = {"zahl": zaehlung(), "nav": d["nav"], "sums": d["sums"], "sections": d["sections"], "videos": lies("app/zoom/videos.json"),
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
