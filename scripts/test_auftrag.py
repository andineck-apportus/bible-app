#!/usr/bin/env python3
"""Tests für die Übersetzungsaufträge (scripts/auftrag.py) und das gemeinsame Autorenwerkzeug (scripts/authoring/buch_text.py)."""
import contextlib
import io
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/authoring")]
import auftrag  # noqa: E402
import buch_text as B  # noqa: E402
import jona_text  # noqa: E402

# 1. Jeder Schritt der geltenden Prozesse hat genau eine Rolle, Prüfschritte liegen nie bei der bearbeitenden Instanz, Verweise stimmen
assert auftrag.pruefe() == [], auftrag.pruefe()

# 2. Aufteilung: jedes offene Kapitel genau einmal, in Reihenfolge, Grenzen eingehalten
for t in ("at", "nt"):
    alle = auftrag.auftraege(t, set())
    flach = [x for a in alle for x in a]
    soll = [(b, c) for b in auftrag.ORDNUNG if (b in auftrag.ot_books.TAGS) == (t == "at") for c in range(1, auftrag.KAPITEL[b] + 1) if (b, c) not in auftrag.uebersetzt()]
    assert flach == soll, t
    for a in alle:
        assert auftrag.woerter(a) <= auftrag.SITZUNG, auftrag.name(a)
        assert set(a) <= set(auftrag.bereich(auftrag.name(a))), auftrag.name(a)
        P = auftrag.pakete(a)
        assert [x for p in P for x in p] == a
        assert all(len(p) == 1 or auftrag.woerter(p) <= auftrag.PAKET for p in P), auftrag.name(a)
        assert all(len({b for b, _ in p}) == 1 for p in P), "ein Paket umfasst nur ein Buch"

# 3. Belegte Kapitel werden nicht nochmals vergeben
erster = auftrag.auftraege("at", set())
if erster:
    assert not set(erster[0]) & {x for a in auftrag.auftraege("at", set(erster[0])) for x in a}

# 4. Das gemeinsame Werkzeug ergibt für Jona denselben Text und dieselbe Wortzuordnung wie das frühere eigene
for kap in range(1, 5):
    n = B.buch("JON")["verse"][kap - 1]
    for lang, T in (("de", jona_text.DE), ("gsw", jona_text.GSW)):
        verse = {r.split(".")[2]: re.sub(r" ~\d+\((?:Objektzeich|לֵאמֹר)[^)]*\)", "", x) for r, x in T.items() if r.split(".")[1] == str(kap)}
        fehler = []
        _, text, zu = B.verse_zuordnen("JON", kap, lang, {"verse": verse}, fehler)
        kurz = B.LANG[lang][1]
        alt = json.loads((ROOT / f"data/translations/TRANS-JON-{kap:03d}-001-{n:03d}-{kurz}-WORKING.json").read_text())["text_by_reference"]
        ali = json.loads((ROOT / f"data/alignments/ALIGN-JON-{kap:03d}-001-{n:03d}-{kurz}-001.json").read_text())["alignments"]
        paare = lambda L: sorted((tuple(z["source_tokens"]), z["target"] or "") for z in L)
        assert not fehler and text == alt and paare(zu) == paare(ali), (kap, lang, fehler[:3])


# 4b. Ist ein Teil eines Buchs reserviert, wird der andere nicht vergeben
assert not any(b == "GEN" for k in auftrag.auftraege("at", {("GEN", 1)}) for b, _ in k)

# 4c. Klagelieder wartet auf Jeremia und geht mit dessen zweitem Teil mit; ein Auftrag wartet nicht auf seine eigenen Kapitel
echt4 = auftrag.uebersetzt
try:
    auftrag.uebersetzt = lambda: set()
    assert auftrag.wartet([("LAM", 1)]) == ["JER"] and auftrag.wartet([("JER", 29), ("LAM", 1)]) == ["JER"]
    auftrag.uebersetzt = lambda: {("JER", c) for c in range(1, 29)}
    assert auftrag.wartet([("JER", c) for c in range(29, 53)] + [("LAM", 1)]) == []
    auftrag.uebersetzt = lambda: set()   # läuft Jeremia 1–28, blockiert Klagelieder die folgenden Bücher nicht
    frei = [b for k in auftrag.auftraege("at", {("JER", 1)}) for b, _ in k]
    assert not {"JER", "LAM"} & set(frei) and {"EZK", "DAN", "MAL"} <= set(frei)
finally:
    auftrag.uebersetzt = echt4

# 4d. Der Starttext nennt die leitende Sitzung und das Limit
text = auftrag.start("EZK.1-EZK.48")
assert auftrag.LEITUNG in text and "/usage" in text and "90 %" in text and "origin/uebersetzung/EZK.1-EZK.48" in text

# 4e. Mehrere Bücher werden einzeln veröffentlicht; gemeinsame Regeln der Propheten stehen einmal im Auftrag
mehr, eins = auftrag.zeige("HOS.1-JOL.3"), auftrag.zeige("HOS.1-HOS.14")
assert "Jedes Buch einzeln veröffentlichen" in mehr and "Jedes Buch einzeln veröffentlichen" not in eins
assert mehr.count("Alle Prophetenbücher: ") == len(auftrag.PROPHETENREGELN) and "Alle Prophetenbücher" not in auftrag.zeige("RUT.1-RUT.4")

# 5. Fehler werden gesammelt gemeldet: fehlender Vers, nicht zugeordnetes Wort, ß, unbeurteilte strittige Stelle, falscher Abschnitt, Tippfehler im Feldnamen
def meldungen(k, de):
    with tempfile.TemporaryDirectory() as t:
        o = pathlib.Path(t) / "JON"
        o.mkdir()
        for f, d in (("buch.json", {"datum": "2026-12-27"}), ("003.json", k), ("003.de.json", de)):
            (o / f).write_text(json.dumps(d, ensure_ascii=False))
        alt, B.SRC, aus = B.SRC, pathlib.Path(t), io.StringIO()
        try:
            with contextlib.redirect_stdout(aus):
                B.main(["JON", "3", "--pruefen"])
        except SystemExit:
            pass
        finally:
            B.SRC = alt
        return aus.getvalue()


gut = {r.split(".")[2]: x for r, x in jona_text.DE.items() if r.startswith("JON.3.")}
k = {"titel_de": "a", "titel_gsw": "a", "abschnitte": [{"von": 1, "bis": 10, "art": "narrative", "titel_de": "a", "titel_gsw": "a"}]}
ohne = [x for x, rs in B.strittig("JON").items() if rs[0].startswith("JON.3.")]
assert ohne and meldungen(k, {"verse": gut, "strittig_ohne_wirkung": ohne}).startswith("PASS"), "der gute Fall besteht"
m = meldungen({**k, "abschnitte": [{**k["abschnitte"][0], "bis": 9}]}, {"verse": {**{v: x for v, x in gut.items() if v != "4"}, "5": "Groß{1}"}, "hinweis": []})
for soll in ("JON.3.4: Vers fehlt", "JON.3.5: ohne Zuordnung", "strittige Stelle nicht beurteilt", "Abschnitte enden bei Vers 9", "unbekannte Felder ['hinweis']"):
    assert soll in m, (soll, m[:600])
fremd = {"v": 3, "target": B.parse(gut["3"])[0][:12], "kind": "literal", "heb": "יוֹנָה … בְּרֵאשִׁית", "note": "Test"}
m = meldungen(k, {"verse": gut, "strittig_ohne_wirkung": ohne, "entscheide": [fremd]})
assert "… בְּרֵאשִׁית steht so nicht im Urtext" in m, m[:600]
assert "«ß»" in meldungen(k, {"verse": {**gut, "10": gut["10"] + " Groß"}, "strittig_ohne_wirkung": ohne})
for heb, passt in (("וַיְהִי", True), ("יְהִי", True), ("דְבַר־יְהוָה", True), ("הַדָּבָר", False)):   # mit und ohne Vorsilbe, mit Maqqef; andere Form als im Vers
    m = meldungen(k, {"verse": gut, "strittig_ohne_wirkung": ohne, "entscheide": [{"v": 1, "target": "JHWH", "kind": "literal", "heb": heb, "note": "a"}]})
    assert ("steht so nicht im Urtext" not in m) == passt, (heb, m[:300])
assert "art 'erzaehlung' unbekannt" in meldungen({**k, "abschnitte": [{**k["abschnitte"][0], "art": "erzaehlung"}]}, {"verse": gut, "strittig_ohne_wirkung": ohne})

# 6. Eine halb geschriebene Datei eines anderen Bearbeiters stört nicht; ohne Einschränkung wird sie mit Namen gemeldet
import os  # noqa: E402
import _lib  # noqa: E402
with tempfile.TemporaryDirectory() as t:
    o = pathlib.Path(t)
    (o / "ACT-001.json").write_text("[]")
    (o / "ACT-002.json").write_text('[{"suffix')
    os.environ["BIBLE_KAPITEL"] = "ACT-001"
    assert [f.name for f, _ in _lib.eigene_dateien(o)] == ["ACT-001.json"]
    # Nach einer Anmerkung ohne Abstand kleben keine Wörter zusammen; nach dem öffnenden Anführungszeichen kommt keiner dazu
    assert _lib.parse("Und{1} ~2(Grund)[wenn]{3} er{4} kam{5}, ~6(x)ging{7} er{4}.")[0] == "Und wenn er kam, ging er."
    assert _lib.parse("«~1(x)[Du]{2}, ~3(x), sagte{4} er{5}~6(y).»")[0] == "«Du,, sagte er.»"
    import mundart_angleichen
    assert mundart_angleichen.auszeichnung("Bi{2} ich{2} dört{3}, wän{1} [cha]{4} ich{4}? Im Nu{5}, nu{6} moorn{7} [ich bi]{8}.") == \
        "Bin{2} ich{2} deet{3}, wän{1} [chan]{4} ich{4}? Im Nu{5}, nur{6} morn{7} [ich bi]{8}."
    # Entscheide vom 31.12.2026: «eigen» gebeugt, «zuen em» ausser betont, auch über Wortnummern hinweg
    for alt, neu in (("sini{1} eiget{2} Stadt{3}, es{4} eigets{5} Grab{6}, [sis eiget]{7} Huus{8}, s Eigetum", "sini{1} eigeni{2} Stadt{3}, es{4} eiges{5} Grab{6}, [sis eigene]{7} Huus{8}, s Eigetum"),
                     ("hät{1} zu{2} ihm{3} gseit{4}, [zu ihm]{5}", "hät{1} zuen{2} em{3} gseit{4}, [zuen em]{5}"),
                     ("ghört{1} dä{2} nöd{3} zu{4} ihm{5}. Zu ihm chömed ir.", "ghört{1} dä{2} nöd{3} zu{4} ihm{5}. Zu ihm chömed ir."),
                     ("Und{1} JHWH{7} hät{2} [em Mose]{3,4} und{5} [em Aaron]{6} grüeft{2}; [sim]{7} Sohn{8} Josef{9} [grüeft]{10}", "Und{1} JHWH{7} hät{2} [de Mose]{3,4} und{5} [de Aaron]{6} grüeft{2}; [sin]{7} Sohn{8} Josef{9} [grüeft]{10}"),
                     ("wo [e Abgab]{3} git, a{8} [e ängi]{10} Stell{9}, e{1} gueti{2} Frau{3}, wie e Üüle", "won [en Abgab]{3} git, a{8} [en ängi]{10} Stell{9}, e{1} gueti{2} Frau{3}, wien en Üüle"),
                     ("Kei{1} [frömde Maa]{2,3}, kei{4} Frau{5}, kei{6} Huus{7}, kei{8} [so grosse]{9} Chönig{10}", "Kein{1} [frömde Maa]{2,3}, kei{4} Frau{5}, keis{6} Huus{7}, kein{8} [so grosse]{9} Chönig{10}"),
                     ("kei Antwort, kei anderi Götter, kei Chind, kein Chind, kei Lösegäld, mir händ kei Brot mitgnoo", "kei Antwort, kei anderi Götter, kei Chind, kein Chind, keis Lösegäld, mir händ kei Brot mitgnoo"),
                     ("[du häsch]{1} mir{2} [grüeft]{1}, er rüeft em Elija.", "[du häsch]{1} mich{2} [grüeft]{1}, er rüeft de Elija."),
                     ("Er rüeft em Volk zue, hät hinder em Bueb häre grüeft und rüeft zu dir. Uf em Bärg rüeft Jesus.", "Er rüeft em Volk zue, hät hinder em Bueb häre grüeft und rüeft zu dir. Uf em Bärg rüeft Jesus."),
                     ("händ das ghört und händ zu ihm gseit", "händ das ghört und händ zuen em gseit"),
                     ("De Verklärig vo Jesus erklärt er am sibete Tag, sibetuusig", "De Verklärig vo Jesus erchlärt er am sibte Tag, sibetuusig"),
                     ("er befilt, ich gibe, das gschiet, er findet settigs Guldigs", "er befiehlt, ich gib, das gscheht, er findt söttigs Goldigs")):
        assert mundart_angleichen.auszeichnung(alt) == neu, mundart_angleichen.auszeichnung(alt)
        assert not mundart_angleichen.mundart.pruefe(neu), mundart_angleichen.mundart.pruefe(neu)
    assert mundart_angleichen.auszeichnung("vorus{22,23}[gschickt]{19}, damit{17} er{3} vorus{4} gaat{5}") == "vorus{22,23}[gschickt]{19}, damit{17} er{3} voruus{4} gaat{5}"
    assert _lib.parse("er{1}: «~2(x) [Willst du]{3}?»")[0] == "er: «Willst du?»"
    assert _lib.parse("Volk{1}: ~2,3(leitet die Rede ein) «Wer{4}») ~5-6")[::2] == ("Volk: «Wer»)", {2: "leitet die Rede ein", 3: "leitet die Rede ein", 5: None, 6: None})
    del os.environ["BIBLE_KAPITEL"]
    try:
        list(_lib.eigene_dateien(o))
        raise AssertionError("unlesbare Datei nicht gemeldet")
    except SystemExit as e:
        assert "ACT-002.json" in str(e)

# 7. Die Grundlage einer Kernanalyse passt zum Text (sonst meldet der Validator sie als veraltet)
import kernanalyse  # noqa: E402
k1 = json.loads((B.D / "core-analyses/CORE-JON-001.json").read_text(encoding="utf-8"))
assert k1["basis"] == kernanalyse.grundlage("chapter", k1["reference"], [x.removeprefix("CORE-") for x in k1["children"]])

# 8. Gleich lautende Glieder einer Szenenfolge fallen auf (die App lässt sie ordnen); an der Fassung im Bestand geprüft
e8 = next(u for u in json.loads((kernanalyse.SRC / "LEV-016.json").read_text(encoding="utf-8")) if u["suffix"] == "LEV-016-020-028")
f8 = []
kernanalyse.check_structure(e8, f8)
assert not f8, f8
els8 = e8["structure"]["units"][0]["elements"]
els8[7]["label"] = els8[5]["label"]
kernanalyse.check_structure(e8, f8)
assert len(f8) == 1 and "heissen gleich" in f8[0], f8

# 9. Ein fester Name gilt nur in seinem Buch und nur in genau dieser Schreibung nicht als falsche Mundart (1CH 2,47.49: «Schaaf»)
def gemeldet(text, wo):
    try:
        B.lukas_einheitlich.pruefe_mundart([text], wo)
    except SystemExit as e:
        return "Schaaf -> schaf" in str(e) or "schaaf -> schaf" in str(e)
    return False


for wo9 in ("1CH 2 Text", "TU-1CH-002-042-055", "1CH.txt:7", "BRIEFE.txt:7"):   # Text, Kernanalyse, Menschen und Orte; ohne Buch gilt der Name
    assert not gemeldet("de Schaaf", wo9), wo9
for text9, wo9 in (("es schaaf", "1CH 2 Text"), ("de Schaaf", "2SA 7 Text"), ("de Schaaf", "TU-2SA-007-001-017")):
    assert gemeldet(text9, wo9), (text9, wo9)

# 10. Kernanalysen und Zusammenfassungen schreiben nur, was genannt ist: ohne Angabe nichts, alle Bücher nur mit --alle (Entscheid Andi Neck 2026-12-31)
for argv, erwartet in ((["PRO"], ["PRO"]), (["RUT", "ACT-003"], ["RUT", "ACT-003"]), (["--check", "PRO"], ["PRO"]), (["--alle"], []), (["--check"], []), (["--alle", "--check"], [])):
    assert _lib.auswahl(argv) == erwartet, argv
for argv in ([], ["--alle", "PRO"], ["--chek", "PRO"], ["--all"]):
    try:
        _lib.auswahl(argv)
        raise AssertionError(f"nicht abgelehnt: {argv}")
    except SystemExit as e:
        assert "Nichts geschrieben" in str(e), argv
for w10 in ("kernanalyse.py", "zusammenfassungen.py"):   # das Werkzeug selbst; eine leere Eingabe, damit ein Fehler hier nichts schreibt
    with tempfile.TemporaryDirectory() as leer:
        r10 = subprocess.run([sys.executable, str(B.ROOT / "scripts/authoring" / w10)], capture_output=True, text=True, env={**os.environ, "BIBLE_CORE_SRC": leer, "BIBLE_SUMMARY_SRC": leer})
    assert r10.returncode == 1 and "Buch oder Kapitel nennen" in r10.stderr, (w10, r10)

print(f"PASS: Aufträge ({sum(len(auftrag.auftraege(t, set())) for t in ('at', 'nt'))} offen) und gemeinsames Autorenwerkzeug")
