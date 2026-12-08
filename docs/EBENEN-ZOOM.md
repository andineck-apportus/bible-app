# Ebenen-Zoom «Eintauchen»: von der Flughöhe bis zum Wort

Stand 2026-12-08 (vierte Fassung, nach Andis Rückmeldung zur dritten Vorschau). Branch `ui-zoom-eintauchen`, aufgebaut auf Lionel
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

Antworten von Andi Neck am 2026-12-07 auf drei offene Fragen zur zweiten Vorschau (wörtlich):

- «1. Soll auch der Titel die Farbe der Ebene tragen? -> ja»
- «2. Soll «Lesen» über den Tab hinaus gemerkt bleiben? -> ja»
- «3. Soll der Stand «entdeckt» bleiben, leiser werden oder weg? -> bin nicht sicher was du mit entdeckt meinst, aber der zwei
  spalten teil auf der linken seite hat noch zu viele informationen / texte, hier wäre ein weiterer vorschlag sehr begrüsst»

Daraus folgt für die dritte Fassung: Der Titel trägt die Farbe der Ebene (Regel 1). Das Gerät merkt sich «Lesen» und die
Stelle (Regel 16). Der Stand heisst «besucht» und steht erst da, wenn es etwas zu zählen gibt (Regeln 2 und 8). Die linke
Spalte zeigt von sich aus nur noch ein Bild und einen Satz; alles Weitere steht unter «Vertiefen» am Titel, wie in der App
(neue Regel 19; Regeln 4, 10, 12, 15 und 18 angepasst; Entscheide 45 bis 60).

Rückmeldung von Andi Neck am 2026-12-07 (abends) zur dritten Vorschau (wörtlich, in ihrer Reihenfolge):

- «Lionel hat ja auch schon das Bible Project mit integriert. Bitte prüft nochmals, wie die Lizenzbedingungen sind, weil wenn
  wir dies machen dürfen, mit natürlich irgendwo auch Attributierung, dass das von Bible Project ist, das möchten wir auf jeden
  Fall, dann würde ich gerne weniger Bilder selber generieren und das von Bible Project übernehmen. Wir haben ja bei Bible
  Project die Bibel grundsätzlich gut zusammengefasst, dann die Testamente, alt und neu, und dann, so wie ich das sehe, jedes
  einzelne Buch, und das auf Deutsch und auf Englisch, einmal als Video und einmal als Poster. Bitte bezieh dich auf den
  jeweiligen Ebenen oder binde das von Bible Project ein.»
- «Bei den Buchgruppen erzeuge bitte selber Bilder nach unserem Muster, wie wir es bereits gemacht haben. Du kannst dich sonst
  auch gerne von Bible Project inspirieren lassen und etwas in diesem Stil generieren lassen.»
- «Und auf Abschnittebene, dort denke ich, würde ich grundsätzlich auf diese gemalten Bilder komplett verzichten. Was ich
  allerdings einmal mehr noch spannend fände, ist zur Unterstützung das ganze Einprägen von dem Gelesenen, dass man mehr mit
  strukturellen Inhalten arbeitet. Die strukturellen Inhalte müssen dann auch nicht viel Bilder enthalten, sondern können gut
  als Vektorgrafiken mit Text umgesetzt werden, so dass es auch super einfach ist, das Ganze zu übersetzen. Der Fokus ist
  wirklich, sich das Gelesene einzuprägen auf einer höheren Ebene mit wenig Worten, mit den prägnanten Worten, die genau diesen
  Abschnitt ausmachen und das eben visuell so angeordnet, dass es optimal zum Inhalt passt. Strukturanalysen haben wir ja
  bereits gemacht.»
- «Dann bin ich froh, wenn du auch nochmals auf den unterschiedlichen Ebenen schaust, dass die Lesbarkeit durchgängig gegeben
  ist. Das heißt, wenn ich beispielsweise auf Kapitelebene bin, dann möchte ich gerne vom einen Kapitel ins nächste gehen und
  weiterlesen. Das heißt, ich brauche Navigationsmöglichkeiten oder Scrollen, so wie das früher einmal war. Und auch vom Reader
  her soll es dann weitergehen, wenn ich mir was vorlesen lasse. Das soll auch auf allen Ebenen möglich sein.»
- «Zu guter Letzt bitte nochmals auf den einzelnen Ebenen schauen, dass wir das Ganze grafisch gut eingebettet haben.
  Beispielsweise dürfen diese Bilder vom Bible Project nicht zu klein sein und müssen natürlich auf den ganzen Bildschirm
  vergrößert werden können. So dass wir mit dem Platz gut umgehen.»
- «Was mir noch aufgefallen ist, bei den einzelnen Abschnitten hast du jeweils immer nur einen aufgezählt oder aufgelistet.
  Obwohl es mehrere Abschnitte gibt. Dies bitte gleich mitkorrigieren.»
- «Bitte zieh durch und protokolliere deine Entscheidungen.»

Daraus folgt für die vierte Fassung (Regeln 20 bis 24 neu; 13, 15, 17 und 19 angepasst; Entscheide 61 bis 84):

- Die Ebene «Abschnitt» sind jetzt die 549 Abschnitte der Kernanalyse; vorher stand dort die grössere Einheit (meist das ganze
  Kapitel), darum war je Kapitel nur einer aufgelistet (Regel 20).
- Das Kapitel ist eine Leseebene: der ganze Bibeltext mit den Titeln seiner Abschnitte, am Ende «Weiter» ins nächste Kapitel.
  Vorlesen läuft auf jeder Ebene von selbst weiter (Regeln 20 und 17).
- Der Abschnitt hat kein gemaltes Bild mehr, sondern ein Merkbild aus seiner Strukturanalyse: echter Text in einer Form, die
  zum Aufbau passt (Regel 21).
- Testament und Buch zeigen Video und Poster von BibleProject, eingebettet bzw. vom Server von BibleProject, mit Hinweis
  (Regel 22; Lizenz unten). Die Buchgruppe zeigt eine Bildtafel aus den Bildern ihrer Bücher (Regel 23); **neu gemalte
  Gruppenbilder gibt es noch nicht** (Grenzen).
- Bild, Merkbild und Poster lassen sich über das ganze Fenster ansehen (Regel 24).

Alle Entscheide unten hat Claude selbständig getroffen. Sie sind von Andi **nicht bestätigt** und gelten nur für diesen
Branch; bestätigt sind die drei Antworten vom 2026-12-07.

## Leitidee: Flughöhe

Der Name der App trägt das Bild schon: Atmosphäre mit Schichten, vom Überblick aus der Höhe bis zum Boden, dem Urtext
([ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md), Name, 2026-10-20). Die Seite macht daraus ihre Ordnung:

- Die sieben Ebenen sind sieben Flughöhen. Eintauchen führt eine Ebene tiefer, auftauchen eine höher, seitwärts geht es zum
  Nachbarn auf derselben Höhe.
- Die Seite ist schlicht wie die App: dieselben neutralen Flächen, dieselbe Tusche, fast keine Linien. Jede Flughöhe hat
  genau eine Farbe; sie steht im Titel und an Zeichen (Ecken der Bühne, Höhenmesser, Punkt vor dem Namen der Ebene).
- Jede Ebene stellt sich mit einem Bild und einem Satz vor (Steckbrief). Wer mehr will, tippt «Vertiefen» am Titel an, wie
  in der App.
- Auf jeder Höhe sieht man drei Schichten zugleich, von oben nach unten: die Zeile zum Auftauchen mit dem Namen der Ebene
  darüber, den Kopf der Ebene, in der man ist, und die Boxen der Ebene darunter.
- Zwei Instrumente zeigen den Ort: der Höhenmesser (wie tief, mit der Zahl der Ebene) und der Streifen der ganzen Bibel (wo,
  von 1. Mose bis Offenbarung; von Lionel).
- Zwei Ansichten: «Entdecken» zeigt alles, «Lesen» nur den Bibeltext. Der Schalter gilt auf jeder Flughöhe.
- Das Spielerische kommt von den Instrumenten (Sucher, Höhenmesser, Stand «besucht», Würfel), nicht von Belohnungen.

## Regeln der Oberfläche

Allgemeine Regeln, nicht Einzelfälle ([AGENTS.md](../AGENTS.md), Entscheid 2026-11-21). Wo es geht, prüft sie
`scripts/test_zoom.cjs` im Browser oder `scripts/build_zoom.py` beim Bau.

1. **Eine Farbe je Ebene: im Titel und an Zeichen.** Jede Ebene hat genau eine Farbe, von Violett (Bibel) über Blau und
   Grün bis Rosa (Vers). Der Titel der Ebene trägt sie in einem eigenen Textton: derselbe Farbton, hell so tief gerechnet,
   dass er als Schrift gegen Grund und Papier mindestens 4,5:1 hat. An Zeichen steht der Akzent: an den Ecken der Bühne, im
   Höhenmesser, als Punkt vor dem Namen der Ebene, als Strich unter dem gewählten Reiter und unter einem Verweis, auf den
   man zeigt, und als Markierung des gewählten Worts im Vers; der Pfeil zum Auftauchen trägt die Farbe der Ebene darüber,
   die Marken für Besuchtes die der Ebene darunter. Nie an Flächen der Seite und, ausser im Titel, nie an Schrift. Die Farben sind eigens gerechnet und kommen nicht aus der Palette der Bilder; Bilder und Strukturbilder behalten
   ihre eigenen Farben. Gegen Grund, Papier und Fläche hat jeder Akzent mindestens 3:1, hell und dunkel. Im «Lesen» gibt es
   keine Farbe der Ebene. *Prüfung: `--s` und die Farbe des Titels wechseln beim Eintauchen, der Titel hat mindestens
   4,5:1; Flächen sind neutral; der Bau prüft beide Kontraste.*
2. **Farbe nie allein.** Jede Ebene ist auch benannt (Höhenmesser mit Namen und Zahl, Name der Ebene unter dem Titel,
   Zählzeile über den Boxen). Blass heisst «Bibeltext noch nicht eingebunden» und steht als Satz über den Boxen. Besuchtes
   steht zusätzlich als Stand («3 von 16 besucht») und im Hinweis der Box («schon besucht»).
3. **Bibeltext und Urtext in Literata, alles andere in der Systemschrift** (Titel, Erklärungen, Bedienung; wie in der App).
   So bleibt sichtbar, was Bibeltext ist und was über ihn gesagt wird. Zwischentitel im Bibeltext stehen kursiv und grau,
   Versnummern klein und grau. *Prüfung: Titel in der Systemschrift, Bibeltext in Literata.*
4. **Der Weg nach unten zuerst.** Schmal (Smartphone, Tablet hoch) steht der Steckbrief (Bild und Satz, Regel 19) über den
   Boxen; die Vertiefung ist ein Blatt und schiebt nichts nach unten. Ab Abschnitt steht der Bibeltext zuerst, der
   Steckbrief danach; im Vers steht der Vers vor dem Urtext. *Prüfung: Reihenfolge der Teile.*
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
   Punkt, eine kräftigere Zelle), und über den Boxen steht ein Stand («3 von 16 besucht»: so viele der Boxen mit Bibeltext
   hat man schon geöffnet). Er steht erst da, wenn es mindestens eine ist, und zählt nur; sind alle besucht, geschieht
   nichts. Alles lässt sich löschen («Spuren löschen» in den Blättern «Wo du bist» und «Steuerung»). Gemerkt wird nur auf
   dem Gerät (`localStorage`). *Prüfung: kein Stand vor dem ersten Besuch, «1 von n besucht» danach.*
9. **Inhalte nur aus den Daten.** Neu geschrieben ist nur Bedientext (Knöpfe, Hinweise, Unterzeile im Kopf aus dem Gerüst).
   Kein Hinweis auf KI oder Modelle in der Seite. *Prüfung: Text der Ebene Bibel; dazu einmalig von Hand mit der dritten
   Fassung 433 Ansichten (alle 417 Ebenen samt dem ganzen Inhalt ihrer Vertiefung, auch der zugeklappten Zeilen, die Blätter
   «Wo du bist» und «Steuerung», der Spieler, jedes Buch mit Bibeltext im «Lesen», ein Kapitel ohne Bibeltext): kein
   Treffer ausser dem Wort «Modell» an zwei Stellen im fachlichen Sinn (Quellenmodell, Geschichtswerk).*
10. **Nichts läuft seitlich über, nichts wackelt.** Die Seite selbst ist nie breiter als das Fenster, auch nicht für einen
    Augenblick während einer Geste oder eines Übergangs. Seitlich schieben lässt sich nur, was dafür gemacht ist: die
    Stationen der Geschichte und der Pfad. Keine Spalte, kein Streifen und kein Blatt lässt sich um wenige Pixel schieben,
    und nichts steht über den Fensterrand, (breit) über den Rand seiner Spalte oder über den Rand des Blatts hinaus. Hell
    und dunkel sind gleich sorgfältig, «Bewegung reduzieren» schaltet alle Übergänge ab. *Prüfung: Breite der Seite auf fünf
    Ebenen, mit offener Vertiefung und schmal in jedem Bild während aller Gesten; kein schiebbares Element ausser den
    genannten; nichts über dem Rand, breit und schmal.*
11. **Der Platz gehört dem Inhalt.** Titel stehen nach ihrer Länge in drei Grössen (bis 28 Zeichen gross, bis 52 mittel,
    darüber klein): Buch, Kapitel und Vers sind kurz, Abschnittstitel oft eine ganze Zeile. In den Boxen geht der Satz der
    Vorschau vor: die Zellen der übernächsten Ebene kommen erst dazu, wenn auch eine Zeile des Satzes Platz hat; ist eine Box
    schmaler als 190 px, steht nur ihr Name (ein Satz in Bruchstücken sagt nichts). Ein Strukturbild ohne Stichwort trägt
    kein leeres Band. *Prüfung: Titelgrösse, Höhe des Bilds, Boxen.*
12. **Der Pfad zeigt sein Ende.** Der Pfad oben zeigt immer sein Ende («hier bin ich») und läuft am Anfang weich aus, wenn
    er nicht ganz Platz hat. (Bis zur zweiten Fassung regelte dieser Punkt auch die Themen der Ebene in einer oder zwei
    Zeilen; mit Regel 19 gibt es dafür nur noch zwei Reiter.) *Prüfung: Pfad bei 1024 px.*
13. **Jede Adresse führt irgendwohin.** `#/MRK/4/36` trifft keinen Abschnittsanfang und führt zum Vers; was es nicht gibt,
    führt zur nächsten Ebene darüber, die es gibt. *Prüfung: zwei Adressen.*
14. **Angaben fremder Quellen bleiben, wie die Quelle sie gibt** (Werktitel, Zuschreibung, Datierung des Museums);
    Platzhalter ohne Aussage («Date unknown», «Unknown artist») entfallen. Was zum selben Teil des Texts gehört, steht unter
    einer Überschrift. *Prüfung: Kunst in Lukas 2.*
15. **Schlicht wie die App, kaum Linien.** Grund, Papier, Flächen und Tusche sind die neutralen Töne der App
    (`app/bible/template.html`); die Radien sind klein (Boxen 8 px). Flächen haben keinen Rand, Teile sind durch Abstand
    getrennt, nicht durch Trennlinien; was sich antippen lässt, zeigt es durch eine Fläche oder beim Zeigen. Eine Linie
    steht nur, wo sie etwas bedeutet: der Strich unter dem gewählten Reiter, die Achse des Höhenmessers, die Ecken der Bühne,
    der Rahmen um das, was die Tastatur gerade gewählt hat. Im Merkbild (Regel 21) sind Linien die Zeichnung selbst (Rahmen,
    Ebenen, Gegenüber) und zählen wie in einem Bild nicht mit. *Prüfung: höchstens ein sichtbarer Rand je Ansicht (Bibel, Buch,
    Abschnitt, Vers, Vertiefen offen, schmal), im Lesen keiner; Flächen ohne Farbstich; der Kopf hat keine eigene Fläche.*
16. **Lesen ohne Ablenkung, auf jeder Ebene.** Der Schalter oben («Entdecken | Lesen», Taste `L`) blendet alles aus ausser
    dem Bibeltext: das ganze Buch als ein Lauftext mit Kapiteln, Zwischentiteln und kleinen Versnummern, darüber nur die
    Leiste mit dem Ort (Buch und Kapitel). Die Leiste weicht beim Scrollen nach unten und kommt beim Zurückscrollen wieder;
    mit Berührung blendet Antippen des Texts sie aus und ein.
    - Wo es beginnt: im Buch von vorn, im Kapitel, Abschnitt oder Vers an dieser Stelle; über dem Buch an der zuletzt
      gelesenen Stelle, wenn sie in diesem Teil der Bibel liegt, sonst im ersten Buch mit Bibeltext. Gibt es an der Stelle
      keinen Bibeltext, steht das da, mit den Büchern, in denen es welchen gibt.
    - Unterwegs: `←` und `→` gehen ein Kapitel zurück und weiter, am Ende des Buchs führt «Weiter» ins nächste Buch mit
      Bibeltext. Die Adresse folgt dem Kapitel; was oben im Bild stand, gilt als besucht.
    - Die Stelle geht nicht verloren: Nach einem Neuladen steht derselbe Text wieder da, auf derselben Höhe, und ebenso,
      wenn sich der Umbruch des Buchs ändert (Schrift grösser, Gerät gedreht, Fenster schmaler).
    - Ansicht und Stelle merkt sich das Gerät, nicht der Tab: Wer im «Lesen» aufhört, ist beim nächsten Öffnen wieder im
      «Lesen», auch in einem neuen Tab oder nach dem Schliessen des Browsers. Nennt die Adresse keine Stelle oder dasselbe
      Kapitel, geht es am gemerkten Vers weiter; nennt sie eine andere Stelle, beginnt das Lesen dort. Wer in «Entdecken»
      aufhört, beginnt in «Entdecken». «Spuren löschen» löscht auch die gemerkte Stelle.
    - Zurück (`L`, `Esc` oder «Entdecken»): auf dieselbe Flughöhe wie vorher. Hat man nicht weitergelesen oder liegt die
      Stelle noch in der Ebene, von der man kam, steht man wieder genau dort; sonst auf derselben Höhe an der Stelle, bis zu
      der man gelesen hat (vom Kapitel 4 bis ins Kapitel 5 gelesen: Kapitel 5).
    - Wer mitten in einem Flug wechselt, liest am Ziel des Flugs.

    *Prüfung: im Kapitel (nur Text, richtige Stelle, eine Spalte in Literata), Pfeil rechts, Neuladen, neuer Tab im «Lesen»
    am selben Vers und nach dem Verlassen in «Entdecken», Schrift grösser, Verlassen, mitten im Flug, dazu Bibel, Buch,
    Abschnitt, Vers und ein Kapitel ohne Bibeltext mit Rückkehr an dieselbe Adresse; schmal mit Antippen. Nicht geprüft:
    Drehen des Geräts, Schliessen und Öffnen eines echten Browsers.*
17. **Vorlesen und Anhören gehören dazu.** Neben jedem Titel steht ▷, wo es etwas vorzulesen gibt (Taste `V`): über dem
    Abschnitt Titel und Zusammenfassung der Ebene, im Abschnitt Titel und Bibeltext, im Vers der Vers; im «Lesen» der
    Bibeltext ab der Stelle oben im Bild bis zum Ende des Buchs, Kapitel und Zwischentitel werden angesagt. Der Vers, der
    gerade gelesen wird, ist markiert und bleibt im Bild. Der Spieler unten nennt die Stelle und hat Zurück, Pause, Weiter
    (zum nächsten Zwischentitel), Tempo (0,85 bis 1,3) und Schliessen. **Vorlesen läuft weiter, wie «Weiter»:** Am Ende der
    Ebene folgt die nächste auf derselben Flughöhe (Kapitel nach Kapitel, Abschnitt nach Abschnitt, Vers nach Vers, Buch nach
    Buch, über Buchgrenzen hinweg; im «Lesen» das nächste Buch mit Bibeltext); die Seite geht mit, der Spieler bleibt. Im
    Kapitel wird der Bibeltext des Kapitels gelesen, mit Kapitel und Titeln der Abschnitte. Schluss ist erst, wo nichts mehr
    folgt. Wechselt man selbst die Ebene, endet das Vorlesen. Im Vers
    lässt sich der Urtext anhören, als Ganzes und Wort für Wort (griechisch oder hebräisch; fehlt eine hebräische Stimme,
    liest eine deutsche die Umschrift, und die Seite sagt das). Stimme, Tempo, Aussprache und die Leseweise des Gottesnamens
    übernimmt die Seite aus den Einstellungen der App, wenn es sie auf dem Gerät gibt; eigene Einstellungen hat sie nicht.
    Es spricht die Sprachausgabe des Browsers mit den Stimmen des Geräts; kann der Browser nicht vorlesen, fehlen die Knöpfe.
    *Prüfung mit nachgestellter Sprachausgabe: Reihenfolge (Titel, dann Text), Sprache, Markierung, Pause, Ende; Wort und
    Vers im Urtext; weiter vom Abschnitt in den nächsten und vom Kapitel ins nächste. Nicht prüfbar so: Klang und echte
    Stimmen, und ob ein echtes Gerät die Sprachausgabe nach dem Wechsel ohne neue Berührung weiterlaufen lässt.*
18. **Spiel heisst Instrument, nicht Belohnung.** Die Bühne hat vier Ecken in der Farbe der Ebene wie ein Sucher; nach jedem
    Wechsel stellen sie sich kurz neu ein. Der Höhenmesser nennt die Ebene als Zahl («5/7»), schmal steht sie in der Leiste
    unten. Dazu der Stand «besucht» (Regel 8), der Würfel «Irgendwo eintauchen» und das Blatt «Steuerung» (Knopf `?`) mit
    allen Tasten und Gesten. Kein Ton, keine Vibration. Mit «Bewegung reduzieren» stehen die Ecken still. *Prüfung: Zahl im
    Höhenmesser, Stand, Blatt «Steuerung».*
19. **Ein Bild und ein Satz; alles Weitere unter «Vertiefen».** Die Ebene stellt sich links (schmal: oben) mit ihrem
    Steckbrief vor: höchstens ein Bild und ein Satz, sonst nichts. Welches Bild, hängt seit der vierten Fassung von der
    Ebene ab: Bibel und Kapitel das eigene Bild, Testament und Buch das Video von BibleProject (Regel 22), Buchgruppe die
    Bildtafel (Regel 23), Abschnitt das Merkbild (Regel 21; dort steht der Satz zuerst). Weicht das eigene Bild einem
    anderen, steht es unter Vertiefen › Bilder. Der Satz darf mit einem Zitat enden, das selbst kein Satzzeichen trägt.
    - Der Satz ist die Kernaussage der Ebene aus der Kernanalyse ([VERDICHTUNG.md](VERDICHTUNG.md)); fehlt sie, der Anfang
      der Zusammenfassung in ganzen Sätzen: so viele, wie in rund 200 Zeichen Platz haben, mindestens einer. Nie ein
      abgeschnittener Satz; es zählt nur der erste Absatz bis zum ersten Zeilenwechsel (eine Aufzählung darunter gehört
      nicht dazu).
    - Das Bild lässt dem Satz Platz: Bild und Satz stehen zusammen im Bild, ohne Scrollen (breit in der linken Spalte,
      schmal im ersten Bildschirm über der Leiste). Hat das Bild mehrere Reihen von Bildfeldern, stehen so viele ganze
      Reihen da, wie Platz haben, mindestens die erste; ist schon die zu hoch, steht sie kleiner da (nie unter 180 px).
      Sind nicht alle Bildfelder der Ebene zu sehen, steht unter dem Bild ein Knopf mit ihrer Zahl («Alle 6 Bilder») und
      führt zu Vertiefen › Bilder.
    - Im Vers ist der Steckbrief der Vers selbst; der Urtext Wort für Wort steht rechts (schmal: darunter).
    - Auf der Ebene Bibel stehen unter dem Satz die Einstiege: «Weiterlesen» mit der letzten Stelle, sobald es eine gibt,
      und schmal «Irgendwo eintauchen» (breit steht der Würfel in der Leiste oben).

    Alles Weitere steht unter «Vertiefen», einem Knopf am Titel jeder Ebene, wie in der App
    ([LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md), Entscheid Andi Neck 2026-10-28): zwei Reiter «Verstehen» und
    «Weiterdenken» (ohne Reiter, wenn es nur für einen etwas gibt), darin Zeilen zum Aufklappen.
    - «Verstehen», in dieser Reihenfolge, soweit die Ebene es hat: Zusammenfassung (wenn der Satz sie nicht schon ganz
      zeigt), Was auffällt, Wozu geschrieben, Worum es geht, Gliederung, auf der Ebene Bibel die grosse Geschichte, «Wo
      anfangen?» und Herkunft, dann Umfeld damals, Wie man es verstehen kann (mit Einwänden und offenen Fragen), Zeit,
      Karte, Kunst, Video, Bilder. Im Vers: Übersetzung, Lesarten, Umfeld damals, Querverweise.
    - «Weiterdenken»: eine Frage gross, «Andere Frage» blättert; darunter «Alle Fragen».
    - Breit steht die Vertiefung in der linken Spalte an der Stelle von Bild und Satz (im Vers bleibt der Vers darüber
      stehen); Boxen oder Bibeltext rechts bleiben. Schmal ist sie ein Blatt von unten; die Seite darunter bleibt, wie sie
      ist.
    - Von den Zeilen eines Reiters ist immer nur eine offen, und ihr Titel bleibt im Bild. Die Zusammenfassung steht offen,
      wenn sie kurz ist (bis 400 Zeichen); gibt es nur eine Zeile, steht sie offen. In einer Zeile ist alles eine Stufe
      leiser als ihr Titel (Zwischentitel kleiner, weitere Aufklapper klein und grau).
    - Jede Ebene beginnt mit dem Steckbrief: Vertiefung zu, erster Reiter. Ein zweites Antippen oder `Esc` schliesst; der
      Fokus der Tastatur geht dabei zurück auf den Knopf. Der Griff zum Ausblenden der Boxen (Vollbild) steht nur, solange
      die Vertiefung offen ist.
    - Knopf, Reiter und Zeilen sind mit Berührung mindestens 44 px hoch; Reiter sind echte Reiter (Pfeiltasten).
    - Was auf der Seite zweimal steht (dasselbe Bild im Steckbrief und unter «Bilder»), muss beide Male gezeichnet sein:
      Der Steckbrief weicht breit mit Höhe 0 statt mit `display:none`, weil sich alle Bilder Filter, Muster und Ausschnitte
      über gleiche Kennungen teilen und die erste Fassung im Dokument gilt.

    *Prüfung: Steckbrief auf Bibel, Testament, Buch, Kapitel und Abschnitt (breit) sowie Gruppe, Bibel und Abschnitt
    (schmal): höchstens ein Bild, genau ein Satz, weder Reiter noch Zeilen sichtbar. Der Satz auf allen 304 Ebenen bis zum
    Abschnitt: vorhanden, ein ganzer Satz, höchstens 240 Zeichen. Hohes Bild (1. Mose): ganze Reihen, Satz im Bild, «Alle 6
    Bilder» öffnet «Bilder» mit allen Feldern, gezeichnet wie im Steckbrief (gleicher Ausschnitt verglichen, Verweise der
    Bilder gültig). Vertiefen: öffnen, Reiter, eine Zeile offen, Titel im Bild, Weiterdenken, `Esc`, nächste Ebene beginnt
    zu und mit «Verstehen», Vollbild nur offen; im Vers bleibt der Vers; schmal als Blatt mit Tippflächen, Verweis im Blatt
    führt ans Ziel.*

20. **Durchgehend lesen: jede Ebene mit Bibeltext führt weiter.** Ebene 5 ist der Abschnitt der Kernanalyse (549 in zwölf
    Büchern, zwei bis elf je Einheit). Das Kapitel zeigt rechts seinen ganzen Bibeltext: oben die Abschnitte als Liste (Stelle
    und Titel, alle), darunter der Text, jeder Abschnitt mit seinem Titel; Liste und Titel tauchen in den Abschnitt ein, ein
    Vers in den Vers. Am Ende steht «Weiter: Kapitel n» (über das Buch hinaus: «Weiter: Lukas 1»), im Abschnitt «Weiter» mit
    dem Titel des nächsten. Schmal steht im Kapitel wie im Abschnitt der Bibeltext zuerst und der Steckbrief danach, damit
    es nach «Weiter» oben gleich mit dem Text weitergeht. Wer ein ganzes Buch am Stück scrollen will, nimmt «Lesen»
    (Regel 16). Was an der grösseren Einheit hängt (Befunde, Deutungen, Fragen, Umfeld), steht im Kapitel.
    *Prüfung: Markus 3 mit sechs Abschnitten in Liste und Text, 35 Verse; «Weiter» führt nach Markus 4; Titel taucht ein;
    schmal Text zuerst.*
21. **Der Abschnitt hat ein Merkbild, kein gemaltes Bild.** Das Merkbild zeigt den Aufbau des Abschnitts mit wenigen Worten,
    zum Einprägen: die Glieder der Strukturanalyse (`structure` der Kernanalyse) mit Rolle («Frage», «Wende», «A»), Wortlaut
    und Stelle, angeordnet nach der Bildform, die die Analyse nennt ([STRUKTURKATALOG.md](STRUKTURKATALOG.md)); darüber, was
    die Analyse als Form benennt («drei Fragen, drei Antworten»), darunter die Kernworte der tragenden Momente als Zitate.
    - Formen: Folge an einer Linie (Szenen), Zeitfolge mit der Zeitangabe davor, Kette mit Pfeilen (Gründe), Gegenüber
      nebeneinander (Gegensatz, Waage, Weiche), Ebenen übereinander (Bild und Sache, Ereignis und Schriftwort), Stufen,
      Felder einer Reihe, Linie von Namen (Stammbaum), Gespräch mit Stimmen links und rechts, Rahmen (A … A' umschliessen
      die Mitte), Stränge in Spalten. Was sich nicht eindeutig zuordnen lässt, steht als Folge.
    - Nur was im Datensatz steht: kein Wort ist neu geschrieben, gekürzt oder umgestellt. Glieder mit eigenem Aufbau lassen
      sich aufklappen («8 Teile»). Hervorgehoben ist ein Glied nur, wenn seine Rolle es als Dreh- oder Mittelpunkt benennt
      (Wende, Pointe, Spitze, Mitte, Zentrum, Tiefpunkt, Scharnier).
    - Echter Text statt Bild: wählbar, in jeder Grösse scharf, mit der Schriftgrösse der Seite; für eine Übersetzung genügt
      es, die Texte der Analyse zu übersetzen. Bedientext sind nur «Merkbild», «Kernworte» und «n Teile».
    - Ein Glied zeigt seine Verse im Bibeltext (Zeigen), die Stelle führt zum Vers.
    *Prüfung: Markus 3,22–30 (Glieder, Kernworte, keine Bilddatei, Text wählbar, Verse markiert, gross mit allen Teilen
    offen); alle 549 Abschnitte in drei Breiten: jedes hat ein Merkbild, nichts läuft über, kein Glied ist leer.*
22. **BibleProject: einbetten und nennen, nie kopieren.** Testament und Buch zeigen das Übersichtsvideo von BibleProject –
    Deutsch gross an der Stelle des Bildes (weitere Teile klein darunter; Antippen spielt im grossen Feld, Vollbild über den
    Player) und führen zum Poster. Das Video läuft bei YouTube (ohne Cookies), das englische Poster kommt erst auf Wunsch vom
    Server von BibleProject (mehrere Megabyte), das deutsche gibt es nur als Link auf die Download-Seite von BibleProject –
    Deutsch. Direkt dabei steht: wer Urheber und Eigentümer ist, mit Link auf bibleproject.visiomedia.org und
    bibleproject.com. Im Repo liegen nur Adressen (`app/zoom/videos.json`, `app/zoom/bibleproject.json`). Wo ein Host nichts
    Fremdes einbetten lässt (Vorschau), stehen Links, und das eigene Bild bleibt. Die Ebene Bibel hat die Videos beider
    Testamente unter Vertiefen › Video. *Prüfung: Hinweis und Links beim Inhalt; neben der App Video in Spaltenbreite,
    Poster gross vom Server von BibleProject, Player von youtube-nocookie.com; eigenständig nichts Fremdes eingebettet.*
23. **Die Buchgruppe zeigt die Bilder ihrer Bücher.** Bildtafel: je Buch das erste gemalte Feld seines Bildes mit dem Namen;
    Bücher ohne gemaltes Bild stehen als Namensfeld da. Jedes Feld führt ins Buch. *Prüfung: Evangelien, vier Felder.*
24. **Gross ansehen.** Das eigene Bild, das Merkbild und das Poster haben einen Knopf «Gross ansehen»: über das ganze
    Fenster, mit Schliessen oben rechts und `Esc`. Das Merkbild steht gross mit allen Teilen offen, das Poster zuerst ganz
    im Fenster und nach Antippen in voller Breite zum Schieben. *Prüfung: alle drei breit, Merkbild auch schmal.*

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
| 12 | Einstiege auf der Ebene Bibel: «Weiterlesen» (letzter Abschnitt) und «Irgendwo eintauchen» (zufälliger Abschnitt, zuerst unbesuchte). Auf jeder Ebene eine Frage zum Weiterdenken aus den Daten (`reflection`), «Andere Frage» blättert; im Kapitel aus seinen Abschnitten. «Wo anfangen?» wie bei Lionel (Markus, Jona, Philipper; Auswahl offen). **Seit der dritten Fassung stehen Frage, Geschichte, «Wo anfangen?» und Herkunft unter «Vertiefen» (Entscheid 55).** | Neugier wecken mit dem, was schon erarbeitet ist. | Geführte Lernwege, Abrufübungen (gibt es in der App; hier nicht nachgebaut). |
| 13 | Vers: oben der Vers, darunter der Urtext Wort für Wort mit Umschrift und Wiedergabe; ein Wort antippen, im Vers oder im Urtext, hebt hervor, was nach der Wortzuordnung zusammengehört, und zeigt Grundform und Anmerkung. Umschrift des Griechischen wie in der App (Funktion übernommen), Hebräisch aus `wtr`. Getrennte Wiedergaben («trat … auf») werden beide markiert; 62 268 von 62 451 Zuordnungen (99,7 %, alle zwölf Bücher) lassen sich im Vers finden, der Rest steht nur beim Wort. **Seit der dritten Fassung steht breit links der Vers und rechts der Urtext (Entscheid 54).** | Der Boden der Flughöhe: jedes Wort bis zum Urtext, ohne Griechisch oder Hebräisch zu können. | Englische Glossen aus den Lexika (nicht übersetzt, darum weggelassen). |
| 14 | Verse im Lesetext sind antippbar wie Boxen, aber Text, den man markieren und kopieren kann; solange Text markiert ist, taucht ein Tippen nicht ein. | Bei Lionel waren Verse Links: auf dem Smartphone liess sich kein Bibeltext markieren. | Nur die Versnummer antippbar. |
| 15 | Kapitel ohne Bibeltext nennen die Bücher, in denen es schon welchen gibt. | Eine leere Ebene soll weiterführen. | – |
| 16 | In «Herkunft» steht bei der eigenen Übersetzung «Arbeitsübersetzung im Entwurf, noch nicht fachlich geprüft» statt «KI-Entwurf». Der Bau prüft, dass der Datensatz `draft` ist und keine fachliche Prüfung nennt. Beim Teil «Kunst» ist der falsche Satz «Die Bilder kommen beim Lesen vom Museum» entfernt (sie liegen bei der Seite). | AGENTS.md: keine Hinweise auf KI oder Modelle in der App; nichts behaupten, was nicht stimmt. | – |
| 17 | `LIZENZEN.md` nachgeführt: Literata, dazu Lionels Bilder des Art Institute of Chicago und die Videoliste von BibleProject, die noch fehlten. | AGENTS.md: jede Fremddatei aufführen. | – |
| 18 | `scripts/build_zoom.py`: `--schnell` baut nur die Seite (Daten vom letzten vollen Lauf); zweite, eigenständige Fassung `build/zoom-artefakt/` für die Vorschau als Claude-Artefakt (Seite ohne Dokumentgerüst, Pakete als Text, Bilder des Bildlexikons in 33 Bündeln, Adressen wie `#MRK-3-20`, Videos nur als Link). Buchpakete fragt die Seite nur noch für Bücher mit Bibeltext an. | Der volle Bau dauert Minuten; an der Vorlage arbeiten braucht Sekunden. Andi arbeitet auch nur vom Smartphone: ohne Vorschau sieht er den Branch nicht. Der Host lässt höchstens 511 Dateien, 16 MB je Datei und nur einfache Adressen zu. | Vorschau über das Artefakt der App (würde es überschreiben). |
| 19 | Prüfung `scripts/test_zoom.cjs` (damals 60 Prüfungen, mit der zweiten Fassung 111, mit der dritten 150; beide Fassungen). Nicht im Workflow `deploy.yml`, weil dieser die Seite gar nicht baut. | Bedienung soll sich maschinell prüfen lassen. | – |
| 20 | Kein Eintrag im `CHANGELOG.md` und keine Versionsnummer, solange der Branch nicht nach `main` geht. | Versionsnummern laufen auf `main`; ein Eintrag hier gäbe beim Zusammenführen einen Konflikt. | – |
| 21 | Hell und dunkel folgen dem System; ein Rahmen um die Seite kann die Wahl mit `data-theme` setzen. Kein eigener Schalter. | Wie bei Lionel; der Host der Vorschau setzt die Wahl selbst. | Schalter in der Seite. |
| 22 | Bewusst nicht gebaut: Ton und Vibration, Punkte und Serien, Züritüütsch (die Seite lädt wie bei Lionel nur Hochdeutsch), Volltextsuche, Lernmodus. | Auftrag war die Bedienung und das Aussehen; diese Teile gibt es in der App oder sie brauchen eigene Entscheide. | – |
| 23 | Durchsicht aller Ebenen als Bildschirmfotos vor der Vorschau; was auffiel, als Regel 11 bis 14 gefasst statt einzeln geflickt: Titelgrösse nach Länge (der längste Abschnittstitel hat 89 Zeichen und füllte schmal sechs Zeilen), Satz vor Vorschau in den Boxen (bei fünf Boxen in 1440 × 900 stand nur der Name), leeres Stichwortband weg (625 Strukturbilder trugen unten einen leeren Streifen, 617 mit einer Kachel und 8 mit mehreren; dort rücken die Reihen nach). | AGENTS.md: allgemeine Regeln statt Einzelkorrekturen. | Den Abschnittstitel der Bergpredigt kürzen (Inhalt, nicht Darstellung). |
| 24 | Themen breit gleichmässig auf zwei Zeilen (`text-wrap: balance`, Abstand als Wortabstand); der Pfad läuft am Anfang weich aus, wenn er nicht ganz Platz hat. **Der Teil zu den Themen entfällt mit der dritten Fassung (Entscheid 59).** | Sieben Themen brachen so um, dass «Fragen» allein stand; der Pfad war links hart abgeschnitten. | Breit eine Zeile zum Schieben (Themen ausserhalb wären mit der Maus kaum zu finden). |
| 25 | Adressen nach Regel 13: Die dritte Zahl meint zuerst den Abschnittsanfang (Lionels Schreibweise bleibt), sonst den Vers. | Von Hand geschriebene oder geteilte Adressen wie `#MRK-4-35` landeten still im Kapitel. | Fehlerseite. |
| 26 | Kunst nach Regel 14: eine Überschrift je Teil des Texts (in Lukas 2 stand «Die Geburt Jesu» dreimal untereinander), Legende in drei Zeilen (Zuschreibung, Werktitel als Link zum Museum, Datierung), «c.» einheitlich als «um». Die englischen Werktitel und Zuschreibungen des Museums bleiben unübersetzt. | Lesbarkeit; AGENTS.md: vorhandene Metadaten nicht stillschweigend umschreiben. | Zuschreibungen übersetzen («After», «Circle of», «Master of the …»: nicht mechanisch möglich). |

## Entscheidprotokoll (2026-12-07, nach Andis Rückmeldung; selbständig, nicht bestätigt)

| Nr. | Entscheid | Grund | Verworfen |
|---|---|---|---|
| 27 | Farbe nach Regel 1: eine Akzentfarbe je Ebene, eigens gerechnet (Werte unten), nur an Zeichen. Der Titel bleibt in Tusche; die Farbe steht als Punkt mit dem Namen der Ebene direkt darunter und an den Ecken rings um die Bühne. **Seit der dritten Fassung trägt der Titel die Farbe der Ebene (Entscheid 45).** | Andi: Bildvorgaben nicht für die Farbe der App; je Ebene eine Primärfarbe «bei was rings herum oder die titel farbe», «dezent, freundliche, moderne farb pallette». Farbige Flächen und die gedeckten Töne der Bilder machten die Seite schwer. | Titel in der Farbe der Ebene (lange Abschnittstitel in Violett, Grün oder Rosa wären laut statt dezent, und was hell genug wirkt, ist als Schrift schwach lesbar; steht unten als offene Frage); farbige Flächen wie in der ersten Fassung; ganz ohne Farbe je Ebene. |
| 28 | Flächen, Tusche und Radien der App übernommen (Regel 15), statt eigener Papier- und Tuschetöne. | Andi: «kombination aus dem minimalistischen existierendem design»; wer von der App kommt, soll dieselbe Ruhe finden. | Eigene warme Papierfarbe; Karten mit Rand und Schatten. |
| 29 | Schrift nach Regel 3: Titel, Erklärungen und Bedienung in der Systemschrift wie in der App, Literata nur für Bibeltext und Urtext. | Schlicht und wie die App; eine Serifenschrift in grossen Titeln trug viel zum fremden Aussehen bei. Für den Bibeltext bleibt Literata, weil sie das Griechische mit allen Akzenten trägt und auf jedem Gerät gleich aussieht. | Auch der Bibeltext in der Schrift der App (Georgia): je Gerät anders, Griechisch uneinheitlich. Die Frage nach Literata bleibt offen (unten, Punkt 2). |
| 30 | Linien nach Regel 15: Die Flächen und Ränder von Ring, Rahmen und Kopf sind weg, ebenso die Linie unter der Leiste, unter den Themen und zwischen Abschnitten, Listenzeilen und aufklappbaren Teilen. Boxen sind neutrale Flächen ohne Rand. | Andi: «es hat zu viele "linien"». Jede Linie, die nichts bedeutet, lenkt vom Text ab. | Linien nur blasser machen (bleibt unruhig). |
| 31 | Seitliches Wackeln nach Regel 10. Gefunden und behoben sind vier Ursachen: (a) breit stand die linke Spalte auf jeder Ebene 4 px über (Einzug grösser als ihr Rand); (b) schmal standen die Themen auf einigen Ebenen 13 px über; (c) schmal war das Suchfeld 12 px breiter als sein Knopf, dadurch war die ganze Seite auf jeder Ebene 2 px breiter als das Fenster; (d) beim Spreizen wuchs die Box unter den Fingern über den Rand, die Seite war eine halbe Sekunde lang bis 5 px breiter. Jetzt lässt sich die Spalte seitlich nicht schieben, die Themen rücken zusammen oder lassen sich deutlich schieben (Regel 12), das Suchfeld ist so breit wie sein Knopf, und schmal schneidet die Bühne ab, was über den Rand wächst. Durchsicht von 305 Adressen (Bibel, Testamente, Gruppen, alle Bücher, die Kapitel der Bücher mit Bibeltext, alle Abschnitte und je ein Vers) in zwölf Breiten von 320 bis 1680 px: kein Befund. **Berichtigung (Entscheid 60): Diese Durchsicht hat die Kapitel nicht erfasst; die 305 Adressen waren Bibel, Testamente, Gruppen, alle Bücher, alle Abschnitte und je ein Vers.** | Andi: Spalten «horizontal scrollbar für wenige pixel, was irritiert». Als Regel mit Prüfung, damit es nicht an anderer Stelle wiederkommt. | Nur die gemeldete Spalte flicken. |
| 31a | Die Prüfung misst die Breite der Seite am Dokument, nicht am Fenster, und schmal in jedem Bild. | (c) und (d) waren der bisherigen Prüfung entgangen: mit nachgestelltem Smartphone wächst die gemeldete Fensterbreite mit dem Inhalt mit, und gemessen wurde nur im Ruhezustand. | – |
| 32 | «Lesen» als eigene Ansicht nach Regel 16, mit Schalter in der Leiste oben: breit «Entdecken | Lesen», schmal ein Knopf, der die andere Ansicht nennt. Gezeigt wird das ganze Buch als ein Lauftext. | Andi: «der lese fluss muss ohne ablenkung möglich sein … egal auf welcher flugebene, muss ich den rest ausblenden können». Ein Buch am Stück liest sich ohne Bruch am Kapitelende; das ist auch das klassische Lesen der App ([LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md)). | Nur die Boxen ausblenden (den Griff dafür gibt es schon, er wirkt erst ab Abschnitt); «Lesen» erst ab Abschnitt (Andi: jede Flugebene); Kapitel für Kapitel blättern; ein Link in die App (man verlöre die Stelle im Zoom). |
| 33 | Anfang und Rückkehr nach Regel 16: gelesen wird, wo man ist; zurück geht es auf dieselbe Flughöhe an die gelesene Stelle. Über dem Buch beginnt das Lesen an der zuletzt gelesenen Stelle. | Der Wechsel soll kein Ortswechsel sein, und was man gelesen hat, soll danach vor einem liegen. | Immer am Anfang des Buchs beginnen; immer genau zum Ausgangspunkt zurück (die gelesene Stelle ginge verloren); nach dem Lesen immer im Abschnitt landen (man verlöre die Flughöhe). |
| 34 | Im «Lesen» bleibt oben eine Leiste mit Ort, Schalter, ▷, «Aa» und breit der Suche; sie weicht beim Scrollen nach unten. Die Ecken der Bühne, Höhenmesser, Streifen, Pfad, Würfel und die Leiste unten sind ausgeblendet. | Der Weg zurück muss sichtbar bleiben; beim Lesen selbst steht nur Text da. | Leiste ganz weg (kein sichtbarer Weg zurück); schwebender Knopf über dem Text. |
| 35 | Die Adresse folgt beim Lesen dem Kapitel; die Ansicht «Lesen» selbst steht nicht in der Adresse und bleibt, bis der Tab geschlossen wird. Für ein Neuladen merkt sich der Tab den Vers oben im Bild, seine Höhe und ob die Leiste ausgeblendet war; derselbe Anker hält die Stelle, wenn die Schrift grösser wird oder das Gerät gedreht wird. **Seit der dritten Fassung merkt sich das Gerät Ansicht und Stelle, nicht mehr der Tab (Entscheid 46).** | Der Host der Vorschau reicht nur einfache Adressen durch. Smartphones laden Tabs im Hintergrund oft neu: wer zurückkommt, soll denselben Text vor sich haben und nicht den Anfang des Kapitels. Ein ganzes Buch ist eine lange Seite: 12 % grössere Schrift verschöbe die Stelle sonst um mehrere Bildschirme, und nicht jeder Browser hält sie von sich aus. Ein geteilter Link zeigt das Kapitel in «Entdecken». | «Lesen» dauerhaft merken (steht unten als offene Frage); die Stelle auf den Vers genau in die Adresse schreiben (sie änderte sich bei jedem Scrollen). |
| 36 | Vorlesen und Anhören nach Regel 17, aus der App übernommen (Sprachausgabe des Browsers; Sprechabschnitte an Satzenden, Stellen und Buchnamen ausgesprochen, «JHWH» nach der Einstellung der App). Neu ist nur, was auf welcher Ebene gelesen wird. | Andi: «die vorlese funktionen sind aktuell verschwunden, bitte mit einfügen». Dieselbe Funktion wie in der App, damit sie gleich klingt und gleich bedient wird. | Tondateien (gibt es nicht); eigene Einstellungen für Stimme und Tempo in dieser Seite (die App hat sie; hier nur das Tempo im Spieler). |
| 37 | Spiel nach Regel 18: Ecken der Bühne als Sucher, Zahl der Ebene im Höhenmesser, Stand «entdeckt», Blatt «Steuerung». Regel 8 ist dafür angepasst: früher «keine Zähler», jetzt ein Stand ohne Belohnung. **Der Stand heisst seit der dritten Fassung «besucht» (Entscheid 47).** | Andi: «etwas gaming experience». Das Bild der Flughöhe trägt Instrumente wie in einem Spiel schon in sich; der Stand zeigt, was noch offen ist, und lädt ein. | Punkte, Serien, Abzeichen, Ton, Vibration, Feier bei «alles entdeckt» (lenkt vom Text ab und widerspricht dem ruhigen Lesen); eine Minikarte neben dem Streifen (doppelt). |
| 38 | Der Knopf `?` und die Tasten stehen nur breit; schmal stehen die Gesten im Blatt «Wo du bist» und im einmaligen Hinweis nach dem ersten Eintauchen. Breit steht das Blatt in der Mitte, schmal kommt es von unten. Der Höhenmesser ist so breit wie sein längster Name in betonter Schrift («Testament» ragte 5 px über). | Tasten gibt es am Smartphone nicht; die Leiste oben bleibt schmal frei für «Lesen», «Aa» und die Suche. | `?` auch schmal (drei Knöpfe und die Suche hätten keinen Platz). |
| 39 | Ein Wechsel ins «Lesen» mitten in einem Flug beendet den Flug am Ziel. | Sonst läse man an einer Zwischenebene und stünde danach dort (gefunden in der Prüfung). | Den Schalter während des Flugs sperren. |
| 40 | Der Bau prüft den Kontrast der Akzentfarben (mindestens 3:1 gegen Grund, Papier und Fläche, hell und dunkel); die hellen Werte sind danach eine Spur dunkler gerechnet als im ersten Wurf. | Zeichen müssen auch auf den Boxen erkennbar sein; eine Regel ohne Prüfung hält nicht. | – |
| 41 | Im «Lesen» gilt als besucht, was oben im Bild stand; «Weiterlesen» auf der Ebene Bibel führt danach an diese Stelle. | Lesen soll Spuren hinterlassen wie Entdecken, sonst bliebe der Stand stehen, obwohl man liest. | Nur als besucht zählen, was man in «Entdecken» öffnet. |
| 42 | Boxen schmaler als 190 px zeigen nur ihren Namen (Regel 11). | In drei schmalen Spalten stand vom Satz der Vorschau nur «Johannes…». | – |
| 43 | Prüfung erweitert auf 111 Prüfungen je Fassung: schlicht (neutrale Flächen, höchstens ein Rand), kein Wackeln und nichts über dem Rand, Stand, Lesen auf jeder Ebene, Vorlesen und Anhören mit nachgestellter Sprachausgabe (eine deutsche und eine griechische Stimme; gemerkt wird, was gesprochen würde). | Die neuen Regeln sollen sich maschinell prüfen lassen. | Sprachausgabe gar nicht prüfen. |
| 44 | Diese Datei ist als Ganzes nachgeführt; ersetzte Entscheide (3, 4, 5, 19) sind in der ersten Tabelle vermerkt, nicht gelöscht. | Frühere Positionen sollen nachvollziehbar bleiben. | – |

## Entscheidprotokoll (2026-12-07, dritte Fassung nach Andis Antworten; selbständig, nicht bestätigt)

| Nr. | Entscheid | Grund | Verworfen |
|---|---|---|---|
| 45 | Der Titel trägt die Farbe der Ebene (Regel 1), in einem eigenen Textton je Ebene: derselbe Farbton wie der Akzent, hell tiefer gerechnet (Werte unten), dunkel der Akzent selbst. Der Bau prüft mindestens 4,5:1 gegen Grund und Papier. | Andi: «Soll auch der Titel die Farbe der Ebene tragen? -> ja». Der Akzent ist für Zeichen gerechnet (3:1) und wäre als Schrift zu schwach. Verglichen als Bild: der Akzent direkt («kräftig») und der Textton («ruhig»), hell und dunkel; der Textton liest sich ruhiger und bleibt bei langen Abschnittstiteln lesbar. | Akzent direkt als Schriftfarbe; Titel in Tusche mit farbigem Strich. |
| 46 | Ansicht («Lesen» oder «Entdecken») und Stelle merkt sich das Gerät (`localStorage`) statt der Tab (Regel 16). | Andi: «Soll «Lesen» über den Tab hinaus gemerkt bleiben? -> ja». Wer nur lesen will, landet wieder im Text, an derselben Stelle. Nennt die Adresse eine andere Stelle, gilt die Adresse: ein geteilter Link soll dorthin führen, wohin er zeigt. | Ansicht in der Adresse (der Host der Vorschau reicht nur einfache Adressen durch); die gemerkte Stelle hat immer Vorrang vor der Adresse. |
| 47 | Der Stand heisst «3 von 16 besucht» statt «3/16 entdeckt» und steht erst da, wenn mindestens eine Box besucht ist. | Andi: «bin nicht sicher was du mit entdeckt meinst». Ein Wort, das man erklären muss, ist das falsche. «Besucht» ist dasselbe Wort wie am Punkt der Box («schon besucht»), «von» liest sich ohne Erklärung, und «0 von 2» sagt nichts. | Stand weglassen (dann fehlte das Wort zum Punkt an den Boxen); ein Fragezeichen mit Erklärung daneben. |
| 48 | Linke Spalte nach Regel 19: Steckbrief (ein Bild, ein Satz) und «Vertiefen» am Titel mit den Reitern «Verstehen» und «Weiterdenken». | Andi: «der zwei spalten teil auf der linken seite hat noch zu viele informationen / texte, hier wäre ein weiterer vorschlag sehr begrüsst». Die App hat dafür schon eine von Andi entschiedene Regel ([LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md), 2026-10-28: Zusammenfassung und Bild auf der Ebene, alles Weitere hinter einem Knopf «Vertiefen»). Der Zoom übernimmt sie mit denselben Namen, statt eine zweite Ordnung zu erfinden. | Die Themen als Reiter lassen und nur kürzen (bleibt eine Spalte voller Text); nur das Bild ohne Satz (dann fehlte, worum es geht); aufklappbare Zeilen direkt in der Spalte ohne Knopf (die Liste der Titel wäre wieder Text). |
| 49 | Der Satz im Steckbrief: die Kernaussage der Ebene (`gist` der Kernanalyse), sonst die ersten ganzen Sätze der Zusammenfassung bis rund 200 Zeichen. Die ganze Zusammenfassung ist die erste Zeile unter «Verstehen». | Ein Satz reicht, um zu entscheiden, ob man eintaucht; die Kernaussage ist dafür geschrieben. Zurzeit ist der längste Satz 196 Zeichen lang; Kernaussagen gibt es für 12 Bücher, alle 112 Kapitel und 111 von 113 Abschnitten, sonst steht der Anfang der Zusammenfassung. Die Prüfung meldet, wenn ein Satz fehlt, abgeschnitten ist oder 240 Zeichen übersteigt. | Zusammenfassung mit «mehr anzeigen» (zweite Fassung: zu viel Text); auf eine feste Zeichenzahl kürzen (abgeschnittene Sätze). |
| 50 | Das Bild lässt dem Satz Platz (Regel 19): ganze Reihen von Bildfeldern, so viele Platz haben; darunter «Alle n Bilder». | Gemessen über alle 304 Ebenen: Bei 59 von 66 Büchern war das Bild höher als die Spalte (im Median 1000 px, bis 1457 px), der Satz stand erst nach dem Scrollen da, schmal mehr als einen Bildschirm tief. Angesehen war zuerst nur Markus, dessen Bild kurz ist. Ganze Reihen statt eines Schnitts mitten durch ein Bildfeld; der Knopf steht unter dem Bild, weil er auf dem Bild die Stichworte der Bildfelder verdeckte. | Bild auf die Höhe verkleinern (ein Streifen von 150 px Breite, nichts mehr zu erkennen); mit weichem Rand abschneiden; Satz über dem Bild (schöbe schmal die Boxen mehr als einen Bildschirm nach unten). |
| 51 | Wo die Vertiefung steht: breit in der linken Spalte an der Stelle von Bild und Satz, schmal als Blatt von unten (88 % der Höhe, Titel und Reiter bleiben oben stehen). Verweise aus der Vertiefung fliegen ans Ziel wie alle anderen. | Breit bleibt rechts der Weg nach unten oder der Bibeltext sichtbar, auf den sich die Erklärung bezieht, und nichts liegt über der Seite. Schmal ist ein Blatt die Form der App, und die Seite darunter bleibt, wo sie ist. | Breit als Blatt in der Mitte (verdeckt den Bibeltext); schmal in der Seite aufklappen (schiebt die Boxen weit nach unten). |
| 52 | Zeilen der Vertiefung: immer nur eine offen, ihr Titel bleibt im Bild; die Zusammenfassung steht offen, wenn sie höchstens 400 Zeichen hat; eine einzige Zeile steht offen. Die Zeilen tragen nur ihren Titel, keinen Anriss. | Geöffnet steht ein Thema da, nicht fünf untereinander. Abweichung von der App: Dort tragen die Zeilen eine Zeile Anriss; hier wäre das wieder Text in der Spalte, und Andi wünscht weniger davon. | Mehrere Zeilen zugleich offen; Anriss wie in der App. |
| 53 | Jede Ebene beginnt mit dem Steckbrief, die Vertiefung ist zu, und sie öffnet sich bei «Verstehen». | Die Ebene stellt sich immer gleich vor. Gefunden in der Durchsicht: Mit einem gemerkten Reiter «Weiterdenken» fehlten auf der nächsten Ebene scheinbar die Zeilen. | Vertiefung über die Ebenen hinweg offen lassen; den Reiter merken. |
| 54 | Vers: links der Vers, rechts der Urtext Wort für Wort (schmal: Vers, dann Urtext). Übersetzung, Lesarten, Umfeld und Querverweise stehen unter «Vertiefen», der Vers bleibt dabei stehen. | Der Vers ist der Steckbrief des Verses. Rechts steht auf jeder Ebene, was darunter liegt, und unter dem Vers liegt der Urtext. | Urtext links unter dem Vers (links stünde wieder am meisten). |
| 55 | Die Frage zum Weiterdenken, die grosse Geschichte, «Wo anfangen?» und Herkunft stehen unter «Vertiefen». Auf der Ebene Bibel bleiben unter dem Satz nur die Einstiege «Weiterlesen» und schmal «Irgendwo eintauchen», als Knöpfe ohne Beschreibung. Entscheid 12 ist damit angepasst. | Sonst wäre die Ebene Bibel die einzige mit viel Text in der Spalte. | Frage auf der Ebene lassen. |
| 56 | Der Hinweis, was sich das Gerät merkt, und «Spuren löschen» stehen in den Blättern «Wo du bist» und «Steuerung» statt in der Spalte. | Ein Hinweis zur Bedienung gehört zur Bedienung, nicht zum Inhalt der Ebene. | – |
| 57 | In einer geöffneten Zeile ist alles eine Stufe leiser als ihr Titel: Zwischentitel kleiner, «Einwände und Grenzen» klein und grau. Im Blatt gelten dafür dieselben Stufen wie in der Spalte. Knopf, Reiter, Zeilen und Einstiege haben mit Berührung mindestens 44 px Höhe, auch breit (Tablet quer). | Durchsicht: Zwischentitel sahen aus wie Titel von Zeilen; im Blatt standen sie klein, grau und eingerückt, weil dort die Regel für die Titel der anderen Blätter griff. | – |
| 58 | Der Steckbrief weicht breit mit Höhe 0 und `inert`, nicht mit `display:none` (Regel 19, letzter Punkt). | Gefunden in der Durchsicht: Unter «Bilder» standen die Strukturbilder ohne Flächen und Bildzeichen da, mit `visibility:hidden` ganz leer. Alle Bilder teilen sich Filter, Muster und Ausschnitte über gleiche Kennungen, gültig ist die erste Fassung im Dokument, und die stand im ausgeblendeten Steckbrief. Als Prüfung gefasst: gleicher Ausschnitt verglichen und Verweise der sichtbaren Bilder geprüft. | Kennungen je Kopie umschreiben (träfe nur die Kopie in der Zeile, nicht weitere Bilder der Seite). |
| 59 | Entfallen: die Themen in einer oder zwei Zeilen samt Zusammenrücken (frühere Regel 12, Entscheid 24), «mehr anzeigen» unter der Zusammenfassung, die Sprungmarken und die mitlaufende Markierung des Themas. | Mit zwei Reitern und Zeilen gibt es das nicht mehr. | – |
| 60 | Prüfung: 150 Prüfungen je Fassung (neu: Steckbrief, Satz auf allen 304 Ebenen, hohes Bild, Vertiefen breit und schmal, Bilder in der Vertiefung, Titelfarbe, Stand «besucht», «Lesen» über den Tab hinaus). Gegen eine absichtlich falsche Seite gelaufen sind und haben sie gemeldet: die Prüfungen für Titelfarbe, Stand, Länge des Satzes, hohes Bild (breit und schmal), nur eine Zeile offen, Beginn jeder Ebene, «Lesen» nach Neuladen und im neuen Tab, Tippfläche des Knopfs und Bilder in der Vertiefung; die übrigen neuen Prüfungen sind so nicht gegengeprüft. Bricht ein Schritt ab, stehen die bis dahin gemeldeten Fehler jetzt trotzdem da. Durchsicht der Breiten jetzt mit den Kapiteln, mit offener Vertiefung (alle Zeilen aufgeklappt, beide Reiter) und erst, wenn die Ebene wirklich gezeichnet ist: 417 Adressen (Bibel, 2 Testamente, 10 Gruppen, 66 Bücher, 112 Kapitel, 113 Abschnitte und je ein Vers) in zwölf Breiten von 320 bis 1680 px, also 5004 Ansichten im Ruhezustand und 4992 mit offener Vertiefung (ein Vers hat keine), am Schluss ohne Befund. Gefunden und behoben wurde dabei ein Fall: Ein Dateipfad in einer Anmerkung zur Übersetzung (Johannes 10,1) machte das Blatt bei 320 px um 44 px und bei 360 px um 4 px zu breit; Wörter ohne Trennstelle brechen jetzt um. | Berichtigung zu Entscheid 31: Das Skript der Durchsicht fragte die Zahl der Kapitel am falschen Ort ab und liess darum alle 112 Kapitel aus, ohne es zu melden; ausserdem wartete es eine feste Zeit statt auf die gezeichnete Ebene. Beides ist behoben. Die Angabe «305 Adressen mit den Kapiteln» in der zweiten Fassung war falsch. | – |

## Entscheidprotokoll (2026-12-08, vierte Fassung nach Andis Rückmeldung; selbständig, nicht bestätigt)

| Nr. | Entscheid | Grund | Verworfen |
|---|---|---|---|
| 61 | BibleProject wird eingebunden, aber nichts davon kopiert: Videos als YouTube-Einbettung, englische Poster vom Server von BibleProject, deutsche Poster als Link. Im Repo nur Adressen. | Lizenz geprüft am 2026-12-08 (unten): Einbetten und Verlinken sind erlaubt, eigenes Bereitstellen, Bearbeiten und Herunterladen in Mengen nicht; AGENTS.md: geschützte Quellen nie übernehmen. | Poster ins Repo oder in die Vorschau legen (nicht erlaubt bzw. nach AGENTS.md ausgeschlossen); auf BibleProject verzichten (gegen Andis Wunsch). |
| 62 | Der Hinweis steht beim Inhalt, nicht in einem Impressum: «Videos von BibleProject – Deutsch (bibleproject.visiomedia.org), Poster von BibleProject. BibleProject ist Urheber und Eigentümer dieser Inhalte; mehr davon auf bibleproject.com.» | Beide Nutzungsbedingungen verlangen einen deutlichen Hinweis in der Nähe; Andi: «das möchten wir auf jeden Fall». | Nur ein Hinweis unter «Vertiefen». |
| 63 | Testament und Buch: Das Video ist das Hauptbild (neben der App); das eigene Bild steht unter Vertiefen › Bilder. | Andi: «weniger Bilder selber generieren und das von Bible Project übernehmen»; «nicht zu klein». | Video nur als Zeile unter «Vertiefen» (wie bisher: zu versteckt); beide Bilder im Steckbrief (Regel 19: ein Bild). |
| 64 | Das Poster lädt erst auf Wunsch, dann über das ganze Fenster. | Die Poster sind 2 bis 6 MB gross (Kopfzeilen geprüft); auf dem Smartphone wäre das ungefragt zu viel. Das Vorschaubild des Videos (YouTube) ist klein und zeigt dieselbe Bildwelt. | Poster gleich im Steckbrief laden. |
| 65 | Englisch nur beim Poster. Die Videos sind die deutschen; englische Videos sind nicht eingebunden. | Die Seite hat nur den deutschen Lesetext. Englische Poster sind die einzigen, die sich einbetten lassen (deutsche gibt es nur als Dropbox-Download und im Shop). | Englische Videos daneben (ohne englische Oberfläche ohne Nutzen; nachrüstbar, sobald es die Sprache gibt). |
| 66 | Ebene Bibel: eigenes Bild; die Videos beider Testamente unter Vertiefen › Video. | Für die ganze Bibel gibt es bei BibleProject kein Poster; ein deutsches Video dazu ist in Lionels Liste nicht erfasst und liess sich nicht sicher zuordnen. | Eine Kennung raten. |
| 67 | Die eigenständige Vorschau zeigt BibleProject nur als Links und behält das eigene Bild. | Der Host der Vorschau lädt keine fremden Bilder und keine eingebetteten Seiten. | – |
| 68 | Anfrage an BibleProject und BibleProject – Deutsch entworfen, nicht gesendet (`docs/ANFRAGEN.md`, Entwurf 7). | Die Erlaubnis in den Nutzungsbedingungen ist allgemein und widerruflich; für die deutschen Poster braucht es eine Antwort. Senden ist Andis Sache. | – |
| 69 | Ebene 5 ist der Abschnitt der Kernanalyse (549). Die grössere Einheit (113, meist ein Kapitel) gehört zum Kapitel; was an ihr hängt (56 Befunde, 17 Deutungen, 25 Fragen, 9 Hintergründe), steht dort. | Andi: «immer nur einen aufgezählt … Obwohl es mehrere Abschnitte gibt». Ursache: Die Seite führte die Einheit als Abschnitt und ihre Abschnitte nur als Zwischentitel. Kernanalysen, Bilder, Fragen und fast alle Befunde hängen an den 549. | Eine achte Ebene «Einheit» (deckt sich fast immer mit dem Kapitel). |
| 70 | Das Kapitel zeigt rechts den ganzen Bibeltext statt Boxen: oben alle Abschnitte als Liste, im Text jeder mit seinem Titel, am Ende «Weiter: Kapitel n». | Andi: «vom einen Kapitel ins nächste gehen und weiterlesen … Navigationsmöglichkeiten oder Scrollen, so wie das früher einmal war». | Boxen je Abschnitt wie bisher (man müsste für jeden Abschnitt eintauchen); endloses Nachladen des nächsten Kapitels (die Ebene wäre nicht mehr ein Kapitel; dafür gibt es «Lesen»). |
| 71 | Schmal steht im Kapitel der Bibeltext zuerst, der Steckbrief danach (wie im Abschnitt). | Nach «Weiter» soll oben gleich der Text stehen. | Steckbrief zuerst (man scrollte bei jedem Kapitel am Bild vorbei). |
| 72 | Liste und Titel der Abschnitte tauchen ein; sie zeigen sich beim Zeigen durch Unterstreichen, ohne Fläche. | Eine Fläche mit negativem Rand stand über den Rand der Spalte hinaus (Regel 10; in der Prüfung gefunden). | – |
| 73 | Vorlesen läuft auf derselben Flughöhe weiter (Regel 17): nächster Abschnitt, nächstes Kapitel, nächster Vers, nächstes Buch; die Seite geht mit. | Andi: «vom Reader her soll es dann weitergehen … auf allen Ebenen». Dieselbe Regel wie «Weiter» ist vorhersehbar. | Von oben nach unten weiterlesen (nach der Zusammenfassung des Buchs in Kapitel 1 abtauchen): Die Flughöhe wechselte ungefragt. |
| 74 | Auf dem Abschnitt gibt es keine gemalten Bilder mehr, auch nicht unter «Bilder». Die Datensätze bleiben; Kapitel und höher zeigen ihre Bilder weiter. | Andi: «auf diese gemalten Bilder komplett verzichten». | Bilder unter «Vertiefen» behalten. |
| 75 | Das Merkbild baut die Seite aus den Daten, als HTML mit Text, nicht als gespeicherte Grafik. | Andi: «Vektorgrafiken mit Text … super einfach … zu übersetzen». Text im Dokument ist übersetzbar, wählbar, scharf und folgt der Schriftgrösse; SVG-Text bricht nicht um. Linien und Pfeile zeichnet CSS. | Je Abschnitt eine SVG-Datei erzeugen (549 Dateien je Sprache, kein Umbruch). |
| 76 | Das Merkbild zeigt die Glieder mit ihrem Wortlaut aus der Analyse, ungekürzt, und die Kernworte darunter. | Regel 9: Inhalte nur aus den Daten. Die Glieder sind im Mittel 61 Zeichen lang; «wenig Worte» erfüllt das nicht überall (Grenzen, Frage 17). | Selbst kürzen oder Stichworte erfinden. |
| 77 | Elf Formen für siebzehn Bildformen der Analyse; Waage, Weiche und kurzer Spiegel stehen als Gegenüber, Kreis und Karte als Folge; Gegenüber mit mehr als vier Gliedern als Felder. | Die Rollen der Glieder sind frei benannt (über 1200 verschiedene); eine Form darf nichts behaupten, was die Daten nicht eindeutig tragen. | Je Bildform eine eigene Zeichnung (Spiegelachse, Kreis), die bei abweichenden Rollen falsch zuordnet. |
| 78 | Im Gespräch steht links und rechts nur, wer im Wortlaut vor der wörtlichen Rede genannt ist («Jesus: «…»»); alles andere steht in der Mitte. | In der Durchsicht gefunden: «Frage 2: «Welche?»» galt als Stimme. | Seiten abwechselnd nach Reihenfolge (falsch, wenn dieselbe Person zweimal spricht). |
| 79 | Wiederholt sich eine Rolle in Feldern, Namenslinie und Strängen, steht sie nur beim ersten; beginnt der Wortlaut mit der Rolle («Urteil: …»), entfällt sie. Felder mit langen Gliedern stehen breiter. | Sonst steht dieselbe Angabe in jedem Feld bzw. doppelt; schmale Felder zerlegten lange Sätze in Silben. | – |
| 80 | Im Abschnitt steht der Satz vor dem Merkbild. | Erst die Aussage, dann der Aufbau; das Merkbild ist oft höher als die Spalte und scrollt darin. | Merkbild zuerst. |
| 81 | Buchgruppe: Bildtafel aus den Bildern der Bücher (Regel 23). **Neu gemalte Gruppenbilder sind nicht entstanden.** | Malen läuft nur über die GitHub-Action «bilder-aquarell» mit dem Schlüssel dort; aus dieser Umgebung lässt sie sich nicht starten, und ein Gruppengerüst (Szenenpläne, Prüfregeln wie beim Buchgerüst) fehlt noch. Die Tafel ist aus eigenen Bildern und folgt «höhere Ebenen zeigen die Bilder der Ebene darunter». | Bilder ohne den Bildprozess erzeugen oder ein Fremdbild verwenden. |
| 82 | «Gross ansehen» ist ein eigenes Fenster über der Seite (Regel 24), kein Vollbild des Browsers. | Vollbild gibt es auf dem iPhone für Seiteninhalte nicht; das Fenster geht überall. Der Videoplayer hat sein eigenes Vollbild. | – |
| 83 | Die Regel «ein Satz» lässt ein Zitat am Ende zu (Johannes 4,39–42). Die Regel «kaum Linien» zählt das Merkbild nicht. | Beides in der Prüfung gefunden; als Regel gefasst statt einzeln ausgenommen. | – |
| 84 | Prüfung: 167 Prüfungen neben der App, 169 eigenständig (neu: Kapitel als Leseebene, Merkbild, BibleProject, Bildtafel, Gross ansehen, Vorlesen läuft weiter). Der Satz im Steckbrief jetzt über 740 Ebenen. Durchsicht der Breiten: siehe Grenzen. | – | – |

### Lizenz BibleProject (geprüft am 2026-12-08)

Quellen: <https://bibleproject.com/terms/> (Stand Oktober 2026), <https://help.bibleproject.com/hc/en-us/articles/22547623073687>
(«For app creators»), <https://bibleproject.visiomedia.org/nutzungsbedingungen/> (Stand 2026-04-02).

- Keine freie Lizenz. Die Erlaubnis ist beschränkt, widerruflich und gilt für unentgeltliche Nutzung.
- Erlaubt: Videos in eine eigene Website oder App einbetten oder verlinken; Poster herunterladen, wiedergeben und anzeigen.
- Nicht erlaubt: bearbeiten; Videos auf eigene Server oder andere Plattformen laden; in der App speichern statt einbetten;
  in grossen Mengen herunterladen; automatisiert abrufen; verkaufen oder hinter einer Bezahlschranke zeigen.
- Verlangt: ein deutlicher Hinweis beim Inhalt, dass BibleProject Urheber und Eigentümer ist, mit Link auf bibleproject.com;
  für die deutschen Medien «BibleProject – Deutsch» und bibleproject.visiomedia.org.
- Deutsch (visiomedia e.V.): Einbetten der Videos in kostenlose Websites und Apps erlaubt; «Es ist nicht erlaubt die Medien
  auf einem eigenen Server, Webseite oder Streaming Service hochzuladen.» Deutsche Poster gibt es nur zum Herunterladen.
- Folge für das Projekt: Solange BibleProject gezeigt wird, bleibt die App kostenlos; bei Widerruf entfällt die Einbindung
  (zwei Dateien mit Adressen und die Regel 22). Das ist keine Rechtsberatung; die Anfrage (Entwurf 7) soll es bestätigen.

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

Textton je Ebene (Titel):

| Ebene | hell | dunkel |
|---|---|---|
| Bibel | `#7F5CC7` | `#C4AFFF` |
| Testament | `#4A69CF` | `#A2BCFF` |
| Buchgruppe | `#0076AF` | `#76C7FF` |
| Buch | `#027C8A` | `#0FD5EA` |
| Kapitel | `#057F66` | `#3EDAB4` |
| Abschnitt | `#048228` | `#80D586` |
| Vers | `#BE446B` | `#FE9DB4` |

Dieselben Farbtöne. Hell: Buntheit höchstens 0,16 und so tief, dass jeder Ton gegen den Grund mindestens 4,6:1 erreicht
(gegen Papier mehr). Dunkel: der Akzent selbst, er hat gegen den Grund über 9:1.

## Was von Lionels Prototyp bleibt und was sich geändert hat

Geblieben: die sieben Ebenen und ihre Adressen, die zwei Spalten breit, das Einpassen der Boxen ohne Scrollen (`fit`), der
Zoom-Übergang (View Transitions), der Streifen der ganzen Bibel, der Griff zum Ausblenden der Boxen, die Inhalte seiner
Themen (Bild, Zusammenfassung, Kernanalyse, Hintergrund, Zeit, Karte, Kunst, Video, Deutungen, Fragen, Querverweise; seit der
dritten Fassung als Zeilen unter «Vertiefen»), die Suche und alle seine Daten (`videos.json`, `orte.json`, `kunst.json`).

Geändert: Aussehen (schlicht nach der App, eine Akzentfarbe je Ebene, Entscheide 27 bis 30); Zeile zum Auftauchen;
Höhenmesser; Aufbau schmal; Gesten; Verweise (Entscheid 10); Verse als Text (Entscheid 14); Vers Wort für Wort (Entscheid
13); der Hinweis in «Herkunft» (Entscheid 16); Pakete nur für Bücher mit Text; Titelgrösse, Boxen, Stichwortband, Pfad,
Adressen und Kunst nach den Regeln 11 bis 14 (Entscheide 23 bis 26); neu die Ansicht «Lesen» (Entscheide 32 bis 35 und 46),
Vorlesen und Anhören (Entscheid 36), der Stand «besucht» (Entscheide 37 und 47) und die linke Spalte als Steckbrief mit
«Vertiefen» (Entscheide 48 bis 59). Der Griff zum Ausblenden der Boxen steht nur noch, solange die Vertiefung offen ist.

Einordnung nach [LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md): Seit der dritten Fassung folgt der Prototyp der Ordnung
der App: Zusammenfassung (hier: ein Satz) und Bild auf der Ebene, alles Weitere unter «Vertiefen» mit den Reitern
«Verstehen» und «Weiterdenken». Ein Versblatt hat er nicht: Was dort steht (Urtext Wort für Wort, Übersetzungsentscheide,
Lesarten, Querverweise), steht hier auf der Ebene Vers und in ihrer Vertiefung. Das klassische Lesen nur mit Text ist die
Ansicht «Lesen». Abweichungen von der App: Die Zeilen tragen keinen Anriss (Entscheid 52); breit steht die Vertiefung in
der Spalte statt in einem Blatt (Entscheid 51); das Blatt hat keinen Pfad, weil die Ebene dahinter sichtbar bleibt; «Zeit»,
«Karte», «Kunst», «Video» und «Bilder» sind Zeilen, die es in der App so nicht gibt; es fehlen der Grundsatz je Textart, «Wie
man es gelesen hat», Anwendungen, «Wie das entstanden ist», Ausgabenvergleich, Handschriften und «Stand dieser Stelle».
Sollte diese Oberfläche in die App übergehen, sind die Regeln dort nachzuführen.

## Bauen, ansehen, prüfen

```
python3 scripts/build_zoom.py            # baut zuerst die App (erster Lauf rund 25 Minuten, danach unter einer Minute)
python3 scripts/build_zoom.py --schnell  # nur die Seite, Daten vom letzten vollen Lauf
python3 -m http.server -d build/bible 8765    # http://localhost:8765/zoom.html
node scripts/test_zoom.cjs                    # Fassung neben der App
ZOOM_FASSUNG=artefakt node scripts/test_zoom.cjs   # eigenständige Fassung
```

Vorschau zum Antippen (eigenständige Fassung als Claude-Artefakt, veröffentlicht am 2026-12-06, mit der zweiten und der
dritten Fassung neu veröffentlicht am 2026-12-07, mit der vierten am 2026-12-08; neu sind dort die zwölf Pakete `z/*.gz.txt`
der Merkbilder): <https://claude.ai/artifact/RufCPP3J4RgQdeXpYkqcWE>. Sie gehört Andi und
ist privat, bis er sie über «Teilen» freigibt; das Artefakt der App (Version 133) ist davon unberührt. Neu veröffentlichen:
Hat sich nur die Vorlage geändert, genügt `build/zoom-artefakt/index.html` (die übrigen Dateien bleiben). Haben sich Daten geändert:
`index.html` mit `b/`, `l/de/`, `fonts/` und `f/*.gz.txt` in einem Schritt (63 Dateien, 57 MB), `kunst/` in einem zweiten
(133 Dateien), weil ein Schritt höchstens 64 MB fasst. Aus einer anderen Sitzung mit der Adresse des Artefakts, sonst
entsteht ein neues. `f/index.json` ist nur das Verzeichnis für den Bau und wird nicht veröffentlicht.

## Grenzen

- Geprüft in Chromium mit nachgestellten Berührungen. Als Bildschirmfotos angesehen (dritte Fassung): 1440 × 900 hell und
  dunkel, 1024 × 768, 820 × 1180, 390 × 844 hell und dunkel, je mit Steckbrief und offener Vertiefung, 1280 × 620 und 375 ×
  667 mit dem Steckbrief, dazu Vollbild. Seitliches Überlaufen, Wackeln und Abgeschnittenes: 417 Adressen aller Ebenen
  (jetzt mit den Kapiteln) in zwölf Breiten von 320 bis 1680 px, im Ruhezustand und mit offener Vertiefung (alle Zeilen
  aufgeklappt, beide Reiter), dazu «Lesen» mit sechs Adressen in denselben Breiten; während Gesten nur in 390 × 844. Der
  Steckbrief (Bild und Satz zusammen im Bild) ist über alle 304 Ebenen gemessen: in 1440 × 900, 1280 × 620 und 1024 × 768
  steht der Satz auf jeder Ebene ganz in der Spalte; in 820 × 1180 und 390 × 844 stehen Bild und Satz bis und mit Kapitel im
  ersten Bildschirm (im Abschnitt steht schmal der Bibeltext zuerst); in 375 × 667 mit einer Ausnahme (Altes Testament: das
  Bild steht schon auf der Mindesthöhe, der Satz endet 22 px tiefer). **Nicht geprüft:** echte Geräte, iOS Safari, Android,
  Firefox, Bildschirmleser, langsame Netze. Die Gesten für Safari (eigene `gesture`-Ereignisse) sind nach der Dokumentation
  geschrieben, nicht ausprobiert. Die Höhe des Bilds im Steckbrief rechnet schmal mit der Fensterhöhe bei eingeblendeten
  Leisten des Browsers (`svh`); wie das auf echten Geräten aussieht, ist offen.
- Der Satz im Steckbrief ist maschinell geprüft (vorhanden, ganzer Satz, Länge), nicht inhaltlich: Ob die Kernaussage die
  Ebene trifft, ist eine Frage der Inhalte ([VERDICHTUNG.md](VERDICHTUNG.md)), nicht dieser Seite.
- «Vertiefen» ist mit der Tastatur durchgespielt (Tab, Pfeile auf den Reitern, `Esc`, Fokus zurück auf den Knopf), mit
  Bildschirmlesern nicht. Der ausgeblendete Steckbrief ist mit `inert` aus der Bedienung genommen (Chrome ab 102, Safari ab
  15.5, Firefox ab 112); in älteren Browsern bliebe «Alle n Bilder» mit der Tastatur erreichbar, obwohl es nicht zu sehen ist.
- Ein Wort ohne Trennstelle, das länger ist als seine Zeile, bricht um (gefunden bei einem Dateipfad in einer Anmerkung zur
  Übersetzung, Johannes 10,1, 320 px). Dass solche Pfade in Anmerkungen für Leserinnen und Leser stehen, ist eine Frage der
  Inhalte und hier nicht geändert.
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
- **Vierte Fassung:** In der Vorschau ist BibleProject nur verlinkt; wie Video und Poster eingebettet aussehen, zeigt nur
  die Fassung neben der App (Bildschirmfotos). Ob YouTube und der Server von BibleProject die Einbettung auf jedem Gerät
  zulassen, ist nicht geprüft; die Adressen der 62 Posterdateien sind am 2026-12-08 mit einer Kopfzeilen-Anfrage geprüft,
  angesehen ist keines.
- **Neu gemalte Bilder der Buchgruppen fehlen** (Entscheid 81). Die Bildtafel wiederholt breit, was rechts in den Boxen
  steht; sie ist ein Behelf, bis ein Mallauf möglich ist. 18 Bücher haben kein gemaltes Bild und stehen als Namensfeld da.
- Das Merkbild ist maschinell geprüft (vorhanden, kein leeres Glied, nichts läuft über), nicht inhaltlich: Ob Form und
  Wortlaut den Abschnitt treffen, hängt an den Strukturanalysen (Entwurf, fachlich nicht geprüft). Viele Glieder sind ganze
  Sätze; «wenig Worte» ist damit noch nicht überall erreicht. Nur Deutsch: Die Analysen haben keine zweite Sprache.
- Vorlesen über Ebenen hinweg ist mit nachgestellter Sprachausgabe geprüft (Abschnitt und Kapitel). Auf dem iPhone kann die
  Sprachausgabe nach einem Wechsel ohne neue Berührung verstummen; das zeigt nur ein echtes Gerät.
- Durchsicht der Breiten für die vierte Fassung: 1289 Adressen (alle Ebenen, dazu alle 549 Abschnitte und je
  ihr erster Vers) in fünf Breiten (320, 390, 820, 1024, 1440 px), im Ruhezustand und mit offener Vertiefung: 12 875
  Ansichten, am Schluss ohne Befund. Gefunden und behoben: ein langes Wort im Titel («Leidensankündigung») schob bei 320 px
  den Vorlese-Knopf aus dem Fenster; lange Wörter in schmalen Feldern des Merkbilds; die Liste der Abschnitte stand 10 px
  über ihre Spalte. Nur die Fassung neben der App; die eigenständige Fassung ist mit ihren 169 Prüfungen geprüft, nicht mit
  dieser Durchsicht. Als Bildschirmfotos angesehen: Kapitel, Abschnitt mit fünf Formen des Merkbilds, Buch, Testament,
  Gruppe, Poster und Merkbild gross (1440 × 900 hell und dunkel, 390 × 844).
- Keine Prüfung mit Leserinnen und Lesern. Ob die Farben als Ebenen gelesen werden, ob die Gesten, der Schalter «Lesen» und
  der Knopf «Vertiefen» gefunden werden, ob ein Satz genügt und ob der Stand «besucht» einlädt oder stört, ist offen.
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
8. Beantwortet am 2026-12-07: Der Titel trägt die Farbe der Ebene (Entscheid 45). Offen bleibt, ob der gewählte Textton
   («ruhig») passt oder kräftiger sein soll.
9. Beantwortet am 2026-12-07: «Lesen» bleibt über den Tab hinaus gemerkt (Entscheid 46).
10. Geklärt: Der Stand heisst «besucht» (Entscheid 47). Behalten oder weglassen bleibt Andis Entscheid.
11. Steckbrief: Reicht ein Bild und ein Satz, oder ist auch das noch zu viel oder schon zu wenig? Ist die Kernaussage der
    richtige Satz (für 54 Bücher, die Buchgruppen, die Testamente und die Bibel gibt es keine; dort steht der Anfang der
    Zusammenfassung)?
12. «Vertiefen» breit in der linken Spalte (Entscheid 51) oder lieber als Blatt wie in der App?
13. Zeilen ohne Anriss und immer nur eine offen (Entscheid 52): angenehm oder hinderlich, wenn man zwei Themen vergleichen
    will?
14. Namen und Reihenfolge der Zeilen: «Zeit», «Karte», «Kunst», «Video» und «Bilder» kennt die App unter «Vertiefen» nicht.
    Geht der Zoom in die App über, sind sie in [LESEN-UND-VERTIEFEN.md](LESEN-UND-VERTIEFEN.md) einzuordnen.
15. Dateipfade in Anmerkungen zur Übersetzung (Grenzen, letzter Punkt zur Breite): in den Inhalten bereinigen?
16. BibleProject: Anfrage senden (Entwurf 7 in [ANFRAGEN.md](ANFRAGEN.md))? Sind Video als Hauptbild und Poster auf Wunsch
    richtig gewichtet, oder soll das Poster gleich dastehen (2 bis 6 MB je Poster)? Gibt es ein deutsches Video zur ganzen
    Bibel, das auf die Ebene Bibel gehört?
17. Merkbild: Trifft es «wenig Worte»? Wenn nicht, braucht die Kernanalyse je Glied ein kurzes Stichwort (neues Feld,
    eigener Durchgang über 549 Abschnitte); die Seite kürzt nichts selbst.
18. Buchgruppen: Mallauf für zehn Gruppenbilder (Gruppengerüst nach dem Muster des Buchgerüsts, dann die Action
    «bilder-aquarell»)? Bis dahin die Bildtafel behalten oder das bisherige gezeichnete Feld zeigen?
19. Das Kapitel zeigt keine Boxen mehr, sondern den Text. Die Kapitelbilder zeigen zum Teil weniger Felder, als das Kapitel
    Abschnitte hat (Markus 3: vier Felder, sechs Abschnitte): beim nächsten Bildlauf angleichen?
20. Vorlesen läuft ohne Ende weiter (bis zum letzten Buch mit Text). Braucht es einen Schlafmodus («nur dieses Kapitel»)?
