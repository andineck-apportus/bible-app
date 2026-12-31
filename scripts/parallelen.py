#!/usr/bin/env python3
"""Parallelverse im Alten Testament: gleicher oder fast gleicher hebräischer Wortlaut in einem anderen Kapitel, mit dem
Wortlaut unserer Übersetzung (docs/UEBERSETZEN.md, «Gleicher Urtext, gleicher Wortlaut»).

    python3 scripts/parallelen.py 2CH.6               # ganzes Kapitel
    python3 scripts/parallelen.py 2CH.6.14-2CH.6.21   # nur diese Verse
    python3 scripts/parallelen.py 2CH EZR --liste     # nur die Stellen, für ganze Bücher
    python3 scripts/parallelen.py 2CH.6 --abgleich    # gleiche hebräische Wörter, bei uns verschieden wiedergegeben

Je Vers: die ähnlichsten Verse mit dem Grad der Übereinstimmung (Konsonanten, 1.00 = gleich), was hier zusätzlich steht (+)
und was nur dort steht (–), und die Übersetzung dort: Hochdeutsch und Züritüütsch mit den Wortnummern jener Stelle, soweit sie
in scripts/authoring/texte_daten/ liegt. Die Nummern hier können andere sein: massgebend ist das Arbeitsblatt.
--abgleich braucht beide Stellen in scripts/authoring/texte_daten/ und zeigt nur, was zu prüfen ist: Ein Unterschied kann richtig
sein (anderer Satzbau, anderer Handelnder, Regel des Buchs).
Verglichen werden nur die Konsonanten; andere Vokale oder Satzteilungen zeigt das Werkzeug nicht. Aramäische und hebräische
Kapitel werden gleich behandelt.
Ist die Ausgabe lang, steht sie in build/parallelen/ (nicht in Git).
"""
import collections
import contextlib
import difflib
import functools
import io
import json
import pathlib
import re
import sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parent), str(pathlib.Path(__file__).resolve().parent / "authoring")]
import buch_text as B  # noqa: E402
import ot_books  # noqa: E402

LANG = 25000
AB, STUECK = 0.6, 18   # Übereinstimmung des ganzen Verses bzw. Länge des längsten gleichen Stücks (Konsonanten)
kons = lambda w: re.sub(r"[^א-ת]", "", w)


@functools.lru_cache(maxsize=None)
def verse():
    """{Stelle: [Wörter, nur Konsonanten]} für das ganze Alte Testament, nach den Wortlisten des Grundtexts."""
    out = {}
    for code in ot_books.TAGS:
        for p in sorted((B.D / "tokens").glob(f"WLC-{code}-*.json")):
            wort = collections.OrderedDict()
            for t in sorted(B.lies(p)["tokens"], key=lambda t: t["position"]):
                k = (t["reference"], t.get("word_no", t["position"]))
                wort[k] = wort.get(k, "") + kons(t["word"])
            for (r, _), w in wort.items():
                out.setdefault(r, []).append(w)
    return out


@functools.lru_cache(maxsize=None)
def nummern(ref):
    """Wortnummern (Positionen) je Wort von verse()[ref], in derselben Reihenfolge."""
    code, kap, _ = ref.split(".")
    out = collections.OrderedDict()
    for t in sorted(B.lies(B.D / "tokens" / f"WLC-{code}-{int(kap):03d}.json")["tokens"], key=lambda t: t["position"]):
        if t["reference"] == ref:
            out.setdefault(t.get("word_no", t["position"]), []).append(int(t["id"].rsplit("-", 1)[1]))
    return list(out.values())


gramme = lambda s: collections.Counter(s[i:i + 4] for i in range(len(s) - 3))


@functools.lru_cache(maxsize=None)
def register():
    g, idx = {}, collections.defaultdict(set)
    for r, w in verse().items():
        g[r] = gramme("".join(w))
        for x in g[r]:
            idx[x].add(r)
    return g, idx


def aehnlich(ref, hoechstens=3):
    """-> [(Grad, längstes gleiches Stück, Stelle)], beste zuerst; Verse desselben Kapitels zählen nicht."""
    (g, idx), hier = register(), "".join(verse()[ref])
    kap, zahl = ref.rsplit(".", 1)[0], collections.Counter()
    for x, n in g[ref].items():
        if len(idx[x]) < 400:   # sehr häufige Folgen («und er sagte») sagen nichts
            for r in idx[x]:
                if r.rsplit(".", 1)[0] != kap:
                    zahl[r] += min(n, g[r][x])
    out = []
    for r, _ in zahl.most_common(12):
        m = difflib.SequenceMatcher(None, hier, "".join(verse()[r]), autojunk=False)
        stueck = m.find_longest_match(0, len(hier), 0, len("".join(verse()[r]))).size
        if m.ratio() >= AB or stueck >= STUECK:
            out.append((m.ratio(), stueck, r))
    return sorted(out, reverse=True)[:hoechstens]


def unterschied(ref, r):
    """Wörter, die nur hier (+) bzw. nur dort (–) stehen, in der Reihenfolge des Textes."""
    a, b, plus, minus = verse()[ref], verse()[r], [], []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal":
            plus += [" ".join(a[i:j])] if j > i else []
            minus += [" ".join(b[k:l])] if l > k else []
    return (" + " + " | ".join(plus) if plus else "") + (" – " + " | ".join(minus) if minus else "") or " gleich"


@functools.lru_cache(maxsize=None)
def kapitel(code, kap, lang):
    p = B.SRC / code / f"{kap:03d}.{lang}.json"
    if p.exists():
        try:
            return B.lies(p)["verse"]
        except (json.JSONDecodeError, KeyError):   # ein anderer Bearbeiter schreibt gerade
            return {}
    out = {}
    for p in (B.D / "translations").glob(f"TRANS-{code}-{kap:03d}-*-{'DE' if lang == 'de' else 'GSW-ZH'}-*.json"):
        for v in B.lies(p).get("verses", []):
            out[str(v.get("reference", "")).rsplit(".", 1)[-1]] = v.get("text", "")
    return out


@functools.lru_cache(maxsize=None)
def wiedergabe(ref, lang):
    """{(Index des Worts, …): Wortlaut} aus der Eingabedatei, None ohne Eingabedatei."""
    code, kap, v = ref.split(".")
    if not (B.SRC / code / f"{int(kap):03d}.{lang}.json").exists() or v not in kapitel(code, int(kap), lang):
        return None
    wort = {n: i for i, ns in enumerate(nummern(ref)) for n in ns}
    out = collections.defaultdict(list)
    for pos, ziel, _ in B.parse(kapitel(code, int(kap), lang)[v])[1]:
        out[tuple(sorted({wort[n] for n in pos if n in wort}))].append(ziel)
    return out


def abgleich(ref, r, lang):
    """-> [(Wörter, hier, dort)]: gleiche Folgen ab zwei Wörtern, die verschieden wiedergegeben sind."""
    a, b, hier, dort, out = verse()[ref], verse()[r], wiedergabe(ref, lang), wiedergabe(r, lang), []
    if hier is None or dort is None:
        return []
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        if n < 2:
            continue
        links = lambda w, ab: {tuple(x - ab for x in k): " ".join(z) for k, z in w.items() if k and ab <= k[0] and k[-1] < ab + n}
        h, d = links(hier, i), links(dort, j)
        rand = {x - ab for w, ab in ((hier, i), (dort, j)) for k in w if k and not (ab <= k[0] and k[-1] < ab + n) for x in k}   # mit anderen Wörtern zusammen übersetzt
        anders = sorted({x for k in set(h) | set(d) if h.get(k, "").lower() != d.get(k, "").lower() for x in k} - rand)
        while anders:   # zusammenhängende Wörter in einer Zeile
            z = [anders.pop(0)]
            while anders and anders[0] == z[-1] + 1:
                z.append(anders.pop(0))
            zeile = lambda w: " ".join(w[k] for k in sorted(w) if set(k) & set(z)) or "(nicht für sich wiedergegeben)"
            out.append((" ".join(a[i + x] for x in z), zeile(h), zeile(d)))
    return out


def main(args):
    vergleich, liste, args = "--abgleich" in args, "--liste" in args, [a.upper() for a in args if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    aus = io.StringIO()
    with contextlib.redirect_stdout(aus):
        for a in args:
            m = re.fullmatch(r"([1-3]?[A-Z]{2,3})(?:\.(\d+)(?:\.(\d+)(?:-(?:[1-3]?[A-Z]{2,3}\.\d+\.)?(\d+))?)?)?", a)
            if not m or m[1] not in ot_books.TAGS:
                raise SystemExit("Stelle im Alten Testament wie 2CH.6, 2CH.6.14-2CH.6.21 oder 2CH")
            von, bis = int(m[3] or 1), int(m[4] or m[3] or 999)
            for ref in verse():
                c, k, v = ref.split(".")
                if c != m[1] or m[2] and k != m[2] or not von <= int(v) <= bis:
                    continue
                funde = aehnlich(ref)
                if vergleich:
                    for g, _, r in funde:
                        zeilen = [(lang, *x) for lang in ("de", "gsw") for x in abgleich(ref, r, lang)]
                        if zeilen:
                            print(f"{ref} = {r} ({g:.2f})")
                            for lang, w, h, d in zeilen:
                                print(f"  {lang}: {w}: «{h}» – dort «{d}»")
                    continue
                if liste:
                    if funde:
                        print(ref, " ".join(f"{r}:{g:.2f}" for g, _, r in funde))
                    continue
                print(f"\n{ref}" + ("" if funde else "  –"))
                da = next((n for n, (_, _, r) in enumerate(funde) if kapitel(r.split(".")[0], int(r.split(".")[1]), "de").get(r.split(".")[2])), 0)
                for n, (g, s, r) in enumerate(funde):
                    c2, k2, v2 = r.split(".")
                    print(f"  {r} {g:.2f}, längstes gleiches Stück {s} Buchstaben:{unterschied(ref, r)}")
                    for lang in ("de", "gsw") if n == da or g >= 0.75 else ():
                        t = kapitel(c2, int(k2), lang).get(v2)
                        print(f"    {lang}: {t or '(noch nicht übersetzt)'}")
    text = aus.getvalue().lstrip("\n")
    if len(text) <= LANG:
        return print(text, end="")
    p = B.ROOT / "build/parallelen" / (re.sub(r"[^A-Z0-9.-]", "", "_".join(args)) + ".txt")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print(f"Zu lang für eine Ausgabe. Ganz lesen (in Teilen, mit dem Lesewerkzeug): {p.relative_to(B.ROOT)} – {text.count(chr(10))} Zeilen, {len(text)} Zeichen")


if __name__ == "__main__":
    main(sys.argv[1:])
