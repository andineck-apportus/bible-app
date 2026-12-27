# Politik, Geschichte, ausserbiblische Zeugnisse: frei nutzbare Quellen

Stand 2026-12-27. KI-Recherche, keine Rechtsberatung. «Verifiziert ja» heisst: Lizenzangabe an der Primärquelle gelesen (Repository, Nutzungsbedingungen, Dateikopf) und, wo angegeben, eine Textstelle geöffnet. Schutzfrist Schweiz/EU: 70 Jahre nach dem Tod, gerechnet ab Jahresende. Todesjahre aus Wikidata, wenn nicht anders vermerkt.

## Was schon da ist

- Hintergrundtexte: 292 Einträge direkt in `data/background/` plus 105 in `overview/`. Josephus kommt in 81 Datensätzen vor, die Mischna in 64, Eusebius in 26, Philo in 11, Tacitus in 6, Sanherib in 4, Elephantine in 2, die Mescha-Stele in 2 (Suche über background, contexts, findings). Alles nur als Fundstelle, nirgends mit dem Wortlaut des Zeugnisses.
- Karte und Zeit: `app/lesefluss/welt/` (epochen.json, zeit.json, gebiete.txt, personen.txt), alles eigene Entwürfe.
- Im Katalog schon vorhanden, hier nicht neu: SRC-PERSEUS, SRC-FIRST1KGREEK, SRC-PAPYRI-INFO, SRC-SEFARIA, SRC-PHI-INSCRIPTIONS, SRC-ANE-TEXTS, SRC-TLG-LLT.

### Katalog: Korrekturen und ungenutztes Potenzial

| Eintrag | Befund |
|---|---|
| SRC-PAPYRI-INFO, Lizenz «BY?» | Geklärt: **CC BY 3.0** (README von papyri/idp.data; dieselbe Angabe im Kopf der geprüften Übersetzungsdateien). Gibt mehr her als Metadaten: 8001 Übersetzungsdateien, davon 576 mit deutscher und 7129 mit englischer Übersetzung. |
| SRC-PERSEUS, «BY-SA/PD», Bereich «nt» | Genau: **CC BY-SA 4.0**, «unless otherwise indicated». Einzelne Dateien ohne Lizenz im Kopf (Sueton Augustus, Plinius d. Ä., Plinius d. J.). Der Bereich ist zu eng: Josephus, Herodot, Polybios und Strabon betreffen auch das AT und die Zwischenzeit. |
| SRC-FIRST1KGREEK | Enthält auch Philo: 31 Schriften englisch (Yonge 1855). **Falle:** Eusebius' Kirchengeschichte englisch (Lake/Oulton) steht dort unter CC BY-SA, Oulton starb aber 1957 (siehe unten). |
| SRC-SEFARIA, «gemischt» | Brauchbar: Seder Olam und Megillat Taanit, hebräisch gemeinfrei, englische Community-Fassung CC0. Mehrere andere Fassungen sind mit «unknown» gekennzeichnet: nicht übernehmen. |
| SRC-ANE-TEXTS, «©» | Stimmt für COS und ANET. Der Schluss «altorientalische Texte nur zitieren» stimmt nicht mehr: ORACC und Gressmann 1926 sind frei nutzbar. |

## Tabelle

### A. Alter Orient und Ägypten

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **ORACC: RINAP** | Assyrische Königsinschriften von Tiglat-Pileser III. bis Sîn-šarru-iškun, 1037 Texte | Website mit englischer Übersetzung **CC BY-SA 3.0**; JSON-Export **CC0** | https://oracc.museum.upenn.edu/rinap/index.html ; https://oracc.museum.upenn.edu/rinap/RINAPDownloads/index.html | Kern | JSON (nur Umschrift, Lemmata, Katalog), TEI und HTML (mit Übersetzung), PDF | 2 Kön 15–20, Jes 36–39, Nah | JSON enthält die Übersetzung **nicht**. Die Download-Seite nennt alles CC0, Fusszeile und Textnachweis nennen CC BY-SA 3.0: für Übersetzungen die strengere Angabe nehmen. | ja; Sanherib 22 (TEI) und 23 (HTML) zu Hiskija gelesen |
| **ORACC: RIBo** | Babylonische Königsinschriften; Babylon 7 (Nabopolassar bis Nabonid) 244 Texte, Babylon 6 127, Babylon 8 (Kyros) 3 | wie RINAP | https://oracc.museum.upenn.edu/ribo/ReusingRIBomaterial/ | Kern | wie oben | Exil, Kyros-Zylinder (Q006653) | Babylonische Chroniken dort **nicht gefunden** | ja; Kyros-Zylinder gelesen |
| **ORACC: SAAo, SAAS 2, RIAo** | Staatsbriefe und Verwaltung (z. B. SAA 1: 265, SAA 16: 246 Texte), Eponymenlisten, ältere assyrische Inschriften (1927) | wie RINAP | https://oracc.museum.upenn.edu/saao/index.html ; https://oracc.museum.upenn.edu/riao/ | Kern | wie oben | Provinzen, Abgaben, Deportation, Jahresdaten | Rechte je Teilprojekt vor Import nochmals prüfen | Lizenz ja, Texte nicht gelesen |
| **ORACC: ARIo** | Achämenidische Königsinschriften, 175 | Website CC BY-SA 3.0, JSON CC0 | https://oracc.museum.upenn.edu/ario/ | Kern | wie oben | Darius, Xerxes; Esr, Neh, Est | — | ja; Behistun gelesen |
| **ORACC: Amarna** | 379 Texte, darunter EA 285–290 aus Jerusalem | Website «CC BY-SA» ohne Versionsnummer, JSON CC0 | https://oracc.museum.upenn.edu/aemw/amarna/ | Kern | wie oben | Kanaan unter Ägypten | Teils lückenhafter Text | ja; EA 289 gelesen |
| **ORACC: CTIJ** | 174 Keilschrifttexte mit Israeliten und Judäern (744–330 v. Chr.) | «CC BY-SA» im Fuss, zugleich «© 2009 All Rights Reserved to Tel-Aviv University» | https://oracc.museum.upenn.edu/ctij/ | Anfrage empfohlen, bis dahin zitieren | HTML; JSON-Download gab Fehler 500 | Leben der Deportierten | Widerspruch auf derselben Seite | ja (Widerspruch bestätigt) |
| **Gressmann (Hg.), Altorientalische Texte zum AT, 2. Aufl. 1926** | **Deutsche** Übersetzungen auf 478 Seiten: Israelstele, Mescha, Siloah, Sanherib, Salmanassar III., Sargon, Nabonid-Chronik, Kyros-Zylinder, Amarna-Briefe aus Jerusalem, Elephantine, Kodex Hammurapi | **gemeinfrei** nach Todesjahren: Gressmann 1927, Rhodokanakis 1945, Ranke 1953, Ebeling 1955 (frei seit 1.1.2026) | https://archive.org/details/gtu_32400005669209_1 | Kern | Scan, OCR-Text | Deutscher Wortlaut der wichtigsten Zeugnisse in einem Band | OCR ohne Umlaute («Kénig»), jede Stelle am Scan prüfen; Forschungsstand 1926, veraltete Lesungen und Daten; am Digitalisat steht keine Rechteangabe | ja; Israelstele, Mescha, Sanherib, Kyros im OCR-Text gelesen |
| Gressmann, 1. Aufl. 1909 | Vorgänger, Übersetzer Ungnad (1945) und Ranke | gemeinfrei | https://archive.org/details/altorientalische0102gres | Kern | Scan, OCR (mit Umlauten) | OCR besser lesbar | Weniger Texte | Metadaten ja, Text nur per Stichwort |
| Weissbach, Keilinschriften der Achämeniden, 1911 | Persische Königsinschriften **deutsch** | gemeinfrei (Weissbach 1944) | https://archive.org/details/diekeilinschrift00weis | Kern | Scan | Kontrolltext zu ARIo | Alt | nur Metadaten |
| Breasted, Ancient Records of Egypt III, 1906 | Ägyptische Inschriften der 19. Dynastie, englisch | gemeinfrei (Breasted 1935) | https://archive.org/details/ancient-records-of-egypt-vol-3-breasted | Kern | Scan, OCR | Merenptah | Alt, englisch | Israel-Stelle im OCR-Text gefunden |
| Cowley, Aramaic Papyri of the Fifth Century B.C., 1923 | Elephantine: aramäisch und englisch | gemeinfrei (Cowley 1931) | https://archive.org/details/aramaicpapyrioff00ahikuoft | Kern | Scan, OCR | Juden in Ägypten, Perserzeit | Neuere Lesungen (Porten/Yardeni) sind geschützt | Datei geöffnet, Text nur gestreift |
| Elephantine-Datenbank (Staatliche Museen zu Berlin) | Nach eigener Angabe über 10 000 Objekte | Text **CC BY-NC-SA 3.0 DE**; Bilder je Objekt | https://elephantine.smb.museum/project/legal_notice.html | nur nc | Web, TEI laut Projekt | Neueste Lesungen | Objektliste gab Fehler 500, Umfang und Download **nicht prüfbar** | Lizenz ja, Inhalt nein |
| ETCBC extrabiblical | Hebräische Inschriften mit Wortanalyse: Mescha, Siloah, Lachisch, Arad, Kuntillet Ajrud, Ketef Hinnom, Mesad Hashavyahu, Bileam | Daten **CC BY-NC 4.0** (README); die LICENSE-Datei (MIT) betrifft den Code | https://github.com/ETCBC/extrabiblical | nur nc | Text-Fabric | Originalwortlaut als Vorlage für eigene Übersetzungen | Projekt als «unsupported» markiert; Tel Dan fehlt | Lizenz und Textliste ja, Texte nicht gelesen |
| Thesaurus Linguae Aegyptiae, Auszug auf Hugging Face | 3606 neuägyptische Sätze mit **deutscher** Übersetzung | CC BY-SA 4.0 | https://huggingface.co/datasets/thesaurus-linguae-aegyptiae/tla-late_egyptian-v19-premium | Kern | JSONL | Gering: nur Einzelsätze ohne Textangabe | Israelstele nicht enthalten; die Website selbst sperrt automatische Abrufe | Datensatz ja, Website nein |
| CDLI | Katalog und Umschriften | **keine CC-Lizenz**: Text darf «freely copied, aggregated and re-used» werden, nach akademischem Brauch; Bilder nur nicht kommerziell | https://cdli.earth/terms-of-use | zitieren, für mehr Anfrage | ATF, CSV; Dump auf GitHub von August 2022 | Nachschlagen | Formulierung zu unbestimmt für den Kern | ja |

### B. Griechisch-römische Zeit

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **Josephus deutsch, Wikisource** | Jüdischer Krieg (Kohout 1901), Jüdische Altertümer (Clementz 1899), Gegen Apion und Selbstbiographie (Clementz 1900): **vollständig, alle vier «fertig»**, mit der heute üblichen Paragraphenzählung | Übersetzungen **gemeinfrei** (Kohout 1916, Clementz 1946); Website CC BY-SA 4.0 | https://de.wikisource.org/wiki/Juedischer_Krieg ; https://de.wikisource.org/wiki/Jüdische_Altertümer | Kern (vorsichtig als CC BY-SA führen) | Wikitext, HTML über API | Meistzitierte Quelle der App: Herodes, Pilatus, Parteien, Aufstand | Sprache um 1900; Clementz übersetzt Dindorfs, nicht Nieses Text; das Zeugnis über Jesus (18,63 f.) ist in seiner Echtheit umstritten und braucht einen Hinweis | ja; Krieg 2,167 f. und Altertümer 18,62–64 gelesen |
| Josephus griechisch und englisch, Perseus | Alle vier Werke; Niese 1885–95, Whiston | CC BY-SA 4.0, Vorlagen gemeinfrei | https://github.com/PerseusDL/canonical-greekLit | Kern | TEI-XML, nach Paragraphen | Urtext für eigene Übersetzung | Whiston (18. Jh.) nur zur Kontrolle | ja; Altertümer 18,55 f. gelesen |
| Philo, First1KGreek | 31 Schriften englisch (Yonge 1855), griechisch (Cohn u. a.) | CC BY-SA 4.0 | https://github.com/OpenGreekAndLatin/First1KGreek | Kern | TEI-XML | Pilatus (Gesandtschaft 299 ff.), Alexandria | Deutsche Ausgabe: siehe Fallen | ja; Gesandtschaft 299 f. gelesen |
| Tacitus, Sueton, Plinius d. J., Perseus | Lateinisch vollständig; Tacitus und Sueton auch englisch, Plinius' Briefe **nur lateinisch** | CC BY-SA 4.0 (Repository); bei Sueton und Plinius nichts im Dateikopf | https://github.com/PerseusDL/canonical-latinLit | Kern | TEI-XML | Annalen 15,44; Plinius 10,96 | Kurze Stellen besser selbst aus dem Latein übersetzen | ja; beide Stellen gelesen |
| Herodot, Polybios, Strabon, Perseus | Griechisch und englisch (Godley, Shuckburgh; Strabon ganz von Hamilton/Falconer, dazu Buch 6–14 von Jones) | CC BY-SA 4.0; Jones starb 1954, frei seit 2025 | wie oben | Kern | TEI-XML | Perser, Seleukiden, Geografie | Englische Fassungen des 19. und frühen 20. Jh. | Dateiköpfe ja |
| **Papyri.info, Übersetzungen** | 8001 Dateien; 166 mit Bezug zu Volkszählung oder Haushaltsmeldung (Stichwortsuche) | CC BY 3.0 | https://github.com/papyri/idp.data | Kern | EpiDoc-XML | Volkszählung (Lk 2), Steuern, Alltag der Verwaltung; ein Bar-Kochba-Brief (SB 8,9843) | 185 Übersetzungen «with permission» aus Editionen übernommen: weglassen oder einzeln klären. Ägypten ist nicht Judäa. | ja; SB 8,9843 und eine Haushaltsmeldung gelesen |
| **Inscriptions of Israel/Palestine (Brown)** | 5536 Inschriften, 4500 mit englischer Übersetzung, ca. 500 v. bis 640 n. Chr. | **CC BY-NC 4.0** | https://www.inscriptionsisraelpalestine.org/copyright/ | nur nc | EpiDoc-XML auf GitHub | Pilatus-Inschrift (caes0043), Synagogen, Gräber | Projekt beruft sich bei Editionen auf US-Fair-Use: Umschriften neuer Editionen vorsichtig nutzen. Die Texte selbst sind antik. | ja; Pilatus-Inschrift gelesen |
| Epigraphische Datenbank Heidelberg | Lateinische Inschriften, Stand 2019 | Widerspruch: Zenodo-Feld CC BY 4.0, Beschreibung CC BY-SA 4.0 | https://zenodo.org/records/3575155 | Kern (als CC BY-SA führen) | EpiDoc-XML | Provinzverwaltung, Militär | Website sperrt automatische Abrufe; Bestand zu Judäa nicht geprüft | Lizenz ja, Inhalt nein |
| Online Critical Pseudepigrapha | Griechische u. a. Texte, z. B. Aristeasbrief, Psalmen Salomos, Eupolemos | README: Texte CC BY 4.0; Website: «GPL v3.0 and Creative Commons» | https://github.com/OnlineCriticalPseudepigrapha/Online-Critical-Pseudepigrapha | Kern nur je Text | TEI-XML | Hasmonäerzeit, Pompejus (PsSal) | Vorlage je Text prüfen: Aristeas nach Thackeray 1914 ist frei; PsSal stützt sich auf Wright 2003 | ja, drei Dateien geöffnet |
| Kautzsch, Apokryphen und Pseudepigraphen, 1900 | 1–2 Makkabäer u. a. **deutsch** | gemeinfrei (Kautzsch 1910; übrige Übersetzer je Buch prüfen) | https://archive.org/details/dieapokryphenund01kautuoft | Kern | Scan | Hasmonäer | Text nicht als sauberes Digitalisat | nur Metadaten |
| Bibliothek der Kirchenväter (Freiburg i. Ü.) | Deutsche Väterübersetzungen | «unterstehen meines Wissens keinem Copyright mehr und dürfen daher frei verwendet werden» | https://bkv.unifr.ch/de/about/copyrights | Kern, **aber je Übersetzer prüfen** | DOCX, EPUB, PDF, RTF | Frühe Christen und Rom | Siehe Fallen (Eusebius) | ja |

### C. Darstellungen, Nachschlagewerke, Karten

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| Paulys Realencyclopädie (Wikisource) | **Deutsche** Fachartikel, z. B. Herodes (Otto 1941), Antiochos IV. (Wilcken 1944), Census (Kubitschek 1936), Iudaea (Beer 1946) | gemeinfrei je nach Autor; Website CC BY-SA 4.0 | https://de.wikisource.org/wiki/RE:Census | Kern je Artikel | Wikitext | Gut belegte Grundlage zu Ämtern und Herrschern | Feld TODESJAHR beachten: Pilatus (Autor †1978) und Essener (Autor †1960) sind geschützt; Forschungsstand bis etwa 1940 | ja, vier Artikel geöffnet |
| Schürer, Geschichte des jüdischen Volkes, 1901 ff. | Standardwerk **deutsch**: Hasmonäer, Herodianer, Statthalter, Parteien | gemeinfrei (Schürer 1910) | https://archive.org/details/geschichtedesjud0001demi | Kern | Scan, OCR | Fundstellen zu fast allem von 175 v. bis 135 n. Chr. | Veraltetes, abwertendes Bild des Judentums: nur für Fakten und Belege | OCR-Text geöffnet |
| Mommsen, Römische Geschichte, Buch 8 (Provinzen) | Mit Abschnitt über Judäa, **deutsch** | gemeinfrei (Mommsen 1903) | https://www.gutenberg.org/ebooks/3065 | Kern | Text | Provinzverwaltung | Urteile des 19. Jh. | Text geöffnet |
| Cliopatria (Seshat) | Grenzen von Staaten weltweit, 13 246 Datensätze | CC BY 4.0 | https://zenodo.org/records/24518977 | Kern | GeoJSON | Hintergrundflächen der Grossreiche | **Für Israel ungeeignet:** Juda endet 701 v. Chr., Judäa 5 n. Chr.; Edom, Moab, Ammon, Damaskus fehlen | ja, Daten geprüft |
| Wikidata | Herrscher, Amtszeiten, Verwandtschaft | CC0 (Daten) | https://www.wikidata.org/wiki/Wikidata:Copyright | Kern | JSON, SPARQL | Listen von Königen und Statthaltern | Einzelangaben widersprechen sich (z. B. Todesjahr Ungnad 1945/1947) | Lizenz ja |
| Livius.org | Artikel, Übersetzungen, u. a. Babylonische Chroniken | «All content copyright © Livius.org» | https://www.livius.org/ | nur zitieren | HTML | Chronik zur Einnahme Jerusalems 597 (ABC 5) | Übersetzung nach Grayson und Glassner bearbeitet, also doppelt geschützt | ja |
| World History Encyclopedia | Einführende Artikel | Laut Suchtreffern je Seite CC BY-NC-SA; Bedingungen untersagen umfangreiche Übernahme und KI-Training | https://www.worldhistory.org/static/terms-of-use/ | nur zitieren | HTML | Gering | Website lehnte den Abruf ab (403) | **nein** |
| Zeno.org | Ältere Nachschlagewerke | Nur «privat, nicht kommerziell»; Übernahme wesentlicher Teile in andere Datenbanken untersagt | http://www.zeno.org/Zeno/-/Lizenz%3A+Gemeinfrei | nur zitieren | HTML | Fundstellen | Gemeinfreies Werk, aber Digitalisat mit Auflagen | ja |
| Projekt Gutenberg (projekt-gutenberg.org) | Deutsche Klassiker | Nur privater Gebrauch; Weitergabe und Bearbeitung untersagt | https://projekt-gutenberg.org/nutzungsbedingungen/ | nur zitieren | HTML | — | Nicht verwechseln mit gutenberg.org | ja |
| LacusCurtius (Thayer) | Antike Autoren englisch | © Thayer, soweit nicht als frei markiert | https://penelope.uchicago.edu/Thayer/E/HELP/Copyright/home.html | nur zitieren | HTML | Cassius Dio u. a. | — | ja |
| Loebolus | 277 ältere Loeb-Bände | Gemeinfrei nur **in den USA** | https://ryanfb.xyz/loebolus/ | je Band prüfen | PDF | Urtexte | Todesjahr des Übersetzers entscheidet in CH/EU | ja |
| Achemenet, «Judaism and Rome» | Perserzeit; jüdische Quellen zu Rom | unbekannt | http://www.achemenet.com ; https://www.judaism-and-rome.org | bis zur Klärung nur zitieren | — | Hoch, falls frei | Beide Websites nicht erreichbar | **nein** |

### D. Nur unverändert nutzbar (ND): keine Bearbeitung, keine Übersetzung

Für uns heisst das: lesen, zitieren, verlinken, in eigenen Worten berichten.

| Buch | Inhalt | Lizenz | Beleg-URL | verifiziert |
|---|---|---|---|---|
| Udoh, To Caesar What Is Caesar's (2020) | Steuern und Verwaltung im römischen Palästina | CC BY-NC-ND 4.0 | https://muse.jhu.edu/book/75385 | ja |
| Moore, Aspects of Judean Life (2026) | Elephantine in der persischen Verwaltung | CC BY-NC-ND 4.0 | https://muse.jhu.edu/book/147625 | ja |
| Barnea/Kratz (Hg.), Yahwism under the Achaemenid Empire (2024) | Jahwe-Verehrung in der Perserzeit | CC BY-NC-ND 4.0 laut Suchtreffern zu Verlag und OAPEN | https://library.oapen.org/handle/20.500.12657/98792 | nein (Seite nicht abrufbar) |

Eine systematische Suche bei OAPEN und DOAB war nicht möglich: Beide Schnittstellen lehnten den Abruf ab (403). Ein Fachbuch unter CC BY zu diesem Thema habe ich nicht gefunden; das heisst nicht, dass es keines gibt.

## Fallen

1. **Eusebius deutsch (BKV):** Die Freiburger Website zeigt die Übersetzung von Philipp Haeuser, 1932. Haeuser starb am 25.2.1960, das Werk ist in der Schweiz und der EU bis Ende 2030 geschützt, trotz der Aussage «kein Copyright mehr». Ausweichen: Closs 1839 (https://archive.org/details/bub_gb_aZ8HAAAAQAAJ) oder eigene Übersetzung.
2. **Eusebius englisch (First1KGreek):** CC BY-SA angegeben, aber Mitübersetzer Oulton starb 1957: bis Ende 2027 geschützt. Der griechische Text ist davon nicht betroffen.
3. **Philo deutsch (Cohn/Heinemann u. a.):** Heinemann starb 1957 (frei ab 2028). Band 7 mit «Gegen Flaccus» und der «Gesandtschaft an Gajus» erschien erst 1964 (Angabe nach Wikisource): als geschützt behandeln. Gerade die Pilatus-Stelle also aus dem Griechischen selbst übersetzen.
4. **ORACC:** Wer die englische Übersetzung ins Deutsche überträgt, muss das Ergebnis unter CC BY-SA stellen. Solche Texte dürfen nicht unter das eigene CC0 geraten. Eine eigene Übersetzung aus der Umschrift (CC0) wäre frei.
5. **Loeb, Zeno, Projekt Gutenberg (.org-Adresse mit «projekt»):** Das Werk ist frei, die Website oder das Land setzt Grenzen.

## Die fünf lohnendsten Quellen

1. **Josephus deutsch auf Wikisource** (gemeinfrei; Website CC BY-SA 4.0). Die in der App am häufigsten genannte Quelle, vollständig, deutsch, paragraphengenau. Jede Fundstelle könnte zum lesbaren Text werden.
2. **ORACC** (Übersetzungen CC BY-SA 3.0, Daten CC0). Heutiger Forschungsstand zu Assyrien, Babylon und Persien, maschinenlesbar.
3. **Gressmann 1926** (gemeinfrei, seit 1.1.2026 vollständig). Fast alle gesuchten Zeugnisse auf Deutsch in einem Band. Am besten zusammen mit ORACC: Gressmann für den deutschen Wortlaut, ORACC zur Kontrolle.
4. **Perseus und First1KGreek** (CC BY-SA 4.0). Urtexte von Josephus, Philo, Tacitus, Sueton und Plinius; Grundlage für eigene Übersetzungen kurzer Stellen.
5. **Papyri.info** (CC BY 3.0), ergänzt durch **Inscriptions of Israel/Palestine** (CC BY-NC 4.0, nur data-nc). Echte Dokumente zu Volkszählung, Steuern und Amtsträgern.

Vorschlag (nicht vereinbart): mit rund 15 Zeugnissen beginnen, je mit Originalstelle, eigener deutscher Fassung, älterer Übersetzung als Kontrolle, Datierung und Hinweis auf Unsicheres.

## Lücken

- **Babylonische Chronik zur Einnahme Jerusalems 597 v. Chr. (ABC 5):** keine freie Übersetzung gefunden. Gressmann enthält sie dem Inhaltsverzeichnis nach nicht.
- **Tel-Dan-Inschrift:** keine freie Ausgabe oder Übersetzung gefunden.
- **Lachisch-Briefe:** Wortlaut nur in der nc-Quelle, keine freie Übersetzung gefunden.
- **Bar-Kochba-Briefe:** nur der griechische Brief SB 8,9843 gefunden; hebräische und aramäische fehlen.
- **Jüdische Gruppen, Hasmonäer:** freie Darstellungen sind über 80 Jahre alt; neuere sind geschützt oder ND.
- **Kleinstaaten (Edom, Moab, Ammon, Aram):** ausser Mescha und assyrischen Erwähnungen nichts Eigenes gefunden; Kartendaten fehlen.
- **Deutsche Übersetzungen von Tacitus, Sueton und Herodot:** kein geprüfter freier E-Text gefunden, nur Scans und Verweise.
- **Bilder** der Inschriften wurden nicht geprüft.
