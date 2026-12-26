#!/usr/bin/env python3
"""Gemälde und Grafiken zu biblischen Szenen für den Teil «In der Kunst» im Prototyp «Ebenen-Zoom» (Kapitel und Abschnitt).

Quelle: Art Institute of Chicago (api.artic.edu). Übernommen werden nur Werke, die das Museum als gemeinfrei kennzeichnet
(`is_public_domain`); deren Bilder gibt es unter CC0 frei. (Das Metropolitan Museum sperrt automatische Abfragen, Stand 2026-11-29.) Die Bilder werden einmal geladen (400 px breit, mit `sips` auf JPEG-Qualität 70 verkleinert, nur macOS) und liegen in
app/zoom/kunst/; die Seite lädt beim Lesen nichts vom Museum.

Szenen: SZENEN unten, von Claude zusammengestellt (2026-11-29): englischer Suchbegriff, Muster für den Werktitel und die Verse, an
denen die Szene beginnt (Parallelstellen in allen Evangelien). Ein Werk zählt nur, wenn sein Titel zum Muster passt; bevorzugt
werden Gemälde, dann Zeichnungen und Grafiken, höchstens drei je Szene, jeder Künstler einmal.
shortcut: Treffer nur über den Werktitel, nicht über Iconclass; Bilder stichprobenweise angesehen, nicht alle.

Aufruf: python3 scripts/zoom_kunst.py   →  app/zoom/kunst.json
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "app/zoom/kunst.json"
BILDER = ROOT / "app/zoom/kunst"
UA = {"User-Agent": "atmo-bible-prototype", "AIC-User-Agent": "atmo-bible-prototype"}

# (Suchbegriff, Muster für den Titel, Anfangsverse)
SZENEN = [
    ("Ruth and Naomi", r"ruth.*naomi|naomi.*ruth", ["RUT.1.16"]),
    ("Ruth gleaning", r"ruth.*(glean|field)|ruth and boaz|boaz", ["RUT.2.3"]),
    ("Jonah thrown overboard", r"jonah.*(thrown|overboard|cast into the sea)", ["JON.1.15"]),
    ("Jonah and the whale", r"jonah.*(whale|cast up|fish)", ["JON.2.10"]),
    ("Jonah Nineveh", r"jonah.*ninev|ninev.*jonah", ["JON.4.5"]),
    ("Jonah gourd", r"jonah.*(gourd|vine|shade)", ["JON.4.6"]),
    ("Annunciation", r"annunciation(?! to the shepherds)", ["LUK.1.26"]),
    ("Visitation", r"visitation", ["LUK.1.39"]),
    ("Dream of Joseph", r"dream of (saint |st\. )?joseph|joseph'?s dream", ["MAT.1.20"]),
    ("Nativity", r"nativity", ["LUK.2.7"]),
    ("Annunciation to the Shepherds", r"^(?!.*abraham).*annunciation to the shepherds", ["LUK.2.8"]),
    ("Adoration of the Shepherds", r"adoration of the shepherds", ["LUK.2.16"]),
    ("Presentation in the Temple", r"presentation (of christ |of jesus )?in the temple", ["LUK.2.22"]),
    ("Christ among the Doctors", r"among the doctors|disputing with the doctors|christ in the temple|jesus in the temple", ["LUK.2.46"]),
    ("Adoration of the Magi", r"adoration of the (magi|kings)|three kings|magi", ["MAT.2.1"]),
    ("Flight into Egypt", r"flight into egypt", ["MAT.2.13"]),
    ("Massacre of the Innocents", r"massacre of the innocents|slaughter of the innocents", ["MAT.2.16"]),
    ("John the Baptist preaching", r"(saint |st\. )?john the baptist preaching|preaching of (saint |st\. )?john", ["MAT.3.1", "MRK.1.4", "LUK.3.3"]),
    ("Baptism of Christ", r"baptism of (christ|jesus)", ["MAT.3.13", "MRK.1.9", "LUK.3.21"]),
    ("Temptation of Christ", r"temptation of christ|christ tempted|temptation in the wilderness", ["MAT.4.1", "MRK.1.12", "LUK.4.1"]),
    ("Calling of Peter and Andrew", r"calling of (saints |st\. )?(peter|andrew)", ["MAT.4.18", "MRK.1.16"]),
    ("Miraculous Draught of Fishes", r"draught of fish|miraculous catch", ["LUK.5.4", "JHN.21.6"]),
    ("Sermon on the Mount", r"sermon on the mount", ["MAT.5.1"]),
    ("Christ healing the paralytic", r"paralytic|sick of the palsy", ["MAT.9.1", "MRK.2.1", "LUK.5.17", "JHN.5.5"]),
    ("Calling of Saint Matthew", r"calling of (saint |st\. )?matthew", ["MAT.9.9", "MRK.2.14", "LUK.5.27"]),
    ("Christ in the Storm on the Sea of Galilee", r"storm on the sea|calming the (storm|tempest)|stilling the (storm|tempest)|christ asleep", ["MAT.8.23", "MRK.4.35", "LUK.8.22"]),
    ("Raising of the Daughter of Jairus", r"jairus", ["MAT.9.18", "MRK.5.21", "LUK.8.40"]),
    ("Parable of the Sower", r"parable of the sower|sower.*parable", ["MAT.13.3", "MRK.4.3", "LUK.8.5"]),
    ("Salome head of John the Baptist", r"salome|beheading of (saint |st\. )?john|head of (saint |st\. )?john", ["MAT.14.6", "MRK.6.21"]),
    ("Feeding of the Five Thousand", r"five thousand|loaves and fishes|multiplication of the loaves", ["MAT.14.13", "MRK.6.32", "LUK.9.10", "JHN.6.1"]),
    ("Christ walking on the water", r"(christ|jesus|peter).*walk(ing|s) on the (water|sea)", ["MAT.14.22", "MRK.6.45", "JHN.6.16"]),
    ("Christ and the Canaanite woman", r"canaanite|woman of canaan|syrophoenician", ["MAT.15.21", "MRK.7.24"]),
    ("Christ giving the keys to Saint Peter", r"keys to (saint |st\. )?peter|giving the keys|delivery of the keys", ["MAT.16.13"]),
    ("Transfiguration", r"transfiguration", ["MAT.17.1", "MRK.9.2", "LUK.9.28"]),
    ("Tribute Money", r"tribute money|render unto caesar", ["MAT.17.24", "MAT.22.15", "MRK.12.13", "LUK.20.20"]),
    ("Christ blessing the children", r"blessing the children|suffer the little children|let the little children", ["MAT.19.13", "MRK.10.13", "LUK.18.15"]),
    ("Laborers in the Vineyard", r"(labou?rers|workers) in the vineyard", ["MAT.20.1"]),
    ("Christ healing the blind", r"(christ|jesus).*blind|healing (of )?the blind|bartimaeus", ["MAT.20.29", "MRK.10.46", "LUK.18.35", "JHN.9.1"]),
    ("Entry into Jerusalem", r"(christ'?s|jesus'?) entry into jerusalem|entry of christ into jerusalem|palm sunday", ["MAT.21.1", "MRK.11.1", "LUK.19.28", "JHN.12.12"]),
    ("Christ driving the money changers from the temple", r"money ?changers|cleansing of the temple|purification of the temple|driving (the )?(traders|merchants)", ["MAT.21.12", "MRK.11.15", "LUK.19.45", "JHN.2.13"]),
    ("Wise and Foolish Virgins", r"(wise|foolish) virgins", ["MAT.25.1"]),
    ("Last Judgment", r"last judg(e)?ment", ["MAT.25.31"]),
    ("Anointing at Bethany", r"house of simon|anointing (of christ|at bethany)|(magdalen|mary).*anoint", ["MAT.26.6", "MRK.14.3", "LUK.7.36", "JHN.12.1"]),
    ("Last Supper", r"last supper", ["MAT.26.20", "MRK.14.17", "LUK.22.14", "JHN.13.21"]),
    ("Agony in the Garden", r"agony in the garden|christ on the mount of olives|gethsemane", ["MAT.26.36", "MRK.14.32", "LUK.22.39"]),
    ("Betrayal of Christ", r"betrayal|arrest of christ|kiss of judas|taking of christ", ["MAT.26.47", "MRK.14.43", "LUK.22.47", "JHN.18.1"]),
    ("Denial of Saint Peter", r"denial of (saint |st\. )?peter|peter'?s denial", ["MAT.26.69", "MRK.14.66", "LUK.22.54", "JHN.18.15"]),
    ("Christ before Pilate", r"before pilate|pilate washing", ["MAT.27.11", "MRK.15.1", "LUK.23.1", "JHN.18.28"]),
    ("Ecce Homo", r"ecce homo", ["JHN.19.5"]),
    ("Mocking of Christ", r"mocking of christ|crowning with thorns|christ crowned with thorns", ["MAT.27.27", "MRK.15.16"]),
    ("Christ carrying the cross", r"carrying the cross|road to calvary|way to calvary|bearing the cross", ["MAT.27.32", "MRK.15.21", "LUK.23.26", "JHN.19.17"]),
    ("Crucifixion", r"crucifixion|christ on the cross", ["MAT.27.35", "MRK.15.24", "LUK.23.33", "JHN.19.18"]),
    ("Lamentation Entombment", r"entombment|deposition|descent from the cross|lamentation", ["MAT.27.57", "MRK.15.42", "LUK.23.50", "JHN.19.38"]),
    ("Holy Women at the Tomb", r"(holy )?women at the (tomb|sepulchre)|marys at the (tomb|sepulchre)|resurrection of christ", ["MAT.28.1", "MRK.16.1", "LUK.24.1", "JHN.20.1"]),
    ("Noli me tangere", r"noli me tangere", ["JHN.20.14"]),
    ("Supper at Emmaus", r"emmaus", ["LUK.24.13"]),
    ("Incredulity of Saint Thomas", r"incredulity|doubting thomas", ["JHN.20.24"]),
    ("Ascension of Christ", r"ascension", ["LUK.24.50"]),
    ("Good Samaritan", r"good samaritan", ["LUK.10.30"]),
    ("Christ in the House of Martha and Mary", r"martha and mary|mary and martha", ["LUK.10.38"]),
    ("Prodigal Son", r"prodigal son", ["LUK.15.11"]),
    ("Zacchaeus", r"zacch", ["LUK.19.1"]),
    ("Widow's Mite", r"widow'?s mite", ["MRK.12.41", "LUK.21.1"]),
    ("Marriage at Cana", r"(marriage|wedding) (at|feast at|in) cana", ["JHN.2.1"]),
    ("Christ and Nicodemus", r"christ and nicodemus|nicodemus.*(visit|night)", ["JHN.3.1"]),
    ("Christ and the Woman of Samaria", r"samaria|samaritan woman", ["JHN.4.5"]),
    ("Christ and the woman taken in adultery", r"(woman )?taken in adultery|adulteress", ["JHN.8.3"]),
    ("Lost sheep", r"lost sheep|christ.*good shepherd", ["JHN.10.11", "LUK.15.3", "MAT.18.12"]),
    ("Raising of Lazarus", r"lazarus", ["JHN.11.1"]),
    ("Christ washing the feet of the disciples", r"washing (of )?the feet|washes the feet", ["JHN.13.1"]),
]
MALEREI = re.compile(r"oil|tempera|panel|canvas|fresco|painting", re.I)


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)


def aic(q, muster):
    fields = "id,title,artist_title,date_display,image_id,classification_title,is_public_domain"
    d = get(f"https://api.artic.edu/api/v1/artworks/search?q={urllib.parse.quote(q)}&fields={fields}&limit=60")
    for x in d.get("data", []):
        t = x.get("title") or ""
        if "?" in t or " or " in t:   # Titel mit unsicherer Deutung («… (or The Marriage Feast at Cana?)») weglassen
            continue
        if x.get("is_public_domain") and x.get("image_id") and muster.search(t):
            yield {"t": x["title"], "k": x.get("artist_title") or "", "j": x.get("date_display") or "", "m": "Art Institute of Chicago",
                   "img": x["image_id"],
                   "url": f"https://www.artic.edu/artworks/{x['id']}", "mal": bool(MALEREI.search(x.get("classification_title") or ""))}


def bild(image_id):
    """Bild einmal laden und verkleinern; gibt den Pfad zurück, unter dem die Seite es findet."""
    f = BILDER / f"{image_id}.jpg"
    if not f.exists():
        req = urllib.request.Request(f"https://www.artic.edu/iiif/2/{image_id}/full/400,/0/default.jpg", headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            f.write_bytes(r.read())
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "70", str(f)], check=True, capture_output=True)
    return f"kunst/{f.name}"


def szene(s):
    q, muster, starts = s
    m = re.compile(muster, re.I)
    werke = []
    werke = list(aic(q, m))
    werke.sort(key=lambda w: (not w["mal"], not w["k"]))
    gewaehlt, kuenstler = [], set()
    for w in werke:
        if w["k"] in kuenstler and w["k"]:
            continue
        kuenstler.add(w["k"])
        w["j"] = re.sub(r"^(c\.|ca\.)\s*", "um ", w["j"]).replace("n.d.", "")
        w["img"] = bild(w["img"])
        gewaehlt.append({k: w[k] for k in ("t", "k", "j", "m", "img", "url")})
        if len(gewaehlt) == 3:
            break
    return {"q": q, "starts": starts, "werke": gewaehlt}


def main():
    BILDER.mkdir(exist_ok=True)
    with cf.ThreadPoolExecutor(6) as ex:
        out = list(ex.map(szene, SZENEN))
    leer = [s["q"] for s in out if not s["werke"]]
    benutzt = {w["img"].split("/")[1] for s in out for w in s["werke"]}
    for f in BILDER.iterdir():   # Bilder von Werken, die nicht mehr gewählt sind (Zwischenspeicher dieses Scripts)
        if f.name not in benutzt:
            f.unlink()
    out = [s for s in out if s["werke"]]
    OUT.write_text(json.dumps({"quelle": "Art Institute of Chicago, nur gemeinfreie Werke (Bilder CC0)",
                               "szenen": out}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"PASS: {OUT.relative_to(ROOT)}: {len(out)} Szenen, {sum(len(s['werke']) for s in out)} Werke; ohne Treffer: {leer}")


if __name__ == "__main__":
    main()
