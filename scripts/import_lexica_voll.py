#!/usr/bin/env python3
"""Import der ausführlichen Wörterbücher LSJ (Griechisch), Abbott-Smith (Griechisch, NT) und BDB (Hebräisch/Aramäisch).

Aufruf:
    python3 scripts/import_lexica_voll.py --quellen ORDNER [--laden] [--ziel data/lexica/voll] [--nur lsj|as|bdb]
    ORDNER enthält lsj/, as/ und bdb/ mit den Dateien aus SOURCES; --laden holt fehlende Dateien des festen Commits.
    Weicht eine Prüfsumme ab, bricht der Import ab. Ein zweiter Lauf ergibt dieselben Dateien.

Quellen und Lizenzen (geprüft am 2026-12-27 an den Lizenzangaben der Repositories):
1. LSJ: H. G. Liddell, R. Scott, H. S. Jones, A Greek-English Lexicon (1940), Digitalisat der Perseus Digital Library,
   github.com/PerseusDL/lexica: CC BY-SA 4.0. Pflichten laut README: Perseus mit Link auf http://www.perseus.tufts.edu/
   nennen, das Quell-Repository verlinken, Berichtigungen Perseus anbieten. Die bearbeitete Fassung LSJLogeion ist
   bewusst nicht verwendet: Sie enthält Text aus dem geschützten Supplement («[Supp: …]»).
2. Abbott-Smith: G. Abbott-Smith, A Manual Greek Lexicon of the New Testament (1922), TEI von
   github.com/translatable-exegetical-tools/Abbott-Smith: gemeinfrei, auch die ausgezeichnete Fassung.
3. BDB: Brown/Driver/Briggs, A Hebrew and English Lexicon of the Old Testament (1906), github.com/openscriptures/
   HebrewLexicon: Auszeichnung CC BY 4.0, Text gemeinfrei. ACHTUNG: kein vollständiger BDB. Nur Einträge mit
   source_status «done» geben den gedruckten Artikel ganz wieder; «base» sind reine Bedeutungsgliederungen ohne Belege.

Ausgabe: data/lexica/voll/LEX-{LSJ-GRC,AS-GRC,BDB-HEB,BDB-ARC}-<BUCHSTABE>[-NN].json, Typ lexicon, entries als Objekt.
Der Unterordner hält sie aus scripts/project_study.py heraus (dort glob "LEX-*.json" nur in data/lexica).

Textfelder (head, senses[].t, lxx, deriv, related) sind wohlgeformte XML-Fragmente mit wenigen Marken:
    <g>…</g>              Bedeutungsangabe (Glosse)
    <c r= q= u= o=>…</c>  Belegstelle im Wortlaut der Quelle. r = kanonische Bibelstelle in der Navigationszählung (KJV);
                          q = kanonische Form in der Zählung der Quelle, nicht umgerechnet (Kapitel, in denen die Zählungen
                          auseinandergehen, siehe versification_de); u = Kennung des antiken Werks (CTS/TLG bzw. Papyri);
                          o = Stellenangabe der Quelle, die nicht eindeutig ist oder dem Wortlaut widerspricht
    <x to=>…</x>          Verweis auf einen anderen Eintrag
    <h s=>…</h>           hebräisches/aramäisches Wort mit Strong-Nummer (Abbott-Smith)
    <f l=>…</f>           Wort einer anderen Sprache (BDB; «Arabic», «Syriac», «Ethiopic» sind Platzhalter der Quelle)
    <i>, <sup>, <sub>     Kursivdruck, Hoch- und Tiefstellung (Abbott-Smith, BDB); <n> = Anmerkung der digitalen Fassung
Die Wörterbücher sind englisch und werden nicht übersetzt.
"""
import argparse
import collections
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

LSJ_PATH = "CTS_XML_TEI/perseus/pdllex/grc/lsj/grc.lsj.perseus-eng{}.xml"
SOURCES = {
    "lsj": {"repository": "https://github.com/PerseusDL/lexica", "commit": "1c34cdf756c63cf37db61bd366d733431dbd7aa0",
            "files": {LSJ_PATH.format(i): sha for i, sha in enumerate("""
96c89b299bd3a81ee8707bd7092e42878d172b3f301da0adfa41d8d09dfbfde9
e711d36e733f6c199afb84819e86ea0f607b92cbaea4ee8a915e77ebc4662ced
2853d7882df86225df5824e63b579f1ac84f72a89f2ae75961a77a443b4958fa
dbe9a65694887bac4e99c41155e48926ab4b840157ce955479642925bdfc029b
ea63fc316565059bc05c338f369f72b1366dc464e3b3d761e1f9ad447416eb3f
ce0111eb40d9b9d720e59e0d6caaa97b3386ff72f46b195d7a238756d1348479
5340dd231acf6bc79d134e57def4c459c71ed9afbcd0ef3ad4457ebcab164c17
94ea07a228bb7a25f1d2cf93fe0f3fa4b72e6b17553fca069ad06ae5bb78f518
7f274c8dce5f6837c55f3f3db5c8e86c84c70c42631bb07b761b196d5c0d4f86
51e496289761bab5fb0c4346eded476f12266ce203a30ed2d0fb7500193a9a81
aefc985475f565798afc59ead25d6afa7175dfbc2ab858ef26cc0f3742b84809
6f58010f38711cdcd2812ec9baaedc6d51f2cc39adb24ae9941371c0f2cc2543
983c54dbb094763cb2b92a130656fdd73454b9e85bcfbd121c578c7f4795d58c
8190b1823958783f4820fa7dbeef590cb7f46a50f366473d3008778dfd260c3c
a5f8cc41fe8a05ad3dc45e105e647f20cadebd46ca5250256fe79913746eedb0
492ce0d174267544388f4938324a4137f21a8d7ae86e5d28dec5beaf1a496b7e
4c02d9b465e684d4d83286c80049492e7c5e81250e3ed8e6b1ca1d3fb21a6dc5
72f346e95bf9cb334d119103ff1cab89e39b0bb2fae1364de51428ac8655f727
867386bbb250dc127d73ba105a92fd3a2115a94702ec3c1ffdea575c77bdca57
b39478b6c607db3750ab71e5c4dc4ff40b688cac3d966f4afe62d5ec281e142b
21e5b7e46964192e520c90a177b2dc5c7893e524afce356ccbf9054d43d03189
953b6c398e460cd633be2fefc144e17399a3a9f111d3388d032023227380149b
36ad46cab32dc131619a902d959893a407f1fcfc743c7e129ea9aee6fbde6597
6d3d8c83110b0a3b94c97cf2f9ddf8ced87a6d740a312de2b8a21a3b224677c7
5ba38f1e6f5886af6ee236028d6aee8e910aec89cb66954ae719a05a6866111d
174f544c0afed660fb0aebf7457da4d78a26889b8d40922533473bdf0a6b5c9e
23bea40e1fe0484c39df438112c9cf728df29f3c97d9c465f1b1aaa194840ab6
""".split(), 1)}},
    "as": {"repository": "https://github.com/translatable-exegetical-tools/Abbott-Smith",
           "commit": "8c00cb244761aa23659421a8cbbbf7a3b27b7d59", "files": {"abbott-smith.tei.xml": "99821bee411626b4aa3e674040297b54b267eff86cb4f9b7ef69a8bdb18b6f90"}},
    "bdb": {"repository": "https://github.com/openscriptures/HebrewLexicon", "commit": "21c9add13bc727d3a951361778e97e3ff7afd1ce",
            "files": {"BrownDriverBriggs.xml": "2b52658a4323d91674cda4090ab8b3ebddfff640f4f18143c28300e80b2c38f8", "LexicalIndex.xml": "8f7a605c58899d2f44430149c143c00903976e1e91232476677972a69e5bc85f"}},
}
MAX_BYTES = 9_000_000  # grösste Datei; ein Buchstabe wird darüber in Teile zerlegt

GREEK_LETTERS = dict(zip("abgdevzhqiklmncoprstufxyw", """ALPHA BETA GAMMA DELTA EPSILON DIGAMMA ZETA ETA THETA IOTA KAPPA LAMBDA
    MU NU XI OMICRON PI RHO SIGMA TAU UPSILON PHI CHI PSI OMEGA""".split()))
LSJ_FILE_LETTER = ("ALPHA BETA GAMMA DELTA EPSILON DIGAMMA ZETA ETA THETA IOTA KAPPA LAMBDA MU NU XI OMICRON PI SAN KOPPA RHO SIGMA "
                   "TAU UPSILON PHI CHI PSI OMEGA").split()
HEBREW_LETTERS = dict(zip("אבגדהוזחטיכלמנסעפצקרשת", """ALEF BET GIMEL DALET HE VAV ZAYIN HET TET YOD KAF LAMED MEM NUN SAMEKH AYIN PE
    TSADI QOF RESH SHIN TAV""".split()))

# ---------------------------------------------------------------- Betacode (Perseus) -> Unicode
BETA = dict(zip("abgdevzhqiklmncoprstufxyw", "αβγδεϝζηθικλμνξοπρστυφχψω"))
MARKS = {")": "\u0313", "(": "\u0314", "/": "\u0301", "\\": "\u0300", "=": "\u0342", "+": "\u0308", "|": "\u0345",
         "^": "\u0306", "_": "\u0304"}
MARK_ORDER = "^_+)(/\\=|"
VOWELISH = set("aehiouwrv")  # r mit Spiritus; v (Digamma) trägt selten Zeichen


def beta_token(tok, stats, depth=0):
    """Ein Wort ohne Leerraum; depth = Zahl der davor offenen runden Klammern. Grossbuchstaben ohne * sind lateinisch, ausser sie tragen selbst ein griechisches Zeichen."""
    if re.search(r"[A-Z]", tok):
        m = re.match(r"^([\[(]?)([AEHIOUWR])([)(][/\\=]?)(.*)$", tok)
        m2 = re.match(r"^([\[(]?)([AEHO])([iu][)(][/\\=]?.*)$", tok)
        if m and (m[4] == "" or m[4][0].islower()):
            tok = m[1] + "*" + m[3] + m[2].lower() + m[4]
        elif m2:
            tok = m2[1] + "*" + m2[2].lower() + m2[3]
        else:
            stats["beta_unconverted"] += 1
            return tok
    out, i, n = [], 0, len(tok)
    while i < n:
        ch = tok[i]
        if ch == "*":
            j = i + 1
            pre = ""
            while j < n and tok[j] in ")(/\\=+|":
                pre += tok[j]
                j += 1
            if j < n and tok[j] in BETA:
                j2 = j + 1
                post = ""
                while j2 < n and tok[j2] in MARKS and not _is_paren(tok, j, j2, depth):
                    post += tok[j2]
                    j2 += 1
                out.append(BETA[tok[j]].upper() + _marks(pre + post))
                i = j2
                continue
            out.append("*")
            i += 1
            continue
        if ch in BETA:
            j = i + 1
            marks = ""
            while j < n and tok[j] in MARKS and not _is_paren(tok, i, j, depth):
                marks += tok[j]
                j += 1
            if ch == "s" and not marks:
                nxt = tok[j] if j < n else " "
                prv = tok[i - 1] if i else " "
                start = not (prv in BETA or prv in MARKS or prv in "'j")
                final = not (nxt in BETA or nxt in "-*'j<[" or start)
                out.append("ς" if final else "σ")
            else:
                out.append(BETA[ch] + _marks(marks))
            i = j
            continue
        if ch in "^_":
            out.append("⏑" if ch == "^" else "–")  # Versmass ohne Buchstaben
        elif ch == "'":
            out.append("’")
        else:
            out.append(ch)
        i += 1
    return unicodedata.normalize("NFC", "".join(out))


def _marks(s):
    return "".join(MARKS[c] for c in sorted(s, key=MARK_ORDER.index))


def _is_paren(tok, i, j, depth):
    """Runde Klammer nach einem Buchstaben: Spiritus oder wirkliche Klammer? Spiritus steht nur auf Vokal oder Rho am
    Wortanfang (auch nach Vorsilbe mit Bindestrich, nach Elision oder als zweiter Laut eines Doppelvokals)."""
    ch = tok[j]
    if ch not in ")(":
        return False
    if tok[i] not in VOWELISH:
        return True
    k = i
    while k > 0 and (tok[k - 1] in BETA or tok[k - 1] in "/\\=+|^_*"):
        k -= 1
    head = re.sub(r"[^a-z]", "", tok[k:i + 1])
    if len(head) == 1 or (len(head) == 2 and head in ("ai", "ei", "oi", "ui", "au", "eu", "ou", "hu", "wu", "rr")):
        return False
    if j + 1 < len(tok) and (tok[j + 1] in "/\\=" or tok[j + 1] in BETA):
        return False  # Krasis (ka)gw/)
    return ch == ")" and depth + len(re.findall(r"(?:^|[\s\[,.;:-])\(", tok[:j])) > 0  # sonst Krasis am Wortende (kou), kei))


def beta(text, stats):
    opened = [m.start() for m in re.finditer(r"(?:^|(?<=[\s\[,.;:-]))\((?!\s)", text)]
    closed = [m.start() for m in re.finditer(r"\)(?=[\s,.;:]|$)", text)]

    def word(m):
        depth = 0
        for pos in sorted(opened + closed):  # offene Klammern vor diesem Wort
            if pos < m.start():
                depth = depth + 1 if pos in opened else max(0, depth - 1)
        return beta_token(m[0], stats, depth)
    return re.sub(r"\S+", word, text)


# ---------------------------------------------------------------- Bibelstellen
NAV = {b["code"]: b["verses_per_chapter"]
       for b in json.loads((ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))["books"]}
_DEV = {}
NT_CODES = [c for c, _, _ in refs.BOOKS][46:]
ONE_CHAPTER = {"OBA", "PHM", "2JN", "3JN", "JUD"}
# Umstellungen der Septuaginta, die TVTMS nicht oder nur teilweise nennt (Sprüche 24–31, Exodus 35–40)
LXX_EXTRA = {"PRO": range(24, 32), "EXO": range(35, 41)}


def deviating(book):
    """Stellen, die nach TVTMS im Hebräischen oder Griechischen anders zählen: {(kapitel, vers)}, Zählung der Quelltradition."""
    if book not in _DEV:
        p = ROOT / f"data/versification/VRS-TVTMS-{book}.json"
        rows = json.loads(p.read_text(encoding="utf-8"))["entries"] if p.exists() else []
        out = {(c, 0) for c in LXX_EXTRA.get(book, ())}
        for r in rows:
            if {"Greek", "Hebrew"} & set(r["source_type"].split("+")) and r["source_ref_raw"] != r["standard_ref_raw"]:
                for c, a, b in re.findall(r"\b(\d+):(\d+|Title|TextBeforeV1)(?:-(\d+))?", r["source_ref_raw"]):
                    a = int(a) if a.isdigit() else 0
                    out |= {(int(c), v) for v in range(a, int(b or a) + 1)}
        _DEV[book] = out
    return _DEV[book]


def locate(ref):
    """Kanonische Stelle -> {"r": …} (Navigationszählung), {"q": …} (Zählung der Quelle) oder None (Stelle gibt es nicht).
    AT: q im ganzen Kapitel, sobald ein Vers abweicht, denn die Quellen folgen verschiedenen Zählungen; NT: nur der Vers."""
    if not refs.is_canonical(ref):
        return None
    ends = refs.parse(ref)
    at = "r"
    for b, c, v in ends:
        if b not in NAV:
            return {"q": ref}
        dev = deviating(b)
        moved = (c, v) in dev if b in NT_CODES else any(c == x for x, _ in dev)
        if moved:
            at = "q"
        elif c is None or c > len(NAV[b]) or (v and v > NAV[b][c - 1]):
            return None
    return {at: ref}


OSIS = {"Gen": "GEN", "Exod": "EXO", "Lev": "LEV", "Num": "NUM", "Deut": "DEU", "Josh": "JOS", "Judg": "JDG", "Ruth": "RUT",
        "1Sam": "1SA", "2Sam": "2SA", "1Kgs": "1KI", "2Kgs": "2KI", "1Chr": "1CH", "2Chr": "2CH", "Ezra": "EZR", "Neh": "NEH",
        "Esth": "EST", "Job": "JOB", "Ps": "PSA", "Prov": "PRO", "Eccl": "ECC", "Song": "SNG", "Isa": "ISA", "Jer": "JER",
        "Lam": "LAM", "Ezek": "EZK", "Dan": "DAN", "Hos": "HOS", "Joel": "JOL", "Amos": "AMO", "Obad": "OBA", "Jon": "JON",
        "Jonah": "JON", "Mic": "MIC", "Nah": "NAM", "Hab": "HAB", "Zeph": "ZEP", "Hag": "HAG", "Zech": "ZEC", "Mal": "MAL",
        "Tob": "TOB", "Jdt": "JDT", "Wis": "WIS", "Sir": "SIR", "Bar": "BAR", "1Macc": "1MA", "2Macc": "2MA", "Matt": "MAT",
        "Mark": "MRK", "Luke": "LUK", "John": "JHN", "Acts": "ACT", "Rom": "ROM", "1Cor": "1CO", "2Cor": "2CO", "Gal": "GAL",
        "Eph": "EPH", "Phil": "PHP", "Col": "COL", "1Thess": "1TH", "2Thess": "2TH", "1Tim": "1TI", "2Tim": "2TI",
        "Titus": "TIT", "Phlm": "PHM", "Heb": "HEB", "Jas": "JAS", "1Pet": "1PE", "2Pet": "2PE", "1John": "1JN",
        "2John": "2JN", "3John": "3JN", "Jude": "JUD", "Rev": "REV",
        # Schreibfehler der Quellen; der Wortlaut nennt das Buch eindeutig
        "1Ki": "1KI", "iKgs": "1KI", "1cHR": "1CH", "Jugd": "JDG", "Erz": "EZR", "Jb": "JOB", "Is": "ISA", "Ez": "EZK",
        "Ho": "HOS", "Hosea": "HOS", "Zp": "ZEP", "Zec": "ZEC"}
NO_CODE = {"1Esd", "3Macc", "4Macc", "Sus", "Bel", "EpJer", "Man", "SirP", "PsSol", "PssSol", "DanGr", "AddDan"}


def pairs(s):
    w = s.split()
    return dict(zip([x.replace("_", " ") for x in w[::2]], w[1::2]))


# Buchkürzel der gedruckten Werke, um die OSIS-Angaben der digitalen Fassungen zu prüfen
AS_ABBR = pairs("""Ge GEN Ex EXO Le LEV Nu NUM De DEU Jos JOS Jg JDG Ru RUT I_Ki 1SA II_Ki 2SA III_Ki 1KI IV_Ki 2KI I_Ch 1CH II_Ch 2CH
    II_Es 2ES Ne NEH Es EST Jb JOB Ps PSA Pr PRO Ec ECC Ca SNG Is ISA Je JER La LAM Ez EZK Da DAN Ho HOS Jl JOL Am AMO Ob OBA
    Jh JON Mi MIC Na NAM Hb HAB Ze ZEP Hg HAG Za ZEC Ma MAL I_Es 1ES To TOB Jth JDT Wi WIS Si SIR Ba BAR I_Mac 1MA II_Mac 2MA
    Mt MAT Mk MRK Lk LUK Jo JHN Ac ACT Ro ROM I_Co 1CO II_Co 2CO Ga GAL Eph EPH Phl PHP Col COL I_Th 1TH II_Th 2TH I_Ti 1TI
    II_Ti 2TI Tit TIT Phm PHM He HEB Ja JAS I_Pe 1PE II_Pe 2PE I_Jo 1JN II_Jo 2JN III_Jo 3JN Ju JUD Re REV""")
BDB_ABBR = pairs("""Gn GEN Ex EXO Lv LEV Nu NUM Dt DEU Jos JOS Ju JDG Ru RUT 1_S 1SA 2_S 2SA 1_K 1KI 2_K 2KI 1_Ch 1CH 2_Ch 2CH Ezr EZR
    Ne NEH Est EST Jb JOB ψ PSA Pr PRO Ec ECC Ct SNG Is ISA Je JER La LAM Ez EZK Dn DAN Ho HOS Jo JOL Am AMO Ob OBA Jon JON Mi MIC
    Na NAM Hb HAB Zp ZEP Hg HAG Zc ZEC Mal MAL""")


def osis_attrs(raw, text, abbr, state, stats):
    """OSIS-Angabe der Quelle prüfen (Stelle vorhanden, Buch und Vers passen zum Wortlaut) -> Attribute r/q oder o."""
    src = raw.removeprefix("LXX:").replace(":", ".")
    m = re.match(r"\s*((?:I{1,3}|IV|[12]) )?([A-Zψ][a-z]*)", text)
    if m and m[2] not in ("LXX", "TH"):
        state["abbr"] = (m[1] or "") + m[2]
    named = abbr.get(state.get("abbr"))
    if named == "EST" and src.startswith("Ezra."):
        src = src.replace("Ezra.", "Esth.")  # Abbott-Smith: «Es» = Ester; die digitale Fassung setzt meist Ezra
        stats["refs_corrected"] += 1
    parts = []
    for p in src.split("-"):
        m = re.fullmatch(r"([1-4]?[A-Za-z]+)\.(\d+)(?:\.(\d+))?(?:![ab])?", p)
        if m and (m[1] == "2Esd" or (m[1] == "Ezra" and int(m[2]) > 10)):
            c = int(m[2])  # 2 Esdras der Septuaginta: 1–10 Esra, 11–23 Nehemia
            parts.append(("EZR" if c <= 10 else "NEH", c if c <= 10 else c - 10, int(m[3]) if m[3] else None))
            continue
        if not m or m[1] not in OSIS:
            break
        parts.append((OSIS[m[1]], int(m[2]), int(m[3]) if m[3] else None))
    else:
        code = "-".join(b + f".{c}" + (f".{v}" if v else "") for b, c, v in dict.fromkeys(parts))
        nums = [int(x) for x in re.findall(r"\d+", re.sub(r"^\s*(?:[1-4]|I{1,3}V?)\s+(?=[A-Z])", "", text))]
        first = parts[0][2] or parts[0][1]
        same = not nums or first in nums or (parts[0][0] in ONE_CHAPTER and parts[0][1] in nums)
        if parts[0][2] and len(nums) == 1 and re.fullmatch(r"\D*(\d+)\D*", text) and parts[0][0] not in ONE_CHAPTER:
            same = nums[0] in (parts[0][1], parts[0][2])
        if m2 := re.match(r"\s*(?:(?:I{1,3}|IV|[12]) )?[A-Zψ][a-z]*", text):
            known = abbr.get(m2[0].strip())
            same = same and (known in (None, parts[0][0]) or (known == "2ES" and parts[0][0] in ("EZR", "NEH")))
        if parts[0][2] and same and (m := re.search(r"(\d+)(?: ?\((\d+)\))? ?:(\d+)", text)) and parts[0][0] not in ONE_CHAPTER:
            same = (parts[0][1] in (int(m[1]), int(m[2] or 0)) or named == "2ES") and parts[0][2] == int(m[3])
        if same:
            at = locate(code)
            if at and raw.startswith("LXX:"):
                at = {"q": code}
            if at:
                stats["refs_" + next(iter(at))] += 1
                return at
    stats["refs_book_without_code" if src.split(".")[0] in NO_CODE or named == "1ES" else "refs_unresolved"] += 1
    return {"o": raw}


# ---------------------------------------------------------------- Textaufbau
def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tag(name, inner, **at):
    a = "".join(f' {k}="{esc(v).replace(chr(34), "&quot;")}"' for k, v in at.items() if v)
    return f"<{name}{a}>{inner}</{name}>"


def tidy(s):
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"<(g|i|x|h|f|sup|sub)((?: [^<>]*)?)> ", r" <\1\2>", s)  # Leerraum aus der Marke herausziehen
    s = re.sub(r" </(g|i|x|h|f|sup|sub)>", r"</\1> ", s)
    return re.sub(r"\s+", " ", s).strip()


def plain(xml):
    return re.sub(r"\s+", " ", "".join(ET.fromstring(f"<t>{xml}</t>").itertext())).strip()


# ---------------------------------------------------------------- LSJ
# Titelkürzel -> Buch; LXX-Titel gelten nur nach dem Autor «LXX». 1–4 Ki. = 1–4 Königtümer (1 Sam–2 Kön).
LSJ_OT = {"Ge.": "GEN", "Ex.": "EXO", "Le.": "LEV", "Nu.": "NUM", "De.": "DEU", "Jo.": "JOS", "Jd.": "JDG", "Ru.": "RUT",
          "1 Ki.": "1SA", "2 Ki.": "2SA", "3 Ki.": "1KI", "4 Ki.": "2KI", "1 Ch.": "1CH", "2 Ch.": "2CH", "2 Es.": "2ES",
          "Ne.": "NEH", "Es.": "EST", "Ju.": "JDT", "To.": "TOB", "1 Ma.": "1MA", "2 Ma.": "2MA", "Ps.": "PSA", "Pr.": "PRO",
          "Ec.": "ECC", "Ca.": "SNG", "Jb.": "JOB", "Si.": "SIR", "Wi.": "WIS", "Ho.": "HOS", "Am.": "AMO", "Mi.": "MIC",
          "Jl.": "JOL", "Ob.": "OBA", "Jn.": "JON", "Na.": "NAM", "Hb.": "HAB", "Ze.": "ZEP", "Hg.": "HAG", "Za.": "ZEC",
          "Ma.": "MAL", "Is.": "ISA", "Je.": "JER", "Ba.": "BAR", "La.": "LAM", "Ez.": "EZK", "Da.": "DAN"}
LSJ_NT = {"Ev.Matt.": "MAT", "Ev.Marc.": "MRK", "Ev.Luc.": "LUK", "Ev.Jo.": "JHN", "Act.Ap.": "ACT", "Ep.Rom.": "ROM",
          "1 Ep.Cor.": "1CO", "2 Ep.Cor.": "2CO", "Ep.Gal.": "GAL", "Ep.Eph.": "EPH", "Ep.Phil.": "PHP", "Ep.Col.": "COL",
          "1 Ep.Thess.": "1TH", "2 Ep.Thess.": "2TH", "1 Ep.Ti.": "1TI", "2 Ep.Ti.": "2TI", "Ep.Tit.": "TIT",
          "Ep.Philem.": "PHM", "Ep.Hebr.": "HEB", "Ep.Heb.": "HEB", "Ep.Jac.": "JAS", "1 Ep.Pet.": "1PE", "2 Ep.Pet.": "2PE",
          "1 Ep.Jo.": "1JN", "2 Ep.Jo.": "2JN", "3 Ep.Jo.": "3JN", "Ep.Jud.": "JUD", "Apoc.": "REV"}
LSJ_DROP_WS = {"cit", "bibl", "xr", "gramGrp"}  # Leerraum am Rand dieser Elemente stammt vom Einrücken der Datei


class LsjText:
    """Fortlaufender Text eines Eintrags; merkt sich den Zusammenhang für Folgestellen (gleiches Buch, ohne Titel)."""

    def __init__(self, stats):
        self.stats, self.author, self.book, self.gap = stats, None, None, ""

    def conv(self, text, greek):
        return esc(beta(text, self.stats) if greek else text)

    def walk(self, el, greek):
        """-> XML-Fragment des Inhalts von el"""
        out = []
        kids = list(el)
        first = el.text or ""
        if el.tag in LSJ_DROP_WS:
            first = first.lstrip()
        self.gap += first
        out.append(self.conv(first, greek))
        for i, ch in enumerate(kids):
            out.append(self.element(ch, greek))
            tail = ch.tail or ""
            if el.tag in LSJ_DROP_WS and i == len(kids) - 1:
                tail = tail.rstrip()
            self.gap += tail
            out.append(self.conv(tail, greek))
        return "".join(out)

    def element(self, el, greek):
        g = {"greek": True, "la": False}.get(el.get("lang"), greek)
        if el.tag in ("pb", "note"):
            return ""
        if el.tag == "bibl":
            return self.bibl(el, g)
        inner = self.walk(el, g)
        if not inner.strip():
            return inner
        if el.tag == "tr":
            self.stats["glosses"] += 1
            return tag("g", inner)
        if el.tag == "ref":
            self.stats["crossrefs"] += 1
            return tag("x", inner)
        return inner

    def bibl(self, el, greek):
        self.stats["citations"] += 1
        author = re.sub(r"\s+", " ", el.findtext("author") or "").strip()
        title = re.sub(r"\s+", " ", el.findtext("title") or "").strip()
        scope = re.sub(r"\s+", " ", " ".join("".join(x.itertext()) for x in el.findall("biblScope"))).strip()
        gap, self.gap = self.gap, ""
        at = {}
        n = el.get("n") or ""
        book = None
        if author in ("", "LXX") and title in LSJ_NT:
            book = LSJ_NT[title] if not author else None
        elif title in LSJ_OT and (author == "LXX" or (not author and self.author == "LXX")):
            book = LSJ_OT[title]
        elif not author and not title and self.book and re.fullmatch(r"[\s,;:.()]*(?:(?:cf|al|etc)\.)?[\s,;:]*", gap) \
                and re.match(r"\d+(\(\d+\))?\.\d+", scope) and re.match(r"urn:cts:greekLit:tlg(0527|0031)\.", n):
            book = self.book
        if author:
            self.author = author
        self.book = book
        if book:
            m = re.fullmatch(r"(\d+)(?:\((\d+)\))?\.(\d+)(?:\(\d+\))?(?:sq|s|f)*\.?", scope)
            ref = None
            if m:
                c, v = int(m[1]), int(m[3])
                b = book
                if b == "2ES":
                    b, c = ("EZR", c) if c <= 10 else ("NEH", c - 10)
                ref = f"{b}.{c}.{v}"
            elif book in ONE_CHAPTER and re.fullmatch(r"\d+", scope):
                ref = f"{book}.1.{int(scope)}"
            if ref:
                at = locate(ref) or {}
            self.stats["refs_" + next(iter(at)) if at else "refs_unresolved"] += 1
        if n:
            at["u"] = re.sub(r"^(urn:cts:greekLit:|Perseus:abo:)", "", n)
        inner = self.walk(el, False)
        self.gap = ""
        return tag("c", tidy(inner), **at)


def lsj_word(b):
    """Betacode eines Stichworts -> Wortform ohne Längenzeichen."""
    w = re.sub(r"[⏑–\u0304\u0306]", "", unicodedata.normalize("NFD", beta(b, collections.Counter())))
    w = unicodedata.normalize("NFC", w)
    return w[:-1] + "ς" if w.endswith("σ") and len(w) > 1 else w


def lsj_entry(el, stats):
    key = el.get("key")
    m = re.fullmatch(r"(.*?)(\d*)", key, re.S)
    lemma = lsj_word(m[1].strip())
    rec = {"lemma": lemma}
    if m[2]:
        rec["hom"] = int(m[2])
    if el.get("type") == "gloss":
        rec["kind"] = "gloss"
    forms = []  # weitere Stichwörter und Nebenformen; darunter Artikel, die die Quelle in den Eintrag davor gezogen hat
    for o in el.iter("orth"):
        w = re.sub(r"\s+", " ", "".join(o.itertext())).strip(" ,.:;[]")
        if o.get("lang") == "greek" and re.search(r"[a-z]", w) and not re.search(r"^-|-$|[\s<>\[\]]", w):
            w = lsj_word(w.replace("-", ""))
            if w != lemma and w not in forms:
                forms.append(w)
    if forms:
        rec["forms"] = forms
        stats["forms"] += len(forms)
    tx = LsjText(stats)
    head, senses, cur = [], [], None
    seen = {"pos": [], "gen": [], "infl": []}

    def push(s):
        nonlocal cur
        if cur is None:
            head.append(s)
        else:
            cur.append(s)
    push(tx.conv(el.text or "", False))
    for ch in el:
        if ch.tag == "sense":
            t = tidy(tx.walk(ch, False))
            stats["senses"] += 1
            senses.append((ch.get("n"), int(ch.get("level")), [t]))
            cur = []
            senses.append((None, None, cur))
        else:
            if cur is None:
                for f, names in (("pos", ("pos",)), ("gen", ("gen",)), ("infl", ("itype",))):
                    for x in ch.iter():
                        if x.tag in names:
                            v = plain(tx.conv("".join(x.itertext()), x.get("lang") == "greek")).strip(" ,;.:()[]" if f != "pos" else " ,;:()[]")
                            if v and v not in seen[f]:
                                seen[f].append(v)
            push(tx.element(ch, False))
        tx.gap += ch.tail or ""
        push(tx.conv(ch.tail or "", False))
    for f, v in seen.items():
        if v:
            rec[f] = v
    h = tidy("".join(head))
    if h:
        rec["head"] = h
    out = []
    for n, level, parts in senses:
        t = tidy("".join(parts))
        if n is None and not t:
            continue
        s = {}
        if n is not None:
            s.update({"n": n, "l": level} if n else {"l": level})
        s["t"] = t
        out.append(s)
    if out:
        rec["senses"] = out
    return rec


def import_lsj(raws, stats):
    groups = collections.OrderedDict()
    for i, (path, raw) in enumerate(raws.items()):
        root = ET.fromstring(raw)
        if "licenses/by-sa/4.0" not in "".join(root.find("teiHeader").itertext()):
            sys.exit(f"ERROR: Lizenzangabe in {path} geändert – Lizenz neu prüfen")
        body = groups.setdefault(LSJ_FILE_LETTER[i], collections.OrderedDict())
        for e in root.iter("entryFree"):
            if e.get("id") in body:
                sys.exit(f"ERROR: doppelter Schlüssel {e.get('id')}")
            body[e.get("id")] = lsj_entry(e, stats)
            stats["entries"] += 1
    return groups


# ---------------------------------------------------------------- Abbott-Smith
AS_NS = "{http://www.crosswire.org/2013/TEIOSIS/namespace}"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"


def strong(raw):
    m = re.fullmatch(r"([GH])0*(\d+)([a-z]?)", raw.strip())
    return f"{m[1]}{int(m[2]):04d}{m[3]}" if m else None


AS_STATE = {}  # zuletzt genanntes Buchkürzel des Eintrags


def as_text(el, stats, skip=()):
    out = [esc(el.text or "")]
    for ch in el:
        if not isinstance(ch.tag, str):
            out.append(esc(ch.tail or ""))
            continue
        name = ch.tag.replace(AS_NS, "")
        if name in skip or name in ("pb",):
            pass
        elif name == "lb":
            out.append(" ")
        elif name == "note":
            if ch.get("type") != "occurrencesNT":
                out.append(tag("n", tidy(as_text(ch, stats))))
        elif name == "ref":
            inner = tidy(as_text(ch, stats))
            if ch.get("osisRef") is not None:
                stats["citations"] += 1
                out.append(tag("c", inner, **osis_attrs(ch.get("osisRef"), "".join(ch.itertext()), AS_ABBR, AS_STATE, stats)))
            else:
                stats["crossrefs"] += 1
                out.append(tag("x", inner, to=(ch.get("target") or "").lstrip("#")))
        elif name == "foreign" and ch.get(XML_LANG) in ("heb", "arc"):
            out.append(tag("h", as_text(ch, stats), s=" ".join(filter(None, (strong(x) for x in re.split(r"[ ,|]+", ch.get("n") or "") if x)))))
        elif name == "gloss":
            stats["glosses"] += 1
            out.append(tag("g", as_text(ch, stats)))
        elif name == "emph":
            out.append(tag("i", as_text(ch, stats)))
        elif name == "hi":
            out.append(tag("sup" if ch.get("rend") == "superscript" else "sub", as_text(ch, stats)))
        else:
            out.append(as_text(ch, stats))
        out.append(esc(ch.tail or ""))
    return "".join(out)


def nested_senses(el, level, ns, render, out, stats, extra=None):
    """Verschachtelte <sense> -> flache Liste in Lesefolge mit Stufe l; Text nach Unterbedeutungen folgt ohne n."""
    s = {}
    if el.get("n"):
        s["n"] = el.get("n").strip()
    s["l"] = level
    if extra:
        s.update(extra(el))
    stats["senses"] += 1
    shell = ET.Element("t")
    shell.text = el.text
    parts, cur = [], shell
    for ch in el:
        if ch.tag == ns + "sense":
            parts += [cur, ch]
            cur = ET.Element("t")
            cur.text = ch.tail
        else:
            cur.append(ch)
    parts.append(cur)
    for i, p in enumerate(parts):
        if p.tag == ns + "sense":
            nested_senses(p, level + 1, ns, render, out, stats, extra)
            continue
        t = tidy(render(p))
        if i == 0:
            if t or "n" in s:
                out.append({**s, "t": t})
        elif t:
            out.append({"l": level, "t": t})


def as_entry(el, stats):
    AS_STATE.clear()
    n = el.get("n") or ""
    names = n.split("|")
    orth = el.find(f".//{AS_NS}orth")
    orth = re.sub(r"\s+", " ", "".join(orth.itertext())).strip(" ,.") if orth is not None else ""
    rec = {}
    if not n:
        lem = el.find(f".//{AS_NS}form[@type='lemma']")
        rec["lemma"] = unicodedata.normalize("NFC", "".join(lem.itertext())).strip(" ,.-") if lem is not None else ""
        rec["kind"] = "verb_forms"
    else:
        m = re.fullmatch(r"(.*?)(?:_(\d+))?", names[0])
        lemma = unicodedata.normalize("NFC", m[1])
        orth = unicodedata.normalize("NFC", orth)
        rec["lemma"] = orth if orth.casefold() == lemma.casefold() else lemma
        if m[2]:
            rec["hom"] = int(m[2])
        st = [s for s in (strong(x) for x in names[1:]) if s]
        if st:
            rec["strong"] = st
    occ = el.find(f"{AS_NS}note[@type='occurrencesNT']")
    if occ is not None and (occ.text or "").strip():
        rec["nt_count"] = int(occ.text) if occ.text.strip().isdigit() else occ.text.strip()
    pos = list(dict.fromkeys(re.sub(r"\s+", " ", "".join(p.itertext())).strip(" ,") for p in el.iter(AS_NS + "pos")))
    if pos:
        rec["pos"] = pos
    fields = {"head": [], "lxx": [], "deriv": [], "related": []}
    senses, started = [], False

    def put(field, t):
        if started and field == "head":
            t = tidy(t)
            if t:
                senses.append({"t": t})
        else:
            fields[field].append(t)
    put("head", esc(el.text or ""))
    for ch in el:
        if isinstance(ch.tag, str):
            name = ch.tag.replace(AS_NS, "")
            if name == "sense":
                started = True
                nested_senses(ch, 0, AS_NS, lambda p: as_text(p, stats), senses, stats)
            elif name == "etym":
                fields["deriv"].append(esc(ch.text or ""))
                for sg in ch:
                    if not isinstance(sg.tag, str):
                        continue
                    wrap = ET.Element("t")
                    tail, sg.tail = sg.tail, None
                    wrap.append(sg)
                    fields["lxx" if sg.get("type") == "septuagint" else "deriv"].append(as_text(wrap, stats))
                    fields["deriv"].append(esc(tail or ""))
            elif name == "re":
                fields["related"].append(as_text(ch, stats))
            else:
                wrap = ET.Element("t")
                tail, ch.tail = ch.tail, None
                wrap.append(ch)
                put("head", as_text(wrap, stats))
                ch.tail = tail
        put("head", esc(ch.tail or ""))
    for f, parts in fields.items():
        t = tidy(" ".join(parts) if f != "head" else "".join(parts))
        if t:
            rec[f] = t
    if senses:
        rec["senses"] = senses
    return rec


def import_as(raws, stats):
    raw = next(iter(raws.values()))
    root = ET.fromstring(raw)
    groups = collections.OrderedDict((name, collections.OrderedDict()) for name in GREEK_LETTERS.values() if name != "DIGAMMA")
    used = collections.Counter()
    for e in root.iter(AS_NS + "entry"):
        rec = as_entry(e, stats)
        base = unicodedata.normalize("NFD", rec["lemma"])
        first = next((c for c in base.lower() if c.isalpha()), "")
        letter = GREEK_LETTERS.get({v: k for k, v in BETA.items()}.get(first))
        if not letter:
            sys.exit(f"ERROR: Abbott-Smith-Eintrag ohne griechischen Anfangsbuchstaben: {rec['lemma']!r}")
        key = ("V-" if rec.get("kind") else "") + rec["lemma"]
        used[key] += 1
        if used[key] > 1:
            key += f"_{used[key]}"
        groups[letter][key] = rec
        stats["entries"] += 1
        stats["verb_forms_entries"] += rec.get("kind") == "verb_forms"
    return groups


# ---------------------------------------------------------------- BDB
BDB_NS = "{http://openscriptures.github.com/morphhb/namespace}"


def bdb_text(el, stats, skip=("status", "page")):
    out = [esc(el.text or "")]
    for ch in el:
        name = ch.tag.replace(BDB_NS, "")
        if name in skip:
            pass
        elif name == "ref":
            stats["citations"] += 1
            text = "".join(ch.itertext())
            out.append(tag("c", tidy(esc(text)), **osis_attrs(ch.get("r") or "", text, BDB_ABBR, {}, stats)))
        elif name == "w" and ch.get("src"):
            stats["crossrefs"] += 1
            out.append(tag("x", bdb_text(ch, stats), to=ch.get("src")))
        elif name == "foreign":
            stats["placeholders"] += (ch.text or "") in ("Arabic", "Syriac", "Ethiopic", "Persian")
            out.append(tag("f", bdb_text(ch, stats), l=ch.get(XML_LANG)))
        elif name == "def":
            stats["glosses"] += 1
            out.append(tag("g", bdb_text(ch, stats)))
        elif name == "em":
            out.append(tag("i", bdb_text(ch, stats)))
        else:
            out.append(bdb_text(ch, stats))
        out.append(esc(ch.tail or ""))
    return "".join(out)


def import_bdb(raws, stats):
    raws = {pathlib.PurePosixPath(k).name: v for k, v in raws.items()}
    index = collections.defaultdict(list)
    for e in ET.fromstring(raws["LexicalIndex.xml"]).iter(BDB_NS + "entry"):
        w, x = e.find(BDB_NS + "w"), e.find(BDB_NS + "xref")
        stats["index_entries"] += 1
        if x is None or not x.get("bdb"):
            stats["index_without_bdb"] += 1
            continue
        it = {}
        if (x.get("strong") or "").isdigit():
            it["strong"] = f"H{int(x.get('strong')):04d}" + (x.get("aug") or "")
        elif x.get("strong"):
            it["prefix"] = x.get("strong")  # Kennbuchstabe der OSHB für vorangestellte Partikeln (b, k, l, m, …)
        it["lemma"] = w.text
        it["translit"] = w.get("xlit")
        for f, k in (("pos", "pos"), ("def", "gloss")):
            if e.findtext(BDB_NS + f):
                it[k] = e.findtext(BDB_NS + f)
        index[x.get("bdb")].append(it)
    groups = collections.OrderedDict()
    for part in ET.fromstring(raws["BrownDriverBriggs.xml"]).iter(BDB_NS + "part"):
        lang = part.get(XML_LANG)
        letter = HEBREW_LETTERS[re.sub(r"[^א-ת]", "", part.get("title"))[0]]
        body = groups.setdefault(("HEB", letter) if lang == "heb" else ("ARC", None), collections.OrderedDict())
        for e in part.iter(BDB_NS + "entry"):
            w = e.find(f".//{BDB_NS}w")
            rec = {"lemma": (w.text or "").strip() if w is not None else ""}
            for a, k in (("mod", "hom"), ("type", "kind")):
                if e.get(a):
                    rec[k] = e.get(a)
            idx = index.get(e.get("id"), [])
            st = list(dict.fromkeys(i["strong"] for i in idx if i.get("strong")))
            if st:
                rec["strong"] = st
            pos = list(dict.fromkeys(p for p in (re.sub(r"\s+", " ", "".join(x.itertext())).strip(" ,") for x in e.findall(BDB_NS + "pos")) if p))
            if pos:
                rec["pos"] = pos
            if e.get("cite") == "full":
                rec["cite_full"] = True
            if e.get("form") == "false":
                rec["form_attested"] = False
            status = e.find(BDB_NS + "status")
            rec["source_status"] = status.text
            rec["page"] = int(status.get("p"))
            stats["status_" + status.text] += 1
            if idx:
                rec["index"] = idx
            head, senses, cur = ET.Element("t"), [], None
            head.text = e.text
            cur = head
            for ch in list(e):
                if ch.tag == BDB_NS + "sense":
                    if cur is not head and (t := tidy(bdb_text(cur, stats))):
                        senses.append({"t": t})
                    nested_senses(ch, 1, BDB_NS, lambda p: bdb_text(p, stats), senses, stats,
                                  lambda s: {"stem": " ".join("".join(x.itertext()).strip() for x in s.findall(BDB_NS + "stem"))}
                                  if s.find(BDB_NS + "stem") is not None else {})
                    cur = ET.Element("t")
                    cur.text = ch.tail
                else:
                    cur.append(ch)
            if cur is not head and (t := tidy(bdb_text(cur, stats))):
                senses.append({"t": t})
            h = tidy(bdb_text(head, stats))
            if h:
                rec["head"] = h
            if senses:
                rec["senses"] = senses
            body[e.get("id")] = rec
            stats["entries"] += 1
            stats["with_strong"] += bool(st)
    return groups


# ---------------------------------------------------------------- Ausgabe
FORMAT_DE = ("head, senses[].t, lxx, deriv und related sind XML-Fragmente: <g> Bedeutung; <c> Belegstelle im Wortlaut der Quelle "
             "(r = Bibelstelle in der Navigationszählung, q = Bibelstelle in der Zählung der Quelle, u = Kennung des antiken Werks, "
             "o = nicht eindeutige Angabe der Quelle); <x> Querverweis; <h s> hebräisches Wort mit Strong-Nummer; <f l> Wort einer "
             "anderen Sprache; <i>, <sup>, <sub>; <n> Anmerkung der digitalen Fassung. senses: n = Zählung, l = Stufe, in Lesefolge.")
BOOKS = {
    "LSJ-GRC": {
        "title": "Liddell–Scott–Jones, A Greek-English Lexicon (1940), Perseus-Digitalisat", "language": "grc",
        "src": "lsj", "license": "CC BY-SA 4.0", "bib": "SRC-LSJ",
        "key": "Eintrags-ID von Perseus (n1 …); Zuordnung zu Tokens über lemma, sonst forms. Der LSJ kennt keine Strong-Nummern.",
        "attribution": "Henry George Liddell, Robert Scott, Sir Henry Stuart Jones, Roderick McKenzie, A Greek-English Lexicon, Oxford "
                       "(Clarendon Press) 1940; digitale Fassung: Perseus Digital Library, Tufts University, "
                       "http://www.perseus.tufts.edu/ (CC BY-SA 4.0). Berichtigungen sind Perseus anzubieten.",
        "changes_de": "Alle Einträge, Bedeutungen, Belegstellen und Zitate übernommen. Betacode in Unicode umgesetzt; TEI-Auszeichnung auf "
                      "die Marken in format_de verdichtet: Die Unterscheidung von Autor, Titel und Stelle innerhalb einer Belegstelle, die "
                      "Marken für Zitat, fremdsprachiges Wort, Datum, Ort und Grammatikangaben sowie Seitenumbrüche entfallen, der Text "
                      "selbst bleibt. Wortart, Artikel, Endungen sowie weitere Stichwörter und Nebenformen zusätzlich als Felder pos, gen, infl, forms. Bibelstellen als kanonische "
                      "Stellen ergänzt. Nicht enthalten: Vorwort, Autoren- und Abkürzungsverzeichnis.",
        "versification": "NT: griechische Zählung; Septuaginta: LXX (Swete)",
        "versification_de": "q steht in der Zählung der Septuaginta (Psalmen, Jeremia, Sprüche … weichen vom Hebräischen ab) und ist nicht "
                            "umgerechnet; r nur in Kapiteln, in denen TVTMS weder für das Griechische noch für das Hebräische eine Abweichung nennt. «1–4 Ki.» = 1–2 Samuel, 1–2 Könige.",
        "limits_de": "Digitalisat mit Erfassungsfehlern; «<*>» steht für von der Quelle nicht gelesene Zeichen. Rund 1100 Artikel stecken "
                     "in der Quelle im Eintrag davor. Die meisten sind über forms auffindbar, rund 200 nicht, weil die Quelle sie "
                     "nicht als Stichwort auszeichnet (z. B. φυλακή im Eintrag φυλακεύς, ἀσθενέω im Eintrag ἀσθένεια); ihr Text ist vorhanden. Die erste Bedeutung trägt in "
                     "der Quelle oft «A», auch wo der Druck nicht zählt. Stand der Forschung 1940, ohne die Supplemente von 1968 und 1996. "
                     "Nicht am Druck geprüft."},
    "AS-GRC": {
        "title": "Abbott-Smith, A Manual Greek Lexicon of the New Testament (1922)", "language": "grc",
        "src": "as", "license": "gemeinfrei (Public Domain)", "bib": "SRC-ABBOTT-SMITH",
        "key": "Lemma, bei gleichen Lemmata mit _2, _3; «V-…» = Verzeichnis unregelmässiger Verbformen. Zuordnung über Lemma oder strong.",
        "attribution": "G. Abbott-Smith, A Manual Greek Lexicon of the New Testament, New York (Scribner's) 1922; digitale Fassung: "
                       "translatable-exegetical-tools/Abbott-Smith (gemeinfrei)",
        "changes_de": "Alle Einträge übernommen, Text unverändert; TEI-Auszeichnung auf die Marken in format_de verdichtet, "
                      "Seitenumbrüche und Bearbeitungskommentare weggelassen; hebräische Entsprechungen der Septuaginta (lxx) und Herleitung "
                      "(deriv) als eigene Felder; OSIS-Stellen in kanonische Stellen umgesetzt, dabei «Es» (Ester) berichtigt, "
                      "das die digitale Fassung meist als Esra auszeichnet. Nicht enthalten: Vorwort und Abkürzungsverzeichnis.",
        "versification": "NT: griechische Zählung; AT: gemischt (LXX, hebräisch, englisch)",
        "versification_de": "Im Alten Testament nennt die Quelle teils die griechische, teils die hebräische Zählung, oft beide («Ps 44 (45):15»). "
                            "r nur in Kapiteln, in denen TVTMS weder für das Hebräische noch für das Griechische eine Abweichung nennt; "
                            "sonst q wie in der Quelle, nicht umgerechnet. «I–IV Ki» = 1–2 Samuel, 1–2 Könige.",
        "limits_de": "nt_count beruht auf dem Text von 1922. Zeichen im Kopf: * nicht in der Septuaginta, ** nur in Apokryphen oder späteren "
                     "Übersetzungen, † nicht bei klassischen Autoren; † am Ende: alle Stellen des NT genannt. Nicht am Druck geprüft."},
    "BDB": {
        "title": "Brown–Driver–Briggs, A Hebrew and English Lexicon of the Old Testament (1906), Fassung OpenScriptures (unvollständig)",
        "src": "bdb", "license": "CC BY 4.0", "bib": "SRC-BDB",
        "key": "Eintrags-ID von OpenScriptures; Zuordnung zu Tokens über strong (aus LexicalIndex.xml, mit Zusatzbuchstaben der OSHB).",
        "attribution": "Open Scriptures Hebrew Bible Project, HebrewLexicon (CC BY 4.0); Text von Brown, Driver, Briggs gemeinfrei",
        "changes_de": "Alle Einträge der Quelle übernommen; Auszeichnung auf die Marken in format_de verdichtet; Strong-Nummern, Umschrift und "
                      "Kurzglosse aus LexicalIndex.xml ergänzt (index), dessen TWOT-Nummern und Wurzelverweise weggelassen; OSIS-Stellen in "
                      "kanonische Stellen umgesetzt.",
        "versification": "hebräisch (BHS/WLC)",
        "versification_de": "Der BDB zählt nach der hebräischen Bibel. r nur in Kapiteln, in denen TVTMS keine Abweichung zur englischen Zählung "
                            "nennt; sonst q in hebräischer Zählung, nicht umgerechnet (scripts/versification.py).",
        "limits_de": "Kein vollständiger BDB. source_status laut Dokumentation der Quelle: done = gibt den gedruckten Artikel ganz wieder; ref = "
                     "Stellen ergänzt, aber unvollständig; base = nur Grundbedeutungen und Gliederung, ohne Belege; made = Verweis auf einen "
                     "anderen Eintrag; new, added = Wurzeleinträge ohne Strong-Nummer. cite_full: Der gedruckte BDB nennt alle Stellen (†); "
                     "hier fehlen sie meist. Arabische, syrische und äthiopische Wörter sind nur als «Arabic», «Syriac», «Ethiopic» vermerkt. "
                     "Nicht am Druck geprüft."},
}


def write(ziel, rid, meta, lang, entries, part, files, stats, expected):
    out = ziel / f"{rid}.json"
    old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    today = (old.get("import") or {}).get("imported_on") or datetime.date.today().isoformat()
    src = SOURCES[meta["src"]]
    keys = list(entries)
    files = [{"path": p, "sha256": s} for p, s in files]
    rec = {"id": rid, "type": "lexicon", "status": "imported_unreviewed", "tags": [],
           "title": meta["title"], "part": part, "language": lang, "gloss_language": "en", "key": meta["key"],
           "bibliographic_source": meta["bib"],
           "source": {"repository": src["repository"], "commit": src["commit"],
                      **({"path": files[0]["path"], "sha256": files[0]["sha256"]} if len(files) == 1 else {"files": files}),
                      "license": meta["license"], "attribution": meta["attribution"], "changes_de": meta["changes_de"]},
           "format_de": FORMAT_DE, "versification": meta["versification"], "versification_de": meta["versification_de"],
           "limits_de": meta["limits_de"],
           "range": None,
           "counts": {"entries": len(entries), "senses": sum(len(e.get("senses", [])) for e in entries.values())},
           "import": {"tool": "scripts/import_lexica_voll.py", "imported_on": today},
           "knowledge": {"asserted_at": today, "supersedes": None}}
    del rec["range"]  # «range» ist im Validator ein Feld für Bibelstellen
    rec["lemma_range"] = [entries[keys[0]]["lemma"], entries[keys[-1]]["lemma"]]
    head = json.dumps(rec, ensure_ascii=False, indent=1)
    body = ",\n".join(f"{json.dumps(k, ensure_ascii=False)}:{json.dumps(v, ensure_ascii=False, separators=(',', ':'))}" for k, v in entries.items())
    out.write_text(head[:-2] + ',\n "entries": {\n' + body + "\n }\n}\n", encoding="utf-8")
    expected.add(out.name)
    return out.stat().st_size


def split(entries):
    """Einträge in Teile unter MAX_BYTES (Lesefolge bleibt)."""
    size, chunks, cur = 0, [], collections.OrderedDict()
    for k, v in entries.items():
        n = len(json.dumps(v, ensure_ascii=False, separators=(",", ":")).encode("utf-8")) + len(k) + 5
        if cur and size + n > MAX_BYTES:
            chunks.append(cur)
            cur, size = collections.OrderedDict(), 0
        cur[k] = v
        size += n
    return chunks + ([cur] if cur else [])


def load(quellen, name, laden):
    src, raws = SOURCES[name], collections.OrderedDict()
    for path, sha in src["files"].items():
        f = quellen / name / pathlib.PurePosixPath(path).name
        if not f.exists():
            if not laden:
                sys.exit(f"ERROR: {f} fehlt (--laden)")
            f.parent.mkdir(parents=True, exist_ok=True)
            url = src["repository"].replace("https://github.com/", "https://raw.githubusercontent.com/") + f"/{src['commit']}/{path}"
            f.write_bytes(urllib.request.urlopen(url, timeout=300).read())
        raw = f.read_bytes()
        got = hashlib.sha256(raw).hexdigest()
        if got != sha:
            sys.exit(f"ERROR: {f} hat SHA-256 {got}, erwartet {sha}")
        raws[path] = raw
    return raws


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quellen", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data/lexica/voll")
    ap.add_argument("--nur", choices=["lsj", "as", "bdb"])
    args = ap.parse_args()
    args.ziel.mkdir(parents=True, exist_ok=True)
    for name, func, prefix in (("lsj", import_lsj, "LSJ-GRC"), ("as", import_as, "AS-GRC"), ("bdb", import_bdb, "BDB")):
        if args.nur and args.nur != name:
            continue
        raws, stats, expected, total = load(args.quellen, name, args.laden), collections.Counter(), set(), 0
        sha = SOURCES[name]["files"]
        for i, (group, entries) in enumerate(func(raws, stats).items()):
            if not entries:
                continue
            lang, letter, pre = "grc", group, prefix
            if name == "bdb":
                lang, letter = ("hbo" if group[0] == "HEB" else "arc"), group[1]
                pre = f"BDB-{group[0]}"
            files = [list(sha.items())[i]] if name == "lsj" else list(sha.items())
            chunks = split(entries)
            for k, chunk in enumerate(chunks, 1):
                rid = f"LEX-{pre}" + (f"-{letter}" if letter else "") + (f"-{k:02d}" if len(chunks) > 1 else "")
                part = {"letter": letter, "number": k, "of": len(chunks)}
                total += write(args.ziel, rid, BOOKS[prefix], lang, chunk, part, files, stats, expected)
        for f in args.ziel.glob(f"LEX-{prefix}*.json"):
            if f.name not in expected:
                f.unlink()  # überzählige Teile eines früheren Laufs dieses Werkzeugs
        print(f"{prefix:8} {len(expected)} Dateien, {total / 1e6:.1f} MB, " + ", ".join(f"{k} {v}" for k, v in sorted(stats.items())))
    print("PASS")


if __name__ == "__main__":
    main()
