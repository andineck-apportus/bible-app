# Quellenlandschaft für die ganze Bibel

Überblick über die wissenschaftlichen Quellen zum Alten Testament (hebräisch/aramäisch), zur Septuaginta, zum Neuen Testament und zu den alten Übersetzungen: was es gibt, was offen nutzbar ist, welche Zugänge man beantragen kann und wie gut ein Bild allein aus offenen Quellen ist.

Stand: 2026-10-09, recherchiert über die Websites der Anbieter. Mit [ungeprüft] markierte Angaben konnten nicht an einer Primärquelle bestätigt werden. Lizenzen ändern sich: vor jedem Import die aktuelle Lizenz der konkreten Fassung prüfen und im Quellendatensatz festhalten (AGENTS.md).

Die laufend gepflegte Übersicht steht im Quellenkatalog (`data/sources/`) und als [Quellenkarte](../app/quellenkarte/index.html); Anfragen an Rechteinhaber in [ANFRAGEN.md](ANFRAGEN.md). Dieses Dokument bleibt die ausführliche Recherche.

## Rechte-Ampel

| Zeichen | Bedeutung für das Projekt |
|---|---|
| 🟢 offen | Gemeinfrei, CC0 oder CC BY: Import mit Namensnennung möglich. CC BY-SA ebenfalls 🟢 markiert, verlangt aber Weitergabe unter gleicher Lizenz und wird nur ohne freiere Alternative übernommen ([LIZENZEN.md](../LIZENZEN.md)) |
| 🟠 nicht kommerziell | CC BY-NC o. ä.: für Forschung und nicht kommerzielle Nutzung importierbar; für eine kommerzielle App Lizenz nötig |
| 🟡 auf Anfrage | Lesen frei oder Lizenz verhandelbar; Import nur mit schriftlicher Erlaubnis |
| 🔴 geschützt / Abo | Kauf oder Abonnement; nur bibliografischer Verweis mit Fundstelle |

## Wie die Quellen zusammenhängen

1. **Handschriften und alte Übersetzungen** sind die Zeugen des Textes.
2. **Kritische Editionen** rekonstruieren daraus einen Text und dokumentieren Lesarten im Apparat. Eine Edition ist eine wissenschaftliche Entscheidung, kein Zeuge.
3. **Sprachliche Datensätze** annotieren eine bestimmte Edition (Morphologie, Lemma, Syntax).
4. **Lexika und Grammatiken** erklären Wortbedeutung und Sprachgebrauch.
5. **Zeitgenössische Literatur und Archäologie** zeigen Kontext und Sprachgebrauch.
6. **Sekundärliteratur** liefert Deutungen und Argumente.
7. **Moderne Übersetzungen** sind Deutungen in einer Zielsprache, nie Beleg für eine Lesart.

---

## 1. Altes Testament (hebräisch/aramäisch)

### Handschriften
| Quelle | Inhalt | Zugang | Rechte |
|---|---|---|---|
| Codex Leningradensis (B19a, 1008) | Ältester vollständiger masoretischer Codex; Basis von BHS/BHQ/WLC | Farbfotos: [archive.org](https://archive.org/details/Leningrad_Codex_Color_Images), [USC WSRP](https://dornsife.usc.edu/wsrp/biblical-manuscripts-2/) | 🟢 auf archive.org als Public Domain markiert; Haltung des Fotografen [ungeprüft] |
| Aleppo-Codex (um 930, unvollständig) | Masoretischer Mustercodex | Bilder; Texterschliessung «Miqra according to the Masorah» (über Sefaria/Wikisource) | Text 🟢 CC BY-SA; Bilder [ungeprüft] |
| Kairoer Geniza | Tausende Fragmente, u. a. Bibeltexte | [Cambridge Digital Library](https://cudl.lib.cam.ac.uk/), Friedberg/NLI Ktiv | 🟡 Bilder nur Ansicht; Metadaten Cambridge CC0; Anfrage genizah@lib.cam.ac.uk |
| Qumran-Schriftrollen | Biblische Rollen 3. Jh. v. Chr. – 1. Jh. n. Chr. | [Leon Levy DSS Digital Library](https://www.deadseascrolls.org.il/terms), Israel Museum | 🟡 Einzelkopien privat; sonst schriftliche Erlaubnis (contact@deadseascrolls.org.il) |
| Samaritanischer Pentateuch | Eigene Texttradition des Pentateuchs | Transkription Chester Beatty 751 + Garizim 1: [GitHub](https://github.com/DT-UCPH/sp); Editio maior (Schorch, De Gruyter) | Transkription 🟠 CC BY-NC 4.0 (berichtigt 2026-12-27; nur das Zenodo-Metadatenfeld nannte CC BY) — **in `data-nc/` importiert**; Edition 🔴 |

### Kritische Editionen
| Edition | Stand | Rechte / Zugang |
|---|---|---|
| **BHS** (Deutsche Bibelgesellschaft) | Standardausgabe | Online lesbar auf [die-bibel.de](https://www.die-bibel.de/biblia-hebraica-stuttgartensia) (ob mit Apparat: [ungeprüft]); Weiterverwendung 🟡 Lizenz DBG |
| **BHQ** | 9 Faszikel erschienen (Megillot, Esra–Neh, Dtn, Spr, Zwölfprophetenbuch, Ri, Gen, Lev, Ijob 2024); Ex, Num, Ez für 2026 angekündigt; übrige Bücher ausstehend ([DBG](https://die-bibel.de/en/biblia-hebraica-quinta-bhq)) | 🔴 Druck oder Logos/Accordance |
| Hebrew University Bible | Jes, Jer, Ez, Zwölfprophetenbuch (2024) | 🔴 Druck (Magnes Press) |
| Oxford Hebrew Bible / HBCE | bisher nur Sprüche (2015) ([SBL](https://sbl-site.org/HBCE/HBCE_Volumes.html)) | 🔴 |
| Biblia Hebraica Leningradensia (Dotan) | Text ohne grossen Apparat | 🔴 |

### Offene, maschinenlesbare Daten
| Datensatz | Inhalt | Rechte |
|---|---|---|
| **WLC** (Westminster Leningrad Codex) | Vollständiger Text mit Vokalen und Akzenten | 🟢 gemeinfrei ([OSHB](https://github.com/openscriptures/morphhb)) |
| **OSHB** | Lemma und Morphologie zum WLC | 🟢 CC BY 4.0 |
| **UXLC** | Aktuell gepflegte Leningradensis-Transkription | 🟢 «ohne Einschränkung kopierbar» ([tanach.us](https://tanach.us/Pages/About.html)) |
| **MACULA Hebrew** | Syntaxbäume, Glossen, semantische Daten | 🟢 CC BY 4.0 ([GitHub](https://github.com/Clear-Bible/macula-hebrew)) |
| **STEPBible TAHOT, TBESH** | Getaggter Text, Kurzlexikon | 🟢 CC BY 4.0 ([GitHub](https://github.com/STEPBible/STEPBible-Data)) |
| BHSA (ETCBC, Text-Fabric) | Sehr detaillierte Linguistik auf BHS-Basis | 🟠 CC BY-NC 4.0; kommerziell über DBG ([GitHub](https://github.com/ETCBC/bhsa)) |
| ETCBC dss | Qumran-Texte (Abegg) | 🟠 CC BY-NC 4.0 ([GitHub](https://github.com/ETCBC/dss)) |
| Sefaria | Viele Texte inkl. Targumim; Lizenz je Fassung | gemischt: Tanach gemeinfrei, Miqra al pi ha-Masora CC BY-SA, JPS 1985 CC BY-NC ([Export](https://github.com/Sefaria/Sefaria-Export)) |

---

## 2. Septuaginta (griechisches AT)

| Quelle | Inhalt | Rechte / Zugang |
|---|---|---|
| **Göttinger Septuaginta** | Kritische Grossedition; 26 von 36 Bänden erschienen, ausstehend u. a. Jos, Ri, 1–4 Kön, 1 Chr, Spr, Hld ([Wikipedia](https://en.wikipedia.org/wiki/Septuaginta:_Vetus_Testamentum_Graecum)) | 🔴 Druck, Logos/Verbum |
| Rahlfs-Hanhart (2006) | Handausgabe | Lesen online [ungeprüft]; Daten 🟡 Anfrage DBG |
| **Swete** (1887–94) | Diplomatische Ausgabe nach Codex Vaticanus | 🟢 Text gemeinfrei, digitale Fassung CC BY-SA 4.0 ([First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek)); importiert 2026-12-27 ohne Prediger (fehlt dort), mit Lesefehlern der Texterkennung |
| Swete mit Grammatik (QuantForgeSoftware/lxx) | Maschinell bestimmte Grundformen und Formen | 🟢 CC BY-SA 4.0; nicht übernommen: Stichprobe gegen CATSS (Exodus, Rut, 1 Könige) Grundform rund 90 %, Fall und Zahl rund 80 % gleich ([GitHub](https://github.com/QuantForgeSoftware/lxx)) |
| CATSS im Oxford Text Archive (Nr. 1101) | Rahlfs-Text mit Morphologie | 🟠 CC BY-NC-SA 3.0; archivierte Datei von 2019 beschädigt (in rund der Hälfte der Bücher fehlt jedes zweite Wort), Anfrage als Entwurf 8 in docs/ANFRAGEN.md |
| CATSS | Rahlfs-Text mit Morphologie; Grundlage fast aller freien LXX-Daten | 🟠 nur nach unterschriebener Nutzungserklärung, faktisch nicht kommerziell |
| Eliran Wong LXX-Rahlfs-1935 | CATSS-Daten mit Lemmata | 🟠 CC BY-NC-SA 4.0 + CATSS-Erklärung ([GitHub](https://github.com/eliranwong/LXX-Rahlfs-1935)) |
| Brenton (1851) | Englische Übersetzung | 🟢 gemeinfrei |

**Befund (2026-12-27):** Einen offenen, kommerziell nutzbaren LXX-Text gibt es mit Swete (ohne Prediger). Offene Grammatikangaben dazu sind nur maschinell bestimmt und zu ungenau; verlässliche gehen auf CATSS zurück.

---

## 3. Neues Testament (griechisch)

### Handschriften und Transkriptionen
| Quelle | Inhalt | Rechte / Zugang |
|---|---|---|
| **NTVMR** (INTF Münster) | Katalog aller rund 5800 Handschriften (Kurzgefasste Liste), Bilder, Transkriptionen, öffentliche API | Transkriptionen laut Fachartikeln CC BY 4.0, am Ort nicht nachgelesen; **automatische Abrufe der Schnittstelle nur nach Absprache** (robots.txt, 2027-01-01; [QUELLENPRUEFUNG-2027-01.md](QUELLENPRUEFUNG-2027-01.md)); Bilder teils nur mit kostenlosem Konto oder Zusatzrechten ([NTVMR](https://ntvmr.uni-muenster.de), [API-Beschreibung](https://digitalorientalist.com/2025/04/29/exploring-the-new-testament-virtual-manuscript-room-api/)) |
| **CNTR** | Transkriptionen aller bekannten Handschriften bis 400 n. Chr., Kollation | Freigegebene Transkriptionen 🟢 CC BY-SA 4.0, daraus erstellte Texte CC BY 4.0; vieles noch Beta ([Ressourcen](https://greekcntr.org/resources/)) |
| **IGNTP** | Rund 350 TEI-Transkriptionen, v. a. Johannes | 🟢 CC BY ([Birmingham](https://www.birmingham.ac.uk/news/2017/igntp-releases-open-data)) — **231 griechische Handschriften importiert** (`data/witness-texts-igntp/`, 2026-12-27). Dazu Paulusbriefe im [Forschungsarchiv Birmingham](https://edata.bham.ac.uk/1111/), CC BY 4.0: Römer 166, Galater 226, Epheser 163 Handschriften, noch nicht importiert |
| Codex Sinaiticus Project | Transkription und Bilder | 🟠 CC BY-NC-SA 3.0 ([Download](https://www.codexsinaiticus.org/en/project/transcription_download.aspx)) |
| CSNTM | Hochauflösende Bilder | 🟡 Ansicht für nicht kommerzielle Forschung; Weiterverwendung auf Anfrage ([Bedingungen](https://www.csntm.org/terms-of-use-copyright/)) |
| DigiVatLib | u. a. Codex Vaticanus (B) | 🟡 Ansicht frei (IIIF); Reproduktion über die Vatikanische Bibliothek |

### Kritische Editionen
| Edition | Stand | Rechte / Zugang |
|---|---|---|
| **Editio Critica Maior** | Katholische Briefe, Apostelgeschichte, **Markus (2021)**, Offenbarung (2024) erschienen ([DBG](https://www.die-bibel.de/en/editio-critica-maior-ecm-publications)); Matthäus angekündigt, Erscheinen [ungeprüft]; Johannes und Paulus in Arbeit | Druck 🔴; **Digitale ECM** (Mk, Apg) mit Apparat, CBGM und Transkriptionen frei online im NTVMR, aber ohne Open-Data-Lizenz 🟡 ([INTF](https://ntvmr.uni-muenster.de/intfblog/-/blogs/ecm-mark-has-arrived)) |
| NA28 / UBS5 | Standard-Handausgabe; NA29 in Vorbereitung, übernimmt ECM-Text für Mk, Apg, Offb ([DBG](https://www.die-bibel.de/en/the-na-29)) | 🔴 Druck, Logos/Accordance; Lizenz 🟡 über DBG |
| **SBLGNT** + Apparat | Eigenständiger Text, Apparat gegen WH, Tregelles, NA28, RP | 🟢 CC BY 4.0 — **im Projekt importiert** |
| Tyndale House GNT | Neu edierter Text | 🟡 «All rights reserved», Nutzung auf Anfrage |
| Robinson-Pierpont | Byzantinischer Text | 🟢 gemeinfrei ([byzantinetext.com](https://byzantinetext.com/?p=111)) |
| Westcott-Hort, Tregelles, Nestle 1904, Textus Receptus | Historische Editionen | 🟢 gemeinfrei |

### Offene, maschinenlesbare Daten
| Datensatz | Inhalt | Rechte |
|---|---|---|
| **MorphGNT SBLGNT** | Morphologie, Lemma | 🟢 CC BY-SA 3.0 — **im Projekt importiert** |
| **MACULA Greek** | Syntaxbäume, semantische Rollen, Referenten für SBLGNT und Nestle 1904 | 🟢 CC BY 4.0; Louw-Nida-Wortbedeutungen (MARBLE) nur mit Erlaubnis |
| **STEPBible TAGNT** | Jedes Wort mit den Editionen, die es enthalten (NA27/28, TR, SBL, Tregelles, Byz, WH, THGNT) — beste offene Variantenschicht auf Editionsebene | 🟢 CC BY 4.0 |
| OpenGNT | Berean/Nestle-1904-Basis mit vielen Annotationen | 🟢 CC BY-SA 4.0 |

---

## 4. Alte Übersetzungen und Kirchenväter

| Bereich | Quellen | Rechte / Zugang |
|---|---|---|
| Latein | Vetus Latina Database (Brepols, 800 000 Väterzitate); Stuttgarter Vulgata (DBG); Clementina | Vetus Latina 🔴 Abo; Stuttgarter Vulgata online lesbar, Daten 🟡 DBG; **Clementina 🟢 gemeinfrei** — importiert (`data/version-texts/VULCLEM-*`) |
| Syrisch | Leidener Peshitta (Brill online); ETCBC Peshitta (AT); Dukhrana, SEDRA; altsyrische Evangelien | Brill 🔴 Abo; ETCBC Peshitta 🟠 Text CC BY-NC (GitHub-Code MIT, Apparat nicht enthalten) — importiert (`data-nc/version-texts/PESH-*`); altsyrische Evangelien 🔴 |
| Koptisch | Coptic Scriptorium (sahidisches AT aus dem Göttinger Projekt); Sahidica NT | **Coptic Scriptorium 🟢 CC BY-SA 4.0**, **NT nach Horner 🟢 gemeinfrei** — beide importiert; Sahidica 🔴 nur für wissenschaftlichen bzw. nicht kommerziellen Gebrauch, Weitergabe eingeschränkt; sahidisches NT des INTF 🟡 Lizenz dort nicht bestätigt |
| Gotisch, Armenisch, Georgisch, Äthiopisch | Wulfila-Projekt; TITUS (Frankfurt); Beta maṣāḥǝft | Gotische Texte 🟢, Annotationen 🟠; TITUS lesbar, Weiterverwendung 🟡; äthiopische kritische Texte grösstenteils fehlend |
| Aramäisch (Targumim) | CAL (Comprehensive Aramaic Lexicon); Targum Onkelos auf Sefaria | CAL frei durchsuchbar, keine Datenlizenz 🟡; Onkelos teils 🟢 gemeinfrei / CC BY-SA |
| Kirchenväter | Biblindex (rund 400 000 Bibelstellen bei frühen Autoren); TLG; Library of Latin Texts; First1KGreek | Biblindex frei durchsuchbar, Export [ungeprüft]; TLG 🔴 Abo (Abridged gratis); LLT 🔴; **First1KGreek 🟢 CC BY-SA 4.0** |

---

## 5. Lexika und Grammatiken

| Sprache | Offen 🟢 | Geschützt 🔴 |
|---|---|---|
| Hebräisch/Aramäisch | BDB (Open-Scriptures-XML CC BY 4.0; importiert, nur 560 von 11 845 Einträgen voll ausgeführt), STEP TBESH, Gesenius-Kautzsch-Grammatik (engl. 1910) | HALOT (Brill-Abo, Logos), Gesenius 18. Aufl., DCH, Joüon-Muraoka |
| Griechisch | LSJ (Perseus, CC BY-SA 4.0; vollständig importiert; die Logeion-Fassung enthält geschützte Ergänzungen), Abbott-Smith (TEI, gemeinfrei; importiert), STEP TBESG/TFLSJ, **UBS Dictionary of the Greek NT** und MARBLE-Daten (CC BY-SA 4.0, [translation.bible](https://translation.bible/open-access-resources/)), Moulton-Milligan (Scans; Status je Land [ungeprüft]) | BDAG, Bauer-Aland, Louw-Nida (Vollausgabe), Blass-Debrunner-Rehkopf, Wallace |
| Theologische Wörterbücher | — | ThWNT, ThWAT, NIDNTTE: nur als Sekundärliteratur zitieren |

---

## 6. Historischer und sprachlicher Kontext

- **Frühjüdisch:** Qumrantexte, Josephus, Philo, Apokryphen und Pseudepigraphen, Mischna, Talmud, Targumim (Sefaria teils offen; Datierung rabbinischer Texte beachten).
- **Griechisch-römisch:** dokumentarische Papyri ([papyri.info](https://papyri.info), Daten auf GitHub, Lizenz [ungeprüft]), Inschriften (PHI: frei durchsuchbar, keine Weiterverwendung), Literatur (Perseus, Scaife, First1KGreek 🟢).
- **Alter Orient:** Textsammlungen (COS, ANET 🔴), Ugarit, mesopotamische und ägyptische Texte.
- **Frühchristlich:** Apostolische Väter, Kirchenväter.

## 7. Sekundärliteratur und moderne Übersetzungen

- Kommentare (z. B. zu Markus: EKK, HThKNT, Hermeneia, NIGTC, Anchor Yale), Metzgers textkritischer Kommentar, Fachzeitschriften: 🔴, Positionen mit Fundstelle als Interpretation erfassen. Bibliografie: IxTheo (Tübingen, frei).
- Deutsche Übersetzungen (Luther 2017, Elberfelder, Zürcher 2007, Einheitsübersetzung 2016, NGÜ, Hfa u. a.) 🔴. Offen: Luther 1912, Elberfelder 1905 🟢; **Offene Bibel** 🟢 CC BY-SA [ungeprüft]. Englisch: Berean Standard Bible (seit 2023 gemeinfrei), World English Bible 🟢.

---

## 8. Zugänge, die beantragt werden können

| Anbieter | Was | Wie | Kosten |
|---|---|---|---|
| **INTF / NTVMR** | Konto für Bilder und Werkzeuge; Weiterverwendung von ECM-/CBGM-Daten | Konto selbst anlegen auf [ntvmr.uni-muenster.de](https://ntvmr.uni-muenster.de); Datennutzung direkt beim INTF anfragen (kein veröffentlichtes Verfahren) | Konto gratis; Datennutzung offen |
| **Deutsche Bibelgesellschaft** | NA28/UBS, ECM, BHS/BHQ, Rahlfs-Hanhart, Stuttgarter Vulgata; kommerzielle BHSA-Nutzung | [Anfrageformular](https://www.die-bibel.de/en/permission-enquiry-form) für Verse, Kapitel, Bücher; für ganze Testamente schriftlich mit Projektbeschreibung an Ilona Raiser, raiser@dbg.de, +49 711 7181-244 ([Rechte](https://die-bibel.de/en/rights)) | Auf Anfrage |
| **CATSS** (University of Pennsylvania) | LXX-Morphologie | Nutzungserklärung unterschreiben und einsenden | Gratis, nicht kommerziell |
| **TLG** (UC Irvine) | Gesamtkorpus griechischer Literatur inkl. Kirchenväter | [Einzelabo](https://stephanus.tlg.uci.edu/subscriptions.php) online; Abridged mit Gastkonto | Einzelabo US$ 140/Jahr; Weiterverwendung der Daten nicht erlaubt |
| **Brill** | HALOT, Leidener Peshitta online | Abo (institutionell oder einzeln) | Auf Anfrage |
| **Brepols** | Vetus Latina Database, Library of Latin Texts | Abo, vor allem institutionell | Auf Anfrage |
| **ETCBC** (VU Amsterdam) | BHSA, dss, Peshitta über nicht kommerzielle Nutzung hinaus | Anfrage beim ETCBC bzw. DBG/Brill | Auf Anfrage |
| **Tyndale House / Crossway** | Tyndale House GNT | Anfrage | Auf Anfrage |
| **CSNTM, Vatikanische Bibliothek, Cambridge, IAA** | Weiterverwendung von Handschriftenbildern | Anfrage pro Handschrift (manuscripts@csntm.org; genizah@lib.cam.ac.uk; contact@deadseascrolls.org.il) | Auf Anfrage |
| **Universitätsbibliotheken** (Zürich, Bern, Basel) | Lesesaalzugang zu HALOT, BDAG, Gesenius, Kommentaren, Datenbanken | Externer Bibliotheksausweis vor Ort | Gering |
| Logos / Accordance | Kommerzielle Pakete mit NA28-Apparat, BHQ, Göttinger LXX, BDAG, HALOT | Kauf | Kostenpflichtig; Daten bleiben in der Software |

---

## 9. Wie gut ist das Bild nur mit offenen Quellen?

Bewertung je Schicht: ● gut abgedeckt · ◐ teilweise · ○ fehlt weitgehend.

| Schicht | AT hebräisch | Septuaginta | NT griechisch | Alte Übersetzungen |
|---|---|---|---|---|
| Lesetext | ● WLC/UXLC | ◐ Swete (ohne Prediger, ungeprüft), Rahlfs nur 🟠 | ● SBLGNT, RP, Nestle 1904 | ◐ Vulgata, Koptisch, Gotisch; Syrisch 🟠 |
| Morphologie, Lemma | ● OSHB, MACULA, STEP | ○ nur 🟠 CATSS | ● MorphGNT, MACULA, STEP | ◐ Koptisch, Gotisch |
| Syntax, Semantik | ● MACULA Hebrew (BHSA 🟠) | ○ | ● MACULA Greek | ○ |
| Varianten auf Editionsebene | ○ | ○ | ● SBLGNT-Apparat, TAGNT | ○ |
| Handschriftentranskriptionen | ◐ Aleppo-Text; Samaritanus und Qumran nur 🟠 | ○ | ◐ NTVMR, CNTR (bis 400), IGNTP (Joh) | ○ |
| Kuratierter kritischer Apparat | ◐ HOTTP 🟢 (4515 beurteilte Stellen, importiert); BHS/BHQ/HUB geschützt | ○ Göttingen geschützt | ○ ECM/NA28 nur lesbar | ○ |
| Lexika | ◐ BDB (unvollständig), TBESH (kurz), UBS | ◐ LSJ | ◐ LSJ, Abbott-Smith, UBS-Wörterbuch | ◐ CAL lesbar |
| Kontextliteratur | ◐ Sefaria, Qumran 🟠 | ◐ | ◐ First1KGreek, Perseus, Papyri | ◐ |

**Fazit:**
- **Text, Grammatik und Satzbau** lassen sich für das hebräische AT und das griechische NT mit offenen Quellen sehr gut abbilden — gleichwertig mit dem, was Fachsoftware bietet.
- **Textkritik** ist die grosse Lücke. Offen gibt es für das NT einen guten Vergleich der gedruckten Editionen und viele Rohtranskriptionen von Handschriften, aber keinen kuratierten Apparat mit bewerteten Zeugen, Versionen und Kirchenvätern. Für das AT und die Septuaginta fehlt Textkritisches offen fast vollständig. **Nachtrag 2026-12-27:** Das Hebrew Old Testament Text Project der UBS (4515 Stellen, Lesarten mit Begründung und Bewertung A–D, [CC BY-SA 4.0](https://github.com/ubsicap/ubs-open-license)) schliesst diese Lücke zu einem grossen Teil; importiert nach `data/textual-decisions/`. Es ist kein Apparat: Die Zeugen sind nicht vollständig genannt, und der Stand ist 1980.
- **Septuaginta** ist der schwächste Bereich: offener Text vorhanden (Swete), aber keine verlässliche offene Morphologie.
- **Lexikalische Tiefe** (BDAG, HALOT, Louw-Nida) ist nicht offen; offene Lexika sind älter oder knapper.
- Die geschützten Apparate (ECM, NA28, BHQ) können wir **lesen und zitieren** (mit Fundstelle), nur nicht als Daten übernehmen. Für eine gründliche Studie einzelner Stellen reicht das; für eine flächendeckende Datenbank nicht.

## 10. Entscheidung: freier Kern und Studienschicht

Festgelegt am 2026-10-09 ([LIZENZEN.md](../LIZENZEN.md)): Die App betreibt ein gemeinnütziger Verein. Das Projekt soll so frei wie möglich sein und darf dafür mehrere Quellen nutzen.
- **Freier Kern** (`data/`): 🟢-Quellen, also gemeinfrei, CC0, CC BY und CC BY-SA. Bei gleichwertiger Wahl die freiere (z. B. MACULA Greek CC BY statt MorphGNT CC BY-SA).
- **Studienschicht** (`data-nc/`): 🟠-Quellen (BHSA, Qumran-Daten, CATSS/Septuaginta, Codex Sinaiticus u. a.) für den gemeinnützigen Betrieb, strikt getrennt vom Kern und mit Lizenz gekennzeichnet.
- 🟡/🔴-Quellen nur mit Fundstelle zitiert, ausser mit schriftlicher Lizenz.

## 11. Empfohlene Reihenfolge

1. **NT-Text:** SBLGNT ✔ (Mk 3,22–30); Morphologie von MorphGNT (CC BY-SA) auf MACULA Greek (CC BY 4.0) umstellen; ganze Bücher importieren; Syntax und Referenten aus MACULA.
2. **NT-Varianten auf Editionsebene:** SBLGNT-Apparat ✔ (Mk 3,22–30); TAGNT für die Editionszugehörigkeit jedes Worts ✔ (v0.39, alle importierten NT-Bücher).
3. **NT-Handschriften:** CNTR (CC BY-SA) und IGNTP (CC BY; Johannes ✔, als Nächstes Römer, Galater, Epheser); NTVMR erst nach Zusage des INTF ([QUELLENPRUEFUNG-2027-01.md](QUELLENPRUEFUNG-2027-01.md)); ECM Markus online lesen und als Fundstelle zitieren.
4. **Versifikation:** STEPBible TVTMS.
5. **AT:** WLC/UXLC + OSHB + MACULA Hebrew + STEP (TAHOT für Ketiv ✔ v0.39).
6. **Lexik:** UBS-Wörterbücher Griechisch und Hebräisch (CC BY-SA 4.0, github.com/ubsicap/ubs-open-license) und STEP-Kurzglossen TBESG/TBESH ✔ (v0.39; TBESH-Bedeutungen sind Abridged BDB von Online Bible und nicht frei); LSJ, Abbott-Smith, BDB ✔ (Daten 2026-12-27, noch nicht in der App); BDAG/HALOT als Verweis (Bibliothek).
7. **LXX und alte Übersetzungen:** Swete ✔ (Text, 2026-12-27); Rahlfs mit Morphologie in der Studienschicht, sobald eine intakte Datei vorliegt; Prediger ergänzen; Clementina ✔, Koptisch ✔, Samaritanus ✔ und Peschitta ✔ (die letzten zwei in `data-nc/`; alle 2026-12-27, noch nicht in der App).
8. **Kontext und Sekundärliteratur:** gezielt pro Studie, mit Fundstelle und Datierung.

Datenmodell: Handschrift (Zeuge) ≠ Edition ≠ Annotation ≠ Übersetzung ≠ Kommentar. Jede Quelle erhält einen eigenen Datensatz mit Version, Locator, Lizenz und tatsächlicher Prüftiefe.
