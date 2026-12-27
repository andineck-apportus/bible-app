#!/usr/bin/env python3
"""Import des Samaritanischen Pentateuchs (Text-Fabric-Datensatz DT-UCPH/sp) in die nicht kommerzielle Studienschicht.

Aufruf:
    python3 scripts/import_samaritanus.py --quelle ORDNER [--laden]
    ORDNER enthält die Merkmaldateien (*.tf) und issues.json; --laden holt fehlende Dateien des festgelegten Commits.

Quelle: github.com/DT-UCPH/sp, Fassung 7.5.1, Commit COMMIT. Lizenz CC BY-NC 4.0 (LICENSE, README und Kopf jeder Datei),
deshalb ausschliesslich in data-nc/. Das Metadatenfeld bei Zenodo (10694758, v3.4.1) nennt CC BY 4.0; README und
Dateiköpfe derselben Fassung sagen aber CC BY-NC 4.0. Massgeblich ist hier die engere Angabe der Urheber.
Die Prüfsummen stehen in SHA; bei einer Abweichung bricht der Lauf ab.

Ausgabe: data-nc/version-texts/SAMP-<BUCH>.json (witness_transcription), ein Datensatz je Buch Mose.
- verses: Text je Vers in der Zählung und Reihenfolge der Quelle. Zusätze des Samaritanus stehen beim Vers davor (z. B. das
  Garizim-Gebot in Ex 20,17); eine Umrechnung in die Navigationszählung (KJV) ist hier bewusst nicht enthalten.
- verse_gaps: Versnummern, die in der Quelle fehlen. verse_notes_de sagt, wo der Text steht, soweit bekannt.
- order_breaks: Stellen, an denen die Nummern in der Quelle nicht aufsteigen ([Vers davor, Vers danach]).
- witness_sections (nur Dtn): welcher Teil aus welcher Handschrift stammt.
- tal_florentin_readings: abweichende Lesarten der Ausgabe Florentin/Tal 2024 (vor allem MS Nablus 6), wie im Datensatz:
  text = hier, reading = dort («-»: dort fehlen die Wörter; insert_after: dort stehen nach diesem Wort zusätzliche),
  kind = maschinelle Einteilung der Quelle. tal_florentin_verse_numbers: dort anders gezählte Verse.
- source_notes_en: Anmerkungen der Herausgeber zu einzelnen auffälligen Wortformen (textual_issues/issues.json). «harmonized
  with the MT» betrifft dort nur die Wortangaben; die auffällige Form der Handschrift steht unverändert im Text.
Text: Zeichenfolge der Quelle (Merkmal sign), Konsonanten in hebräischer Quadratschrift. Abgleich mit den Wortformen
(g_cons_utf8 und trailer); bei einem Unterschied bricht der Lauf ab. Die Quelle kennzeichnet keine beschädigten, ergänzten
oder unsicheren Buchstaben; ob es in der Handschrift solche gibt, lässt sich aus den Daten nicht sagen.

Nicht importiert: Wortangaben (Grundform, Wortart, Bestimmung, Glosse, Satzteile), weil sie zu rund 92 % vom masoretischen
Text (BHSA) übertragen sind, und die Umschrift der samaritanischen Lesetradition (Ben-Hayyim), weil sie nur «with the
permission of the Academy of the Hebrew Language» enthalten ist.
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys
import unicodedata
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402

COMMIT = "eec6ab2249bea5a7e96a2e51c42de64fd0579f2a"
REPO = "https://github.com/DT-UCPH/sp"
TF = "tf/7.5.1"
SHA = {
    f"{TF}/oslots.tf": "ecd1bb36fe2f9c0eb7755faa17258a541905dcd6bcc8b43ad8a8016e5dd033ed",
    f"{TF}/book.tf": "4c3814bbe3e8b6dd0aff7f24c0836e5524a2ca4e949ab8eab6ca42edb395f44c",
    f"{TF}/chapter.tf": "2260ab4458fa126111097d1ff4e3dd980ac00514dbc6350166d58b3d620c65c8",
    f"{TF}/verse.tf": "189fa33391328a1e1bf700232d4a658e1d53ea67cbf9819a171bb932ffb4cbcb",
    f"{TF}/sign.tf": "bde7534335458a36a84b827afd3632021d74d8dbbc6f3e6292eb35331f0d83ec",
    f"{TF}/g_cons_utf8.tf": "a6dff090a4633c1bdce4db49b4be82dd58b33945156d6193de8b7fb480d5de58",
    f"{TF}/trailer.tf": "1d882410af37a4ca700053d43bb862b24331c49a30fe2b1ceb1087b5b40aa0bb",
    f"{TF}/var_ft_utf8.tf": "fa59360fcb9390a06c1e06bcb63f672b270d225b713dfeb2798b8574c808c0e1",
    f"{TF}/var_ft_type.tf": "b83fe15634b979b421635a09c1fa5b429c3c589509588b9789f8289ff9470bf6",
    f"{TF}/var_ft_span.tf": "1d92a61c3286ab4d34911b77b7c30aa29bd21cf947c15b858702f16e22261373",
    f"{TF}/verse_ft.tf": "adf0a951dae39c215af4cf21f0573edd160b9e5cd55dc242f713a308d87d8c7a",
    "textual_issues/issues.json": "4ca59fa5509ee52711d44b12157b8b04e4c342405f44cf9e0a5e83f5944cc233",
}
BOOKS = {"Genesis": "GEN", "Exodus": "EXO", "Leviticus": "LEV", "Numbers": "NUM", "Deuteronomy": "DEU"}
VERSES = {"GEN": 1533, "EXO": 1203, "LEV": 859, "NUM": 1289, "DEU": 957}
NOTES = {
    "GEN": {"GEN.30.36": "Enthält auch den Zusatz des Samaritanus nach diesem Vers, in der ursprünglichen Verseinteilung laut Quelle 36a–c."},
    "EXO": {"EXO.20.17": "Enthält nach dem Begehrensverbot das samaritanische Gebot, auf dem Garizim einen Altar zu bauen.",
            "EXO.26.35": "Enthält auch den Abschnitt über den Räucheraltar, der im hebräischen Text [[EXO.30.1-EXO.30.10]] ist.",
            "EXO.29.21": "Steht in der Quelle nach [[EXO.29.28]]."},
    "DEU": {"DEU.32.36": "In diesem Vers wechselt die Handschrift; die Stelle ist in der Quelle nicht bezeichnet.",
            "DEU.34.1": "Kürzere Beschreibung des Landes anstelle von [[DEU.34.1-DEU.34.3]] im hebräischen Text; die Verse 2 und 3 fehlen darum."},
}


def features(raw):
    """Text-Fabric-Merkmaldatei -> {knoten: wert}; Zeilen ohne Knotennummer gehören zum nächsten Knoten."""
    head, _, body = raw.decode("utf-8").partition("\n\n")
    out, n = {}, 0
    for line in body.removesuffix("\n").split("\n"):
        node, tab, value = line.rpartition("\t")
        if tab and "-" in node:
            a, b = map(int, node.split("-"))
            out.update((k, value) for k in range(a, b + 1))
            n = b
            continue
        n = int(node) if tab else n + 1
        out[n] = value
    return head, out


def slots(spec):
    """«5-9» -> (5, 9); Bücher, Kapitel, Verse und Wörter sind in dieser Quelle lückenlose Bereiche."""
    a, _, b = spec.partition("-")
    if "," in spec:
        sys.exit(f"ERROR: unterbrochener Bereich {spec}")
    return int(a), int(b or a)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quelle", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data-nc/version-texts")
    a = ap.parse_args()
    raw = {}
    for path, want in SHA.items():
        f = a.quelle / path.rsplit("/", 1)[1]
        if not f.exists():
            if not a.laden:
                sys.exit(f"ERROR: {f} fehlt (--laden)")
            f.write_bytes(urllib.request.urlopen(f"https://raw.githubusercontent.com/DT-UCPH/sp/{COMMIT}/{path}", timeout=120).read())
        raw[f.name] = f.read_bytes()
        got = hashlib.sha256(raw[f.name]).hexdigest()
        if got != want:
            sys.exit(f"ERROR: {f.name} hat SHA-256 {got}, erwartet {want}")
    F = {}
    for name, data in raw.items():
        if name.endswith(".tf"):
            head, F[name[:-3]] = features(data)
            if "NonCommercial" not in head and "CC BY-NC 4.0" not in head:
                sys.exit(f"ERROR: {name}: Lizenzangabe im Kopf fehlt oder ist geändert")
    needed = {*F["book"], *F["chapter"], *F["verse"], *F["g_cons_utf8"]}  # Satzglieder können unterbrochen sein, diese Knoten nicht
    span = {n: slots(F["oslots"][n]) for n in needed}
    sign = F["sign"]

    def text(first, last):
        return "".join(sign[i] for i in range(first, last + 1))
    # Wörter: Zeichenfolge gegen Wortform prüfen; Punkte für Schin und Sin sind Zutat des Datensatzes
    words = sorted(F["g_cons_utf8"])
    for w in words:
        form = re.sub("[\u05c1\u05c2]", "", unicodedata.normalize("NFKD", F["g_cons_utf8"][w])) + F["trailer"][w]
        if text(*span[w]) != form:
            sys.exit(f"ERROR: Wort {w}: Zeichen {text(*span[w])!r}, Wortform {form!r}")
    if any(b != a + 1 for a, b in zip(words, words[1:])):
        sys.exit("ERROR: Wortknoten nicht lückenlos")
    book_span = {BOOKS[F["book"][n]]: span[n] for n in F["book"]}
    chapters = sorted((span[n], int(c)) for n, c in F["chapter"].items())
    issues = json.loads(raw["issues.json"])
    digest = hashlib.sha256("".join(f"{k} {v}\n" for k, v in sorted(SHA.items())).encode()).hexdigest()
    a.ziel.mkdir(parents=True, exist_ok=True)
    total = 0
    for code, (b1, b2) in book_span.items():
        verses, order, verse_at, tf_numbers = {}, [], {}, {}
        for n in sorted(F["verse"]):
            s1, s2 = span[n]
            if not b1 <= s1 <= b2:
                continue
            chapter = [c for (x, y), c in chapters if x <= s1 and s2 <= y]
            if len(chapter) != 1:
                sys.exit(f"ERROR: Vers {n} liegt nicht in genau einem Kapitel")
            ref = f"{code}.{chapter[0]}.{int(F['verse'][n])}"
            refs.parse(ref)
            if ref in verses:
                sys.exit(f"ERROR: {ref} doppelt")
            t = text(s1, s2).strip()
            if not t or re.search(r"[^\u05d0-\u05ea ]|  ", t):
                sys.exit(f"ERROR: {ref}: unerwartete Zeichen in {t!r}")
            verses[ref] = t
            order.append(ref)
            verse_at.update((i, ref) for i in range(s1, s2 + 1))
            if n in F["verse_ft"]:
                tf_numbers[ref] = F["verse_ft"][n]
        if len(verses) != VERSES[code] or len(verse_at) != b2 - b1 + 1:
            sys.exit(f"ERROR: {code}: {len(verses)} Verse, {len(verse_at)} von {b2 - b1 + 1} Zeichen zugeordnet")
        key = {r: tuple(int(x) for x in r.split(".")[1:]) for r in order}
        last = {}
        for c, v in key.values():
            last[c] = max(last.get(c, 0), v)
        gaps = [r for c in sorted(last) for r in (f"{code}.{c}.{v}" for v in range(1, last[c] + 1)) if r not in verses]
        readings = []
        for w in sorted(F["var_ft_type"]):
            if span[w][0] not in verse_at:
                continue
            count = int(F["var_ft_span"][w])
            here = text(span[w][0], span[w + max(count, 1) - 1][1]).strip()
            e = {"ref": verse_at[span[w][0]], "kind": F["var_ft_type"][w], ("text" if count else "insert_after"): here,
                 "reading": F["var_ft_utf8"][w]}
            readings.append(e)
        out = a.ziel / f"SAMP-{code}.json"
        old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        rec = {"id": f"SAMP-{code}", "type": "witness_transcription", "status": "imported_unreviewed",
               "tags": ["TAG-TEXT-CRITICISM"], "witness": "WIT-SAMP-CBL751", "bibliographic_source": "SRC-SAMARITAN", "language": "he",
               "versification": "hebräisch, nach DT-UCPH/sp",
               "encoding": "Konsonantentext in hebräischer Quadratschrift (Unicode), ohne Vokale und Satzzeichen, Schin und Sin nicht unterschieden",
               "verse_count": len(verses), "word_count": sum(len(t.split()) for t in verses.values()),
               "source": {"url": REPO, "path": TF, "upstream_commit": COMMIT, "sha256": digest,
                          "sha256_note_de": "Prüfsumme über die Liste der Dateien und ihrer Prüfsummen (SHA in scripts/import_samaritanus.py).",
                          "license": "CC BY-NC 4.0 (Creative Commons Attribution-NonCommercial 4.0 International)",
                          "attribution": "Christian Canu Højgaard, Martijn Naaijer & Stefan Schorch, Text-Fabric Dataset of the Samaritan "
                                         "Pentateuch, https://doi.org/10.5281/zenodo.7734632; Text: Samaritanus-Projekt, Martin-Luther-Universität "
                                         "Halle-Wittenberg (Leitung Stefan Schorch). Lesarten Florentin/Tal: Moshe Florentin & Abraham Tal, The Samaritan "
                                         "Pentateuch, Open Book Publishers 2024, https://doi.org/10.11647/OBP.0415 (CC BY-NC 4.0).",
                          "changes_de": "Zeichen zu Versen zusammengefügt; Wortangaben, Satzgliederung und Umschrift der Lesetradition weggelassen; "
                                        "abweichende Lesarten von Florentin/Tal in ein eigenes Feld gestellt.",
                          "imported_at": (old.get("source") or {}).get("imported_at") or datetime.date.today().isoformat()},
               "verification_de": "Sekundärtranskription; nicht an der Handschrift geprüft. Die Quelle kennzeichnet keine beschädigten, ergänzten oder unsicheren Buchstaben."}
        if code == "DEU":
            rec["related"] = ["WIT-SAMP-GARIZIM1"]
            rec["witness_sections"] = [
                {"witness": "WIT-SAMP-CBL751", "from": "DEU.1.1", "to": "DEU.32.36", "note_de": "bis in den Vers hinein"},
                {"witness": "WIT-SAMP-GARIZIM1", "from": "DEU.32.36", "to": "DEU.34.12", "note_de": "ab der zweiten Vershälfte; ergänzt den Schluss, der in der ersten Handschrift nicht vorliegt"}]
        rec["verse_gaps"] = gaps
        rec["order_breaks"] = [[x, y] for x, y in zip(order, order[1:]) if key[y] < key[x]]
        if code in NOTES:
            missing = [r for r in NOTES[code] if r not in verses]
            if missing:
                sys.exit(f"ERROR: Anmerkung zu fehlendem Vers {missing}")
            rec["verse_notes_de"] = NOTES[code]
        notes = [{"ref": f"{code}.{s[1]}.{s[2]}", "note": i["explanation"], **({"resolved_in": i["resolved_in"]} if i.get("resolved_in") else {})}
                 for i in issues.values() for s in [i["section"]] if BOOKS[s[0]] == code]
        if notes:
            rec["source_notes_en"] = sorted(notes, key=lambda x: key[x["ref"]])
        if tf_numbers:
            rec["tal_florentin_verse_numbers"] = tf_numbers
        rec["tal_florentin_readings"] = readings
        rec["verses"] = verses
        out.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        total += len(verses)
        print(f"{code}{len(verses):6} Verse {rec['word_count']:6} Wörter  Lücken {gaps}  Reihenfolge {rec['order_breaks']}  "
              f"Lesarten Florentin/Tal {len(readings)}  Anmerkungen {len(notes)}  {out.stat().st_size / 1e6:.2f} MB")
    print(f"PASS: {len(book_span)} Bücher, {total} Verse")


if __name__ == "__main__":
    main()
