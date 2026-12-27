#!/usr/bin/env python3
"""Verszählung der alten Übersetzungen -> Navigationszählung (KJV), je Textausgabe eine Zuordnung NAV-<TEXT>.json.

    python3 scripts/zaehlung.py --wlc <morphhb>/wlc [--text SWETE]      # erstellen (braucht numpy, rund 1 Minute je Text)
    from zaehlung import navigation                                      # verwenden (nur Standardbibliothek)
    navigation("SWETE", "PSA", "9.22") -> ["PSA.10.1"]                   # [] = Zusatz ohne Gegenstück

Die Texte selbst bleiben in ihrer eigenen Zählung. Vorgehen je Vers:
1. Regel: TVTMS (STEPBible, CC BY 4.0), Bedingungen am Text ausgewertet; ohne Regel gilt dieselbe Verszahl.
2. Inhalt: Der Text wird mit dem hebräischen Text (WLC, NT: griechische Handschriften) verglichen. Welche Wörter sich
   entsprechen, lernt das Werkzeug aus den übrigen Büchern; dann sucht es je Buch die beste durchgehende Zuordnung.
3. Entscheid: Die Regel gilt, ausser der Inhalt widerspricht deutlich (Schwellen unten). Umfasst ein Vers Teile zweier
   Navigationsverse, nennt die Zuordnung beide. Bleibt der Widerspruch undeutlich, gilt die Regel, und der Vers steht
   unter «uncertain».
4. HAND: wenige Stellen, die weder Regel noch Vergleich trifft, von Hand am Text bestimmt, mit Grund.
Grenzen: maschinelle Zuordnung ganzer Verse, keine fachliche Prüfung; Zusatzverse (2.35a) folgen ihrem Vers.
"""
import argparse
import collections
import glob
import json
import pathlib
import re
import sys
import unicodedata
import zlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import versification as V  # noqa: E402

R = V.ROOT
NAV = {b["code"]: b["verses_per_chapter"] for b in json.loads((R / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))["books"]}
AT, NT = list(NAV)[:39], list(NAV)[39:]
TEXTE = {  # Text: (Dateien, Zähltradition in TVTMS, Ausgaben)
    "SWETE": ("data/witness-texts/SWETE-*.json", "Greek", ["ED-SWETE"]),
    "VULCLEM": ("data/version-texts/VULCLEM-*.json", "Latin", ["ED-VULCLEM"]),
    "COPT-BO": ("data/version-texts/COPT-BO-*.json", "Greek", ["ED-COPT-BO-AT", "ED-COPT-BO-NT"]),
    "COPT-SA": ("data/version-texts/COPT-SA-???.json", "Greek", ["ED-COPT-SA-COPTOT"]),
    "COPT-SA-HORNER": ("data/version-texts/COPT-SA-HORNER-*.json", "Greek", ["ED-COPT-SA-HORNER"]),
    "PESH": ("data-nc/version-texts/PESH-*.json", "Hebrew", ["ED-ETCBC-PESHITTA"]),
}
# Von Hand am Text bestimmt: Ausgabe -> Buch -> [(von, bis, Ziel des ersten Verses | None = kein Gegenstück, Grund)]
HAND = {
    "SWETE": {
        "EXO": [("28.19", "28.19", "28.19", "dritte Steinreihe: Ligurer, Achat, Amethyst"),
                ("28.23", "28.23", "28.29", "Aaron trägt die Namen der Söhne Israels auf dem Brustschild")],
        "1KI": [("4.20", "4.21", "4.27", "die Amtleute versorgen den Tisch Salomos"),
                ("10.23", "10.23", "9.15", "die Fronarbeit für die Bauten Salomos"),
                ("4.31", "4.31", "3.1", "Salomo nimmt die Tochter des Pharao zur Frau"),
                ("4.32", "4.33", "9.16", "der Pharao erobert Geser; Salomo baut Geser"),
                ("6.4", "6.5", "6.37", "Grundlegung im vierten, Vollendung im elften Jahr"),
                ("6.6", "6.7", "6.2", "Masse des Hauses und der Vorhalle"),
                ("6.8", "6.8", "6.9", "er baute das Haus und vollendete es"),
                ("6.34", "6.34", "6.36", "der innere Vorhof mit drei Lagen Quadern"),
                ("11.3", "11.3", "11.4", "im Alter war sein Herz nicht ungeteilt beim Herrn")],
        "EST": [("10.1", "10.11", None, "Zusatz F (Mordechais Traumdeutung); Est 10,1–3 steht bei Swete als 10,1a–3a")],
        "PRO": [("16.1", "16.1", "16.9", "das Herz des Menschen und seine Schritte")],
        "MAL": [("4.4", "4.5", "4.5", "Elija kommt; er wendet die Herzen"), ("4.6", "4.6", "4.4", "Gedenkt des Gesetzes Moses")],
    },
    "COPT-BO": {
        "PSA": [("13.4", "13.6", None, "Zusatz der griechischen Überlieferung nach Ps 14,3 (vgl. Röm 3,13–18)"),
                ("58.14", "58.14", "59.17", "Du bist mein Helfer, dir will ich singen")],
        "EXO": [("28.23", "28.23", "28.29", "Aaron trägt die Namen der Söhne Israels auf dem Brustschild")],
        "PHP": [("1.16", "1.17", "1.16", "Reihenfolge wie im SBLGNT: erst aus Liebe, dann aus Streitsucht")],
    },
    "COPT-SA-HORNER": {
        "PHP": [("1.16", "1.17", "1.16", "Reihenfolge wie im SBLGNT: erst aus Liebe, dann aus Streitsucht")],
    },
    "VULCLEM": {
        "NUM": [("30.4", "30.7", "30.3", "Gelübde der Tochter und der Ehefrau"),
                ("35.22", "35.22", "35.22", "ohne Hass, unabsichtlich")],
        "MAT": [("5.4", "5.4", "5.5", "Beati mites"), ("5.5", "5.5", "5.4", "Beati qui lugent")],
        "PHP": [("1.16", "1.17", "1.16", "Reihenfolge wie im SBLGNT: erst aus Liebe, dann aus Streitsucht")],
    },
    "PESH": {
        "2CH": [("10.25", "10.34", None, "steht im hebräischen Text in 1. Könige: 1Kön 12,25–30 und 13,34"),
                ("11.1", "11.9", None, "steht im hebräischen Text in 1. Könige: 1Kön 14,1–9")],
    },
}
# Zusatzverse (mit Buchstabe), die nicht einfach ihrem Vers folgen
HAND_ZUSATZ = {"SWETE": {"EST": {"10.1a": ["10.1"], "10.2a": ["10.2"], "10.3a": ["10.3"]}}}
WLC_STAND = "db6c5c9b46b8f39346f10915ddb1a70dcd429901"
zahl = lambda r: tuple(int(x) for x in r.split("."))


def ablage(text):
    return R / ("data-nc" if TEXTE[text][0].startswith("data-nc") else "data") / "versification" / f"NAV-{text}.json"


_karten = {}


def navigation(text, buch, vers):
    """Navigationsverse zu einem Vers der Ausgabe (buch wie im Dateinamen, z. B. «DAN-TH»). [] = kein Gegenstück."""
    if text not in _karten:
        _karten[text] = json.loads(ablage(text).read_text(encoding="utf-8"))["books"]
    b = buch[:3]
    if b not in NAV:
        return []
    m = _karten[text].get(buch, {}).get("map", {})
    stamm = re.match(r"\d+\.\d+", vers)
    if not stamm:
        return []                                                # Vorspann, Nachschrift
    if vers.endswith(".0"):                                      # Psalmtitel als Vers 0: Vers 1 desselben Psalms
        return [f"{r.rsplit('.', 1)[0]}.1" for r in navigation(text, buch, vers[:-1] + "1")[:1]]
    return [f"{b}.{z}" for z in m.get(vers, m.get(stamm[0], [f"{zahl(stamm[0])[0]}.{max(zahl(stamm[0])[1], 1)}"]))]


def lade(text):
    """{buch: {(kapitel, vers): text}} nur Bücher der Navigation."""
    out = {}
    for f in sorted(glob.glob(str(R / TEXTE[text][0]))):
        buch = pathlib.Path(f).stem[len(text) + 1:]
        if buch[:3] in NAV and re.fullmatch(r"[A-Z0-9]{3}(-TH|-OG|-[AB])?", buch):
            d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))["verses"]
            out[buch] = {(r.split(".")[1], int(r.split(".")[2])): x for r, x in d.items() if x.strip()}
    return out


# ---------------------------------------------------------------- Vergleichstext (Ziel): Wörter je Navigationsvers
OSIS = dict(zip(AT, "Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal".split()))


def ziel_at(wlc):
    import xml.etree.ElementTree as ET
    ns, out = "{http://www.bibletechnologies.net/2003/OSIS/namespace}", {}
    for b, o in OSIS.items():
        lemma, form = {}, {}
        for v in ET.parse(f"{wlc}/{o}.xml").iter(ns + "verse"):
            if v.get("osisID"):
                r = f"{b}." + v.get("osisID").split(".", 1)[1]
                w = v.findall(ns + "w")   # Ketiv; Qere steht in Anmerkungen
                form[r] = ["".join(x.itertext()).replace("/", "") for x in w]
                lemma[r] = [[p.strip() for p in (x.get("lemma") or "").split("/") if p.strip()] for x in w]
        plan, _ = V.heb_to_kjv(b, form)
        out[b] = {r.split(".", 1)[1]: [x for s, i, _ in it for x in lemma[s][i]] for r, it in V.apply(b, form, plan).items()}
    return out


def ziel_nt():
    """Griechische Handschriften bis 400 n. Chr. (CNTR, Navigationszählung): Wortanfänge statt Lemmata."""
    out = {b: collections.defaultdict(list) for b in NT}
    for b in NT:
        for h in ("GA01", "GA03", "GA02"):
            p = R / f"data/witness-texts/CNTR-{h}-{b}.json"
            if p.exists():
                for r, x in json.loads(p.read_text(encoding="utf-8"))["verses"].items():
                    x = x if isinstance(x, str) else " ".join(map(str, x))
                    w = [w[:5] for w in _glatt(x).split()]
                    if w:                                        # Vers fehlt in der Handschrift: kein Vergleich
                        out[b][r.split(".", 1)[1]] += w
    return {b: dict(d) for b, d in out.items() if d}


def _glatt(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha() or c.isspace())
    return s.replace("ς", "σ").replace("j", "i").replace("v", "u")


# ---------------------------------------------------------------- Inhaltlicher Vergleich
def vergleich(quelle, grund, ziel):
    """quelle {buch: {vers: text}}, grund {buch: {vers: [zielvers]}}, ziel {buch: {zielvers: [wort]}}
    -> {buch: (verse, zielverse, bewertung[n×m], zuordnung[n] mit m = kein Gegenstück)}"""
    import numpy as np
    F = 16384
    buecher = [b for b in quelle if b[:3] in ziel]
    n_je = collections.Counter(w for b in {b[:3] for b in buecher} for ws in ziel[b].values() for w in set(ws))
    nr = {w: i for i, w in enumerate(sorted(w for w, n in n_je.items() if 2 <= n <= 6000))}

    def merkmale(s):
        o = set()
        for w in _glatt(s).split():
            w = f"^{w}$"
            for i in range(max(1, len(w) - 3)):
                o.add(zlib.crc32(w[i:i + 4].encode()) % F)
        return np.array(sorted(o), int)

    Q = {b: sorted(quelle[b], key=lambda k: (int(k[0]), k[1])) for b in buecher}
    Z = {b: sorted(ziel[b[:3]], key=zahl) for b in buecher}
    PO = {b: {r: i for i, r in enumerate(Z[b])} for b in buecher}
    FE = {b: [merkmale(quelle[b][q]) for q in Q[b]] for b in buecher}
    ZW = {b: [np.array(sorted({nr[w] for w in ziel[b[:3]][z] if w in nr}), int) for z in Z[b]] for b in buecher}
    zu = {b: [[PO[b][z] for z in grund[b][q] if z in PO[b]] for q in Q[b]] for b in buecher}
    H = len(nr)
    for runde in (1, 2):
        A, f, h, n = np.zeros((F, H), np.float32), np.zeros(F, np.float32), np.zeros(H, np.float32), 0
        for b in buecher:
            for fe, zs in zip(FE[b], zu[b]):
                if zs:
                    ws = np.unique(np.concatenate([ZW[b][z] for z in zs]))
                    n += 1
                    f[fe] += 1
                    h[ws] += 1
                    A[np.ix_(fe, ws)] += 1
        erg = {}
        for b in buecher:
            fi, wi = np.unique(np.concatenate(FE[b])), np.unique(np.concatenate(ZW[b]))
            fp, wp = np.zeros(F, int), np.zeros(H, int)
            fp[fi], wp[wi] = np.arange(len(fi)), np.arange(len(wi))
            G, E = A[np.ix_(fi, wi)], np.zeros((len(Q[b]), len(Z[b])), np.float32)
            # Ein Buch bestätigt sich nicht selbst. Ausnahme: Aramäisch und Namen in DAN, EZR, EST stehen sonst nirgends;
            # dort lernt jede Hälfte der Kapitel von der anderen.
            for teil in ((0, 1) if b[:3] in ("DAN", "EZR", "EST") else (None,)):
                ii = [i for i, q in enumerate(Q[b]) if teil is None or int(q[0]) % 2 == teil]
                a, ff, hh, nn = np.zeros_like(G), np.zeros(len(fi), np.float32), np.zeros(len(wi), np.float32), 0
                for i in ii:
                    if zu[b][i]:
                        ws, fe = wp[np.unique(np.concatenate([ZW[b][z] for z in zu[b][i]]))], fp[FE[b][i]]
                        nn += 1
                        ff[fe] += 1
                        hh[ws] += 1
                        a[np.ix_(fe, ws)] += 1
                C = G - a
                with np.errstate(divide="ignore", invalid="ignore"):
                    P = np.log(C * (n - nn) / ((f[fi] - ff)[:, None] * (h[wi] - hh)[None, :]))
                P[~np.isfinite(P)] = 0
                P = np.maximum(P, 0) * C / (C + 3)
                gew = np.log((n + 1) / (f[fi] + 1))
                M = np.stack([P[:, wp[w]].max(1) if len(w) else np.zeros(len(fi), np.float32) for w in ZW[b]], 1)
                for i in ii:
                    fe = fp[FE[b][i]]
                    if len(fe):
                        E[i] = (M[fe] * gew[fe][:, None]).sum(0) / max(gew[fe].sum(), 1)
            E = E - E.mean(0, keepdims=True) * .5
            E = np.clip((E - E.mean(1, keepdims=True)) / (E.std(1, keepdims=True) + 1e-6), -2, 9)
            erg[b] = (Q[b], Z[b], E, _weg(E, np))
        zu = {b: [[z] if z < len(Z[b]) else [] for z in erg[b][3]] for b in buecher}
    return erg


def _weg(E, np, ohne=1.2):
    """Beste durchgehende Zuordnung (Viterbi): der nächste Vers folgt meist auf den vorigen, Sprünge kosten."""
    n, m = E.shape
    S, B = np.full((n, m + 1), -1e9, np.float32), np.zeros((n, m + 1), int)
    S[0, :m], S[0, m] = E[0] - np.minimum(np.arange(m) * .3, 6), ohne
    for i in range(1, n):
        p = S[i - 1, :m]
        best = int(p.argmax())
        c, w = [np.full(m, p[best] - 6.0)], [np.full(m, best)]
        for schritt, kosten in ((0, 1.5), (1, 0), (2, 1.3), (3, 1.6), (4, 1.9), (5, 2.2), (-1, 3)):
            q = np.full(m, -1e9)
            if schritt > 0:
                q[schritt:] = p[:m - schritt] - kosten if m > schritt else q[schritt:]
            elif schritt == 0:
                q = p - kosten
            else:
                q[:schritt] = p[-schritt:] - kosten
            c.append(q)
            w.append(np.arange(m) - schritt)
        c.append(np.full(m, S[i - 1, m] - 2.5))
        w.append(np.full(m, m))
        C = np.stack(c)
        a = C.argmax(0)
        S[i, :m], B[i, :m] = C[a, np.arange(m)] + E[i], np.stack(w)[a, np.arange(m)]
        S[i, m], B[i, m] = max(p[best] - 2.5, S[i - 1, m]) + ohne, best if p[best] - 2.5 > S[i - 1, m] else m
    z = [int(S[-1].argmax())]
    for i in range(n - 1, 0, -1):
        z.append(int(B[i, z[-1]]))
    return z[::-1]


# ---------------------------------------------------------------- Entscheid je Vers
def grundlage(text, buch, verse):
    """{vers: ([zielverse], art, teile)}; art: rule | same | addition | none (weder Regel noch gleiche Verszahl)."""
    b, trad = buch[:3], TEXTE[text][1]
    laenge = {k: len(x.split()) for k, x in verse.items()}
    if b == "DAN" and trad == "Greek" and ("3", 100) in laenge:
        trad = "Latin"   # Swete zählt Daniel 3–4 wie die Vulgata (3,98–100 = 4,1–3)
    regeln = V.rule_targets(b, laenge, trad)
    lang3 = b == "DAN" and any(k[0] == "3" and k[1] > 33 for k in verse)
    out = {}
    for k in verse:
        z = regeln.get(k)
        c, v = int(k[0]), k[1]
        if z:
            drin = [f"{int(zc)}.{zv}" for bz, zc, zv, _ in z if bz == b and zc.isdigit() and int(zc) <= len(NAV[b]) and zv <= NAV[b][int(zc) - 1]]
            out[k] = (drin, "rule" if drin else "addition", any(t for *_, t in z))
        elif lang3 and c == 3 and v >= 24:                       # Gebet Asarjas und Gesang der drei Männer (3,24–90)
            out[k] = ([], "addition", False) if v <= 90 else ([f"3.{v - 67}" if v <= 97 else f"4.{v - 97}"], "rule", False)
        elif lang3 and c == 4 and v <= 34:                       # griechisch 4,1 = 4,4 (bei Bruchstücken greift TVTMS nicht)
            out[k] = ([f"4.{v + 3}"], "rule", False)
        elif c > len(NAV[b]) and b in ("PSA", "DAN", "EST") or b == "EST" and c == 10 and v > 3:
            out[k] = ([], "addition", False)                     # Psalm 151, Susanna, Bel, Zusätze zu Ester
        elif c <= len(NAV[b]) and v <= NAV[b][c - 1]:
            out[k] = ([f"{c}.{max(v, 1)}"], "same", False)
        else:
            out[k] = ([], "none", False)
    return out


def entscheide(grund, erg, psalmen=False):
    """-> {vers: ([zielverse], basis)}, basis: same | rule | content | both | addition | uncertain"""
    if erg is None:
        return {k: (z, a if a != "none" else "uncertain") for k, (z, a, _) in grund.items()}
    Q, Z, E, weg = erg
    po = {r: i for i, r in enumerate(Z)}
    wert = lambda i, z: float(E[i, po[z]]) if z in po else -2.0
    bester = {z: (float(E[:, j].max()), int(E[:, j].argmax())) for z, j in po.items()}
    vergeben = lambda i, z: bester[z][1] != i and bester[z][0] >= wert(i, z) - .5    # ein anderer Vers trifft z so gut
    out, gruppen, vor = {}, [], None
    for i, k in enumerate(Q):
        ziele, art, teile = grund[k]
        if art == "addition":
            out[k], vor = ([], "addition"), None
            continue
        if len(ziele) > 1 and not teile:                         # Tabelle kennt mehrere Ordnungen: der Inhalt wählt
            ziele = [max(ziele, key=lambda z: wert(i, z))]
            grund[k] = (ziele, art, teile)
        z = Z[weg[i]] if weg[i] < len(Z) else None
        if z is None or z in ziele or ziele and not any(x in po for x in ziele):   # gleich, oder Vers fehlt im Vergleichstext
            schwach = z is None and ziele and any(x in po for x in ziele) and max(wert(i, x) for x in ziele) < 0
            out[k] = (ziele, "uncertain" if not ziele or schwach and vor == "schwach" else art)
            vor = "schwach" if schwach else None
            continue
        if vor and vor != "schwach" and po[z] - po[vor] in (0, 1, 2):
            gruppen[-1].append((i, z))
        else:
            gruppen.append([(i, z)])
        vor = z
    for g in gruppen:
        selbst = lambda i, z: max([wert(i, x) for x in grund[Q[i]][0]], default=-9) > wert(i, z) + 1
        while len(g) > 1 and (selbst(*g[0]) or selbst(*g[-1])):  # Randverse, die mit der alten Zahl besser passen
            i, z = g.pop(0 if selbst(*g[0]) else -1)
            out[Q[i]] = (grund[Q[i]][0], grund[Q[i]][1])
        neu = sum(wert(i, z) for i, z in g) / len(g)
        alt = sum(max([wert(i, x) for x in grund[Q[i]][0]], default=-1) for i, _ in g) / len(g)
        # ganze Versfolge verschoben (und nicht mehrere Verse auf dasselbe Ziel)
        folge = len(g) >= 3 and neu - alt >= 2 and neu >= 3.5 and po[g[-1][1]] - po[g[0][1]] >= len(g) / 2
        for i, z in g:
            ziele, art, _ = grund[Q[i]]
            a = max([wert(i, x) for x in ziele], default=-2)
            if folge:
                out[Q[i]] = ([z], "content")
            elif wert(i, z) >= 5 and wert(i, z) - a >= 3 and not vergeben(i, z) and (
                    not ziele or any(x in po and (abs(po[x] - po[z]) == 1 or vergeben(i, x) and bester[x][0] >= 4) for x in ziele)
                    or wert(i, z) >= 6.5 and a < .5 and z.split(".")[0] == ziele[0].split(".")[0]):
                nah = [x for x in ziele if x in po and abs(po[x] - po[z]) == 1 and not (a < 1 and vergeben(i, x) and bester[x][0] >= 5)]
                out[Q[i]] = (sorted({*nah, z}, key=zahl), "both" if nah else "content")
            else:
                out[Q[i]] = (ziele, "uncertain" if not ziele or neu - alt >= 2 and neu >= 3 else art)
    # Innerhalb einer Verschiebung gilt die alte Zahl nicht mehr: Vers zwischen den Nachbarn suchen
    for i in range(1, len(Q) - 1):
        k = Q[i]
        if out[k][1] in ("content", "both", "addition"):
            continue
        l = next((j for j in range(i - 1, -1, -1) if out[Q[j]][1] in ("content", "both")), None)
        r = next((j for j in range(i + 1, len(Q)) if out[Q[j]][1] in ("content", "both")), None)
        if l is None or r is None or r - l > 6 or not Q[l][0] == k[0] == Q[r][0]:
            continue
        x, y = po[out[Q[l]][0][-1]], po[out[Q[r]][0][0]]
        if y < x or y - x > 14 or any(x <= po.get(z, -9) <= y or wert(i, z) >= 2 for z in out[k][0]):
            continue
        z = max(range(x, y + 1), key=lambda j: E[i, j] - .5 * (j in (x, y)))
        out[k] = ([Z[z]], "content" if E[i, z] >= 1.5 else "uncertain")
    # Navigationsverse, die zwischen zwei Nachbarversen übrig bleiben: gehören sie nach dem Inhalt zu einem davon?
    belegt = {z for z, _ in out.values() for z in z}
    for i in range(len(Q) - 1):
        l, r = out[Q[i]][0], out[Q[i + 1]][0]
        if not l or not r or l[-1] not in po or r[0] not in po or not 2 <= po[r[0]] - po[l[-1]] <= 4:
            continue
        for u in Z[po[l[-1]] + 1:po[r[0]]]:
            j = i if wert(i, u) >= wert(i + 1, u) else i + 1
            if u not in belegt and wert(j, u) >= 2 and not (vergeben(j, u) and bester[u][1] not in (i, i + 1)):
                z, art = out[Q[j]]
                out[Q[j]] = (sorted({*z, u}, key=zahl), "both")
                belegt.add(u)
    # Psalmtitel als eigener Vers sind zu kurz für den Vergleich: sie gehören zum Psalm der beiden folgenden Verse
    for i, k in enumerate(Q[:-2]) if psalmen else ():
        ziel = {z.split(".")[0] for q in Q[i + 1:i + 3] if q[0] == k[0] for z in out[q][0]}
        if (i == 0 or Q[i - 1][0] != k[0]) and k[1] <= 1 and len(ziel) == 1 and out[k][0] and out[k][0][0].split(".")[0] not in ziel:
            out[k] = ([f"{ziel.pop()}.1"], "content")
    return out


def hand(text, buch, erg):
    for von, bis, ziel, _ in HAND.get(text, {}).get(buch, []):
        for q in sorted(erg, key=lambda k: (int(k[0]), k[1])):
            if zahl(von) <= (int(q[0]), q[1]) <= zahl(bis):
                erg[q] = ([], "addition") if ziel is None else ([f"{zahl(ziel)[0]}.{zahl(ziel)[1] + q[1] - zahl(von)[1]}"], "hand")
    return erg


def erstelle(text, wlc, roh=None):
    quelle = lade(text)
    grund = {b: grundlage(text, b, d) for b, d in quelle.items()}
    erg = {}
    for teil, ziel in ((AT, lambda: ziel_at(wlc)), (NT, ziel_nt)):
        q = {b: d for b, d in quelle.items() if b[:3] in teil}
        if q:
            erg.update(vergleich(q, {b: {k: v[0] for k, v in grund[b].items()} for b in q}, ziel()))
    buecher, summe = {}, collections.Counter()
    for b in sorted(quelle, key=lambda b: (list(NAV).index(b[:3]), b)):
        e = hand(text, b, entscheide(grund[b], erg.get(b), b == "PSA"))
        summe.update(a for _, a in e.values())
        f = lambda k: f"{int(k[0])}.{k[1]}"
        ordnung = sorted(e, key=lambda k: (int(k[0]), k[1]))
        d = {"map": {f(k): e[k][0] for k in ordnung if e[k][0] != [f(k)]}}
        for name, arten in (("by_content", ("content", "both")), ("by_hand", ("hand",)), ("uncertain", ("uncertain",))):
            l = [f(k) for k in ordnung if e[k][1] in arten]
            if l:
                d[name] = l
        d["map"].update(HAND_ZUSATZ.get(text, {}).get(b, {}))
        if text in HAND and b in HAND[text]:
            d["notes_de"] = [f"{von}{'–' + bis if bis != von else ''}: {grund_de}" for von, bis, _, grund_de in HAND[text][b]]
        if len(d) > 1 or d["map"]:
            buecher[b] = d
        if roh is not None:
            roh[b] = {"entscheid": {f(k): e[k] for k in ordnung}, "erg": erg.get(b), "text": quelle[b], "grund": grund[b]}
    return buecher, summe


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--wlc", required=True, help="Ordner wlc/ aus openscriptures/morphhb")
    p.add_argument("--text", choices=TEXTE)
    p.add_argument("--roh", help="Zwischenergebnis zur Durchsicht (pickle)")
    a = p.parse_args()
    for t in [a.text] if a.text else TEXTE:
        roh = {} if a.roh else None
        buecher, summe = erstelle(t, a.wlc, roh)
        if roh is not None:
            import pickle
            pickle.dump(roh, open(a.roh, "wb"))
        schreibe(t, buecher, summe)
        print(t, dict(summe))


NAMEN = {"SWETE": "Septuaginta (Swete)", "VULCLEM": "Vulgata Clementina", "COPT-BO": "Koptisch, bohairisch",
         "COPT-SA": "Koptisch, sahidisch (Altes Testament)", "COPT-SA-HORNER": "Koptisch, sahidisch (Neues Testament, Horner)",
         "PESH": "Peschitta"}


def schreibe(text, buecher, summe):
    n = sum(summe.values())
    kopf = {
        "id": f"NAV-{text}", "type": "verse_numbering_map", "status": "draft", "tags": [],
        "title": f"Verszählung: {NAMEN[text]} zur Navigationszählung (KJV)",
        "text": text, "texts": TEXTE[text][0], "editions": TEXTE[text][2], "standard_versification": "KJV (data/navigation/NAV-PROT66-KJV.json)",
        "bibliographic_source": "SRC-STEP-TVTMS", "license": "CC BY-NC 4.0" if TEXTE[text][0].startswith("data-nc") else "CC BY 4.0",
        "attribution": "Regeln: Data created by www.STEPBible.org based on work at Tyndale House Cambridge (CC BY 4.0)"
        + ("; verglichen mit ETCBC/peshitta (CC BY-NC 4.0)" if text == "PESH" else ""),
        "format_de": "Je Buch in «map» nur Verse, die von der gleichen Verszahl abweichen: Vers der Ausgabe -> Navigationsverse; [] = Zusatz oder "
                     "Vers ohne Gegenstück. «by_content» = nach dem Inhalt statt nach der Regel zugeordnet, «by_hand» = von Hand am Text "
                     "bestimmt (Grund in notes_de), «uncertain» = Regel und Inhalt widersprechen sich, ohne dass es klar entschieden ist; dann gilt die Regel.",
        "method_de": "TVTMS-Regeln mit Bedingungen am Text; dazu maschineller Wortvergleich mit dem hebräischen Text (WLC nach openscriptures/morphhb), "
                     "im Neuen Testament mit griechischen Handschriften (CNTR). Ablauf und Schwellen: scripts/zaehlung.py.",
        "limits_de": "Zuordnung ganzer Verse, maschinell erstellt und stichprobenweise am Text angesehen; keine fachliche Prüfung.",
        "counts": {"verses": n, **{k: summe[k] for k in ("same", "rule", "content", "both", "hand", "addition", "uncertain") if summe[k]}},
        "source": {"rules": "data/versification/VRS-TVTMS-*.json", "comparison_url": "https://github.com/openscriptures/morphhb",
                   "comparison_commit": WLC_STAND, "tool": "scripts/zaehlung.py"},
    }
    zeilen = [f' {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in kopf.items()]
    b = ",\n".join(f'  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in buecher.items())
    p = ablage(text)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("{\n" + ",\n".join(zeilen) + ',\n "books": {\n' + b + "\n }\n}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
