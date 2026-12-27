#!/usr/bin/env python3
"""Import frei lizenzierter koptischer Bibeltexte (sahidisch und bohairisch).

Aufruf:
    python3 scripts/import_koptisch.py --quelle ORDNER [--laden]
    ORDNER enthält die Archive und Verzeichnisse aus SOURCES; --laden holt fehlende.

Quellen und Rechte (geprüft 2026-12-27; Prüfsummen in SOURCES, eine Abweichung bricht den Lauf ab):
- Coptic Scriptorium, github.com/CopticScriptorium/corpora, Commit COMMIT. Die Lizenz steht je Datei im Kopf und wird beim Lauf
  geprüft: sahidic.ot, bohairic.ot, bohairic.nt und sahidic.jonah CC BY-SA 4.0; bohairic.mark, bohairic.1corinthians,
  bohairic.habakkuk und bohairic.jonah «Coptic text is in public domain», Dateien CC BY 4.0.
- CrossWire, Modul CopSahBible2 1.3 («DistributionLicense=Creative Commons: by-sa», ohne Versionsangabe): sahidisches NT des
  Instituts für neutestamentliche Textforschung in Münster (INTF). Nur mit --mit-intf: Das INTF hat die Lizenz nicht bestätigt.
- CrossWire, Modul CopSahHorner 1.5 («DistributionLicense=Public Domain»): sahidisches NT nach G. W. Horner.

Ausgabe: data/version-texts/<KENNUNG>.json (witness_transcription)
- COPT-SA-<BUCH>: sahidisch; AT nach der Digital Edition of the Coptic Old Testament (Göttingen); NT nach INTF (ohne Judas) nur mit --mit-intf.
- COPT-SA-HORNER-<BUCH>: sahidisches NT nach Horner, alle 27 Bücher.
- COPT-SA-THOMPSON-JON: Jona sahidisch, von Coptic Scriptorium nach Thompson (1913) und der Handschrift bearbeitet; eigener Text.
- COPT-BO-<BUCH>: bohairisch; Markus, 1 Korinther, Habakuk und Jona aus den von Hand bearbeiteten Dateien, sonst automatisch
  aufbereitete Fassung.
Felder:
- verses: Text je Vers in der Zählung der Quelle (Feld versification), keine Umrechnung in die Navigationszählung (KJV).
- empty_verses: Verse, für die die Quelle nur ein Auslassungszeichen oder nichts hat, mit diesem Zeichen.
- verse_gaps: Versnummern, die in der Quelle innerhalb eines Kapitels fehlen; missing_chapters: fehlende Kapitel. Beides liegt im
  Sahidischen meist an der lückenhaften Überlieferung; nicht einzeln geprüft.
- extra_verses: Vers 0 (Psalmtitel, Vorspann der Klagelieder) und Teile, die keine eindeutige Stellenangabe haben (Daniel).
- section_map (Daniel bohairisch): Die Quelle zählt 19 Abschnitte statt der Kapitel. Wo ein Abschnitt einem Kapitel entspricht,
  steht er unter dem Kapitel; die Zuordnung steht hier.
- superscription, subscription: Über- und Unterschriften der Bücher ausserhalb der Verse.
- supplied_words: Wörter, die die Quelle aus einem anderen Zeugen oder als Vermutung ergänzt (Wortindex ab 0, Herkunft).
- encoding_fixes: berichtigte Zeichenfehler der Datei mit dem Wortlaut der Quelle, je Vers (siehe fix_word und SPLITS).
- suspect_verses: Verse mit Zeichen, die nicht zum Text gehören (lateinische Buchstaben, Ziffern, Ersatzzeichen).
Änderungen am Text: Wortgruppen der Quelle mit Leerschlag verbunden, Leerschlag vor Satzzeichen entfernt, Wortangaben und
Seiten-/Zeilenangaben weggelassen. Klammern und Striche der Ausgaben bleiben: [ ] zerstört oder ergänzt, [...] Lücke.

Nicht importiert: Bücher ohne Code in scripts/refs.py (SKIPPED); sahidic.ruth (älterer Stand desselben Textes wie sahidic.ot) und
das AT in CopSahBible2 (Teilmenge von sahidic.ot); die Wortangaben (Grundform, Wortart). Aus rechtlichen Gründen nicht importiert:
Sahidica (J. Warren Wells; auch als sahidica.nt, .mark und .1corinthians im Coptic Scriptorium und als CopSahidica bei CrossWire).
"""
import argparse
import collections
import datetime
import hashlib
import html
import json
import pathlib
import re
import struct
import sys
import urllib.parse
import urllib.request
import zipfile
import zlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402

COMMIT = "6fb51458e7156dd5387c2b2dca207aac1692e4d0"
REPO = "https://github.com/CopticScriptorium/corpora"
RAW = f"https://raw.githubusercontent.com/CopticScriptorium/corpora/{COMMIT}/"
CROSSWIRE = "https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/"
# Kennung -> (Pfad im Repository bzw. Adresse, Dateien eines Verzeichnisses, SHA-256; bei Verzeichnissen über alle Dateien in Folge)
SOURCES = {
    "sahidic.ot": ("sahidic.ot/sahidic.ot_TT.zip", None, "1a59a0b1e07149718c9feb0ba1d6ea45f3883a3ed5b0afb4408c13d0b5bd0f21"),
    "bohairic.ot": ("bohairic.ot/bohairic.ot_TT.zip", None, "b4ee85b361ee60053206d84a7dd1b9ebb69536d1ee9b29fac481f7ae1ea72d0a"),
    "bohairic.nt": ("bohairic.nt/bohairic.nt_TT.zip", None, "f723bc422263e65b805c899b71573a53a512f1a4a114d0c82db6c522c2eaeddf"),
    "sahidic.jonah": ("sahidic.jonah/sahidic.jonah_TT/", ("Jonah", 4), "8e0ab6d49b77bac229de4cca6bf77396c8c440039401d6421b3fac7fe339b096"),
    "bohairic.jonah": ("bohairic-jonah/bohairic.jonah_TT/", ("bohairic.Jonah", 4), "612e657801ab60f173de06fd93082aca20d05b60e45e7d2f85235ff64be12bee"),
    "bohairic.habakkuk": ("bohairic-habakkuk/bohairic.habakkuk_TT/", ("bohairic.Habakkuk", 3), "5d9199357246732a338551871095e7c8f8948b845b930f95f904659f909539a2"),
    "bohairic.mark": ("bohairic.mark/bohairic.mark_TT/", ("bohairic.Mark", 16), "fee0cfcfbffa37eaa2751d8d5e97b81d93cf9eaef1fa47384b6160eba82a5b58"),
    "bohairic.1corinthians": ("bohairic.1corinthians/bohairic.1corinthians_TT/", ("bohairic.1Cor", 16), "c6df6fafb56744ef7dc9e8c13a32f5b4cbacda871b4a99de8859d87083ed7a43"),
    "CopSahBible2": (CROSSWIRE + "CopSahBible2.zip", None, "215a867dfc800b63bf94ee70f1660d3dd94f17da564ccb9ae2b38c033fc33719"),
    "CopSahHorner": (CROSSWIRE + "CopSahHorner.zip", None, "4f074891e60cab8e59cb8ebaa64cb207ae990ae78270df5be290fb0a8e7d2132"),
}
GOLD = {"MRK": "bohairic.mark", "1CO": "bohairic.1corinthians", "HAB": "bohairic.habakkuk", "JON": "bohairic.jonah"}
OT = {"GEN": 1, "EXO": 2, "LEV": 3, "NUM": 4, "DEU": 5, "JOS": 6, "JDG": 7, "RUT": 8, "1SA": 9, "2SA": 10, "1KI": 11, "2KI": 12,
      "1CH": 13, "2CH": 14, "EST": 17, "JOB": 18, "PSA": 19, "PRO": 20, "ECC": 21, "SNG": 22, "ISA": 23, "JER": 24, "LAM": 25,
      "EZK": 26, "DAN": 27, "HOS": 28, "JOL": 29, "AMO": 30, "OBA": 31, "JON": 32, "MIC": 33, "NAM": 34, "HAB": 35, "ZEP": 36,
      "HAG": 37, "ZEC": 38, "MAL": 39, "TOB": 67, "JDT": 68, "WIS": 70, "SIR": 71, "BAR": 72, "2MA": 78}
NT = ["MAT", "MRK", "LUK", "JHN", "ACT", "ROM", "1CO", "2CO", "GAL", "EPH", "PHP", "COL", "1TH", "2TH", "1TI", "2TI", "TIT", "PHM",
      "HEB", "JAS", "1PE", "2PE", "1JN", "2JN", "3JN", "JUD", "REV"]
OSIS = ["Matt", "Mark", "Luke", "John", "Acts", "Rom", "1Cor", "2Cor", "Gal", "Eph", "Phil", "Col", "1Thess", "2Thess", "1Tim",
        "2Tim", "Titus", "Phlm", "Heb", "Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude", "Rev"]
SKIPPED = {"73": "Brief Jeremias", "75": "Susanna", "76": "Bel und der Drache", "83": "Gebet Manasses"}
CHAPTERS = {"PSA": 151, "TOB": 14, "JDT": 16, "WIS": 19, "SIR": 51, "BAR": 5, "2MA": 15}
NRSV = {("3JN", 1): 15, ("REV", 12): 18}  # Abweichungen des Moduls CopSahHorner von der Navigationszählung (KJV)
# Stellen, an denen die Datei den folgenden Vers mit ausdrücklicher Marke im Vers davor führt: Muster, Zielvers
SPLITS = {("CopSahBible2", "ACT.7.59"): (r"^(.*?) \$\$\$Acts\.7\.60(.*)$", "ACT.7.60"),
          ("CopSahHorner", "REV.12.17"): (r"^(.*?) \[ \(revelation of john 12:18\) (.*?) \]$", "REV.12.18")}
# Daniel bohairisch: Abschnitt der Quelle -> (Kapitel, Zuschlag zur Versnummer) oder Bezeichnung
DANIEL_BO = {1: (1, 0), 2: (2, 0), 3: (3, 0), 4: "Gebet Asarjas und Lobgesang der drei Männer (vgl. Dan 3,25–90 griechisch)",
             5: (3, 90), 6: (4, 0), 7: (5, 0), 8: (6, 0), 9: (7, 0), 10: (8, 0), 11: (9, 0), 12: (10, 0), 13: (11, 0), 14: (12, 0),
             15: "zwei Verse vor Susanna, inhaltlich wie Dan 1,1–2", 16: "Susanna", 17: "Bel", 18: "Der Drache",
             19: "eine weitere Vision, nicht im biblischen Danielbuch"}
COPTIC = r"[\u2c80-\u2cff\u03e2-\u03ef]"
LOOKALIKE = {"a": "ⲁ", "e": "ⲉ", "o": "ⲟ"}

SCRIPTORIUM = "Coptic Scriptorium (copticscriptorium.org)"
EDITIONS = {
    "sahidic.ot": {
        "edition": "ED-COPT-SA-COPTOT", "source": "SRC-COPTIC-SCRIPTORIUM", "license": "CC BY-SA 4.0",
        "versification": "LXX (Digital Edition of the Coptic Old Testament)",
        "encoding": "Ausgabentext in Wortgruppen, mit Überstrichen und Klammern, soweit in der Quelle vorhanden",
        "attribution": "Digital Edition of the Coptic Old Testament, Akademie der Wissenschaften zu Göttingen (Frank Feder, "
                       "So Miyagawa und Mitwirkende); aufbereitet von " + SCRIPTORIUM + ", KELLIA",
        "verification_de": "Arbeitsstand der Göttinger Ausgabe, nach einzelnen Handschriften und lückenhaft; nicht an Handschriften "
                           "oder gedruckten Ausgaben geprüft."},
    "sahidic.jonah": {
        "edition": "ED-COPT-SA-THOMPSON", "source": "SRC-COPTIC-SCRIPTORIUM", "license": "CC BY-SA 4.0",
        "versification": "LXX (Quelle)", "encoding": "Ausgabentext in Wortgruppen",
        "attribution": "Digital Edition of the Coptic Old Testament (Göttingen), bearbeitet nach H. Thompson 1913 von Stephan "
                       "Claassen, Caroline T. Schroeder und Amir Zeldes; " + SCRIPTORIUM,
        "verification_de": "Von Coptic Scriptorium von Hand bearbeitet; hier nicht an Thompson oder der Handschrift geprüft."},
    "bohairic.ot": {
        "edition": "ED-COPT-BO-AT", "source": "SRC-COPTIC-SCRIPTORIUM", "license": "CC BY-SA 4.0",
        "versification": "LXX (Quelle: Marcion), Psalmtitel als Vers 0", "encoding": "Ausgabentext in Wortgruppen, meist mit Jinkim",
        "attribution": "Text: Marcion (marcion.sourceforge.net), Hany Takla; aufbereitet von Nina Speranskaja, Nicholas Wagner und "
                       "Amir Zeldes, " + SCRIPTORIUM,
        "verification_de": "Automatisch aufbereitete Fassung; die gedruckte Vorlage nennt die Quelle nicht. Nicht an einer Ausgabe "
                           "geprüft."},
    "bohairic.nt": {
        "edition": "ED-COPT-BO-NT", "source": "SRC-COPTIC-SCRIPTORIUM", "license": "CC BY-SA 4.0",
        "versification": "NT-Zählung der Quelle (Marcion, nach Horner)",
        "encoding": "vereinheitlichter Text in Wortgruppen, ohne Jinkim und Überstriche, Kurzformen heiliger Namen meist aufgelöst",
        "attribution": "Text: Marcion (marcion.sourceforge.net), Hany Takla, wohl nach G. W. Horner 1898–1905; aufbereitet von Nina "
                       "Speranskaja, Nicholas Wagner und Amir Zeldes, " + SCRIPTORIUM,
        "verification_de": "Automatisch aufbereitete Fassung, nicht an Horner geprüft. Bekannter Mangel der Quelle: Das Zahlzeichen ⲋ "
                           "(6) fehlt durchgehend, z. B. in [[MAT.17.1]], [[JHN.2.6]] und [[REV.13.18]], vereinzelt auch andere; "
                           "Wortgrenzen sind stellenweise verschoben."},
    "gold": {
        "license": "CC BY 4.0 (Text gemeinfrei)",
        "verification_de": "Von Coptic Scriptorium von Hand durchgesehene Fassung; hier nicht an einer gedruckten Ausgabe geprüft."},
    "CopSahBible2": {
        "edition": "ED-COPT-SA-INTF", "source": "SRC-CROSSWIRE-COPSAHBIBLE2", "license": "CC BY-SA (Version in der Quelle nicht genannt)",
        "versification": "NT-Zählung der Quelle (INTF)", "encoding": "Ausgabentext in Wörtern, ohne Überstriche und Satzzeichen",
        "attribution": "Institut für neutestamentliche Textforschung, Münster (Christian Askeland, Matthias Schulz); Modul "
                       "CopSahBible2 1.3, CrossWire Bible Society",
        "verification_de": "Nicht an Handschriften oder gedruckten Ausgaben geprüft. In rund drei Vierteln der Verse hat der Text "
                           "dieselben Buchstaben wie Horner; kein unabhängiger Zeuge."},
    "CopSahHorner": {
        "edition": "ED-COPT-SA-HORNER", "source": "SRC-CROSSWIRE-COPSAHHORNER", "license": "gemeinfrei (public domain)",
        "versification": "NRSV (Modul CopSahHorner)", "encoding": "Ausgabentext mit Überstrichen und Satzzeichen",
        "attribution": "G. W. Horner, The Coptic Version of the New Testament in the Southern Dialect (Clarendon Press, Oxford 1911–"
                       "1924); Modul CopSahHorner 1.5, CrossWire Bible Society",
        "verification_de": "Digitale Fassung aus «Slavic Bible for Windows»; nicht an der gedruckten Ausgabe geprüft."},
}
NOTES = {
    ("sahidic.ot", "PSA"): "Griechische Psalmenzählung, mit Psalm 151. Die Titel gehören zu Vers 1, wenn die Quelle sie nicht eigens zählt.",
    ("sahidic.ot", "JER"): "Kapitelfolge der griechischen Fassung.",
    ("sahidic.ot", "EST"): "Griechische Fassung; die Zusätze stehen in den Versen, an die sie anschliessen (z. B. [[EST.1.1]]).",
    ("sahidic.ot", "JOL"): "Vier Kapitel wie im hebräischen Text.",
    ("bohairic.ot", "PSA"): "Griechische Psalmenzählung, mit Psalm 151. Titel als Vers 0 in extra_verses; die Versgrenzen weichen "
                            "auch von der sahidischen Fassung ab (z. B. Psalm 22).",
    ("bohairic.ot", "JER"): "Kapitelfolge der griechischen Fassung; in einigen Kapiteln mehr Verse als bei Swete.",
    ("bohairic.ot", "DAN"): "Die Quelle zählt 19 Abschnitte; siehe section_map. Kapitel 3 enthält hier die Verse 1–24 und 91–100.",
    ("bohairic.ot", "LAM"): "Vorspann und Überschrift von Kapitel 5 als Vers 0 in extra_verses.",
    ("CopSahBible2", "MRK"): "[[MRK.16.9]] enthält in der Quelle am Ende auch den kürzeren Markusschluss.",
    ("CopSahBible2", "ACT"): "[[ACT.7.60]] steht in der Datei mit ausdrücklicher Marke in Vers 59 und ist hier getrennt.",
    ("CopSahHorner", "MRK"): "Endet mit [[MRK.16.8]]; der längere Schluss steht bei Horner nicht im Text dieser Datei.",
    ("CopSahHorner", "REV"): "[[REV.12.18]] steht in der Datei mit ausdrücklicher Marke in Vers 17 und ist hier getrennt.",
}
HORNER_X = " Das lateinische x in Wörtern wie ⲥxⲟⲥ («Kreuz») steht für das Kürzungszeichen ⳁ; so belassen und unter suspect_verses."


def fetch(key, folder, load):
    """Quelle prüfen (und mit --laden holen). -> {Dateiname: Bytes}"""
    path, members, sha = SOURCES[key]
    base = path if path.startswith("https:") else RAW + path
    if members:
        names = [f"{members[0]}_{n:02}.tt" for n in range(1, members[1] + 1)]
        files = {folder / key / n: base + n for n in names}
    else:
        files = {folder / base.rsplit("/", 1)[1]: base}
    for f, url in files.items():
        if not f.exists():
            if not load:
                sys.exit(f"ERROR: {f} fehlt (--laden)")
            f.parent.mkdir(parents=True, exist_ok=True)
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            f.write_bytes(urllib.request.urlopen(req, timeout=300).read())
    data = {f.name: f.read_bytes() for f in files}
    got = hashlib.sha256(b"".join(data.values())).hexdigest()
    if got != sha:
        sys.exit(f"ERROR: {key} hat SHA-256 {got}, erwartet {sha}")
    if members:
        return data
    with zipfile.ZipFile(next(iter(files))) as z:
        return {n: z.read(n) for n in sorted(z.namelist())}


def clean(text):
    return re.sub(r" ([.,:;·]+)(?= |$)", r"\1", re.sub(r"\s+", " ", text).strip())


def fix_word(word, key):
    """Zeichenfehler der Dateien: \\' steht für ⲯ, 0 für das Zahlzeichen ⲓ̅ (10), im bohairischen NT 6 für ⲋ, lateinisch a e o in
    koptischen Wörtern für die gleich aussehenden koptischen Buchstaben."""
    if "\\'" in word:
        word = word.replace("\\'", "ⲯ")
    if re.fullmatch(rf"(?:{COPTIC}[\u0300-\u036f]*)*0(?:{COPTIC}[\u0300-\u036f]*)*", word):
        word = word.replace("0", "ⲓ\u0305")
    if key == "bohairic.nt" and word in ("6", "ϫⲉ6"):
        word = word.replace("6", "ⲋ")
    if re.search(COPTIC, word) and len(re.findall(r"[A-Za-z0-9]", word)) == 1:
        word = re.sub(r"[aeo]", lambda m: LOOKALIKE[m[0]], word)
    return word


def parse_tt(raw, name, license_mark):
    """Kapiteldatei des Coptic Scriptorium -> [(Versnummer, [Wortgruppe], [(von, bis, Herkunft)])]"""
    text = raw.decode("utf-8")
    if license_mark not in text.split("\n", 1)[0]:
        sys.exit(f"ERROR: {name}: erwartete Lizenzangabe {license_mark} fehlt")
    out, start, in_group = [], None, False
    for line in text.split("\n"):
        if line.startswith("<verse_n "):
            out.append((int(re.search(r'\bverse_n="(\d+)"', line)[1]), [], []))
        elif line.startswith("<norm_group ") or line.startswith("<orig_group "):
            m = re.search(r'\borig_group="([^"]*)"', line)
            if line.startswith("<norm_group ") and "<orig_group " in text:
                continue
            if not out:
                sys.exit(f"ERROR: {name}: Text vor der ersten Versmarke")
            out[-1][1].append(html.unescape(m[1]))
            in_group = True
        elif line.startswith(("</norm_group>", "</orig_group>")):
            in_group = False
        elif line.startswith("<supplied "):
            m = re.search(r'source="([^"]*)" reason="([^"]*)"', line)
            start = (len(out[-1][1]) - in_group, f"{urllib.parse.unquote(html.unescape(m[1])).strip()} ({m[2]})")
        elif line.startswith("<supplied_reason "):
            start = (len(out[-1][1]) - in_group, re.search(r'supplied_reason="([^"]*)"', line)[1])
        elif line.startswith("</supplied"):
            out[-1][2].append((start[0], len(out[-1][1]) - 1, start[1]))
    return out


def read_sword(data, prefix):
    """Einträge des Neuen Testaments eines SWORD-Moduls (zText)."""
    bzs, bzv, bzz = (data[f"{prefix}/nt.{e}"] for e in ("bzs", "bzv", "bzz"))
    blocks = [zlib.decompress(bzz[o:o + s]) if s else b"" for o, s, _ in struct.iter_unpack("<III", bzs)]
    return [blocks[b][o:o + s].decode("utf-8") if s else "" for b, o, s in struct.iter_unpack("<IIH", bzv)]


class Book:
    """Sammelt die Angaben eines Buches und schreibt den Datensatz."""

    def __init__(self, rid, code, key, spec, path):
        self.rid, self.code, self.key, self.spec, self.path = rid, code, key, spec, path
        self.verses, self.empty, self.extra, self.fixes, self.supplied = {}, {}, {}, {}, {}
        self.nums, self.more = collections.defaultdict(set), {}

    def text(self, label, groups):
        fixed = [fix_word(w, self.key) for w in groups]
        pairs = [f"{a} → {b}" for a, b in zip(groups, fixed) if a != b]
        if pairs:
            self.fixes[label] = "; ".join(pairs)
        return clean(" ".join(fixed))

    def add(self, c, v, groups, supplied=()):
        ref = f"{self.code}.{c}.{v}"
        refs.parse(ref)
        if ref in self.verses or ref in self.empty:
            sys.exit(f"ERROR: {self.rid}: {ref} doppelt")
        self.nums[c].add(v)
        text = self.text(ref, groups)
        split = SPLITS.get((self.key, ref))
        if split:
            m = re.match(split[0], text)
            self.verses[ref], self.verses[split[1]] = m[1], m[2]
            self.empty.pop(split[1], None)
            self.nums[c].add(v + 1)
            self.fixes[ref] = f"Vers {split[1]} hier abgetrennt; in der Quelle: {text[len(m[1]) + 1:][:40]}…"
            return
        if not re.search(COPTIC, text):
            self.empty[ref] = text
            return
        self.verses[ref] = text
        spans = []
        for a, b, src in supplied:
            i, j = (len(clean(" ".join(groups[:n + 1])).split()) - 1 for n in (a, max(a, b)))
            spans.append(f"{i}{f'–{j}' if j > i else ''} {src}")
        if spans:
            self.supplied[ref] = "; ".join(dict.fromkeys(spans))

    def write(self, target):
        out, s = target / f"{self.rid}.json", self.spec
        old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        gaps = [f"{self.code}.{c}.{n}" for c in sorted(self.nums) for n in range(1, max(self.nums[c])) if n not in self.nums[c]]
        missing = [c for c in range(1, chapters(self.code) + 1) if c not in self.nums]
        words = sum(len(t.split()) for t in [*self.verses.values(), *self.extra.values()])
        crosswire = SOURCES[self.key][0].startswith("https:")
        src = {"url": SOURCES[self.key][0] if crosswire else REPO, "path": self.path}
        if not crosswire:
            src["upstream_commit"] = COMMIT
        src.update({"sha256": SOURCES[self.key][2], "license": s["license"], "attribution": s["attribution"],
                    "changes_de": "Wortgruppen mit Leerschlag verbunden, Leerschlag vor Satzzeichen entfernt, Wort- und Seitenangaben "
                                  "weggelassen; Zeichenfehler nur wie in encoding_fixes berichtigt.",
                    "imported_at": (old.get("source") or {}).get("imported_at") or datetime.date.today().isoformat()})
        rec = {"id": self.rid, "type": "witness_transcription", "status": "imported_unreviewed", "tags": ["TAG-TEXT-CRITICISM"],
               "edition": s["edition"], "bibliographic_source": s["source"], "language": "cop",
               "dialect": "bohairic" if "-BO-" in self.rid else "sahidic", "versification": s["versification"],
               "encoding": s["encoding"], "verse_count": len(self.verses), "word_count": words, "source": src,
               "verification_de": s["verification_de"]}
        note = NOTES.get((self.key, self.code), "")
        if self.key == "CopSahHorner" and any("x" in t for t in self.verses.values()):
            note = (note + HORNER_X).strip()
        if note:
            rec["note_de"] = note
        rec.update(self.more)
        rec["missing_chapters"], rec["verse_gaps"], rec["empty_verses"] = missing, gaps, self.empty
        rec["suspect_verses"] = [k for k, t in self.verses.items() if re.search(r"[A-Za-z0-9\\'\"`|$/\ufffd…]", t)]
        for name, value in (("encoding_fixes", self.fixes), ("supplied_words", self.supplied), ("extra_verses", self.extra)):
            if value:
                rec[name] = value
        order = sorted(self.verses, key=lambda r: [int(x) for x in r.split(".")[1:]])
        rec["verses"] = {k: self.verses[k] for k in order}
        out.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{self.rid:22}{len(self.nums):4} Kapitel {len(self.verses):5} Verse {words:6} Wörter  leer {len(self.empty):4}  "
              f"Nummern fehlen {len(gaps):4}  Kapitel fehlen {len(missing):3}  Zusatzverse {len(self.extra):4}  "
              f"berichtigt {len(self.fixes):3}  verdächtig {len(rec['suspect_verses']):3}  ergänzt {len(self.supplied)}")
        return len(self.verses)


def navigation():
    nav = json.loads((ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))
    return {b["code"]: b["verses_per_chapter"] for b in nav["books"]}


NAV = navigation()


def chapters(code):
    return CHAPTERS.get(code) or len(NAV[code])


def scriptorium(key, data, codes, rid, license_mark="licenses/by-sa/4.0/", spec=None):
    """Bücher eines Korpus: codes = {Nummer im Dateinamen oder None: Buch}"""
    books = {}
    for name, raw in data.items():
        m = re.fullmatch(r"(?:(\d\d)_)?(.+)_(\d+|0Subscriptio)\.tt", name)
        if not m:
            sys.exit(f"ERROR: {key}: unerwartete Datei {name}")
        code = codes.get(int(m[1]) if m[1] else None)
        if code is None:
            if m[1] not in SKIPPED:
                sys.exit(f"ERROR: {key}: unbekanntes Buch {name}")
            continue
        path = SOURCES[key][0] + (f" ({m[1]}_{m[2]}_*.tt)" if m[1] else "")
        book = books.setdefault(code, Book(rid.format(code), code, key, spec or EDITIONS[key], path))
        verses = parse_tt(raw, name, license_mark)
        if m[3] in ("0Subscriptio", "00"):
            text = " ".join(book.text("Beischrift", g) for _, g, _ in verses)
            book.more["subscription" if m[3] == "0Subscriptio" else "superscription"] = text
            continue
        for v, groups, supplied in verses:
            c, n = int(m[3]), v
            if (key, code) == ("bohairic.ot", "DAN"):
                place = DANIEL_BO[c]
                if isinstance(place, str):
                    book.extra[f"{c}.{v}"] = book.text(f"{c}.{v}", groups)
                    continue
                c, n = place[0], v + place[1]
            if n == 0:
                book.extra[f"{c}.0"] = book.text(f"{c}.0", groups)
            else:
                book.add(c, n, groups, supplied)
        if (key, code) == ("bohairic.ot", "DAN"):
            book.more["section_map"] = {str(k): x if isinstance(x, str) else f"Kapitel {x[0]}" + (f", Versnummer + {x[1]}" if x[1] else "")
                                        for k, x in DANIEL_BO.items()}
    return list(books.values())


def intf(data):
    books = {}
    for entry in read_sword(data, "modules/texts/ztext/copsahbible2"):
        m = re.match(r'<ab n="B(\d+)K(\d+)V(\d+)"', entry)
        if not m:
            if entry not in ("", "null"):
                sys.exit(f"ERROR: CopSahBible2: unerwarteter Eintrag {entry[:60]!r}")
            continue
        code, c, v = NT[int(m[1]) - 1], int(m[2]), int(m[3])
        book = books.setdefault(code, Book(f"COPT-SA-{code}", code, "CopSahBible2", EDITIONS["CopSahBible2"],
                                           "modules/texts/ztext/copsahbible2/nt.*"))
        ref = f"{code}.{c}.{v}"
        words = html.unescape(re.sub(r"<[^>]*>", "", entry)).split()
        if ref in book.verses and not words:
            continue  # durch SPLITS bereits aus dem Vers davor gefüllt
        book.add(c, v, words)
    return list(books.values())


def horner(data):
    entries, i, books = read_sword(data, "modules/texts/ztext/copsahhorner"), 2, []
    for code, osis in zip(NT, OSIS):
        book = Book(f"COPT-SA-HORNER-{code}", code, "CopSahHorner", EDITIONS["CopSahHorner"], "modules/texts/ztext/copsahhorner/nt.*")
        if f'osisID="{osis}"' not in entries[i]:
            sys.exit(f"ERROR: CopSahHorner: Buchanfang {osis} erwartet, gefunden {entries[i][:80]!r}")
        i += 1
        for c, count in enumerate(NAV[code], 1):
            if f'osisID="{osis}.{c}"' not in entries[i]:
                sys.exit(f"ERROR: CopSahHorner: Kapitelanfang {osis} {c} erwartet, gefunden {entries[i][:80]!r}")
            i += 1
            for v in range(1, NRSV.get((code, c), count) + 1):
                entry = entries[i] if i < len(entries) else ""
                i += 1
                if f"{code}.{c}.{v}" in book.verses and not entry:
                    continue  # durch SPLITS bereits aus dem Vers davor gefüllt
                body, _, tail = entry.partition("<lb/>")
                book.add(c, v, html.unescape(re.sub(r"<[^>]*>", " ", body)).split())
                tail = clean(html.unescape(re.sub(r"<[^>]*>", " ", tail)))
                if tail:
                    if "subscription" in book.more or c != len(NAV[code]):
                        sys.exit(f"ERROR: CopSahHorner: Unterschrift an unerwarteter Stelle {code} {c},{v}")
                    book.more["subscription"] = tail
        books.append(book)
    if any(entries[i:]):
        sys.exit("ERROR: CopSahHorner: Einträge nach dem letzten Buch")
    return books


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quelle", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data/version-texts")
    ap.add_argument("--mit-intf", action="store_true", help="sahidisches NT des INTF mitschreiben; erst nach Bestätigung der Lizenz (docs/ANFRAGEN.md)")
    args = ap.parse_args()
    args.ziel.mkdir(parents=True, exist_ok=True)
    args.quelle.mkdir(parents=True, exist_ok=True)
    data = {key: fetch(key, args.quelle, args.laden) for key in SOURCES if key != "CopSahBible2" or args.mit_intf}
    codes = {n: c for c, n in OT.items()}
    books = scriptorium("sahidic.ot", data["sahidic.ot"], codes, "COPT-SA-{}")
    books += (intf(data["CopSahBible2"]) if args.mit_intf else []) + horner(data["CopSahHorner"])
    books += scriptorium("sahidic.jonah", data["sahidic.jonah"], {None: "JON"}, "COPT-SA-THOMPSON-{}")
    auto = scriptorium("bohairic.ot", data["bohairic.ot"], codes, "COPT-BO-{}")
    auto += scriptorium("bohairic.nt", data["bohairic.nt"], dict(enumerate(NT, 1)), "COPT-BO-{}")
    gold = {code: scriptorium(key, data[key], {None: code}, "COPT-BO-{}", "licenses/by/4.0/",
                              {**EDITIONS["bohairic.nt" if code in NT else "bohairic.ot"], **EDITIONS["gold"]})[0]
            for code, key in GOLD.items()}
    books += [gold.get(b.code, b) for b in auto]
    if len({b.rid for b in books}) != len(books):
        sys.exit("ERROR: doppelte Kennung")
    total = sum(b.write(args.ziel) for b in books)
    print(f"PASS: {len(books)} Texte, {total} Verse")


if __name__ == "__main__":
    main()
