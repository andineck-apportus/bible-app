#!/usr/bin/env python3
"""Was ein Wort des Urtexts heisst, das in der Übersetzung kein eigenes Wort hat (docs/LESEFLUSS.md, Regel 72; docs/DATENMODELL.md).

Aufgerufen von scripts/app_pakete.py. Die Angabe kommt aus unserer eigenen Übersetzung derselben Sprache: wie wir dasselbe Wort an anderen
Stellen meistens wiedergeben, wenn es dort ein eigenes Wort hat. Sie sagt nicht, was es an dieser Stelle heissen muss. Kein fremdes
Wörterbuch, nichts von Hand je Stelle, kein Feld in data/. Führt eine Angabe in die Irre, wird hier die Regel geändert, nicht die Stelle.

Reihenfolge der Belege (die erste Stufe mit genug Belegen gilt):
  Schriftwort  hebräisches Schriftwort aus mehreren Teilen ohne Wiedergabe («ihm», «zu sagen»): wie wir das ganze Schriftwort sonst wiedergeben
  Wortform     Grundform, grammatische Form und Buchstaben gleich (ohne Akzente und Vortragszeichen)
  Grammatik    Grundform und grammatische Form gleich, beim Verb danach ohne Genus bzw. Aktiv und Passiv
  Nennform     nur Verben: «sagen», statt eine andere Person zu nennen; bei Formen ohne Person (Infinitiv) zuerst
  Grundform    irgendeine Form desselben Worts
Gleichstand: mehr Belege samt Satzanfang, dann der kürzere, dann der im Alphabet frühere Wortlaut. Der Bau ist damit wiederholbar.
"""
import collections
import json
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
ARTEN = json.loads((ROOT / "app/lesefluss/wortarten.json").read_text(encoding="utf-8"))   # Bezeichnung und Erklärung je Sprache der Bedienung
GENUG = 5   # so viele Belege braucht eine Stufe, damit sie vor der nächsten gilt
AUCH = 0.2  # ab diesem Anteil wird eine zweite Wiedergabe mitgenannt
# Nur für Sprachen mit zusammengesetzter Nennform. Fehlt eine Sprache hier, gelten die übrigen Stufen.
NENNFORM = {"de": (r"(?:^|\s)(zu) ([a-zäöü]+n)$", r"(?:^|\s)()([a-zäöü]+)zu([a-zäöü]+n)$"), "gsw": (r"(?:^|\s)(z|zum) ([a-zäöü]+)$",)}
ZU = {"de": "zu", "gsw": "z"}
UND = {"de": "und ", "gsw": "und "}   # «und sagte» für das Partizip λέγων: das «und» gehört zum Satzbau, nicht zum Wort
PERSON = {"de": {"ich", "du", "er", "sie", "wir", "ihr"}, "gsw": {"ich", "du", "er", "si", "mir", "ir"}}   # «fing er an» und «er fing an» zählen wie «fing an»; «es» bleibt («es geschah»)

nfd = lambda s: unicodedata.normalize("NFD", s or "")
buchst = lambda s: "".join(c for c in nfd(s).lower() if c.isalpha() or "\u05b0" <= c <= "\u05bb" or c in "\u05c1\u05c2").replace("ς", "σ")   # Hebräisch: Vokale bleiben, Dagesch und Vortragszeichen fallen weg
WORTART = {"verb": "inhalt", "noun": "inhalt", "adj": "inhalt", "adjective": "inhalt", "num": "inhalt", "numeral": "inhalt", "adv": "umstand", "adverb": "umstand",
           "conj": "binde", "conjunction": "binde", "prep": "verhaeltnis", "preposition": "verhaeltnis", "pron": "fuer", "pronoun": "fuer", "suffix": "fuer",
           "det": "artikel", "ptcl": "partikel", "particle": "partikel", "intj": "partikel", "interjection": "partikel"}
NEIN = {nfd(x) for x in ("οὐ", "οὐχί", "μή")}
ALS_BINDE = {nfd(x) for x in ("ὅτι", "μέν", "καί", "εἰ")}   # MACULA führt sie je nach Stelle auch als Adverb oder Partikel; dasselbe Wort
RANG = ("inhalt", "nein", "umstand", "fuer", "verhaeltnis", "binde", "partikel", "artikel", "moeglich", "frage", "objekt")   # Art eines Schriftworts aus mehreren Teilen


ZEICHEN = ("moeglich", "frage", "objekt")   # Wörter ohne eigene Bedeutung: feste Liste, Erklärung in app/lesefluss/wortarten.json


def art(w):
    """Art des Worts aus Wortart und Form nach MACULA. Objektzeichen ist nur, was MACULA so bestimmt (אֵת mit Form «To»), nicht אֵת «mit» («R»);
    Zeichen der Möglichkeit ist ἄν, auch in der Schreibung ἐάν nach «wer» und «was», nicht ἐάν «wenn»."""
    m = w["mac"]
    sub, lemma = m.get("subtype") or "", nfd(m.get("lemma"))
    if w.get("lang") == "he":
        if m.get("morph") == "To":
            return "objekt"
        if m.get("morph") == "Ti" and m.get("pos") == "particle":
            return "frage"
        if sub == "negative":
            return "nein"
        if sub == "relative":
            return "fuer"
        if sub == "definite article":
            return "artikel"
    elif lemma == nfd("ἄν") or lemma == nfd("ἐάν") and m.get("pos") == "ptcl":
        return "moeglich"
    elif lemma in NEIN:
        return "nein"
    elif lemma in ALS_BINDE:
        return "binde"
    return WORTART.get(m.get("pos"), "partikel")


def wortlaut(ziel, l, verb):
    """Wiedergabe als Angabe: ohne Auslassungszeichen, Klammern und Satzzeichen, beim Verb ohne «und» davor und ohne die Person."""
    s = re.sub(r"\s+", " ", re.sub(r"[…«»‹›“”„⟦⟧,;:.!?]", " ", ziel)).strip()
    u = UND.get(l)
    if verb:
        s = s[len(u):] if u and s.lower().startswith(u) else s
        s = " ".join(x for x in s.split() if x.lower() not in PERSON.get(l, ())) or s
    return s


class Zaehler:
    """Wiedergaben eines Schlüssels: gleich ist, was sich nur in Gross- und Kleinschreibung unterscheidet."""
    def __init__(self):
        self.n = collections.defaultdict(collections.Counter)

    def dazu(self, s):
        self.n[s.casefold()][s] += 1

    def summe(self):
        return sum(sum(v.values()) for v in self.n.values())

    def beste(self, a, hauptwort=False):
        """[häufigste Wiedergabe, weitere häufige …]. a: Art des Worts. Bei Bindewörtern, Partikeln und anderen kleinen Wörtern zählen nur Belege
        im Satzinnern (klein geschrieben), sobald es drei gibt: am Satzanfang wählt das Deutsche andere («Denn», «Da») als mitten im Satz
        («nämlich», «und»). Beim Hauptwort zählen zuerst Wiedergaben mit einem Hauptwort («Name» vor «hiess»)."""
        N = self.n
        if hauptwort:
            N = {k: v for k, v in N.items() if any(x[0].isupper() for x in max(v, key=lambda s: (v[s], s)).split())} or N
        klein = {k: sum(c for s, c in v.items() if s[0].islower()) for k, v in N.items()}
        alle = {k: sum(v.values()) for k, v in N.items()}
        z = alle if a == "inhalt" or sum(klein.values()) < 3 else klein
        R = sorted((k for k in z if z[k]), key=lambda k: (-z[k], -alle[k], len(k), k))

        def aus(k):
            s = min((s for s in N[k] if hauptwort or s[0].islower() or not klein[k]), key=lambda s: (-N[k][s], s))
            return s if hauptwort else s[0].lower() + s[1:]
        worte = lambda k: set(k.split())
        auch = [k for k in R[1:4] if z[k] >= AUCH * sum(z.values()) and not worte(k) <= worte(R[0]) and not worte(R[0]) <= worte(k)]   # «Vater» neben «der Vater» sagt nichts Neues
        return [aus(R[0])] + [aus(k) for k in auch[:2] if z[R[0]] < 0.65 * sum(z.values())]


def stufen(w, vor, nach):
    """Schlüssel der Stufen für ein einzelnes Wort, die genaueste zuerst. vor/nach: Nachbarn im selben hebräischen Schriftwort."""
    m, a = w["mac"], art(w)
    L, pos, morph = nfd(m.get("lemma")), m.get("pos"), m.get("morph") or ""
    if pos == "verb":
        stamm = m.get("stem") or ""   # Qal und Hifil desselben Verbs heissen Verschiedenes
        if w.get("lang") == "he":
            grob = (morph[:3], m.get("person"), m.get("number"))
        else:
            z = morph.split("-")   # V-2AAI-3S: Zeit, Modus, Person und Zahl; ohne Aktiv, Medium, Passiv
            grob = (z[1].lstrip("2")[:1] + z[1][-1:] if len(z) > 1 else "", *z[2:])
        return [(1, L, "v", morph, buchst(w["word"])), (2, L, "v", morph), (3, L, "v", stamm, *grob), (4, L, "v", stamm), (5, L, "v")]
    um = ""
    if pos == "suffix":   # «sein» am Hauptwort (auch «seine Richter»: Partizip), «ihn» am Verb, «ihm» am Verhältniswort
        v = (vor or {"mac": {}})["mac"]
        um = "noun" if v.get("pos") in ("adjective", "numeral") or "participle" in (v.get("subtype") or "") else v.get("pos") or ""
    elif pos == "preposition" and nach:   # «um» vor der Nennform, «für» vor dem Hauptwort
        um = "inf" if "infinitive" in (nach["mac"].get("subtype") or "") else ""
    elif L == nfd("εἰ"):   # «ob» vor einer Frage, «wenn» vor einer Bedingung
        um = pos
    form = [(1, L, a, morph, um, buchst(w["word"])), (2, L, a, morph, um)]
    return form + ([(3, L, a, morph)] if a == "fuer" else [(3, L, a, um)]) + [(4, L, a), (5, L)]


def luecken(words, layers):
    """{Sprache: {Wort-ID: (erste Wort-ID des Schriftworts, [Wiedergabe, weitere …], Art, (andere Sprache, Wortlaut) oder None)}} für alle Wörter
    ohne eigenes Wort in der Übersetzung. Die Wiedergabe fehlt ([]), wenn wir das Wort nirgends einzeln wiedergeben."""
    folge = [dict(w, i=i) for i, w in enumerate(words)]
    teil = collections.defaultdict(list)   # hebräische Schriftwörter
    for w in folge:
        if w.get("lang") == "he":
            teil[w["ref"], w["word_no"]].append(w)
    nachbar = {}
    for ws in teil.values():
        for i, w in enumerate(ws):
            nachbar[w["id"]] = (ws[i - 1] if i else None, ws[i + 1] if i + 1 < len(ws) else None)
    S = {w["id"]: stufen(w, *nachbar.get(w["id"], (None, None))) for w in folge}
    kern = {k: [w for i, w in enumerate(ws) if i or w["mac"].get("pos") != "conjunction"] for k, ws in teil.items()}   # Schriftwort ohne «und» davor
    ganz = lambda ws: ("ganz", *((nfd(w["mac"].get("lemma")), w["mac"].get("morph")) for w in ws))
    infinitiv = lambda w: "infinitive" in (w["mac"].get("subtype") or "") or w["mac"].get("mood") == "infinitive"
    out = {}
    for l, L in layers.items():
        A = L["align"]
        fehlt = [w for w in folge if w["id"] in A and not A[w["id"]]["target"]]
        ohne = {w["id"] for w in fehlt}
        braucht = {k for w in fehlt for k in S[w["id"]]}
        Z, nenn = collections.defaultdict(Zaehler), collections.defaultdict(collections.Counter)
        gross = collections.Counter(A[w["id"]]["head"] for w in folge if w["id"] in A)   # Wörter je Zuordnung
        verben = {nfd(w["mac"].get("lemma")) for w in fehlt if w["mac"].get("pos") == "verb"}
        for w in folge:
            a = A.get(w["id"])
            if not a or not a["target"]:
                continue
            verb = w["mac"].get("pos") == "verb"
            if gross[a["head"]] == 1:
                s = wortlaut(a["target"], l, verb)
                for k in S[w["id"]] if s else ():
                    if k in braucht:
                        Z[k].dazu(s)
            if verb and nfd(w["mac"].get("lemma")) in verben:   # auch aus Gruppen: «um zu sagen» steht meist für לְ und das Verb zusammen
                for muster in NENNFORM.get(l, ()):
                    if t := re.search(muster, wortlaut(a["target"], l, True)):
                        nenn[S[w["id"]][3]]["".join(t.groups()[1:])] += 1
                        break
        nennform = lambda w: min(nenn[k], key=lambda s: (-nenn[k][s], s)) if nenn.get(k := S[w["id"]][3]) else None
        for k, ws in kern.items():
            kopf = A.get(ws[0]["id"]) if len(ws) > 1 else None
            if kopf and kopf["target"] and gross[kopf["head"]] == len(ws) and all(A[w["id"]]["head"] == kopf["head"] for w in ws if w["id"] in A):
                if s := wortlaut(kopf["target"], l, any(w["mac"].get("pos") == "verb" for w in ws)):
                    Z[ganz(ws)].dazu(s)
        D = out[l] = {}
        andere = [x for x in layers if x != l]

        def dort(ws, a):
            """Wie eine andere Sprache dieselbe Stelle wiedergibt: die erste, die hier ein Wort hat."""
            if a not in ("inhalt", "nein", "umstand"):
                return None
            for x in andere:
                for w in reversed(ws):
                    if (y := layers[x]["align"].get(w["id"])) and y["target"]:
                        return x, y["target"]
            return None

        for ws in kern.values():   # Schriftwort aus mehreren Teilen, alle ohne Wiedergabe
            if len(ws) < 2 or not all(w["id"] in ohne for w in ws):
                continue
            a = min((art(w) for w in ws), key=RANG.index)
            if len(ws) == 2 and infinitiv(ws[1]) and ws[0]["mac"].get("pos") == "preposition" and nfd(ws[0]["mac"]["lemma"]) == nfd("לְ") and l in ZU and nennform(ws[1]):
                g = [f"{ZU[l]} {nennform(ws[1])}"]
            elif (z := Z.get(ganz(ws))) and z.summe() >= 3:
                g = z.beste(a)
            else:
                continue
            for w in ws:
                D[w["id"]] = (ws[0]["id"], g, a, dort(ws, a))
        for w in fehlt:
            if w["id"] in D:
                continue
            a, K, g = art(w), S[w["id"]], []
            hauptwort = w["mac"].get("pos") in ("noun", "adj", "adjective")
            da = lambda k: Z[k].summe() if k in Z else 0
            if a not in ZEICHEN:
                if w["mac"].get("pos") == "verb":
                    n = nennform(w)
                    if w["mac"].get("subtype") == "infinitive absolute":   # verstärkt ein anderes Verb («ganz gewiss»): zählt nur als Form des Verbs
                        K = K[3:]
                    k = next((k for k in K[:3] if da(k) >= GENUG), None) or (None if n else next((k for k in K if da(k)), None))
                    g = [n] if n and (infinitiv(w) or not k) else Z[k].beste(a) if k else []
                else:
                    k = next((k for k in K if da(k) >= GENUG), None) or next((k for k in K if da(k)), None)
                    g = Z[k].beste(a, hauptwort) if k else []
            D[w["id"]] = (w["id"], g, a, dort([w], a))
    return out
