#!/usr/bin/env python3
"""Import der Menschen aus TIPNR, dem Verzeichnis der Eigennamen von STEPBible (CC BY 4.0).

Aufruf:
    python3 -I scripts/import_tipnr.py PFAD/TIPNR.txt

Quelle: https://github.com/STEPBible/STEPBible-Data, Ordner «Proper Nouns». Geprüft werden SHA-256 und Git-Blob der Datei. STEPBible bittet
darum, die Originaldatei nicht selbst weiterzugeben; sie liegt darum nicht im Repo, nur dieser Auszug für die eigene Anwendung.

Übernommen werden je Mensch: Kennung (englischer Name und erste Stelle), Geschlecht, Kennungen der Namensformen (dStrong), Stellen und
Verwandtschaft mit den Zeichen von TIPNR: a = Vorfahr statt Vater, d = Volk oder Gruppe, die von ihm abstammt, f = Gründer, ? = unsichere
Annahme. Nicht übernommen werden Beschreibungen und Artikel, Stammesfeld und Zeitangabe: Sie sind maschinell erzeugt, das Stammesfeld ist
teils falsch. Psalmüberschriften zählt TIPNR als Vers 0, unsere Navigationszählung als Vers 1; das ist umgerechnet.

Ausgabe: data/name-registers/NAMEREG-STEP-TIPNR.json. Daraus entsteht mit scripts/authoring/menschen.py unsere Liste der Menschen.
"""
import collections
import datetime
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ZIEL = ROOT / "data/name-registers/NAMEREG-STEP-TIPNR.json"
SHA256 = "d595b9163d32a400bb0ef96b27a6de58335a63da840b82531fe9f5e1d16a318c"
BLOB = "94e636b8806eaa0501d2c7fc2a0fc87b3ffbea96"
COMMIT = "5de0a47f35f0fc13dfe1430d104e5db8a4285f9c"
REPO = "https://github.com/STEPBible/STEPBible-Data"
PFAD = "Proper Nouns/TIPNR - Translators Individualised Proper Names with all References - STEPBible.org CC BY.txt"
BUCH = {b[0] + b[1:].lower() if b[0].isalpha() else b[0] + b[1:].capitalize(): b for b in (
    "GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM "
    "HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV").split()}
# Art der Namensform → kurzer Schlüssel. Nur diese Zeilen kommen vor; eine unbekannte bricht den Import ab.
FORM = {"Named": "name", "Spelled": "name", "Aramaic": "name", "Greek": "name", "Name combined": "name", "Spelled combined": "name", "Aramaic combined": "name",
        "(same form with Variant)": "variant", "(same ref[s] with Variant)": "variant", "(same ref[s] with alt Tags)": "name",
        "(same form with alt. meaning)": "alternative", "Group": "group", "Form (verb)": "group", "Mentioned": "unnamed", "LXX addition": "lxx"}
STELLE = re.compile(r"([1-3]?[A-Za-z]{2,3})\.(\d+)\.(\d+)([a-z]?)")


def stellen(feld, wer, fehler):
    """[(Vers, wievieltes Vorkommen im Vers oder 0)], in Reihenfolge der Quelle."""
    out = []
    for r in re.split(r"[;,]\s*", feld.strip()):
        r = r.strip()
        if not r or r.startswith("LXX."):   # Stellen, die nur die griechische Übersetzung hat
            continue
        m = STELLE.fullmatch(r)
        if not m or m[1] not in BUCH:
            fehler[r] = wer
            continue
        vers = max(1, int(m[3])) if m[1] == "Psa" else int(m[3])
        out.append((f"{BUCH[m[1]]}.{m[2]}.{vers}", ord(m[4]) - 96 if m[4] else 0))
    return out


def verwandte(feld):
    """«Abijah@1Ch.24.10(a), Nadab@1Ch.2.28-(d)» → [[Kennung, Zeichen], …]"""
    out = []
    for x in feld.split(","):
        x = x.strip()
        if x:
            m = re.fullmatch(r"(.+?@[^()\s]+?)((?:\([adf?]+\))*)", x)
            assert m, f"Verwandtschaft unlesbar: {x!r}"
            out.append([m[1], re.sub(r"[()]", "", m[2])])
    return out


def lies(pfad):
    roh = pathlib.Path(pfad).read_bytes()
    ist, blob = hashlib.sha256(roh).hexdigest(), hashlib.sha1(b"blob %d\0" % len(roh) + roh).hexdigest()
    if ist != SHA256 or blob != BLOB:
        sys.exit(f"ERROR: andere Datei als geprüft: SHA-256 {ist}, Blob {blob}")
    out, c, unlesbar = [], None, {}
    for nr, z in enumerate(roh.decode("utf-8-sig").splitlines(), 1):
        f = z.split("\t") + [""] * 9
        if f[0].startswith("$="):
            c = {"art": f[0].strip("$= "), "k": None, "namen": []}
            out.append(c)
        elif c is None or c["art"] != "PERSON(s)":
            continue
        elif c["k"] is None:
            if re.fullmatch(r"[^@\s]+@\S+=[HG]\d{4}[A-Za-z]?", f[0].strip()):
                c["k"], c["strong"] = f[0].strip().rsplit("=", 1)
                c["typ"] = f[8].strip()
                eltern = f[2].split(" + ") if " + " in f[2] else [f[2], ""]
                c["vater"], c["mutter"], c["geschwister"], c["partner"], c["kinder"] = (verwandte(x) for x in (*eltern, f[3], f[4], f[5]))
        elif f[0][:1] in ("–", "-") and not f[0].startswith("– Total"):
            art = FORM[f[0].strip("– ").strip()]
            codes = [x.split("«")[0].split("=")[0].strip() for x in f[2].split("+")]
            basis = re.findall(r"«([HG]\d{4})", f[2])
            c["namen"].append((art, codes, basis, stellen(f[4], c["k"], unlesbar)))
    return [x for x in out if x["k"]], unlesbar


def main(argv):
    if len(argv) != 1:
        sys.exit(__doc__)
    alle, unlesbar = lies(argv[0])
    if unlesbar:
        # «Num.13.8,16» ist die einzige Kurzform der Datei; alles andere ist ein Fehler
        assert set(unlesbar) <= {"16"}, unlesbar
    M, gruppen = {}, {}
    for c in alle:
        assert c["typ"] in ("Male", "Female", "Group"), c["k"]
        namen = collections.OrderedDict()
        for art, codes, basis, refs in c["namen"]:
            if art == "lxx":
                continue
            for r, n in refs:
                z = namen.setdefault((art, tuple(codes), tuple(basis)), collections.OrderedDict())
                z.setdefault(r, []).append(n) if n else z.setdefault(r, [])
        e = {"strong": c["strong"], "gender": {"Male": "m", "Female": "w"}.get(c["typ"], ""),
             "names": [{"kind": a, "strong": list(k), "base": list(b), "refs": list(z), **({"nth": n} if (n := {r: v for r, v in z.items() if v}) else {})}
                       for (a, k, b), z in namen.items()]}
        for feld, name in (("vater", "father"), ("mutter", "mother"), ("geschwister", "siblings"), ("partner", "partners"), ("kinder", "children")):
            if c[feld]:
                e[name] = c[feld]
        ziel = gruppen if c["typ"] == "Group" else M
        assert c["k"] not in M and c["k"] not in gruppen, f"doppelt: {c['k']}"
        ziel[c["k"]] = e
    # «Num.13.8,16»: Hoschea, der Josua heisst
    for k, r in unlesbar.items():
        e = M[r]
        n = next(x for x in e["names"] if "NUM.13.8" in x["refs"])
        n["refs"].insert(n["refs"].index("NUM.13.8") + 1, "NUM.13.16")
    kennungen = set(M) | set(gruppen)
    fremd = sorted({x for e in [*M.values(), *gruppen.values()] for f in ("father", "mother", "siblings", "partners", "children") for x, _ in e.get(f, []) if x not in kennungen})
    heute = json.loads(ZIEL.read_text(encoding="utf-8"))["knowledge"]["asserted_at"] if ZIEL.exists() else datetime.date.today().isoformat()
    ohne = sum(all(n["kind"] == "unnamed" for n in e["names"]) for e in M.values())
    rec = {"id": "NAMEREG-STEP-TIPNR", "type": "name_register", "status": "imported_unreviewed", "tags": [],
           "title_de": "Menschen im Verzeichnis der Eigennamen von STEPBible (TIPNR), Auszug",
           "source": {"repository": REPO, "commit": COMMIT, "path": PFAD, "sha256": SHA256, "git_blob": BLOB, "license": "CC BY 4.0",
                      "attribution": "Data created by www.STEPBible.org based on work at Tyndale House Cambridge",
                      "changes_de": "Auszug für die eigene Anwendung: nur Menschen und Volksgruppen (Teil PERSON) mit Kennung, Geschlecht, Namenskennungen, Stellen und Verwandtschaft; umformatiert, "
                                    "Buchkürzel nach USFM, Psalmüberschriften als Vers 1 statt 0. Weggelassen: Beschreibungen, Artikel, Stammesfeld, Zeitangabe, englische Namensformen "
                                    "und Stellen, die nur die Septuaginta hat. Die Originaldatei ist nicht enthalten; STEPBible bittet, sie nur bei der Quelle zu beziehen. Berichtigungen stehen nicht hier, sondern in NAMEREG-MENSCHEN."},
           "marks_de": {"a": "Vorfahr, nicht Vater", "d": "Volk oder Gruppe, die von ihm abstammt", "f": "Gründer oder Stammvater eines Ortes", "?": "unsichere Annahme von TIPNR"},
           "kinds_de": {"name": "namentlich genannt", "variant": "nur in einem Teil der Handschriften oder Ausgaben", "alternative": "von einem Teil der Übersetzungen nicht als Name verstanden",
                        "group": "Stamm, Volk oder Nachkommen statt des Menschen", "unnamed": "von TIPNR erschlossen, im Text ohne Namen"},
           "counts": {"persons": len(M), "men": sum(e["gender"] == "m" for e in M.values()), "women": sum(e["gender"] == "w" for e in M.values()), "unnamed": ohne, "groups": len(gruppen)},
           "persons": M, "groups": gruppen, "knowledge": {"asserted_at": heute, "supersedes": None}}
    ZIEL.parent.mkdir(exist_ok=True)
    # eine Zeile je Mensch, damit Änderungen lesbar bleiben
    kopf = json.dumps({k: v for k, v in rec.items() if k not in ("persons", "groups", "knowledge")}, ensure_ascii=False, indent=1)[:-2]
    zeilen = lambda d: "{\n" + ",\n".join(f"  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False, separators=(',', ':'))}" for k, v in d.items()) + "\n }"
    ZIEL.write_text(f'{kopf},\n "persons": {zeilen(M)},\n "groups": {zeilen(gruppen)},\n "knowledge": {json.dumps(rec["knowledge"])}\n}}\n', encoding="utf-8")
    assert json.loads(ZIEL.read_text(encoding="utf-8")) == rec
    print(f"PASS: {len(M)} Menschen ({rec['counts']['men']} Männer, {rec['counts']['women']} Frauen; {ohne} davon ohne Namen im Text) und {len(gruppen)} Volksgruppen, {ZIEL.stat().st_size // 1000} kB")
    print(f"Verwandte, die kein Mensch im Verzeichnis sind: {len(fremd)} {fremd[:12]}")


if __name__ == "__main__":
    main(sys.argv[1:])
