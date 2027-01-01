# Zwei Textquellen geprüft: Handschriften aus Münster und Aleppo-Codex

Level Bible übersetzt das Neue Testament nach dem griechischen Text SBLGNT und das Alte nach dem hebräischen WLC (Codex Leningradensis). Geprüft wurde, ob zwei weitere freie Quellen etwas bringen: die Handschriften-Datenbank der Universität Münster (NTVMR) und der Aleppo-Codex, eine hebräische Handschrift um 930. Der Grundtext bleibt in jedem Fall derselbe.

**Stand:** Alle Adressen wurden am 2027-01-01 abgerufen, sofern nichts anderes steht. Es wurde nichts importiert. Messungen sind maschinell; eine fachliche Prüfung hat nicht stattgefunden. Was nicht belegt werden konnte, heisst «ungeprüft».

## Auf einen Blick

| Quelle | Dürfen wir? | Was käme neu dazu? | Aufwand | Empfehlung |
|---|---|---|---|---|
| **Münster (NTVMR)**: Abschriften griechischer Handschriften des Neuen Testaments | **Noch nicht ab Münster.** Laut zwei Fachartikeln CC BY 4.0 (frei mit Namensnennung), am Ort selbst nicht nachgelesen. Massenabfragen will Münster nur nach Absprache. Eine aufbereitete Kopie Dritter steht frei zum Herunterladen | Viele Handschriften für Matthäus, Markus und die Apostelgeschichte, grob 100 bis 140 je Buch statt heute 18 bis 48, meist aus dem Mittelalter. Keine Änderung am Bibeltext | Mittel: ein Download von 479 MB, neuer Importer, neue Anzeige | **Teilweise, später.** Zuerst Apostelgeschichte und Markus, aber erst, wenn die App Handschriften in dieser Zahl zeigen kann |
| **Aleppo-Codex** über «Miqra al pi ha-Masora» (MAM) | **Ja.** CC BY-SA 4.0, am Ort der Daten gelesen | Fast nur andere Schreibweisen. In Josua, Jesaja und Psalmen zusammen an zwei Stellen ein anderes Wort: Jesaja 27,2 und Psalm 68,27 (bei uns 68,26) | Klein: 13 MB | **Als Text lassen.** Es ist eine heutige Edition, keine Abschrift des Codex. Die zwei Stellen lassen sich auch so zitieren |
| *Zusätzlich gefunden:* **Paulusbriefe aus Birmingham (IGNTP)** | **Ja.** CC BY 4.0, am Ort der Daten gelesen | Römer 166, Galater 226, Epheser 163 Handschriften statt heute 18, 10 und 10 | Klein bis mittel: 69 MB, Format ähnlich wie beim vorhandenen Johannes-Import | **Bringt mehr als beide.** Vor Münster aufnehmen |

**Wichtig für die Reihenfolge:** 231 Handschriften des Johannesevangeliums liegen seit Dezember 2026 im Repo, und die App zeigt sie noch nicht (Quellenkatalog, `SRC-IGNTP`). Solange diese Anzeige fehlt, bringt jede weitere Handschrift den Lesenden nichts.

```
1. Anzeige für viele Handschriften bauen (Johannes ist schon da)
2. Römer, Galater, Epheser aus Birmingham
3. Apostelgeschichte und Markus aus Münster (nach Antwort des INTF oder über die Kopie auf Zenodo)
```

---

## 1. Münster: New Testament Virtual Manuscript Room (NTVMR)

Betrieben vom Institut für Neutestamentliche Textforschung (INTF) der Universität Münster.

### 1.1 Recht

| Teil | Befund | Beleg | Folge für uns |
|---|---|---|---|
| **Transkriptionen** | «free to download under a Creative Commons CC BY 4.0 license» (Fachartikel 2021; einer von 2025 verlinkt dieselbe Lizenz). Das INTF selbst habe ich dazu nicht gelesen. Am Ort der Daten **ungeprüft**, weil wir die Adresse nicht automatisch abfragen | [Digital Orientalist 2021-04-02](https://digitalorientalist.com/2021/04/02/introduction-to-the-ntvmr/), [2025-04-29](https://digitalorientalist.com/2025/04/29/exploring-the-new-testament-virtual-manuscript-room-api/) | Nach Bestätigung `data/` |
| **Schnittstelle (API)** | «The web-service API is not for search-engine crawling … Bulk data consumers: please contact the INTF, or use the documented exports rather than walking the API.» Für alle Programme gesperrt: `/community/vmr/api/`; Wartezeit 10 Sekunden | [robots.txt](https://ntvmr.uni-muenster.de/robots.txt) | **Nicht verwenden ohne Zusage** |
| **Gesamtexport** | Die robots.txt nennt «documented exports». Wo sie liegen, habe ich nicht gefunden | wie oben | Beim INTF erfragen |
| **Apparat der Editio Critica Maior (ECM)** | Frei lesbar, aber «Urheberrechtsschutz» (InC 1.0). Gelesen am Beispiel der Offenbarung; übrige Bände ungeprüft | [UB Wuppertal, ECM VI](https://elekpub.bib.uni-wuppertal.de/ubwhs/content/titleinfo/8166792) | Nur zitieren |
| **Bilder** | Je Bibliothek verschieden. Für Mikrofilmbilder der Bodleian nennt ein Suchauszug CC BY-NC; **ungeprüft** | [Bodleian-Blog](https://blogs.bodleian.ox.ac.uk/theconveyor/bodleian-manuscripts-on-the-new-testament-virtual-manuscript-room/) | Nur verlinken |

**Widerspruch:** Die Lizenz würde das Herunterladen erlauben, die robots.txt verlangt für Massenabfragen eine Absprache. Beides gilt: Die Lizenz regelt die Nutzung der Texte, die robots.txt den Zugang zum Server.

### 1.2 Ersatz für die Schnittstelle: Datensatz auf Zenodo

Die Hochschule Wismar und die Universität Rostock haben die TEI-Dateien von INTF und IGNTP gesammelt, in Verse zerlegt und veröffentlicht: [A Corpus of Biblical Names in the Greek New Testament, Version 4](https://zenodo.org/records/15789063) (2025-07-02, CC BY 4.0, DOI 10.5281/zenodo.15789063). `verses.csv` ist 479,4 MB gross.

- **Was es ist:** eine Ableitung Dritter, kein Bestand, den das INTF selbst veröffentlicht. Massgeblich bleiben die Originaldateien in Münster.
- **Rechtlicher Vorbehalt:** Die Lizenz gilt für den Datensatz. Ob das INTF der Weitergabe zugestimmt hat, ist **ungeprüft**.
- **Nicht übernehmen:** Das zugehörige [GitHub-Repo](https://github.com/chr-werner/SemDH2024-GreekNewTestamentNames) enthält auch Verse aus NA28 und ECM. Diese Texte sind geschützt.

### 1.3 Was es ist

Transkriptionen einzelner Handschriften, am Bild abgeschrieben, zum Teil von Freiwilligen. Für die Apostelgeschichte sind es dieselben Transkriptionen, die der ECM zugrunde liegen; Fehler werden laufend korrigiert ([Paulson, Classics@18](https://classics-at.chs.harvard.edu/classics18-paulson/)). Lücken können mit Text aus NA28 ergänzt sein (`<supplied source="na28">`). Solche Ergänzungen gehören nicht zur Handschrift und müssten beim Import entfallen.

### 1.4 Umfang

**Gesamtbestand**, Stand 2024-03-05 ([Werner u. a. 2024, CEUR 3724](https://ceur-ws.org/Vol-3724/paper6.pdf)): 1617 TEI-Dateien von INTF und IGNTP zusammen.

| Art | Handschriften im Katalog | Seiten im Katalog | davon transkribiert |
|---|---|---|---|
| Papyri | 136 | 1351 | 95,5 % |
| Majuskeln | 290 | 26 812 | 25,7 % |
| Minuskeln | 2901 | 1 318 117 | 3,4 % |
| Lektionare | 2498 | 802 998 | 0,4 % |

**Je Buch:** Eine genaue Zählung für alle 27 Bücher ist ohne Zusage des INTF oder ohne den Download nicht möglich. Ersatzweise habe ich 100 gleichmässig verteilte Ausschnitte zu 900 Byte aus `verses.csv` gelesen. 98 waren auswertbar: 50 mit Quelle INTF, 48 mit Quelle IGNTP. Daraus folgt eine **Hochrechnung mit grosser Unsicherheit**, keine Zählung:

| Buch | Bei uns (CNTR und IGNTP) | davon mit mindestens der Hälfte der Verse | INTF, hochgerechnet auf vollständige Abschriften | In den Ausschnitten gesehene INTF-Handschriften | davon nicht bei uns |
|---|---|---|---|---|---|
| Matthäus | 48 | 5 | 141 ± 33 | 18 | 16 |
| Markus | 18 | 6 | 99 ± 35 | 8 | 8 |
| Lukas | 29 | 6 | 7 ± 7 | 1 | 0 |
| Johannes | 242 | 154 | kein Treffer | 0 | – |
| Apostelgeschichte | 18 | 5 | 142 ± 34 | 17 | 15 |
| Offenbarung | 13 | 3 | 41 ± 29 | 2 | 2 |
| Übrige Bücher | 4 bis 18 | 2 bis 5 | nicht aussagekräftig (höchstens 1 Treffer je Buch) | 4 | 2 |

- **Kontrolle der Methode:** Für die IGNTP-Texte ergibt sie beim Römerbrief 175 ± 58 und beim Epheserbrief 163 ± 94. Veröffentlicht sind 166 und 163.
- **Lukas und Johannes:** Hier bringt Münster nach der Stichprobe kaum etwas. Johannes haben wir über IGNTP.

### 1.5 Qualität und Form

| Frage | Original in Münster (TEI-XML) | Kopie auf Zenodo (CSV) |
|---|---|---|
| Lücken, unsichere Buchstaben | Eigene Auszeichnung, laut Code der Zenodo-Kopie | Erhalten, z. B. `[gap-unclear-1-υ]`, `[gap-supplied-unspecified-1-ε]` |
| Korrektoren | Nach Händen getrennt | Eigene Zeile je Hand (`firsthand`, `corrector1` …) |
| Zeilen, Seiten, Satzzeichen | Vorhanden | Entfernt |
| Abgekürzte heilige Namen | Ausgezeichnet | Nicht mehr markiert |
| Zahlen | Teils als `<num>` ausgezeichnet | `<num>` entfernt. Offenbarung 13,18 (666 oder 616) ist damit unsicher |
| Fehlerhafte Dateien | 41 von 1617 (2,5 %), alle vom INTF | Ob sie fehlen, ist ungeprüft |
| Verszählung | – | `B01K10V1`, also Buch, Kapitel, Vers. Zuordnung zu unserer Zählung ungeprüft |
| Prüfstand je Handschrift | Ungeprüft | Nicht angegeben |

Belege: Code der Kopie in `notebooks/TEIFile.py` (GitHub-Repo oben), eigene Ausschnitte aus `verses.csv`, Fehlerzahl aus dem CEUR-Artikel.

### 1.6 Nutzen an neun bekannten Stellen

Für Münster ist das **ohne Zusage oder Download nicht prüfbar**. Messbar sind unser heutiger Bestand und für Römer 5,1 die Birminghamer Daten, die zeigen, was ein solcher Zuwachs bringt.

| Stelle | Frage | Unsere Zeugen heute | Mit zusätzlichen Handschriften |
|---|---|---|---|
| Mk 1,41 | Jesus «hatte Mitleid» oder «wurde zornig» | 6: Mitleid 01, 02, 03, 04, 032; zornig 05 | nicht prüfbar |
| Mk 16,9–20 | Langer Schluss | 6: vorhanden 02, 04, 05, 032; fehlt 01, 03 | nicht prüfbar |
| Lk 22,43–44 | Engel und Blutschweiss (V. 43) | 8: vorhanden 01, 05; fehlt 02, 03, 029, 032, P69, P75 | nicht prüfbar |
| Joh 7,53–8,11 | Ehebrecherin | 87 (7,53) und 93 (8,11), meist IGNTP | kaum Zuwachs, Johannes ist schon da |
| Apg 8,37 | Bekenntnis des Äthiopiers | 5: fehlt in 01, 02, 03, 04, P45 | nicht prüfbar |
| **Röm 5,1** | «wir haben» (ἔχομεν) oder «lasst uns haben» (ἔχωμεν) Frieden | 5: ἔχωμεν 01\*, 02, 03, 04; ἔχομεν 0220 (unsicher) | **137 Zeugen: 83 ἔχομεν, 54 ἔχωμεν** (Birmingham, erste Hand) |
| 1Thess 2,7 | «Kinder» oder «freundlich» | 5: Kinder 01, 03, 04, P49; freundlich 02 | nicht prüfbar |
| 1Joh 5,7–8 | Dreifaltigkeits-Zusatz | 3: alle ohne Zusatz (01, 02, 03) | nicht prüfbar |
| Offb 13,18 | 666 oder 616 | 5: 666 in 01, 02, P47; 616 in 04, P115 | nicht prüfbar; in der Zenodo-Kopie fehlen Zahlzeichen |

**Was Römer 5,1 zeigt:** Heute sieht es aus, als stünde eine unsichere Handschrift gegen vier. Mit 137 Zeugen wird sichtbar, dass die Mehrheit «wir haben» liest. Das entscheidet nicht, was ursprünglich ist, macht die Streitfrage aber ehrlicher sichtbar. Der Lesetext ändert sich dadurch nicht.

### 1.7 Aufwand

| Posten | Grösse |
|---|---|
| Download | 1 Datei, 479,4 MB (Zenodo); ab Münster unbekannt |
| Im Repo nach Aufbereitung, nur INTF-Teil | Geschätzt rund 95 MB für alles; Apostelgeschichte rund 33 MB, Markus rund 15 MB (rund 230 Byte je Vers, gemessen an unseren Beständen). Zum Vergleich: heute CNTR und IGNTP zusammen 55 MB |

Schritte:
1. Lizenz beim INTF bestätigen lassen, Quellenkatalog und `LIZENZEN.md` nachführen.
2. Importer für die CSV-Datei schreiben (`scripts/import_igntp.py` liest TEI und ist auf Johannes ausgelegt). Ergänzungen entfernen, Hände trennen, Doppelte gegen CNTR und IGNTP abgleichen.
3. Je neue Handschrift einen `witness`-Datensatz mit Alter und Ort anlegen. Diese Angaben stehen nicht in der Versdatei und brauchen eine eigene Quelle.
4. Anzeige in der App: nach Lesart und Jahrhundert gruppiert statt als Liste einzelner Handschriften. Heute liest die App dafür nur die CNTR-Dateien (`scripts/lesefluss_welt.py`).
5. Validator und Tests erweitern.

### 1.8 Empfehlung

**Teilweise, später: zuerst Apostelgeschichte, dann Markus, dann Matthäus.** In der Apostelgeschichte und bei Markus haben wir je nur 18 Zeugen, davon 5 bzw. 6 mit mindestens der Hälfte der Verse. Die Schnittstelle bleibt bis zu einer Zusage tabu.

**Stärkstes Gegenargument:** Die Handschriften bis etwa 400 n. Chr. haben wir über CNTR schon. In den Ausschnitten waren die neuen Zeugen überwiegend Minuskeln, also Handschriften ab dem 9. Jahrhundert. Viele davon bieten nach gängiger Auffassung denselben byzantinischen Text (hier nicht gemessen). Sie ändern keinen Vers der Übersetzung, kosten aber Platz, Pflege und eine neue Anzeige. Wer die Lage einer Stelle verstehen will, ist mit einem Satz und dem Link auf die ECM vielleicht besser bedient.

### 1.9 Was die Anfrage an das INTF klären soll

Ergänzung zu Entwurf 2 in [ANFRAGEN.md](ANFRAGEN.md) (Versand zurzeit ausgesetzt):
1. Gilt CC BY 4.0 für alle Transkriptionen, auch für jene der ECM und der Freiwilligen?
2. Wo liegen die in der robots.txt genannten «documented exports»? Gibt es einen Gesamtexport der TEI-Dateien?
3. Falls nicht: Dürfen wir einmalig abrufen, und in welchem Tempo?
4. Gibt es eine Liste der veröffentlichten Transkriptionen je Buch mit Prüfstand?
5. Ist das INTF mit der Nutzung des Zenodo-Datensatzes einverstanden?
6. Wie sollen Ergänzungen aus NA28 behandelt werden?
7. Welche Namensnennung ist gewünscht, und wohin melden wir Fehler?

---

## 2. Aleppo-Codex über «Miqra al pi ha-Masora» (MAM)

### 2.1 Recht

| Frage | Befund | Beleg |
|---|---|---|
| Lizenz der Daten | «All of the material is available under the CC-BY-SA 4.0 license»; Namensnennung «Hebrew Wikisource» mit Link auf die Projektseite | [LICENSE.md bei den Daten](https://github.com/bdenckla/MAM-basics/blob/main/MAM-parsed/LICENSE.md) |
| Wikisource | «free and open license for public use (CC-BY-SA)», auch für Einleitung und Dokumentation | [Abstract](https://en.wikisource.org/wiki/User:Dovi/Miqra_according_to_the_Masorah/Introduction/Abstract) |
| Sefaria | «CC-BY-SA» | [API-Angabe zu Josua](https://www.sefaria.org/api/texts/versions/Joshua) |
| Herunterladen | Als Dateien auf GitHub veröffentlicht, keine Schnittstelle nötig | [MAM-basics](https://github.com/bdenckla/MAM-basics) |

**Kein Widerspruch beim Text.** GitHub zeigt für das Repo GPL-3.0 an; das gilt nur für den Programmcode (`DATA-LICENSES.md`). Ausgenommen sind Bildausschnitte und einzelne Beidateien. **Folge:** `data/` wäre möglich, als eigene Schicht mit CC BY-SA 4.0.

### 2.2 Was es ist

**Eine Edition, keine Abschrift.** Die Herausgeber nennen sie «reader's edition based on the Aleppo Codex and related manuscripts». Der Text stützt sich je nach Bibelteil auf verschiedene Handschriften:

| Teil | Woher der Text kommt |
|---|---|
| Tora | Buchstaben nach jemenitischen Torarollen, Vokale und Akzente auf Basis des Codex Leningradensis |
| Propheten und Schriften, wo der Aleppo-Codex erhalten ist | Aleppo-Codex; an unklaren Stellen entscheiden die Herausgeber |
| Propheten und Schriften, wo er fehlt | Codex Leningradensis, nach Masora und weiteren Handschriften korrigiert |

Belege: Einleitung [Kapitel 4](https://github.com/bdenckla/MAM-basics/blob/main/in/mam-intro-edition/english/ch4.mediawiki) und Kapitel 5 im selben Ordner. Wo der Codex fehlt, hängt MAM also an derselben Handschrift wie unser WLC und ist dort kein unabhängiger Zeuge.

### 2.3 Umfang: was vom Codex erhalten ist

15 208 von 23 202 Versen sind erhalten (rund 66 %), 21 teilweise, 7973 fehlen ([Übersicht](https://bdenckla.github.io/MAM-basics/near-aleppo/coverage-and-status.html); hebräische Zählung).

| Ganz verloren | Teilweise verloren |
|---|---|
| Genesis bis Numeri, Obadja, Jona, Haggai, Klagelieder, Kohelet, Ester, Daniel, Esra, Nehemia | Dtn 1,1–28,16; 2Kön 14,21–18,13; Jer 29,9–31,34 und Teile von 32; Am 8,13–9,15; Mi 1,1–5,1; Zef 3,20; Sach 1,1–9,17; Ps 15,1–25,1; Hld ab 3,11 |

### 2.4 Qualität und Form

- **Dateien:** 24 JSON-Dateien, zusammen 13,06 MB (Stand Commit `a73973a`, 2026-12-31). Das Format ist laut Beschreibung «not yet stable».
- **Textnoten:** Abweichende Handschriften stehen mit Siglen direkt beim Wort, auf Hebräisch. Die englische Übersetzung der Noten ist ein KI-Entwurf ohne menschliche Prüfung.
- **Ketiv und Qere** (geschriebene und gelesene Form) sind getrennt ausgezeichnet.
- **Zweifel am Codex:** rund 25 Stellen in den erhaltenen Teilen, an denen ein Buchstabe oder eine Worttrennung unsicher ist (Kapitel 5). In unserer Stichprobe weicht MAM bei Jos 8,8 und 10,14 bewusst vom Codex ab.
- **Verszählung:** drei Fassungen verfügbar. In der Stichprobe deckungsgleich mit WLC; in Josua 21 fehlen MAM zwei Verse (siehe unten).

### 2.5 Nutzen, gemessen

Verglichen wurden die Konsonanten von WLC und MAM, ohne Vokale und Akzente.

| Ausschnitt | Verse | Wörter | Abweichende Stellen | davon nur mit oder ohne Vokalbuchstabe (ו, י) | Übersetzung ändern? |
|---|---|---|---|---|---|
| Josua 1–10 | 256 | 4458 | 4 | 3 | nein |
| Jesaja 1–20 | 381 | 4794 | 7 | 6 | nein |
| Psalm 1–30 | 406 | 3371 | 9 | 7 | nein |
| **Zusammen** | **1043** | **12 623** | **20** | **16** | **0** |

Die übrigen vier: Jos 10,24 und Ps 8,4 (Vokalbuchstabe א oder ה), Jes 9,6 und Ps 9,1 (Worttrennung). Die Stellen Ps 17,12; 22,3; 24,6 liegen in der Lücke des Codex und sagen nichts über ihn aus. Bei den Vokalen fand ich 14 weitere Unterschiede, keinen mit erkennbar anderem Sinn.

Drei Stellen berühren den Wortlaut, ohne eine Änderung zu verlangen: Jes 20,2 («deine Füsse» oder «dein Fuss»), Ps 8,4 («Werke» oder «Werk deiner Finger»; wir haben schon «das Werk») und der Titel Ps 9,1.

**Zusätzlich die drei Bücher ganz** (4476 Verse, rund 46 600 Wörter), weil die Dateien ohnehin vorlagen: rund 140 abweichende Stellen, davon rund 115 reine Schreibweisen mit ו oder י. Drei sind für Lesende von Belang:

| Stelle | WLC | MAM | Unser Stand |
|---|---|---|---|
| **Jes 27,2** | «lieblicher Weinberg» (חמד) | «Weinberg voll Wein» (חמר) | Die Anmerkung nennt «voll Wein» als andere Möglichkeit, aber nicht, dass MAM so liest. Auch die Jesajarolle aus Qumran hat ר |
| **Ps 68,27** (bei uns 68,26) | JHWH | «Herr» (אדני) | Nicht erwähnt |
| **Jos 21,36–37** | vorhanden | fehlen | Schon richtig behandelt: Die Verse stehen in ⟦ ⟧ |

Alle drei Stellen liegen in erhaltenen Teilen des Codex. Am Bild der Handschrift habe ich sie nicht geprüft.

### 2.6 Aufwand

| Variante | Umfang | Zu bauen |
|---|---|---|
| Ganzer Text als zweite hebräische Schicht | 13 MB Download, im Repo geschätzt ähnlich viel | Importer für das Vorlagenformat, Abgleich der Verszählung, Lücken des Codex je Vers, Lesarten-Ansicht für das Alte Testament |
| Nur die Abweichungen zum WLC | Unter 1 MB (geschätzt) | Vergleichsskript, kleine Datei je Buch, Hinweis beim Vers |
| Nur Jes 27,2 und Ps 68,27 in der Anmerkung nennen | Nichts herunterzuladen | Zwei Anmerkungen über das übliche Werkzeug ergänzen |

### 2.7 Empfehlung

**Als Text lassen.** In der verlangten Stichprobe ändert sich an der Übersetzung nichts, und MAM ist keine Abschrift des Codex. Sinnvoll ist die kleinste Variante: die zwei Stellen in der Anmerkung nennen, mit MAM als Edition zitiert. Die Abweichungsliste lohnt sich erst, wenn es eine Lesarten-Ansicht für das Alte Testament gibt.

**Stärkstes Gegenargument:** Der Aleppo-Codex gilt als der genauere Zeuge. Gegen die Masora hat er in den Propheten unter 10 Schreibabweichungen, der Leningradensis rund 280 (MAM-Einleitung, Kapitel 4, nach Breuer). Die Daten sind klein, frei und ohne Anfrage nutzbar, und Jes 27,2 zeigt, dass in den noch nicht verglichenen Büchern weitere solche Stellen liegen können.

---

## 3. Gibt es etwas Besseres?

**Ja, für das Neue Testament: die Paulusbriefe des International Greek New Testament Project (IGNTP)** im Forschungsarchiv der Universität Birmingham. In [QUELLEN.md](QUELLEN.md) steht IGNTP nur mit «v. a. Johannes».

| Brief | Handschriften | davon nicht bei uns | Synopse (XML) | Quelle, alle CC BY 4.0 |
|---|---|---|---|---|
| Römer | 166 | 149 | 37 MB | [1111](https://edata.bham.ac.uk/1111/) |
| Galater | 226 | 209 | 20 MB | [1107](https://edata.bham.ac.uk/1107/) |
| Epheser | 163 | 151 | 12 MB | [1109](https://edata.bham.ac.uk/1109/) |

Jede Datei beruht auf zwei unabhängigen Abschriften, die am Bild abgeglichen wurden. Im Repo ergäbe das höchstens rund 31 MB. Weitere Paulusbriefe sind laut Suchauszug in Arbeit oder verfügbar (ungeprüft, Seite nicht erreichbar).
**Altes Testament:** nichts Vergleichbares gefunden. [Digital Kennicott](https://www.digitalkennicott.unito.it/) (Varianten aus über 600 Zeugen) ist in Arbeit und nennt keine Datenlizenz.

---

## 4. Was abgerufen wurde

97 protokollierte Abrufe, zusammen 8,6 MB, in einem temporären Ordner ausserhalb des Repos. Keine Konten, Formulare oder Mails.

- **Münster:** ein einziger Abruf, die robots.txt. Keine Schnittstelle, keine Transkription.
- **Zenodo:** Ein Abruf ging an `/api/records/12723324`, bevor ich gelesen hatte, dass die robots.txt diesen Pfad sperrt. Ich habe ihn nicht wiederholt. Danach lehnte Zenodo insgesamt sechs Abrufe wegen zu vieler Anfragen ab (429); nach dem letzten habe ich aufgehört. Eine grössere Stichprobe fehlt deshalb.
- **Nicht erreichbar oder gesperrt, nicht umgangen:** itseeweb.cal.bham.ac.uk, epistulae.org, nakala.fr, hdl.handle.net (keine Antwort); research.birmingham.ac.uk, pure-oai.bham.ac.uk (403); web.archive.org (429).

**Zur Zahl der neuen Handschriften in Abschnitt 3:** Ergänzungsblätter und Lektionar-Abschnitte derselben Handschrift zusammengezählt (Römer 162, Galater 217, Epheser 160 eigenständige Nummern), dann gegen unsere CNTR-Zeugen verglichen.

## 5. Nebenbefunde im eigenen Bestand (nichts geändert)

1. **[QUELLEN.md](QUELLEN.md)** empfiehlt im Abschnitt zur Reihenfolge die «NTVMR-API (CC BY 4.0) für konkrete Zeugenbelege». Das widerspricht der robots.txt.
2. **Quellenkatalog:** `SRC-NTVMR` gilt als frei, obwohl die Lizenz nicht am Ort gelesen ist. `SRC-ALEPPO-MIQRA` steht unter «Handschriften», ist aber eine Edition.
3. **WLC-Tokens:** In den verglichenen Kapiteln fehlt an 33 Wortenden der Leerschlag im Feld `after`, zum Beispiel `TOK-WLC-JOS-004-008-006`. Ob es die Anzeige stört, ist ungeprüft.
