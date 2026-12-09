#!/usr/bin/env python3
"""Gruppengerüst: gemalte Bilder für die zehn Buchgruppen (Auftrag Andi Neck 2026-12-07/09: «Bei den Buchgruppen erzeuge bitte
selber Bilder nach unserem Muster, wie wir es bereits gemacht haben»).

Muster ist das Buchgerüst (buchgeruest.py): je Feld des Bildauftrags eine Station, als Szene gemalt und automatisch geprüft.
Der Bildauftrag BRIEF-GROUP-<nn> besteht schon und gilt genau: gleich viele Stationen, gleiche Stellen. Das Band unter jedem
Bild ist der geprüfte Kartentext des bisherigen Strukturbilds (strukturgeruest_daten/karten.json), Hochdeutsch und Züritüütsch.

Quelle je Gruppe: scripts/authoring/bilder_aquarell_daten/gruppe/GROUP-<nn>.json (Format wie buch/<BUCH>.json, Schlüssel
«gruppe» statt «buch»; Stellen dürfen in jedem Buch der Gruppe liegen). Daraus entsteht der Szenenplan
bilder_aquarell_daten/szenen-gruppe-<nn>.json. Weil der Plan nicht «szenen-struktur-» heisst, lässt strukturgeruest.py die
Gruppe danach aus (schon_aquarell); danach also einmal `strukturgeruest.py schreiben` laufen lassen.

  python3 scripts/authoring/gruppengeruest.py pruefen [GROUP-06 …]
  python3 scripts/authoring/gruppengeruest.py schreiben [GROUP-06 …]
  Malen: Workflow bilder-aquarell, Schritt auto-neu, szenen = GROUP-06-B1,GROUP-06-B2 (Start aus der Sitzung: AGENTS.md).
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import buchgeruest as B  # noqa: E402

ROOT = B.ROOT
QUELLE = B.DATEN / "gruppe"
NAV = B.lade(ROOT / "data/navigation/NAV-PROT66-KJV.json")
GRUPPEN = {g["id"]: g for g in NAV["groups"]}
KARTEN = B.lade(ROOT / "scripts/authoring/strukturgeruest_daten/karten.json")
_stelle_buch = B.stelle_ok


def pruefe(d, gid):
    """Prüfungen des Buchgerüsts, mit zwei Unterschieden: Stellen dürfen in jedem Buch der Gruppe liegen, und das Band muss
    der Kartentext des Bildauftrags sein."""
    buecher = set(GRUPPEN[gid]["books"])
    B.stelle_ok = lambda ref, _b: isinstance(ref, str) and ref[:3] in buecher and _stelle_buch(ref, ref[:3])
    try:
        f = B.pruefe({**d, "buch": d.get("gruppe")}, gid)
    finally:
        B.stelle_ok = _stelle_buch
    f = [x for x in f if "Stationen, erlaubt 3–6" not in x]   # Gruppen haben ein bis vier Felder (Bildauftrag)
    if not 1 <= len(d.get("stationen") or []) <= 4:
        f.append(f"{len(d.get('stationen') or [])} Stationen, erlaubt 1–4")
    # Malbeschreibungen gelten für das ganze Bildlexikon (der Stil-Datensatz übernimmt sie): Eine andere Beschreibung hier würde
    # das geprüfte Einzelbild des Eintrags als veraltet markieren. Darum muss sie wörtlich die bestehende sein.
    stil = (B.lade(ROOT / "data/illustrations/styles/ILLSTYLE-AQUARELL.json").get("renderings") or {})
    for fid, text in (d.get("figuren") or {}).items():
        alt = (stil.get(fid) or {}).get("description_en")
        if alt and alt != text:
            f.append(f"figuren {fid}: Beschreibung weicht vom Stil-Datensatz ab (dort: {alt[:60]}…); wörtlich übernehmen")
    if not (B.BRIEFS / f"BRIEF-{gid}.json").exists():
        f.append(f"Bildauftrag BRIEF-{gid} fehlt")
    karten = KARTEN.get(f"BRIEF-{gid}") or []
    for i, s in enumerate(d.get("stationen") or []):
        if s.get("form") != "szene":
            f.append(f"{s.get('id')}: im Gruppengerüst wird jede Station gemalt (form szene)")
        k = karten[i] if i < len(karten) else None
        if not k or (s.get("band") or {}) != {"de": k["de"], "gsw": k["gsw"]}:
            f.append(f"{s.get('id')}: band muss der Kartentext des Bildauftrags sein ({k and k['de']!r})")
    return f


def schreibe(gid, d):
    st = d["stationen"]
    szenen = {}
    for i, s in enumerate(st, 1):
        szenen[s["id"]] = {"brief": f"BRIEF-{gid}", "panel": i, "reference": s["reference"], "form": "szene", "form_grund_de": s["form_grund_de"],
                           "depicts": s.get("depicts", []), "bild_en": s["bild_en"], "speech": [], "evidence": s["evidence"],
                           "pruefung": s["pruefung"], "band": s["band"], **({"ausnahmen": s["ausnahmen"]} if s.get("ausnahmen") else {})}
    plan = {"_hinweis": f"Gruppengerüst {gid} (scripts/authoring/gruppengeruest.py aus gruppe/{gid}.json). Jede Station wird gemalt und automatisch "
                        "geprüft; Felder und Stellen aus dem Bildauftrag, Band aus den Kartentexten (karten.json).",
            "basis": [], "tags": [], "figurenblatt": None, "stand": d.get("stand") or B.HEUTE,
            "figuren": d.get("figuren", {}), "kenn_en": d.get("kenn_en", {}), "pruef": d.get("pruef", {}),
            "bilder": [{"id": f"ILL-AQU-{gid}", "brief": f"BRIEF-{gid}", "level": "group", "reference": "", "target": f"SUM-{gid}",
                        "felder": [s["id"] for s in st], "note_de": d["note_de"]}],
            "szenen": szenen}
    (B.DATEN / f"szenen-gruppe-{gid.split('-')[1]}.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("pruefen", "schreiben"):
        print(__doc__)
        sys.exit(1)
    gruppen = [g.upper() for g in sys.argv[2:]] or sorted(p.stem for p in QUELLE.glob("GROUP-*.json"))
    ok = True
    for g in gruppen:
        p = QUELLE / f"{g}.json"
        if g not in GRUPPEN or not p.exists():
            print(f"{g}: unbekannte Gruppe oder keine Datei {p.relative_to(ROOT)}")
            ok = False
            continue
        d = B.lade(p)
        f = pruefe(d, g)
        if f:
            ok = False
            print(f"{g}: {len(f)} Fehler\n  " + "\n  ".join(f))
            continue
        print(f"{g}: in Ordnung ({len(d['stationen'])} Szenen)")
        if sys.argv[1] == "schreiben":
            schreibe(g, d)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
