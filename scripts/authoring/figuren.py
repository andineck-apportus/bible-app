#!/usr/bin/env python3
"""Autorenwerkzeug: Menschen, Gruppen, Wesen und Orte (Typ figure) mit Mundart, aus scripts/authoring/figuren_daten/*.txt.

    python3 scripts/authoring/figuren.py [--check]

Neu seit 2026-12-28 für alles, was beim Übersetzen dazukommt. Die Einträge des früheren Bildlexikons (scripts aus archive/) bleiben
unberührt. Je Eintrag drei Zeilen:

    @KENNUNG|art|Deutsch|Englisch|Züritüütsch|merkmale
    d Wer oder was es ist, mit Bibelstellen als Marke [[GEN.3.20]]
    z dasselbe auf Züritüütsch, mit denselben Marken

«=» bei Englisch oder Züritüütsch: gleich wie Deutsch. art: person, group, being (Engel, Tiere, Gestalten einer Vision, Götter der
Völker, Personifikationen wie Frau Weisheit), place, object. Merkmale «schlüssel=wert», mit «;» getrennt:

    p=   Kennung in app/lesefluss/welt/personen.txt (dort stehen Familie, Zeit und Ort); fehlt sie, gelten g, e, r, o, v, m, pa
    g=   m oder w, bei Menschen Pflicht; Gruppen nur aus Frauen w, sonst leer   e=  Epoche (app/lesefluss/welt/epochen.json), Pflicht. Nennt die Bibel keine, steht dort der Grund:
         -offen (nicht genannt), -viele (mehrere Zeiten), -kuenftig (angekündigt), -bild (Gedicht, Beispiel, Traum, Vision), -ewig (Gott, Engel, Götter); Regel in docs/DATENMODELL.md
    r=   erste Stelle        o=  Ort nach OpenBible.info        v= Vater   m= Mutter   pa= Partner (Kennungen aus personen.txt)
    k=   wo er vorkommt: Kennungen nach STEPBible (H2332, G1216@ACT.19.24) oder Verse (GEN.3.1-GEN.3.5), siehe scripts/eigennamen.py
    ort= Orte nach OpenBible.info (app/lesefluss/welt/ortsdaten.json), bei Gleichnamigen mit #n; daraus kommen Lage und Stellen
    b=   weitere Verse, in denen der Ort Schauplatz ist             x=  nicht zu verwechseln mit (Kennungen anderer Einträge)

Wer einen Eintrag bekommt, steht in docs/DATENMODELL.md (Abschnitt figure). Geprüft werden Marken, Mundart (scripts/mundart.py und
lukas_einheitlich.pruefe_mundart), Zitate wörtlich (scripts/zitate.py), Kennungen und dass jeder Eintrag im übersetzten Text vorkommt.
"""
import collections
import datetime
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/authoring")]
import _lib  # noqa: E402
import eigennamen  # noqa: E402
import lukas_einheitlich  # noqa: E402
import ot_books  # noqa: E402
import refs  # noqa: E402
import zitate  # noqa: E402

D, SRC = ROOT / "data", ROOT / "scripts/authoring/figuren_daten"
HEUTE = os.environ.get("BIBLE_REVISION_DATE") or datetime.date.today().isoformat()
ARTEN = {"person": "people", "group": "people", "being": "people", "place": "place", "object": "thing"}
TAG = {b: t[4:] for b, t in ot_books.TAGS.items()} | dict(zip("MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE JUD REV".split(),
               "MATTHEW MARK LUKE JOHN ACTS ROMANS 1-CORINTHIANS 2-CORINTHIANS GALATIANS EPHESIANS PHILIPPIANS "
               "COLOSSIANS 1-THESSALONIANS 2-THESSALONIANS 1-TIMOTHY 2-TIMOTHY TITUS PHILEMON HEBREWS JAMES 1-PETER 2-PETER JUDE REVELATION".split()))
MARKE = re.compile(r"\[\[([^\]]+)\]\]")


def eintraege():
    """Alle Einträge der Quelldateien in Reihenfolge."""
    for f in sorted(SRC.glob("*.txt")):
        e = None
        for nr, z in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not z or z[0] == "#":
                continue
            wo = f"{f.name}:{nr}"
            if z[0] == "@":
                kennung, art, de, en, gsw, merkmale = z[1:].split("|")
                assert art in ARTEN, f"{wo}: Art {art}"
                m = dict(x.split("=", 1) for x in merkmale.split(";") if x)
                assert set(m) <= {"p", "g", "e", "r", "o", "v", "m", "pa", "k", "ort", "b", "x"}, f"{wo}: {set(m)}"
                e = {"id": kennung, "kind": art, "de": de, "en": de if en == "=" else en, "gsw": de if gsw == "=" else gsw, "m": m, "wo": wo}
                yield e
            else:
                assert e and z[:2] in ("d ", "z ") and z[0] not in e, f"{wo}: {z[:40]}"
                e[z[0]] = z[2:].strip()


def liste(m, k):
    return [x for x in m.get(k, "").split(",") if x]


def angelegt(pfad):
    """Tag, an dem der Eintrag entstanden ist; ein neuer entsteht heute."""
    return json.loads(pfad.read_text(encoding="utf-8"))["knowledge"]["asserted_at"] if pfad.exists() else HEUTE


def uebersetzt():
    """Verse mit hochdeutscher Arbeitsübersetzung."""
    out = set()
    for p in (D / "translations").glob("TRANS-*-DE-WORKING.json"):
        out |= set(json.loads(p.read_text(encoding="utf-8")).get("text_by_reference", {}))
    return out


def main(argv):
    fehler, E = [], list(eintraege())
    orte = json.loads((ROOT / "app/lesefluss/welt/ortsdaten.json").read_text(encoding="utf-8"))
    nach, im_vers = collections.defaultdict(list), collections.defaultdict(set)
    for i, o in enumerate(orte["orte"]):
        nach[o[0]].append(i)
    for bc, L in orte["verse"].items():
        for v, i in L:
            im_vers[i].add(f"{bc}.{v}")
    zug = json.loads((ROOT / "app/lesefluss/welt/epochen.json").read_text(encoding="utf-8"))
    epochen = {e["id"] for t in ("folge", "epochen") for e in zug[t]} | {"-" + e["id"] for e in zug["ohne_zeit"]}
    personen = {z.split("|")[0] for z in (ROOT / "app/lesefluss/welt/personen.txt").read_text(encoding="utf-8").splitlines() if z and z[0] not in "#@"}
    text = uebersetzt()
    eigen = {e["id"] for e in E}
    fremd = {p.stem[4:] for p in (D / "figures").glob("FIG-*.json") if "mentions" not in (r := json.loads(p.read_text(encoding="utf-8"))) and "geo" not in r}
    if d := [k for k, n in collections.Counter(e["id"] for e in E).items() if n > 1] + sorted(eigen & fremd):
        fehler.append(f"doppelte Kennung: {d}")
    Z = eigennamen.Zuordnung()
    for e in E:
        k = liste(e["m"], "k")
        e["codes"], e["refs"] = [x for x in k if eigennamen.CODE.fullmatch(x)], [x for x in k if eigennamen.STELLE.fullmatch(x)]
        if len(k) != len(e["codes"]) + len(e["refs"]):
            fehler.append(f"{e['wo']}: k= {set(k) - set(e['codes']) - set(e['refs'])}")
        Z.merke(e["id"], e["codes"], e["refs"] + liste(e["m"], "b"))
    vorkommen = collections.defaultdict(list)
    for b in TAG:
        for ref, ids in Z.je_vers(b).items():
            if ref in text:
                for i in ids:
                    vorkommen[i].append(ref)
    schichten = zitate.Layers({p.name: json.loads(p.read_text(encoding="utf-8")) for p in (D / "translations").glob("TRANS-*-WORKING.json")})
    da = {r.rsplit(".", 1)[0] for r in text}
    benutzt = {k.split("@")[0] for b in TAG for L in eigennamen.woerter(b).values() for k in L}
    neu = 0
    for e in E:
        wo, m, fid = f"{e['wo']} {e['id']}", e["m"], f"FIG-{e['id']}"
        if not e.get("d") or not e.get("z"):
            fehler.append(f"{wo}: Text fehlt")
            continue
        if MARKE.findall(e["d"]) != MARKE.findall(e["z"]) and sorted(MARKE.findall(e["d"])) != sorted(MARKE.findall(e["z"])):
            fehler.append(f"{wo}: Marken in Hochdeutsch und Züritüütsch verschieden")
        for r in MARKE.findall(e["d"]) + e["refs"] + liste(m, "b") + ([m["r"]] if "r" in m else []):
            try:
                refs.parse(r)
            except ValueError as x:
                fehler.append(f"{wo}: {x}")
            if (a := {x for x in r.split("-") if x.rsplit(".", 1)[0] in da} - text):   # Kapitel, die noch nicht übersetzt sind, zählen nicht
                fehler.append(f"{wo}: {sorted(a)} ist nicht übersetzt")
        for k in e["codes"]:
            if k.split("@")[0] not in benutzt:
                fehler.append(f"{wo}: Kennung {k} kommt im Urtext der übersetzten Bücher nicht vor")
        try:
            lukas_einheitlich.pruefe_mundart([e["z"], e["gsw"]], wo)
        except SystemExit as x:
            fehler.append(str(x).removesuffix(" (scripts/mundart.py, scripts/authoring/lukas_einheitlich.py)"))
        for t, sprache in (("d", "de"), ("z", "gsw")):   # Zitate stehen so in der Übersetzung (innere Anführung für Ausdrücke wie ‹Israel›)
            fehler += [f"{wo}: Zitat «{q}» ({sprache}) {art}" for _, q, art in zitate.check({t: e[t]}, sprache, schichten)]
        for x in liste(m, "x"):
            if x not in eigen | fremd:
                fehler.append(f"{wo}: x={x} gibt es nicht")
        geo = []
        for o in liste(m, "ort"):
            name, _, nr = o.partition("#")
            if name not in nach or not nr and len(nach[name]) > 1:
                fehler.append(f"{wo}: Ort {o}: {len(nach.get(name, []))} mit diesem Namen")
            else:
                geo.append(o)
                vorkommen[e["id"]] += [r for r in im_vers[nach[name][int(nr or 0)]] if r in text]
        if e["kind"] in ("place", "object"):
            welt = None
        elif "p" in m and m["p"] in personen:
            welt = {"person": m["p"]}
        else:
            if e["kind"] != "person" and m.get("g") == "m":
                fehler.append(f"{wo}: g=m gilt nur für einzelne Menschen; Gruppen haben kein g, Gruppen nur aus Frauen g=w")
            if e["kind"] == "person" and not m.get("g"):
                fehler.append(f"{wo}: g=m oder g=w fehlt (die App zeigt bei jedem Menschen ein Zeichen); Personifikationen sind being")
            if m.get("e") not in epochen:
                fehler.append(f"{wo}: e= fehlt oder ist unbekannt: eine Epoche oder der Grund, warum es keine gibt ({', '.join(sorted(x for x in epochen if x[0] == '-'))})")
            if m.get("g", "") not in ("", "m", "w") or "r" not in m or m.get("o") and m["o"] not in nach:
                fehler.append(f"{wo}: Merkmale {m}")
            welt = {"person": m.get("p") or e["id"].lower(), "gender": m.get("g", ""), "epoch": "" if m.get("e", "-")[0] == "-" else m["e"], "reference": m.get("r", "")}
            if not welt["epoch"]:
                welt["undated"] = m.get("e", "")[1:]
            welt |= {n: liste(m, k) if k == "pa" else m[k] for k, n in (("o", "place"), ("v", "father"), ("m", "mother"), ("pa", "partner")) if k in m}
        L = sorted(set(vorkommen[e["id"]]), key=lambda r: (list(TAG).index(r.split(".")[0]) if r.split(".")[0] in TAG else 99, *map(int, r.split(".")[1:])))
        if not L:
            fehler.append(f"{wo}: kommt in keinem übersetzten Vers vor")
            continue
        kapitel = collections.defaultdict(list)
        for r in L:
            kapitel[r.rsplit(".", 1)[0]].append(r)
        oft = sorted(kapitel, key=lambda c: -len(kapitel[c]))[:10]
        datum = angelegt(D / f"figures/{fid}.json")
        rec = {"id": fid, "type": "figure", "status": "draft", "tags": sorted({f"TAG-{TAG[c.split('.')[0]]}" for c in kapitel if c.split(".")[0] in TAG}),
               "kind": e["kind"], "names": {"de": e["de"], "en": e["en"]}, "identity_de": e["d"],
               "era": None if e["kind"] in ("place", "object") else "nt" if L[0].split(".")[0] not in ot_books.TAGS else "ot", "display_group": ARTEN[e["kind"]],
               "distinct_from": [f"FIG-{x}" for x in liste(m, "x")]}
        if welt:
            rec["world"] = welt
        if geo:
            rec["geo"] = geo
        if e["codes"] or e["refs"] or liste(m, "b"):
            rec["mentions"] = {"strong": e["codes"], "refs": e["refs"] + liste(m, "b")}
        rec |= {"appears_in": [f"[[{v[0]}-{v[-1]}]]" if len(v) > 1 else f"[[{v[0]}]]" for c, v in kapitel.items() if c in oft],
                "appears_in_note_de": "Aus den Eigennamen des Urtexts (STEPBible-Kennung), den Ortsdaten von OpenBible.info und den in mentions genannten Versen ermittelt "
                f"(scripts/authoring/figuren.py); je Kapitel von der ersten bis zur letzten Fundstelle, höchstens 10 Kapitel. Fundstellen in den übersetzten Büchern: {len(L)} Verse in {len(kapitel)} Kapiteln.",
                "authorship_de": f"KI-Entwurf (Claude) vom {datum} im Auftrag von Andi Neck; keine fachliche Prüfung.",
                "knowledge": {"asserted_at": datum, "supersedes": None}}
        e["rec"] = rec
    if fehler:
        print(*fehler, sep="\n")
        raise SystemExit(f"FEHLER: {len(fehler)}")
    if "--check" in argv:   # stimmen die Datensätze mit den Quelldateien überein?
        def lies(pfad):
            return json.loads(pfad.read_text(encoding="utf-8")) if pfad.exists() else {}
        alt = [e["id"] for e in E if any(lies(D / f"figures/FIG-{e['id']}.json").get(k) != v for k, v in e["rec"].items() if k not in ("authorship_de", "knowledge"))
               or (lies(D / f"localizations/gsw-u-sd-chzh/FIG-{e['id']}.json").get("fields") or {}).get("identity_de") != e["z"]]
        if alt:
            raise SystemExit(f"FEHLER: {len(alt)} Datensätze sind nicht auf dem Stand der Quelldateien (figuren.py ohne --check ausführen): {', '.join(alt[:20])}")
    else:
        for e in E:
            rec = e["rec"]
            neu += bool(_lib.write(D / f"figures/{rec['id']}.json", rec))
            felder = {"names": {"gsw": e["gsw"]}, "identity_de": e["z"]}
            neu += bool(_lib.localize(rec["id"], rec, felder, "gsw-u-sd-chzh", "GSW-ZH", "CTX-CH-ZH-GSW-2026",
                                      f"KI-Entwurf (Claude) vom {rec['knowledge']['asserted_at']}; Züritüütsch nach docs/ZUERITUEUETSCH.md; Mundart noch nicht muttersprachlich geprüft.", rec["knowledge"]["asserted_at"]))
        alle = {f"FIG-{e['id']}" for e in E}
        weg = [p.stem for p in (D / "figures").glob("FIG-*.json") if p.stem not in alle and p.stem[4:] not in fremd]
        if weg:
            print("ohne Quelle, bitte entfernen:", weg)
    print(f"PASS: {len(E)} Einträge ({', '.join(f'{n} {k}' for k, n in collections.Counter(e['kind'] for e in E).items())}), {neu} Dateien geschrieben")


if __name__ == "__main__":
    main(sys.argv[1:])
