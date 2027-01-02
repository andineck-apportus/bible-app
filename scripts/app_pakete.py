#!/usr/bin/env python3
"""Stellt die vollständigen Daten der App je Buch zusammen, nach build/buecher/ (aufgerufen von scripts/build_app.py).

Das ist der Zwischenstand, nicht was die App lädt: Daraus schneidet build_app.py, teilen(), die Pakete zu (docs/PAKETE.md). Auch
scripts/lesefluss_welt.py liest hier.
  b/<BUCH>            sprachunabhängig: Wörter des Urtexts, Varianten, Befunde, Deutungen, Hintergrund, Querverweise, Handschriften-
                      Zuordnungen, Wörterbuch-Einträge (lex), Ketiv/Qere (ketiv, kq_only), Wörter anderer Ausgaben (ed_extra)
  b/_overview         Hintergrund, Fragen und Rezeption der oberen Ebenen (Bibel, Testament, Buchgruppe, Buch)
  l/<Sprache>/<BUCH>  Übersetzungsschicht des Buchs, Vergleichsübersetzungen, Lesarten-Erklärungen, Lokalisierungen
  l/<Sprache>/common  lokalisierte Titel und Zusammenfassungen
  n/<BUCH>            nicht kommerzielle Studienschicht (data-nc/), nie mit Kernpaketen vermischt; BIBLE_APP_NO_NC=1 baut ohne sie
  z/<BUCH>            Aufbau der Abschnitte (data/core-analyses, docs/STRUKTURKATALOG.md)
Ergebnis im Speicher: nav, core_sums, core_sections.

Entstanden 2026-12-26 aus scripts/build_bible.py und build_zoom.py ohne die Bilder (archive/bilder-2026-12/README.md).
"""
import gzip
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402
from project_study import project  # noqa: E402
import localizations  # noqa: E402
import wortbedeutung  # noqa: E402

# Ausgearbeitete Abschnitte ergeben sich aus den Daten (Texteinheiten mit Arbeitsübersetzung), in Bibelreihenfolge
study = project()
nav = json.loads((ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))
nav_counts = {b["code"]: b["verses_per_chapter"] for b in nav["books"]}
sum_recs = {r["id"]: r for r in (json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "data/summaries").glob("*.json")))}
bg_recs = {r["id"]: r for r in (json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "data/background").rglob("*.json")))}
L10N = localizations.load({**sum_recs, **bg_recs})


def i18n(rid, mapping):
    out = {}
    for lang, f in L10N.get(rid, {}).items():
        m = {dst: f[src] for src, dst in mapping.items() if src in f}
        if m:
            out[lang] = m
    return out


summaries = {}
for s in sum_recs.values():
    summaries[s["id"]] = {"text": s["text_de"], "status": s["status"], "i18n": i18n(s["id"], {"text_de": "text"})}

section_of = {}
for sec in study["sections"]:
    section_of[sec["id"]] = sec["id"]
    for part in sec["parts"]:
        section_of[part["id"]] = sec["id"]
merged_into = {m: sec["id"] for sec in study["sections"] for m in sec.get("merged", [])}  # Zwischenebenen (z. B. Mt 6,5–15)
section_of.update(merged_into)
background = []


def versfolgen(R):
    """Einzelne Verse zu Folgen im selben Kapitel: [(«1CH.21», 21, 22), …]"""
    L = []
    for b, c, v in sorted((r.split(".")[0], int(r.split(".")[1]), int(r.split(".")[2])) for r in R):
        k = f"{b}.{c}"
        if L and L[-1][0] == k and L[-1][2] == v - 1:
            L[-1] = (k, L[-1][1], v)
        else:
            L.append((k, v, v))
    return L


overview = []  # Hintergrund der oberen Ebenen (Bibel, Testament, Buchgruppe, Buch)
for b in bg_recs.values():
    if b.get("scope") in ("bible", "testament", "book_group", "book"):
        overview.append({"id": b["id"], "scope": b["scope"], "testament": b.get("testament"), "group": b.get("group"),
                         "book": b.get("reference") if b["scope"] == "book" else None,
                         "topic": b["topic_de"], "text": b["text_de"], "uncertain": b.get("uncertain_de"),
                         "confidence": b.get("confidence"), "chapter": "", "ref_de": "", "readers": False,
                         "evidence": [refs.display_de(r) for r in b.get("evidence_refs", [])],
                         "sources": b.get("sources_de", []), "status": b["status"], "terms": b.get("terms", []),
                         **({"check": {k: b["source_check"][k] for k in ("date", "result")}} if b.get("source_check") else {}),
                         "i18n": i18n(b["id"], {"topic_de": "topic", "text_de": "text", "uncertain_de": "uncertain", "terms": "terms"})})
        continue
    if b.get("scope") == "word":   # Worterklärung: derselbe Text bei jedem Vers, in dem das Wort steht
        for k, v, z in versfolgen(b["references"]):
            background.append({"id": b["id"], "topic": b["topic_de"], "text": b["text_de"], "uncertain": b.get("uncertain_de"), "confidence": b.get("confidence"),
                               "subject": None, "section": None, "wide": False, "word": True, "chapter": k, "from": v, "to": z, "ref_de": refs.display_de(f"{k}.{v}"),
                               "readers": False, "evidence": [refs.display_de(r) for r in b.get("evidence_refs", [])], "sources": b.get("sources_de", []),
                               "status": b["status"], "terms": b.get("terms", []), "dated": (b.get("knowledge") or {}).get("asserted_at"),
                               "i18n": i18n(b["id"], {"topic_de": "topic", "text_de": "text", "uncertain_de": "uncertain", "terms": "terms"})})
        continue
    if b["subject"] not in section_of:
        continue  # Notiz zu einem Abschnitt, der in der App noch nicht ausgearbeitet ist
    if b["subject"] in merged_into:
        b = {**b, "subject": merged_into[b["subject"]]}
    ref = b["reference"]
    a, _, z = ref.partition("-")
    book, ch, v0 = a.split(".")
    background.append({"id": b["id"], "topic": b["topic_de"], "text": b["text_de"], "uncertain": b.get("uncertain_de"),
                       "confidence": b.get("confidence"), "subject": b["subject"], "section": section_of[b["subject"]],
                       "wide": b["subject"] == section_of[b["subject"]] and any(
                           len(sec["parts"]) > 1 for sec in study["sections"] if sec["id"] == b["subject"]),
                       "chapter": f"{book}.{ch}", "from": int(v0), "to": int((z or a).split(".")[2]),
                       "ref_de": refs.display_de(ref), "readers": "READERS" in b["context"],
                       "evidence": [refs.display_de(r) for r in b.get("evidence_refs", [])],
                       "sources": b.get("sources_de", []), "status": b["status"], "terms": b.get("terms", []),
                       **({"check": {k: b["source_check"][k] for k in ("date", "result")}} if b.get("source_check") else {}),
                       "dated": (b.get("source_check") or {}).get("date") or (b.get("knowledge") or {}).get("asserted_at"),
                       "i18n": i18n(b["id"], {"topic_de": "topic", "text_de": "text", "uncertain_de": "uncertain", "terms": "terms"})})


def folder(name):
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "data" / name).rglob("*.json"))]


wit_meta = {w["id"]: {k: w.get(k) for k in ("gregory_aland", "symbol", "name_de", "century", "date_de", "material_de",
                                              "languages", "location_de", "about_de", "facsimile", "catalog_url")}
            for w in folder("witnesses")}
editions = {e["id"]: {"title": e["title"], "year": e.get("year"), "about": e.get("about_de")} for e in folder("editions")}
wanted = set()
fassungen = {}  # Übersetzungs-ID -> Datum der Fassung (docs/VERSIONIERUNG.md); fehlt, solange sie nicht veröffentlicht ist
alt_extra = {}  # je Sprachschicht: {"de": {Variante: …}, "gsw": {…}}
for t in folder("translations"):
    if (t.get("version") or {}).get("date"):
        fassungen[t["id"]] = t["version"]["date"]
    lang = (t.get("language") or "de").split("-")[0]
    for a in t.get("alternatives", []):
        vid = a["reading"].split(":")[0]
        if "readings" in a:
            alt_extra.setdefault(lang, {})[vid] = {"words": a["readings"], "origin": a.get("origin", []), "related": a.get("related_variants", [])}
        wanted.add(vid)
        wanted.update(a.get("related_variants", []))
wit_readings = {}
for ws in folder("witness-readings"):
    for e in ws["entries"]:
        if e["variant"] in wanted:
            wit_readings.setdefault(e["variant"], []).append(
                {k: e[k] for k in ("source", "hand", "result", "witness_text", "damaged", "supplied", "note_de") if k in e})
variants_extra = {}
for v in folder("variants"):
    if v["id"] in wanted:
        variants_extra[v["id"]] = {"ref": v["reference"], "readings": [{"id": r["reading_id"], "text": r["text"],
                                   "editions": r.get("editions", []), "reported": r.get("witnesses_reported", [])} for r in v["readings"]]}
sources_payload = {"witnesses": wit_meta, "editions": editions, "readings": wit_readings, "alts": alt_extra,
                   "variants": variants_extra,
                   "attribution": "Handschriftentexte: Alan Bunning, Center for New Testament Restoration, Electronic Transcriptions (CC BY-SA 4.0), github.com/Center-for-New-Testament-Restoration/transcriptions. Zuordnung zu den Lesarten maschinell (METHOD-AUTO-COLLATION-V1), nicht am Faksimile geprüft."}

# Querverweise (OpenBible.info, CC BY) für alle Verse der ausgearbeiteten Kapitel, je Vers die bestbewerteten
xref_chapters = {".".join(sec["range"].split("-")[0].split(".")[:2]) for sec in study["sections"]}
crossrefs = {}
for ch in sorted(xref_chapters):
    book = ch.split(".")[0]
    rec = json.loads((ROOT / f"data/crossrefs/XREF-OPENBIBLE-{book}.json").read_text(encoding="utf-8"))
    for frm, items in rec["entries"].items():
        if frm.startswith(ch + "."):
            crossrefs[frm] = [[t, v] for t, v, *_ in items if v > 0][:10]
refbooks = [[code, de, more] for code, de, more in refs.BOOKS]

xref_payload = {"verses": crossrefs, "books": refbooks,
                "attribution": "Querverweise: OpenBible.info (CC BY), nach Stimmen der Nutzer sortiert; keine fachliche Prüfung."}

# ---------------------------------------------------------------- Pakete
book_of_id = {}
for sec in study["sections"]:
    b = sec["range"].split(".")[0]
    book_of_id[sec["id"]] = b
    for part in sec["parts"]:
        book_of_id[part["id"]] = b
ref_book = lambda r: (r or "").split(".")[0]
word_book = {w["id"]: ref_book(w["ref"]) for w in study["words"]}
bundles = {}


def bundle(name):
    return bundles.setdefault(name, {})


langs = study["layer_order"]
core_layers = {}
for lg, L in study["layers"].items():
    core_layers[lg] = {k: L[k] for k in ("lang", "label", "orthography", "register", "review", "compare_languages")}
    core_layers[lg].update({"text": {}, "source": {}, "decisions": {}, "alternatives": [], "align": {}})
    for key in ("text", "source", "decisions"):
        for r, v in L[key].items():
            bundle(f"l/{lg}/{ref_book(r)}").setdefault("layer", {}).setdefault(key, {})[r] = v
    for r, tid in L["source"].items():
        if tid in fassungen:
            bundles[f"l/{lg}/{ref_book(r)}"]["layer"].setdefault("fassung", {})[r] = fassungen[tid]
    for a in L["alternatives"]:
        bundle(f"l/{lg}/{ref_book(a['ref'])}").setdefault("layer", {}).setdefault("alternatives", []).append(a)
    for t, v in L["align"].items():
        bundle(f"l/{lg}/{word_book[t]}").setdefault("layer", {}).setdefault("align", {})[t] = v
for lg, D in wortbedeutung.luecken(study["words"], study["layers"]).items():   # was Wörter ohne eigenes Wort heissen (docs/LESEFLUSS.md, Regel 72)
    for t, x in D.items():
        bundle(f"l/{lg}/{word_book[t]}")["layer"].setdefault("luecken", {})[t] = x
for r, items in study["compare"].items():
    for c in items:
        bundle(f"l/{c['lang']}/{ref_book(r)}").setdefault("compare", {}).setdefault(r, []).append(c)
for lg, alts in sources_payload["alts"].items():
    for vid, x in alts.items():
        bundle(f"l/{lg}/{ref_book(variants_extra[vid]['ref'])}").setdefault("alts", {})[vid] = x
for key in ("words", "variants"):
    for x in study[key]:
        bundle(f"b/{ref_book(x['ref'])}").setdefault(key, []).append(x)
# Wörterbuch-Einträge, Ketiv/Qere und Ausgabenbefund (STEPBible, UBS) nur im Paket des Buchs, dessen Wörter sie brauchen
for w in study["words"]:
    b = bundle(f"b/{ref_book(w['ref'])}")
    for k in (w.get("lx") or {}).values():
        if isinstance(k, str):
            b.setdefault("lex", {})[k] = study["lexicon"][k]
    if w.get("kq"):
        b.setdefault("ketiv", {})[w["kq"]] = study["ketiv"][w["kq"]]
for key, dst in (("ed_extra", "ed_extra"), ("ketiv_only", "kq_only")):
    for r, v in study[key].items():
        bundle(f"b/{ref_book(r)}").setdefault(dst, {})[r] = v
for key in ("findings", "interpretations", "principles", "applications", "questions", "reflections", "receptions"):
    for x in study[key]:
        b = book_of_id[x["subject"]]
        x = dict(x)
        for lg, f in (x.pop("i18n", None) or {}).items():
            bundle(f"l/{lg}/{b}").setdefault("i18n", {})[x["id"]] = f
        bundle(f"b/{b}").setdefault(key, []).append(x)
for x in study["relations"]:
    bundle(f"b/{book_of_id[x['from']]}").setdefault("relations", []).append(x)
# Prozesse (docs/PROZESSE.md): alle Fassungen in den Kern; Inhalte verweisen auf «PROC-…@Fassung», nach der sie entstanden sind
procs = {}
for f in sorted((ROOT / "data/processes").glob("PROC-*.json")):
    pr_ = json.loads(f.read_text(encoding="utf-8"))
    procs[pr_["id"]] = {k: pr_[k] for k in ("names", "group", "purpose_de", "current", "versions")}


def proc_at(pid, datum):
    """Fassung eines Prozesses, die an einem Datum galt."""
    vs = procs[pid]["versions"]
    gilt = [v for v in vs if v["valid_from"] <= (datum or "9999")]
    return f"{pid}@{(gilt[-1] if gilt else vs[0])['version']}"


# Kernanalysen (docs/VERDICHTUNG.md) für «Verstehen» auf allen Ebenen; die Kernaussage (gist_de) auch lokalisiert
core_recs = {r["id"]: r for r in (json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "data/core-analyses").glob("CORE-*.json")))}
core_l10n = localizations.load(core_recs)
for c in core_recs.values():
    # Buchebene im Übersichtspaket, damit «Vertiefen» auf Buch- und höheren Ebenen sie ohne das ganze Buchpaket kennt
    for lg, f in core_l10n.get(c["id"], {}).items():
        if "gist_de" in f:
            bundle(f"l/{lg}/common" if c["level"] == "book" else f"l/{lg}/{c['reference'].split('.')[0]}").setdefault("i18n", {})[c["id"]] = {"gist": f["gist_de"]}
    bundle("b/_overview" if c["level"] == "book" else f"b/{c['reference'].split('.')[0]}").setdefault("core", []).append({
        "id": c["id"], "level": c["level"], "ref": c["reference"], "core": c["core_de"], "gist": c.get("gist_de"), "purpose": c.get("purpose_de"),
        "mode": c.get("mode"), "moments": [{"ref": m["reference"], "text": m["text_de"]} for m in c["moments"]],
        "omitted": c.get("omitted_de", []), "checked": bool(c.get("review")),
        "proc": proc_at("PROC-VERDICHTUNG", (c.get("knowledge") or {}).get("first_asserted_at") or (c.get("knowledge") or {}).get("asserted_at"))})
for x in background:
    b = x["chapter"].split(".")[0]
    x = dict(x)
    x["proc"] = proc_at("PROC-STUDIE", x.pop("dated", None))
    for lg, f in (x.pop("i18n", None) or {}).items():
        bundle(f"l/{lg}/{b}").setdefault("i18n", {})[x["id"]] = f
    bundle(f"b/{b}").setdefault("bg", []).append(x)
for x in overview:
    x = dict(x)
    for lg, f in (x.pop("i18n", None) or {}).items():
        bundle(f"l/{lg}/common").setdefault("i18n", {})[x["id"]] = f
    bundle("b/_overview").setdefault("bg", []).append(x)
for r, v in crossrefs.items():
    bundle(f"b/{ref_book(r)}").setdefault("xref", {})[r] = v
for vid, rows in wit_readings.items():
    bundle(f"b/{ref_book(variants_extra[vid]['ref'])}").setdefault("readings", {})[vid] = rows
for vid, v in variants_extra.items():
    bundle(f"b/{ref_book(v['ref'])}").setdefault("src_variants", {})[vid] = v
core_sums = {}
for sid, x in summaries.items():
    for lg, f in (x.get("i18n") or {}).items():
        bundle(f"l/{lg}/common").setdefault("i18n", {})[sid] = f
    core_sums[sid] = {"text": x["text"], "status": x["status"]}
core_sections = []
for sec in study["sections"]:
    def strip(u):
        for lg in set(u["titles"]) | set(u["summaries"]):
            if lg == "de":
                continue
            f = {k: v for k, v in (("title", u["titles"].get(lg)), ("summary", u["summaries"].get(lg))) if v}
            if f:
                bundle(f"l/{lg}/common").setdefault("i18n", {})[u["id"]] = f
        return {**{k: v for k, v in u.items() if k not in ("titles", "summaries", "parts")},
                "titles": {"de": u["titles"]["de"]}, "summaries": {"de": u["summaries"]["de"]}}
    core_sections.append({**strip(sec), "parts": [strip(p) for p in sec["parts"]]})
# ---------------------------------------------------------------- Vertiefen (docs/LESEN-UND-VERTIEFEN.md)
# Fragen und Rezeption der oberen Ebenen (subject = Zusammenfassung der Ebene, SUM-…): Buch und höher im Übersichtspaket,
# Kapitel (SUM-CH-…) im Buchpaket. Schlüssel wie bei den Bildern: SUM-BIBLE, SUM-OT/NT, SUM-GROUP-nn, Buchcode, «LUK.15».
def _sum_key(sid):
    if sid.startswith("SUM-BOOK-"):
        return sid[9:]
    if sid.startswith("SUM-CH-"):
        b_, c_ = sid[7:].rsplit("-", 1)
        return f"{b_}.{int(c_)}"
    return sid


refl_all = {r["id"]: r for r in folder("reflections")} if (ROOT / "data/reflections").exists() else {}
rcpt_all = {r["id"]: r for r in folder("receptions")} if (ROOT / "data/receptions").exists() else {}
up_l10n = localizations.load({**refl_all, **rcpt_all})
for kind, recs in (("reflections", refl_all), ("receptions", rcpt_all)):
    for r in sorted(recs.values(), key=lambda r: (r.get("order", 0), r["id"])):
        if not r["subject"].startswith("SUM-") or r.get("status") == "deprecated":
            continue
        key = _sum_key(r["subject"])
        if kind == "reflections":
            x = {"id": r["id"], "q": r["question_de"], "note": r.get("note_de"), "subject": key, "order": r.get("order", 0), "proc": r.get("process"),
                 **({"chk": r["check"]} if r.get("check") else {})}
            mp = {"question_de": "q", "note_de": "note"}
        else:
            x = {"id": r["id"], "subject": key, "tradition": r["tradition"], "period": r.get("period_de"), "text": r["text_de"],
                 "sources": r.get("sources_de", []), "confidence": r.get("confidence"), "proc": r.get("process"),
                 **({"check": {k: r["source_check"][k] for k in ("date", "result")}} if r.get("source_check") else {}),
                 **({"chk": r["check"]} if r.get("check") else {})}
            mp = {"period_de": "period", "text_de": "text"}
        bname = f"b/{key.split('.')[0]}" if "." in key else "b/_overview"
        for lg, f in up_l10n.get(r["id"], {}).items():
            m = {dst: f[src] for src, dst in mp.items() if src in f}
            if m:
                bundle(f"l/{lg}/{key.split('.')[0]}" if "." in key else f"l/{lg}/common").setdefault("i18n", {})[r["id"]] = m
        bundle(bname).setdefault(kind, []).append(x)

for name, d in bundles.items():
    kind, *rest = name.split("/")
    d["name"] = name
    d["lang" if kind == "l" else "book"] = rest[0]
# Nicht kommerzielle Studienschicht (data-nc/): eigene Pakete n/<BUCH>, nie mit Kernpaketen vermischt.
# BIBLE_APP_NO_NC=1 baut ohne diese Schicht (z. B. für eine Nutzung ausserhalb des gemeinnützigen Betriebs).
import os  # noqa: E402
if not os.environ.get("BIBLE_APP_NO_NC"):
    nc_wit = {}
    for p in sorted((ROOT / "data-nc/witnesses").glob("WIT-DSS-*.json")):
        w = json.loads(p.read_text(encoding="utf-8"))
        nc_wit[w["id"]] = {"name": w.get("name_de"), "place": w.get("location_de"), "date": w.get("date_de")}
    for p in sorted((ROOT / "data-nc/witness-texts").glob("DSS-*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        w = nc_wit.get(d["witness"], {})
        for ref, v in d["verses"].items():
            b = bundle(f"n/{ref_book(ref)}")
            b.setdefault("nc", {"license": d["source"]["license"], "attribution": d["source"]["attribution"],
                                "method": d["comparison_method_de"]})
            b.setdefault("dss", {}).setdefault(ref, []).append({"id": d["id"], "name": w.get("name"), "place": w.get("place"),
                                                               "loc": v["loc"], "words": v["words"]})


def aufbau():
    """Aufbau je Abschnitt aus der Kernanalyse (Feld structure: Einheiten mit Muster, Form und Gliedern) und die Kernworte der tragenden
    Momente. Nur was im Datensatz steht; die Seite ordnet es nach der Form an (docs/STRUKTURKATALOG.md)."""
    je_buch = {}
    for r in core_recs.values():
        st = r.get("structure")
        if r.get("level") != "section" or not st:
            continue
        units = {u["id"]: {"v": u.get("visual") or "", "p": u.get("pattern") or "", "t": u.get("subtype") or "",
                           "e": [[e.get("role") or "", e.get("label") or "", e.get("ref") or "", e.get("child") or ""] for e in u["elements"]]}
                 for u in st["units"]}
        assert st["root"] in units and all(not e[3] or e[3] in units for u in units.values() for e in u["e"]), f"{r['id']}: Aufbau verweist ins Leere"
        je_buch.setdefault(r["reference"].split(".")[0], {})[r["reference"]] = {
            "root": st["root"], "u": units, "k": [[m["reference"], m.get("keywords") or []] for m in r.get("moments") or []]}
    return je_buch


def schreibe(ziel):
    """Alle Pakete schreiben (gleicher Inhalt ergibt gleiche Dateien)."""
    alle = {**bundles, **{f"z/{b}": d for b, d in aufbau().items()}}
    for name, d in alle.items():
        f = ziel / f"{name}.json.gz"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(gzip.compress(json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), compresslevel=9, mtime=0))
    return len(alle)
