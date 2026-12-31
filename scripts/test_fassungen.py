#!/usr/bin/env python3
"""Tests für scripts/fassungen.py in einer eigenen kleinen Datenablage."""
import json
import os
import pathlib
import random
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
TMP = pathlib.Path(tempfile.mkdtemp())
os.environ["BIBLE_APP_ROOT"] = str(TMP)
for k in ("BIBLE_PROCESS", "BIBLE_SOURCES"):
    os.environ.pop(k, None)
shutil.copytree(ROOT / "data/processes", TMP / "data/processes")
sys.path.insert(0, str(ROOT / "scripts"))
import fassungen as F  # noqa: E402

n = 0


def ok(name, cond):
    global n
    n += 1
    if not cond:
        sys.exit(f"FAIL: {name}")


# Unterschied und Rückweg: zufällige Änderungen an Listen, Wörterbüchern und Feldern
z = random.Random(7)
for _ in range(400):
    a = {"id": "X", "liste": [{"t": z.randrange(6)} for _ in range(z.randrange(9))], "text": {str(i): z.randrange(3) for i in range(z.randrange(6))}, "wort": z.choice("ab")}
    b = json.loads(json.dumps(a))
    b["liste"] = [x for x in b["liste"] if z.random() > .3] + [{"t": 9}] * z.randrange(3)
    b["text"] = {k: v if z.random() > .4 else 7 for k, v in b["text"].items() if z.random() > .2}
    for k in ("liste", "text", "wort"):
        if z.random() < .15:
            del b[k]
    if z.random() < .2:
        b["neu"] = None
    ok("Rückweg", F.zurueck(b, F.unterschied(b, a)) == a and F.zurueck(a, F.unterschied(a, b)) == b)

P = TMP / "data/translations/TRANS-MAT-001-001-002-DE-WORKING.json"
lies = lambda: json.loads(P.read_text(encoding="utf-8"))
def rec(t, **k):
    return {"id": P.stem, "type": "translation", "translation_kind": "literal_original_working", "reference": "MAT.1.1-MAT.1.2", "language": "de-CH",
            "text_by_reference": {"MAT.1.1": t, "MAT.1.2": "zwei"}, "knowledge": {"asserted_at": "2027-01-01"}, **k}
def fehler():
    return F.pruefe()[0]

ok("neu geschrieben", F.speichere(P, rec("eins"), "x"))
ok("neuer Abschnitt trägt den geltenden Regelstand", lies()["version"]["process"][0].startswith("PROC-UEBERSETZUNG@") and lies()["version"]["date"] is None)
ok("neue Übersetzung ohne Quellen fällt auf", any("Quellen" in x for x in fehler()))
os.environ["BIBLE_SOURCES"] = "SRC-A"
ok("Quellen gesetzt", F.speichere(P, rec("eins!"), "x") and not fehler())
ok("unveröffentlichter Zwischenstand nicht archiviert", not F.zeilen(P.stem))
ok("datiert", F.veroeffentliche("2027-01-10") == 1 and lies()["version"]["date"] == "2027-01-10")
ok("gleicher Inhalt schreibt nichts", not F.speichere(P, rec("eins!"), "x"))
F.speichere(P, rec("Entwurf 1", decisions=[1]), "Regel A")
F.speichere(P, rec("Entwurf 2", decisions=[1, 2]), "Regel B")
ok("nur die veröffentlichte Fassung im Archiv", [x["date"] for x in F.zeilen(P.stem)] == ["2027-01-10"] and lies()["version"]["change_de"] == "Regel B")
ok("Kette stimmt", not fehler() and [s["text_by_reference"]["MAT.1.1"] for _, s in F.verlauf(lies())] == ["Entwurf 2", "eins!"])
ok("Feld, das neu dazukam, fehlt in der früheren Fassung", "decisions" not in list(F.verlauf(lies()))[1][1])
F.speichere(P, rec("eins!"), "zurück")
ok("zurück zur veröffentlichten Fassung", not F.zeilen(P.stem) and lies()["version"]["date"] == "2027-01-10")
F.speichere(P, rec("drei"), "Regel C"); F.veroeffentliche("2027-03-10")
F.speichere(P, rec("vier"), "Regel D"); F.veroeffentliche("2027-03-10")
F.speichere(P, rec("fünf"), "Regel E"); F.veroeffentliche("2027-08-15")
text = lambda d: (F.fassung_am(lies(), d)[1] or {}).get("text_by_reference", {}).get("MAT.1.1")
ok("vor der ersten Fassung", text("2027-01-09") is None)
ok("Tag der Fassung", text("2027-01-10") == "eins!" and text("2027-03-09") == "eins!")
ok("zwei an einem Tag: die letzte", text("2027-03-10") == "vier" and text("2027-06-30") == "vier")
ok("neueste", text(None) == "fünf" and text("2030-01-01") == "fünf")
ok("Abschnitt über den Vers gefunden", [r["id"] for _, r in F.abschnitte("MAT.1.2", "de")] == [P.stem] and not list(F.abschnitte("MAT.1.3", "de")) and not list(F.abschnitte("MAT.1.2", "gsw")))
ok("Prüfung ohne Fehler", not fehler())

# Derselbe Weg über das gemeinsame Schreibwerkzeug der Autorenwerkzeuge (scripts/authoring/_lib.py)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "authoring"))
import _lib  # noqa: E402
_lib.D = TMP / "data"
vorher = P.read_text(encoding="utf-8"), F.archiv(P.stem).read_text(encoding="utf-8")
ok("_lib.write legt eine neue Fassung an", _lib.write(P, rec("sieben"), "Regel F") and lies()["version"]["change_de"] == "Regel F" and not fehler())
ok("_lib.write ohne Änderung schreibt nichts", _lib.write(P, rec("sieben"), "Regel G") is False and lies()["version"]["change_de"] == "Regel F")
Q = P.with_name("FIG-TEST.json")
FIG = {"id": "FIG-TEST", "type": "figure", "name_de": "eins", "knowledge": {"asserted_at": "2026-10-14", "supersedes": None}}
_lib.write(Q, dict(FIG), "")
_lib.write(Q, {**FIG, "name_de": "zwei"}, "Regel H")
import datetime  # noqa: E402
L = json.loads(Q.read_text(encoding="utf-8"))["revision_log"]
ok("_lib.write datiert eine Änderung ohne Angabe auf heute, nicht auf den Tag der Entstehung", [x["date"] for x in L] == [datetime.date.today().isoformat()])
Q.unlink()
P.write_text(vorher[0], encoding="utf-8"); F.archiv(P.stem).write_text(vorher[1], encoding="utf-8")

gut, archiv = P.read_text(encoding="utf-8"), F.archiv(P.stem).read_text(encoding="utf-8")
P.write_text(gut.replace("fünf", "sechs"), encoding="utf-8")
ok("Änderung am Werkzeug vorbei fällt auf", any("ausserhalb" in x for x in fehler()))
P.write_text(gut, encoding="utf-8")
F.archiv(P.stem).write_text(archiv.replace("eins!", "eins?"), encoding="utf-8")
ok("geändertes Archiv fällt auf", any("wiederherstellen" in x for x in fehler()))
F.archiv(P.stem).write_text(archiv, encoding="utf-8")
P.write_text(gut.replace('"PROC-UEBERSETZUNG@', '"PROC-GIBTSNICHT@'), encoding="utf-8")
ok("unbekannter Regelstand fällt auf", any("gibt es nicht" in x for x in fehler()))
P.unlink()
ok("verschwundener Datensatz fällt auf", any("verschwinden" in x for x in fehler()))
shutil.rmtree(TMP)
print(f"PASS: {n} Prüfungen")
