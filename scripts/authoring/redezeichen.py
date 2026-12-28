#!/usr/bin/env python3
"""Anführungszeichen der wörtlichen Rede nach der Regel in docs/UEBERSETZEN.md («Wörtliche Rede») setzen, in beiden Sprachen.

Geändert werden nur Zeichen: Wortlaut und Wortzuordnung bleiben. STELLEN nennt, wo eine Rede beginnt, endet oder ein Zeichen
wegfällt; die Ebene («…», ‹…›, „…“) ergibt sich danach für das ganze Buch von selbst. Dieselbe Änderung geht in die
Übersetzung (data/translations) und in die Textquelle (texte_daten/*.json, *_text*.py). Nochmals ausgeführt ändert sich nichts.

Der Regelstand der Übersetzung bleibt, weil nur Zeichen ändern: BIBLE_PROCESS darum nicht setzen.
Aufruf: BIBLE_REVISION_REASON=… python3 scripts/authoring/redezeichen.py [--probe]
"""
import json
import os
import pathlib
import re
import sys

A = pathlib.Path(__file__).resolve().parent
ROOT = A.parent.parent
sys.path[:0] = [str(A), str(ROOT / "scripts")]
import _lib  # noqa: E402
import rede  # noqa: E402

ALLE = rede.AUF + rede.ZU
# Stelle | was | Wortlaut hochdeutsch | Wortlaut Züritüütsch. auf: vor diesem Wortlaut beginnt eine Rede («^» Versanfang); zu: nach ihm
# endet sie («$» Versende); weg: das Zeichen an dieser Stelle (bei einem Wortlaut: das davor) entfällt. «-»: in dieser Sprache nichts zu tun.
STELLEN = """
MAT.5.3 | auf | ^ | ^
MAT.6.9 | auf | Unser Vater | Öise Vatter
MAT.6.13 | zu | $ | $
MAT.7.27 | zu | $ | $
MAT.10.5 | auf | Geht nicht | Gönd nöd
MAT.10.42 | zu | $ | $
MAT.13.3 | auf | Siehe | Lueg
MAT.13.9 | zu | $ | $
MAT.13.11 | auf | Euch ist | Öi isch
MAT.13.23 | zu | $ | $
MAT.13.24 | auf | Das Reich | S Himmelriich
MAT.13.30 | zu | $ | $
MAT.13.31 | auf | Das Reich | S Himmelriich
MAT.13.32 | zu | $ | $
MAT.13.33 | auf | Das Reich | S Himmelriich
MAT.13.33 | zu | $ | $
MAT.13.37 | auf | Der, der | Dä, wo
MAT.13.50 | zu | $ | $
MAT.15.5 | auf | Opfergabe sei | -
MAT.15.5 | zu | bekommen könntest | -
MAT.18.3 | auf | Amen | Amen
MAT.18.20 | zu | $ | $
MAT.18.22 | auf | Ich sage dir | -
MAT.18.22 | weg | - | $
MAT.18.35 | zu | $ | -
MAT.19.30 | weg | $ | $
MAT.20.1 | weg | ^ | ^
MAT.21.27 | weg | $ | $
MAT.21.28 | weg | ^ | ^
MAT.22.4 | auf | Siehe, ich habe | Lueg, ich han
MAT.22.4 | zu | Hochzeitsfest! | Hochziitfäscht!
MAT.22.44 | auf | Setze dich | Sitz
MAT.22.44 | zu | lege | legge
MAT.23.2 | auf | Auf den Stuhl | Uf de Stuel
MAT.23.39 | zu | $ | $
MAT.24.4 | auf | Seht zu | Passed uuf
MAT.25.30 | zu | $ | $
MAT.25.46 | zu | $ | $
MRK.7.11 | auf | Korban – das | Was du vo mir
MRK.7.11 | zu | bekommen könntest | Opfergab
MRK.12.19 | auf | Wenn jemandes | Wänn öpperem
MRK.12.19 | zu | $ | $
MRK.12.36 | auf | Setze dich | Sitz
MRK.12.36 | zu | lege. | legge.
LUK.11.1 | auf | Herr, | Herr,
LUK.11.1 | zu | $ | $
LUK.11.2 | auf | Wenn ihr | Wänn ir
LUK.11.2 | auf | Vater, | Vatter,
LUK.11.4 | zu | $ | $
LUK.11.4 | zu | $ | $
LUK.12.19 | auf | Seele, du | Du häsch
LUK.12.19 | zu | fröhlich! | fröi di!
LUK.20.28 | auf | Wenn jemandes | Wänn öpperem
LUK.20.28 | zu | $ | $
LUK.20.42 | auf | Setze dich | Sitz
LUK.20.43 | zu | mache. | mache.
LUK.24.44 | auf | Alles muss | Alles mues
LUK.24.44 | zu | geschrieben steht. | gschribe staat.
JHN.6.36 | auf | Ihr habt | Ir händ
JHN.6.36 | zu | $ | $
JHN.6.65 | auf | Niemand | Niemer
JHN.6.65 | zu | gegeben ist. | gää isch.
JHN.9.41 | weg | $ | $
JHN.10.1 | weg | ^ | ^
JHN.10.34 | auf | Ihr seid | Ir sind
JHN.10.34 | zu | Götter | Götter
JHN.11.40 | auf | Wenn du | Wänn du
JHN.11.40 | zu | Gottes sehen | vo Gott
JHN.13.38 | weg | $ | $
JHN.14.4 | zu | $ | $
JHN.14.31 | weg | $ | $
JHN.16.16 | zu | $ | $
JHN.19.21 | auf | Ich bin König | Ich bi
JHN.19.21 | zu | der Juden. | vo de Jude.
2TH.3.10 | auf | Wenn jemand | Wänn öpper
2TH.3.10 | zu | $ | $
HEB.7.21 | auf | Du bist | Du bisch
HEB.7.21 | zu | Ewigkeit | Ewigkeit
GEN.42.14 | auf | Ihr seid | Ir sind
GEN.42.14 | zu | $ | $
RUT.2.9 | zu | $ | $
JON.2.4 | auf | Verstossen | Ich bi
JON.2.4 | zu | Augen. | Auge.
OBA.1.1 | auf | Steht auf | Stönd uuf
OBA.1.1 | zu | $ | $
OBA.1.3 | auf | Wer stürzt | Wär holt
OBA.1.3 | zu | $ | $
EXO.32.27 | weg | Legt euch das | Legged öi s
EXO.32.27 | weg | $ | $
NUM.20.14 | weg | Du kennst | Du kännsch
NUM.20.17 | weg | $ | $
NUM.22.16 | weg | Lass dich doch | Laa dich doch
NUM.22.17 | weg | $ | $
"""


# Hinweise und Entscheide, die das Fehlen der Zeichen begründet haben: bisher | neu
HINWEISE = """
steht ohne Anführungszeichen, wie in TRANS-MAT-006-005-015; Zitate in der Rede stehen in «». | steht als eine Rede in « », auch über die Kapitelgrenzen hinweg; Zitate darin stehen in ‹ ›.
D Red staat ohni Aafüerigszeiche wie im Vaterunser; Zitat i de Red stönd i «». | D Bärgpredig staat als ei Red i « », vo [[MAT.5.3]] bis [[MAT.7.27]]; Zitat drin stönd i ‹ ›.
Wie in [[MAT.6.5-MAT.6.15]] steht sie ohne äussere Anführungszeichen; Zitate innerhalb der Rede ([[MAT.6.31]], [[MAT.7.4]], [[MAT.7.21-MAT.7.23]]) stehen in «». | Sie steht in « », mit Zeichen nur an ihrem Anfang und Ende; Rede in der Rede ([[MAT.6.9-MAT.6.13]], [[MAT.6.31]], [[MAT.7.4]], [[MAT.7.21-MAT.7.23]]) steht in ‹ ›.
D Bärgpredig staat wie i [[MAT.6.5-MAT.6.15]] ohni üsseri Aafüerigszeiche; Zitat i de Red staat i «». | D Bärgpredig staat als ei Red i « », vo [[MAT.5.3]] bis [[MAT.7.27]]; Zitat drin stönd i ‹ ›.
steht wie die übrigen grossen Reden ohne äussere Anführungszeichen (wie [[MAT.6.5-MAT.6.15]]); wörtliche Rede in ihr steht in «…» ([[MAT.10.7]]). | steht wie jede wörtliche Rede in « »; Rede in ihr steht in ‹ › ([[MAT.10.7]]).
stehen wie die übrigen grossen Reden ohne äussere Anführungszeichen (wie [[MAT.6.5-MAT.6.15]]); die Redeeinleitung endet mit Doppelpunkt. Wörtliche Rede in der Rede steht in «…», darin ‹…› | stehen wie jede wörtliche Rede in «…»; die Redeeinleitung endet mit Doppelpunkt. Rede in der Rede steht in ‹…›, darin „…“
stönd wie di andere grosse Rede ohni üsseri Aafüerigszeiche; wörtlichi Red drin staat i «…», drin ‹…› | stönd wie jedi wörtlichi Red i «…»; Red drin staat i ‹…›, drin „…“
Wie alle grossen Reden steht sie ohne äussere Anführungszeichen (vgl. [[MAT.6.5-MAT.6.15]]); Reden innerhalb des Gleichnisses stehen in « ». | Sie steht in « »; Reden innerhalb des Gleichnisses stehen in ‹ ›.
es beginnt hier mit einem eigenen öffnenden Anführungszeichen. | die Anführungszeichen schliessen darum erst am Ende des Gleichnisses.
Wie die übrigen grossen Reden (vgl. [[MAT.6.5-MAT.6.15]]) steht sie ohne äussere Anführungszeichen; wörtliche Rede innerhalb der Rede steht in «…». | Sie steht in « »; wörtliche Rede innerhalb der Rede steht in ‹…›.
staat wie di andere grosse Rede ohni üsseri Aafüerigszeiche; wörtlichi Red drin staat in «…». | staat i « »; wörtlichi Red drin staat in ‹…›.
wie die übrigen grossen Reden (vgl. [[MAT.6.5-MAT.6.15]]) steht sie ohne äussere Anführungszeichen, wörtliche Rede darin steht in «…». | sie steht in « », wörtliche Rede darin in ‹…›.
und staat ohni üsseri Aafüerigszeiche; wörtlichi Red drin staat in «…». | und staat i « »; wörtlichi Red drin staat in ‹…›.
diese Redeteile stehen ohne äussere Anführungszeichen, Zitate darin in «». | die Zeichen stehen darum nur am Anfang und am Ende der ganzen Rede ([[JHN.13.38]]–[[JHN.14.4]], [[JHN.14.23]]–[[JHN.16.16]]), Zitate darin in ‹ ›.
sind Fortsetzige vo de Red ohni nöi Iileitig und stönd ohni üsseri Aafüerigszeiche; Zitat drin stönd in «». | sind Fortsetzige vo de Red ohni nöi Iileitig; d Zeiche stönd drum nur am Aafang und am Änd vo de ganze Red, Zitat drin i ‹ ›.
Dann wäre der Satz Klage, nicht Zuversicht. Die Übersetzung folgt dem überlieferten Text. | Dann wäre der Satz Klage, nicht Zuversicht. Die Übersetzung folgt dem überlieferten Text. Wo der Gedanke endet, zeigt der Text nicht; das Anführungszeichen schliesst hier vor diesem «Doch».
dänn wär de Satz e Chlag. D Übersetzig folgt em überliferete Text. | dänn wär de Satz e Chlag. D Übersetzig folgt em überliferete Text. Wo de Gedanke ufhört, zeigt de Text nöd; s Zeiche staat da vor däm «Doch».
"""
HINWEISE = [[x.strip() for x in z.split(" | ")] for z in HINWEISE.strip().splitlines()]


def hinweise(o, treffer):
    """Dieselben Sätze in allen Textfeldern eines Datensatzes"""
    if isinstance(o, str):
        for alt, neu in HINWEISE:
            if alt in o and neu not in o:
                treffer.add(alt)
                o = o.replace(alt, neu)
        return o
    if isinstance(o, list):
        return [hinweise(x, treffer) for x in o]
    return {k: v if k == "text_by_reference" else hinweise(v, treffer) for k, v in o.items()} if isinstance(o, dict) else o


def setze(t, was, wo):
    """Ein Zeichen setzen oder wegnehmen; die Ebene stimmt erst nach ebnen."""
    if was == "weg":
        return re.sub(rf"^[{rede.AUF}]" if wo == "^" else rf"[{rede.ZU}]$" if wo == "$" else rf"[{rede.AUF}](?={re.escape(wo)})", "", t)
    if was == "auf":
        i = 0 if wo == "^" else t.index(wo)
        return t[:i] + "«" + t[i:]
    i = len(t) if wo == "$" else t.rindex(wo) + len(wo)
    return t[:i] + "»" + t[i:]


def ebnen(V):
    """Jedes Zeichen eines Buchs auf seine Ebene bringen"""
    n, neu = 0, {}
    for r in sorted(V, key=rede.schluessel):
        aus = []
        for z in V[r]:
            if z in rede.AUF:
                z, n = rede.AUF[n], n + 1
            elif z in rede.ZU:
                n -= 1
                assert n >= 0, f"{r}: Schluss ohne Anfang"
                z = rede.ZU[n]
            aus.append(z)
        neu[r] = "".join(aus)
    assert n == 0, f"{r}: am Ende des Buchs sind {n} Reden offen"
    return neu


def in_quelle(markup, neu):
    """Die Zeichen des neuen Texts in die Auszeichnung übertragen («[Seht zu]{7}, [dass niemand]{8,9} …»)."""
    kern = lambda t: re.sub(rf"[{ALLE}\s]", "", t)
    vor, k = {}, 0   # Zeichen nach dem k-ten Buchstaben (ohne Leerzeichen)
    for z in neu:
        if z in ALLE:
            vor[k] = vor.get(k, "") + z
        elif not z.isspace():
            k += 1
    # Stücke der Auszeichnung: Anmerkung, Klammer mit Nummern, Wort mit Nummern, einzelnes Zeichen
    stuecke = re.findall(r"~[\d,-]+(?:\([^)]*\))?|\[[^\]]*\]\{[^}]*\}|[^\s\[\]{}~]+?\{[^}]*\}|.", markup, re.S)
    aus, k = "", 0
    offen = lambda i: "".join(z for z in vor.pop(i, "") if z in rede.AUF)
    for s in stuecke:
        if s[0] == "~" or s.isspace():
            aus += s
            continue
        inhalt, nummern = re.fullmatch(r"\[?(.*?)\]?(\{[^}]*\})?", s, re.S).groups() if s.endswith("}") else (s, None)
        teil = ""
        for z in inhalt:
            if z in ALLE:
                continue
            if z.isspace():
                teil += z
                continue
            if k in vor:   # nur innerhalb eines Stücks oder vor seinem ersten Zeichen
                if teil or not nummern:
                    teil += vor.pop(k)
                else:
                    aus += vor.pop(k)
            teil += z
            k += 1
        schluss = vor.get(k, "")
        if schluss and schluss[0] in rede.ZU:   # Schlusszeichen gehören hinter das Stück, Anfangszeichen vor das nächste
            zu = "".join(z for z in schluss if z in rede.ZU)
            vor[k] = schluss[len(zu):]
            if not vor[k]:
                del vor[k]
        else:
            zu = ""
        aus += (f"[{teil}]{nummern}" if nummern and s[0] == "[" else teil + (nummern or "")) + zu if teil or nummern else zu
    aus += "".join(vor.values())
    assert _lib.parse(aus)[0] == neu, (markup, aus, _lib.parse(aus)[0], neu)
    assert [(p, kern(z), a) for p, z, a in _lib.parse(aus)[1]] == [(p, kern(z), a) for p, z, a in _lib.parse(markup)[1]], (markup, aus)
    assert kern(_lib.parse(aus)[0]) == kern(_lib.parse(markup)[0])
    return aus


def main(probe):
    if os.environ.get("BIBLE_PROCESS"):
        raise SystemExit("BIBLE_PROCESS nicht setzen: Der Regelstand der Übersetzung bleibt")
    T = rede.texte(ROOT)
    neu = {k: dict(V) for k, V in T.items()}
    S = [[x.strip() for x in z.split(" | ")] for z in STELLEN.strip().splitlines()]
    da = {b: fertig(T[b, "DE"], [s for s in S if s[0][:3] == b]) for b in {s[0][:3] for s in S}}
    for r, was, *wo in S:
        for l, w in zip(("DE", "GSW-ZH"), wo):
            if w != "-" and not da[r[:3]]:
                neu[r[:3], l][r] = setze(neu[r[:3], l][r], was, w)
    neu = {k: ebnen(V) if V != T[k] or rede.ebenen(V) else V for k, V in neu.items()}
    anders = {(r, l): (T[b, l][r], t) for (b, l), V in neu.items() for r, t in V.items() if t != T[b, l][r]}
    print(f"{len(anders)} Verse: " + ", ".join(f"{b} {l} {n}" for (b, l), n in sorted(zaehle(anders).items())))
    if probe:
        return anders
    # Textquellen
    gefunden = set()
    def ersetze(markup, l, r):
        rest = m[0] if (m := re.search(r"\s*~[\d,-]+\($", markup)) else ""   # Anmerkung steht als Name im Programm: «… ~4(" + SKIP_OTI»
        kopf = markup[:len(markup) - len(rest)]
        if (r, l) in anders and (t := _lib.parse(kopf)[0]) in anders[r, l]:
            gefunden.add((r, l))
            return in_quelle(kopf, anders[r, l][1]) + rest if t == anders[r, l][0] else markup
        return markup
    for f in sorted((A / "texte_daten").glob("*/*.json")):
        if (m := re.fullmatch(r"(\d{3})\.(de|gsw)", f.stem)) and f.parent.name in {r[:3] for r, _ in anders}:
            roh, l = f.read_text(encoding="utf-8"), {"de": "DE", "gsw": "GSW-ZH"}[m[2]]
            d = json.loads(roh)
            einzug = next((i for i in (1, 2, None) if json.dumps(d, ensure_ascii=False, indent=i).strip() == roh.strip()), 1)
            vers = {v: ersetze(t, l, f"{f.parent.name}.{int(m[1])}.{v}") for v, t in d["verse"].items()}
            if vers != d["verse"]:
                f.write_text(json.dumps({**d, "verse": vers}, ensure_ascii=False, indent=einzug) + ("\n" if roh.endswith("\n") else ""), encoding="utf-8")
    for f in sorted(A.glob("*_text*.py")):
        roh = f.read_text(encoding="utf-8")
        def zeile(m):
            t = m[3]
            for l in ("DE", "GSW-ZH"):
                t = ersetze(t, l, m[2]) if (m[2], l) in anders else t
            return m[1] + t + m[4]
        aus = re.sub(r'^(\s*"([1-3A-Z]{3}\.\d+\.\d+)": ")((?:[^"\\]|\\.)*)(")', zeile, roh, flags=re.M)
        for alt, neu_ in HINWEISE:   # im Programmtext kann ein Satz auf mehrere Zeilen verteilt sein
            muster = r'(?: |(?: "\n\s*"))'.join(map(re.escape, alt.split(" ")))
            aus = re.sub(muster, lambda m: m.group(0) if neu_ in aus else neu_, aus)
        if aus != roh:
            f.write_text(aus, encoding="utf-8")
    if fehlt := sorted(set(anders) - gefunden):
        print("Nicht in den Textquellen gefunden:", fehlt)
    # Übersetzungen
    treffer = set()
    for f in sorted((ROOT / "data/translations").glob("TRANS-*-WORKING.json")):
        l = rede.NAME.match(f.stem)[2] if rede.NAME.match(f.stem) else None
        rec = json.loads(f.read_text(encoding="utf-8"))
        if "text_by_reference" not in rec:   # Fassung einer einzelnen Lesart
            continue
        neu_rec = hinweise(rec, treffer)
        texte = {r: anders.get((r, l), (0, t))[1] for r, t in rec["text_by_reference"].items()}
        if {**neu_rec, "text_by_reference": texte} != rec:
            _lib.write(f, {**neu_rec, "text_by_reference": texte})
    # Wortzuordnung: dieselben Wörter; das Zeichen vor einem Wort gehört zum Text, nicht zur Zuordnung
    for f in sorted((ROOT / "data/alignments").glob("ALIGN-*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        l = "GSW-ZH" if "-GSW-ZH-" in f.stem else "DE" if "-DE-" in f.stem else None
        E = [zuordnung(e, neu.get((e["reference"][:3], l), {}).get(e["reference"], "")) for e in rec.get("alignments", [])] if l else []
        if E and E != rec["alignments"]:
            _lib.write(f, {**rec, "alignments": E})
    if anders and len(treffer) != len(HINWEISE):
        print("Hinweis nicht gefunden:", [a for a, _ in HINWEISE if a not in treffer])
    return anders


def zuordnung(e, text):
    if not isinstance(z := e.get("target"), str) or not re.search(f"[{ALLE}]", z):
        return e
    teile = []
    for t in z.split(" … "):
        if t not in text and (m := re.search(rf"[{ALLE}]*".join(re.escape(x) for x in t if x not in ALLE), text)):   # andere Ebene
            t = (text[m.start() - 1] if t[0] in rede.AUF else "") + m[0] + (text[m.end()] if t[-1] in rede.ZU else "")
        teile.append(t if t[0] != "‹" or re.search("›", t) else t[1:])
    return {**e, "target": " … ".join(teile)}


def fertig(V, stellen):
    """Ist das Buch schon angeglichen? Dann steht vor dem ersten «auf» ein Zeichen, bzw. alle Reden sind geschlossen."""
    for r, was, wo, _ in stellen:
        if was == "auf" and wo != "-":
            i = 0 if wo == "^" else V[r].index(wo)
            return V[r][i if wo == "^" else i - 1] in rede.AUF
        if was == "weg" and wo not in "-^$":
            return V[r][V[r].index(wo) - 1] not in rede.AUF
    return rede.ebenen(V) is None


def zaehle(anders):
    n = {}
    for r, l in anders:
        n[r[:3], l] = n.get((r[:3], l), 0) + 1
    return n


if __name__ == "__main__":
    main("--probe" in sys.argv)
