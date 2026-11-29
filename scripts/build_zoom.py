#!/usr/bin/env python3
"""Baut den Prototyp «Ebenen-Zoom» (app/zoom/template.html) nach build/bible/zoom.html.

Die Seite liegt neben der App und lädt dieselben Pakete (b/…, l/de/…, fig/…). Eigene Daten hat sie drei Listen:
app/zoom/videos.json, die Buchvideos von BibleProject – Deutsch (YouTube-Kennung und Titel je Buch), und app/zoom/orte.json,
die Orte je Vers für die Karte in Kapitel und Abschnitt (OpenBible.info, CC BY 4.0; erzeugt mit scripts/zoom_orte.py),
dazu app/zoom/kunst.json, Werke zu biblischen Szenen (Art Institute of Chicago, gemeinfrei; erzeugt mit scripts/zoom_kunst.py).
Dazu kommen zwei Auszüge aus data/: Wörter je Buch im hochdeutschen Lesetext (für die Lesezeit) und die Stationen
«Wie die Bibel zu dir kam» (Handschriften, Ausgaben, Übersetzungen; Texte und Datierungen aus ihren Datensätzen).
Aufruf: python3 scripts/build_zoom.py   (baut zuerst die App, weil die Pakete von dort kommen)
Ansehen: python3 -m http.server -d build/bible 8765  und dann http://localhost:8765/zoom.html
"""
import json
import math
import shutil

import build_bible as b  # führt den App-Build aus und hält Gerüst, Zusammenfassungen und Abschnitte im Speicher


def rec(path):
    return json.loads((b.ROOT / path).read_text(encoding="utf-8"))


# Lesezeit: Wörter des hochdeutschen Lesetexts je Buch (nur ausgearbeitete Bücher haben Text)
words = {}
for ref, text in b.study["layers"]["de"]["text"].items():
    words[ref.split(".")[0]] = words.get(ref.split(".")[0], 0) + len(text.split())


def wit(path):
    w = rec(path)
    return {"name": w["name_de"], "date": w["date_de"], "text": w["about_de"]}


st, sbl, lut, own = rec("data/editions/ED-ST.json"), rec("data/sources/SRC-SBLGNT-2010.json"), rec("data/sources/SRC-LUTHER-1912.json"), \
    rec("data/translations/TRANS-MRK-007-001-037-DE-WORKING.json")
assert "KI-Entwurf" in own["authorship_de"], "Hinweis zur eigenen Übersetzung prüfen"
weg = [
    wit("data-nc/witnesses/WIT-DSS-1QISAA.json"),
    wit("data/witnesses/WIT-GA-P52.json"),
    wit("data/witnesses/WIT-GA-P46.json"),
    wit("data/witnesses/WIT-GA-01.json"),
    wit("data/witnesses/WIT-GA-03.json"),
    # Datierung im Datensatz der Jesaja-Rolle: «rund tausend Jahre älter als der Codex Leningradensis»; Grundtext nach SRC-WLC
    {"name": "Codex Leningradensis", "date": "rund tausend Jahre nach der grossen Jesaja-Rolle",
     "text": "Hebräische Handschrift; über den Westminster Leningrad Codex der Grundtext des Alten Testaments in dieser App."},
    {"name": st["title"], "date": str(st["year"]), "text": st["note_de"].split("; ")[0] + "."},
    {"name": lut["title"], "date": "1912", "text": "Ältere deutsche Übersetzung, gemeinfrei. In Atmo Bible nur zum Vergleich."},
    {"name": sbl["title"], "date": str(sbl["year"]),
     "text": f"Griechischer Grundtext des Neuen Testaments in dieser App, herausgegeben von {sbl['editor']}."},
    {"name": "Atmo Bible", "date": "seit 2026",
     "text": "Eigene Übersetzung aus dem Urtext, jedes Wort dem Urtext zugeordnet. KI-Entwurf, noch nicht fachlich geprüft."},
]

# Karte im Kapitel und Abschnitt: Orte je Vers aus app/zoom/orte.json (scripts/zoom_orte.py) und eine Grundkarte des ganzen
# Ausschnitts (Natural Earth, wie Andis Karte der Ebene Bibel); die Seite zeigt davon je Kapitel nur den Teil um die Orte.
orte = json.loads((b.ROOT / "app/zoom/orte.json").read_text(encoding="utf-8"))
k = {"lon": [8.0, 54.0], "lat": [22.0, 46.0], "breite": 2000}
svg, _, W, H = b.zugaenge.karte_svg("orte", k, json.loads(b.zugaenge.NE.read_text(encoding="utf-8")))
cos = math.cos(math.radians(sum(k["lat"]) / 2))
s = W / ((k["lon"][1] - k["lon"][0]) * cos)   # wie zugaenge._proj
orte_app = {"svg": svg, "w": W, "h": H, "lon0": k["lon"][0], "la1": k["lat"][1], "s": s, "kx": cos * s,
            "orte": [o[:5] for o in orte["orte"]], "verse": orte["verse"], "namen": orte["namen"]}

t = (b.ROOT / "app/zoom/template.html").read_text(encoding="utf-8")
for marker, payload in (("/*__NAV__*/null", b.nav), ("/*__SUMMARIES__*/null", b.core_sums),
                        ("/*__SECTIONS__*/null", b.core_study["sections"]),
                        ("/*__VIDEOS__*/null", json.loads((b.ROOT / "app/zoom/videos.json").read_text(encoding="utf-8"))),
                        ("/*__WORDS__*/null", words), ("/*__WEG__*/null", weg), ("/*__ORTE__*/null", orte_app),
                        ("/*__KUNST__*/null", json.loads((b.ROOT / "app/zoom/kunst.json").read_text(encoding="utf-8")))):
    assert t.count(marker) == 1, marker
    t = t.replace(marker, b.dump(payload))
(b.ROOT / "build/bible/zoom.html").write_text(t, encoding="utf-8")
shutil.copytree(b.ROOT / "app/zoom/kunst", b.ROOT / "build/bible/kunst", dirs_exist_ok=True)   # Bilder zu «Kunst» (zoom_kunst.py)
print("PASS: build/bible/zoom.html")
