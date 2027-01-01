#!/usr/bin/env python3
"""Die übrigen namentlich genannten Menschen der Bibel: schreibt data/name-registers/NAMEREG-MENSCHEN.json.

    python3 scripts/authoring/menschen.py            Liste neu erzeugen
    python3 scripts/authoring/menschen.py --check    nur prüfen: Liste aktuell, jeder Name am Ort, Verwandtschaft stimmig
    python3 scripts/authoring/menschen.py --zeige N  Einträge mit diesem Namen oder dieser Kennung

Wer handelt oder spricht, hat einen eigenen Eintrag in data/figures/ oder app/lesefluss/welt/personen.txt. Hier stehen alle anderen, die die Bibel
mit Namen nennt, meist ein einziges Mal in einer Liste (docs/DATENMODELL.md, «Alle namentlich genannten Menschen»). Kein Text ist von Hand
geschrieben; er entsteht nach festen Regeln aus
    data/name-registers/NAMEREG-STEP-TIPNR.json   wer wo genannt und mit wem verwandt ist (STEPBible, CC BY 4.0)
    data/alignments/, data/translations/          wie der Name in unserer Übersetzung heisst, über die Wortzuordnung
    menschen_daten/tipnr.txt                      wer davon schon einen Eintrag hat
    menschen_daten/stellen.txt                    was eine Stelle über die Genannten sagt, und die Zeit, die sie belegt
    menschen_daten/berichtigt.txt                 was an TIPNR nicht stimmt oder nicht belegt ist
Die Verwandtschaft ist zweimal bestimmt: aus TIPNR und aus der Wortfolge des hebräischen Textes («X, Sohn von Y», «Söhne von Y: …»).
"""
import collections
import itertools
import difflib
import functools
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/authoring")]
import namensabgleich as ab  # noqa: E402

ZIEL = ROOT / "data/name-registers/NAMEREG-MENSCHEN.json"
DATUM = "2027-01-01"
lage, grund = ab.lage, ab.grund
ARTIKEL = re.compile(r"^(?:(?:für|über|wie|zu|vo|bi|mit|gäge|gege|under|nach|vor|uf|i|a|an|in|und|au|o|us|näbed|hinder|dur|ohni|wäge|ab|um|zum|zur|"
                     r"vom|am|im|bim|vum|em|de|d|s|di|en|e|der|dem|em)\s+)+", re.I)
NAME = re.compile(r"[A-ZÄÖÜ][\wäöüëïÄÖÜ]*(?:-[A-ZÄÖÜ][\wäöüëï]*)*")
# Wörter, die in einer Namensliste zwischen zwei Namen stehen können, ohne dass die Liste endet: und, die, Zahlen, «der Erstgeborene», «sein Sohn»
IN_LISTE = set("H9002 H9009 H0853 H1060 H9023 H8145 H7992 H7243 H2549 H8345 H7637 H8066 H8671 H6224 H1961 H9001 H9028 H7223 H9005 H0259 H8147 H7969 "
               "H0702 H2568 H8337 H7651 H8083 H8672 H6235 H6242 H0505 H3967 H3605 H1931 H3205 H1121 H1323 H9016 H9015 H9014".split())


def _json(p):
    return json.loads(p.read_text(encoding="utf-8"))


def verse_von(feld):
    """«GEN.4.17-GEN.4.24,LUK.3» → Muster mit (Buch, von, bis)"""
    for x in feld.split(","):
        a, _, z = x.partition("-")
        t = lambda r: tuple(map(int, r.split(".")[1:]))
        von, bis = t(a), t(z or a)
        yield a.split(".")[0], von, bis if len(bis) > 1 else (*bis, *(999,) * (2 - len(bis)))


def trifft(ref, feld):
    b, (c, v) = ref.split(".")[0], map(int, ref.split(".")[1:])
    return any(b == q and (von or (0,)) <= (c, v) <= (bis if bis[0] != 999 else (999, 999)) for q, von, bis in verse_von(feld))


class Daten:
    """Alles Gelesene; die Verse sind auf die begrenzt, in denen jemand genannt ist."""

    def __init__(self):
        self.P, self.Z = ab.welt()
        self.reg = ab.register()
        self.zu, _ = ab.zuordnung()
        self.eigen = collections.defaultdict(list)   # Kennung in TIPNR → unsere Menschen
        for pid, L in self.zu.items():
            for u in L:
                self.eigen[u].append(pid)
        self.regel = collections.defaultdict(dict)
        self.neu, self.vielleicht, self.zusatz, self.kein, self.zwei = {}, collections.defaultdict(list), {}, {}, set()
        arten = {"aus": 2, "nicht": 3, "auch": 2, "name": 2, "neu": 5, "vater": 2, "mutter": 2, "partner": 2, "geschwister": 2, "kind": 2, "geschlecht": 2, "volk": 2, "gewiss": 1, "vielleicht": 2, "zwei": 2, "rolle": 3, "erschlossen": 2, "zitat": 1, "ort": 1, "zusatz": 3, "kein": 1}
        for wo, f in ab.zeilen("berichtigt.txt"):
            art, u, *rest = f
            assert art in arten and len(f) > arten[art], f"{wo}: {f}"
            if art == "neu":
                assert u not in self.neu, f"{wo}: {u} doppelt"
                self.neu[u] = {"name": rest[0], "gender": rest[1], "refs": rest[2].split(",")}
            elif art == "vielleicht":
                self.vielleicht[u].append((rest[0], rest[1] if len(rest) > 1 else ""))
            elif art == "zwei":
                self.zwei.add(frozenset((u, rest[0])))
            elif art == "zusatz":
                self.zusatz[u] = rest[:2]
            elif art == "kein":
                for x in u.split(","):
                    assert (k := (*x.split("@"), "")[:2]) not in self.kein, f"{wo}: {x} doppelt"
                    self.kein[k] = wo
            else:
                assert u not in self.regel[art], f"{wo}: {art} {u} doppelt"
                self.regel[art][u] = rest
        self.ortsnamen = {"Nebo"}   # Überschriften in den Listen der Heimkehrer, die einen Ort nennen
        self.stellen = []
        for wo, f in ab.zeilen("stellen.txt"):
            assert len(f) == 5 and f[1] in ("kopf", "alle", "haupt"), f"{wo}: {f}"
            self.stellen.append(f)
        da = set(self.eigen)
        self.uids = [u for u, e in self.reg["persons"].items() if u not in da and u not in self.regel["aus"] and any(n["kind"] != "unnamed" for n in e["names"])]
        fehlt = [u for d in self.regel.values() for u in d if u not in self.reg["persons"] and u not in self.neu]
        assert not fehlt, f"berichtigt.txt: unbekannt {fehlt}"
        alle = {r for e in (*self.reg["persons"].values(), *self.reg["groups"].values()) for n in e["names"] for r in n["refs"]} | {r for e in self.neu.values() for r in e["refs"]}
        self.text, self.wort = {"de": {}, "gsw": {}}, collections.defaultdict(list)
        buecher = {r.split(".")[0] for r in alle}
        kapitel = {tuple(r.split(".")[:2]) for r in alle}
        for p in sorted((ROOT / "data/translations").glob("TRANS-*-WORKING.json")):
            t = p.stem.split("-")
            s = {"DE": "de", "GSW": "gsw"}.get(t[5] if len(t) > 5 else "")
            if s and t[1] in buecher:
                self.text[s].update(_json(p).get("text_by_reference", {}))
        kennung = {}
        for b in buecher:
            for p in (ROOT / "data/tagged-alignments").glob(f"TALIGN-*-{b}.json"):
                d = _json(p)
                for t, k in (d.get("dstrong") or {}).items():
                    kennung[t] = k.rstrip("\\")
                for t, e in (d.get("entries") or {}).items():
                    if isinstance(e, dict) and e.get("dstrong"):
                        kennung.setdefault(t, e["dstrong"].rstrip("\\"))
        self.nr_namen = {x for e in (*self.reg["persons"].values(), *self.reg["groups"].values()) for n in e["names"] for x in (*map(grund, n["strong"]), *n["base"])}
        self.eigenname = set()   # Wörter, die nach MACULA Eigennamen sind
        for p in (ROOT / "data/annotations").glob("MACULA-*.json"):
            for t, e in _json(p)["entries"].items():
                if "proper" in (e.get("type"), e.get("subtype")) or str(e.get("morph") or "").startswith("Np"):
                    self.eigenname.add(t)
                if "SBLGNT" in p.stem and (m := re.match(r"\d+", str(e.get("strong") or ""))):
                    kennung.setdefault(t, f"G{int(m[0]):04d}")
        for p in sorted((ROOT / "data/tokens").glob("*.json")):
            d = _json(p)
            for t in d.get("tokens", []):
                if t["id"] in kennung and t["reference"] not in self.wort or t["id"] in kennung:
                    if tuple(t["reference"].split(".")[:2]) in kapitel:
                        self.wort[t["reference"]].append((t["position"], t["id"], kennung[t["id"]]))
        for L in self.wort.values():
            L.sort()
        brauchen = {i for r in alle for _, i, _ in self.wort.get(r, [])}
        self.ziel = collections.defaultdict(dict)   # Wort → {de: Wortlaut, gsw: Wortlaut}
        for p in (ROOT / "data/alignments").glob("ALIGN-*.json"):
            s = {"DE": "de", "GSW": "gsw"}.get(p.stem.split("-")[5] if len(p.stem.split("-")) > 5 else "")
            if s and p.stem.split("-")[1] in buecher and (p.stem.split("-")[1], str(int(p.stem.split("-")[2]))) in kapitel:
                for x in _json(p)["alignments"]:
                    for t in x["source_tokens"]:
                        if t in brauchen:
                            self.ziel[t][s] = x["target"] or ""

    def zeile(self, ref):
        return next((i for i, f in enumerate(self.stellen) if trifft(ref, f[0])), None)


def genannt(D, u):
    """Verse, in denen der Mensch nach TIPNR mit Namen steht, ohne die berichtigten; nur wo unser Urtext den Namen hat oder der Name von Hand steht"""
    if u in D.neu:
        return sorted(D.neu[u]["refs"], key=lage)
    hand = {r for x in D.regel["name"].get(u, [""])[0].split(";") if x for r in x.split("=")[1].split(",")}
    weg = D.regel["nicht"].get(u)
    return sorted({r for r in ab.verse_tipnr(u) | hand | set(D.regel["auch"].get(u, [""])[0].split(",")) - {""} if not weg or not any(trifft(r, x) for x in weg[0].split(","))}, key=lage)


def nummern(D, u):
    return {x for n in D.reg["persons"][u]["names"] for x in ({grund(k) for k in n["strong"]} | set(n["base"]))}


def namen(D, u, refs):
    """[(Name, Stellen, still)] in der Schreibweise unserer Übersetzung, der häufigste zuerst; aus der Wortzuordnung, geprüft am hochdeutschen Vers"""
    if u in D.neu and u not in D.regel["name"]:
        return [(D.neu[u]["name"], refs, False)]
    if u in D.regel["name"]:
        return [(x.split("=")[0].lstrip("~"), x.split("=")[1].split(","), x[0] == "~") for x in D.regel["name"][u][0].split(";")]
    formen, nr = collections.defaultdict(list), nummern(D, u)
    genau = {k for n in D.reg["persons"][u]["names"] for k in n["strong"]}
    for r in refs:
        da = [(k, D.ziel[t].get("gsw", "")) for _, t, k in D.wort.get(r, []) if grund(k) in nr]
        for k, g in [x for x in da if x[0] in genau] or da:
            n = ARTIKEL.sub("", g).strip(" «»")
            if NAME.fullmatch(n) and im_vers(D, n, r) and r not in formen[n]:
                formen[n].append(r)
    kurz = {n: L for n, L in formen.items() if L and not (len(formen) > 1 and re.search(r"iter$", n))}
    return [(n, L, False) for n, L in sorted(kurz.items(), key=lambda x: (-len(x[1]), lage(x[1][0])))]


def im_vers(D, name, ref, s="de"):
    return re.search(rf"(?<![\wäöü]){re.escape(name)}(?:s|es|’|')?(?![\wäöüß])", D.text[s].get(ref, "")) is not None


# --- Wortfolge im hebräischen Text ---------------------------------------------------------------------------------------------------------------

def wortfolge(D, wer):
    """({Kind: {Vater oder Mutter: [Stelle]}}, {(Mensch, Stelle): Rolle}) aus dem hebräischen Text. Rolle: «ahne» steht in «X, Sohn von Y» auf der Seite
    von Y, «sippe» in «die Söhne von Y», sonst «kopf»."""
    eltern, rolle = collections.defaultdict(lambda: collections.defaultdict(list)), {}
    direkt = collections.defaultdict(set)   # «X, Sohn von Y» und «dessen Sohn X»: der Text nennt den einen Vater

    def merke(k, v, r, unmittelbar=False):
        if k != v:
            eltern[k][v].append(r)
            if unmittelbar:
                direkt[k].add((v, r))

    def setze(u, r, was):
        if rolle.get((u, r)) != "kopf":   # wer irgendwo im Vers selbst genannt ist, bleibt es
            rolle[u, r] = was
    liste, letzter = (None, None), ("", 0, None)   # letzter: der Name am Schluss des Verses davor
    for r in sorted(D.wort, key=lage):
        b, c, v = r.split(".")
        if b not in AT:
            for _, _, k in D.wort[r]:
                for u in wer(r, k)[:1]:
                    setze(u, r, "kopf")
            continue
        L, namen_, zeugt, subjekt = [k for _, _, k in D.wort[r]], [], False, None
        L = [k for i, k in enumerate(L) if not i or k != L[i - 1] or grund(k) not in D.nr_namen]   # Pahat-Moab und Kol-Hose sind zwei Wörter, aber ein Name
        weiter = D.text["de"].get(r, "").startswith(("des Sohnes", "dessen Sohn")) and letzter[:2] == (f"{b}.{c}", int(v) - 1)
        if weiter and letzter[2]:   # der Stammbaum läuft über die Versgrenze: «… des Sohnes Schimis, | des Sohnes Jahats»
            namen_.append((-1, letzter[2]))
        vater = liste[0] if liste[1] == (b, c) else None
        i = 0
        while i < len(L):
            k = L[i]
            u = wer(r, k)
            if len(u) > 1:   # Gleichnamige im selben Vers, die die Kennung nicht trennt: der Reihe nach
                schon = {x for _, x in namen_}
                u = [x for x in u if x not in schon][:1] or u[:1]
            if u:
                namen_.append((i, u[0]))
                setze(u[0], r, "kopf")
                if zeugt and subjekt and subjekt != u[0]:
                    merke(u[0], subjekt, r)
                elif vater:
                    merke(u[0], vater, r)
                i += 1
                continue
            if grund(k) in ("H1121", "H1323"):
                j = i + 1
                if j < len(L) and L[j] == "H9023":   # «sein Sohn»: der Name davor ist Sohn des vorletzten; in Gedichten «Sohn des» vor dem Vater
                    y = wer(r, L[j + 1]) if j + 1 < len(L) else []
                    if y and not (namen_ and namen_[-1][0] == i - 1):
                        setze(y[0], r, "ahne")
                        namen_.append((j + 1, y[0]))
                        i = j + 2
                        continue
                    if len(namen_) >= 2 and namen_[-1][0] == i - 1:
                        if vater and vater != namen_[-2][1]:
                            eltern[namen_[-1][1]].pop(vater, None)
                        merke(namen_[-1][1], namen_[-2][1], r, True)
                        if amtsliste(D, r):   # «dessen Sohn Joram, dessen Sohn Sichri und dessen Sohn Schelomit»: das Amt hat nur der letzte
                            rolle[namen_[-2][1], r] = "ahne"
                    i += 2
                    continue
                while j < len(L) and L[j] in ("H9009", "H0853", "H0376G"):
                    j += 1
                y = wer(r, L[j]) if j < len(L) else []
                if len(y) > 1:
                    schon = {x for _, x in namen_}
                    y = [x for x in y if x not in schon][:1] or y[:1]
                if y:
                    if namen_ and namen_[-1][0] >= i - 1 and (i > 0 or weiter):
                        merke(namen_[-1][1], y[0], r, True)
                        setze(y[0], r, "ahne")
                    else:
                        vater, zeugt = y[0], False
                        setze(y[0], r, "sippe")
                    namen_.append((j, y[0]))
                    i = j + 1
                    continue
            if grund(k) == "H0251" and namen_ and namen_[-1][0] == i - 1 and i + 1 < len(L) and (y := wer(r, L[i + 1])):   # «Joël, der Bruder Natans»
                setze(y[0], r, "ahne")
                namen_.append((i + 1, y[0]))
                i += 2
                continue
            if grund(k) == "H3117" and i + 1 < len(L) and (y := wer(r, L[i + 1])):   # «in den Tagen Jojakims»
                setze(y[0], r, "zeit")
                namen_.append((i + 1, y[0]))
                i += 2
                continue
            if k == "H9005" and i + 1 < len(L) and (f := D.stellen[z] if (z := D.zeile(r)) is not None else None) and f[1] == "haupt" and (y := wer(r, L[i + 1])):
                setze(y[0], r, "sippe")   # «von Harim: Adna»: das Haupt ist Adna
                namen_.append((i + 1, y[0]))
                i += 2
                continue
            if k not in IN_LISTE and grund(k) not in IN_LISTE:
                vater = None
                zeugt = False
            if grund(k) == "H3205" and namen_:
                subjekt, zeugt, vater = namen_[-1][1], True, None
            i += 1
        liste = (vater, (b, c))
        letzter = (f"{b}.{c}", int(v), namen_[-1][1] if namen_ else None)
    return eltern, rolle, direkt


def amtsliste(D, r):
    """Liste von Amtsträgern oder Beteiligten mit belegter Zeit, kein Stammbaum"""
    i = D.zeile(r)
    return i is not None and D.stellen[i][1] == "kopf" and D.stellen[i][2][0] != "-"


AT = set("GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL".split())


def wer_ist(D, refs):
    """Funktion (Vers, Kennung) → Menschen mit diesem Namen dort, neue und solche mit eigenem Eintrag"""
    je = collections.defaultdict(list)
    for u, e in D.reg["persons"].items():
        if u in D.regel["aus"]:
            continue
        for n in e["names"]:
            genau, nr = set(n["strong"]), {grund(k) for k in n["strong"]} | set(n["base"])
            for r in n["refs"] + [x for x in D.regel["auch"].get(u, [""])[0].split(",") if x]:
                if u not in refs or r in refs[u]:
                    je[r].append((u, genau, nr))
    for u, e in D.neu.items():
        for r in e["refs"]:
            codes = {k for _, t, k in D.wort.get(r, []) if re.search(rf"(?<![\wäöü]){re.escape(e['name'])}(?![\wäöü])", ARTIKEL.sub("", D.ziel[t].get("gsw", "")))}
            zahl = sum(k in codes for _, _, k in D.wort.get(r, []))
            if zahl < 2:   # der Name steht einmal im Vers: er gilt dem eigenen Eintrag, nicht dem, mit dem TIPNR ihn zusammenlegt
                je[r] = [x for x in je[r] if not (x[1] & codes or x[2] & {grund(k) for k in codes})]
            je[r].append((u, codes, {grund(k) for k in codes}))

    @functools.lru_cache(None)
    def wer(r, k):
        L = [x for x in je.get(r, []) if k in x[1] or grund(k) in x[2]]
        return list(dict.fromkeys(x[0] for x in [x for x in L if k in x[1]] or L))
    return wer


# --- Sätze ---------------------------------------------------------------------------------------------------------------------------------------

# Andere Namen, auch wenn sie ähnlich klingen: kein «auch … geschrieben»
ANDERE = {frozenset(x.split("/")) for x in "Ebjasaf/Asaf Masch/Meschech Elischua/Elischama Zohar/Serach Usiël/Asarel Schebanja/Schechanja Elihu/Eliab Meremot/Merajot Iddo/Adaja "
          "Schaul/Joël Usija/Asarja Muppim/Schefufam Haroë/Reaja Jora/Harif Schemaja/Schammua Joses/Josef Maoch/Maacha".split()}


def aehnlich(a, b):
    """Zwei Schreibweisen eines Namens oder zwei Namen? Verglichen werden die Mitlaute und der ganze Name."""
    k = lambda x: re.sub(r"(.)\1+", r"\1", re.sub(r"[aeiouyäöüëïjh' -]", "", x.lower().replace("sch", "S").replace("ch", "K").replace("z", "s").replace("f", "p").replace("g", "k")))
    gleich = lambda x, y: difflib.SequenceMatcher(None, x, y).ratio()
    return frozenset((a, b)) not in ANDERE and gleich(k(a), k(b)) >= 0.75 and gleich(a.lower(), b.lower()) >= 0.5


reihe = lambda L, und: L[0] if len(L) == 1 else f"{', '.join(L[:-1])} {und} {L[-1]}"
marken = lambda L: ", ".join(f"[[{r}]]" for r in L)
gross = lambda s: s[0].upper() + s[1:]
klein = lambda s: s[0].lower() + s[1:]


def mit_von(name, g, s):
    return f"von {name}" if s == "de" else f"{'vo de' if g == 'w' else 'vom'} {name}"


def rufname(x, e, D):
    """Name eines Verwandten, wie er dort steht, wo e genannt ist: Elihoref ist Sohn von Schischa, der sonst Seraja heisst"""
    n = kurzname(x["name"])
    for R in (e["refs"], [p[1] for p in [nahe(e["refs"], set(x["_alle"]))] if p]):   # sonst der Nachbarvers
        if x_ := next((y for y in (n, *(o["name"] for o in x.get("other", []))) if any(im_vers(D, y, r) for r in R)), None):
            return x_
    return n


def nebenfrau(e, D):
    n = re.escape(e["name"])
    return any(re.search(rf"Nebenfrau[^.;]{{0,40}}(?<![\wäöü]){n}(?![\wäöü])|(?<![\wäöü]){n}[^.;]{{0,25}}Nebenfrau", D.text["de"].get(r, "")) for r in e["refs"])


def sagt_vater(D, e, n):
    """Steht im Vers selbst «X, der Sohn von N» oder «dessen Sohn X» neben N? Offen ist dann höchstens, welcher N gemeint ist."""
    ich = "|".join(re.escape(x) for x in (e["name"], *(o["name"] for o in e["other"])))
    return any(re.search(rf"(?<![\wäöü])(?:{ich})(?:s|es|’)?, (?:der|dem|den|des|die) (?:Sohn|Sohne?s|Tochter) (?:von |des )?{re.escape(n)}|(?<![\wäöü]){re.escape(n)}[^.;]{{0,60}}(?:dessen|sein|seinem|seinen) Sohn (?:{ich})(?![\wäöü])",
                         D.text["de"].get(r, "")) for r in e["refs"])


def erstgeboren(D, e):
    """«Mescha, sein Erstgeborener», «der Erstgeborene war Johanan», «Joschija zeugte seinen Erstgeborenen Jechonja»"""
    n = re.escape(e["name"])
    return any(re.search(rf"(?<![\wäöü]){n}, (?:sein|der|ihr) Erstgeborene[r]?(?! [A-ZÄÖÜ])|(?<!des )[Ee]rstgeborene[rn]? (?:war )?{n}(?![\wäöü])", D.text["de"].get(r, "")) for r in e["refs"] if e["_rollen"].get(r) == "kopf")


def verwandt(e, D, K, s, teile=False):
    """Der Satz zur Familie ohne Punkt, oder ''. Mit `teile` auch das Zweite: «Vater von Josua, Sohn von Elischama»"""
    w, wert = e["gender"] == "w", lambda i: (rufname(K[i], e, D), K[i]["gender"])
    und = "und"
    wohl = {"de": "Wahrscheinlich ", "gsw": "Wahrschinlich "}[s]
    eltern = [x for x in (e["father"], e["mother"]) if x]
    if len(eltern) == 2:   # «Judas Frau» hat keinen Namen: dann genügt der Vater
        eltern = [x for x in eltern if " " not in kurzname(K[x[0]]["name"])] or eltern[:1]

    def satz(t, L):
        return t if all(x for _, x in L) else wohl + t

    def von_partnern():
        was = ({"de": "Nebenfrau", "gsw": "Näbefrau"}[s] if nebenfrau(e, D) else "Frau") if w else {"de": "Mann", "gsw": "Maa"}[s]
        return satz(f"{was} " + reihe([mit_von(*wert(i), s) for i, _ in e["partners"]], und), e["partners"])

    def von_eltern():
        erst = "" if w or not e["gender"] or not erstgeboren(D, e) else {"de": "Erstgeborener ", "gsw": "Erschtgeborene "}[s]
        gewiss = [(i, x or sagt_vater(D, e, wert(i)[0])) for i, x in eltern]
        if len(gewiss) == 2 and bool(gewiss[0][1]) != bool(gewiss[1][1]):   # «Sohn von Kaleb, wahrscheinlich von Asuba»
            a, b = sorted(gewiss, key=lambda x: not x[1])
            return f"{erst}{'Tochter' if w else 'Sohn' if e['gender'] else 'Kind' if s == 'de' else 'Chind'} {mit_von(*wert(a[0]), s)}, {klein(wohl)}{mit_von(*wert(b[0]), s)}"
        return satz(f"{erst}{'Tochter' if w else 'Sohn' if e['gender'] else 'Kind' if s == 'de' else 'Chind'} " + reihe([mit_von(*wert(i), s) for i, _ in eltern], und), [(i, x or sagt_vater(D, e, wert(i)[0])) for i, x in eltern])

    def von_kindern(kinder):
        rang = lambda i: next((n for n, r in enumerate(e["refs"]) if r in K[i]["_alle"]), 99)   # zuerst, wer in seinem ersten Vers steht: Hur, Vater von Uri
        kinder = sorted(kinder, key=lambda x: rang(x[0]))
        offen = [x for x in kinder if not x[1]]
        if offen and len(offen) < len(kinder):   # nur was wahrscheinlich ist, heisst so
            return von_kindern([x for x in kinder if x[1]]) + {"de": ", wahrscheinlich auch ", "gsw": ", wahrschinlich au "}[s] + reihe([mit_von(*wert(i), s) for i, _ in offen], und)
        L = [mit_von(*wert(i), s) for i, _ in kinder]
        if len(L) > 4:
            n = len(L) - 3
            zahl = {"de": "zwei drei vier fünf sechs sieben acht neun zehn elf zwölf", "gsw": "zwei drü vier föif sächs sibe acht nüün zäh elf zwölf"}[s].split()
            L = [*L[:3], f"{zahl[n - 2] if 2 <= n <= 12 else n} {'weiteren' if s == 'de' else 'wiitere'}"]
            L[3] = L[3] if s == "de" else "vo " + L[3]
        if s == "de":   # «Vater von A, B und C»
            L = ["von " + reihe([x.removeprefix("von ") for x in L], und)]
        return satz(f"{({'de': 'Mutter', 'gsw': 'Mueter'} if w else {'de': 'Vater', 'gsw': 'Vatter'} if e['gender'] else {'de': 'Vater oder Mutter', 'gsw': 'Vatter oder Mueter'})[s]} " + reihe(L, und), kinder)
    if eltern:
        bekannt = [x for x in e["children"] if "tipnr" not in K[x[0]]]   # Kinder mit eigenem Eintrag in der App: an ihnen kennt man ihn
        if bekannt and not any("tipnr" not in K[x] for x, _ in eltern):
            return von_kindern(bekannt) + (f", {von_eltern()}" if teile else "")
        ehe = e["partners"] and (w or any("tipnr" not in K[x] for x, _ in e["partners"]))
        teil = [von_eltern()]
        if teile and ehe:
            teil.append(von_partnern())
        if teile and e["children"] and (w or e["_rolle"] == "ahne" or 2 * sum(x == "ahne" for x in e["_rollen"].values()) > len(e["refs"])):
            teil.append(von_kindern(e["children"]))
        return ", ".join(sorted(teil, key=lambda x: x.startswith(wohl)))   # was sicher ist, zuerst: «Nebenfrau von Elifas, wahrscheinlich Tochter von Seir»
    if e["partners"] and (w or not e["children"]):
        return von_partnern() + (f", {von_kindern(e['children'])}" if teile and e["children"] else "")
    if e["children"]:
        return von_kindern(e["children"])
    if e["siblings"]:
        return f"{({'de': 'Schwester', 'gsw': 'Schwöschter'} if w else {'de': 'Bruder', 'gsw': 'Brüeder'})[s]} " + reihe([mit_von(*wert(i), s) for i, _ in e["siblings"][:3]], und)
    return ""


kurzname = lambda n: re.split(r",| in | aus | \(", n)[0]
STAEMME = re.compile(r"(?<![\wäöü])((?:halben Stamm )?(?:Ruben|Simeon|Levi|Juda|Issachar|Sebulon|Efraim|Manasse|Benjamin|Dan|Ascher|Gad|Naftali))(?:s|es|’|iter)?(?![\wäöüß])")


def stamm(D, e, ref):
    """Der Stamm, für den er in diesem Vers steht: der letzte, den der Vers vor seinem Namen nennt"""
    t = D.text["de"].get(ref, "")
    i = re.search(rf"(?<![\wäöü]){re.escape(e['name'])}", t)
    L = STAEMME.findall(t[:i.start()] if i else t) or STAEMME.findall(t)
    return L[-1] if L else ""


def sippenname(D, ref, n):
    """Steht im hochdeutschen Vers «Nachkommen von X» (eine Sippe) und nicht «Nachkommen Xs» (der Ahne)?"""
    return re.search(rf"Nachkommen von (?:den Nachkommen von )?{re.escape(n)}(?![\wäöü])", D.text["de"].get(ref, "")) is not None


def sippe(D, e, ref, s):
    """«, aus der Sippe Harim» oder «, bei den Leviten»: die Überschrift, unter der er in der Liste steht («Und die Nachkommen von Harim: Eliëser, …»)"""
    b, c, v = ref.split(".")
    muster = {"de": r"Nachkommen (?:von (?:den Nachkommen von )?|(?=des ))?((?:des )?[A-ZÄÖÜ][\w-]+)(?:, des Sohnes [^:]+)?: |von den (Leviten|Sängern|Torhütern): |(Brüdern): ",
              "gsw": r"Nachkomme (?:vo de Nachkomme )?vom? ([A-ZÄÖÜ][\w-]+)(?:, em Sohn vom [^:]+)?: |vo de (Levite|Sänger|Torhüeter): |(Brüeder): "}[s]
    for w in range(int(v), 0, -1):
        t = D.text[s].get(f"{b}.{c}.{w}", "")
        if w == int(v):
            t = t[:m.start()] if (m := re.search(rf"(?<![\wäöü]){re.escape(e['name'])}(?![\wäöü])", t)) else t
        L = list(re.finditer(muster, t))
        if L:
            n, stand, _ = L[-1].groups()
            if stand:
                return {"de": f", einer der {stand[:-1] if stand != 'Leviten' else stand}", "gsw": f", eine vo de {stand}"}[s]
            if n and {"de": " von " not in L[-1][0], "gsw": not sippenname(D, f"{b}.{c}.{w}", n)}[s]:   # «Nachkommen Davids»: der Ahne selbst
                return {"de": f", von den Nachkommen {n}", "gsw": f", vo de Nachkomme vom {n}"}[s]
            if n in D.ortsnamen:   # «von den Nachkommen von Nebo»: Nebo ist ein Ort
                return {"de": f", von den Nachkommen von {n}", "gsw": f", vo de Nachkomme vo {n}"}[s]
            return {"de": f", aus der Sippe {n}", "gsw": f", us de Sippe {n}"}[s] if n else ""
        if D.zeile(f"{b}.{c}.{w}") != D.zeile(ref):
            return ""
    return ""


def weitere(D, e, s):
    """«Auch im Stammbaum Levis ([[…]]) und in der Liste …»: jede weitere Liste, in der er selbst steht, damit der Text keine Stelle verschweigt"""
    schon, aus = {D.stellen[e["_zeile"]][3]} if e["_zeile"] is not None else set(), []
    je = {}
    for r in e["refs"]:
        i = D.zeile(r)
        if i is None or r in e["_volk"] or e["_rollen"].get(r, "kopf") != "kopf" or r in e["_gesagt"]:
            continue
        t = teil_liste(D.stellen[i][3])
        if re.split(", (?:bei|unter) den ", t)[0] in {re.split(", (?:bei|unter) den ", teil_liste(x))[0] for x in schon}:
            continue
        if re.match(r"(In der Liste|Im Stammbaum|Beim Wiederaufbau|Bei der (Zählung|Einweihung|Verteilung)|Im Tempel in Jerusalem|Im Umzug|Beim Bussgebet|Torhüter)", t):
            je.setdefault(t, (i, []))[1].append(r)
    for i, R in list(je.values())[:3]:
        x = teil_liste(D.stellen[i][3 if s == "de" else 4])
        dort = next((o["name"] for o in e["other"] if R[0] in o["refs"] and not aehnlich(e["name"], o["name"])), "")
        aus.append(f"{x if x.startswith('Torh') else klein(x)} ([[{R[0]}]]{dort and {'de': ', dort als ', 'gsw': ', deet als '}[s] + dort})")
    if len(aus) > 1 and re.search(r", (?:die|der|denen|wo) ", aus[-2]):   # ein Nebensatz endet mit Komma: «der Leviten, die heimkehren ([[…]]), und in der Liste …»
        aus[-2] += ","
    sippe_ = [r for r in e["refs"] if e["_rollen"].get(r) == "sippe" and r not in e["_gesagt"] and r not in e["_volk"]]
    satz = {"de": "Auch ", "gsw": "Au "}[s] + reihe(aus, "und") + "." if aus else ""
    teile = []
    for feld, de, gsw in (("EZR.8.3-EZR.8.14", "kehren auch Männer mit Esra heim", "chömed au Manne mit em Esra hei"),
                          ("EZR.10.18-EZR.10.43", "stehen auch Männer in der Liste derer, die eine ausländische Frau geheiratet haben", "stönd au Manne i de Lischte vo dene, won en usländischi Frau ghüratet händ")):
        if R := [r for r in sippe_ if trifft(r, feld)]:
            teile.append(f"{de if s == 'de' else gsw} ({marken(R[:2])})")
    if teile:
        nur = e["_zeile"] is not None and "Sippe" in D.stellen[e["_zeile"]][3]   # vorher steht schon «Nach diesem Namen heisst eine Sippe»
        wer = {"de": "Aus dieser Sippe " if nur else "Aus der Sippe dieses Namens ", "gsw": "Us dere Sippe " if nur else "Us de Sippe mit däm Name "}[s]
        if e.get("_doppelt"):   # zwei Sippen heissen Elam: welche bei Esra gemeint ist, sagt der Text nicht
            wer = {"de": "Aus einer Sippe dieses Namens ", "gsw": "Us ere Sippe mit däm Name "}[s]
        satz += (" " if satz else "") + wer + {"de": "; aus ihr ", "gsw": "; us ire "}[s].join(teile) + "."
        if e.get("_doppelt"):
            satz += {"de": " Zwei Sippen heissen so; welche es ist, sagt der Text nicht.", "gsw": " Zwei Sippe heissed eso; weli s isch, seit de Text nöd."}[s]
    return satz


def teil_liste(t):
    """Nur die Liste: «Priester{sippe}, in der Liste der Männer, …» → «In der Liste der Männer, …»"""
    t = re.sub(r"[{].*?[}]", "", t).split(";")[0]
    m = re.match(r"[^,]+, ((?:in der Liste|i de Lischte|beim|bim) .*)", t)
    return gross(m[1]) if m else t


ERZAEHLT = re.compile(r"In der (?:Geschichte|Erzählung|Zeit)|Im (?:Krieg|Streit)|Bei (?:den Kriegen|der Verteilung|Abrahams|Davids)|In den Kämpfen|Unter den (?:Ratgebern|Weisen)|In der Vision")


def stelle_satz(e, D, s):
    """(Was die Stelle sagt, Verse); abgestuft danach, ob er dort selbst genannt ist oder nur als Vater, Vorfahr oder Sippe"""
    i, rolle = e["_zeile"], e["_rolle"]
    verse = [r for r in e["refs"] if D.zeile(r) == i and r not in e["_volk"]]
    fremd = {r for o in e["other"] if not aehnlich(e["name"], o["name"]) for r in o["refs"]}
    verse = ([r for r in verse if r not in fremd] or verse)[:2] if rolle == "sippe" else verse[:2]
    if i is None:
        return "", []
    f = D.stellen[i]
    text = f[3 if s == "de" else 4]
    if e["gender"] == "w":   # «Hodesch … seine Söhne, Oberhäupter»: das gilt den Söhnen
        text = re.sub(r", (?:unter den|under de) Oberhäupter.*", "", text)
    if text == "-":   # die Zeile belegt nur die Zeit
        return "", []
    if "{stamm}" in text:
        x = stamm(D, e, verse[0]) if rolle == "kopf" else ""
        text = text.replace("{stamm}", x and {"de": f", für den {x if 'halben' in x else 'Stamm ' + x}", "gsw": f", für de {x.replace('halben', 'halb') if 'halben' in x else 'Stamm ' + x}"}[s])
    if "{sippe}" in text:
        x = sippe(D, e, verse[0], s) if rolle == "kopf" else ""
        text = f"{gross(x[2:])}, {klein(text[7:])}" if x and text[0] == "{" else text.replace("{sippe}", x and " " + x[2:])
    if "{haus}" in text:   # «von Esra: Meschullam»: er ist das Oberhaupt der Sippe Esra
        x = re.search({"de": rf"[vV]on ([\wäöüëï-]+): {re.escape(e['name'])}", "gsw": rf"[vV]om ([\wäöüëï-]+): (?:de )?{re.escape(e['name'])}"}[s], D.text[s].get(verse[0], ""))
        text = text.replace("{haus}", x and {"de": f", für die Sippe {x[1]}", "gsw": f", für d Sippe {x[1]}"}[s] or "")
    if dazu := re.findall(r"[{][+]([A-Z0-9.]+)[}]", text):   # die Stelle, an der es steht, neben der Liste der Namen
        verse, text = sorted({*verse[:1], *dazu}, key=lage), re.sub(r"[{][+][A-Z0-9.]+[}]", "", text)
    if rolle == "ahne" and f[1] == "alle" and ERZAEHLT.match(f[3]):   # «Genannt in der Geschichte von …»: er tritt dort nicht auf
        return {"de": "Genannt ", "gsw": "Gnännt "}[s] + klein(text), verse
    if f[1] == "alle" or rolle == "kopf":
        return text, verse
    text = teil_liste(text)
    in_liste = text.startswith(("In der Liste", "I de Lischte"))
    if rolle == "zeit":
        return {"de": "Nach ihm ist die Zeit angegeben", "gsw": "Nach ihm isch d Ziit aaggä"}[s] + (", " + klein(text) if in_liste else ""), verse
    if rolle == "sippe":
        n = re.escape(e["name"])
        if f[1] != "haupt" and re.search(rf"(Söhne|Söhnen|Sohn|Töchter) (von |des )?{n}", D.text["de"].get(verse[0], "")):   # «die Söhne Haschems»: Söhne, keine Sippe
            return ({"de": "Seine Söhne stehen ", "gsw": "Sini Söhn stönd "}[s] + klein(text), verse) if in_liste else ("", verse)
        return {"de": "Nach diesem Namen heisst eine Sippe", "gsw": "Nach däm Name heisst e Sippe"}[s] + (" " + klein(text) if in_liste else ""), verse
    elif e["children"] or e["partners"]:   # «Vater von …» steht schon davor
        return ({"de": "Genannt", "gsw": "Gnännt"}[s] + " " + klein(text), verse) if in_liste else ("", verse)
    else:
        t = {"de": "Als Vater oder Vorfahr genannt", "gsw": "Als Vatter oder Vorfahr gnännt"}[s]
    return f"{t}{', ' + klein(text) if in_liste else ''}", verse


def wendung(D, e, s):
    """Was der Vers gleich nach dem Namen über ihn sagt: «der Anatotiter», «der Vorsteher des halben Bezirks Jerusalem». Nur im ersten Fall und wenn der
    ganze Ausdruck ihm gilt; Verwandtschaft steht schon davor."""
    WORT = r"(?:[a-zäöü]+e )?[A-ZÄÖÜ][^\s,.;:«»]*(?: [^,.;:«»]+)?"
    verwandte = re.compile(r"(Vater|Vatter|Sohn|Söhne|Bruder|Brüeder|Schwester|Schwöschter|Tochter|Frau|Mutter|Mueter|Mann|Maa|Erstgeborene|Erschtgeboreni)\b")
    als_vater = re.compile(r"(?:Söhnen?|Sohn|Sohne?s|Tochter|Töchter|Enkelin) (?:von |des )?$")   # «Schallum, der Sohn von Hallohesch, der Vorsteher»: Schallum
    for r in e["refs"]:
        n = re.escape(next((o["name"] for o in e["other"] if r in o["refs"] and not o.get("still")), e["name"]))
        t, g = D.text["de"].get(r, ""), D.text["gsw"].get(r, "")
        if len(re.findall(rf"(?<![\wäöü]){n}", t)) != 1:   # zwei Gleichnamige im Vers
            continue
        m = re.search(rf"(?<![\wäöü]){n}(?:, der Sohn [^,.;:]+)?, der ({WORT})(?=[,.;:])", t)
        if (a := re.search(rf"(?<![\wäöü]){n}(?:, der Sohn [^,.;:]+,)? war ((?:der )?(?:[A-ZÄÖÜ]\w+)(?: und [A-ZÄÖÜ]\w+ des \w+)?)(?=[.;])", t)) and not verwandte.match(a[1].split(" ")[-1]):
            h = re.search(rf"(?<![\wäöü]){n}(?:, de Sohn [^,.;:]+,)? isch ((?:de )?[^,.;:]+?)(?: gsii)?(?=[.;])", g)
            if h:
                return (a[1] if s == "de" else h[1]), r
        x = m[1] if m else (m := re.search(rf"(?<![\wäöü]){n}(?:, (?:dem|den) ([A-ZÄÖÜ]\w*iter)|(?:s|es|’), des ([A-ZÄÖÜ]\w*iter)s)(?=[,.;: ])", t)) and (m[1] or m[2])
        if x and m[0].count(", d") and not re.search(r", des \w+s$", m[0]) and als_vater.search(t[:m.start()]):
            continue
        if x and re.fullmatch(r"(Erste|Zweite|Dritte|Vierte|Fünfte|Sechste|Siebte|Achte|Neunte|Zehnte|Anführer)", x):   # sagt allein nichts
            continue
        if not x or verwandte.match(x.split(" ")[-1]) or verwandte.match(x) or x.split(" ")[-1][0].islower():
            continue
        h = re.search(rf"(?<![\wäöü]){n}(?:,? (?:de|em) Sohn (?:vo|vom|em) [^,.;:]+)?,? (?:de|em) ({WORT})(?=[,.;:])", g)
        if not h and not re.fullmatch(r"\w+iter", x):
            continue
        return (f"der {x}" if s == "de" else f"de {h[1] if h else x}"), r
    return "", None


def teilsatz(D, e, ref, s, ganz=False):
    """Der Teil des Verses, in dem er genannt ist, wörtlich: «über die Weinberge war Schimi, der Ramatiter»"""
    namen_ = [e["name"], *(o["name"] for o in e["other"])]
    teile = [D.text[s].get(ref, "")] if ganz else re.split(r"(?<=[.;!?])\s+", D.text[s].get(ref, ""))
    for x, vor, ende in [(x, vor, ende) for vor, ende in ((r"(?<!Sohn vom )(?<!Sohn von )", r"(?![\wäöü])"), ("", "")) for x in teile]:   # «Joël, der Sohn Asarjas» nennt Asarja nur als Vater
        if any(re.search(rf"(?<![\wäöü]){vor}{re.escape(n)}{ende}", x) for n in namen_):
            return re.sub(r"^(?:Und (?=\w)|(?:Auch|Au) (?=[a-zäöü]))", "", x).rstrip(" .;:,–").replace("«", "‹").replace("»", "›")
    return "?"


AMT = r"(?:Oberhaupt|Oberhäupter|Oberste|Krieger|Anführer|Vorsteher|Aufseher|Verwalter|Fürsten)"


def amt(D, e, schon):
    """Die Stelle, wenn der Vers ein Amt nennt, das der Eintrag nicht sagt, und es ihm gilt: als Beisatz («Eljada, ein tüchtiger Krieger»), vor dem Namen
    («das Oberhaupt Lotan») oder für die ganze Reihe («Michael, Obadja, Joël und Jischija, zusammen fünf Oberhäupter»)"""
    for r in e["refs"]:
        if e["_rollen"].get(r, "kopf") != "kopf" or r in e["_volk"]:
            continue
        x = teilsatz(D, e, r, "de")
        n = rf"(?<![\wäöü]){re.escape(next((o['name'] for o in e['other'] if r in o['refs']), e['name']))}(?![\wäöü])"
        m = re.search(rf"{n}(?:, (?:der|des|dem) Sohn[^,:;]*)*, (?:das|ein|der|des|den|dem) (?:[a-zäöü]+ )*({AMT})|(?:das|als|war) ({AMT}) (?:war )?{n}|{n} war das ({AMT})|"
                      rf"(?<!Söhne ){n}[^:;]*(?:, zusammen \w+,? |, das waren seine Söhne, |, |, den |, Männer, die tüchtige )({AMT})|({AMT})[^:;]*: (?:[^:;]* )?{n}", x)
        if m and len(x) <= 240 and teilsatz(D, e, r, "gsw") != "?":
            w = next(g for g in m.groups() if g)[:6].lower()
            if w.replace("ä", "a") not in schon.lower().replace("ä", "a"):
                return r
    return None


def vater_anders(D, e, K, s, schon):
    """Heisst der Vater an einer Stelle, die den Sohn nennt, anders als im Eintrag, sagt es der Eintrag: «In [[GEN.36.26]] heisst der Vater Dischan»"""
    aus = []
    for i, _ in [x for x in (e["father"], e["mother"]) if x]:
        k, L = K[i], []
        haupt = [r for r in k["_alle"] if not any(r in o["refs"] for o in k.get("other", []))]
        for name_, orte in [(kurzname(k["name"]), haupt), *((o["name"], o["refs"]) for o in k.get("other", []))]:
            R = [r for r in e["refs"] if (p := nahe([r], set(k["_alle"]))) and p[1] in orte]
            if R and " " not in name_ and not re.search(rf"(?<![\wäöü]){re.escape(name_)}(?![\wäöü])", schon) and (not aehnlich(name_, k["name"]) or {name_, k["name"]} == {"Dischan", "Dischon"}):
                L.append((R[0], name_))
        w = k["gender"] == "w"
        if L:
            aus.append({"de": f"In [[{L[0][0]}]] heisst {'die Mutter' if w else 'der Vater'} {L[0][1]}" + "".join(f", in [[{r}]] {n}" for r, n in L[1:]) + ".",
                        "gsw": f"I [[{L[0][0]}]] heisst {'d Mueter' if w else 'de Vatter'} {L[0][1]}" + "".join(f", i [[{r}]] {n}" for r, n in L[1:]) + "."}[s])
    return aus


def zweitname(D, e, K, i):
    """(Name im Vers, sonst üblicher Name, Stelle), wenn der Vater nur über «wohl derselbe wie» derselbe ist: «die Söhne Helems», sonst Hotam"""
    x, hier = K[i], rufname(K[i], e, D)
    haupt = kurzname(x["name"])
    if hier == haupt or " " in haupt or aehnlich(hier, haupt) or any(im_vers(D, haupt, r) for r in e["refs"]):
        return None
    return hier, haupt, next((r for r in x["_alle"] if im_vers(D, haupt, r)), x["_alle"][0])


def ortsvater(D, e, K, s):
    """«Salma, der Vater von Betlehem»: In den Stammbäumen der Chronik heisst das wohl Gründer oder Oberhaupt des Ortes."""
    kinder = {x for i, _ in e["children"] for x in (K[i]["name"], *(o["name"] for o in K[i].get("other", [])))}
    for r in e["refs"]:
        n = re.escape(e["name"])
        t, g = D.text["de"].get(r, "") if r.startswith("1CH.") else "", D.text["gsw"].get(r, "")
        if e["gender"] == "m" and (m := re.search(rf"das sind die (Väter von [\w-]+): [^.]*(?<![\wäöü]){n}(?![\wäöü])", t)):   # «Und das sind die Väter von Etam: Jesreel, Jischma und Jidbasch»
            h = re.search(r"d (Vätter vo [\w-]+):", g)
            return {"de": f"Im Text einer der «{m[1]}» ([[{r}]]); gemeint sind wohl Gründer oder Oberhäupter des Ortes.",
                    "gsw": f"Im Text eine vo de «{h[1]}» ([[{r}]]); gmeint sind wohl Gründer oder Oberhäupter vom Ort."}[s]
        m = re.search(rf"(?<![\wäöü]){n}(?:, sein Erstgeborener – das war|,| war) (?:der|den|dem) Vater ((?:von |des |der )[^,.;:–]+)", t) or re.search(rf"(?<!, )[dD]er Vater (von [\w-]+), {n}", t)
        if m and not any(x in m[1] for x in kinder):
            h = re.search(rf"(?<![\wäöü]){n}(?:, sin Erschtgeborene – das isch|(?: worde| überchoo)?,| isch) (?:de|em) Vatter ((?:vo |vom |vo de )[^,.;:–]+?)(?: gsii)?(?= –|[,.;:–])", g) or re.search(rf"[dD]e Vatter (vo [\w-]+), (?:de )?{n}", g)
            x = {"de": m, "gsw": h}[s][1].strip()
            return {"de": f"Im Text: «der Vater {x}» ([[{r}]]); gemeint ist wohl der Gründer oder das Oberhaupt des Ortes.",
                          "gsw": f"Im Text: «de Vatter {x}» ([[{r}]]); gmeint isch wohl de Gründer oder s Oberhaupt vom Ort."}[s]
    return ""


def text(e, D, K, s):
    L = []
    v, (st, verse) = verwandt(e, D, K, s, True), stelle_satz(e, D, s)
    v = v and v.replace(", Wahrsch", ", wahrsch")
    z = D.zusatz.get(e["_uid"])
    z = z and z[0 if s == "de" else 1]
    de = stelle_satz(e, D, "de")[0]
    familie = [kurzname(K[i]["name"]) for i, _ in [x for x in (e["father"], e["mother"]) if x] + e["partners"] + e["children"]]
    in_zeile = any(re.search(rf"(?<![\wäöü]){re.escape(n)}s?(?![\wäöü])", de) for n in familie)
    if z and z[0] == "=":   # der Zusatz sagt alles über die Stelle
        z, st, verse = z[1:], "", []
    if st and v and in_zeile and de.startswith(("In der Familie", "Unter den Söhnen", "Unter den Nachkommen", "Im Stammbaum")):   # «Sohn von Ismael. Unter den Söhnen Ismaels»
        st = ""
    if st and z and de.startswith(("In der Geschichte", "In der Zeit", "In der Familie", "In der Erzählung")):
        st = ""
    if v and in_zeile and st and de.startswith(("Einer der", "Eine der")):   # «Einer der zehn Söhne Hamans» sagt es schon
        v = ""
    if v and z and z.split()[0] == v.split()[0]:
        v = ""
    wo = f" ({marken(verse)})" if verse else ""
    beleg = []
    if v:
        # Die Stelle, an der es steht, wo der nächste Satz eine andere nennt
        for i in [x[0] for x in [y for y in (e["father"], e["mother"]) if y] + e["partners"] + e["children"][:3] + e["siblings"]]:
            da = set(K[i]["_alle"])
            if re.search(rf"(?<![\wäöü]){re.escape(rufname(K[i], e, D))}(?![\wäöü])", v) and not da & {*(verse if st else ()), *beleg}:
                hier = [r for r in e["refs"] if r in da]   # zuerst ein Vers, in dem er selbst so heisst wie im Eintrag
                neben = next(((e["refs"][0], x) for b, c, n in [e["refs"][0].split(".")] for x in (f"{b}.{c}.{int(n) - 1}", f"{b}.{c}.{int(n) + 1}") if x in da), None) if e["refs"][0] not in hier else None
                if neben and not im_vers(D, rufname(K[i], e, D), neben[1]):
                    neben = None
                if (p := neben or next(((r, r) for r in sorted(hier, key=lambda r: (not im_vers(D, rufname(K[i], e, D), r), not im_vers(D, e["name"], r)))), None) or nahe(e["refs"], da)) and im_vers(D, rufname(K[i], e, D), p[1]):
                    beleg += [r for r in dict.fromkeys((p[1], *(() if st or z or set(beleg) & set(e["refs"]) else (p[0],)))) if r not in beleg]
                elif z and (r := next((r for r in hier if f"[[{r}]]" in z), None)) and r not in beleg:   # «In 1. Chronik 3,5 heisst die Mutter Batschua»
                    beleg.append(r)
        if beleg:   # steht eine Stelle da, gilt sie für den ganzen Satz: auch die übrigen Verwandten bekommen ihre
            viele = re.search(r"weiteren|wiitere", v)   # «Vater von Adaja und acht weiteren»: auch die Ungenannten
            for i in [x[0] for x in [y for y in (e["father"], e["mother"]) if y] + e["partners"] + (e["children"] if viele or "wahrscheinlich auch" in v or "wahrschinlich au" in v else e["children"][:3])]:
                da = set(K[i]["_alle"])
                im_satz = re.search(rf"(?<![\wäöü]){re.escape(rufname(K[i], e, D))}(?![\wäöü])", v) or viele
                if im_satz and not da & set(beleg) and (r := next((r for r in verse if r in da), None) or next((r for r in K[i]["_alle"] if nahe([r], set(e["refs"]) | set(beleg)) and im_vers(D, rufname(K[i], e, D), r)), None)):
                    beleg.append(r)
        if (g := [x for x in e["siblings"] if e["_uid"] in D.regel["geschwister"]]) and not re.search(r"Bruder|Schwester|Brüeder|Schwöschter", v):   # von Hand: der Vers sagt es
            wort = {"de": ("Schwester", "Bruder"), "gsw": ("Schwöschter", "Brüeder")}[s][e["gender"] == "m"]
            v += f", {wort} " + reihe([mit_von(kurzname(K[i]["name"]), K[i]["gender"], s) for i, _ in g], "und")
        L.append(v + ("" if beleg and z and not st and all(f"[[{r}]]" in z for r in beleg) else f" ({marken(spanne(sorted(beleg, key=lage)))})" if beleg else "" if st or z or not verse else wo) + ".")
    spaeter = st and z and re.match(r"(Wie|Ob|Der Vers|In|Nach|Bei den|Die Chronik|Das Königsbuch) |\[\[|«", D.zusatz[e["_uid"]][0])   # wovon die Rede ist, steht zuerst
    if z and not spaeter:
        L.append(z if st or not wo or "[[" in z else z.removesuffix(".") + f"{wo}.")
    if st:
        L.append(f"{st}{wo}.")
    if spaeter:
        L.append(z)
    if zt := D.regel["zitat"].get(e["_uid"]):
        r = zt[0]
        L.append(f"Im Text: «{teilsatz(D, e, r, s, len(zt) > 1)}»" + (f" ([[{r}]])." if r not in verse or len(verse) > 1 else "."))
    elif x := ortsvater(D, e, K, s):
        L.append(x)
    elif not z:
        x, r = wendung(D, e, s)
        if x and not re.search(rf"(?<![\wäöü]){re.escape(wendung(D, e, 'de')[0].split()[-1])}(?![\wäöü])", de):
            L.append(f"Im Text: «{x}»" + (f" ([[{r}]])." if r not in verse else "."))
    if s == "de":   # welcher Vers das Amt nennt, entscheidet der hochdeutsche Text für beide Sprachen
        e["_amt"] = None if z or "Im Text: «" in " ".join(L) else amt(D, e, " ".join(L))
    if e["_amt"]:
        x = teilsatz(D, e, e["_amt"], s), e["_amt"]
        L.append(f"Im Text: «{x[0]}»" + (f" ([[{x[1]}]])." if x[1] not in verse or len(verse) > 1 else "."))
    e["_gesagt"] = [r for r in e["refs"] if f"[[{r}]]" in " ".join(L)]
    if x := weitere(D, e, s):
        L.append(x)
    orte = [K[i] for i, _ in e["children"] if i in K and K[i].get("_uid") in D.regel["ort"]]
    if orte and not any(o["name"] in " ".join(L) for o in orte):
        mit_von_ort = lambda o: f"vo {o['name']}" if s == "gsw" and any(f"vo {o['name']}" in D.text["gsw"].get(r, "") for r in o["refs"]) else mit_von(kurzname(o["name"]), o["gender"], s)
        x = reihe([mit_von_ort(o) for o in orte], "und")
        r = next((y for y in e["refs"] if y in orte[0]["refs"]), e["refs"][0])
        alle = [K[i] for i, _ in e["children"]]
        if len(alle) > len(orte):   # «Eschton zeugte Bet-Rafa, Paseach und Tehinna»
            y, x = x, reihe([mit_von_ort(o) for o in alle], "und")
            L.append({"de": f"Vater {x} ([[{r}]]); bei {y.removeprefix('von ')} ist vielleicht der Ort gemeint.", "gsw": f"Vatter {x} ([[{r}]]); bi {' und '.join(o['name'] for o in orte)} isch villicht de Ort gmeint."}[s])
        else:
            L.append({"de": f"Vater {x} ([[{r}]]); vielleicht ist der Ort gemeint.", "gsw": f"Vatter {x} ([[{r}]]); villicht isch de Ort gmeint."}[s])
    auch, wohl = [], []
    for o in e["other"]:
        if not o.get("still"):
            (auch if aehnlich(e["name"], o["name"]) else wohl).append(o)
    if auch:
        x = reihe([f"{o['name']} ({marken(o['refs'][:2])})" for o in auch], "und")
        L.append({"de": f"Auch {x} geschrieben.", "gsw": f"Au {x} gschribe."}[s])
    if wohl:
        w = e["gender"] == "w"
        x = reihe([("" if s == "de" else "d " if w else "de ") + f"{o['name']} ({marken(o['refs'][:2])})" for o in wohl], "und")
        if e["_rolle"] == "sippe":
            L += [{"de": f"In [[{o['refs'][0]}]] steht dafür {o['name']}.", "gsw": f"I [[{o['refs'][0]}]] staat defür {o['name']}."}[s] for o in wohl]
        else:
            L.append({"de": f"Wohl {'dieselbe' if w else 'derselbe'} wie {x}.", "gsw": f"Wohl {'di gliich wie' if w else 'de gliich wie'} {x}."}[s])
    L += vater_anders(D, e, K, s, L[0])
    for n, r in e["_anders"]:
        L.append({"de": f"In [[{r}]] steht {n} als {'ihr' if e['gender'] == 'w' else 'sein'} Vater.", "gsw": f"I [[{r}]] staat de {n} als {'ire' if e['gender'] == 'w' else 'sin'} Vatter."}[s])
    if e["_volk"] and not (z and all(f"[[{r}]]" in z for r in e["_volk"][:3])):
        m = reihe([f"[[{r}]]" for r in e["_volk"][:3]], "und")
        L.append({"de": f"In {m} steht der Name für das Volk oder die Sippe dieses Namens.", "gsw": f"I {m} staat de Name für s Volk oder d Sippe mit däm Name."}[s])
    if e["_uid"] in D.regel["ort"]:
        L.append({"de": "Vielleicht ist ein Ort gemeint: In diesen Listen heisst auch der Gründer eines Ortes sein «Vater».",
                  "gsw": "Villicht isch en Ort gmeint: I dene Lischte heisst au de Gründer vomene Ort sin «Vatter»."}[s])
    for i, _ in [x for x in (e["father"], e["mother"]) if x]:
        if (x := zweitname(D, e, K, i)) and x[1] not in " ".join(L):
            L.append({"de": f"{x[0]} ist wohl derselbe wie {x[1]} ([[{x[2]}]]).", "gsw": f"De {x[0]} isch wohl de gliich wie de {x[1]} ([[{x[2]}]])."}[s])
    for i, sicher in [x for x in (e["father"], e["mother"]) if x]:   # «Sabud, der Sohn Natans»: welcher Natan, sagt der Vers nicht
        if not sicher and "tipnr" not in K[i] and sagt_vater(D, e, n := kurzname(K[i]["name"])):
            L.append({"de": f"Ob damit {n} aus [[{K[i]['refs'][0]}]] gemeint ist, sagt der Text nicht.", "gsw": f"Öb damit de {n} us [[{K[i]['refs'][0]}]] gmeint isch, seit de Text nöd."}[s])
    if e.get("_sippe"):
        zwei = len(e["_sippe"]) > 1
        offen = (("ob es dieselbe ist", "öb s di gliich isch") if set(e["_rollen"].values()) == {"sippe"} else   # «Von den Nachkommen von Bani»: sicher eine Sippe
                 ("ob ein einzelner Mensch oder die Sippe gemeint ist", "öb en einzelne Mänsch oder d Sippe gmeint isch"))
        L.append({"de": f"So {'heissen auch zwei Sippen' if zwei else 'heisst auch eine Sippe'} der Heimkehrer ({marken(e['_sippe'])}); {offen[0]}, sagt der Text nicht.",
                  "gsw": f"So {'heissed au zwei Sippe' if zwei else 'heisst au e Sippe'} vo de Heigchehrte ({marken(e['_sippe'])}); {offen[1]}, seit de Text nöd."}[s])
    er = {"de": "sie" if e["gender"] == "w" else "er", "gsw": "si" if e["gender"] == "w" else "er"}[s]
    if M := [x for x in e.get("maybe", []) if not (e.get("_sippe") and e["_sippe"][0] in K[x["id"]]["refs"])]:   # die Sippe nennt schon der Satz davor
        b = reihe([beiname(K[x["id"]], K, s, e, D) for x in M], "oder")
        L.append({"de": f"Ob {er} {'dieselbe' if e['gender'] == 'w' else 'derselbe'} ist wie {b}, sagt der Text nicht.",
                  "gsw": f"Öb {er} {'di gliich' if e['gender'] == 'w' else 'de gliich'} isch wie {b}, seit de Text nöd."}[s])
    if e.get("_viele"):
        L.append({"de": "In der Zeit Esras und Nehemias heissen noch weitere so.", "gsw": "I de Ziit vom Esra und vom Nehemia heissed no wiiteri eso."}[s] if e.get("maybe") else
                 {"de": f"In der Zeit Esras und Nehemias heissen mehrere so; ob {er} {'eine' if e['gender'] == 'w' else 'einer'} von ihnen ist, sagt der Text nicht.",
                  "gsw": f"I de Ziit vom Esra und vom Nehemia heissed mehreri eso; öb {er} {'eini' if e['gender'] == 'w' else 'eine'} vo ine isch, seit de Text nöd."}[s])
    if e.get("_weit"):
        a, b = e["_weit"]
        a = next((r for r in e["refs"] if trifft(r, FRUEH) and e["_rollen"][r] == "kopf" and f"[[{r}]]" in " ".join(L)), a)   # lieber eine Stelle, die der Eintrag schon nennt
        jahre = {"de": ("achtzig", "neunzig"), "gsw": ("achzg", "nüünzg")}[s][b.startswith("NEH")]   # 538 v. Chr. bis Esra 458 oder Nehemia 445
        L.append({"de": f"Zwischen [[{a}]] und [[{b}]] liegen nach üblicher Datierung rund {jahre} Jahre: Gemeint ist wohl eine Sippe, oder zwei Menschen heissen gleich.",
                  "gsw": f"Zwüsche [[{a}]] und [[{b}]] liged nach üblicher Datierig öppe {jahre} Jahr: Gmeint isch wohl e Sippe, oder zwei Mänsche heissed gliich."}[s])
        if umzug := [r for r in e["refs"] if trifft(r, "NEH.12.32-NEH.12.42") and e["_rollen"][r] == "kopf"]:   # im Umzug stehen blosse Namen
            L.append({"de": f"Dass auch in {reihe([f'[[{r}]]' for r in umzug], 'und')} derselbe Mensch gemeint ist, ist erschlossen.",
                      "gsw": f"Dass au i {reihe([f'[[{r}]]' for r in umzug], 'und')} de gliich Mänsch gmeint isch, isch erschlosse."}[s])
    elif e.get("identity") == "inferred":
        rest = e.get("_erschlossen") or [r for r in e["refs"] if f"[[{r}]]" not in " ".join(L) or r in beleg and f"[[{r}]]" not in " ".join(L[1:])]   # die Stelle für den Vater sagt noch nicht, dass er derselbe ist
        if 0 < len(rest) < 4:
            x = reihe([f"[[{r}]]" for r in rest], "und")
            L.append({"de": f"Dass auch in {x} derselbe Mensch gemeint ist, ist erschlossen.", "gsw": f"Dass au i {x} de gliich Mänsch gmeint isch, isch erschlosse."}[s])
        else:
            L.append({"de": "Dass an allen Stellen derselbe Mensch gemeint ist, ist erschlossen.", "gsw": "Dass a allne Stelle de gliich Mänsch gmeint isch, isch erschlosse."}[s])
    if not L:
        L.append({"de": f"Genannt in {marken(e['refs'][:2])}.", "gsw": f"Gnännt i {marken(e['refs'][:2])}."}[s])
    if not any("[[" in x for x in L):   # jeder Eintrag nennt seine Stelle
        L[0] = f"{L[0].removesuffix('.')} ({marken(e['refs'][:2])})."
    return " ".join(L)


def spanne(R):
    """Drei und mehr Verse nacheinander als Spanne, höchstens sechs Angaben"""
    L = []
    for r in R:
        b, c, v = r.split(".")
        if L and L[-1][-1] == f"{b}.{c}.{int(v) - 1}":
            L[-1].append(r)
        else:
            L.append([r])
    return [x for g in L for x in ([f"{g[0]}-{g[-1]}"] if len(g) > 2 else g)][:6]


def beiname(x, K, s, e=None, D=None):
    """Name im Satz eines anderen: «Hilkija ([[2KI.22.4]])»; stehen zwei Gleichnamige im selben Vers, hilft die Stelle nicht"""
    n = kurzname(x["name"])
    fremd = {r for o in x.get("other", []) if not aehnlich(x["name"], o["name"]) for r in o["refs"]}
    hier = next((r for r in x["refs"] if r not in fremd), x["refs"][0])   # Johanan heisst in Nehemia 12,11 Jonatan
    if e and D and e["father"] and hier not in e["refs"]:   # am besten der Vers, der auch denselben Vater nennt: «Johanans, des Sohnes Eljaschibs»
        hier = next((r for r in x["refs"] if r not in fremd and im_vers(D, kurzname(K[e["father"][0]]["name"]), r)), hier)
    if e and hier in e["refs"]:
        return {"de": f"{'die' if x['gender'] == 'w' else 'der'} andere {n} im selben Vers", "gsw": f"{'di' if x['gender'] == 'w' else 'de'} ander {n} im gliiche Värs"}[s]
    art = "" if s == "de" else "d " if x["gender"] == "w" else "de "
    return f"{art}{n} ([[{hier}]])"


# --- Liste ---------------------------------------------------------------------------------------------------------------------------------------

def kennung_fuer(name, ref):
    t = name.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ë", "e"), ("ï", "i"), ("ß", "ss")):
        t = t.replace(a, b)
    b, c, v = ref.lower().split(".")
    return f"{re.sub(r'[^a-z]+', '-', t).strip('-')}-{b}{c}-{v}"


def liste(D):
    fehler = []
    refs = {u: genannt(D, u) for u in [*D.uids, *D.neu]}
    for u in [u for u, r in refs.items() if not r]:
        fehler.append(f"{u}: kein Vers mit diesem Namen in unserem Urtext; «aus» oder «name» in berichtigt.txt")
        del refs[u]
    wer = wer_ist(D, {u: set(r) for u, r in refs.items()})
    eltern, rolle, direkt = wortfolge(D, wer)
    for u, (stellen, was, *_) in D.regel["rolle"].items():
        rolle.update({(u, x): was for x in stellen.split(",")})
    alt = {e["tipnr"]: i for i, e in _json(ZIEL)["persons"].items()} if ZIEL.exists() else {}
    E, kid = {}, {}
    for u, R in refs.items():
        N = namen(D, u, R)
        if not N:
            fehler.append(f"{u}: kein Name aus der Wortzuordnung ({' '.join(R[:3])}); «name» in berichtigt.txt")
            continue
        q = D.neu.get(u) or D.reg["persons"][u]
        k = alt.get(u) or kennung_fuer(N[0][0], R[0])
        if u not in alt:
            k = next(x for x in (k, *(f"{k}-{b}" for b in "bcdefgh")) if x not in E and x not in D.P and x not in alt.values())
        kid[u] = k
        E[k] = {"_uid": u, "tipnr": u, "name": N[0][0], "gender": D.regel["geschlecht"].get(u, [q["gender"]])[0].strip("-"), "refs": R, "other": [{"name": n, "refs": L, **({"still": True} if st else {})} for n, L, st in N[1:]]}
    K = dict(E)
    for pid, p in D.P.items():
        if p.get("a") != "w":
            R = [x for x in (p["r"].split("-")[0],)]
            K[pid] = {"name": p["n"], "gender": p["g"], "refs": R, "group": p.get("a") == "g"}

    def ziel(u):
        """Kennung bei uns oder None"""
        return kid.get(u) or (D.eigen[u][0] if D.eigen.get(u) else u if u in K else None)
    vers_von, alle_verse = ab.verse_eigen()
    R_von = lambda i: E[i]["refs"] if i in E else sorted(alle_verse.get(i, ()), key=lage)
    unsicher = []
    for k, e in E.items():
        u = e["_uid"]
        q = D.reg["persons"].get(u, {})
        for art, feld in (("vater", "father"), ("mutter", "mother")):
            if u in D.regel[art]:
                v = D.regel[art][u][0]
                e[feld] = None if v == "-" else (ziel(v.lstrip("?")), v[0] != "?")
                if v != "-" and not e[feld][0]:
                    fehler.append(f"berichtigt.txt: {art} {u}: {v} ist nicht aufgenommen")
                    e[feld] = None
                continue
            e[feld] = None
            for v, m in q.get(feld, []):
                if m in ("?", "a", "d", "f") or v not in D.reg["persons"] or not ziel(v):
                    continue
                e[feld] = (ziel(v), True)
                fehler += [f"{k}: {x}; «{art}» in berichtigt.txt" for x in unbelegt(D, u, v, R_von(ziel(v)), e, K[ziel(v)], direkt)]
                belegt = v in eltern.get(u, {})
                if belegt and any(set(eltern[u][v]) <= {r for o in x["other"] if not o.get("still") and not aehnlich(x["name"], o["name"]) for r in o["refs"]}
                                  for x in (e, E.get(ziel(v), {"other": []}))):   # nur unter dem Namen, der wohl denselben meint
                    e[feld] = (ziel(v), False)
                if not belegt:
                    unsicher.append((art, u, v))
                e.setdefault("_beleg", {})[art] = belegt
                break
        e["partners"], e["siblings"] = [], []
        for art, feld in (("partner", "partners"), ("geschwister", "siblings")):
            L = D.regel[art].get(u)
            if L:
                e[feld] = [] if L[0] == "-" else [(ziel(x.lstrip("?")), x[0] != "?") for x in L[0].split(";")]
                fehler += [f"berichtigt.txt: {art} {u}: {L[0]} ist nicht aufgenommen"] * any(not x for x, _ in e[feld])
            elif feld == "partners":
                e[feld] = [(ziel(v), True) for v, m in q.get(feld, []) if not m and v in D.reg["persons"] and ziel(v)]
            elif feld == "siblings" and not q.get("father") and not q.get("mother"):
                e[feld] = [(ziel(v), True) for v, m in q.get(feld, []) if not m and v in D.reg["persons"] and ziel(v)]
    for k, e in E.items():   # in beide Richtungen
        for x, sicher in e["partners"]:
            if x in E and k not in [i for i, _ in E[x]["partners"]]:
                E[x]["partners"].append((k, sicher))
    kinder = collections.defaultdict(list)
    for k, e in E.items():
        for v in (e["father"], e["mother"]):
            if v:
                kinder[v[0]].append((k, v[1]))
    # Kinder, die schon bei uns stehen (data/figures/, personen.txt): nur, wo die Wortfolge im Vers es zeigt oder «kind» es mit Stelle sagt
    for u in kid:
        gesagt = {x.lstrip("-?"): x[0] != "-" for x in D.regel["kind"].get(u, [""])[0].split(",") if x}
        fraglich = {x[1:] for x in D.regel["kind"].get(u, [""])[0].split(",") if x[:1] == "?"}
        fehler += [f"berichtigt.txt: kind {u}: {x} gibt es nicht" for x in gesagt if x not in D.P]
        da = [x for x, ja in gesagt.items() if ja]
        for v, m in D.reg["persons"].get(u, {}).get("children", []):
            if m or not D.eigen.get(v):
                continue
            belege = eltern.get(v, {}).get(u, [])
            pid = next((x for x in D.eigen[v] if vers_von[x] & set(belege)), None)
            if pid and gesagt.get(pid, True):
                da.append(pid)
            elif not any(x in gesagt for x in D.eigen[v]):
                fehler.append(f"{u}: Kind {' oder '.join(D.eigen[v])} ist im Vers nicht zu erkennen; «kind» in berichtigt.txt")
        for pid in dict.fromkeys(da):
            kinder[kid[u]].append((pid, pid not in fraglich))
    for k, e in E.items():
        e["children"] = kinder[k]
    nachbar = collections.defaultdict(set)   # (Buch, Kapitel, Vers) → Genannte
    for (u, r), _ in rolle.items():
        b, c, v = r.split(".")
        nachbar[b, int(c), int(v)].add(u)
    # Stelle, Rolle, Zeit
    for k, e in E.items():
        u = e["_uid"]
        volk = D.regel["volk"].get(u, [""])[0]
        e["_volk"] = [r for r in e["refs"] if volk and any(trifft(r, x) for x in volk.split(","))]
        R = [(r, D.zeile(r), "sippe" if r in e["_volk"] else rolle.get((u, r), "kopf")) for r in e["refs"]]
        zeit = [(r, i) for r, i, x in R if i is not None and x == "kopf" and D.stellen[i][2][0] != "-"]
        gut = zeit[0] if zeit else next(((r, i) for r, i, x in R if i is not None and x == "kopf"), None) or next(((r, i) for r, i, _ in R if i is not None), (None, None))
        e["_zeile"] = gut[1]
        e["_rollen"] = {r: x for r, _, x in R}
        e["_rolle"] = next((x for r, i, x in R if r == gut[0]), "kopf")
        ep = list(dict.fromkeys(D.stellen[i][2] for _, i in zeit))
        e["epoch"] = ep[0] if ep else ""
        if len(ep) > 1:
            e["_zeiten"] = ep
        if u not in D.regel["gewiss"] and not derselbe(D, e, [x for x in R if x[0] not in e["_volk"]], E, nachbar):
            e["identity"] = "inferred"
        if u in D.regel["erschlossen"]:
            e["identity"], e["_erschlossen"] = "inferred", D.regel["erschlossen"][u][0].split(",")
    for k, e in E.items():
        if not e["epoch"] and any(D.stellen[i][2][0] != "-" for i in map(D.zeile, e["refs"]) if i is not None):   # im Stammbaum sagt die Ehe noch keine Zeit
            ehe = {(E[x]["epoch"] if x in E else D.P[x]["e"]) for x, s in e["partners"] if s} - {""}
            e["epoch"] = ehe.pop() if len(ehe) == 1 else ""
        if not e["epoch"]:
            e["undated"] = next((z[1:] for z in (D.stellen[i][2] for i in map(D.zeile, e["refs"]) if i is not None) if z[0] == "-" and z != "-offen"), "offen")
    # Gruppen, zu denen der Name schon gehört
    for k, e in E.items():
        gr = collections.Counter()
        for r in e["refs"]:
            ahne = e["_rollen"].get(r) == "ahne"   # Pyrrhus ist Sopaters Vater, kein Begleiter des Paulus
            for _, _, c in D.wort.get(r, []):
                if e["_uid"] in wer(r, c):
                    for ort, pid in D.Z.kennung.get(c, []):
                        if D.P[pid].get("a") == "g" and (not ahne or "Vorfahren" in D.P[pid]["n"]) and (not ort or f"{r}.".startswith(f"{ort}.")):
                            gr[pid] += 1
        e["groups"] = [g for g, _ in gr.most_common()]
    for u, L in D.vielleicht.items():
        for v, _ in L:
            if not ziel(v):
                fehler.append(f"berichtigt.txt: vielleicht {u}: {v} ist nicht aufgenommen")
            elif u in kid:
                E[kid[u]].setdefault("maybe", []).append({"id": ziel(v)})
    sippen = {}
    for k, e in E.items():
        for r in e["refs"]:
            if trifft(r, "EZR.2.3-EZR.2.61"):
                sippen.setdefault(e["name"], []).append((k, r))
    for k, e in E.items():   # NEH.3 und 10 nennen oft Sippen aus der Liste der Heimkehrer
        x = sippen.get(e["name"], [])
        if x and k not in [y for y, _ in x] and any(trifft(r, "NEH.10.14-NEH.10.27") or r.startswith(("NEH.3.", "NEH.6.")) and e["_rollen"][r] == "ahne" or r.startswith(("EZR.8.", "EZR.10.")) and e["_rollen"][r] == "sippe" for r in e["refs"]) and not any(trifft(r, "EZR.2.3-EZR.2.61") for r in e["refs"]):
            e["_sippe"] = [r for _, r in x][:2]
    for k, e in E.items():
        nach = lambda x: [r for r in x["refs"] if x["_rollen"][r] == "sippe" and trifft(r, "EZR.2.3-EZR.2.61,EZR.10.18-EZR.10.43")]
        priester = lambda x: any(trifft(r, "EZR.2.36-EZR.2.39,EZR.10.18-EZR.10.22") for r in nach(x))   # Harim: eine Sippe der Priester, eine andere im Volk
        e["_doppelt"] = bool(nach(e)) and any(o is not e and o["name"] == e["name"] and nach(o) and priester(o) == priester(e) and not getrennt(D, e, o) for o in E.values())
    vielleicht_derselbe(D, E, K)
    for i, x in K.items():
        x["_alle"] = R_von(i)
    for e in E.values():   # ein anderer Vater, den ein Vers nennt: «Ebjasaf, der Sohn Elkanas» neben «Söhne Korachs: … Ebjasaf»
        da = {v[0] for v in (e["father"], e["mother"]) if v}
        e["_anders"] = []
        for v, r in sorted(direkt.get(e["_uid"], ()), key=lambda x: lage(x[1])) if da else ():
            i = ziel(v)
            t, x = D.text["de"].get(r, ""), re.escape(kurzname(K[i]["name"])) if i else ""
            selbst = "|".join(re.escape(n) for n in (e["name"], *(o["name"] for o in e["other"])))
            if i and i not in da and K[i]["gender"] == "m" and i not in [ziel(y) for y, _ in e["_anders"]] and re.search(
                    rf"(?<![\wäöü])({selbst})(s|es|’)?, (der|des|dem|den) Sohn(es|s)? {x}|^des Sohnes {x}|dessen Sohn ({selbst})", t):
                e["_anders"].append((v, r))
        e["_anders"] = [(kurzname(K[ziel(v)]["name"]), r) for v, r in e["_anders"]]
    for e in E.values():
        e["text"] = {s: text(e, D, K, s) for s in ("de", "gsw")}
        e["title"] = {s: verwandt(e, D, K, s) for s in ("de", "gsw")}
    for k, e in E.items():   # nur über «wohl derselbe wie» verwandt: wahrscheinlich, auf beiden Seiten
        for f in ("father", "mother"):
            if e[f] and zweitname(D, e, K, i := e[f][0]):
                e[f] = (i, False)
                if i in E:
                    E[i]["children"] = [(c, sicher and c != k) for c, sicher in E[i]["children"]]
    gleich = collections.defaultdict(list)
    for k, e in E.items():
        gleich[e["name"], e["title"]["de"]].append(k)
    for L in gleich.values():
        if len(L) > 1:   # gleicher Name, gleicher Zusatz: die App zeigt die Stelle
            for k in L:
                E[k]["title"] = {"de": "", "gsw": ""}
    platz = collections.defaultdict(list)
    for k, e in E.items():
        if not e["title"]["de"]:
            platz[e["name"], e["refs"][0]].append(k)
    for (n, r), L in platz.items():
        if len(L) > 1:
            zahl = {"de": ["der erste", "der zweite", "der dritte"], "gsw": ["de erscht", "de zweit", "de dritt"]}
            for i, k in enumerate(L):
                E[k]["title"] = {s: zahl[s][i] for s in zahl}
                mal = len(L) - 2
                E[k]["text"]["de"] += f" In [[{r}]] steht der Name {['zweimal', 'dreimal'][mal]}, {'wohl ' * ('umstritten' in E[k]['text']['de'])}für verschiedene Menschen."
                E[k]["text"]["gsw"] += f" I [[{r}]] staat de Name {['zweimal', 'drümal'][mal]}, {'wohl ' * ('umstritte' in E[k]['text']['gsw'])}für verschideni Mänsche."
    doppelt = collections.defaultdict(list)
    for k, e in E.items():
        for r in e["refs"]:
            doppelt[next((o["name"] for o in e["other"] if r in o["refs"] and not aehnlich(e["name"], o["name"])), e["name"]), r].append(k)
    for (n, r), L in doppelt.items():   # zwei Gleichnamige im selben Vers: beide sagen es, einmal
        for k in L if len(L) > 1 else ():
            if not re.search(r"andere|steht der Name|zweimal", E[k]["text"]["de"]):
                wohl = "umstritten" in E[k]["text"]["de"] or any(x["id"] in L for y in L for x in E[y].get("maybe", [])) or any(E[y]["_rollen"].get(r) == "sippe" for y in L)
                E[k]["text"]["de"] += f" In [[{r}]] steht der Name {'' if n == E[k]['name'] else n + ' '}zweimal, {'wohl ' if wohl else ''}für verschiedene Menschen."
                E[k]["text"]["gsw"] += f" I [[{r}]] staat de Name {'' if n == E[k]['name'] else n + ' '}zweimal, {'wohl ' if wohl else ''}für verschideni Mänsche."
    return E, K, fehler, unsicher, eltern, rolle


STAND = ("Levit", "Priester", "Torhüter", "Sänger")
# Ungefähre Jahre v. Chr. nach der verbreiteten Rechnung (koenige.txt), nur um Abstände zu erkennen: Amarja unter Joschafat ist nicht der unter Hiskija
JAHRE = (("2CH.11.1-2CH.12.16", 920), ("2CH.14.1-2CH.16.14", 890), ("1KI.22.1-1KI.22.53,2CH.17.1-2CH.20.37", 860), ("2KI.11.1-2KI.12.21,2CH.21.1-2CH.24.27", 830),
         ("2CH.25.1-2CH.26.23", 770), ("2KI.15.1-2KI.17.41,2CH.27.1-2CH.28.27,ISA.7.1-ISA.8.23", 735), ("2KI.18.1-2KI.20.21,2CH.29.1-2CH.32.33,ISA.36.1-ISA.39.8", 710),
         ("2KI.22.1-2KI.23.30,2CH.34.1-2CH.35.27,ZEP.1.1-ZEP.1.1", 625), ("2KI.23.31-2KI.25.30,2CH.36.1-2CH.36.23,JER.20.1-JER.52.34", 590))


def zu_weit(a, b):
    """Liegen die Stellen zweier Menschen mehr als siebzig Jahre auseinander?"""
    x, y = ({j for r in e["refs"] for S, j in JAHRE if trifft(r, S)} for e in (a, b))
    fa, sa, fb, sb = (any(e["_rollen"].get(r) == "kopf" and trifft(r, S) for r in e["refs"]) for e in (a, b) for S in (FRUEH, SPAET))   # die ersten Heimkehrer und die Zeit Esras
    return (fa, sa, fb, sb) in ((True, False, False, True), (False, True, True, False)) or bool(x and y) and min(abs(i - j) for i in x for j in y) > 70


# Überschriften der Listen nach dem Exil: wer Priester, Levit oder aus dem Volk ist
STAENDE = {"Priester": "NEH.10.2-NEH.10.8,NEH.11.10-NEH.11.14,NEH.12.1-NEH.12.7,NEH.12.12-NEH.12.21,NEH.12.41,EZR.10.18-EZR.10.22,1CH.9.10-1CH.9.13",
           "Levit": "NEH.9.5,NEH.10.9-NEH.10.13,NEH.11.15-NEH.11.19,NEH.11.22-NEH.11.23,NEH.12.8-NEH.12.9,NEH.12.24-NEH.12.26,EZR.8.18-EZR.8.19,EZR.10.23-EZR.10.24,1CH.9.14-1CH.9.34",
           "Volk": "EZR.8.3-EZR.8.14,EZR.10.25-EZR.10.44,NEH.10.14-NEH.10.27,NEH.11.3-NEH.11.9,NEH.11.24,1CH.9.3-1CH.9.9"}


def stand(D, r, n):
    """Priester, Leviten oder Volk, soweit die Überschrift der Liste oder der Vers es sagt"""
    for x, S in STAENDE.items():
        if trifft(r, S):
            return x
    if r == "EZR.8.2":   # «von den Nachkommen Davids: Hattusch»; die zwei anderen sind Nachkommen Aarons
        return "Volk" if n == "Hattusch" else "Priester"
    t, i = D.text["de"].get(r, ""), D.zeile(r)
    z = D.stellen[i][3] if i is not None else ""
    if z.startswith("Priester") or "Liste der Priester" in z or re.search(rf"{re.escape(n)}, der Priester|[Pp]riester {re.escape(n)}", t):
        return "Priester"
    return "Levit" if re.search("Levit|Torhüter|Sänger", z) or re.search(rf"{re.escape(n)}, der Levit|Levit {re.escape(n)}", t) else ""


def herkunft(D, r, n):
    """Die Sippe oder der Stamm, die der Vers oder die Überschrift davor nennt: «von den Nachkommen Meraris», «von den Nachkommen von Schefatja: Sebadja»"""
    b, c, v = r.split(".")
    for w in range(int(v), 0, -1):
        t = D.text["de"].get(f"{b}.{c}.{w}", "")
        if w == int(v) and (m := re.search(rf"(?<![\wäöü]){re.escape(n)}(?![\wäöü])", t)):
            nach = re.match(r"[^;:]*?von den Nachkommen ([A-ZÄÖÜ][\wäöüëï-]+?)s?(?:,|;|\.|$)", t[m.end():])
            if nach:
                return nach[1]
            t = t[:m.start()]
        if D.zeile(f"{b}.{c}.{w}") != D.zeile(r):
            return ""
        L = list(re.finditer(r"([Vv]on den )?Nachkommen (?:von )?([A-ZÄÖÜ][\wäöüëï-]+?)s?(?=([:,;.]| |$))", t))
        if L:   # eine Überschrift steht vor einem Doppelpunkt; «Sie alle waren Nachkommen Jediaëls» schliesst ab
            return L[-1][2] if L[-1][3] == ":" or L[-1][1] and w == int(v) else ""
    return ""


def getrennt(D, x, y):
    """Warum zwei Gleichnamige nicht derselbe Mensch sind: anderer Stand, andere Sippe, oder ihre Stellen liegen zu weit auseinander; sonst ''"""
    kopf = [[r for r in e["refs"] if e["_rollen"][r] == "kopf"] for e in (x, y)]
    for was, f in (("Stand", stand), ("Sippe", herkunft)):
        a, b = ({z for r in R if (z := f(D, r, e["name"]))} for e, R in zip((x, y), kopf))
        if a and b and not a & b:
            return f"{was}: {', '.join(sorted(a))} und {', '.join(sorted(b))}"
    return "Zeit" if zu_weit(x, y) else ""


def vielleicht_derselbe(D, E, K):
    """Der Hinweis «Ob er derselbe ist wie …, sagt der Text nicht» steht bei beiden. Er steht auch, wo zwei Gleichnamige derselben Zeit denselben Stand haben
    (Levit, Priester, Torhüter, Sänger) und der Text sie nicht trennt: andere Liste, kein anderer Vater."""
    je = collections.defaultdict(list)
    for k, e in E.items():
        for r in e["refs"]:
            if e["epoch"] and e["_rollen"][r] == "kopf" and (i := D.zeile(r)) is not None:
                for x in STAND:
                    if x in D.stellen[i][3] or re.search(rf"(?<![\wäöü]){re.escape(e['name'])}[^.;]{{0,60}}{x}|{x}[^.;]{{0,80}}(?<![\wäöü]){re.escape(e['name'])}", D.text["de"].get(r, "")):
                        je[e["name"], e["epoch"], x].append((k, i))
    for L in je.values():
        for a, b in itertools.combinations(dict.fromkeys(k for k, _ in L), 2):
            x, y = E[a], E[b]
            vater = [e["father"] and kurzname(K[e["father"][0]]["name"]) for e in (x, y)]
            if {i for k, i in L if k == a} & {i for k, i in L if k == b} or all(vater) and vater[0] != vater[1] or frozenset((x["_uid"], y["_uid"])) in D.zwei or getrennt(D, x, y):
                continue
            if b not in [z["id"] for z in x.get("maybe", [])] and a not in [z["id"] for z in y.get("maybe", [])]:
                x.setdefault("maybe", []).append({"id": b})
    listen = collections.defaultdict(list)   # Die Listen der Zeit Esras und Nehemias trennen Gleichnamige oft nicht: andere Liste, kein anderer Vater, kein anderer Stand
    for k, e in E.items():
        R = [r for r in e["refs"] if e["_rollen"][r] == "kopf" and trifft(r, SPAET)]
        if R and not any(trifft(r, FRUEH) for r in e["refs"]):
            listen[e["name"]].append((k, {".".join(r.split(".")[:2]) for r in R}, e["father"] and kurzname(K[e["father"][0]]["name"])))
    for L in listen.values():
        offen = collections.defaultdict(set)
        for (a, c1, v1), (b, c2, v2) in itertools.combinations(L, 2):
            if not (c1 & c2 or v1 and v2 and v1 != v2 or frozenset((E[a]["_uid"], E[b]["_uid"])) in D.zwei or getrennt(D, E[a], E[b])):
                offen[a].add(b)
                offen[b].add(a)
        for a, M in offen.items():
            neu = M - {z["id"] for z in E[a].get("maybe", [])}
            if len(M) < 3 and all(len(offen[b]) < 3 for b in M):
                E[a].setdefault("maybe", []).extend({"id": b} for b in sorted(neu))
            elif neu:
                E[a]["_viele"] = True
    for k, e in E.items():
        for z in e.get("maybe", []):
            if z["id"] in E and k not in [q["id"] for q in E[z["id"]].get("maybe", [])]:
                E[z["id"]].setdefault("maybe", []).append({"id": k})


def nahe(R, S):
    """Die erste Stelle aus R, in deren Nähe (gleiches Kapitel, höchstens drei Verse entfernt) eine aus S liegt, und diese Stelle"""
    for r in R:
        b, c, v = r.split(".")
        for d in (0, -1, 1, -2, 2, -3, 3):
            if (x := f"{b}.{c}.{int(v) + d}") in S:
                return r, x


def unbelegt(D, u, v, S, e, x, direkt):
    """Was gegen eine Angabe zu Vater oder Mutter aus TIPNR spricht. TIPNR legt Gleichnamige zusammen und nennt Vorfahren «Vater»; ohne Entscheid von Hand gilt
    eine Angabe nur, wenn beide nahe beieinander stehen, der Text keinen anderen Vater nennt und nicht nur von Nachkommen spricht."""
    orte = [(r, y) for r in e["refs"] if (p := nahe([r], set(S))) for y in [p[1]]]
    if not orte:
        yield f"{v} steht nie in der Nähe"
        return
    anders = {(w, r) for w, r in direkt.get(u, ()) if D.reg["persons"].get(w, D.neu.get(w, {})).get("gender") == x["gender"]}
    if anders and v not in {w for w, _ in anders}:
        yield f"laut Wortfolge Kind von {sorted(anders)}, in TIPNR von {v}"
    n = re.escape(kurzname(x["name"]))
    if all(re.search(rf"Nachkommen\b[^.;:]{{0,40}}{n}", D.text["de"].get(y, "")) and not re.search(r"\b(Sohn|Sohnes|Söhne|Söhnen|zeugte|gebar)\b", D.text["de"].get(y, "") + D.text["de"].get(r, "")) for r, y in orte):
        yield f"der Text sagt nur «Nachkommen» ({orte[0][1]})"


# Die Listen der ersten Heimkehrer und die der Zeit Esras und Nehemias liegen rund achtzig Jahre auseinander: gleicher Name, aber kaum derselbe Mensch
FRUEH = "EZR.1.1-EZR.6.22,NEH.7.6-NEH.7.73,NEH.12.1-NEH.12.9"
SPAET = "EZR.7.1-EZR.10.44,NEH.1.1-NEH.7.5,NEH.8.1-NEH.11.36,NEH.12.27-NEH.13.31"


def derselbe(D, e, R, E, nachbar):
    """Zeigt der Text selbst, dass alle Stellen denselben Menschen meinen? Belege: derselbe Verwandte nahe beim Namen, oder dieselbe Umgebung (mindestens
    zwei weitere Namen, die an beiden Stellen daneben stehen). Ein Name, der nur einer Sippe gilt, braucht keinen Beleg."""
    u, orte = e["_uid"], []
    verwandte = {E[x]["_uid"] if x in E else x for x in [v[0] for v in (e["father"], e["mother"]) if v] + [i for f in ("children", "partners", "siblings") for i, _ in e[f]]}
    verwandte = {y for x in verwandte for y in (D.zu.get(x) or [x])}
    for r, _, was in R:
        b, c, v = r.split(".")
        nah = lambda n: {x for d in range(-n, n + 1) for x in nachbar.get((b, int(c), int(v) + d), ())} - {u}
        orte.append((r, was, nah(9) & verwandte, nah(1)))
    if len(orte) < 2 or all(w != "kopf" for _, w, *_ in orte):
        return True
    frueh, spaet = ([r for r, w, *_ in orte if w == "kopf" and trifft(r, x)] for x in (FRUEH, SPAET))
    if frueh and spaet:
        e["_weit"] = (frueh[0], spaet[0])
        return False
    gleich = lambda a, b: a[0].rsplit(".", 1)[0] == b[0].rsplit(".", 1)[0] or a[2] & b[2] or len(a[3] & b[3]) >= 2
    offen, da = orte[1:], orte[:1]
    while offen:
        x = next((x for x in offen if any(gleich(x, y) for y in da)), None)
        if not x:
            return False
        offen.remove(x)
        da.append(x)
    return True


def datensatz(E):
    def eintrag(e):
        o = {"tipnr": e["tipnr"], "name": e["name"], "gender": e["gender"], "refs": e["refs"]}
        if e["other"]:
            o["other"] = [{"name": x["name"], "refs": x["refs"]} for x in e["other"]]
        for f in ("father", "mother"):
            if e[f]:
                o[f] = [e[f][0]] + ["?"] * (not e[f][1])
        for f in ("partners", "children", "siblings"):
            if e[f]:
                o[f] = [[i] + ["?"] * (not s) for i, s in e[f]]
        o |= {"epoch": e["epoch"]} if e["epoch"] else {"undated": e["undated"]}
        for f in ("groups", "maybe", "identity"):
            if e.get(f):
                o[f] = e[f] if f != "maybe" else [x["id"] for x in e[f]]
        if e["title"]["de"]:
            o["title"] = e["title"]
        o["text"] = e["text"]
        return o
    P = {k: eintrag(e) for k, e in sorted(E.items(), key=lambda x: (lage(x[1]["refs"][0]), x[0]))}
    kopf = {
        "id": "NAMEREG-MENSCHEN", "type": "name_register", "status": "draft", "tags": [],
        "title_de": "Menschen, die die Bibel mit Namen nennt und die keinen eigenen Eintrag in data/figures/ haben",
        "source": {"based_on": "NAMEREG-STEP-TIPNR", "attribution": "Data created by www.STEPBible.org based on work at Tyndale House Cambridge (CC BY 4.0)",
                   "changes_de": "Name aus der eigenen Übersetzung, Sätze nach eigenen Regeln, Stellen und Verwandtschaft am Urtext geprüft und berichtigt (scripts/authoring/menschen_daten/)"},
        "provenance_de": "Maschinell erzeugt mit scripts/authoring/menschen.py aus TIPNR, der eigenen Wortzuordnung und den Tabellen in scripts/authoring/menschen_daten/. Fachlich und muttersprachlich nicht geprüft.",
        "counts": {"persons": len(P), "men": sum(e["gender"] == "m" for e in P.values()), "women": sum(e["gender"] == "w" for e in P.values())},
        "knowledge": {"asserted_at": DATUM, "supersedes": None}}
    z = json.dumps(kopf, ensure_ascii=False, indent=2)[:-2]
    return z + ',\n  "persons": {\n' + ",\n".join(f"    {json.dumps(k)}: {json.dumps(e, ensure_ascii=False, separators=(',', ':'))}" for k, e in P.items()) + "\n  }\n}\n"


def abdeckung(D, E):
    """Umgekehrt geprüft: Jeder Name im Urtext, der Menschen gehört, gehört in jedem Vers jemandem, der dort so heisst. Findet, was TIPNR auslässt oder unter einer
    Schreibweise führt, die unser Urtext nicht hat. Wer schon bei uns ist, den prüft scripts/namensabgleich.py."""
    fehler, gebraucht = [], set()
    nummer, dort = set(), collections.defaultdict(set)
    for u, e in D.reg["persons"].items():
        for n in e["names"]:
            B = {grund(k) for k in n["strong"]} | set(n["base"])
            nummer |= B
            if n["kind"] not in ("group", "unnamed"):
                for r in n["refs"]:
                    dort[r] |= {(b, u) for b in B}
    gruppe = {(r, b) for e in (*D.reg["persons"].values(), *D.reg["groups"].values()) for n in e["names"] if e in D.reg["groups"].values() or n["kind"] == "group"
              for r in n["refs"] for b in {grund(k) for k in n["strong"]} | set(n["base"])}
    heisst, unsere = collections.defaultdict(set), collections.defaultdict(set)
    for e in E.values():
        for r in e["refs"]:
            heisst[r] |= {e["name"], *(o["name"] for o in e["other"])}
    for pid, R in ab.verse_eigen()[1].items():
        for r in R if D.P[pid].get("a") != "g" else ():
            heisst[r].add(kurzname(D.P[pid]["n"]))
            unsere[r].add(pid)
    for r, W in D.wort.items():
        for _, t, c in W:
            b = grund(c)
            if t not in D.eigenname or b not in nummer:
                continue
            w = NAME.findall((D.ziel.get(t) or {}).get("de") or "")
            if not w or any(w[-1].rstrip("’s") == x.rstrip("s") for x in heisst[r]):
                continue
            wer = {u for x, u in dort[r] if x == b}
            if wer and wer <= set(D.eigen) or not wer and (r, b) in gruppe and not re.search(rf"[Ss]öhne (?:von )?(?!Israels)[\wäöüëï-]+ waren [^.:;]*{w[-1]}", D.text["de"].get(r, "")) or any(p in unsere[r] for _, p in D.Z.kennung.get(c, [])):
                continue
            if k := next((k for k in ((c, ""), (c, r)) if k in D.kein), None):
                gebraucht.add(k)
            elif r in D.text["de"]:
                fehler.append(f"{r}: {w[-1]} ({c}) gehört dort niemandem: {D.text['de'][r][:90]}")
    return fehler + [f"{wo}: kein|{'@'.join(k).rstrip('@')} trifft nichts mehr" for k, wo in D.kein.items() if k not in gebraucht]


def nur_vater(D, E):
    """In einer Liste von Amtsträgern gilt als beteiligt, wer selbst genannt ist. Steht der Name im Vers nur als «Sohn von …», «Nachkommen von …» oder «Haus
    …», ist er Vater, Sippe oder Hausherr."""
    fehler = []
    for k, e in E.items():
        for r in e["refs"]:
            if e["_rollen"].get(r) != "kopf" or not amtsliste(D, r) or r in D.regel["rolle"].get(e["_uid"], [""])[0].split(",") or D.zusatz.get(e["_uid"], "  ")[0][:1] == "=":
                continue
            t, n = D.text["de"].get(r, ""), re.escape(next((o["name"] for o in e["other"] if r in o["refs"]), e["name"]))
            wo = [m.start() for m in re.finditer(rf"(?<![\wäöü]){n}", t)]
            if wo and all(re.search(r"(?:^|(?<!sein)(?<!seine)(?<!seinem)(?<!seinen)(?<!seines)(?<!dessen)(?<!deren) )(?:Nachkommen|Söhnen?|Sohn|Sohne?s|Tochter|Haus|Hauses) (?:von |des )?$", t[:i]) for i in wo):
                fehler.append(f"{k}: in {r} nur als Vater, Sippe oder Hausherr genannt ({t[max(0, wo[0] - 30):wo[0] + 20]}); «rolle» in berichtigt.txt")
    return fehler


def zeitfolge(E, D):
    """Vater und Mutter leben nicht später als ihr Kind."""
    L = [z["id"] for teil in ("folge", "epochen") for z in _json(ROOT / "app/lesefluss/welt/epochen.json")[teil]]
    zeit = lambda k: E[k]["epoch"] if k in E else D.P[k]["e"]
    return [f"{k} ({e['epoch']}): {v[0]} steht in der späteren Zeit {zeit(v[0])}" for k, e in E.items() for v in (e["father"], e["mother"])
            if v and zeit(k) in L and zeit(v[0]) in L and L.index(zeit(v[0])) > L.index(zeit(k))] + \
           [f"{k} ({e['epoch']}) steht in späterer Zeit als Kind {c} ({zeit(c)})" for k, e in E.items() for c, _ in e["children"]
            if c not in E and zeit(k) in L and zeit(c) in L and L.index(zeit(k)) > L.index(zeit(c))]


def belegt(D, E, K):
    """Steht hinter «Vater von Asarja» eine Stelle, nennt ihr Kapitel Asarja auch; sonst sagt ein weiterer Satz, wie er dort heisst. Nennt der Satz
    mehrere Verwandte, steht für jeden eine Stelle da, an der er vorkommt."""
    fehler, kapitel = [], collections.defaultdict(str)
    for r, t in D.text["de"].items():
        kapitel[r.rsplit(".", 1)[0]] += t
    for k, e in E.items():
        m = re.match(r"(?:Wahrscheinlich )?(?:Sohn|Tochter|Kind|Vater|Mutter|Mann|Frau|Bruder|Schwester) von ([^(.]+?) \(([^)]+)\)\.", e["text"]["de"])
        for r in re.findall(r"\[\[(.*?)\]\]", m[2]) if m else ():
            namen_ = [x for x in re.findall(r"[A-ZÄÖÜ][\wäöüëïé-]+", m[1]) if x not in ("Sohn", "Vater", "Mann", "Bruder", "Mutter", "Tochter", "Frau", "Schwester", "Nebenfrau")]
            if not any(x in kapitel[r.split("-")[0].rsplit(".", 1)[0]] for x in namen_) and e["text"]["de"].count(f"[[{r}]]") < 2:
                fehler.append(f"{k}: [[{r}]] nennt {' oder '.join(namen_)} nicht ({D.text['de'].get(r, '')[:80]})")
        da = re.findall(r"\[\[(.*?)\]\]", m[2]) if m else ()
        for i in [x[0] for x in [y for y in (e["father"], e["mother"]) if y] + e["partners"] + e["children"]] if m else ():
            if re.search(rf"(?<![\wäöü]){re.escape(rufname(K[i], e, D))}(?![\wäöü])", m[1]) and not any(trifft(r, x) for x in da for r in K[i]["_alle"]):
                fehler.append(f"{k}: für {rufname(K[i], e, D)} steht keine Stelle im Satz ({', '.join(da)})")
    return fehler


def gleiche_reihe(D, E, K):
    """Heissen zwei Menschen gleich und auch ihr Vater oder ein Kind, ist es vielleicht derselbe («Mattanja, der Sohn Michas»). Dann sagt der Eintrag es
    (`vielleicht`), oder es steht fest, dass es zwei sind (`zwei`, mit Grund). Geschwister mit demselben Vater sind zwei."""
    P, familie = D.P, {}
    for k, e in E.items():
        familie[k] = {x[0] for x in (e["father"], e["mother"]) if x}, {x for x, _ in e["children"]}
    for k, p in P.items():
        if not p.get("a"):
            familie[k] = {x[0] for x in [*(p.get("v") or []), *(p.get("m") or [])]}, set()
    for k, (eltern, _) in list(familie.items()):
        if k in P:
            for x in eltern & set(familie):
                familie[x][1].add(k)
    namen = lambda k: {E[k]["name"], *(o["name"] for o in E[k]["other"])} if k in E else {kurzname(P[k]["n"])} if k in P else set()
    nach_name, fehler = collections.defaultdict(set), set()
    for k in familie:
        for n in namen(k):
            nach_name[n].add(k)
    uid = lambda k: E[k]["_uid"] if k in E else k
    for L in nach_name.values():
        for a, b in itertools.combinations(sorted(L), 2):
            if a not in E and b not in E or familie[a][0] & familie[b][0] or frozenset((uid(a), uid(b))) in D.zwei:
                continue
            if any(x["id"] in (a, b) for k in (a, b) if k in E for x in E[k].get("maybe", [])):
                continue
            for i, was in enumerate(("Eltern", "Kinder")):
                if gleich := set().union(*map(namen, familie[a][i])) & set().union(*map(namen, familie[b][i])):
                    fehler.add(f"{uid(a)} und {uid(b)}: gleicher Name, auch {was} heissen gleich ({', '.join(sorted(gleich))}); «vielleicht» oder «zwei» in berichtigt.txt")
    return sorted(fehler)


def pruefe(D, E, K):
    """Was auch nach dem Erzeugen falsch sein kann"""
    import mundart
    fehler = []
    zeiten = {e["id"] for z in ("folge", "epochen") for e in _json(ROOT / "app/lesefluss/welt/epochen.json")[z]}
    plaetze = collections.defaultdict(set)
    for k, e in E.items():
        u = e["_uid"]
        for n, R in [(e["name"], [r for r in e["refs"] if not any(r in o["refs"] for o in e["other"])]), *((o["name"], o["refs"]) for o in e["other"] if not o.get("still"))]:
            for r in R:
                if not im_vers(D, n, r):
                    fehler.append(f"{k}: {n} steht nicht in {r}: {D.text['de'].get(r, '–')[:90]}")
                plaetze[r, n].add(k)
        for art, g in (("father", "m"), ("mother", "w")):
            if e[art] and K[e[art][0]]["gender"] not in (g, ""):
                fehler.append(f"{k}: {art} {e[art][0]} ist {K[e[art][0]]['gender']}")
        for x, _ in e["partners"]:
            if x in E and k not in [i for i, _ in E[x]["partners"]]:
                fehler.append(f"{k}: Partner {x} nennt ihn nicht")
            if K[x]["gender"] == e["gender"] != "":
                fehler.append(f"{k}: Partner {x} mit gleichem Geschlecht")
        for x, _ in e["children"]:
            if x in E and k not in [v[0] for v in (E[x]["father"], E[x]["mother"]) if v]:
                fehler.append(f"{k}: Kind {x} nennt ihn nicht")
        if e["epoch"] and e["epoch"] not in zeiten:
            fehler.append(f"{k}: Epoche {e['epoch']}")
        for t in (e["text"]["gsw"], e["title"]["gsw"]):
            fehler += [f"{k}: Mundart «{a}» → «{c}»" for a, _, c in mundart.pruefe(re.sub(r"\[\[.*?\]\]", "", t))]

    for k, e in E.items():
        a, b = ([re.findall(r"\[\[.*?\]\]", re.sub(r"«.*?»", "", e["text"][s])) for s in ("de", "gsw")], [e["text"][s].count("Im Text: «") for s in ("de", "gsw")])
        if a[0] != a[1] or b[0] != b[1]:
            fehler.append(f"{k}: Hochdeutsch und Mundart sagen nicht dasselbe: {e['text']['de']} | {e['text']['gsw']}")
        x = re.sub(r"Ob (?:er|sie) dies?elbe.*", "", e["text"]["de"].replace("derselbe", "dieselbe"))
        if not {r.rsplit(".", 1)[0] for r in re.findall(r"\[\[([A-Z0-9]+\.\d+\.\d+)", x)} & {r.rsplit(".", 1)[0] for r in e["refs"]}:
            fehler.append(f"{k}: keine eigene Stelle im Text: {e['text']['de']}")
        for f in ("father", "mother"):
            if e[f] and " " not in (n := rufname(K[e[f][0]], e, D)) and n in x and not re.search(r"heisst|Wahrscheinlich", x):
                nah = {f"{b}.{c}.{int(v) + d}" for b, c, v in (r.split(".") for r in e["refs"]) for d in range(-4, 4)}
                if not any(im_vers(D, n, r) for r in nah):
                    fehler.append(f"{k}: {n} steht nicht in der Nähe, und der Eintrag sagt nicht, wie {n} dort heisst: {e['text']['de']}")
        fehler += [f"{k}: «vielleicht derselbe» wie {z['id']}, aber getrennt ({g})" for z in e.get("maybe", []) if z["id"] in E and (g := getrennt(D, e, E[z["id"]]))]
        for s in ("de", "gsw"):
            if s == "gsw" and (x := re.search(r"(?<![\wäöü])(?:(?:[Nn]ach|[Zz]u|[Uu]f|[Ff]ür|[Aa]n|[Bb]i|[Vv]o|[Mm]it|[Gg]äge) (?:im|in)|(?:[Vv]o de|[Dd]i|zwei|drü|vier|föif|wiiteri) Chönig)(?![\wäöü])", re.sub("«[^»]*»", "", e["text"][s]))):
                fehler.append(f"{k}: Mundart «{x[0]}»: nach Vorwort «ihm, ihn», in der Mehrzahl «Chönige»")
            wort = lambda w: r"(?:der|den|dem|des|de|em|en|vom)" if re.fullmatch("der|den|dem|des|de|em|vom", w) else re.escape(w if len(w) < 4 else w.removesuffix("e")) + r"[a-zäöü]{0,2}"   # «dem Aroëriter» zitiert als «der Aroëriter»
            fehler += [f"{k}: «{x}» steht nicht so im Text" for x in re.findall(r"[Ii]m Text: «([^»]*)»", e["text"][s]) if not any(re.search(r"(?<!\w)" + r"\W+".join(wort(w) for w in re.findall(r"[\w-]+", x)) + r"(?!\w)", D.text[s].get(r, "")) for r in e["refs"])]
    fehler += abdeckung(D, E) + gleiche_reihe(D, E, K) + nur_vater(D, E) + zeitfolge(E, D) + belegt(D, E, K)

    def ahnen(k, weg):
        if k in weg:
            fehler.append(f"Kreis im Stammbaum: {weg}")
            return
        for v in (E[k]["father"], E[k]["mother"]) if k in E else ():
            if v:
                ahnen(v[0], (*weg, k))
    for k in E:
        ahnen(k, ())
    for pid, R in ab.verse_eigen()[0].items():   # auch nicht zugleich in data/figures/ oder personen.txt
        if not D.P[pid].get("a"):
            for r in R:
                if (r, n := kurzname(D.P[pid]["n"])) in plaetze:
                    plaetze[r, n].add(pid)
    # Zwei Menschen mit demselben Namen im selben Vers brauchen den Namen zweimal
    for (r, n), ids in plaetze.items():
        if len(ids) > 1 and len(re.findall(rf"(?<![\wäöü]){re.escape(n)}", D.text["de"].get(r, ""))) < len(ids):
            fehler.append(f"{r}: {n} steht dort seltener, als Menschen so heissen: {sorted(ids)}")
    return fehler


def main(argv):
    D = Daten()
    E, K, fehler, unsicher, eltern, rolle = liste(D)
    if fehler:
        sys.exit("\n".join(fehler) + f"\nFEHLER: {len(fehler)}")
    fehler = pruefe(D, E, K)
    if argv and argv[0] == "--zeige":
        for k, e in E.items():
            if e["name"] in argv[1:] or k in argv[1:] or e["_uid"] in argv[1:]:
                print(k, {a: b for a, b in e.items() if a not in ("text",)}, *e["text"].values(), sep="\n  ")
        return
    if fehler:
        sys.exit("\n".join(fehler) + f"\nFEHLER: {len(fehler)}")
    neu = datensatz(E)
    alt = ZIEL.read_text(encoding="utf-8") if ZIEL.exists() else ""
    if "--check" in argv:
        if neu != alt:
            sys.exit("FEHLER: NAMEREG-MENSCHEN.json ist nicht aktuell; python3 scripts/authoring/menschen.py ausführen")
    elif neu != alt:
        ZIEL.write_text(neu, encoding="utf-8")
    print(f"PASS: {len(E)} Menschen ({sum(e['gender'] == 'm' for e in E.values())} Männer, {sum(e['gender'] == 'w' for e in E.values())} Frauen), "
          f"{sum(bool(e['epoch']) for e in E.values())} mit belegter Zeit, {sum(bool(e['father'] or e['mother']) for e in E.values())} mit Eltern, "
          f"{sum(bool(e['groups']) for e in E.values())} in einer Gruppe, {len(neu) // 1000} kB")


if __name__ == "__main__":
    main(sys.argv[1:])
