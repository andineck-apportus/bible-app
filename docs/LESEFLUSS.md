# Die App: lesen, navigieren, eintauchen, markieren

Stand 2026-12-27. Als Probe «Lesefluss» entstanden, seit 2026-12-26 die App (Entscheid Andi Neck). Quelle `app/lesefluss/`, gebaut nach
`build/bible/index.html`. Die frühere App liegt in [archive/bilder-2026-12/](../archive/bilder-2026-12/README.md). Sie öffnet jedes
Buch mit Bibeltext. Nicht mit Leserinnen und Lesern geprüft.

## Auftrag (Andi Neck, 2026-12-26, zusammengefasst)

Einfache Bedienung mit Lesefluss; im Lesen bleibt Navigieren möglich, Kontext bleibt draussen. BibleProject auf Buch und Testament
gross, Bild als Übersicht und Film gleich dort. Keine alten Bilder auf Abschnitt und Vers. Die Struktur des Abschnitts behalten.
Vers für Vers lesen, Unterschiede der Lesarten direkt beim Vers. Kontext immer auf derselben Seite. Eigene Farben und Notizen
anstelle des Kontexts.

Zweite Rückmeldung (2026-12-26, zusammengefasst): Blatt auch klein ziehbar; mit einem Tipp in den Vers, auch wenn mehrere gewählt
sind; mehr Kontext fürs Studium (Geschichte, Querverweise, Menschen, Orte, Stammbaum); leere Reiter ausgrauen; auf der obersten
Ebene zusätzliche Zugänge, die Übersicht bleibt; die Ebenen-Anzeige nochmals ausprobieren.

Dritte Rückmeldung (2026-12-26, zusammengefasst): mehr Kontext zu den Orten; zu Beginn alle Orte zeigen (Rom fehlte); Stammbaum
spielerischer und mit weniger Klicks; die beiden verschiedenen Linien zu Jesus sind besonders spannend.

## Regeln der Oberfläche

1. **Der Text steht links, der Kontext immer rechts.** Man liest von links; beim Öffnen des Kontexts bleibt die Lesestelle stehen.
   Ab 820 px zwei Spalten (Desktop, Tablet). Schmal eine Spalte: der Kontext ist auf jeder
   Leseebene dasselbe Blatt von unten (Rückmeldung Andi Neck 2026-12-26). Es ist von Anfang an da (Regel 1a), geht mit «Kontext» oder «Notizen» in der
   Leiste unten auf und zu und hat drei Stufen: gross, halb, klein (nur Griff und Reiter). Noch weiter herunterziehen, Kreuz oder derselbe
   Knopf schliessen es; ein Reiter hebt es aus «klein» wieder auf «halb». Die
   Leiste unten bleibt dabei sichtbar; im Vers weicht sie auch beim Scrollen nicht. Offen bleibt es beim Blättern.
   **1a. Der Kontext ist von Anfang an eingeblendet** (Entscheid Andi Neck 2026-12-27): breit neben dem Text, schmal beim Vers halb offen, beim
   Lesen klein (Griff und Reiter), damit der Text Platz hat. Wer ihn schliesst oder anders einstellt, findet es beim nächsten Mal so vor.
   **1b. Kein leeres Blatt.** Das Kontext-Blatt gibt es nur bei Text und Vers. Auf allen anderen Seiten öffnet es nichts, egal wohin man tippt.
2. **Lesen heisst: der Text steht im Mittelpunkt.** Ein Buch ist ein durchgehender Strom. Merkbild, Hintergrund und Zeichen für Lesarten gehören
   zum «Kontext» und verschwinden, wenn man ihn schliesst; schmal erscheinen die Zeichen erst, wenn das Blatt aufgezogen ist. Eigene Markierungen bleiben sichtbar und lassen sich unter «Aa» ausblenden, ebenso Verszahlen und Zwischentitel.
3. **Der Ort steht immer oben** und öffnet den Navigator (Buch, Kapitel, Zwischentitel, Suche). Auch beim Lesen.
4. **Eintauchen mit einem Tipp:** Vers → Vers. Der Zwischentitel öffnet Aufbau und Kontext daneben, der Text bleibt stehen. Der Pfeil nach oben führt zur selben Stelle zurück, auch
   ins Lesen. Markiert wird über die Verszahl, durch Auswählen von Text oder bei offenen Notizen; sind Verse gewählt, wählt ein Tipp
   weitere dazu, und «In … eintauchen» bleibt möglich (erster gewählter Vers).
5. **BibleProject über die ganze Breite**, auf Buch und Testament. Der Film-Knopf ist ohne Scrollen sichtbar; der Film läuft an der
   Stelle des Bildes. Das Bild lässt sich vergrössern. Unverändert und mit Hinweis ([LIZENZEN.md](../LIZENZEN.md)).
6. **Keine gemalten Bilder auf Kapitel und Vers.** Der Aufbau zeigt das Merkbild des Abschnitts aus der Kernanalyse.
7. **Lesarten beim Vers:** beide Fassungen untereinander, das Abweichende hervorgehoben, dazu die Zahl der gedruckten Ausgaben. Kleine
   Unterschiede sind zugeklappt. Die Zahl meint Ausgaben, nicht Handschriften, und das steht dabei. Welche ganzen Verse
   im Text stehen, regelt [VERSBESTAND.md](VERSBESTAND.md): Steht im Text «[–]» (z. B. [[MRK.7.16]]), sagt der Vers, welche Ausgaben und Handschriften ihn haben. Steht ein
   Vers im Text, den die Grundausgabe nicht hat, sagt er das ebenfalls. Der Hinweis nennt den Befund und wertet nicht («spätere Ergänzung»).
8. **Stifte:** acht Farben mit eigenem Namen, fünf davon zu Beginn aktiv. Markiert werden ganze Verse (Verszahl antippen) oder einzelne Worte
   (Text auswählen). Breit stehen die Stifte direkt an der gewählten Stelle, schmal unten beim Daumen. Derselbe Stift nochmals nimmt die Farbe weg. Notizen stehen rechts anstelle des Aufbaus.
   Markiert wird mit einer Linie; die Fläche ist wählbar. Ein Tipp auf den Farbpunkt unter «Meine Stifte» ändert die Farbe ([FARBEN.md](FARBEN.md)).

9. **Reiter im Kontext:** Aufbau (Lesen) bzw. Urtext (Vers) · Damals · Verweise · Verstehen · Notizen, immer in dieser Folge.
   Hat ein Reiter an der Stelle keinen Inhalt, ist er ausgegraut statt leer.
10. **Damals:** zuerst das Nächste, dann das Allgemeine: Hintergrund zur Stelle (auch aus der Parallelstelle, so bezeichnet), die
    Zeit (was geschah, wie man lebte, was unsicher ist), Menschen, Orte mit Karte, Hintergrund zum Buch. Nennt der Abschnitt niemanden
    beim Namen, stehen Menschen und Orte des Kapitels da, so bezeichnet. **Wer in einem Vers vorkommt,** entscheiden die Eigennamen des
    Urtexts (Kennung nach STEPBible), in beiden Testamenten; dazu kommen Verse, in denen jemand ohne Namen handelt oder ein Ort
    Schauplatz ist ([DATENMODELL.md](DATENMODELL.md)). Beim Abschnitt kommt dazu, wer nach der Kernanalyse darin handelt oder spricht,
    auch wenn nur «er» oder «sie» dasteht (nicht in Briefen; Gott und der Heilige Geist nur, wo der Text sie nennt). Gruppen, Völker, Engel und Gestalten einer Vision stehen in derselben Liste. Orte ohne
    bekannte Lage (Eden, Refidim, die Wohnung) stehen unter der Karte mit dem Vermerk «nicht auf der Karte».
11. **Verweise:** Parallelen und Zitate, dann Querverweise nach Stimmen, mit Text zum Mitlesen. Die eigene Stelle und Überschneidungen
    fallen weg. Stellen ohne Bibeltext in der App stehen separat und sind nicht verlinkt.
12. **Drei weitere Zugänge** unter den Testamenten: Menschen (Stammbaum, hinauf zu den Eltern, hinunter zu den Kindern, seitwärts zu
    den Geschwistern; die Linie zu Jesus ist markiert), Orte (Karte, nach Buch filterbar), Zeit (elf Epochen). Gruppen und Völker sowie Engel, Tiere und Gestalten stehen bei den Menschen am
    Schluss in eigenen Teilen, nicht im Stammbaum und nicht in der Zählung der Reise. Alle drei sind
    untereinander und mit dem Text verlinkt; die Suche findet auch Menschen und Orte.
13. **Ebenen-Anzeige:** sechs Stücke am unteren Rand der Leiste, von der Bibel bis zum Vers. Jedes
    Stück ist anklickbar (Wunsch Andi Neck 2026-12-26): hinauf zu dem, was darüber liegt, hinunter dorthin, wo man zuletzt gelesen hat,
    sonst an den Anfang. Ebenen ohne Bibeltext sind blass und kein Ziel. Probe; unter «Aa» abschaltbar.
14. **Karte:** Beim Öffnen liegen alle Orte im Bild, auf jeder Bildschirmgrösse. Jeder Ort (ausser Gebieten und Gewässern) ist ein
    Punkt, beschriftet wird, was Platz hat. Was die Grundkarte nicht zeigt (Spanien, Saba, Indien …), steht mit Pfeil am Rand. Ein
    Tipp ins Gedränge geht näher heran; der Ausschnitt gleitet, damit die Lage nachvollziehbar bleibt.
15. **Ort:** Lage (Entfernung von Jerusalem in Luftlinie, gerechnet), heutiger Name, kurzer Text, was hier geschieht, Hintergrund, in
    welcher Zeit er vorkommt, Menschen, Orte in der Nähe, alle Stellen. «Damals» zeigt denselben Text zum Aufklappen.
    Ab 820 px steht das rechts neben der Karte. Schmaler liegt es als Tafel von unten über der Karte, gleich wie bei den Menschen (Entscheid
    Andi Neck 2026-12-27): Bei einem Ort, Gebiet, einer Reise oder Sprachkarte geht sie auf, in der Übersicht beginnt sie zu. Tippen oder
    Wischen am Kopf öffnet und schliesst sie. Das Gewählte bleibt im freien Teil der Karte sichtbar.
16. **Reise durch den Stammbaum:** `#/menschen` ist eine Bahn von Adam bis Jesus zum Scrollen. Die Tafel daneben (schmal: unten)
    erzählt ohne Klick von dem Menschen, an dem man vorbeikommt; «Fahrt» scrollt von selbst, bis man selbst eingreift. Ein Tipp auf
    einen Namen zeigt die Familie in der Tafel, von dort geht es ohne Seitenwechsel weiter. Alle Namen stehen unter `#/menschen/alle`.
    Wer in der Zeit der zwei Reiche lebt und keine Familie auf der Bahn hat, steht beim König von Juda, zu dessen Zeit die Königsbücher
    zuerst von ihm erzählen (seit 2026-12-29; Tabelle `KOENIGSZEIT` in `app/lesefluss/welt.js`). Nennt ihn der
    Text schon vor 1. Könige 12, steht er beim ersten dieser Könige, Rehabeam (Jerobeam, Schischak). Von Hand eingetragen wird nur, wen
    andere Bücher nennen oder wer erst später wirkt. Wen zuerst ein Prophetenbuch nennt, steht beim König, den der Text für dieses Kapitel nennt
    (Tabelle `KOENIG_KAP`, seit 2026-12-31); nennt er keinen, steht er dort, wo der Prophet steht, mit «Lebte in dieser Zeit» statt mit dem
    Namen des Königs. Nennt das ganze Buch keinen (Nahum, Habakuk) oder lebt der Prophet schon in der Verbannung (Hesekiel), steht der erschlossene Platz
    in der Tabelle `STATION`, ebenfalls mit «Lebte in dieser Zeit». Der Bedienungstest prüft, ob jeder Mensch in seiner Zeit steht.
17. **Zwei Linien zu Jesus** laufen als zwei Spuren nebeneinander (Matthäus, Lukas), wo die Listen auseinandergehen, und treffen sich
    bei Schealtiël, Serubbabel und Josef. Könige, die Matthäus auslässt, sind gestrichelt und zählen nicht als seine Namen. Die
    Erklärungsversuche stehen als mehrere Deutungen da, mit Gegenargument, ohne Entscheid.
18. **Keine eigene Abschnittsebene** (Entscheid Andi Neck 2026-12-26): Sie wiederholte das Kapitel. Sechs Ebenen: Bibel, Testament,
    Buchgruppe, Buch, Kapitel, Vers. Aufbau und Kerngedanke des Abschnitts stehen im Kontext. Alte Adressen (`#/MRK/4/35-`) führen
    zum Lesen. Auch die Zusammenfassungen aller Abschnitte auf der Buchseite entfallen; die Daten bleiben erhalten.
19. **Jede genannte Bibelstelle ist anklickbar und führt zum Vers in Level Bible,** nie zu einer anderen Bibel. Seit dem 1.1.2027 haben alle
    66 Bücher Text. Fehlte einer weiteren Sprache noch ein Buch, öffnet die Stelle die Seite dieses Buchs. Tippt jemand in der Suche ein
    Kapitel, das es nicht gibt («Mk 20»), öffnet sich das Buch; bei Büchern mit einem Kapitel ist die Zahl der Vers («Jud 5»). Keine
    Stellen ohne Verweis aufzählen.
20. **Stammbaum: eine Zeile ist eine Generation.** Geschwister stehen neben dem Menschen auf gleicher Höhe, nie darunter; darüber steht,
    wessen Kinder es sind. In den schmalen Spuren sind sie als «Geschwister» angeschrieben. Halbgeschwister nennen ihre Mutter.
21. **Frauen gehören dazu:** auf der Karte ihres Mannes, wenn ein Kind oder die Ehe genannt ist, die Mutter in der Linie zuerst; dazu eine
    eigene Ansicht `#/menschen/frauen`. Eine Schwester wird beim Kürzen der Geschwister nie weggelassen.
22. **BibleProject in der nächstliegenden Sprache:** Deutsch und Züritüütsch zeigen das deutsche Übersichtsbild und den deutschen Film,
    sonst folgt Englisch, zuletzt das Bild des Films. Unter dem Bild steht, woher es kommt.
23. **Der Übergang geht vor.** Grosse Bilder laden im Hintergrund und kommen erst nach dem Ein- oder Auftauchen auf die Seite; ihr Platz ist
    von Anfang an frei gehalten, damit nichts springt.
24. **Jeder Knopf der Leiste hat einen Hinweis mit Taste.** Übliche Kürzel zuerst: Cmd/Ctrl+K und `/` suchen, Pfeile blättern, Esc oder
    Alt+↑ führen hinauf, Alt+↓ hinunter, `?` zeigt alle. Cmd/Ctrl+F bleibt die Suche des Browsers im sichtbaren Text.
25. **Blättern endet nicht am Buch.** Es geht im nächsten Buch weiter, das schon Text hat; übersprungene Bücher nennt eine Meldung.
26. **Linien im Stammbaum gehen immer von den Eltern aus:** ein Querbalken unter den Eltern, von dort ein Ast zu jedem Kind. Nie eine Linie
    von Geschwister zu Geschwister. Wer angetippt ist, dessen Kinder leuchten auf.
27. **Karte «Heute»:** legt heutige Länder und Städte in Blau über die Karte; bei den Orten der Bibel steht, wo sie heute liegen. Aus beim
    ersten Besuch, danach gemerkt. Grenzen dünn, umstrittene oder nicht anerkannte gestrichelt; die App nimmt dazu nicht Stellung.
28. **Im Stammbaum heisst jede Linie «Kind von».** Was kein Mensch ist (Evangelist, Zeit, Erklärung), steht nie als Station auf einer Linie,
    sondern als Beschriftung auf der Karte, als Querstrich oder neben den Linien. Teilt sich der Weg, stehen zuerst alle Kinder.
29. **Keine Personen hinter einer Zahl.** Geschwister und Frauen werden alle mit Namen gezeigt, die Kinder anderer Mütter mit «von …».
30. **Was einen Ton startet, hält ihn auch an,** am selben Knopf. Ist der Knopf nicht mehr zu sehen, hört der Ton auf.
31. **Keine Fachzeichen ohne Erklärung.** ⟦ ⟧ bleibt in den Daten; gezeigt wird ein Strich am Rand mit «Fehlt in den ältesten Handschriften»,
    im Alten Testament «Fehlt in fast allen hebräischen Handschriften» ([[JOS.21.36]]–[[JOS.21.37]]),
    einmal am Anfang der Stelle, auch wenn sie mitten im Vers beginnt ([[MAT.16.2]]; Regel in [VERSBESTAND.md](VERSBESTAND.md)).
    ‹ › und „ “ bleiben als übliche Zeichen für ein Zitat im Zitat und sind unter «Einstellungen» (Zeichen im Text) erklärt,
    ebenso dass eine lange Rede nur am Anfang und am Ende Zeichen hat (Regel in [UEBERSETZEN.md](UEBERSETZEN.md), «Wörtliche Rede»).

32. **Die Karte zeigt zu Beginn alles, ohne etwas abzuschneiden:** von Spanien bis Persien. Unter dem Zeiger hebt sich ein Land hervor.
33. **Reisen verbinden Orte und Menschen** (`#/orte/reise/<id>`): dreizehn Reisen, Station für Station mit Stelle; der Weg dazwischen ist
    eine Verbindungslinie, keine belegte Strasse. Ein Mensch nennt seine Reisen, eine Reise ihre Menschen.
34. **Ein eigenes Auswahlfeld überall,** mit Pfeiltasten, ab neun Einträgen mit Suchfeld (kürzere Listen überblickt man; dort springt ein Buchstabe zum Eintrag); auf Geräten mit Fingerbedienung das Rad des Systems.
35. **Ein Mensch hat ein Zuhause:** die Tafel in der Reise. Ein Link auf einen Menschen öffnet den Stammbaum an seiner Stelle.
36. **Der Urtext nennt seine Quelle:** Ausgabe und, wo erfasst, die Handschriften, die den Vers haben, und die, in denen er fehlt. Wo nichts
    erfasst ist, steht das da.
37. **Einstellungen** stehen hinter dem Zahnrad und enthalten nur Persönliches: Lesetext (Hochdeutsch, Züritüütsch), hell oder dunkel,
    Schriftgrösse, Schriftart (mit Serifen, ohne Serifen, modern in Figtree; der Urtext bleibt in Literata), Stifte, Beim Lesen, Vorlesen, Urtext anhören, Offline lesen. Unten
    führen Knöpfe zu «So arbeiten wir» und «Quellen und Rechte».
38. **Jede Übersetzung verweist auf ihre Arbeitsweise.** «So arbeiten wir» (`#/arbeit`) zeigt jeden Ablauf mit allen Fassungen und die Quellen.
    Inhalte nennen die Fassung, nach der sie entstanden sind; Entwürfe sind als Entwurf gekennzeichnet.
39. **Eine Farbe hat zu jeder Zeit genau eine Bedeutung.** Ändert man sie, obwohl schon Stellen damit markiert sind, fragt die App: neu
    beginnen (die bisherigen Stellen behalten ihre Bedeutung und wechseln auf eine freie Farbe) oder nur umbenennen. Zwei Farben
    heissen nie gleich. Beim Einlesen einer Datei sucht jede Farbe ihre Bedeutung, damit nichts vermischt wird.
40. **Die Karte hat einen Massstab** (runder Wert, gerechnet für die Mitte des Ausschnitts). Dunkel: Land dunkel, Wasser heller.
41. **Was gewählt ist, sieht man auf den ersten Blick:** ein leuchtender Rahmen um Dinge, ein zarter Ton hinter Wörtern, auf der Karte kräftige Farbe, Ring und Namensschild; alles andere tritt zurück.
42. **Gebiete gehören zu einer Zeit** (`#/orte/gebiet/<zeit>[/<nr>]`, `app/lesefluss/welt/gebiete.txt`): zwölf Stämme, David und Salomo, zwei
    Reiche, Juda allein, Zeit Jesu. Bei Reisen und Büchern dieser Zeit erscheinen sie von selbst, ein Tipp blendet sie aus. Die Grenzen
    sind grob und eckig, weil man genaue nicht kennt. Der Bau prüft, dass die Orte aus Josua 13–19 im richtigen Stamm liegen.
43. **Die Startseite sagt zuerst, was das hier ist:** ein eigenes, freies Werk, neu aus dem Urtext übersetzt. BibleProject ist als Gast genannt.
44. **Quellen in vier Fächern:** verwenden wir, könnten wir verwenden, nur mit Erlaubnis, geschützt; dazu filtern nach Art. Bei «nur mit
    Erlaubnis» stehen die Anfragen nach Nutzen mit Entwurf zum Kopieren (aus [ANFRAGEN.md](ANFRAGEN.md)). Die App sendet nichts.
45. **Keine Rahmen ohne Bedeutung.** Hebt sich eine Fläche schon durch ihre Farbe vom Grund ab, bekommt sie keinen Rahmen, hell wie dunkel.
    Linien bleiben, wo sie etwas sagen: Verbindungen im Stammbaum, Auswahl, Ungewisses. Seit 2026-12-27: Farbe mit Bedeutung (Weg,
    Thema, Lösung) steht als Leuchtrahmen statt als getönte Fläche ([FARBEN.md](FARBEN.md)).
46. **Beim Warten blättert eine Bibel** in den Farben der Ebenen (`ladeBuch()`). Der Text dazu ist nur für Bildschirmleser. Wer weniger
    Bewegung eingestellt hat, sieht das Buch ruhig.
47. **Vor jedem Namen steht ♂ oder ♀,** überall gleich (`mw()`). Gott, der Heilige Geist, Gabriel und Satan haben kein Zeichen.
48. **Frauen** (`#/menschen/frauen`): oben die fünf bei Matthäus als Linie zu Jesus, dann Karten nach Zeit mit ihrer Familie. Filtern lässt
    sich nach Themen (`app/lesefluss/welt/frauen.txt`). Der Bau prüft, dass jede Frau mindestens ein Thema hat.
49. **Gebiete zeigen, was in ihrer Zeit wichtig war:** Hauptstädte, Heiligtümer, Zufluchtsstädte, Orte von Propheten, umkämpfte Orte, dazu die
    Könige mit der Dauer aus den Königsbüchern. Auf der Karte stehen nur Orte, die in den Büchern dieser Zeit vorkommen. Der Name eines
    Gebiets hat Vorrang vor einem Zeichen. Der Bau prüft, dass die genannte Stelle den Ort nennt.
50. **Pläne** (`#/plaene`, `#/plaene/<plan>[/<nr>]`, `app/lesefluss/welt/bauzeit.txt`) sind ein eigener Zugang neben Menschen, Orten und Zeit:
    Orte zeigen, wo etwas liegt, Pläne, wie es gebaut war und wer wo stand. Übersicht nach Bauwerken, Stadt und Wegen, Visionen. Orte
    und Pläne verweisen aufeinander. Von jeder Unterseite führt der Pfad zu ihrem Zugang zurück; frühere Adressen (`#/orte/bau/…`) gelten weiter. Bisher: See Gennesaret, Haus in Kafarnaum, Boot, Grab, Jerusalem und Tempel durch die Zeit, Stiftshütte von aussen nach
    innen, letzte Tage Jesu, Arche, Offenbarung. Ein schematischer Plan je Schritt.
    Voll = gesichert genug zum Zeichnen, gestrichelt = Lage oder Mass ungewiss, grau gepunktet, der Name durchgestrichen = zerstört. Was umstritten ist, steht darunter.
51. **Sprachen stehen an einer Stelle** (`app/lesefluss/sprachen.json`: Name, Kurzname zum Zitieren, Arbeitsweise, Hinweis, Bilder, Stimme).
    Kommt eine Sprache oder ein Dialekt dazu, stimmen Einstellungen, Startseite und «Offline lesen» von selbst. Die Startseite sagt auch, dass man Eigenes frei in Apps und Projekten verwenden darf.
52. **Kartenfarben:** nur Grau und Blau, hell und dunkel. Blau sind Israel und seine Teile, Wasser (blasser) und alles, was gewählt ist
    oder unter der Maus liegt; Grau sind Land und Nachbarvölker. Die Art eines Ortes sagt sein Zeichen, nicht eine Farbe. Unter der Maus
    hellt sich immer das ganze Land oder Gebiet auf, auch über seinem Namen.
53. **Strukturzeichen werden Spalten:** «→» (daraus folgt) und «↔» (dagegen) stehen in den Daten im Text, in der App nie im Fliesstext.
    Zwei Glieder: links | Zeichen | rechts, in allen Boxen gleich breit; mehrere Paare je eine Zeile; drei und mehr Glieder
    untereinander. Eine Rolle wie «wer → Verheissung» steht als Überschrift über den Spalten. Zeilen mit «– » werden eine Liste. Zeichen in
    Klammern und Zitaten bleiben stehen. Es geht kein Wort verloren (Prüfung über alle Bücher).
54. **Wann ein Plan?** Nur wenn der Text (oder ein Fund) Masse oder eine Anordnung nennt und man die Stelle damit besser versteht.
    Was der Text nicht sagt, ist gestrichelt oder steht darunter. Visionen zeigen nur die Anordnung, ohne Massstab. Ein Plan, der wenig
    beiträgt, steht nur beim Ort (Jericho). Im Kontext unter «Damals» führt jede Stelle direkt zum passenden Schritt.
    Kandidaten und Reihenfolge: [PLAENE.md](PLAENE.md). Ein Beispielbau (Haus, Boot, Grab) sagt, dass er ein Beispiel ist, und ein Vergleich
    (Mensch, Auto) macht die Grösse fassbar.
55. **Jeder Mensch steht in seiner Zeit.** Wer keine Familie auf der Bahn hat, steht in seiner Epoche; in der Zeit der zwei Reiche beim
    König von Juda, zu dessen Zeit die Bibel von ihm erzählt (`BEI` in `welt.js`, mit Stelle). Eine Prüfung stellt das für alle sicher.
    **Eine Zeit braucht einen Beleg** (Auftrag Andi Neck 2027-01-01). Es gibt genau drei: (1) Die Kapitel, die zuerst von jemandem
    erzählen, spielen in dieser Zeit. (2) Die Familie steht dort. (3) Eine Stelle nennt die Zeit (`zeitbeleg` in
    `app/lesefluss/welt/epochen.json`). Ohne Beleg gibt es keine Zeit, sondern den Grund dafür: «Zeit nicht genannt» (Hiob, Joël),
    «Zu mehreren Zeiten» (Philister), «Angekündigt» (Gog), «Gestalt aus einem Bild» (Tochter Zion, die Tiere bei Daniel) oder «An keine
    Zeit gebunden» (Engel, Götter der Völker). Wer keine Zeit hat, steht nie auf der Bahn, sondern darunter, mit dem Grund. Die App weicht nie
    still auf eine andere Stelle aus. Geprüft beim Erfassen (`figuren.py`), beim Bauen (`pruefe_zeit` in `scripts/lesefluss_welt.py`)
    und im Bedienungstest, ohne Ausnahmen.
56. **Was Schritte hat, lässt sich abspielen.** Reisen, Pläne und Gebiete haben denselben Knopf und dieselben Tasten: Leertaste spielt ab
    und hält an, ← → blättern, Home und End springen an Anfang und Schluss. Ein Schritt bleibt so lange, wie man zum Lesen braucht,
    mindestens fünf Sekunden; ein feiner Balken zeigt die Zeit. Selbst blättern geht jederzeit, am letzten Schritt hält es an.
57. **Beim Weitergehen springt nichts.** Die Knöpfe stehen fest über dem Inhalt und behalten Platz und Grösse. In einer Liste von
    Schritten steht der aktuelle immer an derselben Stelle, gross und vollständig; die Liste gleitet darunter durch.
58. **Ein Sprung zeigt den Titel.** Springt die Seite zu einem Abschnitt, steht dessen Titel ganz sichtbar unter der oberen Leiste
    (`scroll-margin-top` für alle Abschnitte und Titel; nicht `scroll-padding` für die Seite, das verschiebt die Lesestelle).
    **58a. Eine geöffnete Stelle gilt, bis ein Mensch scrollt.** Ein Link auf Kapitel oder Vers zeigt genau diese Stelle, mit ihrem
    Titel, direkt unter der oberen Leiste und auf jedem Bildschirm gleich; am Ende eines Buchs so weit oben, wie die Seite reicht.
    Rad, Finger, Scroll-Taste und Rollbalken sind ein Mensch. Verschiebt sich die Seite ohne ihn (Schrift, neuer Umbruch, Browser),
    rückt die Stelle zurück und die Adresse bleibt (`halten()`). Scrollt danach ein Mensch, bleibt bei einem neuen Umbruch der Vers
    stehen, den er gerade liest (`ruecke()`). Der Text erscheint erst mit seiner Schrift, höchstens 1,5 Sekunden später.

59. **Wege: eine Stelle, fünf Zugänge** (Prototyp, [ZUGAENGE.md](ZUGAENGE.md)). «Wege» in der Leiste (Taste W) öffnet fünf Türen zum
    Abschnitt, den man gerade liest. Verlassen führt an dieselbe Lesestelle zurück.
60. **Im Weg nur eine Sache auf einmal.** Leiste und Knöpfe des Lesens sind weg; «Zurück» und «Weiter» stehen fest unten. Überspringen
    geht immer. Nach dem Neuladen am selben Tag ist man noch beim selben Schritt.
61. **Kein Druck.** Keine Punkte, Serien oder Mahnungen. Was die Startseite vorschlägt, lässt sich weglassen, ändern und löschen.
62. **Ein Hauptknopf auf der Startseite.** Dunkel ist nur der wichtigste nächste Schritt, alles andere ist zurückhaltender.
63. **Farbe eines Weges steht nie allein.** Zeichen und Name sind immer dabei.
64. **Die Lösung steht dort, wo die Aufgabe stand,** mit eigener Überschrift und dem, was man selbst gewählt hat. Die Rückmeldung unten
    verweist nur darauf und endet nie mit einem Doppelpunkt ins Leere.
65. **Sprachen sind eine eigene Karte** (`#/orte/sprachen/<zeit>[/<nr>]`, `app/lesefluss/welt/sprachen.txt`): neun Zeiten von Abraham bis zu den
    ersten Gemeinden, in der Kartenauswahl und in der Übersicht der Orte. Nie zusammen mit Orten, Gebieten oder Reisen, damit die Karte lesbar bleibt.
    Weiche Farben ohne Rand, weil niemand die Grenzen kennt; Farbe steht nie allein, der Name ist immer dabei. Was unsicher oder umstritten
    ist, steht dabei. «Damals» und «Zeit» sagen es in einem Satz und führen zur Karte; Stellen, an denen man eine Sprache hört (z. B. [[MRK.5.41]]),
    stehen auch beim Vers und beim Ort. Der Bau prüft Form, Zeiten, Sprachen und Ortsnamen, nicht den Inhalt.
66. **Zuerst der Text, dann der Rest** ([PAKETE.md](PAKETE.md)). Der Lesetext wartet auf nichts anderes. Der Kontext kommt für das Kapitel
    im Blick, der Urtext erst, wenn ein Vers offen ist. Wo noch etwas kommt, blättert dort die Bibel (Regel 46), der Text daneben bleibt
    lesbar und springt nicht. Lässt sich etwas nicht laden, steht an dieser Stelle, was fehlt, mit «Nochmals versuchen»; nie «nichts erfasst».
67. **Offline: Besuchtes bleibt, der Rest auf Wunsch.** In den Einstellungen lädt man je Sprache Lesetext, Kontext und Urtext, mit Grösse,
    Fortschritt, Anhalten und Entfernen. Von selbst lädt nichts. Liegt für Geladenes eine neue Fassung bereit, trägt das Zahnrad einen
    Punkt und die Zeile sagt es; bis dahin gilt ohne Internet die frühere. Notizen und Markierungen sind davon nie betroffen.
68. **Jeder Vers sagt, wie man ihn zitiert:** Stelle, Kurzname der Übersetzung, Datum der Fassung, z. B. «Mt 5,3 (LVL-DEU, 27.10.2026)». Es
    steht leise unter dem Hinweis auf die Übersetzung; «Vers kopieren» nimmt den Vers mit Zitat mit. Ist ein Abschnitt noch nicht
    veröffentlicht, fehlt das Datum ([VERSIONIERUNG.md](VERSIONIERUNG.md)).
69. **Zeiten: wer zur gleichen Zeit lebte** (`#/menschen/zeiten[/<zeit>]`, Daten `app/lesefluss/welt/koenige.txt`, Ansicht `zeiten.js`;
    Auftrag Andi Neck 2027-01-01). Zuerst die Tabelle: Was in derselben Zeile steht, ist gleichzeitig. Kräftig steht, wer in dieser Zeile
    beginnt, blass, wer schon früher begonnen hat. Auf Wunsch die Karte: eine runde Landkarte, die durch die Zeit steigt; daneben immer
    dieselben Menschen als Liste, denn nicht bei allen ist ein Ort erfasst. Farbe steht nie allein: Juda Kreis, Israel Quadrat,
    Propheten Raute, die Linie zu Jesus golden. Schritte, Abspielen und Tasten wie überall (Regel 56).
    **69a. Wer neben wem steht, sagt der Text.** Jeder König von Israel trägt die Stelle, die den König von Juda nennt; beim Bauen wird
    geprüft, dass der Name dort steht. Wo die Stelle kein Jahr nennt, ist sie mit «~» gekennzeichnet. Jahreszahlen sind ungefähr, folgen einer
    genannten Rechnung und stehen nie vor Saul.
    **69b. Wer in mehreren Zeiten lebt, steht in jeder davon,** aber nur, wenn eine Stelle es erzählt (Petrus bei Jesus und in den ersten
    Gemeinden). Wer später bloss erwähnt wird, zählt nicht. Ein König ist nur in seiner eigenen Zeile König; vorher und nachher steht er
    unter den anderen. Wessen König der Text nicht nennt, steht in keiner Zeile, sondern gesammelt darunter.
    **69c. Prophet heisst, wen die Bibel so nennt** (auch Seher, Mann Gottes) oder wen sie prophetisch reden lässt, mit Stelle. Nicht
    aufgenommen ist, wem der Text selbst widerspricht (Hananja, [[JER.28.15]]).
70. **Wer dahintersteht, sieht man auf der Startseite** (`#/ueber`; Auftrag Andi Neck 2027-01-01, nach der Rückmeldung, man erkenne nicht,
    wer Level Bible macht). Der erste Satz führt zur Seite «Wer steht dahinter?»; der Trägerverein, die Christliche Lebensschulung CLS
    in Zürich, steht erst dort (Entscheid Andi Neck 2027-01-02: auf der Startseite genügt der Link); auch die Einstellungen führen
    dorthin. Die Seite sagt kurz, wer der Verein ist, was uns wichtig ist und wie weit der Text geprüft ist, und verlinkt auf clslife.org und Zakkai. Wir versprechen dort nichts, was man nicht nachprüfen kann: «nach festen,
    offenen Regeln», nicht «ohne Vorurteile». Angaben zum Verein folgen dem, was CLS über sich selbst schreibt. Keine Mailadresse in der App.
    **70a. KI steht dort in einem kurzen Satz,** nach den Regeln und ohne eigenen Titel (Entscheid Andi Neck 2027-01-02: «nicht allzu
    prominent und nicht allzu ausführlich»). Im Vordergrund steht, dass nach festen Regeln übersetzt wird und nicht nach Vorliebe. Sonst
    nennt die App weiterhin keine KI und keine Modelle.
71. **Alle Namen sind da, aber nicht im Weg** (Auftrag Andi Neck 2027-01-01). Rund 2300 Menschen kommen nur mit Namen vor, meist ein
    einziges Mal. Sie stehen nicht in Stammbaum, Tabelle, Karte und «Frauen», sondern unter «Alle Namen» zugeklappt je Zeit, in der Suche
    nach den bekannteren Menschen, auf der Tafel ihrer Verwandten und beim Vers. Jeder hat eine eigene Seite mit Familie, Stellen, Zeit und
    den Gleichnamigen (`#/menschen/<kennung>`, Ansicht `namen.js`).
    **71a. Listen überfluten den Kontext nicht.** Beim Vers stehen diese Menschen unter «Weitere Namen»: offen bis sechs, sonst zugeklappt;
    beim Abschnitt immer zugeklappt.
    **71b. Sie laden erst bei Bedarf** (Paket `w/namen`). Der Start der App und das Lesen holen sie nicht.
    **71c. Die Zahl ist ehrlich:** mit Namen, ohne Namen und Gruppen getrennt, aus den Daten gezählt, mit dem Grund, warum andere anders zählen.
72. **Im Urtext bleibt kein Wort ohne Angabe** (Auftrag Andi Neck 2027-01-02: man soll sehen, «was da weggelassen wurde» und ob es «vielleicht
    trotzdem irgendwie eine Bedeutung hat»). Gilt für jede Sprache. Der Bibeltext selbst bekommt keinen Hinweis.

    | Unter dem Wort steht | Das heisst |
    |---|---|
    | `wider` | So ist das Wort hier übersetzt. |
    | `(dass)`, blasser und in Klammern | Kein eigenes Wort in der Übersetzung. So geben wir es sonst meistens wieder. |
    | `(Objekt)`, `(?)`, `(möglich)`, dazu schräg | Zeichen ohne eigene Bedeutung: Objektzeichen, Fragezeichen, ἄν. |
    | `de Mänschesohn` unter mehreren Wörtern in einem Feld | Sie sind zusammen übersetzt. |
    | `… Jesus`, blasser | Das Wort gehört zu einem Ausdruck, der in der Nähe steht. |

    **72a. Die Angabe ist ehrlich beschriftet:** «So geben wir es sonst meistens wieder», nicht «Das heisst hier». Sie kommt beim Bau aus unserer
    eigenen Übersetzung derselben Sprache (`scripts/wortbedeutung.py`, [DATENMODELL.md](DATENMODELL.md)), nie aus einem fremden Wörterbuch. Führt sie in die Irre, ändert
    man die Regel, nicht die Stelle. Gibt es oft auch eine andere Wiedergabe, steht sie dabei.
    **72b. Beim Antippen** stehen Art des Worts in einem Satz für Laien (`app/lesefluss/wortarten.json`), die übliche Wiedergabe, bei Wörtern mit
    Inhalt, Umstandswörtern und Verneinungen auch der Wortlaut einer anderen Sprache an derselben Stelle, und der Grund aus der Wortzuordnung.
    **72c. Ein Feld statt einer Linie** (Rückmeldung Andi Neck 2027-01-02: die Klammer über mehreren Wörtern sah nicht gut aus). Zusammen übersetzte Nachbarn
    stehen eng beisammen in einem Feld, die Übersetzung einmal darunter; ein Tipp wählt das ganze Feld, und es bricht nicht über die Zeile um, solange es Platz hat.
    Unterbrechen fremde Wörter einen Ausdruck, steht er beim längsten Stück, bei den übrigen blasser mit «…». Keine Linien, Haken oder Rahmen.
    **72d. Ein hebräisches Wort zeigt alle seine Teile** («Im Anfang», «und (Objekt)»), in der Folge der Übersetzung.
    **72e. Nicht nur Farbe:** Klammern, Schrägschrift, «…» und der Abstand tragen die Unterscheidung; für Vorleseprogramme steht «ohne eigenes Wort, sonst meistens» bzw. «gehört zu» dabei.
    Seit v1.97 ist für jeden Vers der Bibel eine Wortzuordnung erfasst, zuletzt für [[LUK.11.1]]. Fehlt sie bei einem neuen Text, sagt das die Zeile über den Wörtern.

## Inhalte zu Menschen, Orten und Zeit

`app/lesefluss/welt/reisen.txt` (Reisen) und `app/lesefluss/welt/zusatzverse.txt` (Handschriften zu späteren Zusätzen) sind eigene Entwürfe,
fachlich nicht geprüft.

`app/lesefluss/welt/koenige.txt` (Könige, Propheten und wer in mehreren Zeiten lebt) ist ein eigener Entwurf, fachlich nicht geprüft. Die
Jahre folgen der verbreiteten Rechnung von E. R. Thiele und sind nicht am Buch nachgeprüft. Der Bau prüft Reihenfolge, Kennungen und dass
die genannten Stellen die Namen enthalten, nicht die Jahre.

`app/lesefluss/welt/heute.txt` (heutige Länder und Städte) ist ein eigener Entwurf mit ungefähren Lagen. Der Bau prüft nur Form, Lage auf
dem Land und den Abstand zu gleichnamigen Orten der Bibel.

`app/lesefluss/welt/orte.txt` enthält eigene Entwürfe zu den am häufigsten genannten Orten, fachlich nicht geprüft; auch die heutigen
Namen stammen nicht aus einer eigenen Quellenprüfung. Der Bau prüft, dass jede genannte Stelle den Ort nach OpenBible.info enthält
(Ausnahmen mit «~»). Die übrigen Orte zeigen nur, was sich aus den Daten ergibt.

`app/lesefluss/welt/personen.txt` (335 Menschen und Familien, davon 94 Frauen) und `app/lesefluss/welt/zeit.json` (elf Epochen) sind eigene Entwürfe,
fachlich nicht geprüft. `scripts/lesefluss_welt.py` prüft beim Bauen nur die Form und die Geschlechtsregister in [[MAT.1.1-17]],
[[LUK.3.23-38]] und [[RUT.4.18-22]] gegen den eigenen Lesetext, nicht die übrigen Verwandtschaften und nicht die Jahreszahlen.
Die Linie folgt Matthäus; wo Lukas abweicht, steht es dabei. Auch `sprachen.txt` ist ein eigener, fachlich nicht geprüfter Entwurf.

## Grenzen

- Der Stammbaum ist eine Auswahl, kein vollständiges Verzeichnis. «Keine Kinder genannt» meint diese Auswahl.
- Bibeltext gibt es erst für dreiundzwanzig ganze Bücher; darum bleiben viele Querverweise ins Alte Testament ohne Text.

- Die Suche im Text findet nur Bücher, die in dieser Sitzung schon offen waren; Titel, Menschen und Orte findet sie überall.
- Offline: iPhone und iPad zeigen auf dem Startbildschirm kein SVG als Zeichen, sondern ein Bild der Seite. Browser dürfen Gespeichertes
  räumen, wenn der Platz knapp wird; Safari löscht nach seinen Regeln auch nach rund einer Woche Nutzung ohne Besuch der Seite, ausser sie
  liegt auf dem Startbildschirm. Das betrifft auch Markierungen und Notizen. «Offline lesen» zeigt, was fehlt.
- Markierungen und Notizen liegen nur im Browser des Geräts (localStorage). Mitnehmen geht mit einer Datei («Sichern»). Ein Abgleich
  zwischen Geräten bräuchte ein Konto oder einen Dienst; das ist nicht entschieden.
- Die deutschen Poster liegen beim Anbieter auf Dropbox (verlinkt von bibleproject.visiomedia.org/downloads); sie sind 1 bis 9 MB gross. Ob das
  direkte Anzeigen aus dieser Ablage erwünscht ist, steht nicht ausdrücklich in den Bedingungen (Anfrage 7 in ANFRAGEN.md, nicht gesendet).
- Viele Merkbilder enthalten noch ganze Sätze statt weniger Worte.
- Geprüft in Chromium mit nachgestellten Berührungen (`scripts/test_app.cjs`); nicht auf echten Geräten, nicht mit
  Bildschirmleser, Vorlesen nicht nach Gehör. Braucht einen Browser mit `light-dark()` (Safari ab 17.5, Chrome ab 123, Firefox ab 120).

## Bauen und ansehen

    python3 scripts/build_app.py             # alles, unter einer Minute
    python3 scripts/build_app.py --schnell   # nur Seite, Menschen, Orte, Zeit; Buchdaten vom letzten vollen Lauf
    python3 -m http.server -d build/bible 8765   # http://localhost:8765/
    node scripts/test_app.cjs                # Bedienung in Chromium (Playwright)
