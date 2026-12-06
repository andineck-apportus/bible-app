#!/usr/bin/env python3
"""Baut den Prototyp «Ebenen-Zoom» (app/zoom/template.html) nach build/bible/zoom.html.

Die Seite liegt neben der App und lädt dieselben Pakete (b/…, l/de/…, fig/…). Eigene Daten hat sie drei Listen:
app/zoom/videos.json, die Buchvideos von BibleProject – Deutsch (YouTube-Kennung und Titel je Buch), und app/zoom/orte.json,
die Orte je Vers für die Karte in Kapitel und Abschnitt (OpenBible.info, CC BY 4.0; erzeugt mit scripts/zoom_orte.py),
dazu app/zoom/kunst.json, Werke zu biblischen Szenen (Art Institute of Chicago, gemeinfrei; erzeugt mit scripts/zoom_kunst.py).
Dazu kommen zwei Auszüge aus data/: Wörter je Buch im hochdeutschen Lesetext (für die Lesezeit) und die Stationen
«Wie die Bibel zu dir kam» (Handschriften, Ausgaben, Übersetzungen; Texte und Datierungen aus ihren Datensätzen).
Die Schrift der Seite (Literata, SIL OFL 1.1) liegt in app/zoom/fonts/ und wird mitkopiert.

Aufruf: python3 scripts/build_zoom.py            baut zuerst die App, weil die Pakete von dort kommen (erster Lauf rund 25 Minuten,
                                                danach wenige Minuten: freigestellte Bilder liegen in .cache/)
        python3 scripts/build_zoom.py --schnell  nur die Seite neu aus der Vorlage; Daten und Pakete vom letzten vollen Lauf
                                                (build/zoom-daten.json; build/ liegt nicht im Repo). Für die Arbeit an der Vorlage.
Ansehen: python3 -m http.server -d build/bible 8765  und dann http://localhost:8765/zoom.html
Zwei Fassungen wie bei der App: build/bible/ (Pakete als .json.gz) und build/bible-txt/ (Pakete als gzip in Base64, .gz.txt,
für Hosts ohne Binärdateien, z. B. die Vorschau als Claude-Artefakt).
"""
import json
import math
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ZWISCHEN = ROOT / "build/zoom-daten.json"
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")   # wie build_bible.dump


def rec(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def daten_voll():
    """Alles, was aus dem Bau der App kommt (Gerüst, Zusammenfassungen, Abschnitte, Wörter, Überlieferung, Grundkarte)."""
    import build_bible as b  # führt den App-Build aus und hält Gerüst, Zusammenfassungen und Abschnitte im Speicher

    # Lesezeit: Wörter des hochdeutschen Lesetexts je Buch (nur ausgearbeitete Bücher haben Text)
    words = {}
    for ref, text in b.study["layers"]["de"]["text"].items():
        words[ref.split(".")[0]] = words.get(ref.split(".")[0], 0) + len(text.split())

    def wit(path):
        w = rec(path)
        return {"name": w["name_de"], "date": w["date_de"], "text": w["about_de"]}

    st, sbl, lut, own = rec("data/editions/ED-ST.json"), rec("data/sources/SRC-SBLGNT-2010.json"), rec("data/sources/SRC-LUTHER-1912.json"), \
        rec("data/translations/TRANS-MRK-007-001-037-DE-WORKING.json")
    # Stand der eigenen Übersetzung aus ihrem Datensatz: Entwurf, fachlich nicht geprüft. In der Seite steht kein Hinweis auf KI
    # oder einzelne Modelle (AGENTS.md, Entscheid 2026-10-28); die Entstehung steht im Datensatz und im Prozess.
    assert own["status"] == "draft" and "keine fachliche Prüfung" in own["authorship_de"], "Hinweis zur eigenen Übersetzung prüfen"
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
         "text": "Eigene Übersetzung aus dem Urtext, jedes Wort dem Urtext zugeordnet. Arbeitsübersetzung im Entwurf, noch nicht fachlich geprüft."},
    ]

    # Karte im Kapitel und Abschnitt: Orte je Vers aus app/zoom/orte.json (scripts/zoom_orte.py) und eine Grundkarte des ganzen
    # Ausschnitts (Natural Earth, wie Andis Karte der Ebene Bibel); die Seite zeigt davon je Kapitel nur den Teil um die Orte.
    orte = rec("app/zoom/orte.json")
    k = {"lon": [8.0, 54.0], "lat": [22.0, 46.0], "breite": 2000}
    svg, _, W, H = b.zugaenge.karte_svg("orte", k, json.loads(b.zugaenge.NE.read_text(encoding="utf-8")))
    cos = math.cos(math.radians(sum(k["lat"]) / 2))
    s = W / ((k["lon"][1] - k["lon"][0]) * cos)   # wie zugaenge._proj
    orte_app = {"svg": svg, "w": W, "h": H, "lon0": k["lon"][0], "la1": k["lat"][1], "s": s, "kx": cos * s,
                "orte": [o[:5] for o in orte["orte"]], "verse": orte["verse"], "namen": orte["namen"]}
    return {"nav": b.nav, "sums": b.core_sums, "sections": b.core_study["sections"], "words": words, "weg": weg, "orte": orte_app}


if "--schnell" in sys.argv and ZWISCHEN.is_file():
    d = json.loads(ZWISCHEN.read_text(encoding="utf-8"))
else:
    d = daten_voll()
    ZWISCHEN.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

vorlage = (ROOT / "app/zoom/template.html").read_text(encoding="utf-8")
for folder, ext in (("bible", ".json.gz"), ("bible-txt", ".gz.txt")):
    out = ROOT / "build" / folder
    if not out.is_dir():
        continue
    t = vorlage
    for marker, payload in (("/*__NAV__*/null", d["nav"]), ("/*__SUMMARIES__*/null", d["sums"]), ("/*__SECTIONS__*/null", d["sections"]),
                            ("/*__VIDEOS__*/null", rec("app/zoom/videos.json")), ("/*__WORDS__*/null", d["words"]),
                            ("/*__WEG__*/null", d["weg"]), ("/*__ORTE__*/null", d["orte"]), ("/*__KUNST__*/null", rec("app/zoom/kunst.json")),
                            ("/*__EXT__*/null", ext)):
        assert t.count(marker) == 1, marker
        t = t.replace(marker, dump(payload))
    (out / "zoom.html").write_text(t, encoding="utf-8")
    shutil.copytree(ROOT / "app/zoom/kunst", out / "kunst", dirs_exist_ok=True)   # Bilder zu «Kunst» (zoom_kunst.py)
    shutil.copytree(ROOT / "app/zoom/fonts", out / "fonts", dirs_exist_ok=True)   # Schrift (Literata, SIL OFL 1.1)
    print(f"PASS: build/{folder}/zoom.html")
