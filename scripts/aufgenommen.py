#!/usr/bin/env python3
"""Griechische Wörter der Verse, die im Lesetext stehen, obwohl der SBLGNT sie nicht hat (docs/VERSBESTAND.md, Fall «aufgenommen»).

    python3 scripts/aufgenommen.py ROM        # Wortliste und Grammatik schreiben

Der Wortlaut kommt aus STEPBible TAGNT (CC BY 4.0, data/tagged-alignments): die Wörter, die auch in der Ausgabe von Westcott und Hort (1881,
gemeinfrei) stehen. Das Werkzeug vergleicht ihn Wort für Wort mit deren Text im CNTR (data/witness-texts/CNTR-WH-*) und bricht bei jeder
Abweichung ab. Die Grammatik steht in TAGNT; Grundform und Wortart kommen über die Strong-Nummer aus MACULA Greek, wie bei allen übrigen Wörtern.

Die Wörter liegen getrennt vom SBLGNT, damit der Grundtext unverändert bleibt:
    data/tokens/TAGNT-<BUCH>-<KKK>-<VON>-<BIS>.json, data/annotations/TAGNT-<BUCH>-<KKK>-<VON>-<BIS>.json
Im Code: woerter(buch, kapitel) -> [(Wortliste, Grammatik)]
"""
import collections
import functools
import json
import os
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(os.environ.get("BIBLE_APP_ROOT") or pathlib.Path(__file__).resolve().parents[1])
sys.path.insert(0, str(ROOT / "scripts"))
import nt_books  # noqa: E402
import versbestand  # noqa: E402

D = ROOT / "data"
FALL = {"N": "nominative", "G": "genitive", "D": "dative", "A": "accusative", "V": "vocative"}
ZAHL = {"S": "singular", "P": "plural"}
GESCHLECHT = {"M": "masculine", "F": "feminine", "N": "neuter"}
PERSON = {"1": "first", "2": "second", "3": "third"}
ZEIT = {"P": "present", "A": "aorist", "R": "perfect", "I": "imperfect", "F": "future"}
ART = {"A": "active", "M": "middle", "P": "passive", "N": "middle"}   # N: in TAGNT «middle or passive deponent», in MACULA «middle»
MODUS = {"N": "infinitive", "P": "participle", "I": "indicative", "S": "subjunctive", "M": "imperative", "O": "optative"}


@functools.lru_cache(maxsize=None)
def woerter(buch, kapitel):
    """[(Wortliste, Grammatik)] der aufgenommenen Verse dieses Kapitels; leer, wenn es keine gibt."""
    return [tuple(json.loads((D / o / p.name).read_text(encoding="utf-8")) for o in ("tokens", "annotations"))
            for p in sorted((D / "tokens").glob(f"TAGNT-{buch}-{int(kapitel):03d}-*.json"))]


def schlicht(w):
    """Wort ohne Satzzeichen, Akzente und Gross-/Kleinschreibung, zum Vergleich zweier Ausgaben."""
    w = "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c))
    return re.sub(r"[^\w]|ʼ", "", w).lower().replace("ς", "σ")


def grammatik(code):
    """Felder wie in MACULA aus dem Kürzel von TAGNT («V-APP-GSM», «N-DSM-T», «P-2AP»)."""
    t = code.split("-")
    if t[0] == "V" and len(t) > 1 and re.fullmatch(r"\d?[A-Z]{3}", t[1]):
        x = t[1].lstrip("2")
        out = {"tense": ZEIT[x[0]], "voice": ART[x[1]], "mood": MODUS[x[2]]}
        z = t[2] if len(t) > 2 else ""
        if re.fullmatch(r"[123][SP]", z):
            return {**out, "person": PERSON[z[0]], "number": ZAHL[z[1]]}
        return {**out, **({"case": FALL[z[0]], "number": ZAHL[z[1]], "gender": GESCHLECHT[z[2]]} if z else {})}
    if t[0] in ("PREP", "CONJ", "ADV", "PRT", "INJ"):
        return {}
    if t[0] == "P" and t[1][0] in PERSON:
        return {"person": PERSON[t[1][0]], "case": FALL[t[1][1]], "number": ZAHL[t[1][2]]}
    if t[0] in ("T", "N", "A", "R", "D") and re.fullmatch(r"[NGDAV][SP][MFN]", t[1]):
        return {"case": FALL[t[1][0]], "number": ZAHL[t[1][1]], "gender": GESCHLECHT[t[1][2]]}
    raise SystemExit(f"Grammatikkürzel {code} unbekannt – Regel ergänzen")


def grundformen(nummern):
    """{Strong-Nummer: Grundform und Wortart}, wie MACULA sie im übrigen Neuen Testament am häufigsten angibt."""
    n = collections.defaultdict(collections.Counter)
    for p in (D / "annotations").glob("MACULA-SBLGNT-*.json"):
        for a in json.loads(p.read_text(encoding="utf-8"))["entries"].values():
            if a.get("strong") in nummern:
                n[a["strong"]][(a["lemma"], a["pos"], a.get("subtype", ""))] += 1
    if set(n) != set(nummern):
        raise SystemExit(f"Ohne Grundform in MACULA: {sorted(set(nummern) - set(n))}")
    return {k: v.most_common(1)[0][0] for k, v in n.items()}


def schreibe(buch):
    verse = [r for r, f in versbestand.bestand(buch).items() if f == "aufgenommen"]
    if not verse:
        raise SystemExit(f"{buch}: keine aufgenommenen Verse")
    quelle = json.loads((D / f"tagged-alignments/TALIGN-TAGNT-{buch}.json").read_text(encoding="utf-8"))
    wh = json.loads((D / f"witness-texts/CNTR-WH-{buch}.json").read_text(encoding="utf-8"))["verses"]
    je = collections.defaultdict(list)
    for x in quelle["extra_words"]:
        if x["ref"] in verse and "WH" in x["editions"]:
            je[x["ref"]].append(x)
    for r in verse:
        a, b = [schlicht(x["grc"]) for x in je[r]], [w for w in map(schlicht, wh.get(r, "").split()) if w]
        if not a or a != b:
            raise SystemExit(f"{r}: TAGNT und Westcott-Hort (CNTR) stimmen nicht überein:\n  {a}\n  {b}")
    strong = lambda x: str(int(re.sub(r"\D", "", x["dstrong"])))
    # Fürwörter: STEPBible zählt nach der Grundform (G4771 σύ, G3165 με), MACULA je Form; die Grundform steht deshalb hier
    fuer = {"1": ("ἐγώ", "pron", "personal"), "2": ("σύ", "pron", "personal")}
    G = grundformen({strong(x) for w in je.values() for x in w if not re.match(r"P-[12]", x["grammar"])})
    n = 0
    for kap in sorted({int(r.split(".")[1]) for r in verse}):
        hier = sorted((r for r in verse if int(r.split(".")[1]) == kap), key=lambda r: int(r.split(".")[2]))
        von, bis = (int(r.split(".")[2]) for r in (hier[0], hier[-1]))
        if bis - von + 1 != len(hier):
            raise SystemExit(f"{buch} {kap}: aufgenommene Verse hängen nicht zusammen – Werkzeug erweitern")
        name = f"TAGNT-{buch}-{kap:03d}-{von:03d}-{bis:03d}"
        bereich = f"{hier[0]}-{hier[-1]}" if von != bis else hier[0]
        toks, ann = [], {}
        for r in hier:
            for i, x in enumerate(je[r], 1):
                tid = f"TOK-TAGNT-{buch}-{kap:03d}-{int(r.split('.')[2]):03d}-{i:03d}"
                lemma, pos, sub = fuer[x["grammar"][2]] if re.match(r"P-[12]", x["grammar"]) else G[strong(x)]
                text = x["grc"].replace("¶", "").replace("᾽", "’")
                wort = re.sub(r"[,.·;:!?()\[\]]", "", text)
                toks.append({"id": tid, "reference": r, "position": i, "text": text, "word": wort, "editions": [e for e in x["editions"] if "«" not in e and "»" not in e]})
                ann[tid] = {"lemma": lemma, "normalized": wort.rstrip("’"), "morph": x["grammar"], "pos": pos, **({"subtype": sub} if sub else {}), **grammatik(x["grammar"]), "strong": strong(x)}
        q = {k: quelle["source"][k] for k in ("repository", "commit", "path", "sha256", "license", "attribution")}
        kopf = {"status": "imported_unreviewed", "tags": [nt_books.TAGS[buch]], "reference": bereich}
        T = {"id": f"TOKSET-{name}", "type": "token_set", **kopf, "edition": "ED-WH", "bibliographic_source": "SRC-STEP-TAGNT",
             "supplements": f"TOKSET-SBLGNT-{buch}-{kap:03d}",
             "scope_note_de": "Diese Verse stehen im Lesetext, obwohl der SBLGNT sie nicht hat (docs/VERSBESTAND.md). Wortlaut der Ausgabe von Westcott und Hort (1881) nach STEPBible TAGNT, "
                              "Wort für Wort verglichen mit deren Text im CNTR (ohne Akzente und Satzzeichen). Der SBLGNT bleibt davon getrennt und unverändert.",
             "token_policy": "Ein Token pro Wort nach TAGNT. «text» mit Satzzeichen von TAGNT; «word» ohne sie; «editions» nennt die gedruckten Ausgaben, die das Wort an dieser Stelle haben (Ausgabenbefund, kein Handschriftenbefund).",
             "source": q, "import": {"tool": "scripts/aufgenommen.py", "imported_on": quelle["import"]["imported_on"]}, "tokens": toks}
        A = {"id": f"ANN-{name}", "type": "annotation_set", **kopf, "annotates": T["id"], "bibliographic_source": "SRC-STEP-TAGNT", "layers": ["morphology", "lemma"],
             "method_de": "Grammatik nach dem Kürzel in TAGNT; Grundform und Wortart über die Strong-Nummer aus MACULA Greek (CC BY 4.0), wie sie dort im übrigen Neuen Testament steht.",
             "source": q, "import": T["import"], "entries": ann}
        for o, rec, liste in (("tokens", T, "tokens"), ("annotations", A, "entries")):
            oben = json.dumps({k: v for k, v in rec.items() if k != liste}, ensure_ascii=False, indent=2)[:-2]
            z = [f"    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" for k, v in rec[liste].items()] if isinstance(rec[liste], dict) else ["    " + json.dumps(x, ensure_ascii=False) for x in rec[liste]]
            auf, zu = "{}" if isinstance(rec[liste], dict) else "[]"
            (D / o / f"{name}.json").write_text(f'{oben},\n  "{liste}": {auf}\n' + ",\n".join(z) + f"\n  {zu}\n}}\n", encoding="utf-8")
        n += len(toks)
        print(f"PASS: {bereich}: {len(toks)} Wörter, gleich wie Westcott-Hort -> data/tokens/{name}.json")
    return n


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    schreibe(sys.argv[1].upper())
