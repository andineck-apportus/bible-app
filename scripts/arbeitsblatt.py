#!/usr/bin/env python3
"""Arbeitsblatt zum Übersetzen: alles, was für ein Kapitel vorliegt, auf einmal (docs/UEBERSETZEN.md).

    python3 scripts/arbeitsblatt.py ACT.1            # ganzes Kapitel
    python3 scripts/arbeitsblatt.py GEN.4.1-GEN.4.8  # nur diese Verse
    python3 scripts/arbeitsblatt.py --begriffe ACT.1 # nur die bisherigen Wiedergaben der Wörter
    python3 scripts/arbeitsblatt.py PHP.1 --ohne-mundart  # Mundart neu fassen: die Wiedergaben zeigen die Mundart dieses Buchs nicht

Ist das Blatt länger als LANG Zeichen, steht es in build/arbeitsblatt/ (nicht in Git) und die Ausgabe nennt die Datei: Lange
Befehlsausgaben werden sonst abgeschnitten.
Je Vers: der Urtext, jedes Wort mit seiner Nummer für die Wortzuordnung, Grundform, Grammatik und englischer Glosse aus
MACULA; dazu die Lesarten (SBLGNT-Apparat, Handschriften nach maschineller Zuordnung) bzw. die Stellen des UBS-Berichts und
geschriebene Formen (Ketiv). Am Schluss, wie die Wörter in den schon übersetzten Büchern wiedergegeben sind, damit gleiche
Begriffe gleich bleiben. Zeigt nur Vorhandenes aus dem Projekt; die Glossen sind Hilfen, keine Übersetzung.
"""
import collections
import contextlib
import io
import json
import pathlib
import re
import sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parent), str(pathlib.Path(__file__).resolve().parent / "authoring")]
import buch_text as B  # noqa: E402
import versbestand  # noqa: E402

D, lies = B.D, B.lies
LANG = 25000
FUNKTION = {"det", "conj", "prep", "pron", "ptcl", "particle", "conjunction", "preposition", "suffix", "pronoun", "article"}


grammatik = B.grammatik


def handschriften(ref):
    """Wortlaut der Abschriften (CNTR) zu einem aufgenommenen Vers: Der SBLGNT-Apparat sagt dazu nichts."""
    out, fehlt = [], []
    for p in sorted((D / "witness-texts").glob(f"CNTR-GA*-{ref.split('.')[0]}.json")):
        t = lies(p)["verses"].get(ref)
        name = p.name.split("-")[1].removeprefix("GA")
        if t is not None:
            (fehlt if t.strip("¶ ") in ("", "-") else out).append(name if t.strip("¶ ") in ("", "-") else f"{name}: {t}")
    return [f"   Handschrift {x}" for x in out] + ([f"   Fehlt an dieser Stelle in: {', '.join(fehlt)}"] if fehlt else [])


def wort(n, t, a):
    glosse = a.get("gloss") or a.get("gloss_cherith_en") or a.get("gloss_berean") or ""
    form = a.get("lemma", "")
    return f"{n} {t['word']}" + (f" ‹{form}›" if form and form != t["word"] else "") + f" {a.get('morph', '')} {glosse}".rstrip()


def lesarten(code, kap):
    """{Vers: [Zeilen]} – Lesarten des Apparats mit Ausgaben und, soweit zugeordnet, Handschriften."""
    zeugen = collections.defaultdict(lambda: collections.defaultdict(list))
    for p in (D / "witness-readings").glob(f"WREAD-CNTR-{code}-{kap:03d}-*.json"):
        for e in lies(p)["entries"]:
            zeugen[e["variant"]][e.get("result")].append(e["source"].replace("WIT-GA-", "").replace("WIT-", "") + ("" if e.get("hand") in ("first", None) else "c") + ("(erg.)" if e.get("supplied") else ""))
    out = collections.defaultdict(list)
    for vid, v in sorted(B.lesarten(code).items()):
        if v["reference"].split(".")[1] == str(kap):
            teile = [f"{x['reading_id']} {x['text']} ({' '.join(x.get('sigla', []))}{' | Hss. ' + ' '.join(zeugen[vid][x['reading_id']]) if zeugen[vid][x['reading_id']] else ''})" for x in v["readings"]]
            out[v["reference"]].append(f"   Lesart {vid}: " + " · ".join(teile))
    return out


def strittig(code, kap):
    out = collections.defaultdict(list)
    for x, rs in B.strittig(code).items():
        for r in rs:
            if r.split(".")[1] == str(kap):
                out[r].append(f"   Strittig {x} – Bericht und alte Zeugen: python3 scripts/zeugen.py {r}")
    p = D / f"tagged-alignments/TALIGN-TAHOT-{code}.json"
    for t, e in (lies(p)["entries"] if p.exists() else {}).items():
        k, v = int(t.split("-")[3]), int(t.split("-")[4])
        if k == kap and e.get("ketiv"):
            out[f"{code}.{kap}.{v}"].append(f"   Geschrieben (Ketiv) {e['ketiv'].get('text')}, gelesen (Qere) {e.get('qere')}, bei Wort {int(t.split('-')[5])}")
    return out


def wiedergaben(code, lemmata, ohne_mundart=False):
    """{Grundform: {Sprache: Counter der bisherigen Wiedergaben}} aus den Wortzuordnungen derselben Sprache des Urtexts.
    ohne_mundart: ohne die Mundart des Buchs code (docs/UEBERSETZEN.md, «Mundart neu fassen»)."""
    vor, out = B.buch(code)["vor"], {l: {"de": collections.Counter(), "gsw": collections.Counter()} for l in lemmata}
    je = collections.defaultdict(list)
    for p in (D / "alignments").glob("ALIGN-*-001.json"):
        a = lies(p)
        if a.get("source_basis") == B.buch(code)["ausgabe"]:
            je[a["source_tokens_set"].removeprefix(f"TOKSET-{vor}-")].append(a)
    for stelle, al in je.items():
        A = lies(D / "annotations" / f"MACULA-{vor}-{stelle}.json")["entries"]
        for a in al:
            lang = "gsw" if a["target_language"].startswith("gsw") else "de"
            if ohne_mundart and lang == "gsw" and stelle.startswith(code + "-"):
                continue
            for z in a["alignments"]:
                if z.get("target") and len(z["source_tokens"]) == 1:
                    l = A.get(z["source_tokens"][0], {}).get("lemma")
                    if l in out:
                        out[l][lang][z["target"]] += 1
    return out


def begriffe(code, kap, ohne_mundart=False):
    A = grammatik(code, kap)
    L = collections.Counter(a["lemma"] for t, a in A.items() if a.get("lemma") and a.get("pos") not in FUNKTION and a.get("class") not in FUNKTION)
    W, zeilen = wiedergaben(code, set(L), ohne_mundart), []
    neu = []
    for l in sorted(L, key=lambda x: (-L[x], x)):
        teile = [f"{lang}: " + ", ".join(f"{w} {n}×" for w, n in W[l][lang].most_common(4)) for lang in ("de", "gsw") if W[l][lang]]
        zeilen.append(f"  {l}  " + "  |  ".join(teile)) if teile else neu.append(l)
    return zeilen, neu


def zeilen_zu(teile, breite=600):
    """Wörter eines Verses auf Zeilen verteilen, damit keine abgeschnitten wird."""
    out = [""]
    for t in teile:
        if out[-1] and len(out[-1]) + len(t) > breite:
            out.append("")
        out[-1] += (" · " if out[-1] else "") + t
    return "\n".join("   " + z for z in out)


def main(args):
    aus = io.StringIO()
    with contextlib.redirect_stdout(aus):
        blatt(args)
    text = aus.getvalue()
    if len(text) <= LANG:
        return print(text, end="")
    p = B.ROOT / "build/arbeitsblatt" / (re.sub(r"[^A-Z0-9.-]", "", next(a for a in args if not a.startswith("--")).upper()) + ".txt")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print(f"Das Arbeitsblatt ist zu lang für eine Ausgabe. Ganz lesen (in Teilen, mit dem Lesewerkzeug): {p.relative_to(B.ROOT)} – {text.count(chr(10))} Zeilen, {len(text)} Zeichen")


def blatt(args):
    if not args:
        raise SystemExit(__doc__)
    nur_begriffe = "--begriffe" in args
    m = re.fullmatch(r"([1-3]?[A-Z]{2,3})\.(\d+)(?:\.(\d+)(?:-(?:[1-3]?[A-Z]{2,3}\.\d+\.)?(\d+))?)?", next(a for a in args if not a.startswith("--")).upper())
    if not m:
        raise SystemExit("Stelle wie ACT.1 oder GEN.4.1-GEN.4.8")
    code, kap = m[1], int(m[2])
    von, bis = int(m[3] or 1), int(m[4] or m[3] or 999)
    H = B.buch(code)
    if not nur_begriffe:
        _, toks, frei = B.urtext(code, kap)
        A, zusatz = grammatik(code, kap), (strittig if H["at"] else lesarten)(code, kap)
        fall = versbestand.bestand(code)
        print(f"# {H['name']} {kap} – {H['ausgabe']}, {H['verse'][kap - 1]} Verse. Zahl vor dem Wort = Nummer für {{n}}; (frei) = darf ohne Zuordnung bleiben" + ("" if H["at"] else "; Hss. mit (erg.) = an der Stelle ist mindestens ein Wort nur ergänzt, in data/witness-texts/ nachsehen (~ und + sind kein Beleg); c = Korrektur"))
        for v in range(von, min(bis, H["verse"][kap - 1]) + 1):
            r = f"{code}.{kap}.{v}"
            if r not in toks:
                print(f"\n{r}  nicht im Grundtext: {fall.get(r, '?')} (docs/VERSBESTAND.md)")
                continue
            w = sorted(toks[r].items(), key=lambda x: x[1]["position"])
            quelle = w[0][1].get("source_reference")
            print(f"\n{r}" + (f" (hebräisch {quelle})" if quelle and quelle != r else "") + "  " + "".join(t["text"] + (" " if t.get("after", None if H["at"] else " ") not in (None, "־") else "") for _, t in w).strip())
            if fall.get(r) == "aufgenommen":
                print("   Bestand: aufgenommen (docs/VERSBESTAND.md); Wörter nach Westcott-Hort, der SBLGNT hat den Vers nicht. Abschriften ohne Akzente, / und | sind Zeilenenden:")
                print("\n".join(handschriften(r)))
            if fall.get(r) in ("strich", "uneinig"):
                print(f"   Bestand: {fall[r]} (docs/VERSBESTAND.md)" + (" – in ⟦ ⟧" if fall[r] == "strich" else ""))
            print(zeilen_zu([wort(n, t, A.get(t["id"], {})) + (" (frei)" if n in frei.get(r, {}) else "") for n, t in w]))
            for z in zusatz.get(r, []):
                print(z)
    zeilen, neu = begriffe(code, kap, "--ohne-mundart" in args)
    print("\n# Bisherige Wiedergaben in den übersetzten Büchern (nur Einzelwörter)\n" + "\n".join(zeilen))
    print("\n# Noch nie übersetzt: " + ", ".join(neu))


if __name__ == "__main__":
    main(sys.argv[1:])
