# Pakete der App: laden, Sprachen, offline

**Stand 2026-12-27: umgesetzt.** Regeln der Oberfläche dazu: [LESEFLUSS.md](LESEFLUSS.md), Regeln 46, 51, 66 und 67.

## Kurz

- Zuerst kommt nur der **Lesetext** des Buchs. **Kontext** und **Urtext** folgen je Kapitel, wenn man sie anschaut.
- Jede **Sprache** ist ein eigenes Paket. Wer Hochdeutsch liest, lädt nichts von Züritüütsch.
- **Besuchtes** bleibt auf dem Gerät. Ganze Sprachen lädt man in den Einstellungen auf Wunsch.
- Die **nicht kommerzielle Schicht** bleibt in eigenen Paketen und in einem eigenen Speicher.

## Vom Datensatz zum Paket

```mermaid
flowchart LR
  D["data/, data-nc/"] --> A["scripts/app_pakete.py<br>scripts/lesefluss_welt.py"]
  A --> Z["build/buecher/<br>vollständig je Buch,<br>nicht veröffentlicht"]
  Z --> T["scripts/build_app.py<br>teilen()"]
  T --> P["build/bible/<br>Pakete der App"]
```

`teilen()` übernimmt nur Felder, die die App zeigt. Braucht die App ein weiteres Feld, gehört es dort in die Liste (`KONTEXT` bzw. Urtext-Teil).

| Paket | Inhalt | Wann es lädt |
|---|---|---|
| `index.html` | Programm, Navigation, Fassungen aller Pakete | immer |
| `l/<Sprache>/common` | Verzeichnis: Abschnitte mit Titel, Zusammenfassungen von Buch bis Bibel | beim Start |
| `l/<Sprache>/<BUCH>` | Lesetext, Datum jeder Fassung, Verse mit wichtiger Lesart | Buch öffnen |
| `k/<BUCH>.<Kapitel>` und `l/<Sprache>/k/…` | Hintergrund, Befunde, Deutungen, Fragen, Aufbau, Querverweise; dazu der Sprachteil | Kontext offen |
| `k/<BUCH>.0` | Menschen je Vers, Zahl der übrigen Namen je Vers, Hintergrund zum ganzen Buch | «Damals», Wege |
| `u/<BUCH>.<Kapitel>` und `l/<Sprache>/u/…` | Wörter, Lesarten, Handschriften; dazu Wortzuordnung und Vergleich | Vers offen |
| `n/<BUCH>.<Kapitel>` | Rollen vom Toten Meer (nicht kommerziell) | Vers offen |
| `w/…` | Menschen, Orte, Zeit, Pläne, Arbeitsweise | wo sie vorkommen |
| `w/zeiten` | «Menschen › Zeiten»: Könige, Propheten und das Programm der Ansicht selbst (11 kB) | Ansicht öffnen |
| `w/namen` | Die übrigen Menschen mit Namen (`data/name-registers/NAMEREG-MENSCHEN.json`) und das Programm dazu (`namen.js`, 87 kB) | «Alle Namen», einer dieser Menschen, «Weitere Namen» beim Vers, Suche, Tafel eines Verwandten |
| `o/pakete` | Grösse jedes Pakets | «Offline lesen» offen |

**Wortzuordnung** in `l/<Sprache>/u/…`, je Vers und Wortnummer, hinten gekürzt: `[Wiedergabe, Nummer des Worts, zu dem es gehört (0: es selbst), Grund, Zeile in heisst, [andere Sprache, Wortlaut]]`. Was Wörter ohne eigenes Wort sonst heissen, steht einmal je Kapitel in `heisst`: `[Art, Wiedergabe, weitere …]`. Die Namen der Arten (`wortarten.json`) liegen in der Seite.

**Kapitelgrenzen:** Ein Abschnitt liegt immer ganz im Kontext-Paket des Kapitels, in dem er **beginnt**. Der Urtext richtet sich nach dem Kapitel des Verses.

## Fassungen und Zwischenspeicher

- Jede Adresse trägt die Prüfsumme (`?v=…`). Gleiche Adresse heisst gleicher Inhalt; Pakete dürfen darum unbegrenzt gespeichert bleiben.
- Alle Kapitel eines Buchs teilen je Art eine Prüfsumme. Ändert sich ein Kapitel, gelten alle Kapitel dieses Buchs in dieser Art als neu. Das hält die Startseite klein.
- `index.html`, `sw.js` und `manifest.webmanifest` fragt der Browser jedes Mal nach.
- Passt der Aufbau der Pakete nicht mehr zu früheren, `FORMAT` in `scripts/build_app.py` erhöhen: Geräte verwerfen dann ihren Speicher.

## Offline

`app/lesefluss/sw.js` behält, was die Seite holt, und gibt es ohne Netz heraus. Er lädt nichts von sich aus. `app/lesefluss/offline.js` ist die Stelle in den Einstellungen.

| Speicher | Inhalt | Geleert durch |
|---|---|---|
| `level1-seite` | die Seite selbst | neue Fassung |
| `level1-gelesen` | besuchte Pakete und Schriften | «Leeren», neue Fassung |
| `level1-offline` | auf Wunsch Geladenes | «Entfernen», neue Fassung |
| `level1-nc` | nicht kommerzielle Pakete, besucht oder geladen | wie oben, immer getrennt |

- Die Stufen bauen auf dem Lesetext auf: Kontext und Urtext nehmen ihn mit.
- `k/`, `u/` und `w/` gelten für alle Sprachen. Sie gehen erst weg, wenn keine geladene Sprache sie mehr braucht.
- Eine frühere Fassung wird erst gelöscht, wenn die neue da ist.
- Notizen und Markierungen liegen im localStorage und bleiben unberührt.
- Bilder und Filme von BibleProject werden nie gespeichert.

## Eine neue Sprache

1. Übersetzungsschicht anlegen ([DATENMODELL.md](DATENMODELL.md)).
2. Eintrag in `app/lesefluss/sprachen.json` und Kurzname in `scripts/fassungen.py` (`KURZ`). Der Bau bricht ab, wenn sie nicht zusammenpassen.

Mehr braucht es nicht: Hat eine Sprache erst einzelne Bücher, zeigt die App nur diese.

## Messwerte (gepackt, 27.12.2026)

| | vorher | nachher | ganze Bibel, geschätzt |
|---|---|---|---|
| Startseite | 351 kB | 149 kB | rund 160 kB |
| Verzeichnis der Sprache | in der Startseite | 23 kB | 110 bis 150 kB |
| Erste Ansicht Markus 4 | 1703 kB | 215 kB | rund 340 kB |
| Erste Ansicht Matthäus 5 | 2330 kB | 244 kB | rund 370 kB |
| Einen Vers öffnen | im Buch enthalten | 13 bis 18 kB | gleich |

**Nachgemessen am 31.12.2026** (30 221 von 31 102 Versen): Verzeichnis der Sprache 161 kB, Startseite 157 kB, erste Ansicht Markus 4 361 kB. Das Verzeichnis wächst mit jedem übersetzten Buch; für die ganze Bibel sind rund 367 kB zu erwarten. Die Grenze in `scripts/test_app.cjs` (Teil `laden`) liegt darum seit v1.66 bei 375 statt 360 kB. Kleiner würde die erste Ansicht, wenn die Buchzusammenfassungen (gepackt rund 40 kB) erst auf der Buchseite geladen würden.

**Nachgemessen am 2.1.2027** (ganze Bibel): Markus 4 auf Züritüütsch lag nach der Neufassung bei 375,1 kB, weil dort mehr Anmerkungen beim Vers stehen. Der Bau lässt darum die Kommentare aus `stil.css` weg (2,9 kB); jetzt sind es rund 372 kB, die Grenze bleibt bei 375. Viel Platz ist das nicht: Als Nächstes kämen die Buchzusammenfassungen oder die Kommentare im Programm (28 kB ungepackt).

**Urtext mit Angabe zu jedem Wort (v1.95, 2.1.2027):** alle Urtextpakete zusammen 3966 → 4069 kB (Hochdeutsch) und 3777 → 3881 kB (Züritüütsch), im Mittel 0,1 kB je Kapitel. Die erste Ansicht von Markus 4 wächst um 2,2 kB, auf 372,4 und 373,4 kB. Bis zur Grenze bleiben 1,6 kB: Vor der nächsten grösseren Ergänzung sollten die Kommentare im Programm wegfallen.

**Apostelgeschichte auf Züritüütsch neu (v1.96, 2.1.2027):** Die erste Ansicht von Markus 4 bleibt bei 372,4 kB (Hochdeutsch) und 373,4 kB (Züritüütsch), die Grenze von 375 kB ist eingehalten. Reicht der Platz einmal nicht mehr, sparen die reinen Kommentarzeilen im Programm gepackt rund 9 kB.

**Nach der Neufassung von Lukas (v1.97, 2.1.2027):** Die erste Ansicht von Markus 4 liegt bei 373,4 kB (Hochdeutsch) und 374,4 kB (Züritüütsch), 1,0 kB mehr als zuvor; bis zur Grenze bleiben 0,6 kB. Nach derselben Rechnung, aber nicht begrenzt, liegen Kapitel mit viel Kontext rund 30 kB höher: Lukas 22 bei rund 405 und 407 kB, Matthäus 5 bei rund 403 kB. Die Kommentarzeilen im Programm wegzulassen brächte rund 9 kB.

Ohne Schriften (einmalig bis 250 kB). Hochgerechnet nach Versen (4215 von 31 102) bzw. Kapiteln (112 von 1189). Eine ganze Sprache offline wären rund 1,5 MB Lesetext, 11 MB Kontext und 12 MB Urtext.

## Grenzen

- **Dateizahl:** Cloudflare Pages nimmt im freien Tarif höchstens 20 000 Dateien je Seite und 25 MiB je Datei. Die ganze Bibel braucht rund 3400 gemeinsame Dateien und 4900 je Sprache: 2450 für die App und 2450 für die Textschnittstelle ([SCHNITTSTELLE.md](SCHNITTSTELLE.md)). Das reicht für drei Sprachen (vor der Schnittstelle für sechs). Der Bau bricht vorher ab. Danach: bezahlter Tarif (100 000 Dateien) oder kleine Kapitel zusammenlegen.
- **Suche im Text:** findet nur Bücher, die schon offen waren. Eine Suche über die ganze Bibel braucht ein eigenes Register.
- **Prüfung:** Laden, Sprachtrennung und Offline prüft `scripts/test_app.cjs` (Teile `laden` und `offline`) in Chromium. Safari, Firefox und echte Geräte sind nicht geprüft.

## Ansehen und prüfen

    python3 scripts/build_app.py
    BIBLE_APP_NO_NC=1 python3 scripts/build_app.py   # ohne nicht kommerzielle Schicht
    node scripts/test_app.cjs laden,offline          # Voraussetzung: Playwright
    LESEN_WARTE=250 node scripts/test_app.cjs kontext   # langsames Netz: jede Datei kommt 250 ms später

Prüfungen lesen den Inhalt eines Reiters erst, wenn nichts mehr lädt (`reiter` in `scripts/test_app.cjs`). Sonst hängt das Ergebnis davon ab, wie schnell der Rechner ist.
