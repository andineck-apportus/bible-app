# Ebenen-Zoom «Eintauchen»: von der Flughöhe bis zum Wort

Stand 2026-12-06. Branch `ui-zoom-eintauchen`, aufgebaut auf Lionel Eisenhuts Branch `ui-level-zoom` (Commit `3c743ebaa`).
Prototyp neben der App, nicht in `main`. Fachlich und mit Leserinnen und Lesern nicht geprüft.

## Auftrag und Ausgangslage

Lionel Eisenhut hat am 2026-11-29 auf `ui-level-zoom` eine zweite Oberfläche entworfen: eine einzelne Seite
(`app/zoom/template.html`), die dieselben Pakete lädt wie die App und die Bibel in sieben Ebenen zeigt (Bibel, Testament,
Buchgruppe, Buch, Kapitel, Abschnitt, Vers). Jede Ebene hat links ihre Beschreibung und rechts die Boxen der Ebene darunter;
eine Box antippen zoomt hinein.

Auftrag von Andi Neck am 2026-12-06: «lionel hat den branch ui-level-zoom angelegt, und ein alternatives UI entworfen. ich sehe
hier ein gutes potential, bitte leg einen weiteren branch basierend auf dem ui an, und lasse deine überlegungen zu brilliantem
spielerischem ux einfliessen und verhilf spielerisch von hoher flughöhge einzutauchen bis ins detail, mit visuell ansprechendem
ui auf desktop wie auf smartphone. es soll visuell ansprechend sein, intuitiv bedienbar und anregend, die bibel zu studieren.»
Dazu: «bitte fälle entscheidungen selbständig und protokolliere sie, ohne rückfragen.»

Alle Entscheide unten hat Claude deshalb selbständig getroffen. Sie sind von Andi **nicht bestätigt** und gelten nur für
diesen Branch.

## Leitidee: Flughöhe

Der Name der App trägt das Bild schon: Atmosphäre mit Schichten, vom Überblick aus der Höhe bis zum Boden, dem Urtext
([ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md), Name, 2026-10-20). Die Seite macht daraus ihre Ordnung:

- Die sieben Ebenen sind sieben Flughöhen. Eintauchen führt eine Ebene tiefer, auftauchen eine höher, seitwärts geht es zum
  Nachbarn auf derselben Höhe.
- Farbe heisst Flughöhe. Sonst ist die Seite neutral (Papier, Tusche, feine Linien).
- Auf jeder Höhe sieht man drei Schichten zugleich, von oben nach unten: den Ring der Ebene darüber, den Kopf der Ebene, in
  der man ist, und die Boxen der Ebene darunter.
- Zwei Instrumente zeigen den Ort: der Höhenmesser (wie tief) und der Streifen der ganzen Bibel (wo, von 1. Mose bis
  Offenbarung; von Lionel).

## Regeln der Oberfläche

Allgemeine Regeln, nicht Einzelfälle ([AGENTS.md](../AGENTS.md), Entscheid 2026-11-21). Wo es geht, prüft sie
`scripts/test_zoom.cjs` im Browser.

1. **Farbe heisst Ebene.** Jede Ebene hat einen Farbton in vier Stufen (kräftig, mittel, Fläche, Fläche betont). Der Ring
   trägt die Farbe der Ebene darüber, der Kopf die der eigenen, die Boxen die der Ebene darunter, die Zellen in den Boxen die
   der übernächsten. Keine andere Bedeutung bekommt eine Farbe. *Prüfung: `--s` wechselt beim Eintauchen.*
2. **Farbe nie allein.** Jede Ebene ist auch benannt (Höhenmesser, Ring, Zählzeile über den Boxen). Grau heisst «Bibeltext
   noch nicht eingebunden» und steht als Satz über den Boxen.
3. **Bibeltext, Urtext und Titel in Literata, Erklärungen und Bedienung in der Systemschrift.** So bleibt sichtbar, was
   Bibeltext ist und was über ihn gesagt wird. *Prüfung: Titel in Literata.*
4. **Der Weg nach unten zuerst.** Schmal (Smartphone, Tablet hoch) stehen Bild und Zusammenfassung über den Boxen, die Themen
   zum Lesen darunter. Ab Abschnitt steht der Bibeltext zuerst. *Prüfung: Reihenfolge der Teile.*
5. **Eine Hand genügt.** Schmal liegen Auftauchen, Höhenmesser, Zurück und Weiter unten, jedes mindestens 44 px. Beim Lesen
   (ab Abschnitt) weicht die Leiste nach unten und kommt beim Zurückscrollen wieder. *Prüfung: vier Elemente, Mindestgrösse.*
6. **Das Bild folgt den Fingern.** Zwei Finger auseinander auf einer Box oder einem Vers taucht ein, zusammen taucht auf,
   seitwärts wischen geht weiter und zurück. Während der Geste wächst die Box oder weicht der Rahmen; ab der Schwelle zeigt
   ein kräftiger Rand «loslassen», darunter federt alles zurück. Dasselbe auf dem Trackpad. Tasten: `+` und `−`, `←` und `→`,
   `/` für die Suche. *Prüfung: nachgestellte Berührungen und Rad mit ctrl.*
7. **Sprünge sind Flüge.** Wer über mehrere Ebenen wechselt (Zufall, gemerkte Spur, Verweis im Text, Einstiege), taucht zuerst
   bis zur gemeinsamen Ebene auf und dann Ebene um Ebene ein, damit sichtbar ist, wo das Ziel liegt. Ab sieben Schritten (quer
   durch die Bibel) und bei «Bewegung reduzieren» ist es ein einziger Wechsel. Antippen kürzt ab. Die Suche springt direkt.
8. **Einladen, nicht belohnen.** Keine Punkte, Serien, Abzeichen oder Zähler. Besuchtes ist leise markiert (ein Punkt, eine
   kräftigere Zelle) und lässt sich löschen. Gemerkt wird nur auf dem Gerät (`localStorage`).
9. **Inhalte nur aus den Daten.** Neu geschrieben ist nur Bedientext (Knöpfe, Hinweise, Unterzeile im Kopf aus dem Gerüst).
   Kein Hinweis auf KI oder Modelle in der Seite. *Prüfung: Text der Ebene Bibel; einmalig alle 158 ausgearbeiteten Seiten.*
10. **Nichts läuft seitlich über**, hell und dunkel sind gleich sorgfältig, «Bewegung reduzieren» schaltet alle Übergänge ab.
    *Prüfung: Breite der Seite auf fünf Ebenen.*
11. **Der Platz gehört dem Inhalt.** Titel stehen nach ihrer Länge in drei Grössen (bis 28 Zeichen gross, bis 52 mittel,
    darüber klein): Buch, Kapitel und Vers sind kurz, Abschnittstitel oft eine ganze Zeile. In den Boxen geht der Satz der
    Vorschau vor: die Zellen der übernächsten Ebene kommen erst dazu, wenn auch eine Zeile des Satzes Platz hat. Ein
    Strukturbild ohne Stichwort trägt kein leeres Band. *Prüfung: Titelgrösse, Höhe des Bilds, Boxen.*
12. **Breit bleiben alle Themen sichtbar.** Reicht eine Zeile nicht, verteilen sie sich gleichmässig auf zwei, kein Thema
    steht allein; schmal lässt sich die Zeile seitwärts schieben. Der Pfad zeigt immer sein Ende («hier bin ich») und läuft
    am Anfang weich aus. *Prüfung: Zeilen der Themen, Pfad bei 1024 px.*
13. **Jede Adresse führt irgendwohin.** `#/MRK/4/35` trifft keinen Abschnittsanfang und führt zum Vers; was es nicht gibt,
    führt zur nächsten Ebene darüber, die es gibt. *Prüfung: zwei Adressen.*
14. **Angaben fremder Quellen bleiben, wie die Quelle sie gibt** (Werktitel, Zuschreibung, Datierung des Museums);
    Platzhalter ohne Aussage («Date unknown», «Unknown artist») entfallen. Was zum selben Teil des Texts gehört, steht unter
    einer Überschrift. *Prüfung: Kunst in Lukas 2.*

## Entscheidprotokoll (2026-12-06, selbständig, nicht bestätigt)

| Nr. | Entscheid | Grund | Verworfen |
|---|---|---|---|
| 1 | Eigener Branch `ui-zoom-eintauchen` ab `origin/ui-level-zoom`; Lionels Branch bleibt unberührt; **kein Merge nach `main`**. | Es ist eine Variante zur Auswahl. Der Git-Ablauf in AGENTS.md (selbständig nach `main`) gilt für beauftragte Arbeit an der App, nicht für einen Entwurf neben Lionels. | Auf Lionels Branch weiterarbeiten; nach `main` mergen. |
| 2 | Leitidee «Flughöhe», Seite heisst «Eintauchen». | Andis Wort im Auftrag und das Bild im Namen der App. | Neue Metapher (Bibliothek, Landkarte) als Hauptbild. |
| 3 | Farbe je Ebene (Regel 1), Werte unten; abgeleitet aus der Palette der Bilder ([BILDSTIL.md](BILDSTIL.md): Blaugrau, Oliv, Sand, Ocker, Terrakotta), oben um Indigo ergänzt. Text auf Fläche mindestens 5,7:1. | Die Tiefe soll man sehen, und die Oberfläche soll zu den Aquarellen passen. | Farbe je Buchgruppe (zehn Farben, sagt nichts über die Tiefe); einfarbig wie bei Lionel. |
| 4 | Schrift Literata (SIL OFL 1.1), vier Dateien in `app/zoom/fonts/`, liegt bei der Seite. | Eine Schrift für Titel, Lesetext und Griechisch mit allen Akzenten; auf jedem Gerät gleich; kein fremder Dienst. | Systemschriften wie bisher (je Gerät anders, Griechisch uneinheitlich); Google Fonts (fremder Dienst). |
| 5 | Ring nennt die Ebene darüber und ist der Knopf zum Auftauchen; rechts «3 von 16» mit Zurück und Weiter. Kopf mit Titel und Unterzeile (Umfang, Lesezeit oder Stelle, aus dem Gerüst). | Auftauchen dort, wo die Ebene darüber zu sehen ist. Schmal fehlte sonst die Stelle des Abschnitts. | Auftauchen nur über den Pfad oben. |
| 6 | Höhenmesser: breit links (ab 1100 px), schmal in der Leiste unten; antippen öffnet das Blatt «Wo du bist» mit Namen und der Lage in der ganzen Bibel. Unter der eigenen Ebene zeigt er die **gemerkte Spur** (tiefster Punkt des Wegs) und führt im Flug zurück. | Die Tiefe als eigenes Instrument neben Lionels Streifen (wo in der Bibel). Die Spur macht Auftauchen gefahrlos: der Weg zurück bleibt. | Ziehregler; Höhenmesser statt Pfad (der Pfad bleibt breit als gewohnte Hilfe). |
| 7 | Aufbau schmal nach Regel 4 und 5; Suche als Knopf, der sich über die Leiste öffnet; Tablet hoch zwei Spalten oben und mehr Boxen je Zeile; Kapitel als Kacheln mit Zahl. | Bei Lionel stand schmal alles untereinander: zuerst die lange Beschreibung, die Boxen und der Bibeltext weit unten. | Reiter «Überblick / Darunter». |
| 8 | Gesten nach Regel 6. Die Bühne meldet dem Browser `touch-action: pan-y`; das Vergrössern mit zwei Fingern entfällt dort. Dafür der Knopf «Aa» (Schrift normal, gross, sehr gross; gemerkt). | Zwei Finger sollen eintauchen, nicht die Seite vergrössern. Wer grössere Schrift braucht, darf nichts verlieren. | Gesten nur auf den Boxen (im Lesetext ginge Spreizen auf einen Vers dann nicht). |
| 9 | Flüge nach Regel 7. | Eintauchen soll man erleben; lange Flüge wären ein Flackern. | Jeder Sprung als Flug; kein Flug. |
| 10 | **Verweise im Text führen an ihr Ziel** (Querverweise, Stellen in Befunden, Stationen der Geschichte). Liegt das Ziel unter der Ebene, leuchtet beim Zeigen weiter die Box auf, in der es liegt. | Bei Lionel führten Links links nur eine Ebene tiefer, alles andere wurde Text; Querverweise am Vers waren damit nicht anklickbar. Einem Verweis folgen ist der Kern des Studierens. | Lionels Regel «von links nie an den Boxen vorbei». |
| 11 | Vorschau in den Boxen: eine Zelle je Kind (Testament: je Gruppe eine Zeile mit ihren Büchern; Gruppe: Bücher; Buch: Kapitel; Abschnitt: Verse), kräftig = besucht, mittel = Text vorhanden, leer = noch nicht eingebunden. Kapitel: Punkt «besucht». | Man sieht schon, was darunter liegt und wo es Text gibt; die Spur der eigenen Lektüre entsteht nebenbei. | Zahlen und Prozent; Vorschau als anklickbare Karte (verschachtelte Links). |
| 12 | Einstiege auf der Ebene Bibel: «Weiterlesen» (letzter Abschnitt) und «Irgendwo eintauchen» (zufälliger Abschnitt, zuerst unbesuchte). Auf jeder Ebene eine Frage zum Weiterdenken aus den Daten (`reflection`), «Andere Frage» blättert; im Kapitel aus seinen Abschnitten. «Wo anfangen?» wie bei Lionel (Markus, Jona, Philipper; Auswahl offen). | Neugier wecken mit dem, was schon erarbeitet ist. | Geführte Lernwege, Abrufübungen (gibt es in der App; hier nicht nachgebaut). |
| 13 | Vers: oben der Vers, darunter der Urtext Wort für Wort mit Umschrift und Wiedergabe; ein Wort antippen, im Vers oder im Urtext, hebt hervor, was nach der Wortzuordnung zusammengehört, und zeigt Grundform und Anmerkung. Umschrift des Griechischen wie in der App (Funktion übernommen), Hebräisch aus `wtr`. Getrennte Wiedergaben («trat … auf») werden beide markiert; 62 268 von 62 451 Zuordnungen (99,7 %, alle zwölf Bücher) lassen sich im Vers finden, der Rest steht nur beim Wort. | Der Boden der Flughöhe: jedes Wort bis zum Urtext, ohne Griechisch oder Hebräisch zu können. | Englische Glossen aus den Lexika (nicht übersetzt, darum weggelassen). |
| 14 | Verse im Lesetext sind antippbar wie Boxen, aber Text, den man markieren und kopieren kann; solange Text markiert ist, taucht ein Tippen nicht ein. | Bei Lionel waren Verse Links: auf dem Smartphone liess sich kein Bibeltext markieren. | Nur die Versnummer antippbar. |
| 15 | Kapitel ohne Bibeltext nennen die Bücher, in denen es schon welchen gibt. | Eine leere Ebene soll weiterführen. | – |
| 16 | In «Herkunft» steht bei der eigenen Übersetzung «Arbeitsübersetzung im Entwurf, noch nicht fachlich geprüft» statt «KI-Entwurf». Der Bau prüft, dass der Datensatz `draft` ist und keine fachliche Prüfung nennt. Beim Teil «Kunst» ist der falsche Satz «Die Bilder kommen beim Lesen vom Museum» entfernt (sie liegen bei der Seite). | AGENTS.md: keine Hinweise auf KI oder Modelle in der App; nichts behaupten, was nicht stimmt. | – |
| 17 | `LIZENZEN.md` nachgeführt: Literata, dazu Lionels Bilder des Art Institute of Chicago und die Videoliste von BibleProject, die noch fehlten. | AGENTS.md: jede Fremddatei aufführen. | – |
| 18 | `scripts/build_zoom.py`: `--schnell` baut nur die Seite (Daten vom letzten vollen Lauf); zweite, eigenständige Fassung `build/zoom-artefakt/` für die Vorschau als Claude-Artefakt (Seite ohne Dokumentgerüst, Pakete als Text, Bilder des Bildlexikons in 33 Bündeln, Adressen wie `#MRK-3-20`, Videos nur als Link). Buchpakete fragt die Seite nur noch für Bücher mit Bibeltext an. | Der volle Bau dauert Minuten; an der Vorlage arbeiten braucht Sekunden. Andi arbeitet auch nur vom Smartphone: ohne Vorschau sieht er den Branch nicht. Der Host lässt höchstens 511 Dateien, 16 MB je Datei und nur einfache Adressen zu. | Vorschau über das Artefakt der App (würde es überschreiben). |
| 19 | Prüfung `scripts/test_zoom.cjs` (60 Prüfungen, beide Fassungen). Nicht im Workflow `deploy.yml`, weil dieser die Seite gar nicht baut. | Bedienung soll sich maschinell prüfen lassen. | – |
| 20 | Kein Eintrag im `CHANGELOG.md` und keine Versionsnummer, solange der Branch nicht nach `main` geht. | Versionsnummern laufen auf `main`; ein Eintrag hier gäbe beim Zusammenführen einen Konflikt. | – |
| 21 | Hell und dunkel folgen dem System; ein Rahmen um die Seite kann die Wahl mit `data-theme` setzen. Kein eigener Schalter. | Wie bei Lionel; der Host der Vorschau setzt die Wahl selbst. | Schalter in der Seite. |
| 22 | Bewusst nicht gebaut: Ton und Vibration, Punkte und Serien, Züritüütsch (die Seite lädt wie bei Lionel nur Hochdeutsch), Volltextsuche, Lernmodus. | Auftrag war die Bedienung und das Aussehen; diese Teile gibt es in der App oder sie brauchen eigene Entscheide. | – |
| 23 | Durchsicht aller Ebenen als Bildschirmfotos vor der Vorschau; was auffiel, als Regel 11 bis 14 gefasst statt einzeln geflickt: Titelgrösse nach Länge (der längste Abschnittstitel hat 89 Zeichen und füllte schmal sechs Zeilen), Satz vor Vorschau in den Boxen (bei fünf Boxen in 1440 × 900 stand nur der Name), leeres Stichwortband weg (625 Strukturbilder trugen unten einen leeren Streifen, 617 mit einer Kachel und 8 mit mehreren; dort rücken die Reihen nach). | AGENTS.md: allgemeine Regeln statt Einzelkorrekturen. | Den Abschnittstitel der Bergpredigt kürzen (Inhalt, nicht Darstellung). |
| 24 | Themen breit gleichmässig auf zwei Zeilen (`text-wrap: balance`, Abstand als Wortabstand); der Pfad läuft am Anfang weich aus, wenn er nicht ganz Platz hat. | Sieben Themen brachen so um, dass «Fragen» allein stand; der Pfad war links hart abgeschnitten. | Breit eine Zeile zum Schieben (Themen ausserhalb wären mit der Maus kaum zu finden). |
| 25 | Adressen nach Regel 13: Die dritte Zahl meint zuerst den Abschnittsanfang (Lionels Schreibweise bleibt), sonst den Vers. | Von Hand geschriebene oder geteilte Adressen wie `#MRK-4-35` landeten still im Kapitel. | Fehlerseite. |
| 26 | Kunst nach Regel 14: eine Überschrift je Teil des Texts (in Lukas 2 stand «Die Geburt Jesu» dreimal untereinander), Legende in drei Zeilen (Zuschreibung, Werktitel als Link zum Museum, Datierung), «c.» einheitlich als «um». Die englischen Werktitel und Zuschreibungen des Museums bleiben unübersetzt. | Lesbarkeit; AGENTS.md: vorhandene Metadaten nicht stillschweigend umschreiben. | Zuschreibungen übersetzen («After», «Circle of», «Master of the …»: nicht mechanisch möglich). |

### Farben (hell / dunkel: kräftig, mittel, Fläche, Fläche betont)

| Ebene | hell | dunkel |
|---|---|---|
| Bibel | `#44547C` `#93A4CF` `#E9EFFD` `#DAE3F9` | `#B5C7F4` `#6E7FAB` `#202635` `#2C354B` |
| Testament | `#2D5A78` `#7EABCA` `#E4F1FC` `#D1E6F7` | `#A0CEEF` `#5886A6` `#192834` `#203849` |
| Buchgruppe | `#156068` `#71B1B8` `#E1F3F5` `#CBEAED` | `#93D4DC` `#488C94` `#132B2D` `#173C40` |
| Buch | `#346049` `#85B098` `#E6F3EB` `#D4E9DD` | `#A7D4BA` `#5F8C73` `#1B2A22` `#253B2F` |
| Kapitel | `#525A31` `#A1AA80` `#EEF1E4` `#E1E6D2` | `#C3CDA2` `#7D865B` `#25281A` `#343823` |
| Abschnitt | `#6A5118` `#BBA16D` `#F6EEDF` `#EEE2C9` | `#DFC48E` `#977C46` `#2E2513` `#413318` |
| Vers | `#784829` `#CB9879` `#FCEBE2` `#F7DDCE` | `#F0BA9A` `#A77253` `#332217` `#482E1F` |

Gerechnet in OKLCH mit gleicher Helligkeit je Stufe (Farbtöne 268, 240, 205, 160, 118, 84, 52), damit keine Ebene lauter ist
als die andere.

## Was von Lionels Prototyp bleibt und was sich geändert hat

Geblieben: die sieben Ebenen und ihre Adressen, die zwei Spalten breit, das Einpassen der Boxen ohne Scrollen (`fit`), der
Zoom-Übergang (View Transitions), der Streifen der ganzen Bibel, der Griff zum Ausblenden der Boxen, die Themen mit
Bild, Zusammenfassung, Kernanalyse, Hintergrund, Zeit, Karte, Kunst, Video, Deutungen, Fragen, Querverweisen, die Suche und
alle seine Daten (`videos.json`, `orte.json`, `kunst.json`).

Geändert: Farben und Schrift; Ring mit Namen; Höhenmesser; Aufbau schmal; Gesten; Verweise (Entscheid 10); Verse als Text
(Entscheid 14); Vers Wort für Wort (Entscheid 13); der Hinweis in «Herkunft» (Entscheid 16); Pakete nur für Bücher mit Text;
Titelgrösse, Boxen, Stichwortband, Themen, Pfad, Adressen und Kunst nach den Regeln 11 bis 14 (Entscheide 23 bis 26).

Einordnung nach [LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md): Der Prototyp hat kein Versblatt und kein Blatt «Vertiefen».
Was dort im Versblatt steht (Urtext Wort für Wort, Übersetzungsentscheide, Lesarten, Querverweise), steht hier auf der Ebene
Vers; was unter «Vertiefen» steht, in den Themen der Ebene. Ausgabenvergleich, Handschriften und «Stand dieser Stelle» fehlen.
Sollte diese Oberfläche in die App übergehen, sind die Regeln dort nachzuführen.

## Bauen, ansehen, prüfen

```
python3 scripts/build_zoom.py            # baut zuerst die App (erster Lauf rund 25 Minuten, danach unter einer Minute)
python3 scripts/build_zoom.py --schnell  # nur die Seite, Daten vom letzten vollen Lauf
python3 -m http.server -d build/bible 8765    # http://localhost:8765/zoom.html
node scripts/test_zoom.cjs                    # Fassung neben der App
ZOOM_FASSUNG=artefakt node scripts/test_zoom.cjs   # eigenständige Fassung
```

Vorschau zum Antippen (eigenständige Fassung als Claude-Artefakt, veröffentlicht am 2026-12-06 vom Stand dieses Branchs):
<https://claude.ai/artifact/RufCPP3J4RgQdeXpYkqcWE>. Sie gehört Andi und ist privat, bis er sie über «Teilen» freigibt; das
Artefakt der App (Version 133) ist davon unberührt. Neu veröffentlichen: `build/zoom-artefakt/index.html` mit `b/`, `l/de/`,
`fonts/` und `f/*.gz.txt` in einem Schritt (63 Dateien, 57 MB), `kunst/` in einem zweiten (133 Dateien), weil ein Schritt
höchstens 64 MB fasst; aus einer anderen Sitzung mit der Adresse des Artefakts, sonst entsteht ein neues. `f/index.json` ist
nur das Verzeichnis für den Bau und wird nicht veröffentlicht.

## Grenzen

- Geprüft in Chromium mit nachgestellten Berührungen, hell in den Grössen 360 × 640, 390 × 844, 834 × 1112, 1024 × 700,
  1024 × 768, 1280 × 720, 1440 × 900 und 1440 × 1000, dunkel in 390 × 844 und 1440 × 900 (angesehen als Bildschirmfotos). **Nicht geprüft:** echte Geräte, iOS Safari, Android, Firefox, Bildschirmleser, langsame Netze.
  Die Gesten für Safari (eigene `gesture`-Ereignisse) sind nach der Dokumentation geschrieben, nicht ausprobiert.
- Der Zoom-Übergang braucht View Transitions (Chrome, Edge, Safari ab 18); sonst wechselt die Ebene ohne Bewegung.
- Das Übersichtspaket der App ist gross (rund 7 MB); auf dem Smartphone kommen Bilder der oberen Ebenen deshalb verzögert.
- In der Vorschau als Artefakt gibt es keine eingebetteten Videos (nur Links); sonst ist sie gleich. Geprüft ist sie in einem
  nachgebauten Gerüst (`ZOOM_FASSUNG=artefakt`), nicht in der Ansicht von Claude selbst. Weil offen ist, ob der Host
  Schriftdateien neben der Seite lädt, steckt die Schrift dort zusätzlich in der Seite (zweite Quelle; mit gesperrten
  Dateien ausprobiert, die Seite bleibt in Literata).
- Keine Prüfung mit Leserinnen und Lesern. Ob die Farben als Ebenen gelesen werden und ob die Gesten gefunden werden, ist offen.
- Inhalte sind dieselben wie in der App und dort als Entwurf gekennzeichnet; diese Seite zeigt den Prüfstand der Inhalte
  nicht (kein «Wie das entstanden ist»).

## Offen für Andi und Lionel

1. Welche Fassung weitergeht (Lionels, diese, eine Mischung) und ob der Zoom die App ergänzt oder einmal ablöst.
2. Literata (OFL) als neue Lizenzart im Repo: bestätigen oder zurück zu Systemschriften.
3. Entscheid 10 (Verweise führen ans Ziel) weicht von Lionels Absicht ab.
4. «Wo anfangen?»: Auswahl der drei Bücher (bei Lionel schon als offen vermerkt).
5. Züritüütsch im Zoom; Versblatt-Inhalte, die noch fehlen.
6. Seite beim Veröffentlichen mitbauen (`deploy.yml`) und die Prüfung dort aufnehmen.
7. Ausprobieren auf echten Geräten.
