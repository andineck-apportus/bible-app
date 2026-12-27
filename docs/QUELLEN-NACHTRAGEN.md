# Neue Quellen nach der Übersetzung

**Stand 2026-12-27.** Beurteilung, was angepasst werden muss, wenn eine Quelle erst dazukommt, nachdem Abschnitte übersetzt sind. Ablauf: `PROC-QUELLEN@1.2`, Schritt «Bei übersetzten Abschnitten nachtragen» ([PROZESSE.md](PROZESSE.md)).

## Kurz

- **Auf ausstehende Antworten zu warten lohnt sich nicht.** INTF, Bibelgesellschaft und Oxford liefern Vergleichstexte und Apparate. Solche Quellen führen zu gezielten Nachträgen, nicht zu einer neuen Übersetzung.
- **Teuer ist nur ein anderer Grundtext.** Die Wahl von WLC (Altes Testament) und SBLGNT (Neues Testament) muss vor der Übersetzung feststehen.
- **Quellen, die schon da sind, gleich beim Übersetzen beiziehen.** Nachträglich müsste jeder Abschnitt ein zweites Mal gelesen werden.

## Aufwand nach Art der Quelle

| Art der Quelle | Beispiele | Was sich ändert | Aufwand |
|---|---|---|---|
| Hintergrund (Personen, Orte, Alltag, Politik) | UBS Realia, ORBIS, Tyndale-Lexikon | Hintergrundtexte und Karten. Die Übersetzung bleibt. | klein |
| Wörterbuch | LSJ, BDB | Belege beim Wort. Übersetzung nur, wo eine Bedeutung neu beurteilt wird. | klein, je Wort |
| Alte Übersetzung oder Handschrift | Septuaginta nach Rahlfs, weitere Papyri | Neue Lesarten; an wenigen Stellen eine Alternative, selten der Text selbst | mittel, nur abweichende Stellen |
| Kritische Ausgabe mit Apparat | ECM, BHS, NA28 | wie oben, dazu Bewertung und Zeugen vieler Lesarten | mittel bis gross |
| Anderer Grundtext | SBLGNT durch eine andere Ausgabe ersetzen | Wörter, Wort-IDs, Grammatik, Lesarten und die ganze Wortzuordnung aller Sprachen | gross, ganzes Testament |

## Was wir dazu messen können

- **Wie oft eine Lesart die Übersetzung berührt:** In den heute übersetzten Büchern stehen 3814 Variantenstellen in 2411 von 4204 Versen. 645 davon ergeben im Deutschen eine andere Formulierung, in 599 Versen, also in rund jedem siebten. Sie stehen als Alternative beim Vers. Diese Zahlen gelten für den Apparat des SBLGNT; andere Quellen können davon abweichen, besonders im Alten Testament.
- **Was eine geänderte Wendung nach sich zieht:** Die Änderung in Mt 5,37 vom 24.10.2026 betraf 14 Datensätze: je zwei Übersetzungen, Wortzuordnungen, Abschnitte und Kernanalysen, fünf Lokalisierungen und eine Zusammenfassung (ohne die damaligen Bilder). Eine Regel über alle Bücher hinweg, etwa die Münznamen, betraf rund 210.

## Was angepasst werden muss, wenn sich der Text ändert

| Schicht | Wer merkt es? |
|---|---|
| Übersetzung in jeder Sprache | `scripts/fassungen.py offen --quelle SRC-…` listet Abschnitte, für die die Quelle noch nicht beigezogen ist |
| Wortzuordnung | Validator: jedes Wort zugeordnet, Zieltext steht im Vers |
| Entscheide und Alternativen beim Vers | Validator: Wortlaut muss im Text stehen |
| Zitate in Fragen und Kernaussagen | Validator: Zitat muss wörtlich stimmen |
| Zusammenfassungen | Validator: Hinweis, wenn sich die Kernanalyse geändert hat |
| Lokalisierungen | Validator: Hinweis, wenn sich das Original geändert hat |
| Frühere Fassung und Zitate darauf | bleiben im Archiv erhalten ([VERSIONIERUNG.md](VERSIONIERUNG.md)) |
| App-Pakete | werden neu gebaut; nur geänderte Pakete werden neu geladen |
| Befunde, Deutungen und Hintergrund, die auf der alten Formulierung beruhen, ohne sie zu zitieren | **niemand.** Muss beim Prüfen des Abschnitts mitgelesen werden |
| Parallelstellen mit gleichem Wortlaut | **niemand.** Ebenfalls von Hand, über die Querverweise |

## Ablauf

1. Recht prüfen, Katalog und `LIZENZEN.md` nachführen, importieren.
2. Quelle mit dem vorhandenen Text vergleichen. Das Ergebnis ist eine Liste der abweichenden Stellen.
3. Nur diese Stellen beurteilen: keine Wirkung, Alternative beim Vers oder geänderter Text.
4. Ändert sich der Text: neue Fassung mit Grund, abhängige Schichten nach der Tabelle oben nachführen.
5. Ändert er sich nicht: Abschnitt mit `scripts/fassungen.py geprueft … --quelle SRC-…` als geprüft eintragen.

Schritt 2 geht maschinell, wenn die Quelle dieselbe Sprache hat wie der Grundtext (griechische Handschriften, Samaritanus). Bei Übersetzungen wie Septuaginta, Peschitta oder Vulgata lässt sich nur auffälliges Mehr oder Weniger an Text maschinell finden; das Übrige muss gelesen werden. Genau deshalb sind sie an strittigen Stellen des Alten Testaments seit `PROC-UEBERSETZUNG@1.4` beim ersten Durchgang dabei; ihre Verszählung ist umgerechnet ([BIBELSTELLEN.md](BIBELSTELLEN.md)).

## Grenze durch die Lizenz

Samaritanus und Peschitta sind nicht kommerziell lizenziert und liegen in `data-nc/`. Lesarten und Bewertungen, die auf ihnen beruhen, gehören ebenfalls dorthin ([LIZENZEN.md](../LIZENZEN.md)). Der übersetzte Text selbst folgt dem hebräischen Grundtext und bleibt frei.
