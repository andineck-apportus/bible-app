#!/usr/bin/env python3
"""Tests der Umrechnung hebräisch -> Navigationszählung (scripts/versification.py) mit den echten TVTMS-Daten
und synthetischem Text (nur Verszahlen und Wortanzahl; für die Teilung ein echtes Teilungswort)."""
import json
import re
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import refs  # noqa: E402
import versification as V  # noqa: E402


def text(book, counts, words=3, special=None):
    out = {f"{book}.{c}.{v}": [f"w{i}" for i in range(words)] for c, n in counts.items() for v in range(1, n + 1)}
    out.update(special or {})
    return out


def targets(book, verses):
    plan, empty = V.heb_to_kjv(book, verses)
    return plan, V.apply(book, verses, plan), empty


# Joel: hebräisch 4 Kapitel (20, 27, 5, 21) -> KJV 3 Kapitel (20, 32, 21)
plan, out, _ = targets("JOL", text("JOL", {1: 20, 2: 27, 3: 5, 4: 21}))
assert plan["JOL.3.1"][0][0] == "JOL.2.28" and plan["JOL.4.21"][0][0] == "JOL.3.21"
assert sorted({r.rsplit(".", 1)[0] for r in out}) == ["JOL.1", "JOL.2", "JOL.3"]
# Psalm 3: Überschrift als hebräischer Vers 1 -> vor KJV-Vers 1
plan, out, _ = targets("PSA", text("PSA", {3: 9}))
assert plan["PSA.3.1"][0][3] == "title" and plan["PSA.3.2"][0][0] == "PSA.3.1"
assert [s for s, _, _ in out["PSA.3.1"]][:4] == ["PSA.3.1"] * 3 + ["PSA.3.2"]
assert len(out) == 8
# Numeri 25,19 (hebräisch) wird an den Anfang von KJV 26,1 gestellt
counts = {c: 30 for c in range(1, 37)}
counts[25] = 19
plan, out, _ = targets("NUM", text("NUM", counts))
assert out["NUM.26.1"][0][0] == "NUM.25.19" and "NUM.25.19" not in out
# Jesaja 63,19b -> KJV 64,1 ab dem Teilungswort
counts = {c: 30 for c in range(1, 67)}
counts[63], counts[64] = 19, 11
special = {"ISA.63.19": ["a", "b", "לוּא", "c"]}
plan, out, _ = targets("ISA", text("ISA", counts, special=special))
assert [i for s, i, _ in out["ISA.64.1"] if s == "ISA.63.19"] == [2, 3]
assert [i for s, i, _ in out["ISA.63.19"]] == [0, 1]
# Nehemia 7,68 fehlt im hebräischen Text -> leerer Zielvers
counts = {c: 20 for c in range(1, 14)}
counts[7] = 72
plan, out, empty = targets("NEH", text("NEH", counts))
assert empty == ["NEH.7.68"] and "NEH.7.68" not in out and "NEH.7.73" in out
# Umrechnung ohne Text: gleiche Ziele wie mit Text, bekannte Stellen, jedes Ziel gibt es in der Navigation
nav = {b["code"]: b["verses_per_chapter"] for b in json.loads((V.ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))["books"]}
# Das Kürzel der App (erster alias der Navigation) ist dasselbe wie in scripts/refs.py: «Hiob», «Pred», «Hes» (docs/BIBELSTELLEN.md)
for b in json.loads((V.ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))["books"]:
    kuerzel = (b.get("alias") or [b["abbr"]])[0]
    assert kuerzel == refs.DISPLAY_DE[b["code"]].replace(" ", ""), (b["code"], kuerzel, refs.DISPLAY_DE[b["code"]])
karte = {b: V.hebrew_verse_map(b) for b in list(nav)[:39]}
for src, dst in {"GEN.32.1": "GEN.31.55", "EXO.7.26": "EXO.8.1", "NUM.17.1": "NUM.16.36", "1KI.5.1": "1KI.4.21", "JOL.3.1": "JOL.2.28", "MAL.3.19": "MAL.4.1",
                 "PSA.51.1": "PSA.51.1", "PSA.51.3": "PSA.51.1", "PSA.23.1": "PSA.23.1", "JON.2.1": "JON.1.17", "DAN.6.1": "DAN.5.31", "HOS.14.1": "HOS.13.16"}.items():
    b = src[:3]
    assert karte[b].get(src, [src]) == [dst], (src, karte[b].get(src))
assert karte["ISA"]["ISA.63.19"] == ["ISA.63.19", "ISA.64.1"]
for b, m in karte.items():
    for r in (r for z in m.values() for r in z):
        c, v = (int(x) for x in r.split(".")[1:])
        assert v <= nav[b][c - 1], r
for b, counts in {"JOL": {1: 20, 2: 27, 3: 5, 4: 21}, "MAL": {1: 14, 2: 17, 3: 24}, "JON": {1: 16, 2: 11, 3: 10, 4: 11}}.items():
    plan, _ = V.heb_to_kjv(b, text(b, counts, special={"MAL.3.22": ["w"] * 9} if b == "MAL" else None))   # TVTMS vergleicht dort Verslängen
    assert {s: [d for d, *_ in p] for s, p in plan.items() if [d for d, *_ in p] != [s]} == karte[b], b

# Zählung der alten Übersetzungen (scripts/zaehlung.py): bekannte Stellen, am Text bestimmt
import zaehlung as Z  # noqa: E402
for text, stellen in {
    "SWETE": {"GEN 1.1": "1.1", "PSA 9.22": "10.1", "PSA 10.1": "11.1", "PSA 22.1": "23.1", "PSA 50.3": "51.1", "PSA 113.1": "114.1",
              "PSA 113.9": "115.1", "PSA 114.1": "116.1", "PSA 147.1": "147.12", "PSA 151.1": "", "LEV 6.31": "7.1", "PRO 24.24": "30.1", "PRO 24.38": "24.23",
              "PRO 24.69": "31.1", "PRO 29.28": "31.10", "JER 25.15": "49.35", "JER 38.31": "31.31", "1KI 20.1": "21.1", "1KI 21.1": "20.1", "1KI 22.44": "22.43",
              "1KI 4.31": "3.1", "SNG 5.17": "6.1", "JOS 9.3": "8.30", "JOS 9.9": "9.3", "JOL 2.28": "2.28", "MAL 4.6": "4.4", "DAN-TH 3.24": "", "DAN-TH 3.91": "3.24",
              "DAN-TH 4.1": "4.4", "EST 10.1": "", "EST 10.1a": "10.1", "1KI 2.35a": "2.35"},
    "VULCLEM": {"PSA 9.22": "10.1", "PSA 15.10": "16.10 16.11", "PSA 22.1": "23.1", "PSA 113.1": "114.1", "PSA 113.9": "115.1", "PSA 135.26": "136.26", "DAN 3.24": "",
                "DAN 3.98": "4.1", "DAN 13.1": "", "EST 11.2": "", "MAT 5.4": "5.5", "MAT 17.20": "17.21", "JHN 3.16": "3.16", "NUM 30.4": "30.3"},
    "COPT-BO": {"PSA 22.1": "23.1", "PSA 22.0": "23.1", "PSA 13.4": "", "PSA 58.14": "59.17", "LEV 5.20": "6.1", "HAG 2.24": "2.23", "AMO 6.15": "6.14", "JHN 3.16": "3.16"},
    "COPT-SA": {"JER 38.31": "31.31", "MIC 5.1": "5.2", "DAN 4.17": "4.20", "PSA 151.1": ""},
    "PESH": {"JOL 3.1": "2.28", "PSA 51.3": "51.1", "2CH 10.21": "11.1", "2CH 10.25": "", "2CH 11.1": ""},
}.items():
    for stelle, ziel in stellen.items():
        b, v = stelle.split()
        ist = Z.navigation(text, b, v)
        assert ist == [f"{b[:3]}.{z}" for z in ziel.split()], (text, stelle, ist)
# Jede Zuordnung: Quellverse gibt es im Text, Ziele in der Navigation, Zahlen stimmen; der grösste Teil ist nach Regel oder gleich
for text in Z.TEXTE:
    karte = json.loads(Z.ablage(text).read_text(encoding="utf-8"))
    quelle = Z.lade(text)
    assert karte["counts"]["verses"] == sum(map(len, quelle.values())), text
    for b, e in karte["books"].items():
        da = {f"{int(c)}.{v}" for c, v in quelle[b]}
        assert {v for v in e["map"] if v[-1].isdigit()} <= da and all(set(e.get(k, [])) <= da for k in ("by_content", "by_hand", "uncertain")), (text, b)
        assert all(int(v) <= nav[b[:3]][int(c) - 1] for z in e["map"].values() for c, v in (r.split(".") for r in z)), (text, b)
        if b == "PSA" and text != "PESH":   # nach der Umrechnung liegt der Vers im richtigen Psalm: griechisch 11–112 = hebräisch + 1
            assert all(int(r.split(".")[1]) == int(v.split(".")[0]) + 1 for v in da if 10 <= int(v.split(".")[0]) <= 112 for r in Z.navigation(text, b, v)), text
    assert karte["counts"].get("uncertain", 0) <= karte["counts"]["verses"] * .005, text
# Griechische Zählung (SBLGNT) am importierten Text: geteilte und vorangestellte Verse, beibehaltene Folge in Phil 1,16–17
woerter = lambda b, c, v: [(t["word"], t.get("source_reference")) for t in json.loads((V.ROOT / f"data/tokens/SBLGNT-{b}-{c:03d}.json").read_text(encoding="utf-8"))["tokens"]
                           if t["reference"] == f"{b}.{c}.{v}"]
assert woerter("ACT", 19, 41)[:3] == [("καὶ", "ACT.19.40"), ("ταῦτα", "ACT.19.40"), ("εἰπὼν", "ACT.19.40")] and woerter("ACT", 19, 40)[-1] == ("ταύτης", None)
assert woerter("2CO", 13, 13)[0] == ("ἀσπάζονται", "2CO.13.12") and len(woerter("2CO", 13, 12)) == 5 and woerter("2CO", 13, 14)[1] == ("χάρις", "2CO.13.13")
assert woerter("REV", 13, 1)[1] == ("ἐστάθη", "REV.12.18") and woerter("REV", 13, 1)[8] == ("εἶδον", None)
assert "ἀγάπης" in [w for w, _ in woerter("PHP", 1, 16)] and all(Z.navigation(t, "PHP", "1.16") == ["PHP.1.16"] for t in ("VULCLEM", "COPT-BO", "COPT-SA-HORNER"))
# Jeder Urtextvers liegt in der Navigation; im Alten Testament fehlt keiner ausser Neh 7,68
import collections  # noqa: E402
da = collections.defaultdict(set)
for p in (V.ROOT / "data/tokens").glob("*-[0-9][0-9][0-9].json"):
    if p.name.startswith("TAGNT-"):   # aufgenommene Verse: nicht im Grundtext, eigene Prüfung weiter unten
        continue
    for t in json.loads(p.read_text(encoding="utf-8")).get("tokens") or []:
        da[t["reference"].split(".")[0]].add(t["reference"])
soll = {b: {f"{b}.{c}.{v}" for c, n in enumerate(k, 1) for v in range(1, n + 1)} for b, k in nav.items()}
assert set(da) == set(nav) and all(da[b] <= soll[b] for b in nav)
assert {r for b in list(nav)[:39] for r in soll[b] - da[b]} == {"NEH.7.68"}
fehlt_nt = sorted(r for b in list(nav)[39:] for r in soll[b] - da[b])
# Welche Verse im Lesetext stehen (docs/VERSBESTAND.md): betroffene Stellen des Neuen Testaments, ausgerechnet aus SBLGNT und CNTR
import versbestand as B  # noqa: E402
faelle = collections.defaultdict(list)
for b in list(nav)[39:]:
    for r, f in B.bestand(b).items():
        faelle[f].append(r)
bereich = lambda b, c, a, z: [f"{b}.{c}.{v}" for v in range(a, z + 1)]
assert faelle["strich"] == ["MAT.16.3"] + bereich("MRK", 16, 9, 20) + ["JHN.7.53"] + bereich("JHN", 8, 1, 11) + ["ROM.16.24"], faelle["strich"]
assert faelle["aufgenommen"] == bereich("ROM", 16, 25, 27), faelle["aufgenommen"]
assert sorted(faelle["luecke"] + faelle["aufgenommen"]) == fehlt_nt and len(faelle["luecke"]) == 15 and "LUK.23.17" in faelle["luecke"], faelle["luecke"]
assert set(faelle["uneinig"]) == {"MAT.12.47", "MAT.24.35", "MRK.1.33", "MRK.10.36", "MRK.15.47", "LUK.10.32", "LUK.22.43", "LUK.22.44", "JHN.9.38",
                                  "JHN.16.15", "JHN.20.6", "1PE.5.3"}, faelle["uneinig"]
# Ihre griechischen Wörter liegen getrennt vom SBLGNT und stimmen Wort für Wort mit Westcott-Hort überein (CNTR)
import aufgenommen  # noqa: E402
wh = json.loads((V.ROOT / "data/witness-texts/CNTR-WH-ROM.json").read_text(encoding="utf-8"))["verses"]
zusatz = collections.defaultdict(list)
for t, a in aufgenommen.woerter("ROM", 16):
    assert set(a["entries"]) == {x["id"] for x in t["tokens"]} and all(e["lemma"] and e["morph"] for e in a["entries"].values())
    for x in t["tokens"]:
        zusatz[x["reference"]].append(aufgenommen.schlicht(x["word"]))
assert dict(zusatz) == {r: [w for w in map(aufgenommen.schlicht, wh[r].split()) if w] for r in faelle["aufgenommen"]}
roemer = {"ROM.16.23": "a", "ROM.16.24": "⟦b⟧", "ROM.16.25": "c", "ROM.16.26": "d", "ROM.16.27": "e"}
assert B.pruefe("ROM", roemer) == [] and len(B.pruefe("ROM", {r: t for r, t in roemer.items() if r < "ROM.16.25"})) == 3
assert len(B.pruefe("ROM", {**roemer, "ROM.16.24": "b"})) == 1 and any("wird nicht geschlossen" in x for x in B.pruefe("ROM", {**roemer, "ROM.16.24": "⟦b"}))
# Einzelne Kapitel (buch_text.py): Joh 7,53–8,11 geht über die Kapitelgrenze; jede Hälfte gilt für sich, eine fehlende oder überzählige Klammer nicht
joh7, joh8 = {"JHN.7.52": "a", "JHN.7.53": "⟦b"}, {**{r: "c" for r in bereich("JHN", 8, 1, 10)}, "JHN.8.11": "d⟧", "JHN.8.12": "e"}
assert B.pruefe("JHN", joh7) == B.pruefe("JHN", joh8) == B.pruefe("JHN", {**joh7, **joh8}) == []
assert B.pruefe("JHN", {**joh7, "JHN.7.53": "b"}) and B.pruefe("JHN", {**joh7, "JHN.7.52": "⟦a", "JHN.7.53": "b"}) and B.pruefe("JHN", {**joh8, "JHN.8.11": "d"})
assert B.pruefe("JHN", {**joh8, "JHN.8.1": "⟦c"}) and B.pruefe("JHN", {**joh7, **joh8, "JHN.7.53": "b"}) and B.pruefe("JHN", {"JHN.9.1": "⟦a"})
# Handschriften und Ausgaben des CNTR: Kein Vers passt deutlich besser zum Nachbarvers des SBLGNT als zum eigenen (so fiel die in der
# Quelle vertauschte Zählung von Phil 1,16–17 auf). Verglichen werden gemeinsame Wörter ohne Akzente;
# hat der Vers mindestens die Hälfte der eigenen Wörter, ist er richtig und nur länger (Joh 16,16; Lk 20,30 in der byzantinischen Fassung).
import collate_witnesses as K  # noqa: E402
sbl, sbl_folge = collections.defaultdict(set), collections.defaultdict(list)
for p in (V.ROOT / "data/tokens").glob("SBLGNT-*-[0-9][0-9][0-9].json"):
    for t in json.loads(p.read_text(encoding="utf-8")).get("tokens") or []:
        sbl[t["reference"]].add(K.strip(t["word"]))
        sbl_folge[t["reference"]].append(K.strip(t["word"]))
folge = [f"{b}.{c}.{v}" for b in list(nav)[39:] for c, n in enumerate(nav[b], 1) for v in range(1, n + 1)]
stelle, verse, falsch = {r: i for i, r in enumerate(folge)}, 0, []
for p in sorted((V.ROOT / "data/witness-texts").glob("CNTR-*.json")):
    for ref, text in json.loads(p.read_text(encoding="utf-8"))["verses"].items():
        w = {x for x in (K.strip(x) for x in re.sub(r"[/\\|]", "", text).split()) if x}
        verse += 1
        nachbarn = [r for r in folge[max(0, stelle[ref] - 2):stelle[ref] + 3] if r != ref]
        if len(w & sbl[ref]) < len(sbl[ref]) / 2 and any(len(w & sbl[r]) - len(w & sbl[ref]) >= 3 for r in nachbarn):
            falsch.append((p.stem, ref))
# Echte Fassungen, die im ganzen Vers stark abweichen (westlicher Text), sind hier am Text geprüft und einzeln ausgenommen;
# Lk 24,45 im Codex Ephraemi hat nur den Rest «καὶ εἶπεν αὐτοῖς», der im SBLGNT zu 24,46 gehört (GRENZEN_CNTR).
assert set(falsch) == {("CNTR-GA05-ACT", "ACT.19.14"), ("CNTR-GAP38-ACT", "ACT.19.14"), ("CNTR-GA05-LUK", "LUK.13.20"), ("CNTR-GA04-LUK", "LUK.24.45")}, falsch
# Versgrenzen: Wo die Ausgabe SR am Versende schon den Anfang des nächsten SBLGNT-Verses hat (oder umgekehrt), steht es in GRENZEN_CNTR
sr = {ref: [x for x in (K.strip(x) for x in text.split()) if x] for p in (V.ROOT / "data/witness-texts").glob("CNTR-SR-*.json")
      for ref, text in json.loads(p.read_text(encoding="utf-8"))["verses"].items()}
grenzen = {}
for a, b in zip(folge, folge[1:]):
    if a[:3] == b[:3] and all(r in sr and sbl_folge[r] for r in (a, b)):
        s, t, x, y = sbl_folge[a], sbl_folge[b], sr[a], sr[b]
        if any(x[-k:] == t[:k] and x[-k - 1:-k] == s[-1:] or y[:k] == s[-k:] and x[-1:] == s[-k - 1:-k] for k in range(1, 12)):
            grenzen[a] = b
assert grenzen == V.GRENZEN_CNTR, grenzen
# Abgekürzte heilige Namen zählen als ganzes Wort (1 Petr 5,2: κατὰ =θν steht in 01, 02 und 𝔓72, nicht in 03); Mehrdeutiges bleibt offen
assert [K.wort(w) for w in ("=θ^ν%", "=ισ", "~=πνσ", "=ανοσ", "=πνικον", "=σ⳨ον", "$ιβ", "θν", "ϗ")] == \
    ["θεον", "ιησουσ", "πνευματοσ", "ανθρωποσ", "πνευματικον", "σταυρον", "δωδεκα", "θν", "και"]
assert [K.moeglich(*x) for x in (("=θν", ["θεον"]), ("=πρ", ["πατερ"]), ("=πρ", ["λογοσ"]), ("$γ", ["τριτη"]), ("$γ", ["ουσ", "ωνομασεν"]))] == \
    [False, True, False, True, False]
petrus = {e["source"].removeprefix("WIT-GA-"): e["result"] for e in K.main("1PE.5.2", schreiben=False)["entries"]
          if e["variant"].endswith("1PE-005-002-02") and e["hand"] == "first"}
assert [petrus.get(z) for z in ("01", "02", "P72", "03")] == ["R1", "R1", "R1", "R2"], petrus
# Zusätzliche Verse (Mt 17,21 steht in 04, 05, 032, nicht in 01, 03), Mischformen (Mt 24,48: 04, 05 haben ἐλθεῖν in der Wortfolge der anderen Lesart)
# und wiederkehrender Wortlaut (1 Joh 5,13: «die ihr glaubt …» steht in 01, 03 erst am Versende, wie im SBLGNT)
for stelle, var, soll in (("MAT.17.20", "MAT-017-020-04", {"01": "R1", "03": "R1", "04": "R2", "05": "R2", "032": "R2"}),
                          ("MAT.24.48", "MAT-024-048-01", {"01": "R1", "032": "R2", "04": "other", "05": "other"}),
                          ("1JN.5.13", "1JN-005-013-01", {"01": "R1", "03": "R1"}),
                          ("MAT.23.12-MAT.23.13", "MAT-023-012-01", {"01": "R1", "032": "R2"}),   # Vers 14 steht in 032 vor Vers 13
                          ("MRK.12.33", "MRK-012-033-02", {"01": "R1", "02": "R2", "03": "R1"}),   # ähnlicher Satzbau, anderes Wort
                          ("MAT.16.13", "MAT-016-013-01", {"01": "R1", "032": "other"}),   # nur ein Kleinwort (με) mehr
                          ("1PE.3.21", "1PE-003-021-01", {"04": "other"}),   # «uns» ist nicht «euch»
                          ("MRK.5.41", "MRK-005-041-02", {"01": "R1", "P45": "unclear"}),   # in 𝔓45 nur ergänzt
                          ("JHN.1.34", "JHN-001-034-01", {"P5": "unclear"}),   # nur der letzte Buchstabe sichtbar
                          ("JHN.14.15", "JHN-014-015-01", {"03": "R1", "P75": "unclear"}),   # gerade der entscheidende Buchstabe fehlt
                          ("JHN.19.28", "JHN-019-028-01", {"01": "R1", "P66": "R1"}),   # als ergänzt markiert, der erhaltene Rest entscheidet
                          ("JUD.1.22-JUD.1.23", "JUD-001-022-02", {"01": "R1", "02": "R1", "03": "R2"})):   # Lesart über zwei Verse
    ist = {e["source"][7:]: e["result"] for e in K.main(stelle, schreiben=False)["entries"] if e["variant"].endswith(var) and e["hand"] == "first"}
    assert {k: ist.get(k) for k in soll} == soll, (stelle, ist)
print(f"PASS: {verse} Verse der CNTR-Texte liegen beim richtigen Vers des SBLGNT")
print("PASS: Versifikation hebräisch -> KJV (Joel, Psalmüberschrift, Num 25/26, Jes 63/64, Neh 7,68; Stellen ohne Text)")
print("PASS: Zählung der alten Übersetzungen (Septuaginta, Vulgata, Peschitta, Koptisch): bekannte Stellen, Ziele, Psalmen")
print(f"PASS: Bestand der Verse nach der Regel: {', '.join(f'{k} {len(v)}' for k, v in faelle.items())}")
print(f"PASS: Urtext aller 66 Bücher in der Navigation; {len(fehlt_nt)} Verse der KJV hat der SBLGNT nicht: {' '.join(fehlt_nt)}")
