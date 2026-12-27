#!/usr/bin/env python3
"""Import von Handschriften- und Editionstranskriptionen des CNTR für ein Buch.

Aufruf:
    python3 scripts/import_cntr_transcriptions.py MRK PFAD/transcriptions --upstream-commit <sha>

Quelle: github.com/Center-for-New-Testament-Restoration/transcriptions (Alan Bunning, Center for
New Testament Restoration), CC BY-SA 4.0. Format: Manuscript Encoding Specification (MES), eine Zeile
je Vers «BBCCCVVV text». Der Text wird unverändert übernommen (inklusive Zeilenumbrüchen «/»,
Korrekturen «x{…} {…}», Ergänzungen «~» usw.); er ist eine Sekundärtranskription des CNTR und keine
eigene Prüfung am Faksimile.

Ausgabe:
    data/witnesses/WIT-GA-<Nr>.json, WIT-TM-<Nr>    Metadaten der Handschrift (vorhandene bleiben unverändert)
    data/witness-texts/CNTR-<Kürzel>-<BUCH>.json    Transkription je Zeuge bzw. Ausgabe
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import cntr_zeugen  # noqa: E402
import versification  # noqa: E402
from nt_books import BOOKS, TAGS  # noqa: E402
BOOKNUM = {b: n for b, (_, n) in BOOKS.items()}
SOURCE = "SRC-CNTR-TRANSCRIPTIONS"
UPSTREAM = "https://github.com/Center-for-New-Testament-Restoration/transcriptions"

# Handschriften, deren Transkription importiert wird. Datierung nach gängiger Einordnung
# (INTF, Kurzgefasste Liste); nicht eigens am Katalog geprüft.
WITNESSES = {
    "01": {"symbol": "א", "name_de": "Codex Sinaiticus", "century": "IV", "date_de": "4. Jahrhundert",
           "material_de": "Pergament", "languages": ["grc"],
           "location_de": "Grösstenteils British Library London; Teile in Leipzig, St. Petersburg und im Katharinenkloster (Sinai)",
           "about_de": "Eine der ältesten vollständigen Bibelhandschriften; mehrere spätere Korrektoren haben den Text bearbeitet.",
           "facsimile": ["https://codexsinaiticus.org/"]},
    "02": {"symbol": "A", "name_de": "Codex Alexandrinus", "century": "V", "date_de": "5. Jahrhundert",
           "material_de": "Pergament", "languages": ["grc"], "location_de": "British Library London (Royal MS 1 D VIII)",
           "about_de": "Vollbibel; in den Evangelien steht der Text dem späteren byzantinischen Mehrheitstext nahe.",
           "facsimile": []},
    "03": {"symbol": "B", "name_de": "Codex Vaticanus", "century": "IV", "date_de": "4. Jahrhundert",
           "material_de": "Pergament", "languages": ["grc"], "location_de": "Biblioteca Apostolica Vaticana (Vat. gr. 1209)",
           "about_de": "Eine der ältesten fast vollständigen Bibelhandschriften; wichtige Grundlage vieler kritischer Ausgaben.",
           "facsimile": ["https://digi.vatlib.it/view/MSS_Vat.gr.1209"]},
    "04": {"symbol": "C", "name_de": "Codex Ephraemi Rescriptus", "century": "V", "date_de": "5. Jahrhundert",
           "material_de": "Pergament, später überschrieben (Palimpsest)", "languages": ["grc"],
           "location_de": "Bibliothèque nationale de France, Paris (Grec 9)",
           "about_de": "Der Bibeltext wurde abgeschabt und mit Schriften Ephräms des Syrers überschrieben; er ist daher stellenweise schwer lesbar.",
           "facsimile": []},
    "05": {"symbol": "D", "name_de": "Codex Bezae", "century": "V", "date_de": "um 400 bzw. 5. Jahrhundert",
           "material_de": "Pergament", "languages": ["grc", "lat"], "location_de": "Cambridge University Library (Nn. 2.41)",
           "about_de": "Zweisprachig griechisch-lateinisch; weicht oft eigenständig von anderen Handschriften ab.",
           "facsimile": ["https://cudl.lib.cam.ac.uk/view/MS-NN-00002-00041"]},
    "032": {"symbol": "W", "name_de": "Codex Washingtonianus", "century": "IV/V", "date_de": "4./5. Jahrhundert",
            "material_de": "Pergament", "languages": ["grc"],
            "location_de": "Smithsonian, National Museum of Asian Art (Freer), Washington",
            "about_de": "Evangelienhandschrift mit wechselndem Texttyp; in Markus teilweise eigenständig.",
            "facsimile": ["https://manuscripts.csntm.org/Manuscript/Group/GA_032"]},
    "059": {"symbol": "059", "name_de": "Majuskel 059", "century": "IV/V", "date_de": "4./5. Jahrhundert",
            "material_de": "Pergament", "languages": ["grc"], "location_de": "Österreichische Nationalbibliothek, Wien",
            "about_de": "Einzelblätter mit Teilen von Markus 15.", "facsimile": []},
    "0188": {"symbol": "0188", "name_de": "Majuskel 0188", "century": "IV", "date_de": "4. Jahrhundert",
             "material_de": "Pergament", "languages": ["grc"], "location_de": "Staatliche Museen zu Berlin",
             "about_de": "Ein Blatt mit Markus 11.", "facsimile": []},
    "0214": {"symbol": "0214", "name_de": "Majuskel 0214", "century": "IV/V", "date_de": "4./5. Jahrhundert",
             "material_de": "Pergament", "languages": ["grc"], "location_de": "Österreichische Nationalbibliothek, Wien",
             "about_de": "Fragment mit Markus 8.", "facsimile": []},
    "0315": {"symbol": "0315", "name_de": "Majuskel 0315", "century": "IV/V", "date_de": "4./5. Jahrhundert",
             "material_de": "Pergament", "languages": ["grc"], "location_de": "Laut INTF-Katalog",
             "about_de": "Kleines Fragment mit Markus 2.", "facsimile": []},
    "0232": {"symbol": "0232", "name_de": "Majuskel 0232 (P. Antinoopolis 12)", "century": "V/VI", "date_de": "5./6. Jahrhundert",
             "material_de": "Pergament", "languages": ["grc"], "location_de": "Oxford, Sackler Library",
             "about_de": "Blatt aus einem kleinen Codex mit Teilen des 2. Johannesbriefs.", "facsimile": []},
    "029": {"symbol": "T", "name_de": "Codex Borgianus (029)", "century": "V", "date_de": "5. Jahrhundert nach gängiger Einordnung",
            "material_de": "Pergament", "languages": ["grc", "cop"],
            "location_de": "Grösstenteils Biblioteca Apostolica Vaticana (Borg. copt. 109); weitere Blätter in anderen Sammlungen",
            "about_de": "Zweisprachige griechisch-koptische (sahidische) Evangelienhandschrift; erhalten sind Teile von Lukas und Johannes.",
            "facsimile": []},
    "0162": {"symbol": "0162", "name_de": "Majuskel 0162 (P. Oxyrhynchus 847)", "century": "III/IV", "date_de": "3./4. Jahrhundert nach gängiger Einordnung",
             "material_de": "Pergament", "languages": ["grc"], "location_de": "Metropolitan Museum of Art, New York; gefunden in Oxyrhynchos",
             "about_de": "Ein Blatt mit Johannes 2.", "facsimile": []},
    "0258": {"symbol": "0258", "name_de": "Majuskel 0258", "century": "IV", "date_de": "4. Jahrhundert nach gängiger Einordnung",
             "material_de": "Pergament", "languages": ["grc"], "location_de": "Laut INTF-Katalog",
             "about_de": "Kleines Fragment mit Johannes 10.", "facsimile": []},
    "0323": {"symbol": "0323", "name_de": "Majuskel 0323", "date_de": "Datierung siehe INTF-Katalog (nicht eigens geprüft)",
             "material_de": "Pergament", "languages": ["grc"], "location_de": "Laut INTF-Katalog",
             "about_de": "Fragment mit Teilen des Johannesevangeliums (nach der CNTR-Transkription).", "facsimile": []},
}
# Weitere Zeugen: Papyri (Gregory-Aland) und Texte auf Amuletten u. ä. (Trismegistos-Nummer, CNTR «class 2»).
# Angaben zu Datierung, Ort und Sammlung nach DCLP/papyri.info (TM-Datensätze), Stand 2026-10-12.
PAPYRI = {
    "P75": {"symbol": "𝔓75", "name_de": "Papyrus 75 (Bodmer XIV–XV)", "century": "III/IV",
            "date_de": "um 175–225 nach älterer Einordnung; neuere Studien schlagen das 4. Jahrhundert vor",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Biblioteca Apostolica Vaticana (Hanna Papyrus 1)",
            "about_de": "Einer der ältesten Textzeugen für Lukas und Johannes; steht dem Codex Vaticanus sehr nahe.",
            "facsimile": [], "catalog_docid": 10075},
    "P45": {"symbol": "𝔓45", "name_de": "Papyrus 45 (Chester Beatty I)", "century": "III",
            "date_de": "3. Jahrhundert", "material_de": "Papyrus", "languages": ["grc"],
            "location_de": "Chester Beatty Library, Dublin; ein Blatt in Wien",
            "about_de": "Früher Papyruscodex mit Teilen der vier Evangelien und der Apostelgeschichte; stark beschädigt.",
            "facsimile": [], "catalog_docid": 10045},
    "P32": {"symbol": "𝔓32", "name_de": "Papyrus 32 (P. Rylands 5)", "century": "II/III",
            "date_de": "um 200 nach gängiger Einordnung", "material_de": "Papyrus", "languages": ["grc"],
            "location_de": "John Rylands Library, Manchester",
            "about_de": "Ältester erhaltener Textzeuge des Titusbriefs: ein Blatt mit Teilen von Tit 1,11–15 und 2,3–8.",
            "facsimile": [], "catalog_docid": 10032},
    "P46": {"symbol": "𝔓46", "name_de": "Papyrus 46 (Chester Beatty II)", "century": "II/III",
            "date_de": "um 200 nach gängiger Einordnung (Vorschläge reichen von etwa 175 bis ins 3. Jahrhundert)",
            "material_de": "Papyrus", "languages": ["grc"],
            "location_de": "Chester Beatty Library, Dublin, und University of Michigan, Ann Arbor",
            "about_de": "Ältester erhaltener Codex mit Paulusbriefen; Philipper ist bis auf kleine Lücken erhalten.",
            "facsimile": [], "catalog_docid": 10046},
    "P15": {"symbol": "𝔓15/16", "name_de": "Papyrus 15 und 16 (P. Oxyrhynchus 1008 und 1009)", "century": "III/IV",
            "date_de": "3./4. Jahrhundert nach gängiger Einordnung", "material_de": "Papyrus", "languages": ["grc"],
            "location_de": "Ägyptisches Museum Kairo; gefunden in Oxyrhynchos",
            "about_de": "Die CNTR-Transkription führt unter «P15» auch das Blatt mit Phil 3,10–17 und 4,2–8, das in der Gregory-Aland-Liste als 𝔓16 (P. Oxy. 1009) gezählt wird; beide Blätter gelten als Teile desselben Codex.",
            "facsimile": [], "catalog_docid": 10015},
    "P9": {"symbol": "𝔓9", "name_de": "Papyrus 9 (P. Oxyrhynchus 402)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
           "material_de": "Papyrus", "languages": ["grc"], "location_de": "Harvard University, Houghton Library; gefunden in Oxyrhynchos",
           "about_de": "Kleines Blatt mit Teilen von 1 Joh 4; ältester Textzeuge des Briefs, in nachlässiger Schrift.",
           "facsimile": [], "catalog_docid": 10009},
    "P88": {"symbol": "𝔓88", "name_de": "Papyrus 88", "century": "IV", "date_de": "4. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Mailand, Università Cattolica",
            "about_de": "Doppelblatt mit Markus 2.", "facsimile": [], "catalog_docid": 10088},
    "P137": {"symbol": "𝔓137", "name_de": "Papyrus 137 (P. Oxyrhynchus 5345)", "century": "II/III",
             "date_de": "Ende 2. oder Anfang 3. Jahrhundert laut Erstedition (2018)", "material_de": "Papyrus", "languages": ["grc"],
             "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
             "about_de": "Kleines Fragment mit Markus 1; derzeit der älteste bekannte Textzeuge des Markusevangeliums.",
             "facsimile": [], "catalog_docid": 10137},
    "P66": {"symbol": "𝔓66", "name_de": "Papyrus 66 (Bodmer II)", "century": "II/III", "date_de": "um 200 nach gängiger Einordnung; vorgeschlagen wurden auch spätere Datierungen bis ins 4. Jahrhundert",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Fondation Martin Bodmer, Cologny (Genf); kleine Teile in der Chester Beatty Library, Dublin",
            "about_de": "Papyruscodex mit grossen Teilen des Johannesevangeliums (vor allem Kapitel 1–14); mit zahlreichen Korrekturen des Schreibers.", "facsimile": [], "catalog_docid": 10066},
    "P5": {"symbol": "𝔓5", "name_de": "Papyrus 5 (P. Oxyrhynchus 208 und 1781)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "British Library, London; gefunden in Oxyrhynchos",
            "about_de": "Reste eines Codex mit Teilen von Johannes 1, 16 und 20.", "facsimile": [], "catalog_docid": 10005},
    "P6": {"symbol": "𝔓6", "name_de": "Papyrus 6", "century": "IV", "date_de": "4. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Bibliothèque nationale et universitaire, Strassburg",
            "about_de": "Griechische Reste von Johannes 10–11 aus einer griechisch-koptischen Handschrift.", "facsimile": [], "catalog_docid": 10006},
    "P22": {"symbol": "𝔓22", "name_de": "Papyrus 22 (P. Oxyrhynchus 1228)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "University of Glasgow Library; gefunden in Oxyrhynchos",
            "about_de": "Reste einer Rolle mit Johannes 15–16.", "facsimile": [], "catalog_docid": 10022},
    "P28": {"symbol": "𝔓28", "name_de": "Papyrus 28 (P. Oxyrhynchus 1596)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Laut INTF-Katalog; gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 6.", "facsimile": [], "catalog_docid": 10028},
    "P39": {"symbol": "𝔓39", "name_de": "Papyrus 39 (P. Oxyrhynchus 1780)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Laut INTF-Katalog; gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 8.", "facsimile": [], "catalog_docid": 10039},
    "P52": {"symbol": "𝔓52", "name_de": "Papyrus 52 (P. Rylands 457)", "century": "II", "date_de": "2. Jahrhundert nach gängiger Einordnung; der genaue Zeitraum ist umstritten",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "John Rylands Library, Manchester",
            "about_de": "Kleines Fragment mit Johannes 18,31–33.37–38; oft als ältester bekannter Textzeuge des Neuen Testaments genannt.", "facsimile": [], "catalog_docid": 10052},
    "P90": {"symbol": "𝔓90", "name_de": "Papyrus 90 (P. Oxyrhynchus 3523)", "century": "II", "date_de": "2. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 18–19.", "facsimile": [], "catalog_docid": 10090},
    "P95": {"symbol": "𝔓95", "name_de": "Papyrus 95", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Biblioteca Medicea Laurenziana, Florenz",
            "about_de": "Fragment mit Johannes 5.", "facsimile": [], "catalog_docid": 10095},
    "P106": {"symbol": "𝔓106", "name_de": "Papyrus 106 (P. Oxyrhynchus 4445)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 1.", "facsimile": [], "catalog_docid": 10106},
    "P107": {"symbol": "𝔓107", "name_de": "Papyrus 107 (P. Oxyrhynchus 4446)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 17.", "facsimile": [], "catalog_docid": 10107},
    "P108": {"symbol": "𝔓108", "name_de": "Papyrus 108 (P. Oxyrhynchus 4447)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 17–18.", "facsimile": [], "catalog_docid": 10108},
    "P109": {"symbol": "𝔓109", "name_de": "Papyrus 109 (P. Oxyrhynchus 4448)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 21.", "facsimile": [], "catalog_docid": 10109},
    "P119": {"symbol": "𝔓119", "name_de": "Papyrus 119 (P. Oxyrhynchus 4803)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 1.", "facsimile": [], "catalog_docid": 10119},
    "P120": {"symbol": "𝔓120", "name_de": "Papyrus 120 (P. Oxyrhynchus 4804)", "century": "IV", "date_de": "4. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 1.", "facsimile": [], "catalog_docid": 10120},
    "P121": {"symbol": "𝔓121", "name_de": "Papyrus 121 (P. Oxyrhynchus 4805)", "century": "III", "date_de": "3. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 19.", "facsimile": [], "catalog_docid": 10121},
    "P122": {"symbol": "𝔓122", "name_de": "Papyrus 122 (P. Oxyrhynchus 4806)", "century": "IV/V", "date_de": "4./5. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Oxford, Sackler Library (Egypt Exploration Society); gefunden in Oxyrhynchos",
            "about_de": "Fragment mit Johannes 21.", "facsimile": [], "catalog_docid": 10122},
    "P134": {"symbol": "𝔓134", "name_de": "Papyrus 134", "century": "III/IV", "date_de": "3./4. Jahrhundert nach gängiger Einordnung",
            "material_de": "Papyrus", "languages": ["grc"], "location_de": "Laut INTF-Katalog",
            "about_de": "Fragment mit Johannes 1.", "facsimile": [], "catalog_docid": 10134},
}
AMULETS = {
    "64206": {"name_de": "P. Antinoopolis 2.54", "century": "III/IV", "date_de": "um 275–325",
              "material_de": "Papyrus, Miniaturformat", "location_de": "Oxford, Sackler Library (P. Ant. 54); gefunden in Antinoopolis (Ägypten)",
              "about_de": "Kleines Blatt mit dem Vaterunser, laut DCLP als Gebet/Amulett eingeordnet."},
    "64491": {"name_de": "P. Oxyrhynchus 60.4010", "century": "IV", "date_de": "4. Jahrhundert",
              "material_de": "Papyrus", "location_de": "Oxford, Sackler Library (P. Oxy. 4010); gefunden in Oxyrhynchos (Ägypten)",
              "about_de": "Vaterunser innerhalb eines Gebets, laut DCLP als Gebet/Amulett eingeordnet."},
    "64372": {"name_de": "Vaterunser auf Ton aus Megara", "century": "IV", "date_de": "4. Jahrhundert",
              "material_de": "Ton (Keramik)", "location_de": "Athen, Nationalmuseum 12227; gefunden in Megara (Griechenland)",
              "about_de": "Vaterunser auf Keramik; laut DCLP als Gebet/Amulett eingeordnet. Schreibweise stark nach Gehör (z. B. ειμιν statt ημιν)."},
    "64605": {"name_de": "P. Princeton 2.107", "century": "IV–VI", "date_de": "zwischen etwa 350 und 550",
              "material_de": "Papyrus", "location_de": "Princeton University Library (AM 8963); Ägypten",
              "about_de": "Amulett mit Bibelversen (u. a. Psalmen, Jesaja) und dem Anfang des Vaterunsers, frei und fehlerhaft wiedergegeben."},
    "61840": {"name_de": "P. Schøyen 1.16", "century": "V/VI", "date_de": "zwischen etwa 450 und 600",
              "material_de": "Papyrus", "location_de": "Oslo, Sammlung Schøyen (MS 244/4) bzw. Universitätsbibliothek (P. 1644); gefunden in Oxyrhynchos",
              "about_de": "Amulett mit Psalmversen und dem Vaterunser; laut DCLP Gebet/Amulett."},
    "61617": {"name_de": "PSI 6.719", "century": "VI", "date_de": "6. Jahrhundert",
              "material_de": "Papyrus", "location_de": "Florenz, Biblioteca Medicea Laurenziana; aus Oxyrhynchos",
              "about_de": "Amulett mit Psalmversen und dem Anfang des Vaterunsers."},
    "33368": {"name_de": "P. Erlangen Diospolis 1", "century": "IV", "date_de": "313–314",
              "material_de": "Papyrus", "location_de": "Universitätsbibliothek Erlangen; aus Diospolis Parva (Ägypten)",
              "about_de": "Ein Wirtschafts- und Rechnungsbuch; darin die Anfangsworte des Vaterunsers."},
}

# Ausgaben aus «critical texts»; ED-WH und ED-RP dienen auch dem Abgleich mit dem SBLGNT-Apparat.
EDITIONS = {"WH": "ED-WH", "RP": "ED-RP", "ST": "ED-ST", "KJTR": "ED-KJTR", "SR": "ED-SR"}

ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
ap.add_argument("book", choices=sorted(BOOKNUM))
ap.add_argument("repo", type=pathlib.Path)
ap.add_argument("--upstream-commit", required=True)
args = ap.parse_args()
if not re.fullmatch(r"[0-9a-f]{40}", args.upstream_commit):
    sys.exit("ERROR: --upstream-commit muss eine vollständige 40-stellige Git-SHA sein")
num = BOOKNUM[args.book]
today = datetime.date.today().isoformat()


def lines(path):
    """{buch: {stelle: text}} in der Zählung der Quelle (wie SBLGNT, ausser TAUSCH; für alle Dateien gleich).
    Steht ein Vers zweimal da (der Schreiber wiederholt einen Abschnitt, Röm 4,4–5 im Vaticanus, 1 Thess 2,13–14 im Sinaiticus),
    folgen beide Fassungen in der Reihenfolge der Handschrift aufeinander; die Stellen stehen in DOPPELT."""
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"(\d{2})(\d{3})(\d{3}) (.*)", line.strip())
        if not m or int(m[1]) not in BUCH:
            continue
        ref = f"{BUCH[int(m[1])]}.{int(m[2])}.{int(m[3])}"
        verses = out.setdefault(BUCH[int(m[1])], {})
        if ref in verses:
            DOPPELT.setdefault(path, set()).add(ref)
        verses[ref] = f"{verses[ref]} {m[4]}" if ref in verses else m[4]
    return out


def to_navigation(book, verses):
    """Zählung der Quelle -> Navigation (KJV), wortgenau: ({zielvers: text}, {zielvers: [quellverse]} nur für abweichende).
    Der vollständige Ausgabentext SR füllt fehlende Verse, damit die Regeln auch bei Bruchstücken gleich greifen."""
    verses = {TAUSCH.get(ref, ref): t for ref, t in verses.items()}
    muster = {TAUSCH.get(ref, ref): t for ref, t in MUSTER.get(book, {}).items()}
    words = {ref: t.split() for ref, t in {**muster, **verses}.items()}
    out, origin, folge = {}, {}, {ref: i for i, ref in enumerate(verses)}
    for dst, parts in versification.greek_words(book, words).items():
        parts = [(src, words[src][i]) for src, i, _ in parts if src in verses]
        if parts:
            out[dst] = " ".join(w for _, w in parts)
            srcs = [TAUSCH.get(src, src) for src in dict.fromkeys(src for src, _ in parts)]
            folge[dst] = min(folge[src] for src, _ in parts)
            if srcs != [dst]:
                origin[dst] = srcs
    n = sum(len(t.split()) for t in verses.values())
    if sum(len(t.split()) for t in out.values()) != n:
        sys.exit(f"ERROR: {book}: Wörter gehen bei der Umrechnung der Verszählung verloren")
    return dict(sorted(out.items(), key=lambda x: folge[x[0]])), origin   # Folge der Handschrift


# CNTR zählt Phil 1,16–17 wie die KJV («aus Eigennutz» zuerst), SBLGNT und Navigation umgekehrt (versification.TEXTFOLGE).
# Dass alle übrigen Verse der Ausgabe SR zum SBLGNT passen, prüft scripts/test_versification.py.
TAUSCH = {"PHP.1.16": "PHP.1.17", "PHP.1.17": "PHP.1.16"}
BUCH = {n: b for b, n in BOOKNUM.items()}
DOPPELT = {}
MUSTER = lines(args.repo / "critical texts" / "SR.txt")


def read(path):
    verses, origin = to_navigation(args.book, lines(path).get(args.book, {}))
    return path.read_bytes(), verses, origin


def umfang_de(path):
    """Umfang der Transkription über alle Bücher, mit Stellenmarken."""
    teile = []
    for book, verses in lines(path).items():
        refs = list(to_navigation(book, verses)[0])
        (_, c1, v1), (_, c2, v2) = refs[0].split("."), refs[-1].split(".")
        teile.append(f"[[{refs[0]}]]" if len(refs) == 1
                     else f"[[{refs[0]}-{refs[-1]}]]" if c1 == c2 and int(v2) - int(v1) + 1 == len(refs)
                     else f"{len(refs)} Verse zwischen [[{refs[0]}]] und [[{refs[-1]}]]")
    return "Die Transkription des CNTR enthält Text aus folgenden Stellen: " + "; ".join(teile) + "."


def scope(verses):
    chs = sorted({int(k.split(".")[1]) for k in verses})
    if len(chs) > 1:
        return f"{args.book}.{chs[0]}-{args.book}.{chs[-1]}"
    vs = sorted(int(k.split(".")[2]) for k in verses)
    return f"{args.book}.{chs[0]}.{vs[0]}" + (f"-{args.book}.{chs[0]}.{vs[-1]}" if vs[-1] > vs[0] else "")


def write(rel, rec):
    p = ROOT / "data" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():   # gleicher Text aus gleicher Quelle: Datum des ersten Imports behalten
        alt = json.loads(p.read_text(encoding="utf-8"))
        if alt.get("verses") == rec.get("verses") and alt["source"]["sha256"] == rec["source"]["sha256"]:
            rec["source"]["imported_at"] = alt["source"]["imported_at"]
    p.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


INTF_DE = "Angaben nach der Handschriftenliste des INTF Münster, abgefragt am 2026-12-27; nicht eigens geprüft."
OFFEN_DE = "Die Quelle nennt keine Datierung; siehe Katalogeintrag (catalog_url)."


def metadata(folder, key, path):
    """(Kürzel für die Transkription, ID des Zeugen, Metadaten)."""
    if folder == "class 2":
        if key in AMULETS:
            url = f"https://papyri.info/dclp/{key}" if key != "33368" else "https://www.trismegistos.org/text/33368"
            return "TM" + key, f"WIT-TM-{key}", {
                "trismegistos": key, "symbol": "TM " + key, "languages": ["grc"], **AMULETS[key], "facsimile": [], "catalog_url": url,
                "date_source_de": "Angaben nach DCLP/papyri.info bzw. HGV (Trismegistos); nicht eigens geprüft."}
        m = dict(cntr_zeugen.TM.get(key, {}))
        zusatz = m.pop("zusatz_de", "")
        return "TM" + key, f"WIT-TM-{key}", {
            "trismegistos": key, "symbol": "TM " + key, "name_de": f"Text TM {key}", "languages": ["grc"],
            "location_de": "In der Quelle nicht angegeben; siehe Katalogeintrag (catalog_url)",
            "catalog_url": f"https://www.trismegistos.org/text/{key}", **m, "about_de": (zusatz + " " + umfang_de(path)).strip(),
            "facsimile": [], "date_source_de": INTF_DE if m else OFFEN_DE}
    if key in WITNESSES:
        return "GA" + key, f"WIT-GA-{key}", {
            "gregory_aland": key, **WITNESSES[key], "catalog_url": f"https://ntvmr.uni-muenster.de/manuscript-workspace?docID={20000 + int(key)}",
            "date_source_de": "Gängige Datierung nach INTF (Kurzgefasste Liste); nicht eigens am Katalog geprüft."}
    if key in PAPYRI:
        m = PAPYRI[key]
        return "GA" + key, f"WIT-GA-{key}", {
            "gregory_aland": key, **{k: v for k, v in m.items() if k != "catalog_docid"},
            "catalog_url": f"https://ntvmr.uni-muenster.de/manuscript-workspace?docID={m['catalog_docid']}",
            "date_source_de": "Datierung umstritten bzw. nach gängiger Einordnung; nicht eigens geprüft."}
    if key in cntr_zeugen.GA:
        doc, century, date, place = cntr_zeugen.GA[key]
        papyrus = key.startswith("P")
        return "GA" + key, f"WIT-GA-{key}", {
            "gregory_aland": key, "symbol": "𝔓" + key[1:] if papyrus else key,
            "name_de": f"Papyrus {key[1:]}" if papyrus else f"Majuskel {key}", "century": century, "date_de": date,
            **({"material_de": "Papyrus"} if papyrus else {}),
            "languages": ["grc", "lat"] if key in cntr_zeugen.LATEINISCH else ["grc"], "location_de": place,
            "about_de": umfang_de(path), "facsimile": [],
            "catalog_url": f"https://ntvmr.uni-muenster.de/manuscript-workspace?docID={doc}", "date_source_de": INTF_DE}
    if not re.fullmatch(r"P?\d+", key):   # eigene Kennung des CNTR ohne Gregory-Aland-Nummer (O23)
        return key, f"WIT-CNTR-{key}", {
            "symbol": key, "name_de": f"Text {key} (Kennung des CNTR)", "languages": ["grc"],
            "location_de": "In der Quelle nicht angegeben", "about_de": umfang_de(path), "facsimile": [],
            "catalog_url": f"{UPSTREAM}/blob/{args.upstream_commit}/{folder.replace(' ', '%20')}/{key}.txt",
            "date_source_de": "Die Quelle nennt keine Datierung."}
    sys.exit(f"ERROR: {folder}/{key}: Angaben zur Handschrift fehlen (scripts/cntr_zeugen.py ergänzen)")


written = []
for path in sorted((args.repo / "class 1").glob("*.txt")) + sorted((args.repo / "class 2").glob("*.txt")):
    folder, key = path.parent.name, path.stem
    raw, verses, origin = read(path)
    if not verses:
        continue
    doppelt = sorted(ref for ref in DOPPELT.get(path, ()) if ref.split(".")[0] == args.book)
    short, wid, meta = metadata(folder, key, path)
    if not (ROOT / "data" / f"witnesses/{wid}.json").exists():   # vorhandene Metadaten nicht überschreiben
        write(f"witnesses/{wid}.json", {
            "id": wid, "type": "witness", "status": "draft", "tags": ["TAG-TEXT-CRITICISM"], **meta,
            "bibliographic_source": SOURCE, "authorship_de": f"Metadaten zusammengestellt {today} (KI-Entwurf, Claude); ungeprüft.",
        })
    tid = f"CNTR-{short}-{args.book}"
    write(f"witness-texts/{tid}.json", {
        "id": tid, "type": "witness_transcription", "status": "imported_unreviewed",
        "tags": ["TAG-TEXT-CRITICISM", TAGS[args.book]], "witness": wid, "bibliographic_source": SOURCE,
        "encoding": "MES (Manuscript Encoding Specification, CNTR)",
        "imported_scope": [scope(verses)],
        "verse_count": len(verses),
        **({"source_references": origin} if origin else {}),
        **({"repeated_by_scribe": doppelt} if doppelt else {}),
        "source": {"url": UPSTREAM, "path": f"{folder}/{key}.txt", "upstream_commit": args.upstream_commit,
                   "sha256": hashlib.sha256(raw).hexdigest(), "license": "CC BY-SA 4.0",
                   "attribution": "Alan Bunning, Center for New Testament Restoration", "imported_at": today},
        "verification_de": "Sekundärtranskription des CNTR; nicht am Faksimile geprüft.",
        "verses": verses,
    })
    written.append(tid)

for short, edid in EDITIONS.items():
    path = args.repo / "critical texts" / f"{short}.txt"
    raw, verses, origin = read(path)
    tid = f"CNTR-{short}-{args.book}"
    write(f"witness-texts/{tid}.json", {
        "id": tid, "type": "witness_transcription", "status": "imported_unreviewed",
        "tags": ["TAG-TEXT-CRITICISM", TAGS[args.book]], "edition": edid, "bibliographic_source": SOURCE,
        "encoding": "Ausgabentext mit Akzenten (CNTR)", "verse_count": len(verses),
        **({"source_references": origin} if origin else {}),
        "source": {"url": UPSTREAM, "path": f"critical texts/{short}.txt", "upstream_commit": args.upstream_commit,
                   "sha256": hashlib.sha256(raw).hexdigest(), "license": "CC BY-SA 4.0",
                   "attribution": "Alan Bunning, Center for New Testament Restoration", "imported_at": today},
        "verification_de": "Elektronischer Ausgabentext des CNTR; nicht an der gedruckten Ausgabe geprüft.",
        "verses": verses,
    })
    written.append(tid)
print(f"PASS: {len(written)} Transkriptionen für {args.book} importiert: {', '.join(written)}")
