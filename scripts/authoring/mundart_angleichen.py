"""Wendet die eindeutigen Mundartregeln (scripts/mundart.py, ersetze) auf den ganzen Bestand an: Bibeltext, Wortzuordnung, Lokalisierungen
und deren Quellen in scripts/authoring/. Regelwerk: docs/ZUERITUEUETSCH.md.

Aufruf: python3 scripts/authoring/mundart_angleichen.py --probe   (zeigt, was sich ändern würde)
        BIBLE_REVISION_DATE=… BIBLE_REVISION_REASON="…" python3 scripts/authoring/mundart_angleichen.py
Mit --ohne JDG bleiben die Dateien eines Buchs unberührt, an dem gerade jemand arbeitet; danach nochmals ohne diese Angabe laufen lassen.
Ein erneuter Lauf ändert nichts. Geändert wird nur die Schreibung; Formen, die vom Zusammenhang abhängen, stehen in EINZELN.
"""
import json
import multiprocessing
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import _lib  # noqa: E402
import mundart  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
OHNE = {"id", "type", "status", "tags", "reference", "language", "kind", "grc", "heb", "reading", "source", "source_tokens", "version",
        "revision_log", "knowledge", "terms_source", "gegengelesen"}
VERSCHMELZUNG = {("a", "s"): "as", ("i", "s"): "is", ("vo", "eme"): "vomene", ("zu", "eme"): "zumene", ("a", "eme"): "amene", ("i", "eme"): "imene", ("in", "eme"): "imene"}
# «will» heisst als Verb «wott», als Bindewort «wil»: In Hintergrund und Deutungen steht überall das Bindewort, sonst das Verb.
WILL = re.compile(r"\b([Ww])ill\b")
# Partizip ohne eindeutiges Hilfsverb davor («und bi füfzäh Täg bi ihm bliibe»)
EINZELN = [("und bi füfzäh Täg bi ihm bliibe", "und bi füfzäh Täg bi ihm blibe")]
# «Kammer» in der Einzahl heisst «d Chammer»; «i d Chammere» allein sagt nicht, ob eine oder mehrere gemeint sind. Darum steht hier der Zusammenhang
# (mit oder ohne Wortnummern), in dem der Grundtext die Einzahl hat.
_M = r"(?:\]?\{[\d,-]+\})?"
EINZAHL = re.compile(rf"((?:minere{_M} Frau|zu{_M} ire|s Ässe|Amnon|für si|Hinderhalt{_M} sind|Manne sitzed|sini Amme|d Amme){_M} \[?(?:i|us) de? "
                     rf"|chüele{_M} \[?|Öb d (?=Chammere es ))Chammere\b|(\bBette)chammere\b")
# Teile eines zusammengeschriebenen Worts («vorus{3}[gschickt]{4}») sind keine eigenen Wörter und bleiben, wie sie sind.
MARKE = re.compile(r"(\w+\{[\d,-]+\}(?=[\[\w])|\[[^\]]*\]\{[\d,-]+\}|~[\d,-]+\([^)]*\))")


def text(t, bindewort=False, ganz=True):
    """ganz=False: nur ein Stück eines Verses, Regeln mit Satzbezug (mundart.kontext) gelten dann nicht."""
    t = mundart.kontext(t) if ganz else mundart.en_vor_vokal(t)
    t = WILL.sub(lambda m: m.group(1) + ("il" if bindewort else "ott"), mundart.ersetze(t))
    for alt, neu in EINZELN:
        t = t.replace(alt, neu)
    return einzahl(t)


def einzahl(t):
    return EINZAHL.sub(lambda m: m.group(1) + "Chammer" if m.group(1) else m.group(2) + "chammer", t)


def auszeichnung(t):
    """Vers mit Wortzuordnung («Wort{3} [zwei Wörter]{4,5}»): Aus einem Wort können zwei werden, aus zweien eines."""
    if "{" not in t:
        return text(t)
    t = einzahl(mundart.kontext(t))
    def verschmilz(m):
        p, w = m.group(1), VERSCHMELZUNG.get((m.group(1).lower(), m.group(3)))
        w = w[:1].upper() + w[1:] if p[:1].isupper() else w
        return f"{w}{{{m.group(2)}}} [{m.group(4)}]{{{m.group(5)}}}" if m.group(4) else f"{w}{{{m.group(2)},{m.group(5)}}}"
    t = re.sub(r"\b([Aa]|[Ii]n?|[Vv]o|[Zz]u)\{([\d,-]+)\} \[(s|eme) ([^\]]+)\]\{([\d,-]+)\}",
               lambda m: verschmilz(m) if (m.group(1).lower(), m.group(3)) in VERSCHMELZUNG else m.group(0), t)
    teile = MARKE.split(t)
    for i, s in enumerate(teile):
        if i % 2:
            teile[i] = s if s[0] not in "[" else text(s, ganz=False)
        else:
            teile[i] = re.sub(r"\b([Ii]ne (?!und\b)(?:z )?[a-zäöü]+)(\{[\d,-]+\})", r"[\1]\2", text(s, ganz=False))
    # «wie alli», «wie s» (ohne Gleit-n), «bin ich», «chan ich» auch über die Wortnummern hinweg («Bi{2} ich{2}»)
    teile = [re.sub(r"\b([Ww])ien(\]?\{[\d,-]+\} \[?(?:s|alli|irgend|iifrig|imene)\b)", r"\1ie\2", "".join(teile))]
    return re.sub(r"\b(?:([Bb])i|([Cc]h)a)(\]?\{[\d,-]+\} \[?ich\b)", lambda m: (m.group(1) + "in" if m.group(1) else m.group(2) + "an") + m.group(3), "".join(teile))


def im_vers(ziel, vers):
    """Steht dieses Stück der Zuordnung als ganzes Wort im Vers?"""
    return re.search(rf"(?<!\w){re.escape(ziel)}(?!\w)", vers)


def felder(o, f, alles=False):
    """Alle Mundart-Zeichenketten eines Datensatzes; in Übersetzungen sind Felder auf _de hochdeutsch."""
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [felder(v, f, alles) for v in o]
    if isinstance(o, dict):
        return {k: v if k in OHNE or (k.endswith("_de") and not alles) else felder(v, f, alles) for k, v in o.items()}
    return o


def wie_im_vers(ziel, vers):
    """«eiget» und «zu ihm» in einem Stück des Verses so schreiben, wie sie im Vers stehen."""
    if re.search(r"\beiget\b", ziel):
        for form in ("eigene", "eigeni", "eiges"):
            neu = re.sub(r"\beiget\b", form, ziel)
            if all(im_vers(t.strip(), vers) for t in neu.split("…")):
                return neu
    if not im_vers(ziel, vers):   # «rüefe» mit Wenfall: «em Elija» → «de Elija»
        for a, b in mundart._WENFALL.items():
            neu = re.sub(rf"^{a}\b", b, ziel)
            if neu != ziel and im_vers(neu, vers):
                return neu
    if re.search(r"\b[Kk]ei\b", ziel):   # «kein Maa», «keis Huus»: nur, wenn das Stück mit einer einzigen Form im Vers steht
        formen = [f for f in (re.sub(r"\b([Kk])ei\b", rf"\1{w}", ziel) for w in ("ei", "ein", "eis")) if all(im_vers(t.strip(), vers) for t in f.split("…"))]
        ziel = formen[0] if len(formen) == 1 else ziel
    for a, b in (("zu ihm", "zuen em"), ("zuen em", "zu ihm")):
        if im_vers(a, ziel) and not im_vers(a, vers) and im_vers(b, vers):
            ziel = re.sub(rf"\b{a}\b", b, ziel)
    return ziel


def zuen_em(alt, neu, eintraege):
    """«zu» und «ihm» stehen in zwei Einträgen: die nächstgelegenen Paare nachführen. Gibt zurück, wie viele fehlen."""
    zahl = lambda t: len(re.findall(r"\bzuen em\b", t, re.I))
    offen = zahl(neu) - zahl(alt) - sum(zahl(e["target"]) - zahl(vorher) for e, vorher in eintraege)
    paare = sorted((abs(i - j), i, j) for i, (a, _) in enumerate(eintraege) for j, (b, _) in enumerate(eintraege)
                   if i != j and re.search(r"(?:^|\s)[Zz]u$", a["target"]) and re.match(r"ihm\b", b["target"]))
    weg = set()
    for _, i, j in paare:
        if offen > 0 and not {i, j} & weg:
            weg |= {i, j}
            offen -= 1
            eintraege[i][0]["target"] += "en"
            eintraege[j][0]["target"] = "em" + eintraege[j][0]["target"][3:]
    return offen


def zuordnung(alt, neu, rec):
    """Zuordnung nachführen: gleiche Regeln; verschmilzt ein Verhältniswort mit dem Artikel, geht der Artikel ans Verhältniswort."""
    E = rec["alignments"]
    fehlt = []
    vorher = {id(e): e.get("target") for e in E}
    for i, e in enumerate(E):
        v = e["reference"]
        if alt.get(v) == neu.get(v) or not e.get("target"):
            continue
        e["target"] = wie_im_vers(re.sub(r"\b([AaIi]) s$", r"\1s", text(e["target"], ganz=False)), neu[v])
        if "bliibe" in e["target"] and "bliibe" not in neu[v]:
            e["target"] = e["target"].replace("bliibe", "blibe")
        if "Chammere" in e["target"] and "Chammere" not in neu[v]:
            e["target"] = e["target"].replace("Chammere", "Chammer")
        for kurz, lang in (("bi", "bin"), ("Bi", "Bin"), ("cha", "chan"), ("Cha", "Chan"),   # «bin ich», «chan ich»
                           ("wien", "wie"), ("Wien", "Wie")):   # «wie alli»: Gleit-n nur vor er, es, em, en
            teile = [t.strip() for t in e["target"].split("…")]
            if kurz in " ".join(teile).split() and any(not im_vers(t, neu[v]) for t in teile):
                e["target"] = re.sub(rf"\b{kurz}\b", lang, e["target"])
        n = E[i + 1:i + 6]
        for (p, a), w in VERSCHMELZUNG.items():
            if e["target"].lower() == p and re.search(rf"\b{w}\b", neu[v], re.I) and re.search(rf"\b{p} {a}\b", alt[v], re.I):
                for x in n:
                    if x["reference"] == v and x.get("target") and (x["target"] == a or x["target"].startswith(a + " ")):
                        x["target"] = w if x["target"] == a else x["target"][len(a) + 1:]
                        e["target"] = w[:1].upper() + w[1:] if e["target"][:1].isupper() else w
                        break
    for v in {e["reference"] for e in E}:   # mehrere «kei» im Vers, aber nicht alle gleich: von Hand prüfen
        formen = set(re.findall(r"\bkei[ns]?\b", neu.get(v, "").lower()))
        if alt.get(v) != neu.get(v) and len(formen) > 1:
            fehlt += [(v, f"{e['target']} ({'/'.join(sorted(formen))}?)") for e in E if e["reference"] == v and re.search(r"\bkei\b", e.get("target") or "")
                      and sum(all(im_vers(t.strip(), neu[v]) for t in re.sub(r"\b([Kk])ei\b", rf"\1{w}", e["target"]).split("…")) for w in ("ei", "ein", "eis")) > 1]
    allein = re.compile(r"(?<![\w-])([Ee])$")   # «e» und das Wort danach stehen in zwei Einträgen: «en» vor Vokal
    for e in E:
        v = e["reference"]
        if v in neu and mundart._E_VOKAL.search(alt.get(v, "")) and e.get("target") and allein.search(e["target"]):
            if re.search(r"(?<![\w-])[Ee](?![\w-])", neu[v]):
                fehlt.append((v, e["target"] + " (e oder en?)"))
            else:
                e["target"] += "n"
    for v in {e["reference"] for e in E}:
        if v in neu and alt.get(v) != neu[v] and "zu ihm" in alt[v]:
            offen = zuen_em(alt[v], neu[v], [(e, vorher[id(e)]) for e in E if e["reference"] == v and e.get("target")])
            fehlt += [(v, "zuen em")] * max(offen, 0)
    for e in E:
        v = e["reference"]
        if alt.get(v) != neu.get(v) and e.get("target") and any(t not in neu[v] or im_vers(t, alt[v]) and not im_vers(t, neu[v]) for t in map(str.strip, e["target"].split("…")) if t):
            fehlt.append((v, e["target"]))
    return fehlt


OHNE_BUCH = sys.argv[sys.argv.index("--ohne") + 1] if "--ohne" in sys.argv else None


def frei(dateien):
    """Dateien ohne die des Buchs, das ausgenommen ist."""
    return sorted(f for f in dateien if not OHNE_BUCH or not re.search(rf"\b{OHNE_BUCH}\b", f"{f.parent.name} {f.name}"))


def _gsw(o, drin=False):
    """Schreibt in einer Quelldatei nur die Mundartfelder um."""
    if isinstance(o, str):
        return auszeichnung(o) if drin else o
    if isinstance(o, list):
        return [_gsw(v, drin) for v in o]
    if isinstance(o, dict):
        if o.get("wort") and o.get("de") == o.get("gsw"):   # Begriff eines Buchs, in beiden Sprachen gleich: fester Name («Jaar», [[PSA.132.6]])
            return o
        return {k: v if k in OHNE else _gsw(v, drin or k == "gsw" or k.endswith("_gsw")) for k, v in o.items()}
    return o


def _paare(a, b, paare):
    if isinstance(a, str):
        if a != b:
            paare[json.dumps(a, ensure_ascii=False)] = json.dumps(b, ensure_ascii=False)
    elif isinstance(a, list):
        for x, y in zip(a, b):
            _paare(x, y, paare)
    elif isinstance(a, dict):
        for k in a:
            _paare(a[k], b[k], paare)
    return paare


def quelle(f):
    """Quelldatei JSON: nur die geänderten Zeichenketten ersetzen, die Gestalt der Datei bleibt."""
    roh = f.read_text(encoding="utf-8")
    alt = json.loads(roh)
    neu = _gsw(alt, f.name.endswith(".gsw.json"))
    if neu == alt:
        return None
    for a, b in _paare(alt, neu, {}).items():
        assert a in roh, (f, a)
        roh = roh.replace(a, b)
    return f, roh


def nebeneinander(fn, dateien, stueck):
    """Das Umschreiben läuft in vier Prozessen; geschrieben wird nur im aufrufenden."""
    with multiprocessing.Pool(4) as P:
        yield from filter(None, P.imap(fn, dateien, chunksize=stueck))


def quellen():
    """Quelldateien: JSON mit gsw-Feldern und die älteren Python-Dateien (nur Zeilen in Mundart)."""
    A = ROOT / "scripts/authoring"
    yield from nebeneinander(quelle, [f for f in frei([*A.glob("kernanalysen_daten/*.json"), *A.glob("zusammenfassungen_daten/*.json"),
                                                      *A.glob("texte_daten/*/*.json")]) if not f.name.endswith(".de.json")], 12)
    for f in frei(A.glob("figuren_daten/*.txt")):   # Zeile «z» und der Name auf Züritüütsch im Kopf
        def eintrag(z):
            if z[:2] == "z ":
                return "z " + text(z[2:])
            k = z.split("|")
            return "|".join([*k[:4], text(k[4]), *k[5:]]) if z[:1] == "@" else z
        roh = f.read_text(encoding="utf-8")
        neu = "\n".join(eintrag(z) for z in roh.split("\n"))
        if neu != roh:
            yield f, neu
    mda = re.compile(r"\b(?:isch|hät|händ|nöd|gseit|öi|öis|vo|wänn|mir händ|söll)\b")
    for f in sorted([*A.glob("*.py"), *A.glob("weiterdenken_daten/*.py"), *A.glob("buecher/*.py")]):
        if f.name in ("mundart_angleichen.py", "nachtrag_handschriften_2026_12.py", "prozesse.py"):
            continue
        roh = f.read_text(encoding="utf-8")
        def zeile(z):
            if not mda.search(z):
                return z
            # nur Zeichenketten mit Mundart, damit hochdeutscher Text in derselben Zeile unberührt bleibt
            return re.sub(r'"(?:[^"\\]|\\.)*"', lambda m: auszeichnung(m.group(0)) if mda.search(m.group(0)) else m.group(0), z)
        neu = "\n".join(zeile(z) for z in roh.split("\n"))
        if neu != roh:
            yield f, neu


def lokalisierung(f):
    rec = json.loads(f.read_text(encoding="utf-8"))
    wil = bool(re.match(r"(?:L10N-GSW-ZH-)?(?:BG|INT)-", f.name))
    neu = {**rec, "fields": felder(rec["fields"], lambda t: text(t, wil), alles=True)}
    return (f, neu) if neu != rec else None


def uebersetzung(f):
    rec = json.loads(f.read_text(encoding="utf-8"))
    neu = felder(rec, text)
    for e, a in zip(neu.get("decisions", []), rec.get("decisions", [])):   # Zitat im Entscheid wie der Vers
        if e.get("target") and e.get("reference") in neu["text_by_reference"] and e["target"] != a["target"]:
            e["target"] = wie_im_vers(text(a["target"], ganz=False), neu["text_by_reference"][e["reference"]])
        if "bliibe" in e.get("target", "") and "bliibe" not in neu["text_by_reference"].get(e.get("reference"), "bliibe"):
            e["target"] = e["target"].replace("bliibe", "blibe")
    return f, rec, neu


def main(probe):
    n = {"Quellen": 0, "Übersetzungen": 0, "Wortzuordnungen": 0, "Lokalisierungen": 0}
    for f, neu in quellen():
        n["Quellen"] += 1
        if not probe:
            f.write_text(neu, encoding="utf-8")
    fehlt, verse = [], {}
    for f, rec, neu in nebeneinander(uebersetzung, frei((ROOT / "data/translations").glob("*GSW*.json")), 12):
        verse[rec["id"]] = (rec["text_by_reference"], neu["text_by_reference"])
        if neu != rec:
            n["Übersetzungen"] += 1
            if not probe:
                _lib.write(f, neu)
    for f in frei((ROOT / "data/alignments").glob("*GSW*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        neu = json.loads(json.dumps(rec))
        if rec["target_translation"] in verse:
            fehlt += zuordnung(*verse[rec["target_translation"]], neu)
        if neu != rec:
            n["Wortzuordnungen"] += 1
            if not probe:
                _lib.write(f, neu)
    for f, neu in nebeneinander(lokalisierung, frei((ROOT / "data/localizations/gsw-u-sd-chzh").glob("*.json")), 200):
        n["Lokalisierungen"] += 1
        if not probe:
            _lib.write(f, neu)
    print(", ".join(f"{k}: {v}" for k, v in n.items()))
    print(f"Zuordnungen ohne Entsprechung im Vers: {len(fehlt)}")
    for v, t in fehlt:
        print("  ", v, t)


if __name__ == "__main__":
    main("--probe" in sys.argv)
