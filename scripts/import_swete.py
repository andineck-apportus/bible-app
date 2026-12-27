#!/usr/bin/env python3
"""Import der Septuaginta nach H. B. Swete (The Old Testament in Greek, Cambridge) aus First1KGreek.

Aufruf:
    python3 scripts/import_swete.py --first1k ORDNER [--laden]
    ORDNER enthält die TEI-Dateien (tlg0527.tlg….xml); --laden holt fehlende Dateien des festgelegten Commits.

Quelle: github.com/OpenGreekAndLatin/First1KGreek, Commit COMMIT, Lizenz CC BY-SA 4.0. Prüfsummen stehen in
data/witness-texts/SWETE-*.json (source.sha256); bei einem späteren Lauf bricht eine Abweichung ab.

Ausgabe: data/witness-texts/SWETE-<BUCH>.json (witness_transcription, edition ED-SWETE), Lizenz CC BY-SA 4.0.
- verses: Text je Vers in der Zählung Swetes (Feld versification). Sie weicht von der Navigationszählung (KJV) ab,
  vor allem in den Psalmen und in Jeremia; eine Umrechnung ist hier bewusst nicht enthalten.
- extra_verses: Verse mit Buchstaben (z. B. 1 Kön 2,35a) und Vorspann, die unsere Stellenangaben nicht kennen.
- verse_gaps: Versnummern, die in der Datei fehlen. Das kann am Text der Handschrift liegen (Codex Vaticanus) oder an
  einer fehlenden Versmarke; dann steht der Text beim Vers davor. Nicht einzeln geprüft.
- corrected_numbers: falsch gelesene Versnummern, die zwischen ihren Nachbarn eindeutig sind (19, 220, 21 -> 20). Nicht
  eindeutige stehen mit der Nummer der Quelle in extra_verses.
- unplaced_text: Text ausserhalb der Versmarken (Psalmtitel, Vorrede zu Sirach …) mit dem Vers davor.
- suspect_verses: Verse mit Ziffern, lateinischen Buchstaben oder Klammern, also sicheren Spuren der Texterkennung oder
  einer im Text stehenden Versnummer. Andere Lesefehler sind nicht erkannt.
Änderungen am Text: Rand- und Fussnoten, Überschriften und Zeilenmarken entfernt, Leerräume vereinheitlicht, lateinische
Buchstaben in griechischen Wörtern durch die gleich aussehenden griechischen ersetzt (Zahl je Buch in homoglyphs_fixed).
Lesefehler der Texterkennung sind sonst nicht berichtigt.

Nicht importiert: der Prediger (fehlt in der Quelle), Bücher ohne Code in scripts/refs.py (1 Esdras, 3–4 Makkabäer, Oden,
Psalmen Salomos, Brief Jeremias, Susanna, Bel) sowie die Grammatikangaben von QuantForgeSoftware/lxx: Stichprobe gegen
CATSS (Exodus, Rut, 1 Könige) Grundform zu rund 90 %, Fall und Zahl nur zu rund 80 % gleich.
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402

COMMIT = "7d1ceb0a8849a07f79705836bd573917432bd173"
REPO = "https://github.com/OpenGreekAndLatin/First1KGreek"
# Buch -> (TLG-Nummer, Datei). Sirach: grc1 ist die Ausgabe von Hart; Jesaja: grc2 ist die Ausgabe von Ottley.
BOOKS = {"GEN": "001", "EXO": "002", "LEV": "003", "NUM": "004", "DEU": "005", "JOS": "006", "JDG": "008", "RUT": "010",
         "1SA": "011", "2SA": "012", "1KI": "013", "2KI": "014", "1CH": "015", "2CH": "016", "EZR": "018", "NEH": "018",
         "EST": "019", "JDT": "020", "TOB": "021", "1MA": "023", "2MA": "024", "PSA": "027", "PRO": "029", "SNG": "031",
         "JOB": "032", "WIS": "033", "SIR": "034", "HOS": "036", "AMO": "037", "MIC": "038", "JOL": "039", "OBA": "040",
         "JON": "041", "NAM": "042", "HAB": "043", "ZEP": "044", "HAG": "045", "ZEC": "046", "MAL": "047", "ISA": "048",
         "JER": "049", "BAR": "050", "LAM": "051", "EZK": "053", "DAN": "056", "DAN-TH": "057"}
TEI = "{http://www.tei-c.org/ns/1.0}"
LATIN = str.maketrans("ABEZHIKMNOPTYXovu", "ΑΒΕΖΗΙΚΜΝΟΡΤΥΧονυ")
NOTES = {
    "EZR": "Bei Swete 2 Esdras 1–10.",
    "NEH": "Bei Swete 2 Esdras 11–23; Kapitel um 10 zurückgezählt.",
    "DAN": "Ältere griechische Fassung (Swete: ΚΑΤΑ ΤΟΥΣ Οʹ).",
    "DAN-TH": "Fassung, die unter dem Namen Theodotions überliefert ist (Swete: ΘΕΟΔΟΤΙΩΝ).",
    "JER": "Kapitelfolge der griechischen Fassung; ab Kapitel 25 anders als im hebräischen Text.",
    "PSA": "Griechische Psalmenzählung: ab Psalm 10 meist eine Nummer tiefer als im hebräischen Text; mit Psalm 151.",
}


def is_greek(ch):
    return "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff"


def fix_homoglyphs(text):
    """Lateinische Buchstaben nur in Wörtern ersetzen, die auch griechische enthalten. -> (text, zahl)"""
    count = 0

    def word(m):
        nonlocal count
        w = m[0]
        if any(is_greek(c) for c in w):
            new = w.translate(LATIN)
            count += sum(a != b for a, b in zip(w, new))
            return new
        return w
    return re.sub(r"\S+", word, text), count


def text_of(el):
    """Text ohne Noten, Überschriften und verschachtelte Abschnitte."""
    out = [el.text or ""]
    for ch in el:
        tag = ch.tag.replace(TEI, "")
        if tag not in ("note", "head", "div"):
            out.append(text_of(ch))
        if tag in ("l", "p", "lg"):
            out.append(" ")
        out.append(ch.tail or "")
    return "".join(out)


def clean(text):
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s+", " ", text).strip()
    return re.sub(r" ([,.;·:])", r"\1", text)


def loose_text(el):
    """Text eines Kapitels oder der Ausgabe ausserhalb der Versmarken: [(vers davor, text)]"""
    out, last, buf = [], None, [el.text or ""]

    def flush():
        t = fix_homoglyphs(clean(" ".join(buf)))[0]
        if t:
            out.append((last, t))
        buf.clear()
    for ch in el:
        tag = ch.tag.replace(TEI, "")
        if tag == "div":
            flush()
            last = ch.get("n")
        elif tag not in ("note", "head"):
            buf.append(text_of(ch))
        buf.append(ch.tail or "")
    flush()
    return out


def fix_numbers(nums):
    """Nummern der Verse -> [(quelle, nummer oder None)]; None: falsch gelesen und nicht eindeutig."""
    out = []
    for i, n in enumerate(nums):
        new = n
        if n.isdigit() and 0 < i < len(nums) - 1 and nums[i + 1].isdigit() and (out[-1][1] or "").isdigit():
            a, x, b = int(out[-1][1]), int(n), int(nums[i + 1])
            if i + 2 < len(nums) and nums[i + 2].isdigit() and not a < b < a + 4:
                b = int(nums[i + 2]) - 1  # zwei falsche Nummern hintereinander
            if a + 1 < b < a + 4 and not a < x < b:
                new = str(a + 1) if b == a + 2 else None
        out.append((n, new))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--first1k", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data/witness-texts")
    args = ap.parse_args()
    total = 0
    for book, nr in BOOKS.items():
        name = f"tlg0527.tlg{nr}.1st1K-grc{2 if book == 'SIR' else 1}.xml"
        path, f = f"data/tlg0527/tlg{nr}/{name}", args.first1k / name
        if not f.exists():
            if not args.laden:
                sys.exit(f"ERROR: {f} fehlt (--laden)")
            f.write_bytes(urllib.request.urlopen(f"https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/{COMMIT}/{path}", timeout=60).read())
        raw = f.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        out = args.ziel / f"SWETE-{book}.json"
        old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        if old and old["source"]["sha256"] != sha:
            sys.exit(f"ERROR: {name} hat SHA-256 {sha}, erwartet {old['source']['sha256']}")
        root = ET.fromstring(raw)
        head = " ".join(root.find(f"{TEI}teiHeader").itertext())
        if "Swete" not in head:
            sys.exit(f"ERROR: {name} ist nicht die Ausgabe von Swete")
        code, verses, extra, gaps, fixed, corrected = book[:3], {}, {}, [], 0, {}
        unplaced = [{"chapter": None, "after": v, "text": t} for d in root.iter(f"{TEI}div") if d.get("type") == "edition"
                    for v, t in loose_text(d)]
        for ch in root.iter(f"{TEI}div"):
            if ch.get("subtype") != "chapter":
                continue
            c = ch.get("n")
            if code in ("EZR", "NEH"):
                if (int(c) > 10) != (code == "NEH"):
                    continue
                c = str(int(c) - (10 if code == "NEH" else 0))
            nums = []
            unplaced += [{"chapter": c, "after": v, "text": t} for v, t in loose_text(ch)]
            divs = [v for v in ch.iter(f"{TEI}div") if v.get("subtype") == "verse"]
            for v, (src_n, n) in zip(divs, fix_numbers([v.get("n") for v in divs])):
                if n is None:
                    n = src_n + "?"
                elif n != src_n:
                    corrected[f"{code}.{c}.{n}"] = src_n
                text, k = fix_homoglyphs(clean(text_of(v)))
                fixed += k
                if not text:
                    continue
                if c.isdigit() and n.isdigit():
                    nums.append(int(n))
                    key = refs.parse(f"{code}.{int(c)}.{int(n)}") and f"{code}.{int(c)}.{int(n)}"
                    if key in verses:
                        sys.exit(f"ERROR: {key} doppelt")
                    verses[key] = text
                else:
                    extra[f"{c}.{n}"] = text
            if nums:
                gaps += [f"{code}.{int(c)}.{n}" for n in range(1, max(nums)) if n not in nums]
        words = sum(len(t.split()) for t in [*verses.values(), *extra.values()])
        rec = {"id": f"SWETE-{book}", "type": "witness_transcription", "status": "imported_unreviewed",
               "tags": ["TAG-TEXT-CRITICISM"], "edition": "ED-SWETE", "bibliographic_source": "SRC-SWETE", "language": "grc",
               "versification": "LXX (Swete)", "encoding": "Ausgabentext mit Akzenten (TEI von First1KGreek)",
               "verse_count": len(verses), "word_count": words,
               "source": {"url": REPO, "path": path, "upstream_commit": COMMIT, "sha256": sha, "license": "CC BY-SA 4.0",
                          "attribution": "H. B. Swete, The Old Testament in Greek (Cambridge University Press); digitale Fassung: Open Greek and Latin Project, First1KGreek",
                          "changes_de": "Noten, Überschriften und Zeilenmarken entfernt, Leerräume vereinheitlicht, lateinische durch gleich aussehende griechische Buchstaben ersetzt.",
                          "imported_at": (old.get("source") or {}).get("imported_at") or datetime.date.today().isoformat()},
               "verification_de": "Texterkennung mit Lesefehlern; nicht an der gedruckten Ausgabe geprüft.",
               "homoglyphs_fixed": fixed}
        if book in NOTES:
            rec["note_de"] = NOTES[book]
        rec["verse_gaps"] = gaps
        if corrected:
            rec["corrected_numbers"] = corrected
        rec["suspect_verses"] = [k for k, t in verses.items() if re.search(r"[0-9A-Za-z\[\]()|?¹²³⁰-⁾]", t)]
        if unplaced:
            rec["unplaced_text"] = unplaced
        if extra:
            rec["extra_verses"] = extra
        rec["verses"] = verses
        out.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        total += len(verses)
        print(f"{book:7}{len(verses):5} Verse {words:6} Wörter  Zusatzverse {len(extra):3}  Nummern fehlen {len(gaps):3}  ersetzt {fixed}  verdächtig {len(rec['suspect_verses'])}  ohne Vers {len(unplaced)}  Nummern berichtigt {corrected or ''}")
    print(f"PASS: {len(BOOKS)} Texte, {total} Verse")


if __name__ == "__main__":
    main()
