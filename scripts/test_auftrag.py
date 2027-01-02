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
import fassungen  # noqa: E402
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
        staende = lambda art, rid: [r for _, r in fassungen.verlauf(json.loads((ROOT / f"data/{art}/{rid}.json").read_text()))]   # Jona kann seither neu gefasst sein
        paare = lambda L: sorted((tuple(z["source_tokens"]), z["target"] or "") for z in L)
        assert not fehler and any(text == r["text_by_reference"] for r in staende("translations", f"TRANS-JON-{kap:03d}-001-{n:03d}-{kurz}-WORKING")), (kap, lang, fehler[:3])
        assert any(paare(zu) == paare(r["alignments"]) for r in staende("alignments", f"ALIGN-JON-{kap:03d}-001-{n:03d}-{kurz}-001")), (kap, lang)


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
                     # Angleichung vom 1.1.2027 samt «Dunkelheit» (Entscheid Andi Neck 2027-01-01)
                     ("D{1} Fiischteri{2} isch{3} fiischter{4}, e{5} Sunnefinschternis{6} bringt{7} Finschternis{8}", "D{1} Dunkelheit{2} isch{3} dunkel{4}, e{5} Sunnefinschternis{6} bringt{7} Dunkelheit{8}"),
                     ("isch{1} us{2} em{3} Huus{4} [use]{1} [gange]{1}, [häre choo]{5}, [zrugg]{6} z{7} [gaa]{6}.", "isch{1} us{2} em{3} Huus{4} [use]{1}[gange]{1}, [härechoo]{5}, [zrugg]{6}z{7}[gaa]{6}."),
                     ("isch vor ine häre gange und da häre choo. Abe fahrt iri Pracht, vorwärts oder zrugg gaat er, uf em Wäg zrugg gaat si.", None),
                     ("Das{1} dörf{2} nöd{3} passiere{4}. Er{5} bittet{6}, [dass er]{7} dörf{8} bliibe{9}.", "Das{1} darf{2} nöd{3} passiere{4}. Er{5} bittet{6}, [dass er]{7} dörf{8} bliibe{9}."),
                     ("Stand{1} uf{1}! Er{2} gaat{3} [vo Zion]{4} us{5}, us{6} em{7} Huus{8} uf{9} d{10} Strass{11}.", "Stand{1} uuf{1}! Er{2} gaat{3} [vo Zion]{4} uus{5}, us{6} em{7} Huus{8} uf{9} d{10} Strass{11}."),
                     ("«warte uf» und «vo sich us»", "«warte uf» und «vo sich uus»"),
                     ("Wär{1} chan{2} wohne{3}? Chan{4} [en Maa]{5}? Da{6} chan{7} er{8} nöd{9}, wil{10} er{11} nöd{12} chan{13}.", "Wär{1} cha{2} wohne{3}? Chan{4} [en Maa]{5}? Da{6} chan{7} er{8} nöd{9}, wil{10} er{11} nöd{12} cha{13}."),
                     ("De{1} da{2} isch{3} mitten{4} under{5} öi{6}, din{7} ganz{8} Liib{9}, am{10} eint{11}", "Dä{1} da{2} isch{3} zmitzt{4} under{5} öi{6}, din{7} ganze{8} Liib{9}, am{10} einte{11}"),
                     ("d{1} Ältischte{2} sind{3} Lugner{4}, vo{5} jeder{6} Sünd{7}; es{8} reut{9} mich{10}, hab{11} kei{12} Angscht{13}", "di{1} Ältischte{2} sind{3} Lügner{4}, vo{5} jedere{6} Sünd{7}; es{8} röit{9} mich{10}, häb{11} kei{12} Angscht{13}"),
                     ("füürechoo, überegfaare, gsündigt, er grüezt, s Füüre, d Mitti, Unchruut", "fürechoo, überegfahre, gsündiget, er grüesst, s Füüre, d Mitti, Uchruut"),
                     # Sieben Formen nach Entscheid Andi Neck 2027-01-01: «in» vor Fürwort und Namen mit Vokal, «i» vor mir, sich und Begleitern
                     ("i{1} öis{2}, I{1} [ihm]{2}, i ine, i öi, i{3} [es Land]{4}, i en Mantel, i Israel, i{5} Ewigkeit{6}, i Christus, i Juda",
                      "in{1} öis{2}, In{1} [ihm]{2}, in ine, in öi, in{3} [es Land]{4}, in en Mantel, in Israel, in{5} Ewigkeit{6}, in Christus, in Juda"),
                     ("in{1} mir{2}, in dir, in sich, in drü Täg, in{3} sim{4} Name{5}, in däm, in aller Eil, in de Hof, in{6} [sin Garte]{7}", "i{1} mir{2}, i dir, i sich, i drü Täg, i{3} sim{4} Name{5}, i däm, i aller Eil, i de Hof, i{6} [sin Garte]{7}"),
                     ("i irem Huus, i ire Auge, i ire eigene Städt, i irere Stadt, i öisem Land, i allem, i ere Stadt, in Himmel, in Tempel ine, i Jesaja 40", None),
                     ("di Wiise wo i ire wohned, zmitzt i{1} ire{2}. De Name i Jojakim gänderet", "di Wiise wo in ire wohned, zmitzt in{1} ire{2}. De Name i Jojakim gänderet"),
                     ("Er{1} isch{2} no{3} nöd{4} da{5}, no{6} [nöd gstorbe]{7}, No nöd, no lang nöd", "Er{1} isch{2} nonig{3,4} da{5}, nonig{6} [gstorbe]{7}, Nonig, no lang nöd"),
                     ("De{1} Körper{2}, iri{3} Körper{4}, d Körper, Körperteil, körperlich", "De{1} Liib{2}, iri{3} Liiber{4}, d Liiber, Körperteil, körperlich"),
                     ("im Fiischtere, verfiischteret, Verfiischterige, finschteri Wolche, es{1} isch{2} fiischter{3} worde{4}", "im Dunkle, verdunklet, Verdunklige, dunkli Wolche, es{1} isch{2} dunkel{3} worde{4}"),
                     ("Amen{1}, [säge ich]{2} öi{3}: ich säge, säge{4} ich{5}, susch{6}, du{7} darfsch{8}, er darf", "Amen{1}, [säg ich]{2} öi{3}: ich säge, säg{4} ich{5}, suscht{6}, du{7} dörfsch{8}, er darf"),
                     ("er befilt, ich gibe, das gschiet, er findet settigs Guldigs", "er befiehlt, ich gib, das gscheht, er findt söttigs Goldigs")):
        neu = neu or alt   # None: bleibt, wie es ist
        assert mundart_angleichen.auszeichnung(alt) == neu, mundart_angleichen.auszeichnung(alt)
        assert not mundart_angleichen.mundart.pruefe(neu), mundart_angleichen.mundart.pruefe(neu)
    # Zuordnung nach der Stelle im Vers: «us» als Verhältniswort bleibt, als Verbteil wird es lang; zusammengeschriebene Teile bleiben getrennt zugeordnet
    alt = "Er isch us em Huus use gange und rüeft vom Dach us, d Ältischte und d Fraue chömed."
    neu = mundart_angleichen.text(alt)
    assert neu == "Er isch us em Huus usegange und rüeft vom Dach uus, di Ältischte und d Fraue chömed.", neu
    E = {"alignments": [{"reference": "GEN.1.1", "target": z} for z in ("isch … gange", "use", "us em Huus", "vom Dach us", "d Ältischte", "d")]}
    fehlt = mundart_angleichen.zuordnung({"GEN.1.1": alt}, {"GEN.1.1": neu}, E)
    assert [e["target"] for e in E["alignments"]] == ["isch … gange", "use", "us em Huus", "vom Dach uus", "di Ältischte", "d"], E
    assert fehlt == [("GEN.1.1", "d (Stelle nicht eindeutig)")], fehlt
    # Steht «i» mehrmals im Vers und ändert sich nicht überall, entscheidet das nächstgelegene Urtextwort
    alt = "Er isch i öis und i de Wält, no nöd i eim vo öi."
    neu = mundart_angleichen.text(alt)
    assert neu == "Er isch in öis und i de Wält, nonig i eim vo öi.", neu
    E = {"alignments": [{"reference": "GEN.1.1", "target": z, "source_tokens": [f"T{n}"]} for n, z in enumerate(("Er", "isch", "i", "öis", "und", "i", "de Wält", "no nöd", "i", "eim", "vo öi"))]}
    fehlt = mundart_angleichen.zuordnung({"GEN.1.1": alt}, {"GEN.1.1": neu}, E)
    assert [e["target"] for e in E["alignments"]] == ["Er", "isch", "in", "öis", "und", "i", "de Wält", "nonig", "i", "eim", "vo öi"] and not fehlt, (E, fehlt)
    # Eine andere Möglichkeit, die gleich lauten würde wie der Vers, behält ihren Wortlaut
    e = {"target": "De Liib", "other_options": ["De Körper", "de ganz Körper"]}
    assert mundart_angleichen._gsw(e, True) == {"target": "De Liib", "other_options": ["De Körper", "de ganz Liib"]}
    # In den Python-Quellen zählt jeder Text im Mundartfeld, der hochdeutsche daneben bleibt
    z = 'x = {"de": {"note_de": "Bleibt in mir! Körper"}, "gsw": {"note_de": "«Bliibed in mir»"}}'
    assert mundart_angleichen.GSW_FELD.search(z).group(0) == '{"note_de": "«Bliibed in mir»"}'
    v = "de Jesaja, …, de Haschabja isch mitten drin"   # «…» im Vers ist eine Lücke im Urtext, kein Sprung in der Zuordnung
    w = mundart_angleichen.text(v)
    assert mundart_angleichen.nachgefuehrt("de Jesaja, …, de Haschabja", v, w, mundart_angleichen.abbildung(v, w)) == "de Jesaja, …, de Haschabja"
    assert mundart_angleichen.nachgefuehrt("de Jesaja … mitten", v, w, mundart_angleichen.abbildung(v, w)) == "de Jesaja … zmitzt"
    # Geschrieben wird nur mit --schreibe und einem Grund; Unbekanntes bricht ab, --help erklärt und schreibt nichts
    os.environ.pop("BIBLE_REVISION_REASON", None)
    assert not mundart_angleichen.argumente([]).schreibe and mundart_angleichen.argumente(["--probe", "--ohne", "JDG"]).ohne == "JDG"
    for falsch, code in ((["--schreibe"], 2), (["--schreib"], 2), (["--probe", "--schreibe"], 2), (["JDG"], 2), (["--ohne", "XYZ"], 2), (["--help"], 0)):
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            try:
                mundart_angleichen.argumente(falsch)
                raise AssertionError(f"{falsch} nicht abgewiesen")
            except SystemExit as e:
                assert e.code == code, (falsch, e.code)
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

# 11. Mundart neu fassen (docs/UEBERSETZEN.md): Die Aufträge nennen nur Schritte, die es gibt, und verdecken die bisherige Mundart
for r11 in auftrag.NEUFASSUNG:
    t11 = auftrag.rolle(r11, "PHP.1-PHP.4")
    assert "PROC-" in t11 and "{" not in t11.replace("{n}", ""), (r11, t11)
assert "--ohne-mundart" in auftrag.rolle("neufassung", "OBA.1") and "strittige" in auftrag.rolle("neufassung", "OBA.1")
import arbeitsblatt  # noqa: E402
w11 = [arbeitsblatt.wiedergaben("OBA", {"אֱדוֹם", "יַעֲקֹב"}, x) for x in (False, True)]   # ohne die Mundart von Obadja: weniger Mundart, gleich viel Hochdeutsch
z11 = lambda w, s: sum(sum(x[s].values()) for x in w.values())
assert z11(w11[0], "gsw") > z11(w11[1], "gsw") and z11(w11[0], "de") == z11(w11[1], "de") > 0, w11

# 12. Mundart neu fassen, Aufträge: jedes Kapitel genau einmal, Erledigtes nie, gemeinsame Texte nacheinander, Grenzen eingehalten
ganz12 = lambda *bs: {(b, c) for b in bs for c in range(1, auftrag.KAPITEL[b] + 1)}
da12 = ganz12("PHP", "OBA")
L12 = auftrag.auftraege_mundart(set(), da12)
flach12 = [x for k in L12 for x in k]
assert len(flach12) == len(set(flach12)) and set(flach12) == ganz12(*auftrag.ORDNUNG) - da12
assert L12[0] == [(b, c) for b in auftrag.ERSTE for c in range(1, auftrag.KAPITEL[b] + 1)]
for k12 in L12:
    n12 = auftrag.name_mundart(k12)
    assert auftrag.bereich(n12) == k12 and auftrag.woerter(k12) <= auftrag.SITZUNG, n12
    for t12 in (auftrag.start_mundart(n12), auftrag.zeige_mundart(n12)):
        assert n12 in t12 and f"{auftrag.ZWEIG_MUNDART}{n12}" in t12, n12
    assert all(auftrag.name(x) in auftrag.zeige_mundart(n12) for x in auftrag.pakete(k12)), n12
wartet12 = lambda b, da: auftrag.wartet([(b, 1)], da, auftrag.NACH_MUNDART)
assert wartet12("LUK", da12) == ["MAT", "MRK"] and wartet12("LUK", da12 | ganz12("MAT", "MRK")) == [] and wartet12("ISA", da12) == ["2KI"] and wartet12("2CH", da12) == ["1KI", "2KI"]
assert auftrag.wartet(next(k for k in L12 if ("JUD", 1) in k), da12, auftrag.NACH_MUNDART) == []   # 2. Petrus im gleichen Auftrag
belegt12 = ganz12(*auftrag.ERSTE) | {("GEN", 1)}   # reserviert: nichts davon nochmals, auch nicht der zweite Teil von 1. Mose
assert not {b for k in auftrag.auftraege_mundart(belegt12, da12) for b, _ in k} & {*auftrag.ERSTE, "GEN"}
for falsch12 in ("TIT+TIT", "TIT+XYZ"):
    try:
        auftrag.bereich(falsch12)
        raise AssertionError(falsch12)
    except SystemExit:
        pass

# 12b. Zwei Sitzungen wollen denselben Auftrag: Eine bekommt ihn. Auf einem eigenen Repo, ohne GitHub
with tempfile.TemporaryDirectory() as tmp12:
    sh12 = lambda *a, wo=tmp12: subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org", *a], cwd=wo, check=True, capture_output=True, text=True).stdout
    sh12("init", "--quiet", "--bare", "haupt.git")
    sh12("clone", "--quiet", "haupt.git", "a")
    a12 = pathlib.Path(tmp12) / "a"

    def fasse12(*stellen):
        for b, c in stellen:
            f = a12 / f"scripts/authoring/texte_daten/{b}/{c:03d}.gsw.json"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text('{\n "neu_gefasst": "2027-01-01"\n}\n')
        sh12("add", "-A", wo=a12)
        sh12("commit", "--quiet", "-m", "Test", wo=a12)

    fasse12(*sorted(da12))
    sh12("push", "--quiet", "origin", "HEAD:refs/heads/main", wo=a12)
    sh12("fetch", "--quiet", "origin", wo=a12)
    wurzel12, auftrag.ROOT = auftrag.ROOT, a12
    try:
        def nimm12(*rest):
            with contextlib.redirect_stdout(io.StringIO()) as aus:
                auftrag.naechste_mundart(list(rest), True)
            return aus.getvalue().split(":")[0].removeprefix("## ")
        assert auftrag.neu_gefasst() == da12
        erster12 = nimm12()
        assert erster12 == "+".join(auftrag.ERSTE), erster12
        for schritt12 in ("gleicher Stand", "main ist weiter"):   # die zweite Sitzung hat die Reservierung nicht gesehen und will denselben Zweig anlegen
            try:
                auftrag.reserviere(auftrag.ZWEIG_MUNDART + erster12)
                raise AssertionError("doppelt reserviert: " + schritt12)
            except SystemExit as e:
                assert "schon vergeben" in str(e), e
            if schritt12 == "gleicher Stand":
                sh12("commit", "--quiet", "--allow-empty", "-m", "main geht weiter", wo=a12)
                sh12("push", "--quiet", "origin", "HEAD:refs/heads/main", wo=a12)
                sh12("fetch", "--quiet", "origin", wo=a12)
        assert nimm12() == "MAT" and nimm12("GEN.28-50") == "GEN.28-50"   # danach der nächste freie, oder der genannte
        for weg12 in ("MAT", "MRK", "GEN.1-27"):   # belegt, wartend, Buch schon in Arbeit
            try:
                nimm12(weg12)
                raise AssertionError(weg12)
            except SystemExit as e:
                assert "kein freier Auftrag" in str(e), e
        fasse12(("TIT", 1))   # Fortschritt auf dem Zweig zählt als «in Arbeit», auf main erst nach der Veröffentlichung
        sh12("push", "--quiet", "origin", f"HEAD:refs/heads/{auftrag.ZWEIG_MUNDART}{erster12}", wo=a12)
        assert auftrag.zweige(auftrag.ZWEIG_MUNDART, auftrag.neu_gefasst)[erster12][1] == [("TIT", 1)] and ("TIT", 1) not in auftrag.neu_gefasst()
        fasse12(*sorted(ganz12(*auftrag.ERSTE)))
        sh12("push", "--quiet", "origin", "HEAD:refs/heads/main", wo=a12)
        assert erster12 not in auftrag.zweige(auftrag.ZWEIG_MUNDART, auftrag.neu_gefasst)   # auf main: erledigt, auch wenn der Zweig noch da ist
    finally:
        auftrag.ROOT = wurzel12

# 13. Zusammenfassungen: Die Mundart darf lange Sätze teilen, bis drei Sätze mehr als das Hochdeutsche, höchstens einer weniger
import zusammenfassungen  # noqa: E402
kern13 = next(k for k in (json.loads(p.read_text()) for p in sorted((ROOT / "data/core-analyses").glob("CORE-PHP-002-*.json"))) if k["level"] == "section")
def saetze13(de, gsw):
    errs = []
    zusammenfassungen.check({"core": kern13["id"], "ids": [], "de": " ".join(["Das ist ein Satz."] * de), "gsw": " ".join(["Das isch en Satz."] * gsw)}, errs, [])
    return [x for x in errs if "Mundart hat" in x]
assert not saetze13(3, 6) and not saetze13(3, 2) and saetze13(3, 7) and saetze13(3, 1)

# 14. Überführte Kapitel schreiben den Bestand unverändert; Mt 6 liegt in drei Datensätzen, seine IDs bleiben (docs/UEBERSETZEN.md, «Frühe Bücher überführen»)
import ueberfuehren as U  # noqa: E402
lies14 = lambda kap, was="": B.lies(B.SRC / f"MAT/{kap:03d}{was}.json")
for lang in B.LANG:
    im_bestand, zu14 = U.bestand("MAT")
    recs14, teile14 = [r for *_, r in im_bestand[6, lang]], B.datensaetze("MAT", 6, lies14(6), lang)
    assert [t["id"] for t in teile14] == [r["id"] for r in recs14] and len(recs14) == 3
    assert {a["id"] for r in recs14 for *_, a in zu14[r["id"]]} <= {z["id"] for t in teile14 for z in t["zuordnungen"]}
for kap in (1, 6, 16):   # 1,7–8 und 16,2–3: Lesarten über zwei Verse
    k14, d14, f14 = lies14(kap), lies14(kap, ".de"), []
    je14 = {"daten": {"de": d14}, "abschnitte": B.abschnitte("MAT", kap, k14, f14)}
    je14["de"] = B.verse_zuordnen("MAT", kap, "de", d14, f14, B.ohne_zuordnung("MAT", kap, k14, "de", d14, f14))
    je14["entscheide"] = {"de": B.entscheide("MAT", kap, "de", d14, je14["de"][1], f14)}
    je14["lesarten"] = {"de": B.andere_lesarten("MAT", kap, "de", d14, je14["de"][1], f14)}
    anders14 = [x for x in U.trockenlauf("MAT", kap, k14, je14, B.lies(B.SRC / "MAT/buch.json")) if not x.startswith("L10N-")]
    assert not f14 and not anders14, (kap, f14[:3], anders14)
k14, neu14, f14 = lies14(6), {"ueberfuehrt": "2027-01-01", "neu_gefasst": "2027-01-02"}, []
ohne14 = {"datensaetze": {"gsw": [{"von": 1, "bis": 34, "zuordnungen": [{"id": "ALIGN-X", "von": 1, "bis": 33}]}]}}
assert B.ohne_zuordnung("MAT", 6, ohne14, "gsw", {"ueberfuehrt": "2027-01-01"}, f14) == {34} and not f14   # Lücke aus dem Bestand bleibt
B.ohne_zuordnung("MAT", 6, ohne14, "gsw", neu14, f14)
assert "Verse ohne Wortzuordnung (34)" in f14[0], f14   # neu gefasst: jedes Wort braucht eine Zuordnung
e14 = {"entscheide": [{"v": 1, "target": "Text", "kind": "literal"}]}
for angaben, erlaubt in (({"ueberfuehrt": "2027-01-01"}, True), (neu14, False), ({}, False)):   # Entscheid ohne Begründung nur aus dem Bestand
    f14 = []
    B.entscheide("MAT", 6, "de", {**e14, **angaben}, {"MAT.6.1": "Text"}, f14)
    assert (not f14) == erlaubt, (angaben, f14)
gruppe14 = next(x for x in B.einheiten("MAT", 6, k14, B.abschnitte("MAT", 6, k14, [])) if x[0] == "TU-MAT-006-005-015")
assert gruppe14[6] == ["TU-MAT-006-005-008", "TU-MAT-006-009-013", "TU-MAT-006-014-015"]

# Formen der Neufassung (scripts/mundart.py): nur in neu gefassten Kapiteln, Erklärtexte erst mit dem ganzen Buch
import mundart
neu15 = lambda *texte, da={("RUT", 3)}, ganz={"RUT"}: [(w, g) for w, g, *_ in mundart.neufassung(texte, da, ganz)]
for falsch, richtig in (("Si isch uf s Tänn gange.", "Si isch uf de Dröschplatz gange."), ("Das isch wie e Blueme.", "Das isch wien e Blueme."),
                        ("Er hät ihm nöd dankt.", "Er hät ihm danket und dankt hüt na."), ("De David isch gsalbt worde.", "De Gsalbti hät gredt."),
                        ("Wämmer gaa?", "Wänd mer gaa?"), ("wäge vilne Sache", "wäge vile Sache"), ("De Züüg redt.", "De Züüge redt vo sim Züüg."),
                        ("Dänn JHWH hät gredt.", "Dänn JHWH hät s gseit."), ("i Sacktuech", "es Truurgwand und en Sack Chorn"), ("S Strau brännt.", "S Stroh brännt."),
                        ("das, was er hät", "das, wo er hät"), ("us em Mund", "us em Muul, uf Mundart"), ("er hät s erkännt", "d Erkänntnis, er hät s erchännt"),
                        ("D Fründ lönd dich grüesse.", "D Fründe lönd dich grüesse, vo Fründ zu Fründ."), ("mit sine Fründ", "mit sim Fründ, eim Fründ und de Fründ vom David"),
                        ("eine vo de Fründ", "De Lazarus, öise Fründ, und öie Fründ, min Fründ, en Fründ"), ("dini beide Fründ", "dini beide Fründe, d Fründschaft und d Fründinne")):
    assert len(neu15(("RUT", "Bibeltext", "RUT.3.6", falsch))) == 1, falsch
    assert not neu15(("RUT", "Bibeltext", "RUT.3.6", richtig)), richtig
    assert not neu15(("RUT", "Bibeltext", "RUT.2.6", falsch), ("2SA", "Bibeltext", "2SA.24.16", falsch), ("2SA", "Lokalisierung", "BG-2SA-0001", falsch)), falsch
assert [g for _, g, *_ in mundart.neufassung((("RUT", "Bibeltext", "RUT.3.6", "Öise Fründ, min Fründ und ängi Fründ."),), {("RUT", 3)}, set(), mundart.NEUFASSUNG_ANSEHEN)] == ["Fründ", "Fründ"]
ansehen15 = lambda text: [x[1] for x in mundart.neufassung((("RUT", "Bibeltext", "RUT.3.6", text),), {("RUT", 3)}, set(), mundart.NEUFASSUNG_ANSEHEN)]
for alt, neu in (("Das chan ich nöd vergää.", "Das cha nöd ich bestimme. Chind, dini Sünde sind vergää. Vergib öis öisi Schuld!"),   # Nr. 30 bis 33
                 ("Er hät ine s Wort gseit.", "Er hät ine s Wort wiitergää und s Evangelium verchündet."),
                 ("Alles, um was ir bätted und bitted, chunnt.", "Alles, um was ir im Gebät bitted, chunnt."),
                 ("Wehe em Mänsch, wo dur ihn de Mänschesohn usgliferet wird!", "Wehe em Mänsch, wo de Mänschesohn dur ihn usgliferet wird!")):
    assert len(ansehen15(alt)) == 1 and not ansehen15(neu), (ansehen15(alt), ansehen15(neu))
t15 = (("2SA", "Bibeltext", "2SA.24.18", "Bau en Altar uf em Tänn vom Arauna!"), ("RUT", "Lokalisierung", "BG-RUT-0005", "«Bau en Altar uf em Tänn» ([[2SA.24.18]])"),
       ("RUT", "Lokalisierung", "BG-RUT-0006", "«S Tänn isch leer», seit eine."))
assert neu15(*t15) == [("BG-RUT-0006", "Tänn")]   # wörtliches Zitat aus einem noch nicht neu gefassten Kapitel behält die Form
assert neu15(*t15, da={("RUT", 3), ("2SA", 24)}) == [("2SA.24.18", "Tänn"), ("BG-RUT-0005", "Tänn"), ("BG-RUT-0006", "Tänn")]
assert not neu15(*t15, ganz=set())
for neu, erwartet in (("2027-01-01", 1), (None, 0)):   # buch_text.py meldet sie schon beim Übersetzen
    f15 = []
    B.mundart("RUT", 3, {"titel_gsw": "I de Nacht"}, {"neu_gefasst": neu, "entscheide": [{"target": "Dröschplatz", "other_options": ["Tänn"]}]}, {"RUT.3.6": "Si isch uf s Tänn gange."}, f15)
    assert len(f15) == erwartet, f15
da15, ganz15 = mundart.neu_gefasst()
assert ("OBA", 1) in da15 and "OBA" in ganz15 and not ("GEN", 1) in da15

# 16. Hochdeutsche Anmerkungen nennen keinen Mundartwortlaut (bei Matthäus waren es 46, alle aus der früheren Fassung)
mh16 = lambda note: B.mundart_im_hochdeutschen("MAT 1 de", {"entscheide": [{"v": 20, "target": "siehe", "note": note}]})
assert len(mh16("ἰδού «siehe» (Mundart «lueg»).")) == 1 and len(mh16("einheitlich «da», in der Mundart meist «dänn»")) == 1
assert not mh16("ἰδού «siehe»; in der Mundart anders gelöst. Ebenso «da».")

# 17. --begriffe: Eine Zuordnung, die in einer grösseren aufgegangen ist (Mk 3,29 in 3,22–30), bricht nicht ab und zählt nicht doppelt
import contextlib, io
aus17 = io.StringIO()
with contextlib.redirect_stdout(aus17):
    B.begriffe("MRK", {"begriffe": [{"wort": "βλασφημέω", "de": "(keine Wiedergabe)", "gsw": ""}]}, ohne_mundart=True)
assert aus17.getvalue().count("3.29") == 1 and "2.7" in aus17.getvalue(), aus17.getvalue()

# 18. Ein Datensatz oder eine Wortzuordnung mit einem einzigen Vers nennt den Vers, keinen Bereich (Lk 11,1)
assert B.bereich("LUK", 11, 1, 1) == "LUK.11.1" and B.bereich("LUK", 11, 1, 4) == "LUK.11.1-LUK.11.4"
L11 = B.lies(B.D / "alignments/ALIGN-LUK-011-001-001-DE-001.json")
assert L11["reference"] == "LUK.11.1" and {e["reference"] for e in L11["alignments"]} == {"LUK.11.1"}

# 19. Ein Abschnitt, den die Kernanalyse des Kapitels unter omitted_de ausnimmt, muss nicht unter ihren Teilen stehen (Joh 7,53)
k19 = B.lies(B.D / "core-analyses/CORE-JHN-007.json")
assert auftrag.ausgenommen(k19, "CORE-JHN-007-053-053") and not auftrag.ausgenommen(k19, "CORE-JHN-007-045-052")
assert not auftrag.ausgenommen({}, "CORE-JHN-007-053-053")

print(f"PASS: Aufträge ({sum(len(auftrag.auftraege(t, set())) for t in ('at', 'nt'))} offen) und gemeinsames Autorenwerkzeug")
