# Fassungen, Zitieren und Ausgaben

**Stand 2026-12-27: Entwurf, noch nicht umgesetzt.** Löst nach der Umsetzung die offene «Revisions-ID-Konvention» in [ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md) ab. Für Arbeitsabläufe gilt weiterhin [PROZESSE.md](PROZESSE.md).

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
7. Vor der Umsetzung entstandene Fassungen behalten das Datum aus dem `revision_log`. Es ist das Datum der Bearbeitung und wird so gekennzeichnet.

## Was es braucht

- Alte Fassungen aus den Datensätzen in ein kompaktes Archiv auslagern, einschliesslich der Wortzuordnung.
- Feld für den Regelstand; bei bestehenden Übersetzungen steht «unbekannt», wo er nicht belegt ist.
- Ein Werkzeug, das Abschnitte mit älterem Regelstand auflistet, und eines, das zu Vers, Übersetzung und Datum die Fassung liefert.
- Eine Prüfung, dass keine veröffentlichte Fassung verschwindet oder sich ändert.
