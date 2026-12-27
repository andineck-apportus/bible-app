#!/usr/bin/env python3
"""Baut die App (app/lesefluss/) nach build/bible/: index.html, Datenpakete (b/, l/, n/, z/: scripts/app_pakete.py), Menschen, Orte und
Zeit (w/: scripts/lesefluss_welt.py) und die Schrift. Regeln der Darstellung: docs/LESEFLUSS.md.

Aufruf:  python3 scripts/build_app.py             alles, unter einer Minute
         python3 scripts/build_app.py --schnell   nur Seite, Menschen, Orte und Zeit; Datenpakete vom letzten vollen Lauf
Ansehen: python3 -m http.server -d build/bible 8765   und dann http://localhost:8765/
Prüfen:  node scripts/test_app.cjs
"""
import gzip
import hashlib
import json
import math
import pathlib
import re
import shutil
import sys

import build_source_map
import lesefluss_welt

ROOT = pathlib.Path(__file__).resolve().parents[1]
QUELLE, ZIEL, ZWISCHEN = ROOT / "app/lesefluss", ROOT / "build/bible", ROOT / "build/app-daten.json"
lies = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))


def pakete():
    """Datenpakete neu bauen; Navigation, Zusammenfassungen und Abschnitte für die Seite zwischenspeichern (--schnell)."""
    import app_pakete
    if ZIEL.is_dir():   # keine Reste früherer Fassungen veröffentlichen
        for x in ZIEL.iterdir():
            shutil.rmtree(x) if x.is_dir() else x.unlink()
    n = app_pakete.schreibe(ZIEL)
    ZWISCHEN.write_text(json.dumps({"nav": app_pakete.nav, "sums": app_pakete.core_sums, "sections": app_pakete.core_sections},
                                   ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"PASS: {n} Datenpakete")


def orte():
    """Orte je Vers (OpenBible.info, scripts/import_openbible_orte.py) und die Projektion der Karte: Breite in Grad mal Kosinus."""
    o, lon, lat, breite = lies("app/lesefluss/welt/ortsdaten.json"), (8.0, 54.0), (22.0, 46.0), 2000
    cos = math.cos(math.radians(sum(lat) / 2))
    s = breite / ((lon[1] - lon[0]) * cos)
    return {"w": breite, "h": round((lat[1] - lat[0]) * s), "lon0": lon[0], "la1": lat[1], "s": s, "kx": cos * s,
            "orte": [x[:5] for x in o["orte"]], "verse": o["verse"], "namen": o["namen"]}


if "--schnell" not in sys.argv or not ZWISCHEN.is_file():
    pakete()
d = {**json.loads(ZWISCHEN.read_text(encoding="utf-8")), "orte": orte()}
lesefluss_welt.baue(d)   # Menschen, Orte, Zeit und Hintergrund: w/welt, w/buecher, w/<BUCH>


def anfragen(quellen):
    """docs/ANFRAGEN.md: Liste nach Nutzen, Entwürfe und ob schon etwas gesendet ist. Kontaktangaben bleiben draussen."""
    t = (ROOT / "docs/ANFRAGEN.md").read_text(encoding="utf-8")
    zeilen = lambda kopf: [[c.strip() for c in z.strip("|").split("|")] for z in t.split(f"\n## {kopf}", 1)[1].split("\n## ")[0].splitlines() if z.startswith("| ")][1:]
    E = {}
    for nr, _, rest in re.findall(r"^### (\d+)\. (.*)\n([\s\S]*?)(?=^###? |\Z)", t, re.M):
        E[nr] = "\n".join(z[2:] if z.startswith("> ") else "" for z in rest.splitlines() if z.startswith(">")).replace("**", "").strip()
    gesendet = [z[1] for z in zeilen("Protokoll") if not z[2].startswith("–")]
    out = []
    for rang, stelle, was, wozu, _, _, nr, src in zeilen("Liste nach Nutzen"):
        ids = [] if src == "–" else src.split(", ")
        assert E.get(nr) and set(ids) <= quellen, f"ANFRAGEN.md: Zeile {rang}"
        out.append({"n": stelle, "w": was, "z": wozu, "e": E[nr], "q": ids, "g": any(stelle[:12] in g for g in gesendet)})
    assert len(out) >= 9
    return out


def arbeitsweise():
    """Wie wir arbeiten: alle Prozesse mit allen Fassungen (data/processes/) und der Quellenkatalog, für die Seiten #/arbeit."""
    P = {}
    for p in sorted((ROOT / "data/processes").glob("PROC-*.json")):
        x = json.loads(p.read_text(encoding="utf-8"))
        assert x["current"] in [v["version"] for v in x["versions"]], p.name
        P[x["id"][5:]] = {"n": x["names"]["de"], "g": x["group"], "z": x["purpose_de"], "c": x["current"], "v": x["versions"]}
    Q = [{k: x.get(k) for k in ("id", "title", "url", "area", "layer", "rights", "license", "use", "why")} for x in build_source_map.catalog()]
    lesefluss_welt.schreib("arbeit", {"p": P, "q": Q, "a": anfragen({x["id"] for x in Q})})


arbeitsweise()


def zaehlung():
    """Wo die Verszählung deutscher Bibeln (wie im Hebräischen) von der Bezugszählung (KJV) abweicht: je Buch und Kapitel [von, bis, Kapitel, Versatz].
    Quelle: TVTMS (data/versification/). Nötig, damit ein Verweis in der Lutherbibel den richtigen Vers öffnet."""
    out = {}
    for i, b in enumerate(d["nav"]["books"]):
        p = ROOT / f"data/versification/VRS-TVTMS-{b['code']}.json"
        if i >= 39 or not p.is_file():
            continue
        paare = {}
        for e in json.loads(p.read_text(encoding="utf-8"))["entries"]:
            if "Hebrew" not in e["source_type"] or e["action"] != "Renumber verse" or e.get("standard_sub") or not e.get("source_ref") or not e.get("standard_ref"):
                continue
            von, nach = (tuple(map(int, e[k].split(".")[1:])) for k in ("standard_ref", "source_ref"))
            if von != nach:
                paare.setdefault(von, nach)
        for (c, v), (c2, v2) in sorted(paare.items()):
            L = out.setdefault(b["code"], {}).setdefault(str(c), [])
            if L and L[-1][1] == v - 1 and L[-1][2:] == [c2, v2 - v]:
                L[-1][1] = v
            else:
                L.append([v, v, c2, v2 - v])
    assert out["MIC"]["5"] == [[1, 1, 4, 13], [2, 15, 5, -1]] and out["MAL"]["4"][0][2:] == [3, 18] and out["PSA"]["51"][0][2:] == [51, 2], "Verszählung"
    return out


# Version je Paket (Prüfsumme): die Seite lädt «<paket>.json.gz?v=…», damit Pakete lange im Zwischenspeicher bleiben dürfen und eine neue
# Fassung trotzdem sofort ankommt (_headers)
versionen = {str(f.relative_to(ZIEL))[:-8]: hashlib.sha256(f.read_bytes()).hexdigest()[:8] for f in sorted(ZIEL.rglob("*.json.gz"))}
def pfade():
    """Pfade der Wege (app/lesefluss/pfade.json): jede Stelle muss ein Abschnitt sein, jedes Kurzstück darin liegen, jedes Zitat wörtlich stimmen."""
    abschnitte = {p["range"] for u in d["sections"] for p in (u["parts"] or [u])}
    zahl = lambda r: tuple(int(x) for x in r.split(".")[1:])
    L = lies("app/lesefluss/pfade.json")["pfade"]
    for p in L:
        for s in p["s"]:
            assert s["r"] in abschnitte, f"Pfad {p['id']}: {s['r']} ist kein Abschnitt"
            a, z = s["r"].split("-")
            for q in s.get("kurz", s["r"]).split("-"):
                assert q[:3] == a[:3] and zahl(a) <= zahl(q) <= zahl(z), f"Pfad {p['id']}: {q} liegt nicht in {s['r']}"
            if "zitat" in s:
                b = json.loads(gzip.decompress((ZIEL / f"l/de/{a[:3]}.json.gz").read_bytes()))["layer"]["text"][s["z"]]
                assert s["zitat"] in b, f"Pfad {p['id']}: «{s['zitat']}» steht nicht in {s['z']}"
    return L


def klassen():
    """Die Wege haben eigene Klassennamen. Ein Name, den auch seite.js oder welt.js benutzt, hat schon einmal den Stammbaum zerstört (.lk: Lücke und Lukas)."""
    css = re.sub(r"/\*.*?\*/", "", (QUELLE / "stil.css").read_text(encoding="utf-8").split("Wege in den Text (wege.js)")[1].split("*/", 1)[1], flags=re.S)
    eigene = {m.group(1) for k in re.findall(r"([^{}]+)\{", css) for x in re.split(r",(?![^(]*\))", k) for m in [re.match(r"^\.([\w-]+)$", x.strip())] if m}
    andere = "".join((QUELLE / f).read_text(encoding="utf-8") for f in ("seite.js", "welt.js"))
    fremd = {w for a in re.findall(r"class=\\?[\"']([^\"']*)", andere) for w in re.findall(r"[\w-]+", a)} | {"mt", "lk"}
    assert len(eigene) > 60 and not eigene & fremd, f"Klassennamen doppelt vergeben: {sorted(eigene & fremd)}"


klassen()
daten = {"v": versionen, "pfade": pfade(), "zahl": zaehlung(), "nav": d["nav"], "sums": d["sums"], "sections": d["sections"], "videos": lies("app/lesefluss/videos.json"),
         "bp": {k: v for k, v in lies("app/lesefluss/bibleproject.json").items() if k != "source"}}
seite = (QUELLE / "template.html").read_text(encoding="utf-8")
for marke, inhalt in (("/*__STIL__*/", (QUELLE / "stil.css").read_text(encoding="utf-8")),
                      ("/*__SKRIPT__*/", (QUELLE / "welt.js").read_text(encoding="utf-8") + (QUELLE / "wege.js").read_text(encoding="utf-8") + (QUELLE / "seite.js").read_text(encoding="utf-8")),
                      ("/*__DATEN__*/null", json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))):
    assert seite.count(marke) == 1, marke
    seite = seite.replace(marke, inhalt)
(ZIEL / "index.html").write_text(seite, encoding="utf-8")
# frühere Adresse der Probe: Links und gemerkte Seiten führen weiter
(ZIEL / "lesen.html").write_text('<!doctype html><meta charset="utf-8"><title>Level Bible</title><script>location.replace("./"+location.hash)</script><a href="./">Level Bible</a>\n', encoding="utf-8")
shutil.copytree(QUELLE / "fonts", ZIEL / "fonts", dirs_exist_ok=True)   # Literata und Figtree, SIL OFL 1.1
KURZ = "".join(f"/{x}\n  Cache-Control: no-cache\n" for x in ("", "index.html", "lesen.html"))
LANG = "".join(f"/{x}/*\n  Cache-Control: public, max-age=31536000, immutable\n" for x in ("b", "l", "n", "w", "z"))
(ZIEL / "_headers").write_text("# Cloudflare Pages: Cache und Sicherheit (erzeugt von scripts/build_app.py)\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n" + KURZ + LANG, encoding="utf-8")
print(f"PASS: build/bible/index.html ({len(seite) // 1000} kB), {len(versionen)} Pakete")
