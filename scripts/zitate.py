#!/usr/bin/env python3
"""Zitate in Erklärtexten wörtlich gegen den Bibeltext prüfen (docs/WEITERDENKEN.md, «Zitate wörtlich»).

Ein Zitat steht in «…» (innere Anführung ‹…›); Auslassungen mit «…». Es muss wörtlich in der Übersetzungsschicht der
Sprache stehen, in der der Erklärtext geschrieben ist: Hochdeutsch (Originalfeld `_de`) gegen die hochdeutsche
Arbeitsübersetzung, eine Lokalisierung gegen die Arbeitsübersetzung ihrer Sprache (z. B. Züritüütsch gegen die
Mundart-Schicht). Gesucht wird in den Versen der Stelle: Stellenmarken [[…]] im Text und die Stelle des Bezugs
(Texteinheit, Kapitel, Buch). Gross-/Kleinschreibung und Satzzeichen zählen nicht, Wörter und Wortformen schon.

Ergebnis je Zitat: «fehlt» (steht nicht im Text der Stelle) oder «unübersetzt» (Stelle in dieser Schicht nicht übersetzt
oder nicht bestimmbar; dann nur ein Hinweis). Benutzt von scripts/validate.py und den Autorenwerkzeugen.
Nur Standardbibliothek.
"""
import bisect
import re

import prose_refs
import refs

QUOTE_RE = re.compile(r"«([^«»]+)»")


def norm(s):
    return " " + re.sub(r"[^\w]+", " ", str(s).lower()).strip() + " "


def subject_ref(sid, records):
    """Stelle eines Bezugs: Texteinheit (range), Kapitel- bzw. Buch-Zusammenfassung (aus der ID), Kernanalyse (reference)."""
    r = records.get(sid) or {}
    if r.get("range") or r.get("reference"):
        ref = r.get("range") or r.get("reference")
        return ref if refs.is_canonical(ref) else None
    if sid.startswith("SUM-CH-"):
        b, c = sid[7:].rsplit("-", 1)
        return f"{b}.{int(c)}"
    if sid.startswith("SUM-BOOK-"):
        return sid[9:]
    return None


class Layers:
    """Arbeitsübersetzungen je Sprachgrundtag (de, gsw …): Verse und Index je Buch."""

    def __init__(self, records):
        self.text, self.index = {}, {}
        for r in records.values():
            if r.get("type") != "translation" or r.get("translation_kind") != "literal_original_working" or r.get("status") == "deprecated":
                continue
            lg = (r.get("language") or "de").split("-")[0]
            t = self.text.setdefault(lg, {})
            for k, v in (r.get("text_by_reference") or {}).items():
                t.setdefault(k, v)
        for lg, t in self.text.items():
            idx = self.index.setdefault(lg, {})
            for k in t:
                b, c, v = k.split(".")
                idx.setdefault(b, []).append(((int(c), int(v)), k))
            for b in idx:
                idx[b].sort()

    def verses(self, lang, ref):
        """Verse der Schicht in einem Bereich (Buch, Kapitel, Vers oder Bereich davon)."""
        try:
            (b, c1, v1), (_, c2, v2) = refs.parse(ref)
        except refs.RefError:
            return []
        lst = self.index.get(lang, {}).get(b, [])
        lo = (c1 or 0, v1 or 0)
        hi = (c2 if c2 is not None else 10**6, v2 if v2 is not None else 10**6)
        i = bisect.bisect_left(lst, (lo, ""))
        out = []
        while i < len(lst) and lst[i][0] <= hi:
            out.append(lst[i][1])
            i += 1
        return out


def check(fields, lang, layers, subject=None):
    """fields: {feld: text}. Gibt [(feld, zitat, 'fehlt'|'unübersetzt')] zurück."""
    texts = [t for t in fields.values() if isinstance(t, str)]
    if not any("«" in t for t in texts):
        return []
    ctx_refs = [m for t in texts for m in prose_refs.marks(t)] + ([subject] if subject else [])
    keys, gap = [], not ctx_refs
    for r in ctx_refs:
        vs = layers.verses(lang, r)
        gap = gap or not vs
        keys += vs
    t = layers.text.get(lang, {})
    hay = norm(" ".join(t[k] for k in dict.fromkeys(keys)))
    out = []
    for f, s in fields.items():
        if not isinstance(s, str):
            continue
        for q in QUOTE_RE.findall(s):
            parts = [p for p in re.split(r"…|\.\.\.", q) if norm(p).strip()]
            if not parts or all(norm(p) in hay for p in parts):
                continue
            out.append((f, q, "unübersetzt" if gap else "fehlt"))
    return out


def main(args):
    """Nach einer neuen Fassung: Welche Zitate im Bestand stammen aus dem früheren Lesetext und stehen so nicht mehr da?

        python3 scripts/zitate.py PHP                  # Lesetext in data/ gegen den von origin/main
        python3 scripts/zitate.py OBA --gegen v1.74    # gegen einen anderen Stand

    Sucht in allen Datensätzen (ohne Lesetexte, Wortzuordnungen und Versionen) und allen Autorendaten die Stellen in «…» und ‹…›
    ab drei Wörtern, die wörtlich im früheren Text des Buchs standen und im neuen fehlen. Kürzere Zitate und Nacherzählungen findet
    das nicht, die prüft eine Person bzw. Instanz."""
    import json
    import pathlib
    import subprocess
    root = pathlib.Path(__file__).resolve().parent.parent
    gegen = args[args.index("--gegen") + 1] if "--gegen" in args else "origin/main"
    args = [a for i, a in enumerate(args) if a != "--gegen" and (i == 0 or args[i - 1] != "--gegen")]
    if len(args) != 1 or not re.fullmatch(r"[1-3]?[A-Z]{2,3}", args[0].upper()):
        raise SystemExit(main.__doc__)
    code, alt, neu = args[0].upper(), {}, {}
    git = lambda *a: subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, check=True).stdout
    dateien = [p for p in git("ls-tree", "--name-only", gegen, "data/translations/").split() if re.search(rf"/TRANS-{code}-.*-WORKING\.json$", p)]
    for p in dateien:
        for ziel, r in ((alt, json.loads(git("show", f"{gegen}:{p}"))), (neu, json.loads((root / p).read_text(encoding="utf-8")))):
            if r.get("status") != "deprecated":
                ziel.setdefault((r.get("language") or "de").split("-")[0], []).extend((r.get("text_by_reference") or {}).values())
    alt, neu = ({k: norm(" ".join(v)) for k, v in x.items()} for x in (alt, neu))
    fremd = {"translations", "alignments", "versions", "annotations", "tokens", "apparatus", "witness-texts"}
    pfade = [p for o in sorted((root / "data").iterdir()) if o.is_dir() and o.name not in fremd for p in o.rglob("*.json")]
    pfade += [p for p in (root / "scripts/authoring").rglob("*") if p.suffix in (".py", ".json") and "texte_daten" not in p.parts]
    n = 0
    for p in pfade:
        text = p.read_text(encoding="utf-8")
        if "«" not in text and "\\u00ab" not in text:
            continue
        for q in dict.fromkeys(re.findall(r"[«‹]([^«»‹›]+)[»›]", text)):
            teile = [norm(t) for t in re.split(r"…|\.\.\.", q) if norm(t).strip()]
            if sum(len(t.split()) for t in teile) < 3:
                continue
            for lang in alt:
                if all(t in alt[lang] for t in teile) and not all(t in neu.get(lang, "") for t in teile):
                    n += 1
                    print(f"{p.relative_to(root)} ({lang}): «{q}»")
    print(f"{n} Zitate aus dem früheren Text von {code} ({gegen}) stehen nicht mehr wörtlich im neuen")


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])
