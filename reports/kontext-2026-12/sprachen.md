# Sprachen der biblischen Welt: frei nutzbare Quellen

Stand der Prüfung: 27.12.2026. Nur gelesen, im Projekt nichts geändert.

**Legende «nutzbar»:** *Kern* = `data/` (gemeinfrei, CC0, CC BY, CC BY-SA). *nur nc* = `data-nc/` (CC BY-NC, BY-NC-SA). *nur zitieren* = nicht übernehmen. *Anfrage* = erst mit Zusage.
**Legende «verifiziert»:** *ja* = Lizenz an der Primärquelle gelesen und Daten an einer Stichprobe angesehen. *teilweise* = eines davon fehlt, Grund steht dabei. *nein* = nicht bestätigt.
Schutzfristen (Tod des Verfassers + 70 Jahre) sind eigene Rechnung nach den Lebensdaten, keine Rechtsauskunft.

## 1. Schon im Katalog: Korrekturen und ungenutztes Potenzial

| Katalogeintrag | Heute | Befund |
|---|---|---|
| `SRC-GREEK-LEXICA-FREE` (LSJ, Abbott-Smith) | «PD/BY», Klasse `free`, keine Adresse, nicht verwendet | **Lizenz ungenau.** Die LSJ-Digitalisate (Perseus, Logeion) sind **CC BY-SA 4.0**, also Klasse `sa`. Abbott-Smith (TEI) ist gemeinfrei. TFLSJ (STEPBible) trägt CC BY 4.0. Vorschlag: in drei Einträge trennen. |
| `SRC-PAPYRI-INFO` | «BY?», nur Metadaten | **Geklärt: CC BY 3.0** (README und Dateikopf). Gibt weit mehr her: griechische Volltexte, Datierung, Ort, Übersetzungen. |
| `SRC-UBS-DBH`, `SRC-UBS-DGNT` | nur Wörter der importierten Bücher, englisch | Die vollständigen Wörterbücher liegen vor, auch französisch, spanisch, portugiesisch und chinesisch. Deutsch fehlt. Das Hebräische deckt laut README rund 90 % der Wörter ab. |
| `SRC-PERSEUS` | nicht verwendet | Dasselbe Lexika-Repo enthält auch Lewis & Short (Latein), CC BY-SA 4.0. |
| `SRC-SEFARIA` | «gemischt», nur zitiert | Je Werk verschieden. **Jastrow 1903 und BDB (mit aramäischem Teil) sind dort als Public Domain ausgewiesen**, Klein ist CC BY-NC. |
| `SRC-BDB` | BY, nicht verwendet | CC BY 4.0 bestätigt. Die Digitalisierung ist laut README unfertig. |
| STEP TBESH, Ausschluss der Bedeutungen | nur Glossen | Ausschluss ist richtig: Die Bedeutungen stammen aus einer Fassung von Online Bible, für die eine Erlaubnis nötig ist. |
| `docs/QUELLEN.md`: SEDRA, Moulton-Milligan | ohne Lizenz bzw. «ungeprüft» | SEDRA V: CC BY-NC 4.0. Moulton-Milligan: gemeinfrei (†1917, †1934). |

## 2. Quellen

### Griechisch

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **Abbott-Smith**, Manual Greek Lexicon (1922) | 6153 Einträge zum NT; nennt Vorkommen, hebräische Entsprechungen in der Septuaginta (mit Strong-Nummer), Synonyme, Herkunft | gemeinfrei (README) | https://github.com/translatable-exegetical-tools/Abbott-Smith | Kern | TEI-XML | «Wort im Urtext» mit Brücke Hebräisch–Griechisch (ἀγάπη ↔ אַהֲבָה, κύριος ↔ יהוה) | Englisch, Stand 1922; Lizenz steht nur im README, das zugehörige PDF hat eigene Auflagen | ja (ἀγάπη, κύριος) |
| **LSJ**, Perseus | ganzes Altgriechisch, Ausgabe 1925–40 | CC BY-SA 4.0; Nennung von Perseus mit Link, Korrekturen sollen angeboten werden | https://github.com/PerseusDL/lexica | Kern | TEI-XML (Betacode) | Wortgeschichte ausserhalb der Bibel | sehr technisch, viele Abkürzungen; Status der Ausgabe von 1940 in den USA nicht geprüft | ja (ἀγάπη) |
| LSJ, Logeion | wie oben, sauberer, Unicode, 86 Dateien | CC BY-SA 4.0 | https://github.com/helmadik/LSJLogeion | Kern, erst nach Filterung | XML | wie oben | **Falle:** enthält in eckigen Klammern einzelne Zusätze aus dem geschützten Supplement (bei ἀγάπη gesehen) | ja |
| TFLSJ, STEPBible | LSJ für Bibelwörter samt Septuaginta, Abkürzungen aufgelöst | CC BY 4.0 (Dateikopf) | https://github.com/STEPBible/STEPBible-Data/tree/master/Lexicons | Kern, mit Vorbehalt | TSV mit HTML | leichter lesbar als das rohe LSJ | Verhältnis zur BY-SA-Vorlage nicht geklärt; vorsichtshalber wie BY-SA behandeln. Bitte im Kopf, die Datei nicht anderswo abzulegen | ja (ἀγάπη) |
| Dodson, Greek Lexicon | 5410 Einträge, kurze und längere Bedeutung | CC0 / Public Domain | https://github.com/biblicalhumanities/Dodson-Greek-Lexicon | Kern | XML, CSV | Kontrolle der Kurzbedeutungen | knapp, letzter Stand 2018 | ja (ἀγάπη) |
| Strong, Open Scriptures | Hebräisch und Griechisch, Feld `derivation` | «CC-BY-SA» ohne Versionsangabe (Dateikopf); Buch gemeinfrei | https://github.com/openscriptures/strongs | Kern | JSON | einfache Herleitungen | Herleitungen von 1890, teils überholt | ja |
| GreekResources, Open Scriptures | Wortliste NT und Septuaginta, Zuordnung zu Abbott-Smith | CC BY 4.0 | https://github.com/openscriptures/GreekResources | Kern | JSON/XML | Bindeglied zwischen Septuaginta und Lexikon | ohne Septuaginta-Text; Stand 2019 | teilweise (README, Daten nicht gesichtet) |
| **Moulton-Milligan**, Vocabulary of the Greek Testament (1914–29) | Teile I–VIII, NT-Wörter anhand von Papyri und Inschriften | gemeinfrei (†1917, †1934) | https://archive.org/details/vocabularyofgree00mouluoft | Kern | Scan und OCR (5,4 MB) | **Standardwerk für «das Wort im Alltag»** | keine saubere offene Textfassung gefunden; OCR gut lesbar, auch Griechisch, aber mit Fehlern: Zitate am Papyrus prüfen | ja (ἀγάπη, ὠφελέω) |
| **Deissmann**, Licht vom Osten (1909; 4. Aufl. 1923) | Papyri, Ostraka und Inschriften zum NT, **deutsch** | gemeinfrei (†1937) | https://archive.org/details/lichtvomostendas00deis | Kern | Scan und OCR | Alltagssprache des NT, direkt auf Deutsch | deutsche OCR sehr gut; Forschungsstand von 1923 | ja |
| Preuschen, Griechisch-deutsches Handwörterbuch (1910) | NT und frühchristliche Schriften, **deutsch** | gemeinfrei (†1920) | https://archive.org/details/vollstndigesgr00preu | Kern | Scan und OCR | deutsche Bedeutungen zum Vergleich | Griechisch in der OCR unbrauchbar | ja |
| Preisigke, Wörterbuch der Papyrusurkunden (1925 ff.) | Papyruswörter, **deutsch** | Preisigke †1924; Anteil von Kiessling an späteren Bänden **nicht geklärt** | https://archive.org/details/30081011347816 | vorerst nur zitieren | Scan und OCR | Fachwörter des Alltags | OCR schlecht | teilweise |
| Pape (Griechisch) und Georges (Latein) bei Zeno.org | grosse **deutsche** Wörterbücher, sauberer Text | Bücher von Zeno als gemeinfrei bezeichnet; Weitergabe nur nicht kommerziell, Übernahme wesentlicher Teile in andere Datenbanken untersagt | http://www.zeno.org/Zeno/-/Lizenz%3A+Gemeinfrei | nur zitieren / Anfrage | HTML | deutsche Bedeutungen (Pape zu ἀγάπη: nur «Liebe») | **Falle:** gemeinfreies Buch, Digitalisat mit Auflagen | ja |
| GLAUx | rund 20 Mio. Wörter Griechisch, 8. Jh. v. bis 4. Jh. n. Chr. | **je Text verschieden**, meist CC BY-SA, einzelne CC BY-NC | https://github.com/alekkeersmaekers/glaux | Kern bzw. nur nc, je Text | XML | Häufigkeit von Wörtern nach Jahrhundert | `metadata.txt` je Text auswerten | teilweise (README) |

### Papyri und Alltagsdokumente

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **papyri.info** (DDbDP, HGV, APIS, DCLP) | griechische, lateinische und koptische Papyri; Text, Datum, Ort, teils Übersetzung; täglich nachgeführt | CC BY 3.0, Nennung der Teilprojekte | https://github.com/papyri/idp.data | Kern (griechischer Text, Metadaten) | EpiDoc-XML | Briefe, Quittungen, Verträge aus der Zeit des NT | **Falle:** Übersetzungen sind teils aus gedruckten Ausgaben übernommen (gesehen: P. Abinn.; Hübsch 1968). Besser selbst aus dem Griechischen übersetzen. In 48 Stichproben 7 deutsche; 23 ohne Lizenzvermerk in der Datei selbst | ja |
| **duke-nlp** | dieselben Texte mit Grundform, Grammatik, Gattung, Jahrhundert, Ort | CC BY-SA 4.0 (README) | https://github.com/alekkeersmaekers/duke-nlp | Kern | XML | **Bibelwort in Alltagstexten suchen und zählen** | automatisch bestimmt (laut README Grundform 99 %, Formen rund 95 %); Textstand 2016 | ja, siehe unten |
| PapyGreek Treebanks 3.0 | 558 Texte, 65 702 Wörter, von Hand geprüft | CC BY-SA 4.0 | https://github.com/ezhenrik/papygreek-treebanks | Kern | XML | verlässliche Beispiele | klein; Zenodo nennt nur «other-open» | ja |
| Trismegistos | Metadaten zu Texten, Orten, Personen | CC BY-SA 4.0 für die Datendienste | https://trismegistos.org/dataservices | Kern (nur Datendienste) | CSV/API | Orte, Verknüpfung der Nummern | übrige Seiten hinter Sicherheitsabfrage, nicht umgangen; **Sprache je Text als offene Daten nicht bestätigt** | teilweise |

Stichprobe duke-nlp, eine von drei Briefdateien (4055 Briefe, davon 1325 ganz oder teils ins 1./2. Jh. datiert): ἀδελφός 1061, κύριος 897, χάρις 69, παρουσία 20, ἐκκλησία 10, ἀγάπη 9, σωτήρ 2, εὐαγγέλιον 1. Die Zahlen gelten für die ganze Datei, also auch für spätere, teils christliche Briefe; für Aussagen zum NT nach Datum filtern.

### Inschriften und Mehrsprachigkeit

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **Inscriptions of Israel/Palestine (IIP)** | rund 10 000 Inschriften, etwa 500 v. bis 640 n. Chr.; Sprache, Datum, Ort, Religion | CC BY-NC 4.0 (Fusszeile), daneben «All rights reserved» | https://www.inscriptionsisraelpalestine.org/copyright/ und https://github.com/Brown-University-Library/iip-texts | nur nc | EpiDoc-XML | **beste Grundlage für «Welche Sprache wo und wann?» im Land selbst** | Texte stammen aus gedruckten Ausgaben und werden mit «fair use» (US-Recht) begründet; Bilder ausgenommen; Repo ohne Lizenzdatei. Am sichersten nur Sprache, Datum und Ort auswerten | ja (jeru0001) |
| **Davies, Ancient Hebrew Inscriptions** (Oxford Text Archive 1707 und 2565) | hebräische Inschriften vor 200 v. Chr. (u. a. Lachisch, Arad, Samaria) | CC BY 3.0 | https://web.archive.org/web/2025/https://ota.bodleian.ox.ac.uk/repository/xmlui/handle/20.500.12024/1707?show=full | Kern | Klartext, Umschrift | Hebräisch der Königszeit im Alltag | Archivserver war nicht erreichbar, Lizenz über Archivkopie gelesen, **Datei nicht heruntergeladen**; ohne Übersetzung und ohne Fundortangaben | teilweise |
| CIIP (de Gruyter) | mehrbändiges Inschriftenwerk | geschützt | – | nur zitieren | Buch | Nachschlagen | laut IIP kein freier Datenzugang geplant | teilweise |
| Elephantine-Datenbank (Berlin) | über 10 000 Objekte, viele Sprachen und Schriften, TEI je Objekt | CC BY-NC-SA 4.0 nur aus einem Suchtreffer | https://elephantine.smb.museum | bis zur Klärung nur zitieren | TEI-XML | Judäer in Ägypten, aramäischer Alltag | Lizenz an der Quelle **nicht bestätigt** (Serverfehler) | nein |
| PHI Greek Inscriptions | griechische Inschriften | nicht prüfbar, Seite sperrt automatische Zugriffe | https://inscriptions.packhum.org | nur zitieren | Website | – | wie im Katalog belassen | nein |
| EDH (Latein) und Aufbereitung SDAM | 81 883 Inschriften | EDH CC BY-SA 4.0; SDAM nennt CC BY 4.0 | https://zenodo.org/records/7303886 | Kern, als BY-SA | JSON/CSV | Latein im Reich | **Widerspruch** zwischen Quelle und Aufbereitung | teilweise |
| LGPN (griechische Personennamen) | Namen mit Ort und Zeit | CC BY 4.0 (Archivkopie; ältere Fassung nannte nicht kommerziell) | https://web.archive.org/web/2024/https://search.lgpn.ox.ac.uk/about.html | Kern, vor Import erneut prüfen | TEI-XML | Namen des NT im Umfeld | Live-Seite nicht erreichbar | teilweise |

### Hebräisch, Aramäisch, Namen

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **BDB und Jastrow, Sefaria** | BDB hebräisch und aramäisch; Jastrow 1903 (Talmud, Targum, Midrasch) | je Werk «Public Domain» | https://www.sefaria.org/api/texts/versions/Jastrow, https://www.sefaria.org/api/texts/versions/BDB | Kern | JSON (API) | jüdischer Sprachgebrauch nach der Bibel (חֶסֶד: Güte, auch Wohltätigkeit) | Englisch, Stand 1903/06. **Nicht verwechseln** mit «BDB Augmented Strong» (Online Bible, nicht frei) | ja (חֶסֶד) |
| Klein, Etymological Dictionary (1987) | hebräische Wortherkunft | CC BY-NC | https://www.sefaria.org/api/texts/versions/Klein_Dictionary | nur nc | JSON (API) | Herkunft und Lehnwörter | – | teilweise (Lizenz ja, kein Eintrag gesichtet) |
| **DAHPN, Althebräische Personennamen** (München/Würzburg/Heidelberg) | biblische und inschriftliche Namen mit Wurzel, Satzbau, **deutscher Übersetzung**, griechischer, lateinischer und syrischer Form | Datenbank CC BY-SA 4.0 (Impressum). **Begleitbuch MSSAP CC BY-NC-ND 4.0**, Verblexikon LHOV ohne Vermerk | https://web.archive.org/web/2025/https://www.dahpn.gwi.uni-muenchen.de/impressum/ | Kern (Datenbank); MSSAP nur zitieren; LHOV Anfrage | Website, CSV-Export laut Anleitung | **Namensbedeutungen, fachlich und auf Deutsch** | am 27.12.2026 **offline**, kein Eintrag gesichtet. Ohne Nichtisraeliten und nichthebräische Namen (Mose, Bileam) und ohne primäre Ortsnamen | teilweise |
| TIPNR, STEPBible | alle Eigennamen der Bibel mit Stellen, Formen, Verwandten | CC BY 4.0 | https://github.com/STEPBible/STEPBible-Data | Kern | TSV (8,2 MB) | Personen und Orte verknüpfen | **enthält keine Namensbedeutungen** | ja |
| Gesenius-Buhl, 17. Aufl. (1915) | Hebräisch und Aramäisch, **deutsch** | gemeinfrei (†1842, †1932, †1931) | https://archive.org/details/hebrischesunda00geseuoft | Kern | Scan und OCR | deutsche Bedeutungen, Kontrolle | Hebräisch in der OCR unbrauchbar, keine strukturierte Fassung gefunden | ja |
| Dalman, Aramäisch-neuhebräisches Handwörterbuch (1922) | Targum, Talmud, Midrasch, **deutsch** | gemeinfrei (†1941) | https://archive.org/details/aramischneuheb1922dalmuoft | Kern | Scan und OCR | Aramäisch der jüdischen Tradition | Hebräisch in der OCR schlecht | ja |
| Krauss, Griechische und lateinische Lehnwörter (1898) | Lehnwörter in Talmud, Midrasch und Targum, **deutsch** | gemeinfrei (†1948) | https://archive.org/details/griechischeundla01krau | Kern | Scan und OCR | Sprachkontakt sichtbar machen | in Einzelheiten veraltet | ja |
| CAL (Comprehensive Aramaic Lexicon) | grösstes aramäisches Lexikon | keine offene Lizenz; Datenabzüge nur für die Wissenschaft auf Anfrage | https://cal.huc.edu | nur zitieren / Anfrage | Website | – | Betreiber bittet, nicht automatisch auszulesen; vertragliche Bindungen | ja (Hinweisseite) |
| onomasticon.net | hebräische Namen aus Inschriften | nicht gefunden | https://www.onomasticon.net | Anfrage | Website | – | – | nein |

### Syrisch, Akkadisch, Ugaritisch, Ägyptisch, Koptisch

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| SEDRA V | 35 892 Lexeme, 3465 Wurzeln, 3078 Etymologien (viele griechische Lehnwörter) | CC BY-NC 4.0 | https://sedra.bethmardutho.org/downloads/2026-12-27/README.md | nur nc | JSONL | syrische Bibel, Lehnwörter | stützt sich teils auf moderne geschützte Wörterbücher. **SEDRA III: MIT nur für den Code**, Daten nicht frei veränderbar | ja |
| Payne Smith, Compendious Syriac Dictionary (1903) | syrisch-englisch | gemeinfrei (Vermerk beim Scan) | https://archive.org/details/ACompendiousSyriacDictionary | Kern | Scan | freie Ergänzung zu SEDRA | Lizenz der elektronischen Ausgabe nicht bestätigt | teilweise |
| **ORACC, Amarna** | 379 Katalogeinträge, 305 Texte online; Übersetzungen; eigenes Glossar mit **103 westsemitischen Wörtern** | Dateien: CC0; Website und Projektangaben: CC BY-SA 3.0 | https://oracc.museum.upenn.edu/json/ und https://oracc.museum.upenn.edu/doc/about/licensing/index.html | Kern, **als CC BY-SA 3.0** | JSON | Sprachen in Kanaan im 14. Jh. v. Chr.: Akkadisch geschrieben, Kanaanäisch durchscheinend | Widerspruch CC0 / BY-SA; Englisch | ja |
| ORACC, Ugarit | 1907 Katalogeinträge; Glossare: Ugaritisch 616, Akkadisch 1080, Eigennamen 2672 | wie oben | https://oracc.museum.upenn.edu/json/aemw-ugarit.zip | Kern, als CC BY-SA 3.0 | JSON | **freie ugaritische Wortliste** (ʾab Vater, ʾadn Herr), Stadt mit mehreren Schriftsprachen | nur Kurzbedeutungen, kein volles Wörterbuch | ja |
| Copenhagen Ugaritic Corpus | 456 Tafeln | CC BY-NC 4.0 | https://github.com/DT-UCPH/cuc | nur nc | Text-Fabric | ugaritische Dichtung im Vergleich mit den Psalmen | Lexikon darin nicht bestätigt | teilweise |
| CDLI | Keilschriftkatalog und Umschriften | keine CC-Lizenz; Texte nach wissenschaftlichem Brauch frei nutzbar, Bilder geschützt | https://cdli.earth/terms-of-use | nur zitieren / Anfrage | CSV, ATF | Nachweis von Tafeln | Datenabzug auf GitHub Stand 2022, im gelesenen Teil des README keine Lizenz | ja |
| eBL-Wörterbuch | akkadisches Wörterbuch (CDA u. a.) | Inhalte mit Erlaubnis der Verlage, teils CC BY-ND | https://github.com/ElectronicBabylonianLiterature/ebl-frontend/blob/master/src/about/ui/dictionary.tsx | nur zitieren | Website | – | **Falle: MIT gilt nur für den Code** | ja |
| **AED, Ägyptisches Wörterbuch** | 35 052 Einträge **deutsch und englisch**, dazu über 11 000 Texte | CC BY-SA 4.0 | https://github.com/simondschweitzer/aed-tei | Kern | TEI-XML | ägyptische Wörter und Namen (Josef, Mose) | Stand 2018/19; Lehnwörter im Hebräischen nicht markiert | ja |
| TLA-Datensätze (BBAW) | Sätze mit **deutscher** Übersetzung: Früheres Ägyptisch 12 773, Neuägyptisch 3606, dazu Demotisch | CC BY-SA 4.0; Lemmata in Wikidata CC0 | https://aaew.bbaw.de/daten-veroeffentlichungen | Kern | JSONL | Alltag und Religion in Ägypten im Originalton | – | ja |
| Coptic Dictionary Online / CCL | koptisches Lexikon mit griechischen Lehnwörtern, en/de/fr | Daten CC BY-SA 4.0, Software Apache 2.0 | https://github.com/KELLIA/dictionary | Kern | TEI-XML | koptische Bibel, Weiterleben des Ägyptischen | Version 1.2 von 2020 | teilweise (kein Eintrag gesichtet) |

### Übergreifend

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| Wiktionary über kaikki.org | Wörter: Altgriechisch 65 105, Hebräisch 14 397, Syrisch 2761, Aramäisch 2072, Akkadisch 1241, Ugaritisch 954, Altpersisch 572 | CC BY-SA 4.0 (Startseite Wiktionary) | https://kaikki.org/dictionary/ | Kern | JSONL | **Lehnwörter und Namen über Sprachen hinweg** (פרעה ← ägyptisch «grosses Haus») | von Freiwilligen, ungleich belegt: nur als Spur, Aussage anderswo prüfen | ja |
| Glottolog | Sprachstammbaum, Koordinaten | CC BY 4.0 | https://github.com/glottolog/glottolog | Kern | INI/CSV | Verwandtschaft der Sprachen (auch Moabitisch, Edomitisch, Ammonitisch) | **nur Punkte, keine Zeit, keine Gebiete** | ja |
| Cambridge Semitic Languages and Cultures (Open Book Publishers) | Fachbücher zu Hebräisch und Aramäisch | **je Band:** z. B. obp.0163, 0250, 0271 CC BY 4.0; 0310, 0433, 0463 CC BY-NC 4.0; einzelne BY-NC-ND | https://doi.org/10.11647/obp.0163 | Kern bzw. nur nc, je Band | PDF/HTML | Aussprache, Sprachgeschichte | Lizenz aus Crossref, Verlagsseite war gesperrt | teilweise |
| Buth/Notley, Language Environment of First Century Judaea (2014) | Sprachen im Judäa des 1. Jh. | keine offene Lizenz gefunden | https://doi.org/10.1163/9789004264410 | nur zitieren | Buch | Beleg für die Sprachenkarte | – | teilweise |

## 3. Die fünf lohnendsten Quellen

1. **papyri.info mit duke-nlp, erschlossen durch Moulton-Milligan und Deissmann.** CC BY 3.0, CC BY-SA 4.0, gemeinfrei. Zeigt, wie Wörter des NT in Briefen und Verträgen klangen. Das kann heute nichts im Projekt. Die beiden Bücher liefern die Auswahl, die Papyri den prüfbaren Text.
2. **Abbott-Smith (TEI).** Gemeinfrei, sauber strukturiert, sofort importierbar. Verbindet griechische Wörter mit ihren hebräischen Entsprechungen in der Septuaginta.
3. **ORACC, Amarna und Ugarit.** Als CC BY-SA 3.0 behandeln. Macht aus der Sprachenkarte für die Zeit vor Israel einen belegten Befund statt eines Entwurfs und liefert die einzige gefundene fachlich erarbeitete freie Wortliste zum Ugaritischen (Wiktionary hat 954 Wörter, aber von Freiwilligen).
4. **AED und TLA (Ägyptisch).** CC BY-SA 4.0 und bereits auf Deutsch, also ohne Übersetzungsaufwand.
5. **DAHPN (Namensbedeutungen).** Datenbank CC BY-SA 4.0, deutsch, fachlich erarbeitet. Erst verwendbar, wenn die Seite wieder läuft oder die Betreiber einen Export geben.

Dazu als beste nicht kommerzielle Quelle **IIP** für die Mehrsprachigkeit im Land (nur `data-nc/`), und als kleine, wertvolle Ergänzung **Davies** (CC BY 3.0), sobald die Datei geladen und geprüft ist.

## 4. Fallen

- **Nur der Code ist frei:** eBL (MIT), SEDRA III (MIT).
- **Lizenz widerspricht sich:** ORACC (CC0 / BY-SA 3.0), IIP (BY-NC / «All rights reserved»), SDAM/EDH (BY / BY-SA). Jeweils die strengere Angabe nehmen.
- **Ein Projekt, mehrere Lizenzen:** DAHPN (Datenbank BY-SA, Buch BY-NC-ND), GLAUx je Text, Sefaria je Werk, Open Book Publishers je Band.
- **Geschütztes im freien Bestand:** Supplement-Zusätze im Logeion-LSJ, Übersetzungen aus gedruckten Ausgaben bei papyri.info, Online-Bible-Text in TBESH und «BDB Augmented Strong».
- **Gemeinfreies Buch, Digitalisat mit Auflagen:** Zeno.org.

## 5. Lücken

- **Sprachgebiete nach Zeit:** keine freien Daten zu Flächen oder Grenzen gefunden. Glottolog hat nur Punkte ohne Zeit. Die Karte bleibt eine eigene Deutung; belegen lässt sie sich mit Fundorten datierter Texte (IIP, papyri.info, ORACC).
- **Moderne Fachlexika:** kein offenes für Hebräisch, Aramäisch oder Septuaginta-Griechisch gefunden. Freie Werke sind meist rund hundert Jahre alt; Ausnahme sind die UBS-Wörterbücher.
- **Akkadisch:** kein freies Wörterbuch, nur Projektglossare (ORACC) und Wiktionary.
- **Lehnwörter in der hebräischen Bibel:** keine offene, fachlich geprüfte Sammlung gefunden.
- **Aramäische Alltagstexte** (Elephantine): Lizenz nicht bestätigt.
- **Nichthebräische Namen und Ortsnamen:** von DAHPN weitgehend ausgeschlossen; frei nur über Wiktionary und AED, mit eigener Prüfung.
- **Deutsch:** strukturierte deutsche Daten gibt es nur fürs Ägyptische, teils fürs Koptische und (offline) für Namen. Gesenius-Buhl, Dalman, Preuschen und Deissmann sind Scans; die hebräische bzw. griechische Schrift müsste neu erfasst werden. Übrige Quellen sind englisch, eigene Übersetzungen aus BY-SA-Quellen bleiben BY-SA.
- **Altpersisch:** nur Wiktionary mit 572 Wörtern gefunden, nicht vertieft gesucht.
