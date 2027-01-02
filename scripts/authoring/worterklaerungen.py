#!/usr/bin/env python3
"""Autorenwerkzeug: Worterklärungen (background_note mit scope «word»).

Erklärt Dinge, die man heute kaum mehr kennt (Landwirtschaft, Handwerk, Tempel), im Kontext jedes Verses, in dem sie vorkommen. Der Lesetext
behält das Wort, das dem Urtext am nächsten ist (docs/ZUERITUEUETSCH.md, «Klar oder gedeutet», Entscheid Andi Neck 2027-01-02).

    python3 scripts/authoring/worterklaerungen.py            # alle prüfen und schreiben
    python3 scripts/authoring/worterklaerungen.py --pruefen  # nur prüfen

Eingabe: scripts/authoring/worterklaerungen_daten.json, eine Liste von
    id          «BG-WORT-nnnn»
    references  alle Verse, in denen das Wort steht, einzeln; ausgenommen, wo eine eigene Notiz zum Abschnitt es schon erklärt (`nicht`)
    sucht       regulärer Ausdruck für das hochdeutsche Wort; das Werkzeug meldet Verse, die in `references` oder `nicht` fehlen oder zu viel sind
    topic, text, uncertain, evidence_refs, sources, terms, context, confidence, gsw   wie in hintergrund_buecher.py

Schreibt data/background/words/BG-WORT-*.json und data/localizations/gsw-u-sd-chzh/BG-WORT-*.json, nur bei inhaltlicher Änderung.
KI-Entwurf (Claude) auf Wunsch von Andi Neck; keine fachliche Prüfung erfolgt.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(HERE))
import prose_refs  # noqa: E402
import refs  # noqa: E402
from _lib import localize, write  # noqa: E402

D = ROOT / "data"
LANG, LCODE, LCTX = "gsw-u-sd-chzh", "GSW-ZH", "CTX-CH-ZH-GSW-2026"


def lesetext():
    T = {}
    for f in (D / "translations").glob("TRANS-*-DE-WORKING.json"):
        T.update(json.loads(f.read_text(encoding="utf-8")).get("text_by_reference") or {})
    return T


def fehler(n, T):
    errs = [] if re.fullmatch(r"BG-WORT-\d{4}", n["id"]) else ["ID"]
    errs += [f"{k} fehlt" for k in ("topic", "text", "uncertain") if not n.get(k) or not n["gsw"].get(k)]
    for src in (n["text"], n["uncertain"], n["gsw"]["text"], n["gsw"]["uncertain"]):
        errs += [f"Marke {m}" for m in prose_refs.marks(src) if not refs.is_canonical(m)]
        errs += [f"unmarkierte Stelle {x}" for x in prose_refs.unmarked(src)]
    errs += [f"Umschrift fehlt: {t['word']}" for t in n["terms"] if t["lang"] != "grc" and not t.get("translit")]
    if len(n["gsw"]["terms"]) != len(n["terms"]):
        errs.append("Anzahl Fachwörter gsw")
    da, soll = set(n["references"]) | set(n.get("nicht", [])), {r for r, t in T.items() if re.search(n["sucht"], t)}
    errs += [f"fehlt in references: {' '.join(sorted(soll - da))}"] if soll - da else []
    errs += [f"zu viel in references: {' '.join(sorted(da - soll))}"] if da - soll else []
    return errs


def main(argv):
    N, T, n = json.loads((HERE / "worterklaerungen_daten.json").read_text(encoding="utf-8")), lesetext(), 0
    E = [f"{x['id']}: {e}" for x in N for e in fehler(x, T)]
    if E:
        raise SystemExit("\n".join(E))
    for x in N if "--pruefen" not in argv else []:
        auth = f"KI-Entwurf (Claude) vom {x['date']} auf Wunsch von Andi Neck; keine fachliche Prüfung erfolgt."
        rec = {"id": x["id"], "type": "background_note", "status": "draft", "tags": ["TAG-HISTORICAL-BACKGROUND"], "scope": "word", "context": x["context"],
               "references": sorted(x["references"], key=refs.sort_key) if hasattr(refs, "sort_key") else x["references"], "topic_de": x["topic"], "text_de": x["text"],
               "confidence": x["confidence"], "uncertain_de": x["uncertain"], "evidence_refs": x["evidence_refs"],
               **({"sources_de": x["sources"]} if x.get("sources") else {}), "terms": x["terms"], "authorship_de": auth,
               "knowledge": {"asserted_at": x["date"], "supersedes": None}}
        n += write(D / "background/words" / f"{x['id']}.json", rec, "Worterklärung überarbeitet")
        g = x["gsw"]
        n += localize(x["id"], rec, {"topic_de": g["topic"], "text_de": g["text"], "uncertain_de": g["uncertain"], "terms": g["terms"]}, LANG, LCODE, LCTX,
                      f"KI-Entwurf (Claude) vom {x['date']}; aus dem Hochdeutschen in Züritüütsch gefasst; Mundart noch nicht muttersprachlich geprüft.", x["date"])
    print(f"PASS: {len(N)} Worterklärungen; {n} Dateien geschrieben")


if __name__ == "__main__":
    main(sys.argv[1:])
