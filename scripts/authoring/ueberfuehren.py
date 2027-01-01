#!/usr/bin/env python3
"""Überführt ein früh übersetztes Buch aus dem Bestand (data/) nach texte_daten/<BUCH>/, damit buch_text.py und auftrag.py es wie die
neuen Bücher behandeln (docs/UEBERSETZEN.md, «Frühe Bücher überführen»). Betrifft Mt, Mk, Lk, Joh, Phil, Tit, 1.–3. Joh, Rut, Jona, Obd.

    python3 scripts/authoring/ueberfuehren.py PHP              # nur nachweisen, schreibt nichts
    python3 scripts/authoring/ueberfuehren.py PHP --schreibe   # Eingabedateien anlegen

Massgebend ist der Bestand, nicht das alte Werkzeug (<buch>_text.py): Spätere Angleichungen stehen zum Teil nur dort. Aus Lesetext und
Wortzuordnung entsteht je Vers wieder die Auszeichnung «Wort{3}». Hat das alte Werkzeug denselben Vers, wird seine Auszeichnung übernommen,
weil sie bei mehrfachen Wörtern («und … und») sagt, welches gemeint ist; sonst entscheidet die Reihenfolge im Urtext.
Nachweis: Aus den neuen Dateien entstehen mit buch_text.py Zeichen für Zeichen derselbe Text, dieselbe Zuordnung, dieselben Entscheide und Lesarten.
Geschrieben wird nur in scripts/authoring/, nie in data/. Was buch_text.py strenger prüft als die alten Werkzeuge, steht am Schluss als «offen»
und ist zu beheben, bevor das Buch das erste Mal geschrieben wird.
"""
import datetime
import importlib
import json
import re
import sys

import buch_text as B
from _lib import D, ROOT, parse

AUTOR = ROOT / "scripts/authoring"


def alte_auszeichnungen(code):
    """{Vers: [Auszeichnungen]} aus den früheren Werkzeugen, in allen Sprachen."""
    out = {}
    for p in sorted(AUTOR.glob("*_text*.py")):
        if p.stem == "buch_text" or f'"{code}.' not in p.read_text(encoding="utf-8"):
            continue
        for w in vars(importlib.import_module(p.stem)).values():
            for r, t in w.items() if isinstance(w, dict) else ():
                if isinstance(r, str) and r.startswith(code + ".") and isinstance(t, str) and "{" in t:
                    out.setdefault(r, []).append(t)
    return out


def soll(eintraege):
    """Zuordnung eines Verses in vergleichbarer Form."""
    nr = lambda e: tuple(int(t.rsplit("-", 1)[1]) for t in e["source_tokens"])
    return sorted((nr(e), e["target"], "idiom" if e["kind"] == "idiom" else "", (e.get("note") or "") if e["target"] is None else "") for e in eintraege)


def ist(markup):
    text, links, skips = parse(markup)
    return text, sorted([(p, t, "idiom" if k == "idiom" else "", "") for p, t, k in links] + [((n,), None, "", h or "nicht eigens wiedergegeben") for n, h in skips.items()])


def setze(text, eintraege):
    """Auszeichnung aus Text und Zuordnung: Jeder Teil bekommt eine freie Stelle im Vers, möglichst nahe an der Reihenfolge des Urtexts."""
    teile = [(nr, t, art, i, len(ziel.split(" … "))) for nr, ziel, art, _ in eintraege if ziel for i, t in enumerate(ziel.split(" … "))]
    n_wort, belegt, gesetzt = max((max(nr) for nr, *_ in eintraege), default=1), [False] * len(text), []
    stellen = lambda t: [m.start() for m in re.finditer(rf"(?<!\w){re.escape(t)}(?!\w)", text)] or [m.start() for m in re.finditer(re.escape(t), text)]
    frei = lambda s, t: not any(belegt[s:s + len(t)])
    for nr, t, art, i, n in sorted(teile, key=lambda x: (len(stellen(x[1])), -len(x[1]))):
        anker = [(abs(a - nr[0]), b) for a, b, *_ in gesetzt]   # Nachbar im Urtext, der schon steht
        mitte = min(anker)[1] if anker else (nr[0] + i) / (n_wort + 1) * len(text)
        vorher = [b + 1 for a, b, k, j, _ in gesetzt if a == nr[0] and j < i]
        nachher = [b for a, b, k, j, _ in gesetzt if a == nr[0] and j > i]
        wahl = [s for s in stellen(t) if frei(s, t) and max(vorher, default=0) <= s < min(nachher, default=len(text))]
        if not wahl:
            return None
        s = min(wahl, key=lambda s: abs(s - mitte))
        belegt[s:s + len(t)] = [True] * len(t)
        gesetzt.append((nr[0], s, nr, i, (s, s + len(t), t, art)))
    out, ende = "", 0
    for _, _, nr, _, (a, z, t, art) in sorted(gesetzt, key=lambda x: x[1]):
        k = ",".join(map(str, nr)) + (":idiom" if art else "")
        out += text[ende:a] + (f"{t}{{{k}}}" if re.fullmatch(r"\w+", t) and not text[a - 1:a].strip() else f"[{t}]{{{k}}}")
        ende = z
    hinweise = "".join(f" ~{nr[0]}" + (f"({h})" if h != "nicht eigens wiedergegeben" else "") for nr, ziel, _, h in eintraege if ziel is None)
    return out + text[ende:] + hinweise


def vers(ref, text, eintraege, alte):
    """-> (Auszeichnung, woher) oder (None, Grund)"""
    ziel = (text, soll(eintraege))
    for m in alte.get(ref, []):
        try:
            if ist(m) == ziel:
                return m, "altes Werkzeug"
        except ValueError:
            pass
    m = setze(text, ziel[1])
    return (m, "aus der Zuordnung") if m and ist(m) == ziel else (None, f"{ref}: Auszeichnung lässt sich nicht herstellen")


def kapitel(code, kap, alte, fehler, woher):
    n, k3, daten = B.buch(code)["verse"][kap - 1], f"{code}-{kap:03d}", {}
    eigene = sorted({p.stem for p in (D / "translations").glob(f"TRANS-{k3}-*-WORKING.json")} - {f"TRANS-{k3}-001-{n:03d}-{x}-WORKING" for _, x in B.LANG.values()})
    if eigene:   # Mt 6, Mk 3, Lk 11: Das Kapitel liegt in mehreren veröffentlichten Datensätzen; buch_text.py kennt nur ganze Kapitel
        raise SystemExit(f"{code} {kap}: liegt in mehreren Datensätzen ({', '.join(x.removeprefix('TRANS-') for x in eigene)}); docs/UEBERSETZEN.md, «Frühe Bücher überführen»")
    for lang, (_, kurz) in B.LANG.items():
        rec = B.lies(D / f"translations/TRANS-{k3}-001-{n:03d}-{kurz}-WORKING.json")
        zu = {}
        for e in B.lies(D / f"alignments/ALIGN-{k3}-001-{n:03d}-{kurz}-001.json")["alignments"]:
            zu.setdefault(e["reference"], []).append(e)
        d = {"ueberfuehrt": datetime.date.today().isoformat(), "verse": {}}
        for r, t in rec["text_by_reference"].items():
            m, w = vers(r, t, zu.get(r, []), alte)
            if not m:
                fehler.append(w)
                continue
            d["verse"][r.split(".")[2]] = m
            woher[lang, w] = woher.get((lang, w), 0) + 1
        ohne = lambda e: {"v": int(e["reference"].split(".")[2]), **{k: v for k, v in e.items() if k != "reference"}}
        d["entscheide"] = [ohne(e) for e in rec.get("decisions", [])]
        if rec.get("disputed_unchanged"):
            d["strittig_ohne_wirkung"] = rec["disputed_unchanged"]
        if rec.get("alternatives"):
            d["lesarten"] = [ohne(e) for e in rec["alternatives"]]
        d["hinweise"] = list(rec.get("translation_notes", []))
        grund = {"SRC-SBLGNT-2010", "SRC-MACULA-GREEK", "SRC-SBLGNT-APPARATUS", "SRC-WLC", "SRC-MACULA-HEBREW", "SRC-UBS-HOTTP"}
        quellen = sorted(set((rec.get("version") or {}).get("sources") or []) - grund)
        if quellen:
            d["quellen"] = quellen
        daten[lang] = d
    ganz = f"TU-{k3}-001-{n:03d}"
    loc = lambda uid: B.lies(D / f"localizations/gsw-u-sd-chzh/{uid}.json")["fields"]["title"]
    tu = B.lies(D / f"text-units/{ganz}.json")
    kopf = {"titel_de": tu["title"], "titel_gsw": loc(ganz), "art": tu["kind"], "abschnitte": []}
    extra = (tu.get("segmentation_note_de") or "").removeprefix(B.SEG).strip()
    if extra:
        kopf["gliederung_de"] = extra
    teile = [B.lies(D / f"text-units/{x}.json") for x in tu.get("parts", [])] or [tu]
    for t in teile:
        a, z = (int(x.split(".")[2]) for x in (t["range"].split("-") * 2)[:2])
        kopf["abschnitte"].append({"von": a, "bis": z, "art": t["kind"], "titel_de": t["title"], "titel_gsw": loc(t["id"])})
    fremd = {p.stem for p in (D / "text-units").glob(f"TU-{k3}-*.json")} - {ganz, *(t["id"] for t in teile)}
    if fremd:
        fehler.append(f"{code} {kap}: Texteinheiten ausserhalb der Gliederung: {', '.join(sorted(fremd))}")
    return kopf, daten


def nachweis(code, kap, kopf, daten):
    """Dieselben Funktionen wie beim Schreiben, verglichen mit dem Bestand. -> ({Was: Zahl} je Sprache, Abweichungen, offene Prüfungen)"""
    n, zahl, ab, offen = B.buch(code)["verse"][kap - 1], {}, [], []
    for lang, (_, kurz) in B.LANG.items():
        rec = B.lies(D / f"translations/TRANS-{code}-{kap:03d}-001-{n:03d}-{kurz}-WORKING.json")
        ali = B.lies(D / f"alignments/ALIGN-{code}-{kap:03d}-001-{n:03d}-{kurz}-001.json")["alignments"]
        _, texte, zu = B.verse_zuordnen(code, kap, lang, daten[lang], offen)
        dec, _ = B.entscheide(code, kap, lang, daten[lang], texte, offen)
        alt = B.andere_lesarten(code, kap, lang, daten[lang], texte, offen)
        offen += [f"{x} ({lang})" for x in B.versbestand.pruefe(code, texte)]
        for was, neu, ist_ in (("Lesetext", texte, rec["text_by_reference"]), ("Wortzuordnung", soll_alle(zu), soll_alle(ali)),
                               ("Entscheide", dec, rec.get("decisions", [])), ("Lesarten", alt, rec.get("alternatives", []))):
            zahl[lang, was] = len(ist_)
            if neu != ist_:
                ab.append(f"{code} {kap} {lang}: {was} weicht ab")
    B.mundart(code, kap, kopf, daten["gsw"], {r: t for r, t in B.verse_zuordnen(code, kap, "gsw", daten["gsw"], [])[1].items()}, offen)
    return zahl, ab, offen


def soll_alle(eintraege):
    return sorted((e["reference"], tuple(e["source_tokens"]), e["source"], e["target"] or "", e["kind"], e.get("note") or "") for e in eintraege)


def teile_je_kapitel(code, ordner):
    """Kernanalysen und Zusammenfassungen: aus einer Datei je Buch wird eine je Kapitel, dazu die Buchebene."""
    alt = AUTOR / ordner / f"{code}.json"
    if not alt.exists():
        return {}
    out = {}
    for e in B.lies(alt):
        m = re.match(rf"{code}-(\d{{3}})", (e.get("suffix") or e["core"]).removeprefix("CORE-"))
        out.setdefault(f"{code}-{m[1]}" if m else code, []).append(e)
    return {AUTOR / ordner / f"{k}.json": v for k, v in out.items()}


def main(args):
    schreibe = "--schreibe" in args
    args = [a for a in args if a != "--schreibe"]
    if len(args) != 1 or args[0].startswith("-"):
        raise SystemExit(__doc__)
    code = args[0].upper()
    ziel = AUTOR / "texte_daten" / code
    if ziel.exists():
        raise SystemExit(f"{ziel.relative_to(ROOT)} gibt es schon; dieses Buch ist überführt")
    alte, fehler, woher, dateien, offen, summe, alle = alte_auszeichnungen(code), [], {}, {}, [], {}, {}
    for kap in range(1, len(B.buch(code)["verse"]) + 1):
        alle[kap] = kapitel(code, kap, alte, fehler, woher)
    for kap, (kopf, daten) in alle.items():
        if any(len(d["verse"]) < 1 for d in daten.values()):
            continue
        zahl, ab, o = nachweis(code, kap, kopf, daten)
        fehler += ab
        offen += o
        for k, v in zahl.items():
            summe[k] = summe.get(k, 0) + v
    # Hinweise, die bei jedem Kapitel gleich stehen, sind Grundsätze des Buchs
    G = {"datum": B.lies(next(iter(sorted((D / "translations").glob(f"TRANS-{code}-001-*-DE-WORKING.json")))))["knowledge"]["asserted_at"]}
    for lang in B.LANG:
        H = [d[lang]["hinweise"] for _, d in alle.values()]
        gemein = [h for h in H[0] if all(h in x for x in H)]
        G[f"grundsaetze_{lang}"] = gemein
        for _, d in alle.values():
            d[lang]["hinweise"] = [h for h in d[lang]["hinweise"] if h not in gemein]
            if not d[lang]["hinweise"]:
                del d[lang]["hinweise"]
    dateien[ziel / "buch.json"] = {**G, "begriffe": []}
    for kap, (kopf, daten) in alle.items():
        dateien[ziel / f"{kap:03d}.json"] = kopf
        for lang, d in daten.items():
            dateien[ziel / f"{kap:03d}.{lang}.json"] = d
    for ordner in ("kernanalysen_daten", "zusammenfassungen_daten"):
        if len(t := teile_je_kapitel(code, ordner)) > 1:
            dateien.update(t)
    for (lang, was), n in summe.items():
        print(f"{code} {lang} {was}: {n} verglichen" + ("" if not any(f" {lang}: {was} " in f for f in fehler) else ", ABWEICHUNG"))
    print("Auszeichnung: " + ", ".join(f"{lang} {n} Verse {w}" for (lang, w), n in sorted(woher.items())))
    for f in fehler:
        print("FEHLER:", f)
    for o in offen:
        print("offen (vor dem ersten Schreiben beheben):", o)
    if fehler:
        raise SystemExit(1)
    if schreibe:
        ziel.mkdir(parents=True)
        for p, inhalt in dateien.items():
            p.write_text(json.dumps(inhalt, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"PASS: {code} – Zeichen für Zeichen gleich wie der Bestand; {len(dateien)} Dateien " + ("geschrieben" if schreibe else "möglich (--schreibe)"))


if __name__ == "__main__":
    main(sys.argv[1:])
