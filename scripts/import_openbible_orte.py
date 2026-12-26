#!/usr/bin/env python3
"""Orte je Vers für die Karte im Prototyp «Ebenen-Zoom» (Kapitel und Abschnitt) aus OpenBible.info Bible Geocoding Data.

Quelle: https://github.com/openbibleinfo/Bible-Geocoding-Data (CC BY 4.0, Namensnennung «OpenBible.info»). Übernommen wird je Ort
nur die wahrscheinlichste heutige Lage (höchster Wert in `modern_associations`) mit Koordinaten; Lagen, deren Koordinaten von
OpenStreetMap stammen (ODbL), werden weggelassen. Lage unter 100 von 1000 Punkten: weggelassen; unter 500: als «unsicher» markiert.
Die deutschen Namen stammen aus dem deutschen Text derselben Verse: zuerst der eigene Lesetext (data/translations, …-DE…),
sonst Luther 1912 (gemeinfrei). Je Vers wird das Wort genommen, das einem der englischen Namen am ähnlichsten ist.
Weicht der eigene Lesetext eines Kapitels vom üblichen Namen ab, steht dort sein Name (gleiche Schreibung wie im Text daneben).
Namen aus mehreren Wörtern («Sea of Galilee») trifft der Wortvergleich nicht: die wichtigsten stehen in HAND, «Valley of X» wird
«Tal X», «Wilderness of X» «Wüste X». Ohne passendes Wort bleibt der Ort weg (shortcut: rund 180 Orte, meist selten genannt;
für mehr eine Namensliste von Hand). Kleinteiliges (Tore, Bauten, Teiche, Bäume) fehlt, weil es auf der Karte nicht zu trennen ist.

Aufruf: python3 scripts/import_openbible_orte.py <Bible-Geocoding-Data> <deu-luther1912.osis.xml>   →  app/lesefluss/welt/ortsdaten.json
"""
import collections
import difflib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "app/lesefluss/welt/ortsdaten.json"
# Namen aus mehreren Wörtern, die der Wortvergleich nicht trifft (Schreibung wie im eigenen Lesetext, sonst üblicher Kartenname)
HAND = {"Sea of Galilee": "See von Galiläa", "Great Sea": "Mittelmeer", "Salt Sea": "Totes Meer", "Red Sea 1": "Rotes Meer",
        "Red Sea 2": "Rotes Meer", "Red Sea 3": "Rotes Meer", "Brook of Egypt": "Bach Ägyptens", "City of David": "Davidsstadt",
        "Waters of Merom": "Wasser von Merom", "Jordan Valley": "Jordantal",
        # Luther schreibt hier anders oder der Vergleich trifft nicht (Chittim, Cypern, Griechenland)
        "Cyprus": "Zypern", "Greece": "Griechenland", "Iconium": "Ikonion"}
VORSILBE = (("Valley of the ", "Tal "), ("Valley of ", "Tal "), ("Wilderness of ", "Wüste "))
KLEIN = {"gate", "structure", "district in settlement", "pool", "altar", "tree", "well", "field", "garden", "road", "rock", "people group"}
WORT = re.compile(r"[A-ZÄÖÜ][a-zäöüß]+(?:-[A-ZÄÖÜ]?[a-zäöüß]+)*")


def art(types):
    """0 Ort (Punkt mit Zahl), 1 Gebiet, 2 Gewässer: Gebiete und Gewässer stehen als Name auf der Karte, nicht als Punkt."""
    return 1 if "region" in types else 2 if {"river", "body of water"} & set(types) else 0


def norm(s):
    s = s.lower().replace("ä", "e").replace("ö", "o").replace("ü", "u").replace("ae", "e")
    for a, b in (("ph", "f"), ("th", "t"), ("ch", "k"), ("c", "k"), ("y", "i"), ("z", "s"), ("w", "v"), ("h", ""), ("-", "")):
        s = s.replace(a, b)
    return re.sub(r"(.)\1+", r"\1", s)


def bester(namen, text):
    """Das Wort im Vers, das einem der englischen Namen am ähnlichsten ist, mit Ähnlichkeit 0–1."""
    best = (0.0, None)
    for w in WORT.findall(text):
        if len(w) < 2:
            continue
        nw = norm(w)
        for n in namen:
            r = difflib.SequenceMatcher(None, n, nw).ratio()
            if r > best[0]:
                best = (r, w)
    return best


def grundform(zaehler):
    """Genitiv, «…land» und Bewohner auf die Grundform legen, wenn sie auch vorkommt (Jerusalems → Jerusalem, Ägyptenland →
    Ägypten, Midianiter → Midian)."""
    z = collections.Counter()
    for w, n in zaehler.items():
        for end in ("s", "land", "lands", "er", "ern", "iter", "itern"):
            if w.endswith(end) and w[: -len(end)] in zaehler:
                w = w[: -len(end)]
                break
        z[w] += n
    return z.most_common(1)[0][0] if z else None


def main(geo, luther):
    geo, luther = pathlib.Path(geo), pathlib.Path(luther)
    lut = dict(re.findall(r"<verse osisID='([^']+)'>([^<]*)", luther.read_text(encoding="utf-8")))
    eigen = {}
    for f in sorted((ROOT / "data/translations").glob("TRANS-*-DE*.json")):
        eigen.update(json.loads(f.read_text(encoding="utf-8")).get("text_by_reference", {}))
    modern = {}
    for line in (geo / "data/modern.jsonl").open(encoding="utf-8"):
        m = json.loads(line)
        modern[m["id"]] = m
    orte, verse, fehlt, namen_kap = [], collections.defaultdict(list), collections.Counter(), {}
    for line in (geo / "data/ancient.jsonl").open(encoding="utf-8"):
        a = json.loads(line)
        ma = a.get("modern_associations") or {}
        if not ma or not a.get("verses"):
            fehlt["ohne Lage"] += 1
            continue
        mid, best = max(ma.items(), key=lambda kv: kv[1]["score"])
        m = modern.get(mid, {})
        if best["score"] < 100 or not m.get("lonlat"):
            fehlt["Lage zu unsicher"] += 1
            continue
        if m.get("coordinates_source", {}).get("type") == "osm":
            fehlt["Koordinaten von OpenStreetMap"] += 1
            continue
        if set(a.get("types", [])) & KLEIN:
            fehlt["kleinteilig (Tor, Bau …)"] += 1
            continue
        namen = {norm(n) for n in a.get("translation_name_counts", {})} | {norm(re.sub(r" \d+$", "", a["friendly_id"]))}
        refs, z_eigen, z_lut, je_kap = [], collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter)
        for v in a["verses"]:
            it = v.get("instance_types", {})
            if sum(it.get(k, 0) for k in ("name", "combined", "partial", "people_group")) < 5:
                continue   # weniger als die Hälfte der zehn Übersetzungen nennt den Ort hier mit Namen
            ref = v["usx"].replace(" ", ".").replace(":", ".")
            refs.append(ref)
            if sum(it.get(k, 0) for k in ("name", "combined", "partial")) < 5:
                continue   # Name nur aus Versen, die den Ort selbst nennen, nicht seine Bewohner («Kanaaniter»)
            for text, z in ((eigen.get(ref), z_eigen), (lut.get(v["osis"]), z_lut)):
                if text:
                    r, w = bester(namen, text)
                    if r >= 0.72:
                        z[w] += 1
                        if z is z_eigen:   # Kapitelnamen nur aus dem eigenen Lesetext, den die App daneben zeigt
                            je_kap[ref.rsplit(".", 1)[0]][w] += 1
                        break   # eigener Lesetext vor Luther
        fid = a["friendly_id"]
        de = HAND.get(fid) or grundform(z_eigen) or grundform(z_lut)
        vorsilbe = next((d for e, d in VORSILBE if fid.startswith(e)), "")
        if de and not HAND.get(fid) and (" " in re.sub(r" \d+$", "", fid)) and not vorsilbe and not fid.startswith("Mount "):
            de = None   # Mehrwort-Name ohne Eintrag in HAND: das gefundene Wort ist meist nur ein Teil («Benjamin» für das Benjamintor)
        if not refs or not de:
            fehlt["kein deutscher Name im Text" if refs else "nur ohne Namen erwähnt"] += 1
            continue
        lon, lat = (round(float(x), 3) for x in m["lonlat"].split(","))
        de = vorsilbe + de
        i = len(orte)
        for kap, z in je_kap.items():   # Name, wie er in diesem Kapitel im Text steht, wenn er vom üblichen abweicht
            k = vorsilbe + grundform(z)
            if not HAND.get(fid) and not k.startswith(de):   # «Jerusalemer», «Jordans» bleiben beim üblichen Namen
                namen_kap.setdefault(kap, {})[str(i)] = k
        orte.append([de, lon, lat, 1 if best["score"] < 500 else 0, art(a.get("types", [])), a["id"]])
        for ref in refs:
            b, c, vv = ref.split(".")
            verse[f"{b}.{c}"].append([int(vv), i])
    # Fehlgriffe: ein anderer Ort im selben Vers (Zion → «Jerusalem») oder die Bewohner («der Nazarener»)
    andere = {o[0] for o in orte}
    namen_kap = {k: v for k, v in ((k, {i: n for i, n in v.items() if n not in andere and not n.endswith("er")}) for k, v in namen_kap.items()) if v}
    commit = subprocess.run(["git", "-C", str(geo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    out = {"quelle": f"OpenBible.info, Bible Geocoding Data (CC BY 4.0), github.com/openbibleinfo/Bible-Geocoding-Data, Commit {commit[:8]}; "
                     "deutsche Namen aus dem eigenen Lesetext bzw. Luther 1912 (gemeinfrei)",
           "felder": "Name, Länge, Breite, unsicher (1 = Lage unter 500 von 1000 Punkten), Art (0 Ort, 1 Gebiet, 2 Gewässer), OpenBible-ID",
           "orte": orte, "verse": {k: sorted(v) for k, v in sorted(verse.items())}, "namen": namen_kap}
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"PASS: {OUT.relative_to(ROOT)}: {len(orte)} Orte, {sum(len(v) for v in verse.values())} Nennungen in {len(verse)} Kapiteln, "
          f"{OUT.stat().st_size // 1024} KB; weggelassen: {dict(fehlt)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
