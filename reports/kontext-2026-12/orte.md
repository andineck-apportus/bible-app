# Orte, Geografie, Archäologie: frei nutzbare Quellen

Recherche vom 27. Dezember 2026 (KI-Recherche, keine Rechtsberatung). Lizenzen an der Primärquelle gelesen, soweit nicht anders vermerkt. Stichprobe: Bethsaida, Emmaus, Sichem, Kafarnaum. «Verifiziert: ja» heisst: Lizenztext **und** echte Daten angesehen. «Teilweise» heisst: nur eines davon oder Widerspruch offen.

Klassen: **Kern** = `data/` (PD, CC0, CC BY, CC BY-SA) · **nur nc** = `data-nc/` · **gesondert (ODbL)** = eigene Schicht · **nur zitieren** · **Anfrage**

## 1. Was schon da ist und mehr hergibt

| Quelle (Katalog) | Heute genutzt | Was brachliegt | Lizenzangabe im Katalog |
|---|---|---|---|
| **OpenBible-Geodaten** (`SRC-OPENBIBLE-GEO`) | je Ort nur die wahrscheinlichste Lage, dazu «unsicher» ja/nein | Alle Alternativen mit Punktzahl, Stimmenzahl und Verlauf je Jahrzehnt. **417 von 1342** Orten haben mindestens zwei Lagen ab 100 Punkten, bei **466** liegt die beste unter 500. Beispiele: Emmaus = Qalunya 338, Nikopolis 240, el-Qubeibeh 60; Bethsaida = et-Tell 466, el-Araj 172; Sinai mit acht oder mehr Kandidaten. Dazu Gebietsumrisse und Unschärfezonen (588 Geometrien), 442 Literatureinträge, Verweise auf Wikidata (655) und Pleiades (122) | richtig (CC BY 4.0). 51 heutige Lagen tragen OSM-Koordinaten (ODbL); der Import lässt sie zu Recht weg. Bilder haben je eigene Lizenzen |
| **Natural Earth** (`SRC-NATURAL-EARTH`) | Umrisse 1:50 Mio. | Reliefbilder 1:10 Mio. (Shaded Relief, Gray Earth), Flüsse 1:10 Mio., Höhenpunkte, historische Seen | richtig (gemeinfrei) |
| **UBS Open License** (`SRC-UBS-DGNT`, `SRC-UBS-DBH`) | nur Wörterbücher | im selben Repo: **Bible Routes**, 179 GeoJSON-Dateien zu biblischen Wegen (siehe Tabelle) | für Routen neu einzutragen: CC BY-SA 4.0 |
| **First1KGreek** (für Swete genutzt) | nur Swete | im selben Repo: **Eusebius, Onomastikon** (siehe Tabelle) | für Eusebius neu einzutragen: CC BY-SA 4.0 |

Bei den beiden Orts- und Kartenquellen fand ich keine falsche Lizenzangabe. Die übrigen Katalogeinträge habe ich nicht geprüft.

## 2. Tabelle

### Orte und Identifikationen

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **Pleiades** | 41 480 antike Orte (Version 4.1, Mai 2025; Repo Dez. 2026 aktuell), Namen mit Originalschrift und Zeitraum, Lagen mit Genauigkeit, Literatur | CC BY 3.0 | https://pleiades.stoa.org/credits · https://github.com/isawnyu/pleiades.datasets | Kern, **ohne** OSM-Lagen | JSON, CSV, RDF | Namensformen durch die Zeit (Sichem: Συχέμ, שְׁכֶם, Tell Balata), Verknüpfungsnummer | Viele Lagen sind aus OpenStreetMap importiert (7 von 10 geprüften Orten); **Bethsaida hat nur eine OSM-Lage**. Die CC-BY-Angabe löst die ODbL-Frage nicht. Schwerpunkt griechisch-römisch, viele Einträge knapp | ja |
| **CIGS** (Keilschrift-Fundorte, Uppsala) | 598 Fundorte, 39 im Gebiet Israel/Palästina/Jordanien/Südlibanon | CC BY 4.0 | https://zenodo.org/records/14568765 | Kern | CSV, GeoJSON, KML | Orte, an denen Keilschrift gefunden wurde (Hazor, Megiddo, Sichem, Jerusalem) | sagt nur «Fundort», nicht welcher Text | ja |
| **ANE Site Placemarks** (O. Pedersén, Uppsala) | 3690 Punkte, 307 im engeren Gebiet, alte und heutige Namen | CC BY 4.0 | https://zenodo.org/records/6384045 | Kern | KMZ | Assyrische, babylonische Namensformen; Ersatz für OSM-Lagen | keine Belege je Punkt, «?» als einzige Unsicherheit | ja |
| **ACAI** (BibleAquifer) | Orte, Personen, Gruppen je Vers und Urtextwort, Kurzbeschreibung, Nummern zu OpenBible, Pleiades, Wikidata, DARE | CC BY-SA 4.0 | https://github.com/BibleAquifer/ACAI | Kern (BY-SA) | JSON | Bindeglied zwischen den Verzeichnissen, Ort je Urtextwort | kein Deutsch; Beschreibungen kurz und teils aus UBS abgeleitet; Urheberangabe uneinheitlich (README: Mission Mutual 2025, LICENSE: BiblioNexus 2024) | ja |
| **Tyndale / Aquifer Open Bible Dictionary** | Lexikonartikel, auch zu Orten (Emmaus 420 Wörter, Ephesus 787, Edom 1482) | CC BY-SA 4.0 | https://tyndaleopenresources.com · https://github.com/BibleAquifer/AquiferOpenBibleDictionary | Kern (BY-SA) | JSON, Markdown | Textgrundlage für «Damals» zu Orten, als Gegenprobe zum eigenen Entwurf | evangelikale Prägung, keine Einzelbelege, englisch; Übersetzung bleibt BY-SA | ja |
| **Trismegistos Places** | Orte der antiken Textfunde, Verknüpfung zu 20 Projekten | CC BY-SA 4.0 (Data Services) | https://www.trismegistos.org/dataservices/ · https://www.trismegistos.org/terms-of-use.html | Kern (BY-SA), vorher klären | JSON, RDF, CSV | Fundorte von Papyri und Inschriften | **Widerspruch**: Nutzungsbedingungen beschränken auf «research purposes», nennen im selben Text CC BY-SA. Schwerpunkt Ägypten; Emmaus über Pleiades-Nummer nicht verknüpft | teilweise |
| **iDAI.gazetteer** (DAI) | Ortsnamen vieler Sprachen, archäologische Orte | CC BY 4.0 nur laut Drittkatalog | https://open-epihub.cnr.it/resources/65 | Anfrage bzw. Lizenz nachprüfen | JSON | deutsche Namensformen | Sichem unter «Nablus» geführt, Bethsaida nur als et-Tell ohne Koordinate, Emmaus nicht gefunden. Lizenzseite war aus diesem Netz gesperrt | **nein** (Lizenz) |
| **Wikidata** | rund 1000 archäologische Stätten mit Koordinate (Israel 767, Palästina 102, Jordanien 142) | CC0 | https://www.wikidata.org/wiki/Wikidata:Licensing (nicht eigens geöffnet) | Kern | SPARQL, JSON | Verknüpfung, deutsche Namen | Belege und Qualität schwanken | teilweise |
| **DARE** (Åhlfeldt) | Atlas des Römischen Reichs | nur aus zweiter Hand: CC BY | https://imperium.ahlfeldt.se | Anfrage | API | Ergänzung | Website zeigt keine Lizenz, Repo `johaahlf/dare` (Apache-2.0) ist Code | **nein** |
| **Vici.org** | Karte antiker Stätten | Texte CC BY-SA, Metadaten CC0, Bilder und Linien je eigen | https://vici.org/about | Kern (Metadaten) | API | Ergänzung | Nutzerbeiträge; Daten nicht angesehen | teilweise |
| **Ortsangaben der Bibel (odb)**, Gertz/Gass | 419 Ortsnamen, dreisprachig, mit Forschungsstand und Literatur, **deutsch** | © Autorinnen und Autoren. Verbreitung von Artikeln für Unterricht und Weiterbildung in kirchlichen und gemeinnützigen Einrichtungen gestattet | https://www.odb.bibelwissenschaft.de/ | nur zitieren; **Anfrage lohnt** | HTML | beste deutsche Fachreferenz zur Lage alttestamentlicher Orte | keine offene Lizenz, keine Bearbeitung | ja (Lizenz) |
| **ToposText** | griechische Orte mit Textstellen | «with appropriate attribution», keine benannte Lizenz | https://topostext.org/TT-downloads | Anfrage | KMZ, JSON-LD | Paulus-Orte | Rechte an den Texten unklar | teilweise |
| **STEPBible TIPNR** | Eigennamen der Bibel | CC BY 4.0 | https://github.com/STEPBible/STEPBible-Data | Kern, nur Zuordnungen | TXT | Namen je Urtextform | Lagen stammen aus OpenBible (nichts Neues); **Beschreibungen laut README von einem KI-Modell erzeugt**, nicht als Beleg verwenden | teilweise |

### Strassen, Wege, Reisezeiten

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **Itiner-e** (statische Fassung 2024, v1.3) | 14 769 Strassenabschnitte, rund 299 000 km; 472 berühren Israel/Palästina/Jordanien (202 sicher, 235 vermutet, 35 hypothetisch), mit Literatur je Abschnitt | CC BY 4.0 (Website, DataCite und Zenodo-Seite stimmen überein) | https://itiner-e.org/about · https://zenodo.org/records/17122148 | Kern | GeoJSON, GPKG, SHP | echte Strassenverläufe statt gerader Linien, **mit Sicherheitsstufe**: Jerusalem–Jericho, Emmaus–Jerusalem, Neapolis–Jerusalem | **Römisch**, etwa 300 v. bis 300 n. Chr., die geprüften Abschnitte tragen kein Datum. Nicht als Weg Abrahams oder Jesu ausgeben. Koordinaten in EPSG:3395, nicht in Längen-/Breitengrad | ja |
| **ORBIS v2** (Stanford) | 678 Orte, 2208 Verbindungen mit km, Tagen, Kosten und Art (Strasse, Küste, See, Fluss) | CC BY 3.0 | https://purl.stanford.edu/mn425tz9757 | Kern | CSV | Reisezeiten: Jerusalem–Caesarea 2,6 Tage, Jerusalem–Damaskus 8,6 Tage, Caesarea–Rom 27,9 Tage | Modell um 200 n. Chr., 30 km je Tag zu Land; nur die billigste Verbindung je Paar, keine Jahreszeiten. 55 Orte ohne Koordinate, Spalten x/y vertauscht. In Palästina nur wenige Orte. Eigene Berechnung aus der Tabelle | ja |
| **UBS Bible Routes** (L. Ritmeyer) | 179 Dateien: Abraham bis Paulus | CC BY-SA 4.0 | https://github.com/ubsicap/ubs-open-license/tree/main/ubs-bible-routes | Kern (BY-SA), nur nach Prüfung je Weg | GeoJSON, SVG | Gegenprobe zu `reisen.txt` | Leere Eigenschaften, keine Belege, Richtung teils umgekehrt. **«Road to Emmaus» endet bei el-Bireh**, rund 10 km von el-Qubeibeh und 22 km von Nikopolis entfernt | ja |
| **By Road and by Sea / Roads of the Roman Empire** (T. Hotham, Nov. 2026) | Reisezeiten ab Rom auf Itiner-e, 211 Häfen, Segelzeiten nach Casson | CC BY 4.0 | https://zenodo.org/records/24136590 · https://zenodo.org/records/24134851 | Kern | CSV, GeoJSON | Gegenprobe zu ORBIS für die Romreise des Paulus | Einzelarbeit, keine Fachprüfung ersichtlich; stützt Tempi teils auf Wikipedia | teilweise |
| **VIA-TARIQ** (A. Pažout) | Strassen der Levante 650–1517 n. Chr. | CC BY 4.0 | https://zenodo.org/records/21981430 | Kern | GeoJSON, SHP | gering, nur Nachleben der Wege | nicht biblische Zeit | teilweise |
| **Wegstationen Idumäa** (P. Leiverkus, Dez. 2026) | Gehzeiten Lachisch, Marescha, Hebron–Jerusalem, Beerscheba, Arad in persischer Zeit | CC BY 4.0 | https://zenodo.org/records/24751286 | Kern | ZIP mit Skript | Gehzeiten im Bergland, übertragbare Methode | reines Modell, laut Autor nicht an Quellen geprüft | teilweise |
| **Häfen der Antike** (A. de Graauw) | Hafenkatalog | CC BY 4.0 | https://www.ancientportsantiques.com/ | Kern | Web, Download | Seereisen des Paulus | Daten nicht angesehen | teilweise |
| **DARMC / MAPS** (Harvard) | Strassen, Orte | nicht feststellbar | https://darmc.harvard.edu/data-availability | nicht verwenden | SHP | durch Itiner-e überholt | Zugriff gesperrt | **nein** |

### Reiche und Grenzen

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **Cliopatria** (Seshat) | 13 246 Datensätze, rund 1600 Reiche, 3400 v. bis 2024 n. Chr. | CC BY 4.0 | https://github.com/Seshat-Global-History-Databank/cliopatria (LICENSE.md) | Kern | GeoJSON | **Grossreiche** je Jahr: Ägypten, Assur, Babylon, Persien, Ptolemäer, Seleukiden, Rom | Für das Land selbst zu grob: Juda gehört dort schon 700 und 600 v. Chr. ganz zu Assur bzw. Babylon (kein Vasallenstatus), 1000 v. Chr. umfasst Israel auch Rabba. Moab, Edom, Ammon, Aram-Damaskus und Herodes fehlen | ja |
| **AWMC geodata** | Reich des Herodes, Hasmonäer, Perser, Alexander, Rom 60 v./117/200 n. Chr. mit Provinzen; Strassen, Küsten | **ODbL 1.0** | https://github.com/AWMC/geodata (LICENSE.txt, README) | gesondert (ODbL) | GeoJSON | Hasmonäer und Herodes, die sonst fehlen | Abgeleitete Datenbank muss wieder unter ODbL stehen, Karte braucht Quellenhinweis; nicht mit Kerndaten mischen. Flächen ohne Beschreibung, eine Fläche je Reich | ja |
| **OpenHistoricalMap** | historische Grenzen, nutzergepflegt | CC0, einzelne Objekte CC BY/BY-SA (Feld `license`) | https://www.openhistoricalmap.org/copyright | Kern, Lizenz je Objekt | Overpass, OSM | später prüfen | Für das Gebiet vor Christus nur 17 Umrisse (Rom, Ptolemäer, Phönizien), ohne Quellenangabe | ja |
| **historical-basemaps** (Ourednik) | Weltkarten je Stichjahr | **GPL-3.0** | https://github.com/aourednik/historical-basemaps | nicht verwenden | GeoJSON | – | GPL passt nicht zum Kern; Herkunft teils anonyme Schülerarbeiten; laut README Entwurf | ja (Lizenz) |

### Grabungen, Siedlungen, Funde

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **From Villages to Empires** (Titolo/Palmisano, Turin, v1.2 Okt. 2025) | rund 5550 Fundstätten, 14 273 Siedlungsphasen, Kupferzeit bis Byzanz, mit Fläche und Surveyband | CC BY 4.0 | https://github.com/UnitoAssyrianGovernance/villages-to-empire-dataset · https://doi.org/10.5281/zenodo.15111732 | Kern | CSV, GPKG | «War der Ort damals bewohnt, wie gross?» Sichem, Samaria (12 ha in Eisen IIa, 60 ha in IIb), Silo, Lachisch, Hebron, Jericho, Betlehem | Nur Samaria und Juda: **kein Galiläa, kein Golan, kein Jordanien, keine Küste bei Aschdod**. Flächen fast durchwegs mit Güte C (meist gleiche Zahl für alle Phasen). Surveykeramik beweist keine Besiedlung im Einzeljahr | ja |
| **Katalog Stufenbecken** und **Katalog Steingefässe** in Galiläa (R. Bonnie) | alle bekannten Mikwen bzw. Steingefässfunde, je Fundort beschrieben und belegt | CC BY 4.0 | https://zenodo.org/records/1482679 · https://zenodo.org/records/1482719 | Kern | CSV, PDF | jüdisches Leben in Galiläa zur Zeit Jesu; Steinkrüge in [[JHN.2.6]] | Stand 2018, ohne Koordinaten in der Tabelle | ja |
| **Kammergräber Syrien-Palästina** (M. Gwiazda) | Gräber von über 650 Fundorten, 1. Jt. v. und n. Chr. | CC BY 4.0 | https://zenodo.org/records/4156221 | Kern | CSV, XLS | Grabformen, Hintergrund zu Begräbnissen | Stand 2020, CSV unsauber (doppelte Anführungszeichen) | ja |
| **Radiokarbondaten Südlevante** (M. Bunbury) | rund 4650 Messungen, auch Jordanien | CC BY 4.0 | https://zenodo.org/records/14788974 | Kern | CSV | Datierung einzelner Schichten (Jericho: 160 Zeilen) | Fachdaten, für Leser kaum direkt brauchbar | ja |
| **ʿAtiqot** (IAA-Fachzeitschrift) | Grabungsberichte | **CC BY-NC 4.0**; Bilder und Pläne Dritter ausgenommen | https://publications.iaa.org.il/atiqot/policies.html | nur nc | PDF | Belege zu Grabungen | Lizenzvermerk je Artikel erst ab Band 120 (April 2026). Die Domain atiqot.org.il ist eine andere Website | ja (Lizenz) |
| **Hadashot Arkheologiyot** | Kurzberichte zu Grabungen in Israel | keine Lizenz gefunden | https://hadashot.iaa.org.il/about_eng.aspx | nur zitieren | HTML | aktuelle Funde | – | teilweise |
| **Archaeological Survey of Israel** | Fundstellen je Kartenblatt | keine Bedingungen gefunden; eine andere IAA-Website: «All rights reserved» | https://survey.iaa.org.il/ | nur zitieren / Anfrage | HTML | Galiläa, Golan, Küste | schliesst genau die Lücke von «Villages to Empires» | **nein** |
| **EAMENA** | über 338 000 Einträge Naher Osten und Nordafrika | Datenbankseite: CC BY 4.0; Copyright-Seite: «All content is copyright … unless indicated otherwise» | https://eamena.org/database · https://eamena.org/copyright | Kern nur für Datensätze auf Zenodo | GeoJSON | für uns derzeit klein | auf Zenodo für unser Gebiet nur 10 zerstörte Stätten in Gaza gefunden; Zugang zur Datenbank mit Konto | teilweise |
| **MEGA-Jordan** | Fundstellen Jordanien | nicht feststellbar, Website nicht erreichbar | http://www.megajordan.org/ | Anfrage | – | Moab, Edom, Ammon, Peräa | – | **nein** |
| **West Bank Database** (Greenberg/Keinan) | Grabungen und Surveys 1967–2007 | © 2009 Raphael Greenberg und Adi Keinan | https://www.tau.ac.il/humanities/abraham/publications/WBADB_sourcebook.pdf | nur zitieren | PDF | – | Sachangaben sind über «Villages to Empires» unter CC BY verfügbar | ja (Lizenz) |
| **Open Context** | Grabungsdaten weltweit | nur Public Domain oder CC, meist CC BY, **je Datensatz verschieden** | https://opencontext.org/about/terms | Kern bzw. nc, je Datensatz | JSON, CSV | einzelne Grabungen | Daten wegen Bot-Schutz nicht angesehen; Abdeckung unbekannt | teilweise |

### Karten, Relief, Klima

| Quelle | Inhalt und Umfang | Lizenz genau | Beleg-URL | nutzbar | Format | Nutzen für die App | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|---|
| **ETOPO 2022** (NOAA) | Höhen und Meerestiefen weltweit, 15 Bogensekunden (rund 450 m) | **CC0 1.0** | https://doi.org/10.25921/fd45-gt74 | Kern | GeoTIFF, NetCDF | Relief für Übersichtskarten, Höhenprofil Jerusalem–Jericho | zu grob für Stadtpläne | ja (Lizenz) |
| **SRTM 1"** (NASA/USGS) | Höhen, rund 30 m | gemeinfrei | https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-shuttle-radar-topography-mission-srtm-1 | Kern | GeoTIFF | Relief in der Nähe, Gelände um Jerusalem | Bezug meist mit Konto; Stand 2000, Totes Meer stand damals höher als heute und anders als in der Antike | ja (Lizenz) |
| **Copernicus DEM GLO-30** | Höhen 30 m | eigene Lizenz: Weitergabe und Bearbeitung frei, **Pflichtvermerk** und Haftungssatz müssen weitergereicht werden, «all rights reserved» | https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf | gesondert kennzeichnen; nicht CC-gleichwertig | GeoTIFF | genauer als SRTM | für uns unnötig, weil ETOPO und SRTM freier sind | ja (Lizenz) |
| **GEBCO 2026** | Höhen und Tiefen, 15 Bogensekunden | gemeinfrei, mit Bedingungen | https://www.gebco.net/data-products/gridded-bathymetry-data | Kern | NetCDF, GeoTIFF | Alternative zu ETOPO | – | ja (Lizenz) |
| **PEF-Karte 1880, georeferenziert** (N. Levin) | 26 Blätter 1:63 360 als ein Mosaik, mittlere Lageabweichung untersucht | CC BY 3.0 (Karte selbst gemeinfrei) | https://doi.org/10.1594/PANGAEA.819656 | Kern | JP2 (224 MB), ECW | Landschaft vor der Moderne: Wege, Quellen, Ruinen, arabische Ortsnamen | 19. Jahrhundert, nicht Antike; nur westlich des Jordans; Scan anderer Anbieter (Rumsey, PEF) hat eigene Bedingungen | ja (Metadaten) |
| **Palestine Open Maps** | Karten 1870er bis 1950er | Website nennt Karten «in the public domain», keine Lizenz für Kacheln und Daten | https://palopenmaps.org/en/about | Karten Kern, Daten Anfrage | Web, Blätter | Ortsnamen, Dörfer | Daten aus Drittquellen | teilweise |
| **CHELSA V2.1** (WSL) | Temperatur und Niederschlag 1981–2010, rund 1 km | **CC0 1.0** | https://www.envidat.ch/dataset/chelsa-climatologies | Kern | GeoTIFF | Regenzeit, Trockenzeit, Gefälle vom Bergland zum Jordan | heutiges Klima, so kennzeichnen | ja (Lizenz) |
| **CHELSA-TraCE21k** | modelliertes Klima seit der Eiszeit | Widerspruch auf derselben Seite: Feld CC BY-SA, Text CC BY 2.0 | https://www.envidat.ch/dataset/chelsa_trace | Kern, vorsichtshalber als BY-SA | GeoTIFF | gering | grobes Modell | teilweise |
| **Old World Drought Atlas** (NOAA) | Dürre je Sommer, 0–2012 n. Chr., Europa und Mittelmeerraum | keine Lizenz genannt, nur Zitierbitte | https://www.ncei.noaa.gov/access/paleo-search/study/19419 | erst Lizenz klären | Text, NetCDF | allenfalls Hungersnot unter Claudius ([[ACT.11.28]]) | Aussagekraft für die Levante um 45 n. Chr. nicht geprüft | **nein** |
| **WorldClim** | Klimakarten | nur nicht kommerziell, **keine Weitergabe** | https://www.worldclim.org/about.html | nicht verwenden | GeoTIFF | – | CHELSA ist frei | ja (Lizenz) |
| **FIA Maps** (BibleAquifer) | fertige Bibelkarten als Bilder | CC BY-SA 4.0 | https://github.com/BibleAquifer/FIAMaps | nur Hinweis (Bilder) | PNG | – | englisch beschriftet, keine Geodaten | ja |
| **Bible Mapper Atlas** (D. Barrett) | sehr gute Karten mit Text | © alle Rechte vorbehalten | https://biblemapper.com/blog/ | nur zitieren, verlinken | Bild | Gegenprobe | – | ja (Lizenz) |

### Gemeinfreie Texte

| Quelle | Inhalt | Lizenz genau | Beleg-URL | nutzbar | Nutzen | Vorbehalte | verifiziert |
|---|---|---|---|---|---|---|---|
| **Eusebius, Onomastikon** (Klostermann 1904, First1KGreek) | Ortslexikon um 300 n. Chr., griechisch, rund 18 000 Wörter | CC BY-SA 4.0 | https://github.com/OpenGreekAndLatin/First1KGreek/tree/master/data/tlg2018/tlg011 | Kern (BY-SA) | **Älteste Ortsbestimmung mit eigener Übersetzung**: Bethsaida «am See Gennesaret», Emmaus «das heutige Nikopolis» | Texterkennung mit Fehlern, vor dem Zitieren am Druck prüfen. Klostermann starb 1963: Einleitung und Anmerkungen nicht übernehmen | ja |
| **Survey of Western Palestine, Memoirs** (Conder/Kitchener 1881–83) | Beschreibung je Kartenblatt | gemeinfrei (Archive.org: NOT_IN_COPYRIGHT) | https://archive.org/details/surveyofwesternp02conduoft | Kern | Landschaft, Quellen, Ruinen vor der Moderne | kolonialer Blick, überholte Gleichsetzungen | ja (Rechte) |
| **Dalman** († 1941), Orte und Wege Jesu | Landeskunde, deutsch | nach Todesjahr gemeinfrei | https://archive.org/details/orteundwegejesu0000dalm | Kern, eigene Prüfung je Ausgabe | Wege, Entfernungen, Alltag | Nachdrucke 1964/67 mit neuen Vorworten meiden; Forschungsstand 1924 | teilweise |
| **Thomsen** († 1954), Loca Sancta 1907, Meilensteine 1917 | Orte und Meilensteine | nach Todesjahr seit 1.1.2025 gemeinfrei | https://archive.org/details/locasanctaverzei01thom | Kern | Belege zu römischen Strassen | überholt, durch Itiner-e abgedeckt | teilweise |
| **G. A. Smith** († 1942), Historical Geography; **Robinson** († 1863); **Guérin** († 1891); **Buhl** († 1932) | Landeskunde | nach Todesjahr gemeinfrei | https://archive.org/details/HistoricalGeographyOfTheHolyLand | Kern | Geländebeschreibungen | Forschungsstand des 19. Jahrhunderts | teilweise |

## 3. Die fünf lohnendsten

1. **OpenBible-Geodaten voll ausschöpfen** (CC BY 4.0, schon im Projekt). Grösster Gewinn ohne neue Rechtsfrage: statt «unsicher» die Kandidaten zeigen, mit Gewicht. Das entspricht der Projektregel, mehrere begründbare Deutungen zu erhalten.
2. **Itiner-e** (CC BY 4.0). Belegte Strassenverläufe mit den Stufen sicher, vermutet, hypothetisch. Als «römische Strassen» eigene Kartenebene, nicht als Reiseweg.
3. **From Villages to Empires** (CC BY 4.0). Einzige offene, belegte Quelle dazu, welche Orte in welcher Epoche bewohnt waren. Für Samaria und Juda. Für Galiläa ergänzen Bonnies Kataloge.
4. **ORBIS v2** (CC BY 3.0). Reisezeiten in Tagen, vor allem für Apostelgeschichte und Paulus. Als Modellwert um 200 n. Chr. ausweisen.
5. **Eusebius, Onomastikon** (CC BY-SA 4.0). Antike Stimme zu Ortslagen, selbst übersetzbar.

Danach: **ETOPO 2022** (CC0) für Relief, **CHELSA** (CC0) für Klima, **Cliopatria** (CC BY 4.0) nur für die Grossreiche.

## 4. Fallen

- **OSM in fremdem Kleid:** Pleiades steht unter CC BY 3.0, viele Koordinaten stammen aber aus OpenStreetMap (ODbL). Beim Import nach Herkunft filtern, wie bei OpenBible.
- **UBS-Routen** haben eine saubere Lizenz, aber fachliche Fehler (Emmaus). Nicht ungeprüft übernehmen.
- **Freie Lizenz, falsche Epoche:** Itiner-e und ORBIS sind römisch, CHELSA ist heute, die PEF-Karte ist von 1880.
- **Cliopatria** kennt keine Vasallenstaaten und keine Nachbarvölker Israels. Die eigenen Gebiete in `gebiete.txt` sind dort feiner.
- **Widersprüchliche Angaben:** EAMENA, Trismegistos, CHELSA-TraCE21k. Vor Import schriftlich klären.
- **Code ist nicht Daten:** DARE (Apache-2.0) und historical-basemaps (GPL-3.0).

## 5. Lücken

- **Galiläa, Golan, Küste, Jordanien:** keine offene Fundstellenliste. Die Daten liegen bei IAA und MEGA-Jordan, ohne auffindbare freie Lizenz.
- **Grenzen von Juda, Israel, Moab, Edom, Ammon, Aram** je Epoche: nichts frei und belegt. Hasmonäer und Herodes nur unter ODbL.
- **Strassen vor der Römerzeit** (Königsweg, Weg am Meer in der Eisenzeit): nichts Offenes gefunden.
- **Neue Grabungen** (Bethsaida/el-Araj, Magdala, Jerusalem): nur geschützte Berichte oder ʿAtiqot (NC); selbst zusammenfassen und zitieren.
- **Klima der biblischen Zeit** in brauchbarer Auflösung für die Levante: nicht gefunden.
- **Deutsche Fachtexte zu Ortslagen:** odb ist geschützt; eine Anfrage bei den Herausgebern lohnt sich.

Nicht geprüft: World Historical Gazetteer (Sammelstelle, Lizenz je Datensatz), ob die Zenodo-Einzelarbeiten von 2026 fachlich begutachtet sind.
