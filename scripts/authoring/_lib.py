"""Hilfen für Autorenwerkzeuge: Übersetzung mit Wortzuordnung in einer Auszeichnung, Datensätze schreiben,
Lokalisierungen anlegen.

Auszeichnung je Vers (Zielsprache in der Reihenfolge des Übersetzungstexts):
    «Paulus{1}, [ein Knecht]{2} Gottes{3}, … ~5»
- ``Wort{n}`` bzw. ``[mehrere Wörter]{n}`` ordnet den Zieltext den Tokens n (Position im Vers) zu; mehrere Tokens
  ``{3,4}`` oder ``{3-5}``.
- Erscheint dieselbe Tokengruppe an mehreren Stellen («hat … gesagt»), wird sie zu einer Zuordnung «hat … gesagt».
- Text ohne Klammern sind Ergänzungen der Zielsprache (z. B. Artikel); sie gehören zum Übersetzungstext.
- ``~n`` (am Ende) bzw. ``~n(Hinweis)``: Token n ist nicht eigens wiedergegeben; mehrere mit ``~8,9(Hinweis)`` oder ``~8-10``.
- ``{n:idiom}``: Zuordnung als Redewendung (kind idiom).
Der Übersetzungstext entsteht aus der Auszeichnung; so stimmen Text und Wortzuordnung immer überein.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))
import fassungen  # noqa: E402
import localizations  # noqa: E402

GROUP = re.compile(r"\[([^\]]+)\]\{([^}]+)\}|([^\s\[\]{}~]+?)\{([^}]+)\}")
SKIP = re.compile(r"\s*~(\d+(?:[,-]\d+)*)(?:\(([^)]*)\))?")


def _positions(spec):
    kind = "phrase"
    if ":" in spec:
        spec, kind = spec.split(":", 1)
    out = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return tuple(out), kind


def parse(markup):
    """-> (Text, [(Positionen, Zieltext, Art)], {Position: Hinweis} für nicht Wiedergegebenes)"""
    skips = {}
    body = markup
    for m in list(SKIP.finditer(markup)):
        for n in _positions(m.group(1))[0]:
            skips[n] = m.group(2) or None
    # Steht nach der Anmerkung direkt ein Wort, fehlt in der Quelle der Abstand: ergänzen, sonst kleben zwei Wörter zusammen
    body = SKIP.sub(lambda m: "" if re.match(r"[\s,.;:!?»›“”)]|$", markup[m.end():]) or re.search(r"(?:^|[«‹„(])$", markup[:m.start()]) else " ", markup).strip()
    body = re.sub(r"([«‹„(])\s+", r"\1", body)
    links, order = {}, []

    def repl(m):
        target = m.group(1) or m.group(3)
        lead = ""
        if m.group(3):  # vorangestellte Satzzeichen («, „, () gehören zum Text, nicht zur Zuordnung
            lead = re.match(r"^[«»‹›„“\"'(–-]*", target).group(0)
            target = target[len(lead):]
        pos, kind = _positions(m.group(2) or m.group(4))
        if pos not in links:
            links[pos] = {"targets": [], "kind": kind}
            order.append(pos)
        links[pos]["targets"].append(target)
        if kind != "phrase":
            links[pos]["kind"] = kind
        return lead + target

    text = GROUP.sub(repl, body)
    text = re.sub(r"\s+", " ", text).strip()
    return text, [(p, " … ".join(links[p]["targets"]), links[p]["kind"]) for p in order], skips


def alignment_entries(ref, markup, tokens, tokid):
    """tokens: {Position: Wortlaut}; tokid(Position) -> Token-ID."""
    text, links, skips = parse(markup)
    used = [p for pos, _, _ in links for p in pos]
    dup = {p for p in used if used.count(p) > 1}
    if dup:
        raise SystemExit(f"{ref}: Tokens mehrfach: {sorted(dup)}")
    missing = sorted(set(tokens) - set(used) - set(skips))
    extra = sorted((set(used) | set(skips)) - set(tokens))
    if missing or extra:
        raise SystemExit(f"{ref}: ohne Zuordnung {missing}, unbekannt {extra}")
    out = []
    for pos, target, kind in links:
        e = {"reference": ref, "source_tokens": [tokid(p) for p in pos], "source": " ".join(tokens[p] for p in pos),
             "target": target, "kind": "idiom" if kind == "idiom" else ("lexical" if len(pos) == 1 else "phrase")}
        for part in target.split(" … "):
            if part not in text:
                raise SystemExit(f"{ref}: Zieltext {part!r} nicht im Vers")
        out.append(e)
    for p, note in sorted(skips.items()):
        out.append({"reference": ref, "source_tokens": [tokid(p)], "source": tokens[p], "target": None,
                    "kind": "untranslated", "note": note or "nicht eigens wiedergegeben"})
    out.sort(key=lambda e: min(int(t.rsplit("-", 1)[1]) for t in e["source_tokens"]))
    return text, out


SUMMARY_SRC = pathlib.Path(os.environ.get("BIBLE_SUMMARY_SRC") or ROOT / "scripts/authoring/zusammenfassungen_daten")  # Entwürfe: anderer Ordner
_OVERRIDES = None


def eigene_dateien(ordner):
    """Eingabedateien eines Ordners. Ist BIBLE_KAPITEL gesetzt («ACT-003,ACT-004», durch scripts/auftrag.py), bleiben die Kapiteldateien
    anderer Bearbeiter weg: Sie können gerade halb geschrieben sein. Eine unlesbare Datei wird mit Namen gemeldet."""
    nur = os.environ.get("BIBLE_KAPITEL")
    for f in sorted(ordner.glob("*.json")):
        if nur and "-" in f.stem and f.stem not in nur.split(","):
            continue
        try:
            inhalt = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise SystemExit(f"FEHLER: {f.name} ist kein gültiges JSON: {e}")
        yield f, inhalt


def auswahl(argv):
    """Bücher und Kapitel der Befehlszeile. Geschrieben wird nur, was genannt ist: Der ganze Bestand braucht --alle.
    Leere Liste = alle Bücher, möglich nur mit --alle oder --check (schreibt nichts)."""
    fremd = [a for a in argv if a.startswith("-") and a not in ("--alle", "--check")]
    buecher = [a for a in argv if not a.startswith("-")]
    if fremd:
        raise SystemExit(f"FEHLER: unbekannte Angabe {', '.join(fremd)}; es gibt --alle und --check. Nichts geschrieben.")
    if buecher and "--alle" in argv:
        raise SystemExit("FEHLER: entweder Bücher nennen oder --alle, nicht beides. Nichts geschrieben.")
    if not buecher and not {"--alle", "--check"} & set(argv):
        raise SystemExit("FEHLER: Buch oder Kapitel nennen, z. B. RUT oder ACT-003. Für alle Bücher --alle, nur prüfen mit --check. Nichts geschrieben.")
    return buecher


def load_summary_overrides():
    """Zusammenfassungen aus der Kernanalyse (scripts/authoring/zusammenfassungen.py): {Datensatz-ID: Eintrag}."""
    global _OVERRIDES
    if _OVERRIDES is None:
        _OVERRIDES = {}
        for f, inhalt in eigene_dateien(SUMMARY_SRC):
            for i, e in enumerate(inhalt):
                if not {"core", "ids", "de", "gsw"} <= set(e):
                    raise SystemExit(f"FEHLER: {f.name}, Eintrag {i + 1}: core, ids, de und gsw nötig")
                for rid in e["ids"]:
                    _OVERRIDES[rid] = e
    return _OVERRIDES


def summary_override(rec):
    """Ältere Autorenwerkzeuge schreiben Zusammenfassungen selbst; liegt eine neue aus der Kernanalyse vor, gilt sie,
    samt Urheberangabe, revision_log-Grund und core_basis, die zusammenfassungen.py gesetzt hat."""
    e = load_summary_overrides().get(rec.get("id"))
    if not e or rec.get("type") not in ("text_unit", "summary"):
        return rec
    path = next((p for p in D.rglob(f"{rec['id']}.json") if "localizations" not in p.parts), None)
    cur = json.loads(path.read_text(encoding="utf-8")) if path else {}
    field, auth = ("summary_de", "summary_authorship_de") if rec["type"] == "text_unit" else ("text_de", "authorship_de")
    rec[field] = e["de"]
    for k in (auth, "core_basis"):
        if k in cur:
            rec[k] = cur[k]
    return rec


def write(path, rec, change_de="Inhalt überarbeitet"):
    """Schreibt nur bei inhaltlicher Änderung. Bei eigenen Übersetzungen und Wortzuordnungen kommt die veröffentlichte Fassung nach
    data/versions/ (scripts/fassungen.py), bei allen anderen Datensätzen kommen die früheren Werte ins revision_log."""
    rec = summary_override(rec)
    path = pathlib.Path(path)
    if fassungen.versioniert(rec):
        return fassungen.speichere(path, rec, os.environ.get("BIBLE_REVISION_REASON") or change_de, D.parent)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        old = json.loads(path.read_text(encoding="utf-8"))
        cmp = lambda r: {k: v for k, v in r.items() if k not in ("revision_log", "knowledge")}
        if cmp(old) == cmp(rec):
            return False
        prev = {k: v for k, v in cmp(old).items() if cmp(rec).get(k) != v}
        # Datum und Grund einer Überarbeitung lassen sich für einen Lauf setzen (z. B. Sprachprüfung):
        # BIBLE_REVISION_DATE=2026-10-14 BIBLE_REVISION_REASON="Sprachprüfung: …" python3 scripts/authoring/<werkzeug>.py
        rec["revision_log"] = old.get("revision_log", []) + [{
            "date": os.environ.get("BIBLE_REVISION_DATE") or datetime.date.today().isoformat(),
            "change_de": os.environ.get("BIBLE_REVISION_REASON") or change_de, "previous": prev}]
        wissen = old.get("knowledge", rec.get("knowledge"))
        if wissen is not None:   # Datensätze ohne das Feld bekommen kein leeres
            rec["knowledge"] = wissen
    neu = path.with_name(f".{path.name}.{os.getpid()}")   # unteilbar ersetzen: andere Bearbeiter lesen denselben Ordner
    neu.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(neu, path)
    return True


def localize(rid, original, fields, lang, code, ctx, authorship, date):
    """Lokalisierung eines Originaldatensatzes schreiben (Feldnamen wie im Original)."""
    e = load_summary_overrides().get(rid)
    if e and lang == "gsw-u-sd-chzh":
        for k in ("summary_de", "text_de"):
            if k in fields:
                fields[k] = e["gsw"]
                summary_override(original)
                lp = D / "localizations" / lang / f"{rid}.json"
                if lp.exists():
                    authorship = json.loads(lp.read_text(encoding="utf-8")).get("authorship_de", authorship)
    for k, v in fields.items():
        ov = [t.get("de") for t in original.get("terms", [])] if k == "terms" else original.get(k)
        if ov is None or type(ov) is not type(v) or (isinstance(v, list) and len(v) != len(ov)):
            raise SystemExit(f"{rid}: Feld {k} passt nicht zum Original")
    loc = {"id": f"L10N-{code}-{rid}", "type": "localization", "status": "draft", "tags": [], "localizes": rid,
           "language": lang, "target_context": ctx, "fields": fields,
           "source_fingerprint": {k: localizations.fingerprint(original.get(k)) for k in fields},
           "authorship_de": authorship, "review_de": "Noch keine muttersprachliche Prüfung dokumentiert.",
           "knowledge": {"asserted_at": date, "supersedes": None}}
    return write(D / "localizations" / lang / f"{rid}.json", loc, "Fassung erneuert")


def load_tokens(path):
    """-> (ID des Sets, {stelle: {nummer: token}}). Nummer = letzter Teil der Token-ID: Sie bleibt fest, auch wo «position»
    berichtigt wurde (Rut und Jona, 2026-12-27)."""
    t = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    by_ref = {}
    for k in t["tokens"]:
        by_ref.setdefault(k["reference"], {})[int(k["id"].rsplit("-", 1)[1])] = k
    return t["id"], by_ref
