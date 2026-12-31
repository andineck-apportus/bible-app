# Zugänge: eine Stelle, fünf Wege

Stand 2026-12-27. Prototyp, seit 2026-12-27 auf `main`, noch nicht mit Leserinnen und Lesern erprobt. Quelle: `app/lesefluss/wege.js`,
Pfade: `app/lesefluss/pfade.json`, Arbeitsweise: `PROC-WEGE` ([PROZESSE.md](PROZESSE.md)).

## Auftrag (Andi Neck, 2026-12-27, zusammengefasst)

Prüfen, wie die App die verschiedenen Arten des Bibellesens und die Übergänge zwischen ihnen gut, modern und auf neue Art unterstützt.
Zugänglichkeit, gute Bedienung und Freude am Entdecken stehen im Vordergrund. Ein Lernmodus im Stil von Duolingo ist eine Idee, keine
Vorgabe. Die App fragt zuerst nach dem Hintergrund und bietet dann Passendes an, statt sich auf eine Zielgruppe festzulegen.

## Was die Recherche ergab

Es gibt viele Methoden (Lectio Divina, ignatianische Betrachtung, induktives Studium, Västerås-Methode, Bibelteilen, SOAP und HEAR …),
aber nur wenige Grundbewegungen: still werden, genau hinsehen, den Zusammenhang klären, antworten, etwas mitnehmen, zusammen lesen.
Die Methoden unterscheiden sich vor allem darin, womit sie beginnen. Schwierig ist meist nicht die Methode, sondern der Anfang (was lese
ich, wie lange) und der Übergang (ich habe eine Frage, wo gehe ich hin).

## Verglichene Lösungen

| Lösung | Dafür | Dagegen | Entscheid im Prototyp |
|---|---|---|---|
| Getrennte Modi für die ganze App | klar abgegrenzt | man wählt, bevor man den Text kennt; Wechsel heisst neu anfangen | nein |
| Ein Lernspiel wie Duolingo als Kern | tiefe Schwelle, macht Spass | Ruhe, Gebet und Anwendung passen nicht in Punkte; Serien erzeugen Druck | nur als ein Weg («Entdecken»), ohne Punkte |
| Knöpfe für jede Methode | vollständig | Fachnamen schrecken ab, Überladung | nein; Methoden stecken in den Schritten |
| **Eine Stelle, fünf Wege** | man bleibt beim Text und wechselt die Art, nicht den Ort | braucht gute Übergänge | **gebaut** |

## Die fünf Wege

Jeder Weg geht bei jedem Abschnitt mit Bibeltext (549). Er zeigt eine Sache auf einmal; die Knöpfe stehen immer am selben Platz.

| Weg | Schritte | Herkunft |
|---|---|---|
| **Still werden** | ankommen, hören, ein Wort finden, Stille, nochmals hören, antworten | Lectio Divina |
| **Entdecken** | raten, lesen, Aufgaben, in eigenen Worten erzählen | Abrufen und verteiltes Wiederholen |
| **Verstehen** | drei Zeichen setzen (? ! →), wer, wo, wann, Hintergrund, eigene Fragezeichen, Aufbau, Deutungen, ein Satz | Västerås-Methode, induktives Studium |
| **Mitnehmen** | lesen, worum es damals ging, eine Frage, danken, bitten, fragen oder tun, ein kleiner Schritt | HEAR, Luthers vierfaches Bedenken |
| **Zusammen** | reihum lesen, ein Wort nennen, Stille, reden, mitnehmen | Bibelteilen |

**Übergänge.** Am Schluss jedes Weges stehen zwei andere Wege zur selben Stelle, jeweils mit einem Grund («Was steckt hinter diesen
Worten?»). Wer in «Verstehen» einen Pfeil setzt, bekommt zuerst «Mitnehmen» angeboten. Ein Fragezeichen führt zum Hintergrund genau dieses
Verses. Aus dem Lesen öffnet «Wege» (Taste W) die fünf Türen zum Abschnitt, den man gerade liest, und führt wieder dorthin zurück.

## Verschiedene Menschen

Drei Fragen, freiwillig und jederzeit änderbar: Wie vertraut ist dir die Bibel? Was suchst du? Wie viel Zeit passt dir meistens?

| Antwort | Wirkung |
|---|---|
| Noch kaum | leichte Texte zum Einstieg, weniger Antworten zur Wahl, keine Fachansicht zum Aufbau, keine Verszahlen beim Lesen |
| Von früher | bekannte Geschichten, bei denen man leicht etwas überliest |
| Gut | ein ganzes Buch, dazu Aufbau und Deutungen |
| Ich gebe sie weiter | Texte fürs Gespräch, Ablauf mit Text, Hintergrund und Fragen zum Kopieren |
| Was du suchst | bestimmt den vorgeschlagenen Weg; das zuerst Gewählte zählt am meisten |
| Zeit | bestimmt Zahl der Schritte und Aufgaben |

Die Antworten sperren nichts. Alles bleibt für alle erreichbar.

## Was trägt und was bewusst fehlt

- **Pfade:** fünf kurze Auswahlen und jedes Buch als Pfad. Eine Pause ändert nichts, der Platz bleibt.
- **Deine Spur:** zeigt, wo man schon war, ohne Prozentzahl und ohne Rangliste.
- **Weisst du es noch?** Eine Stelle kommt nach 1, 3, 7, 14, 30 und 60 Tagen wieder, je nach eigener Einschätzung. Niemand fällt auf null zurück.
- **Kleiner Schritt:** Ein Vorsatz erscheint leise auf der Startseite. «Loslassen» ist gleich gross wie «Getan».
- **Keine** Punkte, Serien, Herzen, Mahnungen oder Vergleiche mit anderen. Beten und Stille werden nie bewertet.
- **Keine** Versprechen zu Gesundheit oder Wirkung.

## Regeln für Aufgaben

1. Gefragt wird nur, was im Text oder in den hinterlegten Verknüpfungen (Menschen, Orte, Zeit) steht, nie Glaube oder Deutung.
2. Genau eine Antwort ist richtig. Falsche Antworten stehen nicht im Abschnitt.
3. Falsche Namen sind Menschen, die im Buch oft vorkommen, keine aus Stammbäumen.
4. Nach der Antwort steht, woran man sie erkennt. Falsch heisst «Nicht ganz», mit der richtigen Antwort.
5. Verfehltes kommt im selben Weg einmal wieder, höchstens drei Aufgaben.
6. Jeder Abschnitt hat mindestens eine Aufgabe. Nur ein Abschnitt aus einem einzigen Vers darf ohne bleiben, wenn der Vers keine hergibt (die Lobsprüche in [[PSA.41.13]] und [[PSA.89.52]]); auf das Lesen folgt dann gleich das Erzählen.

## Daten und Schutz

Antworten, Spur, Wiederholungen und Vorsätze liegen nur in diesem Browser und lassen sich unter «Wege» löschen. Eigene Worte werden als
normale Notiz am Vers gespeichert. «Sichern» nimmt alles mit; beim Einlesen wird die Datei geprüft. «Link teilen» enthält nur die Stelle.

## Geprüft und nicht geprüft

Geprüft in Chromium (`scripts/test_app.cjs`, Teile `wege`, `wegeSchmal`, `wegeAlleDe`, `wegeAlleGsw`): alle Wege bei allen Abschnitten,
Bedienung mit Tastatur, 375 und 320 Pixel Breite (320 mit grosser Schrift), Tippflächen ab 44 Pixeln, reduzierte Bewegung. Kontraste hell
und dunkel wurden an Beispielen gemessen.

Nicht geprüft: echte Geräte, Bildschirmleser, Klang von Vorlesen und Schlusston, ob die Wege Menschen wirklich helfen, fachliche Richtigkeit
von Fragen und Erklärungen. In Züritüütsch ist die Bedienung der Wege noch hochdeutsch, wie in der übrigen App.

## Offene Fragen an den Herausgeber

1. Gefallen Namen und Zahl der fünf Wege?
2. Soll der Einstieg mit den drei Fragen auf der Startseite bleiben oder dezenter werden?
3. Stimmt die Auswahl der Pfade?
4. Soll es Erinnerungen geben? Sie bräuchten eine Erlaubnis und einen Dienst; im Prototyp gibt es keine.

## Vorschlag für die Erprobung

Fünf bis acht Menschen mit verschiedenem Hintergrund, je zwanzig Minuten am eigenen Gerät: Einstieg finden, einen Weg gehen, zu einem
zweiten wechseln. Beobachten: Wo stocken sie? Finden sie zurück? Nehmen sie einen Übergang? Nach einer Woche fragen, was geblieben ist.
