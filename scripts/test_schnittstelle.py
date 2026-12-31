#!/usr/bin/env python3
"""Prüft die Textschnittstelle in build/bible/api/ (docs/SCHNITTSTELLE.md). Zuvor: python3 scripts/build_app.py

  1. Vertrag: Jede Datei passt genau zu schema/api-v1.json, ohne unbekannte Felder. Gegenüber dem vorigen Stand ist im Vertrag nichts weggefallen.
  2. Vollständig: Jeder Vers jedes ganz übersetzten Buchs aus data/translations/ kommt mit gleichem Wortlaut und Datum an, auch ⟦ ⟧ ist wiederherstellbar.
  3. Stichproben: Verszählung, Gottesname, Hinweise, Hintergrund, Urtext, Kopfzeilen, nichts aus data-nc/.
Aufruf: python3 scripts/test_schnittstelle.py [--gegen <Commit>]   Vergleichsstand des Vertrags, sonst origin/main
Nur Standardbibliothek. BIBLE_API: anderer Ordner als build/bible/api.
"""
import json
import os
import pathlib
import re
import subprocess
import sys

import gottesname
import zaehlung_de

ROOT = pathlib.Path(__file__).resolve().parents[1]
API = pathlib.Path(os.environ.get("BIBLE_API") or ROOT / "build/bible/api")
VERTRAG = ROOT / "schema/api-v1.json"
lies = lambda p: json.loads(p.read_text(encoding="utf-8"))
TYP = {"object": dict, "array": list, "string": str, "integer": int, "boolean": bool, "null": type(None)}
fehler = []


def pruefe(wert, s, wo, S):
    """Streng: Felder, die der Vertrag nicht nennt, sind Fehler. So kommt keines dazu, ohne dass es dort steht."""
    if "$ref" in s:
        s = S["$defs"][s["$ref"].removeprefix("#/$defs/")]
    T = s["type"] if isinstance(s["type"], list) else [s["type"]]
    if not any(isinstance(wert, TYP[t]) and not (t == "integer" and isinstance(wert, bool)) for t in T):
        return fehler.append(f"{wo}: erwartet {'/'.join(T)}")
    if "enum" in s and wert not in s["enum"] or "pattern" in s and not re.search(s["pattern"], wert) or "minimum" in s and wert < s["minimum"]:
        fehler.append(f"{wo}: Wert {wert!r} nicht erlaubt")
    if isinstance(wert, dict):
        P, frei = s.get("properties", {}), s.get("additionalProperties")
        fehler.extend(f"{wo}: Pflichtfeld {k} fehlt" for k in s.get("required", []) if k not in wert)
        for k, x in wert.items():
            if k in P or frei:
                pruefe(x, P.get(k) or frei, f"{wo}.{k}", S)
            else:
                fehler.append(f"{wo}: Feld {k} steht nicht im Vertrag")
    if isinstance(wert, list):
        if not s.get("minItems", 0) <= len(wert) <= s.get("maxItems", len(wert)):
            fehler.append(f"{wo}: {len(wert)} Einträge")
        for i, x in enumerate(wert):
            pruefe(x, s["items"], f"{wo}[{i}]", S)


def bruch(alt, neu, wo=""):
    """Was im Vertrag weggefallen oder enger geworden ist: Programme verlassen sich darauf"""
    out = []
    for k, a in alt.items():
        n = neu.get(k)
        if k in ("description", "title", "$schema"):
            continue
        if n is None:
            out.append(f"{wo}/{k} fehlt")
        elif k == "required":
            out += [f"{wo}: {x} ist nicht mehr Pflicht" for x in a if x not in n]
        elif k == "enum":
            out += [f"{wo}: Wert {x} fällt weg" for x in a if x not in n]
        elif isinstance(a, dict):
            out += bruch(a, n, f"{wo}/{k}")
        elif a != n:
            out.append(f"{wo}/{k}: {a} → {n}")
    return out


def main():
    S, V = lies(VERTRAG), API / "v1"
    # 1. Vertrag
    gegen = sys.argv[sys.argv.index("--gegen") + 1] if "--gegen" in sys.argv else "origin/main"
    alt = subprocess.run(["git", "show", f"{gegen}:schema/api-v1.json"], cwd=ROOT, capture_output=True, text=True)
    if not alt.returncode:
        fehler.extend(f"Vertrag gebrochen: {x}. Dafür braucht es /api/v2/ (docs/SCHNITTSTELLE.md)" for x in bruch(json.loads(alt.stdout), S))
    assert bruch({"a": {"required": ["x"], "enum": [1]}}, {"a": {"required": [], "enum": [2]}}) and not bruch({"a": {"enum": [1]}}, {"a": {"enum": [1, 2]}, "b": 1}), "bruch() erkennt Änderungen nicht"
    D = {str(p.relative_to(V)): lies(p) for p in sorted(V.rglob("*.json"))}
    ART = [(r"index\.json", "index"), (r"numbering\.json", "numbering"), (r"[a-z]+/study/\w{3}\.\d+\.json", "study"), (r"[a-z]+/\w{3}\.\d+\.json", "chapter"), (r"[a-z]+/\w{3}\.json", "book")]
    zahl = {}
    for n, x in D.items():
        art = next((a for m, a in ART if re.fullmatch(m, n)), None)
        zahl[art] = zahl.get(art, 0) + 1
        pruefe(x, S["$defs"][art], n, S) if art else fehler.append(f"{n}: unbekannte Datei")
    # Gottesname: «JHWH Gott» gehört nur zusammen, wenn «Gott» zum Namen gehört, nicht vor «ist» (31.12.2026)
    for t, f, soll in (("Wenn JHWH Gott ist, dann folgt ihm nach!", "N", "Wenn der HERR Gott ist, dann folgt ihm nach!"),   # 1KI.18.21, JOS.22.34, PSA.100.3
                       ("Und JHWH Gott rief den Menschen.", "N", "Und Gott der HERR rief den Menschen."),   # GEN.3.9
                       ("Ich habe beim Herrn JHWH meine Zuflucht genommen.", "D", "Ich habe bei Gott dem HERRN meine Zuflucht genommen."),   # PSA.73.28
                       ("Denn eine Arbeit ist das für den Herrn JHWH.", "A", "Denn eine Arbeit ist das für Gott den HERRN.")):   # JER.50.25
        if (hat := gottesname.ersetze(t, f)) != soll:
            fehler.append(f"Gottesname: «{hat}» statt «{soll}»")
    # 2. Jeder Vers, unabhängig vom App-Bau aus data/translations/ gelesen
    I, NAV = D["index.json"], {b["code"]: b["verses_per_chapter"] for b in lies(ROOT / "data/navigation/NAV-PROT66-KJV.json")["books"]}
    faelle, verse, teilweise = gottesname.lade(), 0, []
    for L, kurz in zip(I["languages"], ("DE", "GSW-ZH")):
        lg, soll, datum = L["id"], {}, {}
        for p in (ROOT / "data/translations").glob(f"TRANS-*-{kurz}-WORKING.json"):
            x = lies(p)
            for r, t in (x.get("text_by_reference") or {}).items():
                soll[r], datum[r] = t, x["version"].get("date") or ""
        da = {b for b in NAV if {int(r.split(".")[1]) for r in soll if r[:3] == b} == set(range(1, len(NAV[b]) + 1))}
        teilweise += sorted({r[:3] for r in soll} - da)
        if set(L["books"]) != da:
            fehler.append(f"{lg}: Bücher {sorted(set(L['books']) ^ da)} fehlen oder sind zu viel")
        herr = gottesname.alle(soll, faelle)[0] if lg == "de" else {}
        ist = set()
        for b in L["books"]:
            B = D.get(f"{lg}/{b}.json") or {"chapters": []}
            offen = False
            for c in range(1, len(NAV[b]) + 1):
                K = D.get(f"{lg}/{b}.{c}.json")
                if not K or f"{lg}/study/{b}.{c}.json" not in D:
                    fehler.append(f"{lg}/{b}.{c}: Datei fehlt")
                    continue
                if {k: x for k, x in K.items() if k in B["chapters"][c - 1]} != B["chapters"][c - 1]:
                    fehler.append(f"{lg}/{b}: Kapitel {c} im ganzen Buch ist anders als einzeln")
                if L["books"][b]["dates"][c - 1] != max(f["date"] for f in K["versions"]):
                    fehler.append(f"{lg}/{b}.{c}: Datum im Verzeichnis")
                for x in K["verses"]:
                    r, t = f"{b}.{c}.{x['v']}", x["text"]
                    ist.add(r)
                    roh = soll.get(r, "").strip()
                    if t != re.sub("[⟦⟧]", "", roh):
                        fehler.append(f"{lg} {r}: Wortlaut weicht ab")
                    if ("later_from" in x) != (offen or "⟦" in roh) or x.get("later_from") and t[:x["later_from"]] + "⟦" + t[x["later_from"]:] != roh.replace("⟧", ""):
                        fehler.append(f"{lg} {r}: later_from passt nicht zu ⟦ ⟧")
                    offen = (offen or "⟦" in roh) and "⟧" not in roh
                    if x.get("lord") != (re.sub("[⟦⟧]", "", herr[r]).strip() if r in herr else None):
                        fehler.append(f"{lg} {r}: «der HERR»")
                    if tuple(x.get("shown", (c, x["v"]))) != zaehlung_de.deutsch(b).get((c, x["v"]), (c, x["v"])):
                        fehler.append(f"{lg} {r}: deutsche Zählung")
                    F = [f["date"] for f in K["versions"] if f["from"] <= x["v"] <= f["to"]]
                    if F != [datum.get(r)]:
                        fehler.append(f"{lg} {r}: Fassung {F} statt {datum.get(r)}")
        fehlt = {r for r in soll if r[:3] in da} ^ ist
        fehler.extend(f"{lg} {r}: fehlt oder ist zu viel" for r in sorted(fehlt))
        verse += len(ist)
    # 3. Stichproben
    text = lambda f, v, k="text": next(x for x in D[f"de/{f}.json"]["verses"] if x["v"] == v).get(k)
    hinweis = lambda f: [(h["from"], h["to"], h["kind"]) for h in D[f"de/{f}.json"].get("notes", [])]
    pruef = {
        "Jona 2,1": text("JON.1", 17, "shown") == [2, 1] and D["de/JON.2.json"]["shown_chapters"] == [{"chapter": 2, "from": [1, 17], "to": [2, 10]}],
        "Zählung hin und zurück": D["numbering.json"]["books"]["JON"]["to_internal"]["2.1"] == ["1.17", "1.17"] and D["numbering.json"]["books"]["REV"]["to_internal"]["12.18"] == ["13.1", "13.1"]
                                  and D["numbering.json"]["books"]["2CO"]["to_internal"]["13.12"] == ["13.12", "13.13"] and D["numbering.json"]["books"]["MAL"]["shown_verses"] == [14, 17, 24],
        "Gottesname": text("JON.1", 17).startswith("Und JHWH") and text("JON.1", 17, "lord").startswith("Und der HERR") and "lord" not in D["gsw/JON.1.json"]["verses"][0],
        "Versbestand": (21, 21, "absent") in hinweis("MAT.17") and (9, 20, "not_in_oldest") in hinweis("MRK.16") and (8, 8, "not_in_oldest") in hinweis("MRK.16") and (1, 11, "not_in_oldest") in hinweis("JHN.8")
                       and (25, 27, "added") in hinweis("ROM.16") and (36, 37, "not_in_oldest") in hinweis("JOS.21") and text("JHN.8", 11, "later_from") == 0 and text("JHN.8", 12, "later_from") is None,
        "Urtext": [w["as"] for w in D["de/study/JON.1.json"]["words"]["17"]][:2] == ["Und · bestimmte", "JHWH"] and D["de/study/JHN.1.json"]["words"]["1"][1]["tr"] == "archḗi",
        "Hintergrund": bool(D["de/study/JON.1.json"]["background"]) and D["gsw/study/JON.1.json"]["background"] != D["de/study/JON.1.json"]["background"],
        "keine Marken und Zeichen": not any("[[" in (roh := json.dumps(x, ensure_ascii=False)) or "⟦" in roh for x in D.values()),
        "nichts aus data-nc": not any("CC-BY-NC" in (roh := json.dumps(x, ensure_ascii=False)) or "CC BY-NC" in roh for x in D.values()),
        "Kopfzeilen": "/api/*\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=3600" in (API.parent / "_headers").read_text(encoding="utf-8") if (API.parent / "_headers").is_file() else True,
        "Baustein, Beispiel, Fehlerseite": all((API / n).is_file() for n in ("404.html", "v1/index.html", "v1/bibelstelle.js")),
    }
    fehler.extend(f"Stichprobe: {n}" for n, gut in pruef.items() if not gut)
    for f in fehler[:40]:
        print("FAIL:", f)
    if fehler:
        raise SystemExit(f"{len(fehler)} Fehler")
    print(f"PASS: Schnittstelle: {len(D)} Dateien nach Vertrag, {verse} Verse in {len(I['languages'])} Sprachen gleich wie in data/translations/, {len(pruef)} Stichproben"
          + (f"; Vertrag gegen {gegen[:12]} geprüft" if not alt.returncode else f"; Vertrag ohne Vergleich, bei {gegen[:12]} gibt es ihn nicht")
          + (f"; noch nicht ganz übersetzt und darum nicht dabei: {' '.join(teilweise)}" if teilweise else ""))


if __name__ == "__main__":
    main()
