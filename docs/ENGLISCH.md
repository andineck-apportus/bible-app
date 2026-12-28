# Englisch: was noch zu tun ist

Entscheid Andi Neck 2026-12-27: Englisch (amerikanisch und britisch) kommt nach. Zuerst werden die offenen Bücher in Hochdeutsch und Züritüütsch übersetzt ([UEBERSETZEN.md](UEBERSETZEN.md)). Diese Liste hält fest, was für Englisch dann ansteht.

**Wann:** frühestens, wenn die ersten zwei Aufträge (`ACT.1-ACT.28`, `GEN.1-GEN.27`) abgeschlossen sind und die Regeln sich bewährt haben. Danach kann Englisch einige Bücher versetzt nachlaufen; es muss nicht warten, bis alle 66 Bücher fertig sind.

## Zuerst zu entscheiden (Andi)

1. **Eine Übersetzung oder zwei?** Vorschlag: einmal aus dem Urtext übersetzen und die zweite Fassung daraus ableiten (Schreibweise, Anführungszeichen, einzelne Wörter). Die geltende Regel in AGENTS.md verlangt je Fassung eine eigene Übersetzung aus dem Urtext; die Ableitung wäre eine Ausnahme, die zu beschliessen ist. Offen ist auch, welche der beiden zuerst entsteht.
2. **Kurznamen:** «LVL-» und drei Buchstaben. Vorschlag: LVL-USA und LVL-GBR.
3. **Stil:** wie wörtlich, für wen, Umgang mit «brothers and sisters», «LORD» oder «YHWH», «Christ» oder «the Christ». Die Grundentscheide für Hochdeutsch sind die Vorlage, gelten aber nicht von selbst.
4. **Erklärtexte:** alle auf Englisch oder zuerst nur Bibeltext, Titel und Zusammenfassungen.
5. **Wer liest gegen?** Für beide Fassungen eine Person mit dieser Muttersprache suchen.

## Regeln

- Regelwerk für Englisch schreiben, vergleichbar mit [ZUERITUEUETSCH.md](ZUERITUEUETSCH.md): Schreibung, Zeichen, Namen der Bücher und Personen, Form der Stellenangaben, feste Wiedergaben; dazu die Wortliste amerikanisch/britisch.
- Prozess in `data/processes/` anlegen oder eine neue Fassung von `PROC-UEBERSETZUNG`, mit eigener sprachlicher Prüfung.
- Keine geschützten englischen Bibeln übernehmen oder nachahmen; die englischen Glossen aus MACULA sind Hilfen, keine Übersetzung.

## Werkzeuge

- `scripts/authoring/buch_text.py` und `scripts/auftrag.py` kennen nur Hochdeutsch und Züritüütsch (`LANG`, Dateien `<KKK>.de.json` und `<KKK>.gsw.json`, Rollen, Schlusskontrolle). Nötig: ein Auftrag nur für Englisch, der Gliederung, Lesarten, strittige Stellen und Kernanalyse übernimmt und nur Text, Wortzuordnung, Entscheide, Titel und Zusammenfassungen neu schreibt.
- `scripts/rede.py`: Anführungszeichen je Sprache (“…”, darin ‘…’) und englische Redeeinleitungen; Anfang, Ende und Ebene bleiben gleich wie im Hochdeutschen.
- `scripts/arbeitsblatt.py`: bisherige englische Wiedergaben zeigen.
- `scripts/authoring/zusammenfassungen.py` und `kernanalyse.py`: dritte Sprache; heute sind `de` und `gsw` fest vorgesehen.
- Maschinelle Prüfung der englischen Schreibung, dazu das Ableiten und Prüfen der zweiten Fassung.
- Grenzen je Sitzung neu bestimmen: Ein Auftrag nur für Englisch braucht weniger Platz je Kapitel.

## App

- Sprache eintragen ([PAKETE.md](PAKETE.md), «Eine neue Sprache»); Sprachpakete und Offline gelten dann auch für Englisch.
- Bedienung, Buch- und Gruppennamen, Stellenangaben, Karte, Menschen und Zeit auf Englisch.
- Stimme zum Vorlesen; Filme von BibleProject gibt es auf Englisch.

## Umfang

Gemessen am 2026-12-27 an den zwölf fertigen Büchern (4204 Verse):

| Teil | Züritüütsch als Massstab, in Zeichen |
|---|---|
| Bibeltext | 0,5 Mio. |
| Entscheide und Lesarten | 0,9 Mio. |
| Zusammenfassungen | 0,4 Mio. |
| Alle Lokalisierungen der Erklärtexte, samt Zusammenfassungen | 1,9 Mio. |

Dazu kommen rund 62 600 Wortzuordnungen. Diese zwölf Bücher brauchen den englischen Durchgang ebenfalls.

Englisch erst später zu machen, kostet vor allem das zweite Lesen von Urtext und Lesarten. Gliederung, Kernanalyse und die geklärten Regeln sind dann schon da.
