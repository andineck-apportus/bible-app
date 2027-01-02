"""Negativtests für scripts/validate.py: Ausschnitt der Daten mit gezielt eingebauten Fehlern. Den ganzen Bestand prüft scripts/validate.py."""
import atexit
import contextlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import prose_refs  # noqa: E402
import rede  # noqa: E402
import refs  # noqa: E402
import versbestand  # noqa: E402


def run(root):
    return subprocess.run([sys.executable, str(ROOT / "scripts/validate.py")], capture_output=True, text=True,
                          env={**os.environ, "BIBLE_APP_ROOT": str(root)})


# Was die Fälle lesen, ändern oder neu nennen. Wer einen Fall ergänzt, trägt seine Dateien hier ein; worauf sie verweisen, nimmt _vorlage() dazu.
BEISPIELE = """
annotations/MACULA-SBLGNT-MRK-001 assessments/edition-agreement-mrk/ASMSET-EDA-MRK-003 background/BG-MRK-0001 background/words/BG-WORT-0001
core-analyses/CORE-LUK-015-011-032 findings/FIND-LP-0001 findings/FIND-LP-0004 findings/FIND-LUK-0508
localizations/gsw-u-sd-chzh/FIND-LP-0001 localizations/gsw-u-sd-chzh/INT-LP-0001 localizations/gsw-u-sd-chzh/L10N-GSW-ZH-REFL-LUK-0018
navigation/NAV-PROT66-KJV processes/PROC-UEBERSETZUNG processes/PROC-WEITERDENKEN receptions/RCPT-LUK-0001 receptions/RCPT-LUK-0002
reflections/REFL-LUK-0007 reflections/REFL-LUK-0017 reflections/REFL-LUK-0020 reflections/REFL-LUK-0021 reflections/REFL-LUK-0023
relations/REL-MRK-0001 sources/* textual-decisions/HOTTP-RUT tokens/WLC-RUT-001
translations/TRANS-MAT-005-001-048-DE-WORKING translations/TRANS-MAT-006-005-015-DE-WORKING translations/TRANS-MAT-012-001-050-GSW-ZH-WORKING
translations/TRANS-MRK-003-*-DE-WORKING translations/TRANS-MRK-007-001-037-DE-WORKING translations/TRANS-MRK-016-001-020-DE-WORKING
translations/TRANS-RUT-004-001-022-DE-WORKING works/WORK-MRK
""".split()
VORSATZ = {"tokens": "TOKSET-", "annotations": "ANN-", "counts": "COUNT-"}   # dort steht der Anfang der ID nicht im Dateinamen


def _vorlage():
    """Ausschnitt der Daten für die Fälle: BEISPIELE und alles, worauf sie verweisen, dazu das, was validate.py ohne Verweis beizieht (frühere
    Fassungen, Versbestand, Bibeltext zu Zitaten, je Quelle eine der Dateien, für die sie verwendet ist). Damit hängt die Laufzeit nicht
    davon ab, wie viele Bücher übersetzt sind. Dass der Ausschnitt für sich fehlerfrei ist und keine der erwarteten Meldungen
    schon ohne den eingebauten Fehler kommt, zeigt der Lauf GRUND."""
    ziel = pathlib.Path(tempfile.mkdtemp(prefix="bible-vorlage-"))
    atexit.register(shutil.rmtree, ziel, ignore_errors=True)
    datei = {VORSATZ.get(p.parent.name, "") + p.stem: p for d in ("data", "data-nc") for p in (ROOT / d).rglob("*.json") if "localizations" not in p.parts}
    da, offen = set(), []

    def dazu(pfade):
        neu = set(pfade) - da
        da.update(neu)
        offen.extend(neu)

    def verweise():
        while offen:
            p = offen.pop()
            r = json.loads(p.read_text(encoding="utf-8")) if p.suffix == ".json" else {}
            if "imported_records" in r:   # Ausgaben zählen alle ihre Wortlisten auf, also die ganze Bibel: Diese Liste folgt dem Ausschnitt
                gekuerzt[p] = r
                r = {k: v for k, v in r.items() if k != "imported_records"}
            text = json.dumps(r, ensure_ascii=False)
            ids = {re.sub(r"^TOK-(.+-\d{3})-\d{3}-\d{3}$", r"TOKSET-\1", x) for x in re.findall(r'"([A-Z][\w-]+)[":@]', text)}   # auch «VAR-…:R1», «PROC-…@1.4»
            dazu(datei[x] for x in ids if x in datei)
            dazu((ROOT / "data/versions").glob(f"{r.get('id')}.jsonl"))
            if r.get("translation_kind") == "literal_original_working" and r.get("based_on_edition") == "ED-SBLGNT":
                b = r["reference"][:3]
                dazu(x for m in (f"tokens/SBLGNT-{b}-*", *(f"witness-texts/CNTR-GA{z}-{b}" for z in versbestand.ZEUGEN)) for x in (ROOT / "data").glob(f"{m}.json"))
            if r.get("type") in ("text_unit", "core_analysis", "reflection", "localization"):   # Zitate stehen im Bibeltext der Stelle und der Marken
                for ref in {x for x in (r.get("range"), r.get("reference"), *prose_refs.marks(text)) if refs.is_canonical(x)}:
                    (b, von, _), (_, bis, _) = refs.parse(ref)
                    dazu(x for x in (ROOT / "data/translations").glob(f"TRANS-{b}-*-WORKING.json") if von is None or von <= int(x.stem.split("-")[2]) <= bis)

    gekuerzt = {}
    for muster in BEISPIELE:
        treffer = list((ROOT / "data").glob(f"{muster}.json"))
        assert treffer, f"BEISPIELE: {muster} gibt es nicht"
        dazu(treffer)
    verweise()
    for p in sorted((ROOT / "data/sources").glob("*.json")):
        kat = json.loads(p.read_text(encoding="utf-8")).get("catalog") or {}
        for muster in kat.get("used_in", []) if kat.get("use") == "used" else []:
            treffer = set(ROOT.glob(muster))
            if treffer and not treffer & da:
                dazu([min(treffer, key=lambda x: (x.stat().st_size, x.name))])
                verweise()
    ids = {i for i, p in datei.items() if p in da}
    for p in da:
        z = ziel / p.relative_to(ROOT)
        z.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, z)
        if p in gekuerzt:
            write(z, {**gekuerzt[p], "imported_records": [x for x in gekuerzt[p]["imported_records"] if x in ids]})
    return ziel


@contextlib.contextmanager
def arbeitskopie():
    with tempfile.TemporaryDirectory(prefix="bible-kopie-") as tmp:
        yield pathlib.Path(shutil.copytree(VORLAGE, pathlib.Path(tmp) / "kopie"))


# Je eingebauter Fehler (mutate) eine eigene Kopie der Vorlage und ein Lauf, vier gleichzeitig; mehrere Fälle können denselben Lauf auswerten.
POOL, LAEUFE, FAELLE = ThreadPoolExecutor(min(4, os.cpu_count() or 1)), {}, []


def case(name, mutate, expect):
    if mutate not in LAEUFE:
        LAEUFE[mutate] = POOL.submit(_lauf, mutate)
    FAELLE.append((name, mutate, expect))


def _lauf(mutate):
    with arbeitskopie() as root:
        mutate(root)
        res = run(root)
        return res.returncode, res.stdout + res.stderr


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")


VORLAGE = _vorlage()
# Beispiel für ein Buch ohne eigene Übersetzung (im Ausschnitt)
UNUEBERSETZT = next(b[0] for b in refs.BOOKS if not any((VORLAGE / "data/translations").glob(f"TRANS-{b[0]}-*-WORKING.json")))


def core_refs_nc(root):
    write(root / "data-nc/x/SRC-NC-TEST.json", {"id": "SRC-NC-TEST", "type": "source", "status": "draft", "tags": []})
    p = root / "data/works/WORK-MRK.json"
    d = json.loads(p.read_text())
    d["related"] = ["SRC-NC-TEST"]
    write(p, d)


def gottesname_falsch(root):
    write(root / "data/divine-names/DNAME-DE-RUT.json", {"id": "DNAME-DE-RUT", "type": "divine_name_cases", "status": "draft", "tags": [], "language": "de-CH", "book": "RUT", "cases": {"RUT.4.11": "dab0dc01 X"}})


def bad_annotation(root):
    p = root / "data/annotations/MACULA-SBLGNT-MRK-001.json"
    d = json.loads(p.read_text())
    d["entries"]["TOK-SBLGNT-MRK-002-001-001"] = {"lemma": "x"}
    write(p, d)


def bad_order(root):
    """Wörter in der Folge des Satzbaums statt des Texts (Rut 1,1: «ein Mann» nach «Moab»)."""
    p = root / "data/tokens/WLC-RUT-001.json"
    d = json.loads(p.read_text())
    i = next(i for i, t in enumerate(d["tokens"]) if t["word_no"] == 9)
    d["tokens"].insert(i + 9, d["tokens"].pop(i))
    for n, t in enumerate([t for t in d["tokens"] if t["reference"] == "RUT.1.1"], 1):
        t["position"] = n
    write(p, d)


def bad_assessment(root):
    p = root / "data/assessments/edition-agreement-mrk/ASMSET-EDA-MRK-003.json"
    d = json.loads(p.read_text())
    d["assessments"][0]["results"][0]["reading"] = "VAR-SBLGNTAPP-MRK-003-025-01:R9"
    write(p, d)


def bad_ref(root):
    p = root / "data/relations/REL-MRK-0001.json"
    d = json.loads(p.read_text())
    d["to_ref"] = "Mt 12:22-32"
    write(p, d)


def bad_background(root):
    p = root / "data/background/BG-MRK-0001.json"
    d = json.loads(p.read_text())
    d["context"] = "TU-MRK-003-020-035"
    del d["text_de"]
    write(p, d)


def bad_word_note(root):
    p = root / "data/background/words/BG-WORT-0001.json"
    d = json.loads(p.read_text())
    d["references"] = ["MAT.3.12", "MAT.3.12"]
    del d["terms"]
    write(p, d)


def bad_decision(root):
    p = root / "data/translations/TRANS-MAT-006-005-015-DE-WORKING.json"
    d = json.loads(p.read_text())
    d["decisions"][0]["target"] = "steht nicht im Text"
    d["decisions"][1]["kind"] = "frei"
    d["decisions"][2]["grc"] = "οὐρανοῖς ἀγάπη"
    write(p, d)


def bad_localization(root):
    p = root / "data/localizations/gsw-u-sd-chzh/INT-LP-0001.json"
    d = json.loads(p.read_text())
    d["fields"]["counterarguments_de"] = d["fields"]["counterarguments_de"][:1]
    d["fields"]["gibts_nicht_de"] = "x"
    write(p, d)


def stale_localization(root):
    p = root / "data/findings/FIND-LP-0001.json"
    d = json.loads(p.read_text())
    d["claim_de"] += " (geändert)"
    write(p, d)


def bad_mark(root):
    p = root / "data/findings/FIND-LP-0004.json"
    d = json.loads(p.read_text())
    d["claim_de"] += " Vgl. [[MAT.6.99-MAT.6.3]]."
    write(p, d)


def short_mark(root):
    p = root / "data/findings/FIND-LP-0004.json"
    d = json.loads(p.read_text())
    d["claim_de"] += " Vgl. [[MAT.6.3-4]]."
    write(p, d)


def overlap(root):
    p = root / "data/translations/TRANS-MRK-003-031-035-DE-WORKING.json"
    d = json.loads(p.read_text())
    d["text_by_reference"]["MRK.3.30"] = "doppelt"
    write(p, d)


def bad_version(root):
    p = root / "data/translations/TRANS-MAT-005-001-048-DE-WORKING.json"
    d = json.loads(p.read_text())
    d["text_by_reference"]["MAT.5.37"] += " (am Werkzeug vorbei geändert)"
    write(p, d)


def lost_version(root):
    (root / "data/translations/TRANS-MAT-005-001-048-DE-WORKING.json").unlink()


GRUND = POOL.submit(_lauf, lambda root: None)   # ohne eingebauten Fehler
case("Fall des Gottesnamens unbekannt", gottesname_falsch, "cases[RUT.4.11] braucht die Prüfsumme")
case("Fassung am Werkzeug vorbei geändert", bad_version, "ausserhalb von scripts/fassungen.py geändert")
case("Veröffentlichte Fassung verschwunden", lost_version, "dürfen nicht verschwinden")
case("Kern verweist auf NC", core_refs_nc, "verweist aus dem freien Kern auf NC-Datensatz")
case("Annotation fremdes Token", bad_annotation, "das nicht in TOKSET-SBLGNT-MRK-001 liegt")
case("Wörter nicht in der Folge des Texts", bad_order, "Reihenfolge der Tokens folgt nicht dem Text")
case("Bewertung unbekannte Lesart", bad_assessment, "unbekannte Lesart")
case("Bibelstelle nicht kanonisch", bad_ref, "to_ref")
case("Hintergrundnotiz ohne Text", bad_background, "background_note ohne text_de")
case("Worterklärung mit doppeltem Vers", bad_word_note, "references braucht einzelne, gültige Verse")
case("Worterklärung ohne Wort im Urtext", bad_word_note, "Worterklärung ohne terms")
case("Hintergrundnotiz ohne Kontext", bad_background, "ist kein context-Datensatz")
case("Entscheidung ohne Zieltext", bad_decision, "Zieltext nicht in der Übersetzung")
case("Entscheidung unbekannte Art", bad_decision, "unbekannte Art")
case("Entscheidung falsches Griechisch", bad_decision, "nicht im Vers")
case("Stellen-Marke nicht kanonisch", bad_mark, "keine kanonische Stelle")
case("Stellen-Marke falsch gebaut", short_mark, "[[MAT.6.3-4]] ist keine kanonische Stelle")
case("Überschneidung gleicher Sprache", overlap, "Überschneidung gleicher Sprache")
case("Lokalisierung Listenlänge", bad_localization, "passt nicht zum Original")
case("Lokalisierung unbekanntes Feld", bad_localization, "fehlt im Original")
with arbeitskopie() as root:
    stale_localization(root)
    res = run(root)
    assert res.returncode == 0 and "FIND-LP-0001.json: Feld claim_de veraltet" in res.stdout, res.stdout[-500:]
    sys.path.insert(0, str(ROOT / "scripts"))
    import localizations
    assert "claim_de" not in localizations.load_all(root).get("FIND-LP-0001", {}).get("gsw", {}), "veraltetes Feld ausgeliefert"
def uncatalogued(root):
    p = root / "data/sources/SRC-LUTHER-1912.json"
    d = json.loads(p.read_text())
    d["catalog"]["urls"] = []
    write(p, d)


def used_without_files(root):
    p = root / "data/sources/SRC-STEP-TVTMS.json"
    d = json.loads(p.read_text())
    d["catalog"]["used_in"] = ["data/versification/NICHTS-*.json"]
    write(p, d)


def nc_in_core(root):
    p = root / "data/sources/SRC-ETCBC-DSS.json"
    d = json.loads(p.read_text())
    d["catalog"].update({"use": "used", "used_in": ["data/versification/VRS-TVTMS-*.json"]})
    write(p, d)


def bad_weiterdenken(root):
    p = root / "data/reflections/REFL-LUK-0007.json"
    d = json.loads(p.read_text())
    d.update({"question_de": "Keine Frage.", "process": "PROC-WEITERDENKEN@9.9", "subject": "FIND-LUK-0508"})
    write(p, d)
    p = root / "data/receptions/RCPT-LUK-0001.json"
    d = json.loads(p.read_text())
    d.update({"tradition": "unbekannt", "source_check": {"result": "ok"}})
    write(p, d)


def bad_zitate(root):
    """Zitate nicht wörtlich (Hochdeutsch, Mundart, Kernaussage) und unvollständiger Prüfvermerk."""
    def upd(rel, f):
        p = root / rel
        d = json.loads(p.read_text())
        f(d)
        write(p, d)
    upd("data/reflections/REFL-LUK-0017.json", lambda d: d.update({"question_de": "Was heisst «Wie wird das passieren?» hier?"}))
    upd("data/localizations/gsw-u-sd-chzh/L10N-GSW-ZH-REFL-LUK-0018.json",
        lambda d: d["fields"].update({"question_de": "Was heisst «Bei Gott ist nichts unmöglich»?"}))
    upd("data/core-analyses/CORE-LUK-015-011-032.json", lambda d: d.update({"gist_de": "Der Vater sagt: «Ich renne dir entgegen.»"}))
    upd("data/reflections/REFL-LUK-0020.json", lambda d: d.update({"check": {**d["check"], "result": "ok"}}))
    upd("data/reflections/REFL-LUK-0021.json", lambda d: d.update({"check": {k: v for k, v in d["check"].items() if k != "limits_de"}}))


def strittig(root, beurteilt):
    """Rut 4 nach Regelstand 1.4: strittige Stellen des UBS-Berichts beurteilt (oder nicht)."""
    p = root / "data/translations/TRANS-RUT-004-001-022-DE-WORKING.json"
    d = json.loads(p.read_text())
    d["version"].update({"process": ["PROC-UEBERSETZUNG@1.4"], "sources": ["SRC-UBS-HOTTP"] if beurteilt else ["SRC-SWETE"]})
    for e in d["decisions"]:   # der Fall bringt seine eigenen Beurteilungen mit; die echten und die früheren Fassungen gehören nicht dazu
        e.pop("disputed", None)
    (root / "data/versions" / f"{p.stem}.jsonl").unlink(missing_ok=True)
    bericht = json.loads((root / "data/textual-decisions/HOTTP-RUT.json").read_text())["entries"]
    im_kapitel = {f"HOTTP-RUT:{k}": e["refs"] for k, e in bericht.items() if e["refs"][0].startswith("RUT.4.")}
    x = next(k for k, v in im_kapitel.items() if v == ["RUT.4.4"])
    entscheid = next(e for e in d["decisions"] if e["reference"] == "RUT.4.4" and e.get("other_options"))
    if beurteilt:
        entscheid["disputed"] = [x]
        d["disputed_unchanged"] = [k for k in im_kapitel if k != x]
    else:
        falsch = next(e for e in d["decisions"] if e["reference"] != "RUT.4.4" and not e.get("other_options"))
        falsch["disputed"] = [x]
        d["disputed_unchanged"] = ["HOTTP-RUT:99999"]
    write(p, d)


def bad_strittig(root):
    strittig(root, False)


def bad_versbestand(root):
    """Kennzeichnung ⟦ ⟧ und Bestand der Verse gegen die Regel (docs/VERSBESTAND.md)."""
    for rel, verse in (("MRK-016-001-020-DE", {"MRK.16.9": lambda t: t.replace("⟦", "")}), ("MAT-012-001-050-GSW-ZH", {"MAT.12.47": lambda t: f"⟦{t}⟧"}),
                       ("MRK-007-001-037-DE", {"MRK.7.16": lambda t: "Wenn jemand Ohren hat, um zu hören, der höre!"}),
                       ("RUT-004-001-022-DE", {"RUT.4.12": lambda t: f"⟦{t}⟧"})):
        p = root / f"data/translations/TRANS-{rel}-WORKING.json"
        d = json.loads(p.read_text())
        for ref, f in verse.items():
            d["text_by_reference"][ref] = f(d["text_by_reference"].get(ref, ""))
        write(p, d)


def bad_rede(root):
    """Anführungszeichen der wörtlichen Rede (docs/UEBERSETZEN.md, «Wörtliche Rede»)."""
    p = root / "data/translations/TRANS-RUT-004-001-022-DE-WORKING.json"
    d = json.loads(p.read_text())
    T = d["text_by_reference"]
    T["RUT.4.2"] = T["RUT.4.2"].replace("hierher!»", "hierher!")
    T["RUT.4.5"] = T["RUT.4.5"].replace("sagte Boas: «", "sagte Boas: ")
    write(p, d)


def good_weiterdenken(root):
    """Zulässig: Frage endet mit «…?», Tradition church_teaching, Stelle in einem Werktitel, Zitat aus unübersetztem Buch."""
    def upd(rel, f):
        p = root / rel
        d = json.loads(p.read_text())
        f(d)
        write(p, d)
    upd("data/reflections/REFL-LUK-0017.json", lambda d: d.update({"question_de": "Warum fragt Maria: «Wie wird das geschehen?»"}))
    upd("data/receptions/RCPT-LUK-0001.json", lambda d: d.update({"tradition": "church_teaching"}))
    upd("data/receptions/RCPT-LUK-0002.json", lambda d: d.update({"text_de": d["text_de"] + " Vgl. Polykarp, Brief an die Philipper 7,1."}))
    upd("data/reflections/REFL-LUK-0023.json", lambda d: d.update({"note_de": f"Vgl. «Erfundenes Zitat zur Probe» ([[{UNUEBERSETZT}.1.1]])."}))


case("Frage ohne Fragezeichen", bad_weiterdenken, "question_de fehlt oder ist keine Frage")
case("Zitat nicht wörtlich (Hochdeutsch)", bad_zitate, "REFL-LUK-0017.json: question_de: Zitat «Wie wird das passieren?» steht nicht wörtlich")
case("Zitat nicht wörtlich (Mundart)", bad_zitate, "L10N-GSW-ZH-REFL-LUK-0018.json: question_de: Zitat «Bei Gott ist nichts unmöglich» steht nicht wörtlich im Bibeltext der Stelle (Schicht gsw)")
case("Zitat nicht wörtlich (Kernaussage)", bad_zitate, "CORE-LUK-015-011-032.json: gist_de: Zitat «Ich renne dir entgegen.» steht nicht wörtlich")
case("Prüfvermerk mit ungültigem Ergebnis", bad_zitate, "REFL-LUK-0020.json: check.result: Wert 'ok' nicht erlaubt")
case("Prüfvermerk ohne Grenzen", bad_zitate, "REFL-LUK-0021.json: check: Pflichtfeld 'limits_de' fehlt")
with arbeitskopie() as root:
    good_weiterdenken(root)
    strittig(root, True)
    res = run(root)
    out = res.stdout + res.stderr
    assert res.returncode == 0, ("zulässige Weiterdenken-Fälle", out[-800:])
    assert "reflections/REFL-LUK-0017.json" not in out, ("Frage mit «…?» oder Zitat gemeldet", out[-800:])
    assert "Philipper 7,1" not in out, ("Stelle im Werktitel als fehlende Marke gemeldet", out[-800:])
    assert re.search(r"WARN: data/reflections/REFL-LUK-0023\.json: note_de: Zitat «Erfundenes Zitat zur Probe».*nicht übersetzt", out), ("Zitat aus unübersetztem Buch nur als Hinweis", out[-800:])
case("Strittige Stelle nicht beurteilt", bad_strittig, "nicht beurteilt (decisions[].disputed oder disputed_unchanged)")
case("Strittige Stelle beim falschen Vers", bad_strittig, "gehört nicht zu RUT.4.")
case("Strittige Stelle ohne andere Möglichkeit", bad_strittig, "strittige Stelle ohne andere Möglichkeit")
case("Strittige Stelle unbekannt", bad_strittig, "strittige Stelle HOTTP-RUT:99999 gibt es in diesem Abschnitt nicht")
case("Vers fehlt in den ältesten Handschriften, ohne Kennzeichnung", bad_versbestand, "MRK.16.9: fehlt in beiden ältesten Handschriften, steht aber nicht in ⟦ ⟧")
case("Rede nicht geschlossen", bad_rede, "RUT.4.3: « steht auf Ebene 2, dort gehört ‹ hin (offen seit RUT.4.2: Schluss fehlt?) (DE)")
case("Redeeinleitung ohne Zeichen", bad_rede, "RUT.4.5: nach «Da sagte Boas:» beginnt eine Rede ohne Anführungszeichen (DE)")
case("Kennzeichnung geht nicht auf", bad_versbestand, "MRK.16.20: ⟦ ⟧ gehen nicht auf")
case("Kennzeichnung ohne Grund", bad_versbestand, "MAT.12.47: steht in ⟦ ⟧, fehlt aber nicht in beiden ältesten Handschriften")
case("Kennzeichnung im Alten Testament ohne Grund", bad_versbestand, "RUT.4.12: steht in ⟦ ⟧, fehlt aber nach dem UBS-Bericht nicht in fast allen hebräischen Handschriften")
case("Vers im Lesetext, den nur spätere Handschriften haben", bad_versbestand, "MRK.7.16: steht im Lesetext, gehört aber nur zum Vers")
case("Strittige Stellen ohne Quelle", bad_strittig, "version.sources ohne SRC-UBS-HOTTP")
case("Prozessfassung unbekannt", bad_weiterdenken, "process 'PROC-WEITERDENKEN@9.9' unbekannt")
case("Frage zu einem Befund", bad_weiterdenken, "subject muss eine Texteinheit")
case("Rezeption unbekannte Tradition", bad_weiterdenken, "tradition 'unbekannt' unbekannt")
case("Rezeption Quellenprüfung unvollständig", bad_weiterdenken, "source_check braucht")
case("Herkunft nicht im Quellenkatalog", uncatalogued, "fehlt im Quellenkatalog")
case("Verwendete Quelle ohne Dateien", used_without_files, "passt auf keine Datei")
case("NC-Quelle im freien Kern", nc_in_core, "nicht kommerzielle Quelle im freien Kern")


# Wörtliche Rede ohne Umweg über die Dateien: Bücher mit zwei Kapiteln
def _rede(de, gsw=None):
    return rede.pruefe({("RUT", l): {f"RUT.{k}": t for k, t in V.items()} for l, V in (("DE", de), ("GSW-ZH", gsw)) if V}, {"RUT": 2})


LANG = {"1.1": "Er sagte: «Geh!", "2.1": "Er sagte zu mir: ‹Komm! Es heisst: „Eil!“›»"}
assert _rede(LANG, LANG) == [], ("Rede über Kapitel, drei Ebenen", _rede(LANG, LANG))
assert _rede({"1.1": "Er sagte: «Geh!"}) == [], "offene Rede am Rand eines teilweise übersetzten Buchs"
assert "wird nicht geschlossen" in _rede({"1.1": "Er sagte: «Geh!", "2.1": "Und er ging."})[0]
assert "die nicht begonnen hat" in _rede({"1.1": "Geh!»"})[0]
assert _rede({"1.1": "«Amen, ich sage euch: Geht! So spricht JHWH: Geht!»"}) == [], "Ankündigung der eigenen Worte, Botenformel"
assert _rede({"1.1": "Er sagte: «Geh!»"}, {"1.1": "Er hät gseit: ‹Gang!›"})[-1] == "RUT.1.1: Zeichen «» (DE), ‹› (GSW-ZH)"
VIERTE = {"1.1": "Er sagte: «Sag: ‹So spricht JHWH: „Hört nicht auf die Leute,", "1.2": "die zu euch sagen: Ihr werdet nicht dienen!“›»"}
assert _rede(VIERTE, VIERTE) == [], ("vierte Ebene ohne Zeichen (JER 27,9)", _rede(VIERTE, VIERTE))
assert "ohne Anführungszeichen" in _rede({"1.1": "Er sagte: «Sag: ‹Die Leute sagen: Ihr werdet nicht dienen!›»"})[0], "dritte Ebene braucht Zeichen"
assert "ohne Anführungszeichen" in _rede({"1.1": "«Sag: ‹Hört: „Geht!“›» Da sagte Boas: Geht!"})[0], "nach dem Schluss der Rede zählt wieder die erste Ebene"
assert _rede({"1.1": "Der Ort heisst «Golgota»."}, {"1.1": "De Ort heisst Golgota."}) == [], "einzelne Wörter dürfen abweichen"

code_, grund_ = GRUND.result()
assert code_ == 0, ("Ausschnitt ohne eingebauten Fehler", grund_[-2000:])
for name_, mutate_, expect_ in FAELLE:
    assert expect_ not in grund_, (name_, "Meldung kommt auch ohne den eingebauten Fehler")
    code_, out_ = LAEUFE[mutate_].result()
    assert code_ != 0 and expect_ in out_, (name_, out_[-500:])
print("PASS: validator negative tests (NC-Trennung, Annotation, Bewertung, Bibelstelle, Hintergrund, Übersetzungsentscheidung, Lokalisierung inkl. veraltet, Stellen-Marken, Überschneidung, Quellenkatalog, Weiterdenken inkl. Zitate wörtlich, Prüfvermerk, strittige Stellen des AT, «…?», Kirchliche Lehre, Werktitel)")
