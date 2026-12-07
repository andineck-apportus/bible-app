# Ebenen-Zoom «Eintauchen»: von der Flughöhe bis zum Wort

Stand 2026-12-07 (zweite Fassung, nach Andis Rückmeldung zur Vorschau). Branch `ui-zoom-eintauchen`, aufgebaut auf Lionel
Eisenhuts Branch `ui-level-zoom` (Commit `3c743ebaa`). Prototyp neben der App, nicht in `main`. Fachlich und mit Leserinnen
und Lesern nicht geprüft.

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

Rückmeldung von Andi Neck am 2026-12-07 zur ersten Vorschau (wörtlich):

- «die art navigation gefällt mir gut gut»
- «die farbgebung ist wahrscheinlich aus bildfarbe vorgaben entstanden, das ist nicht gerade anspornend zum lesen -> bild
  vorgaben nicht verwenden für die varbe der app -> idee mit unterschiedlichen farben pro level kann ich verstehen, wenn 1
  primär varbe bei was rings herum oder die titel farbe ändert (dezent, freundliche, moderne farb pallette) kann man es
  versuchen»
- «es hat zu viele "linien", und manchmal sind spalten (z.b. linke spalte) horizontal scrollbar für wenige pixel, was
  irritiert»
- «bitte kein claude design, sondern ein schlichtes design, probier kombination aus dem minimalistischen existierendem design
  und etwas gaming experience»
- «der lese fluss muss ohne ablenkung möglich sein, wenn ich die bibel klassisch lesen will, egal auf welcher flugebene, muss
  ich den rest ausblenden können»
- «die vorlese funktionen sind aktuell verschwunden, bitte mit einfügen»

Daraus folgt für die zweite Fassung: Die Navigation bleibt, wie sie ist. Aussehen, Lesen und Vorlesen sind neu gefasst
(Regeln 1, 3, 8, 10 und 12 neu gefasst, 2, 6 und 11 ergänzt, 15 bis 18 neu; Entscheide 27 bis 44 und 31a).

Alle Entscheide unten hat Claude selbständig getroffen. Sie sind von Andi **nicht bestätigt** und gelten nur für diesen
Branch.

## Leitidee: Flughöhe

Der Name der App trägt das Bild schon: Atmosphäre mit Schichten, vom Überblick aus der Höhe bis zum Boden, dem Urtext
([ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md), Name, 2026-10-20). Die Seite macht daraus ihre Ordnung:

- Die sieben Ebenen sind sieben Flughöhen. Eintauchen führt eine Ebene tiefer, auftauchen eine höher, seitwärts geht es zum
  Nachbarn auf derselben Höhe.
- Die Seite ist schlicht wie die App: dieselben neutralen Flächen, dieselbe Tusche, fast keine Linien. Jede Flughöhe hat
  genau eine Akzentfarbe, und die steht nur an Zeichen (Ecken der Bühne, Höhenmesser, Punkt vor dem Namen der Ebene).
- Auf jeder Höhe sieht man drei Schichten zugleich, von oben nach unten: die Zeile zum Auftauchen mit dem Namen der Ebene
  darüber, den Kopf der Ebene, in der man ist, und die Boxen der Ebene darunter.
- Zwei Instrumente zeigen den Ort: der Höhenmesser (wie tief, mit der Zahl der Ebene) und der Streifen der ganzen Bibel (wo,
  von 1. Mose bis Offenbarung; von Lionel).
- Zwei Ansichten: «Entdecken» zeigt alles, «Lesen» nur den Bibeltext. Der Schalter gilt auf jeder Flughöhe.
- Das Spielerische kommt von den Instrumenten (Sucher, Höhenmesser, Stand «entdeckt», Würfel), nicht von Belohnungen.

## Regeln der Oberfläche

Allgemeine Regeln, nicht Einzelfälle ([AGENTS.md](../AGENTS.md), Entscheid 2026-11-21). Wo es geht, prüft sie
`scripts/test_zoom.cjs` im Browser oder `scripts/build_zoom.py` beim Bau.

1. **Eine Akzentfarbe je Ebene, nur an Zeichen.** Jede Ebene hat genau eine Farbe, von Violett (Bibel) über Blau und Grün
   bis Rosa (Vers). Sie steht an den Ecken der Bühne, im Höhenmesser, als Punkt vor dem Namen der Ebene und als Strich unter
   dem gewählten Thema; der Pfeil zum Auftauchen trägt die Farbe der Ebene darüber, die Marken für Besuchtes die der Ebene
   darunter. Nie an Flächen und nie an Schrift. Die Farben sind eigens gerechnet und kommen nicht aus der Palette der
   Bilder; Bilder und Strukturbilder behalten ihre eigenen Farben. Gegen Grund, Papier und Fläche hat jede Akzentfarbe
   mindestens 3:1, hell und dunkel. *Prüfung: `--s` wechselt beim Eintauchen; Flächen sind neutral; der Bau prüft den
   Kontrast.*
2. **Farbe nie allein.** Jede Ebene ist auch benannt (Höhenmesser mit Namen und Zahl, Name der Ebene unter dem Titel,
   Zählzeile über den Boxen). Blass heisst «Bibeltext noch nicht eingebunden» und steht als Satz über den Boxen. Besuchtes
   steht zusätzlich als Stand («3/16 entdeckt») und im Hinweis der Box («schon besucht»).
3. **Bibeltext und Urtext in Literata, alles andere in der Systemschrift** (Titel, Erklärungen, Bedienung; wie in der App).
   So bleibt sichtbar, was Bibeltext ist und was über ihn gesagt wird. Zwischentitel im Bibeltext stehen kursiv und grau,
   Versnummern klein und grau. *Prüfung: Titel in der Systemschrift, Bibeltext in Literata.*
4. **Der Weg nach unten zuerst.** Schmal (Smartphone, Tablet hoch) stehen Bild und Zusammenfassung über den Boxen, die Themen
   zum Lesen darunter. Ab Abschnitt steht der Bibeltext zuerst. *Prüfung: Reihenfolge der Teile.*
5. **Eine Hand genügt.** Schmal liegen Auftauchen, Höhenmesser, Zurück und Weiter unten, jedes mindestens 44 px. Beim Lesen
   (ab Abschnitt) weicht die Leiste nach unten und kommt beim Zurückscrollen wieder. *Prüfung: vier Elemente, Mindestgrösse.*
6. **Das Bild folgt den Fingern.** Zwei Finger auseinander auf einer Box oder einem Vers taucht ein, zusammen taucht auf,
   seitwärts wischen geht weiter und zurück. Während der Geste wächst die Box oder weicht der Rahmen; ab der Schwelle zeigt
   ein kräftiger Rand «loslassen», darunter federt alles zurück. Dasselbe auf dem Trackpad. Tasten: `+` und `−`, `←` und `→`,
   `/` für die Suche, `L` Lesen, `V` Vorlesen, `?` Steuerung, `Esc`. *Prüfung: nachgestellte Berührungen und Rad mit ctrl.*
7. **Sprünge sind Flüge.** Wer über mehrere Ebenen wechselt (Zufall, gemerkte Spur, Verweis im Text, Einstiege), taucht zuerst
   bis zur gemeinsamen Ebene auf und dann Ebene um Ebene ein, damit sichtbar ist, wo das Ziel liegt. Ab sieben Schritten (quer
   durch die Bibel) und bei «Bewegung reduzieren» ist es ein einziger Wechsel. Antippen kürzt ab. Die Suche springt direkt.
8. **Einladen, nicht belohnen.** Keine Punkte, Serien, Abzeichen, Töne oder Meldungen. Besuchtes ist leise markiert (ein
   Punkt, eine kräftigere Zelle), und über den Boxen steht ein Stand («3/16 entdeckt»: so viele der Boxen mit Bibeltext sind
   schon besucht). Der Stand zählt nur; bei «alles entdeckt» geschieht nichts. Alles lässt sich löschen («Spuren löschen»).
   Gemerkt wird nur auf dem Gerät (`localStorage`). *Prüfung: Stand vor und nach einem Besuch.*
9. **Inhalte nur aus den Daten.** Neu geschrieben ist nur Bedientext (Knöpfe, Hinweise, Unterzeile im Kopf aus dem Gerüst).
   Kein Hinweis auf KI oder Modelle in der Seite. *Prüfung: Text der Ebene Bibel; einmalig von Hand 173 Ansichten (die 158
   ausgearbeiteten Seiten, «Steuerung», Spieler, jedes Buch mit Bibeltext im «Lesen»).*
10. **Nichts läuft seitlich über, nichts wackelt.** Die Seite selbst ist nie breiter als das Fenster, auch nicht für einen
    Augenblick während einer Geste oder eines Übergangs. Seitlich schieben lässt sich nur, was dafür gemacht ist: die
    Stationen der Geschichte, der Pfad, und schmal die Themen, wenn sie deutlich nicht in die Zeile passen. Keine Spalte und
    kein Streifen lässt sich um wenige Pixel schieben, und nichts steht über den Fensterrand oder (breit) über den Rand
    seiner Spalte hinaus. Hell und dunkel sind gleich sorgfältig, «Bewegung reduzieren» schaltet alle Übergänge ab.
    *Prüfung: Breite der Seite auf fünf Ebenen und schmal in jedem Bild während aller Gesten; kein schiebbares Element ausser
    den genannten (Themen erst ab 24 px Überstand); nichts über dem Rand, breit und schmal.*
11. **Der Platz gehört dem Inhalt.** Titel stehen nach ihrer Länge in drei Grössen (bis 28 Zeichen gross, bis 52 mittel,
    darüber klein): Buch, Kapitel und Vers sind kurz, Abschnittstitel oft eine ganze Zeile. In den Boxen geht der Satz der
    Vorschau vor: die Zellen der übernächsten Ebene kommen erst dazu, wenn auch eine Zeile des Satzes Platz hat; ist eine Box
    schmaler als 190 px, steht nur ihr Name (ein Satz in Bruchstücken sagt nichts). Ein Strukturbild ohne Stichwort trägt
    kein leeres Band. *Prüfung: Titelgrösse, Höhe des Bilds, Boxen.*
12. **Alle Themen bleiben erreichbar, der Pfad zeigt sein Ende.** Breit sind alle Themen sichtbar; reicht eine Zeile nicht,
    verteilen sie sich gleichmässig auf zwei, kein Thema steht allein. Schmal stehen sie in einer Zeile: Fehlen nur wenige
    Pixel, rücken sie zusammen (bis 8 px je Lücke, danach wird die Schrift eine Spur kleiner); sonst lässt sich die Zeile
    schieben, und ihr Rand läuft dort weich aus, wo es weitergeht. Der Pfad zeigt immer sein Ende («hier bin ich») und läuft
    am Anfang weich aus. *Prüfung: Zeilen der Themen, Pfad bei 1024 px.*
13. **Jede Adresse führt irgendwohin.** `#/MRK/4/35` trifft keinen Abschnittsanfang und führt zum Vers; was es nicht gibt,
    führt zur nächsten Ebene darüber, die es gibt. *Prüfung: zwei Adressen.*
14. **Angaben fremder Quellen bleiben, wie die Quelle sie gibt** (Werktitel, Zuschreibung, Datierung des Museums);
    Platzhalter ohne Aussage («Date unknown», «Unknown artist») entfallen. Was zum selben Teil des Texts gehört, steht unter
    einer Überschrift. *Prüfung: Kunst in Lukas 2.*
15. **Schlicht wie die App, kaum Linien.** Grund, Papier, Flächen und Tusche sind die neutralen Töne der App
    (`app/bible/template.html`); die Radien sind klein (Boxen 8 px). Flächen haben keinen Rand, Teile sind durch Abstand
    getrennt, nicht durch Trennlinien; was sich antippen lässt, zeigt es durch eine Fläche oder beim Zeigen. Eine Linie
    steht nur, wo sie etwas bedeutet: der Strich unter dem gewählten Thema, die Achse des Höhenmessers, die Ecken der Bühne,
    der Rahmen um das, was die Tastatur gerade gewählt hat. *Prüfung: höchstens
    ein sichtbarer Rand je Ansicht (Bibel, Buch, Abschnitt, Vers, schmal), im Lesen keiner; Flächen ohne Farbstich; der Kopf
    hat keine eigene Fläche.*
16. **Lesen ohne Ablenkung, auf jeder Ebene.** Der Schalter oben («Entdecken | Lesen», Taste `L`) blendet alles aus ausser
    dem Bibeltext: das ganze Buch als ein Lauftext mit Kapiteln, Zwischentiteln und kleinen Versnummern, darüber nur die
    Leiste mit dem Ort (Buch und Kapitel). Die Leiste weicht beim Scrollen nach unten und kommt beim Zurückscrollen wieder;
    mit Berührung blendet Antippen des Texts sie aus und ein.
    - Wo es beginnt: im Buch von vorn, im Kapitel, Abschnitt oder Vers an dieser Stelle; über dem Buch an der zuletzt
      gelesenen Stelle, wenn sie in diesem Teil der Bibel liegt, sonst im ersten Buch mit Bibeltext. Gibt es an der Stelle
      keinen Bibeltext, steht das da, mit den Büchern, in denen es welchen gibt.
    - Unterwegs: `←` und `→` gehen ein Kapitel zurück und weiter, am Ende des Buchs führt «Weiter» ins nächste Buch mit
      Bibeltext. Die Adresse folgt dem Kapitel; was oben im Bild stand, gilt als besucht.
    - Die Stelle geht nicht verloren: Nach einem Neuladen steht derselbe Text wieder da, auf derselben Höhe (gemerkt für
      diesen Tab), und ebenso, wenn sich der Umbruch des Buchs ändert (Schrift grösser, Gerät gedreht, Fenster schmaler).
    - Zurück (`L`, `Esc` oder «Entdecken»): auf dieselbe Flughöhe wie vorher. Hat man nicht weitergelesen oder liegt die
      Stelle noch in der Ebene, von der man kam, steht man wieder genau dort; sonst auf derselben Höhe an der Stelle, bis zu
      der man gelesen hat (vom Kapitel 4 bis ins Kapitel 5 gelesen: Kapitel 5).
    - Wer mitten in einem Flug wechselt, liest am Ziel des Flugs.

    *Prüfung: im Kapitel (nur Text, richtige Stelle, eine Spalte in Literata), Pfeil rechts, Neuladen, Schrift grösser,
    Verlassen, mitten im Flug, dazu Bibel, Buch, Abschnitt, Vers und ein Kapitel ohne Bibeltext mit Rückkehr an dieselbe
    Adresse; schmal mit Antippen. Nicht geprüft: Drehen des Geräts.*
17. **Vorlesen und Anhören gehören dazu.** Neben jedem Titel steht ▷, wo es etwas vorzulesen gibt (Taste `V`): über dem
    Abschnitt Titel und Zusammenfassung der Ebene, im Abschnitt Titel und Bibeltext, im Vers der Vers; im «Lesen» der
    Bibeltext ab der Stelle oben im Bild bis zum Ende des Buchs, Kapitel und Zwischentitel werden angesagt. Der Vers, der
    gerade gelesen wird, ist markiert und bleibt im Bild. Der Spieler unten nennt die Stelle und hat Zurück, Pause, Weiter
    (zum nächsten Zwischentitel), Tempo (0,85 bis 1,3) und Schliessen; ein Wechsel der Ebene beendet das Vorlesen. Im Vers
    lässt sich der Urtext anhören, als Ganzes und Wort für Wort (griechisch oder hebräisch; fehlt eine hebräische Stimme,
    liest eine deutsche die Umschrift, und die Seite sagt das). Stimme, Tempo, Aussprache und die Leseweise des Gottesnamens
    übernimmt die Seite aus den Einstellungen der App, wenn es sie auf dem Gerät gibt; eigene Einstellungen hat sie nicht.
    Es spricht die Sprachausgabe des Browsers mit den Stimmen des Geräts; kann der Browser nicht vorlesen, fehlen die Knöpfe.
    *Prüfung mit nachgestellter Sprachausgabe: Reihenfolge (Titel, dann Text), Sprache, Markierung, Pause, Ende; Wort und
    Vers im Urtext. Nicht prüfbar so: Klang und echte Stimmen.*
18. **Spiel heisst Instrument, nicht Belohnung.** Die Bühne hat vier Ecken in der Farbe der Ebene wie ein Sucher; nach jedem
    Wechsel stellen sie sich kurz neu ein. Der Höhenmesser nennt die Ebene als Zahl («5/7»), schmal steht sie in der Leiste
    unten. Dazu der Stand «entdeckt» (Regel 8), der Würfel «Irgendwo eintauchen» und das Blatt «Steuerung» (Knopf `?`) mit
    allen Tasten und Gesten. Kein Ton, keine Vibration. Mit «Bewegung reduzieren» stehen die Ecken still. *Prüfung: Zahl im
    Höhenmesser, Stand, Blatt «Steuerung».*

## Entscheidprotokoll (2026-12-06, selbständig, nicht bestätigt)

| Nr. | Entscheid | Grund | Verworfen |
|---|---|---|---|
| 1 | Eigener Branch `ui-zoom-eintauchen` ab `origin/ui-level-zoom`; Lionels Branch bleibt unberührt; **kein Merge nach `main`**. | Es ist eine Variante zur Auswahl. Der Git-Ablauf in AGENTS.md (selbständig nach `main`) gilt für beauftragte Arbeit an der App, nicht für einen Entwurf neben Lionels. | Auf Lionels Branch weiterarbeiten; nach `main` mergen. |
| 2 | Leitidee «Flughöhe», Seite heisst «Eintauchen». | Andis Wort im Auftrag und das Bild im Namen der App. | Neue Metapher (Bibliothek, Landkarte) als Hauptbild. |
| 3 | Farbe je Ebene in vier Stufen, abgeleitet aus der Palette der Bilder ([BILDSTIL.md](BILDSTIL.md)). **Ersetzt am 2026-12-07 durch Entscheid 27** (die früheren Werte stehen im Commit `b5b6aaece` dieser Datei). | Die Tiefe soll man sehen, und die Oberfläche soll zu den Aquarellen passen. | Farbe je Buchgruppe (zehn Farben, sagt nichts über die Tiefe); einfarbig wie bei Lionel. |
| 4 | Schrift Literata (SIL OFL 1.1), vier Dateien in `app/zoom/fonts/`, liegt bei der Seite. **Seit 2026-12-07 nur noch für Bibeltext und Urtext** (Entscheid 29). | Eine Schrift für Lesetext und Griechisch mit allen Akzenten; auf jedem Gerät gleich; kein fremder Dienst. | Systemschriften wie bisher (je Gerät anders, Griechisch uneinheitlich); Google Fonts (fremder Dienst). |
| 5 | Über dem Titel steht die Ebene darüber und ist der Knopf zum Auftauchen; rechts «3 von 16» mit Zurück und Weiter. Kopf mit Titel und Unterzeile (Umfang, Lesezeit oder Stelle, aus dem Gerüst). **Seit 2026-12-07 eine Zeile ohne Fläche und Rand** (Entscheid 30). | Auftauchen dort, wo die Ebene darüber zu sehen ist. Schmal fehlte sonst die Stelle des Abschnitts. | Auftauchen nur über den Pfad oben. |
| 6 | Höhenmesser: breit links (ab 1100 px), schmal in der Leiste unten; antippen öffnet das Blatt «Wo du bist» mit Namen und der Lage in der ganzen Bibel. Unter der eigenen Ebene zeigt er die **gemerkte Spur** (tiefster Punkt des Wegs) und führt im Flug zurück. | Die Tiefe als eigenes Instrument neben Lionels Streifen (wo in der Bibel). Die Spur macht Auftauchen gefahrlos: der Weg zurück bleibt. | Ziehregler; Höhenmesser statt Pfad (der Pfad bleibt breit als gewohnte Hilfe). |
| 7 | Aufbau schmal nach Regel 4 und 5; Suche als Knopf, der sich über die Leiste öffnet; Tablet hoch zwei Spalten oben und mehr Boxen je Zeile; Kapitel als Kacheln mit Zahl. | Bei Lionel stand schmal alles untereinander: zuerst die lange Beschreibung, die Boxen und der Bibeltext weit unten. | Reiter «Überblick / Darunter». |
| 8 | Gesten nach Regel 6. Die Bühne meldet dem Browser `touch-action: pan-y`; das Vergrössern mit zwei Fingern entfällt dort. Dafür der Knopf «Aa» (Schrift normal, gross, sehr gross; gemerkt). | Zwei Finger sollen eintauchen, nicht die Seite vergrössern. Wer grössere Schrift braucht, darf nichts verlieren. | Gesten nur auf den Boxen (im Lesetext ginge Spreizen auf einen Vers dann nicht). |
| 9 | Flüge nach Regel 7. | Eintauchen soll man erleben; lange Flüge wären ein Flackern. | Jeder Sprung als Flug; kein Flug. |
| 10 | **Verweise im Text führen an ihr Ziel** (Querverweise, Stellen in Befunden, Stationen der Geschichte). Liegt das Ziel unter der Ebene, leuchtet beim Zeigen weiter die Box auf, in der es liegt. | Bei Lionel führten Links links nur eine Ebene tiefer, alles andere wurde Text; Querverweise am Vers waren damit nicht anklickbar. Einem Verweis folgen ist der Kern des Studierens. | Lionels Regel «von links nie an den Boxen vorbei». |
| 11 | Vorschau in den Boxen: eine Zelle je Kind (Testament: je Gruppe eine Zeile mit ihren Büchern; Gruppe: Bücher; Buch: Kapitel; Abschnitt: Verse), kräftig = besucht, mittel = Text vorhanden, leer = noch nicht eingebunden. Kapitel: Punkt «besucht». | Man sieht schon, was darunter liegt und wo es Text gibt; die Spur der eigenen Lektüre entsteht nebenbei. | Zahlen und Prozent in den Boxen; Vorschau als anklickbare Karte (verschachtelte Links). |
| 12 | Einstiege auf der Ebene Bibel: «Weiterlesen» (letzter Abschnitt) und «Irgendwo eintauchen» (zufälliger Abschnitt, zuerst unbesuchte). Auf jeder Ebene eine Frage zum Weiterdenken aus den Daten (`reflection`), «Andere Frage» blättert; im Kapitel aus seinen Abschnitten. «Wo anfangen?» wie bei Lionel (Markus, Jona, Philipper; Auswahl offen). | Neugier wecken mit dem, was schon erarbeitet ist. | Geführte Lernwege, Abrufübungen (gibt es in der App; hier nicht nachgebaut). |
| 13 | Vers: oben der Vers, darunter der Urtext Wort für Wort mit Umschrift und Wiedergabe; ein Wort antippen, im Vers oder im Urtext, hebt hervor, was nach der Wortzuordnung zusammengehört, und zeigt Grundform und Anmerkung. Umschrift des Griechischen wie in der App (Funktion übernommen), Hebräisch aus `wtr`. Getrennte Wiedergaben («trat … auf») werden beide markiert; 62 268 von 62 451 Zuordnungen (99,7 %, alle zwölf Bücher) lassen sich im Vers finden, der Rest steht nur beim Wort. | Der Boden der Flughöhe: jedes Wort bis zum Urtext, ohne Griechisch oder Hebräisch zu können. | Englische Glossen aus den Lexika (nicht übersetzt, darum weggelassen). |
| 14 | Verse im Lesetext sind antippbar wie Boxen, aber Text, den man markieren und kopieren kann; solange Text markiert ist, taucht ein Tippen nicht ein. | Bei Lionel waren Verse Links: auf dem Smartphone liess sich kein Bibeltext markieren. | Nur die Versnummer antippbar. |
| 15 | Kapitel ohne Bibeltext nennen die Bücher, in denen es schon welchen gibt. | Eine leere Ebene soll weiterführen. | – |
| 16 | In «Herkunft» steht bei der eigenen Übersetzung «Arbeitsübersetzung im Entwurf, noch nicht fachlich geprüft» statt «KI-Entwurf». Der Bau prüft, dass der Datensatz `draft` ist und keine fachliche Prüfung nennt. Beim Teil «Kunst» ist der falsche Satz «Die Bilder kommen beim Lesen vom Museum» entfernt (sie liegen bei der Seite). | AGENTS.md: keine Hinweise auf KI oder Modelle in der App; nichts behaupten, was nicht stimmt. | – |
| 17 | `LIZENZEN.md` nachgeführt: Literata, dazu Lionels Bilder des Art Institute of Chicago und die Videoliste von BibleProject, die noch fehlten. | AGENTS.md: jede Fremddatei aufführen. | – |
| 18 | `scripts/build_zoom.py`: `--schnell` baut nur die Seite (Daten vom letzten vollen Lauf); zweite, eigenständige Fassung `build/zoom-artefakt/` für die Vorschau als Claude-Artefakt (Seite ohne Dokumentgerüst, Pakete als Text, Bilder des Bildlexikons in 33 Bündeln, Adressen wie `#MRK-3-20`, Videos nur als Link). Buchpakete fragt die Seite nur noch für Bücher mit Bibeltext an. | Der volle Bau dauert Minuten; an der Vorlage arbeiten braucht Sekunden. Andi arbeitet auch nur vom Smartphone: ohne Vorschau sieht er den Branch nicht. Der Host lässt höchstens 511 Dateien, 16 MB je Datei und nur einfache Adressen zu. | Vorschau über das Artefakt der App (würde es überschreiben). |
| 19 | Prüfung `scripts/test_zoom.cjs` (damals 60 Prüfungen, seit 2026-12-07 sind es 111; beide Fassungen). Nicht im Workflow `deploy.yml`, weil dieser die Seite gar nicht baut. | Bedienung soll sich maschinell prüfen lassen. | – |
| 20 | Kein Eintrag im `CHANGELOG.md` und keine Versionsnummer, solange der Branch nicht nach `main` geht. | Versionsnummern laufen auf `main`; ein Eintrag hier gäbe beim Zusammenführen einen Konflikt. | – |
| 21 | Hell und dunkel folgen dem System; ein Rahmen um die Seite kann die Wahl mit `data-theme` setzen. Kein eigener Schalter. | Wie bei Lionel; der Host der Vorschau setzt die Wahl selbst. | Schalter in der Seite. |
| 22 | Bewusst nicht gebaut: Ton und Vibration, Punkte und Serien, Züritüütsch (die Seite lädt wie bei Lionel nur Hochdeutsch), Volltextsuche, Lernmodus. | Auftrag war die Bedienung und das Aussehen; diese Teile gibt es in der App oder sie brauchen eigene Entscheide. | – |
| 23 | Durchsicht aller Ebenen als Bildschirmfotos vor der Vorschau; was auffiel, als Regel 11 bis 14 gefasst statt einzeln geflickt: Titelgrösse nach Länge (der längste Abschnittstitel hat 89 Zeichen und füllte schmal sechs Zeilen), Satz vor Vorschau in den Boxen (bei fünf Boxen in 1440 × 900 stand nur der Name), leeres Stichwortband weg (625 Strukturbilder trugen unten einen leeren Streifen, 617 mit einer Kachel und 8 mit mehreren; dort rücken die Reihen nach). | AGENTS.md: allgemeine Regeln statt Einzelkorrekturen. | Den Abschnittstitel der Bergpredigt kürzen (Inhalt, nicht Darstellung). |
| 24 | Themen breit gleichmässig auf zwei Zeilen (`text-wrap: balance`, Abstand als Wortabstand); der Pfad läuft am Anfang weich aus, wenn er nicht ganz Platz hat. | Sieben Themen brachen so um, dass «Fragen» allein stand; der Pfad war links hart abgeschnitten. | Breit eine Zeile zum Schieben (Themen ausserhalb wären mit der Maus kaum zu finden). |
| 25 | Adressen nach Regel 13: Die dritte Zahl meint zuerst den Abschnittsanfang (Lionels Schreibweise bleibt), sonst den Vers. | Von Hand geschriebene oder geteilte Adressen wie `#MRK-4-35` landeten still im Kapitel. | Fehlerseite. |
| 26 | Kunst nach Regel 14: eine Überschrift je Teil des Texts (in Lukas 2 stand «Die Geburt Jesu» dreimal untereinander), Legende in drei Zeilen (Zuschreibung, Werktitel als Link zum Museum, Datierung), «c.» einheitlich als «um». Die englischen Werktitel und Zuschreibungen des Museums bleiben unübersetzt. | Lesbarkeit; AGENTS.md: vorhandene Metadaten nicht stillschweigend umschreiben. | Zuschreibungen übersetzen («After», «Circle of», «Master of the …»: nicht mechanisch möglich). |

## Entscheidprotokoll (2026-12-07, nach Andis Rückmeldung; selbständig, nicht bestätigt)

| Nr. | Entscheid | Grund | Verworfen |
|---|---|---|---|
| 27 | Farbe nach Regel 1: eine Akzentfarbe je Ebene, eigens gerechnet (Werte unten), nur an Zeichen. Der Titel bleibt in Tusche; die Farbe steht als Punkt mit dem Namen der Ebene direkt darunter und an den Ecken rings um die Bühne. | Andi: Bildvorgaben nicht für die Farbe der App; je Ebene eine Primärfarbe «bei was rings herum oder die titel farbe», «dezent, freundliche, moderne farb pallette». Farbige Flächen und die gedeckten Töne der Bilder machten die Seite schwer. | Titel in der Farbe der Ebene (lange Abschnittstitel in Violett, Grün oder Rosa wären laut statt dezent, und was hell genug wirkt, ist als Schrift schwach lesbar; steht unten als offene Frage); farbige Flächen wie in der ersten Fassung; ganz ohne Farbe je Ebene. |
| 28 | Flächen, Tusche und Radien der App übernommen (Regel 15), statt eigener Papier- und Tuschetöne. | Andi: «kombination aus dem minimalistischen existierendem design»; wer von der App kommt, soll dieselbe Ruhe finden. | Eigene warme Papierfarbe; Karten mit Rand und Schatten. |
| 29 | Schrift nach Regel 3: Titel, Erklärungen und Bedienung in der Systemschrift wie in der App, Literata nur für Bibeltext und Urtext. | Schlicht und wie die App; eine Serifenschrift in grossen Titeln trug viel zum fremden Aussehen bei. Für den Bibeltext bleibt Literata, weil sie das Griechische mit allen Akzenten trägt und auf jedem Gerät gleich aussieht. | Auch der Bibeltext in der Schrift der App (Georgia): je Gerät anders, Griechisch uneinheitlich. Die Frage nach Literata bleibt offen (unten, Punkt 2). |
| 30 | Linien nach Regel 15: Die Flächen und Ränder von Ring, Rahmen und Kopf sind weg, ebenso die Linie unter der Leiste, unter den Themen und zwischen Abschnitten, Listenzeilen und aufklappbaren Teilen. Boxen sind neutrale Flächen ohne Rand. | Andi: «es hat zu viele "linien"». Jede Linie, die nichts bedeutet, lenkt vom Text ab. | Linien nur blasser machen (bleibt unruhig). |
| 31 | Seitliches Wackeln nach Regel 10. Gefunden und behoben sind vier Ursachen: (a) breit stand die linke Spalte auf jeder Ebene 4 px über (Einzug grösser als ihr Rand); (b) schmal standen die Themen auf einigen Ebenen 13 px über; (c) schmal war das Suchfeld 12 px breiter als sein Knopf, dadurch war die ganze Seite auf jeder Ebene 2 px breiter als das Fenster; (d) beim Spreizen wuchs die Box unter den Fingern über den Rand, die Seite war eine halbe Sekunde lang bis 5 px breiter. Jetzt lässt sich die Spalte seitlich nicht schieben, die Themen rücken zusammen oder lassen sich deutlich schieben (Regel 12), das Suchfeld ist so breit wie sein Knopf, und schmal schneidet die Bühne ab, was über den Rand wächst. Durchsicht von 305 Adressen (Bibel, Testamente, Gruppen, alle Bücher, die Kapitel der Bücher mit Bibeltext, alle Abschnitte und je ein Vers) in zwölf Breiten von 320 bis 1680 px: kein Befund. | Andi: Spalten «horizontal scrollbar für wenige pixel, was irritiert». Als Regel mit Prüfung, damit es nicht an anderer Stelle wiederkommt. | Nur die gemeldete Spalte flicken. |
| 31a | Die Prüfung misst die Breite der Seite am Dokument, nicht am Fenster, und schmal in jedem Bild. | (c) und (d) waren der bisherigen Prüfung entgangen: mit nachgestelltem Smartphone wächst die gemeldete Fensterbreite mit dem Inhalt mit, und gemessen wurde nur im Ruhezustand. | – |
| 32 | «Lesen» als eigene Ansicht nach Regel 16, mit Schalter in der Leiste oben: breit «Entdecken | Lesen», schmal ein Knopf, der die andere Ansicht nennt. Gezeigt wird das ganze Buch als ein Lauftext. | Andi: «der lese fluss muss ohne ablenkung möglich sein … egal auf welcher flugebene, muss ich den rest ausblenden können». Ein Buch am Stück liest sich ohne Bruch am Kapitelende; das ist auch das klassische Lesen der App ([LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md)). | Nur die Boxen ausblenden (den Griff dafür gibt es schon, er wirkt erst ab Abschnitt); «Lesen» erst ab Abschnitt (Andi: jede Flugebene); Kapitel für Kapitel blättern; ein Link in die App (man verlöre die Stelle im Zoom). |
| 33 | Anfang und Rückkehr nach Regel 16: gelesen wird, wo man ist; zurück geht es auf dieselbe Flughöhe an die gelesene Stelle. Über dem Buch beginnt das Lesen an der zuletzt gelesenen Stelle. | Der Wechsel soll kein Ortswechsel sein, und was man gelesen hat, soll danach vor einem liegen. | Immer am Anfang des Buchs beginnen; immer genau zum Ausgangspunkt zurück (die gelesene Stelle ginge verloren); nach dem Lesen immer im Abschnitt landen (man verlöre die Flughöhe). |
| 34 | Im «Lesen» bleibt oben eine Leiste mit Ort, Schalter, ▷, «Aa» und breit der Suche; sie weicht beim Scrollen nach unten. Die Ecken der Bühne, Höhenmesser, Streifen, Pfad, Würfel und die Leiste unten sind ausgeblendet. | Der Weg zurück muss sichtbar bleiben; beim Lesen selbst steht nur Text da. | Leiste ganz weg (kein sichtbarer Weg zurück); schwebender Knopf über dem Text. |
| 35 | Die Adresse folgt beim Lesen dem Kapitel; die Ansicht «Lesen» selbst steht nicht in der Adresse und bleibt, bis der Tab geschlossen wird. Für ein Neuladen merkt sich der Tab den Vers oben im Bild, seine Höhe und ob die Leiste ausgeblendet war; derselbe Anker hält die Stelle, wenn die Schrift grösser wird oder das Gerät gedreht wird. | Der Host der Vorschau reicht nur einfache Adressen durch. Smartphones laden Tabs im Hintergrund oft neu: wer zurückkommt, soll denselben Text vor sich haben und nicht den Anfang des Kapitels. Ein ganzes Buch ist eine lange Seite: 12 % grössere Schrift verschöbe die Stelle sonst um mehrere Bildschirme, und nicht jeder Browser hält sie von sich aus. Ein geteilter Link zeigt das Kapitel in «Entdecken». | «Lesen» dauerhaft merken (steht unten als offene Frage); die Stelle auf den Vers genau in die Adresse schreiben (sie änderte sich bei jedem Scrollen). |
| 36 | Vorlesen und Anhören nach Regel 17, aus der App übernommen (Sprachausgabe des Browsers; Sprechabschnitte an Satzenden, Stellen und Buchnamen ausgesprochen, «JHWH» nach der Einstellung der App). Neu ist nur, was auf welcher Ebene gelesen wird. | Andi: «die vorlese funktionen sind aktuell verschwunden, bitte mit einfügen». Dieselbe Funktion wie in der App, damit sie gleich klingt und gleich bedient wird. | Tondateien (gibt es nicht); eigene Einstellungen für Stimme und Tempo in dieser Seite (die App hat sie; hier nur das Tempo im Spieler). |
| 37 | Spiel nach Regel 18: Ecken der Bühne als Sucher, Zahl der Ebene im Höhenmesser, Stand «entdeckt», Blatt «Steuerung». Regel 8 ist dafür angepasst: früher «keine Zähler», jetzt ein Stand ohne Belohnung. | Andi: «etwas gaming experience». Das Bild der Flughöhe trägt Instrumente wie in einem Spiel schon in sich; der Stand zeigt, was noch offen ist, und lädt ein. | Punkte, Serien, Abzeichen, Ton, Vibration, Feier bei «alles entdeckt» (lenkt vom Text ab und widerspricht dem ruhigen Lesen); eine Minikarte neben dem Streifen (doppelt). |
| 38 | Der Knopf `?` und die Tasten stehen nur breit; schmal stehen die Gesten im Blatt «Wo du bist» und im einmaligen Hinweis nach dem ersten Eintauchen. Breit steht das Blatt in der Mitte, schmal kommt es von unten. Der Höhenmesser ist so breit wie sein längster Name in betonter Schrift («Testament» ragte 5 px über). | Tasten gibt es am Smartphone nicht; die Leiste oben bleibt schmal frei für «Lesen», «Aa» und die Suche. | `?` auch schmal (drei Knöpfe und die Suche hätten keinen Platz). |
| 39 | Ein Wechsel ins «Lesen» mitten in einem Flug beendet den Flug am Ziel. | Sonst läse man an einer Zwischenebene und stünde danach dort (gefunden in der Prüfung). | Den Schalter während des Flugs sperren. |
| 40 | Der Bau prüft den Kontrast der Akzentfarben (mindestens 3:1 gegen Grund, Papier und Fläche, hell und dunkel); die hellen Werte sind danach eine Spur dunkler gerechnet als im ersten Wurf. | Zeichen müssen auch auf den Boxen erkennbar sein; eine Regel ohne Prüfung hält nicht. | – |
| 41 | Im «Lesen» gilt als besucht, was oben im Bild stand; «Weiterlesen» auf der Ebene Bibel führt danach an diese Stelle. | Lesen soll Spuren hinterlassen wie Entdecken, sonst bliebe der Stand stehen, obwohl man liest. | Nur als besucht zählen, was man in «Entdecken» öffnet. |
| 42 | Boxen schmaler als 190 px zeigen nur ihren Namen (Regel 11). | In drei schmalen Spalten stand vom Satz der Vorschau nur «Johannes…». | – |
| 43 | Prüfung erweitert auf 111 Prüfungen je Fassung: schlicht (neutrale Flächen, höchstens ein Rand), kein Wackeln und nichts über dem Rand, Stand, Lesen auf jeder Ebene, Vorlesen und Anhören mit nachgestellter Sprachausgabe (eine deutsche und eine griechische Stimme; gemerkt wird, was gesprochen würde). | Die neuen Regeln sollen sich maschinell prüfen lassen. | Sprachausgabe gar nicht prüfen. |
| 44 | Diese Datei ist als Ganzes nachgeführt; ersetzte Entscheide (3, 4, 5, 19) sind in der ersten Tabelle vermerkt, nicht gelöscht. | Frühere Positionen sollen nachvollziehbar bleiben. | – |

### Farben

Grund, Papier, Fläche, Tusche (aus der App):

| | hell | dunkel |
|---|---|---|
| Grund | `#F7F7F6` | `#171717` |
| Papier | `#FFFFFF` | `#1F1F1F` |
| Fläche, Fläche betont | `#ECECEA` `#E1E1DE` | `#262626` `#303030` |
| Tusche, Tusche leise | `#1F1F1F` `#6B6B6B` | `#ECECEC` `#A3A3A3` |

Akzent je Ebene:

| Ebene | hell | dunkel |
|---|---|---|
| Bibel | `#9C69FC` | `#C4AFFF` |
| Testament | `#587EFF` | `#A2BCFF` |
| Buchgruppe | `#008FD2` | `#76C7FF` |
| Buch | `#0A95A5` | `#0FD5EA` |
| Kapitel | `#00997A` | `#3EDAB4` |
| Abschnitt | `#049D32` | `#80D586` |
| Vers | `#F04581` | `#FE9DB4` |

Gerechnet in OKLCH mit den Farbtönen 296, 268, 240, 208, 172, 146 und 4. Hell: so kräftig, wie der Farbton es hergibt
(Buntheit bis 0,21), und so dunkel, dass jede Farbe gegen die Fläche 3:1 erreicht (gegen den Grund 3,3:1); damit ist keine
Ebene lauter als die andere. Dunkel: Helligkeit 0,80, Buntheit 0,14 (gegen den Grund über 9:1).

## Was von Lionels Prototyp bleibt und was sich geändert hat

Geblieben: die sieben Ebenen und ihre Adressen, die zwei Spalten breit, das Einpassen der Boxen ohne Scrollen (`fit`), der
Zoom-Übergang (View Transitions), der Streifen der ganzen Bibel, der Griff zum Ausblenden der Boxen, die Themen mit
Bild, Zusammenfassung, Kernanalyse, Hintergrund, Zeit, Karte, Kunst, Video, Deutungen, Fragen, Querverweisen, die Suche und
alle seine Daten (`videos.json`, `orte.json`, `kunst.json`).

Geändert: Aussehen (schlicht nach der App, eine Akzentfarbe je Ebene, Entscheide 27 bis 30); Zeile zum Auftauchen;
Höhenmesser; Aufbau schmal; Gesten; Verweise (Entscheid 10); Verse als Text (Entscheid 14); Vers Wort für Wort (Entscheid
13); der Hinweis in «Herkunft» (Entscheid 16); Pakete nur für Bücher mit Text; Titelgrösse, Boxen, Stichwortband, Themen,
Pfad, Adressen und Kunst nach den Regeln 11 bis 14 (Entscheide 23 bis 26); neu die Ansicht «Lesen» (Entscheide 32 bis 35),
Vorlesen und Anhören (Entscheid 36) und der Stand «entdeckt» (Entscheid 37).

Einordnung nach [LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md): Der Prototyp hat kein Versblatt und kein Blatt «Vertiefen».
Was dort im Versblatt steht (Urtext Wort für Wort, Übersetzungsentscheide, Lesarten, Querverweise), steht hier auf der Ebene
Vers; was unter «Vertiefen» steht, in den Themen der Ebene. Das klassische Lesen nur mit Text ist die Ansicht «Lesen».
Ausgabenvergleich, Handschriften und «Stand dieser Stelle» fehlen. Sollte diese Oberfläche in die App übergehen, sind die
Regeln dort nachzuführen.

## Bauen, ansehen, prüfen

```
python3 scripts/build_zoom.py            # baut zuerst die App (erster Lauf rund 25 Minuten, danach unter einer Minute)
python3 scripts/build_zoom.py --schnell  # nur die Seite, Daten vom letzten vollen Lauf
python3 -m http.server -d build/bible 8765    # http://localhost:8765/zoom.html
node scripts/test_zoom.cjs                    # Fassung neben der App
ZOOM_FASSUNG=artefakt node scripts/test_zoom.cjs   # eigenständige Fassung
```

Vorschau zum Antippen (eigenständige Fassung als Claude-Artefakt, veröffentlicht am 2026-12-06, mit der zweiten Fassung neu
veröffentlicht am 2026-12-07): <https://claude.ai/artifact/RufCPP3J4RgQdeXpYkqcWE>. Sie gehört Andi und ist privat, bis er
sie über «Teilen» freigibt; das Artefakt der App (Version 133) ist davon unberührt. Neu veröffentlichen: Hat sich nur die
Vorlage geändert, genügt `build/zoom-artefakt/index.html` (die übrigen Dateien bleiben). Haben sich Daten geändert:
`index.html` mit `b/`, `l/de/`, `fonts/` und `f/*.gz.txt` in einem Schritt (63 Dateien, 57 MB), `kunst/` in einem zweiten
(133 Dateien), weil ein Schritt höchstens 64 MB fasst. Aus einer anderen Sitzung mit der Adresse des Artefakts, sonst
entsteht ein neues. `f/index.json` ist nur das Verzeichnis für den Bau und wird nicht veröffentlicht.

## Grenzen

- Geprüft in Chromium mit nachgestellten Berührungen. Als Bildschirmfotos angesehen: 1440 × 900 hell und dunkel, 1024 × 768
  dunkel, 820 × 1180 hell, 390 × 844 hell und dunkel, dazu «Lesen», Spieler, die Blätter «Wo du bist» und «Steuerung».
  Seitliches Überlaufen, Wackeln und Abgeschnittenes: 305 Adressen aller Ebenen in zwölf Breiten von 320 bis 1680 px, im
  Ruhezustand, dazu «Lesen» mit sechs Adressen in denselben Breiten; während Gesten nur in 390 × 844. **Nicht geprüft:**
  echte Geräte, iOS Safari, Android, Firefox, Bildschirmleser, langsame Netze. Die Gesten für Safari (eigene
  `gesture`-Ereignisse) sind nach der Dokumentation geschrieben, nicht ausprobiert.
- **Vorlesen ist nur mit nachgestellter Sprachausgabe geprüft:** was in welcher Reihenfolge und Sprache gesprochen würde.
  Nicht geprüft sind echte Stimmen, der Klang, das Mitlaufen der Markierung innerhalb langer Sprechabschnitte (dafür meldet
  nur eine echte Stimme Wortgrenzen), iOS (dort muss die Sprachausgabe in der Berührung starten; so ist es aus der App
  übernommen) und ob der Host der Vorschau die Sprachausgabe zulässt. Welche Stimmen es gibt, bestimmt das Gerät.
- Der Zoom-Übergang braucht View Transitions (Chrome, Edge, Safari ab 18); sonst wechselt die Ebene ohne Bewegung.
- Das Übersichtspaket der App ist gross (rund 7 MB); auf dem Smartphone kommen Bilder der oberen Ebenen deshalb verzögert.
- «Lesen» zeigt ein Buch am Stück; ein langes Buch ist eine lange Seite (Markus: 678 Verse). Wie sich das bei den grössten
  Büchern auf alten Geräten anfühlt, ist nicht geprüft; zurzeit haben zwölf Bücher Bibeltext.
- In der Vorschau als Artefakt gibt es keine eingebetteten Videos (nur Links); sonst ist sie gleich. Geprüft ist sie in einem
  nachgebauten Gerüst (`ZOOM_FASSUNG=artefakt`), nicht in der Ansicht von Claude selbst. Weil offen ist, ob der Host
  Schriftdateien neben der Seite lädt, steckt die Schrift dort zusätzlich in der Seite (zweite Quelle; mit gesperrten
  Dateien ausprobiert, die Seite bleibt in Literata). Die Einstellungen der App (Stimme, Tempo, Gottesname) erreicht die
  Vorschau nicht, weil sie unter einer anderen Adresse liegt; dort gelten die Vorgaben.
- Keine Prüfung mit Leserinnen und Lesern. Ob die Farben als Ebenen gelesen werden, ob die Gesten und der Schalter «Lesen»
  gefunden werden und ob der Stand «entdeckt» einlädt oder stört, ist offen.
- Inhalte sind dieselben wie in der App und dort als Entwurf gekennzeichnet; diese Seite zeigt den Prüfstand der Inhalte
  nicht (kein «Wie das entstanden ist»).

## Offen für Andi und Lionel

1. Welche Fassung weitergeht (Lionels, diese, eine Mischung) und ob der Zoom die App ergänzt oder einmal ablöst.
2. Literata (OFL) als neue Lizenzart im Repo: bestätigen (jetzt nur noch für Bibeltext und Urtext) oder zurück zu
   Systemschriften.
3. Entscheid 10 (Verweise führen ans Ziel) weicht von Lionels Absicht ab.
4. «Wo anfangen?»: Auswahl der drei Bücher (bei Lionel schon als offen vermerkt).
5. Züritüütsch im Zoom; Versblatt-Inhalte, die noch fehlen.
6. Seite beim Veröffentlichen mitbauen (`deploy.yml`) und die Prüfung dort aufnehmen.
7. Ausprobieren auf echten Geräten, besonders das Vorlesen.
8. Farbe: Reicht die Akzentfarbe an Zeichen, oder soll auch der Titel die Farbe der Ebene tragen (Entscheid 27)?
9. Soll «Lesen» über den Tab hinaus gemerkt bleiben, für Leute, die nur lesen wollen (Entscheid 35)?
10. Der Stand «entdeckt»: behalten, leiser machen oder weglassen (Entscheid 37)?
