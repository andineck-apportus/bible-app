#!/usr/bin/env python3
"""Prüft die Liste der übrigen Menschen mit Namen und die Gegenprobe der Zuordnungen, auch mit eingebauten Fehlern: Jeder Fehler muss gemeldet werden.

    python3 scripts/test_menschen.py
"""
import collections
import copy
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/authoring")]
import menschen as m  # noqa: E402
import namensabgleich as ab  # noqa: E402

gut, schlecht = 0, []


def ok(name, wert, mehr=""):
    global gut
    if wert:
        gut += 1
    else:
        schlecht.append(f"{name} {mehr}")


D = m.Daten()
E, K, fehler, *_ = m.liste(D)
ok("Liste ohne Fehler erzeugt", not fehler, fehler[:5])
ok("NAMEREG-MENSCHEN.json ist aktuell", m.datensatz(E) == m.ZIEL.read_text(encoding="utf-8"), "(python3 scripts/authoring/menschen.py ausführen)")
ok("keine Fehler in der Liste", not (f := m.pruefe(D, E, K)), f[:5])

# Die geschriebene Liste für sich: Kennungen, Verwandtschaft in beide Richtungen, Zahlen
R = json.loads(m.ZIEL.read_text(encoding="utf-8"))
N = R["persons"]
ok("jeder Mensch steht nur an einer Stelle", not set(N) & set(D.P) and len({e["tipnr"] for e in N.values()}) == len(N) and not {e["tipnr"] for e in N.values()} & set(D.eigen))
da = lambda x: x in N or x in D.P
for k, e in N.items():
    for f, zurueck in (("father", "children"), ("mother", "children"), ("partners", "partners")):
        L = [e[f]] if f in ("father", "mother") and e.get(f) else e.get(f, [])
        for x in L:
            ok(f"{k}: {f} {x[0]} gibt es", da(x[0]))
            if x[0] in N:
                ok(f"{k}: {x[0]} nennt ihn auch", any(y[0] == k for y in N[x[0]].get(zurueck, [])))
    for x in e.get("children", []):
        ok(f"{k}: Kind {x[0]} nennt Eltern", da(x[0]) and (x[0] not in N or k in [y[0] for y in (N[x[0]].get("father"), N[x[0]].get("mother")) if y]))
    ok(f"{k}: Zeit oder Grund", bool(e.get("epoch")) != bool(e.get("undated")))
    ok(f"{k}: Text in beiden Sprachen mit Stelle", all("[[" in e["text"][s] for s in ("de", "gsw")))
ok("Zahlen im Kopf", R["counts"] == {"persons": len(N), "men": sum(e["gender"] == "m" for e in N.values()), "women": sum(e["gender"] == "w" for e in N.values())})

# Wen TIPNR führt, der ist da: bei uns mit eigenem Eintrag, in dieser Liste oder mit Grund ausgelassen
fehlt = [u for u, e in D.reg["persons"].items() if u not in D.eigen and u not in {x["tipnr"] for x in N.values()} and u not in D.regel["aus"] and any(n["kind"] not in ("unnamed",) for n in e["names"])]
ok("niemand fehlt ohne Grund", not fehlt, fehlt[:5])


def faelscht(name, aendere, suche):
    F = copy.deepcopy(E)
    aendere(F)
    L = m.pruefe(D, F, K)
    ok(f"gemeldet: {name}", any(suche in x for x in L), L[:3])


erst = lambda f: next(k for k, e in E.items() if f(e))
a = erst(lambda e: len(e["refs"]) == 1 and not e["other"] and not e["father"] and not e["children"] and e["gender"] == "m")
faelscht("Stelle ohne den Namen", lambda F: F[a]["refs"].append("GEN.1.1"), "steht nicht in GEN.1.1")
b = erst(lambda e: e["father"] and e["father"][0] in E and not e["other"])
faelscht("Kreis im Stammbaum", lambda F: F[F[b]["father"][0]].update(father=(b, True)), "Kreis im Stammbaum")
faelscht("Kind nennt die Eltern nicht", lambda F: F[F[b]["father"][0]]["children"].append((a, True)), f"Kind {a} nennt ihn nicht")
w = erst(lambda e: e["gender"] == "w")
faelscht("Frau als Vater", lambda F: F[b].update(father=(w, True)), "ist w")
p = erst(lambda e: any(x in E for x, _ in e["partners"]))
faelscht("Ehe nur auf einer Seite", lambda F: F[next(x for x, _ in F[p]["partners"] if x in F)].update(partners=[]), "nennt ihn nicht")
faelscht("derselbe Mensch zweimal", lambda F: F.update({"doppelt": dict(F[a], _uid=F[a]["_uid"])}), "seltener, als Menschen so heissen")
faelscht("unbekannte Zeit", lambda F: F[a].update(epoch="steinzeit"), "Epoche steinzeit")
faelscht("Mundart", lambda F: F[a]["text"].update(gsw="Er hät zwee Söhn."), "Mundart")
v = next(k for k, e in E.items() if e["_uid"] == "Haggedolim@Neh.11.14")   # «Sabdiël, der Sohn Haggedolims»: im Amt ist der Sohn
faelscht("Vater in einer Amtsliste als Beteiligter", lambda F: (F[v]["_rollen"].update({"NEH.11.14": "kopf"}), F[v].update(_uid="ohne Entscheid")), "nur als Vater, Sippe oder Hausherr")

c = erst(lambda e: e["epoch"] == "koenige" and e["father"] and e["father"][0] in E)
faelscht("Vater lebt nach dem Kind", lambda F: F[F[c]["father"][0]].update(epoch="gemeinden"), "steht in der späteren Zeit")
g = erst(lambda e: re.match(r"Sohn von [^ ]+ \(\[\[2SA", e["text"]["de"]))
faelscht("Stelle nennt den Vater nicht", lambda F: F[g]["text"].update(de=re.sub(r"\[\[.*?\]\]", "[[GEN.1.1]]", F[g]["text"]["de"], count=1)), "[[GEN.1.1]] nennt")
x = erst(lambda e: e["text"]["de"].startswith("Sohn von Michael, Vater von Berechja ([[1CH.6.39]], [[1CH.6.40]])"))
faelscht("Verwandter ohne Stelle", lambda F: F[x]["text"].update(de=F[x]["text"]["de"].replace("[[1CH.6.39]], ", "", 1)), "steht keine Stelle im Satz")
faelscht("unbetontes Fürwort nach Vorwort", lambda F: F[a]["text"].update(gsw="Nach im heisst en Ort."), "nach Vorwort «ihm, ihn»")
faelscht("Mehrzahl «Chönige»", lambda F: F[a]["text"].update(gsw="Eine vo de föif Chönig."), "in der Mehrzahl «Chönige»")

# Die Gegenprobe meldet genau die zwei Verwechslungen, mit denen sie begonnen hat
ok("Gegenprobe ohne Fehler", not (f := ab.pruefe()[0]), f[:3])
P, Z = ab.welt()
for pid, ref in (("maria", "MAT.27.56"), ("boas", "1KI.7.21")):
    vers, code = ab.verse_eigen()[0], "G3137G" if pid == "maria" else "H1162G"
    assert ref not in vers[pid], f"{pid} steht wieder bei {ref}"
    alt = {k: list(v) for k, v in Z.kennung.items()}
    for k in {k for k, n in ((k, m.grund(k)) for _, _, k in D.wort[ref]) if n == m.grund(code)}:
        Z.kennung[k] = [*Z.kennung.get(k, []), (ref, pid)]
    for f in (ab.verse_eigen, ab.pruefe):
        getattr(f, "cache_clear", lambda: None)()
    ok(f"gemeldet: {pid} bei {ref}", any(pid in x and ref in x for x in ab.pruefe()[0]), ab.pruefe()[0][:3])
    Z.kennung.clear()
    Z.kennung.update(alt)
    for f in (ab.verse_eigen, ab.pruefe):
        getattr(f, "cache_clear", lambda: None)()

# Ein Name, den nur unsere Übersetzung nennt, und ein Stammvater, dessen Kennung dem Stamm gilt
namen, alle = ab.verse_eigen()
echt = ab.verse_eigen
for pid, ref in (("mose", "EXO.33.18"), ("manasse", "NUM.32.40"), ("jakob", "1KI.18.36")):
    ab.verse_eigen = lambda: (namen, {**alle, pid: set(alle[pid]) - {ref}})
    ok(f"gemeldet: {pid} fehlt bei {ref}", any(x[0] == ref for x in ab.eingesetzt()))
for pid, ref in (("david", "1KI.3.1"), ("saul", "ISA.10.29")):   # «Davidsstadt», «Gibea Sauls»: der Ort, nicht der Mensch
    ab.verse_eigen = lambda: ({**namen, pid: set(namen[pid]) | {ref}}, {**alle, pid: set(alle[pid]) | {ref}})
    ok(f"gemeldet: {pid} bei {ref}", any(x[:2] == (ref, pid) for x in ab.ortsnamen()))
ab.verse_eigen = echt

if schlecht:
    sys.exit("\n".join(schlecht[:40]) + f"\nFEHLER: {len(schlecht)} von {gut + len(schlecht)}")
print(f"PASS: {gut} Prüfungen, {len(N)} Menschen")
