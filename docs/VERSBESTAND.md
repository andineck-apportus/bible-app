# Welche Verse im Lesetext stehen

Entscheid Andi Neck, 2026-12-27; Teil von `PROC-UEBERSETZUNG` ab Fassung 1.5 ([PROZESSE.md](PROZESSE.md)). Gilt für die ganze Bibel.

**Der Lesetext folgt dem Grundtext. Wo ihm ein ganzer Vers fehlt, den die ältesten Handschriften haben, nehmen wir ihn auf. Jede Abweichung ist beim Vers sichtbar.**

- **Grundtext:** Altes Testament: der hebräische Text (Westminster Leningrad Codex). Neues Testament: die griechische Ausgabe SBLGNT.
- **Älteste Handschriften:** Neues Testament: Sinaiticus (01) und Vaticanus (03), beide 4. Jahrhundert. Einzelne Papyri sind älter, aber nur in Teilen erhalten; sie entscheiden nicht, ihr Befund steht beim Vers. Altes Testament: die hebräischen Handschriften samt den Texten vom Toten Meer, beurteilt nach dem textkritischen Bericht der UBS.
- **Sind die ältesten uneinig,** entscheidet der Grundtext.

Die Regel sagt nicht, welcher Text ursprünglich ist. Sie legt nur fest, was der Lesetext zeigt und wie es gekennzeichnet ist.

## Ganze Verse

| Grundtext | Älteste Handschriften | Im Lesetext | Stellen |
|---|---|---|---|
| hat ihn | haben ihn, oder sind uneinig | steht normal | fast alle Verse; uneinig z. B. [[LUK.22.43]]–[[LUK.22.44]] |
| hat ihn | haben ihn nicht | steht, mit Strich am Rand und Hinweis; in den Daten in ⟦ ⟧ | [[MRK.16.9]]–[[MRK.16.20]]; [[JHN.7.53]]–[[JHN.8.11]]; [[MAT.16.3]] (mit [[MAT.16.2]]b); [[ROM.16.24]]; im Alten Testament [[JOS.21.36]]–[[JOS.21.37]] (nach dem UBS-Bericht in fast allen masoretischen Handschriften nicht vorhanden) |
| hat ihn nicht | haben ihn | steht, mit Hinweis | [[ROM.16.25]]–[[ROM.16.27]] |
| hat ihn nicht | haben ihn nicht, oder sind uneinig | «[–]»; Wortlaut und Herkunft beim Vers | 15 Verse des Neuen Testaments; im Alten Testament [[NEH.7.68]] |

Beginnt oder endet eine solche Stelle mitten in einem Nachbarvers ([[MAT.16.2]]b, der kürzere Schluss in [[MRK.16.8]]), ist dieser Teil gleich gekennzeichnet.

## Alles andere

- **Einzelne Wörter und Versteile:** Der Lesetext folgt immer dem Grundtext. Gut begründete andere Lesarten stehen mit Bewertung beim Vers (z. B. [[PSA.145.13]], [[LUK.23.34]]).
- **Vers an anderer Stelle:** Er steht dort, wo er üblicherweise gezählt wird; ein Hinweis nennt den anderen Ort (z. B. [[ROM.16.25]]–[[ROM.16.27]], in 𝔓46 nach [[ROM.15.33]]).
- **Andere Verszählung:** Das ist kein fehlender Vers. Nur die Nummer wird umgerechnet ([BIBELSTELLEN.md](BIBELSTELLEN.md)).

## Prüfung

`python3 scripts/versbestand.py` rechnet die Fälle für alle Verse des Neuen Testaments aus Grundtext und Abschriften (CNTR) aus. Der Validator prüft daran jede Übersetzung aus dem SBLGNT: In ⟦ ⟧ steht genau, was beiden Handschriften fehlt; aufgenommene Verse sind da; die übrigen stehen nicht im Lesetext. `scripts/test_versification.py` hält die Liste der betroffenen Verse fest.

Die griechischen Wörter eines aufgenommenen Verses liegen in einer eigenen Wortliste, getrennt vom SBLGNT: `python3 scripts/aufgenommen.py <BUCH>` legt sie nach STEPBible TAGNT an und vergleicht sie Wort für Wort mit der Ausgabe von Westcott und Hort.

Zwei Grenzen: Bei keinem abweichenden Vers ist eine der beiden Handschriften verloren. Käme das nach neuen Daten vor, bricht das Werkzeug ab, denn die Regel sagt dazu nichts. Im Alten Testament gibt es keine solche Rechnung; dort entscheidet die Beurteilung des UBS-Berichts beim Übersetzen (`disputed`, [DATENMODELL.md](DATENMODELL.md)). Die beurteilten Verse stehen in `AT` in `scripts/versbestand.py`; daran prüft der Validator die Kennzeichnung ⟦ ⟧ auch im Alten Testament.
