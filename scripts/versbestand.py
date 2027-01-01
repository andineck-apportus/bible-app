#!/usr/bin/env python3
"""Welche Verse stehen im Lesetext? Regel für ganze Verse (docs/VERSBESTAND.md, PROC-UEBERSETZUNG ab 1.5).

Neues Testament: Verglichen werden der Grundtext (SBLGNT, data/tokens) und die beiden ältesten grossen Handschriften, Sinaiticus (01) und Vaticanus (03),
nach den Abschriften des CNTR (data/witness-texts). Haben beide den Vers oder fehlt er in beiden, sind sie einig; sonst entscheidet der Grundtext.

  strich       Grundtext hat den Vers, beiden Handschriften fehlt er   -> steht im Lesetext, in ⟦ ⟧ (App: Strich am Rand)
  aufgenommen  Grundtext hat ihn nicht, beide Handschriften haben ihn  -> steht im Lesetext, mit Hinweis
  luecke       Grundtext hat ihn nicht, beiden fehlt er oder uneinig   -> «[–]», Wortlaut und Herkunft beim Vers
  uneinig      Grundtext hat ihn, die Handschriften sind uneinig       -> steht normal im Lesetext

Altes Testament: keine Rechnung; die Fälle stehen in AT, beurteilt nach dem UBS-Bericht.

Aufruf: python3 scripts/versbestand.py [BUCH]      Im Code: bestand(buch), pruefe(buch, text)
"""
import functools
import json
import os
import pathlib
import sys

ROOT = pathlib.Path(os.environ.get("BIBLE_APP_ROOT") or pathlib.Path(__file__).resolve().parents[1])
ZEUGEN = ("01", "03")
FAELLE = ("strich", "aufgenommen", "luecke", "uneinig")
# Altes Testament, nach dem UBS-Bericht: JOS 21,36–37 fehlt in fast allen masoretischen Handschriften (HOTTP-JOS:00829);
# NEH 7,68 steht nicht im hebräischen Text, vermutlich beim Abschreiben ausgefallen (HOTTP-NEH:01762)
AT = {"JOS.21.36": "strich", "JOS.21.37": "strich", "NEH.7.68": "luecke"}
lies = lambda p: json.loads(p.read_text(encoding="utf-8"))


@functools.lru_cache(maxsize=None)
def buecher():
    """{Buch: Verse je Kapitel} des Neuen Testaments"""
    return {b["code"]: b["verses_per_chapter"] for b in lies(ROOT / "data/navigation/NAV-PROT66-KJV.json")["books"][39:]}


@functools.lru_cache(maxsize=None)
def _zeugen(buch):
    return [lies(p)["verses"] if p.is_file() else {} for p in (ROOT / f"data/witness-texts/CNTR-GA{z}-{buch}.json" for z in ZEUGEN)]


def _hat(texte, ref):
    """Hat jede der beiden ältesten Handschriften den Vers? None: dort nicht erhalten"""
    return [None if ref not in t else t[ref].strip("¶ ") not in ("", "-") for t in texte]


def fehlt_beiden(ref):
    """Neues Testament: Fehlt der Vers in beiden ältesten Handschriften?"""
    return ref[:3] in buecher() and _hat(_zeugen(ref[:3]), ref) == [False, False]


@functools.lru_cache(maxsize=None)
def bestand(buch):
    """{Vers: Fall} für alle Verse des Buchs, bei denen Grundtext und Handschriften nicht alle übereinstimmen."""
    if buch not in buecher():
        return {r: f for r, f in AT.items() if r.startswith(f"{buch}.")}
    grund = {t["reference"] for p in (ROOT / "data/tokens").glob(f"SBLGNT-{buch}-[0-9][0-9][0-9].json") for t in lies(p).get("tokens") or []}
    texte, out = _zeugen(buch), {}
    for ref in (f"{buch}.{c}.{v}" for c, n in enumerate(buecher()[buch], 1) for v in range(1, n + 1)):
        hat = _hat(texte, ref)
        if ref in grund and False not in hat:
            continue
        if None in hat:   # kam bisher bei keinem abweichenden Vers vor; die Regel sagt dazu nichts
            raise ValueError(f"{ref}: Bestand weicht ab, aber eine der beiden Handschriften ist hier nicht erhalten – Regel ergänzen")
        out[ref] = ("uneinig" if any(hat) else "strich") if ref in grund else ("aufgenommen" if all(hat) else "luecke")
    return out


def pruefe(buch, text):
    """Fehler im Lesetext {Vers: Wortlaut} eines Buchs in einer Sprache (alle übersetzten Verse); ⟦ ⟧ umschliesst, was den ältesten Handschriften fehlt."""
    B, fehler, offen, stellen = bestand(buch), [], False, []
    alten, nicht_alten = ("beiden ältesten Handschriften", "nicht in beiden ältesten Handschriften") if buch in buecher() else ("fast allen hebräischen Handschriften (UBS-Bericht)", "nach dem UBS-Bericht nicht in fast allen hebräischen Handschriften")
    text = {r: text[r] for r in sorted(text, key=lambda r: [int(x) for x in r.split(".")[1:]])}
    folge = [f"{buch}.{c}.{v}" for c, n in enumerate(buecher().get(buch, []), 1) for v in range(1, n + 1)]

    def ueber_den_rand(ref, schritt):
        """Nur ein Teil des Buchs (buch_text.py prüft je Kapitel): Geht die Stelle im Nachbarvers weiter, der nicht dabei ist (Joh 7,53 und 8,1)?"""
        i = folge.index(ref) + schritt if ref in folge else -1
        return 0 <= i < len(folge) and folge[i] not in text and B.get(ref) == B.get(folge[i]) == "strich"

    offen = bool(text) and ueber_den_rand(next(iter(text)), -1)
    for ref, t in text.items():
        ganz = offen or t.lstrip("«‹ ").startswith("⟦")
        if t.count("⟦") > 1 or t.count("⟧") > 1 or offen and "⟦" in t or "⟧" in t and not (offen or "⟦" in t):
            fehler.append(f"{ref}: ⟦ ⟧ gehen nicht auf")
        stellen.append((ref, ganz, not ganz and "⟦" in t))
        offen = (offen or "⟦" in t) and "⟧" not in t
    if offen and not ueber_den_rand(ref, 1):
        fehler.append(f"{ref}: ⟦ wird nicht geschlossen")
    for i, (ref, ganz, teil) in enumerate(stellen):
        if ganz and B.get(ref) != "strich":
            fehler.append(f"{ref}: steht in ⟦ ⟧, fehlt aber {nicht_alten}")
        if B.get(ref) == "strich" and not ganz:
            fehler.append(f"{ref}: fehlt in {alten}, steht aber nicht in ⟦ ⟧")
        if teil and not (i + 1 < len(stellen) and stellen[i + 1][1]):
            fehler.append(f"{ref}: Teil eines Verses in ⟦ ⟧, ohne dass der nächste Vers dazugehört")
        if B.get(ref) == "luecke":
            fehler.append(f"{ref}: steht im Lesetext, gehört aber nur zum Vers (fehlt im Grundtext, die ältesten Handschriften stützen ihn nicht gemeinsam)")
    kapitel = {r.rsplit(".", 1)[0] for r in text}
    return fehler + [f"{r}: fehlt im Lesetext; beide ältesten Handschriften haben den Vers" for r, f in B.items()
                     if f == "aufgenommen" and r not in text and r.rsplit(".", 1)[0] in kapitel]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].upper() not in buecher():
        print(f"Altes Testament: Es entscheidet der UBS-Bericht (docs/VERSBESTAND.md): python3 scripts/zeugen.py --strittig {sys.argv[1].upper()}")
    alle = {r: f for b in ([sys.argv[1].upper()] if len(sys.argv) > 1 else buecher()) for r, f in bestand(b).items()}
    for fall in FAELLE:
        L = [r for r, f in alle.items() if f == fall]
        print(f"{fall:12} {len(L):3}  {' '.join(L)}")
