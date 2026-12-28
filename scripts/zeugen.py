#!/usr/bin/env python3
"""Zeugen zu einem Vers des Alten Testaments nebeneinander: UBS-Bericht (HOTTP), Septuaginta, Vulgata, Peschitta, Koptisch,
Samaritanus, Texte vom Toten Meer. Hilfsmittel für strittige Stellen beim Übersetzen (docs/PROZESSE.md, PROC-UEBERSETZUNG ab 1.4).

    python3 scripts/zeugen.py ISA.53.11            # ein Vers (Navigationszählung KJV)
    python3 scripts/zeugen.py GEN.4.8 GEN.4.9
    python3 scripts/zeugen.py --strittig RUT       # Stellen des Buchs mit Eintrag im UBS-Bericht
    python3 scripts/zeugen.py --strittig RUT.4

Die Verszahlen der Ausgaben werden umgerechnet (scripts/zaehlung.py); «~» heisst: Zuordnung des Verses unsicher.
Die Kennung (HOTTP-RUT:00974) kommt beim Übersetzen in decisions[].disputed oder disputed_unchanged (docs/DATENMODELL.md).
Zeigt nur Texte aus dem Projekt, beurteilt nichts. Fehlt ein Zeuge, ist der Vers dort nicht erhalten oder nicht importiert.
[NC] = nicht kommerziell lizenziert (data-nc/: Peschitta, Samaritanus, Texte vom Toten Meer): als Zeugen nennen ist erlaubt, den Wortlaut nicht in data/ übernehmen;
stützen nur solche Zeugen eine Lesart, gehört sie nicht in data/ (LIZENZEN.md).
"""
import functools
import glob
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import versification as V  # noqa: E402
import zaehlung as Z  # noqa: E402

R = V.ROOT
AUSGABEN = [("SWETE", "Septuaginta (Swete)"), ("VULCLEM", "Vulgata"), ("PESH", "[NC] Peschitta"),
            ("COPT-SA", "Koptisch, sahidisch"), ("COPT-SA-HORNER", "Koptisch, sahidisch"), ("COPT-BO", "Koptisch, bohairisch")]


@functools.lru_cache(maxsize=None)
def _json(p):
    return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))


@functools.lru_cache(maxsize=None)
def _ausgabe(text, buch):
    """{navigationsvers: [(vers der ausgabe, wortlaut, unsicher)]} für alle Dateien des Buchs (z. B. DAN und DAN-TH)."""
    out = {}
    muster = Z.TEXTE[text][0]
    for f in sorted(glob.glob(str(R / muster))):
        b = pathlib.Path(f).stem[len(text) + 1:]
        if b[:3] != buch or not re.fullmatch(r"[A-Z0-9]{3}(-TH|-OG|-[AB])?", b):
            continue
        d = _json(f)
        karte = _json(Z.ablage(text))["books"].get(b, {})
        unsicher = set(karte.get("uncertain", []))
        # Zusatzverse: Buchstabe (2.35a) und Psalmtitel (3.0); Zusätze mit eigener Zählung haben kein Gegenstück
        extra = [(v, x) for v, x in (d.get("extra_verses") or {}).items() if re.fullmatch(r"\d+\.(\d+[a-z]+|0)", v)]
        verse = extra + [(r.split(".", 1)[1], x) for r, x in d["verses"].items()]
        for v, x in verse:
            for z in Z.navigation(text, b, v):
                out.setdefault(z, []).append((v if b == buch else f"{b} {v}", x, v in unsicher))
    return out


@functools.lru_cache(maxsize=None)
def _hebraeisch(buch):
    """Navigation -> Verse in hebräischer Zählung (Samaritanus)."""
    return V.hebrew_verse_map(buch)


@functools.lru_cache(maxsize=None)
def _hottp(buch):
    p = R / f"data/textual-decisions/HOTTP-{buch}.json"
    return [{"id": f"HOTTP-{buch}:{k}", **e} for k, e in _json(p)["entries"].items()] if p.exists() else []


@functools.lru_cache(maxsize=None)
def _gruende():
    return {g["n"]: g["de"] for g in _json(R / "data/methods/METHOD-UBS-HOTTP.json")["factors"]}


def bericht(ref):
    """Einträge des UBS-Berichts zu einem Navigationsvers."""
    return [e for e in _hottp(ref[:3]) if ref in (e.get("nav") or e["refs"])]


def zeugen(ref):
    """[(zeuge, vers, wortlaut, unsicher)] zu einem Navigationsvers."""
    b, out = ref[:3], []
    for text, name in AUSGABEN:
        out += [(name, v, x, u) for v, x, u in _ausgabe(text, b).get(ref, [])]
    p = R / f"data-nc/version-texts/SAMP-{b}.json"
    if p.exists():
        karte = _hebraeisch(b)
        out += [("[NC] Samaritanus", r.split(".", 1)[1], x, False) for r, x in _json(p)["verses"].items() if ref in karte.get(r, [r])]
    for f in sorted(glob.glob(str(R / f"data-nc/witness-texts/DSS-*-{b}.json"))):
        w = _json(f)["verses"].get(ref)
        text = " ".join(x["t"] for x in w["words"] if x.get("t")) if w else ""
        if text:
            out.append(("[NC] Totes Meer " + pathlib.Path(f).stem[4:-4], ref.split(".", 1)[1], text, False))
    return out


# Spuren des Apparats im Lauftext der digitalen Ausgabe von Swete, z. B. «κύριος ἐμοὶ] με κς Α | …» (JDG 18,8; 1SA 11,11; 2KI 23,31)
APPARAT = re.compile(r"\bTt \d|\b[A-Z]{2,} [^ ]+ Α\b|\] (?:om|\+|[^|\]]{1,40} Α\b)")


def zeige(ref):
    print(f"\n{ref}")
    for e in bericht(ref):
        print(f"  UBS-Bericht {e['id']} · " + ", ".join(e["refs"]) + (f" · {e['words']}" if isinstance(e.get("words"), str) else ""))
        for l in e["readings"]:
            teile = [f"[{l.get('rating') or '–'}] {l.get('text', '')}", l.get("literal")]
            if l.get("factors"):
                teile.append("dagegen: " + "; ".join(_gruende().get(n, str(n)) for n in l["factors"]))
            if l.get("followed_by"):
                teile.append("folgen: " + ", ".join(l["followed_by"]))
            print("    " + " · ".join(t for t in teile if t))
        for k, name in (("suggestion", "Vorschlag"), ("remark", "Bemerkung")):
            if e.get(k):
                print(f"    {name}: {e[k]}")
    for name, v, x, u in zeugen(ref):
        print(f"  {name} {v}{' ~' if u else ''}: {x}")
        if name.startswith("Septuaginta") and APPARAT.search(x):
            print("    Achtung: In diesem Vers steht Apparat der Ausgabe im Lauftext (Fehler der digitalen Vorlage). Ab «"
                  + x[max(0, APPARAT.search(x).start() - 12):][:24] + "» ist es kein Text; daraus keine Lesart ableiten.")


def main(args):
    if args[:1] == ["--strittig"]:
        for a in args[1:]:
            for e in _hottp(a[:3]):
                stellen = e.get("nav") or e["refs"]
                if a.count(".") == 0 or any(r.startswith(a + ".") for r in stellen):
                    stufen = "/".join(l.get("rating") or "–" for l in e["readings"])
                    print(e["id"], "·", ", ".join(stellen), "·", stufen)
        return
    if not args or not all(re.fullmatch(r"[A-Z0-9]{3}\.\d+\.\d+", a) for a in args):
        raise SystemExit(__doc__)
    for a in args:
        zeige(a)


if __name__ == "__main__":
    main(sys.argv[1:])
