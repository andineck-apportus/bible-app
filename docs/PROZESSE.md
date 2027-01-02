# Prozesse

Versionierte Beschreibung, wie gearbeitet wird. Erzeugt aus `scripts/authoring/prozesse.py` (Daten: `data/processes/`);
in der App unter «So arbeiten wir» als Ablauf dargestellt. Die Bildprozesse sind seit 2026-12-26 archiviert (`archive/bilder-2026-12/`). Inhalte verweisen auf die Fassung, nach der sie entstanden sind;
frühere Fassungen bleiben abrufbar.

Rollen: **Bearbeitende Instanz**; **Weitere Instanz (prüft)**; **Werkzeug (feste Prüfung)**; **Bildmodell**; **Herausgeber**.

## Quellen und Urtext (`PROC-QUELLEN`)

Nur Quellen verwenden, deren Recht geklärt ist, und den Urtext nachvollziehbar übernehmen.

### Fassung 1.2 – gültig ab 2026-12-27 (aktuell)

*Änderung:* Geregelt, was geschieht, wenn eine Quelle erst nach der Übersetzung dazukommt.

1. **Quelle finden** (Bearbeitende Instanz): Editionen, Handschriften, Übersetzungen und Hilfsmittel für den Abschnitt suchen; Fassung, Fundort und Nutzungsbedingungen festhalten.
2. **Recht prüfen** (Bearbeitende Instanz): Nutzungsrecht bestimmen: gemeinfrei, CC0, CC BY, CC BY-SA in den freien Kern; nicht kommerzielle Quellen nur in die Studienschicht; geschützte Quellen nur nennen.
3. **Katalog abgleichen** (Werkzeug (feste Prüfung)): Der Validator prüft, dass jede Herkunftsadresse im Katalog steht und verwendete Quellen auf vorhandene Dateien zeigen. Prüft: Herkunft im Katalog, Schichten nicht vermischt. Zurück zu «Recht prüfen», wenn Herkunft fehlt oder Schicht falsch.
4. **Urtext übernehmen** (Bearbeitende Instanz): Edition und Datenversion festlegen, Originaldatei mit Prüfsumme nachweisen, Wörter (Token) mit Morphologie übernehmen.
5. **Vollständigkeit prüfen** (Werkzeug (feste Prüfung)): Versumfang, Verszählung und Wort-IDs gegen die Edition prüfen. Prüft: alle Verse vorhanden, Zählung nach Versifikation. Zurück zu «Urtext übernehmen», wenn Lücke oder Zählfehler.
6. **Anfragen** (Herausgeber): Bei Quellen mit unklarem Recht fragt der Herausgeber beim Rechteinhaber an; Anfrage und Antwort werden protokolliert.
7. **Bei übersetzten Abschnitten nachtragen** (Bearbeitende Instanz): Kommt eine Quelle dazu, nachdem ein Abschnitt übersetzt ist, wird er nur dort neu geprüft, wo die Quelle etwas anderes bietet. Ändert sich der Text, entsteht eine neue Fassung; sonst wird nur festgehalten, dass die Quelle beigezogen ist.

*Weiter, wenn:* Quelle im Katalog, Recht geklärt, Text vollständig und geprüft; betroffene Abschnitte bekannt.
*Ausführlich:* LIZENZEN.md, docs/QUELLEN.md, docs/ANFRAGEN.md, docs/QUELLEN-NACHTRAGEN.md

### Fassung 1.1 – gültig ab 2026-10-13

*Änderung:* Quellenkatalog mit Abgleich im Validator; Anfragen an Rechteinhaber protokolliert.

1. **Quelle finden** (Bearbeitende Instanz): Editionen, Handschriften, Übersetzungen und Hilfsmittel für den Abschnitt suchen; Fassung, Fundort und Nutzungsbedingungen festhalten.
2. **Recht prüfen** (Bearbeitende Instanz): Nutzungsrecht bestimmen: gemeinfrei, CC0, CC BY, CC BY-SA in den freien Kern; nicht kommerzielle Quellen nur in die Studienschicht; geschützte Quellen nur nennen.
3. **Katalog abgleichen** (Werkzeug (feste Prüfung)): Der Validator prüft, dass jede Herkunftsadresse im Katalog steht und verwendete Quellen auf vorhandene Dateien zeigen. Prüft: Herkunft im Katalog, Schichten nicht vermischt. Zurück zu «Recht prüfen», wenn Herkunft fehlt oder Schicht falsch.
4. **Urtext übernehmen** (Bearbeitende Instanz): Edition und Datenversion festlegen, Originaldatei mit Prüfsumme nachweisen, Wörter (Token) mit Morphologie übernehmen.
5. **Vollständigkeit prüfen** (Werkzeug (feste Prüfung)): Versumfang, Verszählung und Wort-IDs gegen die Edition prüfen. Prüft: alle Verse vorhanden, Zählung nach Versifikation. Zurück zu «Urtext übernehmen», wenn Lücke oder Zählfehler.
6. **Anfragen** (Herausgeber): Bei Quellen mit unklarem Recht fragt der Herausgeber beim Rechteinhaber an; Anfrage und Antwort werden protokolliert.

*Weiter, wenn:* Quelle im Katalog, Recht geklärt, Text vollständig und geprüft.
*Ausführlich:* LIZENZEN.md, docs/QUELLEN.md, docs/ANFRAGEN.md

### Fassung 1.0 – gültig ab 2026-10-09

*Änderung:* Lizenzschichten: freier Kern und Studienschicht getrennt.

1. **Quelle finden** (Bearbeitende Instanz): Editionen, Handschriften, Übersetzungen und Hilfsmittel für den Abschnitt suchen; Fassung, Fundort und Nutzungsbedingungen festhalten.
2. **Recht prüfen** (Bearbeitende Instanz): Nutzungsrecht bestimmen: gemeinfrei, CC0, CC BY, CC BY-SA in den freien Kern; nicht kommerzielle Quellen nur in die Studienschicht; geschützte Quellen nur nennen.
3. **Urtext übernehmen** (Bearbeitende Instanz): Edition und Datenversion festlegen, Originaldatei mit Prüfsumme nachweisen, Wörter (Token) mit Morphologie übernehmen.
4. **Vollständigkeit prüfen** (Werkzeug (feste Prüfung)): Versumfang, Verszählung und Wort-IDs gegen die Edition prüfen. Prüft: alle Verse vorhanden, Zählung nach Versifikation. Zurück zu «Urtext übernehmen», wenn Lücke oder Zählfehler.

*Weiter, wenn:* Quelle mit geklärtem Recht und vollständiger, geprüfter Text.
*Ausführlich:* LIZENZEN.md, docs/QUELLEN.md

## Lesarten (Textkritik) (`PROC-LESARTEN`)

Zeigen, wo alte Handschriften voneinander abweichen, mit Zeugen, ohne zu entscheiden, was richtig ist.

### Fassung 1.0 – gültig ab 2026-10-09 (aktuell)

*Änderung:* Erste Fassung.

1. **Zeugen vergleichen** (Werkzeug (feste Prüfung)): Handschriften und Textausgaben Wort für Wort vergleichen (Kollation); Abweichungen als Lesarten mit ihren Zeugen erfassen.
2. **Lesarten ordnen** (Bearbeitende Instanz): Lesarten zu Variationsstellen zusammenfassen; Belegarten trennen (Handschrift, Apparat, Sekundärtranskription).
3. **Textgrundlage festhalten** (Bearbeitende Instanz): Die Lesart, der die Übersetzung folgt, als begründete, revidierbare Entscheidung mit Alternativen ablegen – keine Entscheidung über «richtig».
4. **Gegenprüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Zeugenangaben und Zuordnung gegen die Quellen. Prüft: Zeugen stimmen, Belegart richtig. Zurück zu «Lesarten ordnen», wenn Abweichung.
5. **Validator** (Werkzeug (feste Prüfung)): Verweise auf Lesarten, Zeugen und Wort-IDs prüfen. Prüft: alle Verweise gültig.

*Weiter, wenn:* Alle Lesarten mit Zeugen, Textgrundlage begründet.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/GESICHERTHEIT.md

## Übersetzung aus dem Urtext (`PROC-UEBERSETZUNG`)

Eine eigene, nachvollziehbare Übersetzung aus dem Urtext: treu, verständlich, mit offengelegten Entscheiden.

### Fassung 1.5 – gültig ab 2026-12-27 (aktuell)

*Änderung:* Geregelt für die ganze Bibel, welche Verse im Lesetext stehen: Er folgt dem Grundtext; fehlt dort ein ganzer Vers, den die ältesten Handschriften haben, wird er aufgenommen. Jede Abweichung ist beim Vers sichtbar.

1. **Bestand der Verse festlegen** (Bearbeitende Instanz): Welche ganzen Verse stehen im Lesetext? Er folgt dem Grundtext (Altes Testament: Westminster Leningrad Codex, Neues Testament: SBLGNT). Fehlt dort ein Vers, den die ältesten Handschriften haben, wird er aufgenommen, mit Hinweis. Hat der Grundtext einen Vers, der in den ältesten Handschriften fehlt, bleibt er im Text, mit Strich am Rand. Fehlt ein Vers im Grundtext und auch in den ältesten Handschriften, oder sind diese uneinig, steht «[–]»; Wortlaut und Herkunft stehen beim Vers. Älteste Handschriften sind im Neuen Testament Sinaiticus und Vaticanus, im Alten die hebräischen Handschriften samt den Texten vom Toten Meer, beurteilt nach dem UBS-Bericht.
2. **Strittige Stellen nachschlagen (Altes Testament)** (Bearbeitende Instanz): Grundtext bleibt der hebräische Text (WLC). Für jede Stelle des Abschnitts, die der textkritische Bericht der UBS behandelt, und wo der hebräische Text unverständlich oder lückenhaft wirkt: den Bericht und die alten Zeugen nachschlagen (Septuaginta, Vulgata, Peschitta, koptische Übersetzungen, Samaritanus, Texte vom Toten Meer), soweit sie den Vers enthalten.
3. **Übersetzen** (Bearbeitende Instanz): Aus dem Urtext (Griechisch, Hebräisch) übersetzen, wörtlich orientiert in verständlichem Deutsch; Grundentscheide des Buchs einhalten (Schlüsselwörter, Erzählzeit).
4. **Wörter zuordnen** (Bearbeitende Instanz): Jedes deutsche Wort den Wörtern des Urtexts zuordnen (Wortzuordnung).
5. **Entscheide festhalten** (Bearbeitende Instanz): Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten. Wirkt eine wörtliche Wendung heute gegen ihren Sinn, gibt der Lesetext den Sinn wieder; die wörtliche Fassung steht als Alternative. Einzelne Wörter und Versteile: Der Lesetext folgt in beiden Testamenten dem Grundtext; andere Lesarten, die den Sinn verändern, stehen beim Vers. Strittige Stellen im Alten Testament: Eine andere, gut begründete Lesart steht als andere Möglichkeit beim Vers, mit Bewertung und wichtigsten Zeugen. Gut begründet heisst: Der UBS-Bericht zieht sie vor oder bewertet den hebräischen Text nur mit C oder D, oder hebräische Handschriften oder mindestens zwei voneinander unabhängige alte Übersetzungen stützen sie. Beruht sie nur auf nicht kommerziell lizenzierten Quellen, kommt sie in die nicht kommerzielle Schicht.
6. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem; im Alten Testament auch die Beurteilung der strittigen Stellen. Prüft: treu zum Urtext, nichts ergänzt, nichts weggelassen, strittige Stellen richtig beurteilt, Zeugen stimmen. Zurück zu «Übersetzen», wenn Abweichung vom Urtext.
7. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Grammatik, Schweizer Rechtschreibung, heutigen Ausdruck und Lesefluss; geglättet wird nur, soweit Bedeutung, Zeitform, Satzart und Wortzuordnung erhalten bleiben. Prüft: Grammatik und Rechtschreibung, keine steifen oder wörtlich übertragenen Wendungen. Zurück zu «Übersetzen», wenn sprachlicher Mangel.
8. **Validator** (Werkzeug (feste Prüfung)): Wortzuordnung, Verse und Verweise prüfen; im Neuen Testament, ob der Bestand der Verse der Regel folgt; im Alten, ob jede Stelle des UBS-Berichts im Abschnitt beurteilt ist. Prüft: jedes Wort zugeordnet, Verse vollständig, gekennzeichnet ist genau, was den ältesten Handschriften fehlt, jede strittige Stelle beurteilt.
9. **Fassung kennzeichnen** (Werkzeug (feste Prüfung)): Regelstand, beigezogene Quellen und Grund der Änderung zur Fassung schreiben; die bisherige veröffentlichte Fassung kommt unverändert ins Archiv. Prüft: Regelstand und Quellen genannt, jede veröffentlichte Fassung wiederherstellbar.

*Weiter, wenn:* Bestand der Verse nach der Regel, Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig, strittige Stellen im Alten Testament beurteilt, Fassung gekennzeichnet.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat. Die Regel sagt nicht, welcher Text ursprünglich ist. Der Bestand der Handschriften im Neuen Testament stammt aus den Abschriften des CNTR, nicht aus eigener Prüfung an den Handschriften. Der UBS-Bericht zum Alten Testament stammt aus den Jahren 1973 bis 1980 und nennt nicht alle Zeugen; die Verszählung der alten Übersetzungen ist maschinell umgerechnet.
*Ausführlich:* docs/VERSBESTAND.md, docs/ENTSCHEIDUNGEN.md, docs/VERSIONIERUNG.md, docs/DATENMODELL.md

### Fassung 1.4 – gültig ab 2026-12-27

*Änderung:* Strittige Stellen im Alten Testament: Der UBS-Bericht und die alten Übersetzungen werden beigezogen. Der Lesetext folgt weiter dem hebräischen Text; gut begründete andere Lesarten stehen mit Bewertung beim Vers.

1. **Strittige Stellen nachschlagen (Altes Testament)** (Bearbeitende Instanz): Grundtext bleibt der hebräische Text (WLC). Für jede Stelle des Abschnitts, die der textkritische Bericht der UBS behandelt, und wo der hebräische Text unverständlich oder lückenhaft wirkt: den Bericht und die alten Zeugen nachschlagen (Septuaginta, Vulgata, Peschitta, koptische Übersetzungen, Samaritanus, Texte vom Toten Meer), soweit sie den Vers enthalten.
2. **Übersetzen** (Bearbeitende Instanz): Aus dem Urtext (Griechisch, Hebräisch) übersetzen, wörtlich orientiert in verständlichem Deutsch; Grundentscheide des Buchs einhalten (Schlüsselwörter, Erzählzeit).
3. **Wörter zuordnen** (Bearbeitende Instanz): Jedes deutsche Wort den Wörtern des Urtexts zuordnen (Wortzuordnung).
4. **Entscheide festhalten** (Bearbeitende Instanz): Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten. Wirkt eine wörtliche Wendung heute gegen ihren Sinn, gibt der Lesetext den Sinn wieder; die wörtliche Fassung steht als Alternative. Strittige Stellen im Alten Testament: Der Lesetext folgt dem hebräischen Grundtext. Eine andere, gut begründete Lesart steht als andere Möglichkeit beim Vers, mit Bewertung und wichtigsten Zeugen. Gut begründet heisst: Der UBS-Bericht zieht sie vor oder bewertet den hebräischen Text nur mit C oder D, oder hebräische Handschriften oder mindestens zwei voneinander unabhängige alte Übersetzungen stützen sie. Beruht sie nur auf nicht kommerziell lizenzierten Quellen, kommt sie in die nicht kommerzielle Schicht.
5. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem; im Alten Testament auch die Beurteilung der strittigen Stellen. Prüft: treu zum Urtext, nichts ergänzt, nichts weggelassen, strittige Stellen richtig beurteilt, Zeugen stimmen. Zurück zu «Übersetzen», wenn Abweichung vom Urtext.
6. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Grammatik, Schweizer Rechtschreibung, heutigen Ausdruck und Lesefluss; geglättet wird nur, soweit Bedeutung, Zeitform, Satzart und Wortzuordnung erhalten bleiben. Prüft: Grammatik und Rechtschreibung, keine steifen oder wörtlich übertragenen Wendungen. Zurück zu «Übersetzen», wenn sprachlicher Mangel.
7. **Validator** (Werkzeug (feste Prüfung)): Wortzuordnung, Verse und Verweise prüfen; im Alten Testament, ob jede Stelle des UBS-Berichts im Abschnitt beurteilt ist. Prüft: jedes Wort zugeordnet, Verse vollständig, jede strittige Stelle beurteilt.
8. **Fassung kennzeichnen** (Werkzeug (feste Prüfung)): Regelstand, beigezogene Quellen und Grund der Änderung zur Fassung schreiben; die bisherige veröffentlichte Fassung kommt unverändert ins Archiv. Prüft: Regelstand und Quellen genannt, jede veröffentlichte Fassung wiederherstellbar.

*Weiter, wenn:* Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig, strittige Stellen im Alten Testament beurteilt, Fassung gekennzeichnet.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat. Der UBS-Bericht zum Alten Testament stammt aus den Jahren 1973 bis 1980 und nennt nicht alle Zeugen; die Verszählung der alten Übersetzungen ist maschinell umgerechnet.
*Ausführlich:* docs/ENTSCHEIDUNGEN.md, docs/VERSIONIERUNG.md, docs/DATENMODELL.md

### Fassung 1.3 – gültig ab 2026-12-27

*Änderung:* Jede Fassung nennt Regelstand, beigezogene Quellen und Datum; frühere veröffentlichte Fassungen bleiben im Archiv.

1. **Übersetzen** (Bearbeitende Instanz): Aus dem Urtext (Griechisch, Hebräisch) übersetzen, wörtlich orientiert in verständlichem Deutsch; Grundentscheide des Buchs einhalten (Schlüsselwörter, Erzählzeit).
2. **Wörter zuordnen** (Bearbeitende Instanz): Jedes deutsche Wort den Wörtern des Urtexts zuordnen (Wortzuordnung).
3. **Entscheide festhalten** (Bearbeitende Instanz): Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten. Wirkt eine wörtliche Wendung heute gegen ihren Sinn, gibt der Lesetext den Sinn wieder; die wörtliche Fassung steht als Alternative.
4. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem. Prüft: treu zum Urtext, nichts ergänzt, nichts weggelassen. Zurück zu «Übersetzen», wenn Abweichung vom Urtext.
5. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Grammatik, Schweizer Rechtschreibung, heutigen Ausdruck und Lesefluss; geglättet wird nur, soweit Bedeutung, Zeitform, Satzart und Wortzuordnung erhalten bleiben. Prüft: Grammatik und Rechtschreibung, keine steifen oder wörtlich übertragenen Wendungen. Zurück zu «Übersetzen», wenn sprachlicher Mangel.
6. **Validator** (Werkzeug (feste Prüfung)): Wortzuordnung, Verse und Verweise prüfen. Prüft: jedes Wort zugeordnet, Verse vollständig.
7. **Fassung kennzeichnen** (Werkzeug (feste Prüfung)): Regelstand, beigezogene Quellen und Grund der Änderung zur Fassung schreiben; die bisherige veröffentlichte Fassung kommt unverändert ins Archiv. Prüft: Regelstand und Quellen genannt, jede veröffentlichte Fassung wiederherstellbar.

*Weiter, wenn:* Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig, Fassung gekennzeichnet.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/ENTSCHEIDUNGEN.md, docs/VERSIONIERUNG.md

### Fassung 1.2 – gültig ab 2026-10-24

*Änderung:* Wendungen, die heute gegen ihren Sinn wirken, gibt der Lesetext dem Sinn nach wieder; die wörtliche Fassung bleibt als Alternative (z. B. Mt 5,37).

1. **Übersetzen** (Bearbeitende Instanz): Aus dem Urtext (Griechisch, Hebräisch) übersetzen, wörtlich orientiert in verständlichem Deutsch; Grundentscheide des Buchs einhalten (Schlüsselwörter, Erzählzeit).
2. **Wörter zuordnen** (Bearbeitende Instanz): Jedes deutsche Wort den Wörtern des Urtexts zuordnen (Wortzuordnung).
3. **Entscheide festhalten** (Bearbeitende Instanz): Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten. Wirkt eine wörtliche Wendung heute gegen ihren Sinn, gibt der Lesetext den Sinn wieder; die wörtliche Fassung steht als Alternative.
4. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem. Prüft: treu zum Urtext, nichts ergänzt, nichts weggelassen. Zurück zu «Übersetzen», wenn Abweichung vom Urtext.
5. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Grammatik, Schweizer Rechtschreibung, heutigen Ausdruck und Lesefluss; geglättet wird nur, soweit Bedeutung, Zeitform, Satzart und Wortzuordnung erhalten bleiben. Prüft: Grammatik und Rechtschreibung, keine steifen oder wörtlich übertragenen Wendungen. Zurück zu «Übersetzen», wenn sprachlicher Mangel.
6. **Validator** (Werkzeug (feste Prüfung)): Wortzuordnung, Verse und Verweise prüfen. Prüft: jedes Wort zugeordnet, Verse vollständig.

*Weiter, wenn:* Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/ENTSCHEIDUNGEN.md

### Fassung 1.1 – gültig ab 2026-10-13

*Änderung:* Sprachliche Prüfung als eigener Schritt nach der inhaltlichen.

1. **Übersetzen** (Bearbeitende Instanz): Aus dem Urtext (Griechisch, Hebräisch) übersetzen, wörtlich orientiert in verständlichem Deutsch; Grundentscheide des Buchs einhalten (Schlüsselwörter, Erzählzeit).
2. **Wörter zuordnen** (Bearbeitende Instanz): Jedes deutsche Wort den Wörtern des Urtexts zuordnen (Wortzuordnung).
3. **Entscheide festhalten** (Bearbeitende Instanz): Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten.
4. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem. Prüft: treu zum Urtext, nichts ergänzt, nichts weggelassen. Zurück zu «Übersetzen», wenn Abweichung vom Urtext.
5. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Grammatik, Schweizer Rechtschreibung, heutigen Ausdruck und Lesefluss; geglättet wird nur, soweit Bedeutung, Zeitform, Satzart und Wortzuordnung erhalten bleiben. Prüft: Grammatik und Rechtschreibung, keine steifen oder wörtlich übertragenen Wendungen. Zurück zu «Übersetzen», wenn sprachlicher Mangel.
6. **Validator** (Werkzeug (feste Prüfung)): Wortzuordnung, Verse und Verweise prüfen. Prüft: jedes Wort zugeordnet, Verse vollständig.

*Weiter, wenn:* Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.

### Fassung 1.0 – gültig ab 2026-10-09

*Änderung:* Erste Fassung: Übersetzung mit Wortzuordnung und Entscheiden, inhaltliche Prüfung.

1. **Übersetzen** (Bearbeitende Instanz): Aus dem Urtext (Griechisch, Hebräisch) übersetzen, wörtlich orientiert in verständlichem Deutsch; Grundentscheide des Buchs einhalten (Schlüsselwörter, Erzählzeit).
2. **Wörter zuordnen** (Bearbeitende Instanz): Jedes deutsche Wort den Wörtern des Urtexts zuordnen (Wortzuordnung).
3. **Entscheide festhalten** (Bearbeitende Instanz): Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten. Wirkt eine wörtliche Wendung heute gegen ihren Sinn, gibt der Lesetext den Sinn wieder; die wörtliche Fassung steht als Alternative.
4. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem. Prüft: treu zum Urtext, nichts ergänzt, nichts weggelassen. Zurück zu «Übersetzen», wenn Abweichung vom Urtext.
5. **Validator** (Werkzeug (feste Prüfung)): Wortzuordnung, Verse und Verweise prüfen. Prüft: jedes Wort zugeordnet, Verse vollständig.

*Weiter, wenn:* Lesetext geprüft, Wortzuordnung vollständig.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.

## Weitere Sprachen und Mundarten (`PROC-MUNDART`)

Jede Sprache und Mundart eigenständig aus dem Urtext, nicht aus dem Hochdeutschen abgeleitet.

### Fassung 3.1 – gültig ab 2027-01-02 (aktuell)

*Änderung:* Klar oder gedeutet: Was sicher ist, steht so da, wie man heute spricht (auch Tageszeiten und alte Masse); wo es eine Deutung würde, bleibt die Mundart nahe am Urtext, und der Kontext erklärt (Entscheid Herausgeber).

1. **Aus dem Urtext übersetzen** (Bearbeitende Instanz): Jede Sprach- oder Mundartfassung entsteht als eigene Schicht direkt aus dem Urtext, mit Wortzuordnung; die hochdeutsche Fassung dient nur zur Kontrolle. Im Züritüütsch geht der Lesefluss vor der Wörtlichkeit: den ganzen Abschnitt verstehen, ihn so fassen, wie man ihn jemandem mündlich sagen würde, und danach mit dem Urtext vergleichen. Frei sind Satzbau, Bindewörter und Hauptwörter, die man als Verb sagt; fest bleiben Bedeutung, Handelnde, Zeitstufe, Leitwörter, verständliche Bilder und Offenes. Ist der Sinn sicher, steht der heutige Ausdruck im Text; gibt es mehrere begründbare Deutungen, bleibt der Wortlaut des Urtexts, und die Deutungen stehen beim Vers. Was man heute nicht mehr kennt, erklärt der Kontext. Schreibung, Formen und Wortwahl nach dem Regelwerk.
2. **Schicht beschreiben** (Bearbeitende Instanz): Sprache, Zielgruppe, Schreibweise (Züritüütsch nach Regelwerk) und Ton festhalten; Entscheide wie bei der Übersetzung.
3. **Regelwerk prüfen** (Werkzeug (feste Prüfung)): Das Werkzeug prüft Schreibung und Formen gegen die Wortliste und Muster des Regelwerks; Funde brechen die Prüfung ab. Prüft: keine abgelöste Form, keine Dieth-Sonderzeichen. Zurück zu «Aus dem Urtext übersetzen», wenn Fund.
4. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung: Ist alles Wesentliche da, ist nichts dazugekommen, bleibt Offenes offen? Sagt die Mundart etwas, das im Hochdeutschen offen ist, geht sie zurück zum Wortlaut. Ein anderer Satzbau ist kein Mangel. Prüft: gleiche Bedeutung wie der Urtext, nichts Wesentliches weggelassen oder dazugedeutet, keine Deutung im Lesetext. Zurück zu «Aus dem Urtext übersetzen», wenn Abweichung.
5. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz liest nur die Mundart, ohne Urtext: Versteht man es beim ersten Hören, und redet man so? Danach Wortwahl und Formen gegen das Regelwerk. Ungeregelte Fälle werden als Regelvorschlag gemeldet, festgelegt und dann für alle Texte gleich angewendet. Prüft: beim ersten Hören verständlich, Regelwerk eingehalten, keine Einzelkorrektur ohne Regel. Zurück zu «Aus dem Urtext übersetzen», wenn Mangel.
6. **Muttersprachlich prüfen** (Herausgeber): Eine Person mit dieser Muttersprache liest gegen; erst dann wird die Prüfung eingetragen.

*Weiter, wenn:* Beim ersten Hören verständlich, gleiche Bedeutung wie der Urtext, keine Deutung als Text, Regelwerk eingehalten (Werkzeug); muttersprachliche Prüfung vorgesehen.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/ZUERITUEUETSCH.md

### Fassung 3.0 – gültig ab 2027-01-01

*Änderung:* Im Züritüütsch geht der Lesefluss vor der Wörtlichkeit: zuerst so, wie man es mündlich sagen würde, dann gegen den Urtext geprüft. Das Hochdeutsche bleibt nahe am Wortlaut. Grundlage ist ein Blindvergleich von 22 Abschnitten (Entscheid Herausgeber).

1. **Aus dem Urtext übersetzen** (Bearbeitende Instanz): Jede Sprach- oder Mundartfassung entsteht als eigene Schicht direkt aus dem Urtext, mit Wortzuordnung; die hochdeutsche Fassung dient nur zur Kontrolle. Im Züritüütsch geht der Lesefluss vor der Wörtlichkeit: den ganzen Abschnitt verstehen, ihn so fassen, wie man ihn jemandem mündlich sagen würde, und danach mit dem Urtext vergleichen. Frei sind Satzbau, Bindewörter und Hauptwörter, die man als Verb sagt; fest bleiben Bedeutung, Handelnde, Zeitstufe, Leitwörter, verständliche Bilder und Offenes. Schreibung, Formen und Wortwahl nach dem Regelwerk.
2. **Schicht beschreiben** (Bearbeitende Instanz): Sprache, Zielgruppe, Schreibweise (Züritüütsch nach Regelwerk) und Ton festhalten; Entscheide wie bei der Übersetzung.
3. **Regelwerk prüfen** (Werkzeug (feste Prüfung)): Das Werkzeug prüft Schreibung und Formen gegen die Wortliste und Muster des Regelwerks; Funde brechen die Prüfung ab. Prüft: keine abgelöste Form, keine Dieth-Sonderzeichen. Zurück zu «Aus dem Urtext übersetzen», wenn Fund.
4. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung: Ist alles Wesentliche da, ist nichts dazugekommen, bleibt Offenes offen? Ein anderer Satzbau ist kein Mangel. Prüft: gleiche Bedeutung wie der Urtext, nichts Wesentliches weggelassen oder dazugedeutet. Zurück zu «Aus dem Urtext übersetzen», wenn Abweichung.
5. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz liest nur die Mundart, ohne Urtext: Versteht man es beim ersten Hören, und redet man so? Danach Wortwahl und Formen gegen das Regelwerk. Ungeregelte Fälle werden als Regelvorschlag gemeldet, festgelegt und dann für alle Texte gleich angewendet. Prüft: beim ersten Hören verständlich, Regelwerk eingehalten, keine Einzelkorrektur ohne Regel. Zurück zu «Aus dem Urtext übersetzen», wenn Mangel.
6. **Muttersprachlich prüfen** (Herausgeber): Eine Person mit dieser Muttersprache liest gegen; erst dann wird die Prüfung eingetragen.

*Weiter, wenn:* Beim ersten Hören verständlich, gleiche Bedeutung wie der Urtext, Regelwerk eingehalten (Werkzeug); muttersprachliche Prüfung vorgesehen.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/ZUERITUEUETSCH.md

### Fassung 2.0 – gültig ab 2026-11-21

*Änderung:* Züritüütsch nach verbindlichem Regelwerk (Gallmann, Zürichdeutsches Wörterbuch, für Formen und Wortschatz; SRF-Merkblatt für die Schreibung, im Zweifel nahe am Hochdeutschen); Rückmeldungen werden als allgemeine Regel gefasst und maschinell geprüft, nicht als Einzelkorrektur (Entscheid Herausgeber).

1. **Aus dem Urtext übersetzen** (Bearbeitende Instanz): Jede Sprach- oder Mundartfassung entsteht als eigene Schicht direkt aus dem Urtext, mit Wortzuordnung; die hochdeutsche Fassung dient nur zur Kontrolle. Züritüütsch nach dem Regelwerk: Schreibung, Formen, Wortwahl, Satzbau.
2. **Schicht beschreiben** (Bearbeitende Instanz): Sprache, Zielgruppe, Schreibweise (Züritüütsch nach Regelwerk) und Ton festhalten; Entscheide wie bei der Übersetzung.
3. **Regelwerk prüfen** (Werkzeug (feste Prüfung)): Das Werkzeug prüft Schreibung und Formen gegen die Wortliste und Muster des Regelwerks; Funde brechen die Prüfung ab. Prüft: keine abgelöste Form, keine Dieth-Sonderzeichen. Zurück zu «Aus dem Urtext übersetzen», wenn Fund.
4. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung. Prüft: treu zum Urtext. Zurück zu «Aus dem Urtext übersetzen», wenn Abweichung.
5. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Wortwahl, Satzbau und Lesefluss gegen das Regelwerk. Ungeregelte Fälle werden als Regelvorschlag gemeldet, festgelegt und dann für alle Texte gleich angewendet. Prüft: Regelwerk eingehalten, idiomatisch, keine Einzelkorrektur ohne Regel. Zurück zu «Aus dem Urtext übersetzen», wenn Mangel.
6. **Muttersprachlich prüfen** (Herausgeber): Eine Person mit dieser Muttersprache liest gegen; erst dann wird die Prüfung eingetragen.

*Weiter, wenn:* Regelwerk eingehalten (Werkzeug), inhaltlich und sprachlich geprüft; muttersprachliche Prüfung vorgesehen.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/ZUERITUEUETSCH.md

### Fassung 1.0 – gültig ab 2026-10-13

*Änderung:* Erste Fassung (Züritüütsch).

1. **Aus dem Urtext übersetzen** (Bearbeitende Instanz): Jede Sprach- oder Mundartfassung entsteht als eigene Schicht direkt aus dem Urtext, mit Wortzuordnung; die hochdeutsche Fassung dient nur zur Kontrolle.
2. **Schicht beschreiben** (Bearbeitende Instanz): Sprache, Zielgruppe, Schreibweise (z. B. Züritüütsch nach Dieth) und Ton festhalten; Entscheide wie bei der Übersetzung.
3. **Inhalt prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung. Prüft: treu zum Urtext. Zurück zu «Aus dem Urtext übersetzen», wenn Abweichung.
4. **Sprache prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Schreibweise, Wortwahl und Lesefluss der Mundart. Prüft: festgelegte Schreibweise, idiomatisch. Zurück zu «Aus dem Urtext übersetzen», wenn Mangel.
5. **Muttersprachlich prüfen** (Herausgeber): Eine Person mit dieser Muttersprache liest gegen; erst dann wird die Prüfung eingetragen.

*Weiter, wenn:* Inhaltlich und sprachlich geprüft; muttersprachliche Prüfung vorgesehen.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.

## Befunde, Deutungen, Hintergrund (`PROC-STUDIE`)

Was dasteht, wie man es verstehen kann und was damals galt – sauber getrennt und belegt.

### Fassung 1.2 – gültig ab 2026-10-28 (aktuell)

*Änderung:* Darstellung unter «Vertiefen › Verstehen»: Befunde liefern «Was auffällt», Hintergrund steht unter «Umfeld damals», Deutungen unter «Wie man es verstehen kann»; Kapitel und Buch sammeln die Inhalte aller Teile darunter mit Stelle (Entscheid Herausgeber).

1. **Befunde** (Bearbeitende Instanz): Was im Text steht: Wortbedeutung, Grammatik, Aufbau, wiederkehrende Begriffe – getrennt von jeder Deutung. Jeder Satz ist für sich verständlich, denn die ersten Sätze erscheinen gekürzt unter «Was auffällt».
2. **Deutungen** (Bearbeitende Instanz): Wie man den Text verstehen kann: mehrere begründbare Verständnisse mit Befunden, Gegenargumenten und Gesichertheit; keine Entscheidung über richtig oder falsch.
3. **Hintergrund damals** (Bearbeitende Instanz): Zeit, Ort, Kultur und Sprachgebrauch der Adressaten mit antiken Quellen; Thema kurz und sprechend, es dient als Anriss der Zeile «Umfeld damals».
4. **Quellen nachschlagen** (Weitere Instanz (prüft)): Eine weitere Instanz schlägt jede antike Quelle in frei zugänglichen Ausgaben nach: bestätigt, berichtigt, teilweise oder nicht prüfbar. Was sich nicht belegen lässt, wird abgeschwächt oder gestrichen. Prüft: Stelle sagt, was die Notiz behauptet. Zurück zu «Hintergrund damals», wenn Angabe falsch oder nicht belegt.
5. **Gegen den Text prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Befunde und Deutungen gegen den Text und auf Trennung der Ebenen. Prüft: Befund ≠ Deutung, Alternativen sichtbar. Zurück zu «Befunde», wenn Vermischung oder Fehler.
6. **Validator** (Werkzeug (feste Prüfung)): Stellenmarken, Verweise und Ursprachwörter prüfen. Prüft: Stellen gültig, Ursprachwörter erfasst.
7. **Einordnen** (Werkzeug (feste Prüfung)): Die Projektion ordnet jeden Befund, jede Deutung, jeden Hintergrund und jede ähnliche Stelle seiner Texteinheit zu; Kapitel und Buch sammeln alles aus den Ebenen darunter, mit Stelle. Prüft: jeder Inhalt einer Texteinheit zugeordnet, auf Kapitel- und Buchebene mit Stelle sichtbar. Zurück zu «Befunde», wenn Inhalt hängt an keiner ausgearbeiteten Texteinheit.

*Weiter, wenn:* Ebenen getrennt, Quellen nachgeschlagen, gegen den Text geprüft, auf allen Ebenen darüber auffindbar.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/QUELLENPRUEFUNG.md, docs/GESICHERTHEIT.md, docs/LESEN-UND-VERTIEFEN.md

### Fassung 1.1 – gültig ab 2026-10-18

*Änderung:* Antike Quellen werden am Text nachgeschlagen; Ergebnis als Prüfvermerk bei jeder Notiz.

1. **Befunde** (Bearbeitende Instanz): Was im Text steht: Wortbedeutung, Grammatik, Aufbau, wiederkehrende Begriffe – getrennt von jeder Deutung.
2. **Deutungen** (Bearbeitende Instanz): Wie man den Text verstehen kann: mehrere begründbare Verständnisse mit Befunden, Gegenargumenten und Gesichertheit; keine Entscheidung über richtig oder falsch.
3. **Hintergrund damals** (Bearbeitende Instanz): Zeit, Ort, Kultur und Sprachgebrauch der Adressaten mit antiken Quellen.
4. **Quellen nachschlagen** (Weitere Instanz (prüft)): Eine weitere Instanz schlägt jede antike Quelle in frei zugänglichen Ausgaben nach: bestätigt, berichtigt, teilweise oder nicht prüfbar. Was sich nicht belegen lässt, wird abgeschwächt oder gestrichen. Prüft: Stelle sagt, was die Notiz behauptet. Zurück zu «Hintergrund damals», wenn Angabe falsch oder nicht belegt.
5. **Gegen den Text prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Befunde und Deutungen gegen den Text und auf Trennung der Ebenen. Prüft: Befund ≠ Deutung, Alternativen sichtbar. Zurück zu «Befunde», wenn Vermischung oder Fehler.
6. **Validator** (Werkzeug (feste Prüfung)): Stellenmarken, Verweise und Ursprachwörter prüfen. Prüft: Stellen gültig, Ursprachwörter erfasst.

*Weiter, wenn:* Ebenen getrennt, Quellen nachgeschlagen, gegen den Text geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/QUELLENPRUEFUNG.md, docs/GESICHERTHEIT.md

### Fassung 1.0 – gültig ab 2026-10-12

*Änderung:* Erste Fassung.

1. **Befunde** (Bearbeitende Instanz): Was im Text steht: Wortbedeutung, Grammatik, Aufbau, wiederkehrende Begriffe – getrennt von jeder Deutung.
2. **Deutungen** (Bearbeitende Instanz): Wie man den Text verstehen kann: mehrere begründbare Verständnisse mit Befunden, Gegenargumenten und Gesichertheit; keine Entscheidung über richtig oder falsch.
3. **Hintergrund damals** (Bearbeitende Instanz): Zeit, Ort, Kultur und Sprachgebrauch der Adressaten mit antiken Quellen.
4. **Gegen den Text prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Befunde und Deutungen gegen den Text und auf Trennung der Ebenen. Prüft: Befund ≠ Deutung, Alternativen sichtbar. Zurück zu «Befunde», wenn Vermischung oder Fehler.
5. **Validator** (Werkzeug (feste Prüfung)): Stellenmarken, Verweise und Ursprachwörter prüfen. Prüft: Stellen gültig, Ursprachwörter erfasst.

*Weiter, wenn:* Ebenen getrennt, gegen den Text geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/GESICHERTHEIT.md

## Grundsatz und Anwendung (Damals → Prinzip → Heute) (`PROC-DAMALS-HEUTE`)

Den Text treu lassen und daneben gekennzeichnet übertragen.

### Fassung 2.0 – gültig ab 2026-10-28 (aktuell)

*Änderung:* Neu unter «Vertiefen › Weiterdenken» (Entscheid Herausgeber): «Damals» (Hintergrund) steht unter «Verstehen › Umfeld damals»; der Grundsatz ist die Brücke mit Titel je Textart und erscheint bei allen Abschnitten, aus denen er abgeleitet ist; Anwendungen nur auf Wunsch (Einstellung, Standard aus).

1. **Brücke je Textart** (Bearbeitende Instanz): Aus der Textart der Kernanalyse den Titel der Brücke bestimmen: Weisung, Brief, Weisheit → «Grundsatz»; Erzählung → «Was die Erzählung zeigt»; Gleichnis → «Was das Gleichnis zeigt»; Gesetz → «Wie Traditionen damit umgehen»; Psalm, Gebet → «Mitbeten»; Prophetie, Apokalyptik → «Wie es gelesen wurde»; Listen, Genealogien → keine Brücke.
2. **Grundsatz** (Bearbeitende Instanz): Den Grundsatz ableiten, der über die damalige Situation hinaus gilt, mit Begründung; in derived_from alle Befunde und Deutungen nennen, auf die er sich stützt – er erscheint bei jedem dieser Abschnitte.
3. **Anwendung (nur auf Wunsch)** (Bearbeitende Instanz): Anwendung je Zielgruppe mit Grenze. Sie erscheint nur, wenn Lesende «Anwendungsideen zeigen» einschalten (Standard aus). Heutiges steht nie im Bibeltext, in Zusammenfassung oder Bild.
4. **Prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die Herleitung Text → Grundsatz → Anwendung, die Kennzeichnung als Folgerung und den Titel der Brücke. Prüft: Text bleibt treu, Grundsatz als Folgerung gekennzeichnet, Anwendung mit Zielgruppe und Grenze. Zurück zu «Grundsatz», wenn Herleitung trägt nicht.
5. **Zuordnen** (Werkzeug (feste Prüfung)): Projektion und Validator: Grundsatz bei allen Abschnitten seiner Befunde und Deutungen, Anwendung nur mit Grundsatz und Zielgruppe; Stellenmarken gültig. Prüft: bei allen betroffenen Abschnitten sichtbar, Verweise lösen auf. Zurück zu «Grundsatz», wenn derived_from unvollständig.
6. **Grundsatzfragen** (Herausgeber): Der Herausgeber entscheidet, welche Zielgruppen es gibt und wo eine Übertragung zu weit geht.

*Weiter, wenn:* Brücke und Anwendung getrennt, gekennzeichnet und geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/WEITERDENKEN.md, docs/LESEN-UND-VERTIEFEN.md

### Fassung 1.0 – gültig ab 2026-10-23

*Änderung:* Erste Fassung.

1. **Damals** (Bearbeitende Instanz): Hintergrund der ersten Leser: Situation, Sitte, Bedeutung damals.
2. **Prinzip** (Bearbeitende Instanz): Den Grundsatz ableiten, der über die damalige Situation hinaus gilt, mit Begründung.
3. **Heute** (Bearbeitende Instanz): Anwendung je Zielgruppe mit Grenze. Heutiges steht nie im Bibeltext, in Zusammenfassung oder Bild.
4. **Prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die Herleitung Damals → Prinzip → Heute und die Kennzeichnung. Prüft: Text bleibt treu, Stufen gekennzeichnet. Zurück zu «Prinzip», wenn Herleitung trägt nicht.

*Weiter, wenn:* Drei Stufen getrennt und geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/DAMALS-PRINZIP-HEUTE.md

## Weiterdenken: Fragen und Rezeption (`PROC-WEITERDENKEN`)

Zum Weiterdenken anregen, ohne die Antwort vorwegzunehmen, und zeigen, wie der Text gelesen wurde.

### Fassung 1.1 – gültig ab 2026-10-29 (aktuell)

*Änderung:* Prüfvermerk (check) am Eintrag, Zitat-Prüfung im Validator (Hochdeutsch und Mundart wörtlich nach der Arbeitsübersetzung), Kernaussage auch in Mundart, Tradition «Kirchliche Lehre» (church_teaching).

1. **Fragen formulieren** (Bearbeitende Instanz): Je Abschnitt zwei bis vier offene Fragen zum Weiterdenken, aus dem Text gewonnen (offenes Ende, Leerstelle, Frage des Textes selbst, Wer-zu-wem); je höchstens ein Satz Hintergrund mit Stelle. Keine Suggestivfrage, keine Antwort vorwegnehmen. Kapitel und höhere Ebenen: eine Frage der Ebene; die erste Frage jeder Ebene ist die Tür von oben.
2. **Wie man es gelesen hat** (Bearbeitende Instanz): Rezeption je Tradition (jüdische Auslegung, Kirchenväter, Liturgie, Kunst, Musik, Literatur, Reformation, heutige Forschung, kirchliche Lehre wie Konzilien, Enzykliken, Bekenntnisschriften) mit Zeitraum, in eigenen Worten. Stimmen nebeneinander, keine wird als richtig gewertet; problematische Wirkungen (z. B. judenfeindliche Lesarten) benennen. Quellen nur, wo sicher; sonst ohne Stellenangabe und als ungeprüft gekennzeichnet.
3. **Quellen nachschlagen** (Weitere Instanz (prüft)): Eine weitere Instanz schlägt die genannten Quellen in frei zugänglichen Ausgaben nach (docs/QUELLENPRUEFUNG.md): bestätigt, berichtigt, teilweise oder nicht prüfbar. Bis dahin zeigt die App «noch nicht nachgeschlagen». Prüft: Quelle sagt, was der Eintrag behauptet, Zeitraum und Tradition stimmen. Zurück zu «Wie man es gelesen hat», wenn Angabe falsch oder nicht belegt.
4. **Gegen den Text prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Fragen und Rezeption gegen den Text: Ist die Frage am Text belegt und wirklich offen? Wird keine Deutung als Tatsache ausgegeben? Ist der Hintergrundsatz richtig? Stehen Zitate wörtlich in der Arbeitsübersetzung (Hochdeutsch und Mundart)? Ergebnis, Datum und Grenzen der Prüfung als Prüfvermerk (check) am Eintrag; berichtigte Einträge mit revision_log. Prüft: Frage offen und belegt, keine versteckte Deutung, Rezeption richtig zugeordnet, Zitate wörtlich. Zurück zu «Fragen formulieren», wenn Frage suggestiv, unbelegt oder schief.
5. **Mundart und weitere Sprachen** (Bearbeitende Instanz): Fragen, Rezeption und die Kernaussage (gist_de) der Kernanalyse als Lokalisierung mit Fingerabdruck (Züritüütsch und weitere); Zitate wörtlich aus der Übersetzungsschicht dieser Sprache; muttersprachliche Prüfung wird nicht behauptet.
6. **Validator** (Werkzeug (feste Prüfung)): ID, Bezug auf Texteinheit oder Zusammenfassung der Ebene, Frage endet mit «?» (auch «…?» bzw. «?»»), Tradition und Gesichertheit gültig, Quellenprüfung und Prüfvermerk vollständig, Zitate in «…» wörtlich im Bibeltext der Stelle (Hochdeutsch gegen die hochdeutsche, Lokalisierung gegen die Arbeitsübersetzung ihrer Sprache; Unübersetztes nur als Hinweis), Stellenmarken und Prozessverweis lösen auf. Prüft: Struktur gültig, Zitate wörtlich, Verweise lösen auf. Zurück zu «Fragen formulieren», wenn Fehler im Datensatz.
7. **Auswahl** (Herausgeber): Der Herausgeber entscheidet über die Auswahl der Traditionen und über heikle Rezeption.

*Weiter, wenn:* Fragen offen und am Text belegt, Zitate wörtlich, Rezeption zugeordnet und gekennzeichnet, Prüfvermerk eingetragen, Validator bestanden.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/WEITERDENKEN.md, docs/LESEN-UND-VERTIEFEN.md, docs/QUELLENPRUEFUNG.md

### Fassung 1.0 – gültig ab 2026-10-28

*Änderung:* Erste Fassung: Fragen zum Weiterdenken (reflection) und «Wie man es gelesen hat» (reception), dargestellt unter «Vertiefen › Weiterdenken» (Entscheid Herausgeber).

1. **Fragen formulieren** (Bearbeitende Instanz): Je Abschnitt zwei bis vier offene Fragen zum Weiterdenken, aus dem Text gewonnen (offenes Ende, Leerstelle, Frage des Textes selbst, Wer-zu-wem); je höchstens ein Satz Hintergrund mit Stelle. Keine Suggestivfrage, keine Antwort vorwegnehmen. Kapitel und höhere Ebenen: eine Frage der Ebene; die erste Frage jeder Ebene ist die Tür von oben.
2. **Wie man es gelesen hat** (Bearbeitende Instanz): Rezeption je Tradition (jüdische Auslegung, Kirchenväter, Liturgie, Kunst, Musik, Literatur, Reformation, heutige Forschung) mit Zeitraum, in eigenen Worten. Stimmen nebeneinander, keine wird als richtig gewertet; problematische Wirkungen (z. B. judenfeindliche Lesarten) benennen. Quellen nur, wo sicher; sonst ohne Stellenangabe und als ungeprüft gekennzeichnet.
3. **Quellen nachschlagen** (Weitere Instanz (prüft)): Eine weitere Instanz schlägt die genannten Quellen in frei zugänglichen Ausgaben nach (docs/QUELLENPRUEFUNG.md): bestätigt, berichtigt, teilweise oder nicht prüfbar. Bis dahin zeigt die App «noch nicht nachgeschlagen». Prüft: Quelle sagt, was der Eintrag behauptet, Zeitraum und Tradition stimmen. Zurück zu «Wie man es gelesen hat», wenn Angabe falsch oder nicht belegt.
4. **Gegen den Text prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft Fragen und Rezeption gegen den Text: Ist die Frage am Text belegt und wirklich offen? Wird keine Deutung als Tatsache ausgegeben? Ist der Hintergrundsatz richtig? Prüft: Frage offen und belegt, keine versteckte Deutung, Rezeption richtig zugeordnet. Zurück zu «Fragen formulieren», wenn Frage suggestiv, unbelegt oder schief.
5. **Mundart und weitere Sprachen** (Bearbeitende Instanz): Fragen und Rezeption als Lokalisierung mit Fingerabdruck (Züritüütsch und weitere); muttersprachliche Prüfung wird nicht behauptet.
6. **Validator** (Werkzeug (feste Prüfung)): ID, Bezug auf Texteinheit oder Zusammenfassung der Ebene, Frage endet mit «?», Tradition und Gesichertheit gültig, Quellenprüfung vollständig, Stellenmarken und Prozessverweis lösen auf. Prüft: Struktur gültig, Verweise lösen auf. Zurück zu «Fragen formulieren», wenn Fehler im Datensatz.
7. **Auswahl** (Herausgeber): Der Herausgeber entscheidet über die Auswahl der Traditionen und über heikle Rezeption.

*Weiter, wenn:* Fragen offen und am Text belegt, Rezeption zugeordnet und gekennzeichnet, Validator bestanden.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/WEITERDENKEN.md, docs/LESEN-UND-VERTIEFEN.md, docs/QUELLENPRUEFUNG.md

## Kernanalyse und Zusammenfassungen (`PROC-VERDICHTUNG`)

Auf jeder Ebene verdichten, nicht nacherzählen; Zusammenfassung und Merkbild aus derselben Kernanalyse.

### Fassung 2.3 – gültig ab 2026-12-26 (aktuell)

*Änderung:* Ohne eigene Bilder (Entscheid Herausgeber): Aus der Kernanalyse entstehen Zusammenfassung und Merkbild (Aufbau des Abschnitts als gezeichnete Struktur mit Kerngedanke).

1. **Struktur bestimmen** (Bearbeitende Instanz): Wie der Text gebaut ist: Reihe, Gegensatz, Bedingung und Folge, Baum, Raum, Weg, Rahmen, Dialog … (Strukturkatalog).
2. **Kernanalyse** (Bearbeitende Instanz): Kernaussage, tragende Momente in Reihenfolge, Sprecher, bewusst Weggelassenes; kein Glied der Struktur fällt weg.
3. **Kernanalyse prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Text: Handelnde, Wer-zu-wem, Zeitform, Ankündigung statt Bericht, nichts Wesentliches fehlt. Prüft: gibt wieder, was dasteht, Struktur vollständig. Zurück zu «Kernanalyse», wenn Abweichung.
4. **Zusammenfassen** (Bearbeitende Instanz): Aus der Kernanalyse die Zusammenfassung je Ebene mit festem Umfang; Abschnitt: keine relevante Information geht verloren; Kapitel: Kernaussage jedes Abschnitts.
5. **Zusammenfassung prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den übersetzten Text, dann sprachlich in allen Sprachen. Prüft: treu, Umfang je Ebene, sprachlich richtig. Zurück zu «Zusammenfassen», wenn Mangel.
6. **Merkbild zeichnen** (Werkzeug (feste Prüfung)): Der Aufbau des Abschnitts wird aus der Kernanalyse gezeichnet, mit Kerngedanke und den Stellen der Glieder.
7. **Gleichlauf** (Werkzeug (feste Prüfung)): Fingerabdrücke der Verse; ändert sich der Text, meldet der Validator die Zusammenfassung als veraltet. Prüft: Text unverändert seit Prüfung. Zurück zu «Kernanalyse», wenn Text geändert.

*Weiter, wenn:* Struktur, Kernanalyse, Zusammenfassung und Merkbild geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/VERDICHTUNG.md, docs/STRUKTURKATALOG.md, docs/LESEFLUSS.md

### Fassung 2.2 – gültig ab 2026-10-25

*Änderung:* Umfang je Ebene geschärft: Abschnitt verliert keine relevante Information; Kapitel enthält jede Abschnitts-Kernaussage.

1. **Struktur bestimmen** (Bearbeitende Instanz): Wie der Text gebaut ist: Reihe, Gegensatz, Bedingung und Folge, Baum, Raum, Weg, Rahmen, Dialog … (Strukturkatalog).
2. **Kernanalyse** (Bearbeitende Instanz): Kernaussage, tragende Momente in Reihenfolge, Sprecher, bewusst Weggelassenes; kein Glied der Struktur fällt weg.
3. **Kernanalyse prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Text: Handelnde, Wer-zu-wem, Zeitform, Ankündigung statt Bericht, nichts Wesentliches fehlt. Prüft: gibt wieder, was dasteht, Struktur vollständig. Zurück zu «Kernanalyse», wenn Abweichung.
4. **Zusammenfassen** (Bearbeitende Instanz): Aus der Kernanalyse die Zusammenfassung je Ebene mit festem Umfang; Abschnitt: keine relevante Information geht verloren; Kapitel: Kernaussage jedes Abschnitts.
5. **Zusammenfassung prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den übersetzten Text, dann sprachlich in allen Sprachen. Prüft: treu, Umfang je Ebene, sprachlich richtig. Zurück zu «Zusammenfassen», wenn Mangel.
6. **Gleichlauf** (Werkzeug (feste Prüfung)): Fingerabdrücke der Verse; ändert sich der Text, meldet der Validator die Zusammenfassung als veraltet. Prüft: Text unverändert seit Prüfung. Zurück zu «Kernanalyse», wenn Text geändert.

*Weiter, wenn:* Struktur, Kernanalyse und Zusammenfassung geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/VERDICHTUNG.md, docs/STRUKTURKATALOG.md

### Fassung 2.1 – gültig ab 2026-10-24

*Änderung:* Struktur zuerst: Strukturanalyse vor der Kernanalyse; kein Glied der Logik fällt weg.

1. **Struktur bestimmen** (Bearbeitende Instanz): Wie der Text gebaut ist: Reihe, Gegensatz, Bedingung und Folge, Baum, Raum, Weg, Rahmen, Dialog … (Strukturkatalog).
2. **Kernanalyse** (Bearbeitende Instanz): Kernaussage, tragende Momente in Reihenfolge, Sprecher, bewusst Weggelassenes; kein Glied der Struktur fällt weg.
3. **Kernanalyse prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Text: Handelnde, Wer-zu-wem, Zeitform, Ankündigung statt Bericht, nichts Wesentliches fehlt. Prüft: gibt wieder, was dasteht, Struktur vollständig. Zurück zu «Kernanalyse», wenn Abweichung.
4. **Zusammenfassen** (Bearbeitende Instanz): Aus der Kernanalyse die Zusammenfassung je Ebene mit festem Umfang; Abschnitt: keine relevante Information geht verloren; Kapitel: Kernaussage jedes Abschnitts.
5. **Zusammenfassung prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den übersetzten Text, dann sprachlich in allen Sprachen. Prüft: treu, Umfang je Ebene, sprachlich richtig. Zurück zu «Zusammenfassen», wenn Mangel.
6. **Gleichlauf** (Werkzeug (feste Prüfung)): Fingerabdrücke der Verse; ändert sich der Text, meldet der Validator die Zusammenfassung als veraltet. Prüft: Text unverändert seit Prüfung. Zurück zu «Kernanalyse», wenn Text geändert.

*Weiter, wenn:* Struktur, Kernanalyse und Zusammenfassung geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/VERDICHTUNG.md, docs/STRUKTURKATALOG.md

### Fassung 2.0 – gültig ab 2026-10-23

*Änderung:* Kernanalyse als gemeinsame Grundlage von Zusammenfassung und Bild; feste Umfänge je Ebene.

1. **Kernanalyse** (Bearbeitende Instanz): Kernaussage, tragende Momente in Reihenfolge, Sprecher, bewusst Weggelassenes; kein Glied der Struktur fällt weg.
2. **Kernanalyse prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Text: Handelnde, Wer-zu-wem, Zeitform, Ankündigung statt Bericht, nichts Wesentliches fehlt. Prüft: gibt wieder, was dasteht, Struktur vollständig. Zurück zu «Kernanalyse», wenn Abweichung.
3. **Zusammenfassen** (Bearbeitende Instanz): Aus der Kernanalyse die Zusammenfassung je Ebene mit festem Umfang; Abschnitt: keine relevante Information geht verloren; Kapitel: Kernaussage jedes Abschnitts.
4. **Zusammenfassung prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den übersetzten Text, dann sprachlich in allen Sprachen. Prüft: treu, Umfang je Ebene, sprachlich richtig. Zurück zu «Zusammenfassen», wenn Mangel.
5. **Gleichlauf** (Werkzeug (feste Prüfung)): Fingerabdrücke der Verse; ändert sich der Text, meldet der Validator die Zusammenfassung als veraltet. Prüft: Text unverändert seit Prüfung. Zurück zu «Kernanalyse», wenn Text geändert.

*Weiter, wenn:* Kernanalyse und Zusammenfassung geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.
*Ausführlich:* docs/VERDICHTUNG.md

### Fassung 1.0 – gültig ab 2026-10-12

*Änderung:* Erste Fassung: Zusammenfassungen direkt aus dem Text.

1. **Zusammenfassen** (Bearbeitende Instanz): Zusammenfassung je Ebene direkt aus dem Text.
2. **Prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft gegen den Text. Prüft: treu. Zurück zu «Zusammenfassen», wenn Mangel.

*Weiter, wenn:* Gegen den Text geprüft.
*Stand:* Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat.

## Bildauftrag (`PROC-BILDAUFTRAG`)

Vor jedem Bild steht ein stilunabhängiger Auftrag, der gegen den Text geprüft ist.

### Fassung 2.0 – gültig ab 2026-10-23 (aktuell)

*Änderung:* Aus der Kernanalyse; Worte im Bild (Stichwortband, Sprechblasen) in allen Sprachen.

1. **Auftrag aus der Kernanalyse** (Bearbeitende Instanz): Je tragendem Moment ein Bildfeld: wer, was, wer zu wem, Reihenfolge; Personen und Dinge nur aus dem Bildlexikon.
2. **Worte im Bild** (Bearbeitende Instanz): Stichwortband und Sprechblasen aus dem Lesetext, für sich verständlich, in allen Sprachen.
3. **Auftrag prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft den Auftrag wie eine Zusammenfassung gegen den Text und die Worte sprachlich. Prüft: Wer-zu-wem, Reihenfolge, keine Satzfragmente. Zurück zu «Auftrag aus der Kernanalyse», wenn Abweichung.
4. **Gleichlauf** (Werkzeug (feste Prüfung)): Fingerabdrücke von Versen und Zusammenfassung; ändert sich der Text, meldet der Validator «Bildauftrag veraltet». Prüft: Text unverändert. Zurück zu «Auftrag aus der Kernanalyse», wenn Text geändert.

*Weiter, wenn:* Auftrag und Worte geprüft.
*Ausführlich:* archive/bilder-2026-12/docs/BILDAUFTRAEGE-ANLEITUNG.md, docs/VERDICHTUNG.md

### Fassung 1.0 – gültig ab 2026-10-14

*Änderung:* Erste Fassung: Bildlexikon und Bildaufträge.

1. **Auftrag aus der Kernanalyse** (Bearbeitende Instanz): Je tragendem Moment ein Bildfeld: wer, was, wer zu wem, Reihenfolge; Personen und Dinge nur aus dem Bildlexikon.
2. **Auftrag prüfen** (Weitere Instanz (prüft)): Eine weitere Instanz prüft den Auftrag wie eine Zusammenfassung gegen den Text und die Worte sprachlich. Prüft: Wer-zu-wem, Reihenfolge, keine Satzfragmente. Zurück zu «Auftrag aus der Kernanalyse», wenn Abweichung.
3. **Gleichlauf** (Werkzeug (feste Prüfung)): Fingerabdrücke von Versen und Zusammenfassung; ändert sich der Text, meldet der Validator «Bildauftrag veraltet». Prüft: Text unverändert. Zurück zu «Auftrag aus der Kernanalyse», wenn Text geändert.

*Weiter, wenn:* Auftrag geprüft.
*Ausführlich:* archive/bilder-2026-12/docs/BILDSPRACHE.md, archive/bilder-2026-12/docs/BILDAUFTRAEGE-ANLEITUNG.md

## Gezeichnete Bilder (Symbol, Anime) (`PROC-BILD-ZEICHNUNG`)

Bilder aus Zeichen des Bildlexikons, mit Blindtest geprüft. Abgelöst durch den Aquarellstil, wo dieser vorliegt.

### Fassung 2.0 – gültig ab 2026-10-22 (aktuell)

*Änderung:* Blindtest ohne Legende mit Zielwerten; Anordnung im Browser geprüft.

1. **Zeichnen** (Werkzeug (feste Prüfung)): Das Werkzeug zeichnet das Bild aus Bildauftrag und Zeichen des Bildlexikons (Stil Symbol bzw. Anime).
2. **Anordnung prüfen** (Werkzeug (feste Prüfung)): Im Browser: Text ragt nicht über Zellen, Blasen und Pfeile überdecken nichts.
3. **Blindtest ohne Legende** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Welche Stelle? Was geschieht? Wer ist wer? Ein Vergleich mit der Kernanalyse vergibt Punkte. Prüft: Stelle erkannt, Kernaussage getroffen, Wer-zu-wem ohne Fehler. Zurück zu «Zeichnen», wenn Zielwert nicht erreicht (höchstens drei Runden).
4. **Liste offener Punkte** (Herausgeber): Was nach drei Runden offen ist, kommt auf eine kurze Liste für den Herausgeber.

*Weiter, wenn:* Zielwerte erreicht oder Restpunkte vermerkt.
*Ausführlich:* archive/bilder-2026-12/docs/BILDPROZESS.md, archive/bilder-2026-12/docs/SYMBOLPROZESS.md

### Fassung 1.0 – gültig ab 2026-10-14

*Änderung:* Erste Fassung: Blindtest mit Legende.

1. **Zeichnen** (Werkzeug (feste Prüfung)): Das Werkzeug zeichnet das Bild aus Bildauftrag und Zeichen des Bildlexikons (Stil Symbol bzw. Anime).
2. **Blindtest** (Weitere Instanz (prüft)): Eine weitere Instanz beschreibt das Bild mit der Legende, ohne den Auftrag. Prüft: Handelnde, Wer-zu-wem, Reihenfolge. Zurück zu «Zeichnen», wenn Abweichung.
3. **Liste offener Punkte** (Herausgeber): Was nach drei Runden offen ist, kommt auf eine kurze Liste für den Herausgeber.

*Weiter, wenn:* Blindtest ohne Abweichung oder Restpunkte vermerkt.
*Ausführlich:* archive/bilder-2026-12/docs/BILDSPRACHE.md

## Bilder im Aquarellstil (`PROC-BILD-AQUARELL`)

Gemalte Szenen nach dem Styleguide «Visuelle Bibel», geprüft nach festen Regeln, bis kein Mensch mehr drüberschauen muss.

### Fassung 2.5 – gültig ab 2026-11-21 (aktuell)

*Änderung:* Strukturbilder mit Bildern aus dem Bildlexikon (Rückmeldung Herausgeber): die Anordnung zeichnet das Werkzeug aus Daten, Personen, Orte, Gegenstände und Zeichen der Glieder sind die gemalten, geprüften Einzelbilder des Bildlexikons, Gott der gezeichnete Strahlenkranz; Rahmen und Mitte als ineinanderliegende Rahmen; Betonung als Fläche statt Rahmen, Layoutprüfung aller Kacheln auf Überlappungen.

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).
2. **Form je Feld** (Bearbeitende Instanz): Aus dem Inhalt wird für jedes Feld die Form gewählt und begründet: gemalte Szene, wo der Text erzählt oder ein Geschehen schildert; sonst ein gezeichnetes Strukturbild (Spalten, Kette, Raster, Kurve, Spiegel, Reihe, Ebenen, Ringe).
3. **Zitate und Band** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen. Prüft: Zitat wörtlich, Band lesbar. Zurück zu «Szenenplan», wenn Abweichung.
4. **Strukturbild zeichnen** (Werkzeug (feste Prüfung)): Strukturfelder zeichnet das Werkzeug aus den Elementen des Szenenplans, zweisprachig, im Format der gemalten Kacheln. Prüft: Beschriftungen passen, alle Stellen gültig, jede Beschriftung auch auf Züritüütsch.
5. **Bilder aus dem Bildlexikon** (Werkzeug (feste Prüfung)): Glieder eines Strukturbilds nennen Einträge des Bildlexikons (Person, Gruppe, Ort, Gegenstand, Zeichen). Gezeigt wird das gemalte und geprüfte Einzelbild des Eintrags (Schritte p1–p5), dasselbe wie im Bildlexikon; Gott als goldener Strahlenkranz mit dem Gottesnamen, gezeichnet, nie als Mensch. Fehlt das Bild noch, bleibt das Glied ohne Bild.
6. **Malen** (Bildmodell): Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
7. **Blind beschreiben** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle.
8. **Regeln prüfen** (Weitere Instanz (prüft)): Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln fragt eine zweite, genauere Instanz noch zweimal; die Mehrheit der drei Antworten gilt. Prüft: alle Pflichtregeln erfüllt.
9. **Köpfe orten** (Weitere Instanz (prüft)): Auf einem eingeblendeten Koordinatengitter werden alle Köpfe geortet und die erwarteten Figuren zugeordnet.
10. **Variante wählen** (Werkzeug (feste Prüfung)): Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt, Platz für alle Blasen hat und die Reihenfolge der Sprecher einhält; gewählt wird die mit den meisten Punkten. Prüft: Pflichtregeln, Platz für Blasen, wer zuerst spricht, steht links. Zurück zu «Malen», wenn keine brauchbare Variante: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden.
11. **Blasen setzen** (Werkzeug (feste Prüfung)): Blasen nur auf leerem Papier: eine Belegungskarte aus dem Bild selbst zeigt, wo gemalt ist (Figuren, Hände, gehaltene Dinge, Bauten); dazu die georteten Köpfe. Beste Anordnung aller Blasen über den Köpfen, mindestens 12 Punkte vom Bildrand, Schrift mindestens 19, keine Spitze läuft durch eine andere Blase. Umriss und Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen; Gedanken als Wolke.
12. **Schlussprüfung** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste, gehaltenem Gegenstand oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Was nicht besteht, fragt die zweite Instanz noch zweimal; die Mehrheit gilt. Prüft: Sprecher richtig, nichts verdeckt, lesbar, Moment. Zurück zu «Blasen setzen», wenn zweiter Blasenversuch nur im oberen Band.
13. **Prüfvermerk** (Werkzeug (feste Prüfung)): Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.

*Weiter, wenn:* Gemalte Felder: alle Pflichtregeln und die Schlussprüfung bestanden; Strukturfelder: feste Prüfungen und Layoutprüfung bestanden; Bilder des Bildlexikons: alle Pflichtregeln bestanden.
*Regeln:* archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md, archive/bilder-2026-12/docs/VISUELLE-SPRACHE.md

### Fassung 2.4 – gültig ab 2026-11-21

*Änderung:* Form je Feld (Entscheid Herausgeber nach der Analyse Visuelle Sprache): gemalt wird nur, was erzählt wird; Strukturbilder zeichnet das Werkzeug aus Daten. Buchgerüst aller 66 Bücher, vorläufig von oben, wo Abschnittsanalysen fehlen.

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).
2. **Form je Feld** (Bearbeitende Instanz): Aus dem Inhalt wird für jedes Feld die Form gewählt und begründet: gemalte Szene, wo der Text erzählt oder ein Geschehen schildert; sonst ein gezeichnetes Strukturbild (Spalten, Kette, Raster, Kurve, Spiegel, Reihe, Ebenen, Ringe).
3. **Zitate und Band** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen. Prüft: Zitat wörtlich, Band lesbar. Zurück zu «Szenenplan», wenn Abweichung.
4. **Strukturbild zeichnen** (Werkzeug (feste Prüfung)): Strukturfelder zeichnet das Werkzeug aus den Elementen des Szenenplans, zweisprachig, im Format der gemalten Kacheln. Prüft: Beschriftungen passen, alle Stellen gültig, jede Beschriftung auch auf Züritüütsch.
5. **Malen** (Bildmodell): Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
6. **Blind beschreiben** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle.
7. **Regeln prüfen** (Weitere Instanz (prüft)): Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln fragt eine zweite, genauere Instanz noch zweimal; die Mehrheit der drei Antworten gilt. Prüft: alle Pflichtregeln erfüllt.
8. **Köpfe orten** (Weitere Instanz (prüft)): Auf einem eingeblendeten Koordinatengitter werden alle Köpfe geortet und die erwarteten Figuren zugeordnet.
9. **Variante wählen** (Werkzeug (feste Prüfung)): Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt, Platz für alle Blasen hat und die Reihenfolge der Sprecher einhält; gewählt wird die mit den meisten Punkten. Prüft: Pflichtregeln, Platz für Blasen, wer zuerst spricht, steht links. Zurück zu «Malen», wenn keine brauchbare Variante: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden.
10. **Blasen setzen** (Werkzeug (feste Prüfung)): Blasen nur auf leerem Papier: eine Belegungskarte aus dem Bild selbst zeigt, wo gemalt ist (Figuren, Hände, gehaltene Dinge, Bauten); dazu die georteten Köpfe. Beste Anordnung aller Blasen über den Köpfen, mindestens 12 Punkte vom Bildrand, Schrift mindestens 19, keine Spitze läuft durch eine andere Blase. Umriss und Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen; Gedanken als Wolke.
11. **Schlussprüfung** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste, gehaltenem Gegenstand oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Was nicht besteht, fragt die zweite Instanz noch zweimal; die Mehrheit gilt. Prüft: Sprecher richtig, nichts verdeckt, lesbar, Moment. Zurück zu «Blasen setzen», wenn zweiter Blasenversuch nur im oberen Band.
12. **Prüfvermerk** (Werkzeug (feste Prüfung)): Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.

*Weiter, wenn:* Gemalte Felder: alle Pflichtregeln und die Schlussprüfung bestanden; Strukturfelder: feste Prüfungen des Werkzeugs bestanden.
*Regeln:* archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md, archive/bilder-2026-12/docs/VISUELLE-SPRACHE.md

### Fassung 2.4 – gültig ab 2026-10-28

*Änderung:* Bildlexikon im Aquarellstil (Entscheid Herausgeber): je Lexikon-Eintrag ein gemaltes Einzelporträt bzw. eine Vignette, automatisch geprüft wie die Szenen (Blindbeschreibung, Regeln, Vergleich mit Beschreibung und Lexikon); geprüfte Porträts gehen beim Malen der Szenen als Vorlage mit.

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).
2. **Form je Feld** (Bearbeitende Instanz): Aus dem Inhalt wird für jedes Feld die Form gewählt und begründet: gemalte Szene, wo der Text erzählt oder ein Geschehen schildert; sonst ein gezeichnetes Strukturbild (Spalten, Kette, Raster, Kurve, Spiegel, Reihe, Ebenen, Ringe).
3. **Zitate und Band** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen. Prüft: Zitat wörtlich, Band lesbar. Zurück zu «Szenenplan», wenn Abweichung.
4. **Strukturbild zeichnen** (Werkzeug (feste Prüfung)): Strukturfelder zeichnet das Werkzeug aus den Elementen des Szenenplans, zweisprachig, im Format der gemalten Kacheln. Prüft: Beschriftungen passen, alle Stellen gültig, jede Beschriftung auch auf Züritüütsch.
5. **Malen** (Bildmodell): Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
6. **Blind beschreiben** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle.
7. **Regeln prüfen** (Weitere Instanz (prüft)): Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln fragt eine zweite, genauere Instanz noch zweimal; die Mehrheit der drei Antworten gilt. Prüft: alle Pflichtregeln erfüllt.
8. **Köpfe orten** (Weitere Instanz (prüft)): Auf einem eingeblendeten Koordinatengitter werden alle Köpfe geortet und die erwarteten Figuren zugeordnet.
9. **Variante wählen** (Werkzeug (feste Prüfung)): Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt, Platz für alle Blasen hat und die Reihenfolge der Sprecher einhält; gewählt wird die mit den meisten Punkten. Prüft: Pflichtregeln, Platz für Blasen, wer zuerst spricht, steht links. Zurück zu «Malen», wenn keine brauchbare Variante: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden.
10. **Blasen setzen** (Werkzeug (feste Prüfung)): Blasen nur auf leerem Papier: eine Belegungskarte aus dem Bild selbst zeigt, wo gemalt ist (Figuren, Hände, gehaltene Dinge, Bauten); dazu die georteten Köpfe. Beste Anordnung aller Blasen über den Köpfen, mindestens 12 Punkte vom Bildrand, Schrift mindestens 19, keine Spitze läuft durch eine andere Blase. Umriss und Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen; Gedanken als Wolke.
11. **Schlussprüfung** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste, gehaltenem Gegenstand oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Was nicht besteht, fragt die zweite Instanz noch zweimal; die Mehrheit gilt. Prüft: Sprecher richtig, nichts verdeckt, lesbar, Moment. Zurück zu «Blasen setzen», wenn zweiter Blasenversuch nur im oberen Band.
12. **Prüfvermerk** (Werkzeug (feste Prüfung)): Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.

*Weiter, wenn:* Alle Pflichtregeln und die Schlussprüfung bestanden; Porträts: alle Pflichtregeln bestanden.
*Regeln:* archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d, archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/portraets.json@2026-10-28
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md

### Fassung 2.3 – gültig ab 2026-10-28

*Änderung:* Zwei prüfende Instanzen: eine günstige prüft alles, eine genauere entscheidet nur, wo eine Pflichtregel nicht besteht (Messung am Prüfsatz mit 20 Bildern bekannten Urteils). Gesicht Jesu: auch schräg oder im Profil gilt als sichtbar.

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).
2. **Zitate und Band** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen. Prüft: Zitat wörtlich, Band lesbar. Zurück zu «Szenenplan», wenn Abweichung.
3. **Malen** (Bildmodell): Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
4. **Blind beschreiben** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle.
5. **Regeln prüfen** (Weitere Instanz (prüft)): Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln fragt eine zweite, genauere Instanz noch zweimal; die Mehrheit der drei Antworten gilt. Prüft: alle Pflichtregeln erfüllt.
6. **Köpfe orten** (Weitere Instanz (prüft)): Auf einem eingeblendeten Koordinatengitter werden alle Köpfe geortet und die erwarteten Figuren zugeordnet.
7. **Variante wählen** (Werkzeug (feste Prüfung)): Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt, Platz für alle Blasen hat und die Reihenfolge der Sprecher einhält; gewählt wird die mit den meisten Punkten. Prüft: Pflichtregeln, Platz für Blasen, wer zuerst spricht, steht links. Zurück zu «Malen», wenn keine brauchbare Variante: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden.
8. **Blasen setzen** (Werkzeug (feste Prüfung)): Blasen nur auf leerem Papier: eine Belegungskarte aus dem Bild selbst zeigt, wo gemalt ist (Figuren, Hände, gehaltene Dinge, Bauten); dazu die georteten Köpfe. Beste Anordnung aller Blasen über den Köpfen, mindestens 12 Punkte vom Bildrand, Schrift mindestens 19, keine Spitze läuft durch eine andere Blase. Umriss und Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen; Gedanken als Wolke.
9. **Schlussprüfung** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste, gehaltenem Gegenstand oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Was nicht besteht, fragt die zweite Instanz noch zweimal; die Mehrheit gilt. Prüft: Sprecher richtig, nichts verdeckt, lesbar, Moment. Zurück zu «Blasen setzen», wenn zweiter Blasenversuch nur im oberen Band.
10. **Prüfvermerk** (Werkzeug (feste Prüfung)): Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.

*Weiter, wenn:* Alle Pflichtregeln und die Schlussprüfung bestanden.
*Regeln:* archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md

### Fassung 2.2 – gültig ab 2026-10-28

*Änderung:* Blasen nur auf leerem Papier (Belegungskarte aus dem Bild), Mindestabstand zum Rand, keine Spitze durch eine andere Blase; Umriss mit Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen (Hinweise Herausgeber).

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).
2. **Zitate und Band** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen. Prüft: Zitat wörtlich, Band lesbar. Zurück zu «Szenenplan», wenn Abweichung.
3. **Malen** (Bildmodell): Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
4. **Blind beschreiben** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle.
5. **Regeln prüfen** (Weitere Instanz (prüft)): Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln werden zweimal neu gefragt, die Mehrheit gilt. Prüft: alle Pflichtregeln erfüllt.
6. **Köpfe orten** (Weitere Instanz (prüft)): Auf einem eingeblendeten Koordinatengitter werden alle Köpfe geortet und die erwarteten Figuren zugeordnet.
7. **Variante wählen** (Werkzeug (feste Prüfung)): Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt, Platz für alle Blasen hat und die Reihenfolge der Sprecher einhält; gewählt wird die mit den meisten Punkten. Prüft: Pflichtregeln, Platz für Blasen, wer zuerst spricht, steht links. Zurück zu «Malen», wenn keine brauchbare Variante: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden.
8. **Blasen setzen** (Werkzeug (feste Prüfung)): Blasen nur auf leerem Papier: eine Belegungskarte aus dem Bild selbst zeigt, wo gemalt ist (Figuren, Hände, gehaltene Dinge, Bauten); dazu die georteten Köpfe. Beste Anordnung aller Blasen über den Köpfen, mindestens 12 Punkte vom Bildrand, Schrift mindestens 19, keine Spitze läuft durch eine andere Blase. Umriss und Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen; Gedanken als Wolke.
9. **Schlussprüfung** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste, gehaltenem Gegenstand oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Prüft: Sprecher richtig, nichts verdeckt, lesbar, Moment. Zurück zu «Blasen setzen», wenn zweiter Blasenversuch nur im oberen Band.
10. **Prüfvermerk** (Werkzeug (feste Prüfung)): Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.

*Weiter, wenn:* Alle Pflichtregeln und die Schlussprüfung bestanden.
*Regeln:* archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28b
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md

### Fassung 2.1 – gültig ab 2026-10-28

*Änderung:* Köpfe auf Koordinatengitter, Zweitmeinung (Mehrheit aus drei), beste Blasenanordnung, feste Regeln für Platz, Schriftgrösse und Reihenfolge schon bei der Wahl.

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).
2. **Zitate und Band** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen. Prüft: Zitat wörtlich, Band lesbar. Zurück zu «Szenenplan», wenn Abweichung.
3. **Malen** (Bildmodell): Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
4. **Blind beschreiben** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle.
5. **Regeln prüfen** (Weitere Instanz (prüft)): Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln werden zweimal neu gefragt, die Mehrheit gilt. Prüft: alle Pflichtregeln erfüllt.
6. **Köpfe orten** (Weitere Instanz (prüft)): Auf einem eingeblendeten Koordinatengitter werden alle Köpfe geortet und die erwarteten Figuren zugeordnet.
7. **Variante wählen** (Werkzeug (feste Prüfung)): Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt, Platz für alle Blasen hat und die Reihenfolge der Sprecher einhält; gewählt wird die mit den meisten Punkten. Prüft: Pflichtregeln, Platz für Blasen, wer zuerst spricht, steht links. Zurück zu «Malen», wenn keine brauchbare Variante: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden.
8. **Blasen setzen** (Werkzeug (feste Prüfung)): Beste Anordnung aller Blasen über den Köpfen, Schrift mindestens 19, Gedanken als Wolke.
9. **Schlussprüfung** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Prüft: Sprecher richtig, nichts verdeckt, lesbar, Moment. Zurück zu «Blasen setzen», wenn zweiter Blasenversuch nur im oberen Band.
10. **Prüfvermerk** (Werkzeug (feste Prüfung)): Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.

*Weiter, wenn:* Alle Pflichtregeln und die Schlussprüfung bestanden.
*Regeln:* archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28b
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md

### Fassung 2.0 – gültig ab 2026-10-28

*Änderung:* Automatische Prüfung: Regeln auf drei Ebenen, Wahl der Variante, Blasen und Schlussprüfung ohne Handarbeit.

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).
2. **Zitate und Band** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen. Prüft: Zitat wörtlich, Band lesbar. Zurück zu «Szenenplan», wenn Abweichung.
3. **Malen** (Bildmodell): Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
4. **Blind beschreiben** (Weitere Instanz (prüft)): Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle.
5. **Regeln prüfen** (Weitere Instanz (prüft)): Dieselbe Instanz beantwortet jede Regel einzeln (allgemein, Figur, Feld), zählt verlangte Dinge und gibt Kopfpositionen an. Prüft: alle Pflichtregeln erfüllt.
6. **Variante wählen** (Werkzeug (feste Prüfung)): Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt; gewählt wird die mit den meisten Punkten. Prüft: Pflichtregeln. Zurück zu «Malen», wenn keine brauchbare Variante: neu malen mit Hinweis, höchstens drei Runden.
7. **Blasen setzen** (Werkzeug (feste Prüfung)): Blasen nacheinander über oder neben dem Kopf der sprechenden Person.
8. **Schlussprüfung** (Weitere Instanz (prüft)): Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Prüft: Sprecher richtig, nichts verdeckt, lesbar, Moment. Zurück zu «Blasen setzen», wenn zweiter Blasenversuch nur im oberen Band.
9. **Prüfvermerk** (Werkzeug (feste Prüfung)): Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.

*Weiter, wenn:* Alle Pflichtregeln und die Schlussprüfung bestanden.
*Regeln:* archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md

### Fassung 1.0 – gültig ab 2026-10-27

*Änderung:* Styleguide V1.2 übernommen; Auswahl und Blasen von Hand, Blindtest.

1. **Szenenplan** (Bearbeitende Instanz): Je Bildfeld: Malauftrag, wörtliche Rede aus dem Lesetext, Belege B/R/I.
2. **Zitate** (Werkzeug (feste Prüfung)): Jede Blase steht wörtlich im Vers. Prüft: Zitat wörtlich. Zurück zu «Szenenplan», wenn Abweichung.
3. **Malen** (Bildmodell): Das Bildmodell malt Varianten nach Malauftrag, Stilreferenz und Figurenblatt.
4. **Auswählen und Blasen setzen** (Bearbeitende Instanz): Die bearbeitende Instanz wählt eine Variante und setzt die Blasen.
5. **Blindtest** (Weitere Instanz (prüft)): Eine weitere Instanz beschreibt die fertigen Felder ohne Auftrag; Abweichungen führen zu neuem Malen. Prüft: Stelle, Wer-zu-wem, Figuren. Zurück zu «Malen», wenn Abweichung.
6. **Prüfvermerk** (Bearbeitende Instanz): Ergebnis und offene Punkte im Datensatz.

*Weiter, wenn:* Blindtest ohne Abweichung, offene Punkte vermerkt.
*Ausführlich:* archive/bilder-2026-12/docs/BILDSTIL.md

## Wege in den Text (`PROC-WEGE`)

Dieselbe Stelle auf verschiedene Arten lesen: zur Ruhe kommen, entdecken, verstehen, etwas mitnehmen, zusammen lesen.

### Fassung 1.0 – gültig ab 2026-12-27 (aktuell)

*Änderung:* Erste Fassung (Prototyp): fünf Wege je Abschnitt, Einstieg mit drei Fragen, Pfade, Aufgaben nach festen Regeln.

1. **Stellen für die Pfade auswählen** (Bearbeitende Instanz): Kurze Pfade aus bestehenden Abschnitten zusammenstellen, je Stelle ein Satz, der neugierig macht, ohne die Pointe zu verraten. Nur Stellen, die übersetzt sind. Wörtliche Fragen aus dem Text stehen genau so im Vers.
2. **Einen Weg zusammenstellen** (Werkzeug (feste Prüfung)): Jeder Weg nimmt nur, was zum Abschnitt schon vorliegt: Bibeltext, Kernaussage, Aufbau, Hintergrund, Deutungen, Fragen. Text, Hintergrund und Deutung bleiben getrennt und sind so benannt. Was fehlt, wird ausgelassen und nicht erfunden.
3. **Aufgaben bilden** (Werkzeug (feste Prüfung)): Aufgaben entstehen nach festen Regeln aus dem Text: fehlendes Wort, nächster Satz, fremder Satz, Reihenfolge, Menschen, Orte, Zeit. Gefragt wird nur, was dasteht, nie ein Glaube oder eine Deutung. Genau eine Antwort ist richtig, und zu jeder Antwort steht, woran man sie erkennt. Prüft: genau eine richtige Antwort, keine falsche Antwort ist auch richtig. Zurück zu «Einen Weg zusammenstellen», wenn eine Aufgabe mehrdeutig ist.
4. **Alle Abschnitte durchspielen** (Werkzeug (feste Prüfung)): Eine Prüfung baut jeden Weg für jeden Abschnitt auf und sucht Lücken, doppelte Antworten und fehlende Texte. Prüft: jeder Weg läuft bei jedem Abschnitt, Pfade zeigen auf vorhandene Stellen, Zitate wörtlich. Zurück zu «Einen Weg zusammenstellen», wenn ein Fehler gefunden wird.
5. **Auswahl und Ton** (Herausgeber): Der Herausgeber entscheidet über die Pfade, die Wege und ihren Ton.

*Weiter, wenn:* Jeder Weg läuft bei jedem Abschnitt, jede Aufgabe hat genau eine richtige Antwort.
*Stand:* Stand Entwurf: Auswahl der Pfade, Reihenfolge der Schritte und Schwierigkeit der Aufgaben sind noch nicht mit Leserinnen und Lesern erprobt und nicht fachlich geprüft.
*Ausführlich:* docs/ZUGAENGE.md, docs/LESEFLUSS.md

## Prüfen und veröffentlichen (`PROC-FREIGABE`)

Jeder Stand ist geprüft, versioniert und nachvollziehbar.

### Fassung 3.1 – gültig ab 2026-12-27 (aktuell)

*Änderung:* Neue Fassungen von Übersetzungen erhalten beim Veröffentlichen ihr Datum; veröffentlichte Fassungen dürfen nicht verschwinden.

1. **Validator** (Werkzeug (feste Prüfung)): Schema, IDs, Verweise, Bibelstellen, Quellen, Gleichlauf mit dem Text, Prüfvermerke. Prüft: keine Fehler.
2. **App-Tests** (Werkzeug (feste Prüfung)): Bau der App und automatische Tests im Browser. Prüft: alle Tests bestanden.
3. **Vorschau und Zusammenführen** (Bearbeitende Instanz): Eine Änderung wird auf der Vorschau veröffentlicht und nach bestandenen Prüfungen in den Hauptstand geführt; fremde Änderungen bleiben erhalten. Neue Fassungen von Übersetzungen erhalten davor das Datum des Tages.
4. **Veröffentlichen** (Werkzeug (feste Prüfung)): Jeder Stand des Hauptzweigs wird gebaut, geprüft und veröffentlicht; jede Änderung bleibt mit Grund in der Versionsgeschichte.
5. **Grundsätze** (Herausgeber): Der Herausgeber entscheidet Grundsätze und offene Fragen; Entscheide stehen mit Datum in der Dokumentation.

*Weiter, wenn:* Validator und Tests bestanden, alle Fassungen datiert.
*Ausführlich:* AGENTS.md, docs/LESEFLUSS.md, docs/VERSIONIERUNG.md

### Fassung 3.0 – gültig ab 2026-12-26

*Änderung:* Bildwerkstatt archiviert (Entscheid Herausgeber): Zusammenführen wieder durch die bearbeitende Instanz; Änderungen gehen zuerst auf eine Vorschau.

1. **Validator** (Werkzeug (feste Prüfung)): Schema, IDs, Verweise, Bibelstellen, Quellen, Gleichlauf mit dem Text, Prüfvermerke. Prüft: keine Fehler.
2. **App-Tests** (Werkzeug (feste Prüfung)): Bau der App und automatische Tests im Browser. Prüft: alle Tests bestanden.
3. **Vorschau und Zusammenführen** (Bearbeitende Instanz): Eine Änderung wird auf der Vorschau veröffentlicht und nach bestandenen Prüfungen in den Hauptstand geführt; fremde Änderungen bleiben erhalten.
4. **Veröffentlichen** (Werkzeug (feste Prüfung)): Jeder Stand des Hauptzweigs wird gebaut, geprüft und veröffentlicht; jede Änderung bleibt mit Grund in der Versionsgeschichte.
5. **Grundsätze** (Herausgeber): Der Herausgeber entscheidet Grundsätze und offene Fragen; Entscheide stehen mit Datum in der Dokumentation.

*Weiter, wenn:* Validator und Tests bestanden.
*Ausführlich:* AGENTS.md, docs/LESEFLUSS.md

### Fassung 2.0 – gültig ab 2026-10-28

*Änderung:* Bildläufe werden automatisch zusammengeführt, wenn alle Prüfungen bestanden sind (Entscheid Herausgeber).

1. **Validator** (Werkzeug (feste Prüfung)): Schema, IDs, Verweise, Bibelstellen, Quellen, Gleichlauf mit dem Text, Prüfvermerke. Prüft: keine Fehler.
2. **App-Tests** (Werkzeug (feste Prüfung)): Bau der App und automatische Tests im Browser. Prüft: alle Tests bestanden.
3. **Zusammenführen** (Werkzeug (feste Prüfung)): Läufe der Bildwerkstatt werden automatisch in den Hauptstand übernommen, wenn alle Prüfungen bestanden sind; bei Widersprüchen bricht das Zusammenführen ab.
4. **Veröffentlichen** (Werkzeug (feste Prüfung)): Jeder Stand des Hauptzweigs wird gebaut, geprüft und veröffentlicht; jede Änderung bleibt mit Grund in der Versionsgeschichte.
5. **Grundsätze** (Herausgeber): Der Herausgeber entscheidet Grundsätze und offene Fragen; Entscheide stehen mit Datum in der Dokumentation.

*Weiter, wenn:* Validator und Tests bestanden.
*Ausführlich:* AGENTS.md

### Fassung 1.0 – gültig ab 2026-10-09

*Änderung:* Erste Fassung: bearbeitende Instanz führt Änderungen nach bestandenen Prüfungen zusammen.

1. **Validator** (Werkzeug (feste Prüfung)): Schema, IDs, Verweise, Bibelstellen, Quellen, Gleichlauf mit dem Text, Prüfvermerke. Prüft: keine Fehler.
2. **App-Tests** (Werkzeug (feste Prüfung)): Bau der App und automatische Tests im Browser. Prüft: alle Tests bestanden.
3. **Zusammenführen** (Bearbeitende Instanz): Die bearbeitende Instanz führt geprüfte Änderungen in den Hauptstand.
4. **Veröffentlichen** (Werkzeug (feste Prüfung)): Jeder Stand des Hauptzweigs wird gebaut, geprüft und veröffentlicht; jede Änderung bleibt mit Grund in der Versionsgeschichte.
5. **Grundsätze** (Herausgeber): Der Herausgeber entscheidet Grundsätze und offene Fragen; Entscheide stehen mit Datum in der Dokumentation.

*Weiter, wenn:* Validator und Tests bestanden.
*Ausführlich:* AGENTS.md
