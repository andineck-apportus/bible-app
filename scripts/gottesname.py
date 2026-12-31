#!/usr/bin/env python3
"""«der HERR» statt JHWH, für Programme, die es so wollen (docs/SCHNITTSTELLE.md). Der Lesetext selbst schreibt immer JHWH.

Hochdeutsch braucht dafür den Fall: der HERR, des HERRN, dem HERRN, den HERRN. Er steht je Vers in data/divine-names/DNAME-DE-<BUCH>.json und wurde
am Satz entschieden, nicht geraten. Davor steht die Prüfsumme des Verses: Ändert sich der Wortlaut, gilt der Fall nicht mehr, bis ihn jemand neu
ansieht. Solange liefert die Schnittstelle für diesen Vers nur JHWH; sonst hält nichts an. Übernommen am 31.12.2026 aus der CLS-Website
(werkzeug/gottesname.py), wo 2751 Verse gelesen und entschieden wurden.

  python3 scripts/gottesname.py offen [BUCH …]              Verse ohne geltenden Fall, je mit Vorschlag und dem Satz, wie er lauten würde
  python3 scripts/gottesname.py setze PSA.23.1=N PSA.23.6=G   Fälle eintragen, ein Buchstabe je Vorkommen: N der, G des, D dem, A den, V Anrede (HERR)
Der Vorschlag stimmte bei der Übernahme in 2445 von 2751 Versen (89 %): jeden Satz lesen, nicht alle Vorschläge auf einmal übernehmen.
"""
import collections
import datetime
import json
import os
import pathlib
import re
import sys
import zlib

ROOT = pathlib.Path(os.environ.get("BIBLE_APP_ROOT") or pathlib.Path(__file__).resolve().parents[1])
ORDNER = ROOT / "data/divine-names"
ORT = re.compile(r"JHWHs?")
FORM = {"N": "der HERR", "G": "des HERRN", "D": "dem HERRN", "A": "den HERRN", "V": "HERR"}
ZIEH = {"von": "vom", "Von": "Vom", "zu": "zum", "Zu": "Zum", "bei": "beim", "Bei": "Beim", "an": "am", "An": "Am", "in": "im", "In": "Im"}   # von dem HERRN → vom HERRN
summe = lambda t: f"{zlib.crc32(t.strip().encode()):08x}"
platz = lambda r: tuple(int(x) for x in r.split(".")[1:])


def lade():
    """{Vers: «Prüfsumme Fälle»}"""
    return {r: x for p in sorted(ORDNER.glob("DNAME-DE-*.json")) for r, x in json.loads(p.read_text(encoding="utf-8"))["cases"].items()}


def texte():
    """{Vers: hochdeutscher Lesetext} aller eigenen Übersetzungen"""
    T = {}
    for p in sorted((ROOT / "data/translations").glob("TRANS-*-DE-WORKING.json")):
        T.update(json.loads(p.read_text(encoding="utf-8")).get("text_by_reference") or {})
    return T


def gilt(ref, text, faelle):
    s, _, f = faelle.get(ref, "").partition(" ")
    return s == summe(text) and len(f) == len(ORT.findall(text))


def vorschlag(t):
    o = ""
    for m in ORT.finditer(t):
        w = (re.findall(r"\w+", t[:m.start()]) or [""])[-1].lower()
        dicht = t[:m.start()].lower().endswith(w + " ")
        a = re.match(r", (?:(den)|(dem)|\w+(en)|\w+(em)) (?:Gott|Herrn|Heiligen|König)", t[m.end():])
        o += ("G" if m[0] == "JHWHs" else "A" if a and (a[1] or a[3]) or dicht and w in ("für", "gegen", "durch", "ohne", "über", "auf")
              else "D" if a or dicht and w in ("von", "zu", "mit", "bei", "vor", "aus", "nach", "in") else "N")
    return o


def ersetze(t, faelle, davor=""):
    """Vers mit «der HERR» in den angegebenen Fällen. davor: der Vers vorher, für die Grossschreibung am Satzanfang."""
    o, p = "", 0
    F = list(ORT.finditer(t))
    assert len(F) == len(faelle), t
    for f, m in zip(faelle, F):
        o, p, x = o + t[p:m.start()], m.end(), FORM[f]
        if h := re.search(r"\b([Bb]ei|[Zz]u|[Vv]o)[mn] Herrn $", o):   # beim Herrn JHWH → bei Gott dem HERRN
            o, x = o[:h.start()] + {"vo": "von", "Vo": "Von"}.get(h[1], h[1]) + " Gott ", FORM["D"]
        elif h := re.search(r"\b(der|des|dem|den|Der|Des|Dem|Den) Herrn? $", o):   # der Herr JHWH → Gott der HERR
            o = o[:h.start()] + {"der": "Gott ", "des": "Gottes ", "dem": "Gott ", "den": "Gott "}[h[1].lower()]
            if h[1].lower() == "dem":
                x = FORM["D"]
        elif h := re.search(r"\bHerr $", o):   # Anrede: Herr JHWH → Gott, HERR
            o, x = o[:h.start()] + "Gott, ", "HERR"
        elif f != "G" and re.match(r" Gott\b(?! (?:ist|war|sei|bist|wäre)\b)", t[p:]):   # JHWH Gott → Gott der HERR, aber: dass JHWH Gott ist
            x, p = "Gott, HERR" if f == "V" else "Gott " + FORM[f], p + 5
        elif f == "D" and (h := re.search(r"\b(\w+) $", o)) and h[1] in ZIEH:
            o, x = o[:h.start()] + ZIEH[h[1]] + " ", "HERRN"
        vorn = o.rstrip() if o.strip() else (davor + " " + o).rstrip()
        if not vorn or re.search(r"[.!?:][»›“]*$|[«‹„]$", vorn):
            x = x[0].upper() + x[1:]
        o += x
    return o + t[p:]


def alle(T, F):
    """{Vers: Wortlaut mit «der HERR»} für alle Verse mit JHWH, deren Fall gilt, und die Liste der übrigen."""
    out, offen, davor = {}, [], ("", "")
    for r in sorted(T, key=lambda r: (r[:3], platz(r))):
        if "JHWH" in T[r]:
            if gilt(r, T[r], F):
                out[r] = ersetze(T[r], F[r].split(" ")[1], davor[1] if davor[0] == r[:3] else "")
            else:
                offen.append(r)
        davor = r[:3], T[r].strip()
    return out, offen


def schreibe(neu, T, heute=None):
    """Fälle eintragen: {Vers: Fälle}. Ein Datensatz je Buch, damit Sitzungen an verschiedenen Büchern einander nicht stören."""
    heute = heute or datetime.date.today().isoformat()
    je = collections.defaultdict(dict)
    for r, f in neu.items():
        if r not in T or not re.fullmatch("[NGDAV]+", f) or len(f) != len(ORT.findall(T[r])):
            raise SystemExit(f"{r}: braucht {len(ORT.findall(T.get(r, '')))} Buchstaben aus N, G, D, A, V, nicht «{f}»")
        je[r[:3]][r] = f"{summe(T[r])} {f}"
    ORDNER.mkdir(exist_ok=True)
    for b, x in je.items():
        p = ORDNER / f"DNAME-DE-{b}.json"
        d = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {
            "id": f"DNAME-DE-{b}", "type": "divine_name_cases", "status": "draft", "tags": _tags(b), "language": "de-CH", "book": b,
            "purpose_de": "Fall des Gottesnamens je Vers, damit Programme statt JHWH «der HERR» zeigen können (scripts/gottesname.py): Prüfsumme des Verses, dann je Vorkommen N, G, D, A oder V.",
            "authorship_de": f"KI-Entwurf (Claude) vom {heute}, je Vers am Satz entschieden; keine fachliche Prüfung erfolgt.",
            "knowledge": {"asserted_at": heute, "supersedes": None}, "cases": {}}
        d["cases"] = dict(sorted({**d["cases"], **x}.items(), key=lambda q: platz(q[0])))
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def _tags(buch):
    p = next(iter(sorted((ROOT / "data/translations").glob(f"TRANS-{buch}-*-DE-WORKING.json"))), None)
    return json.loads(p.read_text(encoding="utf-8"))["tags"][:1] if p else []


def pruefe(rec, T=None):
    """Fehler in einem Datensatz (scripts/validate.py). Ein geänderter Vers ist kein Fehler, sein Fall gilt nur nicht mehr."""
    return [f"cases[{r}] braucht die Prüfsumme und je Vorkommen einen Buchstaben aus N, G, D, A, V" for r, x in (rec.get("cases") or {}).items()
            if not re.fullmatch(r"[0-9a-f]{8} [NGDAV]+", x) or r[:3] != rec.get("book")]


if __name__ == "__main__":
    was, rest = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    T, F = texte(), lade()
    if was == "offen":
        L = [r for r in alle(T, F)[1] if not rest or r[:3] in rest]
        vor = dict(zip(sorted(T, key=lambda r: (r[:3], platz(r)))[1:], sorted(T, key=lambda r: (r[:3], platz(r)))))
        for r in L:
            v = vorschlag(T[r])
            print(f"{r}={v}   {ersetze(T[r].strip(), v, T.get(vor.get(r), ''))}")
        print(f"{len(L)} Verse ohne geltenden Fall" + ("; eintragen mit: python3 scripts/gottesname.py setze VERS=FÄLLE …" if L else ""))
    elif was == "setze" and rest and all("=" in x for x in rest):
        schreibe(dict(x.split("=") for x in rest), T)
        print(f"PASS: {len(rest)} Verse eingetragen")
    else:
        raise SystemExit(__doc__)
