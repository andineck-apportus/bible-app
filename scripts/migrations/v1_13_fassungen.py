#!/usr/bin/env python3
"""v1.13: Archiv der Fassungen (data/versions/, docs/VERSIONIERUNG.md) aus der Git-Geschichte von main aufbauen und die früheren
Fassungen aus dem revision_log der Übersetzungen und Wortzuordnungen entfernen. Einmalig; ein zweiter Lauf ändert nichts.

Warum Git und nicht das revision_log: Ein Vergleich am 2026-12-27 zeigte, dass 331 von 1368 auf main veröffentlichten Ständen (alle
Züritüütsch) im revision_log fehlen oder dort nachträglich angepasst sind. Massgeblich ist, was auf main stand.
- Fassung = jeder Stand eines Datensatzes auf main (erste Elternlinie), dessen Inhalt sich vom vorigen unterscheidet.
- Datum = Tag, an dem er auf main kam (Schweizer Zeit).
- Grund = die Einträge, die mit diesem Stand neu ins revision_log kamen, sonst der Titel des Commits.
- Regelstand und Quellen: null, weil nicht belegt.
Das revision_log behält Datum und Grund; Zwischenstände, die nie auf main waren, stehen nur noch in der Git-Geschichte.
"""
import collections
import datetime
import json
import pathlib
import subprocess
import sys
import zoneinfo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import fassungen as F  # noqa: E402

REPO = pathlib.Path(__file__).resolve().parents[2]
BASIS = "b051475d3"   # Stand von main, auf dem der Umzug aufsetzt
git = lambda *a, **k: subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, check=True, **k).stdout

staende, kopf = collections.defaultdict(list), None
for z in git("log", "--first-parent", "-m", "--reverse", "--raw", "--no-abbrev", "--no-renames", "--format=@%h\t%cI\t%s", BASIS, "--",
             "data/translations", "data/alignments").decode().splitlines():
    if z.startswith("@"):
        h, t, titel = z[1:].split("\t", 2)
        tag = datetime.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(zoneinfo.ZoneInfo("Europe/Zurich")).date().isoformat()
        kopf = (h, tag, titel)
    elif z.startswith(":"):
        a, p = z.split("\t")
        if set(a.split()[3]) != {"0"}:
            staende[p].append((*kopf, a.split()[3]))
roh, blobs, i = git("cat-file", "--batch", input="\n".join(sorted({x[3] for L in staende.values() for x in L})).encode()), {}, 0
while i < len(roh):
    e = roh.index(b"\n", i)
    h, _, n = roh[i:e].split()
    blobs[h.decode()] = (e + 1, int(n))
    i = e + int(n) + 2
lies = lambda b: json.loads(roh[blobs[b][0]:sum(blobs[b])])

n = zahl = vorher = nachher = 0
for p, r in F.alle():
    if "version" in r:
        continue
    vorher += p.stat().st_size
    neu, L, gesehen, tag0 = F.inhalt(r), [], set(), ""
    for h, tag, titel, b in staende[str(p.relative_to(F.ROOT))]:
        s = lies(b)
        neue = [e["change_de"] for e in s.get("revision_log", []) if (e["date"], e["change_de"]) not in gesehen]
        gesehen |= {(e["date"], e["change_de"]) for e in s.get("revision_log", [])}
        if L and F.inhalt(s) == L[-1][1]:
            continue
        tag0 = max(tag0, tag)
        grund = "Erste Fassung" if not L else "; ".join(dict.fromkeys(neue)) or titel
        L.append(({"date": tag0, "process": None, "sources": None, "change_de": grund, "commit": h}, F.inhalt(s)))
    assert L and L[-1][1] == neu, f"{r['id']}: Datei weicht von {BASIS} ab"
    Z = [{**a, "sha": F.pruefsumme(s), "next": F.pruefsumme(L[k + 1][1]), "back": F.unterschied(L[k + 1][1], s)} for k, (a, s) in enumerate(L[:-1])]
    r["version"] = L[-1][0]
    if r.get("revision_log"):
        r["revision_log"] = [{k: v for k, v in e.items() if k != "previous"} for e in r["revision_log"]]
    assert F.inhalt(r) == neu, r["id"]
    F.schreibe_zeilen(r["id"], Z)
    F.ersetze(p, json.dumps(r, ensure_ascii=False, indent=2) + "\n")
    nachher += p.stat().st_size + (F.archiv(r["id"]).stat().st_size if Z else 0)
    n, zahl = n + 1, zahl + len(Z)
print(f"PASS: {n} Datensätze, {zahl} frühere Fassungen im Archiv, {vorher / 1e6:.1f} MB -> {nachher / 1e6:.1f} MB")
