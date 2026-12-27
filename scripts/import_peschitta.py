#!/usr/bin/env python3
"""Import der Peschitta des Alten Testaments (syrisch) aus ETCBC/peshitta in die nicht kommerzielle Studienschicht.

Aufruf:
    python3 scripts/import_peschitta.py --quelle ORDNER [--laden]
    ORDNER enthält die Quelltexte in Umschrift (source/0.2/…, ohne Endung); --laden holt fehlende des festgelegten Commits.

Quelle: github.com/ETCBC/peshitta, Commit COMMIT. Laut docs/about.md stehen Text und Umwandlung unter CC BY-NC 4.0; die Datei
LICENSE (MIT) gilt nur für das Programm. Der Apparat der Leidener Ausgabe gehört Brill und ist in der Quelle nicht enthalten.
Deshalb ausschliesslich data-nc/. Die Prüfsummen stehen in FILES; bei einer Abweichung bricht der Lauf ab.

Ausgabe: data-nc/version-texts/PESH-<BUCH>.json (witness_transcription, edition ED-ETCBC-PESHITTA); Tobit und 1. Makkabäer je in
den zwei Fassungen A und B der Quelle.
- verses: Text je Vers in Zählung und Reihenfolge der Quelle, syrische Schrift. Keine Umrechnung in die Navigationszählung (KJV).
- extra_verses: Vers 0 (Überschriften) und in Dan 3 das Gebet Asarjas mit dem Lobgesang der drei Männer. Die Quelle zählt diese
  als 3,24–90 und beginnt danach nochmals mit 3,24; in verses steht die zweite Zählung, die dem aramäischen Text entspricht.
- repeated_numbers: Versnummern, die in der Quelle mehrmals stehen (geteilte oder umgestellte Verse), mit den einzelnen Teilen;
  in verses stehen die Teile in der Reihenfolge der Quelle hintereinander, wortgleiche nur einmal. Die aufbereiteten Fassungen
  der Quelle (plain, tf) enthalten bei diesen Versen nur den letzten Teil; darum gehen wir von source aus.
- verse_gaps: Versnummern, die in der Quelle innerhalb eines Kapitels fehlen (nicht einzeln geprüft).
- order_breaks: Stellen, an denen die Nummern in der Quelle nicht aufsteigen ([Vers davor, Vers danach]).
- dash_verses: Verse mit dem Zeichen «^_^_» der Quelle, hier «——»; dort nicht erklärt, möglicherweise eine Lücke.
- unexplained_marks: Zeichen, die nicht zum Text gehören und aus ihm entfernt sind.
Schrift: Umwandlung nach der Tabelle syriac_mapping (WIT) von Text-Fabric, mit zwei Abweichungen: Das freistehende «@» ist ein
Schmuckzeichen (✢, wie in der Tabelle syriac_mapping_pil) und nicht der Vokal Patah, «^_» ein Strich. Unbekannte Zeichen brechen
den Lauf ab. Punkte und Pluralzeichen (Seyame) bleiben erhalten; das Ergebnis ist nach NFC normalisiert.

Nicht importiert: Bücher ohne Code in scripts/refs.py (SKIPPED). Wortangaben (Grundform, Bestimmung) hat die Quelle nicht.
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

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402

COMMIT = "9850f5addade26f681334aa475570bef9b0b440a"
REPO = "https://github.com/ETCBC/peshitta"
# Datei der Quelle -> (Kennung, Verseinträge, SHA-256)
FILES = {
    "Genesis": ("GEN", 1533, "e764e4061ad5781fc233626516c9c5c58fde873f12b3be6ba920ea31448a9855"),
    "Exodus": ("EXO", 1213, "abe93f00f1c120f418a07b35f52533d48862a7e2892ef03127e3418ce95ae4ad"),
    "Leviticus": ("LEV", 859, "de97e2e081ba9ce247d8f3b3548d59b4599733e0f7a7bd575b4ef7f1b220727c"),
    "Numbers": ("NUM", 1289, "4e9e15e3d0bfe633ce054da4971a95803d4224efb9ee3c78e2ba2d53188d1e01"),
    "Deuteronomy": ("DEU", 961, "24b25e47f2fde314789dda24acd860f8331159059a06c606d33e3c7b85dcd8d4"),
    "Joshua": ("JOS", 659, "05d9e7962febccc56bac04562602a4f39907027ca80447337cd18228b4eed703"),
    "Judges": ("JDG", 617, "b2de8b04f8ea1a5622b679f4c69882038614b86a387681c7aef024f5f7eb6d74"),
    "Ruth": ("RUT", 86, "c86e518f19db7556ff592137a4844d9e652dded46895e43807a5ab1082ae3538"),
    "1Samuel": ("1SA", 809, "92e2975f412ca7c9b2e3a66a8ddaf408240fd5e7c949919e3704bd0919e17346"),
    "2Samuel": ("2SA", 693, "b92c056a1d3fbfd90833704a34589936fe97c50f6ff3c0a3ef632787e32d3c71"),
    "1Kings": ("1KI", 816, "1b656579b29b9ad70ae07c222eb35ba524edb043206f8a37b2c05ab20394e50e"),
    "2Kings": ("2KI", 719, "1c45c436fe3dd4e930e5dbe1855d7d2c8dc6e40f3bc52601536364dfb9efbe78"),
    "1Chronicles": ("1CH", 895, "7d39b10bee52372c7d1270b8aa4c714b19506ae02ba6ec64407bede8cdf76f61"),
    "2Chronicles": ("2CH", 768, "7a7f0909cb25a6d216af60ce656ccb2953c67aa16d145b884c124b7648f7f7be"),
    "Ezra": ("EZR", 280, "4763dc1d0bc6d92397ec1a3b28f5f705866d67f22c9b12c1ca56f1288737964b"),
    "Nehemia": ("NEH", 405, "6230a3788fcf9fe37363729aac6cf807d4c84933f62a94442fa735e0a1f3706f"),
    "Esther": ("EST", 168, "4c257a84a499e34d82bb7154f34713b6cbaec56a839059a43a02fc0f08d43569"),
    "Job": ("JOB", 1065, "ee6036b869ea8addf63ed79b57ececa3759c1ca30be9d102d002bf5f0d26a579"),
    "Psalms": ("PSA", 2457, "2e5260cedadb81fa528877fc388e71ea75267b59bdf97d56168a99c080412df0"),
    "Proverbs": ("PRO", 914, "3bad368fef752e84b9ee4a1b82ea0675a4d95e95e376e01ef53e96749544b13e"),
    "Ecclesiastes": ("ECC", 222, "dae3edd0f200701c867ee61343f7b1ef02d78c2bf0a15f739f18c83d7a511d9f"),
    "Song_of_Songs": ("SNG", 117, "70e622a5ef03e7a4d412f124ecbf48f9e24e4ba0113fac0d0b58ee8c9466ccb2"),
    "Isaiah": ("ISA", 1290, "7618717bf69e6b453cd0ca08512aa1803397ec7eb69ceaee54415915cf54009e"),
    "Jeremiah": ("JER", 1370, "850be06cd331f6ec9e82f8d5d36c6ed1ccce13435ef61ca9382a3b850bd03825"),
    "Lamentations": ("LAM", 154, "94b47dfe2a73a13d5312b720794f19b54cb91eab944a7169000973d1a59dcd60"),
    "Ezekiel": ("EZK", 1271, "969875c93ee883be799cc29528d59ce7d5fa28b0f8ba7da59a8038bd2a2a3f19"),
    "Daniel": ("DAN", 422, "9026d2a3a1c598714cfa8e6a0412eaa98a252e75e030c30aa8c7f47c587ad3d0"),
    "Hosea": ("HOS", 197, "a759f6d9091f732af2dec793b4270d0a4071ac434bca63466f440af8ee01bfe3"),
    "Joel": ("JOL", 73, "954c7e0831940955213907833753f26933b8980255825237d3f3ae1702a6e6d0"),
    "Amos": ("AMO", 146, "c919480955de738f0c54e4027cad982a043badb1243183d063269cf0bf0991a0"),
    "Obadiah": ("OBA", 21, "793c79708e28f5f8d6946695f41e744dd47e5631a5614ca79906c0c03e065e7a"),
    "Jonah": ("JON", 48, "96f03b452fba3df82e0cd459b15acb315717ab47af60b6ea19d3acfce05a5dc7"),
    "Micah": ("MIC", 105, "479c468247b3ba51f9f0b5998b09dab6ce2e1ff100cf1a569d1c32cc2638518e"),
    "Nahum": ("NAM", 47, "88faf2226da617574fdbc0dcf637b3f20bf8623d3df444de3a9db20ce8170771"),
    "Habakkuk": ("HAB", 56, "8006e340af27d10ab61ff0c9a31848dd66959a7574c4865857a04c065449f81d"),
    "Zephaniah": ("ZEP", 53, "fabd3c47ac931a276969e0a5c88162e585665908030b326a0bb4b40cb25885a7"),
    "Haggai": ("HAG", 38, "ab346edfa3bf14d1b09071cdcdf7cdd76638552f0c6fb9e51777cbc3327414e7"),
    "Zechariah": ("ZEC", 211, "d6cfc374399c6d76260b68f57728b9720c7da90a9479c8cdda109c441ab93c98"),
    "Malachi": ("MAL", 55, "76a82814d0234ef96f97d1f58b255926251dc4e6f7164f08b3677bfc587c3da5"),
    "Tobit_A": ("TOB-A", 244, "b7814d6c917dd1bfdc8c0ceb1565f1ec485cbcb074bc4ba7cd40325e8788a6bd"),
    "Tobit_B": ("TOB-B", 99, "a71ff76fc6e01f226c17051cbf562ca774a82732c59dbc358f733734e3229d6f"),
    "Judith": ("JDT", 341, "d0b70053899d24b80db2aa0d82bb956e5d818366c61981d602fa91b71ef021f7"),
    "Wisdom_of_Solomon": ("WIS", 436, "487b32dc5f8f7d9281575858cd5d0e9655b38830912c95379ff1a66b2e989659"),
    "Sirach": ("SIR", 1290, "81f5eb9c142df36fd8b49d5d5c39273dc58a800bb50970f603c83a6873f1ef89"),
    "Baruch": ("BAR", 141, "66754c33edaef725b7afa8a693955e748e67cd6e7311ece85228f3957619187d"),
    "1Maccabees_A": ("1MA-A", 836, "5b9e4836d965d427e676351eb280936b62f0f3e3d40b369a84a580fcd351a3d6"),
    "1Maccabees_B": ("1MA-B", 908, "0c5ac705c59662a8fa75c2db4ce0441af9ea675723402241a212e52cb034be29"),
    "2Maccabees": ("2MA", 555, "869434f772336d898f33bcb5b42426314354025838c857d79610e86bc567c0b0"),
}
SKIPPED = ["3Esdras", "4Esdras", "3Maccabees", "4Maccabees", "Apocalypse_of_Baruch", "Apocryphal_Psalms", "Apocryphal_Psalms_A",
           "Apocryphal_Psalms_B", "Bel_and_the_Dragon", "Letter_of_Baruch_A", "Letter_of_Baruch_B", "Letter_of_Jeremiah", "Odes",
           "Prayer_of_Manasseh_A", "Prayer_of_Manasseh_B", "Psalms_of_Solomon", "Susanna"]
SIGNS = {
    ">": "ܐ", "B": "ܒ", "G": "ܓ", "D": "ܕ", "H": "ܗ", "W": "ܘ", "Z": "ܙ", "X": "ܚ", "V": "ܛ", "J": "ܝ", "K": "ܟ", "L": "ܠ",
    "M": "ܡ", "N": "ܢ", "S": "ܣ", "<": "ܥ", "P": "ܦ", "Y": "ܨ", "Q": "ܩ", "R": "ܪ", "C": "ܫ", "T": "ܬ", " ": " ",
    '"': "\u0308", "#": "\u0323", "^": "\u0307", "^!": "\u0743",  # Seyame, Punkt unten, Punkt oben, zwei Punkte oben
    "=.": ".", "=:": ":", "=/": "\u0707", "=\\": "\u0706", "#\\": "\u0709", "^:": "\u0703", "^\\": "\u0708",
    "*": "\u0700", ".": "\u00b7", "o": "\u2022", "@": "\u2722", "_": "\u2014", "^_": "\u2014",
}
TOKEN = re.compile(r"=[.:/\\]|\^_|[\^#][!:\\]|.")
NOTES = {
    "DAN": "Kapitel 3 enthält in dieser Übersetzung zusätzlich das Gebet Asarjas und den Lobgesang der drei Männer (extra_verses 3.24 bis 3.90).",
    "PSA": "Verszählung wie im hebräischen Text. Die Psalmüberschriften fehlen; wo sie dort eigene Verse sind, fehlt hier Vers 1 (und teils 2). "
           "Am Ende fehlen ausserdem [[PSA.60.14]] und [[PSA.72.20]].",
    "JOS": "[[JOS.10.43]] fehlt am Ende des Kapitels.",
    "1CH": "Viele Verse des hebräischen Texts fehlen (verse_gaps), an Kapitelenden auch [[1CH.2.55]] und [[1CH.25.30-1CH.25.31]].",
    "2CH": "Statt [[2CH.11.1-2CH.12.12]] steht hier Text aus 1. Könige ([[1KI.12.21-1KI.12.30]], [[1KI.13.34]], [[1KI.14.1-1KI.14.9]]); die Quelle zählt ihn "
           "als 10,21–34 und 11,1–9. Diese Nummern entsprechen also nicht den gleichen Versen im hebräischen Text. Am Ende von Kapitel 4 fehlen [[2CH.4.19-2CH.4.22]].",
    "TOB-A": "Fassung A der Quelle; was A und B bezeichnen, erklärt die Quelle nicht.",
    "TOB-B": "Fassung B der Quelle, nur Teile des Buchs; was A und B bezeichnen, erklärt die Quelle nicht.",
    "1MA-A": "Fassung A der Quelle; was A und B bezeichnen, erklärt die Quelle nicht.",
    "1MA-B": "Fassung B der Quelle; was A und B bezeichnen, erklärt die Quelle nicht.",
}


def syriac(text, where):
    out = []
    for t in TOKEN.findall(text):
        if t not in SIGNS:
            sys.exit(f"ERROR: {where}: unbekanntes Zeichen {t!r} in {text!r}")
        out.append(SIGNS[t])
    return unicodedata.normalize("NFC", "".join(out))


def entries(raw):
    """Quelltext -> [(kapitel, vers, text in Umschrift)] in der Reihenfolge der Quelle."""
    out = []
    for line in raw.decode("utf-8").split("\n"):
        if line.startswith("%verse "):
            m = re.fullmatch(r"%verse (\d+),(\d+)", line)
            if not m:
                sys.exit(f"ERROR: Verszeile {line!r}")
            out.append((int(m[1]), int(m[2]), []))
        elif line.strip() and not line.startswith("%"):
            if not out:
                sys.exit(f"ERROR: Text vor dem ersten Vers: {line!r}")
            out[-1][2].append(line.strip())
    return [(c, v, " ".join(" ".join(t).split())) for c, v, t in out]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quelle", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data-nc/version-texts")
    a = ap.parse_args()
    a.ziel.mkdir(parents=True, exist_ok=True)
    total = size = 0
    for name, (tid, expected, want) in FILES.items():
        path, f = f"source/0.2/{name}", a.quelle / name
        if not f.exists():
            if not a.laden:
                sys.exit(f"ERROR: {f} fehlt (--laden)")
            f.write_bytes(urllib.request.urlopen(f"https://raw.githubusercontent.com/ETCBC/peshitta/{COMMIT}/{path}", timeout=60).read())
        raw = f.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        if sha != want:
            sys.exit(f"ERROR: {name} hat SHA-256 {sha}, erwartet {want}")
        code, src = tid[:3], entries(raw)
        if len(src) != expected:
            sys.exit(f"ERROR: {name}: {len(src)} Verseinträge, erwartet {expected}")
        extra, marks, parts, order = {}, {}, {}, []
        if code == "DAN":  # erste Zählung 3,24–90: Gebet Asarjas und Lobgesang
            starts = [i for i, (c, v, _) in enumerate(src) if (c, v) == (3, 24)]
            for c, v, t in src[starts[0]:starts[1]]:
                if f"{c}.{v}" in extra:
                    sys.exit(f"ERROR: DAN {c}.{v} im Zusatz doppelt")
                extra[f"{c}.{v}"] = syriac(t, f"DAN.{c}.{v}")
            del src[starts[0]:starts[1]]
        dashes = []
        for c, v, t in src:
            ref = f"{code}.{c}.{v}"
            if t.startswith("A "):  # Jos 21,37
                marks[ref], t = "A", t[2:]
            s = syriac(t, ref)
            if not s:
                sys.exit(f"ERROR: {ref} ohne Text")
            if v == 0:
                extra[f"{c}.{v}"] = s
                continue
            refs.parse(ref)
            if "——" in s and ref not in dashes:
                dashes.append(ref)
            parts.setdefault(ref, []).append(s)
            order.append((c, v))
        verses = {r: " ".join(dict.fromkeys(p)) for r, p in parts.items()}
        have, gaps = set(order), []
        for c in sorted({c for c, _ in order}):
            gaps += [f"{code}.{c}.{v}" for v in range(1, max(v for k, v in order if k == c)) if (c, v) not in have]
        out = a.ziel / f"PESH-{tid}.json"
        old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        rec = {"id": f"PESH-{tid}", "type": "witness_transcription", "status": "imported_unreviewed",
               "tags": ["TAG-TEXT-CRITICISM"], "edition": "ED-ETCBC-PESHITTA", "bibliographic_source": "SRC-ETCBC-PESHITTA", "language": "syc",
               "versification": "Peschitta (ETCBC, nach der Leidener Ausgabe)",
               "encoding": "Syrische Schrift (Unicode, NFC) mit den Punkten und Pluralzeichen der Quelle, ohne Vokalzeichen",
               "verse_count": len(verses),
               "word_count": sum(bool(re.search("[\u0710-\u072c]", w)) for t in [*verses.values(), *extra.values()] for w in t.split()),
               "source": {"url": REPO, "path": path, "upstream_commit": COMMIT, "sha256": sha,
                          "license": "CC BY-NC 4.0 (Creative Commons Attribution-NonCommercial 4.0 International)",
                          "attribution": "Willem Th. van Peursen, Geert Jan Veldman, Constantijn Sikkel, Hannes Vlaardingerbroek, Dirk Roorda: ETCBC/peshitta, "
                                         "https://doi.org/10.5281/zenodo.1463675; Text nach The Old Testament in Syriac according to the Peshiṭta Version "
                                         "(Peshitta Institute, Brill) bzw. dem Codex Ambrosianus",
                          "changes_de": "Aus der Umschrift der Quelle in syrische Schrift umgesetzt, Zeilen zu Versen verbunden; mehrfach vergebene "
                                        "Versnummern zusammengeführt (Teile in repeated_numbers).",
                          "imported_at": (old.get("source") or {}).get("imported_at") or datetime.date.today().isoformat()},
               "verification_de": "Laut Quelle durch Texterkennung aus der gedruckten Ausgabe gewonnen; nicht am Druck oder an der Handschrift geprüft."}
        if tid in NOTES:
            rec["note_de"] = NOTES[tid]
        rec["verse_gaps"] = gaps
        rec["order_breaks"] = [[f"{code}.{x[0]}.{x[1]}", f"{code}.{y[0]}.{y[1]}"] for x, y in zip(order, order[1:]) if y < x]
        for field, value in (("repeated_numbers", {r: p for r, p in parts.items() if len(p) > 1}), ("dash_verses", dashes),
                             ("unexplained_marks", marks), ("extra_verses", extra)):
            if value:
                rec[field] = value
        rec["verses"] = verses
        out.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        total += len(verses)
        size += out.stat().st_size
        print(f"{tid:6}{len(verses):5} Verse {rec['word_count']:6} Wörter  Zusatzverse {len(extra):3}  Nummern fehlen {len(gaps):3}  "
              f"mehrfach {len(rec.get('repeated_numbers', {})):2}  umgestellt {len(rec['order_breaks']):2}")
    print(f"PASS: {len(FILES)} Texte, {total} Verse, {size / 1e6:.1f} MB; nicht importiert (kein Buchcode): {', '.join(SKIPPED)}")


if __name__ == "__main__":
    main()
