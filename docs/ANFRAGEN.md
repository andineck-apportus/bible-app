# Anfragen an Rechteinhaber

Stand 1. Januar 2027 (Entwürfe 1, 2 und 8 nach Abschluss der Übersetzung und der [Quellenprüfung](QUELLENPRUEFUNG-2027-01.md) angepasst; übrige Stand 13. Oktober 2026). Gehört zum Quellenkatalog (`data/sources/`, Quellenkarte `app/quellenkarte/index.html`). Hier stehen die Quellen der Klasse «auf Anfrage», bei denen sich eine Anfrage lohnt, mit Kontakt und Entwurf. Gesendete Anfragen und Antworten bitte unten im Protokoll eintragen; eine Zusage wird erst nach schriftlicher Bestätigung im Katalog als Recht vermerkt.

## «Anfrage» und «Erlaubnis»: kein Unterschied

Beides meint dasselbe: Die Daten sind nicht offen lizenziert, eine Übernahme braucht eine schriftliche Erlaubnis des Rechteinhabers. Im Katalog heisst es jetzt einheitlich «Anfrage». Innerhalb dieser Klasse gibt es drei Fälle:

| Fall | Beispiele | Was eine Anfrage bringen kann |
|---|---|---|
| Lizenz verhandelbar | Deutsche Bibelgesellschaft, United Bible Societies, Crossway (Tyndale House GNT) | Nutzungsrecht für Daten, oft für Gemeinnützige günstiger oder gratis |
| Nur lesen | Editio Critica Maior online, PHI-Inschriften, Biblindex | Erlaubnis, Daten zu übernehmen; sonst bleibt es beim Zitieren |
| Bilder von Handschriften | Israel Antiquities Authority (Qumran), CSNTM, Cambridge (Geniza), Vatikan | Erlaubnis, einzelne Abbildungen zu zeigen |

Nicht in diese Klasse gehört CATSS (Septuaginta): Dort genügt eine unterschriebene Nutzungserklärung, keine Verhandlung.

## Liste nach Nutzen für das Projekt

Die App zeigt diese Liste und die Entwürfe unter «Quellen und Rechte» (ohne die Kontaktspalte); `scripts/build_app.py` liest sie hier. Spalten «Entwurf» (Nummer unten) und «Quellen» (Kennungen aus `data/sources/`) darum mitführen.

| Rang | Stelle | Was | Wozu | Kontakt | Kontakt geprüft | Entwurf | Quellen |
|---|---|---|---|---|---|---|---|
| 1 | Deutsche Bibelgesellschaft (DBG), Stuttgart | Apparat NA28, BHS-Apparat, Rahlfs-Hanhart, Stuttgarter Vulgata; ggf. kommerzielle BHSA-Nutzung | Kuratierter textkritischer Apparat, die grösste Lücke | Formular <https://www.die-bibel.de/en/permission-enquiry-form>; für ganze Testamente schriftlich an Ilona Raiser, raiser@dbg.de, +49 711 7181-244 (<https://die-bibel.de/en/rights>) | 2026-10-09 (docs/QUELLEN.md) | 1 | SRC-NA28, SRC-BHS, SRC-RAHLFS-HANHART, SRC-STUTTGART-VULGATE |
| 2 | Institut für Neutestamentliche Textforschung (INTF), Münster | Daten der digitalen Editio Critica Maior (Markus, Apostelgeschichte; Varianten, Zeugen, CBGM), Nutzung der NTVMR-Schnittstelle | Bewertete Handschriftenbelege statt maschineller Zuordnung | intf@uni-muenster.de, +49 251 83-22581; Pferdegasse 1, 48143 Münster; Leitung Prof. Dr. Holger Strutwolf (<https://www.uni-muenster.de/INTF/impressum.html>) | 2026-10-13 | 2 | SRC-ECM, SRC-NTVMR |
| 3 | CATSS / CCAT, University of Pennsylvania | Nutzungserklärung für die Septuaginta-Daten (Rahlfs mit Morphologie) | Septuaginta im Vergleich und in der Textkritik (in `data-nc/`) | Laut Readme per Post an CCAT (R. Kraft), 201 Logan Hall, 249 S. 36th Street, University of Pennsylvania, Philadelphia, PA 19104-6304; kraft@ccat.sas.upenn.edu (<https://ccat.sas.upenn.edu/gopher/text/religion/biblical/lxxvar/0-readme.txt>). Das Readme ist alt; vorher per E-Mail fragen, ob die Adresse noch gilt | 2026-10-13 (Angabe veraltet möglich) | 3 | SRC-CATSS, SRC-LXX-RAHLFS-WONG |
| 4 | United Bible Societies | Semantic Dictionary of Biblical Hebrew (SDBH) und MARBLE/Louw-Nida-Bedeutungen in MACULA | Wortbedeutungen nach Bedeutungsfeldern im Wort-Blatt | info@biblesocieties.org bzw. Kontaktformular <https://translation.bible/contact/>; ob dort Lizenzanfragen bearbeitet werden, ist nicht angegeben | 2026-10-13 (Zuständigkeit ungeprüft) | 4 | SRC-SDBH, SRC-MARBLE |
| 5 | Crossway / Tyndale House, Cambridge | Text des Tyndale House GNT als Daten | Weitere moderne Edition im Vergleich | Rechte bei Crossway («Used by permission of Crossway»); Kontakt über <https://www.crossway.org> (Rubrik Permissions), Adresse vor Versand prüfen | ungeprüft | 5 | SRC-THGNT |
| 6 | Israel Antiquities Authority (Leon Levy Dead Sea Scrolls Digital Library) | Abbildungen biblischer Qumranrollen | Faksimile zu Lesarten im AT | contact@deadseascrolls.org.il (<https://www.deadseascrolls.org.il/terms>) | 2026-10-13 | 6 | SRC-QUMRAN-IMAGES |
| 7 | CSNTM, Plano (Texas) | Abbildungen von NT-Handschriften | Faksimile zu Lesarten im NT; braucht zusätzlich die Erlaubnis der besitzenden Bibliothek | manuscripts@csntm.org (<https://www.csntm.org/terms-of-use-copyright/>) | 2026-10-13 | 6 | SRC-CSNTM |
| 8 | Cambridge University Library (Taylor-Schechter Genizah) | Abbildungen von Geniza-Fragmenten | Masoretische Textgeschichte, später | genizah@lib.cam.ac.uk | 2026-10-09 (docs/QUELLEN.md) | 6 | SRC-GENIZA |
| 9 | BibleProject (Portland) und BibleProject – Deutsch (visiomedia e.V.) | Bestätigung, dass Videos (eingebettet) und Poster (vom Server von BibleProject angezeigt) in der kostenlosen App gezeigt werden dürfen; deutsche Poster als einbettbare Dateien | Übersicht je Testament und Buch ohne eigene Bilder (Wunsch Andi Neck 2026-12-07); heute nur nach den allgemeinen, widerruflichen Nutzungsbedingungen | legal@bibleproject.com; info@dasbibelprojekt.de | 2026-12-08 (Nutzungsbedingungen beider Seiten) | 7 | – |
| 10 | Oxford Text Archive (Bodleian Libraries) | Vollständige Datei zu Nr. 1101 (CATSS-Septuaginta mit Morphologie, CC BY-NC-SA 3.0); die archivierte Fassung von 2019 ist beschädigt | Septuaginta nach Rahlfs mit Grammatik (in `data-nc/`), ergänzend zu Swete | ota@bodleian.ox.ac.uk (Adresse aus der Datei selbst) | ungeprüft | 8 | SRC-OTA-1101 |

Keine Anfrage nötig oder sinnvoll: Göttinger Septuaginta, BHQ, HALOT, BDAG, moderne deutsche Bibeln (nur zitieren); ECM-Druck (über DBG, siehe Rang 1).

## Würde ein gemeinnütziger Verein helfen?

Ja, in drei Punkten:

1. **Nicht kommerzielle Lizenzen** (CC BY-NC, CATSS) setzen voraus, dass die Nutzung nicht auf Gewinn zielt. Ein Verein mit gemeinnützigem Zweck macht das nach aussen klar und bindet es in den Statuten fest. Der Grundsatz in [LIZENZEN.md](../LIZENZEN.md) geht bereits von einem solchen Verein als Betreiber aus.
2. **Anfragen** an Bibelgesellschaften und Institute haben mehr Gewicht, wenn eine Körperschaft mit klarem Zweck anfragt, etwa «die Bibel für das Studium verständlicher machen, frei zugänglich». Die DBG und die UBS geben Daten für gemeinnützige Bibelarbeit oft günstiger oder gratis ab; Zusagen sind aber Einzelfälle.
3. **Verantwortung:** Lizenzverträge und Nutzungserklärungen braucht es mit einer Vertragspartei. Ein Verein trägt sie statt einer Privatperson.

Was ein Verein nicht ändert: Geschützte Werke (NA28, BHQ, BDAG) bleiben geschützt. Auch für einen Verein gilt «nicht kommerziell» nur, solange kein Erwerbszweck verfolgt wird; Werbung oder bezahlte Funktionen in der App können das gefährden, Spenden in der Regel nicht.

In der Schweiz entsteht ein Verein mit schriftlichen Statuten und einer Gründungsversammlung (Art. 60 ff. ZGB); ein Eintrag ins Handelsregister ist meist nicht nötig. Für eine Steuerbefreiung wegen Gemeinnützigkeit entscheidet die kantonale Steuerverwaltung. Keine Rechtsberatung; für Statuten und Steuerfragen eine Fachperson beiziehen.

Absender der Entwürfe unten ist der Trägerverein Christliche Lebensschulung CLS (Entscheid Andi Neck 2026-12-27), unterschrieben von Andi Neck.

## Entwürfe

Platzhalter: `[Adresse]` (Postadresse des Vereins; steht bewusst nicht in diesem öffentlichen Repository), `[Datum]`.

### 1. Deutsche Bibelgesellschaft (Deutsch)

> **Betreff:** Anfrage Nutzungsrecht: Apparatdaten NA28/BHS für ein gemeinnütziges Bibelstudienprojekt
>
> Sehr geehrte Frau Raiser
>
> Der gemeinnützige Verein Christliche Lebensschulung CLS gibt die frei zugängliche Studien-App Level Bible heraus: https://levelbible.pages.dev/. Sie enthält die ganze Bibel in zwei eigenen Übersetzungen, Hochdeutsch und Zürichdeutsch, beide direkt aus dem Hebräischen, Aramäischen und Griechischen, mit Zuordnung jedes Worts zum Grundtext. Die Übersetzungen sind als Entwurf gekennzeichnet und fachlich noch nicht geprüft. Das Projekt verfolgt keinen Erwerbszweck.
>
> Wir verwenden bisher nur frei lizenzierte Daten (SBLGNT mit Apparat, Westminster Leningrad Codex, MACULA). Die grösste Lücke ist ein wissenschaftlicher textkritischer Apparat. Wir fragen deshalb an, ob und zu welchen Bedingungen wir folgende Daten in der App verwenden dürfen, am liebsten in maschinenlesbarer Form:
>
> 1. den Apparat des Novum Testamentum Graece (NA28);
> 2. den Apparat der Biblia Hebraica Stuttgartensia;
> 3. den Text der Septuaginta nach Rahlfs-Hanhart als Vergleich zum hebräischen Text.
>
> Unser Ziel ist die ganze Bibel. Ist das nicht möglich, hilft uns auch ein Anfang mit einzelnen Büchern, zum Beispiel Markus, Römer, Jesaja und den Psalmen.
>
> Die App würde die Angaben beim jeweiligen Vers mit vollständiger Quellenangabe zeigen. Wir würden sie getrennt von unseren frei lizenzierten Inhalten speichern und nicht in unseren öffentlichen Datenbestand aufnehmen. Gerne beschreiben wir Umfang und technische Umsetzung genauer.
>
> Freundliche Grüsse
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

### 2. INTF Münster (Deutsch)

> **Betreff:** Anfrage: Transkriptionen des NTVMR und Daten der Editio Critica Maior für eine gemeinnützige Studien-App
>
> Sehr geehrter Herr Professor Strutwolf
> Sehr geehrte Damen und Herren
>
> Der gemeinnützige Verein Christliche Lebensschulung CLS gibt die frei zugängliche Studien-App Level Bible heraus: https://levelbible.pages.dev/. Sie enthält die ganze Bibel in zwei eigenen Übersetzungen aus dem Urtext und macht Lesarten bis zu den Handschriften nachvollziehbar. Dafür nutzen wir die Transkriptionen von CNTR und zum Johannesevangelium jene des IGNTP. Für die Apostelgeschichte, Markus und Matthäus haben wir erst wenige Handschriften und möchten Ihre Transkriptionen einbeziehen.
>
> Ihre Schnittstelle fragen wir nicht ab, weil die Website für grössere Datenmengen um eine Absprache bittet. Wir haben deshalb diese Fragen:
>
> 1. Gilt CC BY 4.0 für alle Transkriptionen im NTVMR, auch für jene zur Editio Critica Maior?
> 2. Gibt es einen Gesamtexport der TEI-Dateien, und wo liegt er? Falls nicht: Dürfen wir die Dateien einmalig abrufen, und in welchem Tempo?
> 3. Auf Zenodo liegt ein daraus abgeleiteter Datensatz (DOI 10.5281/zenodo.15789063). Sind Sie einverstanden, wenn wir ihn verwenden?
> 4. Dürfen wir zusätzlich Variantenstellen, Lesarten und Zeugen der digitalen Editio Critica Maior in der App zeigen, zuerst für Markus und die Apostelgeschichte, und zu welchen Bedingungen?
> 5. Das CrossWire-Modul «CopSahBible2» enthält Ihr sahidisches Neues Testament mit der Angabe «Creative Commons: by-sa». Trifft das zu, und in welcher Version?
> 6. Welche Quellenangabe wünschen Sie, und wohin dürfen wir gefundene Fehler melden?
>
> Das Projekt verfolgt keinen Erwerbszweck; alle Daten erscheinen mit Quellenangabe.
>
> Freundliche Grüsse
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

### 3. CATSS (Englisch, Vorabfrage per E-Mail)

> **Subject:** CATSS LXX user declaration: current procedure?
>
> Dear Professor Kraft,
>
> We are building a free, non-commercial Bible study application that explains the biblical text from the original languages (https://levelbible.pages.dev/). We would like to use the CATSS LXX morphological text, under the terms of the CCAT user declaration, to show the Septuagint alongside the Hebrew text.
>
> Could you tell us whether the user declaration is still to be sent to the address in the readme (201 Logan Hall), or whether there is a current form or e-mail procedure? We will acknowledge CATSS in the application and keep the data separate from our openly licensed content.
>
> With kind regards,
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

### 4. United Bible Societies (Englisch)

> **Subject:** Permission request: SDBH and MARBLE domains in a non-profit Bible study app
>
> Dear Sir or Madam,
>
> The non-profit association Christliche Lebensschulung CLS (Zurich, Switzerland) is developing a free, non-profit Bible study application that translates directly from the Hebrew and Greek, with word-by-word alignment and explanations for readers without the biblical languages (https://levelbible.pages.dev/). We use MACULA Hebrew and MACULA Greek (CC BY 4.0).
>
> The MACULA files also contain data from the Semantic Dictionary of Biblical Hebrew and the MARBLE semantic domains, marked "used with permission". We have left these fields out. May we use them in our application, and under what conditions? They would be shown with full attribution and not passed on to third parties.
>
> If this address is not the right one, we would be grateful for a pointer to the responsible office.
>
> With kind regards,
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

### 5. Crossway / Tyndale House (Englisch)

> **Subject:** Permission request: Tyndale House Greek New Testament as comparison text
>
> Dear Sir or Madam,
>
> The non-profit association Christliche Lebensschulung CLS (Zurich, Switzerland) is developing a free, non-profit Bible study application that shows textual variants of the Greek New Testament with the editions that support each reading (https://levelbible.pages.dev/). We currently compare the SBLGNT, Westcott-Hort, Robinson-Pierpont and others. We would like to add the Tyndale House Greek New Testament as a comparison text, word by word. May we use the text for this purpose, and under what conditions?
>
> With kind regards,
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

### 6. Bilder: Israel Antiquities Authority, CSNTM (Englisch, Vorlage)

> **Subject:** Image permission request: [Handschrift, Fragment, Stelle]
>
> Dear Sir or Madam,
>
> The non-profit association Christliche Lebensschulung CLS (Zurich, Switzerland) is developing a free, non-profit Bible study application (https://levelbible.pages.dev/). Where manuscripts differ, readers can trace a reading back to the manuscript. We would like to show the following image(s) next to our transcription:
>
> - [Handschrift / Inventarnummer, Seite, Bibelstelle, Bild-ID oder Link]
>
> The images would be shown at screen resolution with full credit as you specify, not offered for download, and not passed on. Please let us know whether this is possible and what conditions or fees apply. [Nur CSNTM: We understand that the owning institution's permission is also needed; please let us know whom to contact.]
>
> With kind regards,
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

### 7. BibleProject und BibleProject – Deutsch (Deutsch; englische Fassung sinngemäss an legal@bibleproject.com)

Entwurf vom 2026-12-08, **nicht gesendet**. Nach den veröffentlichten Nutzungsbedingungen ist das Einbetten bereits erlaubt
(LIZENZEN.md); die Anfrage soll das für diese App bestätigen und klärt die deutschen Poster.

Stand 2026-12-26: Die Probe «Lesefluss» zeigt die deutschen Poster direkt über die Adressen der Download-Seite (Dropbox), ohne Kopie.
Frage 1 klärt, ob das so gewünscht ist.

> **Betreff:** Einbindung der Buchvideos und Poster in eine kostenlose Bibel-App
>
> Guten Tag
>
> Der gemeinnützige Verein Christliche Lebensschulung CLS entwickelt eine kostenlose, werbefreie App zum Lesen und Verstehen der Bibel (https://levelbible.pages.dev/). Auf den Ebenen Testament
> und Buch möchten wir Ihre Übersichtsvideos und Poster zeigen, statt eigene Übersichtsbilder zu erstellen:
>
> - Videos: eingebettet über YouTube (Kanal «BibleProject – Deutsch»), unverändert, nicht auf unseren Servern.
> - Poster: angezeigt direkt von Ihrem Server bzw. verlinkt, unverändert, nicht auf unseren Servern.
> - Beim Inhalt steht jeweils: «Video von BibleProject – Deutsch (bibleproject.visiomedia.org)» bzw. «Poster von BibleProject.
>   BibleProject ist Urheber und Eigentümer dieser Inhalte; mehr davon auf bibleproject.com.»
>
> Wir verstehen Ihre Nutzungsbedingungen so, dass dies erlaubt ist. Dürfen wir Sie um eine kurze Bestätigung bitten? Zwei Fragen
> dazu:
>
> 1. Die deutschen Poster gibt es bei Ihnen nur zum Herunterladen. Gibt es eine Adresse, von der wir sie in der App anzeigen
>    dürfen, oder dürfen wir sie dafür selbst bereitstellen?
> 2. Wünschen Sie einen anderen Wortlaut für den Hinweis?
>
> Freundliche Grüsse
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

### 8. Oxford Text Archive (Englisch)

> **Subject:** OTA 1101 (CATSS Septuagint): file appears to be damaged
>
> Dear Sir or Madam,
>
> The non-profit association Christliche Lebensschulung CLS (Zurich, Switzerland) publishes Level Bible, a free Bible study app with its own translations of the whole Bible from the original languages: https://levelbible.pages.dev/. We would like to use item 1101 under its CC BY-NC-SA 3.0 licence to compare the Septuagint with the Hebrew text.
>
> In about half of the books, every second word is missing. Psalm 1:1 (ps.1101), for example, reads ΜΑΚΑΡΙΟΣ ΟΣ ΕΠΟΡΕΥΘΗ instead of ΜΑΚΑΡΙΟΣ ΑΝΗΡ ΟΣ ΟΥΚ ΕΠΟΡΕΥΘΗ. Genesis, Isaiah, Jeremiah and Job are also affected. We checked an archived copy from 2019, as your server did not respond.
>
> Do you hold an intact copy, and could you make it available under the same licence?
>
> Kind regards,
> Andi Neck, Christliche Lebensschulung CLS, [Adresse]

## Protokoll

**Versand ausgesetzt (2026-12-27):** Die Anfragen an INTF, Deutsche Bibelgesellschaft und Oxford gehen erst hinaus, wenn der Trägerverein unter seiner neuen Domain E-Mails senden und empfangen kann, damit die Antworten an eine bleibende Adresse gehen. Die Übersetzung hängt nicht davon ab ([QUELLEN-NACHTRAGEN.md](QUELLEN-NACHTRAGEN.md)).

| Datum | Stelle | Gesendet von | Antwort | Folge im Katalog |
|---|---|---|---|---|
| 2026-10-13 | NTVMR-Schnittstelle (INTF) | – | – | Aus der Claude-Umgebung gesperrt (Netzwerkregel; robots.txt untersagt automatische Abrufe über WebFetch). Anbindung erst nach Zusage des INTF (Entwurf 2), dann z. B. als GitHub-Action. |
| 2026-12-08 | BibleProject, BibleProject – Deutsch | – (Entwurf 7, nicht gesendet) | – | Einbindung nach den veröffentlichten Nutzungsbedingungen (einbetten, verlinken, Hinweis; LIZENZEN.md). Nichts liegt im Repo. Bei Widerruf oder Bezahlmodell: Einbindung entfernen. |
