#!/usr/bin/env python3
"""Verszählung deutscher Bibeln (Lutherbibel 2017, wie im Hebräischen) und die Bezugszählung dieses Projekts (King James, docs/BIBELSTELLEN.md).

Grundlage ist TVTMS (data/versification/VRS-TVTMS-*.json, STEPBible, CC BY 4.0): im Alten Testament die hebräische, im Neuen die griechische Zählung.
Nachgesehen in der Lutherbibel 2017 sind die Verszahlen von Nehemia 7, Apostelgeschichte 19, 2. Korinther 13, 3. Johannes und Offenbarung 12
(bibleserver.com, 31.12.2026); im Alten Testament stimmt die Tabelle mit der unabhängig entstandenen der CLS-Website überein.

  deutsch(buch)   {Bezugszählung (Kapitel, Vers): deutsche Zählung}, nur wo sie abweicht. Zwei Verse können dieselbe Nummer haben (2. Kor 13,12).
  zurueck(buch)   {deutsche Zählung: (erster, letzter Vers der Bezugszählung)}, nur wo sie abweicht. Enthält auch Verse, die hier Teil eines anderen
                  sind (Offb 12,18 steht in 13,1).
  verse(buch)     letzter Vers je Kapitel in deutscher Zählung

Aufruf zum Nachsehen: python3 scripts/zaehlung_de.py JON.1.17 REV.13.1
"""
import functools
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ARTEN = ("Renumber verse", "MergedPrev verse", "DividedPrev verse", "DividedNext verse", "Renumber title")
_ort = lambda r: tuple(map(int, r.split(".")[1:]))


@functools.lru_cache(maxsize=None)
def _nav():
    return {b["code"]: (i, b["verses_per_chapter"]) for i, b in enumerate(json.loads((ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))["books"])}


@functools.lru_cache(maxsize=None)
def _tabelle(buch):
    p, hin, zusatz = ROOT / f"data/versification/VRS-TVTMS-{buch}.json", {}, {}
    zeuge = "Hebrew" if _nav()[buch][0] < 39 else "Greek"
    for e in json.loads(p.read_text(encoding="utf-8"))["entries"] if p.is_file() else []:
        if zeuge not in e["source_type"].split("+") or e["action"] not in ARTEN or not e.get("source_ref"):
            continue
        d = _ort(e["source_ref"])
        if e["action"] == "Renumber title":   # Überschrift eines Psalms: deutsch Vers 1 (und 2), hier Teil von Vers 1
            zusatz[d] = (d[0], 1)
        elif e.get("standard_ref") and (b := _ort(e["standard_ref"])) != d:
            if e.get("standard_sub"):   # Teil eines Verses der Bezugszählung
                zusatz[d] = b
            else:
                hin.setdefault(b, d)
    return hin, zusatz


def deutsch(buch):
    return _tabelle(buch)[0] if buch in _nav() else {}   # Bücher ausserhalb der 66 (Judit, Sirach …) zählen überall gleich


@functools.lru_cache(maxsize=None)
def _nummern(buch):
    """{deutsche Zählung: [Verse der Bezugszählung, die darin stehen]}"""
    hin, zusatz = _tabelle(buch)
    out = {}
    for b in ((c, v) for c, n in enumerate(_nav()[buch][1], 1) for v in range(1, n + 1)):
        out.setdefault(hin.get(b, b), []).append(b)
    for d, b in zusatz.items():
        out.setdefault(d, [b])
    return out


@functools.lru_cache(maxsize=None)
def zurueck(buch):
    return {d: (B[0], B[-1]) for d, B in sorted(_nummern(buch).items()) if B != [d]}


@functools.lru_cache(maxsize=None)
def verse(buch):
    alle = _nummern(buch)
    return [max(v for k, v in alle if k == c) for c in range(1, max(c for c, _ in alle) + 1)]


if __name__ == "__main__":
    for r in sys.argv[1:]:
        o = _ort(r)
        a, z = zurueck(r[:3]).get(o, (o, o))
        print(r, "-> deutsch %d,%d" % deutsch(r[:3]).get(o, o), "| als deutsche Stelle gelesen -> %s.%d.%d" % (r[:3], *a) + (" bis %d.%d" % z if z != a else ""))
