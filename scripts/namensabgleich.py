#!/usr/bin/env python3
"""Gleicht ab, wer bei uns in welchem Vers steht, mit dem Namensverzeichnis TIPNR von STEPBible (data/name-registers/NAMEREG-STEP-TIPNR.json).

    python3 scripts/namensabgleich.py            jede ungeklärte Abweichung, sonst PASS
    python3 scripts/namensabgleich.py --alle     auch die geklärten, nach Art geordnet
    python3 scripts/namensabgleich.py <Kennung>  alles zu einem Menschen

Regel (docs/DATENMODELL.md, «Gegenprobe»; läuft auch beim Bauen der App): Jede Zuordnung eines Namens zu einem Menschen wird zweimal unabhängig bestimmt, aus den
Kennungen unserer Wortdaten und aus TIPNR. Wo beide verschieden sind, steht in scripts/authoring/menschen_daten/abweichungen.txt, welche Art der
Unterschied hat und was gilt; ohne Zeile dort schlägt die Prüfung fehl. Verglichen wird über Vers und Grundnummer, nicht über den Buchstaben der
Kennung: Die Buchstaben sind in unseren Wortdaten und in TIPNR nicht gleich vergeben (Asaf ist H0623H und H0623G).
"""
import collections
import functools
import json
import pathlib
import re
import sys

import eigennamen
import lesefluss_welt

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATEN = ROOT / "scripts/authoring/menschen_daten"
REGISTER = ROOT / "data/name-registers/NAMEREG-STEP-TIPNR.json"
ARTEN = {"stamm": "Stamm oder Volk statt des Menschen", "ort": "Ort oder Bau, der nach ihm heisst", "text": "anderer Text oder anderes Wort", "zaehlung": "andere Zählung", "streit": "umstrittene Gleichsetzung",
         "tipnr": "Fehler in TIPNR", "eigen": "von uns anders entschieden"}
ALS_MENSCH = ("name", "variant", "alternative")
grund = lambda k: re.sub(r"[A-Za-z]$", "", k.split("@")[0])


@functools.lru_cache(None)
def register():
    return json.loads(REGISTER.read_text(encoding="utf-8"))


WELT = []   # beim Bauen der App schon gelesen


def welt():
    """Menschen, Gruppen und Wesen der App und ihre Kennungen, wie scripts/lesefluss_welt.py sie liest."""
    if WELT:
        return WELT[0]
    lex = {}
    for p in sorted((ROOT / "data/figures").glob("FIG-*.json")):
        x = json.loads(p.read_text(encoding="utf-8"))
        if x.get("kind") in ("person", "divine", "group", "being"):
            lex[p.stem[4:]] = x
    ort = {o[0]: i for i, o in enumerate(json.loads((ROOT / "app/lesefluss/welt/ortsdaten.json").read_text(encoding="utf-8"))["orte"])}
    zug = json.loads((ROOT / "app/lesefluss/welt/epochen.json").read_text(encoding="utf-8"))
    WELT.append(lesefluss_welt.personen(lex, ort, {e["id"] for e in zug["folge"] + zug["epochen"]}))
    return WELT[0]


def zeilen(name):
    for nr, z in enumerate((DATEN / name).read_text(encoding="utf-8").splitlines(), 1):
        if z and z[0] != "#":
            yield f"{name}:{nr}", z.split("|")


@functools.lru_cache(None)
def zuordnung():
    """{eigene Kennung: [Kennungen in TIPNR]} aus tipnr.txt; «-» mit Grund: TIPNR führt ihn nicht einzeln."""
    out, ohne = {}, {}
    for wo, (pid, was, *rest) in zeilen("tipnr.txt"):
        assert pid not in out and pid not in ohne, f"{wo}: {pid} doppelt"
        if was == "-":
            ohne[pid] = rest[0]
        else:
            out[pid] = was.split(";")
    return out, ohne


@functools.lru_cache(None)
def namensverse(buch):
    """{Vers: {Grundnummer}} unseres Urtexts"""
    return {r: {grund(k) for k in L} for r, L in eigennamen.woerter(buch).items()}


def verse_tipnr(uid, arten=ALS_MENSCH, im_text=True):
    """Verse, in denen TIPNR den Menschen nennt; mit im_text nur die, in denen unser Urtext den Namen hat."""
    e = register()["persons"].get(uid) or register()["groups"][uid]
    return {r for n in e["names"] if n["kind"] in arten for r in n["refs"]
            if not im_text or namensverse(r.split(".")[0]).get(r, set()) & ({grund(k) for k in n["strong"]} | set(n["base"]))}


def verse_eigen():
    """({Kennung: Verse mit dem Namen}, {Kennung: alle Verse}) je Mensch, Gruppe und Wesen der App"""
    P, Z = welt()
    name, alle = collections.defaultdict(set), collections.defaultdict(set)
    for b in {r.split(".")[0] for e in register()["persons"].values() for n in e["names"] for r in n["refs"]}:
        for ref, codes in eigennamen.woerter(b).items():
            for k in codes:
                for r, wer in Z.kennung.get(k, []):
                    if (not r or f"{ref}.".startswith(f"{r}.")) and ref not in Z.nicht[wer]:
                        name[wer].add(ref)
        for ref, ids in Z.je_vers(b).items():
            for wer in ids:
                alle[wer].add(ref)
    return name, alle


def vergleich():
    """[(Kennung, «+» bei uns zu viel oder «-» fehlt bei uns, Vers)] und die Fehler der Zuordnungsliste"""
    P, Z = welt()
    zu, ohne = zuordnung()
    name, alle = verse_eigen()
    reg, fehler, aus = register(), [], []
    wer = collections.defaultdict(set)   # Kennung in TIPNR → alle Menschen bei uns, die sie abdecken
    for pid, uids in zu.items():
        if pid not in P:
            fehler.append(f"tipnr.txt: {pid} gibt es nicht")
        for u in uids:
            if u not in reg["persons"] and u not in reg["groups"]:
                fehler.append(f"tipnr.txt: {pid}: {u} gibt es in TIPNR nicht")
            else:
                wer[u].add(pid)
    if fehler:
        return [], fehler
    for pid, uids in zu.items():
        steht = set().union(*(verse_tipnr(u, ALS_MENSCH + ("group",), False) for u in uids))   # auch wo TIPNR ihn unter einer anderen Grundnummer nennt
        aus += [(pid, "+", r) for r in name[pid] - steht]
    for u, pids in wer.items():   # teilen sich mehrere eine Kennung, genügt einer von ihnen
        aus += [(min(pids, key=list(zu).index), "-", r) for r in verse_tipnr(u) - set().union(*(alle[p] for p in pids))]
    for pid in P:
        if not P[pid].get("a") and any(wer == pid for L in Z.kennung.values() for _, wer in L) and pid not in zu and pid not in ohne:
            fehler.append(f"tipnr.txt: {pid} ({P[pid]['n']}) fehlt: Kennung in TIPNR oder «-» mit Grund")
    n = collections.Counter(u for L in zu.values() for u in L)
    fehler += [f"tipnr.txt: {u} steht bei mehreren: {[p for p, L in zu.items() if u in L]}" for u, k in n.items() if k > 1 and u not in geteilt()]
    return aus, fehler


@functools.lru_cache(None)
def geteilt():
    """Kennungen in TIPNR, die bei uns absichtlich bei mehreren Menschen stehen (umstrittene oder falsche Gleichsetzung)"""
    return {u for _, (a, u, *_) in zeilen("abweichungen.txt") if a == "geteilt"}


# Nach Menschen benannte Orte und Bauten: Der Name steht da, gemeint ist der Ort
ORTSNAMEN = {"david": r"Davidsstadt|(?:Stadt|Turm) Davids", "saul": r"Gibea Sauls(?!,)", "jakob": "Quelle Jakobs", "salomo": "Säulenhalle Salomos"}
# Wendungen, in denen «Jakob» oder «Israel» den Menschen meint, nicht das Volk
JAKOB = re.compile(r"Isaaks?,? und (?:Jakob|Israel)|Erstgeborenen? (?:Israels|Jakobs)|Sohne?s (?:Israels|Jakobs)|(?:die|der) Söhne? (?:Israels|Jakobs): ")
STAMMVAETER = "Ruben Simeon Levi Juda Dan Naftali Gad Ascher Issachar Sebulon Josef Benjamin Manasse Efraim".split()


def ortsnamen():
    """Verse, in denen ein Mensch zugeordnet ist, der Name aber nur einen Ort oder Bau nennt («Davidsstadt»)"""
    P, _ = welt()
    (namen, alle), aus = verse_eigen(), []
    for p in sorted((ROOT / "data/translations").glob("TRANS-*-DE-*WORKING.json")):
        for r, t in json.loads(p.read_text(encoding="utf-8")).get("text_by_reference", {}).items():
            for pid, muster in ORTSNAMEN.items():
                if r in alle[pid] and (m := re.search(muster, t)) and not re.search(rf"(?<![\wäöü-]){P[pid]['n']}", re.sub(muster, "", t)):
                    if r in namen[pid]:
                        aus.append((r, pid, m[0]))
    return aus


def eingesetzt():
    """Steht im hochdeutschen Vers ein Name, gehört er dort jemandem. Die Kennungen des Urtexts finden zwei Fälle nicht:
    - Der Urtext hat nur «er», unsere Übersetzung nennt den Namen («Da sagte Mose»).
    - Der Name gilt sonst dem Stamm, hier dem Stammvater selbst («Machir, der Sohn Manasses»)."""
    P, _ = welt()
    _, alle = verse_eigen()
    kurz = lambda n: re.split(r",| in | aus | \(", n)[0]
    da, namen = collections.defaultdict(set), set()
    for pid, R in alle.items():
        for r in R:
            da[r].update({kurz(P[pid]["n"]), *re.findall(r"[A-ZÄÖÜ][\wäöüëï-]+", P[pid]["n"])})   # «Johannes der Täufer» ist auch «Johannes»
    for p in P.values():
        if not p.get("a") and re.fullmatch(r"[A-ZÄÖÜ]\S{2,}", kurz(p["n"])):
            namen.add(kurz(p["n"]))
    namen -= {"Gott", "Satan"}   # Wesen: über ihre eigenen Kennungen
    liste = ROOT / "data/name-registers/NAMEREG-MENSCHEN.json"
    for e in json.loads(liste.read_text(encoding="utf-8"))["persons"].values() if liste.exists() else ():
        for n in (e, *e.get("other", [])):
            for r in e["refs"]:
                da[r].add(n["name"])
    eigen = set()   # Wörter des Urtexts, die Eigennamen sind
    for p in (ROOT / "data/annotations").glob("MACULA-*.json"):
        for t, e in json.loads(p.read_text(encoding="utf-8"))["entries"].items():
            if "proper" in (e.get("type"), e.get("subtype")) or str(e.get("morph") or "").startswith("Np"):
                eigen.add(t)
    im_urtext = collections.defaultdict(str)   # Vers → Wortlaut, mit dem wir die Eigennamen des Urtexts wiedergeben
    for p in (ROOT / "data/alignments").glob("ALIGN-*-DE-*.json"):
        for x in json.loads(p.read_text(encoding="utf-8"))["alignments"]:
            if x.get("target") and any(t in eigen for t in x["source_tokens"]):
                im_urtext[x["reference"]] += f" {x['target']} "
    wort = lambda n: rf"(?<![\wäöü-])(?:{n})(?:s|’)?(?![\wäöüß-])"
    muster = re.compile(wort("|".join(sorted(map(re.escape, namen - set(STAMMVAETER)), key=len, reverse=True))))
    stamm = re.compile(rf"(?:Sohn|Sohnes|Erstgeborene\w*|Gebeine|Vorfahren) ({'|'.join(STAMMVAETER)})(?:s|’)?(?![\wäöüß-])|({'|'.join(STAMMVAETER)})(?:s|’)?, (?:der|des|dem|den) Sohn(?:es)? (?:Jakobs|Israels|Josefs)")
    nenner = lambda x: next((n for n in namen if x == n or x in (f"{n}s", f"{n}’")), x)
    aus = []
    for p in sorted((ROOT / "data/translations").glob("TRANS-*-DE-*WORKING.json")):
        for r, t in json.loads(p.read_text(encoding="utf-8")).get("text_by_reference", {}).items():
            for x in {nenner(m[0]) for m in muster.finditer(t)}:
                if x not in da[r] and not re.search(wort(re.escape(x)), im_urtext[r]):
                    aus.append((r, x, t))
            aus += [(r, n, t) for n in {m[1] or m[2] for m in stamm.finditer(t)} if n not in da[r]]
            if JAKOB.search(t) and r not in alle["jakob"]:
                aus.append((r, "Jakob", t))
    return sorted(aus, key=lambda x: (lage(x[0]), x[1]))


def erklaert():
    """{(Kennung, Zeichen): [(Stellen, Art, Grund)]}"""
    out = collections.defaultdict(list)
    for wo, f in zeilen("abweichungen.txt"):
        if f[0] in ("geteilt", "eingesetzt"):
            continue
        pid, zeichen, stellen, art, warum = f
        assert zeichen in ("+", "-") and art in ARTEN and warum, wo
        out[pid, zeichen].append((stellen.split(","), art, warum, wo))
    return out


def trifft(ref, muster):
    """«*», Buch, Kapitel, Vers oder Versbereich"""
    if "-" in muster:
        a, b = (tuple(map(int, x.split(".")[1:])) for x in muster.split("-"))
        return ref.split(".")[0] == muster.split(".")[0] and a <= tuple(map(int, ref.split(".")[1:])) <= b
    return muster == "*" or f"{ref}.".startswith(f"{muster}.")


lage = lambda r: (eigennamen_folge().index(r.split(".")[0]), *map(int, r.split(".")[1:]))


@functools.lru_cache(None)
def eigennamen_folge():
    return [b["code"] for b in json.loads((ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))["books"]]


def pruefe():
    """(Fehler, {Art: [(Kennung, Zeichen, Verse, Grund)]})"""
    aus, fehler = vergleich()
    zeile, benutzt, offen, klar = erklaert(), set(), collections.defaultdict(list), collections.defaultdict(list)
    for pid, zeichen, ref in aus:
        t = next(((art, warum, wo, m) for st, art, warum, wo in zeile.get((pid, zeichen), []) for m in st if trifft(ref, m)), None)
        if t:
            benutzt.add((t[2], t[3]))
            klar[t[0]].append((pid, zeichen, ref, t[1]))
        else:
            offen[pid, zeichen].append(ref)
    for (pid, zeichen), L in sorted(offen.items()):
        L.sort(key=lage)
        was = "steht bei uns, aber nicht in TIPNR" if zeichen == "+" else "steht in TIPNR, aber nicht bei uns"
        fehler.append(f"{pid} {zeichen} {was}: {' '.join(L[:24])}{f' … ({len(L)})' if len(L) > 24 else ''}")
    fehler += [f"{wo}: {m} trifft keine Abweichung mehr" for L in zeile.values() for st, _, _, wo in L for m in st if (wo, m) not in benutzt]
    ausnahme, traf = [(n, m, wo) for wo, f in zeilen("abweichungen.txt") if f[0] == "eingesetzt" for n in [f[1]] for m in f[2].split(",")], set()
    for r, n, t in eingesetzt():
        x = {a for a in ausnahme if a[0] == n and trifft(r, a[1])}
        traf |= x
        if not x:
            i = t.find(n)
            fehler.append(f"{r}: {n} steht in unserem Text, ist dort aber niemandem zugeordnet: … {t[max(0, i - 50):i + 50]} …")
    for r, pid, ort in ortsnamen():
        fehler.append(f"{r}: {pid} steht dort, gemeint ist der Ort «{ort}»; «!{r}» beim Menschen")
    fehler += [f"{wo}: eingesetzt {n} {m} trifft nichts mehr" for n, m, wo in ausnahme if (n, m, wo) not in traf]
    return fehler, klar


def main(argv):
    if argv and argv[0] != "--alle":
        P, _ = welt()
        name, alle = verse_eigen()
        for pid in argv:
            uids = zuordnung()[0].get(pid, [])
            print(pid, P[pid]["n"], uids)
            print("  eigene Namensverse:", *sorted(name[pid], key=lage))
            print("  eigene weitere:", *sorted(alle[pid] - name[pid], key=lage))
            for u in uids:
                for n in register()["persons"].get(u, {}).get("names", []):
                    print("  TIPNR", u, n["kind"], n["strong"], *n["refs"][:60])
        return
    fehler, klar = pruefe()
    if argv:
        for art, L in klar.items():
            print(f"\n{ARTEN[art]}: {len({x[0] for x in L})} Menschen, {len(L)} Verse")
            z = collections.defaultdict(list)
            for pid, zeichen, ref, warum in L:
                z[pid, zeichen, warum].append(ref)
            for (pid, zeichen, warum), R in sorted(z.items()):
                R.sort(key=lage)
                print(f"  {pid} {zeichen} {' '.join(R[:6])}{' …' if len(R) > 6 else ''}: {warum}")
    if fehler:
        print(*fehler, sep="\n")
        sys.exit(f"FEHLER: {len(fehler)}")
    print(f"PASS: {len(zuordnung()[0])} Menschen mit TIPNR abgeglichen; erklärte Abweichungen: " + ", ".join(f"{len({x[0] for x in L})} {art}" for art, L in sorted(klar.items())))


if __name__ == "__main__":
    main(sys.argv[1:])
