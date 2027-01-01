#!/usr/bin/env python3
"""Autorenwerkzeug: Quellenkatalog – alle bekannten Quellen mit Nutzungsrecht und Verwendung im Projekt.

Aufruf: python3 scripts/authoring/quellen_katalog.py

Schreibt bzw. ergänzt `source`-Datensätze in data/sources/ um das Feld `catalog`:
  area     at | lxx | nt | versions | all                (Bereich)
  layer    manuscripts | editions | language_data | lexica | context | translations | aux   (Schicht)
  rights   free (gemeinfrei, CC0, CC BY) | sa (CC BY-SA) | nc (nicht kommerziell) | ask (auf Anfrage) | prot (geschützt)
  license  Kürzel (PD, CC0, BY, BY-SA, BY-NC, …)
  use      used (im Projekt verwendet) | cited (nur zitiert) | nc_planned (für data-nc vorgesehen) | not_used
  used_in  Dateimuster in data/, die aus der Quelle stammen (Pflicht bei used; der Validator prüft, dass sie passen)
  urls     Adressen, unter denen die Quelle in Datensätzen als Herkunft steht (Validator: jede Herkunft muss im Katalog stehen)
  why_de   wofür verwendet bzw. weshalb (noch) nicht
Bestehende Datensätze werden nur um `catalog` ergänzt (frühere Fassung im revision_log). Aus dem Katalog entstehen die
Quellenkarte (scripts/build_source_map.py -> app/quellenkarte/index.html) und das Blatt «Quellen und Rechte» in der App.
Lizenzangaben nach docs/QUELLEN.md (Recherche 9. und 13. Oktober 2026); KI-Recherche (Claude), keine Rechtsberatung.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _lib import D, write  # noqa: E402

DATE = "2026-10-13"
# Neu aufgenommen bei der Recherche zu Textkritik und Kontext (docs/KONTEXTQUELLEN.md)
NEU_1227 = ("SRC-UBS-HOTTP", "SRC-UBS-REALIA", "SRC-ACAI", "SRC-WIKIDATA",
            "SRC-GND", "SRC-PERIODO", "SRC-ORACC", "SRC-TYNDALE-OBD", "SRC-DALMAN-KRAUSS",
            "SRC-DEISSMANN-MM", "SRC-ITINERE", "SRC-ORBIS", "SRC-VILLAGES-EMPIRES", "SRC-EUSEBIUS-ONOMASTIKON",
            "SRC-PLEIADES", "SRC-AED", "SRC-JOSEPHUS-DE", "SRC-GRESSMANN-AOT", "SRC-IIP", "SRC-ATIQOT", "SRC-ACCORD-CHRONOLOGY",
            "SRC-WIBILEX")
# Einträge, deren Angaben später geprüft bzw. geändert wurden (Prüfdatum je Eintrag; die übrigen behalten DATE)
CHECKED = {**{k: "2027-01-01" for k in ("SRC-STEP-TIPNR", "SRC-THIELE", "SRC-NTVMR", "SRC-ALEPPO-MIQRA", "SRC-IGNTP-PAULUS")}, **{k: "2026-12-27" for k in ("SRC-IGNTP", "SRC-LSJ", "SRC-ABBOTT-SMITH", "SRC-BDB", "SRC-VULGATA-CLEMENTINA", "SRC-COPTIC-SCRIPTORIUM", "SRC-CROSSWIRE-COPSAHHORNER", "SRC-CROSSWIRE-COPSAHBIBLE2", "SRC-SAMARITAN", "SRC-ETCBC-PESHITTA", "SRC-ANE-TEXTS", "SRC-PERSEUS", "SRC-PAPYRI-INFO", "SRC-OFFENE-BIBEL", "SRC-SEFARIA", *NEU_1227, "SRC-SWETE", "SRC-SWETE-MORPHEUS", "SRC-OTA-1101", "SRC-CATSS")}, "SRC-NATURAL-EARTH": "2026-12-26", "SRC-TWEMOJI": "2026-12-26", "SRC-OPENBIBLE-GEO": "2026-12-26", **{k: "2026-10-14" for k in ("SRC-SDBH", "SRC-STEP-TAHOT", "SRC-STEP-TBESH", "SRC-UBS-DBH", "SRC-STEP-TAGNT",
                                     "SRC-MARBLE", "SRC-STEP-TBESG", "SRC-UBS-DGNT")}}
AUTH = "Katalogangaben KI-Entwurf (Claude) vom 2026-10-13 nach docs/QUELLEN.md; Lizenzen vor jedem Import erneut prüfen."

# (ID, Titel, Bereich, Schicht, Recht, Kürzel, Verwendung, used_in, urls, Adresse, warum)
C = [
 # --- Altes Testament
 ("SRC-WLC", "Westminster Leningrad Codex (WLC)", "at", "editions", "free", "PD", "used",
  ["data/tokens/WLC-*.json"], ["https://tanach.us"], "https://tanach.us",
  "Grundtext des Alten Testaments (über MACULA Hebrew), für alle 39 Bücher importiert. Umgerechnet in die Navigationszählung."),
 ("SRC-MACULA-HEBREW", "MACULA Hebrew (mit Cherith-Glossen)", "at", "language_data", "free", "BY", "used",
  ["data/annotations/MACULA-WLC-*.json", "data/counts/WLC-*.json"], ["https://github.com/Clear-Bible/macula-hebrew"],
  "https://github.com/Clear-Bible/macula-hebrew",
  "Morphologie, Syntax, Glossen, Septuaginta-Entsprechungen. Die SDBH-Felder sind ausgeschlossen."),
 ("SRC-OSHB", "OpenScriptures Hebrew Bible (OSHB)", "at", "language_data", "free", "BY", "used",
  ["data/annotations/MACULA-WLC-*.json"], ["https://github.com/openscriptures/morphhb"], "https://github.com/openscriptures/morphhb",
  "Morphologie, über MACULA Hebrew übernommen."),
 ("SRC-SDBH", "SDBH-Wortbedeutungen (in MACULA Hebrew)", "at", "language_data", "ask", "Anfrage", "not_used", [], [], "https://semanticdictionary.org",
  "Die SDBH-Felder in MACULA sind nur «used with permission»; nach Lizenzgrundsatz ausgeschlossen. Die von UBS unter CC BY-SA 4.0 "
  "veröffentlichte Ausgabe (UBS Dictionary of Biblical Hebrew) ist davon getrennt und wird verwendet (SRC-UBS-DBH)."),
 ("SRC-UXLC", "UXLC (Unicode/XML Leningrad Codex)", "at", "editions", "free", "PD", "not_used", [], [], "https://tanach.us",
  "Laufend gepflegte Fassung desselben Codex wie der WLC. MACULA beruht auf dem WLC; ein Wechsel lohnt sich erst, wenn Korrekturen ins Gewicht fallen."),
 ("SRC-STEP-TAHOT", "STEPBible TAHOT", "at", "language_data", "free", "BY", "used", ["data/tagged-alignments/TALIGN-TAHOT-*.json"],
  ["https://github.com/STEPBible/STEPBible-Data"], "https://github.com/STEPBible/STEPBible-Data",
  "Geschriebene Ketiv-Formen, die MACULA nicht enthält (MACULA hat nur das Qere), und disambiguierte Strong-Nummern für den "
  "Wörterbuch-Eintrag; den WLC-Wörtern maschinell zugeordnet."),
 ("SRC-LENINGRAD-PHOTOS", "Codex Leningradensis, Farbfotos", "at", "manuscripts", "free", "PD?", "not_used", [], [],
  "https://archive.org/details/Leningrad_Codex_Color_Images",
  "Für einen Abgleich am Faksimile; Haltung des Fotografen ungeprüft, deshalb noch nicht eingebunden."),
 ("SRC-ALEPPO-MIQRA", "Miqra al pi ha-Masora (Edition auf Grundlage des Aleppo-Codex)", "at", "editions", "sa", "BY-SA", "not_used", [], [],
  "https://github.com/bdenckla/MAM-basics",
  "Heutige Edition, keine Abschrift des Codex: Wo der Aleppo-Codex fehlt, folgt sie dem Codex Leningradensis und weiteren Handschriften. In Josua, Jesaja und Psalmen fast nur andere Schreibweisen (geprüft 2027-01-01); als Text nicht übernommen."),
 ("SRC-QUMRAN-IMAGES", "Qumran-Rollen, Bilder (Leon Levy Library)", "at", "manuscripts", "ask", "Anfrage", "not_used", [], [],
  "https://www.deadseascrolls.org.il/terms", "Bilder nur mit schriftlicher Erlaubnis der Israel Antiquities Authority."),
 ("SRC-ETCBC-DSS", "Texte vom Toten Meer, ETCBC dss (Abegg)", "at", "manuscripts", "nc", "BY-NC", "used",
  ["data-nc/witness-texts/DSS-*.json", "data-nc/witnesses/WIT-DSS-*.json"], ["https://github.com/ETCBC/dss"],
  "https://github.com/ETCBC/dss",
  "Biblische Rollen aus Qumran und der Wüste Juda, in der nicht kommerziellen Schicht (data-nc). Für 36 Bücher importiert (317 Texte aus 262 Handschriften; 1 Chronik, Nehemia und Ester kommen in der Quelle nicht vor) und maschinell mit dem WLC verglichen."),
 ("SRC-GENIZA", "Kairoer Geniza (Cambridge)", "at", "manuscripts", "ask", "Anfrage", "not_used", [], [], "https://cudl.lib.cam.ac.uk/",
  "Bilder nur zur Ansicht."),
 ("SRC-SAMARITAN", "Samaritanischer Pentateuch (DT-UCPH/sp)", "at", "manuscripts", "nc", "BY-NC", "used",
  ["data-nc/version-texts/SAMP-*.json", "data-nc/witnesses/WIT-SAMP-*.json"], ["https://github.com/DT-UCPH/sp"], "https://github.com/DT-UCPH/sp",
  "Fünf Bücher Mose nach der Handschrift Dublin 751 (Schluss: Garizim 1), mit Lesarten der Ausgabe Florentin/Tal. README und Dateien sagen "
  "CC BY-NC 4.0, nur das Zenodo-Metadatenfeld CC BY. Noch nicht in der App."),
 ("SRC-BHSA", "BHSA (ETCBC)", "at", "language_data", "nc", "BY-NC", "nc_planned", [], [], "https://github.com/ETCBC/bhsa",
  "Sehr detaillierte Linguistik. MACULA Hebrew deckt den Bedarf frei ab; BHSA nur ergänzend in data-nc."),
 ("SRC-BHS", "Biblia Hebraica Stuttgartensia", "at", "editions", "ask", "Anfrage", "not_used", [], [],
  "https://www.die-bibel.de/biblia-hebraica-stuttgartensia", "Apparat nur mit Lizenz der Deutschen Bibelgesellschaft."),
 ("SRC-BHQ-HUB", "BHQ, Hebrew University Bible, HBCE", "at", "editions", "prot", "©", "not_used", [], [], "https://die-bibel.de/en/biblia-hebraica-quinta-bhq",
  "Geschützt; nur zitieren."),
 ("SRC-BDB", "Brown-Driver-Briggs (OpenScriptures)", "at", "lexica", "free", "BY", "used",
  ["data/lexica/voll/LEX-BDB-*.json"], ["https://github.com/openscriptures/HebrewLexicon"], "https://github.com/openscriptures/HebrewLexicon",
  "Hebräisch und Aramäisch (1906), 11 845 Einträge. Die digitale Fassung ist unvollständig: nur 560 Einträge voll ausgeführt, "
  "die meisten mit Grundbedeutungen. Eine ausführliche Fassung bietet Sefaria (gemeinfrei), bisher nur über eine Schnittstelle. In der App noch nicht angezeigt."),
 ("SRC-STEP-TBESH", "STEPBible TBESH (Kurzlexikon Hebräisch)", "at", "lexica", "free", "BY", "used", ["data/lexica/LEX-STEP-TBESH-HEB.json"],
  ["https://github.com/STEPBible/STEPBible-Data"], "https://github.com/STEPBible/STEPBible-Data",
  "Kurzglossen je Strong-Nummer als Rückfall, wo das UBS-Wörterbuch keinen Eintrag hat (v. a. Partikeln, Präpositionen). "
  "Die Bedeutungsspalte (Abridged BDB von Online Bible, nur mit Erlaubnis) ist nicht übernommen."),
 ("SRC-UBS-DBH", "UBS Dictionary of Biblical Hebrew", "at", "lexica", "sa", "BY-SA", "used", ["data/lexica/LEX-UBS-DBH-HEB.json"],
  ["https://github.com/ubsicap/ubs-open-license"], "https://github.com/ubsicap/ubs-open-license",
  "Wörterbuch-Eintrag im hebräischen Wortblatt: Bedeutungen mit Kurzdefinition, Glossen und Bedeutungsfeldern (Auszug aus SDBH, "
  "von UBS unter CC BY-SA 4.0 veröffentlicht; rund 90 % der Wörter). Nur Einträge für Wörter der importierten Bücher."),
 ("SRC-HALOT", "HALOT, Gesenius 18. Aufl., DCH", "at", "lexica", "prot", "©", "not_used", [], [], "", "Geschützt; nur zitieren."),
 ("SRC-ANE-TEXTS", "Altorientalische Texte, Inschriften (COS, ANET)", "at", "context", "prot", "©", "cited", [], [], "",
  "Im Hintergrund nur als Fundstelle genannt (z. B. Mescha-Stele). Gilt für diese Ausgaben; frei sind ORACC und Gressmann."),
 ("SRC-THIELE", "E. R. Thiele, The Mysterious Numbers of the Hebrew Kings", "at", "context", "prot", "©", "cited", [], [], "",
  "Verbreitete Rechnung der Königsjahre. Nur die ungefähren Jahreszahlen sind genannt (Menschen › Zeiten), kein Text übernommen; nicht am Buch nachgeprüft."),
 # --- Septuaginta
 ("SRC-LXX-UNCIALS", "Codex Vaticanus, Sinaiticus, Alexandrinus (Bilder)", "lxx", "manuscripts", "ask", "Anfrage", "not_used", [], [], "",
  "Bilder je Bibliothek, Weiterverwendung auf Anfrage."),
 ("SRC-GOETTINGEN-LXX", "Göttinger Septuaginta", "lxx", "editions", "prot", "©", "not_used", [], [], "", "Geschützt; nur zitieren."),
 ("SRC-RAHLFS-HANHART", "Rahlfs-Hanhart 2006", "lxx", "editions", "ask", "Anfrage", "not_used", [], [], "https://die-bibel.de/en/rights",
  "Daten nur mit Lizenz der Deutschen Bibelgesellschaft."),
 ("SRC-SWETE", "Swete, The Old Testament in Greek (1887–94)", "lxx", "editions", "sa", "BY-SA", "used",
  ["data/witness-texts/SWETE-*.json"], ["https://github.com/OpenGreekAndLatin/First1KGreek"], "https://github.com/OpenGreekAndLatin/First1KGreek",
  "Griechisches Altes Testament zum Vergleich mit dem hebräischen Text. Swetes Text ist gemeinfrei, die digitale Fassung (First1KGreek) steht unter CC BY-SA 4.0. Der Prediger fehlt; Lesefehler der Texterkennung sind möglich."),
 ("SRC-SWETE-MORPHEUS", "Swete mit Grammatikangaben (QuantForgeSoftware/lxx)", "lxx", "language_data", "sa", "BY-SA", "not_used", [], [],
  "https://github.com/QuantForgeSoftware/lxx", "Maschinell mit Morpheus bestimmt. Stichprobe gegen CATSS (Exodus, Rut, 1 Könige): Grundform zu rund 90 %, Fall und Zahl zu rund 80 % gleich. Zu ungenau für die App."),
 ("SRC-OTA-1101", "CATSS-Septuaginta im Oxford Text Archive (Nr. 1101)", "lxx", "language_data", "nc", "BY-NC-SA", "nc_planned", [], [],
  "https://ota.bodleian.ox.ac.uk/repository/xmlui/handle/20.500.12024/1101", "Rahlfs mit Grammatik unter CC BY-NC-SA 3.0. Die archivierte Datei von 2019 ist beschädigt: In rund der Hälfte der Bücher fehlt jedes zweite Wort. Import in data-nc erst mit einer vollständigen Datei."),
 ("SRC-CATSS", "CATSS (Rahlfs 1935 mit Morphologie)", "lxx", "language_data", "nc", "Erklärung", "nc_planned", [], [],
  "https://ccat.sas.upenn.edu/gopher/text/religion/biblical/", "Die Erklärung verlangt kontrollierten Zugang und Registrierung der Nutzenden; das passt nicht zum öffentlichen Repository. Weg über das Oxford Text Archive (SRC-OTA-1101)."),
 ("SRC-LXX-RAHLFS-WONG", "LXX-Rahlfs-1935 (Eliran Wong)", "lxx", "language_data", "nc", "BY-NC-SA", "nc_planned", [], [],
  "https://github.com/eliranwong/LXX-Rahlfs-1935", "CATSS-Daten mit Lemmata; setzt die CATSS-Erklärung voraus. Für data-nc vorgesehen."),
 # --- Neues Testament
 ("SRC-CNTR-TRANSCRIPTIONS", None, "nt", "manuscripts", "sa", "BY-SA", "used",
  ["data/witness-texts/CNTR-*.json", "data/witness-readings/WREAD-CNTR-*.json"],
  ["https://github.com/Center-for-New-Testament-Restoration/transcriptions"], None,
  "Handschriften bis 400 n. Chr. und Ausgabentexte; maschinelle Zuordnung zu den Lesarten."),
 ("SRC-NTVMR", None, "nt", "manuscripts", "free", "BY", "cited", [], ["https://ntvmr.uni-muenster.de/"], None,
  "Katalog und Verweise (Handschriftennummern). CC BY 4.0 für die Transkriptionen ist nur aus Fachartikeln belegt; automatische Abrufe der Schnittstelle untersagt die Website ohne Absprache. Anfrage an das INTF vorgesehen."),
 ("SRC-IGNTP-PAULUS", "IGNTP-Transkriptionen der Paulusbriefe (Römer, Galater, Epheser)", "nt", "manuscripts", "free", "BY", "not_used", [], [],
  "https://edata.bham.ac.uk/1111/",
  "Abschriften griechischer Handschriften: Römer 166, Galater 226, Epheser 163 (edata.bham.ac.uk/1111, /1107, /1109). Lizenz am Ort gelesen am 2027-01-01. Empfohlen, sobald die App viele Handschriften zeigen kann."),
 ("SRC-IGNTP", "IGNTP-Transkriptionen", "nt", "manuscripts", "free", "BY", "used",
  ["data/witness-texts-igntp/IGNTP-*.json"], ["https://itseeweb.cal.bham.ac.uk/iohannes/download.html"],
  "https://itseeweb.cal.bham.ac.uk/iohannes/download.html",
  "231 griechische Handschriften des Johannesevangeliums mit Korrekturen, Lücken und Ergänzungen; Sekundärtranskription, "
  "nicht am Faksimile geprüft. In der App noch nicht gezeigt."),
 ("SRC-SINAITICUS-PROJECT", "Codex Sinaiticus Project", "nt", "manuscripts", "nc", "BY-NC-SA", "nc_planned", [], [],
  "https://www.codexsinaiticus.org/", "Transkription mit Korrekturschichten; ergänzend zu CNTR in data-nc."),
 ("SRC-CSNTM", "CSNTM, DigiVatLib (Bilder)", "nt", "manuscripts", "ask", "Anfrage", "cited", [], [], "https://www.csntm.org/terms-of-use-copyright/",
  "Als Faksimile-Verweise genannt, Bilder nicht übernommen."),
 ("SRC-PAPYRI-INFO", "papyri.info / DCLP / HGV (Metadaten)", "nt", "manuscripts", "free", "BY", "used",
  ["data/witnesses/WIT-TM-*.json"], [], "https://papyri.info",
  "Sachangaben zu Amuletten und Papyri, eigene Formulierung. CC BY 3.0 bestätigt. Die griechischen Volltexte (Briefe, Quittungen, Verträge) sind für Wörter im Alltag vorgesehen; Übersetzungen teils aus gedruckten Ausgaben, deshalb selbst übersetzen."),
 ("SRC-SBLGNT-2010", None, "nt", "editions", "free", "BY", "used", ["data/tokens/SBLGNT-*.json"],
  ["https://github.com/Faithlife/SBLGNT", "https://sblgnt.com/"], None, "Grundtext des Neuen Testaments."),
 ("SRC-SBLGNT-APPARATUS", None, "nt", "editions", "free", "BY", "used", ["data/variants/sblgntapp-*/*.json", "data/assessments/edition-agreement-*/*.json"],
  ["https://github.com/Faithlife/SBLGNT/tree/master/data/sblgntapp"], None,
  "Variantenstellen auf Editionsebene (WH, Tregelles, NA28, RP) und Gesichertheitsbewertung."),
 ("SRC-HISTORIC-EDITIONS", "Robinson-Pierpont, Westcott-Hort, Stephanus, KJTR, Scrivener", "nt", "editions", "free", "PD", "used",
  ["data/witness-texts/CNTR-RP-*.json", "data/witness-texts/CNTR-WH-*.json", "data/witness-texts/CNTR-ST-*.json"], [], "",
  "Als Vergleichstexte über CNTR und den SBLGNT-Apparat."),
 ("SRC-ECM", "Editio Critica Maior (digital)", "nt", "editions", "ask", "nur lesen", "not_used", [], [], "https://ntvmr.uni-muenster.de",
  "Markus und Apostelgeschichte frei lesbar, aber ohne Datenlizenz; nur zitieren."),
 ("SRC-NA28", None, "nt", "editions", "prot", "©", "cited", [], [], None, "Nur zitiert (Fundstelle)."),
 ("SRC-THGNT", "Tyndale House GNT", "nt", "editions", "ask", "Anfrage", "not_used", [], [], "", "«All rights reserved»."),
 ("SRC-MACULA-GREEK", "MACULA Greek", "nt", "language_data", "free", "BY", "used", ["data/annotations/MACULA-SBLGNT-*.json", "data/counts/SBLGNT-*.json"],
  ["https://github.com/Clear-Bible/macula-greek"], "https://github.com/Clear-Bible/macula-greek",
  "Lemma, Morphologie, Syntax, Referenten, Glossen (Berean, Cherith)."),
 ("SRC-MORPHGNT-612", None, "nt", "language_data", "sa", "BY-SA", "used", ["data/annotations/MORPHGNT-*.json"],
  ["https://github.com/morphgnt/sblgnt"], None, "Nur der Pilot Mk 3,22–30; sonst MACULA Greek, weil freier (CC BY)."),
 ("SRC-STEP-TAGNT", "STEPBible TAGNT", "nt", "language_data", "free", "BY", "used", ["data/tagged-alignments/TALIGN-TAGNT-*.json", "data/tokens/TAGNT-*.json", "data/annotations/TAGNT-*.json"],
  ["https://github.com/STEPBible/STEPBible-Data"], "https://github.com/STEPBible/STEPBible-Data",
  "Zeigt für jedes Wort, welche gedruckten Ausgaben es haben (NA27/28, Tyndale House, SBL, WH, Tregelles, TR, Byz); den "
  "SBLGNT-Wörtern maschinell zugeordnet. Ausgabenbefund, kein Handschriftenbefund. Auch Wortlaut und Grammatik der Verse, die der SBLGNT nicht hat und die im Lesetext stehen (Röm 16,25–27)."),
 ("SRC-OPENGNT", "OpenGNT", "nt", "language_data", "sa", "BY-SA", "not_used", [], [], "https://github.com/eliranwong/OpenGNT",
  "Überschneidet sich mit MACULA Greek, das freier lizenziert ist (CC BY)."),
 ("SRC-MARBLE", "MARBLE / Louw-Nida-Bedeutungen (in MACULA Greek)", "nt", "language_data", "ask", "Anfrage", "not_used", [], [], "",
  "Die Felder in MACULA (domain, ln) nur mit Erlaubnis; nach Lizenzgrundsatz ausgeschlossen. Die UBS-Ausgabe unter CC BY-SA 4.0 "
  "wird getrennt davon verwendet (SRC-UBS-DGNT)."),
 ("SRC-LSJ", "Liddell-Scott-Jones, A Greek-English Lexicon (1940)", "nt", "lexica", "sa", "BY-SA", "used",
  ["data/lexica/voll/LEX-LSJ-GRC-*.json"], ["https://github.com/PerseusDL/lexica"], "https://github.com/PerseusDL/lexica",
  "Ausführliches Wörterbuch des Altgriechischen, vollständig (116 497 Einträge), auch für die Septuaginta. Fassung von Perseus "
  "unter CC BY-SA 4.0; Stand 1940, ohne das geschützte Supplement. In der App noch nicht angezeigt."),
 ("SRC-ABBOTT-SMITH", "Abbott-Smith, A Manual Greek Lexicon of the New Testament (1922)", "nt", "lexica", "free", "PD", "used",
  ["data/lexica/voll/LEX-AS-GRC-*.json"], ["https://github.com/translatable-exegetical-tools/Abbott-Smith"],
  "https://github.com/translatable-exegetical-tools/Abbott-Smith",
  "Wörterbuch zum Neuen Testament mit hebräischen Entsprechungen der Septuaginta, vollständig (6153 Einträge). "
  "In der App noch nicht angezeigt."),
 ("SRC-STEP-TBESG", "STEPBible TBESG (Kurzlexikon Griechisch)", "nt", "lexica", "free", "BY", "used", ["data/lexica/LEX-STEP-TBESG-GRC.json"],
  ["https://github.com/STEPBible/STEPBible-Data"], "https://github.com/STEPBible/STEPBible-Data",
  "Kurzglossen je (disambiguierter) Strong-Nummer als Rückfall, wo das UBS-Wörterbuch kein Lemma hat. Die Definitionsspalte "
  "(Abbott-Smith bzw. Middle Liddell, Herkunft je Eintrag nicht sicher) ist nicht übernommen."),
 ("SRC-UBS-DGNT", "UBS Dictionary of the Greek NT", "nt", "lexica", "sa", "BY-SA", "used", ["data/lexica/LEX-UBS-DGNT-GRC.json"],
  ["https://github.com/ubsicap/ubs-open-license"], "https://translation.bible/open-access-resources/",
  "Wörterbuch-Eintrag im griechischen Wortblatt: Bedeutungen nach Bedeutungsfeldern (überarbeitetes Louw-Nida, von UBS unter "
  "CC BY-SA 4.0 veröffentlicht), Kurzdefinition und Glossen; nur Einträge für Wörter der importierten Bücher."),
 ("SRC-BDAG", "BDAG, Bauer-Aland, Louw-Nida (Vollausgabe)", "nt", "lexica", "prot", "©", "not_used", [], [], "", "Geschützt; nur zitieren."),
 ("SRC-GREEKLAB", "Greeklab Interlinear", "nt", "language_data", "ask", "unklar", "cited", [], ["https://www.greeklab.org/interlinear.php?book=Mark&cap=3&verse=29"], "https://www.greeklab.org",
  "Einmal als Nachschlagehilfe zu Mk 3,29 genannt; keine Daten übernommen."),
 ("SRC-PERSEUS", "Perseus, Scaife Viewer", "all", "context", "sa", "BY-SA", "not_used", [], [], "https://scaife.perseus.org",
  "Antike Literatur für den Hintergrund (Josephus, Philo, Tacitus, Sueton, Plinius im Urtext); bisher nur als Fundstelle zitiert."),
 ("SRC-PHI-INSCRIPTIONS", "PHI Greek Inscriptions", "nt", "context", "ask", "nur lesen", "not_used", [], [], "https://inscriptions.packhum.org",
  "Durchsuchbar, keine Weiterverwendung."),
 # --- Alte Übersetzungen, Väter
 ("SRC-VULGATA-CLEMENTINA", "Vulgata Clementina (Clementine Vulgate Project)", "versions", "editions", "free", "PD", "used",
  ["data/version-texts/VULCLEM-*.json", "data/editions/ED-VULCLEM.json"], ["https://archive.softwareheritage.org/swh:1:rev:edc85da058be630183d26e4deb6714ade80e600c"],
  "https://vulsearch.sourceforge.net", "Ganze lateinische Bibel (73 Bücher) nach der Ausgabe von 1598; Zählung der Vulgata. In der App noch nicht gezeigt."),
 ("SRC-STUTTGART-VULGATE", "Stuttgarter Vulgata", "versions", "editions", "ask", "Anfrage", "not_used", [], [], "", "Lizenz der Deutschen Bibelgesellschaft."),
 ("SRC-VETUS-LATINA", "Vetus Latina Database", "versions", "editions", "prot", "Abo", "not_used", [], [], "", "Abo (Brepols)."),
 ("SRC-PESHITTA-LEIDEN", "Leidener Peshitta", "versions", "editions", "prot", "Abo", "not_used", [], [], "", "Abo (Brill)."),
 ("SRC-ETCBC-PESHITTA", "ETCBC Peshitta (AT)", "versions", "editions", "nc", "BY-NC", "used",
  ["data-nc/version-texts/PESH-*.json", "data-nc/editions/ED-ETCBC-PESHITTA.json"], ["https://github.com/ETCBC/peshitta"], "https://github.com/ETCBC/peshitta",
  "Syrisches Altes Testament, ohne Apparat (Rechte bei Brill) und ohne Wortangaben. Bücher ohne Buchcode sind nicht importiert. Noch nicht in der App."),
 ("SRC-COPTIC-SCRIPTORIUM", "Coptic Scriptorium", "versions", "language_data", "sa", "BY-SA", "used",
  ["data/version-texts/COPT-SA-GEN.json", "data/version-texts/COPT-SA-THOMPSON-JON.json", "data/version-texts/COPT-BO-*.json"],
  ["https://github.com/CopticScriptorium/corpora"], "https://copticscriptorium.org",
  "Sahidisches AT (Göttinger Ausgabe, lückenhaft), bohairisches AT (24 Bücher) und NT. Mk, 1 Kor, Hab und Jona bohairisch CC BY 4.0. "
  "Ohne Sahidica (eigene Bedingungen) und ohne Wortangaben. In der App noch nicht gezeigt."),
 ("SRC-CROSSWIRE-COPSAHHORNER", "Sahidisches NT nach Horner (CrossWire CopSahHorner)", "versions", "editions", "free", "PD", "used",
  ["data/version-texts/COPT-SA-HORNER-*.json", "data/editions/ED-COPT-SA-HORNER.json"], ["https://www.crosswire.org/ftpmirror/pub/sword/packages/rawzip/CopSahHorner.zip"],
  "https://www.crosswire.org/sword/modules/ModInfo.jsp?modName=CopSahHorner", "Alle 27 Bücher nach der gedruckten Ausgabe (1911–1924). In der App noch nicht gezeigt."),
 ("SRC-CROSSWIRE-COPSAHBIBLE2", "Sahidisches NT (INTF Münster, CrossWire CopSahBible2)", "versions", "editions", "ask", "Anfrage", "not_used", [], [],
  "https://www.crosswire.org/sword/modules/ModInfo.jsp?modName=CopSahBible2",
  "26 Bücher, ohne Judas. CC BY-SA nur im Modul genannt, ohne Version, vom INTF nicht bestätigt: erst nach dessen Antwort. Horner deckt das NT ab."),
 ("SRC-SEFARIA", "Sefaria (Targumim, Mischna, Talmud)", "versions", "context", "sa", "gemischt", "cited", [], [], "https://github.com/Sefaria/Sefaria-Export",
  "Rabbinische Stellen werden im Hintergrund zitiert; Texte nicht übernommen. Lizenz je Fassung verschieden: Mischna deutsch (Goldschmidt), Jastrow und BDB gemeinfrei, Mischna englisch (Kulp) CC BY, Talmud Davidson und Klein nur nicht kommerziell."),
 ("SRC-FIRST1KGREEK", "First1KGreek (Kirchenväter u. a.)", "versions", "context", "sa", "BY-SA", "not_used", [], [], "https://opengreekandlatin.github.io/First1KGreek/",
  "Kirchenväter werden bisher nur mit Fundstelle zitiert; für Zitate im Original vorgesehen."),
 ("SRC-TLG-LLT", "TLG, Library of Latin Texts", "versions", "context", "prot", "Abo", "not_used", [], [], "", "Abo; nur zitieren."),
 ("SRC-BIBLINDEX", "Biblindex", "versions", "context", "ask", "nur lesen", "not_used", [], [], "https://www.biblindex.org", "Durchsuchbar; Export ungeprüft."),
 # --- Übergreifend
 ("SRC-LUTHER-1912", "Lutherbibel 1912", "all", "translations", "free", "PD", "used", ["data/translations/TRANS-LUT1912-*.json"],
  ["https://github.com/seven1m/open-bibles"], "https://github.com/seven1m/open-bibles", "Nur Vergleich, nie Lesetext (Entscheid 2026-10-13)."),
 ("SRC-ELBERFELDER-1905", "Elberfelder 1905", "all", "translations", "free", "PD", "used", ["data/translations/TRANS-ELB1905-*.json"],
  ["https://github.com/scrollmapper/bible_databases"], "https://github.com/scrollmapper/bible_databases", "Nur Vergleich."),
 ("SRC-KJV-EBIBLE", "King James Version (eBible.org)", "all", "aux", "free", "PD", "used", ["data/navigation/NAV-PROT66-KJV.json"],
  ["https://ebible.org/Scriptures/eng-kjv_usfm.zip"], "https://ebible.org", "Nur Verszahlen je Kapitel für die Navigation."),
 ("SRC-BEREAN", "Berean Interlinear und Standard Bible", "all", "translations", "free", "PD", "used", ["data/annotations/MACULA-SBLGNT-*.json"], [],
  "https://berean.bible", "Englische Glossen über MACULA Greek."),
 ("SRC-OFFENE-BIBEL", "Offene Bibel", "all", "translations", "sa", "BY-SA", "not_used", [], [], "https://offene-bibel.de",
  "CC BY-SA 3.0 laut Website. Wir übersetzen selbst aus dem Urtext; höchstens als weitere Vergleichsübersetzung."),
 ("SRC-MODERN-GERMAN", "Luther 2017, Zürcher, Einheitsübersetzung, Elberfelder neu", "all", "translations", "prot", "©", "not_used", [], [], "",
  "Geschützt; nur zitieren."),
 ("SRC-STEP-TVTMS", "STEPBible TVTMS (Versifikation)", "all", "aux", "free", "BY", "used", ["data/versification/VRS-TVTMS-*.json", "data/versification/NAV-*.json"],
  ["https://github.com/STEPBible/STEPBible-Data"], "https://github.com/STEPBible/STEPBible-Data", "Umrechnung der Verszählungen, auch für Septuaginta, Vulgata, Peschitta und koptische Texte."),
 ("SRC-OPENBIBLE-XREF", "OpenBible.info Querverweise", "all", "aux", "free", "BY", "used", ["data/crossrefs/XREF-OPENBIBLE-*.json"],
  ["https://www.openbible.info/labs/cross-references/", "https://github.com/scrollmapper/bible_databases"], "https://www.openbible.info/labs/cross-references/", "344 799 Querverweise (Kopie über scrollmapper/bible_databases)."),
 ("SRC-OPENBIBLE-GEO", "OpenBible.info Bible Geocoding Data", "all", "aux", "free", "BY", "used", ["app/lesefluss/welt/ortsdaten.json"],
  ["https://github.com/openbibleinfo/Bible-Geocoding-Data", "https://www.openbible.info/geo/"], "https://www.openbible.info/geo/",
  "Orte je Vers mit wahrscheinlichster heutiger Lage (scripts/import_openbible_orte.py); Lagen mit Koordinaten aus OpenStreetMap (ODbL) weggelassen."),
 ("SRC-NATURAL-EARTH", "Natural Earth (Küsten, Flüsse, Seen 1:50 Mio.)", "all", "aux", "free", "PD", "used", ["vendor/naturalearth/naturalearth-orient.json", "vendor/naturalearth/naturalearth-grenzen.json", "vendor/naturalearth/naturalearth-laender.json"],
  ["https://www.naturalearthdata.com", "https://github.com/nvkelso/natural-earth-vector"], "https://www.naturalearthdata.com",
  "Umrisse der Karte (Orte, Reisen; seit 2026-11-21): Land, Nil, Euphrat, Tigris, Jordan, Totes Meer und See Genezareth, "
  "von Spanien bis Persien beschnitten und vereinfacht. Seit 2026-12-26 dazu heutige Länder und Landesgrenzen für die Ansicht «Heute»; welche umstritten sind (gestrichelt), ist eine eigene Zuordnung. Gemeinfrei."),
 ("SRC-TWEMOJI", "Twemoji (Twitter, Inc. und Mitwirkende)", "all", "aux", "free", "BY", "not_used", [],
  ["https://github.com/jdecked/twemoji", "https://www.npmjs.com/package/@iconify-json/twemoji"], "https://github.com/jdecked/twemoji",
  "Grundlage der Bildzeichen vom 2026-10-25 bis 2026-12-26; die App zeigt keine eigenen Bilder mehr. Auszug im Archiv: archive/bilder-2026-12/vendor/twemoji/."),
 # --- Textkritik zum Alten Testament und Kontext (Recherche 2026-12-27, docs/KONTEXTQUELLEN.md)
 ("SRC-UBS-HOTTP", "Hebrew Old Testament Text Project, Vorbericht (UBS)", "at", "language_data", "sa", "BY-SA", "used",
  ["data/textual-decisions/HOTTP-*.json", "data/methods/METHOD-UBS-HOTTP.json"], ["https://github.com/ubsicap/ubs-open-license"], "https://github.com/ubsicap/ubs-open-license/tree/main/HOTTP",
  "4515 Textstellen im ganzen hebräischen Alten Testament, je mit Lesarten, Bewertung A bis D, Gründen und Vorschlag (Komitee um Barthélemy, 1973–1980). Schliesst weitgehend die Lücke ohne BHS-Apparat. Ohne die Zitate aus RSV, NEB, BJ, LUT und TOB (geschützt). In der App noch nicht gezeigt."),
 ("SRC-UBS-REALIA", "UBS: Gegenstände, Pflanzen und Tiere der Bibel", "all", "context", "sa", "BY-SA", "not_used", [], [],
  "https://github.com/ubsicap/ubs-open-license/tree/main/flora-fauna-realia",
  "762 Einträge zu Landwirtschaft, Haus, Kleidung, Essen, Musik, Geld, an Wort und Vers gebunden. Erste Wahl für den Alltag. Bilder nicht übernehmen (Rechte je Bild verschieden)."),
 ("SRC-STEP-TIPNR", "STEPBible TIPNR (Eigennamen)", "all", "context", "free", "BY", "used", ["data/name-registers/NAMEREG-STEP-TIPNR.json", "data/name-registers/NAMEREG-MENSCHEN.json"],
  ["https://github.com/STEPBible/STEPBible-Data"], "https://github.com/STEPBible/STEPBible-Data",
  "Wer in welchem Vers mit Namen vorkommt, und wer mit wem verwandt ist: Gegenprobe zu unseren Zuordnungen und Grundlage für die Menschen, die nur in Namenslisten stehen. "
  "Nur Kennungen, Stellen, Geschlecht und Verwandtschaft übernommen; Beschreibungen, Stammesfeld und Zeitangabe nicht (maschinell erzeugt, teils falsch)."),
 ("SRC-ACAI", "ACAI (Personen, Orte, Gruppen je Wort)", "all", "context", "sa", "BY-SA", "not_used", [], [], "https://github.com/BibleAquifer/ACAI",
  "Ordnet Personen, Orte und Gruppen den Wörtern im Urtext zu, auch Pronomen; passt zu MACULA. Ordner keyterms ausschliessen (UBS-Daten nur mit Erlaubnis)."),
 ("SRC-WIKIDATA", "Wikidata", "all", "context", "free", "CC0", "not_used", [], [], "https://www.wikidata.org/wiki/Wikidata:Licensing",
  "Amtszeiten von Königen, Hohepriestern und Statthaltern, deutsche Namen. Könige nur nach einer Chronologie (Thiele); immer mit weiteren Datierungen zeigen."),
 ("SRC-GND", "Gemeinsame Normdatei (Deutsche Nationalbibliothek)", "all", "context", "free", "CC0", "not_used", [], [], "https://www.dnb.de/EN/Professionell/Metadatendienste/metadatendienste_node.html",
  "Deutsche Namensformen und Unterscheidung Gleichnamiger."),
 ("SRC-PERIODO", "PeriodO (Epochen)", "all", "context", "free", "CC0", "not_used", [], [], "https://perio.do/license/",
  "Epochen mit Fundstelle, auch mit abweichenden Grenzen."),
 ("SRC-ORACC", "ORACC (assyrische Inschriften, Amarna, Ugarit)", "at", "context", "sa", "BY-SA", "not_used", [], [], "https://oracc.museum.upenn.edu/doc/about/licensing/index.html",
  "Ausserbiblische Zeugnisse, etwa Sanherib zu Hiskija. Website nennt CC BY-SA 3.0, einzelne Datenpakete CC0; vorsichtig als CC BY-SA behandeln."),
 ("SRC-TYNDALE-OBD", "Tyndale Open Bible Dictionary (Aquifer-Fassung)", "all", "context", "sa", "BY-SA", "not_used", [], [], "https://github.com/BibleAquifer/AquiferOpenBibleDictionary",
  "6130 englische Artikel, breiteste freie Abdeckung. Evangelikal geprägt, mit einzelnen Sachfehlern: nur als Stoffsammlung mit Gegenprüfung."),
 ("SRC-DALMAN-KRAUSS", "Krauss, Talmudische Archäologie; Dalman, Arbeit und Sitte I–VI", "all", "context", "free", "PD", "not_used", [], [], "https://archive.org/details/talmudischearch01krau",
  "Ausführlich und deutsch. Dalman beschreibt Dörfer um 1900: Vergleich, kein Beleg für biblische Zeit."),
 ("SRC-DEISSMANN-MM", "Deissmann, Licht vom Osten; Moulton-Milligan, Vocabulary", "nt", "context", "free", "PD", "not_used", [], [], "https://archive.org/details/lichtvomostendas00deis",
  "Wörter des Neuen Testaments in Papyri und Inschriften. Nur als Scan mit Texterkennung; Forschungsstand um 1920."),
 ("SRC-ITINERE", "Itiner-e (Römerstrassen)", "all", "context", "free", "BY", "not_used", [], [], "https://zenodo.org/records/17122148",
  "Strassenverläufe mit den Stufen sicher, vermutet, hypothetisch; 472 Abschnitte im Gebiet. Ersetzt gerade Linien auf der Karte."),
 ("SRC-ORBIS", "ORBIS (Reisezeiten, Stanford)", "nt", "context", "free", "BY", "not_used", [], [], "https://purl.stanford.edu/mn425tz9757",
  "Reisezeiten und Wege um 200 n. Chr. (CC BY 3.0). Modellwerte, so kennzeichnen."),
 ("SRC-VILLAGES-EMPIRES", "From Villages to Empires (Fundstätten)", "at", "context", "free", "BY", "not_used", [], [], "https://github.com/UnitoAssyrianGovernance/villages-to-empire-dataset",
  "Rund 5550 Fundstätten mit Epoche und Fläche, nur Samaria und Juda: War der Ort damals bewohnt, wie gross?"),
 ("SRC-EUSEBIUS-ONOMASTIKON", "Eusebius, Onomastikon (First1KGreek)", "all", "context", "sa", "BY-SA", "not_used", [], [], "https://github.com/OpenGreekAndLatin/First1KGreek/tree/master/data/tlg2018/tlg011",
  "Ältestes Ortsverzeichnis zur Bibel, griechisch; Herkunft vieler Ortsangaben."),
 ("SRC-PLEIADES", "Pleiades (antike Orte)", "all", "context", "free", "BY", "not_used", [], [], "https://pleiades.stoa.org/credits",
  "Namensformen durch die Zeit (CC BY 3.0). Viele Lagen stammen aus OpenStreetMap (ODbL): beim Import ausschliessen."),
 ("SRC-AED", "Ägyptisches Wörterbuch (AED)", "at", "lexica", "sa", "BY-SA", "not_used", [], [], "https://github.com/simondschweitzer/aed-tei",
  "35 052 Einträge, auch deutsch; für ägyptische Wörter und Namen."),
 ("SRC-JOSEPHUS-DE", "Josephus deutsch (Kohout, Clementz) auf Wikisource", "nt", "context", "sa", "BY-SA", "not_used", [], [], "https://de.wikisource.org/wiki/Juedischer_Krieg",
  "Alle vier Werke. Übersetzungen gemeinfrei (Kohout †1916, Clementz †1946), Fassung der Website CC BY-SA 4.0. Wichtigste Quelle zu Politik und Gruppen im 1. Jahrhundert."),
 ("SRC-GRESSMANN-AOT", "Gressmann, Altorientalische Texte zum Alten Testament (1926)", "at", "context", "free", "PD", "not_used", [], [], "https://archive.org/details/gtu_32400005669209_1",
  "Mescha, Siloah, Sanherib, Kyros und Elephantine auf Deutsch. Gemeinfrei seit 2026 nach den Todesjahren der Mitarbeitenden; nur Scan mit fehlerhafter Texterkennung."),
 ("SRC-IIP", "Inscriptions of Israel/Palestine", "all", "context", "nc", "BY-NC", "nc_planned", [], [], "https://www.inscriptionsisraelpalestine.org/copyright/",
  "Rund 10 000 Inschriften mit Sprache, Ort und Datum: beste Grundlage für die Frage, wo man was sprach."),
 ("SRC-ATIQOT", "ʿAtiqot (Grabungsberichte, IAA)", "all", "context", "nc", "BY-NC", "nc_planned", [], [], "https://publications.iaa.org.il/atiqot/policies.html",
  "Heutige Archäologie als Korrektiv zu alten Lexika. Bilder Dritter ausgenommen; Lizenz älterer Hefte einzeln prüfen."),
 ("SRC-ACCORD-CHRONOLOGY", "AccordBible Chronology", "all", "context", "nc", "BY-NC-SA", "nc_planned", [], [], "https://github.com/accordbible/bible-chronology",
  "138 Ereignisse mit Haupt- und Alternativdatum und Begründung. Private, ungeprüfte Sammlung."),
 ("SRC-WIBILEX", "WiBiLex und WiReLex (Deutsche Bibelgesellschaft)", "all", "context", "ask", "Anfrage", "not_used", [], [], "https://www.die-bibel.de/wibilex/ueber-wibilex",
  "Bestes deutsches Fachlexikon, geschützt. Zitieren und verlinken; eine Anfrage lohnt sich."),
]


def run():
    n = 0
    for (rid, title, area, layer, rights, lic, use, used_in, urls, url, why) in C:
        path = D / "sources" / f"{rid}.json"
        cat = {"area": area, "layer": layer, "rights": rights, "license": lic, "use": use, "why_de": why,
               "checked": CHECKED.get(rid, DATE)}
        if used_in:
            cat["used_in"] = used_in
        if urls:
            cat["urls"] = urls
        if path.exists():
            rec = json.loads(path.read_text(encoding="utf-8"))
            new_title = title if title and rec.get("kind") == "catalog_entry" else rec.get("title")
            if rec.get("catalog") == cat and rec.get("title") == new_title:
                continue
            prev = {"catalog": rec.get("catalog")}
            if rec.get("title") != new_title:
                prev["title"] = rec.get("title")
            rec["revision_log"] = rec.get("revision_log", []) + [{"date": CHECKED.get(rid, DATE), "change_de": "Katalogangaben (Nutzungsrecht, Verwendung) ergänzt bzw. geändert",
                                                                 "previous": prev}]
            rec["catalog"] = cat
            rec["title"] = new_title
            path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            n += 1
        else:
            rec = {"id": rid, "type": "source", "status": "draft", "tags": [], "kind": "catalog_entry", "title": title}
            if url:
                rec["url"] = url
            rec.update({"catalog": cat, "authorship_de": AUTH.replace(DATE, CHECKED.get(rid, DATE)), "knowledge": {"asserted_at": CHECKED.get(rid, DATE), "supersedes": None}})
            n += write(path, rec, "Katalogangaben überarbeitet")
    print(f"PASS: Quellenkatalog mit {len(C)} Einträgen; {n} Dateien geschrieben")


if __name__ == "__main__":
    run()
