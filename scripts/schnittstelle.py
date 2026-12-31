#!/usr/bin/env python3
"""Textschnittstelle für andere Programme: build/bible/api/v1/ (docs/SCHNITTSTELLE.md). Aufgerufen von scripts/build_app.py, nur Standardbibliothek.

Inhalt: der Bibeltext jedes ganz übersetzten Buchs, Hinweise zum Versbestand, Hintergrund und Urtext mit Wortzuordnung. Alles stammt aus dem freien
Kern data/, nichts aus data-nc/. Felder dürfen dazukommen; keines verschwindet oder ändert seine Bedeutung, dafür gibt es sonst /api/v2/. Der Vertrag
steht in schema/api-v1.json, geprüft von scripts/test_schnittstelle.py.
"""
import json
import pathlib
import re
import shutil
import unicodedata

import gottesname
import prose_refs
import refs
import versbestand
import zaehlung_de

ROOT = pathlib.Path(__file__).resolve().parents[1]
QUELLE = ROOT / "app/schnittstelle"
ADRESSE = "https://levelbible.pages.dev"
CC0 = {"id": "CC0-1.0", "url": "https://creativecommons.org/publicdomain/zero/1.0/deed.de"}
KOPFZEILEN = ("/api/*\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=3600\n")
_ref = lambda b, o: f"{b}.{o[0]}.{o[1]}"
_punkt = lambda o: f"{o[0]}.{o[1]}"
_vers = lambda R: "–".join(dict.fromkeys(r.split(".")[2] for r in (R[0], R[-1])))

# Umschrift des Griechischen wie in der App (trWord in app/lesefluss/seite.js); scripts/test_bibelstelle.cjs vergleicht beide an jedem Wort
GRIECHISCH = dict(zip("αβγδεζηθικλμνξοπρσςϲτυφχψω", "a b g d e z ē th i k l m n x o p r s s s t y ph ch ps ō".split()))
RAUH, TREMA, JOTA, AKUT = "\u0314", "\u0308", "\u0345", re.compile("[\u0301\u0342]")


def umschrift(wort):
    L = []
    for ch in unicodedata.normalize("NFD", wort):
        if "\u0300" <= ch <= "\u036f":
            if L:
                L[-1][1] += ch
        else:
            L.append([ch.lower(), "", ch != ch.lower()])
    out, rauh, erst, betont, i = "", False, True, False, 0
    while i < len(L):
        b, m, gross = L[i]
        n = L[i + 1] if i + 1 < len(L) else None
        i += 1
        if b not in GRIECHISCH:
            out += "’" if b in "ʼ’" else ""
            continue
        if b in "αεηου" and n and (n[0] == "υ" and b != "υ" or b == "υ" and n[0] == "ι") and TREMA not in n[1]:
            t = "ou" if b == "ο" else ("u" if b == "υ" else GRIECHISCH[b]) + ("u" if n[0] == "υ" else "i")
            m += n[1]
            i += 1
        elif b == "ρ" and RAUH in m:
            t = "rh"
        elif b == "γ" and n and n[0] in "γκξχ":
            t = "n"
        else:
            t = GRIECHISCH[b]
        rauh = rauh or RAUH in m and b != "ρ"
        if not betont and AKUT.search(m):
            t, betont = re.sub(r"([aeiouyēō])(?!.*[aeiouyēō])", "\\1\u0301", t, count=1), True
        t += "i" if JOTA in m else ""
        if erst:
            t = "h" + t if rauh else t
            t = t[0].upper() + t[1:] if gross or L[0][2] else t
        erst = rauh = False
        out += t
    return unicodedata.normalize("NFC", out)


def klartext(text):
    """Marken [[JON.1.17]] als Text in der Zählung deutscher Bibeln: «Jona 2,1»"""
    def um(m):
        T = []
        for t in m.group(1).split("-"):
            b, *o = t.split(".")
            T.append(t if len(o) < 2 else _ref(b, zaehlung_de.deutsch(b).get(tuple(map(int, o)), tuple(map(int, o)))))
        return f"[[{'-'.join(T)}]]"
    return prose_refs.render(prose_refs.MARK_RE.sub(um, text))


def hinweise(b, c, text):
    """Verse, deren Bestand nicht selbstverständlich ist: [{from, to, kind, text}], auf Hochdeutsch und in der Zählung deutscher Bibeln"""
    at, F = b not in versbestand.buecher(), {}
    for r, f in versbestand.bestand(b).items():
        k, v = map(int, r.split(".")[1:])
        if k == c and f in ART:
            F[v] = f, f == "luecke" and not at and not versbestand.fehlt_beiden(r)
    for v, t in text.items():   # ⟦ beginnt mitten im Vers: der Schluss des Verses gehört dazu
        if t.find("⟦") > 0 and v not in F and t.lstrip("«‹ ")[0] != "⟦":
            F[v] = "teil", False
    out = []
    for v, f in sorted(F.items()):
        if out and out[-1][1] == v - 1 and out[-1][2] == f and f[0] != "teil":
            out[-1][1] = v
        else:
            out.append([v, v, f])
    N = []
    for a, z, (f, uneinig) in out:
        (k1, v1), (_, v2) = (zaehlung_de.deutsch(b).get((c, x), (c, x)) for x in (a, z))
        viele = a != z
        wer = f"Die Verse {v1}–{v2}" if viele else f"Vers {v1}"
        fehlt, steht = ("fehlen", "stehen") if viele else ("fehlt", "steht")
        if f == "teil":
            s = f"Der Schluss von {wer} ab «{_anfang(text[a])} …» fehlt in den ältesten erhaltenen Handschriften."
        elif f == "strich":
            s = f"{wer} {fehlt} in {'fast allen hebräischen Handschriften der masoretischen Überlieferung' if at else 'den ältesten erhaltenen Handschriften'}."
        elif f == "aufgenommen":
            s = f"{wer} {steht} nicht in der griechischen Ausgabe, aus der hier übersetzt wird, aber in den ältesten erhaltenen Handschriften."
        elif at:
            if zaehlung_de.zurueck(b).get((k1, v1), ((c, a),) * 2)[1] != (c, z):   # deutsche Bibeln zählen ihn mit dem nächsten zusammen (Neh 7,68)
                wer = f"Der Anfang von Vers {v1}"
            s = f"{wer} {steht} nicht im hebräischen Text, aus dem hier übersetzt wird (Westminster Leningrad Codex)."
        else:
            s = f"{wer} {steht} hier nicht: " + ("Die ältesten erhaltenen Handschriften sind sich nicht einig, und die griechische Ausgabe, aus der hier übersetzt wird, lässt " + ("sie" if viele else "ihn") + " weg."
                if uneinig else f"{'Sie fehlen' if viele else 'Er fehlt'} in den ältesten erhaltenen Handschriften.")
        N.append({"from": a, "to": z, "kind": ART[f], "text": s})
    return N


ART = {"strich": "not_in_oldest", "teil": "not_in_oldest", "aufgenommen": "added", "luecke": "absent"}
_anfang = lambda t: " ".join(re.sub("[⟦⟧«‹„]", "", t[t.find("⟦"):]).split()[:3]).rstrip(",;:.")


def kapitel(b, c, V, text, fassung, herr):
    """Ein Kapitel. text {Vers: Wortlaut}, fassung [[Kapitel, Vers, Datum], …] ab wo sie gilt, herr {Stelle: Wortlaut mit «der HERR»}"""
    hin, letzt = zaehlung_de.deutsch(b), V[c - 1]
    F = [f for f in fassung if f[0] == c]
    if not F or F[0][1] > 1:   # die Fassung begann in einem früheren Kapitel
        F.insert(0, [c, 1, [f for f in fassung if f[0] < c][-1][2]])
    K = {"chapter": c, "versions": [{"from": f[1], "to": n[1] - 1 if n else letzt, "date": f[2]} for f, n in zip(F, F[1:] + [None])], "verses": []}
    offen = False
    for v, roh in sorted(text.items()):
        x = {"v": v, "text": re.sub("[⟦⟧]", "", roh).strip()}
        if h := herr.get(_ref(b, (c, v))):
            x["lord"] = re.sub("[⟦⟧]", "", h).strip()
        if (d := hin.get((c, v), (c, v))) != (c, v):
            x["shown"] = list(d)
        if offen or "⟦" in roh:   # ab diesem Zeichen fehlt der Text in den ältesten Handschriften; 0: ganzer Vers
            vorn = "" if offen else roh.lstrip()[:roh.lstrip().index("⟦")]
            x["later_from"] = len(vorn) if vorn.strip("«‹„ ") else 0
            assert not (x["later_from"] and "lord" in x), f"{b} {c},{v}: later_from gilt nur für text"
            offen = "⟧" not in roh
        K["verses"].append(x)
    assert not offen or (c < len(V)), f"{b} {c}: ⟦ nicht geschlossen"
    if N := hinweise(b, c, text):
        K["notes"] = N
    D = [i for i, _ in enumerate(zaehlung_de.verse(b), 1) if any(hin.get((c, v), (c, v))[0] == i for v in range(1, letzt + 1))]
    G = []
    for i in D:   # welche Verse das deutsche Kapitel umfasst, z. B. Jona 2: JON.1.17 bis JON.2.10
        E = [(k, v) for k in range(max(1, c - 1), min(len(V), c + 1) + 1) for v in range(1, V[k - 1] + 1) if hin.get((k, v), (k, v))[0] == i]
        G.append({"chapter": i, "from": list(E[0]), "to": list(E[-1])})
    if G != [{"chapter": c, "from": [c, 1], "to": [c, letzt]}]:
        K["shown_chapters"] = G
    return K, offen


def studium(b, c, at, K, KL, U, UL):
    """Für Erwachsene, nur auf Wunsch: Hintergrund mit dem, was unsicher ist, und der Urtext Wort für Wort"""
    bg = [{"topic": klartext(y.get("topic") or x["topic"]), "text": klartext(y.get("text") or x["text"]), **({"uncertain": klartext(u)} if (u := y.get("uncertain") or x.get("uncertain")) else {}),
           "from": x["from"], "to": x["to"]} for x in K.get("bg", []) if x["chapter"] == f"{b}.{c}" for y in [KL.get("i18n", {}).get(x["id"], {})]]
    W = {}
    for r, ws in U["w"].items():
        L = []
        for n, wort, grund, um, nr in ws:
            als, folgt = (*UL["align"].get(r, {}).get(n, [""]), 0)[:2]   # Wiedergabe; 1, wenn sie schon beim Wort davor steht
            als = re.sub("[⟦⟧]", "", als)
            if at and L and L[-1]["nr"] == nr:   # Vorsilben und Endungen gehören zum selben hebräischen Wort
                L[-1]["word"] += wort
                L[-1]["lemma"].append(grund)
                if als and als not in L[-1]["as"]:
                    L[-1]["as"].append(als)
                    L[-1]["same"] = False
            else:
                L.append({"nr": nr, "word": wort, "tr": um if at else umschrift(um or wort), "lemma": [grund], "as": [als] if als else [], "same": bool(folgt)})
        W[r.split(".")[2]] = [{"word": re.sub("[⸀-⸅⟦⟧]", "", x["word"]), "tr": x["tr"], "lemma": " + ".join(filter(None, x["lemma"])), "as": " · ".join(x["as"]), **({"same": True} if x["same"] and x["as"] else {})} for x in L]
    return {"background": bg, "words": W}


def dateien(PAKETE, NAV, SPRACHEN):
    """{Pfad unter /api/v1/: Inhalt} aus den Paketen der App"""
    out, reihe = {}, {b["code"]: (i, b) for i, b in enumerate(NAV["books"])}
    faelle = gottesname.lade()
    verzeichnis = []
    for sp in SPRACHEN:
        lg, je = sp["id"], {}
        for b, (i, B) in reihe.items():
            if f"l/{lg}/{b}" not in PAKETE:
                continue
            T, V = PAKETE[f"l/{lg}/{b}"], B["verses_per_chapter"]
            herr, ohne = gottesname.alle(T["text"], faelle) if lg == "de" else ({}, [])
            text = {}
            for r, t in T["text"].items():
                text.setdefault(int(r.split(".")[1]), {})[int(r.split(".")[2])] = t
            kopf = {"language": lg, "book": b, "name": B["de"], "short": refs.DISPLAY_DE[b], "license": CC0["id"]}
            ganz, daten = [], []
            offen = False
            for c in range(1, len(V) + 1):
                if offen:   # ⟦ aus dem Kapitel davor (Johannes 7,53–8,11)
                    text[c][1] = "⟦" + text[c][1]
                K, offen = kapitel(b, c, V, text[c], T["f"], herr)
                ganz.append(K)
                daten.append(max(f["date"] for f in K["versions"]))
                out[f"{lg}/{b}.{c}.json"] = {**kopf, **K}
                hole = lambda n: PAKETE.get(n, {})
                out[f"{lg}/study/{b}.{c}.json"] = {**kopf, "chapter": c, **studium(b, c, i < 39, hole(f"k/{b}.{c}"), hole(f"l/{lg}/k/{b}.{c}"), PAKETE[f"u/{b}.{c}"], PAKETE[f"l/{lg}/u/{b}.{c}"]),
                                                   "original": {"language": "hbo" if i < 39 else "grc", "dir": "rtl" if i < 39 else "ltr", "source": URTEXT[i >= 39] + (f"; Verse {_vers(auf)} nach STEPBible TAGNT (CC BY 4.0)" if (auf := PAKETE[f"u/{b}.{c}"].get("auf")) else ""), "license": "CC-BY-4.0"}}
            out[f"{lg}/{b}.json"] = {**kopf, "chapters": ganz}
            je[b] = {"dates": daten, **({"lord_missing": sorted({int(r.split(".")[1]) for r in ohne})} if ohne else {})}
        verzeichnis.append({"id": lg, "tag": TAG[lg], "name": sp["name"], "status": "draft", "lord": lg == "de", "books": je})
    out["index.json"] = {
        "version": 1, "name": "Level Bible", "url": ADRESSE, "license": CC0, "documentation": f"{ADRESSE}/api/v1/",
        "note": "Entwurf, nah am Urtext übersetzt; nicht fachlich und nicht muttersprachlich geprüft. In jeder Datei zeigt «versions» das Datum der Fassung.",
        "links": {"verse": f"{ADRESSE}/#/{{book}}/{{chapter}}/{{verse}}", "from_verse": f"{ADRESSE}/#/{{book}}/{{chapter}},{{verse}}", "chapter": f"{ADRESSE}/#/{{book}}/{{chapter}}"},
        "languages": verzeichnis,
        "books": [{"id": b, "name": B["de"], "short": refs.DISPLAY_DE[b], "testament": "OT" if i < 39 else "NT", "verses": B["verses_per_chapter"]} for b, (i, B) in reihe.items()]}
    out["numbering.json"] = {
        "version": 1, "source": "TVTMS, STEPBible.org, CC BY 4.0", "license": "CC-BY-4.0",
        "books": {b: {"to_shown": {_punkt(k): _punkt(v) for k, v in sorted(h.items())}, "to_internal": {_punkt(k): [_punkt(x) for x in v] for k, v in zaehlung_de.zurueck(b).items()}, "shown_verses": zaehlung_de.verse(b)}
                  for b in reihe if (h := zaehlung_de.deutsch(b)) or zaehlung_de.zurueck(b)}}
    return out


TAG = {"de": "de-CH", "gsw": "gsw-u-sd-chzh"}
URTEXT = ("Westminster Leningrad Codex (gemeinfrei), Wortangaben aus MACULA Hebrew (CC BY 4.0, Clear Bible, Inc.)",
          "SBLGNT (CC BY 4.0, © 2010 Society of Biblical Literature und Logos Bible Software), Wortangaben aus MACULA Greek (CC BY 4.0, Clear Bible, Inc.)")


def schreibe(ziel, PAKETE, NAV, SPRACHEN):
    """Schreibt /api/ in den App-Bau. Rückgabe: Zahl der Dateien und Grösse in Bytes"""
    D, gross = dateien(PAKETE, NAV, SPRACHEN), 0
    for n, x in D.items():
        f = ziel / "api/v1" / n
        f.parent.mkdir(parents=True, exist_ok=True)
        roh = json.dumps(x, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        f.write_bytes(roh)
        gross += len(roh)
    fest = {"api/404.html": "404.html", "api/v1/index.html": "beispiel.html", "api/v1/bibelstelle.js": "bibelstelle.js"}
    for n, q in fest.items():
        shutil.copyfile(QUELLE / q, ziel / n)
    return len(D) + len(fest), gross
