"""Negativtests für scripts/validate.py: Kopie der Daten mit gezielt eingebauten Fehlern."""
import atexit
import contextlib
import json
import os
import pathlib
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402

UEBERSETZT = {p.name.split("-")[1] for p in (ROOT / "data/translations").glob("TRANS-*-WORKING.json")}
# Beispiel für ein Buch ohne eigene Übersetzung; None, sobald alle Bücher übersetzt sind
UNUEBERSETZT = next((b[0] for b in refs.BOOKS if b[0] not in UEBERSETZT), None)


def run(root):
    return subprocess.run([sys.executable, str(ROOT / "scripts/validate.py")], capture_output=True, text=True,
                          env={**os.environ, "BIBLE_APP_ROOT": str(root)})


ORDNER = ("data", "data-nc", "vendor", "app/lesefluss/welt")


def _vorlage():
    """Einmal angelegte Vorlage für die Kopien. Von Büchern ohne eigene Übersetzung bleiben Token- und Annotationssätze als leere Hüllen
    (alle IDs vorhanden, keine Wörter), und ihre Lesarten, die auf diese Wörter verweisen, fehlen (Apparat, Bewertung der Ausgaben,
    STEPBible): Kein Negativtest berührt sie, und jede Kopie wäre sonst mehr als doppelt so gross. Die vollständigen
    Daten prüft scripts/validate.py selbst; dass die Vorlage für sich fehlerfrei ist, zeigt der Lauf mit den zulässigen Fällen."""
    ziel = pathlib.Path(tempfile.mkdtemp(prefix="bible-vorlage-"))
    atexit.register(shutil.rmtree, ziel, ignore_errors=True)
    for d in ORDNER:
        shutil.copytree(ROOT / d, ziel / d)
    for ordner, feld, leer in (("tokens", "tokens", []), ("annotations", "entries", {})):
        for p in (ziel / "data" / ordner).glob("*.json"):
            if re.search(r"(?:SBLGNT|WLC|TAGNT)-([1-3]?[A-Z]{2,3})-", p.name).group(1) not in UEBERSETZT:
                write(p, {**json.loads(p.read_text(encoding="utf-8")), feld: leer})
    for muster in ("variants/sblgntapp-*", "assessments/edition-agreement-*", "tagged-alignments/TALIGN-*.json"):
        for p in (ziel / "data").glob(muster):
            if p.stem.rsplit("-", 1)[1].upper() not in UEBERSETZT:
                shutil.rmtree(p) if p.is_dir() else p.unlink()
    for p in ziel.rglob("*"):
        if p.is_file():
            p.chmod(0o444)   # wer an write() vorbei in eine Kopie schreibt, scheitert, statt die Vorlage zu verändern
    return ziel


FREI, ANLEGEN = queue.LifoQueue(), threading.Lock()


def _dateien(root):
    return {os.path.relpath(os.path.join(o, f), root): os.stat(os.path.join(o, f)).st_ino
            for d in ORDNER for o, _, fs in os.walk(root / d) for f in fs}


@contextlib.contextmanager
def arbeitskopie():
    """Eigener Ordnerbaum mit festen Verweisen auf die Dateien der Vorlage: gleicher Inhalt, ohne ihn zu kopieren. Nach dem Lauf wird
    jede Datei, die nicht mehr die der Vorlage ist (geändert, neu oder gelöscht), zurückgesetzt; der Baum dient dem nächsten Fall."""
    try:
        root = FREI.get_nowait()
    except queue.Empty:
        with ANLEGEN:   # nacheinander: gleichzeitiges Anlegen bremst sich gegenseitig
            root = pathlib.Path(tempfile.mkdtemp(prefix="bible-kopie-"))
            atexit.register(shutil.rmtree, root, ignore_errors=True)
            for d in ORDNER:
                shutil.copytree(VORLAGE / d, root / d, copy_function=os.link)
    try:
        yield root
    finally:
        ist = _dateien(root)
        for rel in ist.keys() | SOLL.keys():
            if ist.get(rel) != SOLL.get(rel):
                (root / rel).unlink(missing_ok=True)
                if rel in SOLL:
                    os.link(VORLAGE / rel, root / rel)
        assert _dateien(root) == SOLL, "Kopie nicht zurückgesetzt"
        FREI.put(root)


# Je eingebauter Fehler (mutate) eine eigene Kopie der Daten und ein Lauf, vier gleichzeitig; mehrere Fälle können denselben Lauf auswerten.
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
    """Schreibt immer eine neue Datei: Die Kopien teilen sich ihre Dateien mit der Vorlage (siehe arbeitskopie)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.unlink(missing_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")


VORLAGE = _vorlage()
SOLL = _dateien(VORLAGE)


def core_refs_nc(root):
    write(root / "data-nc/x/SRC-NC-TEST.json", {"id": "SRC-NC-TEST", "type": "source", "status": "draft", "tags": []})
    p = root / "data/works/WORK-MRK.json"
    d = json.loads(p.read_text())
    d["related"] = ["SRC-NC-TEST"]
    write(p, d)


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


baseline = run(ROOT)
assert baseline.returncode == 0, baseline.stdout + baseline.stderr
case("Fassung am Werkzeug vorbei geändert", bad_version, "ausserhalb von scripts/fassungen.py geändert")
case("Veröffentlichte Fassung verschwunden", lost_version, "dürfen nicht verschwinden")
case("Kern verweist auf NC", core_refs_nc, "verweist aus dem freien Kern auf NC-Datensatz")
case("Annotation fremdes Token", bad_annotation, "das nicht in TOKSET-SBLGNT-MRK-001 liegt")
case("Wörter nicht in der Folge des Texts", bad_order, "Reihenfolge der Tokens folgt nicht dem Text")
case("Bewertung unbekannte Lesart", bad_assessment, "unbekannte Lesart")
case("Bibelstelle nicht kanonisch", bad_ref, "to_ref")
case("Hintergrundnotiz ohne Text", bad_background, "background_note ohne text_de")
case("Hintergrundnotiz ohne Kontext", bad_background, "ist kein context-Datensatz")
case("Entscheidung ohne Zieltext", bad_decision, "Zieltext nicht in der Übersetzung")
case("Entscheidung unbekannte Art", bad_decision, "unbekannte Art")
case("Entscheidung falsches Griechisch", bad_decision, "nicht im Vers")
case("Stellen-Marke nicht kanonisch", bad_mark, "keine kanonische Stelle")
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
                       ("MRK-007-001-037-DE", {"MRK.7.16": lambda t: "Wenn jemand Ohren hat, um zu hören, der höre!"})):
        p = root / f"data/translations/TRANS-{rel}-WORKING.json"
        d = json.loads(p.read_text())
        for ref, f in verse.items():
            d["text_by_reference"][ref] = f(d["text_by_reference"].get(ref, ""))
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
    upd("data/reflections/REFL-LUK-0023.json", lambda d: d.update({"note_de": f"Vgl. «Erfundenes Zitat zur Probe» ([[{UNUEBERSETZT}.1.1]])."} if UNUEBERSETZT else {}))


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
    assert not UNUEBERSETZT or re.search(r"WARN: data/reflections/REFL-LUK-0023\.json: note_de: Zitat «Erfundenes Zitat zur Probe».*nicht übersetzt", out), ("Zitat aus unübersetztem Buch nur als Hinweis", out[-800:])
case("Strittige Stelle nicht beurteilt", bad_strittig, "nicht beurteilt (decisions[].disputed oder disputed_unchanged)")
case("Strittige Stelle beim falschen Vers", bad_strittig, "gehört nicht zu RUT.4.")
case("Strittige Stelle ohne andere Möglichkeit", bad_strittig, "strittige Stelle ohne andere Möglichkeit")
case("Strittige Stelle unbekannt", bad_strittig, "strittige Stelle HOTTP-RUT:99999 gibt es in diesem Abschnitt nicht")
case("Vers fehlt in den ältesten Handschriften, ohne Kennzeichnung", bad_versbestand, "MRK.16.9: fehlt in beiden ältesten Handschriften, steht aber nicht in ⟦ ⟧")
case("Kennzeichnung geht nicht auf", bad_versbestand, "MRK.16.20: ⟦ ⟧ gehen nicht auf")
case("Kennzeichnung ohne Grund", bad_versbestand, "MAT.12.47: steht in ⟦ ⟧, fehlt aber nicht in beiden ältesten Handschriften")
case("Vers im Lesetext, den nur spätere Handschriften haben", bad_versbestand, "MRK.7.16: steht im Lesetext, gehört aber nur zum Vers")
case("Strittige Stellen ohne Quelle", bad_strittig, "version.sources ohne SRC-UBS-HOTTP")
case("Prozessfassung unbekannt", bad_weiterdenken, "process 'PROC-WEITERDENKEN@9.9' unbekannt")
case("Frage zu einem Befund", bad_weiterdenken, "subject muss eine Texteinheit")
case("Rezeption unbekannte Tradition", bad_weiterdenken, "tradition 'unbekannt' unbekannt")
case("Rezeption Quellenprüfung unvollständig", bad_weiterdenken, "source_check braucht")
case("Herkunft nicht im Quellenkatalog", uncatalogued, "fehlt im Quellenkatalog")
case("Verwendete Quelle ohne Dateien", used_without_files, "passt auf keine Datei")
case("NC-Quelle im freien Kern", nc_in_core, "nicht kommerzielle Quelle im freien Kern")



for name_, mutate_, expect_ in FAELLE:
    code_, out_ = LAEUFE[mutate_].result()
    assert code_ != 0 and expect_ in out_, (name_, out_[-500:])
print("PASS: validator negative tests (NC-Trennung, Annotation, Bewertung, Bibelstelle, Hintergrund, Übersetzungsentscheidung, Lokalisierung inkl. veraltet, Stellen-Marken, Überschneidung, Quellenkatalog, Weiterdenken inkl. Zitate wörtlich, Prüfvermerk, strittige Stellen des AT, «…?», Kirchliche Lehre, Werktitel)")
