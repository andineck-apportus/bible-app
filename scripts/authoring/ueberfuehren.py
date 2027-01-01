#!/usr/bin/env python3
"""Überführt ein früh übersetztes Buch aus dem Bestand (data/) nach texte_daten/<BUCH>/, damit buch_text.py und auftrag.py es wie die
neuen Bücher behandeln (docs/UEBERSETZEN.md, «Frühe Bücher überführen»). Betrifft Mt, Mk, Lk, Joh, Phil, Tit, 1.–3. Joh, Rut, Jona, Obd.

    python3 scripts/authoring/ueberfuehren.py PHP              # nur nachweisen, schreibt nichts
    python3 scripts/authoring/ueberfuehren.py PHP --schreibe   # Eingabedateien anlegen

Massgebend ist der Bestand, nicht das alte Werkzeug (<buch>_text.py): Spätere Angleichungen stehen zum Teil nur dort. Aus Lesetext und
Wortzuordnung entsteht je Vers wieder die Auszeichnung «Wort{3}». Hat das alte Werkzeug denselben Vers, wird seine Auszeichnung übernommen,
weil sie bei mehrfachen Wörtern («und … und») sagt, welches gemeint ist; sonst entscheidet die Reihenfolge im Urtext.
Nachweis: Aus den neuen Dateien entstehen mit buch_text.py Zeichen für Zeichen derselbe Text, dieselbe Zuordnung, dieselben Entscheide und Lesarten,
in Datensätzen mit denselben IDs (Mt 6, Mk 3 und Lk 11 sind in mehreren Teilen veröffentlicht). Ein Trockenlauf von buch_text.py zeigt dazu als
«ändert sich beim Schreiben» jedes Feld, das im Bestand anders steht.
Geschrieben wird nur in scripts/authoring/, nie in data/. Was buch_text.py strenger prüft als die alten Werkzeuge, steht am Schluss als «offen»
und ist zu beheben, bevor das Buch das erste Mal geschrieben wird.
"""
import datetime
import functools
import importlib
import json
import os
import re
import sys

import _lib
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


SPRACHE = {"de-CH": "de", "gsw-u-sd-chzh": "gsw"}


@functools.lru_cache(maxsize=None)
def bestand(code):
    """-> ({(Kapitel, Sprache): [Übersetzungen nach Versen]}, {Übersetzung: [Wortzuordnungen]}); ohne Einzelfassungen wie Mk 3,29 (Feld «text»)"""
    trans, ali, zahl = {}, {}, lambda r: [int(x.split(".")[2]) for x in (r["reference"].split("-") * 2)[:2]]
    for p in sorted((D / "translations").glob(f"TRANS-{code}-*-WORKING.json")):
        rec = B.lies(p)
        if "text_by_reference" in rec:
            trans.setdefault((int(rec["reference"].split(".")[1]), SPRACHE[rec["language"]]), []).append((*zahl(rec), rec))
    for p in sorted((D / "alignments").glob(f"ALIGN-{code}-*.json")):
        rec = B.lies(p)
        if rec.get("target_translation"):
            ali.setdefault(rec["target_translation"], []).append((*zahl(rec), rec))
    ordne = lambda x: sorted(x, key=lambda t: t[:2])
    return {k: ordne(v) for k, v in trans.items()}, {k: ordne(v) for k, v in ali.items()}


def aufteilung(code, kap, lang):
    """Angabe «datensaetze» für <KKK>.json oder None, wenn das Kapitel wie üblich aus einem Datensatz besteht."""
    trans, ali = bestand(code)
    teile, out = trans[kap, lang], []
    for a, z, rec in teile:
        t = {"von": a, "bis": z}
        zu = [{"id": r["id"], "von": x, "bis": y, **({"felder": f} if (f := {k: r[k] for k in ("tags", "incorporates") if k in r and r[k] != [B.buch(code)["tag"]]}) else {})} for x, y, r in ali.get(rec["id"], [])]
        if zu != [{"id": rec["id"].replace("TRANS-", "ALIGN-", 1).replace("-WORKING", "-001"), "von": a, "bis": z}]:
            t["zuordnungen"] = zu
        felder = {k: rec[k] for k in ("tags", "control_translation", "incorporates") if k in rec}
        ueblich = {"tags": [B.buch(code)["tag"]], "control_translation": rec["id"].replace("-GSW-ZH-", "-DE-")}
        if any(x.split(":")[0] not in B.lesarten(code) for x in rec.get("follows_readings", [])):   # von Hand erfasste Lesarten (Mk 3,29)
            felder["follows_readings"] = rec["follows_readings"]
        if felder := {k: v for k, v in felder.items() if v != ueblich.get(k)}:
            t["felder"] = felder
        out.append(t)
    return None if out == [{"von": 1, "bis": B.buch(code)["verse"][kap - 1]}] else out


def kapitel(code, kap, alte, fehler, woher):
    n, k3, daten = B.buch(code)["verse"][kap - 1], f"{code}-{kap:03d}", {}
    trans, ali = bestand(code)
    teilung = {lang: t for lang in B.LANG if (t := aufteilung(code, kap, lang))}
    for lang in B.LANG:
        zu, recs = {}, [rec for *_, rec in trans[kap, lang]]
        for rec in recs:
            for *_, a in ali.get(rec["id"], []):
                for e in a["alignments"]:
                    zu.setdefault(e["reference"], []).append(e)
        d = {"ueberfuehrt": datetime.date.today().isoformat(), "verse": {}}
        for r, t in ((r, t) for rec in recs for r, t in rec["text_by_reference"].items()):
            m, w = vers(r, t, zu[r], alte) if r in zu else (t, "ohne Wortzuordnung im Bestand")
            if not m:
                fehler.append(w)
                continue
            d["verse"][r.split(".")[2]] = m
            woher[lang, w] = woher.get((lang, w), 0) + 1
        ohne = lambda e: {"v": int(e["reference"].split(".")[2]), **{k: v for k, v in e.items() if k != "reference"}}
        nr = lambda e: [int(x.rsplit("-", 1)[1]) for x in e["source_tokens"]]
        wort = {t["id"]: t["word"] for w in B.urtext(code, kap)[1].values() for t in w.values()}
        anders = lambda e: {"source": e["source"]} if e["source"] != " ".join(wort[x] for x in e["source_tokens"]) else {}
        if notizen := [{"v": int(r.split(".")[2]), "woerter": nr(e), "note": e["note"], **anders(e)} for r in zu for e in zu[r] if e["target"] is not None and e.get("note")]:
            d["wortnotizen"] = notizen
        d["entscheide"] = [ohne(e) for rec in recs for e in rec.get("decisions", [])]
        if strittig := [x for rec in recs for x in rec.get("disputed_unchanged", [])]:
            d["strittig_ohne_wirkung"] = strittig
        if lesarten := [ohne(e) for rec in recs for e in rec.get("alternatives", [])]:
            d["lesarten"] = lesarten
        if len(recs) == 1:
            d["hinweise"] = list(recs[0].get("translation_notes", []))
        else:
            d["hinweise_je_teil"] = {str(a): list(rec.get("translation_notes", [])) for a, _, rec in trans[kap, lang]}
        grund = {"SRC-SBLGNT-2010", "SRC-MACULA-GREEK", "SRC-SBLGNT-APPARATUS", "SRC-WLC", "SRC-MACULA-HEBREW", "SRC-UBS-HOTTP"}
        quellen = sorted({x for rec in recs for x in (rec.get("version") or {}).get("sources") or []} - grund)
        if quellen:
            d["quellen"] = quellen
        daten[lang] = d
    ganz = f"TU-{k3}-001-{n:03d}"
    loc = lambda uid: B.lies(D / f"localizations/gsw-u-sd-chzh/{uid}.json")["fields"]["title"]
    alle = {r["id"]: r for r in map(B.lies, sorted((D / "text-units").glob(f"TU-{k3}-*.json")))}
    vz = lambda t: [int(x.split(".")[2]) for x in (t["range"].split("-") * 2)[:2]]

    def angaben(t):
        """Kopfangaben einer Einheit, samt dem, was vom Üblichen abweicht."""
        satz, out = t.get("segmentation_note_de") or B.SEG, {"art": t["kind"], "titel_de": t["title"], "titel_gsw": loc(t["id"])}
        if satz.startswith(B.SEG):
            out |= {"gliederung_de": satz.removeprefix(B.SEG).strip()} if satz != B.SEG else {}
        else:
            out["gliederung_ganz_de"] = satz
        if t.get("parts") and t["id"] != ganz:
            out |= {"zusammenfassung_de": t["summary_de"], "zusammenfassung_gsw": B.lies(D / f"localizations/gsw-u-sd-chzh/{t['id']}.json")["fields"]["summary_de"]}
        return out | ({"tags": t["tags"]} if t["tags"] != [B.buch(code)["tag"]] else {})

    kopf = {**angaben(alle[ganz])} if ganz in alle else {"titel_de": "", "titel_gsw": "", "ohne_ganzes": True}
    # Was Teile hat und nicht das ganze Kapitel ist, ist eine Gruppe; was keine hat, ein Abschnitt
    mit_ort = lambda ts: [{"von": vz(t)[0], "bis": vz(t)[1], **angaben(t)} for t in sorted(ts, key=vz)]
    if gruppen := mit_ort(t for t in alle.values() if t.get("parts") and t["id"] != ganz):
        kopf["gruppen"] = gruppen
    kopf["abschnitte"] = mit_ort(t for t in alle.values() if not t.get("parts"))
    if teilung:
        kopf["datensaetze"] = teilung
    gibt = {x[0]: x[6] for x in B.einheiten(code, kap, kopf, B.abschnitte(code, kap, kopf, fehler), fehler)}
    if gibt != {i: t.get("parts", []) for i, t in alle.items()}:
        fehler.append(f"{code} {kap}: Texteinheiten ausserhalb der Gliederung oder mit anderen Teilen: {', '.join(sorted(i for i in set(gibt) | set(alle) if gibt.get(i) != (alle.get(i) or {}).get('parts', [])))}")
    return kopf, daten


def nachweis(code, kap, kopf, daten):
    """Dieselben Funktionen wie beim Schreiben, verglichen mit dem Bestand. -> ({Was: Zahl} je Sprache, Abweichungen, offene Prüfungen)"""
    (trans, ali), zahl, ab, offen = bestand(code), {}, [], []
    je = {"daten": daten, "entscheide": {}, "lesarten": {}, "abschnitte": B.abschnitte(code, kap, kopf, offen)}
    for lang in B.LANG:
        recs = [rec for *_, rec in trans[kap, lang]]
        zus = lambda feld: [e for rec in recs for e in rec.get(feld, [])]
        je[lang] = _, texte, zu = B.verse_zuordnen(code, kap, lang, daten[lang], offen, B.ohne_zuordnung(code, kap, kopf, lang, daten[lang], offen))
        je["entscheide"][lang] = dec, _ = B.entscheide(code, kap, lang, daten[lang], texte, offen)
        je["lesarten"][lang] = alt = B.andere_lesarten(code, kap, lang, daten[lang], texte, offen)
        offen += [f"{x} ({lang})" for x in B.versbestand.pruefe(code, texte)]
        for was, neu, ist_ in (("Lesetext", texte, {r: t for rec in recs for r, t in rec["text_by_reference"].items()}),
                               ("Wortzuordnung", soll_alle(zu), soll_alle(e for rec in recs for *_, a in ali.get(rec["id"], []) for e in a["alignments"])),
                               ("Entscheide", dec, zus("decisions")), ("Lesarten", alt, zus("alternatives")),
                               ("IDs", sorted(x for t in B.datensaetze(code, kap, kopf, lang) for x in (t["id"], *(z["id"] for z in t["zuordnungen"]))),
                                sorted(x for rec in recs for x in (rec["id"], *(a["id"] for *_, a in ali.get(rec["id"], [])))))):
            zahl[lang, was] = len(ist_)
            if neu != ist_:
                ab.append(f"{code} {kap} {lang}: {was} weicht ab")
    B.mundart(code, kap, kopf, daten["gsw"], je["gsw"][1], offen)
    return zahl, ab, offen, je


def trockenlauf(code, kap, kopf, je, G):
    """buch_text.py schreiben lassen, ohne zu schreiben. -> [«ID: Felder», die danach anders wären als im Bestand]"""
    out, vorher = [], (B.write, _lib.write, B.verwaiste, dict(os.environ))

    def merke(pfad, rec, *_):
        alt = B.lies(pfad) if pfad.exists() else {}
        wert = lambda r, k: sorted(r.get(k) or []) if k == "follows_readings" else r.get(k) or None   # Reihenfolge und leere Felder zählen nicht
        anders = sorted(k for k in {*alt, *rec} - B.VORLAGE if wert(alt, k) != wert(rec, k) and not (k == "segmentation_note_de" and k not in alt))
        lesarten = sorted(set(rec.get("follows_readings") or []) ^ set(alt.get("follows_readings") or [])) if "follows_readings" in anders else []
        if anders or not alt:
            out.append(f"{rec['id']}: " + (", ".join(anders) if alt else "neu") + (f" ({', '.join(lesarten)})" if lesarten else ""))
        return 0
    B.write = _lib.write = merke
    B.verwaiste = lambda *_: 0
    try:
        B.schreibe(code, kap, B.buch(code), G, kopf, je)
    finally:
        B.write, _lib.write, B.verwaiste = vorher[:3]
        os.environ.clear()
        os.environ.update(vorher[3])
    return out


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
    je = {}
    for kap, (kopf, daten) in alle.items():
        if any(len(d["verse"]) < 1 for d in daten.values()):
            continue
        zahl, ab, o, je[kap] = nachweis(code, kap, kopf, daten)
        fehler += ab
        offen += o
        for k, v in zahl.items():
            summe[k] = summe.get(k, 0) + v
    # Hinweise, die bei jedem Kapitel gleich stehen, sind Grundsätze des Buchs
    G = {"datum": B.lies(next(iter(sorted((D / "translations").glob(f"TRANS-{code}-001-*-DE-WORKING.json")))))["knowledge"]["asserted_at"]}
    for lang in B.LANG:
        H = [h for _, d in alle.values() for h in ([d[lang]["hinweise"]] if "hinweise" in d[lang] else d[lang]["hinweise_je_teil"].values())]
        gemein = [h for h in H[0] if all(h in x for x in H)]
        while any(x[:len(gemein)] != gemein for x in H):   # sie stehen voran; die Reihenfolge der übrigen bleibt
            gemein.pop()
        G[f"grundsaetze_{lang}"] = gemein
        for x in H:
            del x[:len(gemein)]
        for _, d in alle.values():
            for feld in ("hinweise", "hinweise_je_teil"):
                if feld in d[lang] and not any(d[lang][feld].values() if feld == "hinweise_je_teil" else d[lang][feld]):
                    del d[lang][feld]
    aendert = [x for kap, (kopf, _) in alle.items() if kap in je for x in trockenlauf(code, kap, kopf, je[kap], G)]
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
    for a in aendert:
        print("ändert sich beim Schreiben:", a)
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
