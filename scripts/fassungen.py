#!/usr/bin/env python3
"""Fassungen der eigenen Übersetzungen und ihrer Wortzuordnung (docs/VERSIONIERUNG.md).

Der Datensatz in data/translations bzw. data/alignments enthält nur die neueste Fassung. Frühere stehen in
data/versions/<ID>.jsonl: je Zeile eine Fassung, älteste zuerst, gespeichert als Unterschied zur nächsten. Prüfsummen (sha, next)
binden die Kette zusammen; eine Zeile, deren Nachfolgerin veröffentlicht ist, ändert sich nie mehr.

Feld `version` im Datensatz:
  date     Tag der Veröffentlichung (Schweizer Zeit); null = noch nicht veröffentlicht
  change_de  Grund dieser Fassung; commit: nur bei Fassungen, die aus der Git-Geschichte übernommen sind
  process  Regelstand, z. B. ["PROC-UEBERSETZUNG@1.2"]; null = nicht belegt
  sources  beigezogene Quellen, z. B. ["SRC-WLC", "SRC-SWETE"]; null = nicht belegt

Aufruf (python3 scripts/fassungen.py …):
  zeige "Mt 5,3" [--sprache LVL-DEU] [--datum 2026-10-20]     Wortlaut an einem Tag, als Zitat
  liste "Mt 5,3" [--sprache LVL-DEU]                          alle Fassungen des Abschnitts
  offen [--quelle SRC-SWETE] [--buch MAT]                     Abschnitte mit älterem oder nicht belegtem Regelstand bzw. ohne diese Quelle
  geprueft STELLE … --regelstand PROC-…@x [--quelle SRC-…] --grund "…"   Text bleibt gleich: nur Regelstand bzw. Quellen nachführen
  veroeffentlichen [--datum 2027-01-15]                       vor dem Hochladen: noch undatierte Fassungen erhalten den heutigen Tag
  pruefe [--gegen origin/main] [--datiert]                    Kette prüfen; mit --gegen auch, dass nichts Veröffentlichtes fehlt oder geändert ist
Umgebung beim Schreiben über scripts/authoring/_lib.py: BIBLE_PROCESS und BIBLE_SOURCES (durch Komma getrennt), BIBLE_REVISION_REASON.
"""
import argparse
import datetime
import difflib
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import zoneinfo

ROOT = pathlib.Path(os.environ.get("BIBLE_APP_ROOT") or pathlib.Path(__file__).resolve().parents[1])
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import refs  # noqa: E402

KURZ = {"LVL-DEU": "de", "LVL-ZRI": "gsw"}   # Kurznamen der Übersetzungen -> Sprache
OHNE = ("revision_log", "knowledge", "version")   # gehören nicht zum Inhalt einer Fassung
ANGABEN = ("date", "process", "sources", "change_de", "commit")
angaben = lambda v: {k: v[k] for k in ANGABEN if k in v}
kompakt = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
inhalt = lambda rec: {k: v for k, v in rec.items() if k not in OHNE}
heute = lambda: datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Zurich")).date().isoformat()
archiv = lambda rid, root=ROOT: root / "data/versions" / f"{rid}.jsonl"


def versioniert(rec):
    return rec.get("type") == "alignment" or rec.get("type") == "translation" and rec.get("translation_kind") == "literal_original_working"


def pruefsumme(stand):
    return hashlib.sha256(json.dumps(inhalt(stand), ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:16]


# ---------------------------------------------------------------- Unterschiede (von der neueren zur älteren Fassung)
def unterschied(neu, alt):
    neu, alt, out = inhalt(neu), inhalt(alt), {}
    weg = [k for k in neu if k not in alt]
    for k, v in alt.items():
        n = neu.get(k)
        if k in neu and n == v:
            continue
        if isinstance(v, list) and isinstance(n, list):
            a, b = [kompakt(x) for x in n], [kompakt(x) for x in v]
            out[k] = {"l": [[i1, i2, v[j1:j2]] for art, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if art != "equal"]}
        elif isinstance(v, dict) and isinstance(n, dict):
            out[k] = {"d": {x: y for x, y in v.items() if x not in n or n[x] != y}, "x": [x for x in n if x not in v]}
        else:
            out[k] = {"v": v}
    return {"f": out, **({"x": weg} if weg else {})}


def zurueck(neu, u):
    alt = {k: v for k, v in inhalt(neu).items() if k not in u.get("x", [])}
    for k, op in u["f"].items():
        if "l" in op:
            liste, stelle = [], 0
            for i1, i2, teil in op["l"]:
                liste += neu[k][stelle:i1] + teil
                stelle = i2
            alt[k] = liste + neu[k][stelle:]
        elif "d" in op:
            alt[k] = {**{x: y for x, y in neu[k].items() if x not in op["x"]}, **op["d"]}
        else:
            alt[k] = op["v"]
    return alt


def zeilen(rid, root=ROOT):
    p = archiv(rid, root)
    return [json.loads(z) for z in p.read_text(encoding="utf-8").splitlines()] if p.is_file() else []


def schreibe_zeilen(rid, L, root=ROOT):
    p = archiv(rid, root)
    if not L:
        p.unlink(missing_ok=True)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    ersetze(p, "".join(kompakt(z) + "\n" for z in L))


def ersetze(p, text):
    t = p.with_name(p.name + ".neu")
    t.write_text(text, encoding="utf-8")
    os.replace(t, p)


def verlauf(rec, root=ROOT):
    """Alle Fassungen, neueste zuerst: (Angaben, Inhalt). Bricht ab, wenn die Kette nicht stimmt."""
    stand, summe = inhalt(rec), pruefsumme(rec)
    yield {**rec.get("version", {}), "sha": summe}, stand
    for z in reversed(zeilen(rec["id"], root)):
        if z["next"] != summe:
            raise ValueError(f"{rec['id']}: Fassung ausserhalb von scripts/fassungen.py geändert (erwartet {z['next']}, ist {summe})")
        stand = zurueck(stand, z["back"])
        summe = pruefsumme(stand)
        if summe != z["sha"]:
            raise ValueError(f"{rec['id']}: Fassung vom {z['date']} lässt sich nicht wiederherstellen")
        yield {**angaben(z), "sha": summe}, stand


# ---------------------------------------------------------------- Schreiben
def _angaben(alt, rec, grund):
    env = lambda n: [x.strip() for x in os.environ[n].split(",") if x.strip()] if os.environ.get(n) else None
    alt = alt or {}
    pro = env("BIBLE_PROCESS") or alt.get("process")
    if not pro and not alt:   # neuer Abschnitt: der heute geltende Regelstand
        aktuell = lambda p: f"{p}@{json.loads((ROOT / 'data/processes' / f'{p}.json').read_text(encoding='utf-8'))['current']}"
        sprache = rec.get("language") or rec.get("target_language") or ""
        pro = [aktuell("PROC-UEBERSETZUNG")] + ([aktuell("PROC-MUNDART")] if sprache.startswith("gsw") else [])
    return {"date": None, "process": pro, "sources": env("BIBLE_SOURCES") or alt.get("sources"), "change_de": grund}


def speichere(path, rec, grund, root=ROOT):
    """Neue Fassung schreiben, die bisherige ins Archiv. Noch nicht veröffentlichte Zwischenstände werden ersetzt, nicht archiviert."""
    path = pathlib.Path(path)
    rec = {k: v for k, v in rec.items() if k not in ("revision_log", "version")}
    if path.exists():
        alt = json.loads(path.read_text(encoding="utf-8"))
        if inhalt(alt) == inhalt(rec):
            return False
        L, neu = zeilen(alt["id"], root), pruefsumme(rec)
        rec["knowledge"] = alt.get("knowledge", rec.get("knowledge"))
        rec["version"] = _angaben(alt.get("version"), rec, grund)
        if alt.get("revision_log"):
            rec["revision_log"] = alt["revision_log"]
        if (alt.get("version") or {}).get("date"):
            L.append({**angaben(alt["version"]), "sha": pruefsumme(alt), "next": neu, "back": unterschied(rec, alt)})
        elif L and L[-1]["sha"] == neu:      # wieder wie veröffentlicht
            rec["version"] = angaben(L.pop())
        elif L:      # Vorgängerin bleibt dieselbe, nur der Unterschied zur neuen ist ein anderer
            L[-1] = {**L[-1], "next": neu, "back": unterschied(rec, zurueck(alt, L[-1]["back"]))}
        schreibe_zeilen(alt["id"], L, root)
    else:
        rec["version"] = _angaben(None, rec, "Erste Fassung")
    path.parent.mkdir(parents=True, exist_ok=True)
    ersetze(path, json.dumps(rec, ensure_ascii=False, indent=2) + "\n")
    return True


def alle(root=ROOT, art=("translations", "alignments")):
    for ordner in art:
        for p in sorted((root / "data" / ordner).rglob("*.json")):
            r = json.loads(p.read_text(encoding="utf-8"))
            if versioniert(r):
                yield p, r


def veroeffentliche(datum, root=ROOT):
    n = 0
    for p, r in alle(root):
        if (r.get("version") or {}).get("date"):
            continue
        r["version"]["date"] = datum
        ersetze(p, json.dumps(r, ensure_ascii=False, indent=2) + "\n")
        n += 1
    return n


# ---------------------------------------------------------------- Prüfen
def pruefe(root=ROOT, records=None):
    """-> (Fehler, Zahl der Datensätze, Zahl der Fassungen, Zahl ohne Datum). records: {ID: (pfad, datensatz)} aus validate.py."""
    fehler, n, f, undatiert, gesehen = [], 0, 0, 0, set()
    regeln = {f"{p.stem}@{v['version']}" for p in (root / "data/processes").glob("PROC-*.json") for v in json.loads(p.read_text(encoding="utf-8"))["versions"]}
    quelle = ((p, r) for p, r in records.values() if versioniert(r)) if records is not None else alle(root)
    for p, r in quelle:
        n += 1
        gesehen.add(r["id"])
        v = r.get("version")
        if not isinstance(v, dict) or not {"date", "process", "sources", "change_de"} <= set(v):
            fehler.append(f"{p}: Feld version fehlt oder ist unvollständig (scripts/fassungen.py)")
            continue
        undatiert += not v.get("date")
        fehler += [f"{p}: version.process {x!r} gibt es nicht" for x in v["process"] or [] if x not in regeln]
        fehler += [f"{p}: version.sources {x!r} gibt es nicht" for x in v["sources"] or [] if records is not None and x not in records]
        L = zeilen(r["id"], root)
        if not v.get("commit") and not L and not (v.get("process") and v.get("sources")):
            fehler.append(f"{p}: neue Übersetzung ohne Regelstand oder Quellen (BIBLE_PROCESS, BIBLE_SOURCES)")
        if any("previous" in e for e in r.get("revision_log", [])):
            fehler.append(f"{p}: frühere Fassung steht im revision_log statt in data/versions/")
        try:
            tage = [a["date"] for a, _ in verlauf(r, root)]
        except (ValueError, KeyError, TypeError) as e:
            fehler.append(f"{p}: {e}")
            continue
        f += len(tage)
        tage = [t for t in tage if t]
        if tage != sorted(tage, reverse=True):
            fehler.append(f"{p}: Fassungen nicht nach Datum geordnet")
    for p in sorted((root / "data/versions").glob("*.jsonl")) if (root / "data/versions").is_dir() else []:
        if p.stem not in gesehen:
            fehler.append(f"data/versions/{p.name}: Datensatz fehlt; veröffentlichte Fassungen dürfen nicht verschwinden")
    return fehler, n, f, undatiert


def gegen(stand):
    """Nichts, was in `stand` (z. B. origin/main) veröffentlicht ist, darf fehlen oder anders sein."""
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout
    fehler = []
    geaendert = git("diff", "--name-status", "--no-renames", stand, "--", "data/translations", "data/alignments", "data/versions").splitlines()
    for z in geaendert:
        art, pfad = z.split("\t")
        if art == "A" or not pfad.endswith((".json", ".jsonl")):
            continue
        alt = git("show", f"{stand}:{pfad}")
        if pfad.endswith(".jsonl"):
            neu = (ROOT / pfad).read_text(encoding="utf-8") if (ROOT / pfad).is_file() else ""
            if not neu.startswith(alt):
                fehler.append(f"{pfad}: veröffentlichte Fassung geändert oder entfernt")
            continue
        a = json.loads(alt)
        if not versioniert(a):
            continue
        if not (ROOT / pfad).is_file():
            fehler.append(f"{pfad}: Datensatz entfernt")
        elif pruefsumme(a) not in {x["sha"] for x, _ in verlauf(json.loads((ROOT / pfad).read_text(encoding="utf-8")))}:
            fehler.append(f"{pfad}: Fassung auf {stand} ist nicht mehr herstellbar")
    return fehler


# ---------------------------------------------------------------- Abfragen
def _sprache(rec):
    return (rec.get("language") or rec.get("target_language") or "de").split("-")[0]


def _punkt(ref):
    """Erste und letzte Stelle als (Buch, Kapitel, Vers); ohne Vers bzw. Kapitel der ganze Umfang."""
    (b, c1, v1), (_, c2, v2) = refs.parse(ref)
    return b, (c1 or 0, v1 or 0), (c2 or 999, v2 or 999)


def abschnitte(stelle, sprache, art=("translations",)):
    b, von, bis = _punkt(stelle)
    for p, r in alle(art=art):
        rb, rv, rz = _punkt(r["reference"])
        if _sprache(r) == sprache and rb == b and rv <= bis and rz >= von and (r["type"] == "alignment" or "text_by_reference" in r):
            yield p, r


def fassung_am(rec, datum=None):
    """Die Fassung, die an einem Tag galt: die letzte mit Datum bis und mit diesem Tag; ohne Datum die neueste."""
    for a, stand in verlauf(rec):
        if not datum or (a.get("date") and a["date"] <= datum):
            return a, stand
    return None, None


def _regel(a):
    return ", ".join(a.get("process") or []) or "Regelstand nicht belegt"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="was", required=True)
    for n in ("zeige", "liste"):
        x = sub.add_parser(n)
        x.add_argument("stelle")
        x.add_argument("--sprache", choices=KURZ, default="LVL-DEU")
        x.add_argument("--datum")
    x = sub.add_parser("offen")
    x.add_argument("--quelle")
    x.add_argument("--buch")
    x = sub.add_parser("geprueft")
    x.add_argument("stellen", nargs="+")
    x.add_argument("--sprache", choices=KURZ, default="LVL-DEU")
    x.add_argument("--regelstand", action="append", default=[])
    x.add_argument("--quelle", action="append", default=[])
    x.add_argument("--grund", required=True)
    x = sub.add_parser("veroeffentlichen")
    x.add_argument("--datum")
    x = sub.add_parser("pruefe")
    x.add_argument("--gegen")
    x.add_argument("--datiert", action="store_true", help="Fehler, wenn eine Fassung noch kein Datum hat (vor dem Veröffentlichen)")
    a = ap.parse_args()

    if a.was in ("zeige", "liste"):
        ref = refs.canonical(a.stelle)
        treffer = list(abschnitte(ref, KURZ[a.sprache]))
        if not treffer:
            sys.exit(f"{a.stelle} ist in {a.sprache} nicht übersetzt")
        for _, r in treffer:
            if a.was == "liste":
                print(f"{refs.display_de(r['reference'])} · {a.sprache}")
                for v, _ in verlauf(r):
                    print(f"  {v['date'] or 'unveröffentlicht'} · {_regel(v)} · {v['change_de']}")
                continue
            v, stand = fassung_am(r, a.datum)
            if not v:
                print(f"{refs.display_de(r['reference'])}: am {a.datum} noch nicht übersetzt")
                continue
            b, von, bis = _punkt(ref)
            verse = [t for k, t in stand["text_by_reference"].items() if von <= tuple(int(x) for x in k.split(".")[1:]) <= bis]
            print(f"{' '.join(verse)}\n— {refs.display_de(ref)} ({a.sprache}, {'.'.join(reversed((v['date'] or heute()).split('-')))}); {_regel(v)}")
    elif a.was == "offen":
        aktuell = {p.stem: json.loads(p.read_text(encoding="utf-8"))["current"] for p in (ROOT / "data/processes").glob("PROC-*.json")}
        n = 0
        for _, r in alle(art=("translations",)):
            if a.buch and not r["reference"].startswith(a.buch + "."):
                continue
            v = r["version"]
            alt = [x for x in v.get("process") or [] if aktuell.get(x.split("@")[0]) != x.split("@")[1]]
            grund = ("Quellen nicht belegt" if v.get("sources") is None else f"ohne {a.quelle}" if a.quelle not in v["sources"] else "") if a.quelle else \
                ("Regelstand nicht belegt" if not v.get("process") else "älter: " + ", ".join(alt) if alt else "")
            if grund:
                n += 1
                print(f"{refs.display_de(r['reference']):18} {_sprache(r):4} {v['date'] or 'unveröffentlicht'}  {grund}")
        print(f"{n} Abschnitte")
    elif a.was == "geprueft":
        for s in a.stellen:
            for p, r in abschnitte(refs.canonical(s), KURZ[a.sprache], ("translations", "alignments")):
                v = r["version"]
                neu = {**v, "process": a.regelstand or v.get("process"), "sources": sorted({*(v.get("sources") or []), *a.quelle}) or None}
                if neu != v:
                    r.setdefault("revision_log", []).append({"date": heute(), "change_de": f"Geprüft, Text unverändert: {a.grund}",
                                                             "checked_before": {k: v.get(k) for k in ("process", "sources")}})
                    r["version"] = neu
                    ersetze(p, json.dumps(r, ensure_ascii=False, indent=2) + "\n")
                    print(f"{r['id']}: {_regel(neu)}")
    elif a.was == "veroeffentlichen":
        tag = a.datum or heute()
        datetime.date.fromisoformat(tag)
        print(f"PASS: {veroeffentliche(tag)} Fassungen auf den {tag} datiert")
    else:
        fehler, n, f, undatiert = pruefe()
        fehler += gegen(a.gegen) if a.gegen else []
        if a.datiert and undatiert:
            fehler.append(f"{undatiert} Fassungen ohne Datum: python3 scripts/fassungen.py veroeffentlichen")
        for x in fehler:
            print("ERROR:", x)
        print(f"{'FAIL' if fehler else 'PASS'}: {n} Datensätze, {f} Fassungen wiederhergestellt, {undatiert} noch nicht veröffentlicht")
        sys.exit(bool(fehler))


if __name__ == "__main__":
    main()
