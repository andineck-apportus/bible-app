# Weiter übersetzen: Aufträge, Grenzen, Ablauf

Festgelegt am 2026-12-27 auf Wunsch von Andi Neck. Gilt für alle Bücher, die noch nicht übersetzt sind.
Die Schritte selbst stehen in den Prozessen ([PROZESSE.md](PROZESSE.md)); hier steht, wie sie auf Sitzungen und Bearbeiter verteilt werden.

## «Weiter übersetzen»

Sagt Andi «weiter übersetzen», macht die angesprochene Sitzung Folgendes, ohne nachzufragen:

1. `git fetch origin && python3 scripts/auftrag.py stand` zeigt, was übersetzt, was reserviert und was offen ist. Der Befehl liest den Stand von GitHub, nicht aus einer Liste.
2. **Abgebrochenes zuerst:** Ist ein Auftrag reserviert, aber keine Sitzung arbeitet mehr daran, wird er in einer neuen Sitzung ab seinem Zweig (`uebersetzung/…`) fortgesetzt. Im Zweifel nachsehen, ob die Sitzung noch läuft; nie zwei Sitzungen am selben Auftrag.
3. **Auffüllen, so weit Limit und Rechner reichen** (Grenzen unten): `python3 scripts/auftrag.py naechste --at <ANZAHL> --nt 0 --reservieren`; das Neue Testament ist fertig. Der Befehl wählt die nächsten offenen Kapitel in Bibelreihenfolge, legt je Auftrag den Zweig auf GitHub an und gibt den Starttext aus. Nur was so reserviert ist, darf eine Sitzung übersetzen: Damit arbeiten nie zwei am selben Buch, auch nicht aus verschiedenen Sitzungen, Rechnern oder der Cloud.
4. **Je Auftrag eine eigene Sitzung starten,** mit eigenem Arbeitsordner und genau dem ausgegebenen Starttext. Die Sitzung holt damit zuerst den Stand ihres Zweigs, weil der neue Ordner von einem älteren `main` stammen kann. Wie und wo, steht unter «Wer was macht».
5. Kurz melden, welche Aufträge laufen und was danach noch offen ist. Sind `ACT.1-ACT.28` und `GEN.1-GEN.27` fertig, dabei einmal an Englisch erinnern ([ENGLISCH.md](ENGLISCH.md)).

**Dauerauftrag** (Andi, 2026-12-31): so schnell wie möglich durch die ganze Bibel. Ist ein Auftrag auf `main` und online, startet die leitende Sitzung den nächsten, ohne auf ein neues «weiter übersetzen» zu warten.

### Wer was macht

Andi, 2026-12-31: Eine Sitzung leitet, die Übersetzungs- und Prüfarbeit läuft in Claude CLI über einen eigenen Plan.

| | Leitende Sitzung (App, «Bibelübersetzung durchführen») | Übersetzungssitzung (Claude CLI) |
|---|---|---|
| Aufgabe | gibt Auskunft über Stand und nächste Schritte, reserviert und vergibt Aufträge, liest fertige Bücher online nach, sammelt Folgearbeiten | erledigt einen Auftrag ganz: übersetzen, gegenlesen, prüfen, veröffentlichen |
| Limit | Plan der App | Plan, mit dem Claude CLI angemeldet ist; Stand mit `claude -p "/usage"` |

Start aus der leitenden Sitzung, je Auftrag in einem eigenen Tab des Terminals:

```bash
claude --worktree uebersetzen-ezk --name uebersetzen-ezk --permission-mode auto "$(python3 scripts/auftrag.py start EZK.1-EZK.48)"
```

- **Fortschritt gleich sichtbar machen** (Andi, 2026-12-31): Alles Fertige kommt von selbst auf `main` und online. Die App zeigt ein Buch, sobald alle seine Kapitel da sind; darum veröffentlicht ein Auftrag mit mehreren Büchern jedes Buch einzeln, sobald es fertig ist. Die leitende Sitzung liest danach einige Verse auf beiden Adressen nach.
- Ein begonnener Auftrag wechselt nur an einer sauberen Stelle: Die bisherige Sitzung lässt laufende Pakete fertig werden, sichert alles auf dem Zweig (auch Ungeprüftes, so bezeichnet), schreibt ihr Wissen in `buch.json` und `wortlaut.json` und meldet den Stand. Erst danach startet die neue.
- Ist ein 5-Stunden-Fenster aufgebraucht, bleiben die Sitzungen stehen. Nach dem Neubeginn schickt ihnen die leitende Sitzung eine Nachricht, dann arbeiten sie weiter.

### Reihenfolge

Stand 2027-01-01; massgebend ist immer `auftrag.py stand`. Fertig sind alle 66 Bücher (v1.70). Weiter geht es mit der Vertiefung und den Folgearbeiten in [STATUS-UND-ROADMAP.md](STATUS-UND-ROADMAP.md).

| Auftrag | Bücher | Stand | Bemerkung |
|---|---|---|---|
| `ISA.1-ISA.66` | Jesaja | fertig | auf `main` (v1.64) |
| `EZK.1-EZK.48` | Hesekiel | fertig | auf `main` (v1.65) |
| `DAN.1-MAL.4` | Daniel bis Maleachi, ohne Obadja und Jona | fertig | auf `main` (v1.63, v1.68, v1.70) |
| `JER.29-LAM.5` | Jeremia 29–52, Klagelieder | fertig | auf `main` (v1.66, v1.69) |

### Die leitende Sitzung wechseln

- Es leitet immer nur eine Sitzung. Übersetzungssitzungen melden sich bei der, die sie gestartet hat. Am einfachsten wechselt die Leitung, wenn kein Auftrag läuft; sonst liest die neue Sitzung den Stand aus `auftrag.py stand` und dem Changelog.
- Was eine neue Sitzung wissen muss, steht im Projekt: Regeln hier und in [ZUERITUEUETSCH.md](ZUERITUEUETSCH.md), offene Mundartformen dort unter «Noch nicht entschieden», Hinweise je Buch in `BESONDERES` in `scripts/auftrag.py` (`zeige` gibt sie aus), Folgearbeiten in [STATUS-UND-ROADMAP.md](STATUS-UND-ROADMAP.md).
- Der Starttext reicht so, wie ihn `start` ausgibt. Neue Erkenntnisse kommen in diese Dateien, nicht als Zusatz in einen einzelnen Starttext und nicht nur in Notizen auf einem Rechner.

**Folgearbeiten laufen bei der leitenden Sitzung zusammen** (Regel vom 2026-12-28, nach einer Rückfrage von Andi): Andi muss nicht in den einzelnen Sitzungen nachsehen, was noch zu tun ist. Eine Übersetzungssitzung schlägt keine eigenen Folgeaufgaben als Karte vor, sondern hält sie in `docs/STATUS-UND-ROADMAP.md` fest und nennt sie im Schlussbericht. Die leitende Sitzung liest jeden Bericht, sammelt die Punkte über alle Bücher, erledigt, was zu ihrem Auftrag gehört, und legt Andi den Rest gebündelt vor, jede Sache nur einmal.

Varianten: Andi kann mehr oder weniger Sitzungen verlangen, zusammen höchstens acht. Der zweite Teil eines geteilten Buchs folgt erst, wenn der erste auf `main` ist; das Werkzeug lässt ihn so lange aus. Ebenso warten Bücher, die über weite Strecken den Wortlaut eines anderen Buchs haben (1. Chronik auf 1. und 2. Samuel, 2. Chronik auf 1. und 2. Könige), damit Gleiches gleich übersetzt wird. Ferner «weiter übersetzen mit Römer» (`start ROM.1-ROM.16`, vorher den Zweig reservieren).

## Grenzen

Gemessen wird in Wörtern des Grundtexts, nicht in Kapiteln: Ein Kapitel hat zwischen gut 20 und rund 1200 Wörter.

| Einheit | Höchstens | Das ist etwa |
|---|---|---|
| Sitzung (ein Auftrag) | 20 000 Wörter | ein grosses Buch, z. B. die Apostelgeschichte mit 28 Kapiteln; kleine Bücher werden gebündelt, grössere geteilt |
| Paket (ein Bearbeiter) | 2500 Wörter | 2–7 Kapitel, je nach Länge; ein längeres Kapitel ist allein ein Paket |
| Bearbeiter zugleich in einer Sitzung | 4 | |
| Sitzungen zugleich | 3 bis 5, auf Wunsch von Andi bis 8 | auf einem Mac; schon bei dreien brachen einzelne App-Tests wegen Zeitüberschreitung ab, sie bestanden bei der Wiederholung |
| Wochenlimit des Plans, in dem übersetzt wird | ab 90 % kein neuer Auftrag | ein Auftrag braucht rund 5 bis 6 %; was laufende Aufträge noch brauchen, dazurechnen |

Grund: Beim Übersetzen und Gegenlesen muss ein Bearbeiter Urtext, Regeln und beide Fassungen zugleich vor sich haben. Wird das Paket grösser, werden die hinteren Kapitel erfahrungsgemäss flüchtiger. Die Werte beruhen auf einem einzigen Buch (Lukas, unten) und sind vorläufig. Nach jedem Auftrag wird die Tabelle «Erfahrungswerte» nachgeführt; passen die Grenzen nicht, werden sie hier und in `scripts/auftrag.py` geändert.

## Ablauf eines Auftrags

```mermaid
flowchart LR
  V["Vorbereiten:<br>Grundentscheide,<br>Leitbegriffe"] --> P1["Paket 1<br>allein"]
  P1 --> P2["Pakete 2 bis n<br>nebeneinander,<br>höchstens 4"]
  P2 --> S["Abschliessen:<br>Einheitlichkeit,<br>Buchebene"] --> M["Alle Prüfungen,<br>online"]
```

Jedes Paket durchläuft vier Stufen, ohne auf andere Pakete zu warten:

| Stufe | Bearbeiter | Ergebnis |
|---|---|---|
| Text | A | Hochdeutsch und Züritüütsch, beide direkt aus dem Urtext, mit Wortzuordnung und Entscheiden |
| Textprüfung | B | zuerst Inhalt gegen den Urtext, dann in einem eigenen Durchgang die Sprache; Fehler sind berichtigt und aufgeführt |
| Verdichtung | A | Kernanalyse und Zusammenfassung je Abschnitt und Kapitel |
| Prüfung der Verdichtung | B | gegen den übersetzten Text, dann sprachlich |

**Menschen, Gruppen, Wesen und Orte** des Auftrags erfasst die leitende Sitzung beim Abschliessen, nachdem sie `main` geholt hat (Regel vom 2026-12-28): Aufnahmeregeln in [DATENMODELL.md](DATENMODELL.md), Werkzeug `scripts/authoring/figuren.py`. So entsteht eine Person, die in mehreren Büchern vorkommt, nur einmal.

Wer prüft, hat das Geprüfte nie selbst geschrieben. Fachliche und muttersprachliche Prüfungen sind nicht Teil davon und werden nicht behauptet.

**Damit nebeneinander gearbeitet werden kann:**
- Jedes Kapitel und jede Sprache hat eine eigene Datei; niemand schreibt in fremde Kapitel.
- Das Werkzeug liest nur die Dateien des eigenen Pakets; eine halb geschriebene Datei eines anderen stört nicht.
- Bearbeiter führen nur die leichte Prüfung ihres Pakets aus (`python3 scripts/auftrag.py schreibe <PAKET>`). Git, Validator, App-Bau und App-Tests macht nur die leitende Sitzung.
- Nach jedem Paket wird auf den Zweig des Auftrags gepusht. Nach `main` kommt der ganze Auftrag am Schluss, dann erhält die Übersetzung ihr Datum ([VERSIONIERUNG.md](VERSIONIERUNG.md)).
- Gemeinsame Dateien (CHANGELOG.md, docs/STATUS-UND-ROADMAP.md) ändert die leitende Sitzung erst ganz am Schluss, nachdem sie `main` geholt hat.
- Die App zeigt ein Buch, sobald alle Kapitel auf `main` sind.

**Nicht Teil des Auftrags** ist die Vertiefung (Hintergrund, Deutungen, Weiterdenken). Sie ist ein eigener Auftrag und setzt den fertigen Text voraus.

## Die Aufträge

Die Texte erzeugt `scripts/auftrag.py` aus den geltenden Prozessfassungen, für jedes Buch gleich:

| Befehl | Für |
|---|---|
| `start <AUFTRAG>` | Text, mit dem eine Sitzung gestartet wird |
| `zeige <AUFTRAG>` | der ganze Auftrag für die leitende Sitzung |
| `rolle text`, `rolle textpruefung`, `rolle verdichtung`, `rolle verdichtungspruefung` `<PAKET>` | die vier Bearbeiteraufträge |
| `rolle neufassung`, `rolle neufassungspruefung`, `rolle nachfuehrung`, `rolle nachfuehrungspruefung` `<PAKET>` | Mundart eines fertigen Buchs neu fassen (unten) |
| `schreibe <PAKET>` | prüfen und schreiben; mit dem ganzen Auftrag auch die Buchebene |
| `fertig <AUFTRAG>` | Schlusskontrolle: Fehlt ein Text, eine Gegenlesung, eine Zusammenfassung? Hat sich der Text seit der Prüfung geändert? |
| `pruefungen` | alle Prüfungen des Projekts nebeneinander, je Rechner immer nur eine Sitzung |
| `pruefe` | Ist jeder Schritt der geltenden Prozesse einer Rolle zugeteilt? |

Aufträge werden nicht von Hand angepasst. Ist etwas falsch oder fehlt etwas, wird die Regel geändert: der Prozess (neue Fassung), dieses Dokument oder das Werkzeug. Was nur ein Buch betrifft, steht in `BESONDERES` in `scripts/auftrag.py`.

## Mundart neu fassen

Für ein Buch, das schon online ist und dessen Züritüütsch nach der Regel «Lesefluss zuerst» ([ZUERITUEUETSCH.md](ZUERITUEUETSCH.md), Abschnitt 4) ganz neu entsteht. Das Hochdeutsche bleibt, samt Abschnitten und stabilen IDs. Erprobt an Philipper und Obadja ([MUNDARTPROBE-2027-01.md](MUNDARTPROBE-2027-01.md)).

```mermaid
flowchart LR
  A["Vorgaben in buch.json,<br>alte Mundart aus<br>texte_daten/ nehmen"] --> N["neufassung<br>(A, sieht die alte<br>Mundart nicht)"]
  N --> P["neufassungspruefung<br>(B: zuerst nur hören,<br>dann gegen den Urtext)"]
  P --> V["Blindvergleich<br>alt gegen neu"] --> S["schreiben"] --> F["nachfuehrung<br>und deren Prüfung"]
```

**Jedes Buch nur einmal:** Ein Zweig `mundart/<Kennung>` auf GitHub reserviert die Bücher eines Auftrags für genau eine Sitzung. Wollen zwei denselben, lehnt GitHub die zweite ab.

```bash
python3 scripts/auftrag.py stand                                   # unten: neu gefasst, in Arbeit, offen
python3 scripts/auftrag.py naechste --mundart --reservieren        # genau ein Auftrag mit Starttext; eine Kennung aus «stand» wählt einen bestimmten
python3 scripts/auftrag.py zeige TIT+2JN+3JN+JON+RUT --mundart     # der ganze Auftrag für die Sitzung
```

- **Klar oder gedeutet** (`PROC-MUNDART@3.1`, Entscheid Andi Neck 2027-01-02, [ZUERITUEUETSCH.md](ZUERITUEUETSCH.md), Abschnitt 4): Ist der Sinn sicher, steht der heutige Ausdruck; wird es eine Deutung, bleibt der Wortlaut. Vor dem Schreiben jeden Entscheid der Art `interpretive` mit dem Hochdeutschen vergleichen: Sagt die Mundart mehr, geht sie zurück.
- **Worterklärungen:** Dinge, die man heute kaum mehr kennt (Kelter, Zisterne, worfeln …), behalten ihr Wort. Fehlt die Erklärung in `scripts/authoring/worterklaerungen_daten.json`, meldet die Sitzung das Wort mit den Versen; angelegt wird sie einmal für die ganze Bibel.
- **Als neu gefasst** zählt ein Kapitel, wenn `neu_gefasst` in seinem `<KKK>.gsw.json` auf `main` steht; auf dem Zweig gilt es als in Arbeit.
- **Grösse:** höchstens 20 000 Wörter je Auftrag und 2500 je Paket, wie beim Übersetzen. Für die 64 Bücher nach Philipper und Obadja ergibt das 30 Aufträge.
- **Gemeinsame Texte nacheinander** (`NACH_MUNDART`): Markus und Lukas nach Matthäus, Chronik nach Samuel und Könige, Jesaja und Jeremia nach 2. Könige, Klagelieder nach Jeremia, Judas nach 2. Petrus. Ein Auftrag wird erst vergeben, wenn das frühere Buch auf `main` ist oder im gleichen Auftrag steht.
- **Zuerst die erste Etappe** (`ERSTE`): Titus, 2. und 3. Johannes, Jona, Rut. Danach wird der Aufwand nochmals gemessen. Wann ein Auftrag beginnt, entscheidet Andi Neck über die leitende Sitzung, nicht das Werkzeug.

Ablauf eines Auftrags:

1. **Vorbereiten:** In `buch.json` stehen Leitbegriffe, die Formeln, die in anderen Büchern gleich lauten, und `vorgaben_de` (nur für Bearbeiter, nicht in der App). Die bisherigen `<KKK>.gsw.json` werden mit einem eigenen Commit entfernt und die Mundarttitel auf «?» gesetzt, damit die neue Fassung ohne Blick auf die alte entsteht.
2. **Aufträge:** `python3 scripts/auftrag.py rolle neufassung PHP.1-PHP.4`, danach `neufassungspruefung`, `nachfuehrung`, `nachfuehrungspruefung`. Grenzen wie oben: höchstens 2500 Wörter des Urtexts je Bearbeiter. Wer prüft, hat nichts davon geschrieben.
3. **Blindvergleich,** als Stichprobe mit einem Abschnitt je Buch (Festlegung der leitenden Sitzung, 2027-01-01; er kostete in der Probe zwei Drittel so viel wie das Übersetzen): alte und neue Fassung nebeneinander, ohne zu sagen, welche welche ist, zwei Instanzen mit vertauschter Reihenfolge. Ist die alte Wendung besser, wird sie übernommen und genannt, ausser derselbe Urtext steht in einem anderen Buch schon so wie in der neuen Fassung; dann kommt sie zu den offenen Fragen. Die übernommenen Wendungen liest eine weitere Instanz gegen. Beispiele «vorher / nachher» aus dem verglichenen Buch verraten die Herkunft; solche Stellen im Regelwerk nicht lesen lassen.
4. **Schreiben:** `BIBLE_PROCESS=PROC-MUNDART@<Fassung> BIBLE_REVISION_DATE=<Tag> BIBLE_REVISION_REASON="…" python3 scripts/authoring/buch_text.py <BUCH>`. `neu_gefasst` in `<KKK>.gsw.json` setzt `register_de` auf die neue Regel; das Hochdeutsche bleibt dabei ohne neue Fassung. Ändert sich auch das Hochdeutsche, bekommt es mit `BIBLE_REVISION_REASON_DE` einen eigenen Grund; einen neuen Regelstand nur, wenn sich sein Lesetext ändert. Den Text schreiben, bevor die neuen Zusammenfassungen in `zusammenfassungen_daten/` stehen: `buch_text.py` schreibt sie sonst mit dem Änderungsgrund des Bibeltexts mit.
5. **Nachführen:** `python3 scripts/zitate.py <BUCH>` zeigt jedes Zitat aus dem früheren Lesetext, das nicht mehr wörtlich dasteht, in allen Büchern. Dazu Kernanalysen, Zusammenfassungen aller Zoomstufen, Vertiefung, Menschen und Orte. Nacherzählungen ohne Anführungszeichen findet das Werkzeug nicht; sie liest die nachführende Instanz durch. **Vor dem Schreiben** jedes Werkzeug der Vertiefung (`*_study.py`, `hintergrund_buecher.py`, `weiterdenken.py`) zuerst mit dem unveränderten Stand in einer Wegwerfkopie laufen lassen: Es muss «0 Dateien geschrieben» melden. Sonst stehen im Werkzeug noch alte Formen, die nur in `data/` angeglichen wurden, und der Lauf brächte sie zurück (in der ersten Etappe 26 Datensätze, auch in anderen Büchern).

## Frühe Bücher überführen

Zwölf Bücher entstanden mit eigenen Werkzeugen (`scripts/authoring/<buch>_text*.py`), die nicht mehr über den Bestand laufen dürfen: Spätere Angleichungen stehen nur in `data/`. `ueberfuehren.py` leitet die Eingabedateien darum aus dem Bestand ab und weist nach, dass Text, Wortzuordnung, Entscheide und Lesarten Zeichen für Zeichen gleich bleiben.

1. `python3 scripts/authoring/ueberfuehren.py <BUCH>` schreibt nichts. Es zeigt den Nachweis, in einem Trockenlauf jedes Feld, das `buch_text.py` in `data/` ändern würde («ändert sich beim Schreiben»), und was `buch_text.py` strenger verlangt («offen»).
2. `… <BUCH> --schreibe` legt `texte_daten/<BUCH>/` an und teilt Kernanalysen und Zusammenfassungen je Kapitel auf. In den Sprachdateien steht `ueberfuehrt` mit dem Tag; `gegengelesen` fehlt zu Recht.
3. Offenes beheben, dann `buch_text.py <BUCH>` schreiben lassen: `git status` darf in `data/` nichts zeigen. `kernanalyse.py <BUCH>` und `zusammenfassungen.py <BUCH>` ebenso.
   Folgt gleich darauf die Neufassung der Mundart, bleibt Offenes stehen, das nur die bisherige Mundart betrifft: Sie wird ersetzt. So bei Matthäus.
4. Das alte Werkzeug stilllegen (`sys.exit` im Aufruf) und README nachführen. Die Werkzeuge der Vertiefung (`<buch>_study.py`) einzeln auf Abweichungen vom Bestand prüfen, zuerst am Bestand angleichen, erst dann laufen lassen. Sie kennen kein `--help` und schreiben sofort.

| Buch | Stand 2027-01-01 (Probelauf) | Vorher nötig |
|---|---|---|
| Philipper, Obadja, Titus, 2. Johannes, 3. Johannes, Jona, Rut | überführt | In Jona 3 und in Rut 15 strittige Stellen je Sprache beurteilen; das geschieht mit der Neufassung |
| 1. Johannes | besteht nicht | In [[1JN.5.10]] passt die Wortzuordnung im Bestand nicht zum Vers; zuerst dort berichtigen |
| Johannes | überführt (2027-01-02) | [[JHN.7.53-JHN.8.11]] geht über die Kapitelgrenze: `versbestand.py` lässt ⟦ ⟧ dort in zwei Kapiteln gelten. Die Kernanalyse zu Kapitel 7 lässt den Abschnitt [[JHN.7.53]] bewusst aus; `auftrag.py fertig JHN` meldet ihn darum als fehlend |
| Matthäus | überführt | 22 Meldungen zu älteren Mundartformen in Hinweisen, Entscheiden und Lesarten; sie fallen mit der Neufassung weg |
| Markus | überführt (2027-01-02) | Die Lücken bei Wortzuordnung und Lesarten in Kapitel 3, 7 und 8 sind mit der Neufassung geschlossen |
| Lukas | überführt (2027-01-02) | Die Lücken bei Wortzuordnung und Lesarten in Kapitel 11, 19 und 24 sind mit der Neufassung geschlossen |

**Kapitel in mehreren Datensätzen:** Matthäus 6, Markus 3 und Lukas 11 sind in Teilen veröffentlicht (Matthäus 6 als 1–4, 5–15 und 16–34). Übersetzt wird in einer Datei je Kapitel; die Aufteilung steht in `<KKK>.json` unter `datensaetze` und `gruppen` und hält die IDs fest. In Matthäus 6, Markus 3 und [[LUK.11.1]] fehlte ein Teil der Wortzuordnung; sie ist mit der Neufassung ergänzt. Wird ein Text neu gefasst, verlangt `buch_text.py` sie: Dann kommt unter `zuordnungen` ein eigener Datensatz dazu, die bestehende ID behält ihren Bereich.

## Grundentscheide für alle Bücher

Sie fassen zusammen, wie die zwölf ersten Bücher übersetzt sind. Abweichen darf ein Buch nur mit Begründung in seiner `buch.json` oder ein Vers mit einem Entscheid.

**Übersetzungsart**
- Hochdeutsch: wörtlich orientiert in verständlichem, heutigem Deutsch. Satzbau, Bilder und Wiederholungen des Urtexts bleiben sichtbar, soweit das Deutsche es trägt.
- Züritüütsch: **Lesefluss zuerst** (Entscheid Andi Neck 2027-01-01). Zuerst so, wie man es jemandem mündlich sagen würde, dann gegen den Urtext geprüft; was frei und was fest ist, steht in [ZUERITUEUETSCH.md](ZUERITUEUETSCH.md), Abschnitt 4.
- Wirkt eine wörtliche Wendung heute gegen ihren Sinn, steht der Sinn im Text und der Wortlaut im Entscheid.
- Leitwörter eines Buchs bekommen möglichst überall dieselbe Wiedergabe.
- Zeitform und Satzart bleiben. Erzählt wird im Deutschen im Präteritum; die Mundart erzählt im Perfekt. Das erzählende Präsens des Griechischen bleibt Präsens, in der Mundart nur, solange es den Lesefluss nicht stört.
- Was der Text offenlässt, bleibt offen. Ergänzt wird nur, was die Sprache verlangt; Ergänzungen bleiben ohne Zuordnung.
- Fehlt im Grundtext erkennbar ein Name oder eine Zahl, bleibt die Lücke sichtbar: Im Lesetext steht «…», der Entscheid sagt, was fehlt und was andere Textzeugen haben ([[1SA.13.1]], [[NEH.12.17]]). Nie einen Namen oder eine Zahl aus Vermutung einsetzen.

**Gleicher Urtext, gleicher Wortlaut**
- Sagt der Urtext an zwei Stellen dasselbe (Könige und Chronik, Esra 2 und Nehemia 7, Psalmen in Erzählungen), steht derselbe Wortlaut. Unterschiede des Urtexts werden nicht ausgeglichen, sondern beim Vers vermerkt.
- Im Alten Testament zeigt `python3 scripts/parallelen.py 2CH.6` zu jedem Vers die ähnlichsten Stellen mit unserer Übersetzung; mit `--abgleich` nur gleiche hebräische Wörter, die verschieden wiedergegeben sind. Vor dem ersten Paket mit `--liste` die Stellen des ganzen Auftrags holen, nach der Textprüfung mit `--abgleich` prüfen. Ein Unterschied kann richtig sein (anderer Satzbau, anderer Handelnder).

**Schreibung**
- Schweizer Rechtschreibung (ss). Anführungszeichen nach «Wörtliche Rede». Zahlen im Bibeltext als Wörter. Anrede Gottes klein («du»).
- Namen in der Form der schon übersetzten Bücher, sonst nach `app/lesefluss/welt/personen.txt` und den Ortsnamen der App (Kafarnaum, Nazaret, Betlehem, Elija, Jesaja). Widersprechen sich die beiden, gilt `personen.txt`.
- Bibelstellen in Hinweisen und Entscheiden als Marke `[[MAT.6.34]]`.

**Wörtliche Rede**
Die Urtexte haben keine Anführungszeichen; sie sind eine Entscheidung der Übersetzung. Darum gilt überall dieselbe Regel, geprüft von `scripts/rede.py` in der Datenprüfung:
1. Jede wörtliche Rede hat ein Zeichen am Anfang und am Ende, auch eine lange. Ebenso ein Schriftwort, das der Text ausdrücklich anführt («Es steht geschrieben: …»), und ein Gedanke («Er dachte: …»).
2. Aussen steht «…», darin ‹…›, darin „…“. Kommt aussen eine Ebene dazu, rücken die inneren nach. Eine vierte Ebene gibt es nicht; die innerste Rede bleibt dann ohne Zeichen.
3. Geht eine Rede über Verse oder Kapitel weiter, stehen die Zeichen nur an ihrem Anfang und an ihrem Ende (Bergpredigt: [[MAT.5.3]] bis [[MAT.7.27]]). Spricht dieselbe Person ohne neue Einleitung weiter, ist es eine einzige Rede.
4. Keine eigenen Zeichen bekommt:
   - was jemand in seiner Rede nur ankündigt und dann selbst sagt: «Amen, ich sage euch: …», «Sag uns: …»;
   - die Botschaft nach der Botenformel: «So spricht JHWH: …», «So sagt dein Knecht Jakob: …». Sie gehört zur Rede des Boten;
   - ein Text, der als Ganzes Rede ist: Brief, Prophetenbuch, Psalm, Lied, Verzeichnis, Vertrag. Zeichen stehen dort nur, wo der Text jemand anderen reden lässt («Der Tor sagt in seinem Herzen: …»);
   - was der Erzähler selbst, ohne Redeeinleitung, an Gott oder an die Leser richtet ([[NEH.4.4]]–[[NEH.4.5]], [[NEH.5.19]]): Es gehört zur Erzählung;
   - was nur dem Inhalt nach wiedergegeben ist: mit «dass», im Konjunktiv oder an die Hörer angepasst;
   - Anklänge und Schriftworte ohne Einleitung sowie Fragen und Einwände eines gedachten Gegenübers in den Briefen, ausser der Text legt sie jemandem in den Mund.
5. Frühere Rede oder die Rede eines anderen, mit eigener Einleitung angeführt, hat Zeichen, auch wenn der Sprecher sich selbst anführt («Habe ich dir nicht gesagt: ‹…›?»).
6. Alle Sprachen setzen Anfang, Ende und Ebene gleich. Nur einzelne Wörter in Zeichen («Golgota») dürfen abweichen. Hat eine Sprache andere Zeichen (Englisch “…”, darin ‘…’), gelten dieselben Ebenen.
7. Ist umstritten, wer spricht oder wo eine Rede endet, schliessen die Zeichen dort, wo der Text den Wechsel erkennen lässt; ein Entscheid beim Vers nennt die anderen Möglichkeiten ([[JHN.3.16]], [[GAL.2.14]], [[DEU.32.28]]).
8. In Prophetenbüchern (aus Micha und Sacharja, 2027-01-01): Steht «Spruch JHWHs» nach einer Frage oder einem Ausruf, folgt es ohne Komma auf das Satzzeichen («…? Spruch JHWHs.»), weil es keine Redeeinleitung ist. Bleibt offen, wer spricht oder angeredet ist, nennt auch der Entscheid keinen Namen als Tatsache, sondern sagt, was offen ist und welche Möglichkeiten es gibt.

**Altes Testament**
- Der Gottesname steht als JHWH, in beiden Sprachen. אֲדֹנָי «Herr», אֱלֹהִים «Gott».
- Für andere Programme, die «der HERR» zeigen, bekommt jeder hochdeutsche Vers mit JHWH beim Abschliessen den Fall eingetragen: `python3 scripts/gottesname.py offen <BUCH>` ([SCHNITTSTELLE.md](SCHNITTSTELLE.md)). Am Lesetext ändert das nichts.
- Die Erzählform (wajjiqtol) steht im Präteritum. Das einleitende «und» wird in der Regel wiedergegeben («und», «da», «so», «aber»); Weglassen ist die Ausnahme, mit Vermerk in der Wortzuordnung.
- Das Objektzeichen אֵת und einleitendes לֵאמֹר werden nicht übersetzt; das Werkzeug vermerkt es.
- Gelesene Form (Qere) im Text, geschriebene Form (Ketiv) im Entscheid, wenn sie den Sinn ändert.
- הִנֵּה ist in der Erzählung «siehe» / «lueg», in der direkten Rede nach der Zahl der Angesprochenen «sieh» / «seht», Mundart «lueg» / «lueged», wie ἰδού bei Lukas und in der Apostelgeschichte. Wo es nur einen Befund einführt, passt auch «zeigt sich» (so 3. Mose 13–14). Ist niemand Bestimmtes angesprochen, bleibt «siehe» / «lueg» (4. Mose 23,9; 25,12).

**Neues Testament**
- καί und δέ werden in der Regel wiedergegeben («und», «aber», «da»); Weglassen ist die Ausnahme, mit Vermerk in der Wortzuordnung. ὅτι vor direkter Rede bleibt unübersetzt (Doppelpunkt), mit Vermerk.
- Feste Wiedergaben: κύριος «Herr», χριστός «Christus», als Titel «der Christus» mit Entscheid («Gesalbter», «Messias» als andere Möglichkeit), ἄγγελος «Engel», ἀμήν «Amen», σημεῖον «Zeichen», μετανοέω «umkehren», βασιλεία τοῦ θεοῦ «Reich Gottes», ἀρχιερεύς «Hohepriester», πρεσβύτερος «Ältester», συνέδριον «Hoher Rat», ἑκατοντάρχης «Hauptmann», ἐκκλησία «Gemeinde», ἀπόστολος «Apostel».
- ἰδού ist in der Erzählung «siehe» / «lueg». In der direkten Rede bei Lukas und in der Apostelgeschichte nach der Zahl der Angesprochenen «sieh» / «seht», Mundart «lueg» / «lueged»; in den übrigen Büchern auch dort «siehe» / «lueg».
- πνεῦμα ἅγιον: mit Artikel «der Heilige Geist», ohne Artikel im Hochdeutschen «heiliger Geist»; Mundart nach [ZUERITUEUETSCH.md](ZUERITUEUETSCH.md).
- ἀδελφοί ist «Brüder und Schwestern», wo die ganze Gemeinde gemeint ist, in der Anrede und in der Erzählung («die Brüder und Schwestern»), mit Entscheid; «Geschwister» nur, wo der Satz die lange Form nicht trägt. «Brüder», wo nur Männer gemeint oder angesprochen sind, und für leibliche Brüder.
- ἔθνη ist «Völker», auch in Zitaten aus dem Alten Testament; «Heiden» nur, wo der Text selbst Nichtjuden im Gegensatz zu Israel meint, mit Entscheid. Einzahl ἔθνος «Volk»; «Nation», wo im selben Zusammenhang λαός «Volk» steht.
- Zitate aus dem Alten Testament folgen dem griechischen Wortlaut der Stelle, nicht dem hebräischen Text.

**Mundart:** [ZUERITUEUETSCH.md](ZUERITUEUETSCH.md) gilt vollständig. `buch_text.py` prüft gegen `scripts/mundart.py` und die strengere Liste in `scripts/authoring/lukas_einheitlich.py` und nennt die gültige Form. In neu gefassten Kapiteln gelten zusätzlich die «Formen und Wendungen für die Neufassung»; vor dem Gegenlesen `python3 scripts/mundart.py --neufassung <BUCH>` ausführen und die Stellen unter «ansehen» beurteilen. Eine neu festgelegte Form gilt für alle Bücher: Regel in [ZUERITUEUETSCH.md](ZUERITUEUETSCH.md) und `scripts/mundart.py`, dann `python3 scripts/authoring/mundart_angleichen.py` (Probelauf, schreibt nichts; mit `--zeige` jeder Vers vorher und nachher), die Fundstellen im Satz ansehen und erst danach mit `--schreibe` und gesetztem `BIBLE_REVISION_REASON` anwenden.

**Leitbegriffe über die Bücher hinweg** (redaktioneller Vorschlag vom 2026-12-27, fachlich nicht geprüft). Weil mehrere Bücher gleichzeitig entstehen, gelten diese Wiedergaben überall, wo der Satz sie trägt; Abweichungen mit Entscheid. «Hochdeutsch / Züritüütsch»; steht nur eine Form, ist sie in beiden gleich.

| Hebräisch | Wiedergabe |
|---|---|
| בְּרִית | Bund |
| חֶסֶד | Treue / Tröii; «Güte» / «Güeti» als andere Möglichkeit im Entscheid |
| צְדָקָה, צֶדֶק · מִשְׁפָּט | Gerechtigkeit / Grächtigkeit · Recht / Rächt |
| תּוֹרָה | Weisung / Wiisig; «Gesetz» / «Gsetz», wo die Sammlung der Gebote gemeint ist |
| רוּחַ · נֶפֶשׁ | Geist, Wind, Atem / Geischt, Wind, Aate · Leben, Seele, Person / Läbe, Seel, Person; je nach Zusammenhang, Leitwort im Entscheid nennen |
| עֹלָה · מִנְחָה · שְׁלָמִים · זֶבַח | Brandopfer · Speiseopfer, ausserhalb des Opferrechts Gabe / Gab · Gemeinschaftsopfer / Gmeinschaftsopfer · Schlachtopfer |
| חַטָּאת (Opfer) · אָשָׁם (Opfer) | Sündopfer · Schuldopfer |
| כִּפֶּר | Sühne schaffen / Süeni schaffe |
| טָהוֹר · טָמֵא · קָדוֹשׁ | rein · unrein · heilig |
| מִשְׁכָּן · אֹהֶל מוֹעֵד · אָרוֹן | Wohnung / Wohnig · Zelt der Begegnung / Zält vo de Begägnig · Lade / Lade |
| כֹּהֵן · לֵוִי | Priester / Prieschter · Levit |
| קָהָל · עֵדָה | Versammlung / Versammlig · Gemeinschaft / Gmeinschaft («Gemeinde» bleibt für ἐκκλησία) |
| פָּדָה · גָּאַל | loskaufen / loschaufe (Vorschlag 2026-12-28; 2. und 4. Mose haben noch «auslösen») · lösen / löse, von Gott gesagt erlösen / erlöse |
| גֵּר · גֹּאֵל · עֶבֶד | Fremder / Frömde · Löser · Knecht / Chnächt, in Rechtstexten Sklave / Sklav |
| יהוה צְבָאוֹת · אֲדֹנָי יהוה · מַלְאַךְ יהוה | JHWH der Heerscharen / JHWH vo de Heerschare · Herr JHWH · der Engel JHWHs / de Ängel vo JHWH |
| שְׁאוֹל · בָּמוֹת · חֵרֶם | Totenreich / Toteriich · Kulthöhen (Mundartform im ersten Buch festlegen, das sie braucht) · dem Bann weihen |
| גּוֹיִם · עַם | Völker · Volk |
| פֶּסַח · שַׁבָּת | Passa · Sabbat |
| כֹּה אָמַר יהוה | So spricht JHWH / So seit JHWH |
| הַמֶּלֶךְ דָּוִד (Titel mit Name) · … הַחִתִּי (Herkunft nach dem Namen) | König David, nach «mein Herr» und mit Beifügung mit Artikel («mein Herr, der König David») / de Chönig David · Urija, der Hetiter / de Urija, de Hetiter |

| Griechisch | Wiedergabe |
|---|---|
| δικαιοσύνη · δικαιόω | Gerechtigkeit / Grächtigkeit · gerecht sprechen / grächt spräche, mit Entscheid («gerecht machen») |
| πίστις · πίστις Χριστοῦ | Glaube · Glaube an Christus, mit Entscheid («Treue Christi») |
| χάρις · χάρισμα | Gnade / Gnad (als Dank «Dank») · Gnadengabe / Gnadegab |
| νόμος · σάρξ · πνεῦμα | Gesetz / Gsetz · Fleisch, mit Entscheid zur Bedeutung an der Stelle · Geist / Geischt |
| εὐαγγέλιον · δόξα | Evangelium · Herrlichkeit, auch Ehre / Ehr |
| σωτηρία · ἀπολύτρωσις · ἱλασμός, ἱλαστήριον | Rettung / Rettig · Erlösung / Erlösig · Sühne / Süeni |
| δοῦλος · διάκονος · ἐπίσκοπος | Knecht / Chnächt, in Haustafeln Sklave / Sklav · Diener, als Amt Diakon · Aufseher / Ufseher |
| ἅγιοι · ἐκκλησία · κοινωνία | die Heiligen / di Heilige · Gemeinde / Gmeind · Gemeinschaft / Gmeinschaft |
| κόσμος · αἰών · παρουσία | Welt / Wält · Weltzeit / Wältziit, in Formeln Ewigkeit / Ewigkeit · Kommen / Aachunft |
| συνείδησις · ἐπιθυμία · ὑπομονή · θλῖψις | Gewissen / Gwüsse · Begierde / Glüscht · Ausdauer / Usduur · Bedrängnis |
| μυστήριον · θηρίον · ἀρνίον | Geheimnis / Gheimnis · Tier · Lamm |

**Handschriften in Hinweisen.** Die Hinweise zu einer Lesart nennen, was in den Abschriften steht («Nach den CNTR-Transkriptionen lesen …»), nicht, was das Werkzeug zuordnen konnte. Sagt die maschinelle Zuordnung etwas anderes als die Abschrift, gilt die Abschrift; der Fehler im Werkzeug wird gemeldet und für alle Bücher behoben. In einer beschädigten Handschrift zählt nur, was erhalten ist: Wörter, die die Herausgeber ergänzt haben (`~`, `+`, vor allem in Papyri), und fehlende Buchstaben (`^`) sind kein Zeugnis. Das Arbeitsblatt setzt «(erg.)» hinter eine Handschrift, wenn an der Stelle mindestens ein Wort ergänzt ist; dann in der Abschrift nachsehen: Ist gerade das Wort erhalten, um das es geht, ist sie ein Beleg. Fehlt das Entscheidende, steht die Handschrift nicht in der Aufzählung, sondern wird eigens genannt («In 𝔓45 ist der entscheidende Wortlaut nur ergänzt.»).

**Bekannte Abweichungen im Bestand.** Das Arbeitsblatt zeigt, wie Wörter bisher wiedergegeben sind, auch wo der Bestand diesen Regeln noch nicht folgt. Es gilt die Regel:
- «heiliger Geist» trotz Artikel in [[JHN.14.26]], [[MAT.12.32]], [[MAT.28.19]]; «Geschwister» in Philipper, 1. und 3. Johannes; «Brüder» in [[MAT.23.8]] und [[JHN.21.23]].
- 15 von 112 Mundartkapiteln enthalten Formen, die die strengere Liste ablehnt («vilicht», «leged», «schnäll»).

## Dateien

| Ordner | Inhalt |
|---|---|
| `scripts/authoring/texte_daten/<BUCH>/` | `buch.json` (Grundentscheide, Leitbegriffe), je Kapitel `<KKK>.json` (Titel, Abschnitte), `<KKK>.de.json`, `<KKK>.gsw.json`; Format in `scripts/authoring/buch_text.py` |
| `scripts/authoring/kernanalysen_daten/` | `<BUCH>-<KKK>.json`, Buchebene `<BUCH>.json` |
| `scripts/authoring/zusammenfassungen_daten/` | ebenso |

## Erfahrungswerte

| Auftrag | Wörter | Bearbeiter | Dauer | Beobachtung |
|---|---|---|---|---|
| Lukas (2026-10-26, vor dieser Regelung) | 19 446 | 6 Bearbeiter zu rund 3200 Wörtern, 3 Prüfer | rund 1½–2 Stunden, nur Text und Gegenlesung | Kernanalysen und Vertiefung kamen später dazu; die Mundart wurde am 2026-11-21 ganz neu übersetzt |
| 1. Mose 1–27 (2026-12-27) | 10 265 | 5 Pakete zu 638 bis 2452 Wörtern, je ein Bearbeiter und ein Prüfer; Pakete 2–5 nebeneinander | rund 1¾ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket zu rund 2400 Wörtern: Text 25–29, Textprüfung 8–11, Verdichtung 12–15, deren Prüfung 4–10 Minuten. Die Textprüfung vermerkt 69 Änderungen im Hochdeutschen und 129 in der Mundart, die Prüfung der Verdichtung 160. Häufig: Mundartschreibung, falsche Versangaben durch die hebräische Zählung, fehlende Bewertung der UBS, Bericht statt Ankündigung, Deutung als Text. Die Grenzen passen. |
| 3. Mose (2026-12-27/28) | 11 950 | 6 Pakete zu 1040 bis 2456 Wörtern, je ein Bearbeiter und ein Prüfer, dazu eine Instanz für die Buchebene; Paket 1 bis nach der Textprüfung allein, dann höchstens vier Bearbeiter nebeneinander | rund 2 Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket zu rund 2000 bis 2450 Wörtern: Text 23–28, Textprüfung 8–14, Verdichtung 8–14, deren Prüfung 5–9 Minuten. Die Textprüfung vermerkt 59 Änderungen im Hochdeutschen und 148 in der Mundart, die Prüfung der Verdichtung 227. Häufig: Mundartschreibung, Vorschrift als Bericht wiedergegeben, unklar, wer «er» ist (Priester oder Opfernder), Bedingungen verschoben. Die Pakete brauchten am Schluss einen Durchgang für das ganze Buch, damit die Mundart überall gleich ist. |
| 4. Mose 1–36 (2026-12-27/28) | 16 413 | 8 Pakete zu 997 bis 2409 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 allein, dann höchstens 4 nebeneinander; eine weitere Instanz für die Buchebene | rund 2½ Stunden bis zum Zusammenführen, ohne Schlussprüfungen | Je Paket: Text 15–36, Textprüfung 6–10, Verdichtung 6–16, deren Prüfung 4–8 Minuten. Die Textprüfung und die Angleichung über das Buch vermerken 79 Änderungen im Hochdeutschen und 239 in der Mundart, die Prüfung der Verdichtung 230. Häufig: Befohlenes oder Angekündigtes als Bericht, ergänzte Begründungen («weil»), fehlende Glieder, Mundartformen, die `mundart.py` nicht meldet («will» statt «wott», «Eltischte», «drei»). Die Grenzen passen. |
| Apostelgeschichte (2026-12-27/28) | 18 412 | 9 Pakete zu 1735 bis 2486 Wörtern, je ein Bearbeiter und ein Prüfer, dazu eine Instanz für die Buchebene; Paket 1 bis nach der Textprüfung allein, dann höchstens vier Bearbeiter nebeneinander | rund 3¼ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 21–32, Textprüfung 10–13, Verdichtung 10–14, deren Prüfung 4–9 Minuten. Die Textprüfung vermerkt 128 Änderungen im Hochdeutschen und 229 in der Mundart, die Prüfung der Verdichtung 324. Häufig: Angaben zu Handschriften aus der maschinellen Zuordnung statt aus der Abschrift, Mundartschreibung, Vorwurf einer Figur als Tatsache, Zusätze wie «viele» oder «alle». Die Pakete brauchten am Schluss einen Durchgang für das ganze Buch, damit Begriffe und Mundart überall gleich sind. Die Grenzen passen. |
| 2. Mose (2026-12-27/28) | 16 714 | 8 Pakete zu 1008 bis 2427 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; eine weitere Instanz für die Buchebene | rund 3 Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über das Buch vermerken 67 Änderungen im Hochdeutschen und 226 in der Mundart, die Prüfung der Verdichtung 270. Häufig: Offenes in der Zusammenfassung festgelegt, Anweisungen als Bericht, «er» auf zwei Personen beziehbar, uneinheitliche Mundartschreibung zwischen den Paketen. Die Angleichung der Mundart über das ganze Buch lohnt sich vor der Verdichtung: Danach müssen betroffene Kernanalysen neu geprüft werden. |
| 1. und 2. Petrus, Judas, Offenbarung (2026-12-27/28) | 13 068 | 8 Pakete zu 459 bis 2416 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; eine weitere Instanz für die Buchebenen | rund 3 Stunden bis zum Zusammenführen, ohne Schlussprüfungen | Je Paket zu rund 2000 bis 2400 Wörtern: Text 23–32, Textprüfung 8–14, Verdichtung 10–16, deren Prüfung 4–7 Minuten. Die Textprüfung und die Angleichung über die Bücher vermerken 129 Änderungen im Hochdeutschen und 253 in der Mundart, die Prüfung der Verdichtung 181. Häufig: Mundartschreibung, Ankündigung als Bericht, unklare Fürwörter, fehlende Glieder in Reihen, Handschriften mit nur ergänztem Wortlaut als Zeugen. Die vier Bücher brauchten am Schluss je einen Durchgang für gleiche Wörter und Formen. Die Grenzen passen. |
| Römer, 1. und 2. Korinther (2026-12-27/28) | 18 340 | 8 Pakete zu 2024 bis 2455 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; eine weitere Instanz für die Buchebenen | rund 4 Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über die Bücher vermerken 163 Änderungen im Hochdeutschen und 366 in der Mundart, die Prüfung der Verdichtung 310. Häufig: Verknüpfungen, die der Text nicht hat («denn», «damit»), Fragen als Aussagen, unklare Fürwörter, «wir» zu eng gefasst, Angaben zu Handschriften ungenau, uneinheitliche Mundartschreibung. Lesarten-Hinweise erst nach der maschinellen Zuordnung der Handschriften schreiben und danach noch einmal vergleichen. Kommen während der Arbeit neue Regeln auf `main` dazu, früh zusammenführen. |
| Galater, Epheser, Kolosser, 1. und 2. Thessalonicher, 1. und 2. Timotheus, Philemon, Hebräer, Jakobus (2026-12-27/28) | 18 349 | 12 Pakete, je ein Bearbeiter und ein Prüfer; Galater bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; fünf weitere Durchgänge für die Buchebenen und die Zusammenfassungen darüber | rund 3½ Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über die Bücher vermerken 134 Änderungen im Hochdeutschen und 254 in der Mundart, die Prüfung der Verdichtung 484, davon 99 auf Buchebene. Häufig: eine Begründung («denn», «darum»), die der Text nicht hat; eine weggefallene Bedingung; unklar, wer handelt; Lesarten, deren Wortlaut in der Handschrift nur ergänzt ist. Zehn Bücher brauchen zehn Buchebenen; diese früh schreiben, sobald ein Buch geprüft ist, sonst stauen sie sich am Schluss. Neue Regeln anderer Aufträge vor der letzten Prüfung von `main` holen, damit nicht zweimal angeglichen wird. |
| 1. Mose 28–50 und Buchebene (2026-12-28) | 10 348 | 5 Pakete zu 1093 bis 2489 Wörtern, je ein Bearbeiter und ein Prüfer, höchstens vier nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte | rund 2 Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 23–31, Textprüfung 8–11, Verdichtung 12–16, deren Prüfung 6–10 Minuten. Textprüfung und Angleichung vermerken 55 Änderungen im Hochdeutschen und 113 in der Mundart, die Prüfung der Verdichtung 201. Häufig: Rede oder Zusage als Bericht, unklar, wen «er» meint, Zusätze wie «danach», fehlende Glieder in Reihen. Menschen und Orte vor der Prüfung der Verdichtung erfassen und verknüpfen: So werden die Verknüpfungen mitgeprüft, und die Kernanalysen gelten danach nicht als veraltet. Die Grenzen passen. |
| 5. Mose (2026-12-28) | 14 295 | 6 Pakete zu 2206 bis 2466 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte | rund 2½ Stunden bis zum Abschluss, ohne Schlussprüfungen | Paket 1: Text rund 30, Textprüfung 11, Verdichtung 18, deren Prüfung 11 Minuten; Prüfung der Buchebene 13 Minuten. Textprüfung und Angleichung vermerken 91 Änderungen im Hochdeutschen und 196 in der Mundart, die Prüfung der Verdichtung 321. Häufig: «sein» und «ihn» neben JHWH und Israel nicht eindeutig, Bedingung von Segen und Fluch weggelassen, Ankündigung als Bericht, «alle» für Aufgezähltes, Titel nach einer Lesart, die nicht im Lesetext steht. In den Gesetzen hilft eine Begriffsliste über alle fünf Bücher vor dem ersten Paket. Die Grenzen passen. |
| Josua, Richter (2026-12-28) | 19 936 | 10 Pakete zu 873 bis 2479 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebenen und für Menschen und Orte | rund 3 Stunden Arbeit bis zum Abschluss, ohne Schlussprüfungen und ohne einen Unterbruch des Internets von rund drei Stunden | Die Textprüfung vermerkt 109 Änderungen im Hochdeutschen und 228 in der Mundart, die Prüfung der Verdichtung rund 290. Häufig: ein Gefühl oder Grund, den der Text nicht nennt, eine Bedingung fehlt im Kurzsatz, Zahlen ohne ihre Angabe, Personeneinträge sagen mehr als der Text. Zwei Bücher mit gleichen Berichten (Jos 15 und Ri 1) in einem Auftrag lohnen sich: Der Wortlaut ist von Anfang an gleich. Menschen und Orte erst erfassen, wenn der Text gegengelesen ist. Die Grenzen passen. |
| 2. Samuel (2026-12-28/29) | 11 042 | 5 Pakete zu 2078 bis 2376 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte | rund 2½ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 22–30, Textprüfung 10–11, Verdichtung 12–17, deren Prüfung 6–12 Minuten; Gegenlesen der Menschen und Orte 15, der Buchebene 14 Minuten. Die Textprüfung vermerkt 78 Änderungen im Hochdeutschen und 148 in der Mundart, die Prüfung der Verdichtung rund 300. Häufig: Ankündigung oder Aussage einer Figur als Bericht des Erzählers, «sein» und «ihn» bei zwei möglichen Personen, rhetorische Frage als Aussage; bei Menschen Beweggründe ohne Stelle. Werden Menschen und Orte erst nach der Prüfung der Verdichtung verknüpft, gelten die Kernanalysen als geändert und müssen bestätigt werden; darum vorher verknüpfen. Die Grenzen passen. |
| 1. Samuel (2026-12-28/29) | 13 262 | 6 Pakete zu 2022 bis 2449 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte | rund 2¾ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 25–40, Textprüfung 9–11, Verdichtung 15–17, deren Prüfung 7–11 Minuten; Gegenlesen der Menschen und Orte 12, der Buchebene 11 Minuten. Die Textprüfung vermerkt 88 Änderungen im Hochdeutschen und 162 in der Mundart, die Prüfung der Verdichtung rund 250. Häufig: eine Drohung, ein Auftrag oder eine Zusage als Tat berichtet, ein Grund am falschen Verb, Zusätze wie «trotzdem», ein Fürwort oder Titel, der auf zwei Menschen passt, und Täter oder Gezähltes genauer benannt als im Text (Regel 28 in [VERDICHTUNG.md](VERDICHTUNG.md)). 1. und 2. Samuel entstanden gleichzeitig: Namen und Leitbegriffe waren vorher abgesprochen, gemeinsame Menschen führt zusammen, wer als zweiter nach `main` kommt; dazu gehört, im anderen Buch die Verknüpfungen auf die neuen Einträge nachzutragen. |
| 2. Könige (2026-12-28/29) | 12 282 | 6 Pakete zu 820 bis 2475 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte | rund 2¾ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 20–31, Textprüfung 5–13, Verdichtung 10–19, deren Prüfung 10–11 Minuten; Gegenlesen der Menschen und Orte 20, der Buchebene 10 Minuten. Textprüfung und Angleichung vermerken 99 Änderungen im Hochdeutschen und 186 in der Mundart, die Prüfung der Verdichtung 321. Häufig: Befehl oder Ankündigung als Bericht, «er» und «ihm» bei zwei Königen mit gleichem Namen, falsche Angaben in `omitted_de`, wo etwas steht. Die Rahmensätze der Könige vor dem ersten Paket festzulegen hat sich gelohnt: Sie waren von Anfang an gleich. Mundartformen, die `mundart.py` nicht meldet, erst nach allen Paketen über das ganze Buch angleichen. Die Grenzen passen. |
| 1. Könige (2026-12-28/29) | 13 140 | 6 Pakete zu 1600 bis 2495 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; eine weitere Instanz für die Buchebene, zwei für Menschen und Orte | rund 3¼ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 25–35, Textprüfung 9–12, Verdichtung 9–21, deren Prüfung 7–15 Minuten; Gegenlesen der Menschen und Orte 10–12 (zwei Instanzen nebeneinander), der Buchebene 11 Minuten. Die Textprüfung und die Angleichung über das Buch vermerken 70 Änderungen im Hochdeutschen und 163 in der Mundart, die Prüfung der Verdichtung rund 390. Häufig: Bedingung im Kurzsatz weggelassen, Grund oder Beweggrund, den der Text nicht nennt, «sein» bei zwei möglichen Personen, Zahlen einmal als Wort und einmal als Ziffer. Kommen während der Arbeit neue Regeln dazu, müssen fertige Pakete nochmals durchgesehen werden (hier 1–4). 1. Könige kam nach beiden Samuelbüchern: Fünf Einträge mit Zusätzen aus beiden Büchern waren zu vereinigen, ein doppelt erfasster Ort (Jesreel) zusammenzulegen. Die Grenzen passen. |
| Nehemia, Ester, Hiob (2026-12-28/29) | 16 701 | 9 Pakete zu 590 bis 2455 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; Buchebene sowie Menschen und Orte von einer weiteren Instanz gegengelesen | rund 3½ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Verdichtung 11–18, deren Prüfung 15–18 Minuten. Textprüfung und Angleichung vermerken 228 Änderungen im Hochdeutschen und 350 in der Mundart, die Prüfung der Verdichtung rund 620. Häufig, vor allem in den Reden Hiobs und seiner Freunde: rhetorische Frage oder Bedingung als Aussage, unklares «er» und «sein», Meinung eines Redners als Feststellung, «manche» oder «umstritten» ohne Quelle. Dichtung braucht je Vers mehr Entscheide als Erzählung (Hiob 630 auf 1070 Verse). Neue Mundartregeln während der Arbeit unterbrechen die anderen Bearbeiter: erst über den ganzen Bestand anwenden, dann ins Prüfwerkzeug aufnehmen. Den Lauf über das ganze Buch mit `BIBLE_CORE_CONFIRM=neu` statt `1`, sonst gelten fremde Kapitel als geprüft. |
| 1. Chronik (2026-12-31) | 10 749 | 5 Pakete zu 1955 bis 2245 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte | rund 2½ Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über das Buch vermerken 57 Änderungen im Hochdeutschen und 98 in der Mundart, die Prüfung der Verdichtung 227, davon ein Teil auf Buchebene. In Losreihen waren die Verse einer ganzen Reihe um eins verschoben. Häufig in den Entscheiden: ungenau, was Septuaginta und Vulgata wirklich haben, Belegstelle um einige Verse falsch, eine strittige Lesart im Entscheid besprochen, aber ohne Bewertung; im Lesetext: ein Name, der sich als falscher Fall lesen lässt («übertrug das Königtum David»), «sie» oder «jeder» mit falschem Bezug, Ordnungszahlen in Listen. Namen, Leitbegriffe und Parallelstellen aus Samuel, Könige und Josua waren vor dem ersten Paket festgelegt |
| 2. Chronik, Esra (2026-12-31) | 17 069 | 8 Pakete zu 1650 bis 2395 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene sowie für Menschen und Orte | rund 4 Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über die Bücher vermerken 115 Änderungen im Hochdeutschen und 208 in der Mundart, die Prüfung der Verdichtung 327. Häufig: Bedingung im Kurzsatz weggefallen, Zweck und Grund vertauscht («damit», «weil»), ein unklares «er» aufgelöst, Aussage in einem Schreiben oder einer Rede als Tatsache. Vor dem ersten Paket waren Namen, Leitbegriffe und Parallelstellen festgelegt; `scripts/parallelen.py` zeigt gleiche hebräische Wörter mit verschiedener Wiedergabe und hat das Suchen von Hand ersetzt. Mundartregeln, die während der Arbeit entschieden wurden, sind einmal am Schluss über beide Bücher angewendet worden (`scripts/authoring/mundart_angleichen.py`); danach müssen Kernanalysen und Zusammenfassungen neu bestätigt werden. Der Vorschlag für den Fall des Gottesnamens war bei 42 von 337 Versen falsch, meist Anrede und Dativ. Die Grenzen passen |
| Psalmen (2026-12-31) | 19 589 | 9 Pakete zu 1300 bis 2487 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene, für Menschen und Orte und für die Verweise anderer Bücher auf die Psalmen | rund 5¼ Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über das Buch vermerken 174 Änderungen im Hochdeutschen und 334 in der Mundart, die Prüfung der Verdichtung 1133. Häufig: rhetorische Frage oder Bitte als Aussage, Zitat ohne Sprecher, pauschal «zu Gott» statt je Vers, Wunsch oder Ankündigung (hebräische Zeitform) verschieden aufgelöst, «er» für Gott, König und Beter. Die Psalmen haben 568 Einheiten statt der üblichen 100 bis 150 je Auftrag; die Verdichtung und ihre Prüfung dauerten länger als der Text. Überschriften, feste Wendungen und der Wortlaut gemeinsamer Verse waren vor dem ersten Paket festgelegt; das hat sich gelohnt. Für Bücher mit vielen kurzen Einheiten wären höchstens 12 000 Wörter je Auftrag besser |
| Sprüche, Prediger, Hohelied (2026-12-31) | 11 153 | 6 Pakete zu 525 bis 2462 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebenen samt Buchgruppe und für Menschen und Orte | rund 3¼ Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über die Bücher vermerken 120 Änderungen im Hochdeutschen und 274 in der Mundart, die Prüfung der Verdichtung 467. Häufig: erfundener Zusammenhang zwischen Einzelsprüchen («aber», «denn»), Verse, die weder Moment noch als weggelassen vermerkt waren, Sprecher im Hohelied als sicher ausgegeben, Bedingung oder Frage als Aussage. Einzelsprüche zu verdichten dauert so lang wie das Übersetzen (Sprüche 23–31: Verdichtung 18, deren Prüfung 26 Minuten; Hohelied: Text 30, Textprüfung 12, Verdichtung 21, deren Prüfung 15). Buchregeln für jede Textart (Einzelspruch, Leitwort, Lied ohne Sprecher) vor dem ersten Paket festzulegen, hat sich gelohnt; die Regel zu «Eine Stimme» kam erst nach der Verdichtung und machte einen zweiten Durchgang nötig. Die Grenzen passen |
| Jeremia 1–28 (2026-12-31) | 10 676 | 5 Pakete zu 1157 bis 2456 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; eine weitere Instanz für Menschen und Orte; keine Buchebene (Teilbuch) | rund 2¾ Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 20 bis 32, Textprüfung 7 bis 14, Verdichtung 13 bis 21, deren Prüfung 11 bis 15 Minuten. Die Textprüfung und die Angleichung vermerken 103 Änderungen im Hochdeutschen und 240 in der Mundart, die Prüfung der Verdichtung 325. Häufig: Ankündigung als Bericht, «sie» oder «er» ohne Bezug, ergänztes «denn» oder «aber», Deutung als Text, offener Sprecher als sicher ausgegeben. Die Regeln für alle Prophetenbücher, Leitbegriffe und der Wortlaut wiederkehrender Wendungen waren vor dem zweiten Paket festgelegt; das hat sich gelohnt. Die Regel zum Sprecher in Titel und Zusammenfassung kam erst nach der Verdichtung; für Propheten gehört sie an den Anfang. Alle Sitzungen zusammen verbrauchten mit rund 16 Bearbeitern in 95 Minuten 85 % eines 5-Stunden-Fensters. Die Grenzen passen |
| Jesaja (2026-12-31) | 16 933 | 8 Pakete zu 386 bis 2486 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte; Wechsel der leitenden Sitzung nach der Übersetzung von 1–37 | rund 7 Stunden bis zum Abschluss, ohne Schlussprüfungen | Die Textprüfung und die Angleichung über das Buch vermerken 281 Änderungen im Hochdeutschen und 512 in der Mundart, die Prüfung der Verdichtung 803. Häufig: Aufforderung, Frage oder Zusage als Bericht, ergänztes «nun», «doch» und «denn», offener Sprecher als sicher ausgegeben, Weggelassenes nicht vermerkt. Stellenlisten für Leitwörter führte jedes Paket für sich; sie mussten am Schluss über das ganze Buch angeglichen werden, und danach waren die Prüfvermerke nachzuführen. Künftig vor der Verdichtung einmal je Buch festlegen. Die Übergabe zwischen zwei Sitzungen über `buch.json` ging ohne Verlust. Die Grenzen passen |
| Hesekiel (2026-12-31) | 18 731 | 9 Pakete zu 1669 bis 2386 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene und für Menschen und Orte; Wechsel der leitenden Sitzung nach der Übersetzung von 1–8 | rund 6 Stunden bis zum Abschluss, ohne Schlussprüfungen | Je Paket: Text 16 bis 34, Textprüfung 10 bis 14, Verdichtung 12 bis 20, deren Prüfung 7 bis 20 Minuten. Die Textprüfung und die Angleichung über das Buch vermerken 236 Änderungen im Hochdeutschen und 383 in der Mundart, die Prüfung der Verdichtung 622. Häufig: Vorwurf oder Ankündigung JHWHs als Tatsache, auch im Titel; ein «er», «du» oder «ihm» aufgelöst, das der Text offen lässt; ein Glied der Struktur weggelassen, ohne es zu vermerken; Zahl ohne ihre Einheit. In den Einträgen zu Menschen und Orten waren zwölf Sachfehler: Das Gegenlesen dort lohnt sich. Beim Vorschlag für den Fall des Gottesnamens war «des Herrn JHWH» immer falsch; «für» und «vor» mit dem Nominativ findet eine kurze Suche über den fertigen Satz. Leitbegriffe für den Bau in 40–48 legte das erste Paket fest, das zweite übernahm sie. Die Grenzen passen |
| Jeremia 29–52 (2026-12-31) | 11 160 | 5 Pakete zu 2144 bis 2389 Wörtern, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; je eine weitere Instanz für die Buchebene (alle 52 Kapitel) und für Menschen und Orte | knapp 4 Stunden bis zum Abschluss, ohne Schlussprüfungen; am Anfang wegen des Limits nur ein Bearbeiter | Textprüfung rund 12, Prüfung der Verdichtung 11 bis 17, Buchebene 13 Minuten. Die Textprüfung vermerkt 93 Änderungen im Hochdeutschen und 164 in der Mundart, die Prüfung der Verdichtung 326. Häufig: unklares «er» oder «sein» neben JHWH, Auftrag oder Ankündigung als Bericht, Weggelassenes falsch vermerkt. Die Regeln aus Jeremia 1–28 haben geholfen: weniger Änderungen am Text als dort. Auf der Buchebene war die Zeitfolge falsch, weil das Buch nicht nach der Zeit geordnet ist; dort hilft eine Liste nach Kapiteln. Einträge zu Orten, die gleichzeitig in Jesaja und Hesekiel entstanden, mussten beim Zusammenführen neu erzeugt werden. Die Grenzen passen |
| Klagelieder (2027-01-01) | 1540 | 1 Paket, ein Bearbeiter und ein Prüfer; je eine weitere Instanz für die Buchebene, Menschen und Gestalten beim Prüfer der Verdichtung | rund 2 Stunden bis zum Abschluss, ohne Schlussprüfungen | Textprüfung 13, Verdichtung 19, Prüfung der Verdichtung 17 Minuten. Die Textprüfung vermerkt 15 Änderungen im Hochdeutschen und 38 in der Mundart, die Prüfung der Verdichtung 49. Häufig: Rede über JHWH als Tatsache, hebräisches Perfekt als Gegenwart. Der Hinweis auf eine Einleitung der alten Übersetzungen fehlte im Werkzeug und war im Entwurf falsch |
| Daniel bis Maleachi, ohne Obadja und Jona (2026-12-31/2027-01-01) | 19 295 | 14 Pakete, je ein Bearbeiter und ein Prüfer; Paket 1 bis nach der Textprüfung allein, dann höchstens 4 nebeneinander; die Buchebene prüft, wer das letzte Paket des Buchs prüft; eine weitere Instanz für die Zusammenfassungen der Buchgruppen und des Alten Testaments | rund 12 Stunden bis zum Abschluss, ohne Schlussprüfungen, samt Wartezeiten wegen des Limits; drei Veröffentlichungen (v1.63, v1.68, v1.70) | Die Prüfung der Verdichtung vermerkt 838 Änderungen in 307 Kernanalysen. Häufig: Sprecher oder Angeredete genannt, die der Text offen lässt, Ankündigung als Bericht, Aussagen eines Buchs mehreren Büchern zugeschrieben, «jetzt» oder «dann» ohne Halt im Text. Kleine Bücher mit gleichen Wendungen brauchen eine gemeinsame Liste (`DAN/gemeinsam.json`, `DAN/wortlaut.json`), sonst weichen gleiche Sätze voneinander ab |
| **Mundart neu fassen:** Philipper, Obadja (2027-01-01) | 1917 | 2 Pakete (1626 und 291 Wörter), je ein Bearbeiter und ein Prüfer für den Text und für die Erklärtexte; dazu zwei Instanzen für den Blindvergleich und eine, die übernommene Wendungen gegenliest | rund 1½ Stunden mit Überführung, Werkzeug und Ergebnisdokument, ohne Schlussprüfungen | Philipper: Text 24, Textprüfung 9, Erklärtexte 11, deren Prüfung 10 Minuten; Obadja: 11, 6, 9 und 7. Der Aufwand hängt am Paket, nicht am Wort: Obadja brauchte fast so viele Tokens wie Philipper. Kleine Bücher darum zusammen in ein Paket. Zahlen und Hochrechnung: [MUNDARTPROBE-2027-01.md](MUNDARTPROBE-2027-01.md) |
| **Mundart neu fassen, erste Etappe:** Titus, 2. und 3. Johannes, Jona, Rut (2027-01-01) | 3106 | 3 Pakete (1123, 688 und 1295 Wörter; die drei Briefe zusammen), je ein Bearbeiter und ein Prüfer für den Text und für die Erklärtexte, höchstens 3 nebeneinander; Blindvergleich mit einem Abschnitt je Buch, zwei Instanzen | rund 1¼ Stunden ohne Überführung und Schlussprüfungen | Je Paket: Text 15 bis 23, Textprüfung 7 bis 9, Erklärtexte 14 bis 20, deren Prüfung 7 bis 8 Minuten, Blindvergleich 4. Jedes Paket brauchte rund 1,05 Mio. Tokens, unabhängig von der Grösse, zusammen mit dem Blindvergleich 3,5 Mio. Die Wochenlimite stieg von 76 auf 81 %, andere Sitzungen mitgezählt |
| **Mundart neu fassen:** Matthäus (2027-01-01) | 18 329 | 9 Pakete (Kapitel 1–5, 6–9, 10–12, 13–15, 16–19, 20–22, 23–25, 26–27, 28 samt Buchebene), je ein Bearbeiter und ein Prüfer für den Text und für die Erklärtexte, höchstens 3 nebeneinander; Blindvergleich mit einem Abschnitt, zwei Instanzen | rund 2¾ Stunden (Text 17.20 bis 19.10 Uhr, Bindewörter und Erklärtexte 21.00 bis 21.55 Uhr, nach den Commits), ohne Überführung und Schlussprüfungen | Erklärtexte, gemessen an den Paketen 7 bis 9: Anpassen 6 bis 7, Prüfen 3 bis 5 Minuten, je 130 000 bis 200 000 Tokens. |
| **Mundart neu fassen:** Markus (2027-01-02) | 11 286 | 5 Pakete (Kapitel 1–4, 5–7, 8–10, 11–13 samt Buchebene, 14–16), je ein Bearbeiter und ein Prüfer für den Text und für die Erklärtexte, höchstens 3 nebeneinander; Blindvergleich, Lesung des ganzen Buchs und Nachprüfung durch weitere Instanzen | Text 14 bis 20 Minuten je Paket, dessen Prüfung 5 bis 7; Erklärtexte 7 bis 10, deren Prüfung 4 bis 6 | Tokens je Paket: Text 80 000 bis 340 000, Prüfung 70 000 bis 350 000, Erklärtexte 270 000 bis 330 000, deren Prüfung 210 000 bis 260 000; zusammen rund 5,4 Millionen. 593 von 1032 Erklärtexten geändert, die Prüfung berichtigte davon und dazu 99. Arbeitsblätter statt Projektdateien: Jeder Bearbeiter schreibt nur seine eigene Datei, die leitende Sitzung überträgt alles auf einmal und prüft jeden Text gegen `data/`. Zuerst in einer Kopie laufen lassen: So fiel auf, dass drei Werkzeuge der Vertiefung 30 Datensätze auf alte Mundartformen zurückgesetzt hätten. |
| **Mundart neu fassen:** Apostelgeschichte (2027-01-02) | 18 412 | 9 Pakete (Kapitel 1–3, 4–6, 7–8, 9–11, 12–14, 15–17, 18–20, 21–24, 25–28; die Buchebene beim letzten), je ein Bearbeiter und ein Prüfer für den Text und für die Erklärtexte, höchstens 3 nebeneinander; Blindvergleich, Lesung des ganzen Buchs und Nachlesung der zuletzt geänderten Verse durch weitere Instanzen | Text 13 bis 21 Minuten je Paket, dessen Prüfung 5 bis 9, zusammen gut zwei Stunden; Erklärtexte 3 bis 6, deren Prüfung 2 bis 6 | Tokens je Paket: Text 64 000 bis 358 000, Prüfung 54 000 bis 356 000, Erklärtexte 187 000 bis 306 000, deren Prüfung 158 000 bis 304 000; zusammen rund 8,7 Millionen. 329 von 415 Erklärtexten geändert (ohne Vertiefung, die es zu diesem Buch noch nicht gibt), die Prüfung berichtigte 68. Häufig: unklares «er», «ihn», «di beide», weil die Mundart lange Sätze teilt. Die Satzgrenze der Zusammenfassungen (höchstens 3 mehr als im Hochdeutschen) von Anfang an in den Auftrag schreiben und `pruefe` mitzählen lassen: In Paket 3 waren 10 von 11 zu lang. Nach dem Lesetext auch `menschen.py` laufen lassen: Es zitiert Verse aus `data/`. |
| **Mundart neu fassen:** Lukas (2027-01-02) | 19 446 | Text in 10, Erklärtexte in 8 Paketen (Kapitel 1–2, 3–5, 6–8, 9–11 samt Vaterunser, 12–15, 16–19, 20–22, 23–24 samt Buchebene), je ein Bearbeiter und ein Prüfer, höchstens 3 nebeneinander; Blindvergleich, Lesung des ganzen Buchs und Nachprüfung durch weitere Instanzen | Text 8 bis 22 Minuten je Paket, dessen Prüfung 3 bis 6; Erklärtexte 8 bis 12, deren Prüfung 3 bis 6 | Tokens je Paket, wo vollständig gezählt: Text 210 000 bis 350 000, Prüfung 240 000 bis 370 000, Erklärtexte 260 000 bis 370 000, deren Prüfung 190 000 bis 280 000; zusammen rund 10 Millionen. 1014 von 1649 Erklärtexten geändert, die Prüfung berichtigte davon und dazu 109. Häufig bei der Prüfung: «er» oder «si» ohne klaren Bezug, lange Ketten mit «und» oder Strichpunkt, ein Bezugssatz am falschen Wort. Die Kapitelzusammenfassung steht in Lukas in der Texteinheit des ganzen Kapitels, nicht unter `SUM-CH-…`. Zitate aus dem eigenen Buch in anderen Büchern waren mit sieben Texten wenig. |
| **Mundart neu fassen:** Johannes (2027-01-02) | 15 625 | Zwei Sitzungen: Die erste fasste Kapitel 1–13, die zweite liess 11–13 gegenlesen und fasste 14–21 in 3 Paketen (14–17, 18–20, 21). Erklärtexte in 6 Paketen (Kapitel 1–4, 5–8, 9–12, 13–17, 18–19, 20–21 samt Buchebene), je ein Bearbeiter und ein Prüfer, höchstens 3 nebeneinander; Blindvergleich mit einem Abschnitt, zwei Instanzen; Lesung des ganzen Buchs | Zweite Sitzung: Text 7 bis 15 Minuten je Paket, dessen Prüfung 3 bis 7; Erklärtexte 7 bis 18, deren Prüfung 3 bis 10 | Tokens je Paket, zweite Sitzung: Text 100 000 bis 325 000, Prüfung 110 000 bis 330 000, Erklärtexte 50 000 bis 340 000, deren Prüfung 100 000 bis 365 000; zusammen rund 4,3 Millionen. 863 von 1251 Erklärtexten geändert, die Prüfung berichtigte 135. Zwei Prüfer fanden Zusammenfassungen mit zu vielen Sätzen: Die Satzzahl (`zusammenfassungen.py`) schon beim Schreiben prüfen. Beim Übertragen eine Stelle im Hochdeutschen mitgeändert, weil beide Sprachen gleich lauteten; der Vergleich in der Kopie fand sie. |
