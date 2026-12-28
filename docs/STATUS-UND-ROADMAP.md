# Status und nächste Schritte · 2026-12-28

**Seit 2026-12-26 ist «Lesefluss» die App** ([LESEFLUSS.md](LESEFLUSS.md)); eigene Bilder und frühere App sind [archiviert](../archive/bilder-2026-12/README.md).
Offen: Prüfung auf echten Geräten und mit Bildschirmleser; Bibeltext der übrigen 29 Bücher; fachliche und muttersprachliche Prüfung; ob englische
Bedienung, Merkverse und Offline-Fassung zurückkommen. Angaben weiter unten zu Bildern und zu `app/bible/` beschreiben den früheren Stand.

## Vorbereitung der ganzen Bibel (v1.13, 2026-12-27)
Übersetzt sind 15 919 von 31 102 Versen in Hochdeutsch und Züritüütsch, 2111 Abschnitte: achtunddreissig ganze Bücher, darunter die ganze Tora und das ganze Neue Testament (neu 3. Mose, v1.25, 4. Mose, v1.26, Apostelgeschichte, v1.27, und 2. Mose, v1.28; dazu 1. und 2. Petrus, Judas und Offenbarung, v1.29; Römer, 1. und 2. Korinther, v1.30; Galater, Epheser, Kolosser, 1. und 2. Thessalonicher, 1. und 2. Timotheus, Philemon, Hebräer und Jakobus, v1.31; 1. Mose, v1.23 und v1.40; 5. Mose, v1.41; Josua und Richter, v1.43; 2. Samuel, v1.44).

**Bereit:** Urtext und Grammatik für alle 66 Bücher (v1.16); Lesarten für alle 66 Bücher (v1.17, v1.18); Fassungen mit Datum, Regelstand und Archiv ([VERSIONIERUNG.md](VERSIONIERUNG.md)); alte Übersetzungen, Johannes-Handschriften und ausführliche Wörterbücher als Daten ([QUELLEN.md](QUELLEN.md)); Pakete je Kapitel, Sprachen und Offline ([PAKETE.md](PAKETE.md)).

**Lesarten (v1.17):**
- 18 weitere Bücher des Neuen Testaments: alle 3100 Einträge des SBLGNT-Apparats, die Wörter der gedruckten Ausgaben (STEPBible TAGNT) und 88 frühe Handschriften und Einzeltexte (CNTR). Die Zuordnung der Handschriften zu den Lesarten (`scripts/collate_witnesses.py`) entsteht wie bisher je Abschnitt beim Übersetzen.
- 36 weitere Bücher des Alten Testaments: geschriebene und gelesene Form (Ketiv/Qere, STEPBible TAHOT). Der importierte Text folgt der gelesenen Form. Ohne Zuordnung bleiben über alle 39 Bücher 8 Zeilen der Quelle und 4 Wörter des hebräischen Texts; sie stehen in den Berichten `reports/stepbible-tagged-*.json`.

**Schon übersetzte Bücher nachgeführt (v1.18):** 67 weitere Abschriften früher Handschriften und Einzeltexte (u. a. 𝔓1, 𝔓4, 𝔓64, 𝔓69) und 11 weitere Einträge des Apparats sind importiert, die Zuordnung zu den Lesarten ist nachgerechnet. Eine Durchsicht der Anmerkungen ergab zwei überholte Sätze (1 Joh 5,18; Hinweise zu Lk 24), beide sind nachgeführt; sechs Lesarten stehen neu beim Vers. Der Lesetext bleibt gleich. Noch nicht zuordenbar sind 12 Einträge des Apparats (Mt 16,2; Lk 13,9; 22,19–20; 22,43–44; Joh 7,52; 13,2; 18,21; Phil 1,16–17), siehe `reports/sblgntapp-*-nicht-zugeordnet.json`; Mt 16,2 ist von Hand erfasst. Die Anmerkungen nennen weiterhin die sechs grossen Handschriften und einzelne Papyri; die neu importierten Zeugen sind dort noch nicht einzeln erwähnt.

**Welche Verse im Lesetext stehen, ist geregelt (v1.19):** [VERSBESTAND.md](VERSBESTAND.md), `PROC-UEBERSETZUNG@1.5`. Der Validator prüft es für das Neue Testament. Noch zu tun, bevor die betroffenen Bücher übersetzt werden:
- **Römerbrief:** erledigt (v1.30); die Wörter von Röm 16,25–27 liegen in einer eigenen Wortliste nach STEPBible TAGNT, Röm 16,24 steht in ⟦ ⟧.
- **Apostelgeschichte:** erledigt (v1.27); der Wortlaut der vier Verse steht in `app/lesefluss/welt/zusatzverse.txt`.
- **Josua:** erledigt (v1.43); [[JOS.21.36-JOS.21.37]] steht in ⟦ ⟧, mit eigener Beschriftung in der App.
- **Nehemia:** Neh 7,68 fehlt im hebräischen Grundtext (Fall `luecke`). Dafür braucht es noch den Eintrag in `scripts/versbestand.py` (Tabelle `AT`) und in der App eine Beschriftung für das Alte Testament (`fehltHtml`).

**Weiter übersetzen ist geregelt (v1.20):** [UEBERSETZEN.md](UEBERSETZEN.md). `python3 scripts/auftrag.py stand` zeigt, was übersetzt ist, was reserviert ist und was als Nächstes kommt. Die offenen 54 Bücher ergeben 25 Aufträge zu höchstens 20 000 Wörtern. Die ersten zwei sind die Apostelgeschichte und die erste Hälfte von Genesis.

**Menschen und Orte sind erfasst (v1.36):** Für 1. Mose (Kapitel 28–50 seit v1.40), 2. bis 5. Mose (5. Mose seit v1.41), Apostelgeschichte und Römer bis Offenbarung haben die handelnden Menschen, Gruppen und Wesen und die Schauplätze der Abschnitte Einträge in `data/figures/`, 499 neue, in Hochdeutsch und Züritüütsch, verknüpft mit den Kernanalysen und in der App beim Vers. Quelle ist `scripts/authoring/figuren_daten/`, geschrieben von `scripts/authoring/figuren.py`; die Aufnahmeregeln stehen in [DATENMODELL.md](DATENMODELL.md), Abschnitt `figure`. Inhaltlich und getrennt davon sprachlich gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Jedes weitere Buch:** Menschen und Orte gehören seit v1.38 zum Übersetzungsauftrag, die leitende Sitzung erfasst sie beim Abschliessen ([UEBERSETZEN.md](UEBERSETZEN.md)).
- **Fachlich zu klären,** im Eintrag offen gelassen: ob Abimelech und Pichol in Kapitel 20–21 und 26 dieselben sind, wie Jitro, Reguël und Hobab zusammengehören, ob die kuschitische Frau Zippora ist, wer die «Überapostel» sind, wie [[ROM.16.7]] Junia und Andronikus einordnet, ob gleiche Namen dieselbe Person meinen (Gaius, Erastus, Sosthenes, Krispus, Demetrius, Rufus, Alexander, Jason), wer die Briefe von Jakobus und Judas geschrieben hat, und die Bilder der Offenbarung (zwei Zeugen, Frau mit der Sonne, 144 000, Babylon).
- **Allgemeine Einträge:** «Priester», «Hohepriester», «Älteste», «Kinder» und weitere aus dem früheren Bildlexikon nennen nur Beispiele aus dem Neuen Testament. Sie sind unverändert; wo der Text eine bestimmte Gruppe meint, gibt es einen eigenen Eintrag.

**1. Mose ist ganz übersetzt (Kapitel 1–27 v1.23, 28–50 und Buchebene v1.40)** und steht in der App: Text, Wortzuordnung, Entscheide, Kernanalysen und Zusammenfassungen bis zur Buchebene, Menschen und Orte, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: Leas Augen ([[GEN.29.17]]), wer Josef verkauft ([[GEN.37.28]]), «die Geweihte» ([[GEN.38.21]]), die Rufe vor Josefs Wagen und sein ägyptischer Name ([[GEN.41.43]], [[GEN.41.45]]), die Zählung der siebzig Personen ([[GEN.46.26-GEN.46.27]]), wohin sich Israel verneigt ([[GEN.47.31]]), «Schilo» ([[GEN.49.10]]) und weitere Stellen in Jakobs Worten über seine Söhne (Kapitel 49).
- **Mundart festlegen, im ganzen Bestand uneinheitlich:** «Schwiegervatter» neben «Schwigermueter», «Chönig» oder «Chönige» in der Mehrzahl, «befiehlt / befilt / befihlt», «luut / lut», «Änkel / Enkel» (1. Mose 28–50 hat «Änkel», 11,31 «Enkel»), «zmitzt / zmitts», «d Tänn» oder «s Tänn»; danach als Prüfung in `scripts/mundart.py`.
- **Leitwörter in Kapitel 1–27:** «Das ist die Geschichte von» nennt in den Kernanalysen zu Kapitel 2, 6, 10 und 11 nur einen Teil der elf Stellen des Buchs (vollständig in Kapitel 25).
- **Regelvorschläge** aus der Arbeit an Kapitel 28–50 (Verdichtung, Einträge zu Menschen und Orten): Vorkommen ohne Namen gehören in `mentions`; ein Eintrag für mehrere Zeiten hat keine Epoche; `r=` nennt die früheste Stelle (prüfbar); lässt ein Entscheid etwas offen, sagt das auch der Eintrag; in Gegenüberstellungen vergleichen beide Seiten dieselbe Sache. Noch nicht in [VERDICHTUNG.md](VERDICHTUNG.md) und [DATENMODELL.md](DATENMODELL.md) aufgenommen.
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.

**2. Mose ist übersetzt (v1.28):** Text, Wortzuordnung, Entscheide, Kernanalysen und Zusammenfassungen bis zur Buchebene, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: der Gottesname in [[EXO.3.14]], der Überfall in der Nacht ([[EXO.4.24-EXO.4.26]]), die Länge des Aufenthalts in Ägypten ([[EXO.12.40]]), das ungeborene Kind ([[EXO.21.22]]), wer auf die zweiten Tafeln schreibt ([[EXO.34.28]]), Masse und Bauteile der Wohnung (Kapitel 26–28 und 36–39) und weitere Stellen.
- **Mundart über den ganzen Bestand festlegen:** «Furcht» oder «Forcht» und «Biispil» oder «Biispiil» (2. Mose hat je die erste Form).

**3. Mose ist ganz übersetzt (v1.25)** und steht in der App: Text, Wortzuordnung, Entscheide, Kernanalysen und Zusammenfassungen bis zur Buchebene, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: die Tiernamen in Kapitel 11, die Hautkrankheiten in 13–14, «Moloch» ([[LEV.18.21]]), ab welchem Sabbat gezählt wird ([[LEV.23.11]]), das Nachholen der Sabbate ([[LEV.26.34]]) und weitere Stellen.
- **Wiedergaben angleichen** nach [UEBERSETZEN.md](UEBERSETZEN.md): פָּדָה «loskaufen» (vorgeschlagen; 2. und 4. Mose haben «auslösen»).
- **Mundart:** In [[GEN.22.14]] steht «Berg» statt «Bärg»; ist das angeglichen, kann `scripts/mundart.py` die Form prüfen.

**4. Mose ist übersetzt (v1.26):** Text, Wortzuordnung, Entscheide, Kernanalysen und Zusammenfassungen bis zur Buchebene, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund zu den Kapiteln, Deutungen, Weiterdenken) als eigener Auftrag.

**5. Mose ist übersetzt (v1.41)** und steht in der App: Text, Wortzuordnung, Entscheide, Kernanalysen und Zusammenfassungen bis zur Buchebene, Menschen und Orte, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: Stellen, an denen der UBS-Bericht eine andere Lesart vorzieht als der Lesetext ([[DEU.27.4]], [[DEU.28.22]], [[DEU.30.16]], [[DEU.31.7]], [[DEU.32.8]], [[DEU.32.43]], [[DEU.33.2]], [[DEU.33.8]] und weitere); die Tiernamen in Kapitel 14; der Schuldenerlass ([[DEU.15.1-DEU.15.2]]); «Tempelprostituierte» ([[DEU.23.17]], betrifft auch 1. Mose 38); wer in [[DEU.10.6-DEU.10.9]] spricht; wer in [[DEU.32.28-DEU.32.35]] gemeint ist.
- **Verweise auf noch nicht übersetzte Bücher prüfen,** sobald 2. Könige übersetzt ist: [[2KI.6.28-2KI.6.29]] in der Kernanalyse zu Kapitel 28. [[JOS.8.30-JOS.8.33]] in Kapitel 27 ist geprüft (v1.43).
- **Wiedergaben angleichen:** פָּדָה heisst hier «loskaufen» / «loschaufe», in 2. und 4. Mose «auslösen».
- **Mundart über den ganzen Bestand festlegen:** «befihlt» oder «befiehlt», «findet» oder «findt», «susch» oder «suscht», «chündet … aa» oder «kündet … aa», «drus» und «druf» oder «druus» und «druuf», «schäre» oder «schääre» (5. Mose hat je die erste Form); danach als Prüfung in `scripts/mundart.py`.
- **Einzelne Stellen in anderen Büchern:** «d Botte» statt «d Bote» (Entscheid in 2. Mose 23), «Büüti» statt «Büüt» ([[EXO.15.9]]), «Wule» statt «Wulle» ([[HEB.9.19]], Entscheid in 3. Mose 19), «Gfääss» statt «Gfäss» (1. Mose 24, 42 und 43, 1. Thessalonicher 4), «sodass» neben «so dass».
- **Werkzeuge:** Ein Leerzeichen vor dem Komma, das durch einen Vermerk in der Wortzuordnung entsteht, meldet das Werkzeug nicht; `figuren.py` könnte prüfen, ob gleichnamige Orte eine Kennung und unsichere Lagen einen Hinweis haben (rund 22 Orte aus 1. bis 4. Mose sind ohne).
- **App, Reiter Urtext, in allen Büchern:** Besteht ein hebräisches Wort aus Vorsilbe und Verb und stehen beide im Deutschen getrennt, zeigt die App darunter nur den ersten Teil ([[DEU.32.8]]: «als» statt «als … voneinander trennte»). Die Zuordnung in den Daten ist vollständig.
- **Regelvorschläge für [VERDICHTUNG.md](VERDICHTUNG.md)** aus den Gesetzen: Eine Bedingung, die über mehrere Abschnitte gilt, in jedem kurz nennen; vorgeschriebene Worte mit «soll sagen»; Aufzählungen nicht mit «alle» zusammenfassen; den Grund beim begründeten Satz lassen; offene Handelnde offenlassen; eine eigene Textart für Lieder und Segenssprüche.

**2. Samuel ist übersetzt (v1.44)** und steht in der App: Text, Wortzuordnung, Entscheide, Kernanalysen und Zusammenfassungen bis zur Buchebene, Menschen und Orte, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: wofür Gott Usa schlägt ([[2SA.6.7]]); «die Weisung für den Menschen» ([[2SA.7.19]]); was David den Philistern abnimmt ([[2SA.8.1]]); «Aram» oder «Edom» ([[2SA.8.13]]); was mit den Bewohnern von Rabba geschieht ([[2SA.12.31]]); um welchen Sohn David trauert ([[2SA.13.37]]) und was er gegenüber Absalom empfindet ([[2SA.13.39]]); «vierzig Jahre» ([[2SA.15.7]]); ob Ziba oder Mefi-Boschet die Wahrheit sagt ([[2SA.16.3]], [[2SA.19.26-2SA.19.27]]); Michal oder Merab ([[2SA.21.8]]); wer Goliat erschlägt ([[2SA.21.19]]); weitere Stellen, an denen der UBS-Bericht eine andere Lesart vorzieht als der Lesetext.
- **Parallelstellen abgleichen,** sobald sie übersetzt sind: [[PSA.18.1-PSA.18.50]] mit [[2SA.22.1-2SA.22.51]], 1. Chronik 11 und 13–21 mit 2. Samuel, dazu die Verweise auf 1. Samuel und 1. Könige in Entscheiden, Kernanalysen und Einträgen zu Menschen.
- **Regelvorschläge für [VERDICHTUNG.md](VERDICHTUNG.md):** rhetorische Fragen bleiben Fragen; Bedingungen und Ankündigungen einer Figur stehen als ihre Worte, nicht als Bericht des Erzählers; Namen statt «sein» oder «er», sobald zwei gemeint sein können (Zusatz zu Regel 17); ein Leitwort muss in der Einheit mehrmals vorkommen, sonst ist es ein Verweis; lange Namenlisten mit erstem und letztem Namen, Einträgen mit eigener Angabe und Summe, alle Namen im Aufbau; Psalmen und Lieder nennen den Sprecher; Zahlen als Gruppenname («die dreissig») bleiben Wörter; Zeitform der Zusammenfassung bei Liedern, die zurückblicken; nennt der Text JHWH als Handelnden oder Grund, bleibt das bis in die Zusammenfassung des Buchs stehen; `reason_de` gibt eine Erfüllung nicht als Befund aus («wie angekündigt»), wenn der Text sie nicht nennt; wechselt jemand die Seite, steht das vor dem Bericht von seinem Tod.
- **Regelvorschläge für Menschen und Orte ([DATENMODELL.md](DATENMODELL.md)):** Was nur eine Figur sagt oder plant, ihr zuschreiben; Beweggründe nur mit Stelle; Gottes Handeln nicht zu «stirbt» verkürzen; Namen aus Listen nicht mit gleichnamigen Handelnden gleichsetzen.
- **Arbeitsweise ([UEBERSETZEN.md](UEBERSETZEN.md)):** Menschen und Orte vor der Prüfung der Verdichtung verknüpfen, sonst gelten geprüfte Kernanalysen als geändert; ändert die leitende Sitzung den Text während der Verdichtung, die Stellen dem Bearbeiter melden.
- **`scripts/mundart.py` soll melden:** «stercher», «ufs», «gstole», «befilt», «staai», «segnet», «Straass», «Ernt», «Siig», «Rückchehr», «föifzä», «töörf», «obwol», «underem», «drei» vor einem Hauptwort, «wien e», «won e», «zuen e», «i alle» vor einem Hauptwort im Dativ, drei gleiche Mitlaute; «leert» (leer machen) soll erlaubt sein. Vorher festlegen: Konjunktiv von «gaa», «choo» und «laa» («göng», «chömi», «löng»), «ratet» oder «raatet».
- **Mundart im Bestand angleichen:** «Büüti» → «Büüt» ([[EXO.15.9]], [[COL.2.8]]), «Ernt» → «Ernte» ([[EXO.22.29]]), «gstole» → «gstohle» (1. Mose 35, 2. Mose 22), weiblicher Artikel «e» vor Vokal ([[EXO.21.10]], [[ROM.5.18]], [[HEB.9.12]], [[HEB.12.16]], [[REV.18.4]]), «zunichte» → «z nüüte» (1. Korinther), «Tänn» sächlich auch in 4. Mose 15 und 18, Rut 3 und 1. Mose 50.
- **Wortzuordnung:** `buch_text.py` könnte melden, wenn «und» als nicht wiedergegeben vermerkt ist, daneben aber «aber» ohne Nummer steht.

**Josua und Richter sind übersetzt (v1.43)** und stehen in der App: Text, Wortzuordnung, Entscheide, Kernanalysen und Zusammenfassungen bis zur Buchebene, Menschen und Orte, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: Stellen, an denen der UBS-Bericht eine andere Lesart vorzieht als der Lesetext; die Zahl in [[JDG.12.6]]; die unterschiedlichen Zahlen in [[JDG.20.15]], [[JDG.20.35]] und [[JDG.20.46]]; «Manasse» oder «Mose» in [[JDG.18.30]]; ob Jiftach seine Tochter opfert ([[JDG.11.39]]).
- **Verweise auf noch nicht übersetzte Bücher prüfen:** [[HOS.2.15]], [[HAB.3.11]], [[1KI.16.34]].
- **Regeln festlegen:** זִמָּה neben נְבָלָה ([[JDG.20.6]], [[LEV.18.17]]); Geba und Gibea; überlieferte Vokale, wenn der UBS-Bericht bei gleichen Buchstaben andere vorzieht ([[JDG.20.45]]); Textart der Lieder ([[EXO.15.1]], [[DEU.32.1]], [[JDG.5.1]]).
- **Mundart festlegen,** mit Belegen aus echten Texten gesammelt: «kei» oder «keis» vor sächlichen Wörtern, «go» oder «zum» nach einer Bewegung, «zeiget» oder «zeigt» als Mittelwort.
- **Menschen und Orte:** Jerusalem und Betlehem gibt es nur als alte Einträge aus dem Bildlexikon, ihr Text steht in `app/lesefluss/welt/orte.txt`, nur auf Deutsch; vorgeschlagene Regel: alle alten Einträge in `figuren_daten/` überführen. «Nicht zu verwechseln mit» steht bei 80 Paaren nur auf einer Seite; `figuren.py` könnte beide Seiten aus einer ableiten. Eine Regel für bekannte Orte ohne Ortsdaten fehlt (Tal Jesreel, Tal Sorek). Noch ohne Eintrag: Aruma, Zalmon, Kirjat-Jearim, Zafon, Megiddo.
- **Zusammenfassung der Geschichtsbücher** ist geprüft und stimmt weiterhin; am übersetzten Text neu schreiben, sobald alle Geschichtsbücher vorliegen.

**Die Apostelgeschichte ist übersetzt (v1.27)** und steht in der App: Text, Wortzuordnung, Entscheide, Lesarten, Kernanalysen und Zusammenfassungen bis zur Buchebene, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: unter anderem [[ACT.1.4]], [[ACT.2.33]], [[ACT.3.20]], [[ACT.4.25]], [[ACT.7.46]], [[ACT.10.36]], [[ACT.12.25]], [[ACT.13.33]], [[ACT.20.28]], [[ACT.26.28]], [[ACT.27.17]] und die Frage, ob die Ämter und Titel (Prokonsul, oberste Beamte, Oberst, Statthalter) so verständlich sind.
- **Mundart im Bestand:** Zwölf Stellen in anderen Büchern haben noch «träte» oder «ufträte» in der Gegenwart, und «Reihe» steht neben «Reie»; vor dem Angleichen die Regel für «Reihe / Reie» festlegen.

**1. und 2. Petrus, Judas und Offenbarung sind übersetzt (v1.29):** Text, Wortzuordnung, Entscheide, Lesarten, Kernanalysen und Zusammenfassungen bis zur Buchebene, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund, Deutungen, Weiterdenken) als eigener Auftrag.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: die Geister im Gefängnis ([[1PE.3.19]]), ob die Taufe «Bitte» oder «Zusage» an Gott ist ([[1PE.3.21]]), «Jesus» rettet das Volk aus Ägypten ([[JUD.1.5]]), die Zahl der Gruppen ([[JUD.1.22]]), «werden aufgedeckt werden» ([[2PE.3.10]]), «der Anfang der Schöpfung Gottes» ([[REV.3.14]]) und weitere Stellen.
- **Mundart festlegen:** «nu» oder «nume» (Matthäus und 1. Mose haben «nu», Lukas «nume»), «ufem» oder «uf em», «Brueder» oder «Brüeder»; danach als Prüfung in `scripts/mundart.py`.

**Römer, 1. und 2. Korinther sind übersetzt (v1.30):** Text, Wortzuordnung, Entscheide, Lesarten, Kernanalysen und Zusammenfassungen bis zur Buchebene, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund zu den Abschnitten, Deutungen, Weiterdenken) als eigener Auftrag; Hintergrund zu den Büchern als Ganzes gibt es schon.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: unter anderem [[ROM.5.12]], [[ROM.8.28]], [[ROM.9.5]], [[ROM.10.4]], [[ROM.11.26]], [[ROM.13.1]], [[ROM.16.1]], [[ROM.16.7]], [[1CO.6.9]], [[1CO.7.21]], [[1CO.7.36-1CO.7.38]], [[1CO.11.3]], [[1CO.11.10]], [[1CO.13.3]], [[1CO.14.34-1CO.14.35]], [[1CO.15.29]], [[2CO.3.14-2CO.3.18]], [[2CO.5.3]], [[2CO.5.19]], [[2CO.5.21]], [[2CO.6.14-2CO.7.1]] und [[2CO.12.7]]. In den Hinweisen zu [[1CO.9.24]], [[1CO.9.25]], [[1CO.10.4]], [[1CO.10.16]], [[1CO.10.25]] und [[1CO.11.20]] stehen Sachangaben, für die noch keine Quelle im Projekt erfasst ist.
- **Lesarten:** Einige Lesarten einzelner Handschriften fehlen im Apparat des SBLGNT, zum Beispiel in [[1CO.15.51]], [[2CO.3.2]], [[2CO.5.12]] und [[2CO.6.11]]; sie stehen im Hinweis beim Vers. Eine Regel, wo solche Lesarten erfasst werden, fehlt noch.
- **Zusammenfassungen darüber:** «Evangelien» nennt noch nicht das Reich Gottes, das Heilen und Jesus als den Christus; das steht in den Zusammenfassungen der Bücher.
- **Mundart festlegen:** «Gebätt» oder «Gebät», «Reihefolg» oder «Reiefolg», «eher» oder «ehner» und der Artikel vor hauptwörtlichen Adjektiven («d Gläubige», aber «di Heilige»); danach als Prüfung in `scripts/mundart.py`.

**Galater, Epheser, Kolosser, 1. und 2. Thessalonicher, 1. und 2. Timotheus, Philemon, Hebräer und Jakobus sind übersetzt (v1.31):** Text, Wortzuordnung, Entscheide, Lesarten, Kernanalysen und Zusammenfassungen bis zur Buchebene, gegengelesen; fachlich und muttersprachlich nicht geprüft. Noch zu tun:
- **Vertiefung** (Hintergrund zu den Abschnitten, Deutungen, Weiterdenken) als eigener Auftrag; Hintergrund zu den Büchern als Ganzes gibt es schon.
- **Fachlich zu klären,** im Entscheid beim Vers vermerkt: «Glaube an Christus» oder «Treue Christi» ([[GAL.2.16]]), die «Elemente der Welt» ([[GAL.4.3]]; [[COL.2.8]]), «alles in Christus zusammenzufassen» ([[EPH.1.10]]), der Satz über die Juden ([[1TH.2.14-1TH.2.16]]), «mit seinem eigenen Leib» ([[1TH.4.4]]), der Mensch der Gesetzlosigkeit und was ihn aufhält ([[2TH.2.3-2TH.2.7]]), die Weisungen an Frauen ([[1TI.2.11-1TI.2.15]]), der Abfall ([[HEB.6.4-HEB.6.6]]), Sara oder Abraham ([[HEB.11.11]]), der Geist, der begehrt ([[JAS.4.5]]) und weitere Stellen.
- **Mundart im Bestand angleichen:** In anderen Büchern stehen noch «emene» statt «eme» (1. Mose 24 und 25, Markus 4), «irer» statt «irere» (unter anderem Matthäus, Markus, Lukas, Rut) und «bin ich» statt «bi ich» (Lukas, Johannes); danach als Prüfung in `scripts/mundart.py`.

**Danach Englisch, amerikanisch und britisch (vorgemerkt, 2026-12-27):** offene Entscheide, Regeln, Werkzeuge und App in [ENGLISCH.md](ENGLISCH.md).

**Vor der Übersetzung des Alten Testaments:**
1. Erledigt (v1.14): Der textkritische Bericht der UBS (HOTTP) liegt mit 4515 Stellen in `data/textual-decisions/`.
2. Erledigt (v1.15): Die Verszählung von Septuaginta, Vulgata, Peschitta und koptischen Texten ist umgerechnet ([BIBELSTELLEN.md](BIBELSTELLEN.md)). Bei 204 von 124 604 Versen ist die Zuordnung unsicher und als unsicher gekennzeichnet.
3. Erledigt (v1.15): Regel für strittige Stellen, `PROC-UEBERSETZUNG@1.4` ([PROZESSE.md](PROZESSE.md)). Rut, Jona und Obadja sind noch nach der früheren Regel übersetzt; ihre 26 Stellen im UBS-Bericht sind bei der nächsten Überarbeitung zu beurteilen.
4. Erledigt (v1.16): Die Texte vom Toten Meer liegen für alle 36 Bücher vor, die in der Quelle vorkommen (317 Texte aus 262 Handschriften). 1 Chronik, Nehemia und Ester fehlen dort.

**Später möglich, ohne die Übersetzung zu blockieren:** Antworten von INTF, Bibelgesellschaft und Oxford; Kontextquellen ([KONTEXTQUELLEN.md](KONTEXTQUELLEN.md)). Was neue Quellen dann auslösen: [QUELLEN-NACHTRAGEN.md](QUELLEN-NACHTRAGEN.md).

**Nicht geprüft:** Alle neuen Texte sind ungeprüft übernommen, keine Ausgabe und keine Handschrift wurde verglichen. Die App zeigt sie noch nicht.

## Gesichert und vorhanden
- **Matthäusevangelium ganz** (v0.66): Übersetzung Hochdeutsch und Züritüütsch mit Wortzuordnung, Entscheidungen, Lesarten (Apparat und automatische Kollation), Studieninhalte, Kapitel-Zusammenfassungen und Bilder in beiden Stilen. Ungeprüfter KI-Entwurf mit KI-Gegenlesung und Begriffsabgleich. Offen: Mundart muttersprachlich prüfen; fachliche Prüfung; antike Quellen seit v0.67 von der KI nachgeschlagen (`source_check`; 1 Angabe nicht nachprüfbar, 3 teilweise, einige nur über Sekundärquellen) – fachliche Prüfung steht aus. Dieselbe Quellenprüfung für Markus, Johannes und die übrigen Bücher ist noch offen.
- **App als Hauptrichtung** (`app/bible/`, v0.13): die ganze Bibel auf sieben Ebenen fortlaufend lesen und vertiefen; ungestörtes Vollbild mit ausblendenden Leisten; Lesarten, Erklärungen und Quellen als Blätter auf Wunsch; Urtext nur im Modus «Urtext und Details»; deutsche Stellenangaben; Farben nach System. Navigationsgerüst und 83 Zusammenfassungen liegen jetzt in `data/navigation/` und `data/summaries/` (Entwürfe, ungeprüft). Ausgearbeitet ist Markus 3,20–35; sonst fehlt der Bibeltext. Details und Grenzen: [LESETIEFE-PROTOTYP.md](../archive/bilder-2026-12/docs/LESETIEFE-PROTOTYP.md).
- **Hintergrund damals** (v0.14): 13 Notizen zu Mk 3,20–35 in `data/background/`, in der App pro Vers, pro Abschnitt und optional im Text. Ungeprüfte Entwürfe; die zitierten ausserbiblischen Fundstellen sind noch nicht am Originaltext nachgeprüft.
- **Lesarten bis zur Quelle** (v0.15): Transkriptionen der sechs ältesten Handschriften für Markus (א, A, B, C, D, W; CNTR, CC BY-SA 4.0) und fünf Ausgabentexte importiert; maschinelle Zuordnung zu den 28 Variantenstellen in Mk 3,20–35 (Abgleich mit dem SBLGNT-Apparat: 50 von 52 Ausgaben-Zuordnungen stimmen; 3,20 RP ist ein echter Unterschied zwischen SBLGNT-Apparat und CNTR-Text). Im App pro Lesart ein Blatt «Bis zur Quelle» mit Wortbedeutungen, Handschriften, Ausgaben, Entstehungserklärungen und Sicherheit.
- **Vaterunser** (v0.16): Mt 6,5–15 und Lk 11,1–4 ausgearbeitet wie Mk 3,20–35 (Übersetzung, Lesarten bis zu Handschriften, Papyri und Amuletten, Wortzuordnung, Befunde, Deutungen, Hintergrund, Anwendung). Matthäus und Lukas vollständig als griechischer Text mit Annotation und Apparat vorhanden. Alles fachlich ungeprüft.
- **Züritüütsch** (v0.27): zweite Übersetzungsschicht aus dem Urtext für alle ausgearbeiteten Stellen, in der App umschaltbar; Mundart noch nicht muttersprachlich geprüft. Wortzuordnung für Mk 3 in Mundart noch offen.
- **Lokalisierungen** (v0.29): alle erklärenden Inhalte der ausgearbeiteten Abschnitte und alle Zusammenfassungen in Züritüütsch als eigene `localization`-Datensätze mit Quellen-Fingerabdruck; veraltete Übersetzungen werden gemeldet und nicht ausgeliefert. Offen: Bedienung, Buch- und Gruppennamen übersetzen.
- **Johannesevangelium ganz** (v0.44): Übersetzung, Wortzuordnung, Handschriften inkl. 𝔓66/𝔓75/𝔓52, Studieninhalte; ungeprüfter KI-Entwurf mit KI-Gegenlesung, Literaturangaben der Studien noch nicht nachgeschlagen, Mundart nicht muttersprachlich geprüft.
- **Jona, 1–3 Johannes, Markus ganz** (v0.40) und **Wörterbuch, Ausgaben je Wort, Ketiv/Qere** (v0.39): ungeprüfte KI-Entwürfe mit KI-Gegenlesung; Mundart nicht muttersprachlich geprüft.
- **Texte vom Toten Meer** (v0.38, erweitert v0.67, nicht kommerzielle Schicht): Rut, Jona, Obadja, Jesaja (22 Rollen, darunter 1QIsaᵃ mit 1290 Versen) und Psalmen (40 Rollen, darunter 11QPsᵃ) mit maschinellem Vergleich zum WLC; in noch nicht übersetzten Büchern als Zeichen «Rolle» am Vers. Offen: weitere Bücher bei Bedarf (z. B. Genesis, Deuteronomium, Samuel); Abgleich am Faksimile; Septuaginta nach CATSS-Erklärung; NTVMR nach Antwort des INTF.
- **Rut und Philipper** (v0.35): ganz aus dem Urtext übersetzt (Hochdeutsch, Züritüütsch, Wortzuordnung, Entscheidungen, Studieninhalte); Philipper mit 𝔓46. Ungeprüfte KI-Entwürfe (nur KI-Gegenlesung). Offen wie bei Obadja: freie textkritische Daten zum Alten Testament. Umrechnung der Verszählung seit v0.36 umgesetzt, alle AT-Bücher importierbar.
- **Titus und Obadja als Muster für ganze Bücher** (v0.33): Titus vollständig aus dem Griechischen (Text, Varianten, Handschriften inkl. 𝔓32, Übersetzung Hochdeutsch und Züritüütsch mit Wortzuordnung, Entscheidungen, Studieninhalte, Hintergrund auf Buchebene); Obadja als erster hebräischer Text (WLC/MACULA Hebrew, Übersetzungen mit Wortzuordnung auf Morphem-Ebene, Studieninhalte). Ungeprüfte KI-Entwürfe (nur KI-Gegenlesung). Offen: freie textkritische Daten für Obadja (Qumran, LXX, Apparat), Handschriften-Abgleich am Faksimile, muttersprachliche Prüfung der Mundart, Gottesname in Mundart abschliessend festlegen.
- **Hintergrund der oberen Ebenen** (v0.32): Bibel, Testamente und alle zehn Buchgruppen, Hochdeutsch und Züritüütsch. Hintergrund je Buch für alle 66 Bücher (v0.34). Offen: fachliche Prüfung, Prüfung der zitierten Quellen am Originaltext.
- **Skalierung** (v0.31): App in Kern und nachladbare Pakete je Buch und Sprache; Stellen im Fliesstext als sprachneutrale Marken; neutrale Feldnamen; Versifikationsdaten (TVTMS). Umrechnung hebräisch → KJV umgesetzt (v0.36). Offen: Umrechnung für Septuaginta und Vulgata, Buchnamen je Sprache, SQLite-Projektion für Suche über alle Daten.
- **Navigator und Querverweise** (v0.23): hierarchische Navigation, 344 799 Querverweise (OpenBible.info), verlinkte Stellen mit Rücksprung. Offen: Lesetext für Sprungziele ausserhalb der ausgearbeiteten Stellen. **Entscheid 2026-10-13 (Andi Neck):** Der Lesetext geht immer vom Urtext aus (eigene Übersetzungsschichten aus Griechisch bzw. Hebräisch); Luther 1912 und Elberfelder 1905 dienen nur dem Vergleich, nicht als Ersatz-Lesetext. Wo noch keine Übersetzung aus dem Urtext vorliegt, bleibt es bei den Zusammenfassungen.
- **Übersetzungsentscheidungen** (v0.18): für die Vaterunser-Verse gekennzeichnet (wörtlich, angepasst, Deutung, Tradition) und mit Luther 1912 und Elberfelder 1905 verglichen. Für Mk 3,20–35 noch nicht nachgetragen.
- **Umschrift und Anhören** (v0.17): griechische Wörter in lateinischer Umschrift und per Gerätestimme anhörbar; Hebräisch vorbereitet.
- v0.16: 3367 Datensätze im freien Kern.
- Alle Originalpakete v0.1–v0.5; rekonstruierte Git-Historie mit je einem Snapshot.
- **Entfernt (v0.67):** Studienprototyp Mk 3,20–35 (früher `app/prototype/`, nur noch in der Git-Historie); seine Inhalte sind in der App aufgegangen. Stand v0.10, für allgemeine Leser: Überblick (gezeichnete Verschachtelung der drei Szenen), Lesen (deutscher Text; abweichende Lesarten auf Wunsch, in einfacher Sprache mit Bezeugung), Vertiefen (Was steht da? Wie kann man es verstehen? Was kann es heute bedeuten?), Studienpfad, Einstellungen (Lesarten, Urtext-Modus, Schriftgrösse, Hell/Dunkel). Griechisch, Wort für Wort, Grammatik und alle Apparatstellen nur im Modus «Urtext und Details». Erzeugt mit `scripts/build_prototype.py` nur aus Daten des freien Kerns.
- v0.9: 1032 Datensätze; neu Gliederung Mk 3,20–35 (Texteinheiten, Befund, Deutung mit Gegenargument) und deutsche Arbeitsübersetzung 3,20–21 und 3,31–35 (ohne Wortzuordnung).
- v0.8: 1025 Datensätze im freien Kern, darin 6 Tags; Studienschicht `data-nc/` angelegt (leer).
- **Ganzes Markusevangelium**: SBLGNT-Text (11 286 Wörter, je Kapitel ein Token-Set) mit MACULA-Greek-Annotation (Lemma, Morphologie, Syntaxrolle, Referenten, Glossen; CC BY 4.0). SBLGNT und MACULA stimmen in allen Wortgrenzen überein; eine Akzentabweichung (7,27) protokolliert.
- **929 Variantenstellen** auf Editionsebene für Markus; 1 Apparateintrag (7,21–22, versübergreifend) nicht sicher zuordenbar und daher nicht importiert (`reports/sblgntapp-MRK-nicht-zugeordnet.json`).
- **Gesichertheitsbewertung** als Datentyp mit erster Methode «Übereinstimmung der Editionen» ([GESICHERTHEIT.md](GESICHERTHEIT.md)).
- **Vollständige deutsche Arbeitsübersetzung Mk 3,22–30** mit Zuordnung aller 140 Tokens und Anmerkungen zu Grammatik und Alternativen (KI-Entwurf, von einem zweiten KI-Durchgang gegengelesen, fachlich ungeprüft).
- MorphGNT-Annotation Mk 3,22–30 (Pilot, CC BY-SA) als eigene Schicht neben MACULA erhalten; die beiden Annotationen unterscheiden sich stellenweise (z. B. αἰωνίου in 3,29: MorphGNT Genitiv Neutrum; bei MACULA nennt der Morphologiecode `A-GSF` Femininum, das Feld «gender» aber Neutrum — auch innerhalb einer Quelle widersprüchlich) — ein Beispiel für nebeneinander gezeigte Unterschiede.
- **Einheitliche Bibelstellen** nach [BIBELSTELLEN.md](BIBELSTELLEN.md), mit Werkzeug `scripts/refs.py`; alle bestehenden Daten migriert und protokolliert.
- Variantenstellen Mk 3,29: Sünde/Gericht und ist/wird sein, als vorläufige Forschungsdaten.
- Revidierbare textkritische Entscheidung; eigene deutsche Arbeitsübersetzung; teilweise Wort-/Phrasenalignments.
- Quellenhinweise, alternative Interpretationen, Prinzip, heutige Anwendung, Kontexte, Parallelstellen und offene Frage.
- Validator für Schema, IDs, Tags, Verweise, Lesarten und Bibelstellen; synthetische Importtests im echten MorphGNT-Format.

## In v0.6 behobene technische Lücken
1. Validator lädt jetzt das Schema und prüft Verweise sowie Bibelstellen (vorher nur vier Feldnamen, IDs und Tags).
2. Schema und Daten sind konsistent: Typnamen `study`/`text_unit`, alle Typen und Statuswerte im Schema.
3. Die Pilotstudie führt alle Ergebnisse in `outputs`.
4. Der Importer erwartete ein falsches Referenzformat (`6203xx` statt `0203xx`) und hätte die echte Datei immer abgelehnt; behoben, Quelle mit Upstream-Commit wird im Datensatz festgehalten.

## Weiterhin offene technische Lücken
1. Typspezifische Schemas fehlen; der Validator prüft nur die gemeinsamen Felder.
2. Ob ein Vers existiert, wird nicht geprüft (keine Versifikationstabelle).
3. Quellen-, Review- und Zeitmetadaten sind uneinheitlich und lückenhaft.
4. Typspezifische Prüfungen für Annotationen (z. B. gültige Morphologiecodes) fehlen.
5. Kein automatischer Test für die Importer `import_sblgnt_book.py` und `import_sblgnt_apparatus.py` (sie prüfen die Quellen beim Import selbst).
6. Erledigt (v0.40): Kürzerer Markusschluss (in 16,8) und längerer Schluss 16,9–20 sind übersetzt, in ⟦ ⟧ gesetzt und als spätere Ergänzungen erklärt.
7. Der Apparateintrag 7,21–22 liesse sich mit versübergreifenden `base_tokens` eindeutig zuordnen; noch nicht umgesetzt.

## Befunde aus dem Import
- Die alte Arbeitstranskription von Mk 3,29–30 weicht nur in einem Wort von SBLGNT ab: `ἀλλ’` statt `ἀλλὰ` (3,29). Vergleich: `reports/compare-TEXT-MRK-003-029-030-WORKING-vs-SBLGNT.json`. Die Transkription bleibt als historischer Arbeitsstand erhalten.
- SBLGNT markiert in 3,29 `ἁμαρτήματος` als Variantenstelle; das stimmt mit `VAR-MRK-003-029-001` überein. Die weiteren SBLGNT-Variantenstellen in 3,25–28 sind seit v0.7 auf Editionsebene erfasst (`VAR-SBLGNTAPP-*`).
- Zeugenangabe zu prüfen: `VAR-MRK-003-029-001` führt Ephraemi (C) bei κρίσεως. **Neu (v0.15):** Die CNTR-Transkription von C liest ἁμαρτίας, als unsicher markiert (Wort «by vid» ergänzt); die Arbeitsnotiz bleibt unverändert erhalten, die App zeigt die Abweichung an. Nach dem Gegenlesen besteht der Verdacht, dass C* ἁμαρτίας und erst ein Korrektor (C²) κρίσεως liest. Am kritischen Apparat bzw. NTVMR prüfen und ggf. Korrekturschichten trennen.
- `VAR-SBLGNTAPP-MRK-003-029-01` (nur ἁμαρτήματος) und `VAR-MRK-003-029-001` (αἰωνίου ἁμαρτήματος) betreffen dieselbe Stelle mit unterschiedlicher Abgrenzung.
- Die Art der Abweichung (Umstellung, Auslassung, Ersetzung) ist bei Apparatlesarten noch nicht klassifiziert (`unclassified`).
- Die Glossen von R1 (`ἁμαρτήματος`) und R3 (`ἁμαρτίας`) in `VAR-MRK-003-029-001` lauten beide «ewiger Sünde»; der Unterschied ist sprachlich noch zu beschreiben.

## Fachlich noch offen
- Eigene Prüfung der berichteten Lesarten an Primärmaterial und kritischem Apparat einschliesslich Korrekturschichten.
- Fachliche Prüfung der importierten Morphologie/Lemmata für die Perikope.
- Fachliche Prüfung der Arbeitsübersetzung und Wortzuordnung Mk 3,22–30.
- Präzise wissenschaftliche Fundstellen, weitere Gegenargumente und eigenständige Kontextanwendungen.
- Kritische Prüfung des abgeleiteten Prinzips: Es enthält stärkere Begriffe als die begrenzte Beobachtung zum Wissen der Schriftgelehrten. Diese Ableitung ist nicht allein durch den Pilotbestand abgesichert.

## Nächster Meilenstein (Vorschlag)
Rückmeldungen zur App auf echten Geräten; natürliche Gliederung (Abschnitte nach Gedankengängen) statt technischer Fünf-Vers-Blöcke; Abgleich der KJV-Testzählung mit einem Versifikationsmodell (STEPBible TVTMS); freier deutscher Lesetext über Markus 3 hinaus; kommunikative (leicht verständliche) Übersetzungsschicht als Alternative zur wörtlichen; Wortzuordnung für 3,20–21 und 3,31–35; Handschriftenbelege aus der NTVMR-API (CC BY 4.0) als zweite Bewertungsmethode; Zeugenangabe Ephraemi (C) in Mk 3,29 klären; Versifikationsmodell auf Basis von STEPBible TVTMS; typspezifische Schemas.

## Danach
- **Vorlesen mit neuronalen Stimmen (vorgemerkt, Andi Neck 2026-10-14):** Texte einmalig mit einem Cloud-Dienst (z. B. Azure Neural, de-CH) vertonen und als Audiodateien je Abschnitt ablegen; braucht Konto/API-Schlüssel, Kostenberechnung vorab, Ablage ausserhalb des Git-Repos, automatische Neuvertonung bei Textänderungen. Züritüütsch damit nicht abgedeckt (verfügbare Mundart-Stimmen erst prüfen). Bis dahin: Gerätestimmen (v0.50).
Primärbelege; standardisierte Revisions-/Reviewmetadaten; Versifikationsmodell; SQLite-Projektion; anschliessend eine Oberfläche auf der stabilisierten Datenbasis. Technische Produktentscheidungen bleiben offen.
