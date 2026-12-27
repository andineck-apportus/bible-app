# Fassungen, Zitieren und Ausgaben

**Stand 2026-12-27: umgesetzt** mit `scripts/fassungen.py` (Archiv `data/versions/`). Löst die offene «Revisions-ID-Konvention» für Übersetzungen und Wortzuordnungen ab. Für Arbeitsabläufe gilt weiterhin [PROZESSE.md](PROZESSE.md).

## Kurz

- Versioniert wird der **Abschnitt**, nicht die ganze Bibel.
- Eine Fassung erkennt man am **Datum ihrer Veröffentlichung**. Eine eigene Revisionsnummer gibt es nicht.
- Jede Fassung nennt den **Regelstand**, nach dem sie entstanden ist, und ihre Textgrundlage.
- Eine **Ausgabe** ist nur ein Name für ein Datum.

## Begriffe

| Begriff | Gilt für | Beispiel | Wer setzt es |
|---|---|---|---|
| Fassung | einen Abschnitt in einer Übersetzung | Mt 5,1–12 in LVL-DEU vom 10.03.2027 | Werkzeug beim Veröffentlichen |
| Regelstand | eine Fassung | `PROC-UEBERSETZUNG@1.2` | Werkzeug beim Übersetzen oder Prüfen |
| Ausgabe | eine ganze Übersetzung | «NT vollständig» = 30.06.2027 | Herausgeber, selten |

## Wie eine neue Fassung entsteht

```mermaid
flowchart TD
  A["Anlass: neue Regeln, neue Quelle oder Fehler"] --> B["Abschnitt neu bearbeiten oder prüfen"]
  B --> C{"Ändert sich der Text?"}
  C -- ja --> D["Neue Fassung mit Datum und Regelstand"]
  D --> E["Bisherige Fassung ins Archiv"]
  C -- nein --> F["Nur den Regelstand nachführen"]
```

## Wie sich ein Zitat auflöst

Beispiel mit erfundenen Daten. Zitiert wird «Mt 5,3 (LVL-DEU, 20.04.2027)».

```mermaid
flowchart LR
  Z["Zitat: 20.04.2027"] --> S["Letzte Fassung bis zu diesem Tag"]
  S --> F2["Fassung 10.03.2027"]
  F1["Fassung 27.12.2026"] -.-> F2
  F2 -.-> F3["Fassung 15.08.2027"]
  A["Ausgabe «NT vollständig» = 30.06.2027"] --> F2
```

Die App zeigt immer die neueste Fassung, hier jene vom 15.08.2027. Das Zitat und die Ausgabe führen weiterhin zur Fassung vom 10.03.2027.

## Regeln

1. Es zählt das Datum der **Veröffentlichung**, nicht das der Bearbeitung (Schweizer Zeit).
2. Ändert sich ein Abschnitt an einem Tag mehrmals, gilt für diesen Tag die letzte Fassung.
3. Veröffentlichte Fassungen werden **nie gelöscht oder geändert**, auch nicht bei Tippfehlern: Eine Korrektur ist eine neue Fassung.
4. Datum, Grund, Regelstand und Textgrundlage gehören zu jeder Fassung.
5. Ein Zitat ohne Datum meint die neueste Fassung.
6. Werden Abschnitte anders eingeteilt, bleibt die alte Einteilung im Archiv; aufgelöst wird über den Vers.
7. Vor der Umsetzung entstandene Fassungen stammen aus der Git-Geschichte von `main`: jeder Stand, der dort je veröffentlicht war, mit dem Tag, an dem er auf `main` kam. Das `revision_log` allein genügte nicht: 331 von 1368 veröffentlichten Ständen fehlten dort oder waren nachträglich angepasst. Regelstand und Quellen dieser Fassungen sind nicht belegt und stehen deshalb leer.
8. Zwischenstände, die nie veröffentlicht waren, kommen nicht ins Archiv.

## Ablage

- Der Datensatz in `data/translations/` bzw. `data/alignments/` enthält nur die neueste Fassung und im Feld `version` deren Angaben: `date` (leer, solange nicht veröffentlicht), `process` (Regelstand), `sources` (beigezogene Quellen), `change_de` (Grund).
- Frühere Fassungen stehen in `data/versions/<ID>.jsonl`, älteste zuerst, je als Unterschied zur nächsten. Prüfsummen binden die Kette zusammen.
- Alle anderen Datensätze (Befunde, Zusammenfassungen, Lokalisierungen …) führen ihre früheren Werte weiterhin im `revision_log`.

## Bedienung

| Aufgabe | Befehl |
|---|---|
| Zitat auflösen | `python3 scripts/fassungen.py zeige "Mt 5,37" --datum 2026-10-18` |
| Alle Fassungen eines Abschnitts | `python3 scripts/fassungen.py liste "Mt 5,37" --sprache LVL-ZRI` |
| Abschnitte mit älterem Regelstand | `python3 scripts/fassungen.py offen --buch MAT` |
| Abschnitte, für die eine Quelle noch nicht beigezogen ist | `python3 scripts/fassungen.py offen --quelle SRC-SWETE` |
| Geprüft, Text bleibt gleich | `python3 scripts/fassungen.py geprueft "Mt 5,3" --regelstand PROC-UEBERSETZUNG@1.2 --quelle SRC-SWETE --grund "…"` |
| Vor dem Veröffentlichen datieren | `python3 scripts/fassungen.py veroeffentlichen` |
| Prüfen, dass nichts Veröffentlichtes fehlt | `python3 scripts/fassungen.py pruefe --gegen origin/main` |

Autorenwerkzeuge schreiben über `scripts/authoring/_lib.py`. Beim Übersetzen gehören `BIBLE_SOURCES` (beigezogene Quellen) und bei Überarbeitungen `BIBLE_PROCESS` (Regelstand) und `BIBLE_REVISION_REASON` (Grund) dazu. Die Datenprüfung meldet neue Übersetzungen ohne diese Angaben.
