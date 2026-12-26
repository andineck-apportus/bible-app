# Probe «Lesefluss»: lesen, navigieren, eintauchen, markieren

Stand 2026-12-26. Branch `ui-zoom-lesefluss`, aufgebaut auf `ui-zoom-eintauchen`. Eigene Seite `build/bible/lesen.html` neben der App
und neben «Eintauchen» (`zoom.html`), damit sich die Fassungen vergleichen lassen. Probe für Markus; sie öffnet jedes Buch mit
Bibeltext. Nicht mit Leserinnen und Lesern geprüft.

## Auftrag (Andi Neck, 2026-12-26, zusammengefasst)

Einfache Bedienung mit Lesefluss; im Lesen bleibt Navigieren möglich, Kontext bleibt draussen. BibleProject auf Buch und Testament
gross, Bild als Übersicht und Film gleich dort. Keine alten Bilder auf Abschnitt und Vers. Die Struktur des Abschnitts behalten.
Vers für Vers lesen, Unterschiede der Lesarten direkt beim Vers. Kontext immer auf derselben Seite. Eigene Farben und Notizen
anstelle des Kontexts.

## Regeln der Oberfläche

1. **Der Text steht links, der Kontext immer rechts.** Man liest von links; beim Öffnen des Kontexts bleibt die Lesestelle stehen.
   Ab 820 px zwei Spalten (Desktop, Tablet). Schmal eine Spalte: der Kontext ist auf jeder
   Leseebene dasselbe Blatt von unten (Rückmeldung Andi Neck 2026-12-26). Es beginnt zu, geht mit «Kontext» oder «Notizen» in der
   Leiste unten auf, lässt sich am Griff gross und klein ziehen und schliesst durch Herunterziehen, Kreuz oder denselben Knopf. Die
   Leiste unten bleibt dabei sichtbar; in Abschnitt und Vers weicht sie auch beim Scrollen nicht. Offen bleibt es beim Blättern.
2. **Lesen heisst: nur der Text.** Ein Buch ist ein durchgehender Strom. Merkbild, Hintergrund und Zeichen für Lesarten erscheinen
   erst mit «Kontext». Eigene Markierungen bleiben sichtbar und lassen sich unter «Aa» ausblenden, ebenso Verszahlen und Zwischentitel.
3. **Der Ort steht immer oben** und öffnet den Navigator (Buch, Kapitel, Abschnitt, Suche). Auch beim Lesen.
4. **Eintauchen durch Antippen:** Zwischentitel → Abschnitt, Vers → «In den Vers eintauchen». Der Pfeil nach oben führt zur selben Stelle zurück.
5. **BibleProject über die ganze Breite**, auf Buch und Testament. Der Film-Knopf ist ohne Scrollen sichtbar; der Film läuft an der
   Stelle des Bildes. Das Bild lässt sich vergrössern. Unverändert und mit Hinweis ([LIZENZEN.md](../LIZENZEN.md)).
6. **Keine gemalten Bilder auf Kapitel, Abschnitt und Vers.** Der Abschnitt zeigt sein Merkbild aus der Kernanalyse.
7. **Lesarten beim Vers:** beide Fassungen untereinander, das Abweichende hervorgehoben, dazu die Zahl der gedruckten Ausgaben. Kleine
   Unterschiede sind zugeklappt. Die Zahl meint Ausgaben, nicht Handschriften, und das steht dabei. Fehlt ein Vers in der
   Grundausgabe ganz (z. B. [[MRK.7.16]]), steht im Text «[–]», und der Vers sagt, welche Ausgaben ihn haben.
8. **Stifte:** acht Farben mit eigenem Namen, fünf davon zu Beginn aktiv. Markiert werden ganze Verse (antippen) oder einzelne Worte
   (Text auswählen). Breit stehen die Stifte direkt an der gewählten Stelle, schmal unten beim Daumen. Derselbe Stift nochmals nimmt die Farbe weg. Notizen stehen rechts anstelle des Aufbaus.

## Grenzen

- Markierungen und Notizen liegen nur im Browser des Geräts (localStorage). Mitnehmen geht mit einer Datei («Sichern»). Ein Abgleich
  zwischen Geräten bräuchte ein Konto oder einen Dienst; das ist nicht entschieden.
- Die Poster von BibleProject gibt es zum Einbinden nur englisch; sie sind rund 2,5 bis 5 MB gross und laden beim Öffnen der Seite.
- Viele Merkbilder enthalten noch ganze Sätze statt weniger Worte.
- Geprüft in Chromium mit nachgestellten Berührungen (`scripts/test_lesefluss.cjs`); nicht auf echten Geräten, nicht mit
  Bildschirmleser, Vorlesen nicht nach Gehör. Braucht einen Browser mit `light-dark()` (Safari ab 17.5, Chrome ab 123, Firefox ab 120).

## Bauen und ansehen

    python3 scripts/build_zoom.py         # einmal: App, Pakete, Zwischendaten
    python3 scripts/build_lesefluss.py    # danach, in Sekunden
    python3 -m http.server -d build/bible 8765   # http://localhost:8765/lesen.html
