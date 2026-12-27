#!/usr/bin/env python3
"""Ordnet an Variantenstellen zu, welche Handschrift bzw. Ausgabe welche Lesart hat (automatische Kollation).

Aufruf: python3 scripts/collate_witnesses.py MRK.3.20-MRK.3.35 [weitere Bereiche …]

Eingaben (alle aus data/):
- Variantenstellen im Bereich (variant) mit Lesarten und base_tokens
- SBLGNT-Wörter (token_set) als Gerüst
- Transkriptionen (witness_transcription) der Handschriften und Ausgaben zum selben Buch, Format MES (CNTR)

Verfahren (METHOD-AUTO-COLLATION-V1):
1. Für jede Lesart wird der Vers so gebildet, als stünde die Lesart im SBLGNT-Text.
2. Handschrift und Lesarten werden vereinfacht verglichen: ohne Akzente, Gross/Klein und
   Zeilenumbrüche, mit vereinheitlichter Schreibung gleich klingender Laute
   (z. B. ει/ι, ω/ο, αι/ε), weil alte Schreiber oft nach Gehör schrieben.
   Abgekürzte heilige Namen (in der Quelle mit = bezeichnet, z. B. =θν für θεον) werden vorher aufgelöst.
   Zahlzeichen ($ιβ für δωδεκα) ebenso. Lässt sich ein Zeichen nicht eindeutig auflösen und könnte es für ein Wort einer Lesart
   stehen, die sonst als fehlend gälte, heisst das Ergebnis «unklar».
3. Die Wörter einer Lesart müssen im Vers der Handschrift vorkommen (Ähnlichkeit mindestens 0,85);
   so stören Umstellungen in der Nachbarschaft weniger.
   Verglichen wird ein Fenster aus der Stelle und drei Wörtern Kontext links und rechts. Gewählt wird
   die Lesart mit der höchsten Ähnlichkeit, wenn sie hoch genug ist und sich klar von der nächsten abhebt;
   sonst «unklar» oder «andere Form».
4. Korrekturen werden als eigene Schichten verglichen: Erstschrift (x{…}) und korrigierter Text.
   Unterscheiden sich Lesarten nur in der Schreibweise (z. B. διαρπάσει/διαρπάσῃ), entscheidet die genaue
   Schreibung; bei Handschriften ist das unsicher, weil Schreiber gleich klingende Laute verwechselten.
5. Ist die Stelle beschädigt oder ergänzt (^, %, ~, +), wird das vermerkt.
6. Fehlt der ganze Vers («-», in der Quelle «verse absent»), gilt die Lesart, die ihn auslässt; gibt es keine solche, heisst das
   Ergebnis «absent». «lacuna» bleibt den Versen vorbehalten, die in der Handschrift nicht erhalten sind.

7. Bringt eine Lesart einen eigenen Vers mit (im Apparat mit seiner Nummer, z. B. «+ 21 Τοῦτο δὲ τὸ γένος …»), wird dieser Vers der
   Handschrift mitverglichen. Ist er dort nicht erhalten, heisst das Ergebnis «lacuna».
8. Mischformen: Passt eine Lesart, stehen aber die Wörter, die nur eine andere Lesart hat, in der Handschrift gleich daneben, heisst das
   Ergebnis «andere Form» (z. B. Zusatz an anderer Stelle im Satz).
9. Ist der entscheidende Wortlaut in der Abschrift nur ergänzt (~, +), heisst das Ergebnis «unklar»: Ergänzungen sind kein Zeugnis.

Ergebnis: data/witness-readings/WREAD-CNTR-<BEREICH>.json (status imported_unreviewed). Kein Ergebnis
ist eine Prüfung am Faksimile.
"""
import datetime
import difflib
import functools
import itertools
import json
import os
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402
from nt_books import TAGS as BOOKTAG  # noqa: E402
from versification import GRENZEN_CNTR  # noqa: E402

D = ROOT / "data"
THRESHOLD, MARGIN, K, CORE = 0.72, 0.012, 3, 0.85


@functools.lru_cache(maxsize=None)
def load_all(folder):
    return {r["id"]: r for r in (json.loads(p.read_text(encoding="utf-8")) for p in sorted((D / folder).rglob("*.json")))}


def strip(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.replace("ς", "σ").replace("ϲ", "σ").replace("¯", "ν").replace("ϗ", "και").replace("⳨", "ταυρ")
    return re.sub(r"[^α-ω]", "", s)


def _heilige_namen():
    """Abgekürzte heilige Namen (nomina sacra) mit ihren Fallendungen. Mehrdeutiges fehlt hier und bleibt offen."""
    t = {}
    for voll, kurz in {
            "θεοσ": "θσ", "θεου": "θυ", "θεω": "θω", "θεον": "θν", "θεε": "θε",
            "κυριοσ": "κσ", "κυριου": "κυ", "κυριω": "κω", "κυριον": "κν", "κυριε": "κε", "κυριων": "κων",
            "ιησουσ": "ισ ιησ", "ιησου": "ιυ ιηυ ιη ιησυ", "ιησουν": "ιν ιην",
            "χριστοσ": "χσ χρσ", "χριστου": "χυ χρυ", "χριστω": "χω χρω", "χριστον": "χν χρν", "χριστε": "χε",
            "πνευμα": "πνα", "πνευματοσ": "πνσ πνοσ πνατοσ", "πνευματι": "πνι πντι", "πνευματα": "πνατα πντα",
            "πνευματων": "πνατων πνων", "πνευμασι": "πνασι", "πνευμασιν": "πνασιν",
            "υιοσ": "υσ", "υιου": "υυ υιυ", "υιω": "υω", "υιον": "υν υιν", "υιε": "υε",
            "πατηρ": "πηρ", "πατροσ": "πρσ προσ", "πατρι": "πρι", "πατερα": "πρα", "πατερ": "περ",
            "πατερεσ": "πρεσ", "πατερων": "πρων", "πατερασ": "πρασ", "πατρασιν": "πρασιν",
            "μητηρ": "μηρ", "μητροσ": "μρσ", "μητρι": "μρι", "μητερα": "μρα",
            "ισραηλ": "ιηλ ισλ ισηλ", "ιερουσαλημ": "ιλημ ιηλμ", "δαυιδ": "δαδ δδ",
            "σωτηρ": "σηρ", "σωτηροσ": "σρσ", "σωτηρι": "σρι",
            "σταυροσ": "στροσ", "σταυρου": "στρου σρου", "σταυρω": "στρω", "σταυρον": "στρον στρν"}.items():
        t.update(dict.fromkeys(kurz.split(), voll))
    for e in "οσ ου ω ον ε οι ων οισ ουσ".split():
        t["αν" + e] = "ανθρωπ" + e
        t["ουν" + e] = t["ουρ" + e] = "ουραν" + e
    for e in "οσ ου ω ον οι ων οισ ουσ η ησ ην αι αισ ασ α ωσ".split():
        t["πνικ" + e] = t["πνατικ" + e] = "πνευματικ" + e
    return t


HEILIGE_NAMEN = _heilige_namen()


MEHRDEUTIG = {"πρ": "πατηρ"}   # auch πάτερ
ZAHLEN = dict(zip("β γ δ ε ϛ ζ η θ ι ια ιβ βι ιδ ιε ιη κ λ μ ν ξ ο π ϟ ρ σ τ υ χ".split(),
                  "δυο τρεισ τεσσαρεσ πεντε εξ επτα οκτω εννεα δεκα ενδεκα δωδεκα δωδεκα δεκατεσσαρεσ δεκαπεντε δεκαοκτω εικοσι τριακοντα "
                  "τεσσερακοντα πεντηκοντα εξηκοντα εβδομηκοντα ογδοηκοντα ενενηκοντα εκατον διακοσιοι τριακοσιοι τετρακοσιοι εξακοσιοι".split()))
ZAHLWORT = re.compile(r"εισ$|εν$|ενα$|ενοσ$|μια|δυ|δισ|τρ[ιε]|τεσσ|τετ|πεντ|πεμπ|εξ$|εξ[ηα]κ|εκτ|επτ|εβδ|οκτ|ογδ|ενν|ενεν|εν[αδ]|δεκ|δωδ|εικ|εκατ|διακ|χιλ|μυρ|πρωτ|δευτ")


def wort(w):
    """Ein Wort der Abschrift in der Vergleichsform; abgekürzte heilige Namen und Zahlzeichen aufgelöst."""
    c = strip(w)
    if "$" in w:
        return ZAHLEN.get(re.sub(r"[^α-ωϛϟ]", "", w.lower()), c)
    return HEILIGE_NAMEN.get(c) or MEHRDEUTIG.get(c, c) if "=" in w else c


def moeglich(w, lesart):
    """Kann eine nicht eindeutig auflösbare Abkürzung oder ein Zahlzeichen (Fallendung und Ordnungszahl offen) für ein Wort der Lesart stehen?"""
    c = strip(w)
    if "$" in w:
        return any(ZAHLWORT.match(x) for x in lesart)
    return "=" in w and "⳨" not in w and bool(c) and c not in HEILIGE_NAMEN and \
        any(len(x) > len(c) and x[0] == c[0] and x[-1] == c[-1] for x in lesart)


@functools.lru_cache(maxsize=None)
def aehnlich(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


@functools.lru_cache(maxsize=None)
def phon(w):
    if FUERWORT.match(w):   # ἡμεῖς/ὑμεῖς klingen gleich, sind aber verschiedene Wörter
        w = {"η": "1", "υ": "2"}[w[0]] + w[1:]
    w = laut(w)
    return w[:-1] if len(w) > 2 and w.endswith("ν") else w


def laut(w):
    """Gleich klingende Schreibungen vereinheitlicht."""
    for a, b in (("ει", "ι"), ("οι", "ι"), ("η", "ι"), ("υ", "ι"), ("ω", "ο"), ("αι", "ε"), ("γγ", "γ"),
                 ("λλ", "λ"), ("σσ", "σ"), ("ττ", "τ"), ("νν", "ν"), ("ρρ", "ρ"), ("μμ", "μ")):
        w = w.replace(a, b)
    return w


GROUP = re.compile(r"([xab]?)\{([^}]*)\}")


def layers(mes):
    """Gibt {Schicht: [(roh, sauber), …]} zurück. Schichten: 'first' (Erstschrift) und ggf. 'corr'."""
    if mes is None or mes.strip() == "-":
        return {}
    parts, pos, sets = [], 0, []
    for m in GROUP.finditer(mes):
        parts.append(("text", mes[pos:m.start()]))
        parts.append(("group", (m[1], m[2])))
        pos = m.end()
    parts.append(("text", mes[pos:]))
    # benachbarte Gruppen (nur durch Leerraum getrennt) bilden eine Alternative
    merged = []
    for kind, val in parts:
        if kind == "group" and merged and merged[-1][0] == "alt" and merged[-1][2]:
            merged[-1][1].append(val)
        elif kind == "group":
            merged.append(["alt", [val], True])
        elif merged and merged[-1][0] == "alt" and not val.strip():
            continue
        else:
            merged.append(["text", val, False])
            if merged[-2:-1] and merged[-2][0] == "alt":
                merged[-2][2] = False
    out = {}
    for layer, prio in (("first", ["x", ""]), ("corr", ["b", "a", "", "x"])):
        text = []
        for kind, val, _ in merged:
            if kind == "text":
                text.append(val)
            else:
                alt = dict(val)
                pick = next((alt[p] for p in prio if p in alt), "")
                if layer == "first" and "x" not in alt and "" not in alt:
                    pick = ""
                text.append(" " + pick + " ")
        raw = re.sub(r"[/\\|]", "", " ".join(text))
        words = [(w, wort(w)) for w in raw.split()]
        out[layer] = [(w, c) for w, c in words if c]
    if out.get("corr") == out.get("first"):
        out.pop("corr")
    return out




def reading_words(text, base_words):
    text = text.strip()
    if text in ("–", "-", "om.", ""):
        return []
    if text.startswith("+"):
        return base_words + [strip(w) for w in text[1:].split() if strip(w)]
    toks = text.split()
    if "…" in toks:
        i = toks.index("…")
        a, b = strip(toks[i - 1]), strip(toks[i + 1])
        if a not in base_words or b not in base_words:
            return None  # Auslassung lässt sich nicht im Grundtext verankern -> Stelle nicht zuordnen
        ia, ib = base_words.index(a), base_words.index(b)
        filled = [strip(t) for t in toks[:i]] + base_words[ia + 1:ib] + [strip(t) for t in toks[i + 1:]]
        return [w for w in filled if w]
    return [strip(t) for t in toks if strip(t)]


def zusatzverse(v):
    """Nummern der Verse, die nur in einer Lesart stehen (im Apparat als Zahl im Lesartentext)."""
    return sorted({int(w) for r in v["readings"] for w in r["text"].split() if w.isdigit()})


VERSETZT = re.compile(r"[/\\|\s]*⋄(\d+)")
FUERWORT = re.compile(r"[ηυ]μ(ε?ισ|ων|ε?ιν|ασ)$")
KLEINWORT = re.compile(r"(ο|η|το|τ(ου|ησ|ω|η|ον|ην|οι|αι|α|ων|οισ|αισ|ουσ|ασ)|οι|αι|οσ|ον|ην|και|δε|ουν|γαρ|τε|αν|εαν|ει|οτι|ινα|ωσ|ου|ουκ|ουχ|μη|εν|εισ|εκ|εξ|επ|επι|"
                       r"απ|απο|υπο|δι|δια|κατα|μετα|προσ|παρα|περι|υπερ|συν|ε?αυτ\w+|εγω|συ|με|μου|μοι|εμ\w+|σ(ου|οι|ε)|[υη]μ(ων|ιν|ασ|εισ|ειν)|εστιν?|εισιν?|ην|τισ?|παλιν)$")


def vorhanden(eigen, nah, kennt=()):
    """Wie viele der Wörter stehen in diesem Stück der Handschrift? Wörter, die eher zum übrigen Vers gehören, zählen nicht."""
    fremd = {phon(c) for _, c in nah} - set(kennt)
    fremd = {n: max((aehnlich(n, k) for k in kennt), default=0) for n in fremd}
    return sum(any(aehnlich(n, w) >= max(0.8 if len(w) > 5 else CORE, sonst + 0.05) for n, sonst in fremd.items()) for w in eigen)


def mischform(rid, cores, erfasst, wit, s, e):
    """Steht neben der passenden Lesart der eigene Wortlaut einer anderen? Es zählen nur Wörter, die sonst im Vers nicht erfasst sind (erfasst: SBLGNT-Vers
    und Lesarten der übrigen Stellen im Vers), ohne häufige Kleinwörter; mindestens drei Fünftel davon müssen in der Umgebung der Stelle stehen."""
    kennt = {phon(w) for w in erfasst + cores[rid]}   # was sonst im Vers erfasst ist, gehört zu einer anderen Stelle
    for andere, kern in cores.items():
        eigen = {phon(w) for w in kern if not KLEINWORT.match(w)} - kennt
        nah = wit[max(0, s - 3):e + 6]
        if not eigen:   # nur Kleinwörter machen den Unterschied (z. B. + με): Sie zählen, wenn sie direkt an der Stelle stehen
            eigen, nah = {phon(w) for w in kern} - kennt, wit[s:e]
        if andere != rid and eigen:
            da = vorhanden(eigen, nah, kennt)
            if da >= min(3, 0.6 * len(eigen)):
                return True
    return False


def an_der_stelle(rid, cores, wit, s, e, anteil=0.6):
    """Steht der Wortlaut der Lesart wirklich bei der Stelle und nicht nur sonst im Vers? Ihre eigenen Wörter (ohne Kleinwörter) müssen
    überwiegend da sein, «wir» und «ihr» genau stimmen."""
    kern = cores[rid]
    nah = wit[max(0, s - K):e + K]
    da = {phon(c) for _, c in nah}
    gegen = {"1": "2", "2": "1"}
    if any(FUERWORT.match(w) and phon(w) not in da and gegen[phon(w)[0]] + phon(w)[1:] in da for w in kern):
        return False
    eigen = {phon(w) for w in kern if not KLEINWORT.match(w)} - {phon(w) for r_, x in cores.items() if r_ != rid for w in x}
    if eigen and vorhanden(eigen, nah) < anteil * len(eigen):
        return False
    return not kern or best_window(kern, nah)[0] >= CORE


def nicht_erhalten(roh, andere=(), klang=True):
    """Trägt dieses Wort der Abschrift nichts zur Entscheidung bei? Ganz ergänzte Wörter (~, + ohne Buchstabenzeichen) nie. Fehlen nur einzelne
    Buchstaben (^), dann, wenn der erhaltene Rest auch zu einem Wort der anderen Lesarten passt; die Länge der Lücke zählt ungefähr mit,
    ausser wenn die Herausgeber das Wort selbst als ergänzt kennzeichnen."""
    markiert = bool(re.match(r"[/\\|\d*¶]*[~+]", roh))
    if not re.search(r"[\^%]", roh):
        return markiert
    zeichen = re.findall(r"([α-ω])([\^%]?)", unicodedata.normalize("NFD", roh.lower()).replace("ς", "σ").replace("ϲ", "σ"))
    if "^" not in roh or not zeichen:
        return False
    if all(z == "^" for _, z in zeichen):
        return True
    for f in (lambda x: x, laut) if klang else (lambda x: x,):
        muster = ""
        for fehlt, teil in itertools.groupby(zeichen, lambda x: x[1] == "^"):
            teil = "".join(b for b, _ in teil)
            n, spiel = len(teil), max(1, round(len(teil) / 3))
            muster += ("[α-ω]*" if markiert else f"[α-ω]{{{max(0, n - spiel)},{n + spiel}}}") if fehlt else f(teil)
        if any(re.fullmatch(muster, f(w)) for w in andere):
            return True
    return False


def ergaenzt(rid, cores, wit, s, e):
    """Steht der entscheidende Wortlaut der Lesart nur in ergänzten Wörtern (~, +)? Entscheidend ist, was die Lesart von den anderen unterscheidet;
    unterscheidet sie nichts Eigenes (Auslassung), dann die Nahtstelle: ihr letztes Wort und das folgende."""
    teil = wit[s:e]
    fremd = [w for r_, kern in cores.items() if r_ != rid for w in kern if w not in cores[rid]]
    andere = {phon(w) for r_, kern in cores.items() if r_ != rid for w in kern}
    eigen = {phon(w) for w in cores[rid]} - andere
    if eigen:
        fremd = [w for w in fremd if phon(w) not in {phon(x) for x in cores[rid]}]
    erg = [nicht_erhalten(w, fremd, bool(eigen)) for w, _ in teil]
    if not any(erg):
        return False
    treffer = [i for i, (_, c) in enumerate(teil) if any(aehnlich(phon(c), w) >= CORE for w in eigen)]
    if not eigen:
        if cores[rid]:
            _, _, bis = best_window(cores[rid], teil)
        else:
            bis = min(K, len(teil) - 1)
        treffer = [i for i in (bis - 1, bis) if 0 <= i < len(teil)]
    return bool(treffer) and all(erg[i] for i in treffer)


def woertlich(cores, teil):
    """Die einzige Lesart, von deren eigenen Wörtern eines buchstäblich dasteht; sonst None. Nur, wenn jede Lesart eigene hat, die nicht bloss
    Kleinwörter sind."""
    da = {c for _, c in teil}
    eigen = {r_: set(kern) - {w for x, k in cores.items() if x != r_ for w in k} for r_, kern in cores.items()}
    gross = {r_: {w for w in x if not KLEINWORT.match(w)} for r_, x in eigen.items()}
    genau = [r_ for r_, w in eigen.items() if w & da]
    return genau[0] if all(gross.values()) and len(genau) == 1 and gross[genau[0]] & da else None


def alles_ergaenzt(cores, teil):
    """Bei «andere Form»: Ist von den Wörtern der Lesarten, die an der Stelle stehen, keines erhalten?"""
    kern = {phon(w) for k in cores.values() for w in k if not KLEINWORT.match(w)}
    da = [w for w, c in teil if any(aehnlich(phon(c), k) >= CORE for k in kern)]
    return bool(da) and all(nicht_erhalten(w) for w in da)


def ratio(cand, span, f):
    return difflib.SequenceMatcher(None, " ".join(f(w) for w in cand), " ".join(f(c) for _, c in span)).ratio()


def best_window(cand, wit):
    target = " ".join(phon(w) for w in cand)
    best = (0.0, 0, 0)
    for s in range(len(wit)):
        for ln in range(max(1, len(cand) - 2), len(cand) + 3):
            if s + ln > len(wit):
                break
            m = difflib.SequenceMatcher(None, target, " ".join(phon(c) for _, c in wit[s:s + ln]))
            if m.real_quick_ratio() <= best[0] or m.quick_ratio() <= best[0]:
                continue   # Obergrenze schon zu klein: spart die genaue Rechnung
            sc = m.ratio()
            if sc > best[0]:
                best = (sc, s, s + ln)
    return best


def main(stelle, schreiben=True):
    scope = refs.canonical(stelle)
    a, _, z = scope.partition("-")
    book, ch, v0 = a.split("."); v1 = z.split(".")[2] if z else v0
    ch, v0, v1 = int(ch), int(v0), int(v1)
    tokens = json.loads((D / f"tokens/SBLGNT-{book}-{ch:03d}.json").read_text(encoding="utf-8"))["tokens"]
    by_verse = {}
    for t in tokens:
        by_verse.setdefault(t["reference"], []).append(t)
    variants = [v for v in load_all("variants").values()
                if v.get("reference", "").startswith(f"{book}.{ch}.") and v.get("base_tokens")
                and v0 <= int(v["reference"].split(".")[2].split("-")[0]) <= v1]
    texts = [t for t in load_all("witness-texts").values() if t["type"] == "witness_transcription" and t["id"].endswith("-" + book)]
    entries, checks = [], []
    unanchored = []
    for v in sorted(variants, key=lambda x: x["id"]):
        ref = v["reference"]
        # Stelle über mehrere Verse desselben Kapitels (z. B. MAT.16.2-MAT.16.3): Verse aneinanderhängen
        r0, _, r1 = ref.partition("-")
        r1 = r1 or max((t["reference"] for t in tokens if t["id"] in v["base_tokens"]), key=lambda r_: int(r_.split(".")[2]))
        r1 = "" if r1 == r0 else r1   # auch wenn nur die Wörter der Stelle in den nächsten Vers reichen (Jud 22–23)
        vrefs = [r0] if not r1 else [f"{book}.{ch}.{n}" for n in range(int(r0.split(".")[2]), int(r1.split(".")[2]) + 1)]
        # Stelle an einer Versgrenze, die der CNTR anders zieht: beide Verse zusammen vergleichen
        for vor, nach in GRENZEN_CNTR.items():
            if {vor, nach} & set(vrefs):
                vrefs = sorted({vor, nach, *vrefs}, key=lambda r_: int(r_.split(".")[2]))
        eigene = [r_ for r_ in (f"{book}.{ch}.{n}" for n in zusatzverse(v)) if r_ not in by_verse and r_ not in vrefs]
        vrefs = sorted(vrefs + eigene, key=lambda r_: int(r_.split(".")[2]))
        vt = [t for r_ in vrefs for t in by_verse.get(r_, [])]
        words = [strip(t["word"]) for t in vt]
        idx = [i for i, t in enumerate(vt) if t["id"] in v["base_tokens"]]
        i0, i1 = min(idx), max(idx)
        base = words[i0:i1 + 1]
        # Die Wörter der Stelle selbst zählen als erfasst, ausser gegenüber einer Lesart, die sie auslässt
        erfasst = lambda rid_: (words if cores[rid_] else words[:i0] + words[i1 + 1:]) + sonst_erfasst  # noqa: E731
        sonst_erfasst = [strip(w) for x in variants if x is not v and set(x["base_tokens"]) & {t["id"] for t in vt} for r_ in x["readings"] for w in r_["text"].split()]
        cands, cores = {}, {}
        rws = {r["reading_id"]: reading_words(r["text"], base) for r in v["readings"]}
        if any(x is None for x in rws.values()):
            unanchored.append(v["id"])
            continue
        for r in v["readings"]:
            rw = rws[r["reading_id"]]
            full = words[:i0] + rw + words[i1 + 1:]
            cands[r["reading_id"]] = full[max(0, i0 - K): i0 + len(rw) + K]
            cores[r["reading_id"]] = rw
        # Lesarten, die vereinfacht gleich aussehen, lassen sich nicht unterscheiden
        for t in texts:
            src = t.get("witness") or t.get("edition")
            parts_ = [t["verses"].get(r_) for r_ in vrefs]
            # Versetzter Vers (⋄N: steht in der Quelle vor Vers N, z. B. Mt 23,14 vor 23,13): zählt dort, nicht bei seiner Nummer
            parts_ = ["-" if x and VERSETZT.match(x) and r_ in eigene else x for r_, x in zip(vrefs, parts_)]
            parts_ += [x for r_, x in t["verses"].items() if r_.startswith(f"{book}.{ch}.") and x and VERSETZT.match(x) and int(VERSETZT.match(x)[1]) in zusatzverse(v)
                       and int(VERSETZT.match(x)[1]) == int(vrefs[-1].split(".")[2]) + 1]
            mes = None if all(x is None for x in parts_) else " ".join(x for x in parts_ if x and x.strip() != "-")
            if eigene and any(x is None for x in parts_):
                mes = None   # der zusätzliche Vers oder der Vers davor ist nicht erhalten
            if mes == "":   # alle vorhandenen Verse der Stelle fehlen in diesem Zeugen
                ohne = next((rid for rid, c in cands.items() if not c), None)
                entries.append({"variant": v["id"], "source": src, "hand": "first", "result": ohne or "absent",
                                "note_de": "Der ganze Vers fehlt in dieser " + ("Ausgabe." if t.get("edition") else "Handschrift.")})
                continue
            if t.get("edition"):
                ls = {"first": [(w, wort(w)) for w in re.sub(r"[/\\|]", "", mes or "").split() if strip(w)]} if mes else {}
            else:
                ls = layers(mes)
            if not ls:
                same_ch = any(k.startswith(f"{book}.{ch}.") and t["verses"][k].strip() != "-" for k in t["verses"])
                if not same_ch or src.startswith(("WIT-TM-", "WIT-CNTR-")):
                    continue  # Zeuge enthält dieses Kapitel gar nicht bzw. Amulett oder Einzeltext mit Auszug
                entries.append({"variant": v["id"], "source": src, "hand": "first", "result": "lacuna",
                                "note_de": "Vers in dieser Handschrift nicht erhalten."})
                continue
            for layer, wit in ls.items():
                # 1. Fundstelle: jede Lesart sucht ihr bestes Fenster; verglichen wird dann mit der
                #    Vereinigung aller Fenster, damit eine Auslassung nicht in einem kürzeren Fenster «passt».
                # Die Wörter der Lesart selbst müssen im Vers vorkommen (wichtig bei Umstellungen in der Nähe
                # und bei langen Zusätzen, die in der Handschrift fehlen).
                core_ok = {rid: (not cores[rid]) or best_window(cores[rid], wit)[0] >= CORE for rid in cands}
                wins = [best_window(c, wit) for rid, c in cands.items() if core_ok[rid]] or \
                       [best_window(c, wit) for c in cands.values()]
                s, e = min(w[1] for w in wins), max(w[2] for w in wins)
                # Kommt derselbe Wortlaut im Vers zweimal vor, liegen die Fenster auseinander: Dann gilt die Umgebung des besten.
                best = max(wins)
                if max(w[1] for w in wins) >= min(w[2] for w in wins):
                    s, e = max(0, best[1] - 1), min(len(wit), best[2] + 1)
                    core_ok = {rid: (not cores[rid]) or best_window(cores[rid], wit[s:e])[0] >= CORE for rid in cands}
                    nah = [best_window(c, wit[s:e]) for rid, c in cands.items() if core_ok[rid]] or [(0, 0, e - s)]
                    s, e = s + min(w[1] for w in nah), s + max(w[2] for w in nah)
                span = wit[s:e]
                scores = {rid: (ratio(c, span, phon), ratio(c, span, lambda x: x)) for rid, c in cands.items()}
                order = sorted(scores.items(), key=lambda kv: (not core_ok[kv[0]], -kv[1][0], -kv[1][1]))
                if order and not core_ok[order[0][0]]:
                    scores = {rid: (0.0, 0.0) for rid in scores}
                    order = sorted(scores.items())
                rid, (sc, strict) = order[0]
                second = max((sc2 for r2, (sc2, _) in order[1:] if core_ok[r2]), default=0)
                if len(order) > 1 and sc - second < MARGIN and strict - order[1][1][1] >= MARGIN:
                    second = sc - MARGIN  # nur in der Schreibweise unterscheidbar: genaue Schreibung entscheidet
                raw = [w for w, _ in wit[s:e]]
                damaged = any(re.search(r"[\^%&*]", w) for w in raw)
                supplied = any(re.search(r"[~+]", w) for w in raw)
                if sc < THRESHOLD:
                    result = "other"
                elif sc - second < MARGIN:
                    result = "unclear"
                else:
                    result = rid
                eigen = {r_: best_window(c, wit)[0] for r_, c in cands.items()}   # jede Lesart in ihrem eigenen besten Fenster
                klar = [r_ for r_ in eigen if core_ok[r_] and eigen[r_] >= 0.97 and all(x < CORE for y, x in eigen.items() if y != r_)]
                if klar and klar[0] != result and not mischform(klar[0], cores, erfasst(klar[0]), wit, s, e):   # der Wortlaut einer anderen Lesart kehrt im Vers später wieder (1 Joh 5,13)
                    result = klar[0]
                genau = woertlich(cores, wit[s:e])
                if genau and (result in cores or result == "unclear") and sc - scores[genau][0] < 3 * MARGIN:   # ähnlich klingende Lesarten (εἰδώς/ἰδών)
                    result = genau
                if result in cores and not an_der_stelle(result, cores, wit, s, e):
                    result = next((r_ for r_, _ in order if r_ != result and core_ok[r_] and scores[r_][0] >= THRESHOLD and an_der_stelle(r_, cores, wit, s, e)),
                                  result if an_der_stelle(result, cores, wit, s, e, 0.5) else "other")
                if result in cores and mischform(result, cores, erfasst(result), wit, s, e):
                    result = "other"
                if any(moeglich(w, cores[rid_]) for w in raw for rid_ in cands if result == "other" or not core_ok[rid_]):
                    result = "unclear"   # diese Lesart fehlt vielleicht nur scheinbar: Abkürzung oder Zahlzeichen nicht eindeutig
                nur_ergaenzt = ergaenzt(result, cores, wit, s, e) if result in cores else result == "other" and alles_ergaenzt(cores, wit[s:e])
                if nur_ergaenzt:
                    result = "unclear"   # Ergänzungen der Herausgeber sind kein Zeugnis der Handschrift
                e_ = {"variant": v["id"], "source": src, "hand": layer, "result": result,
                      "score": round(sc, 3), "margin": round(sc - second, 3),
                      "witness_text": " ".join(raw)}
                if damaged:
                    e_["damaged"] = True
                if supplied:
                    e_["supplied"] = True
                if nur_ergaenzt:
                    e_["note_de"] = "Der entscheidende Wortlaut ist in der Abschrift ergänzt, nicht erhalten."
                if layer == "corr" and entries and entries[-1].get("source") == src and \
                        entries[-1].get("result") == result and entries[-1].get("witness_text") == e_["witness_text"]:
                    continue  # Korrektur betrifft eine andere Stelle des Verses
                entries.append(e_)
                if t.get("edition") in ("ED-WH", "ED-RP"):
                    expect = [r["reading_id"] for r in v["readings"] if t["edition"] in r.get("editions", [])]
                    if v.get("evidence_level") == "edition_apparatus":
                        checks.append((v["id"], t["edition"], expect, result))
    today = datetime.date.today().isoformat()
    sid = f"WREAD-CNTR-{book}-{ch:03d}-{v0:03d}-{v1:03d}"
    rec = {"id": sid, "type": "witness_reading_set", "status": "imported_unreviewed",
           "tags": ["TAG-TEXT-CRITICISM", BOOKTAG[book]], "reference": scope, "method": "METHOD-AUTO-COLLATION-V1",
           "based_on": sorted({t["id"] for t in texts}), "created_at": today,
           "hands_de": {"first": "Erstschrift bzw. Ausgabentext", "corr": "korrigierter Text (Korrektur des Schreibers oder späterer Hände)"},
           "results_de": {"R…": "Lesart der Variantenstelle", "other": "liest anders als alle erfassten Lesarten",
                          "unclear": "keine eindeutige Zuordnung möglich", "absent": "der ganze Vers fehlt in diesem Zeugen",
                          "lacuna": "Stelle nicht erhalten"},
           "entries": entries}
    if unanchored:
        rec["not_collated"] = {"variants": unanchored,
                               "reason_de": "Lesart mit Auslassung «…» lässt sich im Grundtext nicht verankern"}
    if not schreiben:
        return rec
    out = D / "witness-readings" / f"{sid}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():   # erneuter Lauf: Unverändertes bleibt, sonst Änderung mit Datum und Grund festhalten
        alt = json.loads(out.read_text(encoding="utf-8"))
        if all(alt.get(k) == rec.get(k) for k in ("based_on", "entries", "not_collated")):
            print(f"PASS: unverändert {out.relative_to(ROOT)}")
            return
        key = lambda e: (e["variant"], e["source"], e["hand"])  # noqa: E731
        vorher, neu = ({key(e): e["result"] for e in d["entries"]} for d in (alt, rec))
        rec["created_at"] = alt["created_at"]
        rec["revision_log"] = alt.get("revision_log", []) + [{
            "date": today, "reason_de": os.environ.get("BIBLE_REVISION_REASON") or sys.exit("ERROR: BIBLE_REVISION_REASON fehlt (Grund der Änderung)"),
            "change_de": "Nur die Liste der verglichenen Texte nachgeführt; Zuordnungen unverändert." if alt["entries"] == rec["entries"] else
                         f"{len(neu.keys() - vorher.keys())} Zuordnungen neu, {sum(neu.get(k, r) != r for k, r in vorher.items())} geändert, "
                         f"{len(vorher.keys() - neu.keys())} entfallen; frühere Fassung in der Git-Geschichte."}]
    out.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ok = sum(1 for _, _, exp, res in checks if res in exp)
    bad = [(vid, ed, exp, res) for vid, ed, exp, res in checks if res not in exp]
    print(f"Abgleich mit SBLGNT-Apparat (WH, RP): {ok}/{len(checks)} übereinstimmend")
    for b in bad:
        print("  abweichend:", *b)
    print(f"PASS: {len(entries)} Zuordnungen für {len(variants)} Variantenstellen -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    for stelle in sys.argv[1:]:
        main(stelle)
