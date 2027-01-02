#!/usr/bin/env python3
"""Technische Prüfung aller Datensätze in data/ (freier Kern) und data-nc/ (Studienschicht).

Prüft:
1. Schema (schema/record.schema.json) – ausgewertet wird die Teilmenge
   type, enum, pattern, required, properties, items, uniqueItems und lokale $ref.
2. Eindeutige IDs und definierte Tags.
3. Verweise auf andere Datensätze (inkl. Lesarten «VAR-…:R1» und Token-IDs) lösen auf.
4. Alle Bibelstellen sind kanonisch (docs/BIBELSTELLEN.md).
5. Alignments mit coverage = "complete": jedes Token im Bereich genau einmal zugeordnet,
   jeder Zieltext kommt im Wortlaut der verknüpften Übersetzung vor.
6. Annotationen verweisen nur auf Tokens des annotierten Token-Sets; Bewertungen auf
   vorhandene Variantenstellen und Lesarten.
7. Hintergrundnotizen (background_note) haben Thema, Text, Stelle, Herkunft und einen
   historischen Kontext.
8. Lokalisierungen (localization): Felder existieren im Original (gleicher Typ, gleiche Listenlänge);
   veraltete Felder (Original seit der Übersetzung geändert) werden als WARN gemeldet, nicht als Fehler.
9. Bibelstellen im Fliesstext: jede Marke [[…]] ist kanonisch; unmarkierte Stellen in deutscher Schreibweise
   werden als WARN gemeldet (scripts/prose_refs.py).
10. Arbeitsübersetzungen derselben Sprache überschneiden sich nicht (sonst wäre der Vorrang unklar).
11. Lizenzschichten: Datensätze in data/ verweisen nie auf Datensätze in data-nc/.
12. Weiterdenken (reflection, reception): ID, Bezug auf Texteinheit oder Zusammenfassung, Frage bzw. Tradition,
    Quellenprüfung wie bei Hintergrund, Prüfvermerk (`check`); Prozessverweise «PROC-…@Fassung» lösen auf.
13. Zitate in «…» in Fragen zum Weiterdenken (question_de, note_de) und Kernaussagen (gist_de) stehen wörtlich (Auslassungen
    mit …) im Bibeltext der Stelle: Hochdeutsch gegen die hochdeutsche, Lokalisierungen gegen die Arbeitsübersetzung ihrer
    Sprache (scripts/zitate.py). Zitate aus Stellen ohne Übersetzung in dieser Schicht nur als WARN.
14. Fassungen (scripts/fassungen.py): jede eigene Übersetzung und Wortzuordnung hat das Feld version; alle früheren Fassungen in
    data/versions/ lassen sich wiederherstellen, keine fehlt; Regelstand und Quellen lösen auf.

Ein PASS ist keine fachliche Freigabe. Nur Standardbibliothek.
"""
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__import__("os").environ.get("BIBLE_APP_ROOT") or pathlib.Path(__file__).resolve().parents[1])
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import refs  # noqa: E402
import gottesname  # noqa: E402
import localizations  # noqa: E402
import prose_refs  # noqa: E402
import versbestand  # noqa: E402
import zitate  # noqa: E402

SCHEMA = json.loads((pathlib.Path(__file__).resolve().parents[1] / "schema" / "record.schema.json").read_text(encoding="utf-8"))
TRADITIONS = tuple(SCHEMA["$defs"]["receptionTradition"]["enum"])
# Frage endet mit «?», auch vor schliessenden Anführungen («…?» bzw. «?»»)
QUESTION_END = re.compile(r"\?[»›“”\"']*$")

# Felder, die auf andere Datensätze verweisen
ID_FIELDS = ["witness", "target_context", "control_translation", "work", "primary_unit", "subject", "principle", "context", "from", "edition",
             "base_edition", "apparatus", "same_variation_unit_as", "incorporates", "based_on_edition",
             "based_on_tokens", "source_tokens_set", "target_translation", "bibliographic_source",
             "annotates", "supplements", "localizes", "method", "superseded_by", "annotation_moved_to", "based_on_annotation"]
ID_LIST_FIELDS = ["supplementary_tokens", "based_on", "derived_from", "outputs", "evidence_objects", "related", "imported_records", "parts",
                  "based_on_annotations"]
LAYERS = {"data": "core", "data-nc": "nc"}
READING_FIELDS = ["preferred_reading", "alternative", "based_on_variant"]
READING_LIST_FIELDS = ["follows_readings"]
# Felder mit Token-IDs (Tokens liegen innerhalb eines token_set)
TOKEN_LIST_FIELDS = ["base_tokens"]
# Felder mit Bibelstellen (siehe docs/BIBELSTELLEN.md)
REF_FIELDS = ["reference", "to_ref", "range"]
REF_LIST_FIELDS = ["evidence_refs", "imported_scope"]

JSON_TYPES = {"object": dict, "array": list, "string": str, "null": type(None),
              "boolean": bool, "integer": int, "number": (int, float)}


def check_schema(value, schema, path, errors):
    if "$ref" in schema:
        name = schema["$ref"].removeprefix("#/$defs/")
        schema = {**SCHEMA["$defs"][name], **{k: v for k, v in schema.items() if k != "$ref"}}
    if "type" in schema:
        types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(isinstance(value, JSON_TYPES[t]) and not (t in ("integer", "number") and isinstance(value, bool))
                   for t in types):
            errors.append(f"{path}: erwartet {'/'.join(types)}")
            return
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: Wert {value!r} nicht erlaubt")
    if "pattern" in schema and isinstance(value, str) and not re.search(schema["pattern"], value):
        errors.append(f"{path}: {value!r} passt nicht zu {schema['pattern']}")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: Pflichtfeld {key!r} fehlt")
        for key, sub in schema.get("properties", {}).items():
            if key in value:
                check_schema(value[key], sub, f"{path}.{key}", errors)
    if isinstance(value, list):
        if schema.get("uniqueItems") and len(value) != len({json.dumps(v, sort_keys=True) for v in value}):
            errors.append(f"{path}: doppelte Einträge")
        if "items" in schema:
            for i, item in enumerate(value):
                check_schema(item, schema["items"], f"{path}[{i}]", errors)


def strip_marks(word):
    """Vergleichsform eines griechischen Worts: NFC, ohne Apparatzeichen, Interpunktion und Elisionsvarianten."""
    import unicodedata
    w = unicodedata.normalize("NFC", word).replace("’", "ʼ").replace("'", "ʼ")
    return re.sub(r"[⸀-⸅]\d?|[,.·;:!?()—⟦⟧\[\]]", "", w)


def heb_cons(word):
    """Vergleichsform eines hebräischen Worts: nur Konsonanten (ohne Vokale, Akzente, Maqqef, Sof Pasuq)."""
    return re.sub(r"[^\u05D0-\u05EA]", "", word or "")


def arbeitstext(records, buch, _da={}):
    """[(Kapitel, Vers), Text] eines Buchs aus den hochdeutschen Arbeitsübersetzungen, in Reihenfolge."""
    if _da.get("von") is not records:
        _da.clear()
        _da["von"] = records
        for rid in sorted(x for x in records if x.startswith("TRANS-") and x.endswith("-DE-WORKING")):
            for ref, t in (records[rid][1].get("text_by_reference") or {}).items():
                b, c, v = ref.split(".")
                _da.setdefault(b, {}).setdefault((int(c), int(v)), t)
    return sorted(_da.get(buch, {}).items())


def main():
    errors = []
    warnings = []
    records = {}
    layer_of = {}
    paths = [(p, layer) for d, layer in LAYERS.items() if (ROOT / d).exists()
             for p in sorted((ROOT / d).rglob("*.json"))]
    for path, layer in paths:
        rel = path.relative_to(ROOT)
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: ungültiges JSON ({exc})")
            continue
        check_schema(record, SCHEMA, str(rel), errors)
        rid = record.get("id")
        if rid in records:
            errors.append(f"{rel}: doppelte ID {rid}")
        records[rid] = (rel, record)
        layer_of[rid] = layer

    tags = {rid for rid, (_, r) in records.items() if r.get("type") == "tag"}
    readings = {f"{rid}:{rd['reading_id']}" for rid, (_, r) in records.items()
                if r.get("type") == "variant" for rd in r.get("readings", [])}

    current_layer = {"value": "core"}

    def check_id(rel, field, target):
        if target is not None and target not in records:
            errors.append(f"{rel}: {field} verweist auf unbekannte ID {target!r}")
        elif target is not None and current_layer["value"] == "core" and layer_of.get(target) == "nc":
            errors.append(f"{rel}: {field} verweist aus dem freien Kern auf NC-Datensatz {target!r}")

    def check_reading(rel, field, target):
        if target is not None and target not in readings:
            errors.append(f"{rel}: {field} verweist auf unbekannte Lesart {target!r}")

    # Verszahlen der Navigationszählung (KJV, data/navigation): Stellen ausserhalb gelten als andere Versifikation
    nav = next((r for _, r in records.values() if r.get("type") == "navigation_structure"), None)
    verse_counts = {b["code"]: b["verses_per_chapter"] for b in (nav or {}).get("books", [])}
    current_record = {}

    def outside_nav(ref):
        for (b, c, v) in refs.parse(ref):
            if b in verse_counts and c and (c > len(verse_counts[b]) or (v and v > verse_counts[b][c - 1])):
                return True
        return False

    def check_ref(rel, field, value):
        try:
            refs.parse(value)
        except refs.RefError as exc:
            errors.append(f"{rel}: {field}: {exc}")
            return
        r = current_record.get("r") or {}
        declared = r.get("versification") or "KJV"
        if verse_counts and declared.startswith("KJV") and r.get("type") != "versification_map" and outside_nav(value):
            warnings.append(f"{rel}: {field} {value} gibt es in der Navigationszählung (KJV) nicht; andere Versifikation? "
                            "(Feld versification setzen oder Stelle umrechnen, siehe docs/BIBELSTELLEN.md)")

    tokens_by_set = {rid: r.get("tokens", []) for rid, (_, r) in records.items() if r.get("type") == "token_set"}
    token_sets = {rid: [t["id"] for t in r.get("tokens", [])]
                  for rid, (_, r) in records.items() if r.get("type") == "token_set"}
    token_ids = {}
    for set_id, ids in token_sets.items():
        for tid in ids:
            if tid in token_ids or tid in records:
                errors.append(f"Token-ID {tid} nicht eindeutig")
            token_ids[tid] = set_id

    def check_tokens(rel, field, ids):
        for tid in ids or []:
            if tid not in token_ids:
                errors.append(f"{rel}: {field} verweist auf unbekanntes Token {tid!r}")

    def check_alignment_coverage(rel, r):
        """coverage = complete: jedes Token des token_set im Bereich genau einmal; Zieltexte im Übersetzungstext."""
        start, end = refs.parse(r["reference"])
        in_scope = [t for s in [r.get("source_tokens_set"), *r.get("supplementary_tokens", [])] for t in token_sets.get(s, [])
                    if (start[1], start[2]) <= tuple(int(x) for x in t.rsplit("-", 3)[1:3]) <= (end[1], end[2])]
        used = [t for a in r.get("alignments", []) for t in a.get("source_tokens", [])]
        dupes = sorted({t for t in used if used.count(t) > 1})
        missing = [t for t in in_scope if t not in used]
        if dupes:
            errors.append(f"{rel}: Tokens mehrfach zugeordnet: {dupes[:5]}")
        if missing:
            errors.append(f"{rel}: Tokens ohne Zuordnung: {missing[:5]}")
        trans = records.get(r.get("target_translation"), (None, {}))[1].get("text_by_reference", {})
        for i, a in enumerate(r.get("alignments", [])):
            if a.get("target") is None:
                if a.get("kind") != "untranslated":
                    errors.append(f"{rel}: alignments[{i}] ohne target, aber nicht als untranslated markiert")
                continue
            text = trans.get(a.get("reference"), "")
            for part in a["target"].split(" … "):
                if part not in text:
                    errors.append(f"{rel}: alignments[{i}] Zieltext {part!r} nicht in Übersetzung {a.get('reference')}")

    ref_count = token_ref_count = 0
    token_set_members = {sid: set(ids) for sid, ids in token_sets.items()}
    annotation_count = assessment_count = 0
    for rid, (rel, r) in records.items():
        current_layer["value"] = layer_of[rid]
        current_record["r"] = r
        if r.get("type") == "summary" and r.get("group"):
            nav_groups = {g["id"] for _, nr in records.values() if nr.get("type") == "navigation_structure" for g in nr.get("groups", [])}
            if r["group"] not in nav_groups:
                errors.append(f"{rel}: group {r['group']!r} in keiner Navigationsstruktur")
        if r.get("type") == "translation":
            for i, dcs in enumerate(r.get("decisions", [])):
                if dcs.get("kind") not in ("literal", "adapted", "interpretive", "traditional"):
                    errors.append(f"{rel}: decisions[{i}] unbekannte Art {dcs.get('kind')!r}")
                if dcs.get("grc") and r.get("based_on_tokens") in token_sets:
                    vw = {strip_marks(t["word"]) for s in [r["based_on_tokens"], *r.get("supplementary_tokens", [])] for t in tokens_by_set.get(s, []) if t["reference"] == dcs.get("reference")}
                    missing = [x for x in dcs["grc"].split() if strip_marks(x) not in vw]
                    if missing:
                        errors.append(f"{rel}: decisions[{i}] griechische Wörter {missing} nicht im Vers {dcs.get('reference')}")
                if dcs.get("heb") and r.get("based_on_tokens") in token_sets:
                    vt = [t for t in tokens_by_set.get(r["based_on_tokens"], []) if t["reference"] == dcs.get("reference")]
                    forms = {heb_cons(t["word"]) for t in vt}
                    words = {}
                    for t in vt:
                        words[t.get("word_no")] = words.get(t.get("word_no"), "") + heb_cons(t["word"])
                    forms |= set(words.values())
                    missing = [x for x in re.split(r"[\s־]+", dcs["heb"]) if x and heb_cons(x) not in forms]   # Maqqef («אֶל־הֶבֶל») verbindet Wörter
                    if missing:
                        errors.append(f"{rel}: decisions[{i}] hebräische Wörter {missing} nicht im Vers {dcs.get('reference')}")
                if dcs.get("target", "\0") not in (r.get("text_by_reference") or {}).get(dcs.get("reference"), ""):
                    errors.append(f"{rel}: decisions[{i}] Zieltext nicht in der Übersetzung von {dcs.get('reference')}")
            # Strittige Stellen des AT (docs/PROZESSE.md, PROC-UEBERSETZUNG ab 1.4): jeder Eintrag des UBS-Berichts ist beurteilt,
            # als Entscheid beim Vers (decisions[].disputed) oder ohne Wirkung im Text (disputed_unchanged)
            verse_ = r.get("text_by_reference") or {}
            for ref_, t_ in verse_.items() if r["id"].endswith("-WORKING") else ():   # eigene Übersetzungen: zusammengeklebte Wörter («Undwenn» meldet der Vergleich mit der Quelle, scripts/test_auftrag.py)
                if m_ := re.search(r"[\wäöüÄÖÜ»›“][,;:!?.](?=[A-Za-zÄÖÜäöü«‹„])|\s{2}|\s[,;.!?](?!\.)|[«‹„]\s", t_):
                    errors.append(f"{rel}: {ref_} Leerzeichen fehlt oder ist zu viel bei «{t_[max(0, m_.start() - 10):m_.end() + 10]}»")
                if m_ := re.search(r"[~{}\[\]|\d]|[\u0370-\u03FF\u0590-\u05FF]", t_):   # Rest einer Markierung oder Anmerkung des Autorenwerkzeugs
                    errors.append(f"{rel}: {ref_} Zeichen aus dem Arbeitstext im Lesetext bei «{t_[max(0, m_.start() - 10):m_.end() + 10]}»")
            bericht_ = {}
            if r.get("based_on_edition") == "ED-WLC" and verse_:
                hid_ = "HOTTP-" + next(iter(verse_)).split(".")[0]
                bericht_ = {f"{hid_}:{k}": e.get("nav") or e["refs"] for k, e in (records.get(hid_, (None, {}))[1].get("entries") or {}).items()}
            beurteilt_ = list(r.get("disputed_unchanged") or [])
            for i, dcs in enumerate(r.get("decisions", [])):
                for x in dcs.get("disputed") or []:
                    beurteilt_.append(x)
                    if x in bericht_ and dcs.get("reference") not in bericht_[x]:
                        errors.append(f"{rel}: decisions[{i}] strittige Stelle {x} gehört nicht zu {dcs.get('reference')}")
                if dcs.get("disputed") and not dcs.get("other_options"):
                    errors.append(f"{rel}: decisions[{i}] strittige Stelle ohne andere Möglichkeit (other_options)")
            for x in beurteilt_:
                if x not in bericht_ or not set(bericht_[x]) & set(verse_):
                    errors.append(f"{rel}: strittige Stelle {x} gibt es in diesem Abschnitt nicht")
            for x in set(r.get("disputed_unchanged") or []) & {y for d_ in r.get("decisions", []) for y in d_.get("disputed") or []}:
                errors.append(f"{rel}: strittige Stelle {x} doppelt beurteilt")
            stand_ = [p_.partition("@")[2] for p_ in (r.get("version") or {}).get("process") or [] if p_.startswith("PROC-UEBERSETZUNG@")]
            if r.get("based_on_edition") == "ED-WLC" and stand_ and tuple(map(int, stand_[0].split("."))) >= (1, 4):
                for x, stellen_ in bericht_.items():
                    if stellen_[0] in verse_ and x not in beurteilt_:
                        errors.append(f"{rel}: strittige Stelle {x} ({stellen_[0]}) nicht beurteilt (decisions[].disputed oder disputed_unchanged)")
                if "SRC-UBS-HOTTP" not in (r["version"].get("sources") or []):
                    errors.append(f"{rel}: version.sources ohne SRC-UBS-HOTTP (strittige Stellen, Altes Testament)")
        for i, tm in enumerate(r.get("terms", []) if isinstance(r.get("terms"), list) else []):
            if tm.get("lang") not in ("grc", "heb", "arc", "lat") or not tm.get("word") or not tm.get("de"):
                errors.append(f"{rel}: terms[{i}] braucht lang (grc/heb/arc/lat), word und de")
            elif tm["lang"] != "grc" and not tm.get("translit"):
                errors.append(f"{rel}: terms[{i}] ohne translit (nur Griechisch wird automatisch umgeschrieben)")
        if r.get("type") == "versification_map":
            for i, e in enumerate(r.get("entries") or []):
                for f in ("source_ref", "standard_ref"):
                    if f in e:
                        check_ref(rel, f"entries[{i}].{f}", e[f]); ref_count += 1
        if r.get("type") == "divine_name_cases":
            errors += [f"{rel}: {e}" for e in gottesname.pruefe(r)]
            for ref in r.get("cases") or {}:
                check_ref(rel, f"cases[{ref}]", ref); ref_count += 1
        if r.get("type") == "verse_numbering_map":
            # Zählung alter Übersetzungen (scripts/zaehlung.py): jedes Ziel gibt es in der Navigation
            for b, e in (r.get("books") or {}).items():
                for src, ziele in (e.get("map") or {}).items():
                    for z in ziele:
                        check_ref(rel, f"books.{b}.map[{src}]", f"{b[:3]}.{z}"); ref_count += 1
                    if ziele == [src]:
                        errors.append(f"{rel}: books.{b}.map[{src}] weicht nicht ab")
        if r.get("type") == "tagged_text_alignment":
            # Zuordnung fremder getaggter Texte (STEPBible TAGNT/TAHOT) zu unseren Tokens: alle Token-IDs müssen existieren
            for tid, e in (r.get("entries") or {}).items():
                check_tokens(rel, "entries", [tid] + list(e.get("tokens") or []))
                token_ref_count += 1 + len(e.get("tokens") or [])
            check_tokens(rel, "dstrong", list(r.get("dstrong") or {}))
            for i, x in enumerate((r.get("extra_words") or []) + (r.get("ketiv_without_qere") or [])):
                if x.get("after"):
                    check_tokens(rel, f"extra_words/ketiv_without_qere[{i}].after", [x["after"]])
                check_ref(rel, f"extra_words/ketiv_without_qere[{i}].ref", x.get("ref")); ref_count += 1
        if r.get("type") == "process":
            # Prozesse (docs/PROZESSE.md): Fassungen aufsteigend, Rollen gültig, Rücksprünge auf vorhandene Schritte
            vs_ = r.get("versions") or []
            if [v.get("valid_from") for v in vs_] != sorted(v.get("valid_from") for v in vs_):
                errors.append(f"{rel}: Fassungen nicht nach Datum geordnet")
            if vs_ and r.get("current") != vs_[-1].get("version"):
                errors.append(f"{rel}: current ist nicht die letzte Fassung")
            for v in vs_:
                ids_ = {st_.get("id") for st_ in v.get("steps") or []}
                for st_ in v.get("steps") or []:
                    if st_.get("role") not in ("bearbeitung", "pruefung", "werkzeug", "modell", "herausgabe"):
                        errors.append(f"{rel}: Fassung {v.get('version')}, Schritt {st_.get('id')}: Rolle {st_.get('role')!r} ungültig")
                    if st_.get("back") and st_["back"].get("to") not in ids_:
                        errors.append(f"{rel}: Fassung {v.get('version')}, Schritt {st_.get('id')}: Rücksprung auf unbekannten Schritt")
        if isinstance(r.get("process"), str):
            # Prozessverweis «PROC-…@Fassung» bei Erklärtexten (z. B. reflection, reception; docs/PROZESSE.md)
            pid_, _, pv_ = r["process"].partition("@")
            pr_ = records.get(pid_, (None, {}))[1]
            if pr_.get("type") != "process" or pv_ not in {v.get("version") for v in pr_.get("versions") or []}:
                errors.append(f"{rel}: process {r['process']!r} unbekannt")
        if r.get("type") in ("reflection", "reception"):
            # Weiterdenken (docs/WEITERDENKEN.md): Frage zum Weiterdenken bzw. «Wie man es gelesen hat»
            kind_ = r["type"]
            pre_ = "REFL" if kind_ == "reflection" else "RCPT"
            if not re.match(rf"^{pre_}-[1-3]?[A-Z]{{2,3}}-\d{{4}}$", rid or ""):
                errors.append(f"{rel}: ID muss {pre_}-<BUCH>-nnnn sein")
            sj_ = records.get(r.get("subject"), (None, {}))[1]
            if sj_ and sj_.get("type") not in ("text_unit", "summary"):
                errors.append(f"{rel}: subject muss eine Texteinheit (TU-…) oder Zusammenfassung einer Ebene (SUM-…) sein")
            if not r.get("subject"):
                errors.append(f"{rel}: {kind_} ohne subject")
            if not r.get("authorship_de"):
                errors.append(f"{rel}: {kind_} ohne authorship_de")
            if r.get("check") is not None:
                # Prüfvermerk einer weiteren Instanz (docs/WEITERDENKEN.md): date, by, result, limits_de
                check_schema(r["check"], {"$ref": "#/$defs/contentCheck"}, f"{rel}: check", errors)
            if kind_ == "reflection":
                if not r.get("question_de") or not QUESTION_END.search(str(r["question_de"]).rstrip()):
                    errors.append(f"{rel}: question_de fehlt oder ist keine Frage")
                if not isinstance(r.get("order"), int):
                    errors.append(f"{rel}: order (Ganzzahl) fehlt")
            else:
                if r.get("tradition") not in TRADITIONS:
                    errors.append(f"{rel}: tradition {r.get('tradition')!r} unbekannt")
                for f_ in ("period_de", "text_de"):
                    if not r.get(f_):
                        errors.append(f"{rel}: reception ohne {f_}")
                if r.get("confidence") not in ("high", "probable", "possible"):
                    errors.append(f"{rel}: confidence muss high, probable oder possible sein")
                sc_ = r.get("source_check")
                if sc_ is not None and (not isinstance(sc_, dict) or sc_.get("result") not in ("confirmed", "corrected", "partly", "unverifiable")
                                        or not re.match(r"^\d{4}-\d{2}-\d{2}$", str(sc_.get("date", ""))) or not sc_.get("method_de")):
                    errors.append(f"{rel}: source_check braucht date, result (confirmed/corrected/partly/unverifiable), method_de, checked[]")
        if r.get("core_basis"):
            # Zusammenfassung aus der Kernanalyse (docs/VERDICHTUNG.md): veraltet, wenn sich die Kernanalyse geändert hat
            cb = r["core_basis"]
            core = records.get(cb.get("core"), (None, {}))[1]
            if not core:
                errors.append(f"{rel}: core_basis verweist auf unbekannte Kernanalyse {cb.get('core')}")
            elif localizations.fingerprint(json.dumps({k: core.get(k) for k in ("core_de", "moments", "structure") if k != "structure" or core.get(k)}, ensure_ascii=False, sort_keys=True)) != cb.get("fingerprint"):
                warnings.append(f"{rel}: Zusammenfassung veraltet – Kernanalyse {cb.get('core')} hat sich geändert; mit scripts/authoring/zusammenfassungen.py <BUCH> erneuern")
        if r.get("type") == "core_analysis":
            # Kernanalyse (docs/VERDICHTUNG.md): veraltet, wenn sich der Text bzw. eine Kernanalyse darunter seit der Prüfung geändert hat
            for b_ in r.get("basis") or []:
                if b_.get("record"):
                    k_ = records.get(b_["record"], (None, {}))[1]
                    soll_ = json.dumps({k: k_.get(k) for k in ("core_de", "moments", "structure") if k != "structure" or k_.get(k)}, ensure_ascii=False, sort_keys=True)
                else:
                    a_, z_ = (tuple(map(int, x.split(".")[1:])) for x in (b_["reference"].split("-") * 2)[:2])
                    soll_ = " ".join(t for cv, t in arbeitstext(records, b_["reference"][:3]) if a_ <= cv <= z_)
                if localizations.fingerprint(soll_) != b_["fingerprint"]:
                    warnings.append(f"{rel}: Kernanalyse veraltet – {b_.get('record') or b_['reference']} hat sich seit der Prüfung geändert; erneut prüfen, dann mit scripts/authoring/kernanalyse.py <BUCH> erneuern")
        if r.get("type") == "lexicon" and not isinstance(r.get("entries"), dict):
            errors.append(f"{rel}: lexicon braucht entries als Objekt (Schlüssel → Eintrag)")
        if r.get("type") == "name_register":
            for uid, e in {**r.get("persons", {}), **r.get("groups", {})}.items():
                for ref in dict.fromkeys(x for n in e.get("names", []) for x in n["refs"]):
                    check_ref(rel, f"persons[{uid}]", ref)
                    ref_count += 1
        if r.get("type") == "crossref_set":
            parsed = set()
            for frm, items in (r.get("entries") or {}).items():
                if frm not in parsed:
                    check_ref(rel, f"entries[{frm}]", frm); parsed.add(frm)
                for it in items:
                    if it[0] not in parsed:
                        check_ref(rel, f"entries[{frm}]", it[0]); parsed.add(it[0])
                    ref_count += 1
        if r.get("type") == "witness_reading_set":
            for i, e in enumerate(r.get("entries", [])):
                var = records.get(e.get("variant"), (None, {}))[1]
                if not var:
                    errors.append(f"{rel}: entries[{i}] unbekannte Variantenstelle {e.get('variant')!r}")
                elif e.get("result", "").startswith("R") and e["result"] not in {x["reading_id"] for x in var.get("readings", [])}:
                    errors.append(f"{rel}: entries[{i}] unbekannte Lesart {e['result']!r}")
                if e.get("source") not in records:
                    errors.append(f"{rel}: entries[{i}] unbekannte Quelle {e.get('source')!r}")
        if r.get("type") == "witness_transcription":
            if bool(r.get("witness")) == bool(r.get("edition")):
                errors.append(f"{rel}: witness_transcription braucht genau eines von witness/edition")
            for k in (r.get("verses") or {}):
                check_ref(rel, f"verses[{k}]", k); ref_count += 1
        if r.get("type") == "localization":
            orig = records.get(r.get("localizes"), (None, None))[1]
            if orig is not None:
                for k, val in (r.get("fields") or {}).items():
                    ov = [t.get("de") for t in orig.get("terms", [])] if k == "terms" else orig.get(k)
                    if ov is None:
                        errors.append(f"{rel}: Feld {k} fehlt im Original {r['localizes']}")
                    elif type(ov) is not type(val) or (isinstance(val, list) and len(val) != len(ov)):
                        errors.append(f"{rel}: Feld {k} passt nicht zum Original (Typ/Länge)")
                for k in localizations.stale_fields(r, orig):
                    warnings.append(f"{rel}: Feld {k} veraltet (Original seit der Übersetzung geändert)")
        if r.get("type") == "background_note":
            # Übersichtsnotizen (scope bible/testament/book_group) haben keine einzelne Stelle
            scope = r.get("scope")
            need = ("topic_de", "text_de", "context", "authorship_de") + (() if scope in ("bible", "testament", "book_group") else ("references",) if scope == "word" else ("reference",))
            for f in need:
                if not r.get(f):
                    errors.append(f"{rel}: background_note ohne {f}")
            sc = r.get("source_check")
            if sc is not None:
                if not isinstance(sc, dict) or sc.get("result") not in ("confirmed", "corrected", "partly", "unverifiable") \
                        or not re.match(r"^\d{4}-\d{2}-\d{2}$", str(sc.get("date", ""))) or not sc.get("method_de") or not isinstance(sc.get("checked", []), list):
                    errors.append(f"{rel}: source_check braucht date, result (confirmed/corrected/partly/unverifiable), method_de, checked[]")
            if scope == "word":   # Worterklärung: einzelne Verse, jeder einmal, das Wort auch im Urtext genannt
                R = r.get("references") or []
                if len(set(R)) != len(R) or any(not isinstance(x, str) or not re.fullmatch(r"[1-3A-Z]{3}\.\d+\.\d+", x) or not refs.is_canonical(x) for x in R):
                    errors.append(f"{rel}: references braucht einzelne, gültige Verse, jeden nur einmal")
                if not r.get("terms"):
                    errors.append(f"{rel}: Worterklärung ohne terms (Wort im Urtext)")
            if scope not in (None, "bible", "testament", "book_group", "book", "word"):
                errors.append(f"{rel}: unbekannter scope {scope!r}")
            if scope == "testament" and r.get("testament") not in ("OT", "NT"):
                errors.append(f"{rel}: testament muss OT oder NT sein")
            if scope == "book_group" and r.get("group") not in {g["id"] for g in (nav or {}).get("groups", [])}:
                errors.append(f"{rel}: group {r.get('group')!r} in keiner Navigationsstruktur")
            if scope == "book" and not (r.get("reference") and "." not in r["reference"]):
                errors.append(f"{rel}: scope book braucht reference = Buchcode")
            ctx = records.get(r.get("context"), (None, {}))[1]
            if ctx and ctx.get("type") != "context":
                errors.append(f"{rel}: context {r.get('context')!r} ist kein context-Datensatz")
        if r.get("type") == "navigation_structure":
            for b in r.get("books", []):
                check_ref(rel, f"books[{b.get('code')}].code", b.get("code")); ref_count += 1
        if r.get("type") == "annotation_set":
            members = token_set_members.get(r.get("annotates"), set())
            for tid, entry in (r.get("entries") or {}).items():
                annotation_count += 1
                if tid not in members:
                    errors.append(f"{rel}: Annotation für Token {tid!r}, das nicht in {r.get('annotates')} liegt")
                for f in ("subject_ref", "referent"):
                    for t in entry.get(f, []):
                        if not t.startswith("TOK-"):
                            errors.append(f"{rel}: entries[{tid}].{f} enthält keine Token-ID: {t!r}")
                        else:
                            check_tokens(rel, f"entries[{tid}].{f}", [t])
        if r.get("type") == "assessment_set":
            for i, a in enumerate(r.get("assessments") or []):
                assessment_count += 1
                check_id(rel, f"assessments[{i}].assesses", a.get("assesses"))
                for res in a.get("results", []):
                    check_reading(rel, f"assessments[{i}].results.reading", res.get("reading"))
                    for ed in res.get("supporting_editions", []):
                        check_id(rel, f"assessments[{i}].supporting_editions", ed)
                for h in a.get("highest_support") or []:
                    check_reading(rel, f"assessments[{i}].highest_support", h)
        for tag in r.get("tags", []):
            if tag not in tags:
                errors.append(f"{rel}: unbekanntes Tag {tag}")
        for f in ID_FIELDS:
            check_id(rel, f, r.get(f))
        for f in ID_LIST_FIELDS:
            for target in r.get(f) or []:
                check_id(rel, f, target)
        for sup in (r.get("supersedes"), (r.get("knowledge") or {}).get("supersedes")):
            check_id(rel, "supersedes", sup)
        for f in READING_FIELDS:
            check_reading(rel, f, r.get(f))
        for f in READING_LIST_FIELDS:
            for target in r.get(f) or []:
                check_reading(rel, f, target)
        for f in TOKEN_LIST_FIELDS:
            check_tokens(rel, f, r.get(f)); token_ref_count += len(r.get(f) or [])
        for i, rd in enumerate(r.get("readings") or []):
            for ed in rd.get("editions") or []:
                check_id(rel, f"readings[{i}].editions", ed)
        for i, alt in enumerate(r.get("alternatives") or []):
            check_reading(rel, f"alternatives[{i}].reading", alt.get("reading"))
            check_ref(rel, f"alternatives[{i}].reference", alt.get("reference")); ref_count += 1
            if alt.get("from_text") and alt["from_text"] not in (r.get("text_by_reference") or {}).get(alt.get("reference"), ""):
                errors.append(f"{rel}: alternatives[{i}].from_text kommt im Übersetzungstext nicht vor")
        for i, a in enumerate(r.get("alignments") or []):
            check_reading(rel, f"alignments[{i}].depends_on_reading", a.get("depends_on_reading"))
            check_tokens(rel, f"alignments[{i}].source_tokens", a.get("source_tokens"))
            token_ref_count += len(a.get("source_tokens") or [])
        if r.get("type") == "alignment" and r.get("coverage") == "complete":
            check_alignment_coverage(rel, r)
        for f in REF_FIELDS:
            if f in r:
                check_ref(rel, f, r[f]); ref_count += 1
        for f in REF_LIST_FIELDS:
            for v in r.get(f) or []:
                check_ref(rel, f, v); ref_count += 1
        for key in (r.get("text_by_reference") or {}):
            check_ref(rel, "text_by_reference", key); ref_count += 1
        stand = {}  # Reihenfolge im Text: je Vers Positionen 1..n, Wortnummern (Hebräisch) nie rückwärts
        for i, tok in enumerate(r.get("tokens") or []):
            check_ref(rel, f"tokens[{i}].reference", tok.get("reference")); ref_count += 1
            check_id(rel, f"tokens[{i}].edition", tok.get("edition"))
            if r.get("type") == "token_set" and "position" in tok:
                n, w = stand.get(tok["reference"], (0, 0))
                if tok["position"] != n + 1 or tok.get("word_no", w) < w:
                    errors.append(f"{rel}: tokens[{i}] ({tok['id']}): Reihenfolge der Tokens folgt nicht dem Text "
                                  f"(Position {tok['position']} nach {n}, Wort {tok.get('word_no')} nach {w})")
                stand[tok["reference"]] = (tok["position"], tok.get("word_no", w))

    # Marken im Fliesstext und Überschneidungen von Arbeitsübersetzungen
    mark_count = 0
    skip_keys = {"text_by_reference", "revision_log", "tokens", "knowledge", "source_fingerprint", "from_text", "to_text",
                 "more_literal", "other_options", "target", "grc", "title", "notes_by_reference", "readings", "entries",
                 "sources_de", "authorship_de", "method_de", "translation_notes"}

    def walk(v, path, rel):
        nonlocal mark_count
        if isinstance(v, str):
            if v.startswith("TOK-"):   # Kennung eines Worts (rund 2 Millionen), nie eine Bibelstelle in Schreibweise
                return
            for m in prose_refs.marks(v):
                mark_count += 1
                if not refs.is_canonical(m):
                    errors.append(f"{rel}: {path} Marke [[{m}]] ist keine kanonische Stelle")
            for m in prose_refs.malformed(v):   # die App zeigt sie sonst als Klammertext
                errors.append(f"{rel}: {path} Marke {m} ist keine kanonische Stelle")
            for u in prose_refs.unmarked(v):
                warnings.append(f"{rel}: {path} Stelle «{u}» nicht als [[…]] markiert")
        elif isinstance(v, list):
            for i, x in enumerate(v):
                walk(x, f"{path}[{i}]", rel)
        elif isinstance(v, dict):
            for k, x in v.items():
                if k not in skip_keys:
                    walk(x, f"{path}.{k}" if path else k, rel)

    prose_types = {"finding", "interpretation", "principle", "application", "open_question", "background_note", "summary", "reflection", "reception",
                   "text_unit", "localization", "alignment"}
    covered = {}
    for rid, (rel, r) in records.items():
        current_record["r"] = r
        if r.get("type") in prose_types or (r.get("type") == "translation" and r.get("translation_kind") == "literal_original_working"):
            walk(r, "", rel)
        if r.get("type") == "translation" and r.get("translation_kind") == "literal_original_working" and r.get("status") != "deprecated":
            lg = (r.get("language") or "de").split("-")[0]
            for ref in r.get("text_by_reference") or {}:
                other = covered.setdefault((lg, ref), rid)
                if other != rid:
                    errors.append(f"{rel}: {ref} ist schon in {other} ({lg}) übersetzt; Überschneidung gleicher Sprache "
                                  "(einen Datensatz auf deprecated setzen oder Bereich teilen)")

    # Bestand der Verse (docs/VERSBESTAND.md, PROC-UEBERSETZUNG ab 1.5): in ⟦ ⟧ steht genau, was den ältesten Handschriften fehlt
    lesetexte = {}
    for rel, r in records.values():
        if r.get("type") == "translation" and r.get("translation_kind") == "literal_original_working" and r.get("status") != "deprecated" and r.get("based_on_edition") in ("ED-SBLGNT", "ED-WLC"):
            for ref, t in (r.get("text_by_reference") or {}).items():
                lesetexte.setdefault((ref[:3], r["language"]), {})[ref] = t
    for (buch, sprache), text_ in sorted(lesetexte.items()):
        errors += [f"Lesetext {buch} ({sprache}): {x}" for x in versbestand.pruefe(buch, text_)]

    # Zitate wörtlich (scripts/zitate.py): Fragen zum Weiterdenken und Kernaussagen, Original und Lokalisierungen
    plain_recs = {rid: r for rid, (_, r) in records.items()}
    layers = zitate.Layers(plain_recs)
    quote_fields = {"reflection": ("question_de", "note_de"), "core_analysis": ("gist_de",)}
    quote_count = 0

    def check_quotes(rel, orig, fields, lang):
        nonlocal quote_count
        sj = orig.get("reference") if orig.get("type") == "core_analysis" else zitate.subject_ref(orig.get("subject") or "", plain_recs)
        quote_count += sum(len(zitate.QUOTE_RE.findall(v)) for v in fields.values() if isinstance(v, str))
        for f_, q_, kind_ in zitate.check(fields, lang, layers, sj):
            msg_ = f"{rel}: {f_}: Zitat «{q_}» steht nicht wörtlich im Bibeltext der Stelle (Schicht {lang})"
            (warnings if kind_ == "unübersetzt" else errors).append(msg_ + (" – Stelle in dieser Schicht nicht übersetzt" if kind_ == "unübersetzt" else ""))

    for rid, (rel, r) in records.items():
        if r.get("type") in quote_fields:
            check_quotes(rel, r, {f: r[f] for f in quote_fields[r["type"]] if r.get(f)}, "de")
        elif r.get("type") == "localization":
            orig = plain_recs.get(r.get("localizes")) or {}
            if orig.get("type") in quote_fields:
                fl_ = {f: v for f, v in (r.get("fields") or {}).items() if f in quote_fields[orig["type"]]}
                if fl_:
                    check_quotes(rel, orig, fl_, (r.get("language") or "de").split("-")[0])

    # Quellenkatalog (source.catalog): Nutzungsrecht und Verwendung; jede Herkunftsadresse in Datensätzen muss im
    # Katalog stehen, verwendete Quellen müssen auf vorhandene Dateien zeigen (docs/QUELLEN.md, AGENTS.md).
    CAT_ENUM = {"area": {"at", "lxx", "nt", "versions", "all"},
                "layer": {"manuscripts", "editions", "language_data", "lexica", "context", "translations", "aux"},
                "rights": {"free", "sa", "nc", "ask", "prot"}, "use": {"used", "cited", "nc_planned", "not_used"}}
    catalog_urls, catalog_count = set(), 0
    for rid, (rel, r) in records.items():
        cat = r.get("catalog") if r.get("type") in ("source", "dataset") else None
        if not cat:
            continue
        catalog_count += 1
        for k, allowed in CAT_ENUM.items():
            if cat.get(k) not in allowed:
                errors.append(f"{rel}: catalog.{k} {cat.get(k)!r} nicht erlaubt")
        if not cat.get("why_de"):
            errors.append(f"{rel}: catalog.why_de fehlt (wofür verwendet bzw. weshalb nicht)")
        if cat.get("use") == "used":
            if not cat.get("used_in"):
                errors.append(f"{rel}: catalog.used_in fehlt bei verwendeter Quelle")
            for pat in cat.get("used_in", []):
                if not list(ROOT.glob(pat)):
                    errors.append(f"{rel}: catalog.used_in {pat!r} passt auf keine Datei")
        if cat.get("rights") == "nc" and cat.get("use") == "used" and any(not p.startswith("data-nc/") for p in cat.get("used_in", [])):
            errors.append(f"{rel}: nicht kommerzielle Quelle im freien Kern verwendet")
        if cat.get("rights") in ("ask", "prot") and cat.get("use") == "used":
            errors.append(f"{rel}: Quelle auf Anfrage/geschützt als verwendet markiert")
        catalog_urls.update(u.rstrip("/") for u in cat.get("urls", []))

    def provenance_urls(value):
        offen = [(None, value)]   # ohne Rekursion: rund 20 Millionen Werte
        while offen:
            key, value = offen.pop()
            for k, v in value.items() if type(value) is dict else ((key, v) for v in value):
                if type(v) is dict or type(v) is list:
                    offen.append((k, v))
                elif k in ("url", "repository", "source_url") and type(v) is str and v.startswith("http"):
                    yield v
    if catalog_count:
        missing_src = {}
        for rid, (rel, r) in records.items():
            if r.get("type") in ("source", "dataset"):
                continue
            for u in provenance_urls({k: v for k, v in r.items() if k not in ("catalog",)}):
                if u.rstrip("/") not in catalog_urls:
                    missing_src.setdefault(u, rel)
        for u, rel in sorted(missing_src.items()):
            errors.append(f"{rel}: Herkunft {u} fehlt im Quellenkatalog (data/sources/, catalog.urls)")

    # Züritüütsch nach docs/ZUERITUEUETSCH.md (scripts/mundart.py): Bibeltext und Lokalisierungen; Bildbeschreibungen
    # gezeichneter Bilder (ILL-…) nur als WARN, bis sie mit dem Bild neu entstehen.
    import mundart  # noqa: E402
    for buch_, art_, wo_, text_ in (texte_ := [*mundart.korpus()]):
        for gef_, regel_, neu_ in mundart.pruefe(text_):
            msg_ = f"{wo_}: Mundart «{gef_}» → «{neu_}» (Regel {regel_}, docs/ZUERITUEUETSCH.md)"
            (warnings if wo_.startswith("ILL-") else errors).append(msg_)
    # Formen der Neufassung (Entscheid 2027-01-01, dritte Runde): nur in Kapiteln, die nach «Lesefluss zuerst» neu gefasst sind
    errors += [f"{wo_}: Mundart «{gef_}» → «{neu_}» (Formen der Neufassung, docs/ZUERITUEUETSCH.md)" for wo_, gef_, neu_, _ in mundart.neufassung(texte_, *mundart.neu_gefasst())]

    # Anführungszeichen der wörtlichen Rede, je Buch über Kapitelgrenzen (docs/UEBERSETZEN.md, «Wörtliche Rede»)
    import rede  # noqa: E402
    errors += [f"Wörtliche Rede: {e}" for e in rede.pruefe(rede.texte(ROOT), rede.kapitelzahl(ROOT))]

    # «der HERR» statt JHWH für die Schnittstelle (docs/SCHNITTSTELLE.md): fehlt der Fall, liefert sie für den Vers nur JHWH
    if offen_ := gottesname.alle(gottesname.texte(), gottesname.lade())[1]:
        warnings.append(f"{len(offen_)} Verse ohne geltenden Fall für «der HERR» ({' '.join(sorted({r[:3] for r in offen_}))}); ansehen und eintragen: python3 scripts/gottesname.py offen")

    # Fassungen der eigenen Übersetzungen (docs/VERSIONIERUNG.md): jede frühere Fassung ist aus data/versions/ herstellbar
    import fassungen  # noqa: E402
    fehler_, _, fassung_count, undatiert_ = fassungen.pruefe(ROOT, records)
    errors += fehler_
    if undatiert_:
        warnings.append(f"{undatiert_} Fassungen noch ohne Datum; vor dem Veröffentlichen: python3 scripts/fassungen.py veroeffentlichen")

    for w in warnings:
        print("WARN:", w)
    if errors:
        for e in errors:
            print("FAIL:", e)
        sys.exit(f"{len(errors)} Fehler")
    print(f"PASS: {len(records)} records, {len(tags)} defined tags; schema, unique IDs, "
          f"tag/ID/reading references, {token_ref_count} token references, {ref_count} bible references, "
          f"{annotation_count} annotations, {assessment_count} assessments valid "
          f"({sum(v == 'nc' for v in layer_of.values())} records in data-nc; "
          f"{sum(r.get('type') == 'localization' for _, r in records.values())} localizations, {mark_count} Stellen-Marken, {quote_count} Zitate, {catalog_count} Quellen im Katalog, {fassung_count} Fassungen, {len(warnings)} Warnungen)")


if __name__ == "__main__":
    main()
