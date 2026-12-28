#!/usr/bin/env python3
"""Baut die App (app/lesefluss/) nach build/bible/: index.html, Datenpakete, Schrift und was es zum Lesen ohne Netz braucht.
Regeln der Darstellung: docs/LESEFLUSS.md, Aufteilung der Pakete: docs/PAKETE.md.

Zwei Stufen: scripts/app_pakete.py und scripts/lesefluss_welt.py schreiben die vollständigen Daten je Buch nach build/buecher/ (nicht
veröffentlicht). teilen() macht daraus die Pakete der App: Lesetext je Buch, Kontext und Urtext je Kapitel, nur mit dem, was sie zeigt.

Aufruf:  python3 scripts/build_app.py             alles, unter einer Minute
         python3 scripts/build_app.py --schnell   nur Seite, Menschen, Orte und Zeit; Buchdaten vom letzten vollen Lauf
Ansehen: python3 -m http.server -d build/bible 8765   und dann http://localhost:8765/
Prüfen:  node scripts/test_app.cjs
"""
import gzip
import hashlib
import json
import math
import os
import pathlib
import re
import shutil
import sys

import build_source_map
import fassungen
import lesefluss_welt
import versbestand

ROOT = pathlib.Path(__file__).resolve().parents[1]
QUELLE, ZIEL, BUCH, ZWISCHEN = ROOT / "app/lesefluss", ROOT / "build/bible", ROOT / "build/buecher", ROOT / "build/app-daten.json"
FORMAT = 1   # Aufbau der Pakete. Erhöhen, wenn alte und neue Pakete nicht mehr zusammenpassen: Geräte verwerfen dann, was sie gespeichert haben
lesefluss_welt.BAU = BUCH
lies = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))


def leeren(ordner):   # keine Reste früherer Fassungen
    if ordner.is_dir():
        for x in ordner.iterdir():
            shutil.rmtree(x) if x.is_dir() else x.unlink()


def pakete():
    """Buchdaten neu bauen; Navigation, Zusammenfassungen und Abschnitte zwischenspeichern (--schnell)."""
    import app_pakete
    leeren(BUCH)
    n = app_pakete.schreibe(BUCH)
    ZWISCHEN.write_text(json.dumps({"nav": app_pakete.nav, "sums": app_pakete.core_sums, "sections": app_pakete.core_sections},
                                   ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"PASS: {n} Buchdaten")


def orte():
    """Orte je Vers (OpenBible.info, scripts/import_openbible_orte.py) und die Projektion der Karte: Breite in Grad mal Kosinus."""
    o, lon, lat, breite = lies("app/lesefluss/welt/ortsdaten.json"), (8.0, 54.0), (22.0, 46.0), 2000
    cos = math.cos(math.radians(sum(lat) / 2))
    s = breite / ((lon[1] - lon[0]) * cos)
    return {"w": breite, "h": round((lat[1] - lat[0]) * s), "lon0": lon[0], "la1": lat[1], "s": s, "kx": cos * s,
            "orte": [x[:5] for x in o["orte"]], "verse": o["verse"], "namen": o["namen"]}


if "--schnell" not in sys.argv or not ZWISCHEN.is_file() or not (BUCH / "b").is_dir():
    pakete()
d = {**json.loads(ZWISCHEN.read_text(encoding="utf-8")), "orte": orte()}
lesefluss_welt.baue(d)   # Menschen, Orte, Zeit und Hintergrund: w/welt, w/buecher, w/<BUCH>
SPRACHEN = lies("app/lesefluss/sprachen.json")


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


def teilen():
    """Aus den Buchdaten die Pakete der App (docs/PAKETE.md). k/ und u/ enthalten nur Felder, die seite.js, welt.js und wege.js lesen.
      l/<Sprache>/common        Verzeichnis: Abschnitte mit Titel, Zusammenfassungen der oberen Ebenen
      l/<Sprache>/<BUCH>        Lesetext des Buchs mit dem Datum jeder Fassung, dazu die Verse mit einer Lesart, die im Text ein Zeichen bekommt
      k/<BUCH>.<Kapitel>        Kontext aller Abschnitte, die in diesem Kapitel beginnen (.0: zum ganzen Buch), l/<Sprache>/k/… der Sprachteil
      u/<BUCH>.<Kapitel>        Urtext, Lesarten, Handschriften der Verse des Kapitels, l/<Sprache>/u/… der Sprachteil
      n/<BUCH>.<Kapitel>        nicht kommerzielle Schicht, nie mit den anderen vermischt; BIBLE_APP_NO_NC=1 lässt sie weg
      w/…                       Menschen, Orte, Zeit und Arbeitsweise, für alle Bücher und Sprachen gleich
    Rückgabe: {Paket: Inhalt}."""
    P = {}
    hol = lambda n: json.loads(gzip.decompress((BUCH / f"{n}.json.gz").read_bytes())) if (BUCH / f"{n}.json.gz").is_file() else {}
    nur = lambda x, *felder: {k: x[k] for k in felder if x.get(k) not in (None, "", [])}
    platz = lambda r: tuple(int(x) for x in r.split(".")[1:])
    reihe = {b["code"]: (i, b["verses_per_chapter"]) for i, b in enumerate(d["nav"]["books"])}
    # Abschnitte wie in seite.js, verzeichnis(): Verse, die in der Grundausgabe fehlen, gehören zum Abschnitt davor
    S = []
    for u in d["sections"]:
        for p in u["parts"] or [u]:
            a, z = (p["range"].split("-") * 2)[:2]
            S.append({"id": p["id"], "unit": u["id"], "range": p["range"], "b": a[:3], "a": platz(a), "z": platz(z), "title": p["title"], "summary": p["summary"]})
    S.sort(key=lambda s: (reihe[s["b"]][0], s["a"]))
    for s, n in zip(S, S[1:] + [None]):
        V = reihe[s["b"]][1]
        c, v = s["z"]
        if n and n["b"] == s["b"] and n["a"] >= (c, 0):
            if n["a"][0] == c:
                v = max(v, n["a"][1] - 1)
            elif n["a"] == (c + 1, 1):
                v = V[c - 1]
        elif (not n or n["b"] != s["b"]) and c == len(V):
            v = V[c - 1]
        s["verse"] = [f"{s['b']}.{k}.{i}" for k in range(s["a"][0], c + 1) for i in range(s["a"][1] if k == s["a"][0] else 1, (v if k == c else V[k - 1]) + 1)]
    sprachen = sorted(x.name for x in (BUCH / "l").iterdir())
    assert set(sprachen) == {x["id"] for x in SPRACHEN}, f"app/lesefluss/sprachen.json passt nicht zu den Übersetzungen: {sprachen}"
    assert {x["kurz"]: x["id"] for x in SPRACHEN} == fassungen.KURZ, "Kurznamen in app/lesefluss/sprachen.json und scripts/fassungen.py sind verschieden"
    gemein = {lg: hol(f"l/{lg}/common").get("i18n", {}) for lg in sprachen}
    buecher = sorted({s["b"] for s in S}, key=lambda b: reihe[b][0])
    hat = {lg: set() for lg in sprachen}
    for b in buecher:
        B, Z, W, N = hol(f"b/{b}"), hol(f"z/{b}"), hol(f"w/{b}"), {} if os.environ.get("BIBLE_APP_NO_NC") else hol(f"n/{b}")
        L = {lg: x for lg in sprachen if (x := hol(f"l/{lg}/{b}")).get("layer", {}).get("text")}
        P[f"k/{b}.0"] = {"p": W["p"], "b": W["b"]}
        aufgenommen = [r for r, f in versbestand.bestand(b).items() if f == "aufgenommen"] if b in versbestand.buecher() else []
        # Die Beschriftung «Fehlt in den ältesten Handschriften» ist für das Neue Testament formuliert
        assert b in versbestand.buecher() or not any("⟦" in t for x in L.values() for t in x["layer"]["text"].values()), f"{b}: Kennzeichnung ⟦ ⟧ im Alten Testament braucht eine eigene Beschriftung"
        for lg, x in L.items():
            T = x["layer"]
            hat[lg] |= {s["id"] for s in S if s["b"] == b and any(T["text"].get(r) for r in s["verse"])}
            f = []   # Fassungen zum Zitieren: [Kapitel, Vers, Datum], gilt bis zum nächsten Eintrag; ohne Datum leer
            for r in sorted(T["text"], key=platz):
                if not f or f[-1][2] != T.get("fassung", {}).get(r, ""):
                    f.append([*platz(r), T.get("fassung", {}).get(r, "")])
            P[f"l/{lg}/{b}"] = {"text": T["text"], "f": f, "var": sorted({a["ref"] for a in T.get("alternatives", []) if a["effect"] != "gering"} | {r for r in aufgenommen if T["text"].get(r)})}
        # Kontext: ein Abschnitt liegt immer ganz in einem Paket, auch wenn er über das Kapitel hinausgeht
        for c in sorted({s["a"][0] for s in S if s["b"] == b}):
            hier = [s for s in S if s["b"] == b and s["a"][0] == c]
            ids, verse = {x for s in hier for x in (s["id"], s["unit"])}, {r for s in hier for r in s["verse"]}
            mein = lambda x: x["subject"] in ids or ids & set(x.get("subjects") or [])
            K = {"z": {s["range"]: Z[s["range"]] for s in hier if s["range"] in Z}, "x": {s["id"]: W["x"][s["id"]] for s in hier if s["id"] in W["x"]}, "pa": {s["id"]: W["pa"][s["id"]] for s in hier if s["id"] in W["pa"]},
                 "xref": {r: [q[:2] for q in B["xref"][r]] for s in hier for r in s["verse"] if r in B.get("xref", {})},
                 "relations": [nur(x, "from", "to", "kind") for x in B.get("relations", []) if x["from"] in ids],
                 "core": {x["ref"]: nur(x, "id", "core", "gist", "mode", "moments", "proc") for x in B.get("core", []) if x["level"] == "section" and x["ref"] in {s["range"] for s in hier}},
                 "bg": [nur(x, "id", "topic", "text", "uncertain", "sources", "chapter", "from", "to", "wide") for x in B.get("bg", [])
                        if any(f"{x['chapter']}.{v}" in verse for v in range(x["from"], x["to"] + 1))]}
            for art, felder in KONTEXT.items():
                K[art] = [nur(x, "id", "subject", "subjects", *felder) for x in B.get(art, []) if mein(x)]
            P[f"k/{b}.{c}"] = K
            da = {x["id"]: x for v in K.values() if isinstance(v, list) for x in v if "id" in x} | {x["id"]: x for x in K["core"].values()}
            for lg, x in L.items():
                titel = lambda s: s["summary"] if lg == "de" else gemein[lg].get(s["id"], {}).get("summary") or s["summary"]
                P[f"l/{lg}/k/{b}.{c}"] = {"sum": {s["id"]: titel(s) for s in hier},
                                          "i18n": {i: f for i, v in x.get("i18n", {}).items() if i in da and (f := {k: w for k, w in v.items() if k in da[i]})},
                                          "decisions": {r: [nur(y, "target", "other_options", "note") for y in x["layer"]["decisions"][r]]
                                                        for s in hier for r in s["verse"] if r in x["layer"].get("decisions", {})}}
        # Urtext: je Kapitel, alles über Vers und Nummer des Worts
        kap = lambda r: int(r.split(".")[1])
        wo = {w["id"]: (w["ref"], w["n"]) for w in B["words"]}
        assert len(set(wo.values())) == len(wo), f"{b}: Wortnummern doppelt"
        gebraucht = {a["variant"] for x in L.values() for a in x["layer"].get("alternatives", [])}
        for c in sorted({kap(r) for x in L.values() for r in x["layer"]["text"]} | {kap(w["ref"]) for w in B["words"]}):
            U = {"w": {}, "variants": {v["id"]: {"readings": [nur(q, "id", "text", "editions", "witnesses") for q in v["readings"]],
                                                 "assessment": [nur(q, "reading", "editions") for q in v.get("assessment") or []]}
                                       for v in B.get("variants", []) if v["id"] in gebraucht and kap(v["ref"]) == c},
                 "ed_extra": {r: [nur(e, "grc", "eds") for e in x] for r, x in B.get("ed_extra", {}).items() if kap(r) == c},
                 "e": {r: t for r, t in W["e"].items() if kap(r) == c}}
            if auf := [r for r in aufgenommen if kap(r) == c]:   # im Lesetext, obwohl die Grundausgabe den Vers nicht hat (docs/VERSBESTAND.md)
                U["auf"] = auf
            for w in B["words"]:
                if kap(w["ref"]) == c:   # [Nummer, Wort, Grundform, Umschrift (Hebräisch) bzw. Wort ohne Zeichen, Nummer im hebräischen Schriftwort]
                    U["w"].setdefault(w["ref"], []).append([w["n"], w["text"], (w.get("mac") or {}).get("lemma") or "", w.get("wtr") or (w["word"] if w.get("word", w["text"]) != w["text"] else ""), w.get("word_no") or 0])
            if W.get("q"):
                U["q"] = {"z": W["q"]["z"], "v": {r: x for r, x in W["q"]["v"].items() if kap(r) == c}}
            P[f"u/{b}.{c}"] = U
            for lg, x in L.items():
                T, A, alts = x["layer"], {}, {}
                for a in T.get("alternatives", []):
                    if kap(a["ref"]) == c:
                        A.setdefault(a["ref"], []).append({k: v for k, v in a.items() if k not in ("ref", "basis")})
                        if a["variant"] in x.get("alts", {}):
                            alts[a["variant"]] = nur(x["alts"][a["variant"]], "words", "origin")
                align = {}
                for t, a in T.get("align", {}).items():
                    r, n = wo[t]
                    if kap(r) == c:   # [deutsch, setzt fort, Anmerkung], hinten gekürzt
                        q = [a.get("target") or "", 1 if a.get("first") is False else 0, a.get("note") or ""]
                        align.setdefault(r, {})[n] = q if q[2] else q[:2] if q[1] else q[:1]
                P[f"l/{lg}/u/{b}.{c}"] = {"align": align, "alternatives": A, "alts": alts,
                                          "compare": {r: [nur(q, "text", "title") for q in y] for r, y in x.get("compare", {}).items() if kap(r) == c}}
            if N:
                P[f"n/{b}.{c}"] = {**nur(N["nc"], "attribution", "license"), "dss": {r: [nur(x, "name", "place") for x in y] for r, y in N["dss"].items() if kap(r) == c}}
    for lg in sprachen:
        t = lambda x, k: x[k] if lg == "de" else gemein[lg].get(x["id"], {}).get(k) or x[k]
        P[f"l/{lg}/common"] = {"s": [[s["id"], s["unit"] if s["unit"] != s["id"] else 0, s["range"], t(s, "title")] for s in S if s["id"] in hat[lg]],
                               "sums": {i: gemein[lg].get(i, {}).get("text") or x["text"] for i, x in d["sums"].items() if not i.startswith("SUM-CH-")}}
    for n in ("welt", "buecher", "arbeit"):
        P[f"w/{n}"] = hol(f"w/{n}")
    return P


# Felder der Kontext-Einträge, die die App zeigt
KONTEXT = {"interpretations": ("claim", "caveat", "proc"), "principles": ("text",), "applications": ("ctx_label", "text", "limits"),
           "reflections": ("q", "note", "proc"), "receptions": ("tradition", "period", "text")}


def schreiben(P):
    """Pakete schreiben. Rückgabe: Fassung (Prüfsumme) je Buch und Art, Grösse je Paket.
    Die Seite lädt «<Paket>.json.gz?v=<Fassung>»: Pakete dürfen lange im Zwischenspeicher bleiben, eine neue Fassung kommt trotzdem sofort an.
    Alle Kapitel eines Buchs teilen eine Fassung, sonst trüge jeder Besuch die Prüfsummen von Tausenden Kapiteln."""
    leeren(ZIEL)
    summen, gross = {}, {}
    for n in sorted(P):
        f = ZIEL / f"{n}.json.gz"
        f.parent.mkdir(parents=True, exist_ok=True)
        x = gzip.compress(json.dumps(P[n], ensure_ascii=False, separators=(",", ":")).encode("utf-8"), compresslevel=9, mtime=0)
        f.write_bytes(x)
        g, _, c = n.partition(".")
        summen.setdefault(g, hashlib.sha256()).update(n.encode() + hashlib.sha256(x).digest())
        if c:
            gross.setdefault(g, {})[c] = len(x)
        else:
            gross[g] = len(x)
    return {g: h.hexdigest()[:8] for g, h in summen.items()}, gross


PAKETE = teilen()
versionen, groessen = schreiben(PAKETE)
shutil.copytree(QUELLE / "fonts", ZIEL / "fonts", dirs_exist_ok=True)   # Literata und Figtree, SIL OFL 1.1
stil = (QUELLE / "stil.css").read_text(encoding="utf-8")
schriften = sorted(set(re.findall(r"url\((fonts/[\w.-]+)\)", stil)))
liste = gzip.compress(json.dumps(groessen | {f: (ZIEL / f).stat().st_size for f in schriften}, separators=(",", ":")).encode("utf-8"), compresslevel=9, mtime=0)   # Grösse je Paket: nur für «Offline lesen»
(ZIEL / "o").mkdir()
(ZIEL / "o/pakete.json.gz").write_bytes(liste)
versionen["o/pakete"] = hashlib.sha256(liste).hexdigest()[:8]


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
                b = PAKETE[f"l/de/{a[:3]}"]["text"][s["z"]]
                assert s["zitat"] in b, f"Pfad {p['id']}: «{s['zitat']}» steht nicht in {s['z']}"
    return L


def klassen():
    """Die Wege haben eigene Klassennamen. Ein Name, den auch seite.js oder welt.js benutzt, hat schon einmal den Stammbaum zerstört (.lk: Lücke und Lukas)."""
    css = re.sub(r"/\*.*?\*/", "", (QUELLE / "stil.css").read_text(encoding="utf-8").split("Wege in den Text (wege.js)")[1].split("*/", 1)[1], flags=re.S)
    eigene = {m.group(1) for k in re.findall(r"([^{}]+)\{", css) for x in re.split(r",(?![^(]*\))", k) for m in [re.match(r"^\.([\w-]+)$", x.strip())] if m}
    andere = "".join((QUELLE / f).read_text(encoding="utf-8") for f in ("seite.js", "welt.js", "offline.js"))
    fremd = {w for a in re.findall(r"class=\\?[\"']([^\"']*)", andere) for w in re.findall(r"[\w-]+", a)} | {"mt", "lk"}
    assert len(eigene) > 60 and not eigene & fremd, f"Klassennamen doppelt vergeben: {sorted(eigene & fremd)}"


klassen()
for f in schriften:   # auch die Schrift trägt ihre Fassung in der Adresse
    versionen[f] = hashlib.sha256((ZIEL / f).read_bytes()).hexdigest()[:8]
    stil = stil.replace(f"url({f})", f"url({f}?v={versionen[f]})")
speicher = f"level{FORMAT}-"
daten = {"v": versionen, "speicher": speicher, "sprachen": SPRACHEN, "pfade": pfade(), "zahl": zaehlung(), "nav": d["nav"], "videos": lies("app/lesefluss/videos.json"),
         "bp": {k: v for k, v in lies("app/lesefluss/bibleproject.json").items() if k != "source"}}
seite = (QUELLE / "template.html").read_text(encoding="utf-8")
for marke, inhalt in (("/*__STIL__*/", stil),
                      ("/*__SKRIPT__*/", "".join((QUELLE / f).read_text(encoding="utf-8") for f in ("welt.js", "wege.js", "offline.js", "seite.js"))),
                      ("/*__DATEN__*/null", json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))):
    assert seite.count(marke) == 1, marke
    seite = seite.replace(marke, inhalt)
(ZIEL / "index.html").write_text(seite, encoding="utf-8")
dienst = (QUELLE / "sw.js").read_text(encoding="utf-8")   # liefert Gespeichertes ohne Netz
assert dienst.count("__SPEICHER__") == 1
(ZIEL / "sw.js").write_text(dienst.replace("__SPEICHER__", speicher), encoding="utf-8")
for f in ("manifest.webmanifest", "zeichen.svg"):
    shutil.copy(QUELLE / f, ZIEL / f)
# frühere Adresse der Probe: Links und gemerkte Seiten führen weiter
(ZIEL / "lesen.html").write_text('<!doctype html><meta charset="utf-8"><title>Level Bible</title><script>location.replace("./"+location.hash)</script><a href="./">Level Bible</a>\n', encoding="utf-8")
KURZ = "".join(f"/{x}\n  Cache-Control: no-cache\n" for x in ("", "index.html", "lesen.html", "sw.js", "manifest.webmanifest", "zeichen.svg"))
LANG = "".join(f"/{x}/*\n  Cache-Control: public, max-age=31536000, immutable\n" for x in ("fonts", "k", "l", "n", "o", "u", "w"))
(ZIEL / "_headers").write_text("# Cloudflare Pages: Cache und Sicherheit (erzeugt von scripts/build_app.py)\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n" + KURZ + LANG, encoding="utf-8")
dateien = sum(1 for f in ZIEL.rglob("*") if f.is_file())
assert dateien < 20000, f"{dateien} Dateien: Cloudflare Pages nimmt im freien Tarif höchstens 20'000 (docs/PAKETE.md)"
print(f"PASS: build/bible/index.html ({len(seite) // 1000} kB, gepackt {len(gzip.compress(seite.encode(), 9)) // 1000} kB), {len(PAKETE) + 1} Pakete, {dateien} Dateien")
