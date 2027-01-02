#!/usr/bin/env python3
"""Menschen, Orte und Zeit für die App: baut w/welt.json.gz und w/<BUCH>.json.gz nach build/bible (aufgerufen von
scripts/build_app.py). Quellen: app/lesefluss/welt/ (Personen, Familien, Orte, Epochentexte: Entwurf, fachlich ungeprüft),
data/figures (Beschreibungen; Gruppen, Wesen und Orte), epochen.json, ortsdaten.json (OpenBible.info CC BY 4.0,
Karte: Natural Earth), Pakete b/… und l/de/… (Hintergrund, Parallelstellen). Wer in welchem Vers vorkommt, sagen die
Eigennamen des Urtexts (scripts/eigennamen.py), im Alten wie im Neuen Testament.
Der Stammbaum wird gegen den eigenen Bibeltext geprüft: Mt 1,2–16, Lk 3,23–38 und Rut 4,18–22 müssen Namen für Namen aufgehen.
"""
import collections
import gzip
import json
import math
import pathlib
import re

import eigennamen

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAU = ROOT / "build/bible"
# Abweichende Namensformen im Text der Geschlechtsregister
FORM = {"asa": "Asaf", "amon": "Amos", "jojachin": "Jechonja", "obed": "Jobel|Obed", "salmon": "Salmon|Salma|Sala"}


def lies(p):
    return json.loads(gzip.open(p).read())


def schreib(name, d):
    p = BAU / "w" / f"{name}.json.gz"
    p.parent.mkdir(exist_ok=True)
    p.write_bytes(gzip.compress(json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0))
    return p.stat().st_size


def pruefe_zeit(P, zug):
    """Regel «Jeder Mensch steht in seiner Zeit» (docs/LESEFLUSS.md): Eine Epoche ist belegt durch die Kapitel, die zuerst von jemandem erzählen,
    durch die Familie oder durch eine Stelle, die die Zeit nennt (zeitbeleg). Sonst steht statt der Epoche der Grund, warum es keine gibt."""
    spannen = [(e["id"], *b) for e in zug["folge"] + zug["epochen"] for b in e["b"] + zug["auch"].get(e["id"], [])]

    def erzaehlt(ref):
        b, c = (ref.split("-")[0].split(".") + ["0"])[:2]
        return {s[0] for s in spannen if s[1] == b and (len(s) == 2 or int(s[2].split("–")[0]) <= int(c) <= int(s[2].split("–")[-1]))}
    familie = {x for i, p in P.items() for x in [v[0] for v in p["v"]] + [p["m"]] + p["p"] + p["s"] if x} | {i for i, p in P.items() if p["v"] or p["m"] or p["p"] or p["s"]}
    gruende, fehler = {g["id"] for g in zug["ohne_zeit"]}, []
    for i, p in P.items():
        if bool(p["e"]) == bool(p.get("z")) or p.get("z", "offen") not in gruende:
            fehler.append(f"{i}: braucht eine Epoche oder einen Grund, warum es keine gibt")
        elif p["e"] and p["e"] not in erzaehlt(p["r"]) and i not in familie and i not in zug["zeitbeleg"]:
            fehler.append(f"{i}: Epoche {p['e']} ist nicht belegt ({p['r']} erzählt nicht aus dieser Zeit): zeitbeleg in epochen.json oder e=-offen")
    fehler += [f"{i}: zeitbeleg in epochen.json ohne Mensch oder ohne Epoche" for i in zug["zeitbeleg"] if not P.get(i, {}).get("e")]
    assert not fehler, "\n".join(fehler)


def personen(lexikon, ortnr, epochen):
    """Menschen aus personen.txt (mit Familie) und aus data/figures (mit world: Einzelne, Gruppen, Wesen) und ihr Vorkommen im Urtext."""
    P, Z = {}, eigennamen.Zuordnung()

    def merke(pid, feld, fig=None):
        k = [x for x in feld.split(",") if x]
        codes = [x for x in k if eigennamen.CODE.fullmatch(x)]
        m = (fig or {}).get("mentions") or {}
        Z.merke(pid, codes + m.get("strong", []), [x for x in k if x not in codes] + m.get("refs", []))
    art = lambda f: {"group": "g", "being": "w"}.get(f["kind"], "")   # Gruppe, Wesen; sonst ein einzelner Mensch
    zeilen = (ROOT / "app/lesefluss/welt/personen.txt").read_text(encoding="utf-8").splitlines()
    for z in zeilen:
        if not z or z[0] in "#@":
            continue
        pid, name, g, vater, mutter, partner, ep, ort, fig, step, ref, text = z.split("|")
        assert pid not in P, f"doppelt: {pid}"
        assert ep in epochen or ep[:1] == "-", f"{pid}: Epoche {ep}"
        assert not ort or ort in ortnr, f"{pid}: Ort {ort}"
        assert not fig or fig in lexikon, f"{pid}: Datensatz FIG-{fig} fehlt"
        assert not text or not fig or "mentions" not in lexikon[fig], f"{pid}: Text steht im Datensatz FIG-{fig}"
        assert text or fig, f"{pid}: ohne Beschreibung"
        q = partner.split(",") if partner else []
        P[pid] = {"n": name, "g": g, "v": [x.partition(":")[::2] for x in vater.split(";") if x], "m": mutter, "e": "" if ep[0] == "-" else ep,
                  "o": ortnr.get(ort, -1), "r": ref, "t": text or lexikon[fig]["identity_de"],
                  "p": [x for x in q if x[0] != "~"], "s": [x[1:] for x in q if x[0] == "~"]}
        if ep[0] == "-":
            P[pid]["z"] = ep[1:]
        if fig and (a := art(lexikon[fig])):
            P[pid]["a"] = a
        merke(pid, step, lexikon.get(fig))
    for z in zeilen:
        if not z.startswith("@Lk "):
            continue
        davor = None
        for glied in z[4:].split(";"):
            pid, name, *step = glied.split()
            if name != "=":
                ep = "zwei" if "neri" not in P else "zwischen"
                P[pid] = {"n": name, "g": "m", "v": [(davor, "")], "m": "", "e": ep, "o": -1, "r": "LUK.3.23-LUK.3.31",
                          "t": "Nur im Stammbaum bei Lukas genannt.", "p": [], "s": []}
                merke(pid, step[0])
            davor = pid
    for k, f in lexikon.items():
        w = f.get("world") or {}
        pid = w.get("person")
        if not pid or "reference" not in w:   # ohne world: früheres Bildlexikon; nur person: steht mit Familie in personen.txt
            assert not pid or pid in P, f"FIG-{k}: {pid} fehlt in personen.txt"
            continue
        assert pid not in P, f"FIG-{k}: {pid} steht schon in personen.txt"
        assert (w["epoch"] in epochen or not w["epoch"]) and (not w.get("place") or w["place"] in ortnr), f"FIG-{k}: {w}"
        P[pid] = {"n": f["names"]["de"], "g": w["gender"], "v": [(w["father"], "")] if w.get("father") else [], "m": w.get("mother", ""), "e": w["epoch"],
                  "o": ortnr.get(w.get("place"), -1), "r": w["reference"], "t": f["identity_de"], "p": w.get("partner", []), "s": []}
        if a := art(f):
            P[pid]["a"] = a
        if not w["epoch"]:
            P[pid]["z"] = w.get("undated", "")
        merke(pid, "", f)
    for pid, p in P.items():
        p["v"] = [list(x) for x in p["v"]]
        for x in [v[0] for v in p["v"]] + [p["m"]] * bool(p["m"]) + p["p"] + p["s"]:
            assert x in P, f"{pid}: {x} fehlt"
    for pid, p in P.items():   # Paare in beide Richtungen; gemeinsame Kinder machen ein Paar
        for x in list(p["p"]):
            if pid not in P[x]["p"]:
                P[x]["p"].append(pid)
        if p["m"]:
            for v, _ in p["v"]:
                if p["m"] not in P[v]["p"]:
                    P[v]["p"].append(p["m"])
                if v not in P[p["m"]]["p"]:
                    P[p["m"]]["p"].append(v)

    def ahnen(pid, weg=()):
        assert pid not in weg, f"Kreis im Stammbaum: {weg}"
        return {pid}.union(*(ahnen(v, (*weg, pid)) for v, _ in P[pid]["v"]), *([ahnen(P[pid]["m"], (*weg, pid))] if P[pid]["m"] else []))
    for pid in P:
        ahnen(pid)
    return P, Z


def pruefe_linien(P, text):
    """Geht die Namen der Geschlechtsregister im eigenen Bibeltext durch und vergleicht sie mit dem Stammbaum."""
    form = lambda pid: FORM.get(pid, P[pid]["n"].split(" (")[0]).split("|")

    def kette(von, bis, linie):
        out = [bis]
        while out[-1] != von:
            v = P[out[-1]]["v"]
            out.append(next((x for x, q in v if q == linie), v[0][0]))
        return out[::-1]
    mt = " ".join(text["MAT"][f"MAT.1.{v}"] for v in range(2, 17))
    mt = re.sub(r"aber zeugte (\w+) ", r"\1 zeugte ", mt)   # «Nach der Wegführung aber zeugte Jechonja Schealtiël»
    paare = re.findall(r"(\w+) zeugte (?:den König )?(\w+)", mt)
    soll = [a for a, _ in paare] + [paare[-1][1]]
    k = [x for x in kette("abraham", "josef2", "Mt") if x not in ("ahasja", "joasch", "amazja", "jojakim")]   # lässt Matthäus aus
    assert len(k) == len(soll) and all(s in form(x) for s, x in zip(soll, k)), f"Mt 1 weicht ab: {[(s, x) for s, x in zip(soll, k) if s not in form(x)]}"
    lk = re.findall(r"des (\w+)", " ".join(text["LUK"][f"LUK.3.{v}"] for v in range(23, 39)))[::-1]
    soll = [n for n in lk if n not in ("Kainam", "Arni")]
    k = kette("adam", "josef2", "Lk")
    f = lambda x: form(x) + (["Admin"] if x == "ram" else [])
    assert len(k) == len(soll) and all(s in f(x) for s, x in zip(soll, k)), f"Lk 3 weicht ab: {[(s, x) for s, x in zip(soll, k) if s not in f(x)]} {len(k)} {len(soll)}"
    rut = re.findall(r"(\w+) zeugte", " ".join(text["RUT"][f"RUT.4.{v}"] for v in range(18, 23)))
    assert all(s in form(x) for s, x in zip(rut, kette("perez", "isai", ""))), "Rut 4 weicht ab"
    return len(paare) + 1, len(lk)


# Hintergrundtexte, deren Titel einen Ort nennt: hier gilt ein anderer Ort als der gleichnamige, oder keiner.
HG_ORT = {"Betanien jenseits des Jordan": [("Betanien", 1)], "Syrien und die Dekapolis": [("Syrien", 2), ("Dekapolis", 0)], "Cäsarea Philippi": [],
          "Josef von Arimatäa und die Bestattung am Rüsttag": [("Arimatäa", 0)], "Beten im Judentum damals": [], "Heuchler, Kammer, Heiden": []}


def ortstexte(O, bg, figuren):
    """Eigene Texte zu den Orten (app/lesefluss/welt/orte.txt, sonst der Datensatz in data/figures) und Hintergrund, dessen Titel den Ort nennt.
    Jede genannte Stelle muss den Ort nach OpenBible.info enthalten, ausser sie trägt «~». Dazu Schauplätze: Verse, in denen etwas an einem Ort
    geschieht, ohne dass sein Name fällt, und Orte ohne bekannte Lage (Eden, die Wohnung in der Wüste)."""
    nach, stellen, T = collections.defaultdict(list), collections.defaultdict(set), {}
    for i, o in enumerate(O["orte"]):
        nach[o[0]].append(i)
    for bc, L in O["verse"].items():
        for v, i in L:
            stellen[i].add(f"{bc}.{v}")
    for z in (ROOT / "app/lesefluss/welt/orte.txt").read_text(encoding="utf-8").splitlines():
        if not z or z[0] == "#":
            continue
        k, heute, text, was = z.split("|")
        name, _, nr = k.partition("#")
        assert nr or len(nach[name]) == 1, f"Ort {k}: {len(nach[name])} gleiche Namen"
        ids = [nach[name][int(x)] for x in nr.split(",")] if nr else nach[name]
        e = []
        for x in was.split(" ;; "):
            ref, t = x.split(": ", 1)
            assert ref[-1] == "~" or any(ref in stellen[i] for i in ids), f"{k}: {ref} nennt den Ort nicht"
            e.append([ref.rstrip("~"), t])
        for i in ids:
            assert i not in T, f"doppelt: {k}"
            T[i] = {"h": heute, "t": text, "e": e}
    ohne, schau = [], collections.defaultdict(list)
    for f in figuren:
        ids = [nach[n][int(nr or 0)] for n, _, nr in (x.partition("#") for x in f.get("geo", []))]
        for i in ids:
            T.setdefault(i, {"h": "", "t": f["identity_de"], "e": []})
        if not ids:
            ids = [len(O["orte"]) + len(ohne)]
            ohne.append({"n": f["names"]["de"], "t": f["identity_de"]})
        for ref in f.get("mentions", {}).get("refs", []):
            for v in eigennamen.bereich(ref):
                kap, _, vers = v.rpartition(".")
                schau[kap] += [[int(vers), i] for i in ids[:1] if i not in {x[1] for x in schau[kap] if x[0] == int(vers)} and [int(vers), i] not in O["verse"].get(kap, [])]
    H = {}
    for topic, x in bg.items():
        if topic in HG_ORT:
            ids = [nach[n][i] for n, i in HG_ORT[topic]]
        else:
            ids = [i for n, L in nach.items() if re.search(rf"\b{re.escape(n)}\b", topic) for i in L if i in T or len(L) == 1]
        for i in ids:
            H.setdefault(i, []).append(topic)
    return T, H, ohne, schau


RAHMEN = (-14.0, -14.0, 82.0, 66.0)   # lon/lat der Karte: weit mehr als die Orte der Bibel, damit beim Herauszoomen nichts abgeschnitten ist


def grundkarte(O):
    """Karte im Massstab der bisherigen, aber von Westafrika bis Indien. Land und Länder: Natural Earth (naturalearth-laender.json),
    Flüsse und Seen: naturalearth-orient.json. Rückgabe: Masse und Pfade, die Länder einzeln mit Namen und Lage des Namens."""
    kx, s, (a, u, z, o) = O["kx"], O["s"], RAHMEN
    M = {"kx": kx, "s": s, "lon0": a, "la1": o, "w": round((z - a) * kx), "h": round((o - u) * s)}
    ein = lambda f: json.loads((ROOT / "vendor/naturalearth" / f).read_text(encoding="utf-8"))
    pf = lambda r, zu: "M" + "L".join(f"{(x - a) * kx:.1f} {(o - y) * s:.1f}" for x, y in r) + ("Z" if zu else "")

    def mitte(r):
        f = [x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(r, r[1:] + r[:1])]
        F = sum(f)
        return [round(sum((p[k] + q[k]) * g for p, q, g in zip(r, r[1:] + r[:1], f)) / (3 * F), 2) for k in (0, 1)] + [abs(F) / 2]
    L = []
    for name, ringe in ein("naturalearth-laender.json")["laender"]:
        gr = max(ringe, key=lambda r: mitte(r)[2])
        m = mitte(gr)
        L.append([name, "".join(pf(r, True) for r in ringe), m[:2], round((max(p[0] for p in gr) - min(p[0] for p in gr)) * kx)])
    n = ein("naturalearth-orient.json")
    return M | {"land": L, "fl": "".join(pf(z, False) for L in n["fluesse"].values() for z in L), "see": "".join(pf(z, True) for L in n["seen"].values() for z in L)}


def reisen(O, P, epochen):
    """app/lesefluss/welt/reisen.txt. Jede Station muss nach OpenBible.info im genannten Vers stehen («~»: Ausnahme, im Text erklärt)."""
    nach, im = collections.defaultdict(list), collections.defaultdict(set)
    for i, o in enumerate(O["orte"]):
        nach[o[0]].append(i)
    for bc, L in O["verse"].items():
        for v, i in L:
            im[f"{bc}.{v}"].add(i)
    out = []
    for z in (ROOT / "app/lesefluss/welt/reisen.txt").read_text(encoding="utf-8").splitlines():
        if not z or z[0] == "#":
            continue
        if z[0] == "@":
            rid, name, wer, ep, text, offen = z[1:].split("|")
            wer = wer.split(",")
            assert ep in epochen and all(p in P for p in wer), f"Reise {rid}: {ep} {[p for p in wer if p not in P]}"
            out.append({"id": rid, "n": name, "p": wer, "e": ep, "t": text, "u": offen, "s": []})
            continue
        k, ref, text = z.split("|")
        name, _, nr = k.partition("#")
        ids = [nach[name][int(nr)]] if nr else [i for i in nach[name] if i in im[ref.rstrip("~")]]
        assert ids and (ref[-1] == "~" or ids[0] in im[ref]), f"Reise {out[-1]['id']}: {ref} nennt {k} nicht"
        out[-1]["s"].append([ids[0], ref.rstrip("~"), text])
    return out


JOS = {"Juda": ["15.21-62"], "Simeon": ["19.2-8"], "Benjamin": ["18.21-28"], "Sebulon": ["19.10-16"], "Issachar": ["19.18-22"], "Ascher": ["19.25-30"], "Naftali": ["19.32-38"],
       "Dan": ["19.41-46"], "Ruben": ["13.16-20"], "Gad": ["13.25-27"], "Manasse im Osten": ["13.30-31"], "Efraim": ["16.1-8"], "Manasse": ["17.7-11"]}


def gebiete(O, epochen, P_):
    """app/lesefluss/welt/gebiete.txt: Flächen je Zeit aus gemeinsamen Eckpunkten. Geprüft wird, dass die genannten Orte darin liegen; bei den
    Stämmen jeder sicher bestimmte Ort aus Josua 13–19 (höchstens 4 km daneben). Was Josua zwei Stämmen zuteilt oder als Grenzort nennt, zählt für beide."""
    P, out, ort = {}, [], collections.defaultdict(list)
    for o in O["orte"]:
        ort[o[0]].append(o)

    def drin(p, ringe):
        n = False
        for r in ringe:
            for (x1, y1), (x2, y2) in zip(r, r[1:] + r[:1]):
                if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1:
                    n = not n
        return n

    def abstand(p, ringe):
        k, m = (94.5, 111.2), 1e9
        for r in ringe:
            for a, b in zip(r, r[1:] + r[:1]):
                (ax, ay), (bx, by) = [((q[0] - p[0]) * k[0], (q[1] - p[1]) * k[1]) for q in (a, b)]
                dx, dy = bx - ax, by - ay
                t = max(0, min(1, -(ax * dx + ay * dy) / (dx * dx + dy * dy)))
                m = min(m, math.hypot(ax + t * dx, ay + t * dy))
        return m
    for z in (ROOT / "app/lesefluss/welt/gebiete.txt").read_text(encoding="utf-8").splitlines():
        if not z or z[0] == "#":
            continue
        if z[0] == "=":
            n, w = z[1:].split()
            assert n not in P, f"gebiete.txt: Punkt {n} doppelt"
            P[n] = [float(x) for x in w.split(",")]
            continue
        if z[0] == "@":
            k, n, kurz, e, ref, t, u = z[1:].split("|")
            assert e in epochen, z
            out.append({"id": k, "n": n, "k": kurz, "e": e, "r": ref, "t": t, "u": u, "g": [], "o": [], "kg": []})
            continue
        if z[0] == "*":
            art, x, ref, t = z[1:].split("|")
            name, _, nr = x.partition("#")
            i = [j for j, o in enumerate(O["orte"]) if o[0] == name][int(nr or 0)]
            bc, v = ref.rstrip("~").rsplit(".", 1)
            assert art in ("haupt", "heilig", "zuflucht", "prophet", "kampf", "bau", "jesus"), z
            assert nr or len(ort[name]) == 1, f"gebiete.txt: {name} gibt es {len(ort[name])}-mal"
            assert ref[-1] == "~" or [int(v), i] in [list(q) for q in O["verse"].get(bc, [])], f"gebiete.txt: {ref} nennt {x} nicht"
            out[-1]["o"].append([i, art, ref.rstrip("~"), t])
            continue
        if z[0] == "+":
            reich, n, pid, ref, dauer, t = z[1:].split("|")
            assert not pid or pid in P_, f"gebiete.txt: {pid} fehlt in personen.txt"
            zahl_, _, einheit = dauer.partition(" ")
            out[-1]["kg"].append([reich, n, pid, ref, dauer, t, int(zahl_) if einheit.startswith("Jahr") else 0])
            continue
        n, farbe, ref, t, ringe, muss, mitte = z.split("|")
        R = [[P[x] for x in r.split(",")] for r in ringe.split(";")]
        m = [float(x) for x in mitte.split(",")]
        assert drin(m, R), f"gebiete.txt: Name von {n} liegt nicht im Gebiet"
        for x in filter(None, muss.split(",")):
            name, _, nr = x.partition("#")
            o = ort[name][int(nr or 0)]
            assert drin(o[1:3], R), f"gebiete.txt: {out[-1]['id']}: {x} liegt nicht in {n}"
        out[-1]["g"].append({"n": n, "c": int(farbe), "r": ref, "t": t, "p": R, "m": m})
    # Küste des Heiligen Landes als grober Rahmen, damit keine Fläche ins Meer reicht
    land = json.loads((ROOT / "vendor/naturalearth/naturalearth-orient.json").read_text(encoding="utf-8"))["land"]
    k = max(([p for p in r if 33 < p[0] < 36 and 31 < p[1] < 34.6] for r in land), key=len)
    assert 12 < len(k) < 40 and all(b[1] > a[1] - .2 for a, b in zip(k, k[1:])), "gebiete.txt: Küste"
    kueste = k + [[39, k[-1][1]], [39, 29.4], [34.97, 29.55], [k[0][0], 29.4]]
    fern = []
    S = next(g for g in out if g["id"] == "staemme")["g"]
    zahl = 0
    for g in S:
        for s in JOS.get(g["n"], []):
            c, vv = s.split(".")
            a, b = map(int, vv.split("-"))
            for i in {i for v, i in O["verse"].get(f"JOS.{c}", []) if a <= v <= b}:
                o = O["orte"][i]
                if o[3] or o[4]:
                    continue
                zahl += 1
                if not drin(o[1:3], g["p"]) and not (g["n"] == "Juda" and drin(o[1:3], next(x for x in S if x["n"] == "Simeon")["p"])) and (d := abstand(o[1:3], g["p"])) > 4:
                    fern.append(f"{g['n']}: {o[0]} {d:.0f} km")
    erlaubt = {"Manasse: Beth-Sean", "Manasse: Endor",               # Josua 17,11: Städte Manasses «in Issachar und Ascher»
               "Efraim: Beth-El", "Efraim: Lus", "Efraim: Jericho",   # nennt Josua 16 nur als Grenzpunkte, 18,21–22 gibt sie Benjamin
               "Gad: Rabba", "Manasse im Osten: Mahanaim"}            # 13,25 «vor Rabba» (Ammon); 13,26.30 Grenzort zwischen Gad und Manasse
    print("Gebiete:", len(out), "Zeiten,", zahl, "Orte aus Josua geprüft; daneben:", fern)
    assert {f.rsplit(" ", 2)[0] for f in fern} <= erlaubt, fern
    return {"k": kueste, "z": out}


def sprachen(O, epochen):
    """app/lesefluss/welt/sprachen.txt: was man wann wo sprach (ungefähre Räume ohne Grenze) und Stellen, an denen man es in der Bibel hört."""
    S, Z = {}, []
    for z in (ROOT / "app/lesefluss/welt/sprachen.txt").read_text(encoding="utf-8").splitlines():
        if not z or z[0] == "#":
            continue
        art, f = z[0], z[1:].split("|")
        if art == "%":
            S[f[0]] = {"n": f[1], "f": f[2], "t": f[3], "b": f[4]}
        elif art == "@":
            e = f[3].split(",")
            assert set(e) <= epochen, z
            Z.append({"id": f[0], "n": f[1], "k": f[2], "e": e, "s": f[4], "t": f[5], "u": f[6], "r": [], "h": []})
        elif art == "&":
            L = [x.partition(":") for x in f[3].split(",")]
            assert all(k in S and set(r.split("+")) <= {"Alltag", "Amt", "Schrift"} for k, _, r in L), z
            Z[-1]["r"].append({"n": f[0], "m": [float(x) for x in f[1].split(",")], "km": int(f[2]), "s": [[k, r.split("+")] for k, _, r in L], "t": f[4]})
        elif art == "!":
            name, _, nr = f[1].partition("#")
            L = [i for i, o in enumerate(O["orte"]) if o[0] == name]
            assert L and set(f[3].split(",")) <= set(S), f"sprachen.txt: {z}"
            assert re.fullmatch(r"[1-3A-Z]{3}\.\d+\.\d+", f[0]), z
            Z[-1]["h"].append({"r": f[0], "o": L[int(nr or 0)], "n": f[2], "s": f[3].split(","), "t": f[4]})
        else:
            raise AssertionError(f"sprachen.txt: {z}")
    e = [x for z in Z for x in z["e"]]
    assert len(e) == len(set(e)) and epochen - set(e) == {"ur"}, "sprachen.txt: jede Epoche ausser der Urgeschichte genau einmal"
    benutzt = {k for z in Z for r in z["r"] for k, _ in r["s"]}
    assert benutzt == set(S), f"sprachen.txt: nie gezeigt {set(S) - benutzt}"
    return {"s": S, "z": Z}


def zeiten(P, epochen, text):
    """Paket w/zeiten für #/menschen/zeiten: Könige und Propheten nebeneinander und die Karte, die durch die Zeit steigt. Lädt erst beim Öffnen, samt Skript.
    Geprüft: Jeder König von Israel steht bei dem König von Juda, den die Königsbücher selbst nennen; jede Stelle bei einem Propheten nennt ihn."""
    namen = {"usija": ("Usija", "Asarja")}   # derselbe König, zwei Namen: 2Kön 15,1.13
    nennt = lambda r, *w: any(re.search(rf"\b{x}", text[r[:3]][r]) for x in w)
    Z = {k: [] for k in "gjipm!"}
    for z in (ROOT / "app/lesefluss/welt/koenige.txt").read_text(encoding="utf-8").splitlines():
        if z and z[0] != "#":
            k, *f = z.split("|")
            Z[k].append(f)
    vor = [e for e in epochen if e["id"] not in ("koenige", "zwei")]
    bruch = next(i for i, e in enumerate(vor) if e["id"] == "exil")
    epo = lambda L: [{"id": e["id"], "n": e["n"], "e": e["id"]} | ({"v": -e["von"], "b": -e["bis"]} if e.get("von") and e["von"] < 0 and e["bis"] < 0 else {}) for e in L]
    koen = lambda L, e: [{"id": k, "n": P[k]["n"].split(",")[0], "e": e, "k": k, "v": int(v), "b": int(b)} for k, v, b in L]
    s = epo(vor[:bruch]) + koen(Z["g"], "koenige") + koen(Z["j"], "zwei") + epo(vor[bruch:])
    nr, fehler = {x["id"]: i for i, x in enumerate(s)}, []
    assert len(nr) == len(s), "koenige.txt: eine Zeit steht doppelt"
    for a, b in zip(s, s[1:]):
        if "k" in a and "k" in b and not (a["v"] >= b["v"] and a["b"] >= b["b"] and a["v"] >= a["b"]):
            fehler.append(f"{b['id']}: Regierungsjahre laufen nicht der Reihe nach")
    for t, x, r in Z["!"]:
        s[nr[t]]["ev"] = [x, r]
    juda, alt = {k for k, *_ in Z["j"]}, ""
    for k, v, b, j, r, n in Z["i"]:
        if k not in P or j not in juda or int(v) < int(b):
            fehler.append(f"{k}: unbekannt, ohne König von Juda oder mit falschen Jahren")
        elif r[-1] != "~" and not (nennt(r, *namen.get(j, (P[j]["n"].split(",")[0].split(" ")[0],))) and "Juda" in text[r[:3]][r]):
            fehler.append(f"{k}: {r} nennt {j} nicht als König von Juda")
        elif alt and nr[j] < nr[alt]:
            fehler.append(f"{k}: steht vor seinem Vorgänger")
        alt = j
    lage = {e["id"]: i for i, e in enumerate(epochen)}
    for art, k, a, b, refs in [("p", *x) for x in Z["p"]] + [("m", *x) for x in Z["m"]]:
        name = P.get(k, {}).get("n", "?")
        w = ["Mann Gottes"] if name[:4] == "Der " else [x[:4] for x in re.findall(r"[^\W\d_]{3,}", name) if x[0].isupper()]   # Ungenannte heissen im Text «Mann Gottes»; vier Buchstaben, weil die Ausgaben Namen verschieden schreiben (Kajafas, Kajaphas)
        if art == "p" and not a and not b and P.get(k, {}).get("e") == "zwei":   # kein König genannt: unter der Tabelle
            if not any(nennt(r, *w) for r in refs.split()):
                fehler.append(f"{k}: {refs} nennt {w} nicht")
        elif k not in P or a not in nr or b not in nr or nr[a] > nr[b]:
            fehler.append(f"{k}: unbekannt oder ohne gültige Zeit")
        elif not lage[s[nr[a]]["e"]] <= lage.get(P[k]["e"], -1) <= lage[s[nr[b]]["e"]]:
            fehler.append(f"{k}: Epoche {P[k]['e']} liegt nicht zwischen {a} und {b}")
        elif k not in OHNE_NAMEN and not (any if art == "p" else all)(nennt(r, *w) for r in refs.split()):
            fehler.append(f"{k}: {refs} nennt {w} nicht")
    if d := {x[0] for x in Z["p"]} & {x[0] for x in Z["m"]}:
        fehler.append(f"doppelt: {d}")
    fehlt = [k for L in (Z["i"], Z["p"], Z["m"]) for k, *_ in L if P.get(k, {}).get("a")]
    assert not fehler and not fehlt, "koenige.txt:\n" + "\n".join(fehler + fehlt)
    lesefluss = ROOT / "app/lesefluss"
    return {"s": s, "i": Z["i"], "p": Z["p"], "m": [x[:3] for x in Z["m"]], "js": (lesefluss / "zeiten.js").read_text(encoding="utf-8"), "css": (lesefluss / "zeiten.css").read_text(encoding="utf-8")}


# Wen die Bibel nur mit einem Titel nennt, zählt als Mensch ohne Namen, auch wenn TIPNR den Titel führt; «Daniel bei Hesekiel» und Gog haben dort keinen eigenen Eintrag
TITEL = {"kaiser-nero", "pharao-abraham", "pharao-auszug", "pharao-josef", "pharao-unterdrueckung", "rabschake", "tartan-aschdod"}
MIT_NAMEN = {"daniel-hesekiel", "gog"}


def namen(P, zu):
    """Paket w/namen: die übrigen Menschen mit Namen aus data/name-registers/NAMEREG-MENSCHEN.json, samt Skript. Wer im Stammbaum dort Verwandte oder Gleichnamige hat, trägt w."""
    N, out, je = json.loads((ROOT / "data/name-registers/NAMEREG-MENSCHEN.json").read_text(encoding="utf-8"))["persons"], {}, collections.defaultdict(dict)
    kurz = lambda n: re.split(r",| in | aus | \(", n)[0]
    namen_ = {n for e in N.values() for n in (e["name"], *(o["name"] for o in e.get("other", [])))}
    for k, e in N.items():
        x = {"n": e["name"], "g": e["gender"], "t": e["text"]["de"], "r": e["refs"], **({"e": e["epoch"]} if e.get("epoch") else {"z": e["undated"]})}
        if e.get("title"):
            x["u"] = e["title"]["de"]
        if e.get("other"):
            x["o"] = [o["name"] for o in e["other"]]
        for a, b in (("v", "father"), ("m", "mother"), ("p", "partners"), ("s", "siblings"), ("a2", "groups")):
            if e.get(b):
                x[a] = e[b]
        if L := [y for y in e.get("children", []) if y[0] in P]:   # die übrigen Kinder nennen ihre Eltern selbst
            x["k"] = L
        out[k] = x
        for r in e["refs"]:
            je[r[:3]][r] = je[r[:3]].get(r, 0) + 1
        for y in [v[0] for v in (e.get("father"), e.get("mother")) if v] + [y[0] for b in ("partners", "children", "siblings") for y in e.get(b, [])]:
            assert y in P or y in N, f"NAMEREG-MENSCHEN {k}: {y} gibt es nicht"
            if y in P:
                P[y]["w"] = 1
    M = {k: p for k, p in P.items() if not p.get("a") and p["g"] and p.get("r")}   # ohne Gott, Engel und Satan, und ohne wen die Bibel nicht erwähnt
    for k, p in M.items():
        if kurz(p["n"]) in namen_:
            p["w"] = 1
    mit = [p["g"] for k, p in M.items() if (k in zu or k in MIT_NAMEN) and k not in TITEL] + [e["gender"] for e in N.values()]
    z = {"m": mit.count("m"), "w": mit.count("w"), "x": mit.count(""), "o": len(M) + len(N) - len(mit), "g": sum(p.get("a") == "g" for p in P.values())}
    return {"p": out, "z": z, "js": (ROOT / "app/lesefluss/namen.js").read_text(encoding="utf-8")}, je


# Im eigenen Buch oder im Lied steht der Name nicht in jeder genannten Stelle: Dan 1,1 und Obd 11 nennen die Zeit, Lk 1,76 redet das Kind an, Offb 1,3 das Buch.
OHNE_NAMEN = {"daniel", "obadja", "taeufer", "johannes4", "hesekiel", "abraham"}


def frauen(P):
    """app/lesefluss/welt/frauen.txt: Themen der Ansicht «Frauen»."""
    out, da = [], set()
    for z in (ROOT / "app/lesefluss/welt/frauen.txt").read_text(encoding="utf-8").splitlines():
        if not z or z[0] == "#":
            continue
        k, zeichen, n, t, ids = z.split("|")
        ids = ids.split(",")
        assert len(set(ids)) == len(ids) and all(x in P and P[x]["g"] == "w" for x in ids), f"frauen.txt: {k}: {[x for x in ids if x not in P or P[x]['g'] != 'w']}"
        da |= set(ids)
        out.append({"id": k, "i": zeichen, "n": n, "t": t, "p": ids})
    assert not (f := {x for x in P if P[x]["g"] == "w"} - da), f"frauen.txt: ohne Thema: {f}"
    return out


def bauzeit(O):
    """app/lesefluss/welt/bauzeit.txt: was an einem Ort wann stand, mit schematischem Plan."""
    out = []
    zahl = lambda t: [float(x) for x in t.split(",")]

    def punkteliste(t):
        if t.startswith("ring:"):
            x, y, r, n = zahl(t[5:])
            return [[round(x + r * math.sin(2 * math.pi * i / n), 2), round(y - r * math.cos(2 * math.pi * i / n), 2)] for i in range(int(n))]
        return [zahl(p) for p in t.split(" ")]
    for z in (ROOT / "app/lesefluss/welt/bauzeit.txt").read_text(encoding="utf-8").splitlines():
        if not z or z[0] == "#":
            continue
        f = z[1:].split("|")
        if z[0] == "@":
            k, n, orte, art, box, t, u = f
            I = []
            for x in orte.split(","):
                name, _, nr = x.partition("#")
                L = [i for i, o in enumerate(O["orte"]) if o[0] == name]
                assert nr or len(L) == 1, f"bauzeit.txt: {x}"
                I.append(L[int(nr or 0)])
            assert art in ("geo", "ellen")
            out.append({"id": k, "n": n, "o": I, "geo": int(art == "geo"), "box": zahl(box), "t": t, "u": u, "f": {}, "s": []})
        elif z[0] == "=":
            assert not out[-1]["s"] and f[0] in ("titel", "kurz", "bild", "mass", "richtung", "neu", "neben", "leihen", "gruppe", "platz"), z
            if f[0] == "leihen":
                von, _, L = f[1].partition(":")
                out[-1]["f"].update({k: next(b for b in out if b["id"] == von)["f"][k] for k in L.split(",")})
            else:
                out[-1][f[0]] = float(f[1]) if f[0] in ("bild", "mass", "neben", "platz") else f[1]
        elif z[0] == "%":
            k, n, art, punkte, lage = f
            assert k not in out[-1]["f"] and art in ("punkte", "weg", "fluss", "stadt", "heilig", "hof", "wasser", "tal", "mauer", "punkt", "bau"), z
            out[-1]["f"][k] = [n, art, punkteliste(punkte), zahl(lage)]
        else:
            assert z[0] == "!", z
            jahr, n, refs, t, formen, box, *ohne = f
            F = [re.fullmatch(r"([x+?-]*)(\w+)", x).groups() for x in formen.split(",")]
            assert all(x in out[-1]["f"] for _, x in F), f"bauzeit.txt: {n}: {F}"
            assert all(re.fullmatch(r"[1-9A-Z]{3}\.\d+\.\d+", r) for r in refs.split(",") if r), z
            out[-1]["s"].append({"j": jahr, "n": n, "r": [r for r in refs.split(",") if r], "t": t, "f": F, "box": zahl(box) if box else None, **({"m0": 1} if ohne == ["0"] else {})})
    for b in out:
        assert b.get("gruppe") in ("bau", "stadt", "vision"), f"bauzeit.txt: {b['id']}: gruppe fehlt"
        benutzt = {x for s in b["s"] for _, x in s["f"]}
        assert benutzt == set(b["f"]), f"bauzeit.txt: {b['id']}: nie gezeigt {set(b['f']) - benutzt}"
    return sorted(out, key=lambda b: b["platz"])


def zeugen(b):
    """Welche Handschrift und welche Ausgabe einen Vers hat: aus den CNTR-Transkriptionen (data/witness-texts/, CC BY-SA 4.0, nicht am
    Faksimile geprüft). Je Vers eine Zeichenkette in der Reihenfolge der Zeugen: 1 = steht da, 0 = fehlt, - = hier nicht erhalten oder unsicher.
    Verse, die alle grossen Zeugen haben, stehen auch drin: Der Urtext nennt zu jedem Vers seine Handschriften."""
    jh = lambda w: next((int(x) for x in re.findall(r"(\d+)\. J", w["date_de"])), None) or next((int(x) // 100 + 1 for x in re.findall(r"(\d{3})", w["date_de"])), 99)

    def angaben(w):   # Kürzel, Name, Alter, Ort; kleine Einzeltexte, zu denen die Quelle weder Alter noch Ort nennt, kommen zuletzt
        if w.get("date_de"):
            return jh(w), [w["symbol"], w["name_de"], w["date_de"], w["location_de"]]
        nr = f"Trismegistos-Nummer {w['trismegistos']}" if w.get("trismegistos") else f"CNTR-Nummer {w['symbol']}"
        return 100, ["", f"Einzeltext, {nr}", "", "Alter und Ort nennt unsere Quelle nicht"]
    Z = []
    for p in sorted((ROOT / "data/witness-texts").glob(f"CNTR-*-{b}.json")):
        x = json.loads(p.read_text(encoding="utf-8"))
        if x.get("edition"):
            e = json.loads((ROOT / f"data/editions/{x['edition']}.json").read_text(encoding="utf-8"))
            Z.append(((1, 0, x["edition"]), ["", x["edition"], e["about_de"], "", 1], x["verses"]))
        else:
            w = json.loads((ROOT / f"data/witnesses/{x['witness']}.json").read_text(encoding="utf-8"))
            alter, zeile = angaben(w)
            Z.append(((0, alter, x["witness"]), [*zeile, 0, (w.get("facsimile") or [""])[0]], x["verses"]))
    Z.sort(key=lambda z: z[0])
    zeichen = lambda v: "-" if v is None or "~" in v[:2] and not re.search("[α-ωά-ώ]", v) else "0" if v.strip("¶") == "-" else "1"
    V = {}
    for r in {r for z in Z for r in z[2]}:
        V[r] = "".join(zeichen(z[2].get(r)) for z in Z)
    return {"z": [z[1] for z in Z], "v": V} if Z else None


def heutige(orte, karte):
    """Heutige Länder und Städte (app/lesefluss/welt/heute.txt). Geprüft wird nur Grobes: Form, Lage auf dem Land (1:50 Mio., Küste mit
    Spielraum) und höchstens 30 km Abstand zu einem gleichnamigen Ort der Bibel."""
    land = json.loads((ROOT / "vendor/naturalearth/naturalearth-orient.json").read_text(encoding="utf-8"))["land"]

    def drin(x, y):
        n = False
        for ring in land:
            for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
                if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                    n = not n
        return n
    lage, L, S = {o[0]: o[1:3] for o in orte if o[4] == 0}, [], []
    for z in (ROOT / "app/lesefluss/welt/heute.txt").read_text(encoding="utf-8").splitlines():
        if not z.strip() or z.startswith("#"):
            continue
        art, name, wo = z.split("|")
        P = [[float(k) for k in p.split(",")] for p in wo.split(";")]
        for x, y in P:
            assert 8 < x < 54 and 22 < y < 46, f"heute.txt: {name} liegt ausserhalb der Karte"
            assert any(drin(x + a, y + b) for a in (0, -.25, .25) for b in (0, -.25, .25)), f"heute.txt: {name} liegt im Meer"
        if art == "S" and name in lage:
            a = lage[name]
            assert math.hypot((a[0] - P[0][0]) * 95, (a[1] - P[0][1]) * 111) < 30, f"heute.txt: {name} zu weit von {a}"
        (L if art == "L" else S).append([name, P] if art == "L" else [name, *P[0]])
    # Landesgrenzen: [anerkannt, umstritten] als Pfade in Kartenpunkten
    g = json.loads((ROOT / "vendor/naturalearth/naturalearth-grenzen.json").read_text(encoding="utf-8"))
    pfad = lambda Z: "".join("M" + "L".join(f"{(x - karte['lon0']) * karte['kx']:.1f} {(karte['la1'] - y) * karte['s']:.1f}" for x, y in z) for z in Z)
    return {"l": L, "s": S, "g": [pfad(g["grenzen"]), pfad(g["umstritten"])]}


def ohne_namen(P, lexikon, teile, vers):
    """{Abschnitt: [Mensch, …]}: wer nach der Kernanalyse im Abschnitt handelt oder spricht, aber in keinem seiner Verse beim Namen
    steht («er kam nach Jerusalem»). Nicht in Briefen (dort wären es bei jedem Abschnitt Absender und Empfänger); Gott und der
    Heilige Geist nur, wo der Text sie nennt."""
    kern = {}
    for p in (ROOT / "data/core-analyses").glob("CORE-*.json"):
        x = json.loads(p.read_text(encoding="utf-8"))
        if x["level"] == "section" and x.get("mode") != "letter":
            kern[x["reference"]] = x.get("persons") or []
    pid = {}
    for z in (ROOT / "app/lesefluss/welt/personen.txt").read_text(encoding="utf-8").splitlines():
        if z and z[0] not in "#@" and (fig := z.split("|")[8]):
            pid.setdefault(fig, z.split("|")[0])
    for k, f in lexikon.items():
        if (w := (f.get("world") or {}).get("person")) in P:
            pid.setdefault(k, w)
    zahl = lambda r: tuple(map(int, r.split(".")[1:]))
    aus = {}
    for s, t in teile.items():
        a, z = (t["range"].split("-") * 2)[:2]
        da = {i for r, ids in vers[a[:3]].items() if zahl(a) <= zahl(r) <= zahl(z) for i in ids}
        L = [pid[k] for q in kern.get(t["range"], []) if (k := q[4:]) in pid and k not in ("GOTT", "HEILIGER-GEIST") and pid[k] not in da]
        if L:
            aus[s] = list(dict.fromkeys(L))
    return aus


def baue(d):
    lex, figorte = {}, []
    for p in sorted((ROOT / "data/figures").glob("FIG-*.json")):
        x = json.loads(p.read_text(encoding="utf-8"))
        if x.get("kind") in ("person", "divine", "group", "being"):
            lex[p.stem[4:]] = x
        elif x["kind"] == "place" and ("geo" in x or "mentions" in x):
            figorte.append(x)
    O = d["orte"]
    ortnr = {}
    for i, o in enumerate(O["orte"]):
        ortnr.setdefault(o[0], i)
    zug = json.loads((ROOT / "app/lesefluss/welt/epochen.json").read_text(encoding="utf-8"))
    texte = json.loads((ROOT / "app/lesefluss/welt/zeit.json").read_text(encoding="utf-8"))
    zeit = [{"id": e["id"], "n": e["de"], "von": e.get("von"), "bis": e.get("bis"), "b": e["b"], **texte[e["id"]],
             "ev": [[x["jahr"], x["de"]] for x in zug["ereignisse"] if x["nach"] == e["id"]]} for e in zug["folge"] + zug["epochen"]]
    P, wo = personen(lex, ortnr, {e["id"] for e in zeit})
    pruefe_zeit(P, zug)
    import namensabgleich   # liest selbst dieses Modul
    namensabgleich.WELT[:] = [(P, wo)]
    if fehler := namensabgleich.pruefe()[0]:   # wer in welchem Vers steht, gegen das Namensverzeichnis TIPNR
        raise SystemExit("Namensabgleich: " + "\n".join(fehler))
    paket_namen, je_vers = namen(P, namensabgleich.zuordnung()[0])
    buecher = sorted({u["range"][:3] for u in d["sections"]})
    pak = {b: {"relations": [], "bg": []} | lies(BAU / f"b/{b}.json.gz") for b in buecher}   # frisch übersetzte Bücher haben beides noch nicht
    text = {b: lies(BAU / f"l/de/{b}.json.gz")["layer"]["text"] for b in buecher}
    mt, lk = pruefe_linien(P, text)
    vers = {b: wo.je_vers(b, sorted(text[b], key=lambda r: tuple(map(int, r.split(".")[1:])))) for b in buecher}
    for b in buecher:
        for ref, ids in vers[b].items():
            for pid in ids:
                k = P[pid].setdefault("k", {}).setdefault(b, [0, []])
                k[0] += 1
                if len(k[1]) < 6:
                    k[1].append(ref)
    # Hintergrund aus der Parallelstelle: steht dort mehr als hier, zeigt ihn der Kontext mit Herkunft
    teile = {p["id"]: p for u in d["sections"] for p in (u["parts"] or [u])}
    still = ohne_namen(P, lex, teile, vers)
    nach = collections.defaultdict(set)
    ids = {}
    for u in d["sections"]:
        ids[u["range"]] = [p["id"] for p in (u["parts"] or [u])]
        ids[u["id"]] = ids[u["range"]]
        for p in u["parts"]:
            ids[p["range"]] = ids[p["id"]] = [p["id"]]
    for b in buecher:
        for r in pak[b]["relations"]:
            if r["kind"] in ("parallel_passage", "same_event"):
                for x in ids.get(r["from"], []):
                    for y in ids.get(r["to"], []):
                        nach[x].add(y)
                        nach[y].add(x)
    zahl = lambda r: [tuple(map(int, y.split(".")[1:])) for y in (r.split("-") if "-" in r else (r, r))]

    def gilt(x, s):   # der Hintergrund trifft Verse dieses Abschnitts
        c, (a, z) = int(x["chapter"].split(".")[1]), zahl(teile[s]["range"])
        return x["chapter"][:3] == teile[s]["range"][:3] and not x.get("wide") and (c, x["from"]) <= z and (c, x["to"]) >= a
    bg = {s: [x for x in pak[teile[s]["range"][:3]]["bg"] if x.get("chapter") and gilt(x, s)] for s in teile}
    ueber = lies(BAU / "b/_overview.json.gz")["bg"]
    kurz = lambda x: {k: x[k] for k in ("topic", "text", "uncertain", "sources") if x.get(k)}
    groesse = {}
    zusatz = dict(z.split("|") for z in (ROOT / "app/lesefluss/welt/zusatzverse.txt").read_text(encoding="utf-8").splitlines() if z and z[0] != "#")
    fehlen = {r for b in buecher for r in (pak[b].get("ed_extra") or {}) if not text[b].get(r)}
    assert fehlen == set(zusatz), f"zusatzverse.txt: {fehlen ^ set(zusatz)}"
    for b in buecher:
        fremd = {}
        for s in teile:
            if teile[s]["range"][:3] != b:
                continue
            eigen = {x["topic"] for x in bg[s]}
            q = [{**kurz(x), "aus": teile[y]["range"]} for y in sorted(nach[s]) for x in bg[y] if x["topic"] not in eigen and not x.get("word")]
            if q:
                fremd[s] = q[:8]
        nt = next(g["testament"] for g in d["nav"]["groups"] if b in g["books"])
        zg = zeugen(b)
        groesse[b] = schreib(b, {"p": vers[b], "n": je_vers.get(b, {}), "pa": {s: L for s, L in still.items() if teile[s]["range"][:3] == b}, "q": zg, "e": {r: t for r, t in zusatz.items() if r[:3] == b}, "x": fremd, "b": [kurz(x) for x in ueber if x.get("book") == b or x["scope"] == "testament" and x["testament"] == nt]})
    hg = {x["topic"]: kurz(x) for b in buecher for x in pak[b]["bg"]} | {x["topic"]: kurz(x) for x in ueber}
    ot, oh, ohne, schau = ortstexte(O, hg, figorte)
    karte, R, G = grundkarte(O), reisen(O, P, {e["id"] for e in zeit}), gebiete(O, {e["id"] for e in zeit}, P)
    # Buch-Hintergrund für alle 66 Bücher auf der Seite des Buchs
    alle = {}
    for x in ueber:
        if x.get("book"):
            alle.setdefault(x["book"], []).append(kurz(x))
    schreib("buecher", alle)
    g = schreib("welt", {"p": P, "z": zeit, "zo": {x["id"]: [x["de"], x["text"]] for x in zug["ohne_zeit"]}, "r": R, "g": G, "fr": frauen(P), "sp": sprachen(O, {e["id"] for e in zeit}), "bz": bauzeit(O), "o": {k: O[k] for k in ("orte", "verse", "namen")} | karte
                         | {"heute": heutige(O["orte"], karte), "t": ot, "ol": ohne, "sv": schau, "bg": oh, "hg": {t: hg[t] for t in sorted({t for L in oh.values() for t in L})}}})
    schreib("zeiten", zeiten(P, zeit, text))
    schreib("namen", paket_namen)
    art = collections.Counter(p.get("a", "") for p in P.values())
    print(f"PASS: Welt: {art['']} Menschen, {art['g']} Gruppen, {art['w']} Wesen (Mt 1: {mt} und Lk 3: {lk} Namen stimmen mit dem Text), {len(O['orte'])} Orte ({len(ot)} mit Text, {len(oh)} mit Hintergrund) und {len(ohne)} ohne bekannte Lage, {len(zeit)} Epochen, {len(R)} Reisen mit {sum(len(r['s']) for r in R)} Stationen, {g // 1000} kB; "
          f"Hintergrund aus Parallelstellen: {sum(1 for s in teile if nach[s])} Abschnitte verknüpft")
