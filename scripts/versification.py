"""Umrechnung von Verszählungen nach TVTMS (STEPBible, CC BY 4.0; data/versification/VRS-TVTMS-<BUCH>.json).

Umgesetzt: hebräische Zählung (WLC/MACULA Hebrew) -> Navigationszählung (KJV, englische Tradition), mit dem Text (heb_to_kjv)
oder ohne (hebrew_verse_map). rule_targets wertet dieselben Regeln für andere Traditionen aus (Griechisch, Latein; für
Septuaginta, Vulgata, Peschitta und Koptisch weiterverarbeitet in scripts/zaehlung.py).

    plan = heb_to_kjv("JOL", verses)    # verses: {"JOL.3.1": ["וְהָיָה", ...], ...} (Wörter je Vers, Quellzählung)
    plan["JOL.3.1"] -> [("JOL.2.28", 0, None)]   # (Zielvers, ab Wort, bis Wort) – Teilstücke eines Quellverses

Regeln (TVTMS, Teil «Expanded»):
- Zeilen gelten für eine Quelltradition, wenn «Hebrew» zu ihrem source_type gehört und ihre Bedingungen («tests»)
  am Quelltext erfüllt sind (Vers existiert/fehlt, letzter Vers des Kapitels, Längenvergleiche in Wörtern).
- «Renumber verse»/«Keep verse»: ganzer Vers bekommt die Zielstelle.
- «Renumber title» (Psalmüberschriften als eigener hebräischer Vers): Die englische Tradition zählt die Überschrift
  als «Vers 0», die Navigation kennt keinen Vers 0. Die Überschrift wird deshalb dem ersten Vers vorangestellt
  (Ziel = Vers 1) und als Überschrift gekennzeichnet (kind "title").
- «DividedPrev/Next», «MergedPrev»: Ein Quellvers wird an einen Nachbarvers angehängt bzw. geteilt. Wo TVTMS
  keinen Teilungspunkt angibt, steht er in SPLITS (erstes Wort des zweiten Teils, Konsonanten), am Text geprüft.
- «MergedNext verse»: Der Quellvers behält seine Stelle, ein vorangehender Quellvers wird ihm vorangestellt.
- «IfEmpty verse»: Vers fehlt im Quelltext; der Zielvers bleibt leer (wird gemeldet, nicht erfunden).
Nach der Umrechnung prüft der Aufrufer, dass die Verszahlen je Kapitel der Navigation entsprechen.
"""
import json
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
VRS = ROOT / "data" / "versification"

# Quellvers -> Beginn des zweiten Teils («!b»): Konsonanten des ersten Worts (Hebräisch, WLC) bzw. die ersten Wörter ohne
# Akzente (Griechisch, SBLGNT).
# ACT 19,40b = KJV 19,41 («And when he had thus spoken, he dismissed the assembly»: καὶ ταῦτα εἰπὼν);
# 2CO 13,12b = KJV 13,13 («All the saints salute you»: ἀσπάζονται ὑμᾶς).
# ISA 63,19b = KJV 64,1 («Oh that thou wouldest rend the heavens»: לוּא); PSA 13,6b = KJV 13,6 («I will sing»: אָשִׁירָה).
SPLITS = {"ISA.63.19": "לוא", "PSA.13.6": "אשירה", "ACT.19.40": "και ταυτα ειπων", "2CO.13.12": "ασπαζονται υμας"}

# «verse*» (Umstellung): Wo SBLGNT und KJV zwei Verse in anderer Folge haben, behält die Navigation die Folge des SBLGNT, wie
# heutige Übersetzungen: Phil 1,16 = «aus Liebe», 1,17 = «aus Eigennutz» (KJV umgekehrt).
TEXTFOLGE = {"PHP"}

# Versgrenzen, an denen die Texte des CNTR anders teilen als SBLGNT und Navigation: Der genannte Vers enthält dort schon den Anfang des
# nächsten (Mk 7,22 μοιχεῖαι; Lk 24,46 καὶ εἶπεν αὐτοῖς; 1 Kor 7,34 καὶ μεμέρισται …; Eph 5,14 πᾶν γὰρ …). Die Transkriptionen bleiben, wie
# sie sind; wer sie mit dem SBLGNT vergleicht, nimmt beide Verse zusammen. Vollständigkeit prüft scripts/test_versification.py.
GRENZEN_CNTR = {"MRK.7.21": "MRK.7.22", "LUK.24.45": "LUK.24.46", "1CO.7.33": "1CO.7.34", "EPH.5.13": "EPH.5.14"}


def _cons(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if "א" <= ch <= "ת")


def _laut(s):
    """Vergleichsform für SPLITS: hebräische Konsonanten bzw. griechische Buchstaben ohne Akzente, klein."""
    s = unicodedata.normalize("NFD", s).lower().replace("ς", "σ")
    return "".join(ch for ch in s if "א" <= ch <= "ת" or "α" <= ch <= "ω")


def _rows(book):
    p = VRS / f"VRS-TVTMS-{book}.json"
    return json.loads(p.read_text(encoding="utf-8"))["entries"] if p.exists() else []


_RAW = re.compile(r"(?:[1-4]?[A-Za-z]{2,3})\.(\d+):(TextBeforeV1|\d+)(?:\.(\d+))?")


def _test(expr, book, verses, last):
    """Bedingung am Quelltext auswerten. verses: {ref: [wörter]}, last: {kapitel: letzter vers}."""

    def length(term):
        term = term.strip()
        mul = 1
        if "*" in term:
            term, m = term.split("*")
            mul = int(m)
        m = _RAW.fullmatch(term.strip())
        if not m:
            raise ValueError(term)
        return mul * len(verses.get(f"{book}.{int(m[1])}.{m[2]}", []))

    def side(s):
        return sum(length(t) for t in s.split("+"))

    expr = expr.strip()
    if not expr:
        return True
    if "=" in expr:
        ref, cond = expr.split("=")
        m = _RAW.fullmatch(ref.strip())
        if not m:
            return False  # Bücher mit Buchstaben-Kapiteln (Ester griechisch) betreffen Hebräisch nicht
        c, v, sub = int(m[1]), m[2], m[3]
        if v == "TextBeforeV1":
            exists = False  # WLC hat keinen Text vor Vers 1
        elif sub:
            exists = False  # Teilverse kennt der hebräische Text nicht
        else:
            exists = f"{book}.{c}.{v}" in verses
        if cond == "Exist":
            return exists
        if cond == "NotExist":
            return not exists
        if cond == "Last":
            return exists and last.get(c) == int(v)
        raise ValueError(expr)
    for op in ("<", ">"):
        if op in expr:
            a, b = expr.split(op)
            return side(a) < side(b) if op == "<" else side(a) > side(b)
    raise ValueError(expr)


def _ref(raw, book):
    m = re.fullmatch(r"[1-4]?[A-Za-z]{2,3}\.(\d+):(\d+|Title)(?:!([ab]))?", raw.strip())
    if not m:
        raise ValueError(raw)
    return int(m[1]), (0 if m[2] == "Title" else int(m[2])), m[3]


def heb_to_kjv(book, verses):
    return to_kjv(book, verses, "Hebrew")


def hebrew_verse_map(book):
    """Hebräische Zählung -> Navigation, ganze Verse ohne Text: {quellvers: [zielverse]} nur für abweichende Verse.
    Für Quellen, die nur Stellen nach hebräischer Zählung nennen (z. B. HOTTP). Zwei Ziele: der Vers ist geteilt (SPLITS).
    Bricht ab, wenn TVTMS für einen Vers mehrere Ziele nennt; dann braucht es den Text (heb_to_kjv)."""
    ganz, teil = {}, {}
    for row in _rows(book):
        if "Hebrew" not in row["source_type"].split("+") or row["action"] in ("IfEmpty verse", "Concatenation"):
            continue
        c, v, zweiter_teil = _ref(row["source_ref_raw"], book)
        zc, zv, _ = _ref(row["standard_ref_raw"], book)   # «!b» am Ziel: der Vers wird dort nur angehängt
        (teil if zweiter_teil else ganz).setdefault(f"{book}.{c}.{v}", set()).add(f"{book}.{zc}.{max(zv, 1)}")   # Psalmtitel: Vers 1
    out = {}
    for src in ganz.keys() | teil.keys():
        ziele = ganz.get(src, {src})
        if len(ziele) > 1:
            raise SystemExit(f"{src}: Ziel nicht eindeutig {ziele}")
        ziele = sorted(ziele | teil.get(src, set()), key=lambda r: tuple(int(x) for x in r.split(".")[1:]))
        if ziele != [src]:
            out[src] = ziele
    return out


def greek_words(book, verses):
    """Griechische Zählung mit Text -> Navigation, wortgenau: {zielvers: [(quellvers, wortindex, art)]} in Lesereihenfolge.
    Auch für geteilte Verse (Apg 19,40; 2 Kor 13,12) und vorangestellte (Offb 12,18)."""
    plan, _ = to_kjv(book, verses, "Greek")
    return apply(book, verses, plan)


def greek_verse_map(book, refs_present):
    """Griechische Zählung (SBLGNT, CNTR) -> Navigation, ganze Verse: {quellvers: zielvers} nur für abweichende Verse.
    Teilverse kommen im NT nur als Anhängen an den Vorvers vor (z. B. 3 Joh 1,15 -> 1,14)."""
    verses = {r: ["w"] for r in refs_present}
    plan, _ = to_kjv(book, verses, "Greek")
    out = {}
    for src, parts in plan.items():
        if len(parts) != 1:
            raise SystemExit(f"{src}: Teilung eines griechischen Verses nicht unterstützt")
        dst = parts[0][0]
        if dst != src:
            out[src] = dst
    return out


_FREI = re.compile(r"[1-4]?[A-Za-z]{1,3}\d?\.(\w+):(TextBeforeV1|\d+)(?:\.(\d+))?")


def _test_frei(expr, laenge, last):
    """Wie _test, aber für alte Übersetzungen: Kapitel als Text («3», «A»), Vers 0 = Text vor Vers 1 (Psalmtitel)."""
    expr = expr.strip()
    if not expr:
        return True

    def stelle(t):
        m = _FREI.fullmatch(t.strip())
        return m and (m[1], 0 if m[2] == "TextBeforeV1" else int(m[2]), m[3])

    def summe(seite):
        n = 0
        for t in seite.split("+"):
            t, _, mal = t.partition("*")
            s = stelle(t)
            n += int(mal or 1) * (laenge.get(s[:2], 0) if s else 0)
        return n

    if "=" in expr:
        ref, bed = expr.split("=")
        s = stelle(ref)
        da = bool(s) and not s[2] and s[:2] in laenge
        return {"Exist": da, "NotExist": not da, "Last": da and last.get(s[0]) == s[1]}[bed.strip()]
    for op in "<>":
        if op in expr:
            a, b = expr.split(op)
            return summe(a) < summe(b) if op == "<" else summe(a) > summe(b)
    raise ValueError(expr)


def rule_targets(book, laenge, tradition):
    """Ganze Verse einer alten Übersetzung -> Ziele nach TVTMS: {(kapitel, vers): [(buch, kapitel, vers, teil)]}.
    laenge: {(kapitel als Text, vers): Wortzahl}. tradition: «Greek», «Latin» oder «Hebrew»; die griechischen Unterarten
    (Greek2, GreekUndivided, GrkTitle…) entscheiden ihre Bedingungen selbst. Mehrere Ziele: der Vers umfasst mehrere
    (teil=True) oder die Tabelle kennt mehrere Ordnungen (teil=False); dann entscheidet der Inhalt (scripts/zaehlung.py).
    Ein Ziel in einem anderen Buch (S3Y, Sus, Bel, Ps2) heisst: Zusatz ohne Gegenstück in der Navigation."""
    last = {}
    for c, v in laenge:
        last[c] = max(last.get(c, 0), v)
    out = {}
    for row in _rows(book):
        art = row["source_type"]
        if not (tradition in art or (tradition == "Greek" and "Grk" in art)):
            continue
        if row["action"].rstrip("*") in ("Concatenation", "IfEmpty verse"):
            continue
        if book in TEXTFOLGE and row["action"].endswith("*"):
            continue
        q = re.fullmatch(r"\w+\.(\w+):(\d+)(!\w+)?", row["source_ref_raw"])
        z = re.fullmatch(r"(\w+)\.(\w+):(\d+|Title)(!\w+)?", row["standard_ref_raw"])
        if not q or not z or (q[1], int(q[2])) not in laenge:
            continue
        if not all(_test_frei(t, laenge, last) for t in (row.get("tests") or "").split("&")):
            continue
        ziel = (z[1].upper(), z[2], 1 if z[3] in ("Title", "0") else int(z[3]), bool(q[3]))
        liste = out.setdefault((q[1], int(q[2])), [])
        if ziel[:3] not in [x[:3] for x in liste]:
            liste.append(ziel)
    return out


def to_kjv(book, verses, tradition):
    """-> {quellvers: [(zielvers, ab_wort, bis_wort, art)]}, art: same|renumber|title|join|split; fehlende Zielverse."""
    last = {}
    for r in verses:
        _, c, v = r.split(".")
        last[int(c)] = max(last.get(int(c), 0), int(v))
    chosen = {}
    for row in _rows(book):
        if tradition not in row["source_type"].split("+"):
            continue
        if book in TEXTFOLGE and row["action"].endswith("*"):
            continue
        if not all(_test(t, book, verses, last) for t in (row.get("tests") or "").split("&")):
            continue
        key = (row["source_ref_raw"], row["action"])
        prev = chosen.get(key)
        if prev and prev["standard_ref_raw"] != row["standard_ref_raw"]:
            raise SystemExit(f"{book}: widersprüchliche Zeilen für {key}")
        chosen[key] = row
    plan = {r: [(r, 0, None, "same")] for r in verses}
    empty = []
    for (src_raw, action), row in sorted(chosen.items()):
        dst_raw = row["standard_ref_raw"]
        if action in ("Keep verse", "Renumber verse"):
            sc, sv, _ = _ref(src_raw, book)
            dc, dv, _ = _ref(dst_raw, book)
            src = f"{book}.{sc}.{sv}"
            if src in verses:
                plan[src] = [(f"{book}.{dc}.{dv}", 0, None, "same" if (sc, sv) == (dc, dv) else "renumber")]
        elif action == "Renumber title":
            sc, sv, _ = _ref(src_raw, book)
            dc, _, _ = _ref(dst_raw, book)
            plan[f"{book}.{sc}.{sv}"] = [(f"{book}.{dc}.1", 0, None, "title")]
        elif action in ("DividedPrev verse", "DividedNext verse"):
            sc, sv, _ = _ref(src_raw, book)
            dc, dv, _ = _ref(dst_raw, book)
            plan[f"{book}.{sc}.{sv}"] = [(f"{book}.{dc}.{dv}", 0, None,
                                          "join_after" if action == "DividedPrev verse" else "join_before")]
        elif action == "MergedPrev verse":
            sc, sv, part = _ref(src_raw, book)
            dc, dv, _ = _ref(dst_raw, book)
            src = f"{book}.{sc}.{sv}"
            words = verses[src]
            want = [_laut(w) for w in SPLITS.get(src, "").split()]
            forms = [_laut(w) for w in words]
            idx = [i for i in range(len(forms)) if forms[i:i + len(want)] == want] if want else []
            if len(idx) != 1:
                raise SystemExit(f"{src}: Teilungspunkt nicht eindeutig (SPLITS)")
            first = plan[src][0]
            plan[src] = [(first[0], 0, idx[0], first[3] if first[3] != "same" else "split"),
                         (f"{book}.{dc}.{dv}", idx[0], None, "split")]
        elif action == "IfEmpty verse":
            dc, dv, _ = _ref(dst_raw, book)
            empty.append(f"{book}.{dc}.{dv}")
        elif action == "MergedNext verse":  # ein vorangehender Quellvers kommt an den Anfang (Offb 12,18 vor 13,1)
            sc, sv, _ = _ref(src_raw, book)
            dc, dv, _ = _ref(dst_raw, book)
            if f"{book}.{sc}.{sv}" in verses:
                plan[f"{book}.{sc}.{sv}"] = [(f"{book}.{dc}.{dv}", 0, None, "same" if (sc, sv) == (dc, dv) else "renumber")]
        elif action == "Concatenation":
            continue  # beschreibt nur das Ergebnis der Teilzeilen
        else:
            raise SystemExit(f"{book}: unbekannte Handlung {action}")
    targets = {d for parts in plan.values() for d, *_ in parts}
    return plan, [e for e in empty if e not in targets]


def apply(book, verses, plan):
    """Wörter je Zielvers in Lesereihenfolge: {ziel: [(quellvers, wortindex, art)]}."""
    out = {}
    order = sorted(verses, key=lambda r: tuple(int(x) for x in r.split(".")[1:]))
    pending_before = {}
    for src in order:
        for dst, a, b, kind in plan[src]:
            items = [(src, i, kind) for i in range(len(verses[src]))[a:b]]
            if kind == "join_before":
                pending_before.setdefault(dst, []).extend(items)
            else:
                out.setdefault(dst, []).extend(items)  # Überschriften kommen im Quelltext vor Vers 1
    for dst, items in pending_before.items():
        out[dst] = items + out.get(dst, [])
    return out
