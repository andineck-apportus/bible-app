# Changelog

Änderungen am Bibel-Wissensfundus. Die Einträge v0.1–v0.5 sind aus den vorhandenen Paketen rekonstruiert; sie sind keine Behauptung über ursprüngliche Veröffentlichungsdaten. Alle fünf Pakete wurden am 8. Oktober 2026 nach GitHub übernommen. Der aktuelle Einstieg und die Bedienung stehen in [README.md](README.md), offene Arbeiten in [Status und Roadmap](docs/STATUS-UND-ROADMAP.md).

## v1.98 — 2027-01-02 — Johannes auf Züritüütsch neu gefasst

- **Das ganze Johannesevangelium** ist auf Züritüütsch nach «Lesefluss zuerst» und «Klar oder gedeutet» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4) direkt aus dem griechischen Text neu entstanden: 857 von 878 Versen lauten anders. Der hochdeutsche Lesetext ist Zeichen für Zeichen gleich geblieben.

| Stelle | vorher | jetzt |
|---|---|---|
| [[JHN.3.16]] | Dänn so hät Gott d Wält gliebt, dass er de einzig Sohn gää hät, damit jede, wo a ihn glaubt, nöd verlore gaat, sondern ewigs Läbe hät. | Gott hät d Wält eso gliebt, dass er de einzig Sohn gää hät: Jede, wo a ihn glaubt, söll nöd verlore gaa, sondern s ewig Läbe haa. |
| [[JHN.6.19]] | … föifezwänzg oder driissg Stadie … | … öppe föif Kilometer … |
| [[JHN.15.5]] | Ich bi de Wiistock, ir sind d Schoss. … dänn ohni mich chönd ir nüüt mache. | Ich bi de Wiistock, ir sind d Zweig. … Ohni mich chönd ir nämli nüüt tue. |

- **Tageszeiten und Masse** stehen nach dem Sinn: «öppe am vieri» ([[JHN.1.39]]), «öppe am Mittag» ([[JHN.4.6]], [[JHN.19.14]]), «öppe hundert Liter» je Krug ([[JHN.2.6]]), «öppe hundert Meter» ([[JHN.21.8]]). Die Angabe des Urtexts und die andere Zählung der Stunden ab Mitternacht stehen beim Vers.
- **Nahe am Urtext, wo es eine Deutung wäre:** In [[JHN.9.24]] steht nur «Gib Gott d Ehr!»; dass man es auch als Aufforderung zur Wahrheit versteht, steht beim Vers. Ebenso gingen in Kapitel 1 bis 13 achtzehn Verse zurück zum Wortlaut.
- **Nachgeführt** sind 863 von 1251 Erklärtexten zu Johannes: Zusammenfassungen, Kernaussagen, Befunde, Deutungen, Hintergründe und Fragen zum Weiterdenken, dazu ein Zitat bei den Häusern (Orte).
- **Im Hochdeutschen aufgefallen:** Einige Erklärtexte zu Johannes weichen vom Lesetext ab. Sie sind nicht geändert und stehen mit Fundstelle in der [Roadmap](docs/STATUS-UND-ROADMAP.md), ebenso die Mundartformen ohne Regel.
- **Werkzeug:** `auftrag.py fertig` verlangt einen Abschnitt nicht mehr unter den Teilen des Kapitels, wenn die Kernanalyse ihn unter `omitted_de` ausnimmt ([[JHN.7.53]] gehört zu [[JHN.7.53-JHN.8.11]]).
- **Geprüft:** Text und Erklärtexte hat je eine weitere Instanz gegengelesen; zwei Instanzen haben [[JHN.20.1-JHN.20.18]] blind mit der alten Fassung verglichen und die neue vorgezogen; drei genauere Wendungen der alten sind übernommen. Muttersprachlich und fachlich ist nichts geprüft.

## v1.97 — 2027-01-02 — Lukas auf Züritüütsch neu gefasst

- **Das ganze Lukasevangelium** ist auf Züritüütsch nach «Lesefluss zuerst» und «Klar oder gedeutet» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4) direkt aus dem griechischen Text neu entstanden: 1139 von 1149 Versen lauten anders. Der hochdeutsche Lesetext ist Zeichen für Zeichen gleich geblieben.

| Stelle | vorher | jetzt |
|---|---|---|
| [[LUK.2.7]] | und si hät ire Sohn überchoo, de Erschtgebore. Und si hät en i Windle gwicklet und hät en in e Fuetterchrippe gleit … | Si hät ire Sohn uf d Wält bracht, de Erschtgebore. Si hät en i Windle gwicklet und in e Chrippe gleit … |
| [[LUK.9.24]] | Wär nämli sis Läbe rette wott, dä verlüürt s; wär aber … | Wär sis Läbe wott rette, dä verlüürt s. Aber wär … |
| [[LUK.15.17]] | Da isch er zue sich choo … Wie vili Taglöhner vo mim Vatter händ Brot im Überfluss, ich aber gaa da vor Hunger zgrund! | Da isch er i sich gange … Wie vil Taglöhner vo mim Vatter händ meh als gnueg Brot, und ich chume da vor Hunger um! |
| [[LUK.23.44]] | Und es isch scho öppe di sächst Stund gsii … bis zur nüünte Stund | Es isch scho öppe am Mittag gsii … bis am drü |

- **Nachgeführt** sind 1014 von 1649 Mundarttexten zu Lukas und zum Vaterunser: Zusammenfassungen, Kernaussagen, Befunde, Deutungen, Hintergründe und Fragen zum Weiterdenken. Dazu Zitate aus Lukas in vier Texten zu Matthäus und in den Anmerkungen zu [[MAT.11.19]], [[MAT.24.51]] und [[1CO.11.24]].
- **Schreibungen nach bestehender Regel angeglichen:** `Biispil`, `nüünt` und `sächst` in den Anmerkungen zu Matthäus und Markus.
- **Ergänzt im Hochdeutschen,** ohne Änderung am Text: die Wortzuordnung in [[LUK.11.1]] und die befolgten Lesarten in Kapitel 24. Damit hat in der ganzen Bibel jedes Wort des Urtexts eine Angabe ([LESEFLUSS.md](docs/LESEFLUSS.md), Regel 72).
- **Im Hochdeutschen aufgefallen:** Einige Zusammenfassungen und Erklärtexte zu Lukas weichen vom Lesetext ab. Sie sind nicht geändert und stehen mit Fundstelle in der [Roadmap](docs/STATUS-UND-ROADMAP.md), ebenso die Mundartformen, für die noch eine Regel fehlt.
- **Ladegrösse:** Die erste Ansicht von Markus 4 wächst auf 374,4 kB; die Grenze liegt bei 375 kB ([PAKETE.md](docs/PAKETE.md)).
- **Werkzeuge:** Lukas liegt in `scripts/authoring/texte_daten/LUK/`. `buch_text.py` schreibt bei einem Datensatz mit einem einzigen Vers die Stelle ohne Bereich (`LUK.11.1`). `auftrag.py fertig` findet die Kapitelzusammenfassung auch dort, wo sie in der Texteinheit des ganzen Kapitels steht.
- **Geprüft:** Text und Erklärtexte hat je eine weitere Instanz gegengelesen; zwei Instanzen haben [[LUK.10.25-LUK.10.37]] blind mit der alten Fassung verglichen und die neue vorgezogen. Muttersprachlich und fachlich ist nichts geprüft.

## v1.96 — 2027-01-02 — Apostelgeschichte auf Züritüütsch neu gefasst

- **Die ganze Apostelgeschichte** ist auf Züritüütsch nach «Lesefluss zuerst» und «Klar oder gedeutet» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4) direkt aus dem griechischen Text neu entstanden: 987 von 1003 Versen lauten anders. Der hochdeutsche Lesetext ist Zeichen für Zeichen gleich geblieben.

| Stelle | vorher | jetzt |
|---|---|---|
| [[ACT.2.37]] | … «Was söled mer tue, ir Brüeder?» | … «Brüeder, was söled mer mache?» |
| [[ACT.3.1]] | De Petrus und de Johannes sind aber zum Tempel ufegange, uf d Stund vom Gebät, di nüünt. | Am drü, zur Ziit vom Gebät, sind de Petrus und de Johannes in Tempel ufegange. |
| [[ACT.10.34]] | De Petrus hät aber de Mund ufgmacht … dass Gott nöd uf s Aaseh vo de Person luegt. | De Petrus hät aagfange z rede: … dass Gott nöd druf luegt, wär öpper isch. |

- **Nachgeführt** sind 329 von 415 Erklärtexten: Zusammenfassungen, Kernaussagen, Hintergrund zum Buch, Menschen und Orte. Dazu ein Zitat in den Fragen zum Weiterdenken über die ganze Bibel und eines in der Liste aller Menschen ([[ACT.1.8]], [[ACT.20.4]]). Fünf Mundartnamen heissen jetzt wie im Lesetext, zum Beispiel «Di wichtigschte Manne vo de Jude z Rom».
- **Im Hochdeutschen aufgefallen:** Einige Zusammenfassungen und Einträge zu Menschen und Orten weichen vom Lesetext ab. Sie sind nicht geändert und stehen mit Fundstelle in der [Roadmap](docs/STATUS-UND-ROADMAP.md), ebenso die Mundartformen, für die noch eine Regel fehlt.
- **Geprüft:** Text und Erklärtexte hat je eine weitere Instanz gegengelesen; zwei Instanzen haben [[ACT.16.25-ACT.16.34]] blind mit der alten Fassung verglichen und die neue vorgezogen. Muttersprachlich und fachlich ist nichts geprüft.

## v1.95 — 2027-01-02 — Urtext: auch weggelassene Wörter haben eine Angabe

- **Kein Wort im Urtext bleibt leer** (Auftrag Andi Neck 2027-01-02, [LESEFLUSS.md](docs/LESEFLUSS.md), Regel 72), in Züritüütsch und Hochdeutsch. Beispiel [[MRK.14.69]] auf Züritüütsch:

| Urtext | vorher | jetzt | beim Antippen |
|---|---|---|---|
| καὶ | leer | (und) | Bindewort; verbindet nur, da fangt en neue Satz aa |
| ἤρξατο | leer | (hät aagfange) | Wort mit Inhalt; auf Hochdeutsch hier: «fing … an» |
| ὅτι | leer | (dass) | Bindewort; leitet di direkt Red ii |

- **Woher die Angabe kommt:** aus unserer eigenen Übersetzung derselben Sprache, beim Bau gezählt: wie wir dasselbe Wort sonst meistens wiedergeben ([DATENMODELL.md](docs/DATENMODELL.md)). Sie sagt nicht, was das Wort an dieser Stelle heissen muss. An den Daten und am Bibeltext ändert sich nichts.
- **Zeichen ohne eigene Bedeutung** wie das hebräische אֵת sind als solche bezeichnet und erklärt.
- **Zusammen übersetzte Wörter** stehen in einem Feld, die Übersetzung einmal darunter («de Mänschesohn» für vier griechische Wörter, [[MRK.10.45]]). Die Linie aus dem ersten Wurf ist nach der Rückmeldung von Andi Neck noch am selben Tag weggefallen (Regel 72c).
- **Hebräische Wörter zeigen alle ihre Teile.** Bisher stand bei zusammengesetzten Wörtern nur der erste da, in [[GEN.1.1]] «Im» statt «Im Anfang». Das betraf rund 83 000 Wörter je Sprache.
- **Aufgefallen:** Zu [[LUK.11.1]] fehlt die Wortzuordnung in beiden Sprachen; die App sagt das jetzt ([Roadmap](docs/STATUS-UND-ROADMAP.md)).
- **Geprüft:** alle verschiedenen Angaben je Testament und Sprache durchgelesen (41 bis 88), die Bedienung in Chromium. Nicht geprüft: fachlich, muttersprachlich, mit Bildschirmleser.

## v1.94 — 2027-01-02 — Markus: fünf Mundartformen und berichtigte Erklärtexte

- **Fünf Formen für die Mundart entschieden** (Andi Neck 2027-01-02, [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4, Nr. 30 bis 34) und in neun Versen angewendet, je mit Wortzuordnung und gegengelesen:

| Stelle | vorher | jetzt |
|---|---|---|
| [[MRK.10.40]], [[MAT.20.23]] | das chan ich nöd vergää. Das ghört dene, wo … | das cha nöd ich bestimme. Deet sitzed die, wo … |
| [[MRK.2.2]], [[MRK.4.33]] | s Wort gseit | s Wort wiitergää |
| [[PHP.1.14]] | s Wort ohni Angscht z säge | s Wort ohni Angscht wiiterzgää |
| [[MRK.11.24]] | um was ir bätted und bitted | um was ir im Gebät bitted |
| [[MRK.14.21]], [[MAT.26.24]] | wo dur ihn de Mänschesohn usgliferet wird | wo de Mänschesohn dur ihn usgliferet wird |
| [[MAT.18.7]] | wo dur ihn anderi z Fall chömed | wo anderi dur ihn z Fall chömed |

- **Hochdeutsche Zusammenfassungen und Erklärtexte zu Markus berichtigt,** wo sie vom Lesetext abwichen, in der Mundart dort, wo sie denselben Fehler hatte. Zum Beispiel fallen die Sterne vom Himmel, statt sich zu verfinstern ([[MRK.13.25]]), die Jünger sprechen darüber, wer der Grösste sei, statt zu streiten ([[MRK.9.34]]), und der Zorn in [[MRK.1.41]] steht jetzt auch in der Zusammenfassung.
- `python3 scripts/mundart.py --neufassung` nennt vier der fünf Formen zum Ansehen.
- Der hochdeutsche Lesetext bleibt gleich. Muttersprachlich und fachlich ist nichts geprüft.

## v1.93 — 2027-01-02 — Markus auf Züritüütsch neu gefasst

- **Das ganze Markusevangelium** ist auf Züritüütsch nach «Lesefluss zuerst» und «Klar oder gedeutet» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4) direkt aus dem griechischen Text neu entstanden: 667 von 673 Versen lauten anders. Der hochdeutsche Lesetext ist Zeichen für Zeichen gleich geblieben.

| Stelle | vorher | jetzt |
|---|---|---|
| [[MRK.3.21]] | … si händ nämli gseit: «Er isch nüme bi Troscht.» | … Si händ nämli gseit: «Er isch vo Sinne.» |
| [[MRK.5.34]] | … Tochter, din Glaube hät dich grettet; gang in Fride und bis gheilt vo dinere Plag! | … Tochter, din Glaube hät dich grettet. Gang im Fride und bis gsund, frei vo dinere Plag! |
| [[MRK.15.34]] | Und i de nüünte Stund hät Jesus mit luuter Stimm grüeft: … für was häsch du mich verlaa? | Und am drü hät Jesus luut gschroue: … wieso häsch du mich verlaa? |

- **Nachgeführt** sind 593 von 1032 Erklärtexten zu Markus: Zusammenfassungen, Kernaussagen, Befunde, Deutungen, Hintergründe und Fragen zum Weiterdenken. Dazu Zitate aus Markus in 14 Texten zu Matthäus und Johannes, bei einem Ort und in zwei Anmerkungen zu Sacharja und Maleachi.
- **Ergänzt im Hochdeutschen,** ohne Änderung am Text: die Wortzuordnung in [[MRK.3.20-MRK.3.21]] und [[MRK.3.31-MRK.3.35]] und die befolgten Lesarten in Kapitel 3 und 7.
- **Im Hochdeutschen aufgefallen:** Einige Zusammenfassungen und Erklärtexte zu Markus weichen vom Lesetext ab. Sie sind nicht geändert und stehen mit Fundstelle in der [Roadmap](docs/STATUS-UND-ROADMAP.md).
- **Ladegrösse:** Die App lädt die Kommentare aus ihrem Stil nicht mehr mit (2,9 kB weniger); die erste Ansicht von Markus 4 bleibt damit unter der Grenze von 375 kB ([PAKETE.md](docs/PAKETE.md)).
- **Werkzeuge:** Markus liegt in `scripts/authoring/texte_daten/MRK/`. `buch_text.py MRK --begriffe` bricht nicht mehr ab, wenn eine frühere Zuordnung in einer grösseren aufgegangen ist.
- **Geprüft:** Text und Erklärtexte hat je eine weitere Instanz gegengelesen; zwei Instanzen haben [[MRK.5.25-MRK.5.34]] blind mit der alten Fassung verglichen und die neue vorgezogen. Muttersprachlich und fachlich ist nichts geprüft.

## v1.92 — 2027-01-02 — Klar oder gedeutet: im Zweifel nahe am Urtext

- **Neue Grundregel für die Mundart** (Entscheid Andi Neck 2027-01-02, `PROC-MUNDART@3.1`, [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4): Ist der Sinn sicher, steht der heutige Ausdruck. Wird es eine Deutung, bleibt der Text nahe am Urtext, und die Deutungen stehen beim Vers. Alle 233 als deutend bezeichneten Entscheide der acht neu gefassten Bücher sind daraufhin mit dem Hochdeutschen verglichen; vier Verse gingen zurück zum Wortlaut, dazu eine falsche Form:

| Stelle | vorher | jetzt |
|---|---|---|
| [[MAT.5.3]] | Selig sind die, wo vor Gott arm sind | Selig sind di Arme im Geischt |
| [[MAT.12.33]] | Säged entweder, de Baum seig guet und sini Frucht au … | Mached entweder de Baum guet und sini Frucht guet … |
| [[MAT.13.28]] | dass mer s gönd go jäte | dass mer gönd go jäte |
| [[MAT.17.20]] | Wänn ir Glaube händ, nur so gross wien es Sänfchorn | Wänn ir en Glaube händ wien es Sänfchorn |
| [[PHP.1.27]] | für de Glaube as Evangelium | für de Glaube vom Evangelium |

- **Festgelegt für die Neufassung** (Nr. 23 bis 29): Tageszeiten nach heutiger Uhr, Längen in Meter und Kilometer, `Fülli` und `Füli`, `de Elände`, `la ghöre`, `go jäte`, `Matrose` oder `Seelüüt`. Die übrigen Bücher bekommen sie mit ihrer Neufassung.
- **Was ist eine Tenne?** Eine Worterklärung steht neu unter «Damals» bei allen Versen mit Tenne oder Dreschplatz, in beiden Sprachen. Weitere Wörter folgen ([Roadmap](docs/STATUS-UND-ROADMAP.md)).
- **«Wer steht dahinter?»** sagt neu in einem Satz, dass KI als Werkzeug hilft und die Regeln massgebend sind. Der erste Satz der Startseite ist kürzer und führt dorthin; den Trägerverein nennt erst die Seite selbst.
- `scripts/mundart.py` meldet in neu gefassten Kapiteln sieben weitere falsche Formen und nennt Tageszeiten und alte Masse zum Ansehen.
- Der hochdeutsche Lesetext bleibt gleich. Muttersprachlich und fachlich ist nichts geprüft.

## v1.91 — 2027-01-01 — Matthäus auf Züritüütsch neu gefasst

- **Das ganze Matthäusevangelium** ist auf Züritüütsch nach «Lesefluss zuerst» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4) direkt aus dem griechischen Text neu entstanden: 1050 von 1068 Versen lauten anders. Der hochdeutsche Lesetext ist Zeichen für Zeichen gleich geblieben.

| Stelle | vorher | jetzt |
|---|---|---|
| [[MAT.6.34]] | Mached öi also kei Sorge um de morgig Tag; dänn de morgig Tag wird für sich sälber sorge. Jedem Tag längt sini eigeni Plag. | Mached öi also kei Sorge um de morndrig Tag! Dä macht sich sini Sorge sälber. Jede Tag hät gnueg a sinere eigene Plag. |
| [[MAT.7.12]] | Tüend also au ir de Lüüt alles, wo ir wänd, dass si öi tüend; dänn das isch s Gsetz und d Prophete. | Gönd also i allem mit de Lüüt eso um, wie ir wänd, dass si mit öi umgönd! Das isch s Gsetz und d Prophete. |
| [[MAT.28.20]] | … Ich bi bi öi alli Täg, bis zur Volländig vo de Wältziit. | … Ich bi alli Täg bi öi, bis zum Änd vo de Wältziit. |

- **Nachgeführt** sind alle Zusammenfassungen, Kernaussagen, Befunde, Deutungen, Hintergründe und Fragen zum Weiterdenken zu Matthäus, dazu Zitate aus Matthäus beim Vaterunser und in zwei Texten zu Lukas.
- **Im Hochdeutschen berichtigt,** nur in Zusammenfassungen und Erklärtexten, jeweils am übersetzten Text: unter anderem das Zitat zu [[MAT.8.17]], der Ort in [[MAT.19.1]] (in Judäa, nicht auf dem Weg dorthin), [[MAT.24.51]], wer nach [[MAT.28.10]] nach Galiläa gehen soll (die Brüder, nicht die Frauen), und dass auch [[MRK.14.70]] die Sprechweise des Petrus erwähnt.
- **Wortzuordnung ergänzt** in [[MAT.6.5-MAT.6.8]] und [[MAT.6.14-MAT.6.15]], in beiden Sprachen.
- **Geprüft:** Text und Erklärtexte hat je eine weitere Instanz gegengelesen; zwei Instanzen haben zwölf Verse blind mit der alten Fassung verglichen und die neue in 10 und in 9 davon vorgezogen. Muttersprachlich und fachlich ist nichts geprüft. Offene Fragen stehen in der [Roadmap](docs/STATUS-UND-ROADMAP.md).

## v1.90 — 2027-01-01 — Mundart: «Dänn» und «Aber» am Satzanfang angeglichen

- **Begründendes «Dänn» am Satzanfang** (Entscheid Andi Neck 2027-01-01, [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Nr. 20): 25 Stellen in Rut, Philipper, Jona, Titus, Obadja, 2. und 3. Johannes einzeln umgeformt, je nach Satz ohne Bindewort, mit `nämli` oder mit `wil`. Zum Beispiel [[JON.4.3]] «Sterbe isch für mich besser als läbe» und [[PHP.1.7]] «wil ich öi im Herz han». Wo «Dänn» für «dann» steht, bleibt es, ebenso die festgelegten Wendungen in [[OBA.1.15]] und [[OBA.1.18]].
- **«Aber» vor dem gebeugten Verb rückt an den Satzanfang** (Nr. 21 mit Ergänzung) in [[JON.2.9]], [[PHP.1.17]], [[PHP.1.22]], [[PHP.1.28]], [[RUT.4.4]], [[TIT.1.15]] und [[TIT.2.1]], ebenso in den Erklärtexten («Aber de Jona flüchtet …»). In [[TIT.1.3]] steht «Und zu sinere Ziit», weil der Gegensatz schon in den Zeitangaben liegt.
- **Klarer:** [[PHP.1.29]] «Öi isch nämli gschänkt worde, dass ir nöd nur a Christus dörfed glaube, sondern au für ihn liide»; vorher konnte man ein Geschenk für Christus verstehen.
- **Zusammenfassung zu [[PHP.1.27-PHP.1.30]] berichtigt,** in beiden Sprachen: Nach dem Grundtext ist es ein einziges Anzeichen für die Gegner, und es zeigt ihr Verderben und die Rettung der Gemeinde an. Bisher stand ein zweites Anzeichen für die Gemeinde.
- Zitate und Zusammenfassungen sind nachgeführt. Eine weitere Instanz hat die geänderten Verse gegengelesen; muttersprachlich ist nichts geprüft. Der hochdeutsche Lesetext bleibt gleich.

## v1.89 — 2027-01-01 — Mundart: «Dänn», «Aber» und die kleinsten Münzen

- **Entscheid Andi Neck 2027-01-01** ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Nr. 20 bis 22): Begründendes «Dänn» am Satzanfang fällt weg oder wird `nämli`, «Aber» steht am Satzanfang statt nach dem Fürwort, und As, Quadrans und Lepton heissen in der Mundart `e chliini Münze`.
- `python3 scripts/mundart.py --neufassung <BUCH>` zeigt die Stellen zum Ansehen. Am Bibeltext ändert sich hier noch nichts: Jedes Buch bekommt die Formen mit seiner Neufassung, die sieben schon neu gefassten in einer eigenen Revision.

## v1.88 — 2027-01-01 — Alle Menschen, die die Bibel mit Namen nennt

- **2333 Menschen kommen dazu** (Auftrag Andi Neck 2027-01-01): 2260 Männer, 62 Frauen, bei 11 sagt der Text das Geschlecht nicht. Jeder hat Namen, Bibelstellen, einen kurzen Satz und, wo der Text sie nennt, Eltern, Kinder und Ehe, auf Hochdeutsch und Züritüütsch. Zusammen mit den bisherigen Einträgen sind es 3030 Menschen mit Namen und 160 ohne Namen.
- **Grundlage** ist das freie Namensverzeichnis TIPNR von STEPBible (CC BY 4.0): Kennungen, Stellen, Geschlecht und Verwandtschaft. Namen kommen aus unserer Übersetzung, die Sätze aus festen Regeln. Die Beschreibungen, das Stammesfeld und die Zeitangaben von TIPNR sind nicht übernommen ([LIZENZEN.md](LIZENZEN.md)).
- **Wo man sie findet:** unter «Alle Namen», in der Suche, im Stammbaum und beim Vers unter «Weitere Namen». Lange Namenslisten ([[1CH.1.1]], [[EZR.2.3]], [[NEH.7.8]]) bleiben beim Vers zugeklappt, und in Tabelle und 3D-Karte stehen weiterhin die Menschen, die im Text handeln ([LESEFLUSS.md](docs/LESEFLUSS.md), Regel 71).
- **Ehrlich gezählt:** Die App sagt, wie viele Menschen mit und ohne Namen erfasst sind und warum andere Zählungen abweichen: Oft ist offen, ob zwei Stellen denselben Menschen meinen.
- **Offenes bleibt offen:** Bei 245 Einträgen steht, dass jemand mit einem anderen derselbe sein könnte, mit Stelle. Was nur erschlossen ist, heisst «wahrscheinlich» oder «erschlossen». Eine Zeit hat nur, wer sie im Text hat (1241 Menschen).
- **Neue Prüfungen** `scripts/authoring/menschen.py --check` und `scripts/test_menschen.py`: Jede Stelle enthält den Namen oder nennt den Grund, niemand steht doppelt, Verwandtschaft stimmt in beide Richtungen und mit der Zeit überein ([DATENMODELL.md](docs/DATENMODELL.md)).
- **Gelesen:** Weitere Instanzen haben alle Einträge und alle 364 von Hand geschriebenen Sätze gegen den Text gelesen, dazu acht ausgeloste Stichproben von je 120. Die ersten sieben fanden 3 bis 12 Fehler; jedes Mal wurde die Ursache behoben, meist als Regel mit Prüfung, und neu gelost. Die achte fand 2 (1,7 Prozent). Auch diese sind behoben; die 80 Einträge, die sich dadurch änderten, sind noch einmal gelesen. Fachlich und muttersprachlich ist nichts geprüft.
- **Beim Start lädt nichts davon.** Das Paket mit den Namen (87 kB) kommt erst bei Bedarf. Die Startdatei wächst nur um das Programm dafür, von 470 auf 473 kB.
- **Erklärtexte zu Jona und zum König von Ninive** brauchen in der Mundart jetzt dieselben Wörter wie der neue Lesetext: «flüchtet» und «Truurgwand».

## v1.87 — 2027-01-01 — Mundart: «Fründe» und die Schwurformel festgelegt

- **Mehrzahl `Fründe`, Einzahl `Fründ`** (Entscheid Andi Neck 2027-01-01, [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Nr. 18). Angeglichen in den schon neu gefassten Büchern: [[3JN.1.14]] «D Fründe lönd dich grüesse» und Erklärtexte zu 3. Johannes, Obadja und Philipper.
- **Schwurformel nach dem Sinn** wie in [[RUT.1.17]]: «Gott söll mich schwär strafe, wänn …» (Nr. 19). Elf Verse in Samuel und Könige bekommen sie mit ihrer Neufassung; das Hochdeutsche bleibt wörtlich.
- **Prüfung:** `scripts/mundart.py` meldet «Fründ» in neu gefassten Kapiteln, wo es sicher Mehrzahl ist. «öise Fründ» kann Einzahl sein ([[JHN.11.11]]) und steht darum nur unter «ansehen».

## v1.86 — 2027-01-01 — Titus, 2. und 3. Johannes, Jona und Rut auf Züritüütsch neu gefasst

- **Fünf Bücher neu aus dem Urtext** nach der Regel «Lesefluss zuerst» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4; Auftrag Andi Neck 2027-01-01): 204 von 206 Versen lauten anders. Zum Beispiel [[JON.4.7]] «hät Gott en Wurm la choo» statt «en Wurm bstellt», [[RUT.1.17]] «JHWH söll mich schwär strafe, wänn mich öppis anders vo dir trännt als de Tod!» statt «So söll JHWH mit mir mache, und no meh».
- **Der hochdeutsche Lesetext bleibt Zeichen für Zeichen gleich.** Neu sind dort die 18 strittigen Stellen aus Jona und Rut mit Bewertung beim Vers; keine verlangt einen anderen Text. Berichtigt sind Angaben zu Handschriften bei [[TIT.2.7]], [[2JN.1.8]] und in Rut.
- **Rut 4,5 in Zusammenfassung und Kernanalyse berichtigt:** Boas sagt, der Löser erwerbe das Feld «auch von Rut», so wie es im Lesetext steht, nicht «auch Rut».
- **Gegengelesen:** Eine weitere Instanz las jedes Buch zuerst nur auf Mundart und verglich es dann Vers für Vers mit dem Urtext. Im Blindvergleich mit je einem Abschnitt pro Buch zogen beide Instanzen in allen fünf die neue Fassung vor; in elf Versen ist dafür eine bessere Wendung der früheren übernommen. Fachlich und muttersprachlich ist nichts geprüft.
- **Mitgezogen:** Kernanalysen, Zusammenfassungen aller Zoomstufen, Hintergrund, Befunde, Deutungen und Fragen zu den fünf Büchern.
- **Formen nach dem Entscheid von Andi Neck (v1.84)** stehen in diesen fünf Büchern und in Philipper und Obadja, samt Zitaten und Erklärtexten. Zum Beispiel [[OBA.1.1]] «Was de Obadja gseh hät», [[OBA.1.7]] «Dini Fründe händ dich tüüscht», [[JON.3.5]] «händ Truurgwänder aagleit», [[RUT.3.6]] «uf de Dröschplatz abegange» und unbetontes `mer`.
- **Neue Prüfung:** `buch_text.py` und der Validator melden die eindeutigen dieser Formen in neu gefassten Kapiteln als Fehler; `python3 scripts/mundart.py --neufassung <BUCH>` zeigt auch die Stellen, die man im Satz ansehen muss.
- **Werkzeuge:** Sieben Hintergrundnotizen anderer Bücher hätte ein Lauf auf alte Formen zurückgesetzt; `hintergrund_buecher.py` ist an den Bestand angeglichen. Aufwand in [UEBERSETZEN.md](docs/UEBERSETZEN.md), offene Formen in [STATUS-UND-ROADMAP.md](docs/STATUS-UND-ROADMAP.md).

## v1.85 — 2027-01-01 — Logo auf dem Startbildschirm

- **Level Bible auf dem Startbildschirm zeigt jetzt das Logo, auch auf dem iPhone.** Das Logo gab es nur als SVG; dazu kommen PNG-Dateien für iPhone und Android, erzeugt aus `app/lesefluss/zeichen.svg`. Am Logo selbst ändert sich nichts. Auf echten Geräten nicht geprüft.

## v1.84 — 2027-01-01 — Mundart: Formen und Wendungen für die Neufassung entschieden

- **17 Formen und Wendungen festgelegt** (Entscheid Andi Neck 2027-01-01, [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), «Formen und Wendungen für die Neufassung»), darunter `wien e`, unbetontes `mer`, `Stroh`, `danket`, `gschänkt` für «gratis», `Truurgwand` statt «Sacktuech», «dänn JHWH hät s gseit» und «de Tag vo JHWH isch nöch». «Tänn» heisst `Dröschplatz`; dieses Wort ist ein Vorschlag der leitenden Sitzung.
- **Kleine Schreibfragen:** Es gilt die häufigere Form. Vier Fragen bleiben offen.
- Am Bibeltext ändert sich hier noch nichts: Jedes Buch bekommt die Formen mit seiner Neufassung.

## v1.83 — 2027-01-01 — Mundart neu fassen: Matthäus in der gemeinsamen Ablage

- **Matthäus liegt jetzt in `texte_daten/`,** als Vorbereitung für die neue Mundartfassung. Am Bibeltext ändert sich nichts: Lesetext, Wortzuordnung, Entscheide, Lesarten und IDs aller 1068 Verse sind in beiden Sprachen nachgewiesen Zeichen für Zeichen gleich. Die 16 alten Textwerkzeuge (`matthaeus_text_*`) sind stillgelegt.
- **Kapitel in mehreren Datensätzen:** Matthäus 6, Markus 3 und Lukas 11 sind in Teilen veröffentlicht. `buch_text.py` und `ueberfuehren.py` können das jetzt, und alle IDs bleiben ([UEBERSETZEN.md](docs/UEBERSETZEN.md), «Frühe Bücher überführen»).
- **Nachweis mit Trockenlauf:** `ueberfuehren.py` zeigt jedes Feld, das sich beim ersten Schreiben in `data/` ändern würde. Dabei fiel auf, dass `buch_text.py` Lesarten über zwei Verse ([[MAT.1.7-MAT.1.8]], [[MAT.16.2-MAT.16.3]]) aus der Liste der befolgten gestrichen hätte; das ist behoben.
- **Markus und Lukas** sind nur probeweise geprüft: Das Hochdeutsche besteht ganz. In [[MRK.8.17]], [[LUK.19.30]] und [[LUK.24.41]] hängen in der Mundart zwei griechische Wörter am selben Wort; das wird mit der Neufassung berichtigt.

## v1.82 — 2027-01-01 — «Wer steht dahinter?»: Träger und Werte auf einen Blick

- **Neue Seite [«Wer steht dahinter?»](https://levelbible.app/#/ueber)** (Auftrag Andi Neck 2027-01-01, nach einer Rückmeldung): Sie sagt, dass die Christliche Lebensschulung CLS in Zürich Level Bible trägt, was uns wichtig ist (nah am Urtext, feste und offene Regeln, Sprache von heute, frei für alle) und wie weit der Text geprüft ist. Links führen zu clslife.org und zu Zakkai.
- **Auf der Startseite steht es im ersten Satz,** in den Einstellungen gibt es einen Knopf dazu. Er ersetzt «Über dieses Projekt»; der Abschnitt «Ein eigenes, freies Werk» bleibt weiter unten auf der Startseite. Festgehalten in [LESEFLUSS.md](docs/LESEFLUSS.md), Regel 70.

## v1.81 — 2027-01-01 — Mundart neu fassen: Arbeitsregeln und fünf Bücher in der gemeinsamen Ablage

- **Fünf Arbeitsregeln** zu «Lesefluss zuerst» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4), aus der Probe mit Philipper und Obadja: Anrede bleibt beim «du», ein Zweck wird nicht als Tat erzählt, ein offener Genitiv bleibt offen, ein überleitendes δέ darf wegfallen, «Spruch vo JHWH» darf an eine Satzteilgrenze rücken. Festlegung der leitenden Sitzung, bis Andi Neck anders entscheidet.
- **Zusammenfassungen in Mundart** dürfen bis drei Sätze mehr haben als im Hochdeutschen (bisher einen), weil die Mundart lange Sätze teilt.
- **Titus, 2. und 3. Johannes, Jona und Rut** liegen jetzt in der gemeinsamen Ablage `texte_daten/`, nachgewiesen Zeichen für Zeichen gleich. Die alten Werkzeuge dieser Bücher sind stillgelegt. Am Bibeltext ändert sich nichts.
- **Keine neue Fassung ohne echte Änderung:** Eine andere Reihenfolge der befolgten Lesarten oder ein leeres Feld zählt beim Schreiben nicht mehr als Änderung.

## v1.80 — 2027-01-01 — Wer in welchem Vers steht: Zuordnungen geprüft und berichtigt

- **Zwei Verwechslungen berichtigt:** In [[MAT.27.56]], [[MAT.27.61]] und [[MAT.28.1]], [[MRK.15.40]] und [[MRK.15.47]] und [[LUK.24.10]] stand Maria, die Mutter Jesu, wo Maria, die Mutter von Jakobus und Joses, gemeint ist. Sie hat jetzt einen eigenen Eintrag. Und Boas aus Betlehem steht nicht mehr bei der Säule Boas im Tempel ([[1KI.7.21]]).
- **Alle Zuordnungen ein zweites Mal bestimmt** (Auftrag Andi Neck 2027-01-01): Vers für Vers verglichen mit dem freien Namensverzeichnis TIPNR von STEPBible (CC BY 4.0). Berichtigt oder ergänzt sind rund 100 Einträge. Meist fehlten Verse, in denen derselbe Name anders geschrieben ist (Ornan für Arauna), die Stammbäume der Chronik bei den Söhnen Jakobs oder «Christus» ohne «Jesus» in den Briefen. Aus sechs Einträgen sind mitgezählte Väter und Söhne entfernt (Uri bei Bezalel, Salu bei Simri).
- **Umstrittenes steht beim Menschen:** Wo offen ist, ob zwei Namen denselben Menschen meinen, sagt der Eintrag das mit Stelle: Matthäus und Levi, Thaddäus und Judas, Kleopas und Klopas, Scheschbazzar und Serubbabel, Jischwi und Abinadab.
- **Neue Prüfung** `scripts/namensabgleich.py`: Weicht eine Zuordnung von TIPNR ab und ist der Grund nicht eingetragen, bricht der Bau der App ab. Die Regel steht in [DATENMODELL.md](docs/DATENMODELL.md), «Gegenprobe». Fachlich ist das nicht geprüft.

## v1.79 — 2027-01-01 — Mundart neu fassen: Jedes Buch wird nur einmal vergeben

- **Aufträge und Reservierung für die Neufassung** in `scripts/auftrag.py`: `stand` zeigt, was neu gefasst, in Arbeit und offen ist; `naechste --mundart --reservieren` gibt genau einen Auftrag an genau eine Sitzung. Die 64 Bücher nach Philipper und Obadja ergeben 30 Aufträge; Bücher mit gemeinsamen Texten (Evangelien, Könige und Chronik, Jesaja und Jeremia mit 2. Könige, Judas mit 2. Petrus) kommen zusammen oder nacheinander ([UEBERSETZEN.md](docs/UEBERSETZEN.md#mundart-neu-fassen)). Am Bibeltext ändert sich nichts.
- **Lücke geschlossen, auch beim Übersetzen:** Gingen zwei Sitzungen vom gleichen Stand aus, galt derselbe Auftrag bisher bei beiden als reserviert, weil Git beim zweiten Mal keinen Fehler meldet. Jetzt zählt nur ein neu angelegter Zweig. Ein Test stellt den Fall nach.

## v1.78 — 2027-01-01 — Kontext-Blatt: Der Tipp nach einem schnellen Wisch geht nicht mehr verloren

- **Was war:** Wer das Kontext-Blatt am Kopf sehr schnell zuwischte und etwa eine halbe Sekunde später tippte, musste in Chrome zweimal tippen. Gemessen mit Chrome auf Linux: 11 von 12 Tipps verloren, nach einer Sekunde Pause keiner.
- **Jetzt:** Die App fängt die Wischbewegung auch am Kopf des Blatts selbst ab; in 180 Versuchen ging kein Tipp verloren. Auf einem Android-Gerät ist es nicht nachgemessen.
- **Schwung auch auf langsamen Geräten** (ausgeliefert mit v1.76): Die Geschwindigkeit gilt ab dem Zeitpunkt der Berührung, nicht ab dem der Verarbeitung. War ein Gerät ausgelastet, blieb das Blatt vorher stehen.
- **Browserprüfungen:** «neuer Umbruch» wartet, bis das Scrollen angekommen ist; der Testwisch läuft in Echtzeit und prüft den nächsten Tipp mit.

## v1.77 — 2027-01-01 — Züritüütsch: sieben Formen entschieden und angeglichen

- **Sieben Formen stehen jetzt in allen Büchern gleich** (Entscheid Andi Neck 2027-01-01, [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), «Sieben Formen»). Geändert sind 461 Verse in 48 Büchern, samt Wortzuordnung, Entscheiden, Lesarten, Zitaten, Zusammenfassungen und Erklärtexten. Das Hochdeutsche bleibt, wie es war. Ein Vers kann mehrfach zählen:

| Form | statt | Verse |
|---|---|---|
| «in öis», «in Israel», «in es Land»; «i mir», «i sim» | i öis, in mir | 264 |
| «suscht» | susch | 55 |
| «Liib», auch in den Gesetzestexten | Körper | 43 |
| «nonig» | no nöd | 37 |
| «dunkel», «verdunklet» | fiischter, verfiischteret | 36 |
| «säg ich» | säge ich | 25 |
| «du dörfsch» | du darfsch | 4 |

- **Gesicht und Blick in heutigen Wendungen,** mit Entscheid beim Vers: «mis truurig Gsicht ablegge» ([[JOB.9.27]]), «Ich lueg öi nöd bös aa» ([[JER.3.12]]), «ganz bedrückt worde» ([[MRK.10.22]]). In [[MIC.3.6]] bleiben die zwei hebräischen Wörter für «dunkel werden» unterscheidbar.
- **Gegengelesen:** Eine unbeteiligte Instanz hat alle 335 geänderten Verse zu «in/i», «nonig» und «dunkel» gelesen. Sie fand keine falsche Änderung, aber eine Lücke («in de Hof» statt «i de Hof», 14 Stellen), die jetzt als Regel geschlossen ist. Keine muttersprachliche Prüfung.
- **Werkzeuge:** `scripts/mundart.py` prüft die sieben Formen. `mundart_angleichen.py` findet bei mehreren «i» im Vers das richtige über das nächste Urtextwort und zieht auch Mundart in den älteren Python-Quellen mit. `zitate.py` überspringt Datensätze ohne Lesetext.
- **Offen für Andi Neck:** neu «i alti Schlüüch» oder «in alti Schlüüch», «i eis» oder «in eis», «a öis» oder «an öis», «immer nonig» ([STATUS-UND-ROADMAP.md](docs/STATUS-UND-ROADMAP.md)).

## v1.76 — 2027-01-01 — Philipper und Obadja auf Züritüütsch neu gefasst

- **Beide Bücher auf Züritüütsch neu aus dem Urtext** nach «Lesefluss zuerst» (`PROC-MUNDART@3.0`), als Probe für die übrigen 64 Bücher. Im Blindvergleich zogen zwei Instanzen die neue Fassung in je 15 von 17 Abschnitten vor; in 33 Versen ist eine bessere Wendung der früheren Fassung übernommen. Zehn Gegenüberstellungen, Aufwand und was vor einem grossen Lauf zu ändern ist: [MUNDARTPROBE-2027-01.md](docs/MUNDARTPROBE-2027-01.md). Keine muttersprachliche Prüfung.
- **Obadja in beiden Sprachen an die anderen Propheten angeglichen:** Gleicher hebräischer Text wie in [[JER.49.7-JER.49.16]] lautet jetzt gleich, zum Beispiel «Nationen» statt «Völker», «Nachricht» statt «Kunde», «Übermut». Die acht strittigen Stellen im UBS-Bericht sind beurteilt; geändert hat sich dadurch [[OBA.1.20]] («Verbannte dieser Festung» statt «dieses Heeres»). Im Hochdeutschen sind 14 von 21 Versen geändert, in Philipper keiner.
- **Mitgezogen:** Kernanalysen, Zusammenfassungen, Hintergrund, Befunde, Deutungen, Fragen und Zitate zu beiden Büchern in beiden Sprachen, von einer weiteren Instanz gegen den neuen Text geprüft. Ältere hochdeutsche Zitate in der Vertiefung zu Philipper lauten jetzt wie der Lesetext; Ankündigungen in Obadja stehen auch in den Zusammenfassungen in der Zukunft.
- **Werkzeuge:** `scripts/authoring/ueberfuehren.py` bringt frühe Bücher in die gemeinsame Ablage und weist nach, dass sich dabei nichts ändert. `scripts/auftrag.py` kennt die Rollen für «Mundart eines fertigen Buchs neu fassen», und `scripts/zitate.py <BUCH>` findet Zitate, die nicht mehr im Lesetext stehen ([UEBERSETZEN.md](docs/UEBERSETZEN.md)).
- **Offen für Andi Neck:** ob und in welcher Reihenfolge die übrigen Bücher folgen, sechs Wendungen, die in mehreren Büchern zugleich zu ändern wären, neun Regelvorschläge und 18 Formen ohne Regel ([STATUS-UND-ROADMAP.md](docs/STATUS-UND-ROADMAP.md)).

## v1.75 — 2027-01-01 — Eigene Adresse: levelbible.app

- **Level Bible ist unter https://levelbible.app/ erreichbar** (Entscheid Andi Neck 2027-01-01). levelbible.com und levelbible.org leiten dorthin um. Auch der Baustein zum Einbinden, die Schnittstelle `/api/v1/` und ihre Anleitung nennen die neue Adresse.
- **Die früheren Adressen bleiben:** levelbible.pages.dev und atmo-bible.pages.dev erhalten weiterhin denselben Stand und zeigen einen Hinweis. Markierungen und Notizen hängen im Browser an der Adresse; man nimmt sie als Datei mit.
- Die App nennt den Suchmaschinen levelbible.app als massgebliche Adresse (`canonical`), weil dieselben Seiten an drei Adressen stehen.

## v1.74 — 2027-01-01 — Züritüütsch: Lesefluss zuerst

- **Im Züritüütsch geht der Lesefluss vor der Wörtlichkeit** (Entscheid Andi Neck 2027-01-01, `PROC-MUNDART@3.0`): zuerst so, wie man es jemandem mündlich sagen würde, dann mit dem Urtext verglichen. Das Hochdeutsche bleibt nahe am Wortlaut. Was frei und was fest ist, steht in [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), Abschnitt 4. Grundlage ist der Blindvergleich in der [Mundartprüfung](docs/MUNDARTPRUEFUNG-2027-01.md).
- Am Bibeltext ändert sich damit noch nichts. Philipper und Obadja werden als Probe nach der neuen Regel gefasst, danach folgt der Entscheid über die übrigen Bücher.

## v1.73 — 2027-01-01 — Züritüütsch angeglichen: «Dunkelheit» statt «Fiischteri», drei Stellen am Urtext berichtigt

- **Geprüft, ob die früh übersetzten Bücher auf Züritüütsch schwächer sind** ([MUNDARTPRUEFUNG-2027-01.md](docs/MUNDARTPRUEFUNG-2027-01.md)): im Klang nicht, bei den Regeln schon. Geurteilt haben prüfende Instanzen, keine Person aus Zürich.
- **«Dunkelheit» statt «Fiischteri» und «Finschternis»** (Entscheid Andi Neck 2027-01-01), in Lesetext, Wortzuordnung, Entscheiden, Zitaten, Zusammenfassungen und Erklärtexten. Wo der Urtext zwei Wörter für Dunkel nebeneinander hat, bleiben sie unterscheidbar: «vo de Dunkelheit und vom tüüfe Dunkel» in [[JOL.2.2]] und [[ZEP.1.15]], dazu sieben weitere Verse, je mit Entscheid; [[PSA.97.2]] ist an die gleiche Fügung angeglichen. Das Hochdeutsche bleibt «Finsternis».
- **Formen in allen 66 Büchern gleich** ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), «Angleichung vom 1.1.2027»): «zmitzt» statt «mitten», «usegange» in einem Wort, «darf» in der Aussage, «din ganze Liib», «di Ältischte», «häb kei Angscht» und weitere. `scripts/mundart.py` prüft sie. Mit den Versen oben und den drei Stellen unten sind es im Züritüütschen 331 geänderte Verse in 51 Büchern, im Hochdeutschen zwei.
- **Drei Stellen am Urtext berichtigt,** je mit Entscheid beim Vers und von einer unbeteiligten Instanz gegengelesen:
  - [[MAT.13.28-MAT.13.30]] und [[MAT.13.40]], Züritüütsch: Das Unkraut wird «zämegläse» (συλλέγω), ausgerissen würde der Weizen (ἐκριζόω). Bisher stand für beides «usriisse».
  - [[RUT.3.15]], beide Sprachen: «halt ihn fest» / «heb en fescht» (אָחַז) statt «halt ihn auf» / «heb en uuf», das sich auch als «anhalten» oder «aufheben» lesen liess.
  - [[JHN.8.44]], beide Sprachen: «er stand nicht in der Wahrheit» / «er isch nöd i de Wahrheit gstande», nach der Form im SBLGNT (οὐκ ἔστηκεν). Die Lesart mit «er steht» (οὐχ ἕστηκεν) steht beim Vers.
- **Werkzeug:** `scripts/authoring/mundart_angleichen.py` ist ohne Angabe ein Probelauf und schreibt nur noch mit `--schreibe` und einem Grund; Unbekanntes bricht ab. Bisher schrieb es bei jedem Aufruf ausser `--probe`, auch bei `--help`. Wortzuordnung und Entscheide führt es nach der Stelle im Vers nach.
- **Offen für Andi Neck:** dreizehn Zweifelsfälle aus der Prüfung und sieben neue, darunter «fiischter» ([STATUS-UND-ROADMAP.md](docs/STATUS-UND-ROADMAP.md)).

## v1.72 — 2027-01-01 — Bibelstellen führen immer zum eigenen Text

- **Kein Verweis mehr auf bibleserver.com** ([LESEFLUSS.md](docs/LESEFLUSS.md), Regel 19): Der Ausweg zur Lutherbibel galt für Bücher, die hier noch fehlten. Seit v1.70 haben alle 66 Bücher Text. Entfernt sind der Link, sein Zeichen «↗», der Satz dazu bei den Orten und die Umrechnung der Verszählung in `scripts/build_app.py`, die nur diesem Link diente. `scripts/zaehlung_de.py` bleibt, die Schnittstelle braucht es.
- **Suche berichtigt:** Ein Kapitel, das es nicht gibt («Mk 20»), führte noch zu bibleserver.com. Jetzt öffnet sich das Buch. Bei Büchern mit einem Kapitel ist die Zahl der Vers: «Jud 5» öffnet [[JUD.1.5]].
- **Bedienungstest:** Jedes Kapitel der Bibel hat Text, Bibelstellen führen zum eigenen Text, und die App enthält keinen Verweis auf bibleserver.com.
- [SCHNITTSTELLE.md](docs/SCHNITTSTELLE.md): Die CLS-Website verweist ebenfalls nicht mehr auf die Lutherbibel.

## v1.71 — 2027-01-01 — Menschen nach Zeiten: wer zur gleichen Zeit lebte

- **Neue Ansicht «Menschen › Zeiten»** (`#/menschen/zeiten`, [LESEFLUSS.md](docs/LESEFLUSS.md), Regel 69): eine Tabelle mit den Königen von Juda, den Königen von Israel und den Propheten nebeneinander. Was in derselben Zeile steht, ist gleichzeitig.
- **Karte durch die Zeit:** Eine runde Landkarte steigt von Adam bis zu den ersten Gemeinden. Darauf stehen die Menschen der gewählten Zeit an ihrem Ort, grösser, wer öfter genannt wird; golden ist die Linie zu Jesus, auf Wunsch kommen die Sprachen dazu. Dieselben Menschen stehen daneben als Liste, auch wenn kein Ort erfasst ist.
- **Belegt:** Wer in Israel neben wem in Juda regiert, steht mit der Stelle da, die es sagt; der Bau prüft, dass sie den König nennt. Wer in mehreren Zeiten lebt, steht in jeder, mit je einer Stelle. Propheten ohne genannten König, etwa Nahum und Habakuk, stehen unter der Tabelle statt in einer Zeile.
- **Zeit nur mit Beleg** (Regel 55): Wer keine Zeit hat, stand im Stammbaum still vor Adam, zum Beispiel Hiob. Jetzt hat jeder Mensch, jede Gruppe und jedes Wesen eine belegte Zeit oder einen genannten Grund, warum es keine gibt. Ein Eintrag ohne beides stoppt den Bau.
- **Ahija aus Schilo** erfasst ([[1KI.11.29]]).
- Die Ansicht lädt erst beim Öffnen (11 kB). Die Jahreszahlen sind ungefähr und folgen der Rechnung von E. R. Thiele, nicht am Buch nachgeprüft. Entwurf, fachlich nicht geprüft.

## v1.70 — 2027-01-01 — Micha bis Maleachi übersetzt, die ganze Bibel liegt vor

- **Micha, Nahum, Habakuk, Zefanja, Haggai, Sacharja und Maleachi aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 565 Verse in 95 Abschnitten, mit Wortzuordnung, 843 Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Damit ist der Auftrag Daniel bis Maleachi abgeschlossen, und **alle 66 Bücher sind in beiden Sprachen übersetzt**: 31 086 Verse. Die übrigen 16 Verse der KJV-Zählung stehen nicht im Grundtext, aus dem wir übersetzen: [[NEH.7.68]] fehlt im hebräischen Text, 15 Verse wie [[MRK.9.44]] und [[ACT.8.37]] im SBLGNT.
- **Zusammenfassungen der Prophetenbücher und des Alten Testaments neu:** Bisher standen dort nur Themen. Jetzt sind sie aus den Zusammenfassungen der einzelnen Bücher geschrieben und von einer weiteren Instanz am übersetzten Text geprüft ([[ISA.9.7]], [[HOS.14.4]], [[MAL.4.5]] und andere).
- **Wer redet, bleibt sichtbar:** In diesen Büchern wechseln die Stimmen oft ohne Hinweis. Wo der Text den Sprecher oder die Angeredeten nicht nennt, bleibt es auch in Titel, Zusammenfassung und Entscheid offen, zum Beispiel in [[MIC.7.1]] und [[ZEC.11.4]].
- **Gleiches bleibt gleich:** Sätze, die mehrere Bücher teilen, lauten gleich, soweit der Urtext gleich ist, etwa [[MIC.4.1-MIC.4.3]] und [[ISA.2.2-ISA.2.4]], [[HAB.2.14]] und [[ISA.11.9]], «langsam zum Zorn» in [[NAM.1.3]] und [[JOL.2.13]].
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 188 Entscheide nennen eine andere Lesart oder Deutung mit Bewertung, 49 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Offenes bleibt offen:** Wen Habakuk mit dem «überheblichen Mann» meint ([[HAB.2.5]]), wer der Durchbohrte ist ([[ZEC.12.10]]) und ob «Maleachi» ein Name ist oder «mein Bote» heisst ([[MAL.1.1]]), sagt der Text nicht; das steht im Entscheid beim Vers oder in der Kernanalyse.
- **Menschen, Gruppen, Wesen und Orte:** 33 neue Einträge, mit den Kernanalysen verknüpft; bestehende sind ergänzt, etwa der Engel JHWHs, der Satan, die Tochter Zion, der Ölberg und Serubbabel. Im Stammbaum stehen Nahum bei Joschija und Habakuk bei Jojakim; das ist aus dem Inhalt erschlossen, die Bücher nennen keinen König.
- **Andere Bücher angeglichen, Lesetext unverändert:** Entscheide und Hintergründe zu Stellen, die diese Propheten zitieren oder erklären, führen den übersetzten Wortlaut an, zum Beispiel zu [[ROM.1.17]], [[GAL.3.11]] und [[HEB.10.38]] (Habakuk 2,4), [[MAT.2.6]] (Micha 5,2) und [[MAT.21.5]] und [[JHN.12.15]] (Sacharja 9,9). Die Verweise auf Kapitel, die im Hebräischen anders gezählt werden (Micha 4–5, Nahum 1–2, Sacharja 1–2, Maleachi 3–4), sind durchgesehen: keine falsch gezählte Stelle. In der Mundart heisst es in [[HOS.13.8]] jetzt «wie e Bärin».
- **App und README:** Der Abschnitt «Ein eigenes, freies Werk» sagt jetzt, dass alle 66 Bücher als Entwurf da sind.
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 248 Verse mit JHWH in diesen sieben Büchern.
- **Regeln ergänzt** in [VERDICHTUNG.md](docs/VERDICHTUNG.md), [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md) und [UEBERSETZEN.md](docs/UEBERSETZEN.md): offene Rede bei den Propheten, Städte in Sprüchen über Völker, Satzzeichen vor «Spruch JHWHs», Mundartformen, Belege für Deutungen, Drohung nur mit ihrer Bedingung.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesen Büchern fehlen noch.

## v1.69 — 2027-01-01 — Klagelieder übersetzt

- **Klagelieder 1–5 aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 154 Verse in 16 Abschnitten, mit Wortzuordnung, 146 Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Die App zeigt das ganze Buch. Der Auftrag Jeremia 29 bis Klagelieder 5 ist damit abgeschlossen.
- **Wer redet, bleibt sichtbar:** Einmal klagt eine Stimme über die Stadt, dann die Stadt selbst, ein Mann oder ein «Wir». Was sie über JHWH sagen, steht in den Zusammenfassungen als ihre Rede. Wo der Text nicht sagt, wer redet, bleibt es offen.
- **Alphabetlieder:** In den Kapiteln 1 bis 4 folgen die Versanfänge dem hebräischen Alphabet. Die Übersetzung ahmt das nicht nach; ein Hinweis beim Kapitel erklärt es, auch die Buchstabenfolge Pe vor Ajin in den Kapiteln 2 bis 4.
- **Kein Verfasser im hebräischen Text:** Septuaginta (Ausgabe von Swete) und Vulgata haben vor [[LAM.1.1]] eine Einleitung, die Jeremia nennt. Das steht im Entscheid beim Vers, nicht im Lesetext.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 25 Entscheide nennen eine andere Lesart oder Deutung mit Bewertung, 13 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Menschen und Gestalten:** 5 neue Einträge, mit den Kernanalysen verknüpft: der Mann, der Elend gesehen hat, der Gesalbte JHWHs, die Tochter Edom, die Frauen im Hunger Jerusalems, die Propheten und Priester Zions. «Die Tochter Zion» ist um Jeremia, die Klagelieder und vier Einzelstellen ergänzt.
- **Verweise nachgelesen:** Die Verweise anderer Bücher auf die Klagelieder passen zum übersetzten Text.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu den Klageliedern fehlen noch.

## v1.68 — 2026-12-31 — Amos übersetzt

- **Amos aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 146 Verse in 25 Abschnitten, mit Wortzuordnung, 173 Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und für das ganze Buch. Die App zeigt das Buch.
- **Gleiches bleibt gleich:** Der Satz «Wegen der drei Vergehen von … und wegen der vier nehme ich es nicht zurück» und der Kehrvers «Und doch seid ihr nicht umgekehrt zu mir» lauten überall gleich, ebenso Wendungen, die Amos mit Hosea, Joel und Jeremia teilt.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** 30 Entscheide nennen eine andere Lesart oder Deutung mit Bewertung, 9 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten. In [[AMO.4.3]] und [[AMO.5.26]] liest der Bericht mit anderen Vokalen; der Lesetext folgt dort der überlieferten Lesung.
- **Offenes bleibt offen:** Was das Wort für «Bleilot» in [[AMO.7.7]] genau heisst und wo Harmon liegt ([[AMO.4.3]]), ist nicht bekannt; das steht im Entscheid beim Vers. Aufforderungen, die kaum ernst gemeint sind ([[AMO.4.4]]), zitieren die Zusammenfassungen wörtlich.
- **Menschen und Gruppen:** Die Frauen von Samaria, die Sorglosen und die Händler sind neu; Amos und der Priester Amazja sind ergänzt und stehen im Stammbaum bei König Usija.
- **Andere Bücher angeglichen, Lesetext unverändert:** Entscheide zu [[ACT.7.43]], [[ACT.15.17]] und [[GEN.10.14]] und eine Deutung zu Markus 14 zitieren Amos jetzt im übersetzten Wortlaut. In Joel 3 kündigen zwei Titel jetzt an, statt in der Gegenwart zu berichten.
- **Hosea 8,14:** Das Feuer «frisst» die Paläste, wie in Amos, Joel und Jeremia; vorher stand «verzehrt».
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 72 Verse mit JHWH in Amos. Die Beispielseite zeigt Micha 6 nicht mehr als fehlendes Kapitel, weil Micha bald folgt; der Test stellt ein fehlendes Kapitel künstlich her.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu Amos fehlen noch.

## v1.67 — 2026-12-31 — Ein Tipp auf einen Vers geht nicht mehr verloren

- **Behoben:** War die Seite gerade beschäftigt, öffnete ein Tipp auf einen Vers ihn manchmal nicht. Der Zeitgeber, der die Lesestelle in die Adresse schreibt, überschrieb die eben angetippte Adresse, bevor die App sie las (seit 26.12.). Jetzt schreibt er nur, wenn noch die gezeigte Adresse dasteht. Der App-Test («landen») prüft den Fall mit einem echten Klick auf eine beschäftigte Seite.
- Sehr wahrscheinlich war das auch der Grund für den Aussetzer des App-Tests «laden» beim ersten Lauf von v1.65.

## v1.66 — 2026-12-31 — Jeremia ganz übersetzt

- **Jeremia 29–52 aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 675 Verse in 91 Abschnitten, mit Wortzuordnung, 634 Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu für das ganze Buch. Zusammen mit den Kapiteln 1–28 (v1.61) ist das Buch vollständig; die App zeigt es jetzt.
- **Gleicher Satz, gleicher Wortlaut:** Was im Buch zweimal steht, lautet gleich, zum Beispiel [[JER.6.22-JER.6.24]] und [[JER.50.41-JER.50.43]], [[JER.10.12-JER.10.16]] und [[JER.51.15-JER.51.19]]. Kapitel 52 folgt dem Wortlaut von [[2KI.24.18-2KI.25.30]]; es weicht nur ab, wo auch der hebräische Text abweicht.
- **Ankündigung bleibt Ankündigung, Rede bleibt Rede:** Die Zusammenfassungen unterscheiden, was geschieht, was JHWH ankündigt und was jemand sagt. Wo der Text den Sprecher nicht nennt, bleibt er offen.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 114 Entscheide nennen eine andere Lesart oder Deutung mit Bewertung, 44 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Menschen, Gruppen, Wesen und Orte:** 41 neue Einträge, mit den Kernanalysen verknüpft, zum Beispiel Ebed-Melech, die Rechabiter, Johanan, der Wachthof und die Zisterne Malkijas. Bestehende sind um Jeremia ergänzt, etwa Gedalja, Ismael und Nebusaradan. Der Stammbaum ordnet auch die Kapitel 29–52 dem König zu, den der Text nennt.
- **Jeremia 1–28 überarbeitet:** Die Mundart folgt im ganzen Buch derselben Schreibweise. In [[JER.27.9]] stehen die Worte der Propheten jetzt als wörtliche Rede, in [[JER.5.7]] steht nach der Regel zu «Hure» und «Prostituierte» jetzt «Prostituierte».
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 287 Verse mit JHWH in Jeremia 29–52. «Den Herrn JHWH» wird zu «Gott den HERRN».
- **Ladegrösse:** Das Verzeichnis der App wächst mit jedem Buch; die erste Ansicht von Markus 4 lädt jetzt 361 kB. Die Grenze der Prüfung liegt neu bei 375 statt 360 kB ([PAKETE.md](docs/PAKETE.md)).
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu Jeremia fehlen noch.

## v1.65 — 2026-12-31 — Hesekiel übersetzt

- **Hesekiel aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 1273 Verse in 182 Abschnitten, mit Wortzuordnung, 1116 Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Die App zeigt das ganze Buch.
- **Gleiches bleibt gleich:** Der Satz «erkennen, dass ich JHWH bin», «Menschenkind», «Und das Wort JHWHs geschah zu mir» und «Spruch des Herrn JHWH» heissen im ganzen Buch gleich, ebenso doppelt überlieferte Stücke wie [[EZK.3.17-EZK.3.19]] und [[EZK.33.7-EZK.33.9]] oder die Lebewesen in Kapitel 1 und 10. Der Wortlaut ist auch mit Jeremia und 3. Mose abgestimmt.
- **Harte Bilder bleiben hart:** Die Kapitel 16 und 23 reden von Jerusalem und Samaria als Frauen, mit sexueller Sprache und Gewalt. Der Lesetext schwächt das nicht ab und verstärkt es nicht; Titel und Zusammenfassungen sagen, dass es ein Bild und Rede JHWHs ist.
- **Ankündigung, Anordnung und Bericht sind getrennt:** Was Hesekiel sieht, steht in den Zusammenfassungen in der Gegenwart, was JHWH ankündigt, mit «wird», was er anordnet, mit «soll».
- **Masse stehen da wie im Text:** Nennt ein Vers in Kapitel 40 bis 48 keine Einheit, steht auch im Lesetext keine ([[EZK.45.1]], [[EZK.48.8]]); welche gemeint sein kann, sagt der Entscheid. Ob das Haus ein Bauplan, eine Ankündigung oder ein Bild ist, sagt der Text nicht; die Deutungen stehen in der Kernanalyse.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 236 Entscheide nennen eine andere Lesart oder Deutung mit Bewertung, 170 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Verszählung:** Hebräische und viele deutsche Ausgaben zählen [[EZK.20.45-EZK.20.49]] als 21,1–5 und Kapitel 21 darum fünf Verse höher.
- **Menschen, Gruppen, Wesen und Orte:** 56 neue Einträge, mit den Kernanalysen verknüpft, zum Beispiel die vier Lebewesen, Ohola und Oholiba, Gog, der Mann mit der Messrute, die Ebene mit den vertrockneten Knochen und der Bach aus dem Haus JHWHs. Wen der Text nicht benennt, der heisst nach dem, was dasteht.
- **Stammbaum:** Hesekiel und seine Frau stehen bei den Menschen in der Verbannung. Wer in seinem Buch noch in Jerusalem lebt, steht beim letzten König vor der Zerstörung, mit «Lebte in dieser Zeit»; Gestalten aus Gleichnissen wie Ohola sind an keine Zeit gebunden. Der Prophet heisst in der App jetzt überall wie das Buch, «Hesekiel» statt «Ezechiel».
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 399 Verse mit JHWH in Hesekiel.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu Hesekiel fehlen noch.

## v1.64 — 2026-12-31 — Jesaja übersetzt

- **Das ganze Buch Jesaja aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 1292 Verse in 200 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und für das ganze Buch.
- **Offenes bleibt offen:** Wer der Knecht ist ([[ISA.42.1]], [[ISA.49.1-ISA.49.6]], [[ISA.52.13-ISA.53.12]]), wer das Kind ([[ISA.9.6]]) und der Sohn der jungen Frau ([[ISA.7.14]]), sagt der Text nicht; die Möglichkeiten stehen im Entscheid beim Vers oder als Deutung in der Kernanalyse, nicht in Titel und Zusammenfassung. Dasselbe gilt für die Frage, ob das ganze Buch von Jesaja stammt.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 252 Entscheide nennen eine gut begründete andere Lesart oder Deutung mit Bewertung, 80 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Gleicher Wortlaut:** [[ISA.36.1-ISA.39.8]] und [[2KI.18.13-2KI.20.19]] lauten gleich, wo der hebräische Text gleich ist; Unterschiede stehen im Entscheid. Dasselbe gilt für Kehrverse und für Sätze, die im Buch zweimal vorkommen (zum Beispiel [[ISA.35.10]] und [[ISA.51.11]]), und für Wendungen, die Jesaja mit Hosea und Joel teilt ([[ISA.1.1]], [[ISA.13.6]]).
- **Menschen, Gruppen, Wesen und Orte:** 54 neue Einträge, mit den Kernanalysen verknüpft, zum Beispiel Immanuel, die Serafim, Schebna, Eljakim, die Tochter Zion, der Freudenbote, Sargon und Tarschisch. Bestehende sind um Jesaja ergänzt, darunter Kyrus, Merodach-Baladan, Leviatan und Rahab.
- **Stammbaum:** Wer zuerst bei Jesaja vorkommt, steht beim König, den der Text für dieses Kapitel nennt (Usija, Ahas, Hiskija), sonst beim Propheten.
- **Schnittstelle:** Der Fall des Gottesnamens («der HERR», «des HERRN» …) steht auch für die 394 Verse mit JHWH in Jesaja.
- **Verweise anderer Bücher auf Jesaja** sind am übersetzten Text nachgelesen. Berichtigt: eine Versangabe nach hebräischer Zählung (jetzt [[ISA.64.8]]) und zwei Zitate ([[ISA.38.10]], [[ISA.53.12]]).
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu Jesaja fehlen noch.

## v1.63 — 2026-12-31 — Daniel, Hosea und Joel übersetzt

- **Daniel, Hosea und Joel aus dem Hebräischen und Aramäischen übersetzt**, in Hochdeutsch und Züritüütsch: 627 Verse in 102 Abschnitten, mit Wortzuordnung, 615 Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Die App zeigt alle drei Bücher.
- **Die Bücher des Zwölfprophetenbuchs folgen gemeinsamen Regeln:** «Tag JHWHs», «umkehren», «Treue», «Spruch JHWHs» und weitere Leitwörter heissen überall gleich. Wo zwei Bücher denselben Satz haben, steht derselbe Wortlaut.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen und dem aramäischen Text; nur in [[HOS.13.10]] und [[HOS.13.15]] folgt er dem UBS-Bericht, der dort eine andere Lesart vorzieht. 82 Entscheide nennen eine andere Lesart oder Deutung mit Bewertung, 68 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Offenes bleibt offen:** Der Text nennt die Könige in [[DAN.11.2-DAN.11.45]] nicht mit Namen, sagt nicht, ob die Frau in [[HOS.3.1]] Gomer ist, und lässt offen, ob das Volk in [[JOL.2.2-JOL.2.11]] Heuschrecken oder Soldaten sind. Lesetext und Zusammenfassungen entscheiden das nicht; die Deutungen stehen in der Kernanalyse.
- **Verszählung:** In Daniel 4–6, Hosea 1–2 und 11–14 sowie Joel 2–3 zählen hebräische und viele deutsche Ausgaben anders. Die Kernanalysen weisen darauf hin. Alle Verweise anderer Bücher auf Daniel, Hosea und Joel sind durchgesehen und folgen der Zählung der App.
- **Zitate angeglichen:** Wo andere Bücher diese drei zitieren, steht jetzt der übersetzte Wortlaut: Hintergrund zu Matthäus ([[DAN.12.12]]), Entscheide zu [[MAT.23.23]], [[ACT.2.20]], [[ROM.9.25]] und Jona 4, Kernanalysen zu Jona 3–4. Die Lesetexte sind unverändert, frühere Fassungen im Archiv.
- **Menschen, Gruppen, Wesen und Orte:** 55 neue Einträge, mit den Kernanalysen verknüpft, zum Beispiel Belschazzar, der Mann in Leinen, die vier Tiere, Hoseas Vater Beeri und Joels Vater Petuël. Wen der Text nicht benennt, der heisst nach dem, was dasteht.
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 72 Verse mit JHWH in diesen drei Büchern.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu den drei Büchern fehlen noch.

## v1.62 — 2026-12-31 — Ein Link zeigt genau seine Stelle

- **Eine geöffnete Stelle gilt, bis ein Mensch scrollt** (Auftrag Andi Neck). Die App unterscheidet jetzt, ob jemand scrollt (Rad, Finger, Taste, Rollbalken) oder ob sich die Seite von selbst verschiebt. Ohne Mensch rückt sie die Stelle wieder an ihren Platz, und die Adresse bleibt.
- **Ein festes Mass statt zwei vom Bildschirm abhängige.** Kapitel und Vers stehen mit ihrem Titel direkt unter der oberen Leiste. Behoben: Auf Bildschirmen über 1000 Pixel Höhe ging die Adresse beim Weiterlesen ein bis zwei Verse zurück.
- **Zuerst die Schrift, dann der Text.** Er bricht nach dem Erscheinen nicht mehr neu um. Kommt die Schrift in 1,5 Sekunden nicht, erscheint er ohne sie.
- **Wer schon liest, bleibt bei seinem Vers,** wenn der Text neu umbricht, in allen Browsern gleich.
- Ein Link auf einen Vers, den es nicht gibt (`#/GEN/40,99`), öffnet das Kapitel statt den Anfang des Buchs.
- Die Korrektur aus v1.60 und zwei ältere sind dadurch ersetzt. Die Prüfung «landen» im App-Test stört die Seite absichtlich: späte Schrift, wachsender Inhalt, neuer Umbruch, Scrollen ohne Mensch, vier Bildschirmgrössen.

## v1.61 — 2026-12-31 — Jeremia 1–28 übersetzt

- **Jeremia 1–28 aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 689 Verse in 114 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel. Die App zeigt Jeremia erst, wenn auch die Kapitel 29–52 übersetzt sind; darum gibt es noch keine Kernanalyse und keine Zusammenfassung für das ganze Buch.
- **Wer redet, steht so sicher da wie im Text:** In den Klagen Jeremias ([[JER.11.18-JER.12.6]], [[JER.15.10-JER.15.21]], [[JER.17.14-JER.17.18]], [[JER.18.18-JER.18.23]], [[JER.20.7-JER.20.18]]) nennen Titel und Zusammenfassung ihn als Sprecher, weil der Zusammenhang ihn zeigt. An den übrigen Stellen ohne genannten Sprecher, zum Beispiel [[JER.8.18-JER.9.2]], heisst es «In der Ich-Form»; wer reden könnte, steht als Deutung in der Kernanalyse.
- **Ankündigungen bleiben Ankündigungen:** «Sieh, ich bringe …» steht im Lesetext wie im Hebräischen in der Gegenwart, in den Zusammenfassungen mit «wird» oder «kündigt an», damit es nicht wie ein Bericht klingt.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 100 Entscheide nennen eine gut begründete andere Lesart oder Deutung mit Bewertung, 43 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Menschen, Gruppen, Wesen und Orte:** 28 neue Einträge, mit den Kernanalysen verknüpft, zum Beispiel Hananja, Urija aus Kirjat-Jearim, Ahikam, die Klagefrauen, die Königin des Himmels, das Haus des Töpfers und das Scherbentor. Bestehende sind um Jeremia ergänzt: die Chaldäer, Joahas (bei Jeremia Schallum), Jojachin (bei Jeremia Jechonja oder Konja), Nehuschta, Schilo, das Tofet und das Tal Ben-Hinnom.
- **Stammbaum:** Wer zuerst in einem Prophetenbuch vorkommt, steht beim König, den der Text für dieses Kapitel nennt, zum Beispiel Hananja bei Zidkija ([[JER.28.1]]). Nennt der Text keinen, steht er beim Propheten, mit «Lebte in dieser Zeit».
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 337 Verse mit JHWH in Jeremia 1–28.
- **Gleicher Wortlaut:** Das Zitat aus [[JER.17.13]] in der offenen Frage zu [[JHN.8.6]] folgt dem übersetzten Text. Alle Verweise anderer Bücher auf Jeremia 1–28 stimmen mit der Verszählung der App überein.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu Jeremia fehlen noch.

## v1.60 — 2026-12-31 — Eine geöffnete Stelle bleibt an ihrem Platz

- **Behoben: Eine frisch geöffnete Adresse wie `#/GEN/1,31` landete manchmal beim Vers davor.** Kam die Schrift erst nach dem Sprung an, brach der Text neu um, und die App hielt das Nachrücken des Browsers für eigenes Scrollen. In Browsern, die nicht selbst nachrücken (`overflow-anchor`), rutschte die Stelle sogar um ganze Bildschirme weg, auch bei ganzen Kapiteln.
- **Jetzt** rückt die angesteuerte Stelle nach jedem neuen Umbruch wieder an ihren Platz, bis man selbst scrollt. Das gilt auch für Links aus anderen Programmen, die mehrere Verse öffnen.
- Nachgestellt mit verspäteter Schrift: 60 Aufrufe (10 Stellen, drei Bildschirmgrössen, mit und ohne Nachrücken), vorher 47 falsch, jetzt keiner. Neue Prüfung «landen» im App-Test. Geprüft in Chromium, nicht auf echten Geräten.

## v1.59 — 2026-12-31 — Verweise anderer Bücher auf die Psalmen berichtigt

- **Sieben falsche Versangaben berichtigt,** alle nach hebräischer Zählung gesetzt: bei Psalmen mit Überschrift liegt sie einen Vers höher als die Zählung der App. Betroffen waren Entscheide, Hintergrund, Weiterdenken und eine Kernanalyse zu [[MAT.5.3]], [[MAT.5.35]], [[MAT.6.5]], [[MAT.27.46]], [[MRK.15.34]], [[LUK.1.69]] und [[JHN.19.23-JHN.19.24]], zum Beispiel [[PSA.22.1]] statt Vers 2. Beim Hintergrund zu [[MAT.6.5]] stimmt jetzt auch der Vers aus Daniel ([[DAN.6.10]]).
- **Vier falsche Aussagen berichtigt:** [[PSA.75.8]] steht nicht bei den Propheten ([[REV.14.10]]); [[PSA.69.9]] ist in der hebräischen Bibel Vers 10 (Befund zu Johannes 2); Psalm 118 ist kein Wallfahrtslied, sondern gehört zum Hallel ([[MRK.11.9]]); [[PSA.80.8-PSA.80.16]] erzählt vom verwüsteten Weinstock, nicht von enttäuschender Frucht ([[JHN.15.1]]).
- **Zitate aus dem hebräischen Psalm haben den Wortlaut des Lesetexts,** in Hochdeutsch und Züritüütsch: 13 Stellen der Liste, zum Beispiel «zerschlagen» ([[REV.2.27]]), «Lobt Jah!» ([[REV.19.1]]) und «Korn vom Himmel» (Hintergrund zu Johannes 6), dazu acht weitere gleicher Art, die beim Durchsehen aufgefallen sind. Wo die griechische Fassung des Psalms gemeint ist, steht das jetzt dabei, zum Beispiel «Galle» in [[PSA.69.21]].
- **Bibeltext und Wortzuordnung sind unverändert.** Die Arbeitsregel zu 2. Samuel 22 sagt jetzt, dass Psalm 18 übersetzt ist.
- Von derselben Instanz am übersetzten Text nachgelesen; nicht von einer weiteren Instanz, nicht fachlich und nicht muttersprachlich geprüft.

## v1.58 — 2026-12-31 — Sprüche, Prediger und Hohelied übersetzt

- **Sprüche, Prediger und Hohelied ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 1254 Verse in 167 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für jedes der drei Bücher.
- **Einzelsprüche bleiben Einzelsprüche:** In [[PRO.10.1-PRO.22.16]] und [[PRO.25.1-PRO.29.27]] stehen die Sprüche in den Zusammenfassungen nebeneinander, ohne erfundenen Zusammenhang. Kehren ganze Sprüche wieder, haben sie denselben Wortlaut, zum Beispiel [[PRO.14.12]] und [[PRO.16.25]].
- **Prediger:** Der Redende heisst Kohelet, wie im hebräischen Text. Das Leitwort ist «Hauch» («Hauch, nichts als Hauch», [[ECC.1.2]]). Wo eine andere Stimme über Kohelet redet ([[ECC.1.1-ECC.1.2]], [[ECC.7.27]], [[ECC.12.8-ECC.12.14]]), ist das vermerkt.
- **Hohelied:** Der hebräische Text nennt keine Sprecher. Wer redet oder angeredet ist, steht nur dort als sicher, wo die hebräischen Formen es zeigen; alles andere ist als Deutung gekennzeichnet. Die Zusammenfassungen sagen, was dasteht, und deuten das Lied nicht als Bild für etwas anderes.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 179 Entscheide nennen eine gut begründete andere Lesart oder Deutung mit Bewertung, 123 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Menschen, Gruppen und Orte:** 24 neue Einträge (15 Menschen, 8 Gruppen, 1 Ort), mit den Kernanalysen verknüpft, zum Beispiel Agur, Lemuel und seine Mutter, die tüchtige Frau, Schulammit, die Töchter Jerusalems und Saron. 14 bestehende sind ergänzt, darunter Kohelet, Frau Weisheit, Frau Dummheit, die Geliebte und der Geliebte im Hohelied. Frau Weisheit und Frau Dummheit stehen neu unter «Wesen», denn die Sprüche stellen die Weisheit und die Dummheit nur wie Frauen dar.
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 87 Verse mit JHWH in den Sprüchen; in Prediger und Hohelied kommt der Name nicht vor, höchstens in der Kurzform Jah ([[SNG.8.6]]).
- **Zusammenfassung der Dichtung neu geschrieben,** am übersetzten Text aller fünf Bücher von Hiob bis Hohelied: Sie sagt jetzt zu jedem Buch, was darin steht; vorher nannte sie nur Themen.
- **Gleiche Wendung, gleicher Wortlaut:** «Überlass JHWH deine Werke» ([[PRO.16.3]]) steht jetzt wie in [[PSA.37.5]], und das Zitat aus [[PRO.16.33]] im Hintergrund zu Jona folgt dem übersetzten Text. Zitate im Neuen Testament sind nicht angeglichen, denn sie folgen dem griechischen Text.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesen Büchern fehlen noch.

## v1.57 — 2026-12-31 — Psalmen übersetzt

- **Alle 150 Psalmen aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 2461 Verse in 418 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Psalm, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Es ist das achtundvierzigste ganze Buch in der App.
- **Klagen bleiben Klagen, Bitten bleiben Bitten:** Auch harte Worte gegen Feinde stehen da, wie der Text sie sagt ([[PSA.137.8-PSA.137.9]]), und die Zusammenfassung nennt, wer sie spricht. Wer «ich» sagt, heisst «der Beter»; «David» steht dort, wo die Überschrift eine Lage aus seinem Leben nennt ([[PSA.51.1]]). Die Überschriften gehören zum Text und stehen in Vers 1; der Hinweis beim Vers erklärt unsichere Wörter wie «Maskil» oder «Sela».
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 315 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, zum Beispiel «wie ein Löwe» ([[PSA.22.16]]) und den fehlenden Satz in [[PSA.145.13]]; 206 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Gleicher Urtext, gleicher Wortlaut:** Kehrverse, doppelt überlieferte Psalmen (14 und 53, 40 und 70, 57, 60 und 108) und die Lieder in [[2SA.22.1-2SA.22.51]] und [[1CH.16.8-1CH.16.36]] stimmen dort überein, wo das Hebräische übereinstimmt. Unterschiede bleiben stehen. Zitate im Neuen Testament sind nicht angeglichen, denn sie folgen dem griechischen Text.
- **Menschen, Wesen und Orte:** 15 neue Einträge, mit den Kernanalysen verknüpft, zum Beispiel die Nachkommen Korachs, der Gesalbte in Psalm 2, der König und die Königstochter in Psalm 45, die Götter in Psalm 82, die Wüste Juda, Zoan und das Baka-Tal. 21 bestehende Einträge sind ergänzt, darunter Asaf, Achisch, Leviatan, Zion und die Verschleppten aus Juda.
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 632 Psalmverse mit JHWH. Dabei ist ein Fehler behoben: Mit «der HERR» heisst es jetzt richtig «Wenn der HERR Gott ist, dann folgt ihm nach!» ([[1KI.18.21]]), ebenso in [[JOS.22.34]]; vorher stand dort «Gott der HERR ist».
- **Altes Testament und Dichtung:** Die Zusammenfassung des Alten Testaments nennt neben der Klage jetzt auch das Lob, die der Dichtung auch Lieder, Klage, Bitte, Dank und Lob.
- **App:** Im Weg «Entdecken» konnte ein Satz, der im Buch mehrmals vorkommt, zugleich richtige und falsche Antwort sein (selten, zum Beispiel [[REV.3.6]]); das ist behoben. Ein Abschnitt aus einem einzigen Vers darf ohne Aufgabe bleiben. Die Buchseite zeigt auch dann nur den ersten Satz der Zusammenfassung, wenn danach eine Liste folgt. Beispiel für eine noch nicht übersetzte Stelle ist auf der Seite der Schnittstelle jetzt Micha 6 statt Psalm 23.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu den Psalmen fehlen noch.

## v1.56 — 2026-12-31 — 2. Chronik und Esra übersetzt

- **2. Chronik und Esra ganz aus dem Hebräischen und Aramäischen übersetzt**, in Hochdeutsch und Züritüütsch: 1102 Verse in 153 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für beide ganzen Bücher. Es sind das sechsundvierzigste und siebenundvierzigste ganze Buch in der App; damit sind alle Geschichtsbücher von Josua bis Ester übersetzt.
- **Unterschiede zu Könige bleiben stehen** und sind beim Vers vermerkt, nicht ausgeglichen: JHWH hilft Joschafat im Kampf ([[2CH.18.31]]), in 1. Könige steht davon nichts ([[1KI.22.32]]); Manasse betet und kehrt nach Jerusalem zurück ([[2CH.33.12-2CH.33.13]]), 2. Könige erzählt das nicht; Jojachin wird mit acht Jahren König ([[2CH.36.9]]), in 2. Könige mit achtzehn ([[2KI.24.8]]). Wo der Urtext dasselbe sagt, steht derselbe Wortlaut, auch bei den Psalmversen in Kapitel 6 und in den Listen von Esra 2 und Nehemia 7. Ein neues Werkzeug (`scripts/parallelen.py`) zeigt diese Stellen.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen und aramäischen Text. 98 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 51 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Zusammenfassung der Geschichtsbücher neu geschrieben,** am übersetzten Text aller zwölf Bücher: Sie erzählt jetzt den Weg vom Einzug in das Land bis in die Zeit der Könige von Persien; vorher nannte sie nur Themen.
- **Menschen, Gruppen und Orte:** 46 neue Einträge (22 Menschen, 15 Gruppen, 9 Orte), mit den Kernanalysen verknüpft, zum Beispiel Serach der Kuschiter, Jahasiël, Secharja, Oded, Kyrus, Darius, Tattenai und die ausländischen Frauen in Esra 10. Rund 60 bestehende Einträge sind ergänzt. Wer zuerst in 2. Chronik vorkommt, steht unter «Menschen» beim König seiner Zeit.
- **Schnittstelle:** Der Fall des Gottesnamens steht auch für die 337 Verse mit JHWH in 2. Chronik und Esra; «der HERR» ist damit in allen übersetzten Büchern einschaltbar.
- **Datenprüfung:** Falsch gebaute Bibelstellen-Marken («NUM.18.9-10» statt «NUM.18.9-NUM.18.10») sind jetzt ein Fehler; vorher fielen sie erst im App-Test auf.
- **1. Könige:** «Hiram-Abi» ([[1KI.7.13]]), «So sagt der König» ([[1KI.22.27]]) und die Zusammenfassung zu [[1KI.8.35]] sind an 2. Chronik angeglichen.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesen Büchern fehlen noch.

## v1.55 — 2026-12-31 — Baustein: erste Website umgestellt

- **Die CLS-Website zeigt Bibelstellen mit dem Baustein** statt mit einer eigenen Kopie der Texte.
- **Hinweise zu fehlenden Versen kürzer:** «Vers 37 steht hier nicht: Er fehlt in den ältesten erhaltenen Handschriften.» statt eines Satzes mit dem Kürzel der griechischen Ausgabe. Das gilt für die Schnittstelle; die App bleibt, wie sie war.
- **Lädt der Text nicht**, heisst der Link im Fenster «In Level Bible lesen» statt «Anderswo lesen», wenn er dorthin führt.

## v1.54 — 2026-12-31 — Bibelstellen für andere Programme

- **Textschnittstelle unter `/api/v1/`** (Entscheide Andi Neck): Bibeltext je Kapitel und je Buch, Datum der Fassung je Abschnitt, Hinweise zu Versen, die in den ältesten Handschriften fehlen, Hintergrund und Urtext Wort für Wort, in Hochdeutsch und Züritüütsch. Jede Website darf sie laden; der Vertrag steht in `schema/api-v1.json`, und eine Prüfung vergleicht jeden Vers mit `data/translations/`.
- **Baustein zum Einbinden:** Ein Skript öffnet Links zu Bibelstellen als Fenster auf der fremden Seite, ohne iFrame, Cookies und Zählung. Es zeigt nur den Vers; Hintergrund und Urtext gibt es auf Wunsch des Programms. Beispiel: https://levelbible.pages.dev/api/v1/
- **Verszählung und Gottesname:** Menschen sehen die Zählung deutscher Bibeln («Jona 2,1» für [[JON.1.17]]). Statt JHWH ist «der HERR» einschaltbar; der Fall steht für alle 2895 hochdeutschen Verse mit JHWH in `data/divine-names/`: 2751 übernommen aus der CLS-Website, 144 in 1. Chronik neu.
- Die App und ihre Pakete sind unverändert. Anleitung, auch für CLS und Zakkai: [SCHNITTSTELLE.md](docs/SCHNITTSTELLE.md). Geprüft in Chromium, nicht auf echten Geräten und nicht mit Bildschirmlesern.

## v1.53 — 2026-12-31 — 1. Chronik übersetzt

- **1. Chronik ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 942 Verse in 112 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Es ist das fünfundvierzigste ganze Buch in der App.
- **Unterschiede zu Samuel und Könige bleiben stehen** und sind beim Vers vermerkt, nicht ausgeglichen: Satan reizt David zur Zählung auf ([[1CH.21.1]]), in 2. Samuel ist es JHWH ([[2SA.24.1]]); Elhanan erschlägt Lachmi, den Bruder Goliats ([[1CH.20.5]]), in 2. Samuel Goliat ([[2SA.21.19]]). Wo der Urtext dasselbe sagt, steht derselbe Wortlaut; das Lied in Kapitel 16 ist mit den Psalmen abgesprochen.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 66 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 36 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten. In [[1CH.25.3]] fehlt im hebräischen Text ein Name; der Lesetext lässt die Lücke sichtbar.
- **Namenlisten lesbar gemacht:** Titel und Zusammenfassungen sagen, zu wem eine Liste führt; wer mit «er» oder «sein Sohn» gemeint ist, bleibt offen, wo der Text es offenlässt.
- **Menschen, Gruppen und Orte:** 25 neue Einträge (12 Menschen, 9 Gruppen, 4 Orte), mit den Kernanalysen verknüpft, zum Beispiel Jabez, Scheera, Asaf, Heman, Jedutun, Amasai, die Sänger und die Torhüter zur Zeit Davids und das Zelt für die Lade in Jerusalem. 40 bestehende Einträge sind um 1. Chronik ergänzt, zum Beispiel Zadok, Isch-Boschet, Obed-Edom und die Bundeslade.
- **1. und 2. Samuel:** Vier Kapitel zitieren im Entscheid beim Vers jetzt den übersetzten Wortlaut von 1. Chronik, zum Beispiel [[2SA.23.17]] zu [[1CH.11.19]]. Am Lesetext ändert sich nichts.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesem Buch fehlen noch.

## v1.52 — 2026-12-31 — Züritüütsch: «kein Maa, kei Frau, keis Huus»

- **«kei» richtet sich nach dem Geschlecht des Worts** (Entscheid Andi Neck): männlich «kein Sohn» ([[2KI.4.14]]), weiblich und in der Mehrzahl «kei Pflanze» ([[GEN.2.5]]), sächlich «keis Brot» und «keis Wasser» ([[1KI.13.9]]). Vorher stand männlich immer «kei» und sächlich beides. 403 Verse, die Wortzuordnung, Zusammenfassungen, Hinweise und Hintergrundtexte sind angeglichen. Das Prüfwerkzeug meldet die alte Form bei eindeutigen Wörtern; wo Einzahl und Mehrzahl gleich lauten («Chind», «Zeiche»), ist nach dem Sinn entschieden.

## v1.51 — 2026-12-31 — Züritüütsch: «en einzigi Stund»

- **Vor einem weiblichen Wort mit Vokal heisst der Artikel «en»** (Entscheid Andi Neck): «en einzigi Stund» ([[MAT.26.40]]), «en Antwort», «en Abgab». Vor Konsonant bleibt «e gueti Frau». 91 Verse und die Zusammenfassungen, Hinweise und Hintergrundtexte sind angeglichen; das Prüfwerkzeug meldet die alte Form.

## v1.50 — 2026-12-31 — Züritüütsch: «hät de Mose grüeft»

- **«rüefe» steht überall mit dem Wenfall** (Entscheid Andi Neck): «JHWH hät de Mose grüeft» ([[LEV.1.1]]) statt «em Mose grüeft», ebenso «du häsch mich grüeft» ([[1SA.3.5]]). «Em Volk zuerüefe» und «hinder em Bueb häre rüefe» bleiben. Bibeltext, Wortzuordnung und Zusammenfassungen sind angeglichen; das Prüfwerkzeug meldet die alte Form.

## v1.49 — 2026-12-31 — Züritüütsch: zehn Formen entschieden, «Hiob» überall gleich

- **Zehn Mundartformen in allen Büchern einheitlich** (Entscheid Andi Neck nach Vorlage mit Satzbeispielen und Auszählung echter Texte): «goldig», «findt», «erchläre», «eigeni», «söttig», «zuen em» (betont bleibt «zu ihm»), «gscheht», «sibte», «befiehlt», «ich gib». Bibeltext, Wortzuordnung, Zusammenfassungen und Erklärtexte sind angeglichen; `scripts/mundart.py` prüft die Formen auch in neuen Übersetzungen.
- **Anrede an Gott:** In Gebeten heisst es auf Züritüütsch «JHWH, du Gott vo Israel» statt «JHWH, de Gott vo Israel», zum Beispiel [[1KI.8.23]]. Wo über Gott gesprochen wird, bleibt der Artikel.
- **Kürzel passen zum Buchnamen:** Die App zitiert «Hiob 19,25», «Pred 3,1» und «Hes 37,1» statt «Ijob», «Koh» und «Ez», ebenso «Rut» statt «Ruth». Esra, Obadja und Jona heissen beim Zitieren jetzt wie in der übrigen Dokumentation «Esra», «Obd» und «Jona». Ein Test vergleicht die zwei Listen der Kürzel. Eingaben mit den alten Kürzeln funktionieren weiterhin. Auch in den Erklärtexten steht überall «Hiob».
- Regeln in [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md) und [BIBELSTELLEN.md](docs/BIBELSTELLEN.md). Muttersprachlich geprüft sind die Texte als Ganzes nicht.

## v1.48 — 2026-12-29 — Nehemia, Ester und Hiob übersetzt

- **Nehemia, Ester und Hiob ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 1642 Verse in 202 Abschnitten (Nehemia 405, Ester 167, Hiob 1070 Verse), mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für jedes Buch. Damit stehen vierundvierzig ganze Bücher in der App.
- **Hiob: Wer spricht, bleibt erkennbar.** Was Elifas, Bildad, Zofar und Elihu sagen, ist in Titeln und Zusammenfassungen als ihre Rede kenntlich; die Reden der drei Freunde verweisen auf JHWHs Urteil am Schluss ([[JOB.42.7]]). «Der Satan» steht mit Artikel wie im Hebräischen. Was der Text offenlässt, bleibt offen, zum Beispiel wer der «Löser» ist ([[JOB.19.25]]) und was Hiob aufgibt und bereut ([[JOB.42.6]]).
- **Ester:** Der Lesetext folgt dem hebräischen Text, der Gott nirgends nennt; die längere griechische Fassung ist bei den Textformen vermerkt.
- **Nehemia 7,68** fehlt im hebräischen Grundtext; nach dem UBS-Bericht ist der Vers beim Abschreiben ausgefallen. Der Lesetext lässt die Lücke sichtbar, und die App führt zum Vers davor, wo steht, was dazu bekannt ist.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 197 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, davon 156 in Hiob; 147 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Menschen, Gruppen, Wesen und Orte:** 56 neue Einträge (20 Menschen, 28 Gruppen, 3 Wesen, 5 Orte), mit den Kernanalysen verknüpft, zum Beispiel Sanballat, Waschti, Hegai, die Frau und die Töchter Hiobs, Behemot, Leviatan, das Land Uz und Susa. Die Söhne Gottes aus 1. Mose 6 und die Chaldäer sind um Hiob ergänzt. Unter «Prophetinnen» steht neu, dass der Text sie so nennt, nicht mehr, dass alle im Auftrag Gottes reden; bei Noadja sagt er das nicht ([[NEH.6.14]]).
- **Züritüütsch in allen Büchern angeglichen,** jeweils nach der häufigsten Form im Bestand: Einzahl «Chammer», «Fröid», «gulte», «ich gaa / ich staa», «chlage» und «Chlag», «zgrund», Gleit-n nur vor er, es, em, en («wie alli», aber «wien en Maa»). Regeln in [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), geprüft von `scripts/mundart.py`.
- **Hinweise beim Vers:** «Manche» und «umstritten» stehen in den drei Büchern nur noch, wo eine Quelle im Projekt es belegt.
- **Arbeitsblatt für Übersetzer:** Hebräische Wörter stehen immer mit Abstand; in Hiob war eine Zuordnung sonst falsch lesbar.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesen Büchern fehlen noch.

## v1.47 — 2026-12-29 — 1. Könige übersetzt

- **1. Könige ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 816 Verse in 89 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Es ist das einundvierzigste ganze Buch in der App.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 49 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 38 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten. Beispiele: Jerobeam «blieb in Ägypten» oder «kehrte aus Ägypten zurück» ([[1KI.12.2]]), «vierzigtausend» oder «viertausend Stallplätze» ([[1KI.4.26]]), Elija «sah es» oder «fürchtete sich» ([[1KI.19.3]]).
- **Offenes bleibt offen:** Was unklar oder verschieden erzählt ist, ist nicht ausgeglichen, sondern beim Vers vermerkt, zum Beispiel wo die Hunde Ahabs Blut auflecken sollen und wo es geschieht ([[1KI.21.19]], [[1KI.22.38]]) und wer in [[1KI.13.23]] den Esel sattelt.
- **Gleicher Satz, gleicher Wortlaut:** Die wiederkehrenden Sätze zu den Königen (Regierungszeit, Urteil, Tod, Nachfolger) sind im ganzen Buch gleich übersetzt; die Vorlage dafür ist mit 2. Könige abgesprochen.
- **Menschen, Gruppen, Wesen und Orte:** 82 neue Einträge (45 Menschen, 14 Gruppen, 3 Wesen, 19 Orte, 1 Sache), mit den Kernanalysen verknüpft, zum Beispiel Adonija, Rehabeam, Ahab, Isebel, Nabot, die Witwe von Sarepta, Micha, der Karmel und Samaria. 44 bestehende Einträge sind um 1. Könige ergänzt, zum Beispiel Joab, Batseba, Hiram, Beth-El und der Horeb.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesem Buch fehlen noch.

## v1.46 — 2026-12-29 — 2. Könige übersetzt

- **2. Könige ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 719 Verse in 99 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Es ist das vierzigste ganze Buch in der App.
- **Wiederkehrende Sätze überall gleich:** Die Rahmensätze zu den Königen (Antritt, Dauer, Urteil, Verweis auf ein anderes Buch, Tod, Nachfolger) haben im ganzen Buch denselben Wortlaut, wo der Urtext dasselbe sagt; Namen, Ämter und Tempelteile sind mit 1. Könige abgesprochen.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 52 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 57 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten. Beispiele: der längere Text der Septuaginta zum Grab des Mannes Gottes ([[2KI.23.16]]), «Edom» oder «Aram» ([[2KI.3.26]]).
- **Offenes bleibt offen:** Wo sich die Jahreszahlen der Könige nicht miteinander verrechnen lassen, stehen sie, wie der Text sie nennt; ob Pul und Tiglat-Pileser derselbe König sind, sagt 2. Könige nicht.
- **Menschen, Gruppen, Wesen und Orte:** 85 neue Einträge (50 Menschen, 23 Gruppen, 2 Wesen, 10 Orte), mit den Kernanalysen verknüpft, zum Beispiel Naaman und die junge Israelitin, Gehasi, Hasaël, Jehu, Atalja, Joscheba, Sanherib, die Prophetin Hulda, der Pharao Necho, Zidkija und Gedalja; dazu Ergänzungen bei bestehenden wie dem Engel JHWHs, den Aramäern, Mizpa und Bet-Schemesch.
- **Zusammenfassung des Buchs** am übersetzten Text neu geschrieben.
- **Stammbaum:** Wer in der Zeit der zwei Reiche lebt und keine Familie auf der Bahn hat, steht jetzt nach einer Regel beim König von Juda, zu dessen Zeit die Königsbücher zuerst von ihm erzählen; vorher war das eine Liste von Hand.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesem Buch fehlen noch.

## v1.45 — 2026-12-29 — 1. Samuel übersetzt

- **1. Samuel ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 810 Verse in 108 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Es ist das neununddreissigste ganze Buch in der App.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 103 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, zum Beispiel, was Saul beim Los sagt ([[1SA.14.41]]) und ob er schweigt oder ob ein Monat vergeht ([[1SA.10.27]]); 23 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten. In [[1SA.13.1]] fehlt im hebräischen Text eine Zahl; der Lesetext lässt die Lücke offen.
- **Gleicher Wortlaut, wo der Urtext dasselbe sagt:** Samuels Rückblick auf die Zeit der Richter (Kapitel 12) und die Auswahl durch das Los (Kapitel 10) sind mit Josua und Richter abgeglichen. Namen, Titel und Leitwörter sind mit 2. Samuel und den Büchern der Könige abgesprochen.
- **Menschen, Gruppen und Orte:** 69 neue Einträge (30 Menschen, 15 Gruppen, 24 Orte), mit den Kernanalysen verknüpft, zum Beispiel Hanna, Jonatan, Abigajil, Doëg und die Frau in En-Dor. Weitere Einträge sind um 1. Samuel ergänzt: fünf aus 2. Samuel (Abner, Abischai, Abjatar, Gad, Palti) und zehn ältere, darunter die Philister, Amalek, Schilo und Gibea. Im Stammbaum steht Sauls Familie neu mit Frau, Onkel und den Söhnen aus [[1SA.14.49]] und [[1SA.31.2]].
- **Zusammenfassungen:** Regel 28 und Ergänzungen zu den Regeln 11, 20, 25 und 27 in [docs/VERDICHTUNG.md](docs/VERDICHTUNG.md): offen lassen, wer gemeint ist oder wer tötet, wenn der Text es offen lässt; Gezähltes heisst wie im Text.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesem Buch fehlen noch.

## v1.44 — 2026-12-29 — 2. Samuel übersetzt

- **2. Samuel ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 695 Verse in 96 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Es ist das achtunddreissigste ganze Buch in der App.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 99 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 68 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten. Beispiele: «Aramäer» oder «Edom» ([[2SA.8.13]]), «vierzig Jahre» oder «vier Jahre» ([[2SA.15.7]]), Michal oder Merab ([[2SA.21.8]]).
- **Offenes bleibt offen:** Was der Text verschieden erzählt, ist nicht ausgeglichen, sondern beim Vers vermerkt, zum Beispiel wer Goliat erschlägt ([[2SA.21.19]]) und ob Ziba oder Mefi-Boschet die Wahrheit sagt ([[2SA.16.3]], [[2SA.19.27]]).
- **Menschen, Gruppen und Orte:** 84 neue Einträge (46 Menschen, 17 Gruppen, 21 Orte), mit den Kernanalysen verknüpft, zum Beispiel Joab, Mefi-Boschet, Batseba, Urija, Davids Tochter Tamar, Ahitofel, Rizpa und die zwei klugen Frauen aus Tekoa und Abel.
- **Zitate angeglichen:** Der Hintergrund zu [[MAT.21.14]] und eine Anmerkung zu [[2CO.6.18]] führen 2. Samuel jetzt im Wortlaut der eigenen Übersetzung an.
- **Stammbaum:** Kinder von Davids Kindern, die nicht in der Linie zu Jesus stehen, bekommen ihren Zweig jetzt unter der Reihe der Geschwister (zum Beispiel Absaloms Tochter Tamar); vorher brach die Anzeige ab. Der Test zur Suche prüft, ob Menschen dazukommen, statt die Treffer zu zählen.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesem Buch fehlen noch.

## v1.43 — 2026-12-28 — Josua und Richter übersetzt

- **Josua und Richter ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 1276 Verse in 213 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für jedes der zwei Bücher. Damit sind siebenunddreissig ganze Bücher in der App lesbar.
- **Gleicher Bericht, gleicher Wortlaut:** Was beide Bücher erzählen, ist gleich übersetzt, wo der Urtext dasselbe sagt (Hebron und Debir, die nicht vertriebenen Kanaaniter, Josuas Tod). Unterschiede bleiben sichtbar, zum Beispiel Juda oder Benjamin bei den Jebusitern ([[JOS.15.63]], [[JDG.1.21]]).
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 137 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 113 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Jos 21,36–37** fehlt in fast allen hebräischen Handschriften der masoretischen Überlieferung. Die Verse stehen im Lesetext, gekennzeichnet und mit eigenem Hinweis in der App; Prüfung und Test gibt es dafür jetzt auch im Alten Testament.
- **Menschen, Gruppen, Wesen und Orte:** 122 neue Einträge (48 Menschen, 27 Gruppen, 7 Wesen, 40 Orte), mit den Kernanalysen verknüpft, zum Beispiel Rahab, die Leute von Gibeon, Ehud, Debora, Jaël, Gideon, Jiftachs Tochter, Simson, Delila und die Nebenfrau des Leviten. Die Seite «Frauen» hat dafür ein neues Thema «Weitere Frauen».
- **Botenformel überall gleich:** Nach «So spricht …» stehen keine eigenen Anführungszeichen mehr; betroffen waren fünf Stellen in 2. und 4. Mose ([[EXO.32.27]], [[NUM.20.14]], [[NUM.22.16]]).
- **Zusammenfassungen:** sieben neue Regeln in [docs/VERDICHTUNG.md](docs/VERDICHTUNG.md) (21–27), unter anderem: eine Bedingung auch im Kurzsatz nennen, Gefühle und Gründe nur aus dem Text, Gewalt mit den Worten des Lesetexts.
- **Züritüütsch** über alle Bücher an das Regelwerk angeglichen, zum Beispiel «müese», «nachejage», «treit», «Fäscht», «zmitzt»; `scripts/mundart.py` prüft die Formen.
- **Warnung beim Beiziehen der Septuaginta:** Bei drei Versen steht in der digitalen Ausgabe von Swete der Apparat im Lauftext ([[JDG.18.8]], [[1SA.11.11]], [[2KI.23.31]]); `scripts/zeugen.py` weist darauf hin.
- **Kernanalysen bestätigt:** 70 Kernanalysen galten seit v1.42 als veraltet. Der Vergleich mit dem Wortlaut zur Zeit ihrer Prüfung zeigt, dass sich nur Anführungszeichen geändert haben; die Meldungen sind damit erledigt.
- **Aufträge:** Die zwei Bücher der Chronik warten, bis Samuel und Könige auf `main` sind, damit Gleiches gleich übersetzt wird.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesen Büchern fehlen noch.

## v1.42 — 2026-12-28 — Wörtliche Rede überall gleich gekennzeichnet

- **Jede wörtliche Rede hat Anführungszeichen am Anfang und am Ende**, in Hochdeutsch und Züritüütsch. Neu haben sie die grossen Reden bei Matthäus (Bergpredigt, Kapitel 10, 13, 18, 23 und 24–25) und die Abschiedsrede bei Johannes (Kapitel 13–16), dazu einzelne Worte in Lukas 11, Obadja und 2. Thessalonicher 3. Die grossen Reden standen bisher ohne Zeichen, anders als bei Markus und Lukas.
- **Fehler berichtigt:** fehlende Schlusszeichen in [[RUT.2.9]] und [[MAT.25.30]], ein Schlusszeichen ohne Anfang in [[MAT.18.35]], falsche Ebenen in der Mundart ([[JHN.13.29]], [[JHN.15.20]], [[JHN.15.25]], [[JHN.16.5]], [[MAT.15.5]]). Rede in der Rede ist an 20 weiteren Stellen gekennzeichnet, zum Beispiel im Vaterunser. Zusammen ändern sich 235 Verse, beide Sprachen gezählt; der Wortlaut ist unverändert.
- **Regel:** Wann Zeichen stehen, wann nicht und auf welcher Ebene, steht in [docs/UEBERSETZEN.md](docs/UEBERSETZEN.md) («Wörtliche Rede») und gilt für die ganze Bibel. Die Einstellungen der App erklären die Zeichen.
- **Prüfung:** `scripts/rede.py` prüft jedes Buch über die Kapitelgrenzen hinweg: fehlender Anfang oder Schluss, falsche Ebene, Redeeinleitung ohne Zeichen, Unterschiede zwischen den Sprachen. Das Werkzeug `scripts/authoring/redezeichen.py` hat die Zeichen gesetzt.
- **Wortzuordnung:** Ein vorangestelltes ‹ gehört nicht mehr zum zugeordneten Wort (386 Einträge).
- Der Hinweis kam aus der App der CLS.

## v1.41 — 2026-12-28 — 5. Mose übersetzt, die Tora ist vollständig

- **5. Mose ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 959 Verse in 120 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Es ist das fünfunddreissigste ganze Buch in der App; damit sind alle fünf Bücher der Tora lesbar.
- **Gleicher Wortlaut, wo der Urtext dasselbe sagt:** Die zehn Worte (5,6–21), die Tierliste, die Feste und die Berichte aus der Wüste sind mit 2. bis 4. Mose abgeglichen. Unterschiede des Urtexts bleiben sichtbar, zum Beispiel die andere Begründung des Sabbats.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 58 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 52 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten. Beispiele: «Söhne Israels» oder «Söhne Gottes» (32,8), «Ebal» oder «Garizim» (27,4).
- **Menschen, Gruppen und Orte:** 22 neue Einträge, zum Beispiel die Refaiter, der Prophet wie Mose, Ebal, Garizim und Nebo, dazu Ergänzungen bei bestehenden wie Mose, Josua, Sihon und Og; mit den Kernanalysen verknüpft.
- **Zusammenfassung der Tora** am übersetzten Text aller fünf Bücher nachgeführt: Vorfahren, Auszug, Bund am Sinai, Wüste und die Worte des Mose in Moab waren nicht genannt.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesem Buch fehlen noch.

## v1.40 — 2026-12-28 — 1. Mose ganz übersetzt

- **1. Mose 28–50 aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 759 Verse in 95 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel, dazu Kernanalyse und Zusammenfassung für das ganze Buch. Damit ist 1. Mose vollständig (1533 Verse) und neu in der App lesbar, als vierunddreissigstes ganzes Buch.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 71 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 23 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Offenes bleibt offen:** Wer Josef verkauft (37,28), wer am Jabbok mit Jakob ringt oder was «Schilo» in 49,10 heisst, sagt der Text nicht eindeutig; die Entscheide beim Vers nennen die Möglichkeiten.
- **Menschen, Gruppen und Orte:** 55 neue Einträge für diese Kapitel, zum Beispiel Lea, Dina, Tamar, Juda, Benjamin, Potifars Frau, Mahanaim und Dotan, dazu Ergänzungen bei bestehenden wie Esau, Laban und Beth-El; mit den Kernanalysen verknüpft.
- **Gleich behandelt in der ganzen Bibel:** Mischt ein Schritt im Aufbau eines Abschnitts «daraus folgt» und «dagegen», meldet das Werkzeug es jetzt schon beim Schreiben. Zwei Stellen in 1. Mose 4 und 6 sind umformuliert.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesem Buch fehlen noch.

## v1.39 — 2026-12-28 — Berichtigt: handelnde Menschen ohne Namen erscheinen jetzt wirklich

- **In v1.38 angekündigt, aber in der App nicht zu sehen:** Die Angabe, wer im Abschnitt ohne Namen handelt, ging beim Aufteilen in Kapitelpakete verloren, und der Test dazu war zu weit gefasst. Jetzt steht zum Beispiel Paulus bei Apostelgeschichte 9,27 unter «Im selben Abschnitt»; der Test prüft genau diese Liste.
- **Offline-Test** wartet auf den Inhalt statt auf eine feste Zeit; auf GitHub schlug er deshalb zweimal fehl.

## v1.38 — 2026-12-28 — Handelnde Menschen auch ohne Namen beim Abschnitt

- **Wer im Abschnitt handelt oder spricht, steht jetzt da,** auch wenn der Text nur «er» oder «sie» sagt, zum Beispiel Paulus in Apostelgeschichte 9,26–31 oder Jesus in Markus 8,31–38. Quelle sind die Kernanalysen. Ausgenommen sind Briefe (dort wären es bei jedem Abschnitt Absender und Empfänger); Gott und der Heilige Geist stehen nur, wo der Text sie nennt.
- **Übersetzungsaufträge erfassen Menschen, Gruppen und Orte gleich mit,** am Schluss und nach dem Stand auf `main`, damit niemand doppelt angelegt wird ([UEBERSETZEN.md](docs/UEBERSETZEN.md)). `scripts/authoring/figuren.py` nimmt dafür alle Bücher und auch halb übersetzte an.
- **Züritüütsch:** letzte Reste angeglichen («deethii», «dänke», «düüte», «düütlich»), nur in Erklärtexten; der Bibeltext ist unverändert. `mundart_angleichen.py` erfasst neu auch die Quelltexte zu Menschen und Orten.

## v1.37 — 2026-12-28 — 4. Mose: «sieh» und «seht» in der direkten Rede

- **Wie in den übrigen Büchern:** Spricht jemand einen Menschen an, steht «sieh», spricht er mehrere an, «seht» (Mundart «lueg» / «lueged»); beim Erzählen bleibt «siehe». 19 Verse in 4. Mose sind angepasst, samt Wortzuordnung und der Zusammenfassung zu 4. Mose 17,8–13. Ist niemand Bestimmtes angesprochen, bleibt «siehe» (4. Mose 23,9; 25,12); so steht es neu auch in der Regel ([UEBERSETZEN.md](docs/UEBERSETZEN.md)).
- **29 Kernanalysen bestätigt,** die als veraltet gemeldet waren: Geändert hatten sich in ihren Versen nur dieses Wort, fehlende Leerzeichen und der Rest einer Anmerkung (1. Mose 26,11).

## v1.36 — 2026-12-28 — Menschen, Gruppen und Orte in allen übersetzten Büchern

- **422 neue Einträge** für 1. Mose 1–27, 2. bis 4. Mose, die Apostelgeschichte und Römer bis Offenbarung: 171 Menschen, 106 Gruppen, 35 Wesen, 108 Orte und 2 Gegenstände, in Hochdeutsch und Züritüütsch. Jeder Eintrag sagt kurz, wer oder was es ist, mit den Bibelstellen dazu, und trennt, was im Text steht, von dem, was andere Quellen oder die Überlieferung sagen.
- **Gleiche Namen sind getrennt,** zum Beispiel drei Hananias, zwei Henoch, zwei Lamech, vier Männer namens Gaius und mehrere Jakobus und Judas. Wo offen ist, ob zwei dieselbe Person sind, steht es im Eintrag.
- **In der App beim Vers:** Welche Menschen in einem Vers vorkommen, liest die App jetzt aus den Eigennamen des Urtexts (STEPBible) statt aus einer Liste von Hand; ergänzt sind Verse, in denen jemand ohne Namen handelt. Damit zeigen auch 2. bis 4. Mose Menschen an.
- **Kernanalysen verknüpft:** Rund 900 Abschnitte, Kapitel und Bücher nennen jetzt die bestimmte Person oder den Ort statt eines Platzhalters.
- **Werkzeug und Prüfung:** `scripts/authoring/figuren.py` schreibt die Einträge aus `scripts/authoring/figuren_daten/` und prüft, dass Bibelstellen in beiden Sprachen übereinstimmen, Zitate wörtlich in der Übersetzung stehen und die Mundart den Regeln folgt. Aufnahmeregeln in [DATENMODELL.md](docs/DATENMODELL.md).
- Von weiteren Instanzen inhaltlich und getrennt davon sprachlich gegengelesen; nicht fachlich und nicht muttersprachlich geprüft.

## v1.35 — 2026-12-28 — Züritüütsch: «deet», «bin ich», «morn»

- **Drei Formen nach dem Vergleich mit echten Texten umgestellt** (Entscheid Andi Neck): «deet» statt «dört», «bin ich» statt «bi ich», «morn» statt «moorn», an rund 940 Stellen in allen Büchern, samt Wortzuordnung. Ebenso einheitlich «chan ich». Belege und Zählung stehen in [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), «Festlegungen aus dem Vergleich». Muttersprachlich nicht geprüft.

## v1.34 — 2026-12-28 — Züritüütsch an echten Texten verglichen und vereinheitlicht

- **Verglichen mit dem, was Leute heute schreiben:** 327 Züritüütsch-Artikel der Alemannischen Wikipedia, dazu Blogs, eine Predigt, Geschichten und eine Leseprobe. Gezählt wurde nur die Schreibweise, übernommen ist nichts. Quellen, Zählweise und Grenzen stehen in [ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md), «Festlegungen aus dem Vergleich».
- **«nur» und «Gebät»** (Entscheid Andi Neck): überall «nöd nur mini Füess» statt «nu» oder «nume», und «s Gebät» neben «bätte».
- **Rund 2700 Stellen in allen Büchern angeglichen,** zum Beispiel «legge», «driissg», «Quelle», «Schmerz», «bräche», «Ernte». Grundform und Mittelwort sind unterschieden («häretrete» und «häreträtte», «priise» und «prise»). Der Sinn bleibt gleich. Muttersprachlich nicht geprüft.
- **Berichtigt:** In 1. Mose 26,11 stand der Rest einer Anmerkung mitten im Vers, in beiden Sprachen (die App zeigt das Buch noch nicht). Das Autorenwerkzeug liest solche Angaben jetzt richtig, und die Datenprüfung meldet jede Zahl, Klammer oder jedes griechische und hebräische Zeichen im Lesetext.
- **Ablauf:** Übersetzungssitzungen melden Folgearbeiten im Schlussbericht, die leitende Sitzung sammelt sie über alle Bücher ([UEBERSETZEN.md](docs/UEBERSETZEN.md)).

## v1.33 — 2026-12-28 — Negativtests der Datenprüfung in Sekunden statt Minuten

- **`scripts/test_validate.py` braucht allein rund 11 statt 378 Sekunden** (in `auftrag.py pruefungen`, neben den Browserprüfungen, 34 statt rund 330), und die Laufzeit wächst nicht mehr mit der Zahl der übersetzten Bücher. Die Fehler werden in einen Ausschnitt der Daten eingebaut statt in den ganzen Bestand: die Dateien, welche die Fälle berühren, und alles, worauf sie verweisen (rund 880 von 30 000 Dateien). Das Werkzeug stellt ihn bei jedem Lauf neu aus den aktuellen Daten zusammen.
- **Gleich viel geprüft:** Alle 38 Fälle sind in Name und erwarteter Meldung unverändert. Neu zeigt ein eigener Lauf ohne eingebauten Fehler, dass der Ausschnitt fehlerfrei ist und keine der erwarteten Meldungen schon von selbst kommt. Der Fall «Zitat aus einem unübersetzten Buch» bleibt auch dann geprüft, wenn alle Bücher übersetzt sind. Den ganzen Bestand prüft weiterhin `scripts/validate.py`, lokal und auf GitHub vor den Negativtests.
- **Behoben:** `scripts/mundart.py` las bei der Prüfung einer Datenkopie den echten Bestand statt der Kopie.

## v1.32 — 2026-12-28 — Mundartformen über alle Bücher angeglichen, fehlende Leerzeichen ergänzt

- **Züritüütsch einheitlich geschrieben:** Rund 700 Stellen in Bibeltext, Zusammenfassungen und Hintergrund folgen jetzt denselben Formen, z. B. «Brüeder», «er isch blibe» (geblieben) neben «bliibe» (bleiben), «ine choo» getrennt, «vomene», «i ere», «as Land». Die Regeln standen meist schon im Regelwerk oder folgen daraus ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md)); der Wortlaut bleibt gleich. Muttersprachlich nicht geprüft.
- **Fehlende Leerzeichen** in 2. und 4. Mose ergänzt (z. B. 2. Mose 33,8 «Undwenn»), dazu ein überzähliges in 1. Mose 24,58, in beiden Sprachen. Das Autorenwerkzeug klebte zwei Wörter zusammen, wenn nach einer Anmerkung der Abstand fehlte; das ist behoben, und die Datenprüfung meldet solche Stellen.
- **Werkzeuge:** `scripts/mundart.py` meldet die neuen Formen, `scripts/authoring/mundart_angleichen.py` wendet eindeutige Mundartregeln auf den ganzen Bestand samt Wortzuordnung und Quellen an. Der Bedienungstest endet ohne Testbrowser jetzt mit einem Fehler, statt als bestanden zu gelten.

## v1.31 — 2026-12-28 — Galater bis Jakobus übersetzt, Neues Testament vollständig

- **Zehn Briefe ganz aus dem Griechischen übersetzt**, in Hochdeutsch und Züritüütsch: Galater, Epheser, Kolosser, 1. und 2. Thessalonicher, 1. und 2. Timotheus, Philemon, Hebräer und Jakobus, 1167 Verse in 165 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Damit ist das ganze Neue Testament übersetzt; dreiunddreissig ganze Bücher sind in der App lesbar.
- **Andere Lesarten:** 231 stehen beim Vers, mit Angaben dazu, was sich im Sinn ändert, woher der Unterschied kommen kann und was in den Abschriften der frühen Handschriften steht.
- **Offene Fragen bleiben sichtbar:** Wo der griechische Text mehrere Deutungen zulässt (z. B. «Glaube an Christus» oder «Treue Christi» im Galaterbrief, die Weisungen an Frauen in 1. Timotheus 2, die Mächte und Gewalten in Kolosser 2), nennt der Entscheid beim Vers die anderen Möglichkeiten.
- **Regeln für Briefe** ([VERDICHTUNG.md](docs/VERDICHTUNG.md), Regeln 17–20): Jede Kurzfassung nennt die Handelnden und die Angesprochenen, ein angeführtes Schriftwort behält seinen Sprecher, das «wir» der Absender wird einheitlich wiedergegeben, und beim Kürzen kommt keine Begründung dazu, die der Text nicht hat. In der Mundart ist der Dativ «eme» festgelegt («mit eme reine Gwüsse»).
- **Zusammenfassungen darüber geprüft:** «Briefe des Paulus» stützt sich jetzt auf alle dreizehn Briefe, «Hebräer bis Judas» und «Bibel» sind am Text nachgeführt; die früheren Fassungen bleiben erhalten.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund gibt es erst zu den Büchern als Ganzes; Hintergrund zu den Abschnitten, Deutungen und Weiterdenken fehlen noch.

## v1.30 — 2026-12-28 — Römer, 1. und 2. Korinther übersetzt

- **Römer, 1. Korinther und 2. Korinther ganz aus dem Griechischen übersetzt**, in Hochdeutsch und Züritüütsch: 1127 Verse in 149 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Damit sind dreiundzwanzig ganze Bücher in der App lesbar.
- **Schluss des Römerbriefs nach [VERSBESTAND.md](docs/VERSBESTAND.md):** Röm 16,25–27 steht im Lesetext, weil die ältesten Handschriften die Verse haben; die griechischen Wörter dazu kommen aus einer eigenen Wortliste (STEPBible TAGNT). Röm 16,24 fehlt den ältesten Handschriften und steht in ⟦ ⟧.
- **Lesarten beim Vers:** An 249 Stellen steht, was sich mit einer anderen Lesart ändert und was in den Abschriften der frühen Handschriften steht, z. B. «wir haben Frieden» oder «lasst uns Frieden haben» (Röm 5,1).
- **Strittige Auslegungen offen benannt,** im Entscheid beim Vers, unter anderem Röm 9,5; 16,7 (Junia), 1 Kor 7,36–38; 11,10; 14,34–35 und 2 Kor 5,21.
- **Zusammenfassungen darüber geprüft:** «Briefe des Paulus» nennt jetzt Tod und Auferweckung Christi, Gottes Gnade für Juden und Heiden und den Dienst des Paulus; «Neues Testament» nennt neu Jesus als den Christus, seinen Tod und seine Auferstehung, das Reich Gottes und die Zeugen. Die früheren Fassungen bleiben erhalten.
- **Regeln ergänzt** ([VERDICHTUNG.md](docs/VERDICHTUNG.md)): Fragen, Verknüpfungen, Satzabbrüche, Ironie sowie «ich» und «wir» in Briefen.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund gibt es erst zu den Büchern als Ganzes; Hintergrund zu den Abschnitten, Deutungen und Weiterdenken fehlen noch.

## v1.29 — 2026-12-28 — 1. und 2. Petrus, Judas und Offenbarung übersetzt

- **1. Petrus, 2. Petrus, Judas und die Offenbarung ganz aus dem Griechischen übersetzt**, in Hochdeutsch und Züritüütsch: 595 Verse in 93 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Damit sind zwanzig ganze Bücher in der App lesbar.
- **Lesarten beim Vers:** An 215 Stellen steht, was sich mit einer anderen Lesart ändert, woher der Unterschied kommen kann und welche frühen Handschriften wie lesen, z. B. die Zahl 666 oder 616 (Offb 13,18 in 𝔓115 und 04). Die Handschriften sind mit Methode 1.3 zugeordnet; die Hinweise nennen ergänzten Wortlaut als ergänzt.
- **Zusammenfassungen darüber geprüft:** «Hebräer bis Judas» nennt jetzt auch die Hoffnung im Leiden, «Offenbarung» die sieben Gemeinden, das Lamm und Gottes Wohnen bei den Menschen; dort und bei der ganzen Bibel steht «ein neuer Himmel und eine neue Erde» statt «eine erneuerte Schöpfung», wie im Text (Offb 21,1). Die früheren Fassungen bleiben erhalten.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesen Büchern fehlen noch.

## v1.28 — 2026-12-28 — 2. Mose übersetzt

- **2. Mose ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 1213 Verse in 151 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und für das ganze Buch. Es ist das sechzehnte ganze Buch und in der App lesbar.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 75 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 83 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Regeln ergänzt:** Was der Text offen lässt, bleibt auch in der Zusammenfassung offen ([VERDICHTUNG.md](docs/VERDICHTUNG.md), Regel 16). Für die Mundart sind Richtungswörter und das sächliche Eigenschaftswort ohne Endung geregelt ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md)).
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Deutungen und Weiterdenken zu 2. Mose fehlen noch.

## v1.27 — 2026-12-28 — Apostelgeschichte übersetzt

- **Apostelgeschichte ganz aus dem Griechischen übersetzt**, in Hochdeutsch und Züritüütsch: 1003 Verse in 113 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Das Buch steht neu in der App, noch ohne Hintergrund, Deutungen und Weiterdenken.
- **Andere Lesarten:** 286 stehen beim Vers, mit Angaben dazu, was in den Abschriften der frühen Handschriften steht. Die vier Verse, die den ältesten Handschriften fehlen (Apg 8,37; 15,34; 24,7; 28,29), zeigt die App wie im übrigen Neuen Testament als Hinweis, in eigener Übersetzung.
- **Zusammenfassungen von Reden und Reiseberichten** ([VERDICHTUNG.md](docs/VERDICHTUNG.md), Regeln 11–15): Vorwürfe und Urteile bleiben als Rede erkennbar, Berichte in der Wir-Form heissen überall gleich, die Handelnden stehen am Anfang mit Namen, und nichts wird verallgemeinert. Die Zusammenfassung der Buchgruppe Apostelgeschichte ist am Text geprüft und ergänzt.
- **Werkzeuge und Mundart:** Die Kernaussage für Leser hat höchstens 45 Wörter (geprüft). Das Arbeitsblatt kennzeichnet Handschriften, deren Wortlaut nur ergänzt ist. Festgelegt sind «trete / träte», «verchauft» und «öine» ([ZUERITUEUETSCH.md](docs/ZUERITUEUETSCH.md)).
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft.

## v1.26 — 2026-12-28 — 4. Mose übersetzt

- **4. Mose ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 1288 Verse in 157 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und für das ganze Buch. Es ist das vierzehnte ganze Buch und in der App lesbar.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 62 Entscheide nennen eine gut begründete andere Lesart mit Bewertung, 79 weitere Stellen des UBS-Berichts sind ohne Wirkung auf den Lesetext festgehalten.
- **Zitate angeglichen:** Der Hintergrund «Sterndeuter und Stern» zu Mt 2 zitiert 4. Mose 23,7 und 24,17 jetzt im Wortlaut der eigenen Übersetzung. Die frühere Fassung bleibt abrufbar.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Deutungen und Weiterdenken zu 4. Mose fehlen noch.

## v1.25 — 2026-12-28 — 3. Mose übersetzt

- **3. Mose ganz aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 859 Verse in 116 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt, Kapitel und Buch. Das Buch steht neu in der App, noch ohne Hintergrund, Deutungen und Weiterdenken.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 38 Entscheide nennen eine gut begründete andere Lesart mit Bewertung.
- **Zusammenfassungen von Gesetzen** ([VERDICHTUNG.md](docs/VERDICHTUNG.md), Regel 10): Anweisungen bleiben Anweisungen («soll», «darf») und werden nicht zum Bericht.
- **Werkzeuge:** Die Mundart der Zusammenfassungen wird schon beim Schreiben geprüft, fünf weitere Mundartformen fallen auf («Böim», «deet» …), und hebräische Wörter mit Bindestrich (Maqqef) gelten in den Entscheiden nicht mehr als Fehler. Gleich lautende Schritte in einer Kernanalyse werden gemeldet, weil die App sie im Weg «Entdecken» ordnen lässt. Neu im Regelwerk der Mundart: wann der unbestimmte Artikel zusammengezogen wird («vomene», aber «mit eme»).
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft.

## v1.24 — 2026-12-28 — Hinweise zu Handschriften berichtigt

- **Zusätzliche Verse:** Bei Versen, die nur ein Teil der Handschriften hat (Mt 17,21; 18,11; 23,14; Mk 7,16; 9,44.46; 11,26; 15,28; Lk 17,36; 23,17; Joh 5,4), führte die maschinelle Zuordnung bisher alle Handschriften bei «ohne». Sie vergleicht diese Verse jetzt mit (Methode 1.3).
- **Ergänzter Wortlaut zählt nicht als Zeugnis:** Ist die entscheidende Stelle in einer beschädigten Handschrift nur von den Herausgebern ergänzt, heisst das Ergebnis jetzt «unklar» (rund 600 Zuordnungen, vor allem Papyri). Bei teilweise erhaltenen Wörtern entscheiden die erhaltenen Buchstaben ([UEBERSETZEN.md](docs/UEBERSETZEN.md), «Handschriften in Hinweisen»). Gefunden bei der Übersetzung der Apostelgeschichte und der Briefe.
- **Mischformen** gelten als «andere Form» statt als eine der Lesarten, z. B. Mt 24,48 in 04 und 05; «wir» und «ihr» werden trotz gleichem Klang unterschieden. Bei fast gleich klingenden Lesarten entscheidet das buchstäblich vorhandene Wort. Insgesamt haben sich 1129 Zuordnungen an 766 Stellen geändert; mit den gedruckten Ausgaben stimmen 7559 von 7634 überein (vorher 7524).
- **Hinweise beim Vers** in Hochdeutsch und Züritüütsch nennen jetzt den Befund der Abschriften. Sachlich falsch waren unter anderem Joh 4,42 und 18,5, Mt 8,7 und 28,6 sowie Mk 3,16. Der Bibeltext ist unverändert (`scripts/authoring/nachtrag_handschriften_2026_12.py`).

## v1.23 — 2026-12-28 — 1. Mose 1–27 übersetzt

- **1. Mose 1–27 aus dem Hebräischen übersetzt**, in Hochdeutsch und Züritüütsch: 774 Verse in 94 Abschnitten, mit Wortzuordnung, Entscheiden beim Vers, Kernanalysen und Zusammenfassungen je Abschnitt und Kapitel. Die App zeigt das Buch, sobald alle 50 Kapitel übersetzt sind.
- **Strittige Stellen nach `PROC-UEBERSETZUNG@1.5`:** Der Lesetext folgt dem hebräischen Text. 71 Entscheide nennen eine gut begründete andere Lesart mit Bewertung.
- **Eine Namensform:** In Lk 3,36 und in den Zusammenfassungen und Kernanalysen zu Lk 3 und 17 steht jetzt überall «Noah» statt teils «Noach». Die früheren Fassungen bleiben abrufbar.
- **Berichtigt:** Im Weg «Entdecken» konnte bei der Einstiegsfrage zweimal derselbe Satz zur Wahl stehen, wenn er im Buch mehrmals vorkommt (Mt 6,2.5.16). Jetzt steht jede Antwort nur einmal da.
- Entwurf, von weiteren Instanzen gegengelesen; nicht fachlich und nicht muttersprachlich geprüft. Hintergrund, Deutungen und Weiterdenken zu diesen Kapiteln fehlen noch.

## v1.22 — 2026-12-27 — Handschriften richtig zugeordnet

- **Abgekürzte heilige Namen** (θν für θεόν, κσ für κύριος, ισ, χσ, πνα …) liest die maschinelle Zuordnung jetzt als ganze Wörter (`scripts/collate_witnesses.py`, Methode 1.2). Bisher galten solche Handschriften oft als «andere Form» oder gerieten zur falschen Lesart. 829 Zuordnungen an 301 Stellen der übersetzten Bücher sind neu gerechnet, mit den gedruckten Ausgaben stimmen 7524 von 7634 überein (vorher 7519). Gefunden bei der Übersetzung von 1. Petrus.
- **Zahlzeichen** (ιβʹ für zwölf) sind ebenfalls aufgelöst: In Lk 10,1 und 10,17 stehen 05, 𝔓45 und 𝔓75 jetzt richtig bei «zweiundsiebzig». Lässt sich ein Zeichen nicht eindeutig auflösen, heisst das Ergebnis «unklar».
- **Mundartprüfung:** «de Gott und Vatter vo …» gilt nicht mehr als Fehler.

## v1.21 — 2026-12-27 — Mehr Übersetzungssitzungen nebeneinander

- **Leitbegriffe über die Bücher hinweg** ([UEBERSETZEN.md](docs/UEBERSETZEN.md)): gemeinsame Wiedergaben für das Alte und das Neue Testament, damit gleichzeitig entstehende Bücher dieselben Wörter verwenden (redaktioneller Vorschlag, fachlich nicht geprüft).
- **Bis zu acht Sitzungen auf Wunsch;** der zweite Teil eines geteilten Buchs folgt erst nach dem ersten.
- **Alle Prüfungen mit einem Befehl:** `python3 scripts/auftrag.py pruefungen`, je Rechner immer nur eine Sitzung zugleich.
- **Englisch vorgemerkt** ([ENGLISCH.md](docs/ENGLISCH.md)).

## v1.20 — 2026-12-27 — Weiter übersetzen mit Standardaufträgen

- **«Weiter übersetzen» ist festgelegt** ([UEBERSETZEN.md](docs/UEBERSETZEN.md)): Grenzen je Sitzung und je Bearbeiter, Ablauf in vier Stufen, Regeln für das Arbeiten nebeneinander und die Grundentscheide, die für alle Bücher gelten.
- **Aufträge aus den Regeln erzeugt:** `scripts/auftrag.py` zeigt den Stand, wählt die nächsten Kapitel, reserviert sie und gibt die Aufträge für Sitzungen und Bearbeiter aus. Es entnimmt die Schritte den geltenden Prozessfassungen und meldet, wenn ein Schritt keiner Rolle zugeteilt ist.
- **Ein Werkzeug für alle neuen Bücher:** `scripts/authoring/buch_text.py` ersetzt die eigenen Programme je Buch; für Jona ergibt es denselben Text und dieselbe Wortzuordnung. `scripts/arbeitsblatt.py` stellt je Kapitel Urtext, Grammatik, Lesarten, strittige Stellen und bisherige Wiedergaben zusammen.
- **Kernanalysen und Zusammenfassungen je Kapitel** in eigenen Dateien; der Erkennungsmoment für die früheren Bilder ist keine Pflicht mehr.
- **App:** Ein Buch erscheint erst, wenn alle Kapitel übersetzt sind; der App-Bau und die Bedienungstests kommen mit neuen Büchern ohne Vertiefung zurecht.
- **Veraltete Kernanalysen fallen auf:** Ändert sich der Text nach der Prüfung, meldet es der Validator; die Grundlage wird nur noch mit einem neuen Prüfvermerk erneuert.
- **Regeln präzisiert** nach einer unabhängigen Prüfung der Aufträge gegen das Regelwerk und den Bestand: «und» im Hebräischen, καί und δέ, ἰδού, χριστός als Titel, ἀδελφοί, ἔθνος, erzählendes Präsens in der Mundart, Artikel vor Jesus, dritte Rede-Ebene; Nennung nicht kommerziell lizenzierter Zeugen ([LIZENZEN.md](LIZENZEN.md)). Bekannte Abweichungen im Bestand stehen in [UEBERSETZEN.md](docs/UEBERSETZEN.md).
- An den schon übersetzten Texten ändert sich nichts.

## v1.19 — 2026-12-27 — Welche Verse im Lesetext stehen

- **Eine Regel für die ganze Bibel** ([VERSBESTAND.md](docs/VERSBESTAND.md), `PROC-UEBERSETZUNG@1.5`): Der Lesetext folgt dem Grundtext. Fehlt dort ein ganzer Vers, den die ältesten Handschriften haben, wird er aufgenommen (bisher nur Röm 16,25–27). Was im Grundtext steht, aber den ältesten Handschriften fehlt, bleibt im Text und ist gekennzeichnet.
- **Mt 16,2b–3 neu gekennzeichnet**, in Hochdeutsch und Züritüütsch: Die Worte über Abendrot und Morgenhimmel fehlen im Sinaiticus und im Vaticanus. Der Wortlaut bleibt gleich.
- **Hinweise in der App ohne Wertung:** Statt «gilt meist als spätere Ergänzung» steht, welche Handschriften den Vers haben und welche nicht. Bei Lk 23,17 steht neu, dass sich die ältesten Handschriften nicht einig sind.
- **Berichtigt:** In der Suche ging die Auswahl mit den Pfeiltasten verloren, wenn Menschen und Orte erst nachträglich dazukamen.
- **Maschinelle Prüfung:** `scripts/versbestand.py` rechnet die Fälle für das ganze Neue Testament aus; der Validator prüft jede Übersetzung daran. Grundlage sind die Abschriften des CNTR, nicht eine eigene Prüfung an den Handschriften.

## v1.18 — 2026-12-27 — Frühe Handschriften zu den übersetzten Büchern

- **67 weitere Abschriften** (CNTR, CC BY-SA 4.0): 28 neue Handschriften mit Gregory-Aland-Nummer, 23 neue Einzeltexte und weitere Bücher schon erfasster Zeugen, zu Matthäus, Markus, Lukas, Johannes, Philipper und 1 Johannes, darunter 𝔓1, 𝔓4, 𝔓37, 𝔓64, 𝔓69 und 0171. Die App nennt sie beim Urtext unter «Woher dieser Text kommt». Zu kleinen Einzeltexten nennt die Quelle weder Alter noch Ort; das steht so da.
- **Zuordnung zu den Lesarten nachgerechnet:** 2558 Zuordnungen sind neu, von den bisherigen wechselt keine von einer Lesart zu einer anderen. Fehlt in einer Handschrift ein ganzer Vers, heisst das Ergebnis jetzt «der ganze Vers fehlt»; bisher stand dort teils «nicht erhalten».
- **Elf Einträge des SBLGNT-Apparats ergänzt.** Sechs davon verändern die Übersetzung und stehen neu als andere Lesart beim Vers, in Hochdeutsch und Züritüütsch: Mk 7,21; Lk 24,40; 24,51; 24,52; 1 Joh 1,7; 5,18. Der Lesetext bleibt überall gleich.
- **Berichtigt:** Phil 1,16–17 war in 9 Texten des Philipperbriefs vertauscht zugeordnet, weil die Quelle dort wie die KJV zählt. 33 Texte zu Matthäus und Lukas trugen das Schlagwort «Markus». An vier Stellen zieht die Quelle die Versgrenze anders; dort werden jetzt beide Verse zusammen verglichen. `scripts/test_versification.py` prüft das für alle 82 137 Verse der Abschriften und Ausgabentexte.
- **Berichtigt:** Das gemeinsame Schreibwerkzeug brach beim Speichern überarbeiteter Übersetzungen ab; ein Test deckt das jetzt ab.
- Alles ist maschinell übernommen und nicht fachlich geprüft, die Züritüütsch-Texte nicht muttersprachlich.

## v1.17 — 2026-12-27 — Lesarten für die ganze Bibel

- **Neues Testament, 18 weitere Bücher:** alle 3100 Einträge des SBLGNT-Apparats mit Bewertung der Ausgaben, die Wörter der gedruckten Ausgaben (STEPBible TAGNT) sowie 88 frühe Handschriften und Einzeltexte (CNTR, CC BY-SA 4.0), dazu fünf Ausgabentexte je Buch.
- **Altes Testament, 36 weitere Bücher:** geschriebene und gelesene Form (Ketiv/Qere, STEPBible TAHOT). 152 Wörter der Quelle sind Ergänzungen nach der Septuaginta; sie sind als solche aufgeführt und nicht zugeordnet.
- Jahrhundert und Aufbewahrungsort der 60 neuen Handschriften mit Gregory-Aland-Nummer und von 𝔓99 stammen aus der Liste des INTF; bei den übrigen 17 nennt die Quelle nichts, das steht so im Datensatz.
- Abweichende Verszählung (Apg 19,40–41; 2 Kor 13,12–14; Offb 12,18) ist wortgenau umgerechnet. Zwei Stellen, die ein Schreiber doppelt geschrieben hat (Röm 4,4–5 im Vaticanus, 1 Thess 2,13–14 im Sinaiticus), sind mit beiden Fassungen erhalten und gekennzeichnet.
- Alles ist ungeprüft übernommen und in der App noch nicht zu sehen.

## v1.16 — 2026-12-27 — Urtext der ganzen Bibel

- **Urtext und Grammatik für alle 66 Bücher:** neu 36 Bücher des Alten Testaments (Westminster Leningrad Codex über MACULA Hebrew) und 18 des Neuen (SBLGNT mit MACULA Greek). Der hebräische Text aller 23 213 Verse stimmt in Konsonanten und Vokalen mit der unabhängigen Ausgabe der Open Scriptures Hebrew Bible überein (maschineller Vergleich). Aramäische Wörter sind gekennzeichnet.
- **Texte vom Toten Meer für 36 statt 5 Bücher:** 317 Texte aus 262 Handschriften, in der nicht kommerziellen Schicht. Gebetskapseln und Türpfosten-Texte sind als solche bezeichnet. Die Kurznamen der Rollen sind eine ungeprüfte Zusammenstellung.
- **Berichtigt:** In sechs Versen (Rut 1,1; 2,6; 4,1; 4,15; Jona 1,9; 1,14) stand der hebräische Text in der Folge des Satzbaums statt des Texts. Die Übersetzung ist davon nicht betroffen, die Wort-IDs bleiben. Der Validator prüft die Reihenfolge jetzt überall.
- **Berichtigt:** Phil 1,16–17 war in zwei koptischen Texten vertauscht zugeordnet; zwei Verweise der Grammatikdaten in Lukas 1 und 19 zeigten ins Leere; zwei Rollen sind aus Papyrus, nicht aus Leder.
- Noch nicht importiert: Lesarten für die 18 neuen Bücher des Neuen Testaments und Ketiv/Qere für die 36 des Alten. Die App zeigt die neuen Bücher noch nicht.

## v1.15 — 2026-12-27 — Strittige Stellen und Verszählung im Alten Testament

- **Regel für strittige Stellen** (`PROC-UEBERSETZUNG@1.4`): Der Lesetext folgt dem hebräischen Text. Der UBS-Bericht und die alten Übersetzungen werden beigezogen; gut begründete andere Lesarten stehen mit Bewertung beim Vers. Der Validator prüft, dass jede Stelle des Berichts beurteilt ist. Rut, Jona und Obadja sind noch nach der früheren Regel übersetzt.
- **Verszählung umgerechnet:** Septuaginta, Vulgata, Peschitta und koptische Texte sind unserer Zählung zugeordnet (`scripts/zaehlung.py`, neuer Typ `verse_numbering_map`). Maschinell erstellt, stichprobenweise am Text angesehen; 204 von 124 604 Versen sind als unsicher gekennzeichnet.
- Neues Werkzeug `scripts/zeugen.py`: zeigt zu einem Vers den UBS-Bericht, die alten Übersetzungen, den Samaritanus und die Texte vom Toten Meer nebeneinander.

## v1.14 — 2026-12-27 — Textkritik zum Alten Testament

- Neu in den Daten: der textkritische Bericht der United Bible Societies zum hebräischen Alten Testament (HOTTP, CC BY-SA 4.0). 4515 Stellen in allen 39 Büchern mit 10 310 Lesarten, Bewertung A bis D, Gründen und Vorschlag. Ohne die Zitate aus geschützten Übersetzungen. Ungeprüft übernommen, in der App noch nicht zu sehen.
- Stellen in hebräischer Zählung lassen sich ohne den Text in unsere Zählung umrechnen (`scripts/versification.py`, `hebrew_verse_map`).
- Bedienungstests warten, bis der Inhalt eines Reiters geladen ist. Auf GitHub war ein Test gescheitert, weil er zu früh las; die App war in Ordnung.

## v1.13 — 2026-12-27 — Vorbereitung der ganzen Bibel

- **Schneller:** Zuerst kommt der Lesetext, Kontext und Urtext folgen je Kapitel. Die erste Ansicht von Markus 4 lädt 215 statt 1703 kB, die Startseite 149 statt 351 kB.
- **Sprachen als Pakete:** Wer Hochdeutsch liest, lädt nichts von Züritüütsch. Eine neue Sprache braucht nur einen Eintrag in `app/lesefluss/sprachen.json` und den Kurznamen in `scripts/fassungen.py`.
- **Offline lesen:** Was man gelesen hat, bleibt auf dem Gerät. Ganze Sprachen lädt man in den Einstellungen auf Wunsch, getrennt nach Lesetext, Kontext und Urtext. In Chromium geprüft, auf echten Geräten und in Safari nicht.
- **Zitieren:** Jeder Vers nennt Kurzname und Datum der Fassung, z. B. «Mt 5,3 (LVL-DEU, 27.10.2026)», mit «Vers kopieren».
- **Fassungen der Übersetzung:** Jede Übersetzung und Wortzuordnung nennt Datum, Regelstand, Quellen und Grund. Frühere Fassungen liegen in `data/versions/` und lassen sich alle wiederherstellen (468 Datensätze, 1217 frühere Fassungen, aus der Git-Geschichte aufgebaut). Die beiden Ordner brauchen noch 37 statt 156 MB. Werkzeug `scripts/fassungen.py`, Umstellung `scripts/migrations/v1_13_fassungen.py`.
- **Neue Texte in den Daten:** Vulgata Clementina (73 Bücher, gemeinfrei), koptische Bibel (121 Texte, sahidisch und bohairisch; CC BY-SA, CC BY bzw. gemeinfrei), 231 griechische Johannes-Handschriften des IGNTP (CC BY 4.0). In der nicht kommerziellen Schicht: Samaritanischer Pentateuch (5841 Verse) und Peschitta des Alten Testaments (27 835 Verse).
- **Neue Wörterbücher in den Daten:** Liddell-Scott-Jones (116 497 Einträge, CC BY-SA 4.0), Abbott-Smith (6153, gemeinfrei), Brown-Driver-Briggs (11 845, CC BY 4.0; in der freien Fassung meist nur Grundbedeutungen).
- Alle neuen Quellen sind ungeprüft übernommen und in der App noch nicht zu sehen.
- Quellenkatalog mit 99 Einträgen, 35 davon verwendet. Berichtigt: Der Samaritanus ist CC BY-NC, nicht CC BY.
- Recherche zu freien Quellen für Personen, Orte, Sprachen, Alltag und Politik (`docs/KONTEXTQUELLEN.md`) und Beurteilung, was neue Quellen nach der Übersetzung auslösen (`docs/QUELLEN-NACHTRAGEN.md`).

## v1.12 — 2026-12-27 — Septuaginta als Quelle

- Neu in den Daten: das griechische Alte Testament nach Swete (First1KGreek, CC BY-SA 4.0), 46 Texte mit rund 27 000 Versen. Der Prediger fehlt in der Quelle. Die Verse behalten die griechische Zählung; Lücken und verdächtige Stellen sind im Datensatz aufgeführt. Nicht an der gedruckten Ausgabe geprüft, in der App noch nicht angezeigt.
- Quellenkatalog: Swete als verwendet, Oxford Text Archive (Rahlfs mit Grammatik) als vorgesehen; Entwurf der Anfrage.

## v1.11 — 2026-12-27 — Level Bible

- Neuer Name «Level Bible» und neue Adresse https://levelbible.pages.dev/.
- Die frühere Adresse bleibt erreichbar und zeigt einen Hinweis. Markierungen und Notizen lassen sich dort als Datei speichern und an der neuen Adresse einlesen; bestehende Dateien passen weiterhin.
- Entwürfe der Anfragen mit Trägerverein und neuer Adresse.

## v1.10 — 2026-12-27 — Sprachen auf der Karte, Kontext von Anfang an

- Neu: Karte der Sprachen in neun Zeiten, mit Stellen, an denen man sie in der Bibel hört. Dazu ein Satz «Was man sprach» unter «Damals» und «Zeit». Entwurf, fachlich nicht geprüft.
- Orte auf Smartphone und kleinem Tablet: Das Wissen liegt als Tafel von unten über der Karte, wie bei den Menschen. Ab 820 px steht es daneben.
- Der Kontext ist von Anfang an eingeblendet; schmal beim Vers halb offen, beim Lesen klein. Wer ihn schliesst, findet ihn geschlossen vor.
- Behoben: Auf der Seite eines Menschen konnte ein Tipp neben einen Namen ein leeres Blatt öffnen, das sich nicht schliessen liess.

## v1.9.2 — 2026-12-27 — Eigene Farben

- Farbe jedes Stifts selbst wählen: Punkt antippen, eine von zwölf Farben nehmen. Vergebene Farben werden getauscht.
- `?`, `!` und `→` im Weg «Verstehen» tragen dieselbe Farbe wie nachher im Text. Notizen ohne Stift haben eine eigene Farbe statt Schwarz.
- Behoben: Auf sehr schmalen Bildschirmen waren Namen im Stammbaum abgeschnitten; lange Zwischentitel verbreiterten mit breiter Schrift die Seite.
- Behoben: Auf langsamen Geräten verschwand die untere Leiste, wenn man zu einem Vers sprang.
- Behoben: Nach dem Markieren eines Verses ging Wort für Wort mit dem Urtext nicht mehr, bis man die Seite neu lud.

## v1.9.1 — 2026-12-27 — Hervorhebungen geordnet

- Wörter im Text haben keinen Rahmen mehr: Gewähltes Wort und Urtext, Vorlesen, Lesarten, Suchtreffer und Wortwahl stehen in einem zarten Ton.
- Markierung als Fläche läuft durch, ohne einzelne Stücke für Wörter und Leerzeichen. «Rahmen» ist als Markierung entfernt.
- Leuchtrahmen um Knöpfe und Karten sind kräftiger.
- Behoben: Reiter «Notizen» war rechts abgeschnitten, «Schriftart» brach am Smartphone mitten im Wort um.

## v1.9 — 2026-12-27 — Leuchtende Farben (Versuch)

- Frischere Farben auf kühlem Grund. Wege, Themen, Auswahl und Lösungen haben einen leuchtenden Rahmen statt einer dunkel getönten Fläche: [docs/FARBEN.md](docs/FARBEN.md).
- Markierungen sind eine Linie unter dem Text; in den Einstellungen auch als Rahmen oder Fläche.
- Reihenfolge verfehlt: Die Lösung hat eine eigene Überschrift und zeigt, welchen Platz man selbst gewählt hat.
- Behoben: In den Aufgaben konnte dieselbe Antwort zweimal stehen, wenn sich ein Satz im Text wiederholt (Lukas 14,18–19).
- Behoben: zu schmale Lukas-Spur im Stammbaum. Der Klassenname der Lücke in den Wegen traf auch den Stammbaum, «Alle Handschriften», die Lesarten und «Damals». Der Bau lehnt solche Doppelnamen jetzt ab.

## v1.8 — 2026-12-27 — Wege in den Text (Prototyp)

- Neu: fünf Wege zu jedem Abschnitt: Still werden, Entdecken, Verstehen, Mitnehmen, Zusammen. Am Schluss führt jeder Weg zu anderen Wegen an derselben Stelle.
- Neu: Einstieg mit drei freiwilligen Fragen; Startseite, Pfade, Aufgaben und Tiefe richten sich danach.
- Neu: fünf Pfade und jedes Buch als Pfad, «Deine Spur», «Weisst du es noch?» und Überblick je Kapitel.
- Alles Persönliche bleibt im Browser. Keine Punkte, Serien oder Mahnungen. Entwurf, nicht mit Leserinnen und Lesern erprobt: [docs/ZUGAENGE.md](docs/ZUGAENGE.md).

## v1.7 — 2026-12-27 — Abspielen und Tasten

- Reisen, Pläne und Gebiete laufen auf Wunsch von selbst, im Lesetempo und jederzeit anhaltbar.
- Reisen: Die aktuelle Station steht immer an derselben Stelle, die Liste gleitet; die Knöpfe bleiben an ihrem Platz, auch bei den Plänen.
- Sprünge auf der Seite, etwa «Über dieses Projekt», zeigen den Titel ganz unter der oberen Leiste.
- Tasten: Leertaste (auch im Stammbaum), ← →, Home und End. Auf der angewählten Karte einer Reise blättern ← → jetzt, statt sie zu verschieben.

## v1.6 — 2026-12-27 — Vier Pläne zu den Evangelien, Menschen in ihrer Zeit

- Neu: See Gennesaret, Haus in Kafarnaum, Boot, Grab (Entwurf, fachlich nicht geprüft).
- Stammbaum: 14 Menschen aus der Zeit der zwei Reiche, darunter Gomer, Hosea, Jesaja und Jeremia, standen bei «Saul, David, Salomo»; sie stehen jetzt beim König ihrer Zeit.

## v1.5 — 2026-12-27 — Pläne als eigener Zugang

- «Pläne» steht auf der Startseite neben Menschen, Orten und Zeit, mit Übersicht; auch über die Suche erreichbar. Frühere Adressen gelten weiter.
- Pfad oben: Pläne, Reisen und Gebiete führen wieder zu ihrem Zugang zurück.
- Analyse, wo weitere Pläne und Orte im Detail sinnvoll sind: [docs/PLAENE.md](docs/PLAENE.md).

## v1.4 — 2026-12-27 — Neue Pläne: Stiftshütte, letzte Tage Jesu, Arche, Offenbarung

- Vier neue Pläne zum Durchblättern (Entwurf, fachlich nicht geprüft). Jericho steht nur noch beim Ort.
- «Damals» zeigt zu einer Stelle den passenden Plan.

## v1.3 — 2026-12-27 — Karte in Grau und Blau, Schriftart «Modern», Spalten statt Pfeile

- Karte und Pläne neu in Graustufen und Blau, hell und dunkel; unter der Maus hellt sich das ganze Land oder Gebiet auf.
- Dritte Schriftart «Modern» (Figtree, SIL OFL 1.1).
- Aufbau und Zusammenfassungen: «→» und «↔» stehen als linke und rechte Spalte statt im Fliesstext.

## v1.2 — 2026-12-27 — Durch die Zeit, Frauen, wichtige Orte und Könige

- Jerusalem, Tempel und Jericho durch die Zeit, mit schematischem Plan je Zeit (Entwurf, fachlich nicht geprüft).
- Gebiete: wichtige Orte, Könige mit Regierungsdauer und neu Juda nach der Rückkehr (Entwurf, fachlich nicht geprüft).
- Frauen nach Zeit und Thema mit ihrer Familie; vor jedem Namen das Zeichen für Mann oder Frau.
- Keine Rahmen ohne Bedeutung; beim Warten blättert eine Bibel.
- Startseite: offen für weitere Sprachen und Dialekte, freie Verwendung in eigenen Apps und Projekten.

## v1.1 — 2026-12-27 — Gebiete, Massstab, Stifte mit Bedeutung

- Karte: Massstab, neue Farben im Dunkeln, gewählter Ort deutlich, Gebiete zu fünf Zeiten (Entwurf, fachlich nicht geprüft).
- Einstellungen hinter dem Zahnrad, mit Stiften, Schriftart und «Quellen und Rechte»; kurze Auswahlfelder ohne Suche.
- Ändert man die Bedeutung einer Farbe, entscheidet man, was mit den bisherigen Stellen geschieht.
- Startseite nennt das eigene, freie Werk; Quellen zum Filtern, mit Anfragen nach Nutzen und Entwürfen zum Kopieren.

## v1.0 — 2026-12-26 — Lesefluss ist die App

- Neue Bedienung ([docs/LESEFLUSS.md](docs/LESEFLUSS.md)) ersetzt die frühere App: Text links, Kontext rechts bzw. als Blatt, Vers für Vers, Lesarten beim Vers, eigene Farben und Notizen, Suche und Tasten, Menschen im Stammbaum, Orte und dreizehn Reisen auf der Karte, Zeit.
- Urtext nennt Ausgabe und Handschriften, bei späteren Zusätzen auch, wo der Vers fehlt.
- «So arbeiten wir»: alle Prozesse mit allen Fassungen und die Quellen in der App; neue Fassungen PROC-VERDICHTUNG 2.3 und PROC-FREIGABE 3.0.
- Eigene Bilder, Bildwerkstatt und frühere App nach `archive/bilder-2026-12/`. Bau in unter einer Minute statt rund 30 Minuten.
- Nicht übernommen: englische Bedienung, Merkverse und Lernmodus, Kunstbilder, Einzeldatei zum Offline-Lesen.
- Alle neuen Texte sind Entwürfe, fachlich nicht geprüft.

## v0.149 — 2026-11-21 — «Züritüütsch» statt «Züridüütsch»

- Die Mundart heisst überall «Züritüütsch» (App, Daten, Doku, Werkzeuge), wie bei Gallmann und in den Zürcher Bibelausgaben; `tüütsch` mit t als feste Regel. Regelwerk jetzt `docs/ZUERITUEUETSCH.md`; historische Werkzeuge `zueritueuetsch.py`, `zueritueuetsch_inhalte.py`. Frühere Fassungen im revision_log unverändert.

## v0.148 — 2026-11-21 — Züridüütsch neu: Regelwerk und Neuübersetzung aus dem Urtext

- Verbindliches Regelwerk `docs/ZUERIDUEUETSCH.md`: Formen, Wortschatz und Grammatik nach Heinz Gallmann (Zürichdeutsches Wörterbuch, 3. Aufl.), Schreibung nach dem SRF-Merkblatt (Daniela Zimmermann): wie man heute schreibt, ohne Sonderzeichen, `ei` und Dehnungs-h wie im Hochdeutschen, im Zweifel nahe am Hochdeutschen (Entscheide Andi Neck). Ersetzt die Mehrheitsentscheide von `lukas_einheitlich.py`.
- Der ganze Mundart-Bibeltext (MAT, MRK, LUK, JHN, RUT, JON, OBA, PHP, TIT, 1–3JN; rund 4200 Verse) ist neu aus dem Urtext übersetzt (Pilot Joh 1–3, dann alle Bücher), mit vollständiger Wortzuordnung; Entscheidungen, Lesarten, Titel und Notizen nachgeführt.
- Alle Mundart-Texte (Studieninhalte, Zusammenfassungen, Kernaussagen, Fragen, Rezeption, Hintergrund, obere Ebenen, Bildaufträge, Bildlexikon-Legenden) in vier Runden nach dem Regelwerk vereinheitlicht; Festlegungen aus allen Bereichen als allgemeine Regeln (nicht als Einzelkorrekturen) ins Regelwerk.
- Prüfwerkzeug `scripts/mundart.py` (Wortliste, Muster, automatische Ersetzung eindeutiger Fälle); im Validator: Funde im Bibeltext und in Lokalisierungen brechen ab, in Bildbeschreibungen gezeichneter Bilder WARN.
- AGENTS.md: allgemeine Regeln statt Einzelkorrekturen, für das ganze Projekt, ohne Ausnahme. Prozess PROC-MUNDART 2.0.
- Offen: Worte in gezeichneten Bildern (Sprechblasen, Stichwortbänder, rund 750 Bilder) und Bildlexikon-Einträge folgen im Bildlauf. Mundart weiterhin nicht muttersprachlich geprüft.

## v0.147 — 2026-10-29 — Vertiefen-Inhalte für alle ausgearbeiteten Bücher, geprüft

Inhaltsrunde Vertiefen (Entscheid Andi Neck 2026-10-28): Kernaussage in einem Satz (`gist_de`), Fragen zum Weiterdenken
(`reflection`) und «Wie man es gelesen hat» (`reception`) für alle ausgearbeiteten Bücher; KI-Entwürfe, von einer getrennten
weiteren Instanz gegen den Text geprüft, keine fachliche und keine muttersprachliche Prüfung.

| Buch | Kernaussagen | Fragen | Wie man es gelesen hat |
|---|---:|---:|---:|
| Matthäus (MAT) | 176 | 378 | 15 |
| Markus (MRK) | 108 | 220 | 14 |
| Lukas (LUK) | 160 | 353 | 16 (+2 jüdische Stimmen) |
| Johannes (JHN) | 127 | 250 | 15 (+2 jüdische Stimmen) |
| Rut, Jona, Obadja, Philipper, Titus, 1.–3. Johannesbrief und obere Ebenen (Bibel, Testamente, Buchgruppen) | 102 | 213 | 51 |

- **Prüfungen:** je Buch eine getrennte Instanz (PROC-WEITERDENKEN 1.0, Schritte 3 und 4): Fragen offen und am Text belegt,
  keine versteckte Deutung, Kernaussagen gegen den Text, Quellen der Rezeption erneut nachgeschlagen (`source_check`).
  Ergebnis als **Prüfvermerk `check`** an allen 1525 Fragen und Rezeptionen (Datum, «weitere Instanz (KI)», bestätigt bzw.
  berichtigt, Grenzen); in der App einmal unter «Wie das entstanden ist».
- **Neue Zitat-Prüfung** im Validator (`scripts/zitate.py`): Zitate in «…» in Fragen und Kernaussagen stehen wörtlich im
  Bibeltext der Stelle, Hochdeutsch gegen die hochdeutsche, Mundart gegen die Mundart-Arbeitsübersetzung. Sie fand 244 nicht
  wörtliche Zitate (5 Kernaussagen, 19 hochdeutsche und 220 Mundart-Zitate in Fragen); alle berichtigt, mit `revision_log`.
- **Kernaussage auf Züridüütsch** für alle 673 Kernanalysen (Lokalisierung, Mundart nach `lukas_einheitlich.py`, Zitate aus
  der Mundart-Schicht); die App zeigt sie im gewählten Lesetext.
- **Textarten:** neu `letter`, `law`, `prophecy`, `apocalyptic` (und `wisdom`, `psalm`, `genealogy`) mit Brücken-Titel nach
  [WEITERDENKEN.md](docs/WEITERDENKEN.md); 92 Kernanalysen korrigiert (Obadja Prophetie, Briefe, Stammbäume, Gleichnisse in
  Lukas 10, 12, 15, 16, Endzeitreden Mt 24/25, Mk 13, Lk 17 und 21).
- **Kirchliche Lehre** (`church_teaching`) als neue Tradition; «Nostra aetate» bei Mt 27 und Joh 19 umgehängt.
  **Jüdische Stimmen** ergänzt (Quellen nachgeschlagen, noch nicht von einer weiteren Instanz geprüft): Amy-Jill Levine zu
  Lukas 15 und zum barmherzigen Samaritaner, Adele Reinhartz zum Johannesevangelium und zu Joh 9,22.
- **Werkzeuge:** `kernanalyse.py` mit `revision_log` (vorige Fassung, `BIBLE_REVISION_DATE`/`BIBLE_REVISION_REASON`,
  `asserted_at`/`authorship_de` nachgeführt) und nachträglichem Eintrag für die Kernaussagen (bei 73 in der Prüfung
  berichtigten die Entwurfsfassung aus Git); `weiterdenken.py` mit Urheberschaft, Prozess und Prüfvermerk je Eintrag, ohne
  `revision_log` für noch nicht erfasste Dateien, ein Eintrag je Tag und Grund, auch für gestrichene Felder. Validator: Fragen
  dürfen mit «…?» bzw. «?»» enden; Stellen in Werktiteln gelten nicht als fehlende Marke. Schema v0.13.
- **App:** «Was auffällt» kürzt Stellen statt sie zu löschen (kein «In bittet Jairus …» mehr) und entfernt rohe Kennungen;
  Stelle und schliessende Klammer umbrechen nicht getrennt; Kapitelfragen mit `SUM-CH-…` (Mk 3) und über den Abschnitt des
  ganzen Kapitels (Lk 11) werden beide gefunden. `test_bible_dom.cjs` bemisst den Speicher nach dem freien Arbeitsspeicher und
  startet bei Speicherknappheit einmal klar gemeldet neu.
- **Prozess:** PROC-WEITERDENKEN Fassung 1.1 (Prüfvermerk, Zitat-Prüfung, Kernaussage in Mundart, Kirchliche Lehre).
- **Doku:** [WEITERDENKEN.md](docs/WEITERDENKEN.md) (Stand aller Bücher, Prüfvermerk, Zitate wörtlich, `ALL`-Präfix),
  [DATENMODELL.md](docs/DATENMODELL.md), [LESEN-UND-VERTIEFEN.md](docs/LESEN-UND-VERTIEFEN.md), [PROZESSE.md](docs/PROZESSE.md).

## v0.146 — 2026-10-28 — Bildlexikon im Aquarellstil

Entscheid Andi Neck (2026-10-28): ein Bildlexikon mit gemalten Einzelbildern (PROC-BILD-AQUARELL 2.4, [docs/BILDSTIL.md](archive/bilder-2026-12/docs/BILDSTIL.md) Abschnitt 4).
- **Einzelporträts:** neuer Schritt `auto-figuren` der Action «bilder-aquarell» (nur malen: `figuren`). Je Lexikon-Eintrag des Stils ein Bild – Personen als Ganzkörper- bzw. Kniestück-Porträt, Gruppen als kleine Gruppe, Gegenstände, Orte, Zeichen als Vignette – nach Beschreibung, Stilreferenz und (Personen aus Joh 2) Figurenblatt. Automatische Prüfung wie bei den Szenen: Blindbeschreibung, Regeln (allgemein, Porträt, Figur; z. B. Maria deutlich älter, auch im Vergleichsbild neben dem Porträt Jesu, Gesicht Jesu voll sichtbar, kein sichtbarer Widerspruch zur Beschreibung, keine Attribute ausser Beschreibung und Lexikon), Vergleich mit Beschreibung; bei Fehlschlag neu malen (höchstens drei Runden). Ablage `data/illustrations/aquarell/figuren/<ID>.webp` (384 × 576), Prüfvermerk in `renderings[ID].check` des Stils. Werkzeug `scripts/authoring/bilder_aquarell_figuren.py`, Regeln `bilder_aquarell_daten/portraets.json`; Trockenlauf ohne API mit `--trocken` (`--platzhalter` spielt die Ablage durch).
- **Szenen:** Geprüfte Porträts der vorkommenden Figuren gehen beim Malen als Vorlage mit, sofern die Figur im Szenenplan gleich beschrieben ist.
- **Läufe auf einem anderen Branch als main** bleiben auf `bilder-auto/<Lauf>` und werden nicht automatisch übernommen; `bilder_merge.py` übernimmt Porträts (Bild und Prüfvermerk) wie Szenen.
- **Validator:** Darstellungen mit `image` brauchen eine vorhandene Datei und einen Prüfvermerk; «ki-geprueft» nur mit bestandenem, aktuellem Bild.
- **App:** Menü › Bildlexikon › Aquarell zeigt Porträt (mit Alternativtext), Name, Erkennungsmerkmal und «Kommt vor in» (Abschnitte, antippbar); ohne Bild «noch nicht gemalt». Bilder im Paket `b/_figuren`. Test erweitert (`test_bible_bilder.cjs`).

## v0.145 — 2026-10-28 — Vertiefen: ein Knopf, Verstehen und Weiterdenken

Entscheid Andi Neck (2026-10-28) nach den Skizzen «Vertiefen»: am Anfang das Wichtige, dann die Möglichkeit abzutauchen, ohne den Leser zu verlieren.
- **Ein Knopf «Vertiefen»** am Titel jeder Ebene (Bibel bis Abschnitt) statt «Verstehen» und «Damals → Heute»; ein kleiner Punkt, wenn es auf der Ebene oder darunter etwas gibt (keine Zahlen). Im Lesetext nichts Zusätzliches.
- **Blatt mit zwei Reitern** «Verstehen» | «Weiterdenken», Pfad oben (eine Ebene höher antippbar), echte Reiter mit Tastatur und aria, Touch-Ziele ≥ 44 px. Verstehen: ein Satz Kernaussage, «Was auffällt» (bis drei Punkte, «Mehr dazu ›»), aufklappbare Zeilen «Umfeld damals», «Wie man es verstehen kann», «Ähnliche Stellen», beim Buch «Wozu geschrieben»; Kapitel mit «Gliederung», die Blatt zu Blatt in die Abschnitte führt. Ganz unten einmal «Wie das entstanden ist». Weiterdenken: grosse Frage mit «Nächste Frage ›», Brücke mit Titel je Textart («Was das Gleichnis zeigt», «Grundsatz», «Mitbeten» …), «Wie man es gelesen hat», «Weitere Fragen»; obere Ebenen mit je einer Frage als Tür nach unten.
- **Fehler behoben:** Kapitel und Buch zeigen die Inhalte aller Teile darunter (vorher fehlten z. B. in Lukas 15 Befunde, Deutungen und Hintergrund der Abschnitte), mit Stelle. Ein Grundsatz erscheint bei allen Abschnitten seiner Befunde und Deutungen (`subjects` statt nur des ersten).
- **Neue Datentypen** `reflection` (Fragen zum Weiterdenken) und `reception` (Wie man es gelesen hat), Schema v0.12, Validator, Projektion, Lokalisierung; Kernanalyse optional mit `gist_de` (Kernaussage in einem Satz). Pilot Lukas 15: zehn Fragen und sechs Rezeptions-Einträge mit Züridüütsch, KI-Entwurf, Quellen ungeprüft gekennzeichnet (`scripts/authoring/weiterdenken.py`).
- **Anwendungen nur auf Wunsch:** neue Einstellung «Anwendungsideen zeigen» (Einstellungen › Vertiefen, Standard aus); dann als eingeklappte Zeile mit Zielgruppe und Grenze.
- **Versblatt neu geordnet:** Vers; nur wenn vorhanden die Kästen «Anders überliefert · Handschriften» (was anders ist, warum wichtig, Belegung als Satz) und «Anders übersetzbar · Deutung»; dann «Mehr zu diesem Vers»: Textausgaben im Vergleich, Querverweise, Griechisch bzw. Hebräisch Wort für Wort, Bis zu den Handschriften, Stand dieser Stelle; «Abschnitt vertiefen ›».
- **Prozesse:** neue Fassungen PROC-STUDIE 1.2 (Darstellung unter Verstehen, Sammeln mit Stelle), PROC-DAMALS-HEUTE 2.0 (Grundsatz und Anwendung: Brücke je Textart, Anwendungen nur auf Wunsch) und neu PROC-WEITERDENKEN 1.0 (Fragen, Rezeption mit Quellenprüfung); frühere Fassungen bleiben. Neue Datensätze tragen den Prozessverweis, der Validator prüft ihn; Hintergrund verweist auf die Fassung, die beim Nachschlagen galt.
- **Doku:** [LESEN-UND-VERTIEFEN.md](docs/LESEN-UND-VERTIEFEN.md) neu, [WEITERDENKEN.md](docs/WEITERDENKEN.md) (vorher DAMALS-PRINZIP-HEUTE.md, dort Verweis), DATENMODELL, ENTSCHEIDUNGEN, PROZESSE, AGENTS; «So arbeiten wir» in der App nachgeführt. Neuer Test `scripts/test_bible_vertiefen.cjs` (Handybreite 390).

## v0.144 — 2026-10-28 — Zwei prüfende Instanzen, Titus im Aquarellstil

Entscheid Andi Neck (2026-10-28) nach der Kalibrierung.
- **Bildprüfung PROC-BILD-AQUARELL 2.3:** Eine günstige erste Instanz prüft alles; nur wo eine Pflichtregel nicht besteht, entscheidet eine zweite, genauere Instanz mit zwei weiteren Stimmen (Mehrheit aus drei). Verfahren `2026-10-28d`: alle bisherigen Prüfungen gelten als veraltet und werden mit dem neuen Verfahren wiederholt.
- **Gesicht Jesu:** Die Regel bleibt; von vorn, schräg oder im Profil gilt als sichtbar (vorher Fehlalarm bei Mk 4 im Profil).
- **Titus:** Szenenplan für alle acht Abschnitte und drei Kapitel (18 Felder, `szenen-tit.json`). Brief statt Erzählung: die Bilder zeigen, wie die Anweisungen gelebt werden (Ausgestaltung mit B/R/I); Gott wird nicht gemalt, die Verführer tragen keine Merkmale einer Volksgruppe, das Kreter-Zitat wird nicht gemalt; eine einzige Blase mit wörtlichem Brieftext ([[TIT.3.15]]).
- Bildlauf darf bis 180 Minuten dauern.
- **Stilprobe** (Schritt `auto-stilprobe`): Joh 2 K2 und Lk 15 L2 wie bisher, mit verschärfter Reduktion und ohne Stilvorlage gemalt. Stärker reduziert hiess vor allem kleinere Figuren (bemaltes Papier 41 % → 25–29 %), Gesichter und Gesten wurden schlechter lesbar. Entscheid Andi Neck: Stil bleibt wie bisher; die Regel G-REDUKTION prüft nun freies Papier und schlichten Hintergrund statt Einzelheiten in Gesicht und Kleidung (Regeln 2026-10-28d).
- G-DOPPELT: gleich gekleidete Mitglieder einer Gruppe zählen nicht als dieselbe Person (Regeln 2026-10-28c). Neuprüfung behält eine vollständige Blasenanordnung, wenn die neue Ortung keinen Platz findet.

## v0.143 — 2026-10-28 — Erklärung so breit wie das Bild, Rahmen vollständig

Hinweise von Andi Neck (2026-10-28): Die eingeblendete Erklärung je Feld ist genau so breit wie ihr Bild (gemalte Bilder bis 480, gezeichnete bis 340, auf dem Handy volle Breite; vorher fest 340). Der Rahmen der gemalten Kacheln liegt etwas weiter innen und behält beim Skalieren seine Stärke, damit die untere Linie nicht weggerundet wird. Auf der Abschnittsebene steht das Bild auf breiten Bildschirmen mittig in seiner Spalte wie auf der Versebene (vorher linksbündig). Veröffentlichung: Erfolg wird abgewartet, bevor er gemeldet wird; der Test «Lernen» blendet die Leisten vor dem Menü ein.

## v0.142 — 2026-10-28 — Erklärung je Bildfeld, Sprechblasen auf freiem Papier

Hinweise von Andi Neck (2026-10-28).
- **Erklärung je Feld:** Antippen eines Bildfelds zeigt dessen Erklärung direkt darunter (auch auf der Versebene, vorher Legende für alle Felder); «Was ist belegt?» und «Mehr zum Bild» (Deutungshinweis, Prüfung, Prozess, Legende zu allen Feldern) sind eingeklappt. In der Legende zu allen Feldern ebenso eingeklappt.
- **Abstand** zwischen Bibeltext und Bild auf der Versebene vergrössert.
- **Sprechblasen (Prozess Bilder im Aquarellstil 2.2):** nur auf leerem Papier – eine Belegungskarte aus dem Bild selbst zeigt, wo gemalt ist (Figuren, Hände, gehaltene Dinge wie die Geissel, Bauten); mindestens 12 Punkte vom Rand; keine Spitze läuft durch eine andere Blase; beste Anordnung über alle Reihenfolgen. Umriss und Spitze als eine Linie (der Rand geht auch bei schräger Spitze durch), in abgeschwächtem Grau und leicht unregelmässig wie von Hand gezogen. Schlussprüfung fragt auch nach verdeckten gehaltenen Gegenständen.

## v0.141 — 2026-10-28 — Prozesse versioniert, Bilder automatisch freigegeben

Entscheide von Andi Neck (2026-10-28).
- **Prozesse:** elf Arbeitsweisen als versionierte Prozesse mit Schritten, Rollen (bearbeitende Instanz, weitere Instanzen prüfen, Werkzeug, Bildmodell, Herausgeber), Prüfungen, Rücksprüngen und Freigabebedingung ([docs/PROZESSE.md](docs/PROZESSE.md), `data/processes/`, Werkzeug `scripts/authoring/prozesse.py`, neuer Typ `process`). Frühere Fassungen bleiben erhalten (z. B. Bilder im Aquarellstil 1.0, 2.0, 2.1; Kernanalyse 1.0 bis 2.2).
- **In der App:** Einstellungen › Prozesse zeigt die aktuellen Fassungen; jeder Prozess als Ablauf mit Rollen, Prüfungen und Rücksprüngen, frühere Fassungen über die Fassungswahl. Bilder, Übersetzung, Kernanalyse und Quellenprüfung verweisen auf die Fassung, nach der sie entstanden sind. Hinweise auf KI und Claude entfallen; «So arbeiten wir» beschreibt das Vorgehen über die Prozesse.
- **Freigabe:** Bildläufe gehen automatisch nach `main`, wenn Zusammenführen und Validator bestehen; danach wird veröffentlicht (PROC-FREIGABE 2.0, `scripts/authoring/bilder_merge.py`).
- **Joh 2,25:** Stichwortband als ganzer Satz («er selbst erkannte nämlich, was im Menschen war»), Szene mit erwachsenen Festpilgern; neue Regel gegen das Lesen als Kindersegnung (Fund aus zwei Blindbeschreibungen).
- **Validator:** Prozessdatensätze (Fassungen, Rollen, Rücksprünge) und Verweise `check.process`.

## v0.140 — 2026-10-28 — Bilder: automatische Prüfung, neue Beispiele, Versuche mit Strukturen

Ziel (Andi Neck, 2026-10-28): Prozesse, Regeln und Prüfungen so festlegen, dass später kein Mensch mehr drüberschauen muss; mehr Beispiele, um das Regelwerk zu testen. Regelwerk in [docs/BILDSTIL.md](archive/bilder-2026-12/docs/BILDSTIL.md), Abschnitte 8 und 9.
- **Prüfregeln auf drei Ebenen:** allgemein (`pruefregeln.json`, versioniert), je Figur (`figuren.json` «pruef»), je Feld (Szenenplan «pruefung», mit B/R/I und Stelle); Pflicht und Soll, Zählregeln.
- **Automatische Prüfung** (`scripts/authoring/bilder_pruefung.py`): Bildprüfmodell von OpenAI (getrennt vom Malmodell) beschreibt blind, beantwortet jede Regel einzeln, ordnet Figuren zu (Kopfpositionen) und vergleicht mit dem Moment; Schlussprüfung der fertigen Kachel.
- **Ablauf ohne Handarbeit** (`bilder_aquarell_lauf.py`, Action «bilder-aquarell» `auto-neu` / `auto-pruefen`): malen, prüfen, beste Variante wählen, bei Fehlern mit Hinweis neu malen (höchstens drei Runden), ablegen, Blasen nach Kopfpositionen setzen, Schlussprüfung; Ergebnis auf Branch `bilder-auto/<Lauf>`.
- **Prüfstufe** im Bild-Datensatz (`check.stufe`: entwurf / ki-geprueft / fachlich-geprueft) mit Fingerabdruck von Bild und Regeln; Validator prüft B/R/I-Belege und meldet veraltete Prüfungen; Prüfvermerk in der Legende.
- **Feste Prüfungen:** Zitate wörtlich, Stichwortband höchstens 54 Zeichen.
- **Neue Beispiele:** Markus 4,35–41 (Sturm) und Lukas 15,11–32 (zwei Söhne, mit Gedankenblase) vollständig automatisch gemalt und geprüft; Johannes 2 rückwirkend geprüft und drei Felder automatisch neu gemalt (Maria älter, sechs Krüge – eine Variante mit fünf Krügen verworfen –, nichts angeschnitten).
- **Regelwerk aus den Läufen verbessert:** Ausblenden ins Papier ist kein Anschneiden; gestreifte Kopftücher; Blasen meiden alle Köpfe und setzen die schwierige Blase zuerst; Gefühle über Körpersprache beschreiben; Wiedererkennen ohne Füsse; Bandlänge.
- **Prüfung robuster gemacht (aus der Nachprüfung):** Kopfpositionen auf einem Koordinatengitter orten; verfehlte Pflichtregeln dreimal fragen (Mehrheit gilt), weil dasselbe Bild einmal bestand und einmal «unklar» war; Blasen als beste Kombination über den Köpfen, Schrift mindestens 19, wer zuerst spricht, steht links; Platz für alle Blasen und Lesereihenfolge schon bei der Wahl der Variante (sonst neu malen); Widerspruch zwischen Figurenblatt (gestreifte Kopftücher) und Regel aufgelöst; Stand des Verfahrens im Fingerabdruck.
- **Pilot strukturierte Inhalte** (`pilot/struktur/`, Action «bildpilot-struktur», nicht in der App): Karte Johannes 2 mit Höhenprofil (Natural Earth, gemeinfrei), Stiftshütte nach Ex 25–27 und 30 mit Massen und B/R, Seligpreisungen mit Aufbau und Vignetten; je Fassung A (nur Daten), B (KI malt nach exakter Vorlage, Daten darüber), bei der Karte C (KI nur Textur, Form aus Daten). Befund: Stiftshütte B hält die Geometrie; die Karte verschiebt das Bildmodell – Karten darum nur C.

## v0.139 — 2026-10-28 — Navigator ohne feste Leiste Testament/Buchgruppen

Hinweis von Andi Neck (2026-10-28): Die Leiste AT/NT mit den Buchgruppen wird nicht mehr gebraucht, der Pfad oben zeigt, wo man ist. Testamente bzw. Buchgruppen erscheinen nur noch als nächste Ebene, wenn im Pfad «Die Bibel» bzw. ein Testament gewählt ist; danach wie bisher Bücher, Kapitel, Abschnitte, Verse.

## v0.138 — 2026-10-28 — Navigation: zuerst auswählen, dann öffnen; Adressen; Laden mit Abbrechen

Hinweise von Andi Neck (2026-10-28).
- **Zuerst auswählen, dann öffnen:** Suchtreffer, Navigator und Pfad unten springen nicht mehr sofort. Oben steht die Auswahl als klickbarer Pfad (wie in der Fusszeile), darunter die Ebene darunter; Antippen wählt aus und zeigt die nächste Ebene, erst «… öffnen» springt und schliesst. Der Fokus steht nach jeder Auswahl auf «… öffnen», Enter öffnet direkt (vorher stand er beim Kapitel auf dem Pfadglied). Im Navigator ist auch der Vers wählbar; der Auswahlblock bleibt beim Scrollen oben stehen.
- **Pfad unten:** Antippen eines Glieds öffnet «Stelle wählen» mit diesem Glied als Auswahl (kein direkter Sprung mehr); ebenso «Vertiefen».
- **Zuletzt gelesen:** wird beim Öffnen sofort erfasst, jetzt auch für Bücher; beim Weiterlesen erst nach 4 s am selben Ort, damit Durchscrollen die Liste nicht füllt.
- **Adressen (Hash-Router):** jeder Ort ist verlinkbar, Dialoge nicht: `#/` Bibel, `#/nt`, `#/g5`, `#/JHN`, `#/JHN.2`, `#/JHN.2.1-12`, `#/JHN.2.5`. Öffnen legt einen Verlaufseintrag an (Zurück im Browser funktioniert), Weiterlesen ersetzt ihn nur; beim Start mit Adresse geht die App direkt dorthin.
- **Laden:** Dauert das Nachladen länger als 200 ms, erscheint ein dezenter Spinner, die Bedienung darunter ist gesperrt; «Abbrechen» (oder Esc) kehrt zum vorherigen Ort zurück, nach 15 s ein Hinweis. So kann die App nicht hängen bleiben.
- **Tests:** neu `test_bible_navigation.cjs` (Fokus, Auswahl, Zuletzt gelesen, Adressen mit Zurück, Laden mit Abbrechen, im Build-Workflow); bestehende Tests auf «auswählen, dann öffnen» umgestellt.

## v0.137 — 2026-10-27 — Johannes 2: Aquarellbilder reduziert, nichts mehr angeschnitten

Hinweis von Andi Neck (2026-10-27): Die Bilder waren am Rand abgeschnitten und zu detailliert, nicht wie im Styleguide beschrieben; gewünscht sind reduziertere Grafiken mit weniger Details.
- **Aufträge** (`scripts/authoring/bilder_aquarell_daten/`): Stil als lockere Aquarellskizze (viel leeres Papier, wenige unterbrochene Linien, blasse Flächen ohne Schattierung und Falten, einfache Gesichter, Hintergrund weggelassen oder als eine Lavierung, Mengen nur angedeutet); Bildaufbau mit Rand rundherum, niemand vom Bildrand angeschnitten, Lavierung läuft ins Papier aus; je Szene weniger Personen. Das Figurenblatt dient nur noch der Zuordnung (wer ist wer), nicht als Detailvorlage.
- **Johannes 2:** alle sieben Felder neu gemalt und ausgewählt; offene Punkte aus dem Blindtest eingearbeitet (Maria in Kana 1 sichtbar älter, Jesus spricht die Taubenhändler an, Fragende als ältere Tempelobere, Abstand in 2,23–25). Sprechblasen mit feinerer Linie.
- **Prüfung:** Blindtest der reduzierten Fassung; Ergebnis und offene Punkte im Feld `check` (u. a. Maria in der Totale von Kana 2 kaum älter wirkend – ein Neumalen ergab nur fünf Krüge und wurde verworfen). Keine fachliche und keine muttersprachliche Prüfung.

## v0.136 — 2026-10-27 — Bildstil «Visuelle Bibel» V1.2; Johannes 2 als Aquarell-Comic

Entscheid von Andi Neck (2026-10-27): Styleguide «Visuelle Bibel» V1.2 (minimalistischer Aquarell-Comic) ins Konzept aufnehmen und auf Johannes 2 anwenden; die bisherigen Bilder ersetzen.
- **Konzept:** [docs/BILDSTIL.md](archive/bilder-2026-12/docs/BILDSTIL.md) gibt den Styleguide wieder (Gestaltung, Formen, Evidenz B/R/I, Figuren- und Objektkonsistenz, Kana-Fixpunkte, Freigabe) und ergänzt ihn: Stilreferenz nur für die Bildsprache, Erzählszenen gemalt und Masse/Strukturen aus Daten, B/R/I in der Legende, unsere Übersetzung als Textbasis, weiter geltende Darstellungsregeln (Jesus mit Gesicht, Gott nie als Mensch, «die Juden» neutral, Gewalt ohne Ausmalen), Einzelfelder mit Worten als Text. PDFs und Stilreferenz unter `docs/referenz/`; Verweise in AGENTS.md und BILDSPRACHE.md.
- **Herstellung:** Szenenplan und Figurenblatt (`scripts/authoring/bilder_aquarell_daten/`), Malwerkzeug `bilder_aquarell_gen.py` mit Action «bilder-aquarell» (OpenAI-Bildmodell, Vorlagen: Stilreferenz und Figurenblatt), Ablage `bilder_aquarell.py`: je Bildfeld ein gemaltes Bild (3 : 2), Sprechblasen als Text je Sprache (Hochdeutsch, Züridüütsch) darüber, Stichwortband aus dem Bildauftrag darunter; das Werkzeug prüft jede Blase wörtlich gegen den Lesetext (Kürzungen mit …).
- **Johannes 2:** sieben gemalte Felder (Kana 3, Tempel 2, Jerusalem 2) auf Abschnittsebene, dieselben drei Hauptszenen auf Kapitelebene; auf der Versebene neben ihren Versen. Sechs zählbare Steinkrüge, Maria sichtbar älter als Jesus, der Speisemeister spricht zum Bräutigam, keine Verwandlungsszene, Geissel erhoben ohne Schlag.
- **App:** Aquarellbilder ersetzen Anime und Symbol, wo vorhanden (kein Stilumschalter); gemalte Felder auf breiten Bildschirmen untereinander (höchstens 480 px); Legende mit «Was ist belegt?» (B/R/I je Feld mit Stelle), Herkunft als KI-Bild.
- **Prüfung:** drei Blindrunden durch getrennte KI-Instanzen (nur Bilder, ohne Auftrag); nach Runde 1 fünf, nach Runde 2 vier Felder neu gemalt (Krüge im Hintergrund, Alter Marias, erwachsene Diener, unterscheidbare Jünger, Fragende ohne Frauen/Kinder und ohne heutige Gebetsschals, Tauben im Käfig, Abstand Jesu zur Menge). Offene Punkte stehen im Feld `check` der Bild-Datensätze (u. a. Maria in der Totale von Feld 2 kaum älter wirkend, Jesu Gesicht bei der Tempelreinigung eher ruhig). Keine fachliche und keine muttersprachliche Prüfung.

## v0.135 — 2026-10-27 — Umschalter Text | Bild auf allen Ebenen; Bilder auf Vershöhe

Entscheid von Andi Neck (2026-10-27): «Der ‹nur Text›-Modus entfällt, Bilder auf allen Ebenen bleiben. Auf der Versebene sollen die Bilder im Desktop auf der richtigen Vershöhe sein. Ein Umschalter Text | Bild, wobei man auch beide einblenden kann.»
- **Umschalter Text | Bild** (`S.show`: `text`, `img`, `both`): zwei unabhängige Knöpfe, mindestens einer bleibt an (wer den letzten ausschaltet, wechselt auf den anderen). Gilt für alle Ebenen und Einträge gemeinsam und auf allen Bildschirmbreiten; Vorgabe: beides. Er steht bei jedem Eintrag mit Bild und auf Versebene beim Abschnittstitel (ersetzt den Knopf «Bilder» bzw. «Bilder aus»).
- **Versebene:** Mit Bild stehen die Felder des Abschnittsbilds bei ihren Versen. Auf dem Desktop (Lesebereich mit Platz rechts) beginnt der erste Vers eines Feldes erst unter dem vorigen Bild, sodass jedes Feld auf der Höhe seines Verses steht und die Bilder nicht mehr nach unten wegrutschen. «Nur Bild» zeigt auf Versebene die Felder ohne Verstext, wo der Abschnitt ein Bild hat.
- **Einstellung «Bildstil»:** Wahl «keine Bilder» entfernt; gespeicherte Einstellung «keine Bilder» wird auf den ersten Bildstil umgestellt. Die Zeile erscheint nur noch, wenn es mehrere Bildstile gibt.
- Tests nachgeführt (`test_bible_bilder.cjs`, `test_bible_layout.cjs`).

## v0.134 — 2026-10-27 — Münznamen: damalige Namen im Bibeltext, Wert in der Erklärung; ein Geld-Zeichen im Bild

Entscheid von Andi Neck (2026-10-26): «Geld ist ein Wertmittel (von dem her braucht es bildlich keine Unterscheidung); die damaligen Münznamen in den Text und die Umrechnung in die Erklärung.» Umgesetzt nach AGENTS.md und [DAMALS-PRINZIP-HEUTE.md](docs/DAMALS-PRINZIP-HEUTE.md) (neuer Abschnitt «Münzen und Gewichte» mit Tabelle Name – Mehrzahl – Wert):
- **Bibeltext** (per Skript über alle Übersetzungen und die MACULA-Lemmata δηνάριον, ἀσσάριον, κοδράντης, λεπτόν, δραχμή, δίδραχμον, στατήρ, μνᾶ, τάλαντον, ἀργύριον, χαλκός geprüft): keine heutigen Geldwörter mehr. [[MAT.5.26]] «Rappen» → «Quadrans»; [[MAT.10.29]] «Groschen»/«Batze» → «As»; [[LUK.12.6]] «Groschen»/«Batze» → «Asse»/«As»; [[LUK.12.59]] «Rappen» → «Lepton». ἀργύριον einheitlich Einzahl «Silber», Mehrzahl «Silberstücke» ([[LUK.9.3]], [[LUK.19.15]], [[LUK.19.23]], [[LUK.22.5]], [[MRK.14.11]], [[MAT.25.18]], [[MAT.25.27]], [[MAT.28.12]], [[MAT.28.15]]; vorher «Geld» bzw. «Silbergeld»); χαλκός in [[MRK.6.8]] «Kupfergeld» wie [[MAT.10.9]] und [[MRK.12.41]]. Mundart dazu einheitlich «Gäld» statt «Gält» (Bibeltext, Zusammenfassungen, Bildaufträge, Studieninhalte; Verbformen wie «gälte», «vergälte» unberührt). Wortzuordnung aus derselben Auszeichnung, frühere Fassung im revision_log.
- **Erklärung:** je Stelle eine Übersetzungsentscheidung mit Wert (Denar = Tageslohn, As = 1/16 Denar, Quadrans = 1/64, Lepton = 1/128 Denar, Drachme ≈ Denar, Stater = vier Drachmen, Mine = 100 Drachmen, Talent ≈ 6000 Denare), Hochdeutsch und Züridüütsch, auch an bisher unkommentierten Stellen (u. a. [[LUK.20.24]], [[MRK.12.42]], [[MAT.17.27]], [[MAT.18.28]] in der Mundart); Hintergrundnotiz BG-LUK-0019 («Spatzen, Asse und Lepta») ohne «Groschen»/«Rappen», mit Quadrans ([[MAT.5.26]]).
- **Zusammenfassungen, Kernanalysen, Studieninhalte** nachgeführt (Lk 12,54–59, Mt 5,21–26, Mt 10,26–33, Mt 25,14–30, Mt 27–28, Lk 19, Lk 22, Mk 6,7–13, Mk 14,1–11, FIND-MAT-4022); Kernanalysen MAT, LUK, MRK bestätigt (Buch-Kernanalyse Matthäus nur wegen geänderter Kapitel 27 und 28).
- **Bild:** ein Geld-Zeichen `FIG-OBJ-MUENZEN` für alle Münzen; `FIG-OBJ-TALENT` (Silbersack) nicht mehr verwendet, `FIG-OBJ-DENAR` (Münze mit Kopf) nur noch bei der Kaisersteuer, wo der Text Bild und Aufschrift nennt (Mt 22, Mk 12, Lk 20). Die Menge zeigt die Zahl der Zeichen (Mt 25,14–30: fünf, zwei, ein Zeichen). Bildaufträge (Worte im Bild, Legenden, Sprechblasen, Stichwortband), Wortzeichen (`_wortzeichen.json`) und Bildlexikon nachgeführt; 12 veraltete Bildaufträge geprüft und bestätigt; Bilder neu gezeichnet. Doku: BILDSPRACHE («Ein Geld-Zeichen»).
- Keine fachliche und keine muttersprachliche Prüfung; kein neuer Blindtest durch eine getrennte KI-Instanz für die umgestellten Bilder (Mt 18, 20, 25, Mk 6, Joh 12).

## v0.133 — 2026-10-27 — Lukas 17–24 und Buch Lukas nach Struktur zuerst; Lukas vollständig

- **Lk 17–24 und Buch Lukas** (47 Abschnitte, 8 Kapitel, Buch; Entwurf aus der Kernanalyse, Commit «Struktur zuerst: Lukas 17–24 und Buch Lukas neu aus der Kernanalyse»): von einer getrennten KI-Instanz gegen die Arbeitsübersetzung (Hochdeutsch und Züridüütsch) geprüft, Feld `review` in allen 56 Kernanalysen, 27 Einheiten nach Korrektur. Damit ist Lukas mit allen 24 Kapiteln und dem Buch nach «Struktur zuerst» erstellt und geprüft.
- **Prüfung, Text:** keine erfundenen Verbindungen und keine Erzählerbegründungen für Worte Jesu mehr (Lk 19,10 und 21,4 im Zitat bzw. als Rede, kein «denn» vor Lk 19,26, Lk 23,29–31 als Wort Jesu); Befehl statt Bericht (der König befiehlt, die Feinde niederzumachen, Lk 19,27); Zachäus *sagt*, er gebe die Hälfte (Lk 19,8); die Antithese Lk 17,33 vollständig (auch «wer es aber verliert …»); Lk 22,16 «gewiss nicht essen» statt «nicht mehr»; Kleopas fragt, «sie» erzählen (Lk 24,18–19); im Kapitel 22 kein Kuss als Tatsache (Lk 22,47: «um ihn zu küssen»); Lk 20,7 «sie wüssten es nicht» statt «sie antworten nicht». Textkritik: Lk 22,19b–20, 22,43–44 (Engel *in* den zwei Versen, nicht «nach» ihnen), 23,34a, 24,6a, 24,12, 24,40 und 24,51b–52a in Kernanalysen und Zusammenfassungen gekennzeichnet; das Kapitel 24 stützt «Hände und Füsse» auf Lk 24,39 statt auf das unsichere 24,40. Buch: Zweck nach Lk 1,1–4, Abgrenzung der Teile als Vorschlag der Forschung, Tempelrahmen und «heute» als Beobachtung; die Buch-Zusammenfassung trägt jetzt alle 24 Kapitel.
- **Prüfung, Bilder:** keine Zeichen aus anderen Evangelien – Jesus nicht gefesselt (Lk 23,1–25; Fesselung bei Mk 15,1, Joh 18,12), kein Schwamm (Lk 23,36: «hielten ihm Essig hin»); Wer-zu-wem: Jesus spricht über die Witwe zu den Umstehenden (Kapitelbild Lk 21), die Frage in Lk 21,7 stellen «einige», nicht die Jünger (so Mk 13,1); das Kapitelbild Lk 17 stellt «Das Reich Gottes ist mitten unter euch» (an die Pharisäer) nicht mehr über Noah und Lot (an die Jünger), Titel nach Lk 17,26 mit Wortzeichen; Raster Lk 17,32–37 mit vollständiger Antithese; Legenden nach dem, was das Bild zeigt (Petrus am Grab, die Jünger weisen die Leute zurecht, Lk 18,15), Mundart «fröged».
- **Blindtest:** sieben zentrale Bilder (Zachäus, Abendmahl, Gefangennahme, Verleugnung, Kreuzigung mit den zwei Verbrechern, leeres Grab, Emmaus) von je einer getrennten KI-Instanz ohne Auftrag und Legende beschrieben (`reports/bild-blindtest-2026-10-27-lukas-17-24.json`, Feld `check`); alle Stellen, Personen, Wer-zu-wem, Reihenfolgen und Ankündigung ↔ Bericht erkannt, der Kuss des Judas ausdrücklich als Absicht gelesen.
- Keine fachliche und keine muttersprachliche Prüfung durch eine Person; nicht gegen den griechischen Text geprüft. Offen: Zachäus steht neben statt im Baum und wirkt nicht klein; die beiden Bildnisse des «anderen» Verbrechers im Dialog Lk 23,40–43 sehen verschieden aus; Schwerthieb und Ohr in Lk 22,50 nicht sichtbar; das Fragezeichen über einem Jünger (Lk 22,23) kann als Verdacht gelesen werden; Kreuzestafel ohne Aufschrift; kleine Schrift in einzelnen Blasen (z. B. Lk 17,21; 19,8).

## v0.132 — 2026-10-26 — Bilder: Marta und Maria (Lk), Synagoge, Rabe, Wolke, Sprechblasen, Namensschilder, Erkennungszeichen

Entscheide von Andi Neck (2026-10-26), umgesetzt:
- **Marta und Maria in Lk 10,38–42** als eigene, neutrale Figuren `FIG-MARTA-LK` (Schüssel mit Schöpfkelle nur, wo die Verse das Bedienen nennen, [[LUK.10.40]]) und `FIG-MARIA-LK` (ohne Zeichen), ohne Nardenfläschchen und Betanien; `FIG-MARTA` gilt nur noch für Johannes. Namensschilder, Legenden de/gsw.
- **Synagoge ohne Davidstern:** schlichtes Steinhaus mit Flachdach und offener Torarolle über der Tür (eigene Zeichnung statt Twemoji; ebenso das Zeichen «aus der Synagoge ausgeschlossen»). Alle Bilder mit Synagoge neu gezeichnet, Legenden nachgeführt.
- **Rabe** (`FIG-OBJ-RABE`, schwarzer Vogel auf einem Zweig) in Lk 12,22–34 und im Kapitelbild Lk 12; Wortzeichen in `_wortzeichen.json`.
- **Grosse Wolke** (`stage.wolke`): die Wolke umhüllt den Strahlenkranz, die Stimme kommt aus ihr, die Szene liegt im Schatten – Lk 9,34–36, Mt 17,5–6, Kapitelbild Mt 17, Mk 9,7–8 und Kapitelbild Mk 9 (dort neu mit Wolke).
- **Zeichen in Sprechblasen nie weglassen:** Fehlt der Platz, stehen sie unter dem Wort. Neue feste Prüfung in `pruefe_bilder.py`; vorher 28 Blasen in 15 Feldern ohne ihre Zeichen (13 Felder Matthäus, Lk 12,13–21, Lk 13,31–35), nachher 0.
- **Namensschilder ohne Verdeckung:** neue Lage (auf der Brust, wenn die Figur dort nichts trägt, sonst neben oder über dem Kopf) und feste Prüfung (kein Schild über Gesicht, Gehaltenem, Zeichen, Gegenstand, Blase oder anderem Schild); vorher 361 Befunde in 184 Bildern (u. a. Kind bei Simeon, Räucheraltar bei Zacharias), nachher 0. Kniende Figuren: Kopf vorgeneigt berechnet.
- **Kreuznimbus beim Kind** (Jesus als Junge, Jesus als Kind): im Verhältnis zum Kopf kleiner (1,3 statt 1,55 Kopfradien).
- **Erkennungszeichen nur, wo der Text sie stützt** (alle Bücher ausser `LUK.json`/`LUK-3.json`): neues Prüfskript `scripts/authoring/erkennungszeichen.py`; 255 von 336 gezeigten Zeichen nicht gestützt (Schlüssel des Petrus, Kreuzstab, Muschel, Kelch, Alabastergefäss, Feuerwagen, Hammer des Josef, Kasse, Richterstuhl …) → leere Hände, Legende gekürzt, Namensschild ergänzt; dazu Mose ohne Stab bei der Verklärung, die Jünger des Johannes ohne Kreuzstab (`reports/erkennungszeichen-2026-10-26.json`).
- **Blindtest Runde 16** (`reports/zeichen-blindtest-2026-10-26-runde16.json`, SYMBOLPROZESS): Synagoge @4 4/4 (auch neben dem Tempel; die Säulenfassung las sich als Tempel), Ausschluss 4/4, Rabe 4/4, Marta-Porträt 3/3; Verklärungsbilder 6/6 «Stimme aus der Wolke».
- Doku: BILDAUFTRAEGE-ANLEITUNG (`stage.wolke`, Regel Erkennungszeichen, Namensschild), BILDPROZESS (neue Prüfungen), BILDSPRACHE, SYMBOLPROZESS Runde 16.
- Keine fachliche Prüfung und keine Prüfung mit Menschen. Offen: Maria sitzt in Lk 10,39 nicht sichtbar zu Jesu Füssen; die ganzen Bilder wurden vor der Umstellung der Synagoge auf das Steinhaus beschrieben; die Lexikon-Legenden nennen traditionelle Erkennungszeichen weiterhin (sie gelten für das Porträt), auch wo das Bild sie nicht mehr zeigt; in engen Feldern steht ein Schild teils über der Blase statt beim Kopf.

## v0.131 — 2026-10-26 — Lukas 9–16 nach «Struktur zuerst»

- **Lk 9–16 mit Kapiteln** (46 Abschnitte, 8 Kapitel; Kapitel 11 neu über Lk 11,1–54 mit dem Vaterunser): Kernanalysen mit Struktur, Zusammenfassungen Hochdeutsch und Züridüütsch, Bildaufträge und Bilder; von einer getrennten KI-Instanz gegen die Arbeitsübersetzung geprüft (Feld `review`, 16 Einheiten nach Korrektur). Die Buch-Kernanalyse Lukas bleibt bewusst veraltet, bis alle Kapitel so weit sind.
- **Prüfung, Text:** keine erfundenen Verbindungen mehr («denn», «darum») in Lk 10, 11,5–13, 11, 12,22–34, 13 und 14; der Feigenbaum «erhält» kein weiteres Jahr, der Weingärtner bittet darum (offenes Ende, Lk 13,9); «Fremde» (Lk 14) und «zweiundsiebzig Jünger» (Lk 10,1: «andere») nicht im Text; Rangstreit in Lk 9,46 als Gedanke; Reihenfolge Vater kommt heraus → Vorwurf → Antwort in Lk 15,25–32; «drei Gleichnisse vom Verlorenen» als Zählung der Auslegung aus Zusammenfassung und Kernaussage genommen (Lk 15,3: «dieses Gleichnis»); die Anzeige gegen den Verwalter (Lk 16,1) nicht als Tatsache; Wehe und Auflauern in Lk 11 richtig zugeordnet. Deutungen gekennzeichnet: Stimme aus der Wolke als Gott (Lk 9,35), «der Herr» in Lk 16,8, «hassen» (Lk 14,26, mit Grund, warum es nicht im Bild steht), Feuer und Taufe (Lk 12,49–50), Marta und Maria als Lexikonfiguren aus Betanien (Lukas nennt nur «ein Dorf»; Maria ohne Nardenfläschchen).
- **Prüfung, Bilder:** erfundene Frage «Was sagst du dazu?» in Lk 11,53 durch Zeichen ersetzt; Pfeilbeschriftungen «denn»/«darum» in Lk 12,22–34 nach dem Text; das Murren in Lk 15 trägt das Bild der Pharisäer statt Jesu; überlappende Namensschilder (Kapitelbild Lk 15) und ein Schild, das Lazarus verdeckte (Lk 16,19–21), behoben; Legenden an die Bilder angepasst. Matthäus 10,26–33 und 12,38–45 durch neue Wortzeichen mitgeändert («mehr» als Pluszeichen, Spatz), angesehen und passend.
- **Blindtest:** sechs zentrale Bilder (Speisung, Verklärung, barmherziger Samariter, Marta und Maria, verlorener Sohn, reicher Mann und Lazarus) von je einer getrennten KI-Instanz ohne Auftrag und Legende beschrieben (`reports/bild-blindtest-2026-10-26-lukas-09-16.json`, Feld `check`); alle Stellen, Personen, Wer-zu-wem und Reihenfolgen erkannt.
- Keine fachliche und keine muttersprachliche Prüfung durch eine Person. Offen: Wolke der Verklärung klein, die Stimme kommt sichtbar aus dem Strahlenkranz; Maria sitzt nicht sichtbar zu Jesu Füssen; Lazarus in Lk 16,20 sehr abstrakt; im Abschnittsbild Lk 10,25–37 sind Überfallener und Samaritaner nur Zeichen; Raben als roter Vogel; Synagoge mit Davidstern (Lexikonzeichen).

## v0.130 — 2026-10-26 — Lukas 1–8: neue Lexikon-Figuren eingesetzt

- **Bildaufträge Lk 1–2 und 8** (`bildauftraege_daten/LUK-1.json`, zehn Bilder): Die Einträge aus Runde 15 ersetzen die Ersatzfiguren – Zacharias, Elisabet und Engel Gabriel statt Priester, ältere Frau und Engel; Simeon und Hanna statt älterem Mann und älterer Frau; Jesus als Junge (Kreuznimbus, ohne Namensschild) in Lk 2,41–52; die Hirten als Gruppe statt zweier gleicher Hirten; das Kind in der Futterkrippe (Lk 2,7.16) statt im Arm Marias; die Schreibtafel (Lk 1,63) statt der Schriftrolle; Johanna und Susanna mit Namensschild neben Maria Magdalena (Lk 8,1–3). Der Engel bei den Hirten bleibt namenlos (Lk 2,9). Legenden (de, gsw), Notizen und Wortzeichen («Johannes ist sein Name» → Schreibtafel, «in eine Futterkrippe» → Krippe) nachgeführt.
- **Lexikonregel Simeon:** Er trägt das Kind nur in Lk 2,27–32 (Lk 2,28); in Lk 2,34–35 hält es Maria (`stage.hold` `"LEER"` bei Simeon). Sein Namensschild steht in Feld 2, weil es in Feld 1 das Kind verdecken würde. Zacharias trägt den goldenen Räucheraltar als Zeichen; der Brandopferaltar in Lk 1,11 ist entfernt.
- **Prüfung im Gesamtbild** (SYMBOLPROZESS Schritt 8): sechs Bilder von je einer getrennten KI-Instanz ohne Auftrag und Legende beschrieben (`reports/bild-blindtest-2026-10-26-lukas-figuren.json`, Feld `check`); alle Stellen und Personen erkannt. Lk 2,15–20 danach neu verteilt (die Hände des Gotteslobs lasen sich als Marias Hände) und erneut geprüft.
- **Bildlexikon:** `bildlexikon.py` neu ausgeführt; `appears_in` in 103 Einträgen aktualisiert (war auf `main` veraltet).
- Keine Prüfung durch Menschen. Offen: gehaltenes Kind und Räucheraltar werden vom Namensschild am unteren Rand weitgehend verdeckt (Zeichner); in Lk 8,1–3 sind die Zwölf nur angedeutet, weil die drei Namensschilder fast die ganze Breite brauchen; die Hände des Gotteslobs in Lk 2,15–20 noch nicht eindeutig zugeordnet.

## v0.129 — 2026-10-26 — Lukas 1–8 nach «Struktur zuerst»

- **Lk 1–8 mit Kapiteln** (41 Abschnitte, 8 Kapitel): Kernanalysen mit Struktur, Zusammenfassungen Hochdeutsch und Züridüütsch, Bildaufträge und Bilder; von einer getrennten KI-Instanz gegen die Arbeitsübersetzung geprüft (Feld `review`, 27 Einheiten nach Korrektur). Kindheitsgeschichte mit beiden Ankündigungen in gleicher Form («Diptychon» als Gliederung der Forschung gekennzeichnet), Lobgesänge mit allen Gliedern, Stammbaum mit allen 76 Namen, Versuchungen in der Reihenfolge des Lukas, Feldrede mit allen Seligpreisungen und Weherufen. Zacharias, Elisabet, Gabriel, Simeon und Hanna als Rollenfiguren mit Namensschild, Jesus in Lk 2,41–52 als Junge ohne Kreuznimbus.
- **Prüfung:** Johannes spricht in Lk 3,16 sichtbar zur Menge statt zu Herodes; Lk 4,13 «bis zu gegebener Zeit» im Bild; Sonne neben dem Strahlenkranz entfernt (Lk 5,16); die Frau in Lk 7,36–50 bleibt namenlos, Maria Magdalena erscheint in Lk 8,2 ohne Alabastergefäss, damit keine Gleichsetzung entsteht; Kapitelzusammenfassungen berichtigt (Lk 5 «Männer» statt «Freunde», Lk 6 keine falsche Begründung «richtet nicht, denn …», Lk 7 «als Sünderin lebt», Lk 8 «sie» unterstützen); Deutungen gekennzeichnet (Schwert in Lk 2,35); Legenden an die Bilder angepasst; Mundart-Schreibung nach `lukas_einheitlich.py`.
- Keine fachliche und keine muttersprachliche Prüfung durch eine Person; kein Blindtest ohne Legende. Offen: Erkennungszeichen aus der Tradition (Schlüssel des Petrus, Kreuzstab des Johannes) auch in Szenen, die sie nicht nennen.

## v0.128 — 2026-10-26 — Lukas: Studieninhalte, Quellen nachgeschlagen

- **Studieninhalte zu Lk 1–24** (`lukas_study_a.py`, `lukas_study_b.py`): 61 Befunde, 35 Deutungen mit Gegenargumenten, 30 Grundsätze und 30 Anwendungen (Damals → Prinzip → Heute, mit Zielgruppe und Grenze), 16 offene Fragen, 47 Hintergrundnotizen, 160 Beziehungen; je mit Züridüütsch. Wortzahlen per Skript gegen MACULA geprüft.
- **Von einer getrennten KI-Instanz geprüft:** antike Quellen in 34 Hintergrundnotizen am Text nachgeschlagen (`source_check`: 29 bestätigt, 5 berichtigt, u. a. Res gestae 8, Lysanias, Julia Severa, Mischna Demai 2,2); Stellenmarke in FIND-LUK-0009 korrigiert; 4Q521 und LXX 1 Kön 17,23 nachgeschlagen; Mundart nach `lukas_einheitlich.py` angeglichen. Keine fachliche und keine muttersprachliche Prüfung; einzelne Quellen nur über Übersetzungen geprüft (in STUDY-LUK-0001/0500 vermerkt).

## v0.127 — 2026-10-26 — Lukasevangelium ganz übersetzt

- **Lk 1–24** (1151 Verse) neu aus dem SBLGNT übersetzt, Hochdeutsch und Züridüütsch, mit vollständiger Wortzuordnung, Abschnitten mit Titeln und Zusammenfassungen, rund 750 Übersetzungsentscheidungen und gut 100 Lesarten-Alternativen; Handschriften-Zuordnung (CNTR) für alle Kapitel. Lk 11,1–4 (Vaterunser) unverändert. Fehlende Verse im SBLGNT (17,36; 23,17) ohne Text, Zusatz als Alternative.
- In sechs Teilen parallel entworfen, von drei getrennten KI-Instanzen gegen das Griechische gegengelesen (u. a. 9,10; 9,39; 20,41; Zusammenfassungen 2,41–52, 9,18–22, 18,18–30; Handschriftenangaben 4,41, 14,17, 15,22) und danach durchgehend vereinheitlicht (`lukas_einheitlich.py`: Erzählformel «Und es geschah» am Abschnittsbeginn, «siehe», «Fürchte dich nicht», «selig», «Geschlecht», Mundart-Schreibung nach Mehrheit in Markus/Johannes). KI-Entwurf: keine fachliche und keine muttersprachliche Prüfung.
- Tests nachgeführt (Abschnitte, Verszahl); der Bedienungstest startet bei Bedarf mit grösserem Speicher.
- Offen: Kernanalysen, Zusammenfassungen der Kapitel und Bücher sowie Bilder für Lukas («Struktur zuerst»); Studieninhalte.

## v0.126 — 2026-10-26 — Sprechblasen fest geprüft; neue Bildzeichen für Johannes

- **Drei neue Prüfungen** in `pruefe_bilder.py` für alle Bilder, de und gsw (Hinweise Andi Neck): Spitze einer Sprechblase höchstens 36 Feldeinheiten lang und ab 25 Einheiten nicht flacher als 35°; keine Blase und keine Spitze über der Kreuzestafel (`ill-wichtig`) und keine Spitze über Zeichen und Gegenständen; jede Sprech-Angabe des Bildauftrags ist als Blase gezeichnet (Zählmarke je Feld, `data-speech` an der Blase, auch Denkblasen). Vorher 146 Befunde je Sprache (126 zu lange, 2 zu flache Spitzen, 12 an der Kreuzestafel, 4 Spitzen über Zeichen, 1 hinter einer Blase, 1 fehlende Blase), nachher 0; die bisherigen Prüfungen bestehen weiter.
- **Zeichner:** Die Lage der Sprechblasen wird für alle Blasen eines Felds gemeinsam gesucht (Regeln und Vorrang in docs/BILDPROZESS.md); Blasen stehen nahe über oder neben dem Sprecher, zur angesprochenen Person hin, nötigenfalls nebeneinander, schmaler umbrochen oder kleiner. Jede Sprech-Angabe ist eine eigene Blase: die zweite Blase Jesu im Kapitelbild Mt 22 (Feld 3) fehlte, weil zwei Angaben derselben Figur zusammengelegt wurden. Joh 19,25–27 hat zwei Blasen Jesu («Frau, siehe, dein Sohn!» zur Mutter, «Siehe, deine Mutter!» zum Jünger). Gottes Blase weicht der Taube aus (Mt 3,13–17); freie Zeichen weichen den Spitzen aus. 13 Felder in Matthäus finden nur ohne die Zeichen neben dem Wort Platz; Mt 26,1–5 mit verschobenen Figuren.
- **Neue Bildzeichen (Runde 14, SYMBOLPROZESS.md):** Zeugnis ablegen, senden, anhauchen (Twemoji), Rebe (eigene Zeichnung) und die Figur «Mitgekreuzigter»; Blindtest mit getrennten KI-Instanzen in `reports/zeichen-blindtest-2026-10-26-runde14.json` (Rebe erkannt, senden knapp, Zeugnis und anhauchen Wortzeichen; die Mitgekreuzigten im Feld 3 von 3 erkannt). In Johannes ersetzt: «verkündigen» und «zeigen», wo Zeugnis gemeint ist; «hinausgehen» bei «so sende auch ich euch»; die Taube bei Joh 20,22 durch «anhauchen»; der Keimling bei den Reben durch «Rebe». Die zwei Mitgekreuzigten stehen in Joh 19,18, 19,31–34 und im Kapitelbild Joh 19 im Bild (neu: `twin`, `far` im Bildauftrag); Kernanalysen und Notizen nachgeführt.
- Keine Prüfung durch Menschen; die Blindtests sind Beschreibungen einzelner KI-Instanzen. Offen: Lanze in Joh 19,31–34 klein; Zeichen für Zeugnis und anhauchen allein nicht verständlich.

## v0.125 — 2026-10-26 — Johannes 15–21, Buch Johannes und Lk 11 nach «Struktur zuerst», geprüft

- **Joh 15–21, Buch Johannes, Lk 11,1–4 mit Kapitel und Buch** (Kernanalysen mit Struktur, von einer getrennten KI-Instanz geprüft; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder). Abschiedsrede 15–16 mit allen Gliedern (Weinstock, Liebeskette, drei «überführen», Trauer → Freude), Gebet Joh 17 in Kreisen nach aussen, Passion und Ostern nur nach Johannes (kein Simon von Kyrene, kein Judaskuss, kein Knien der Soldaten), Joh 21 als Nachtrag nur als Forschungsthese.
- **Prüfung:** Zeitform Joh 17,18 («habe gesandt»); fehlende Abschnitte in den Kapitelzusammenfassungen Joh 18 und 19 ergänzt; Zeichen «glauben» und «Trauer» nur bei den Figuren, die der Text nennt; «Es ist der Herr!» zu Petrus, nicht zu Jesus.
- **Lukas:** Kapitel- und Buchzusammenfassung beruhen nur auf dem übersetzten Abschnitt Lk 11,1–4 und sagen das; der Satz aus dem noch nicht übersetzten Vorwort ist entfernt.

## v0.124 — 2026-10-26 — Johannes 7,53–14 nach «Struktur zuerst»; Prüfung der Sprechblasen-Spitzen

- **Joh 7,53–14 neu** (Kernanalysen mit Struktur, von einer getrennten Instanz geprüft; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder): Ehebrecherin 7,53–8,11 als später eingefügter Abschnitt gekennzeichnet, Streitgespräche Joh 8, Blindgeborener mit Verhören in Stufen, Hirtenrede, Lazarus, Salbung und Einzug, Fusswaschung, Abschiedsrede Joh 14. Neues Bildzeichen «geheilter Blinder».
- **Neue Bildprüfung (Hinweis Andi Neck):** Die Spitze einer Sprechblase darf nicht hinter einer anderen Blase durchlaufen. Die Platzierung sucht jetzt solche Lagen ab und behält beim Nachschieben die geprüfte Lage; wo zwei Sprecher eng beieinander stehen (Mt 20,20–23; Mk 4,35–41; Mk 8,1–10), stehen Sprechblasen nur mit Zeichen und der Wortlaut in der Legende.
- Noch 48 Bilder in alter Verdichtung (Johannes 15–21, Buch Johannes, Lk 11).

## v0.123 — 2026-10-26 — Johannes 1–7 nach «Struktur zuerst»; veraltete Blindtests ehrlich markiert

- **35 Abschnitte und 7 Kapitel neu** (Kernanalysen mit Struktur, unabhängig geprüft; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder): Prolog, Zeugenreihe 5,31–47, Ich-bin-Worte, Brotrede mit ihren drei Missverständnissen; Zeichen nur gezählt, wo der Text zählt (Kana «Anfang der Zeichen», Beamtensohn «zweites Zeichen»); Kana mit sechs Krügen; nichts aus den anderen Evangelien. Sprecherfrage 3,16–21 und 3,31–36 als Deutung vermerkt.
- **Blindtests:** Ein Blindtest gilt nur für die geprüfte Fassung eines Bildes. Ist der Bildauftrag seither geändert, steht der alte Befund jetzt als `check_previous` und wird nicht mehr als Prüfung des heutigen Bildes ausgegeben (494 Bilder betroffen; neue Blindtests stehen aus).
- Noch 88 Bilder in alter Verdichtung (Johannes 8–21, Lk 11).

## v0.122 — 2026-10-26 — Markus vollständig nach «Struktur zuerst»

- **Mk 9–16 und das Buch Markus neu** (Kernanalysen mit Struktur, unabhängig geprüft; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder): drei Leidensankündigungen als Steigerung, Getsemani dreimal, Verleugnung als Treppe, dreifacher Spott am Kreuz, Markusschluss 16,8 als ursprüngliches offenes Ende und 16,9–20 als späterer Schluss gekennzeichnet; keine Details aus den anderen Evangelien (junger Mann statt Engel, keine Handwaschung, keine Grabwache; Simon trägt nicht «hinter Jesus»). Korrigiert u. a.: «den Becher trinken, mit der Taufe getauft werden» im Wortlaut, «Du sagst es» ohne Bejahung, Schrei 15,34 an Gott.
- Damit ist Markus ganz fertig. Noch 130 Bilder in alter Verdichtung (Johannes, Lk 11).

## v0.121 — 2026-10-26 — Markus 1–4 und 6–8 nach «Struktur zuerst»

- **41 Abschnitte und 7 Kapitel neu** (Kernanalysen mit Struktur, unabhängig geprüft; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder): Sandwich-Erzählungen 3,20–35 und 6,7–30 als Rahmen, Zwölferliste in der Reihenfolge des Markus, vier Böden in Gleichnis und Deutung, Lasterliste 7,21–22 vollständig, zweistufige Heilung 8,22–26; nichts aus Matthäus oder Lukas übernommen. Korrigiert u. a.: «beraten, wie sie ihn umbringen könnten» (3,6) statt Tötungsbeschluss, Herodes nicht erschrocken (6,14–16), kein Hochzeitszeichen beim Geburtstagsmahl, Schweigegebot an die Leute (7,36).
- Noch 185 Bilder in alter Verdichtung (Markus 9–16, Johannes, Lk 11).

## v0.120 — 2026-10-26 — Matthäus vollständig nach «Struktur zuerst»

- **Mt 19–28 und das Buch Matthäus neu** (Kernanalysen mit Struktur, unabhängig geprüft; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder): sieben Weherufe vollständig, Gleichnisse Mt 24–25, Weltgericht mit den sechs Werken zweimal, dreifache Verleugnung als Steigerung, drei Gruppen von Spöttern, Taufbefehl als Auftrag und Zusage; Buch mit Zweck («Gott mit uns») und Klammer 1,23 ↔ 28,20 als Deutung. Korrigiert u. a.: Hohepriester und Pharisäer versiegeln das Grab selbst (27,66), keine erfundene Trauer der Frauen, Immanuel als Prophetenwort, Menschensohn = Jesus als Deutung gekennzeichnet; Züridüütsch vereinheitlicht («Hoheprieschter», «Ee», «Lehrer»).
- **Neutrale Trennlinie** (`stage.trenner`) zwischen Erzähler und Gleichnis oder zwei Orten im selben Feld; vorher stand dafür das Zeichen «Abstand» mit irreführender Legende.
- Damit ist Matthäus ganz fertig (176 Einheiten). Noch 233 Bilder in alter Verdichtung (Markus ausser Kap. 5, Johannes, Lk 11).

## v0.119 — 2026-10-26 — Matthäus 11–18 nach «Struktur zuerst»

- **43 Abschnitte und 7 Kapitel neu** (Kernanalysen mit Struktur, unabhängig geprüft; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder): alle sieben Gleichnisse in Mt 13 mit ihren Deutungen, Wehe-Reihe 11,20–24 (über Kafarnaum kein «Wehe», als Musterbruch vermerkt), Stufenverfahren 18,15–17 vollständig, siebenundsiebzigmal; Sprechblasen im Wortlaut. Kapitelbild 13 zeigt jetzt Senfstaude und Sauerteig, Kapitelbild 18 den Mühlstein.
- **Werkzeuge:** Wortzeichen für ein bestimmtes Bild griffen nicht, wenn `bilder_anime.py` als Skript lief (behoben); Spaltenköpfe behalten eine Verneinung; der Vermerk «von einer getrennten Instanz geprüft» bei Zusammenfassungen erscheint nur noch, wenn die Kernanalyse tatsächlich ein `review` hat.
- Noch 298 Bilder in alter Verdichtung (Mt 19–28, Markus, Johannes, Lk 11).

## v0.118 — 2026-10-26 — Matthäus 1–4 und 8–10 nach «Struktur zuerst»

- **30 Abschnitte und 7 Kapitel neu** (Kernanalysen mit Struktur, unabhängig geprüft mit `review`; Zusammenfassungen Hochdeutsch und Züridüütsch; Bilder): Stammbaum 3×14 (dritte Reihe mit 13 Namen vermerkt), drei Versuchungen mit «Es steht geschrieben», Zwölferliste, Erfüllungszitate. Korrigiert u. a.: Rahel allein (keine erfundenen Mütter), keine Soldaten beim Hauptmann, keine «vier Männer» bei Matthäus, Sprechblasen als ganze Sätze, «begraben» mit Grab statt «verstorben».
- Offen zum Entscheid: Vorsteher in Mt 9,18 (Legende zeigt «Jairus», Matthäus nennt keinen Namen); Kreuz als Erkennungszeichen bei Johannes dem Täufer (anachronistisch). Noch 348 Bilder in alter Verdichtung.

## v0.117 — 2026-10-26 — Philipper und 1.–3. Johannes nach «Struktur zuerst»; Sprechblasen verdecken nichts

- **Philipper, 1., 2. und 3. Johannes neu** wie der Pilot: 52 Kernanalysen mit Strukturanalyse, von einer getrennten Instanz gegen den Text geprüft (Feld `review`; u. a. vollständige Reihen Phil 2,6–11, 3,5–6, 4,8 und 1 Joh 2,12–14; «hofft zu kommen» statt angekündigtem Besuch; Diotrephes stösst die hinaus, die aufnehmen wollen; 1 Joh 5,20 wörtlich), Zusammenfassungen (Hochdeutsch und Züridüütsch) und alle Bilder neu daraus; Gegensätze mit der positiven Seite hervorgehoben.
- **«Das Böse»** wieder als dunkler, zackiger Schatten (wie im Lexikon beschrieben) statt Schlange.
- **Sprechblasen** (Hinweis Andi Neck): Bei Gott hält die Blase Abstand zum Strahlenkranz, die Spitze zeigt sichtbar hinein; verdeckt eine Blase ein Zeichen, einen Gegenstand, ein Gesicht oder eine andere Blase, sucht die Platzierung eine freie Stelle nahe beim Sprecher. Neue Prüfung in `pruefe_bilder.py` (Blase überdeckt kein kleineres Zeichen, Blasen überlappen nicht); alle 537 Bilder bestehen.
- Noch 385 Bilder anderer Bücher (restlicher Matthäus, Markus, Johannes, Lk 11) in alter Verdichtung.

## v0.116 — 2026-10-26 — Jona und Obadja nach «Struktur zuerst»; Versbilder für alle Abschnitte

- **Jona und Obadja neu** wie der Pilot: 21 Kernanalysen mit Strukturanalyse, von einer getrennten Instanz gegen den Text geprüft (Feld `review`; u. a. Gewalttat am Bruder in Obd 1,10 sichtbar gemacht, Parallele Jona 1–2 ↔ 3–4 ergänzt, Sprecher präzisiert), Zusammenfassungen (Hochdeutsch und Züridüütsch) und alle 21 Bilder neu daraus; Abschnitte als Szene oder Strukturbild (z. B. die acht Verbote in Obd 1,12–14), Kapitel und Buch als Comic. Noch 437 Bilder anderer Bücher in alter Verdichtung.
- **Neues Zeichen «Geduld, langsam zum Zorn»** (ruhiges Gesicht mit Sanduhr); das offene Meer ist im Hintergrund wieder die eigene Zeichnung statt eines riesigen Wellen-Emoji.
- **Bilder bei den Versen für alle Abschnitte zusammen** ein- und ausblendbar (Hinweis Andi Neck), nicht mehr einzeln.
- **Abstand zur Seitenleiste:** Der Lesebereich begann 20 px unter der Seitenleiste, der Text klebte an ihrer Linie; jetzt mit Abstand. Ohne Versbilder steht der Text wie gewohnt mittig.

## v0.115 — 2026-10-26 — Bildkarten: Aufdecken zeigt auch die Worte im Bild

Hinweis Andi Neck: «Aufdecken» deckt jetzt zusätzlich zu Titel und Zusammenfassung alle Worte im Bild auf (Sprechblasen, Stichwortbänder, Kästchen).

## v0.114 — 2026-10-26 — Lernen: klare Selbstbewertung mit Symbolen

Hinweis Andi Neck: «Nochmal / Schwer / Gut / Leicht» war nicht verständlich.
- Drei Knöpfe mit Symbol und Erklärung, bei Karteikarten und Bildkarten gleich: **✗ Nicht gewusst** (kommt gleich nochmals), **◐ Teilweise** (kommt morgen wieder), **✓ Gewusst** (kommt in 3, 7, 14 … Tagen wieder; die Zahl steht auf dem Knopf). «Gewusst» springt frühestens auf 3 Tage, damit es sich von «Teilweise» unterscheidet.

## v0.113 — 2026-10-26 — Lernen: Bildkarten ohne Worte

- **Neue Lernmethode «Bildkarten ohne Worte»** (Menü › Lernen): Ein Abschnittsbild erscheint nur mit Zeichen; man erzählt den Abschnitt aus dem Gedächtnis und kann einzelne Felder antippen, um ihre Worte zu sehen. «Aufdecken» zeigt Titel und Zusammenfassung, danach bewertet man sich (Nochmal, Schwer, Gut, Leicht); fällige Karten kommen nach dem Leitner-System wieder. Umfang wie bei den Merkversen: Kapitel, Buch oder alle Bücher mit Bildern. Lernstand bleibt auf dem Gerät.

## v0.112 — 2026-10-26 — Neue Zeichen für «ohne Worte»

- **Vier neue Zeichen** statt Behelfslösungen: «bleiben, warten» (stehende Person mit Stecknadel), «mehr» (Pluszeichen), «einsetzen» in ein Amt (Hand über einer älteren Person), «gesund» auch im Glauben (angespannter Oberarm). Eingesetzt bei «Bleib sitzen, meine Tochter!», «Bleib auf meinem Feld!», «Wie viel mehr!», «Setze Älteste ein!» und «Sie sollen gesund im Glauben sein».
- «Der Mann wird nicht ruhen» bleibt bei Boas + schlafen + nicht (passt zum Sinn).

## v0.111 — 2026-10-26 — «Ohne Worte» nur mit Zeichen

Hinweis Andi Neck: Anfangsbuchstaben sind zu schwer zu erraten; im Fragezeichen-Modus braucht es 100 % Symbole, keinen Text.
- **Keine Anfangsbuchstaben mehr:** Sprechblasen, Stichwortbänder, Kästchen, Köpfe und Titel zeigen ohne Worte nur noch Zeichen; Antippen zeigt gleich die Worte.
- **Jedes Wortfeld hat ein Zeichen:** Die 44 Sätze, die noch keins hatten (50 Felder, meist Sprechblasen der Comic-Bilder), bekamen eine geprüfte Zuordnung in `_wortzeichen.json` (z. B. «Talita kum!» → Mädchen + aufstehen). Fehlt künftig eines, meldet `bilder_anime.py` es in `reports/ohne-worte-fehlt.json`; `pruefe_bilder.py` schlägt fehl, wenn ohne Worte irgendein Text sichtbar ist oder ein Feld leer bleibt.
- Noch behelfsmässig (eigene Zeichen fehlen): «bleiben/warten», «nicht ruhen», «mehr», «einsetzen», «gesund im Glauben».

## v0.110 — 2026-10-25 — «Ohne Worte» auf allen Bildern

Hinweis Andi Neck: hilft beim Lernen und später für die Lernkarten.
- Der Knopf «Ohne Worte» steht jetzt bei jedem Bild mit Worten, auf allen Ebenen (Bibel bis Abschnitt): Sprechblasen zeigen die Anfangsbuchstaben, Stichwortbänder und Kästchen ihre Zeichen, Namensschilder verschwinden; Antippen deckt stufenweise auf. `pruefe_bilder.py` prüft «ohne Worte» entsprechend für alle 537 Bilder (kein Wort ohne Ersatz, kein leeres Feld): bestanden.

## v0.109 — 2026-10-25 — Legende je Bild einblendbar, «ohne Worte» startet aus

Hinweise Andi Neck:
- **Legende je Kachel:** Ein Bild (eine Kachel) antippen blendet seine eigene Legende direkt darunter ein, nochmals antippen blendet sie aus; auch per Tastatur. Die ganze Erklärung zum Bild öffnet der Link «Erklärung zum Bild» unter den Bildern.
- **«Ohne Worte» ist beim Öffnen der App immer ausgeschaltet** (wird nicht mehr gespeichert).

## v0.108 — 2026-10-25 — Kapitel und Buch wieder als Comic, Bild antippen für die Erklärung, «ohne Worte» beim Abschnitt

Hinweise Andi Neck:
- **Kapitel- und Buchbilder wieder als Comic-Szenen** (Mt 5–7, Rut 1–4 und Rut, Titus 1–3 und Titus; 31 Strukturfelder umgebaut): Figuren, Sprechblasen und Zeichen statt Strukturbild; jedes Kapitelbild deckt weiterhin jeden Abschnitt ab, was in einem Feld nicht zu sehen ist, nennt die Bildhilfe. Die Abschnittsebene behält die Strukturbilder. Offen: Blindtest ohne Legende durch eine getrennte Instanz.
- **Bild antippen zeigt die Erklärung** (statt Link «Legende und Hinweise»): zuerst die Erklärung je Feld, dann Bild, Figuren und Zeichen; auch bei den Versbildern.
- **«Ohne Worte» auf der Abschnittsebene,** als Knopf mit Fragezeichen oben beim Umschalter Text/Bild (auf dem Handy nur das Symbol). Prüfung «ohne Worte» in `pruefe_bilder.py` entsprechend auf die Abschnittsbilder umgestellt; das Urteil der Waage hat jetzt auch eine Fassung ohne Worte.
- **Höchstens zwei Kacheln nebeneinander** (Raster mit zwei Spalten, jede mindestens 220 px); im Layout-Test geprüft.

## v0.107 — 2026-10-25 — Drei feste Ansichten, Seitenleiste ab 1200 px, Handy: Bilder wischen

Hinweise Andi Neck (Ideen 1, 3 und 4 aus der Besprechung der Anordnung):
- **Drei Stufen statt fliessender Zwischengrössen:** Handy – Kacheln einzeln zum seitlichen Wischen (Versuch; die nächste schaut am Rand hervor); mittel – Bild in voller Breite unter dem Text, zwei Kacheln nebeneinander; breit – Text links, Bild rechts, sobald der Lesebereich Platz hat. Keine Kachel wird schmaler als 220 px.
- **Seitenleiste erst ab 1200 px** (vorher 900 px); darunter bleibt sie über das Menü erreichbar und ihr Platz geht an die Bilder.
- **Neuer Test** `test_bible_layout.cjs`: prüft im Browser bei sieben Breiten Stufe, Mindestbreiten, dass kein Bild aus dem Fenster ragt, Legende bündig und Seitenleiste.
- **Blatt ziehen in Chrome:** Mit der Maus am Kopf startete Chrome teils eine Textauswahl oder ein natives Ziehen und brach die Geste ab; das wird jetzt unterbunden.

## v0.106 — 2026-10-25 — «Eine Ebene tiefer» unter dem Text, Legende links unter dem Bild

Hinweise Andi Neck:
- **«Zu den Testamenten» usw.** steht neben dem Bild gleich am Ende des Texts (vorher unter dem ganzen Eintrag, weit unten); in schmaler Ansicht und «ohne Worte» weiterhin unten.
- **«Legende und Hinweise»** steht linksbündig direkt unter den Bildern (Bildkacheln und Legende gleich breit, höchstens 684 px).
- **Bild neben dem Text** richtet sich jetzt nach dem Lesebereich ohne Seitenleiste (Container-Abfrage, ab 770 px), damit das Bild nicht abgeschnitten wird; zwei Kacheln nebeneinander ab 460 px. Versbilder rechts erst ab 1300 px Fensterbreite.

## v0.105 — 2026-10-25 — Blatt mit Maus und Finger nach unten ziehen

Hinweis Andi Neck: Wischen ging nicht (mit der Maus); erwartet: Das Blatt geht mit nach unten und verschwindet kurz vor unten ganz.
- Griff und Kopf reagieren jetzt auf Maus und Finger (Pointer-Ereignisse statt nur Touch): Das Blatt folgt der Bewegung, der Hintergrund hellt dabei auf. Bei 80 % der Höhe verschwindet es sofort; beim Loslassen nach mehr als einem Drittel (oder nach schnellem Zug) ebenfalls, sonst federt es zurück. Nach einem Zug löst das Loslassen keinen Klick aus.

## v0.104 — 2026-10-25 — Suche mit Buchanfang, Bilder nicht zu klein, Blatt wegwischen

Hinweise Andi Neck:
- **Suche:** Ein eindeutiger Buchanfang genügt («matt 5» findet Matthäus 5) und wird beim Weitertippen gleich als Kürzel übernommen («Mt 5»), damit Kapitel und Vers direkt folgen können. Mehrdeutige Anfänge («ma») bleiben, wie sie sind; Textsuche unverändert.
- **Bilder nicht zu klein:** Neben dem Text steht ein Bild erst ab 1000 px Fensterbreite und bleibt dort mindestens 460 px breit; schmaler steht es in voller Breite unter dem Text (vorher ab 760 px, die Bilder schrumpften bis zur Unlesbarkeit). Versbilder ebenso, mindestens 400 px.
- **Blatt unten wegwischen:** Griff und Kopf mit «Schliessen» bleiben beim Scrollen oben stehen; nach unten wischen am Griff oder Kopf schliesst das Blatt (wie in mobilen Apps), im Inhalt ebenfalls, wenn ganz nach oben gescrollt ist.

## v0.103 — 2026-10-25 — Gross gesetzte Zeichen mit feiner Kontur

Hinweis Andi Neck: «komischer fetter Rand um das Wasser und den Baum» (Bild «Die Bibel»).
- Die einheitliche Kontur wächst mit der Zeichengrösse; gross in einer Szene (Berg, Grab, neue Schöpfung) wurde sie viel dicker als die Umrisse der Figuren. Zeichen ab 44 Einheiten Bildgrösse verweisen jetzt auf eine Variante mit etwa einem Drittel der Strichstärke (`bilder_anime.duenn`, `gross_setzen`); klein (Stichwortband, Zellen) bleibt die Kontur, wie sie war.

## v0.102 — 2026-10-25 — Text bleibt im Kasten, Prüfung immer dabei

Hinweis Andi Neck: Einige Texte ragten über ihren Kasten (z. B. «Plappert nicht wie die Heiden»).
- **Ursache:** Im Stichwortband unter den Feldern wurde die Schriftgrösse bemessen, bevor die Zeichen davor ihren Platz bekamen. Jetzt geht der Platz der Zeichen zuerst ab; passt der Text auch klein nicht, entfällt das Zeichen und die Worte gehen vor.
- **Prüfung erweitert:** `pruefe_bilder.py` prüfte nur Text in den Zellen der Strukturbilder. Neu auch alle anderen Kästen (Stichwortband, Titelblase, Spaltenköpfe, Namensschild): Text und Zeichen bleiben im Rahmen und überdecken sich nicht, in beiden Sprachen und ohne Worte.
- **Fest eingebaut:** `bilder_anime.py` führt die Prüfung nach jedem Zeichnen selbst aus und bricht bei Befunden ab.

## v0.101 — 2026-10-25 — Ein Stil für alle Zeichen, jedes Zeichen gegen den Text geprüft

Hinweis Andi Neck: «alles kritisch prüfen … einheitlich und passend zum Text».
- **Ein Stil:** Auch die eigenen Zeichnungen (Zeichen, Gegenstände, Orte, Handlungen) bekommen die dunkle Aussenkontur und die gedämpften Farben der Emoji (`bilder_anime.einheitlich`); Personen-Emoji mit dunklem Haar und Erdtönen statt Jeans-Blau.
- **Verwendungsprüfung:** Sechs getrennte Instanzen prüften jede Verwendung eines Zeichens in allen 537 Bildern gegen den Bibeltext des Feldes: 217 Korrekturen, z. B. «fliehen» bei Dämonenaustreibungen, «Sorge» bei Furcht, «Stern» für die Vorzeichen der Endzeit, «Gericht Gottes» für menschliche Gerichte, «ablehnen» statt «verleugnen».
- **Neue Zeichen:** «sich fürchten» (erschrockenes Gesicht) und «austreiben» (Dämon-Schatten mit Pfeil hinaus).
- **Sichtprüfung** der gerenderten Bilder durch eine weitere Instanz: Dämon wieder als Schatten ohne Fratze (Lexikonregel), Friede als Olivenzweig statt Taube (Verwechslung mit dem Geist), «freundlich» unterscheidbar von «Erbarmen», «rein» ohne modernes T-Shirt; neun Emoji zurück auf die eigene Zeichnung (u. a. Herz, Stroh, Scheffel, Vergebung); fehlende Verneinungen ergänzt («Sorgt euch um nichts», «ich verurteile dich nicht»).
- **Legenden und Bildbeschreibungen** an die heutigen Zeichen angepasst (beschrieben noch alte Zeichnungen, z. B. «verschlossenes Grab»); schweizerdeutsche Texte sind KI-Entwurf ohne Muttersprachler-Prüfung.
- Offen: kleine Strichzeichnung «Stammbaum», einige weitere Feinheiten der Sichtprüfung (`reports/zeichen-sichtpruefung-2026-10-25.json`).

## v0.100 — 2026-10-25 — Emoji im Stil der Bilder, im Kontext geprüft

Hinweise Andi Neck: Emoji und Eigenes wirkten nebeneinander uneinheitlich; ein Küken für «geboren werden», ein Honigtopf als «Land».
- **Stil angeglichen:** Emoji bekommen automatisch die dunkle Kontur der Figuren, deren Hautton und leicht gedämpfte Farben (`emoji_zeichen.py`, Funktion `stil`).
- **Kontextprüfung** (drei getrennte Instanzen, alle 333 Emoji-Zeichen mit ihren echten Verwendungen): Sinn an jeder Stelle, Ton und Würde (nichts Niedliches, Albernes, Modernes), Tauglichkeit als Gegenstand in Szenen. Ergebnis: 161 ok, 54 durch ein besseres Emoji ersetzt (z. B. Baby statt Küken, Schatztruhe, Anker für Ausdauer), 118 zurück auf die eigene Zeichnung (u. a. Kreuz, Grab, Schiff, Weg, Land, Kuss, Schwamm, Salböl, Gewänder, Stadt); 14 weitere Emoji entfernt, weil sonst verschiedene Begriffe dasselbe Zeichen hätten. Jetzt 201 Emoji-Zeichen. Bericht `reports/zeichen-runde12-kontext-2026-10-25.json`.
- Lehre (SYMBOLPROZESS.md): Ein Auswahltest ohne Kontext lässt sinnwidrige und unwürdige Zeichen durch; die Prüfung im echten Bild gehört fest in den Ablauf.

## v0.99 — 2026-10-25 — Bildzeichen aus Twemoji

Entscheid Andi Neck: «Emoji, wo es geht; sonst prägnant» (detailliert gemalte Körperteile wurden unverständlicher).
- **333 Bildzeichen aus Twemoji** (CC BY 4.0, Twitter, Inc. und Mitwirkende): ein Emoji oder zwei in fester Anordnung (nebeneinander, Zusatzzeichen, Verbotskreis «nicht tun», rotes X «falsch»), Hände und Gesichter im Hautton der Figuren. Werkzeug `emoji_zeichen.py`, Auszug `vendor/twemoji/twemoji-auszug.json`, Lizenz in LIZENZEN.md, Quellenkatalog (SRC-TWEMOJI) und Bildlegende.
- **Automatische Wahl** (`zeichen_runde.py`): vier Instanzen schlugen je Zeichen bis drei Emoji und vier Ablenker vor; neuer Unterscheidungstest `zeichen_test.py --frage auswahl` (richtige Bedeutung unter fünf wählen, vier Instanzen) prüfte das bisherige Zeichen und die Vorschläge nacheinander. Gewählt wurde der erste bestandene Vorschlag, sonst das bessere Zeichen.
- **Bisher behalten:** 48 biblische Besonderheiten ohne passendes Emoji (Tempel, Gesetzestafeln, Altar, Thron, Golgota …), Licht und vollbracht (sonst doppelt), Personen und Rollen (Porträts).
- Grenze: Der Unterscheidungstest ist nachsichtig (auch die bisherigen Zeichen bestanden 376 von 421); er fängt grobe Fehldeutungen und Verwechslungen ab, die Qualität der Zeichnung kommt von Twemoji. Bericht `reports/zeichen-runde12-2026-10-25.json`.

## v0.98 — 2026-10-25 — Zeichen-Durchsicht Runde 11

Hinweis Andi Neck: Hände teils unverständlich, Almosen wie Schüssel, Prozess verbessern.
- **Gestaltungskritik** aller 421 Zeichen ohne Personen (drei getrennte Instanzen): 139 ok, 241 überarbeiten, 41 neu. Neue Prüfstufe `zeichen_test.py --frage kritik` (beurteilt die Zeichnung statt die Bedeutung zu raten); Gestaltungsregeln in SYMBOLPROZESS.md (Hände aus einer gemeinsamen Handbibliothek `haende.py`, Handlungen nicht als blosse Pfeile, keine Bedien-Symbole, keine Doppelten, Gefühle als Gesichter, Orte mit Kontur).
- **127 Zeichen neu gezeichnet** (fünf Instanzen), davon 41 mit bestandener Kritik und Blindtest übernommen; dazu die Auswahl von Andi Neck auf der Auswahlseite (25 neue Fassungen, 6 bisherige behalten). Ersetzungen liegen in `bildsymbole_daten/ueberarbeitet/`; `bilder_anime.library()` übernimmt sie unter derselben Lexikon-ID.
- Befund: Von Hand gezeichnete SVG-Piktogramme erreichen die Qualität bewährter Sätze nicht zuverlässig, und die KI-Kritik schwankt; nächster Schritt ist ein offener, professionell gezeichneter Grundsatz (Emoji) als Basis.

## v0.97 — 2026-10-25 — Ohne Worte: ganzes Feld antippen, leere Glieder benannt

Hinweise Andi Neck:
- **Ganzes Feld antippen:** Ohne Worte deckt das Antippen jetzt auf dem ganzen Feld auf, auch bei Spaltenköpfen und Titelblase (der Rahmen gehört zur umschaltbaren Gruppe), nicht nur auf dem Zeichen. Die App-Prüfung tippt dafür die Ecke eines Feldes an.
- **Leere Glieder:** Wo der Text ein Glied nicht nennt (z. B. Tit 2: kein «damit» bei den älteren Männern), steht statt eines Strichs «im Text nicht genannt» – auch ohne Worte sichtbar, weil es nichts aufzudecken gibt.

## v0.96 — 2026-10-25 — Betende Hände wie das Emoji

Hinweis Andi Neck: die betenden Hände sahen aus wie Füsse. Neu nach dem Vorbild des Emojis «gefaltete Hände»: zwei Handflächen, Fingerspitzen oben zusammen, Finger geschlossen. Drei Fassungen geprüft (auch ineinander gefaltete Hände), alle im Blindtest 4/4; gewählt die Emoji-Fassung.

## v0.95 — 2026-10-25 — Zeichen auch neben den Worten

Hinweis Andi Neck: die Zeichen der Ansicht «ohne Worte» auch mit Worten einblenden.
- **Zeichen neben den Worten:** Titelblase (Zeichen links), Spaltenköpfe, Kästchen ohne eigenes Zeichen und – wo zugeordnet – das Stichwortband zeigen jetzt ein Zeichen, auch in der normalen Ansicht.
- **Geprüfte Zuordnung** für alle 351 Wortfelder der Pilotbilder (`bildauftraege_daten/_wortzeichen.json`, getrennte Instanz): 79 Auto-Treffer bestätigt, 38 ergänzt, 23 ersetzt (z. B. «Gerechtigkeit» → gerecht statt Gericht), 211 neu belegt. Der Automat bleibt nur Rückfall.
- **Neue Zeichen** (Runde 9, 32 px, 4 Instanzen): lehren 4/4, im Verborgenen 3/4, erinnern 4/4; «sich sorgen» neu gezeichnet (besorgtes Gesicht, 4/4); «vollkommen» nur als Wortzeichen erkannt. Offen: «nicht richten» (0/4) und «selig» (segnen, 2/4) brauchen bessere Zeichen.

## v0.94 — 2026-10-25 — Ohne Worte ohne leere Felder, Bilder je Abschnitt, Hände

Hinweise Andi Neck:
- **Ohne Worte – keine leeren Felder:** Titelblase, Spaltenköpfe, Stichwortband, Worte in Sprechblasen und Kästchen ohne eigenes Zeichen zeigen automatisch passende Zeichen (über die Worte gesucht: alle Wörter eines Lexikonnamens müssen vorkommen, zuerst Zeichen aus demselben Feld), sonst die Anfangsbuchstaben. Pfeilbeschriftungen und Namensschilder fallen weg. `pruefe_bilder.py` prüft, dass kein Feld leer bleibt und kein Wort ohne Ersatz steht.
- **Zeichen gross und mittig:** Ohne Worte füllt das Zeichen das ganze Kästchen; erst beim Antippen rückt es kleiner nach oben, darunter die Anfangsbuchstaben; beim zweiten Antippen die Worte. Gilt auch für Köpfe, Blase und Band.
- **Bilder bei den Versen je Abschnitt:** Schalter «Bilder» beim Abschnittstitel auf der Versebene statt einer Einstellung.
- **Hände:** eine Kontur nur aussen (keine Linie mehr zwischen Fingern und Handfläche) bei Hand, Schwur und Grüssen; betende Hände neu gezeichnet (zwei Handflächen, gestufte Fingerspitzen, Daumen vorn). Blindtest Runde 8 bei 32 px: beten, grüssen, Schwur je 4 von 4.

## v0.93 — 2026-10-25 — Bild neben dem Text, Bilder bei den Versen, Kapitel ohne Worte

Hinweise Andi Neck:
- **Bild rechts neben dem Text** auf breiten Bildschirmen, auch bei breiten Strukturbildern; mit Bildern nutzt die Ansicht die ganze Breite (Text in Lesebreite links).
- **Bilder bei den Versen** (Einstellung, Standard aus): auf der Versebene beim ersten Vers eines Feldes das passende Feld des Abschnittsbilds, auf dem Desktop rechts daneben.
- **Kapitelbild ohne Worte** (Schalter beim Bild): Worte verdeckt, Kästchen der Strukturbilder mit grossem Zeichen bzw. Anfangsbuchstaben; Antippen zeigt erst die Anfangsbuchstaben, dann die Worte; die Zusammenfassung daneben ist verdeckt, bis man sie antippt. Die Fassung ohne Worte ist im Bild hinterlegt; `pruefe_bilder.py` prüft auch sie.
- **Verdichtung geschärft:** Abschnitt ohne Verlust relevanter Information (bis 6 Sätze; fehlender Moment ist ein Fehler), Kapitel mit der Kernaussage jedes Abschnitts und der Hauptaussage des Kapitels (geprüft).

## v0.92 — 2026-10-24 — Mt 5,37 «Euer Ja sei ein Ja»

Hinweis Andi Neck:
- **Mt 5,37** lautet jetzt «Euer Ja sei ein Ja, euer Nein ein Nein; was aber darüber hinausgeht, ist vom Bösen» (Züridüütsch «Eues Ja söll es Ja sii, eues Nei es Nei; …»). Die wörtliche Fassung «Eure Rede aber sei: «Ja, ja», «nein, nein»» steht als wörtlichere Fassung in den Übersetzungsentscheidungen, weil «jaja/neinnein» heute abschwächend klingt (Grundsatz in ENTSCHEIDUNGEN.md). Frühere Fassung im `revision_log`.
- Angepasst: Kernanalysen und Zusammenfassungen Mt 5,33–37 und Mt 5, Texteinheit, Bild Mt 5,33–37 (Feld 3, Stichwortband) und Kapitelbild Mt 5.

## v0.91 — 2026-10-24 — Tod und Böses nicht ausblenden; Abstand zum Rahmen

Hinweise Andi Neck:
- **Tod und Böses nicht ausblenden** (BILDSPRACHE.md, BILDPROZESS.md Leitlinie 11, Entscheid): Wer stirbt, getötet, verfolgt, gerichtet oder betrauert wird, ist im Bild zu sehen – nicht weggelassen, nicht beschönigt, nicht ausgemalt (keine Wunden, kein Blut im Detail, keine Verherrlichung). Weglassen nur mit Grund.
- **Neue Zeichen** (Runde 7, bei 32 px geprüft): Verstorbener auf der Bahre, Totenklage, töten (Schwert, ohne Blut), Feuer der Hölle (Gehenna), verfolgen; Hass neu (Rücken an Rücken).
- **Pilotbilder ergänzt:** Tod von Elimelech, Machlon und Kiljon (Rut 1, auch in der Kernanalyse des Buches nicht mehr «Vorgeschichte»), das gestorbene Mädchen und die Totenklage (Mk 5, Augen geschlossen), «töten» und «Feuer der Hölle» (Mt 5), «verfolgt» (Seligpreisungen), Kreuz bei «hingegeben» (Tit 2,14); im Buchbild Matthäus Jesus am Kreuz statt nur des leeren Kreuzes.
- **Abstand zum Rahmen:** Titelblase, Sprecherbild und Sprechblasen haben Luft zum Kachelrahmen; `pruefe_bilder.py` prüft das.

## v0.90 — 2026-10-24 — Pfeile genau von Zelle zu Zelle

Hinweis Andi Neck: Pfeile in den Strukturbildern waren leicht verschoben.
- Pfeile zwischen Spalten, in Pfeilketten und Weichen beginnen und enden genau an den Zellen.
- `pruefe_bilder.py` prüft das bei jedem Lauf (Anfang und Ende höchstens 3 Einheiten von einer Zelle, nicht darin).

## v0.89 — 2026-10-24 — Zeichen «Zuflucht» neu, Test fragt zuerst nach dem Abbild

Rückmeldung Andi Neck: die Henne mit Küken (Rut 2,12 «unter seinen Flügeln») sah aus wie eine Fruchtplatte.
- **Neues Zeichen:** ein grosser Vogel breitet den Flügel wie ein Dach über eine kniende Frau (Rut); bei 32 px von allen Testpersonen als «Vogel über Person» und «Schutz unter Flügeln» erkannt, auch als reiner Umriss.
- **Test verbessert:** Die KI-Testpersonen hatten die alte Henne in Farbe fast immer erkannt, ein Mensch nicht. Der Zeichentest fragt jetzt zuerst offen nach dem Abgebildeten, dann nach der Bedeutung, und prüft zusätzlich den schwarzen Umriss (`zeichen_test.py --frage abbild --silhouette`); erkannt gilt nur, wenn das Abbild richtig benannt wird (SYMBOLPROZESS.md).
- Entscheide: Detail und Merkmale eines Zeichens entscheidet der Test, nicht eine Einzelvorgabe; die Regel «Tore ohne Zinnen» entfällt.

## v0.88 — 2026-10-24 — Zeichen in Einsatzgrösse geprüft, Kästen füllen die Zeile

Hinweise Andi Neck:
- **Kasten ohne Nachbarn füllt die Breite:** jede Zeile in Rastern und Pfeilketten füllt die Breite, auch eine kürzere letzte; die Prüfung `pruefe_bilder.py` meldet Leerraum.
- **Erkennbarkeit in Einsatzgrösse:** Zeichen werden bei 32 px im Kasten geprüft, nicht nur gross (`zeichen_test.py`, SYMBOLPROZESS.md «Prüfung in Einsatzgrösse», Runde 6). Bestand der Pilotbilder: 127 Zeichen gemessen; 24 neu gezeichnet (Erkennung bei 32 px vorher 3, nachher 18), darunter alle mit Händen: Hände mit Ärmel und abgesetztem Daumen, Almosen als Münze in der Bettlerschale.
- **Detailstufen:** je Zeichen drei Stufen blind getestet; mittel (Umriss + 1–2 Merkmale) erkennt man bei 32 px am besten (47 % gegenüber 32 % einfach, 46 % detailliert); Detailregeln und tragende Merkmale je Zeichen im Lexikon. Münzen mit Prägung, wo sie hilft (Denar, Mammon, Gewinn).
- **Zeichen für schwierige Begriffe:** 17 neue, erkannt u. a. gerecht, suchen und finden, auf Sand bauen, bitter, Lohn schon erhalten, Ruhe, Streit; als Wortzeichen (nur mit Wort) u. a. besonnen, fromm, freundlich, Sanftmut, verleumden, sich unterordnen.
- Grössere Zeichen in den Kästen; Zeichen in den Pilotbildern ergänzt (u. a. klug/töricht, Haus auf Sand/Felsen).

## v0.87 — 2026-10-24 — Mehr Zeichen, saubere Strukturbilder, Kapitel mit allen Abschnitten

Hinweise Andi Neck:
- **Mehr Zeichen:** 16 neue Bildzeichen für die Strukturbilder (Auge, Hand, Ohrfeige, Kopf mit Haar, Obergewand, guter und fauler Baum, Axt an der Wurzel, Almosen, weites Tor, Sonne, Regen, Meilenstein, Trost, Mammon, Jota als Wortzeichen), Untergewand als antike Tunika statt T-Shirt; Blindtest Runde 5 (SYMBOLPROZESS.md). In den Zellen der Pilotbilder rund 240 Zeichen ergänzt.
- **Text bleibt in den Kästen, Beschriftungen überdecken nichts:** neue Prüfung im Browser (`pruefe_bilder.py`, de und gsw); lange Wörter werden getrennt, Zeitleisten auf dem Handy senkrecht, Mindestbreite der Zellen, Pfeilbeschriftungen auf einem Schild mit passendem Abstand.
- **Gott oder Mammon** (Mt 6,24) als Verzweigung «entweder – oder» statt beides in einem Kasten.
- **Weniger Leerfläche:** hohe schmale Strukturbilder werden breit (mit schmaler Fassung fürs Handy).
- **Kapitel enthalten jeden Abschnitt** (VERDICHTUNG.md, Regel 9): geprüft in Struktur, Zusammenfassung und Kapitelbild; Zusammenfassungen von Rut 1–2, Titus 1, Mt 5–7 und Bilder von Rut 3, Titus 3, Mk 5, Mt 6–7 ergänzt.
- **Struktur zuerst auch beim Bild:** Ein Bild mit Kernanalyse darf nur Darstellungen nutzen, die deren Strukturanalyse vorsieht; Bilder ohne Strukturanalyse werden als offen gemeldet (`bildauftraege.py`).

## v0.86 — 2026-10-24 — Pilot «Struktur zuerst»: Zusammenfassungen und Strukturbilder

Entscheide Andi Neck vom 2026-10-24 (Verdichtung: Struktur zuerst, Strukturkatalog):
- **Strukturanalyse im Pilot:** Alle 58 Kernanalysen (Rut, Titus, Mk 5, Mt 5–7) haben ein Feld `structure` mit Baumuster, allen Gliedern, Merkmalen (Sprecher, Musterbruch, Modalität, Deutung …) und Darstellung, von einer getrennten KI-Instanz auf Strukturtreue geprüft. Was vorher «weggelassen» war und trägt, steht jetzt drin (z. B. alle Verheissungen der Seligpreisungen, beide Zweige von Bedingungen, der ganze Ältestenspiegel, alle Namen des Stammbaums in Rut 4).
- **Zusammenfassungen neu** (Hochdeutsch und Züridüütsch): wo der Text Reihe, Gegensatz oder Raster ist, als Liste aller Glieder («– die Armen im Geist → ihnen gehört das Reich der Himmel»); die App zeigt die Liste als Liste und liest sie Satz für Satz vor.
- **Strukturbilder:** Reden, Lehre und Briefe als Raster, Spalten («Ihr habt gehört … Ich aber sage euch …»), Weiche mit beiden Zweigen, Pfeilkette («denn», «damit»), Waage («wie viel mehr»), Zeitleiste, Gliederung, Dialog, Kreis, Ringe, zwei Ebenen und Stammbaum; Erzählungen bleiben Szenen. Das Thema steht im Band (z. B. «Wenn ihr aber fastet»).
- **Kacheln einzeln:** Jede Kachel ist ein eigenes Bild; auf dem Handy stehen sie untereinander in voller Breite, breite Strukturbilder haben eine schmale Fassung fürs Handy.
- **Worte im Bild sprachlich geprüft** (getrennte KI-Instanz): rund 30 Befunde verbessert (Satzteile zu ganzen Sätzen, Zeitformen, «zur Frau nehmen» statt «erwerben» in der Mundart, Bezüge von «es/ihn»). Vereinheitlichung der Mundart-Schreibung (din/diin, Söi/Säu …) folgt mit der allgemeinen Überarbeitung des Züridüütsch.
- Werkzeuge: `kernanalyse.py --check`, Entwurfsordner (`BIBLE_CORE_SRC`, `BIBLE_SUMMARY_SRC`), `vorschau_auftrag.py`, `bildworte.py` mit den Worten der Strukturbilder.

## v0.85 — 2026-10-24 — Gleicher Massstab für alle Personen

Hinweis Andi Neck: Jesus wirkte als Redner am Rand teilweise wie ein Kind, andere übergross.
- Alle Erwachsenen eines Felds werden im gleichen Massstab gezeichnet; Gruppen sind nicht mehr grösser als Einzelne. Die Angabe `stage.size` verkleinert nur noch Kinder; der Redner steht am Rand, nicht kleiner (BILDPROZESS.md, Leitlinie 9).
- Alle 537 Bilder neu gezeichnet.

## v0.84 — 2026-10-24 — Bildanordnung: nichts verdecken, Kacheln in lesbarer Grösse

Hinweise Andi Neck:
- **Sprechblasen verdecken nichts Wesentliches:** Der Zeichner merkt sich Zeichen, Gegenstände und Gesichter und sucht für die Blase eine freie Lage nahe beim Sprecher, sonst wird sie etwas kleiner (z. B. das Licht-Zeichen in Mt 5,14–16 ist wieder sichtbar).
- **Pfeile weichen aus:** Handlungspfeile führen nicht mehr über fremde Köpfe, Zeichen oder Sprechblasen; sie wölben sich stärker oder setzen seitlich am Kopf an (z. B. Scheidebrief Mt 5,31, Mantel Mt 5,40, Krone Mt 6,33).
- **Gedankenwolke deutlich:** Denkblasen sind jetzt eine Wolke mit Bögen rundum und drei kleiner werdenden Kreisen zur Figur.
- **Kacheln in lesbarer Grösse:** Jede Kachel wird höchstens etwa 340 px breit gezeigt; Bilder mit mehreren Kacheln werden breiter und stehen auf breiten Bildschirmen unter dem Text statt gequetscht in der halben Spalte.
- **Durchsichtiger Hintergrund** zwischen den Kacheln statt Weiss.
- Regeln ergänzt: BILDPROZESS.md (Leitlinien 9 «nichts verdecken» und 10 «Bildaussage trifft das Thema», Sichtprüfung), BILDAUFTRAEGE-ANLEITUNG.md («Thema benennen», «Nichts verdecken»).
- Vorbereitung «Struktur zuerst»: Kernanalysen können ein Feld `structure` tragen (Prüfung in `kernanalyse.py`); Zusammenfassungen dürfen eine Liste aller Glieder enthalten (Zeilen mit «– »), die App zeigt sie als Liste und liest sie als Sätze vor. Strukturkatalog aus der Analyse aller 66 Bücher (docs/STRUKTURKATALOG.md) mit den Entscheiden vom 2026-10-24.
- Alle 537 Bilder neu gezeichnet.

## v0.83 — 2026-10-23 — Sprechblasen und Worte besser gesetzt

Hinweise Andi Neck:
- **Zwei Zeilen statt kleiner Schrift:** Längere Worte brechen in Band und Sprechblase auf zwei Zeilen um.
- **Sprechblase nahe beim Sprecher:** Bei einer einzelnen Blase steht sie tief über dem Sprecher, wenn dort kein anderes Gesicht ist. Sie weicht nicht mehr ans andere Ende des Felds aus, sondern auch unter die Darstellung Gottes. Die Spitze bleibt dadurch kurz und eindeutig.
- **Keine Zeichen über Sprechblasen:** Freie Zeichen, zum Beispiel eine Krone, weichen den Blasen aus.
- Alle 537 Bilder neu gezeichnet.

## v0.82 — 2026-10-23 — Worte im Bild sprachlich geprüft

- **Neue Prüfregel** (Hinweis Andi Neck): Stichwortband und Sprechblasen müssen für sich allein verständlich und grammatisch richtig sein, in jeder Sprache, ohne Satzfragmente. Die Regel steht in der Anleitung, in BILDPROZESS.md und in AGENTS.md. Das Werkzeug `bildworte.py` listet die Worte für die Prüfung auf.
- **Pilotbilder überarbeitet:** 250 von 292 Worten neu, zum Beispiel «Hören und tun!» statt «hört und sie tut», «Seid gerechter als die Pharisäer!» statt «weit über».
- **Rut 4 Züridüütsch** (Hinweise Andi Neck), mit Übersetzungsentscheid:
  - 4,10 «han ich mir zur Frau gnoo» statt «erworbe» (tönt nach gekauft);
  - 4,17 «D Noomi hät en Sohn übercho!».
  
  Bibeltext, Zusammenfassungen und Titel sind angepasst.

## v0.81 — 2026-10-23 — Pilotbilder mit Worten, Figuren Runde 4

- **Worte im Bild** (Entscheid Andi Neck 2026-10-23):
  - Stichwortband als Leiste unter jedem Feld, mit 1–4 Wörtern wörtlich aus dem Text;
  - Namensschild für Hauptfiguren beim ersten Auftreten;
  - Kernwort in der Sprechblase statt einer Zeichenkette;
  - Briefrand für Aufträge im Brief.
  
  Ein Bild gilt für alle Übersetzungen; die App zeigt die Worte der gewählten Textsprache (Hochdeutsch oder Züridüütsch). Der Validator prüft, dass die Stichwörter so im Text stehen.
- **66 Pilotbilder neu aus den Kernanalysen:** Rut, Titus, Mk 5, Bergpredigt Mt 5–7 mit Merkversen. Ein Feld je tragendem Moment, Bildtyp nach Textart; Redner bei Lehre klein am Rand. Blindtest ohne Legende vorher und nachher, eine Nachbesserungsrunde (docs/BILDPROZESS.md).
- **Kreuzigung** (Entscheid Andi Neck): Jesus am Kreuz in einfacher Form, ohne Wunden, in Joh 19, Mk 15,33–34 und Mt 27,45–46.
- **Kurze Legende:**
  - Je Figur und Zeichen ein Erkennungstext von höchstens 60 Zeichen, Hochdeutsch und Züridüütsch.
  - Die Mundart ist ein KI-Entwurf, nicht muttersprachlich geprüft.
- **Figuren Runde 4:**
  - gemeinsames Jüngermerkmal, klarere Apostel-Zeichen;
  - verwechselbare Paare getrennt;
  - Mengen ohne Kind vorn, die Zwölf mit der Zahl 12;
  - Gefässe, Lose, Ninive und Moab neu.
  
  Blindtest Runde 4: 76 % getroffen, Personen 33 → 47 %.
- **Alle 537 Bilder neu gezeichnet:** Noomi ohne Kind als Zeichen; keine Pfeilwinkel «>» zwischen nahen Figuren; die Zeichen von Rollen wie Jünger und «Mensch» erscheinen nur im Lexikon.
- **Werkzeuge:**
  - `vorschau_bild.py`, `bildtest_paket.py`;
  - `BIBLE_BRIEF_ONLY` bestätigt nur ausgewählte Bildaufträge;
  - `stage.size` verkleinert Figuren;
  - `stage.pose` «cross» zeichnet Jesus am Kreuz.

## v0.80 — 2026-10-23 — Figuren und Zeichen, Runde 3 (Arbeitszweig figuren-qualitaet)

- **Abgestimmte Grundformen** (Hinweise Andi Neck):
  - Locken auf dem Scheitel statt seitlich;
  - Kopftuch tiefer, ohne Bogen über den Brauen;
  - Glatze mit tiefem Haarkranz;
  - dünnere Kontur der Zeichen;
  - Wanderstab schräg über der Schulter, ohne Arm;
  - Altersfalten dezenter.
- **Gruppen:** drei grössere Figuren (vier, wo der Text vier nennt), eine Gruppenfarbe aus dem Lexikon, Zeichen gross vorn. Die Matte ist jetzt ein Strohgeflecht, die Gegner haben einen strengen Blick statt verschränkter Arme.
- **58 Personen und Rollen:**
  - Satan als Rauchschatten;
  - Besessene mit Schatten dahinter;
  - Königin von Saba klar weiblich;
  - Titus mit Kreta statt Brief;
  - Nebenfiguren mit eigenem Zeichen.
- **29 Gegenstände und Orte** neu gezeichnet, Landschaften mit Tiefe, vier Doppelbilder unterscheidbar.
- **Blindtest Runde 3** (docs/SYMBOLPROZESS.md):
  - Überarbeitete Einträge 31 % → 50 % getroffen, gemessen nach einer strengeren Regel.
  - Offen: Apostel, gemischte Gruppen als Familie, mehrere verwechselbare Paare.
- Die Bilder der Bibelstellen sind noch nicht neu gezeichnet; die App zeigt bis dahin den früheren Stand.

## v0.79 — 2026-10-23 — Bildlexikon in sechs Gruppen

- **Klarere Gruppen** (Rückfrage Andi Neck): Im Bildlexikon und in der Legende stehen die Einträge jetzt in sechs Gruppen statt acht Arten: Gott, Jesus, Heiliger Geist · Menschen · Dinge, Natur und Zeit · Orte · Handlungen und Gefühle · Begriffe.
  - Die frühere Sammelart «Zeichen» ist nach der Testklasse aufgeteilt. Glaube, Hoffnung und Gnade stehen unter Begriffe, Herz, Blut und Abend unter Dinge, Natur und Zeit, beten und weinen unter Handlungen und Gefühle.
  - Neues Feld `display_group` im Lexikon. `kind` bleibt für die Bildplatzierung unverändert.

## v0.78 — 2026-10-23 — Fokus nach der Suche

- **Fokus auf dem gewählten Treffer** (Andi Neck): Wählt man in der Suche einen Abschnitt (Klick oder Tab und Enter), liegt der Fokus danach auf diesem Abschnitt im Navigator. Enter öffnet ihn, Tab führt zu den weiteren Abschnitten. Bei Kapitel, Buch und Buchgruppe liegt der Fokus auf dem gewählten Feld.

## v0.77 — 2026-10-23 — Ein Bildstil: Anime

- **Stil «Symbol» eingestellt** (Andi Neck): Die App zeigt nur noch Anime-Bilder, ohne Stil-Umschalter. Die Symbol-Daten bleiben im Repository (Status deprecated), werden aber nicht mehr gebaut.
- **Figuren und Zeichen zuerst:** Vor neuen Bildern werden alle 569 Lexikon-Einträge im Stil Anime geprüft, verbessert und erneut geprüft (docs/SYMBOLPROZESS.md).

## v0.76 — 2026-10-23 — Zusammenfassungen aus der Kernanalyse (Pilot)

- **Neue Zusammenfassungen** für Rut, Titus, Markus 5 und die Bergpredigt Mt 5–7 auf Abschnitts-, Kapitel- und Buchebene (58), je auf Hochdeutsch und Züridüütsch.
  - Sie entstehen aus den Kernanalysen, mit festem Umfang je Ebene (docs/VERDICHTUNG.md).
  - Eine getrennte KI-Instanz hat Inhalt (Momente, Sprecher, Auftrag statt Tatsache) und Sprache geprüft; die Befunde sind eingearbeitet.
  - Die früheren Fassungen stehen im revision_log.
  - Die Mundart ist nicht muttersprachlich geprüft.
- **Werkzeug** `scripts/authoring/zusammenfassungen.py`: prüft Umfang, Momente und Satzzahl der Mundart und schreibt Datensatz, Lokalisierung und `core_basis`.
  - Die älteren Buchwerkzeuge übernehmen die neuen Texte (`_lib.py`), ein erneuter Lauf setzt sie nicht zurück.
  - Der Validator meldet Zusammenfassungen als veraltet, wenn sich die Kernanalyse ändert.
- **Bilder dieser Stellen** sind als «neu zu erstellen» vermerkt (`rework` im Bildauftrag, 66 Aufträge). Sie zeigen bis dahin noch die frühere Fassung; der Validator meldet das als Hinweis statt als Fehler.
- Kernanalyse Rut 2,18–23 bereinigt: Die Kernaussage nannte einen Moment, der als weggelassen geführt war.

## v0.75 — 2026-10-23 — Alternativen markiert, Knöpfe auf allen Ebenen

- **Gepunktet unterstrichen = Alternativen** (Andi Neck): Unterstrichen sind jetzt auch Stellen, an denen die Handschriften abweichen (andere Lesarten, z. B. Mt 6,13), nicht nur Übersetzungsentscheide. Antippen öffnet das Versblatt bei der Lesart, mit ihren Quellen.
- **Keine eigenen Zeichen für einzelne Quellen** (Andi Neck): Der Knopf «Rolle» entfällt. Die Rollen vom Toten Meer stehen als eine Quelle unter vielen im Versblatt unter «Alte Handschriften». Die Versnummer ist umrandet, wenn Handschriften vorhanden sind.
- **«Verstehen» und «Damals → Heute» auf allen Ebenen** (Andi Neck): Die Knöpfe stehen bei Bibel, Testament, Buchgruppe, Buch, Kapitel und Abschnitt.
  - «Verstehen» zeigt die Kernanalyse: wozu geschrieben, worum es geht, die tragenden Momente und was weggelassen ist; Pilot bei Rut, Titus, Mk 5 und Mt 5–7.
  - Wo noch nichts erarbeitet ist, sagt das Blatt das offen.
- **Legende «Zeichen im Text»** in «So arbeiten wir» angepasst; dazu der Grundsatz, dass zu jeder Angabe die Quelle genannt ist.

## v0.74 — 2026-10-23 — Lesen und vertiefen: feste Regeln

- **Feste Darstellung** (Andi Neck, docs/LESEN-UND-VERTIEFEN.md): Verse fortlaufend, Urtext und Details sowie Umschrift sind immer an. Lesarten- und Hintergrundzeilen im Text gibt es nicht mehr. Die fünf Schalter sind aus den Einstellungen entfernt.
- **Jede Information hat ein Zuhause:** Alles zu einem Vers steht im Versblatt, alles zum Abschnitt hinter «Verstehen» und «Damals → Heute».
- **Versnummer:** Jede Versnummer öffnet das Versblatt. Umrandet ist sie nur, wenn der Vers ausgearbeitet ist (vorher war im Urtext-Modus jede umrandet).
- **Unterstreichung:** eine einzige Strichart (gepunktet) für Übersetzungsentscheide, statt zwei.
- **Stand dieser Stelle:** Am Ende jedes Versblatts steht, was erfasst ist und was noch nicht, z. B. «hebräische Handschriften noch nicht verglichen». So wird Fehlendes nicht als «gibt es nicht» gelesen.
- **Neuer Menüpunkt «So arbeiten wir»:** Er erklärt, was wo steht, die Zeichen im Text, den Weg zu einer Stelle, wer prüft, den Stand und den Link zu Daten und Regeln auf GitHub.

## v0.73 — 2026-10-23 — Damals → Prinzip → Heute

- **Grundsatz** (Andi Neck, docs/DAMALS-PRINZIP-HEUTE.md):
  - Der Bibeltext bleibt treu zum Urtext.
  - Übertragen wird daneben, in drei gekennzeichneten Stufen: Hintergrund damals, abgeleitetes Prinzip, Anwendung heute je Zielgruppe.
  - Heutiges, z. B. soziale Medien, steht nie im Text, in Zusammenfassung oder Bild.
- **In der App:** Am Abschnittstitel öffnet «Damals → Heute» (vorher «Geschichte») ein Blatt mit den drei Stufen.
  - Unter «Heute» wählt man die Zielgruppe; die Wahl bleibt gespeichert.
  - «Verstehen» zeigt nur noch, was dasteht und wie man es verstehen kann.
- **Zielgruppen:**
  - Neu ist «Jugendliche» (`CTX-CH-YOUTH-2026`).
  - Die bisherige Zielgruppe heisst in der Auswahl «Allgemein».
  - Eine Anwendung kann mit `reference` auf einzelne Verse eingeschränkt werden.
- **Pilot:** Mt 6,5–6 für Jugendliche (`APP-MAT-1007`): Glaube nicht als Bühne, beten ohne zu posten. Die Grenze ist angegeben: Der Text verbietet nicht, vom Glauben zu erzählen (Mt 5,16).

## v0.72 — 2026-10-23 — Kernanalysen Pilot

- **Kernanalysen** (docs/VERDICHTUNG.md, neuer Typ `core_analysis` in `data/core-analyses/`):
  - Jede Einheit hat eine Kernaussage, 1–6 tragende Momente und eine Liste des bewusst Weggelassenen.
  - Jeder Moment hat einen Erkennungsmoment (fürs Bild) und Stichwörter wörtlich aus der hochdeutschen Arbeitsübersetzung (fürs Wortband).
  - Erfasst sind auch Textart, Sprecher sowie Personen und Orte.
  - Pilot mit 58 Einheiten:
    - Rut: Abschnitte, Kapitel, Buch;
    - Titus: Abschnitte, Kapitel, Buch;
    - Markus 5: Abschnitte, Kapitel;
    - Bergpredigt Mt 5–7: Abschnitte, Kapitel.
  - Entstanden als KI-Entwurf und geprüft von einer getrennten KI-Instanz gegen den Text; die Befunde sind eingearbeitet und je Einheit unter `review` festgehalten.
  - Keine fachliche Prüfung durch Personen; Durchsicht durch Andi Neck steht aus.
- **Werkzeug** `scripts/authoring/kernanalyse.py`:
  - prüft Umfang je Ebene, ob die Stellen innerhalb der Einheit liegen und ob die Stichwörter im Text stehen;
  - prüft, ob die Personen und Orte im Bildlexikon stehen;
  - prüft «oben nichts, was unten fehlt»;
  - schreibt Fingerabdrücke von Text bzw. Kinderanalysen.

## v0.71 — 2026-10-22 — Pfad unten statt Lesetiefe

- **Eine Navigation nach oben und unten** (Andi Neck): Die Leiste unten zeigt den Pfad mit echten Namen («Bibel › NT › Evangelien › Mt › 5 › Die Seligpreisungen › 9»); jedes Glied springt direkt auf seine Ebene. Rechts öffnet ein Knopf mit der nächsten Ebene («Kapitel ↓», «Abschnitt ↓», «Vers ↓») die Auswahl am aktuellen Ort (Liste oder Raster, zuletzt gelesener Eintrag markiert). Auf Versebene entfällt der Knopf.
- **Entscheide zu Bildern** (Andi Neck): Zielwerte vorerst zum Ausprobieren und nach dem Pilot überprüfen; Namensschilder für Hauptfiguren beim ersten Auftreten; kurze, gleichmässige Legendentexte je Figur und Zeichen.
- **Verdichtung** (docs/VERDICHTUNG.md, Entscheide Andi Neck): eine gemeinsame Kernanalyse je Einheit als Grundlage für Zusammenfassung und Bild, Auswahlregeln (Kernaussage vor Bekanntheit), Umfang je Ebene, von unten nach oben; alle Zusammenfassungen werden neu erstellt. BILDPROZESS.md auf den Bildteil gekürzt.
- **Zeichen: Prozess und Ausgangsmessung** (docs/SYMBOLPROZESS.md, reports/zeichen-blindtest-2026-10-23.json): alle 191 Bildzeichen ohne Legende getestet; frei erkannt: Gegenstände 66 %, Handlungen 47 %, Begriffe 20 %. 82 bleiben, 66 werden überarbeitet, 43 Begriffe werden Wortzeichen.
- **Vorschlag Bildprozess** (docs/BILDPROZESS.md): Bilder, die man ohne Legende lesen kann – Bildtypen je Textart, Erkennungsmoment, Stichwortband, Blindtest ohne Legende mit Zielwerten, Prüfprotokoll; Entscheide offen.
- **Suchfeld sofort aktiv** (Andi Neck): Beim Öffnen der Navigation steht der Cursor im Suchfeld; man kann gleich tippen.
- **Abgewandte Figuren mit Gesicht** (Hinweis Andi Neck, Händler in Joh 2): Statt Hinterkopf gespiegelt mit Blick zur Seite, damit die Figur wie in der Legende erkennbar bleibt (beide Stile, alle 90 Stellen mit «away»).
- **Titus: Auftrag statt Tatsache** (Hinweis Andi Neck): Der Brief ist von Paulus. Wo Bilder Titus handelnd zeigen, beschreibt die Legende jetzt den Auftrag («Auftrag an Titus – …: Titus soll …»); bei Tit 1,6–8 spricht Paulus, nicht Titus.
- **Richtige Stelle nach dem Navigieren** (Hinweis Andi Neck): Der gewählte Eintrag steht jetzt genau oben unter der Kopfleiste und bleibt dort, während sich darüber noch etwas aufbaut; Titelzeile und Pfad zeigen sofort die gewählte Stelle (vorher teils den Eintrag davor, z. B. «Maleachi 4,6» vor Matthäus). Beim Nachladen nach oben bleibt der oberste sichtbare Eintrag stehen, statt zu springen; die Leisten bleiben nach dem Sprung sichtbar.
- **Ausgearbeitete Verse markiert, bevor das Buch geladen ist** (z. B. Rut im Navigator).
- **Testament-Umschalter** (Andi Neck): «AT | NT» als kleiner runder Umschalter wie Text/Bild, direkt vor den Buchgruppen (voller Name als Hinweis).
- **Abschnitt direkt öffnen** (Andi Neck): Im Navigator öffnet ein Tipp auf die Abschnittszeile (Pfeil-Knopf) den Abschnitt sofort; «Verse» rechts zeigt nur seine Verse zur Wahl. Auch in der Auswahl unten zeigt ein Pfeil, dass die Zeile öffnet.
- **Entfernt:** «Lesetiefe wählen» sowie die Knöpfe «Kontext» und «Vertiefen»; ihre Aufgabe übernehmen Pfad und Auswahl.
- **Abschnitte auch in noch nicht ausgearbeiteten Kapiteln:** Navigator und Auswahl bieten dort die vorläufigen Fünf-Vers-Abschnitte an («Verse 1–5» …), damit jedes Kapitel dieselben Stufen hat.

## v0.70 — 2026-10-22 — Navigation: Suche und Auswahl

- **Reihenfolge** (Andi Neck): «Zuletzt gelesen» steht vor der Suche, «Ausgearbeitete Stellen» am Ende des Navigators.
- **Suche** findet je nach Eingabe Vers, Abschnitt, Kapitel und Buch («Mt 5,3» → Vers, Abschnitt, Kapitel, Buch; «Mt 5» → Kapitel, seine Abschnitte, Buch) und Abschnitte über ihren Titel («Feindesliebe»); jeder Treffer mit Ebene und, beim Vers, dem Anfang des Textes.
- **Treffer antippen:** Ein Vers öffnet sich direkt. Höhere Ebenen werden im Navigator ausgewählt: Der Pfad («Auswahl: Die Bibel › Neues Testament › Evangelien › Matthäus › Kapitel 5») ist klickbar, darunter ist die nächste Ebene wählbar (Kapitel, Abschnitt, Verse); «… öffnen» springt hin.
- Abschnitte unter «Abschnitt wählen» werden ebenfalls ausgewählt statt gleich geöffnet; danach stehen nur ihre Verse zur Wahl.

## v0.69 — 2026-10-20 — Veröffentlichung über Cloudflare Pages

- **Automatischer Build** (GitHub Actions, `.github/workflows/deploy.yml`): Daten prüfen, Python- und App-Tests (jsdom, Playwright), bauen; bei Push auf `main` Veröffentlichung von `build/bible/` auf Cloudflare Pages (Projekt `atmo-bible`). Braucht die Repo-Geheimnisse `CLOUDFLARE_API_TOKEN` und `CLOUDFLARE_ACCOUNT_ID`.
- **Cache:** Pakete mit Prüfsumme in der Adresse (`?v=…`, im Manifest der Seite), dürfen ein Jahr im Cache bleiben; `index.html` und `manifest.json` immer neu prüfen (`_headers`, vom Build erzeugt).
- **Einzeldatei nicht mehr im Repo:** `app/bible/index.html` (rund 72 MB) wird beim Build erzeugt und in GitHub Actions als Download abgelegt; das Repo wächst nicht mehr mit jeder Fassung (Grenze von GitHub: 100 MB je Datei).

## v0.68 — 2026-10-20 — Name: Atmo Bible

- **Name** (Andi Neck): «Atmo Bible – open, free, from overview to original». Steht nur dort, wo er gebraucht wird: Seitentitel, Name für den Startbildschirm, «Über diese Fassung», README; Begründung und verworfene Varianten in docs/ENTSCHEIDUNGEN.md.
- **Bereinigt:** Der Arbeitsname «Lesestrom» ist aus App, Skripten, Tests und Dokumentation entfernt; dort steht neutral «App».
- **Speicher unabhängig vom Namen:** Schlüssel `bible:settings`, `bible:learn`, `bible:recent`; die alten (`lesestrom…`) werden beim ersten Start übernommen, Einstellungen und Lernstand bleiben erhalten.
- Historische Einträge (Changelog, Revisionsprotokolle der Datensätze) behalten den alten Namen.

## v0.67 — 2026-10-18 — Aufgeräumt: app/bible; Quellen nachgeschlagen, Apparat ergänzt

- **App-Verzeichnis aufgeräumt** (Andi Neck): Der Lesestrom liegt jetzt in `app/bible/` (vorher `app/reading-stream/`); Bauskript `scripts/build_bible.py`, Prüfungen `scripts/test_bible*.cjs`, aufgeteilte Fassungen in `build/bible/` und `build/bible-txt/`. Der erste Studienprototyp (`app/prototype/`, `scripts/build_prototype.py`) ist entfernt und nur noch in der Git-Historie.
- **Antike Quellen am Text nachgeschlagen** (Matthäus): Alle 88 Hintergrundnotizen mit ausserbiblischen Quellen (Josephus, Philo, Mischna, Talmud, Qumran, Septuaginta, Kirchenväter, griechisch-römische Autoren) in frei zugänglichen Ausgaben geprüft: 73 bestätigt, 11 berichtigt, 3 teilweise bestätigt, 1 nicht nachprüfbar; ebenso die Quellenangaben in Befunden und Deutungen. Berichtigt u. a.: Josephus nennt in Ant 20,200 den Hohepriester nicht (jetzt 20,203); Macrobius erwähnt den Kindermord (Satz «keine andere Quelle» gestrichen); Sir 51 spricht der Lehrer, nicht die Weisheit; Josephus spricht von Schätzung und Tribut, nicht von Kopfsteuer. Neues Feld `source_check` an jeder geprüften Notiz, im Lesestrom unter der Notiz angezeigt; Anleitung [docs/QUELLENPRUEFUNG.md](docs/QUELLENPRUEFUNG.md). KI-Prüfung, keine fachliche Prüfung; einige Stellen nur über Sekundärquellen belegt (vermerkt).
- **SBLGNT-Apparat Matthäus vollständig:** die 7 vom Import nicht zugeordneten Einträge (1,7–8; 11,9; 16,2–3; 16,3; 19,17; 26,60; 26,61) von Hand nachgetragen (`sblgntapp_nachtrag_mat.py`), als Alternativen in der Übersetzung, mit automatischer Kollation der Handschriften; die Kollation kann jetzt Stellen über Versgrenzen vergleichen. Widersprüche zu den CNTR-Transkriptionen sind benannt (z. B. 032 bei 16,2b–3).
- **Texte vom Toten Meer: Jesaja und Psalmen:** 22 Rollen zu Jesaja (darunter die grosse Jesaja-Rolle 1QIsaᵃ, 1290 Verse) und 40 zu den Psalmen (darunter 11QPsᵃ) aus ETCBC dss, nicht kommerzielle Schicht, mit Wort-für-Wort-Vergleich zum Leningrad-Codex. Vergleichstext direkt aus MACULA Hebrew (keine neue Tokenschicht), Psalmzählung über scripts/versification.py. Besserer Abgleich: ungleich lange Abschnitte nach Ähnlichkeit ausgerichtet (z. B. Jes 53,11 «Licht» als zusätzliches Wort statt Verschiebung), «und» am Wortanfang zählt nicht mehr als blosse Schreibweise; Rut, Jona, Obadja neu verglichen. App: Verse ohne Übersetzung zeigen ein Zeichen «Rolle»/«n Rollen», das die Handschriften im Blatt öffnet; Leningrad-Codex mit Endbuchstaben.
- **Bilder, Pfeile nachgetragen:** Pfeile, die wegen der früheren Pfeilstummel weggelassen waren, sind wieder da (Mk 3,7–10 Menge → Jesus; Mt 7,13 Menge → weites Tor; Mt 10,42 Becher → Jünger; Bartimäus und die zwei Blinden rufen Jesus; Simon von Kyrene: Soldat → Simon, Simon jetzt in der Mitte); 1 Joh 2,24–27: Gott → ewiges Leben mit Abstand zum Strahlenkranz.
- **Navigation:** Die Abschnitte eines Kapitels stehen eingeklappt unter «Abschnitt wählen»; darunter direkt die Versnummern (Hinweis Andi Neck).
- **Zeichner, kurze Wege und Platz:** Kurze Handlungslinien (nahe Personen) als Winkel «>» bzw. «<» statt Pfeilstummel (Vorschlag Andi Neck); Zeichen neben dem Kopf wählen die freie Seite und weichen sonst über den Kopf aus (nicht mehr auf Nachbargesichter oder über den Rand); gehaltene Gegenstände können Anfang oder Ziel einer Linie sein.
- **Menü:** Zuoberst «Übersetzung (Lesetext)» (Hochdeutsch/Züridüütsch) und «Sprache (Bedienung)», weil man sie oft wechselt (Hinweis Andi Neck); dann Einstellungen, Lernen, Bildlexikon, Quellen und Rechte. In den Einstellungen nicht mehr doppelt.
- **Pfeile und Abläufe** (Hinweis Andi Neck): Pfeile von Gott gehen direkt vom Rand des Strahlenkranzes zum Ziel, statt zuerst nach oben zu steigen (Bogen jetzt quer zur Verbindungslinie); die Posaune sitzt am Mund, der Trichter zeigt von der Figur weg. Merkverse zeigen Ursache → Wirkung (z. B. Arme → Reich der Himmel). Neue Regel «Abläufe sichtbar machen» in der Anleitung; alle Bildaufträge werden danach überarbeitet.
- **Navigation und Menü neu geordnet** (Hinweis Andi Neck): Suche, «Zuletzt gelesen» und «Ausgearbeitete Stellen» stehen jetzt oben im Blatt «Navigieren» (nicht mehr im Menü); vor der aktuellen Stelle in der Kopfzeile eine Lupe, damit man die Navigation findet. Menüeinträge mit Symbol einheitlich linksbündig.
- **Merkverse umschaltbar** (Hinweis Andi Neck: Karten störten den Lesefluss): Einstellung «Merkverse» mit Aus, Zeichen (Standard: kleines Lesezeichen am Vers, Karte auf Antippen) und Karte (im Text).
- **Lernen** (neu im Menü): Merkverse eines Kapitels, eines Buches, alle oder nur die heute fälligen üben, mit fünf Methoden: Karteikarten mit aktivem Abruf und Selbstbewertung (Leitner-System, Wiederholung nach 1, 3, 7, 14, 30, 60 Tagen), Anfangsbuchstaben, Lückentext stufenweise (25 % bis alles), Wörter ordnen, «Wo steht das?» (Stelle zum Vers bzw. zum Bild). Vorlesen der Verse; Lernstand nur auf diesem Gerät. Prüfung `scripts/test_bible_lernen.cjs`.
- **Merkvers-Karten (Muster Mt 5):** Auf der Versebene erscheint bei ausgewählten Kernversen eine Karte mit Bild zum Einprägen, dem Verswortlaut der gewählten Fassung (Hochdeutsch oder Züridüütsch) und der Stelle; Legende wie bei den anderen Bildern. Bildaufträge mit der neuen Ebene `verse` (`bildauftraege_daten/MAT-MERKVERSE.json`), je ein Feld in beiden Stilen: Mt 5,3; 5,8; 5,9; 5,13; 5,14; 5,16; 5,17; 5,44. Bilder ohne Schrift; der Text kommt aus der Übersetzung. Einzelne Felder ohne Feldnummer.
- **Bilder höchstens zweispaltig, alle Felder gleich gross** (Hinweis Andi Neck): drei Felder neu als zwei oben und eines mittig darunter (vorher drei kleine nebeneinander, 178 Bilder je Stil); ein einzelnes Feld nicht mehr doppelt vergrössert, im Lesestrom halb breit. So haben alle Felder auf dem Handy dieselbe Grösse.
- **Zeichner:** Hand am ausgestreckten Arm (Stil Anime) ohne abstehenden Daumen – er las sich je nach Armrichtung als «Daumen hoch» bzw. «Daumen runter» (Hinweis Andi Neck); Krone und Dornenkrone sitzen auf dem Kopf; lange Gegenstände (Schwert, Rohr) im Stil Anime seitlich mit sichtbarer Hand.

## v0.66 — 2026-10-18 — Matthäusevangelium ganz übersetzt, mit Bildern

- **Matthäus ganz aus dem Urtext** (SBLGNT): Hochdeutsch und Züridüütsch für alle 28 Kapitel mit vollständiger Wortzuordnung, 176 Texteinheiten (Abschnitte und Kapitel), 2100 Übersetzungsentscheidungen, 590 Lesarten-Alternativen (Apparat und automatische Kollation der Handschriften `WREAD-CNTR-MAT`). Einheitliche Begriffe über das ganze Buch (Reich der Himmel, Menschensohn, Menge/Menschenmengen, sich niederwerfen/anbeten, Fallstrick, Heuchler …); die grossen Reden ohne äussere Anführungszeichen. Werkzeuge `scripts/authoring/matthaeus_text_*.py`; das bestehende Vaterunser (Mt 6,5–15) bleibt unverändert. Im SBLGNT fehlende Verse (17,21; 18,11; 23,14) als Lesarten benannt.
- **Studieninhalte** für alle Kapitel (`matthaeus_study_a–d.py`): 178 Befunde, 102 Deutungen mit Gegenargumenten, 220 Hintergrundnotizen, Grundsätze, Anwendungen, offene Fragen, Beziehungen, 28 Kapitel-Zusammenfassungen in beiden Sprachen, vier Studien. Mt 17,5 im Wortlaut an 3,17 angeglichen.
- **Bilder für ganz Matthäus**: 171 neue Bildaufträge (alle Abschnitte und Kapitel), je in beiden Stilen; Bildlexikon jetzt 569 Einträge. KI-Blindtest (getrennte Instanzen, nur Bild und Legende) über alle 171 Anime-Bilder und 57 Symbolbilder: nur 23 bzw. 1 ohne Mängel. Danach alle sieben Bereiche nachgebessert. Zweite Blindrunde als Stichprobe (84 Anime-, 24 Symbolbilder): gemeldete Mängel bei denselben Bildern von 181 auf 157 (Anime) bzw. 16 auf 13 (Symbol) gesunken, die meisten Bilder haben weiterhin Restpunkte. Prüfvermerk (`check`) mit Restpunkten an jedem Bild.
- **Lesestrom:** verschachtelte Texteinheiten (Mt 6 mit dem Vaterunser 6,5–15 und dessen Teilen) werden bis zur kleinsten Einheit aufgelöst; Inhalte der Zwischenebene erscheinen beim Kapitel (`project_study.py`, Feld `merged`). Tests an den grösseren Umfang angepasst (3059 Verse in Mundart). `app/reading-stream/index.html` ist jetzt rund 69 MB (GitHub-Grenze 100 MB).
- **Zeichner** (`bilder_auto.py`, `bilder_anime.py`): Was eine Figur sagt, steht in einer Blase (Teile durch einen feinen Strich getrennt; vorher als «Blase an Blase» gelesen, dritte Aussage ging verloren); Nachthimmel, Denkblase, Figur auf einem Ort (`on`), auf dem Wasser gehen (`on_water`); Knien im Stil Anime deutlicher (stärker geneigt, gefaltete Hände); liegende Figuren ganz im Feld; freie Zeichen nicht mehr in tiefe Sprechblasen. Anime: feines Lid, freundlichere Brauen, lachende Augen bei Freude.

## v0.65 — 2026-10-17 — Bilder für alle übersetzten Stellen, zwei Blindrunden

- **Bilder auf allen Ebenen:** Für alle übersetzten Bücher (Matthäus, Markus, Lukas, Johannes, Philipper, Titus, 1–3 Johannes, Rut, Obadja, Jona) gibt es je Buch, Kapitel und Abschnitt ein Bild im Stil Symbol und im Stil Anime (358 Bildaufträge, 716 Bilder). Die Bilder setzt ein neuer Zeichner (`scripts/authoring/bilder_auto.py`) direkt aus dem Bildauftrag; Personen, Zeichen und Orte kommen aus dem Bildlexikon (jetzt 496 Einträge). Anleitung: [docs/BILDAUFTRAEGE-ANLEITUNG.md](archive/bilder-2026-12/docs/BILDAUFTRAEGE-ANLEITUNG.md).
- **Obere Ebenen ergänzt:** Erzeltern (Verheissung an Abraham), Landnahme, Königtum, Zerstörung und Rückkehr, Pfingsten mit Feuerzungen, der Weg nach Rom, die Briefe der Offenbarung an die Gemeinden; Propheten mit Linie vom Strahlenkranz.
- **Zwei KI-Blindrunden** (getrennte Instanzen, nur Bild und Legende): Runde 1 über alle Anime-Bilder und eine Stichprobe der Symbolbilder, danach 20 Bereiche nachgebessert; Runde 2 über je ein Paket pro Bereich und Stil. Behoben im Zeichner: freundlichere Gesichter (feines Lid, höhere Brauen), Handlungslinien über den Köpfen statt durchs Gesicht, verbundene Sprechblasen, Leserichtung (wer zuerst spricht, steht links), Gruppen als Menge, abgewandte Figuren mit Hinterkopf, Sitzen und Knien, Gebetshände, Speien am Fischmaul, Linien zu freien Zeichen. Legenden beschreiben jetzt, was das Zeichen zeigt.
- **Prüfvermerke** (`check`) für alle neuen Bilder mit Ergebnis und Restpunkten; nicht einzeln geprüfte Symbolbilder sind als solche gekennzeichnet.

## v0.64 — 2026-10-17 — Anime auf allen Ebenen, drei Prüfrunden

- **Anime für alle 18 Bilder:** Bibel, beide Testamente, alle zehn Buchgruppen, Johannes, Johannes 2 und seine drei Abschnitte. Gegenstände und Zeichen wie im Symbolstil, Personen mit Ausdruck (ruhig, ernst, nachdenklich, besorgt, staunend, froh – nie zornig oder drohend).
- **Drei KI-Blindrunden** (getrennte Instanzen, nur Bild und Legende), danach jeweils nachgebessert: Tränen auf den Wangen statt schwebend, Pfeile von Wegführung und Rückkehr in der richtigen Richtung, Mose trägt die Tafeln erst am Sinai, Propheten sprechen mit Gott in der Sprechblase, Paulus mit Brief (Brief als gefaltetes Blatt mit Siegel statt «E-Mail-Umschlag»), Jesus in Johannes 2,23–25 mit ruhigem, abgewandtem Blick statt geschlossener Augen (wirkte hochmütig), höherer Haaransatz bei Mose und König (wirkten grimmig), «ihr» in der Tempelantwort als Gruppe (auch im Symbolstil), Buchrolle beim Adler sichtbar.
- **Prüfvermerke** für alle Anime-Bilder und die geänderten Symbolbilder mit Restpunkten; inhaltliche Lücken der Bildaufträge in STATUS-UND-ROADMAP.
- Stil-Umschalter nun auch auf den Ebenen Bibel, Testament und Buchgruppe.

## v0.63 — 2026-10-17 — Stil-Umschalter beim Bild, Bildlexikon je Stil

- **Stil-Umschalter direkt beim Bild** («Symbol | Anime» neben «Legende und Hinweise») und in der Legende, nur wo es das Bild in mehreren Stilen gibt; die Einstellung im Menü bleibt.
- **Bildlexikon** im Menü: alle Figuren, Gegenstände und Zeichen, die ein Stil zeichnet, nach Art geordnet (Gott/Jesus/Geist, Personen, Rollen, Gruppen, Gegenstände, Orte, Handlungen, Zeichen), mit Umschalter zwischen den Stilen. Die Legende eines Bildes zeigt die Darstellungen seines Stils.
- **Anime nach zweiter Prüfrunde:** Geissel aus geflochtenen Stricken, erhoben über dem davonlaufenden Schaf statt über dem Händler (nach Johannes 2,15), Jesus in der Antwort ernst statt lächelnd, Diener giesst ein statt «zu werfen», Jesus blickt zu Maria. Geissel auch im Symbolstil neu.
- Neuer Test `scripts/test_reading_stream_bilder.cjs`.

## v0.62 — 2026-10-17 — Anime: ganzes Kapitel 2 der Abschnitte; nahtlose Sprechblasen

- **Anime** jetzt für alle drei Abschnitte von Johannes 2: Tempelreinigung (Jesus mit erhobener Geissel, umgestossener Tisch, Münzen, erschrockener Händler, Schaf, Tauben im Käfig; Frage nach einem Zeichen und Antwort Tempel mit Riss → drei Sonnen → Tempel) und Johannes 2,23–25 (Menschen mit leuchtenden Augen unter Sternen und Herzen, Abstand zu Jesus). Neue Figuren Händler und Menge.
- **Sprechblasen** in beiden Stilen als eine einzige Form mit eingebauter Spitze; kein weisses Abdeckrechteck mehr am Übergang (`scripts/authoring/_bubble.py`).

## v0.61 — 2026-10-17 — Bildstil «Anime» (Pilot)

- **Neuer Stil «Anime»** (Einstellungen → Bilder): comicartig ohne Text, damit für alle Sprachen lesbar. Personen mit Gesicht und Ausdruck (Sorge, Ruhe, Entschlossenheit, Staunen, Freude), Manga-Panels mit schrägen Rändern, Bewegungs- und Emotionszeichen; Sprechblasen nur mit Zeichen. Pilot: Hochzeit in Kana (Johannes 2,1–12), gezeichnet nach demselben Bildauftrag wie das Symbolbild. Wo es noch kein Anime-Bild gibt, erscheint das Symbolbild.
- **Lexikon:** Die Regel «ohne ausgeführtes Gesicht» gilt jetzt nur für den Symbolstil; in Stilen mit Gesichtern Züge und Hautton von Menschen der Levante im 1. Jahrhundert, keine Karikatur.
- Vorgemerkt in docs/BILDSPRACHE.md: Bildsprachen je Kultur und Sprache als eigene Stil-Schicht mit Zielkontext.
- Eigene Zeichnungen (CC0), KI-Entwurf, nicht fachlich geprüft; KI-Blindtest im Bild-Datensatz.

## v0.60 — 2026-10-17 — Menü geordnet, Bildlegende kompakt

- **Menü:** Das Hauptmenü enthält nur noch Suche, «Zuletzt gelesen», «Ausgearbeitete Stellen», «⚙ Einstellungen», «Quellen und Rechte» und «Über diese Fassung». Alle Einstellungen stehen in einem eigenen Blatt, gegliedert in **Darstellung** (Farben, Textgrösse, Sprache, Bilder, Verse fortlaufend), **Bibeltext** (Lesetext, Lesarten, Hintergrund, Urtext, Umschrift), **Urtext anhören** (Aussprache, Stimmen, Tempo, Proben) und **Vorlesen** (Stimme, Tempo, Gottesname, Probe); «Zurück zum Menü» oben.
- **Bildlegende:** Statt der doppelten Beschreibung («Vier Felder: …» und Liste) steht je Bildfeld eine kurze Bildhilfe mit Nummer wie im Bild, fettem Kurztitel, was man sieht und wofür die Zeichen stehen, die Stelle klein dahinter (neues Feld `captions_de` im Bildauftrag, Mundart als Lokalisierung). Die Hinweise beginnen nicht mehr mit einer Aufzählung der Felder. Bildbeschreibung (`alt_de`) bleibt für Screenreader.
- Mose: Merkmal ohne interne Kennung.

## v0.59 — 2026-10-17 — Logo auf dem Handy

- Das Herz im Logo erscheint auf Touch-Geräten beim Antippen nur kurz (900 ms) und kehrt dann zur Ursprungsform zurück; vorher blieb es nach dem ersten Tippen stehen. Am Desktop weiterhin beim Darüberfahren.

## v0.58 — 2026-10-17 — Sprechblasen, Seitenleiste

- Die Spitze einer Sprechblase geht jetzt von der Seite aus, die der sprechenden Figur zugewandt ist (unten, oben, links oder rechts), statt immer von unten; spricht Gott (Strahlenkranz), kommt sie seitlich. Blasen, die neben der Figur standen, stehen jetzt über ihr (Kana Feld 1, Tempelreinigung, Propheten, Gebet, Paulus). Keine langen, schräg verzogenen Spitzen mehr.
- **Seitenleiste** (breite Ansicht): Ab Kapitelebene steht oben der Schritt zum vorherigen und unten zum nächsten Elternteil (z. B. «↑ Lukas 24» … «↓ Apostelgeschichte 1»), so kommt man über Buch-, Kapitel- und Abschnittsgrenzen hinweg; der Titel oben (z. B. «Johannes») führt eine Ebene hinauf. Beim Weiterscrollen in ein anderes Buch passt sich die Leiste an. Neuer Test `scripts/test_reading_stream_sidebar.cjs`.

## v0.57 — 2026-10-14 — Bildsprache auf allen Ebenen, Gottessymbol

- **Bilder auf allen Ebenen über den Versen:** neu für die ganze Bibel, Altes und Neues Testament und alle zehn Buchgruppen (je ein bis vier Bildfelder nach der Zusammenfassung, mit einer typischen Bibelstelle je Feld). Gleiche Szenen sehen überall gleich aus (Schöpfung, Meerdurchzug, Sinai, Exil und Hoffnung, Verkündigung Jesu, Kreuz und leeres Grab, Pfingsten, Briefe, neue Schöpfung).
- **Gottessymbol:** goldener Strahlenkranz mit dem Gottesnamen יהוה (Entscheid Andi Neck), möglichst als Sprechender gezeigt (z. B. «Es werde Licht», die Weisung am Sinai). Die Hand aus der Wolke entfällt.
- **13 neue Lexikon-Einträge** (u. a. Gesetzestafeln, Meer, Schöpfung, Prophet, Leier, Hoffnung, Umkehr, Gericht, neue Schöpfung, Exil und Rückkehr, Ausbreitung, Brief, Gemeinde) und Darstellungen für Gott, Heiligen Geist, Mose, Paulus, König, Soldat, Kreuz, Grab, Jerusalem, Berg, Haus, Weg, Boot, Beten und Trauer. Mose trägt die Tafeln erst ab dem Sinai.
- **Blindtest** (zwei Runden) für alle neuen Bilder; nach den Befunden u. a. Taube im Sturzflug statt «Lilie», keine Sonne mehr beim leeren Grab, Tränen neben den Köpfen, Gott spricht am Sinai, Prophet den Menschen zugewandt. Ergebnisse und offene Punkte in den Bild-Datensätzen.
- Legende: Stellenangaben auch für ganze Kapitel und Bereiche über Kapitel («2. Mose 19–34»).

## v0.56 — 2026-10-14 — Bildlexikon, Bildaufträge, Blindtest

- **Bildlexikon** (142 Einträge, stilunabhängig): Personen, Rollen, Gruppen, Gegenstände, Orte, Handlungs- und Bedeutungszeichen mit Pflichtmerkmalen (Grundlage Text, Tradition oder Gestaltung), Verwechslungsregeln und Mundart. Dieselbe Figur sieht in jedem Bild und später in jedem Stil gleich aus.
- **Bildaufträge** je Stelle (stilunabhängig): Bildfelder, wer zu wem spricht (Sprechblasen mit Zeichen), Handlung je Feld; geprüft gegen den Text wie eine Zusammenfassung. Korrigiert: In Kana spricht Maria zu den **Dienern** ([[JHN.2.5]]).
- **Synchron mit dem Text:** Fingerabdrücke der Verse und Zusammenfassungen im Auftrag; der Validator meldet «Bildauftrag veraltet», wenn sich der Text ändert. Bestätigung nur nach erneuter Prüfung (`BIBLE_BRIEF_CONFIRM=1`).
- **Bilder neu gezeichnet** (Johannes, Johannes 2, 2,1–12, 2,13–22, 2,23–25): u. a. leerer Weinkrug mit Traubenzeichen und leerer Becher für «kein Wein mehr», Ohr für «hört auf ihn», Diener giessen Wasser ein, Speisemeister spricht zum Bräutigam, Stern über Jesus und glaubende Jünger; Tempel mit Riss → drei Sonnen → Tempel für «in drei Tagen»; Tauben im Käfig, Becher ohne Fuss, Kranz statt Krone, brauner Adler.
- **Blindtest auf Verständlichkeit** in zwei Runden (getrennte KI-Instanz, nur Bild und Legende); Ergebnis und offene Punkte im Bild-Datensatz und im Legendenblatt. Kein Test mit Menschen.
- **Legende** nach Lexikon: Figuren und Zeichen nach Art sortiert, Bildfelder mit Handlung, Prüfergebnis.
- **Umschalter Text/Bild** auf dem Handy als kleine Symbolknöpfe neben «Verstehen»/«Geschichte».
- **Schema v0.11:** neue Typen `figure` und `illustration_brief` (ohne Migration); Stil mit `renderings` statt eigener Figurenliste. Regeln in AGENTS.md (Lexikon, Bildauftrag, Blindtest, Synchronität) und [docs/BILDSPRACHE.md](archive/bilder-2026-12/docs/BILDSPRACHE.md).
- Offen: ein verständlicheres Gottessymbol (die Hand aus der Wolke wird ersetzt).

## v0.55 — 2026-10-14 — Bildsprache (Stil «Symbol»)

- **Bilder auf den Zoomstufen:** Zu Buch, Kapitel und Abschnitt kann es Bilder geben; auf breiten Bildschirmen (ab 760 px) stehen Text und Bild nebeneinander, auf dem Handy schaltet «Text | Bild» für alle Einträge um. «Legende und Hinweise» öffnet ein Blatt mit Bildbeschreibung, den gezeigten Figuren und dem Hinweis, was das Bild deutet. Im Menü: «Bilder» – Aus oder ein Stil; weitere Stile (z. B. Skizze, Anime) sind vorgesehen.
- **Stil «Symbol»** mit festen Figuren (Jesus mit Kreuznimbus, Maria in Blau, Jünger, Braut, Bräutigam, Gäste, Diener, Speisemeister, Händler, Zeichen) und wiederverwendeten Szenen; erste Bilder: Johannesevangelium (Adler, Licht, Buch), Kapitel 2 (drei Felder) und die Abschnitte 2,1–12, 2,13–22, 2,23–25. Eigene Zeichnungen (CC0), KI-Entwurf, nicht geprüft.
- **Schema v0.10:** neue Typen `illustration_style` und `illustration` (ohne Migration), Validator-Prüfungen, Werkzeug `scripts/authoring/bilder_symbol.py`.

## v0.54 — 2026-10-14 — Gottesname beim Vorlesen

- Beim Vorlesen wird JHWH als «Jahwe» gesprochen (Einstellung im Menü: «Jahwe» oder «Adonai»); der geschriebene Text bleibt JHWH. Hinweis im Menü zur jüdischen Tradition, den Namen nicht auszusprechen.

## v0.53 — 2026-10-14 — Anhören: anhalten, Aussprache auch für Hebräisch

- Alle Anhören-Knöpfe (Wörter, Proben) zeigen während der Wiedergabe das Pausenzeichen; ein erneuter Klick hält an. Läuft gerade das Vorlesen, wird es dabei angehalten. «Vorlesen probehören» als runder Knopf wie die übrigen (kein Zeilenumbruch mehr).
- Aussprache-Einstellung gilt jetzt für Griechisch und Hebräisch: «Heutig» (Gerätestimme Neugriechisch bzw. Neuhebräisch) oder «Schulaussprache» (Umschrift, deutsche Stimme); Aramäisch immer über die Umschrift. Stimmenwahl je Sprache (Griechisch, Hebräisch bzw. Stimme für die Umschrift); Proben für Griechisch, Hebräisch und Aramäisch.
- Hinweis zu besseren Stimmen um Mac und Chrome ergänzt.

## v0.52 — 2026-10-14 — Sprachprüfung aller Übersetzungen und Zusammenfassungen

- **Neue Regel** (AGENTS.md): Nach der inhaltlichen Prüfung folgt bei jeder Arbeit eine sprachliche Prüfung in allen Sprachen und Übersetzungsschichten; Bibeltext nur so weit geglättet, wie Treue zum Urtext, Zeitform, Satzart und Wortzuordnung erhalten bleiben. Autorenwerkzeuge übernehmen Datum und Grund einer Überarbeitung aus `BIBLE_REVISION_DATE`/`BIBLE_REVISION_REASON`.
- **Erster Durchgang** (KI, getrennt nach Büchern) über Bibeltext, Titel und Zusammenfassungen aller Zoomstufen in Hochdeutsch und Züridüütsch: Johannes, Markus, Rut, Obadja, Jona, Philipper, Titus, 1–3 Johannes, Vaterunser sowie Bibel, Testamente, Buchgruppen und alle Buchzusammenfassungen. Korrigiert u. a. altertümliche Wendungen («heisst ihn … tun», «allezeit»), Nominal- und Partizipialstil, Wortstellung, Kongruenz, Fälle, Zeichensetzung, unklare Bezüge, hochdeutsche Muster und Genitive in der Mundart, Mundart-Schreibung; vereinzelt Wiedergabe genauer gefasst (z. B. Ankündigung statt Bericht). Mehrere Hundert Stellen; frühere Fassungen im revision_log.
- Offen: Mundart-Schreibung zwischen Büchern und zwischen Text- und Studienwerkzeugen weiter uneinheitlich (z. B. sig/seg, det/dört, Erzäller/Erzäler) – Festlegung durch eine muttersprachliche Person nötig; Vorschläge für die gesperrten Vaterunser- und Mk-3-Datensätze stehen im Bericht der Sprachprüfung.

## v0.51 — 2026-10-14 — Johannes: Zusammenfassungen sprachlich korrigiert

- Kana (Kapitel 2 und Abschnitt 2,1–12): wie in 2,3–5 wiedergegeben («Sie haben keinen Wein mehr» – «seine Stunde sei noch nicht gekommen» – die Mutter sagt den Dienern, sie sollen tun, was er ihnen sagt), statt «heisst die Diener tun» und ohne deutendes «doch». Ebenso 4,16 und 5,8 ohne «heissen + Grundform». Mundart angeglichen; frühere Fassungen im revision_log.

## v0.50 — 2026-10-14 — Vorlesen natürlicher

- **Zusammenhängend lesen:** Verse bis zum nächsten Titel werden als ein Text übergeben und nur an echten Satzenden geteilt (nicht nach Abkürzungen, Zahlen, «:» oder «;»), damit die Satzmelodie über Versgrenzen läuft; überlange Sätze werden an «;», «:» bzw. Kommas geteilt. Anzeige und Markierung folgen dem Vers, in dem der gesprochene Abschnitt beginnt, und, wo die Stimme es meldet, Wort für Wort.
- **Vorlesestimme:** «Auto» wählt die vermutlich natürlichste deutsche Stimme des Geräts (Premium, Natural, Erweitert, Google vor Kompakt- und Effektstimmen); im Menü eigene Auswahl, Vorlesetempo (Ruhig, Normal, Zügig, getrennt vom Tempo für Ursprachwörter), Probehören und Hinweis, wo sich bessere Stimmen installieren lassen.
- Vorgemerkt: Vertonung mit neuronalen Cloud-Stimmen (siehe Status und Roadmap).

## v0.49 — 2026-10-14 — Vorlesen: Titel, Pausen, Startknopf als Pause

- Titel werden als eigener, etwas leiser und langsamer gesprochener Satz gelesen, mit kurzer Pause davor und danach; ohne Schlusspunkt, damit «Johannes 2» nicht als «Johannes zweiter» gelesen wird.
- Buchnummern als Ordnungszahl: «1. Johannes 3» → «Erster Johannes drei», «2. Mose» → «Zweites Buch Mose» (englisch «First John»); auch in Bibelstellen der Zusammenfassungen.
- Der Startknopf des gerade gelesenen Titels zeigt wie der Player das Pausenzeichen; ein Klick darauf hält an bzw. liest weiter.

## v0.48 — 2026-10-14 — Vorlesen

- **Vorlesemodus:** Neben jedem Titel (Einträge aller Zoomstufen, Kapitel- und Abschnittstitel im Bibeltext) startet ein kleiner Knopf das Vorlesen ab dieser Stelle. Gelesen wird ohne Unterbruch weiter durch dieselbe Ebene: Überschrift und Zusammenfassung bzw. Verse mit Kapitel- und Abschnittstiteln; Einträge ohne Text werden übersprungen, Bibelstellen-Marken als Buch, Kapitel und Vers gesprochen.
- **Player** unten, minimal: Anzeige des vorgelesenen Teils, zurück, Pause/weiter, vor, schliessen. Der vorgelesene Teil ist im Text hinterlegt und bleibt im Blick. Stimme des Geräts (Web Speech API, Sprechtempo aus den Einstellungen); Züridüütsch wird mit einer deutschen Stimme gelesen. Pause setzt am Satzanfang wieder ein, weil Anhalten/Fortsetzen nicht auf allen Geräten zuverlässig ist.
- Neue Prüfung `scripts/test_reading_stream_vorlesen.cjs` (Playwright, nachgebildete Sprachausgabe).

## v0.47 — 2026-10-14 — Logo mit Herz, «Zuletzt gelesen» eingeklappt

- Logo: Beim Darüberfahren, Fokussieren oder Antippen wechselt es zu einem Herz mit denselben oberen Bögen, demselben unteren Mittelpunkt und gleichem Aussenmass; das innere Kreuz bleibt mit 50 % Deckkraft auf denselben Achsen.
- Menü: «Zuletzt gelesen» ist wie die ausgearbeiteten Stellen eingeklappt (mit Anzahl).

## v0.46 — 2026-10-14 — Lesestrom ohne «Ausgearbeitet»-Hinweise

- Buch- und Kapiteleinträge zeigen keine Verweise «Ausgearbeitet: …» mehr; ausgearbeitete Abschnitte erscheinen ohnehin beim Vertiefen, die Liste bleibt im Menü.

## v0.45 — 2026-10-14 — Mundart: «Ältischti»

- Züridüütsch einheitlich «Ältischti» (Gemeindeälteste) und «ältischt…» (älteste), statt «Elteschti» bzw. «eltischt…», in Übersetzungen, Wortzuordnungen, Lokalisierungen und Autorenwerkzeugen (31 Datensätze, 15 Skripte); frühere Schreibung im revision_log vermerkt.

## v0.44 — 2026-10-14 — Johannesevangelium aus dem Urtext

- **Import Johannes:** SBLGNT mit MACULA-Annotation (15 625 Wörter; Schreibvarianten wie Μωσῆς/Μωϋσῆς im Importer ausdrücklich gelistet, ᾿ als Elisionszeichen), SBLGNT-Apparat (770 von 773 Einträgen zugeordnet), Bewertung «Übereinstimmung der Editionen», CNTR-Transkriptionen von 30 Handschriften und 5 Ausgaben, neu u. a. 𝔓66, 𝔓52, 𝔓90, 𝔓5, 𝔓6, 𝔓22, 𝔓28, 𝔓39, 𝔓95, 𝔓106–𝔓109, 𝔓119–𝔓122, 𝔓134, 029, 0162, 0258, 0323 (Metadaten nach gängiger Einordnung, nicht eigens geprüft); maschinelle Kollation aller 21 Kapitel; STEPBible TAGNT (Ausgaben je Wort); Luther 1912 und Elberfelder 1905 zum Vergleich.
- **Übersetzung** Hochdeutsch und Züridüütsch mit vollständiger Wortzuordnung für alle 879 Verse (5,4 ohne SBLGNT-Text, Wortlaut als Lesart bei 5,3), Entscheidungen mit einheitlichen Grundentscheiden (λόγος, ἐγώ εἰμι, δόξα, σημεῖον, μένω, «die Juden» als gekennzeichnete Deutungsentscheidung, παράκλητος, ἀγαπάω/φιλέω), Lesarten-Alternativen. 7,53–8,11 (Ehebrecherin) in ⟦ ⟧ übersetzt; die Einordnung als spätere Einfügung steht als verbreitetes Urteil mit dem Handschriftenbefund der erfassten Transkriptionen.
- **Studieninhalte** Kapitel 1–21: Befunde, Deutungen mit Gegenargumenten, Grundsätze, Anwendungen, Fragen, Beziehungen (auch zu Markus 14–16), Hintergrund zu Abschnitten, Kapitelzusammenfassungen, drei Studien; Kontext CTX-JHN-READERS-0095. Buchzusammenfassung neu gegen den Text gefasst.
- KI-Entwurf mit getrennter KI-Gegenlesung (Übersetzung Vers für Vers, Handschriftenangaben und Zählungen per Skript); keine fachliche oder muttersprachliche Prüfung. Ausserbiblische Quellen- und Literaturangaben der Studien sind nicht nachgeschlagen und als offene Prüfpunkte in STUDY-JHN-0001…0003 vermerkt.

## v0.43 — 2026-10-14 — Menü ohne «Zur ganzen Bibel»

- Menüeintrag «Zur ganzen Bibel» entfernt; dasselbe leistet ein Tippen auf das Logo oben links.

## v0.42 — 2026-10-14 — Zwei Urteile in Zusammenfassungen korrigiert

- **Markus 16:** Dass der kürzere und der längere Markusschluss spätere Ergänzungen sind, steht nicht mehr als Tatsache da, sondern als verbreitetes textkritisches Urteil, mit den Belegen (SBLGNT-Doppelklammern ⟦ ⟧; Sinaiticus 01 und Vaticanus 03 enden nach den CNTR-Transkriptionen mit Markus 16,8) und beim längeren Schluss mit der Gegenposition (Minderheit: ursprünglich; kirchlich weithin als kanonisch anerkannt). Betroffen: TU-MRK-016-001-020 (auch Titel), TU-MRK-016-001-008, TU-MRK-016-009-020 (Titel ohne «spätere Ergänzung»), SUM-CH-MRK-016.
- **Rut 1:** Noomi nennt sich nicht selbst «Mara», sondern bittet die Frauen, sie so zu nennen (Rut 1,20); TU-RUT-001-001-022.
- Hochdeutsch und Züridüütsch; frühere Fassungen im revision_log.

## v0.41 — 2026-10-14 — Zusammenfassungen geprüft, «Zuletzt gelesen»

- **Zusammenfassungen aller Zoomstufen** gegen die eigenen Übersetzungen bzw. den Bibeltext geprüft (KI-Durchgang): rund 150 Korrekturen in Abschnitten, Kapiteln, Büchern, Buchgruppen und Testamenten, z. B. Obadja 15–18 (Entronnene, Josef als Flamme), Rut 1,1–5 (Reihenfolge: Elimelech stirbt vor den Heiraten), Jona 3 (Gott führt das Unheil nicht aus), Markus 3,6 (sie beraten, statt beschliessen), Matthäus 6,14–15 (Bedingung der Vergebung). Die Mundart-Fassungen der Buch- und Gruppenzusammenfassungen waren eigenständige Texte und sind jetzt Übertragungen des Hochdeutschen. Frühere Fassungen im revision_log.
- **Regel** (AGENTS.md): Am Schluss jeder Arbeit alle Zusammenfassungen gegen den Text prüfen; Werkzeug `scripts/authoring/revise_summary.py` für Datensätze ohne laufendes Autorenwerkzeug.
- **Menü:** «Zuletzt gelesen» (Abschnitt- bzw. Kapitelebene, bis 12 Einträge, nur auf diesem Gerät im Browser-Speicher, mit «Verlauf löschen»); die Liste der ausgearbeiteten Stellen ist eingeklappt.

## v0.40 — 2026-10-14 — Jona, 1–3 Johannes und das ganze Markusevangelium aus dem Urtext

- **Jona** (48 Verse, Hebräisch): WLC mit Umrechnung der Verszählung (hebräisch 2,1–11 = KJV 1,17–2,10), Texte vom Toten Meer (MurXII, 4QXII a/f/g; nicht kommerzielle Schicht), Übersetzungen Hochdeutsch und Züridüütsch mit Wortzuordnung, Entscheidungen, Studieninhalte.
- **1–3 Johannes** (132 Verse, Griechisch): SBLGNT, 84 Variantenstellen, Handschriften 01, 02, 03, 04 sowie 𝔓9 und 0232 (CNTR), Übersetzungen mit Wortzuordnung, Entscheidungen, Lesarten-Alternativen (Comma Johanneum anhand der Daten erklärt), Studieninhalte. 3 Joh 1,15 der griechischen Zählung ist nach TVTMS an 1,14 angehängt; die Umrechnung griechisch → KJV (`versification.greek_verse_map`) gilt jetzt auch in den Importern für SBLGNT, CNTR und die Vergleichsbibeln.
- **Markus ganz** (zusätzlich zu 3,20–35): Übersetzungen Hochdeutsch und Züridüütsch mit Wortzuordnung für alle Kapitel, Entscheidungen und Lesarten-Alternativen; Markusschlüsse (kürzerer Schluss in 16,8, längerer 16,9–20) in ⟦ ⟧ und als spätere Ergänzungen erklärt; Verse ohne SBLGNT-Text (7,16; 9,44.46; 11,26; 15,28) ohne Übersetzung, ihr Wortlaut als Lesart. Maschinelle Kollation für alle Kapitel, neu mit 𝔓88, 𝔓137, 059, 0188, 0214, 0315. Studieninhalte für Kapitel 1–16. Luther 1912 und Elberfelder 1905 für Markus, Jona und 1–3 Johannes.
- Kollation: Lesarten mit «…», die sich im Grundtext nicht verankern lassen, werden übersprungen und vermerkt (`not_collated`); falsche Tags (immer TAG-MARK) in den Kollationen von Matthäus, Lukas, Philipper und Titus korrigiert.
- Alles KI-Entwurf mit getrennter KI-Gegenlesung (Übersetzung Vers für Vers, Zählungen per Skript, Quellenangaben teils per Websuche bestätigt); keine fachliche oder muttersprachliche Prüfung.

## v0.39 — 2026-10-14 — Wörterbuch, Ausgaben je Wort, Ketiv/Qere

- **Schemaänderung (explizit):** neue Typen `lexicon` (`data/lexica/`) und `tagged_text_alignment` (`data/tagged-alignments/`); Schema-Titel v0.9. Keine Migration nötig, bestehende Datensätze unverändert. Beschreibung in [docs/DATENMODELL.md](docs/DATENMODELL.md).
- **Wörterbuch im Wortblatt:** UBS Dictionary of the Greek New Testament (überarbeitetes Louw-Nida) und UBS Dictionary of Biblical Hebrew (aus SDBH), beide von UBS unter **CC BY-SA 4.0** veröffentlicht (Lizenztext im Repository geprüft) — anders als die SDBH-/MARBLE-Felder in MACULA, die «used with permission» bleiben und weiter ausgeschlossen sind. Dazu STEPBible TBESG/TBESH als Kurzglossen (CC BY 4.0); die TBESH-Bedeutungsspalte (Abridged BDB, © Online Bible) ist nicht übernommen. Nur Einträge für Wörter der importierten Bücher (Griechisch 3019 UBS-Einträge, Hebräisch 595). Im Wortblatt («Urtext und Details») «Wörterbuch» mit Bedeutungen, Bedeutungsfeld und Kennzeichen «hier» nach der Stellenliste des Wörterbuchs; Wörterbuchtext englisch.
- **Ausgaben je Wort (NT):** STEPBible TAGNT für Matthäus, Markus, Lukas, Philipper, Titus, 1–3 Johannes den SBLGNT-Wörtern zugeordnet (Markus 11 274 von 11 286 Wörtern; nicht zugeordnete gemeldet in `reports/stepbible-tagged-<BUCH>.json`). Im Versblatt Block «Wörter in den Textausgaben»: je Wort «fehlt in TR, Byz», «nur in …», andere Lesung der übrigen Ausgaben, Wörter anderer Ausgaben mit «+». Ausdrücklich Ausgabenbefund, nicht Handschriften.
- **Ketiv/Qere (AT):** aus STEPBible TAHOT die geschriebenen Formen für Rut (12, dazu 3,12 «geschrieben, nicht gelesen»), Obadja (1), Jona (0); im hebräischen Wortblatt «Geschrieben (Ketiv)» / «Gelesen (Qere)». Zusätzlich dStrong je Morphem für die Wörterbuch-Zuordnung.
- Importer `scripts/import_stepbible_tagged.py` und `scripts/import_lexica.py` (Commits und SHA-256 fest); Quellenkatalog nachgeführt (TAGNT, TAHOT, TBESG, TBESH, UBS-Wörterbücher verwendet; neu SRC-STEP-TBESG, SRC-UBS-DBH); Validator prüft Token-Verweise der Zuordnungen; Tests ergänzt. Erwartete Zahlen der Lesestrom-Tests an die neuen ausgearbeiteten Abschnitte (Markus ganz, Jona, 1–3 Joh) angepasst.

## v0.38 — 2026-10-13 — Texte vom Toten Meer (nicht kommerzielle Schicht)

- Erste Daten in `data-nc/`: biblische Rollen vom Toten Meer aus ETCBC dss (Abegg u. a., CC BY-NC 4.0) für Rut (2QRuth a/b, 4QRuth a/b) und Obadja (4QXII g, MurXII), je Vers mit Fragment und Zeile. Von den Herausgebern ergänzte Buchstaben stehen in eckigen Klammern; ganz ergänzte Wörter gelten nicht als Bezeugung.
- Maschineller Vergleich mit dem Westminster Leningrad Codex je Wort: gleich, nur Schreibweise (Lesehilfen ו/י, lange Endungen), teilweise erhalten, abweichend, zusätzlich. Gefunden u. a. 4QRuth a 1,1–2 «בשדה» statt «בשדי» und 1,2 «וישבו» statt «ויהיו». Nicht am Faksimile geprüft.
- Importer `scripts/import_dss.py` (alle AT-Bücher möglich; Verszählung über die WLC-Umrechnung). Lesestrom: im Versblatt («Urtext und Details») Block «Texte vom Toten Meer»; Daten in eigenen Paketen `n/<BUCH>`, abschaltbar mit `BIBLE_APP_NO_NC=1`.
- Quellenkatalog: ETCBC dss als verwendet (nur `data-nc/`); Validator-Tests prüfen jetzt auch mit `data-nc/`.
- Septuaginta (CATSS) wartet auf die unterschriebene Nutzungserklärung; die NTVMR-Schnittstelle ist aus dieser Umgebung gesperrt und braucht die Antwort des INTF (docs/ANFRAGEN.md).

## v0.37 — 2026-10-13 — Quellenkatalog, Quellenkarte, Anfragen

- **Quellenkatalog:** 66 Quellen als `source`-Datensätze mit `catalog` (Bereich, Schicht, Nutzungsrecht frei/BY-SA/nicht kommerziell/auf Anfrage/geschützt, Verwendung verwendet/zitiert/vorgesehen/nicht verwendet, Begründung). Die sechs bestehenden Quelldatensätze sind ergänzt, nicht ersetzt. Werkzeug `scripts/authoring/quellen_katalog.py`.
- **Immer aktuell:** Der Validator verlangt, dass jede Herkunftsadresse in Datensätzen im Katalog steht, verwendete Quellen auf vorhandene Dateien zeigen und keine nicht kommerzielle oder geschützte Quelle im freien Kern als verwendet gilt (mit Negativtests).
- **Quellenkarte** `app/quellenkarte/index.html`, erzeugt aus dem Katalog (`scripts/build_source_map.py`); im Lesestrom als Blatt «Quellen und Rechte» im Menü, mit Filtern und Begründung je Quelle.
- **Anfragen** [docs/ANFRAGEN.md](docs/ANFRAGEN.md): Rechteinhaber nach Nutzen geordnet, mit Kontakt, Prüfdatum und Entwürfen (DBG, INTF, CATSS, UBS, Crossway, Bildrechte); Abschnitt zur Rolle eines gemeinnützigen Vereins. «Erlaubnis» und «Anfrage» sind zu einer Klasse zusammengefasst.

## v0.36 — 2026-10-13 — Verszählung des Alten Testaments umgerechnet

- Umrechnung der hebräischen Verszählung (WLC) in die Navigationszählung (KJV) nach TVTMS (`scripts/versification.py`), eingebaut in den MACULA-Hebrew-Import. Für alle 39 Bücher geprüft (`scripts/check_versification_ot.py`): nach der Umrechnung stimmen alle Kapitel mit der Navigation überein; Neh 7,68 fehlt im hebräischen Text und bleibt leer. Damit kann jedes Buch des Alten Testaments importiert und übersetzt werden.
- Psalmüberschriften, die im Hebräischen eigene Verse sind, stehen vor Vers 1 und sind als Überschrift markiert; geteilte Verse (z. B. Jes 63,19/64,1) folgen TVTMS. Jeder umgerechnete Token behält die hebräische Stelle.
- Rut und Obadja bleiben unverändert (gleiche Zählung). Tests: `scripts/test_versification.py`.

## v0.35 — 2026-10-13 — Rut und Philipper aus dem Urtext

- **Grundsatz** (Entscheid Andi Neck): Der Lesetext geht immer vom Urtext aus; Luther 1912 und Elberfelder 1905 dienen nur dem Vergleich.
- **Rut** (85 Verse, Hebräisch): WLC mit MACULA-Hebrew-Annotation (2026 Morpheme); Arbeitsübersetzungen Hochdeutsch und Züridüütsch aus dem Hebräischen mit Wortzuordnung je Morphem, 66 Übersetzungsentscheidungen (u. a. חֶסֶד, גֹּאֵל, כָּנָף, «Füsse aufdecken», Ketiv/Qere in 4,5), Studieninhalte (14 Befunde, 8 Deutungen mit Gegenargumenten, 9 Hintergrundnotizen, Grundsätze, Anwendungen, Fragen, Beziehungen, Kapitelzusammenfassungen). Freie textkritische Daten (Qumran, LXX) fehlen weiterhin.
- **Philipper** (104 Verse, Griechisch): SBLGNT mit MACULA-Annotation (1626 Wörter), 45 Variantenstellen mit Gesichertheitsbewertung (2 versübergreifende Apparateinträge zu 1,16–17 nicht sicher zuordenbar, siehe `reports/`), Handschriften 01, 02, 03, 04, 𝔓46 und 𝔓15/16 sowie fünf Ausgabentexte (CNTR) mit maschineller Zuordnung. Übersetzungen Hochdeutsch und Züridüütsch mit Wortzuordnung, 52 Entscheidungen (u. a. Christushymnus 2,6–11, πίστις Χριστοῦ 3,9), 11 Lesarten-Alternativen, Studieninhalte.
- Beide Bücher von einem getrennten KI-Durchgang gegengelesen (Übersetzung Vers für Vers, Zählungen per Skript, Quellenangaben); Korrekturen eingearbeitet, z. B. «Moabiter, nicht Moabiterin» als Talmud (Jevamot 76b) statt Mischna, Wochenfest als Fest der Erstlinge, Mundart-Formen vereinheitlicht. Keine fachliche oder muttersprachliche Prüfung.
- Importer: MACULA-Hebrew-Import für alle Bücher des Alten Testaments vorbereitet; bricht ab, wenn die hebräische Verszählung von der Navigationszählung abweicht (Umrechnung noch offen). SBLGNT-Apparat für Philipper, CNTR mit 𝔓46 und 𝔓15/16, Vergleichsbibeln für Rut und Philipper.

## v0.34 — 2026-10-13 — Hintergrund damals für alle 66 Bücher

- 84 neue Hintergrundnotizen auf Buchebene (`scope: book`) für die 64 bisher fehlenden Bücher, für 20 Bücher mit einer zweiten Notiz (z. B. Genesis und altorientalische Fluterzählungen, Jesaja und die grosse Jesajarolle, Daniel und die Datierungsfrage, Markusschlüsse, Datierung der Offenbarung, Nord- oder Südgalatien). Je Notiz Entstehung, Zeit, Ort, Adressaten, die vertretenen Positionen (traditionell und historisch-kritisch, ohne Entscheid), «Nicht sicher», Belegstellen als Marken, ausserbiblische Quellen und Ursprachwörter; alle in Züridüütsch.
- Autorenwerkzeug `scripts/authoring/hintergrund_buecher.py` mit Datenmodulen je Buchgruppe in `scripts/authoring/buecher/`; prüft Pflichtfelder, Kontexte, Marken, unmarkierte Stellen und Umschriften.
- Entstehung: KI-Entwürfe (Claude), danach von einem getrennten KI-Durchgang auf Daten, Quellenangaben und Ausgewogenheit gegengelesen (11 Korrekturen, z. B. Esther/Nehemia in Qumran, Talmud zur Chronik, Sirach zu Jesaja, Luthers Jakobus-Vorrede, 𝔓52-Datierung). Die Gegenlesung konnte Webseiten teils nicht abrufen und stützt sich dann auf Kenntnis der Primärtexte. Keine fachliche Prüfung durch eine Person; Mundart nicht muttersprachlich geprüft.
- Browserprüfung: Hintergrund auf Buchebene in Mundart.

## v0.33 — 2026-10-13 — Titus und Obadja als Muster (Griechisch und Hebräisch)

- **Titus** (ganzer Brief, 46 Verse): SBLGNT-Text mit MACULA-Annotation (659 Wörter), 24 Variantenstellen mit Gesichertheitsbewertung, Handschriften 01, 02, 04 und 𝔓32 sowie fünf Ausgabentexte (CNTR) mit maschineller Zuordnung zu den Lesarten. Arbeitsübersetzungen Hochdeutsch und Züridüütsch aus dem Griechischen mit vollständiger Wortzuordnung, Übersetzungsentscheidungen und sieben Lesarten-Alternativen; Vergleich mit Luther 1912 und Elberfelder 1905.
- **Obadja** (21 Verse): erster hebräischer Text. Westminster Leningrad Codex mit MACULA-Hebrew-Annotation (435 Morpheme; Lemma, Morphologie, Glossen, LXX-Entsprechung); Wortlisten der SDBH («used with permission») bewusst nicht übernommen. Arbeitsübersetzungen Hochdeutsch und Züridüütsch aus dem Hebräischen mit Wortzuordnung auf Morphem-Ebene und Entscheidungen (`heb`); Gottesname als «JHWH» bzw. erklärt. Freie textkritische Daten zu Obadja fehlen; das ist in den Übersetzungsnotizen vermerkt.
- **Studieninhalte** je Buch: Kontext, Befunde, Deutungen mit Gegenargumenten, Grundsätze, Anwendungen, offene Fragen, Beziehungen, Hintergrund damals (auch auf Buchebene, `scope: book`) und Kapitelzusammenfassungen, alle auch in Züridüütsch (Lokalisierungen). KI-Entwurf; ein zweiter KI-Durchgang hat gegengelesen, die Korrekturen sind eingearbeitet. Keine fachliche oder muttersprachliche Prüfung.
- **Hebräisch im Lesestrom:** Text rechts nach links, Wort-für-Wort-Blatt (Morpheme zu Wörtern gruppiert, Glossen, LXX-Entsprechung), lesefreundliche Umschrift (`scripts/hebrew_translit.py`, gleiche Regeln im Browser) und Anhören; Quellenangaben WLC/MACULA Hebrew.
- **Werkzeuge:** `scripts/import_macula_hebrew_book.py`, `scripts/import_comparison_bibles.py` (Luther 1912 und Elberfelder 1905 je Buch, Quelle per SHA-256 fixiert); CNTR-Importer für Titus samt 𝔓32 und ohne Überschreiben bestehender Zeugen-Metadaten; Autorenwerkzeuge mit gemeinsamer Auszeichnung für Übersetzung und Wortzuordnung (`scripts/authoring/_lib.py`, `_study.py`, `titus_*.py`, `obadja_*.py`), die nur bei Änderung schreiben und die frühere Fassung im `revision_log` festhalten.
- Validator: hebräische Übersetzungsentscheidungen (Konsonantenabgleich mit dem Text), Hintergrund mit `scope: book`. Entscheidungsmarken im Text sind keine Knöpfe mehr, sondern umbrechende Textspannen (lange Entscheidungen zerrissen sonst die Zeile).

## v0.32 — 2026-10-13 — Hintergrund damals für Bibel, Testamente und Buchgruppen

- 17 neue Hintergrundnotizen für die oberen Ebenen: Bibel (Entstehung über rund tausend Jahre; wie der Kanon entstand), Altes Testament (Israel zwischen Grossmächten; Tanach und christliche Ordnung), Neues Testament (unter römischer Herrschaft; zuerst Briefe, dann Evangelien) und alle zehn Buchgruppen (u. a. Tora und Exodus mit ausserbiblischen Spuren, Geschichtsbücher, Psalmen und Weisheit, Propheten, Evangelien, Apostelgeschichte, Briefe, Offenbarung). Jede Notiz mit Einschätzung, «Nicht sicher», Belegstellen, ausserbiblischen Quellen und Ursprachwörtern; alle in Züridüütsch. KI-Entwurf, fachlich ungeprüft.
- Datenmodell: `background_note` mit `scope` (`bible`, `testament`, `book_group`, `book`) und `testament`/`group`; vier historische Kontexte (`CTX-HIST-*`). Autorenwerkzeug `scripts/authoring/hintergrund_uebersicht.py`.
- Lesestrom: Knopf «Geschichte» bei Bibel, Testament und Buchgruppe öffnet den Hintergrund; geladen als eigenes Paket `b/_overview` (Mundart in `l/gsw/common`).

## v0.31 — 2026-10-13 — Für die ganze Bibel und viele Sprachen aufgeräumt

- **Pakete:** Der Lesestrom besteht aus einem Kern und nachladbaren, gzip-komprimierten Paketen je Buch (`b/<BUCH>`: Griechisch, Varianten, Deutungen, Hintergrund, Querverweise) und je Sprache und Buch (`l/<Sprache>/<BUCH>`, `l/<Sprache>/common`). Die App lädt sie erst bei Bedarf (Navigation, Weiterlesen, Sprachwechsel). Veröffentlicht wird `build/reading-stream/` (Kern 145 KB, Pakete zusammen 82 KB); `app/reading-stream/index.html` bleibt als Einzeldatei mit allen Paketen (offline, Tests). Für Hosts, die keine Binärdateien ausliefern (z. B. das Claude-Artefakt), gibt es dieselben Pakete als gzip in Base64 (`build/reading-stream-txt/`, `.gz.txt`).
- **Bibelstellen im Fliesstext** als sprachneutrale Marken `[[MAT.6.34]]` statt «Mt 6,34» (186 Marken); die App zeigt sie je Sprache an und verlinkt sie. Werkzeug `scripts/prose_refs.py`; der Validator prüft Marken und meldet unmarkierte Stellen.
- **Titel und Zusammenfassungen** der Texteinheiten in weiteren Sprachen sind Lokalisierungen (wie alle anderen Übersetzungen von Erklärtexten).
- **Neutrale Feldnamen** in Übersetzungsschichten (`from_text`, `to_text`, `note`, `readings`, `origin`, `more_literal`, `other_options`); `_de` nur noch für hochdeutsche Originale und Dokumentation.
- **Vorrang** ohne Heuristik: Arbeitsübersetzungen derselben Sprache dürfen sich nicht überschneiden (Validator); ausgearbeitete Abschnitte werden aus den Daten ermittelt statt von Hand gelistet.
- **Versifikation:** Zuordnungsdaten zwischen hebräischer, lateinischer, griechischer und englischer Zählung aus TVTMS (STEPBible, CC BY 4.0, 22 874 Zeilen, `data/versification/`). Der Validator prüft alle Stellen gegen die Verszahlen der Navigation (KJV) und meldet Abweichungen als WARN (derzeit 5 Querverweise auf 3 Joh 1,15). Die Umrechnung selbst folgt mit dem ersten Text in anderer Zählung.
- Migration `scripts/migrations/v0_31.py`, Protokoll `provenance/migrations/2026-10-13-v0.31.json` (531 Änderungen); Lokalisierungen mit nachgeführtem Fingerabdruck. Historische Autorenwerkzeuge in `scripts/authoring/` sind gegen erneutes Ausführen gesperrt.
- «Zeit des …» im Hintergrund nennt den Evangelisten des jeweiligen Buchs (vorher immer Markus).
- Prüfungen: Validator-Negativtests für Marken und Überschneidungen; Browserprüfung der aufgeteilten Fassung (`scripts/test_reading_stream_split.cjs`).

## v0.30 — 2026-10-13 — Vergleichsübersetzungen je Sprache

- Vergleichsübersetzungen (`historical_comparison`) sind sprachgebunden. Welche Sprachen eine Übersetzungsschicht zum Vergleich zeigt, legt ihr Zielkontext fest (`comparison_languages` im `context`-Datensatz, Reihenfolge = Anzeige); ohne Angabe nur die eigene Sprache.
- `CTX-CH-ZH-GSW-2026`: `["gsw", "de"]` (redaktionelle Annahme: Mundart-Lesende kennen die Bibel meist auf Hochdeutsch). Für Züridüütsch ist noch keine Vergleichsfassung erfasst; das Versblatt sagt das ausdrücklich und zeigt danach Luther 1912 und Elberfelder 1905 unter «Hochdeutsch».
- Projektion: Vergleichseinträge tragen `lang`, Schichten `compare_languages`.
- `node_modules/` in `.gitignore`.

## v0.29 — 2026-10-13 — Alle Inhalte in Mundart, Lokalisierungen, Weiterlesen beim Scrollen

- Neuer Datensatztyp `localization` (`data/localizations/<BCP-47>/<ID>.json`): übersetzt einzelne Felder eines Originaldatensatzes (`localizes`, `fields` mit den Feldnamen des Originals, bei `terms` die Bedeutungen in Reihenfolge). `source_fingerprint` hält je Feld fest, von welchem Stand des Originals übersetzt wurde. Originale tragen keine Übersetzungen; neue Sprachen und neue Deutungen ändern einander nicht.
- Veraltete Felder (Original seit der Übersetzung geändert) meldet `scripts/validate.py` als WARN; die Projektion liefert sie nicht aus, die App zeigt dann das Original. Gemeinsamer Lader `scripts/localizations.py`.
- Züridüütsch für alle Studieninhalte der drei ausgearbeiteten Abschnitte: 11 Befunde, 10 Deutungen (inkl. Gegenargumente und Wortbedeutungen), 2 Grundsätze, 2 Anwendungen, 3 offene Fragen, 25 Hintergrundnotizen, 85 Zusammenfassungen (Bibel, Testamente, 10 Gruppen, 66 Bücher, 6 Kapitel) – 138 Lokalisierungen. Wortbedeutungen und mögliche Entstehung der Lesarten in den gsw-Übersetzungsschichten. Autorenwerkzeug `scripts/authoring/zueridueuetsch_inhalte.py`. KI-Entwurf, muttersprachlich noch nicht geprüft.
- Lesestrom: Studienblatt, Hintergrund, Wort-Blatt, Quellen-Blatt und Zusammenfassungen aller Ebenen folgen dem gewählten Lesetext. Noch Hochdeutsch: Bedienung, Buch- und Gruppennamen, Handschriften- und Ausgabenbeschreibungen.
- Weiterlesen ohne Knopf: nachgeladen wird, sobald «Weiterlesen» in die Nähe des sichtbaren Bereichs kommt (auch wenn der Inhalt kürzer als der Bildschirm ist) sowie beim Ziehen über Anfang oder Ende hinaus (Mausrad, Wischen). Der Knopf bleibt für Tastatur und Vorlesehilfen.
- Prüfungen: Validator-Negativtests für Lokalisierungen (falsches Feld, falsche Listenlänge, veraltet); Bedienungsprüfung für Mundart-Inhalte.

## v0.28 — 2026-10-13 — Abschnittstitel und -zusammenfassungen in Mundart

- Texteinheiten tragen Titel und Zusammenfassung je Sprache (`title_by_language`, `summary_by_language`, Schlüssel BCP-47); hochdeutsche Felder bleiben Standard. Für die neun ausgearbeiteten Einheiten liegt Züridüütsch vor («S Vatterunser», «Nöd zum Schiin und nöd mit vil Wort», «De Striit um de Beelzebul» …).
- Lesestrom zeigt Titel und Zusammenfassungen der gewählten Lesetext-Schicht: im Strom, am Abschnittskopf, in Blättern, Navigator, Pfad und Seitenleiste.
- Noch Hochdeutsch: Zusammenfassungen der oberen Ebenen (Bibel, Testamente, Gruppen, Bücher, Kapitel), Hintergrund, Deutungen und die Bedienung.

## v0.27 — 2026-10-13 — Züridüütsch als zweite Übersetzungsschicht

- Vorgabe: aus den Urtexten und den erarbeiteten Artefakten in beliebige Sprachen und Kulturen übersetzen; zuerst Züridüütsch neben Hochdeutsch.
- Datenmodell: Übersetzungsschichten je Sprache (`language` BCP-47, `target_context`, `orthography_de`, `register_de`, `control_translation`, `review_de`), Wortzuordnung mit `target_language`. Neuer Kontext `CTX-CH-ZH-GSW-2026`.
- Züridüütsch (Dieth-Schreibung, aus dem SBLGNT) für Mt 6,5–15, Lk 11,1–4 und Mk 3,20–35: 31 Verse, 15 Lesarten-Alternativen, 36 markierte Übersetzungsentscheidungen, vollständige Wortzuordnung für Mt 6,9–13 und Lk 11,2–4. Autorenwerkzeug `scripts/authoring/zueridueuetsch.py`. KI-Entwurf; Prüfung der Mundart durch eine muttersprachliche Person vorgesehen (Andi Neck), noch nicht erfolgt.
- Lesestrom: Menü «Lesetext» (Hochdeutsch | Züridüütsch); Lesarten im Text, Entscheidungs-Markierungen und Versblatt folgen der gewählten Schicht; fehlt ein Vers in einer Schicht, erscheint Hochdeutsch mit Hinweis.
- Datenbestand: 3441 Datensätze.

## v0.26 — 2026-10-13 — Titel in der Kopfzeile

- Der Titel-Knopf in der Kopfzeile hatte innen keinen Abstand (die allgemeine Knopf-Regel setzte ihn auf null); der Titel hat jetzt innen Abstand und bleibt über die volle Breite antippbar.

## v0.25 — 2026-10-13 — Seitenleiste auf breiten Bildschirmen

- Die Seitenleiste (ab 900 px Breite) hatte keinen Innenabstand und eine eigene Formensprache. Jetzt: Überschrift der Ebene, Einträge mit Abstand, Hover-Fläche, aktuelle Position gefüllt, Punkt für ausgearbeitete Einträge; der aktuelle Eintrag wird beim Öffnen in Sicht gerollt.

## v0.24 — 2026-10-13 — Einheitliche Formensprache

- Eine Rundung für alles Antippbare und alle Kästen (`--r: 6px`): Segmentleisten, Chips, Raster im Navigator, Pfad, Schliessen, Symbolknöpfe, Versnummern, Lesarten-Karten, Zeugen-Kästen, Suchfeld, «Zurück zu …». Keine Pillen und Kreise mehr; einzige Ausnahme ist der Ein/Aus-Schalter, der als Toggle seine gewohnte Form behält.
- Einstellungen: Beschriftung links, Auswahl rechts; bricht die Auswahl um, steht sie rechtsbündig unter der Beschriftung («Aussprache», «Tempo»). Stimmen werden als einzelne Chips statt als umbrechende Segmentleiste gezeigt.
- Leichter Hover-Hintergrund auf Kopf- und Fussleisten-Knöpfen.

## v0.23 — 2026-10-13 — Navigator, Querverweise, verlinkte Stellen

- Neuer Navigator (Tippen auf die Titelzeile): «Du bist hier» als antippbarer Pfad, dann Altes/Neues Testament → Buchgruppe → Buch → Kapitel → Vers als Raster; ausgearbeitete Bücher, Kapitel und Verse sind mit einem Punkt markiert, ausgearbeitete Abschnitte des Kapitels direkt wählbar; «öffnen» führt auf Buch- oder Kapitelebene. Ersetzt die alte Inhaltsliste.
- Querverweise: 344 799 Verweise von OpenBible.info (CC BY) importiert (`data/crossrefs/`, Typ `crossref_set`). Im Versblatt erscheinen die zehn bestbewerteten als antippbare Stellen.
- Bibelstellen in Erklärtexten, Vergleichslisten und «Ähnliche Stellen» sind antippbar (auch Listen wie «Jes 63,16; 64,7» und Kapitelbezüge wie «(6,14–15)»). Nach einem Sprung erscheint «Zurück zu …».
- «Verse fortlaufend» ist jetzt Standard (gespeicherte Einstellung wird einmalig umgestellt). Verse ohne Text erscheinen im Fliesstext nur als Nummer mit «…» und einem Hinweis am Anfang.
- Bekannte Grenze: Sprungziele ausserhalb der ausgearbeiteten Stellen zeigen noch keinen Text. Vorschlag: eine gemeinfreie deutsche Übersetzung (z. B. Luther 1912) als Lesetext-Ersatz einbetten, bis eigene Übersetzungen vorliegen.

## v0.22 — 2026-10-13 — Schliessen-Knopf, Verse fortlaufend

- «Schliessen» (bzw. «Fertig» im Menü) mit Symbol, runder Fläche und Hover-Effekt; beim Öffnen eines Blatts erscheint kein Fokusrahmen mehr um den Knopf (der Fokus liegt auf dem Blatt).
- Neue Option «Verse fortlaufend»: Verse als Fliesstext hintereinander statt je auf einer eigenen Zeile; Lesarten- und Hintergrund-Hinweise fliessen mit. Standard aus.
- Schriften der Symbolknöpfe und Hinweise unabhängig von der Umgebung festgelegt.

## v0.21 — 2026-10-13 — Einheitliche Symbole in den Blättern

- Versblatt, Verstehen-Blatt und Hintergrund-Blatt enden jetzt mit «Abschnitt: …» und denselben Symbolen «Verstehen» und «Geschichte» wie beim Abschnittstitel, statt der alten Textlinks.
- Quellenangabe: MorphGNT ausdrücklich auf Mk 3,22–30 bezogen.

## v0.20 — 2026-10-13 — Ruhigerer Lesefluss, Wort-Info

- Unterstrichene Stellen (Tradition, Deutung) sind antippbar und öffnen ein Wort-Blatt: griechischer Wortlaut mit Umschrift und Anhören, Grundform, zugehörige Deutungen, wörtlichere Fassung, weitere Möglichkeiten, Begründung und die Wiedergabe in Luther 1912 und Elberfelder 1905. Dafür führen die Übersetzungsentscheidungen jetzt den griechischen Wortlaut (`grc`, vom Validator gegen den Vers geprüft); fünf Deutungen haben Fachwörter (`terms`) erhalten.
- Das «+» am Versende entfällt: Hat ein Vers Details, ist seine Versnummer umrandet und antippbar.
- «Diesen Abschnitt verstehen» und «Hintergrund damals» stehen nicht mehr unter dem Abschnitt, sondern als Symbole «Verstehen» und «Geschichte» beim Abschnittstitel.
- Hinweise «Damals» im Text sind kompakter (ein Symbol, Themen nebeneinander).
- Aramäisch wird zuverlässig über die Umschrift mit einer deutschen Stimme vorgelesen; Hebräisch ohne Vokalzeichen an die hebräische Stimme, sonst ebenfalls über die Umschrift.

## v0.19 — 2026-10-13 — Ursprungswörter zum Anhören

- Wunsch: Wo eine Erklärung sich auf ein griechisches, hebräisches oder aramäisches Wort bezieht, das Wort klein mit Aussprache und Anhören-Knopf zeigen.
- Neues Feld `terms` (Sprache, Originalschrift, Umschrift, Bedeutung) für 15 Hintergrundnotizen und eine Deutung, z. B. ὑποκριτής «Schauspieler, Heuchler», aram. אַבָּא abba, hebr. מָחָר machar. Validator prüft die Felder; Regel in AGENTS.md ergänzt.
- Griechische Einschübe in Erklärtexten erhalten automatisch Umschrift und Anhören-Knopf; ohne Urtext-Modus erscheint nur die Umschrift (statt wie bisher ausgeblendet zu werden).
- Hebräisch/Aramäisch wird mit einer hebräischen Gerätestimme gesprochen; fehlt sie, liest eine deutsche Stimme die Umschrift.

## v0.18 — 2026-10-13 — Übersetzungsentscheidungen sichtbar

- Frage: Wie stark beeinflussen bestehende Übersetzungen unsere Übersetzung? Antwort im Datenmodell: Übersetzungsentscheidungen (`decisions`) für Mt 6,9–13 und Lk 11,2–4, je als wörtlich, sprachlich angepasst, Deutungsentscheidung oder der vertrauten Wiedergabe folgend, mit wörtlicherer Fassung, weiteren Möglichkeiten und Begründung. Ausdrücklich vermerkt: «führe uns durch die Versuchung» gibt den Wortlaut nicht wieder (εἰς «hinein», μή verneint).
- Vergleich mit gemeinfreien älteren Übersetzungen: Lutherbibel 1912 und Elberfelder 1905, nur für die Vaterunser-Verse.
- Lesestrom: Versblatt mit «Wie ist übersetzt?» und «Ältere deutsche Übersetzungen»; im Urtext-Modus sind Stellen, die einer Tradition folgen (gepunktet) oder eine Deutung wählen (gestrichelt), im Text unterstrichen.
- Validator prüft Art und Zieltext der Entscheidungen; neuer Negativtest.

## v0.17 — 2026-10-13 — Umschrift, Anhören, neue Voreinstellungen

- Griechische Wörter zusätzlich in lateinischer Umschrift (nach dem Muster des SBL-Handbuchs, betonte Silbe markiert, z. B. πονηροῦ → ponēroú), abschaltbar im Menü.
- Anhören-Knopf bei griechischen Wörtern, Lesarten, Handschriftentexten und ganzen Versen (Stimmen des Geräts über die Web-Speech-Schnittstelle). Einstellungen: Aussprache Neugriechisch oder Schulaussprache (Umschrift, gelesen von einer deutschen Stimme), Stimmenauswahl, Tempo, Probe. Beides nähert die Aussprache des 1. Jahrhunderts nur an; ohne installierte Stimme erscheint ein Hinweis.
- Hebräisch: Sprachausgabe ist vorbereitet (he-IL); Umschrift folgt mit den ersten hebräischen Texten.
- Voreinstellung: «Andere Lesarten im Text», «Hintergrund im Text» und «Urtext und Details» sind jetzt eingeschaltet (gespeicherte ältere Einstellungen werden einmalig darauf umgestellt).
- Umschalten im Menü lässt die Leseposition stehen (der oberste sichtbare Eintrag bleibt an seiner Stelle; das Menü behält seine Scrollposition).

## v0.16 — 2026-10-12 — Das Vaterunser

- Wunsch: das Vaterunser komplett bearbeiten.
- Text: Matthäus und Lukas vollständig importiert (SBLGNT mit MACULA-Annotation; Apparat Mt 820/827, Lk 1133/1142 Stellen zugeordnet, Rest protokolliert; Gesichertheitsbewertung). Importer: Gross/Klein-Abweichung SBLGNT/MACULA wird wie eine Akzentabweichung protokolliert; Apparatüberschrift «Matthew» erkannt.
- Textzeugen: CNTR-Transkriptionen für Matthäus und Lukas, dazu 𝔓45, 𝔓75 und sieben Amulette bzw. Einzeltexte mit dem Vaterunser (3.–6. Jh.; Metadaten nach papyri.info/DCLP). Zuordnung zu den Lesarten für Mt 6,5–15 und Lk 11,1–4 (Abgleich mit dem SBLGNT-Apparat jeweils 18/18 bzw. 6/6).
- Studie Vaterunser (`STUDY-LP-0001`, KI-Entwürfe, ungeprüft): Texteinheiten Mt 6,5–15 (drei Teile) und Lk 11,1–4; deutsche Arbeitsübersetzung mit neun Alternativen (u. a. Lobpreis am Schluss, «vergeben haben/vergeben», kurze und lange Lukasfassung), je mit Wortbedeutungen und Entstehungserklärungen; vollständige Wortzuordnung Mt 6,9–13 und Lk 11,2–4; 6 Befunde, 7 Deutungen mit Gegenargumenten (u. a. drei Deutungen von ἐπιούσιος, Versuchung, «der Böse/das Böse», Vergebung), Grundsatz, Anwendung, 2 offene Fragen, 7 Beziehungen, 12 Hintergrundnotizen, 2 Kapitelzusammenfassungen. Autorenwerkzeug `scripts/authoring/vaterunser.py`.
- Lesestrom: trägt jetzt mehrere ausgearbeitete Stellen (neue Projektion `scripts/project_study.py`, Schlüssel nach Bibelstelle); Menü listet die ausgearbeiteten Stellen; Studienblatt zeigt Anwendung, Fragen und Beziehungen je Abschnitt; Textzeugen-Blatt mit Papyri und Amuletten.
- Tests erweitert (Vaterunser in Struktur- und Bedienungstest). Abschnittsebene hat jetzt 6705 statt 6704 Einträge, weil Mt 6 nach echten Einheiten gegliedert ist.

## v0.15 — 2026-10-12 — Lesarten bis zur Quelle

- Rückmeldung: Bei anderen Lesarten bis zur Quelle eintauchen können, auch übersetzt.
- Handschriften: Transkriptionen der sechs ältesten Handschriften des Markusevangeliums (01 א, 02 A, 03 B, 04 C, 05 D, 032 W) und fünf Ausgabentexte (WH, RP, Stephanus, KJTR, SR) aus dem Center for New Testament Restoration importiert (CC BY-SA 4.0, Commit fixiert, SHA-256). Neue Typen `witness`, `witness_transcription`, `witness_reading_set`; neue Ausgaben ED-ST, ED-KJTR, ED-SR; Kurzbeschreibungen (`about_de`) für alle Ausgaben.
- Maschinelle Zuordnung Handschrift → Lesart für die 28 Variantenstellen in Mk 3,20–35 (`scripts/collate_witnesses.py`, `METHOD-AUTO-COLLATION-V1`), Erstschrift und Korrektur getrennt. Selbstprüfung gegen den SBLGNT-Apparat: 50/52.
- Befund: Ephraemi (C) liest in 3,29 laut CNTR ἁμαρτίας, nicht κρίσεως wie in der Arbeitsnotiz `VAR-MRK-003-029-001`; die Arbeitsnotiz bleibt erhalten, die Abweichung wird angezeigt. In 3,20 widersprechen sich SBLGNT-Apparat und CNTR-Text bei Robinson-Pierpont.
- Übersetzungs-Alternativen um Wortbedeutungen der Lesarten und mögliche Entstehungserklärungen ergänzt (Revision protokolliert).
- Lesestrom: Blatt «Bis zur Quelle» je Lesart. Validator prüft die neuen Typen; DOM-Test erweitert.

## v0.14 — 2026-10-12 — Hintergrund damals

- Rückmeldung: Auf Versebene passt der Lesestrom, es fehlt der Hintergrund damals.
- Neuer Datentyp `background_note` (`data/background/`): 13 Notizen zu Mk 3,20–35 über Zeit, Ort, Kultur und Religion, je mit Kontext, Sicherheitsgrad, Unsicherheiten, Vergleichsstellen und ausserbiblischen Fundstellen (nur zitiert). Neuer Kontext `CTX-MARK-READERS-0070` (erste Leserschaft des Markus), neuer Tag `TAG-HISTORICAL-BACKGROUND`. KI-Entwürfe, fachlich ungeprüft.
- Lesestrom: «Damals» im Versblatt, «Hintergrund damals» je Abschnitt, optional kurze Hinweise im Text (Menü).
- Validator prüft Pflichtfelder und Kontextverweis der Hintergrundnotizen; zwei neue Negativtests; DOM-Test erweitert. 1131 Datensätze.

## v0.13 — 2026-10-12 — Lesestrom als Hauptrichtung, zugänglicher und ungestörter

- Vorgabe: Bibelstudium zugänglich für Personen ohne Griechisch und Hebräisch; ungestört lesen und «abtauchen in die Tiefe»; Hintergrund nur auf Wunsch ([VISION.md](docs/VISION.md)).
- Lesestrom neu aufgebaut (`app/reading-stream/template.html`): Vollbild ohne Geräterahmen, Leisten blenden beim Lesen aus, Verse fliessen als Text, keine technischen Zähler, ein Vertiefen-Link je Eintrag, deutsche Stellenangaben (3,20), Farben nach System, Einstellungen lokal gespeichert.
- Lesarten, Studieninhalte und Quellen als Blätter über dem Text; «+» nur an Versen mit abweichenden Lesarten. Urtext, Wort für Wort, Editionenvergleich und IDs nur im Modus «Urtext und Details»; optional «Andere Lesarten im Text zeigen». Griechische Einschübe in Erklärungen werden ohne diesen Modus ausgeblendet oder umschrieben (nur Darstellung).
- Neue Datentypen im freien Kern: `navigation_structure` (`data/navigation/NAV-PROT66-KJV.json`, Testkonfiguration) und `summary` (`data/summaries/`, 83 Entwürfe). Bisher lagen sie in der Vorlage; die Inhalte sind unverändert übernommen. Schema und Validator ergänzt (1116 Datensätze, PASS).
- `scripts/build_reading_stream.py` bettet Navigation, Zusammenfassungen und Markus-Projektion ein; DOM-Test an die neue Bedienung angepasst.
- Studienprototyp `app/prototype/` als abgelöst gekennzeichnet; `build_prototype.py` bleibt als Datenprojektion.
- Prüfungen: Validator, Validator-Negativtests, Struktur- und DOM-Test; Ansicht in Chromium in Handybreite, hell und dunkel. Keine Prüfung auf echten Geräten, keine fachliche Prüfung.

## v0.12 — 2026-10-11 — Markus im Lesestrom

- Pilotstudie Mk 3,20–35 im neuen Lesestrom: drei kanonische Abschnitte, 16 Arbeitsübersetzungen, sechs Alternativen, 249 Wörter und 28 Variantenstellen.
- Aufklappbare Wortdetails, Quellenvergleich und getrennte Studienebenen mit Gegenargumenten, Prüfstatus, Bewertungsgrenzen und Attribution. Direkteinstieg im Menü und bei Markus.
- Reproduzierbarer Build aus bestehender Datenprojektion; kanonische Daten unverändert. Struktur-, Daten- und DOM-Interaktionstests erfolgreich; visuelle Geräteprüfung ausstehend.

## v0.11 — 2026-10-11 — Fortlaufender Lesetiefe-Prototyp

- Separater, eigenständig lauffähiger Entwurf `app/reading-stream/index.html`: auf jeder Ebene scrollend lesen, an interessanten Einträgen vertiefen und zur Leseposition zurückkehren.
- Vollständiges 66-Bücher-Mengengerüst mit 1’189 Kapiteln, 6’704 ausdrücklich technischen Testblöcken und 31’102 Verspositionen; 66 deutsche KI-Buchzusammenfassungen als ungeprüfter Entwurf.
- Mobile-/Tablet-Ansichten, neutrales Hell/Dunkel, Stellensuche, DE/EN-Oberfläche, Textgrösse und eigene Auswahlfelder. Kompaktes SVG-Logo mit gedrehtem B und zwei Quadraten.
- Datenquelle und Grenzen dokumentiert; numerische Kapitel-/Versstruktur unabhängig aus eBible-USFM nachgezählt. Keine neuen kanonischen Text- oder Studiendaten, bestehender Markus-Prototyp unverändert.
- Strukturprüfung mit Node.js ohne Zusatzpakete; DOM-Prüfungen im Arbeitslauf. Visuelle Prüfung auf echten Geräten steht aus.

## v0.10 — 2026-10-09 — Prototyp für allgemeine Leser

- Prototyp nach Rückmeldung neu gestaltet: einfacher und allgemeiner, schlicht, hell/dunkel, mit gezeichnetem Überblicksbild. Drei Wege (Überblick, Lesen, Vertiefen) über eine untere Leiste; Studienpfad; Einstellungen für Lesarten, Urtext-Modus, Schriftgrösse und Farben.
- Abweichende Lesarten: nur Stellen, die die deutsche Übersetzung verändern (6 in Mk 3,20–35), auf Wunsch eingeblendet; Erklärung in einfacher Sprache mit Bezeugung («Steht in 4 von 5 wichtigen Textausgaben»), ohne Entscheidung über richtig/falsch.
- Urtext, Wort für Wort, Grammatik und alle 28 Apparatstellen nur im Modus «Urtext und Details».
- Neue Daten (KI-Entwurf): `alternatives` in den Übersetzungen (deutsche Wiedergabe abweichender Lesarten mit Wirkung «bedeutsam»/«gering»), `summary_de` für die Texteinheiten 3,20–35. Validator prüft, dass jede Alternative auf eine vorhandene Lesart zeigt und ihr Ausgangstext in der Übersetzung vorkommt.

## v0.9 — 2026-10-09 — Studienprototyp Mk 3,20–35

- Klickbarer Prototyp `app/prototype/mk3-20-35.html`, erzeugt mit `scripts/build_prototype.py` aus den Daten des freien Kerns (keine eigenen Inhalte im Prototyp): Zoomstufen Buch → Abschnitt → Einheit → Vers → Wort; Textschichten Deutsch, Griechisch, Wort für Wort; Variantenstellen mit Editionen und Gesichertheitsstufe samt Grenzen der Methode; Wortdetails (Grundform, Häufigkeit in Markus, Form, Satzrolle, Bezug, deutsche Entsprechung, Glossen, Vergleich MACULA/MorphGNT); Kette Befund → Deutung → Prinzip → Anwendung; Studienpfad in sechs Schritten; hell und dunkel, für Smartphones ausgelegt.
- Neue Daten (KI-Entwürfe, ungeprüft): Texteinheiten 3,20–21, 3,31–35 und Abschnitt 3,20–35; Befund FIND-MRK-0005 zur Verschachtelung; Deutung INT-MRK-0003 mit Vorbehalt und Gegenargument; deutsche Arbeitsübersetzung 3,20–21 und 3,31–35 (Wortzuordnung folgt).
- Validator prüft auch `parts` von Texteinheiten.

## v0.8 — 2026-10-09 — Ganzes Markusevangelium, Gesichertheitsbewertung, Lizenzschichten

- Lizenzmodell: eigene Inhalte CC0; freier Kern `data/` (gemeinfrei, CC0, CC BY, CC BY-SA) und Studienschicht `data-nc/` für nicht kommerzielle Quellen, strikt getrennt; Betreiber gemeinnütziger Verein ([LIZENZEN.md](LIZENZEN.md)).
- Text und Annotation getrennt: Token-Sets enthalten nur die Wörter der Edition; sprachliche Angaben liegen als eigene Annotationsschichten daneben.
- Ganzes Markusevangelium importiert: SBLGNT-Text (Faithlife/SBLGNT, Commit `c4d241a9c1c4`, CC BY 4.0) mit 11 286 Wörtern; MACULA Greek (Commit `8423afe47b9e`, CC BY 4.0) als Annotation (Lemma, Morphologie, Syntaxrolle, Referenten, Glossen). MARBLE-Wortbedeutungen bewusst nicht übernommen (nur «used with permission»). Neuer Importer `scripts/import_sblgnt_book.py`.
- Pilot-Token-Set Mk 3,22–30 migriert (`scripts/migrations/v0_8.py`): gleiche Token-IDs jetzt im Kapitel-Set, MorphGNT-Werte unverändert als eigene Schicht, alter Datensatz als `deprecated` erhalten. Zeichen «text»/«word» kommen jetzt aus der Edition (Elision ʼ statt ’ bei MorphGNT); Quellenangaben im Alignment entsprechend neu erzeugt.
- SBLGNT-Apparat für ganz Markus: 929 von 930 Einträgen an Tokens gebunden (neu: Siglen Holmes, Greeven, ⟦WH⟧; mehrere Auslassungen «…»; Markierungen ⸁ und ⸄⸅); 1 versübergreifender Eintrag (7,21–22) bewusst nicht importiert und protokolliert. Die 10 Pilotstellen sind inhaltlich unverändert (jetzt in `data/variants/sblgntapp-mrk/`).
- Gesichertheitsbewertung als Datentyp (`assessment_set`, `assessment_method`) mit Methode «Übereinstimmung der Editionen» und offengelegten Grenzen; für alle 929 Stellen berechnet ([GESICHERTHEIT.md](docs/GESICHERTHEIT.md)).
- Validator prüft zusätzlich Annotationen (Referenten nur als Token-IDs), Bewertungen und die Trennung Kern/Studienschicht; neue Negativtests `scripts/test_validate.py`.
- Unabhängiges Gegenlesen durch einen separaten KI-Durchgang (alle Tokens, alle MACULA-Zeilen, alle 929 Stellen und Bewertungen nachgerechnet). Korrigiert: MACULA-Platzhalter für «kein Referent» nicht mehr als Verweis gespeichert (jetzt `…_unresolved`), MACULA-IDs im Feld `frame` in Token-IDs umgesetzt, Lesarttexte behalten das Elisionszeichen der Edition (ʼ), Lesarten ohne gezählte Edition gekennzeichnet (`no_counted_edition`), Pfad in LIZENZEN.md, Autor der Cherith-Glossen, Migrationsprotokoll um neu erzeugte Änderungen ergänzt.

## 2026-10-09 — Vision und Lizenz

- Vision in vier Stufen festgehalten ([VISION.md](docs/VISION.md)): transparente Textbasis mit Gesichertheitsbewertung statt Lektorat; Übertragung in heutige Zeit, Kultur und Sprachen; Zoomstufen und Studienanleitung; Visualisierung (u. a. Raumobjekte), UX und Beiträge Dritter. Vorgaben und abgeleitete Vorschläge getrennt.
- Lizenz festgelegt: eigene Inhalte CC0 1.0 ([LICENSE](LICENSE)); Fremddaten mit Lizenz in [LIZENZEN.md](LIZENZEN.md); im Kern nur gemeinfreie, CC0- und CC-BY-Quellen.
- Folgerung: MorphGNT-Annotation (CC BY-SA) soll durch eine CC-BY-Annotation ersetzt werden; nicht kommerzielle Datensätze werden nicht übernommen.
- AGENTS.md um Lizenzgrundsatz und «Gesichertheit statt Lektorat» ergänzt.

## 2026-10-09 — Quellenlandschaft für die ganze Bibel

- [QUELLEN.md](docs/QUELLEN.md) auf die ganze Bibel erweitert: AT hebräisch/aramäisch, Septuaginta, NT, alte Übersetzungen, Kirchenväter, Lexika, Kontext; Lizenzen und Zugang je Quelle mit Links.
- Neu: beantragbare Zugänge (INTF, Deutsche Bibelgesellschaft, CATSS, TLG, Brill, Brepols, ETCBC u. a.), Abdeckungsmatrix «nur offene Quellen» und offene Entscheidung zur kommerziellen Nutzung.
- Recherche über die Websites der Anbieter; nicht an Primärquellen bestätigte Angaben sind als [ungeprüft] markiert.

## v0.7 — 2026-10-09 — Varianten auf Editionsebene, vollständige Arbeitsübersetzung

- Quellenlandschaft dokumentiert: [QUELLEN.md](docs/QUELLEN.md) mit Rechte-Ampel und empfohlener Reihenfolge.
- SBLGNT-Apparat (Faithlife/SBLGNT, CC BY 4.0, Commit `c4d241a9c1c4`) für Mk 3,22–30 importiert: 10 Variantenstellen in 3,25–29 mit Lesarten von Westcott-Hort, Tregelles, NA28 und Robinson-Pierpont, als `evidence_level: edition_apparatus` getrennt von Handschriftenbelegen. Neuer Importer `scripts/import_sblgnt_apparatus.py` bindet jede Stelle über die SBLGNT-Markierungen ⸀/⸂⸃ an Token-IDs und prüft die Wortgleichheit.
- Editionsdatensätze für WH, Tregelles, NA28 und Robinson-Pierpont; Quellendatensatz für den Apparat.
- Bestehende Varianten und das Alignment zu Mk 3,29 additiv an Token-IDs gebunden (`scripts/migrations/v0_7.py`, Protokoll in `provenance/migrations/2026-10-09-v0.7.json`).
- Eigene wörtlich orientierte Arbeitsübersetzung Mk 3,22–30 und vollständige Wortzuordnung aller 140 Tokens mit Grammatik- und Alternativnotizen (KI-Entwurf, `draft`); 3,29 unverändert aus der bisherigen Arbeitsübersetzung übernommen. Erzeugt mit `scripts/authoring/mk3_22_30_translation.py`.
- Gegenlesen durch einen separaten KI-Durchgang: drei Fehler korrigiert (3,26 Aorist jetzt «gespalten worden ist»; Notiz zu εἰσελθών; Apparatlesarten nicht mehr pauschal als Ersetzung klassifiziert), mehrere Präzisierungen übernommen (u. a. 3,27 «hineingehen … plündern … plündern»). Keine fachliche Prüfung durch eine Person.
- Validator prüft zusätzlich Token-IDs, Editionen in Lesarten, weitere Verweisfelder und bei `coverage: complete` die lückenlose Zuordnung sowie das Vorkommen jedes Zieltexts in der Übersetzung.
- Pilotstudie führt die neuen Ergebnisse in `outputs`.
- Offen: Zeugenangabe Ephraemi (C) in `VAR-MRK-003-029-001` prüfen; kein automatischer Test für den Apparat-Importer.

## v0.6 — 2026-10-09 — Bibelstellen vereinheitlicht, griechischer Text importiert

- Kanonische Bibelstellen eingeführt (`MRK.3.29`, `MRK.3.22-MRK.3.30`, USFM-Buchcodes) mit Dokumentation [BIBELSTELLEN.md](docs/BIBELSTELLEN.md) und Werkzeug `scripts/refs.py` (Prüfung, Umwandlung deutscher/englischer Eingaben, deutsche Anzeige).
- Bestehende Daten per `scripts/migrations/v0_6.py` migriert: Bibelstellen, Typnamen `study`/`text_unit`, Tippfehler in einem Statuswert, fehlende `outputs` der Pilotstudie. 12 Änderungen protokolliert in `provenance/migrations/2026-10-09-v0.6.json`; Aussagen, Status, Konfidenz und IDs unverändert.
- Schema auf alle Typen und Statuswerte erweitert; Validator prüft jetzt Schema, Verweise zwischen Datensätzen, Lesarten und Bibelstellen.
- Importer korrigiert: MorphGNT-Referenzen haben die Form `0203xx` (Markus = 02), nicht `6203xx`. Quelle, Upstream-Commit, SHA-256, Lizenzangaben und Importdatum werden im Datensatz festgehalten; Import ohne Commit wird abgelehnt.
- Mk 3,22–30 aus MorphGNT SBLGNT 6.12 (Commit `a2afca0e96e3`) importiert: 140 Tokens, 91 Wortformen, 64 Lemmata (`imported_unreviewed`). Zählungen unabhängig gegen die Quelldatei nachgezählt.
- Arbeitstranskription Mk 3,29–30 mit SBLGNT abgeglichen: eine Abweichung (`ἀλλ’`/`ἀλλὰ`).
- Grenzen: keine typspezifischen Schemas, keine Versifikationsprüfung, keine fachliche Prüfung der Morphologie; Lizenzangaben vor Veröffentlichung klären.

## 2026-10-08 — Dokumentation vereinheitlicht

- Eine zentrale README.md für Projektüberblick, Einstieg und vorhandene Programme.
- Versionsnotizen aus den bisherigen READMEs in diesem Changelog zusammengeführt.
- README-v0.3.md, README-v0.4.md, README-v0.5.md und docs/README-original-v0.5.md aus dem aktuellen Dateibaum entfernt.
- Verweise und Herkunftsinventar angepasst. Historische Originaldateien bleiben in Git und den unveränderten ZIP-Paketen erhalten.

## 2026-10-08 — Repository konsolidiert

- Die fünf Paketstände v0.1–v0.5 als einzelne Archiv-Commits übernommen.
- Originalpakete mit SHA-256-Prüfsummen und Dateiinventar archiviert.
- Konzept, Datenmodell, Metadaten, Arbeitsprozess, Entscheidungen, Übersetzungsmethoden und Roadmap dokumentiert.
- Arbeitsregeln für KI-Unterstützung in AGENTS.md ergänzt.
- 36 Datensätze einschliesslich 6 Tags gesichert; bestehende ID-/Tag-Prüfung und synthetische Importtests erfolgreich ausgeführt.
- Grenzen dokumentiert: keine vollständige JSON-Schema-Validierung, noch keine SQLite-Projektion oder Benutzer-App, fehlende Primärquellenprüfung und vollständige Tokenbestände.

## v0.5 — Varianten und Übersetzungszuordnung

- Zweite Variantenstelle zu Mk 3,29 ergänzt: ἐστιν / ἔσται.
- Redaktionelle Entscheidung mit bevorzugter Lesart, Alternative, Begründung, Quellen und Sicherheitsgrad ergänzt.
- Eigene deutsche Arbeitsübersetzung von Mk 3,29 und erste griechisch-deutsche Wort-/Phrasenzuordnungen aufgenommen.
- Bestehenden v0.4-Bestand beibehalten; insgesamt 36 Datensätze einschliesslich 6 Tags.
- Zeugenangaben laut damaligem Arbeitsstand anhand einer Sekundärtranskription verglichen; keine eigene Prüfung von Handschriftenbildern und keine vollständige Kollation der Perikope.
- Griechischer Beispieltext weiterhin Arbeitstranskription, Alignments unvollständig, keine verifizierten Gesamtzahlen für Token oder Lemmata. Die Lesartpräferenz bleibt eine revidierbare Entscheidung.

Quellenhinweise aus den Versionsnotizen:
- https://github.com/morphgnt/sblgnt
- https://www.greeklab.org/interlinear.php?book=Mark&cap=3&verse=29
- https://tips.translation.bible/tip_source/bratcher-nida-1961/page/84/

## v0.4 — Importvorbereitung verbessert

- Erzeugte Token- und Zähldatensätze mit `id`, `type`, `status` und `tags` versehen, damit der vorhandene Validator sie lesen kann.
- Ablehnung fehlerhafter Zielzeilen und unvollständiger Versabdeckung ergänzt; Eingabedatei mit SHA-256 dokumentiert.
- Synthetische Importtests für vollständige und unvollständige Eingaben ergänzt.
- Ablauf festgehalten: konkrete Quelldatei und Upstream-Commit dokumentieren, importieren, validieren und Text/Morphologie an der benannten Edition prüfen.
- Kein echter Quelltext mitgeliefert; keine belastbaren Wortzahlen für Mk 3,22–30 veröffentlicht.

## v0.3 — Editionsgebundener Import vorbereitet

- Editionsobjekt für SBLGNT und Quellenhinweis auf MorphGNT SBLGNT Edition 6.12 ergänzt.
- Importer für eine lokal bereitgestellte MorphGNT-Datei zur Perikope Mk 3,22–30 hinzugefügt; Ausgabe in `data/tokens/` und `data/counts/` vorgesehen.
- Importvorbereitung auf sieben durch Leerzeichen getrennte Spalten und den im Skript erwarteten Referenzcode ausgerichtet. Der Abgleich mit einer tatsächlichen versionierten Quelldatei blieb offen.
- Vollständiger Quellimport, Primärprüfung der Lesarten und Übersetzungsalignment noch ausstehend.

Quellen und Attribution aus den damaligen Notizen: SBL Greek New Testament, herausgegeben von Michael W. Holmes, © Society of Biblical Literature und Logos Bible Software; dort als CC BY 4.0 bezeichnet. MorphGNT SBLGNT Edition 6.12, J. K. Tauber; Morphologie/Lemmatisierung dort als CC BY-SA bezeichnet. Diese übernommenen Angaben ersetzen keine Prüfung der Bedingungen der konkret importierten Fassung.
- https://github.com/Faithlife/SBLGNT
- https://github.com/morphgnt/sblgnt

## v0.2 — Pilotstudie erweitert

- Ersten Studienbericht zu Markus 3,22–30 ergänzt.
- Quellenhinweise, vorläufige Variantenstelle Sünde/Gericht, zusätzliche Befunde, Parallelstellen und eine offene Forschungsfrage aufgenommen.
- Arbeitstranskription von Mk 3,29–30 und ausdrücklich nicht verifizierte Leerzeichenzählungen für diese zwei Verse ergänzt; keine Lemmazählung.
- Insgesamt 30 Datensätze einschliesslich 6 Tags.

## v0.1 — Strukturierter Wissensfundus angelegt

- Pilot Markus 3,22–30 mit Werk, natürlicher Texteinheit, Studie, Befunden, alternativen Interpretationen, Prinzip und kontextabhängiger Anwendung angelegt.
- Historischen Kontext und heutige Anwendung CH/de-CH 2026 getrennt; Themen und 6 kontrollierte Tags eingeführt.
- Stabile IDs, Tag-Referenzen, frühe Wissenszeit-/Vorgängerfelder, generisches Schema und einfachen Validator angelegt; insgesamt 19 Datensätze einschliesslich Tags.
- Git als massgebliche Quelle festgehalten; SQLite als spätere abgeleitete Projektion vorgesehen.
- Fachliche Aussagen als vorläufig markiert; geprüfte Textbestände, genaue Quellenbelege und Argument-/Evidenzobjekte als nächste Arbeiten festgehalten.
