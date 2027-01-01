"""Wer und was in welchem Vers vorkommt: Eigennamen des Urtexts über ihre STEPBible-Kennung (dStrong) statt über Wortlisten.

STEPBible (CC BY 4.0) gibt Gleichnamigen eigene Kennungen: Hananias mit Saphira ist G0367G, Hananias in Damaskus G0367H, der
Hohepriester G0367I. Deshalb ordnet die App Menschen und Gruppen über diese Kennung zu, im Alten wie im Neuen Testament.
Ein Datensatz `figure` nennt in `mentions`
    strong  Kennungen («H2332», «G2096»); trennt STEPBible zwei Gleichnamige oder Person und Stamm nicht, mit Buch, Kapitel oder
            Vers dahinter: «H3878@EXO.6», «G1216@ACT.19.24»
    refs    Verse und Versbereiche, in denen jemand ohne Namen vorkommt («GEN.24.17-GEN.24.67»)
Gebraucht von scripts/lesefluss_welt.py (App) und scripts/authoring/figuren.py (Datensätze).
"""
import collections
import functools
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
D = ROOT / "data"
CODE = re.compile(r"[HG]\d{4}[A-Za-z]?(@[1-3]?[A-Z]{2,3}(\.\d+){0,2})?")
STELLE = re.compile(r"[1-3]?[A-Z]{2,3}\.\d+\.\d+(-[1-3]?[A-Z]{2,3}\.\d+\.\d+)?")


def _lies(p):
    return json.loads(p.read_text(encoding="utf-8"))


@functools.lru_cache(None)
def woerter(buch):
    """{Vers: [Kennung, …]} eines Buchs, so weit Urtext und Zuordnung vorliegen. Im Neuen Testament gilt die blosse Strong-Nummer
    (MACULA), wo STEPBible zu einem Wort keine Kennung hat."""
    out = collections.defaultdict(list)
    at = D / f"tagged-alignments/TALIGN-TAHOT-{buch}.json"
    nt = D / f"tagged-alignments/TALIGN-TAGNT-{buch}.json"
    if at.exists():
        kennung = _lies(at)["dstrong"]
        for p in sorted((D / "tokens").glob(f"WLC-{buch}-???.json")):
            for t in _lies(p)["tokens"]:
                if k := kennung.get(t["id"], "").rstrip("\\"):
                    out[t["reference"]].append(k)
    if nt.exists():
        eintrag = _lies(nt)["entries"]
        zusatz = sorted((D / "tokens").glob(f"TAGNT-{buch}-*.json"))   # Verse, die der SBLGNT nicht hat (docs/VERSBESTAND.md)
        for p in sorted((D / "tokens").glob(f"SBLGNT-{buch}-???.json")) + zusatz:
            m = D / "annotations" / (p.name if p in zusatz else f"MACULA-{p.name}")
            form = _lies(m)["entries"] if m.exists() else {}
            for t in _lies(p)["tokens"]:
                k = ((eintrag.get(t["id"]) or {}).get("dstrong") or "").rstrip("\\")
                if not k and (s := re.match(r"\d+", str((form.get(t["id"]) or {}).get("strong") or ""))):
                    k = f"G{int(s[0]):04d}"
                if k:
                    out[t["reference"]].append(k)
    return dict(out)


@functools.lru_cache(None)
def verse(buch):
    """Alle Verse eines Buchs in der Reihenfolge des Urtexts."""
    out = []
    for vorsatz in ("WLC", "SBLGNT"):
        for p in sorted((D / "tokens").glob(f"{vorsatz}-{buch}-???.json")):
            for t in _lies(p)["tokens"]:
                if not out or out[-1] != t["reference"]:
                    out.append(t["reference"])
    return sorted(dict.fromkeys(out), key=lambda r: tuple(map(int, r.split(".")[1:])))


def bereich(ref, alle=None):
    """Verse eines Bereichs; auch über Kapitelgrenzen."""
    a, _, b = ref.partition("-")
    lage = lambda r: tuple(map(int, r.split(".")[1:]))
    von, bis = lage(a), lage(b or a)
    return [r for r in (alle or verse(a.split(".")[0])) if von <= lage(r) <= bis]


class Zuordnung:
    """Sammelt Kennungen und Stellen je Schlüssel und gibt je Vers die Schlüssel in der Reihenfolge des Textes zurück."""

    def __init__(self):
        self.kennung, self.stelle, self.nicht = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(set)

    def merke(self, wer, codes=(), refs=()):
        for k in codes:
            assert CODE.fullmatch(k), f"{wer}: Kennung {k}"
            code, _, ref = k.partition("@")
            if (ref, wer) not in self.kennung[code]:
                self.kennung[code].append((ref, wer))
        for r in refs:
            if r[0] == "!":   # dort gilt die Kennung nicht ihm: «Davidsstadt»
                assert STELLE.fullmatch(r[1:]) and "-" not in r, f"{wer}: Stelle {r}"
                self.nicht[wer].add(r[1:])
                continue
            assert STELLE.fullmatch(r), f"{wer}: Stelle {r}"
            self.stelle[r.split(".")[0]].append((r, wer))

    def je_vers(self, buch, alle=None):
        out = collections.defaultdict(list)
        for ref, codes in woerter(buch).items():
            for k in codes:
                for r, wer in self.kennung.get(k, []):
                    if (not r or f"{ref}.".startswith(f"{r}.")) and wer not in out[ref] and ref not in self.nicht[wer]:
                        out[ref].append(wer)
        for r, wer in self.stelle.get(buch, []):
            for v in bereich(r, alle):
                if wer not in out[v]:
                    out[v].append(wer)
        return {r: ids for r, ids in out.items() if ids}
