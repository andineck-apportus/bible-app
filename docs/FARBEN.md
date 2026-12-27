# Farben: Leuchtlinie statt dunkler Fläche

Stand 2026-12-27. Anlass: Rückmeldung von Andi Neck, dass dunkel getönte Flächen (vor allem Orange) und
gedämpfte Farben nicht zum Lesen einladen. Umsetzung: `app/lesefluss/stil.css` (`--l-…` Linie, `--t-…` Schrift und Zeichen).

## Was Studien sagen

Eine eindeutige Antwort für Bibeltext im dunklen Modus gibt es nicht. Vier Arbeiten, im Volltext nachgelesen, geben aber eine Richtung:

| Arbeit | Befund | Grenze |
|---|---|---|
| [Palmer und Schloss 2010](https://palmerlab.berkeley.edu/pdf/Palmer%26Schloss%282010%29.pdf) | Kräftige Farben gefielen besser als helle und gedämpfte. Dunkles Orange (Braun) und dunkles Gelb (Oliv) gefielen deutlich weniger als andere Orange- und Gelbtöne. Dunkles Rot und dunkles Grün gefielen dagegen besser als andere Rot- und Grüntöne. | 48 Personen, Farbfelder ohne Text |
| [Wilms und Oberfeld 2018](https://www.staff.uni-mainz.de/oberfeld/downloads/Wilms-Oberfeld2018_Article_ColorAndEmotionEffectsOfHueSat.pdf) | Kräftige und helle Farben wurden am angenehmsten bewertet, regen aber auch stärker an. | 62 Personen, Farblicht statt Bildschirmtext |
| [Rello und Bigham 2017](https://www.changedyslexia.org/publications/pdfs/2017-ASSETS-Good%20Background%20Colors.pdf) | Auf Pfirsich, Orange und Gelb wurde schneller gelesen als auf Blaugrau, Blau und Grün. | 341 Personen, 89 mit Legasthenie; nur schwarze Schrift auf hellem Grund |
| [Reinecke und Gajos 2014](https://wildlab.cs.washington.edu/Publications_files/ReineckeCHI2014.pdf) | Am besten gefiel mittlere bis eher hohe Farbigkeit; Alter und Bildung verschieben das etwas. | rund 40 000 Personen, erster Eindruck von Websites |

Daraus folgt: Nicht Orange ist das Problem, sondern Orange, das in eine dunkle Fläche gemischt wird. Es wird zu Braun. Und weil kräftige
Farben auch anregen, gehören sie an den Rand, nicht hinter den Text. Dass Neon-Rahmen besser wirken, ist damit nicht belegt; das ist
unser Schluss und muss sich beim Lesen zeigen.

## Regeln

1. **Leuchtfarben nie in dunkle Flächen mischen.** Farbe steht als Rahmen, Linie, Punkt oder Zeichen. Voll gefüllt ist nur, was klein ist
   und gerade zählt (die gewählte Station im Stammbaum, eine Platznummer).
2. **Eine Quelle.** Alle Farben kommen aus den zwölf Leuchtfarben am Anfang von `stil.css`. Karten bleiben grau und blau (Regel 52 in [LESEFLUSS.md](LESEFLUSS.md)).
3. **Zwei Töne je Farbe.** `--l-…` darf leuchten, `--t-…` ist im hellen Modus dunkler, damit Schrift und Zeichen lesbar bleiben.
4. **Rahmen um Dinge, zarter Ton für Wörter** (Rückmeldung Andi Neck 2026-12-27). Reiter, Filter, Einstellungen, Antworten und Karten
   bekommen einen Leuchtrahmen von 3 px (`--ring`). Wörter und Sätze im Fliesstext bekommen nie einen Rahmen, denn er bricht am Zeilenende
   auf. Sie stehen in einem zarten Ton (`--ton`): gewähltes Wort und sein Urtext, Vorlesen, Lesarten, Suchtreffer, Wortwahl in den Wegen.
   Orange gibt es nicht als Ton (Regel 1).
5. **Eine Linie gehört den eigenen Markierungen.** Sie ist voreingestellt (Entscheid Andi Neck 2026-12-27). Als zweite Art gibt es die
   Fläche, im dunklen Modus hell mit dunkler Schrift, wie ein echter Leuchtstift. Sie läuft über Wörter und Leerzeichen durch.
   Den Rahmen als Markierung gibt es nicht mehr; wer ihn gewählt hatte, bekommt die Linie.
6. **Eine Farbe je Bedeutung, selbst wählbar** (Wunsch Andi Neck 2026-12-27). Ein Tipp auf den Punkt eines Stifts öffnet zwölf Farben,
   mehr nicht. Freie Farbwerte gibt es bewusst keine: Alle zwölf sind hell und dunkel aufeinander abgestimmt. Ist eine Farbe vergeben,
   tauschen die beiden Stifte.
7. **Was im Text steht, hat seine Farbe schon vorher.** `?`, `!` und `→` tragen im Weg «Verstehen» die Farbe des Stifts, mit dem sie
   nachher im Text stehen (Frage, Wichtig, Auftrag). Eine Notiz ohne Stift hat eine eigene Farbe (Cyan), nie Schwarz oder Grau.
8. **Farbe steht nie allein.** Zeichen, Name oder Text sagen dasselbe.

## Geprüft

`scripts/test_app.cjs` misst auf acht Seiten, hell und dunkel: Schriftkontrast nach WCAG AA (4,5, grosse Schrift 3), keine braune oder olive
Fläche, Markierungslinie verändert Schrift und Grund nicht, kein Rahmen um Wörter, Markierung als ein Stück. Nicht geprüft: Farbfehlsichtigkeit, echte Geräte, Wirkung bei Leserinnen und Lesern.
