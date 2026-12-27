# Personen und Chronologie: frei nutzbare Quellen

Stand 2026-12-27. KI-Recherche, keine Rechtsberatung, fachlich nicht geprüft. Lizenzen an der Primärquelle gelesen, wo «ja» steht.

## Was schon da ist

- `app/lesefluss/welt/personen.txt`: 304 Personen (eigener Entwurf) mit Vater, Mutter, Partner, Epoche, Ort. 159 davon tragen eine STEP-Kennung, 145 noch keine (z. B. Agrippa I., Agrippa II., Eva, Sara, Saul).
- `data/figures/`: 366 Dateien. Epochen: `app/lesefluss/welt/epochen.json` und `zeit.json`, mit Grenzjahren, aber ohne Regierungszeiten und ohne konkurrierende Datierungen.
- **Vorhandene Quellen, die mehr hergeben:**
  - **STEPBible-Data** ist als Quelle erfasst (TAHOT, TAGNT, TBESH, TBESG, TVTMS). Die Namensdatei **TIPNR** im selben Repository fehlt im Katalog und wird nicht genutzt. Sie verwendet dieselben Kennungen: 1 von allen geprüften Kennungen in `personen.txt` fehlt dort (Timotheus: `5095` statt `5095G`).
  - **UBS-Wörterbuch Griechisch** (`LEX-UBS-DGNT-GRC.json`, schon importiert) enthält 348 Personen-Bedeutungen mit eigener Kurzdefinition und Stellen, z. B. Herodes getrennt in Herodes I., Antipas und Agrippa I. Der hebräische Auszug enthält nach meiner Suche keine.
- **Lizenzangaben im Katalog:** In meinem Thema keine falsche gefunden; UBS (CC BY-SA 4.0) und STEPBible (CC BY 4.0) bestätigt. Die übrigen Einträge habe ich nicht nachgeprüft. Zwei Nachträge:
  - Der Hinweis in LIZENZEN.md, STEPBible bitte darum, Rohdaten nicht weiterzuverbreiten, ist halb überholt. Das README erlaubt heute einen Spiegel, wenn er aktuell bleibt und zurückverlinkt. Im Kopf der TIPNR-Datei steht die alte Bitte noch.
  - `SRC-ANE-TEXTS` (COS, ANET: geschützt) stimmt, aber für assyrische Königsinschriften gibt es mit ORACC eine freie Alternative.

## Tabelle

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **STEPBible TIPNR** | 3129 Personen, dazu Orte und anderes. Je Namensform alle Stellen; Eltern (1654), Partner (236), Geschwister, Kinder | CC BY 4.0 | https://github.com/STEPBible/STEPBible-Data (Ordner «Proper Nouns», Dateikopf und README) | **Kern** | TSV mit mehrzeiligen Datensätzen, 8 MB | Rückgrat für Kennung, Stellen, Verwandtschaft; passt direkt zu den Kennungen im Urtext | Beschreibungen laut README von «Claude 3 AI» erzeugt: nicht übernehmen. Stammesfeld fehlerhaft (Herodes Antipas «Ammon», Herodes d. Gr. «Canaan», Maria «Tribe of Levi», im Text daneben «tribe of Judah»). Setzt Klopas mit Alphäus gleich (Deutung). Namen nach ESV | ja, Stichprobe |
| **ACAI (BibleAquifer)** | 3426 Personendateien, 3130 Hauptpersonen; 307 Gruppen-, 79 Gottheiten-Dateien. Rollen bei 691, Vater bei 1617, Reden bei 401 | CC BY-SA 4.0 | https://github.com/BibleAquifer/ACAI/blob/main/LICENSE.md | **Kern** (BY-SA-Datei) | JSON je Person, 126 MB gesamt | Wortgenaue Zuordnung in SBLGNT und WLC, auch **Pronomen** und Subjekte. Gleiche Wortkennungen wie unsere MACULA-Daten: bei Herodes Antipas in Mk 6 passten 7 von 7 | Selbst «Initial Draft», Hebräisch lückenhaft. Übernimmt TIPNR-Fehler (Antipas «group:Ammon»). Kein Deutsch. Rechteinhaber uneinheitlich (README: Mission Mutual 2025, LICENSE: BiblioNexus 2024). «Key Terms» von UBS nur «by permission»: Ordner `keyterms` meiden | ja, Stichprobe |
| **Wikidata** | 1990 Einträge «menschliche Bibelfigur» (639 mit deutschem Namen), 20 Könige von Juda, 21 von Israel, 93 Hohepriester, Statthalter von Judäa 6–41 (7) und 44–70 n. Chr. (8) | CC0 (strukturierte Daten) | https://www.wikidata.org/wiki/Wikidata:Licensing | **Kern** | SPARQL, JSON | Amtszeiten von Herrschern, Hohepriestern, Statthaltern; Verknüpfung zu GND und weiteren Diensten | Könige folgen **nur einer** Chronologie (Beleg: Thiele). Hohepriester meist ohne Beleg. **Jahr-Falle:** Die Abfrage liefert `-0003` für 4 v. Chr. | ja, Stichprobe |
| **GND (Deutsche Nationalbibliothek)** | 438 Treffer «Personen der Bibel»; dazu Herrscher | CC0 1.0 | https://www.dnb.de/EN/Professionell/Metadatendienste/metadatendienste_node.html | **Kern** | JSON über lobid.org/gnd, RDF | **Deutsche** Namen, Varianten und Unterscheidungen (Jakobus der Ältere, der Jüngere, Bruder des Herrn); Lebensdaten der Herodianer | Klein; enthält vereinzelt Exegeten. 346 von 400 geladenen haben einen Wikidata-Verweis. Kaum Verwandtschaft, keine Stellenlisten | ja, Stichprobe |
| **CBPPEDR (CatholicOS)** | 3184 Einträge (3031 Einzelpersonen), 1075 mit Wikidata-Nummer; 93 mit Vermutungen samt Stimmen dafür und dagegen | `data/`: CC0 1.0. `docs/`, `registry/`: **CC BY-ND 4.0**. `scripts/`: Apache 2.0 | https://github.com/CatholicOS/cbppedr#licences | **Kern** (nur `data/`), vorerst zur Kontrolle | JSON | Beste Unterscheidung Gleichnamiger; strittige Gleichsetzungen als «gestützt, bestritten, verworfen» | Entwurf, Repository erst seit 22.11.2026. Fakten aus zwei geschützten Werken gezogen; ein Datenbankrecht der Verlage ist denkbar, das habe ich nicht geklärt. Verszählung der Nova Vulgata. Namen la/it/en | ja, Stichprobe |
| **PeriodO** | 508 Sammlungen, 9537 Periodendefinitionen, viele zur Levante | CC0 1.0 | https://perio.do/license/ | **Kern** | JSON, CSV, Turtle | Konkurrierende Epochengrenzen **mit Fundstelle**: Eisenzeit IIA 1000–900, 1000–925 oder 1000/900–925/800 v. Chr. | Archäologische Perioden, keine Personen oder Ereignisse | ja, Stichprobe |
| **ORACC: RINAP, RIAo, SAAo** | Assyrische Königsinschriften und Briefe mit englischer Übersetzung; Sanherib allein 261 Texte, 557 Eigennamen | Website: CC BY-SA 3.0. JSON-Paket RINAP 3: «released under the CC0 license» | https://oracc.museum.upenn.edu/rinap/ ; http://oracc.museum.upenn.edu/json/rinap-rinap3.zip | **Kern** (vorsichtig als BY-SA 3.0 behandeln) | JSON, HTML | Ausserbiblische Belege: Hiskija 33-mal, Merodach-Baladan 52-mal; Belagerung Jerusalems aus assyrischer Sicht | Website und Datenpaket nennen verschiedene Lizenzen. Paket nur für RINAP 3 geprüft | ja, Stichprobe |
| **Wikipedia, Königs- und Hohepriesterlisten** | de: Könige Israels und Judas (Gertz, Frevel), Hohepriester 37 v.–70 n. Chr.; en: Spalten Albright, Thiele, Galil, Kitchen | CC BY-SA 4.0 | https://de.wikipedia.org/wiki/Liste_der_Könige_Israels ; https://en.wikipedia.org/wiki/Kings_of_Israel_and_Judah | **Kern** (BY-SA), besser nur als Wegweiser | Wikitext | Einzige gefundene freie Gegenüberstellung mehrerer Königschronologien | Englische Tabelle trägt den Hinweis, dass Belege für die vier Spalten fehlen: an den Büchern nachprüfen | ja, Stichprobe |
| **Aquifer / Tyndale Open Bible Dictionary** | 6130 englische Artikel, darunter «Chronology of the Bible» AT und NT, «Herod, Herodian Family», «Mary» (6–7 Frauen) | CC BY-SA 4.0 | https://github.com/BibleAquifer/AquiferOpenBibleDictionary ; https://tyndaleopenresources.com/ | **Kern** (BY-SA) | JSON, MD, DOCX, PDF | Ausformulierter Hintergrund, übersetz- und bearbeitbar | Evangelikale Grundhaltung (z. B. zur historischen Zuverlässigkeit), kein Deutsch. Übersetzungen bleiben BY-SA, nicht CC0 | ja, Stichprobe |
| **Aquifer Open Study Notes, Profiles** | 124 Porträts, u. a. «Women Named Mary», Herodes d. Gr., Antipas, Agrippa I. und II., Pilatus, Annas und Kajaphas, Kyrus II. | CC BY-SA 4.0 | https://github.com/BibleAquifer/AquiferOpenStudyNotesProfiles | **Kern** (BY-SA) | JSON, MD | Vorlage für längere Personentexte | wie oben | Lizenz ja, Texte nicht gelesen |
| **unfoldingWord Translation Words** | 953 Artikel, darunter Personennamen | CC BY-SA 4.0 | https://github.com/BibleAquifer/UWTranslationWords | **Kern** (BY-SA) | JSON, MD | Sehr einfache Kurztexte | Knapp; keine deutsche Fassung gefunden | Lizenz ja |
| **Theographic Bible Metadata** | 3067 Personen, 450 Ereignisse mit Datum, 23 Gruppen; Easton-Artikel | CC BY-SA 4.0; README: mehrere Ursprungsquellen haben eigene Lizenzen | https://github.com/robertrouse/theographic-bible-metadata | Personen: **Kern** (BY-SA), aber TIPNR ist freier. Zeitachse: **nicht** | JSON, CSV | Höchstens Ereignisliste mit Beteiligten | Alle Daten nach **einer** ultrakurzen Chronologie (F. N. Jones, nach Ussher): Schöpfung 4004, Omri ab 929 v. Chr. Easton (1897) gibt dem Herrenbruder Jakobus und Jakobus Alphäi denselben Text. Eigenes Fehlerregister: 37 offen, 24 ungeklärt | ja, Stichprobe |
| **BibleData (Brady Stephenson)** | Rund 3000 Personen, 5450 Beziehungen, Epochen mit Rechenweg | CC BY 4.0 | https://github.com/BradyStephenson/bible-data | **Kern** | CSV | Rechenweg der Regierungszeiten aus dem Bibeltext, Schritt für Schritt | Zählt in Jahren ab Schöpfung, nicht v. Chr.; Epochen und Ereignisse laut README unfertig; eigene Hypothesen des Autors | ja, Stichprobe |
| **ChronOntology (DAI)** | 13 889 Perioden, teils deutsch benannt | CC BY 4.0 (Fusszeile) | https://chronontology.dainst.org/ | **Kern**, nur Namen und Daten | JSON-API | Deutsche Periodennamen, Verknüpfung zum DAI-Ortsverzeichnis | Beschreibungen zitieren Dritte (Getty, ein Fachbuch «Companion …»): Texte nicht übernehmen | ja, Stichprobe |
| **Walter Otto, Herodes (1913)** | Artikel der Realencyclopädie zu Herodes d. Gr., Archelaos, Antipas, Herodias u. a., **deutsch** | gemeinfrei (Commons: PD-old-70-1923) | https://de.wikisource.org/wiki/Herodes | **Kern** | Wikitext, korrigiert | Ausführlich, mit Quellenangaben | Forschungsstand 1913, Sprache der Zeit | ja; Sterbejahr des Autors (1941) aus Vorwissen |
| **Schürer, Geschichte des jüdischen Volkes** (1886–1909); **Guthe, Kurzes Bibelwörterbuch** (1903); **Riehm, Handwörterbuch** (1884/1893) | Deutsche Standardwerke zu Herodianern, Statthaltern, Hohepriestern, Personen | gemeinfrei (Autoren über 70 Jahre tot, aus Vorwissen); Archive.org bei Schürer 1886: «NOT_IN_COPYRIGHT» | https://archive.org/details/geschichtejudis01schu ; https://archive.org/details/kurzesbibelwrter00guth | **Kern** | Scan | Deutsche Fachtexte zum Nachschlagen | Veraltet, stellenweise zeitbedingte Urteile über das Judentum; Texterkennung nicht geprüft | teilweise |
| **NASA-Finsterniskatalog** | Berechnete Sonnen- und Mondfinsternisse | nicht geschützt, Namensnennung erbeten | https://eclipse.gsfc.nasa.gov/SEpubs/copyright.html | **Kern** | HTML, Tabellen | Fixpunkte absoluter Datierung | Daten nicht angeschaut | Lizenz ja |
| **Nomisma.org** | Münzherren und Begriffe der Numismatik | Begriffe CC BY; angeschlossene Sammlungen oft ODbL | https://nomisma.org/ | Kern nur für Begriffe | RDF, JSON-LD | Herrscher mit Münzen | Lizenz je Datensatz; Judäa nicht geprüft | Lizenz ja |
| **Trismegistos People** | Personen in antiken Texten, Schwerpunkt Ägypten | CC BY-SA 4.0 | http://www.trismegistos.org/dataservices/ | Kern, geringer Nutzen | JSON/RDF **je Einzelperson** | Kaum biblische Personen zu erwarten | Gesamtabzug nur für Orte angeboten; Seite mit den Bedingungen gab 403 | Lizenz ja |
| **PNA (Prosopographie der Assyrer)** | Gedruckt; online Ergänzungen (PNAo); Netzwerkdaten mit über 17 000 Personen | Druck: geschützt. PNAo: CC BY-SA 3.0. Zenodo-Netzwerk: CC BY-SA 3.0 | http://oracc.museum.upenn.edu/pnao/ ; https://zenodo.org/records/6220409 | Druck nur zitieren; Rest Kern, geringer Nutzen | HTML, CSV | Spezialfragen | Die Quelldaten selbst sind aus Rechtsgründen nicht veröffentlicht | Lizenz ja |
| **CTIJ (Tel Aviv)** | Keilschrifttexte zu Israeliten und Judäern, 744–330 v. Chr. | widersprüchlich: «All Rights Reserved» **und** «CC BY-SA» auf derselben Seite | http://oracc.org/ctij/ | **Anfrage** | Datenpaket gab Fehler 500 | Judäer im Exil: sehr passend | Lizenz klären | Widerspruch ja |
| **Prosobab (Leiden)** | Babylonien ca. 620–330 v. Chr. | CC BY-NC 4.0 laut Suchauszug | https://prosobab.leidenuniv.nl/ | nur nc | Datenbank | Umfeld des Exils | Server antwortete nicht | **nein** |
| **World History Encyclopedia** | Artikel und Zeitleisten | je Seite verschieden, oft CC BY-NC-SA | https://www.worldhistory.org/static/terms-of-use/ | höchstens nur nc | HTML | Allgemeiner Hintergrund | Seite gab 403; Lizenz je Artikel prüfen | **nein** |
| **AccordBible Chronology** | 138 Ereignisse (83 AT, 55 NT) mit Hauptdatum, **Alternativdaten**, Beleg, Gewissheit und Begründung | CC BY-NC-SA 4.0 (README, keine eigene Lizenzdatei) | https://github.com/accordbible/bible-chronology | **nur nc** | Python-Listen | Genau unser Modell: z. B. erstes Passa des öffentlichen Wirkens mit Alternative 30 n. Chr. und dem Anker «46 Jahre Tempelbau» | Private Notizen, mit KI geordnet; Bilder und Buch-Zeitleisten KI-erzeugt. Beim Auszug ist das frühe Datum (1446 v. Chr.) der Anker | ja, Stichprobe |
| **Livius.org** | Artikel zu Personen und Dynastien | «All content copyright © … Livius.org» | https://www.livius.org/ | **nur zitieren** | HTML | Verweis | Frei lesbar, nicht frei verwendbar | ja |
| **WiBiLex, die-bibel.de** | Wissenschaftliche deutsche Artikel | nicht lesbar (403), als geschützt behandeln | https://www.bibelwissenschaft.de/ | **nur zitieren** | HTML | Beste deutsche Nachweise | — | **nein** |
| **Ökumenisches Verzeichnis der biblischen Eigennamen (Loccum)** | Deutsche Normformen der Namen | keine Lizenzangabe gefunden | https://www.die-bibel.de/loccumer-richtlinien | **nur zitieren** | — | Schreibweise prüfen | Liste nicht übernehmen | **nein** |
| Syriaca.org; PBW; LGPN; DPRR; PIR | Syrische, byzantinische, griechische, römische Personen | Syriaca CC BY 4.0; PBW, LGPN, DPRR nicht erreichbar; PIR ohne gefundene Angabe | https://syriaca.org/persons/index.html | derzeit nicht nötig | — | Ausserhalb von Zeit oder Raum | — | nur Syriaca |

## Stichprobe: Gleichnamige

| | Marias | Herodes-Familie |
|---|---|---|
| TIPNR | 6: Mutter Jesu, Magdalena, Betanien, Klopas (zugleich Mutter des Jakobus und Joses), Mutter des Markus, Rom | 4 getrennt (Herodes d. Gr., Antipas, Agrippa I., Agrippa II.), dazu Archelaus und zwei Philippus |
| ACAI | 7: trennt Maria des Klopas von der Mutter des Jakobus | gleich |
| CBPPEDR | 7: trennt ebenso | gleich (Archelaus nicht nachgesehen) |
| Theographic | 6 | gleich; «Philip» zweimal ohne Unterscheidung im Titel |
| BibleData | 6; Eintrag für die Mutter des Jakobus nicht gefunden | ein Philippus für Mt 14,3, als Tetrarch bezeichnet |

Ob Maria des Klopas und die Mutter des Jakobus dieselbe Frau sind, ist also schon eine Deutung, die im Datenmodell sichtbar bleiben sollte.

## Stichprobe: gleiche Könige, andere Jahre (v. Chr.)

| Quelle | Omri | Hiskija |
|---|---|---|
| Wikidata (nach Thiele) | 885–874 | 715–686 |
| GND | 878–871 | 728–699 |
| Wikipedia deutsch (nach Gertz) | 882/878–871 | 723–695 |
| Theographic (Jones/Ussher) | 929–918 | 726–697 |

Keine Quelle darf deshalb allein als «das Datum» in die App.

## Die lohnendsten Quellen

1. **STEPBible TIPNR** (CC BY 4.0): freieste vollständige Grundlage, gleiche Kennungen wie im Urtext der App. Nur Kennungen, Stellen und Verwandtschaft übernehmen.
2. **ACAI** (CC BY-SA 4.0): einzige geprüfte Quelle, die auch Pronomen einer Person zuordnet; lässt sich über die MACULA-Kennungen anschliessen. Als eigene BY-SA-Datei führen.
3. **Wikidata und GND** (beide CC0): Amtszeiten und deutsche Namen. Jedes Datum mit Chronologie und Beleg speichern.
4. **PeriodO** (CC0): konkurrierende Epochengrenzen mit Fundstelle.
5. **ORACC/RINAP** (CC BY-SA 3.0 bzw. CC0): Originalzeugnisse zu Hiskija, Sanherib und anderen.

Zusätzlich: CBPPEDR (CC0) als Kontrolle bei Gleichnamigen, sobald eine geprüfte Fassung erscheint, und AccordBible (CC BY-NC-SA) in `data-nc/` als Vergleich für Alternativdaten.

## Lücken

- **Königschronologien:** Keinen freien, belegten Datensatz gefunden, der Thiele, Galil, Begrich/Jepsen und andere nebeneinanderstellt. Einzelne Jahreszahlen sind Sachangaben; eine eigene kleine Tabelle mit Fundstelle je Zahl wäre der Weg.
- **Hohepriester und Statthalter:** Daten bei Wikidata oft unbelegt (Statthalter nicht einzeln geprüft); an Josephus (Ant. 20) und Schürer prüfen.
- **Leben Jesu und Paulus:** Als Daten mit Alternativen nur AccordBible gefunden (nc). Im freien Kern gibt es dazu nur Artikel.
- **Deutsche Personentexte:** Keine moderne freie Sammlung gefunden; frei sind nur alte Werke oder eigene Texte.
- **Nicht erreichbar oder nicht verifiziert:** Prosobab, World History Encyclopedia, WiBiLex, PBW, LGPN, DPRR, Lizenz des Loccumer Verzeichnisses.
