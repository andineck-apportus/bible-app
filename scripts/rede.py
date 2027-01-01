#!/usr/bin/env python3
"""Wörtliche Rede im Bibeltext prüfen (Regel: docs/UEBERSETZEN.md, «Wörtliche Rede»).

Fehler, je Buch und Sprache über Kapitelgrenzen hinweg: Schluss fehlt, Schluss ohne Anfang, falsche Ebene (aussen «…»,
darin ‹…›, darin „…“); eine Redeeinleitung mit Doppelpunkt, nach der kein Zeichen steht (ausser innerhalb von „…“); Anfang, Ende oder Ebene anders
als in der hochdeutschen Fassung. Ein fehlender Schluss löst Folgemeldungen aus, darum meldet jedes Buch nur die erste Stelle.
Ist ein Buch erst teilweise übersetzt, darf eine Rede am Rand einer Lücke offen bleiben.

Aufruf: python3 scripts/rede.py [BUCH …]    Benutzt von scripts/validate.py. Nur Standardbibliothek.
"""
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUF, ZU = "«‹„", "»›“"
NAME = re.compile(r"TRANS-([A-Z0-9]{3})-\d{3}-\d{3}-\d{3}-([A-Z-]+)-WORKING$")
# Wer redet hier jetzt? Verb des Sagens in der dritten Person; «ich sage euch: …» redet weiter und bekommt keine Zeichen.
EINLEITUNG = re.compile(r"\b(?:sagt|sagte|sagten|sagen|sprach|sprachen|spricht|sprecht|rief|riefen|ruft|antwortete|antworteten|antwortet|fragte|fragten|"
                        r"schrie|schrien|gebot|befahl|dachte|dachten|geschrieben)\b(?! von\b)[^,:]*$")
# Keine Einleitung: Botenformel, Ankündigung der eigenen Worte, Aufforderung an den Angeredeten («Sagt mir: …»), Urteil («schuldig spricht: …», PRO 17,15),
# herbeirufen und zusammenrufen («ruft Königreiche herbei: Ararat, Minni und Aschkenas!», JER 51,27)
KEINE = re.compile(r"\b[Ss]o (?:spricht|sagt)\b|\b(?:[Ii]ch|[Ww]ir|das sagte)\b|\b[Ss]ag(?:t)? (?:uns|mir)\b|\bDer Lehrer sagt\b|\bDas sagt\b|\bspricht (?:Gott|der Herr)\b|\b(?:gerecht|schuldig|frei) (?:spricht|sprechen|sprach|sprachen)\b|\b(?:ruf|rief)\w* .*\b(?:herbei|zusammen)$")
# Angesehen und bewusst ohne Zeichen; der Grund steht dabei
OHNE = {
    "1CO.7.1": "vielleicht eine Parole aus Korinth; der Grundtext kennzeichnet sie nicht (Entscheid beim Vers)",
    "AMO.1.2": "wo die Rede des Amos endet, zeigt der Text nicht: nach diesem Vers oder erst am Schluss des Buchs (Entscheid beim Vers)",
    "JOL.2.19": "die Antwort JHWHs geht ohne Schluss in weitere Worte über; wo sie endet, zeigt der Text nicht (Entscheid beim Vers)",
    "MIC.6.9": "wo die Rede der Stimme endet, zeigt der Text nicht (Entscheid beim Vers)",
    "LUK.9.19": "Meinungen der Leute, kurz wiedergegeben",
    "LUK.24.46": "Inhalt der Schrift, kein wörtliches Zitat",
}


def schluessel(ref):
    return tuple(int(x) for x in ref.split(".")[1:3])


def texte(root=ROOT):
    """{(Buch, Sprache): {Stelle: Text}} aller Arbeitsübersetzungen"""
    T = collections.defaultdict(dict)
    for f in sorted((root / "data/translations").glob("TRANS-*-WORKING.json")):
        if m := NAME.match(f.stem):
            T[m[1], m[2]].update(json.loads(f.read_text(encoding="utf-8"))["text_by_reference"])
    return T


def kapitelzahl(root=ROOT):
    """{Buch: Zahl der Kapitel}"""
    d = json.loads(next((root / "data/navigation").glob("NAV-PROT66-KJV.json")).read_text(encoding="utf-8"))
    return {b["code"]: len(b["verses_per_chapter"]) for b in d["books"]}


def ebenen(V, kapitel=None):
    """Erste Stelle, an der die Zeichen eines Buchs nicht aufgehen, oder None. kapitel: Zahl der Kapitel des ganzen Buchs"""
    stuecke, vor = [], None   # zusammenhängende Kapitel
    for r in sorted(V, key=schluessel):
        k, v = schluessel(r)
        if vor is None or k > vor + 1 or (k == vor + 1 and v > 1):
            stuecke.append([])
        stuecke[-1].append(r)
        vor = k
    for s in stuecke:
        k, v = schluessel(s[0])
        erstes = next((z for r in s for z in V[r] if z in AUF + ZU), "«")
        if (k > 1 or v > 1) and (v > 1 or erstes != "«"):
            continue   # beginnt vielleicht mitten in einer Rede
        if e := _stueck(V, s, kapitel is None or schluessel(s[-1])[0] == kapitel):
            return e
    return None


def _stueck(V, stellen, ende):
    offen = []
    for r in stellen:
        for z in V[r]:
            if z in AUF:
                if len(offen) != AUF.index(z):
                    seit = f" (offen seit {offen[-1][1]}: Schluss fehlt?)" if len(offen) > AUF.index(z) else ""
                    return f"{r}: {z} steht auf Ebene {len(offen) + 1}, dort gehört {AUF[len(offen)] if len(offen) < 3 else 'keine Rede mehr'} hin{seit}"
                offen.append((z, r))
            elif z in ZU:
                if not offen:
                    return f"{r}: {z} schliesst eine Rede, die nicht begonnen hat"
                if AUF.index(offen[-1][0]) != ZU.index(z):
                    return f"{r}: {z} schliesst {offen[-1][0]} aus {offen[-1][1]}"
                offen.pop()
    return f"{offen[0][1]}: {offen[0][0]} wird nicht geschlossen" if offen and ende else None


def folge(t, einzeln=True):
    """Zeichenfolge eines Verses, auf Wunsch ohne einzelne Wörter in Zeichen («Golgota», aber nicht «Geh!»)"""
    return re.sub(rf"[^{AUF}{ZU}]", "", t if einzeln else re.sub(rf"[{AUF}][^\s.!?{AUF}{ZU}]+[{ZU}]", "", t))


def gleich(a, b):
    """Einzelne Wörter dürfen in einer Sprache in Zeichen stehen und in der anderen nicht; Rede nicht"""
    return folge(a) == folge(b) or folge(a, False) == folge(b, False)


def ohne_zeichen(V):
    """Redeeinleitungen ohne Zeichen. Innerhalb von „…“ beginnt die vierte Ebene, dort steht nach der Regel keines."""
    R, tiefe, zuletzt = sorted(V, key=schluessel), 0, None
    for i, r in enumerate(R):
        k = schluessel(r)[0]
        if zuletzt is not None and k > zuletzt + 1:
            tiefe = 0   # Lücke im Buch: Was davor offen war, ist unbekannt
        offen, zuletzt = tiefe, k
        tiefe = max(0, tiefe + sum((z in AUF) - (z in ZU) for z in V[r]))
        for m in re.finditer(r":(?=\s|$)", V[r]):
            if offen + sum((z in AUF) - (z in ZU) for z in V[r][:m.start()]) >= len(AUF):
                continue
            nach = V[r][m.end():].strip() or (V[R[i + 1]] if i + 1 < len(R) else "")
            vor = re.split(rf"[.!?;:{AUF}{ZU}]", V[r][:m.start()])[-1]
            if nach.lstrip("⟦")[:1] not in AUF and EINLEITUNG.search(vor) and not KEINE.search(vor) and r not in OHNE:
                yield f"{r}: nach «{vor.strip()[-50:]}:» beginnt eine Rede ohne Anführungszeichen"


def pruefe(T, kapitel=None):
    fehler, kapitel = [], kapitel or kapitelzahl()
    for (b, l), V in sorted(T.items()):
        if e := ebenen(V, kapitel.get(b)):
            fehler.append(f"{e} ({l})")
        if l == "DE":
            fehler += [f"{e} ({l})" for e in ohne_zeichen(V)]
        else:
            H = T.get((b, "DE"), {})
            fehler += [f"{r}: Zeichen {folge(H[r]) or 'keine'} (DE), {folge(t) or 'keine'} ({l})" for r, t in V.items() if r in H and not gleich(H[r], t)]
    return fehler


if __name__ == "__main__":
    T = {k: v for k, v in texte().items() if not sys.argv[1:] or k[0] in sys.argv[1:]}
    F = pruefe(T)
    for f in F:
        print("FAIL:", f)
    print(f"{len(F)} Fehler" if F else f"PASS: wörtliche Rede in {sum(map(len, T.values()))} Versen")
    sys.exit(bool(F))
