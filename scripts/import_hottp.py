#!/usr/bin/env python3
"""Import des textkritischen Berichts zum hebräischen Alten Testament (UBS, Hebrew Old Testament Text Project, HOTTP).

Aufruf:
    python3 scripts/import_hottp.py --quelle ORDNER [--laden]
    ORDNER enthält HOTTP.XML; --laden holt die Datei des festgelegten Commits (8,6 MB).

Quelle: ubsicap/ubs-open-license, Ordner HOTTP, Commit COMMIT; SHA-256 geprüft, bei einer Abweichung bricht der Lauf ab.
Rechte: CC BY-SA 4.0, «© United Bible Societies 1973-1980, 2003-2023» (HOTTP/README.md, HOTTP/LICENSE.md).
Inhalt: «Preliminary and Interim Report» eines Komitees um Dominique Barthélemy (1973–1980), Grundlage von dessen «Critique textuelle
de l'Ancien Testament». Je Textstelle: Lesarten, Bewertung A–D der bevorzugten, Gründe gegen die anderen, wörtliche Wiedergabe,
Vorschlag und Bemerkung, englisch und französisch. Kein Apparat: Die hebräischen und alten Zeugen nennt der Bericht nicht vollständig.

Ausgabe: data/textual-decisions/HOTTP-<BUCH>.json (dataset, kind textual_decisions), CC BY-SA 4.0. Bedeutung von Bewertung und
Gründen: data/methods/METHOD-UBS-HOTTP.json. Felder je Eintrag (Schlüssel = Id der Quelle):
- refs: Verse in der hebräischen Zählung der Quelle; nav: dieselben in der Navigationszählung (KJV), nur wo sie abweichen
  (scripts/versification.py, hebrew_verse_map). Zwei Ziele: Der hebräische Vers ist dort geteilt.
- words: je Vers die Wortnummern der Quelle (dort verdoppelt). Die Quelle zählt Vorsilben einzeln, Nachsilben nicht, und auch
  Artikel ohne eigene Schreibung; das ist nicht die Zählung unserer Tokens. Zuordnung über den Wortlaut, nicht über die Nummer.
- readings: Lesarten in der Reihenfolge der Quelle, die erste ist in der Regel der masoretische Text. text wörtlich; [ ] = aus alten
  Übersetzungen oder als Vermutung erschlossen, ohne hebräischen Zeugen; [-] = fehlt. rating nur bei der bevorzugten Lesart,
  factors = Gründe gegen eine Lesart. rating_note bzw. factor_notes: Zusätze der Quelle.
- followed_by: neuere Übersetzungen, die laut Quelle dieser Lesart folgen (RSV, NEB, BJ, LUT, TOB). «*» wie in der Quelle vor dem
  Zitat; die Dateien erklären das Zeichen nicht.
- suggestion/_fr, remark/_fr, literal/_fr: Vorschlag, Bemerkung, wörtliche Wiedergabe. <h>…</h> = Hebräisch, <g>…</g> = Griechisch.
Änderungen: Die Zitate aus RSV, NEB, BJ, LUT und TOB sind weggelassen (geschützte Übersetzungen Dritter); Auszeichnung vereinheitlicht;
unsichtbare Richtungszeichen entfernt; kleingeschriebene Bewertungen gross; Hebräisch in der Reihenfolge der Zeichen wie in der Quelle.
"""
import argparse
import collections
import datetime
import hashlib
import json
import pathlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402
import versification  # noqa: E402

COMMIT = "cead258c2b143966d9890bbe8e38d375b5fff6a7"
URL = "https://github.com/ubsicap/ubs-open-license"
RAW = f"https://raw.githubusercontent.com/ubsicap/ubs-open-license/{COMMIT}/HOTTP/HOTTP.XML"
SHA = "209246ad04bb2c982495f5e45562f2bb752e0dc4a0e708919d238a5a95918c39"
AT = [b[0] for b in refs.BOOKS[:39]]
ANZAHL = {"entries": 4515, "readings": 10310, "references": 12881, "versions": 20912, "factors": 7542}
UEBERSETZUNGEN = {"RSV", "NEB", "BJ", "LUT", "TOB"}
MARKEN = (('<span class="hebrew">', "<h>"), ("</span>", "</h>"))


def lade(ordner, laden):
    p = ordner / "HOTTP.XML"
    if not p.is_file():
        if not laden:
            sys.exit(f"ERROR: {p} fehlt (--laden)")
        ordner.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(RAW, timeout=120) as r:
            p.write_bytes(r.read())
    raw = p.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA:
        sys.exit("ERROR: HOTTP.XML hat eine andere Prüfsumme als der festgelegte Stand")
    return raw


def text(node, tag):
    """Wortlaut mit vereinheitlichter Auszeichnung; None, wenn leer."""
    s = node.findtext(tag) or ""
    s = re.sub("[\u200e\u200f]", "", s)
    for a, b in MARKEN:
        s = s.replace(a, b)
    s = re.sub(r"\\heb\s*(.*?)\\heb\*", r"<h>\1</h>", s)
    s = re.sub(r"\\grk\s*(.*?)\\grk\*", r"<g>\1</g>", s)
    return re.sub(r"\s+", " ", s).strip() or None


def auffaellig(s):
    """Reste, die nicht zum Text gehören: Backslash-Marken, einzelne spitze oder geschweifte Klammern."""
    rest = re.sub(r"</?[hg]>", "", s or "")
    return bool(re.search(r"[\\<>{}|]", rest)) or (s or "").count("<h>") != (s or "").count("</h>")


def lesart(a):
    out = {}
    for ziel, tag in (("text", "Source"), ("literal", "Literal"), ("literal_fr", "LiteralFR")):
        if (t := text(a, tag)):
            out[ziel] = t
    if (r := (a.findtext("Rating") or "").strip()):
        m = re.fullmatch(r"([A-Da-d])(?:\s*\((.+)\))?", r)
        if m:
            out["rating"] = m[1].upper()
            if m[2]:
                out["rating_note"] = m[2]
        else:
            out["rating_note"] = r   # «?»: keine Stufe
    nummern, notizen = [], {}
    for f in a.iter("Factor"):
        m = re.fullmatch(r"(\d+)\s*(?:\((.+)\))?", (f.text or "").strip(), re.S)
        if not m:
            sys.exit(f"ERROR: unerwarteter Grund {f.text!r}")
        nummern.append(int(m[1]))
        if m[2]:
            notizen[m[1]] = re.sub(r"\\heb\s*(.*?)\\heb\*", r"<h>\1</h>", m[2])
    if nummern:
        out["factors"] = nummern
    if notizen:
        out["factor_notes"] = notizen
    folgt = []
    for v in a.iter("Version"):
        name = v.findtext("Text")
        if name not in UEBERSETZUNGEN:
            sys.exit(f"ERROR: unbekannte Übersetzung {name!r}")
        folgt.append(name + ("*" if (v.findtext("Content") or "").lstrip().startswith("*") else ""))
    if folgt:
        out["followed_by"] = folgt
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quelle", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data/textual-decisions")
    args = ap.parse_args()
    eintraege = ET.fromstring(lade(args.quelle, args.laden)).findall("HOTTP_Entry")
    nav = {b["code"]: b["verses_per_chapter"] for b in json.loads((ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))["books"]}
    karte = {b: versification.hebrew_verse_map(b) for b in AT}
    zahl = collections.Counter(entries=len(eintraege))
    buecher = collections.defaultdict(dict)
    auffaellige = collections.defaultdict(list)
    for e in eintraege:
        orte = collections.OrderedDict()
        for r in e.iter("Reference"):
            m = re.fullmatch(r"(\d{3})(\d{3})(\d{3})(\d{5})", r.text)
            b, c, v, w = AT[int(m[1]) - 1], int(m[2]), int(m[3]), int(m[4])
            if w % 2:
                sys.exit(f"ERROR: ungerade Wortnummer {r.text}")
            orte.setdefault(f"{b}.{c}.{v}", []).append(w // 2)
            zahl["references"] += 1
        buch = {r[:3] for r in orte}
        if len(buch) != 1:
            sys.exit(f"ERROR: Eintrag {e.get('Id')} betrifft mehrere Bücher")
        buch = buch.pop()
        ziele = [z for r in orte for z in karte[buch].get(r, [r])]
        for z in ziele:
            c, v = (int(x) for x in z.split(".")[1:])
            if c > len(nav[buch]) or v > nav[buch][c - 1]:
                sys.exit(f"ERROR: {e.get('Id')}: {z} gibt es in der Navigation nicht")
        x = {"refs": list(orte)}
        if ziele != x["refs"]:
            x["nav"] = list(dict.fromkeys(ziele))
        x["words"] = [[n for n in w if n] for w in orte.values()]   # 0 = ohne Wortangabe
        for ziel, tag in (("suggestion", "Suggestion"), ("suggestion_fr", "SuggestionFR"), ("remark", "Remark"), ("remark_fr", "Remark-FR")):
            if (t := text(e, tag)):
                x[ziel] = t
        x["readings"] = [lesart(a) for a in e.iter("Alternative")]
        zahl["readings"] += len(x["readings"])
        zahl["versions"] += sum(len(q.get("followed_by", [])) for q in x["readings"])
        zahl["factors"] += sum(len(q.get("factors", [])) for q in x["readings"])
        if any(auffaellig(s) for q in [x, *x["readings"]] for s in q.values() if isinstance(s, str)):
            auffaellige[buch].append(e.get("Id"))
        buecher[buch][e.get("Id")] = x
    if dict(zahl) != ANZAHL:
        sys.exit(f"ERROR: Umfang weicht ab: {dict(zahl)}")
    args.ziel.mkdir(parents=True, exist_ok=True)
    for b in AT:
        E = buecher[b]
        stufen = collections.Counter(q["rating"] for x in E.values() for q in x["readings"] if "rating" in q)
        d = {
            "id": f"HOTTP-{b}", "type": "dataset", "kind": "textual_decisions", "status": "imported_unreviewed",
            "tags": ["TAG-TEXT-CRITICISM"],
            "title": "Hebrew Old Testament Text Project, Preliminary and Interim Report (UBS)",
            "book": b, "language": "he", "gloss_languages": ["en", "fr"],
            "bibliographic_source": "SRC-UBS-HOTTP", "method": "METHOD-UBS-HOTTP",
            "versification": "Hebräisch (refs); Navigationszählung KJV in nav, wo sie abweicht",
            "source": {
                "url": URL, "commit": COMMIT, "path": "HOTTP/HOTTP.XML", "sha256": SHA, "license": "CC BY-SA 4.0",
                "attribution": "Hebrew Old Testament Text Project (HOTTP), © United Bible Societies 1973-1980, 2003-2023, CC BY-SA 4.0",
                "changes_de": "Zitate aus RSV, NEB, BJ, LUT und TOB weggelassen, nur die Zuordnung übernommen; Auszeichnung vereinheitlicht; Stellen in Navigationszählung ergänzt.",
            },
            "format_de": "Felder je Eintrag: siehe scripts/import_hottp.py.",
            "limits_de": "Vorbericht von 1973–1980, kein Apparat: Die Zeugen sind nicht vollständig genannt. Die Bewertung gilt dem ältesten erreichbaren Text, nicht dem Urtext; "
                         "reine Vermutungen lehnte das Komitee grundsätzlich ab. Neuere Funde und Veröffentlichungen, etwa vieler Texte vom Toten Meer, sind nicht berücksichtigt.",
            "verification_de": "Maschinell übernommen; nicht am gedruckten Bericht und nicht an hebräischen Ausgaben geprüft.",
            "counts": {"entries": len(E), "readings": sum(len(x["readings"]) for x in E.values()), "ratings": {k: stufen[k] for k in sorted(stufen)}},
            "source_issues": auffaellige[b],
            "import": {"tool": "scripts/import_hottp.py", "imported_on": datetime.date.today().isoformat()},
            "entries": E,
        }
        if not d["source_issues"]:
            del d["source_issues"]
        p = args.ziel / f"HOTTP-{b}.json"
        if p.is_file():   # Datum behalten, wenn sich nichts geändert hat
            alt = json.loads(p.read_text(encoding="utf-8"))
            if {**alt, "import": None} == {**d, "import": None}:
                d["import"] = alt["import"]
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"PASS: {len(buecher)} Bücher, {dict(zahl)}, abweichende Zählung bei {sum('nav' in x for E in buecher.values() for x in E.values())} Einträgen, "
          f"Textreste in {sum(map(len, auffaellige.values()))} Einträgen")


if __name__ == "__main__":
    main()
