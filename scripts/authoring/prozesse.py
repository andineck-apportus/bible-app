#!/usr/bin/env python3
"""Versionierte Prozessbeschreibungen (docs/PROZESSE.md, data/processes/).

Jeder Prozess hat Fassungen mit Gültigkeit ab Datum. Eine Fassung besteht aus Schritten; jeder Schritt hat eine Rolle:
  bearbeitung  bearbeitende Instanz (erstellt den Entwurf)
  pruefung     weitere, getrennte Instanz (prüft, ohne den Entwurf erstellt zu haben)
  werkzeug     feste Prüfung im Werkzeug (Regel, Validator, Abgleich)
  modell       Bildmodell (malt nach Auftrag)
  herausgabe   Herausgeber (entscheidet Grundsätze und offene Fragen)
Inhalte verweisen auf «PROC-…@Fassung»; frühere Fassungen bleiben abrufbar und werden in der App weiter dargestellt.

Ändert sich ein Ablauf, wird hier eine neue Fassung angelegt (nicht die alte überschrieben):
  python3 scripts/authoring/prozesse.py      # schreibt data/processes/*.json und docs/PROZESSE.md
"""
import copy
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "data/processes"
ROLLEN = {"bearbeitung": "Bearbeitende Instanz", "pruefung": "Weitere Instanz (prüft)", "werkzeug": "Werkzeug (feste Prüfung)",
          "modell": "Bildmodell", "herausgabe": "Herausgeber"}


def s(id_, rolle, titel, tut, ergebnis=None, prueft=None, zurueck=None):
    x = {"id": id_, "role": rolle, "title_de": titel, "do_de": tut}
    if ergebnis:
        x["result_de"] = ergebnis
    if prueft:
        x["checks_de"] = prueft
    if zurueck:
        x["back"] = {"to": zurueck[0], "when_de": zurueck[1]}
    return x


def fassung(version, ab, aenderung, schritte, freigabe, grenzen=None, regeln=None, docs=None):
    v = {"version": version, "valid_from": ab, "change_de": aenderung, "steps": schritte, "gate_de": freigabe}
    if grenzen:
        v["limits_de"] = grenzen
    if regeln:
        v["rules"] = regeln
    if docs:
        v["docs"] = docs
    return v


def ohne(schritte, *ids):
    return [x for x in copy.deepcopy(schritte) if x["id"] not in ids]


def ersetze(schritte, id_, neu):
    return [neu if x["id"] == id_ else x for x in copy.deepcopy(schritte)]


ENTWURF = "Stand Entwurf: Eine fachliche Prüfung durch Personen ist vorgesehen und wird erst eingetragen, wenn sie stattgefunden hat."
P = {}

# ------------------------------------------------------------------ Quellen und Urtext
q11 = [
    s("q1", "bearbeitung", "Quelle finden", "Editionen, Handschriften, Übersetzungen und Hilfsmittel für den Abschnitt suchen; Fassung, Fundort und Nutzungsbedingungen festhalten."),
    s("q2", "bearbeitung", "Recht prüfen", "Nutzungsrecht bestimmen: gemeinfrei, CC0, CC BY, CC BY-SA in den freien Kern; nicht kommerzielle Quellen nur in die Studienschicht; geschützte Quellen nur nennen.",
      "Eintrag im Quellenkatalog mit Nutzungsrecht, Verwendung und Begründung"),
    s("q3", "werkzeug", "Katalog abgleichen", "Der Validator prüft, dass jede Herkunftsadresse im Katalog steht und verwendete Quellen auf vorhandene Dateien zeigen.",
      prueft=["Herkunft im Katalog", "Schichten nicht vermischt"], zurueck=("q2", "Herkunft fehlt oder Schicht falsch")),
    s("q4", "bearbeitung", "Urtext übernehmen", "Edition und Datenversion festlegen, Originaldatei mit Prüfsumme nachweisen, Wörter (Token) mit Morphologie übernehmen.",
      "Text mit stabilen Wort-IDs"),
    s("q5", "werkzeug", "Vollständigkeit prüfen", "Versumfang, Verszählung und Wort-IDs gegen die Edition prüfen.", prueft=["alle Verse vorhanden", "Zählung nach Versifikation"],
      zurueck=("q4", "Lücke oder Zählfehler")),
    s("q6", "herausgabe", "Anfragen", "Bei Quellen mit unklarem Recht fragt der Herausgeber beim Rechteinhaber an; Anfrage und Antwort werden protokolliert."),
]
P["PROC-QUELLEN"] = {"names": {"de": "Quellen und Urtext", "en": "Sources and original text"}, "group": "text",
    "purpose_de": "Nur Quellen verwenden, deren Recht geklärt ist, und den Urtext nachvollziehbar übernehmen.",
    "versions": [
        fassung("1.0", "2026-10-09", "Lizenzschichten: freier Kern und Studienschicht getrennt.", ohne(q11, "q3", "q6"),
                "Quelle mit geklärtem Recht und vollständiger, geprüfter Text.", docs=["LIZENZEN.md", "docs/QUELLEN.md"]),
        fassung("1.1", "2026-10-13", "Quellenkatalog mit Abgleich im Validator; Anfragen an Rechteinhaber protokolliert.", q11,
                "Quelle im Katalog, Recht geklärt, Text vollständig und geprüft.", docs=["LIZENZEN.md", "docs/QUELLEN.md", "docs/ANFRAGEN.md"]),
        fassung("1.2", "2026-12-27", "Geregelt, was geschieht, wenn eine Quelle erst nach der Übersetzung dazukommt.", q11 + [
                    s("q7", "bearbeitung", "Bei übersetzten Abschnitten nachtragen", "Kommt eine Quelle dazu, nachdem ein Abschnitt übersetzt ist, wird er nur dort neu geprüft, wo die Quelle etwas anderes bietet. Ändert sich der Text, entsteht eine neue Fassung; sonst wird nur festgehalten, dass die Quelle beigezogen ist.",
                      "Je Abschnitt ersichtlich, welche Quellen beigezogen sind")],
                "Quelle im Katalog, Recht geklärt, Text vollständig und geprüft; betroffene Abschnitte bekannt.", docs=["LIZENZEN.md", "docs/QUELLEN.md", "docs/ANFRAGEN.md", "docs/QUELLEN-NACHTRAGEN.md"])]}

# ------------------------------------------------------------------ Lesarten
l10 = [
    s("l1", "werkzeug", "Zeugen vergleichen", "Handschriften und Textausgaben Wort für Wort vergleichen (Kollation); Abweichungen als Lesarten mit ihren Zeugen erfassen."),
    s("l2", "bearbeitung", "Lesarten ordnen", "Lesarten zu Variationsstellen zusammenfassen; Belegarten trennen (Handschrift, Apparat, Sekundärtranskription)."),
    s("l3", "bearbeitung", "Textgrundlage festhalten", "Die Lesart, der die Übersetzung folgt, als begründete, revidierbare Entscheidung mit Alternativen ablegen – keine Entscheidung über «richtig»."),
    s("l4", "pruefung", "Gegenprüfen", "Eine weitere Instanz prüft Zeugenangaben und Zuordnung gegen die Quellen.", prueft=["Zeugen stimmen", "Belegart richtig"], zurueck=("l2", "Abweichung")),
    s("l5", "werkzeug", "Validator", "Verweise auf Lesarten, Zeugen und Wort-IDs prüfen.", prueft=["alle Verweise gültig"]),
]
P["PROC-LESARTEN"] = {"names": {"de": "Lesarten (Textkritik)", "en": "Readings (textual criticism)"}, "group": "text",
    "purpose_de": "Zeigen, wo alte Handschriften voneinander abweichen, mit Zeugen, ohne zu entscheiden, was richtig ist.",
    "versions": [fassung("1.0", "2026-10-09", "Erste Fassung.", l10, "Alle Lesarten mit Zeugen, Textgrundlage begründet.", ENTWURF, docs=["docs/GESICHERTHEIT.md"])]}

# ------------------------------------------------------------------ Übersetzung
u12 = [
    s("u1", "bearbeitung", "Übersetzen", "Aus dem Urtext (Griechisch, Hebräisch) übersetzen, wörtlich orientiert in verständlichem Deutsch; Grundentscheide des Buchs einhalten (Schlüsselwörter, Erzählzeit).",
      "Lesetext je Vers"),
    s("u2", "bearbeitung", "Wörter zuordnen", "Jedes deutsche Wort den Wörtern des Urtexts zuordnen (Wortzuordnung).", "Wortzuordnung"),
    s("u3", "bearbeitung", "Entscheide festhalten", "Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten. Wirkt eine wörtliche Wendung heute gegen ihren Sinn, gibt der Lesetext den Sinn wieder; die wörtliche Fassung steht als Alternative.",
      "Entscheide und Alternativen beim Vers"),
    s("u4", "pruefung", "Inhalt prüfen", "Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem.", prueft=["treu zum Urtext", "nichts ergänzt, nichts weggelassen"],
      zurueck=("u1", "Abweichung vom Urtext")),
    s("u5", "pruefung", "Sprache prüfen", "Eine weitere Instanz prüft Grammatik, Schweizer Rechtschreibung, heutigen Ausdruck und Lesefluss; geglättet wird nur, soweit Bedeutung, Zeitform, Satzart und Wortzuordnung erhalten bleiben.",
      prueft=["Grammatik und Rechtschreibung", "keine steifen oder wörtlich übertragenen Wendungen"], zurueck=("u1", "sprachlicher Mangel")),
    s("u6", "werkzeug", "Validator", "Wortzuordnung, Verse und Verweise prüfen.", prueft=["jedes Wort zugeordnet", "Verse vollständig"]),
]
# Ab 1.4: strittige Stellen des Alten Testaments (Entscheid Andi Neck 2026-12-27)
u14 = [
    s("u8", "bearbeitung", "Strittige Stellen nachschlagen (Altes Testament)", "Grundtext bleibt der hebräische Text (WLC). Für jede Stelle des Abschnitts, die der textkritische Bericht der UBS behandelt, und wo der hebräische Text unverständlich oder lückenhaft wirkt: den Bericht und die alten Zeugen nachschlagen (Septuaginta, Vulgata, Peschitta, koptische Übersetzungen, Samaritanus, Texte vom Toten Meer), soweit sie den Vers enthalten.",
      "Je strittige Stelle: andere Lesart mit Bewertung oder «ohne Wirkung im Text»")] + ersetze(ersetze(ersetze(u12,
    "u3", s("u3", "bearbeitung", "Entscheide festhalten", next(x for x in u12 if x["id"] == "u3")["do_de"] + " Strittige Stellen im Alten Testament: Der Lesetext folgt dem hebräischen Grundtext. Eine andere, gut begründete Lesart steht als andere Möglichkeit beim Vers, mit Bewertung und wichtigsten Zeugen. Gut begründet heisst: Der UBS-Bericht zieht sie vor oder bewertet den hebräischen Text nur mit C oder D, oder hebräische Handschriften oder mindestens zwei voneinander unabhängige alte Übersetzungen stützen sie. Beruht sie nur auf nicht kommerziell lizenzierten Quellen, kommt sie in die nicht kommerzielle Schicht.",
      "Entscheide und Alternativen beim Vers")),
    "u4", s("u4", "pruefung", "Inhalt prüfen", "Eine weitere Instanz prüft gegen den Urtext: Bedeutung, Zeitform, Satzart, Handelnde, Wer-zu-wem; im Alten Testament auch die Beurteilung der strittigen Stellen.",
      prueft=["treu zum Urtext", "nichts ergänzt, nichts weggelassen", "strittige Stellen richtig beurteilt, Zeugen stimmen"], zurueck=("u1", "Abweichung vom Urtext"))),
    "u6", s("u6", "werkzeug", "Validator", "Wortzuordnung, Verse und Verweise prüfen; im Alten Testament, ob jede Stelle des UBS-Berichts im Abschnitt beurteilt ist.",
      prueft=["jedes Wort zugeordnet", "Verse vollständig", "jede strittige Stelle beurteilt"]))
# Ab 1.5: welche ganzen Verse im Lesetext stehen, für beide Testamente (Entscheid Andi Neck 2026-12-27, docs/VERSBESTAND.md)
u15 = [
    s("u9", "bearbeitung", "Bestand der Verse festlegen", "Welche ganzen Verse stehen im Lesetext? Er folgt dem Grundtext (Altes Testament: Westminster Leningrad Codex, Neues Testament: SBLGNT). Fehlt dort ein Vers, den die ältesten Handschriften haben, wird er aufgenommen, mit Hinweis. Hat der Grundtext einen Vers, der in den ältesten Handschriften fehlt, bleibt er im Text, mit Strich am Rand. Fehlt ein Vers im Grundtext und auch in den ältesten Handschriften, oder sind diese uneinig, steht «[–]»; Wortlaut und Herkunft stehen beim Vers. Älteste Handschriften sind im Neuen Testament Sinaiticus und Vaticanus, im Alten die hebräischen Handschriften samt den Texten vom Toten Meer, beurteilt nach dem UBS-Bericht.",
      "Je Vers: im Text, im Text mit Kennzeichnung oder «[–]»")] + ersetze(ersetze(u14,
    "u3", s("u3", "bearbeitung", "Entscheide festhalten", next(x for x in u14 if x["id"] == "u3")["do_de"].replace("Strittige Stellen im Alten Testament: Der Lesetext folgt dem hebräischen Grundtext. ",
      "Einzelne Wörter und Versteile: Der Lesetext folgt in beiden Testamenten dem Grundtext; andere Lesarten, die den Sinn verändern, stehen beim Vers. Strittige Stellen im Alten Testament: "),
      "Entscheide und Alternativen beim Vers")),
    "u6", s("u6", "werkzeug", "Validator", "Wortzuordnung, Verse und Verweise prüfen; im Neuen Testament, ob der Bestand der Verse der Regel folgt; im Alten, ob jede Stelle des UBS-Berichts im Abschnitt beurteilt ist.",
      prueft=["jedes Wort zugeordnet", "Verse vollständig", "gekennzeichnet ist genau, was den ältesten Handschriften fehlt", "jede strittige Stelle beurteilt"]))
u7 = s("u7", "werkzeug", "Fassung kennzeichnen", "Regelstand, beigezogene Quellen und Grund der Änderung zur Fassung schreiben; die bisherige veröffentlichte Fassung kommt unverändert ins Archiv.",
       prueft=["Regelstand und Quellen genannt", "jede veröffentlichte Fassung wiederherstellbar"])
P["PROC-UEBERSETZUNG"] = {"names": {"de": "Übersetzung aus dem Urtext", "en": "Translation from the original"}, "group": "text",
    "purpose_de": "Eine eigene, nachvollziehbare Übersetzung aus dem Urtext: treu, verständlich, mit offengelegten Entscheiden.",
    "versions": [
        fassung("1.0", "2026-10-09", "Erste Fassung: Übersetzung mit Wortzuordnung und Entscheiden, inhaltliche Prüfung.", ohne(u12, "u5"), "Lesetext geprüft, Wortzuordnung vollständig.", ENTWURF),
        fassung("1.1", "2026-10-13", "Sprachliche Prüfung als eigener Schritt nach der inhaltlichen.", ersetze(u12, "u3", s("u3", "bearbeitung", "Entscheide festhalten", "Wo die Übersetzung glättet, deutet oder einer Tradition folgt, Entscheid mit Begründung und Alternative festhalten.", "Entscheide und Alternativen beim Vers")),
                "Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig.", ENTWURF),
        fassung("1.2", "2026-10-24", "Wendungen, die heute gegen ihren Sinn wirken, gibt der Lesetext dem Sinn nach wieder; die wörtliche Fassung bleibt als Alternative (z. B. Mt 5,37).", u12,
                "Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig.", ENTWURF, docs=["docs/ENTSCHEIDUNGEN.md"]),
        fassung("1.3", "2026-12-27", "Jede Fassung nennt Regelstand, beigezogene Quellen und Datum; frühere veröffentlichte Fassungen bleiben im Archiv.", u12 + [u7],
                "Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig, Fassung gekennzeichnet.", ENTWURF, docs=["docs/ENTSCHEIDUNGEN.md", "docs/VERSIONIERUNG.md"]),
        fassung("1.4", "2026-12-27", "Strittige Stellen im Alten Testament: Der UBS-Bericht und die alten Übersetzungen werden beigezogen. Der Lesetext folgt weiter dem hebräischen Text; gut begründete andere Lesarten stehen mit Bewertung beim Vers.", u14 + [u7],
                "Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig, strittige Stellen im Alten Testament beurteilt, Fassung gekennzeichnet.",
                ENTWURF + " Der UBS-Bericht zum Alten Testament stammt aus den Jahren 1973 bis 1980 und nennt nicht alle Zeugen; die Verszählung der alten Übersetzungen ist maschinell umgerechnet.",
                docs=["docs/ENTSCHEIDUNGEN.md", "docs/VERSIONIERUNG.md", "docs/DATENMODELL.md"]),
        fassung("1.5", "2026-12-27", "Geregelt für die ganze Bibel, welche Verse im Lesetext stehen: Er folgt dem Grundtext; fehlt dort ein ganzer Vers, den die ältesten Handschriften haben, wird er aufgenommen. Jede Abweichung ist beim Vers sichtbar.", u15 + [u7],
                "Bestand der Verse nach der Regel, Lesetext inhaltlich und sprachlich geprüft, Wortzuordnung vollständig, strittige Stellen im Alten Testament beurteilt, Fassung gekennzeichnet.",
                ENTWURF + " Die Regel sagt nicht, welcher Text ursprünglich ist. Der Bestand der Handschriften im Neuen Testament stammt aus den Abschriften des CNTR, nicht aus eigener Prüfung an den Handschriften. Der UBS-Bericht zum Alten Testament stammt aus den Jahren 1973 bis 1980 und nennt nicht alle Zeugen; die Verszählung der alten Übersetzungen ist maschinell umgerechnet.",
                docs=["docs/VERSBESTAND.md", "docs/ENTSCHEIDUNGEN.md", "docs/VERSIONIERUNG.md", "docs/DATENMODELL.md"])]}

m10 = [
    s("m1", "bearbeitung", "Aus dem Urtext übersetzen", "Jede Sprach- oder Mundartfassung entsteht als eigene Schicht direkt aus dem Urtext, mit Wortzuordnung; die hochdeutsche Fassung dient nur zur Kontrolle.", "Lesetext der Schicht"),
    s("m2", "bearbeitung", "Schicht beschreiben", "Sprache, Zielgruppe, Schreibweise (z. B. Züritüütsch nach Dieth) und Ton festhalten; Entscheide wie bei der Übersetzung."),
    s("m3", "pruefung", "Inhalt prüfen", "Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung.", prueft=["treu zum Urtext"], zurueck=("m1", "Abweichung")),
    s("m4", "pruefung", "Sprache prüfen", "Eine weitere Instanz prüft Schreibweise, Wortwahl und Lesefluss der Mundart.", prueft=["festgelegte Schreibweise", "idiomatisch"], zurueck=("m1", "Mangel")),
    s("m5", "herausgabe", "Muttersprachlich prüfen", "Eine Person mit dieser Muttersprache liest gegen; erst dann wird die Prüfung eingetragen."),
]
m20 = [
    s("m1", "bearbeitung", "Aus dem Urtext übersetzen", "Jede Sprach- oder Mundartfassung entsteht als eigene Schicht direkt aus dem Urtext, mit Wortzuordnung; die hochdeutsche Fassung dient nur zur Kontrolle. Züritüütsch nach dem Regelwerk: Schreibung, Formen, Wortwahl, Satzbau."),
    s("m2", "bearbeitung", "Schicht beschreiben", "Sprache, Zielgruppe, Schreibweise (Züritüütsch nach Regelwerk) und Ton festhalten; Entscheide wie bei der Übersetzung."),
    s("m6", "werkzeug", "Regelwerk prüfen", "Das Werkzeug prüft Schreibung und Formen gegen die Wortliste und Muster des Regelwerks; Funde brechen die Prüfung ab.", prueft=["keine abgelöste Form", "keine Dieth-Sonderzeichen"], zurueck=("m1", "Fund")),
    s("m3", "pruefung", "Inhalt prüfen", "Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung.", prueft=["treu zum Urtext"], zurueck=("m1", "Abweichung")),
    s("m4", "pruefung", "Sprache prüfen", "Eine weitere Instanz prüft Wortwahl, Satzbau und Lesefluss gegen das Regelwerk. Ungeregelte Fälle werden als Regelvorschlag gemeldet, festgelegt und dann für alle Texte gleich angewendet.", prueft=["Regelwerk eingehalten", "idiomatisch", "keine Einzelkorrektur ohne Regel"], zurueck=("m1", "Mangel")),
    s("m5", "herausgabe", "Muttersprachlich prüfen", "Eine Person mit dieser Muttersprache liest gegen; erst dann wird die Prüfung eingetragen."),
]
m30 = ersetze(ersetze(ersetze(m20,
    "m1", s("m1", "bearbeitung", "Aus dem Urtext übersetzen", "Jede Sprach- oder Mundartfassung entsteht als eigene Schicht direkt aus dem Urtext, mit Wortzuordnung; die hochdeutsche Fassung dient nur zur Kontrolle. Im Züritüütsch geht der Lesefluss vor der Wörtlichkeit: den ganzen Abschnitt verstehen, ihn so fassen, wie man ihn jemandem mündlich sagen würde, und danach mit dem Urtext vergleichen. Frei sind Satzbau, Bindewörter und Hauptwörter, die man als Verb sagt; fest bleiben Bedeutung, Handelnde, Zeitstufe, Leitwörter, verständliche Bilder und Offenes. Schreibung, Formen und Wortwahl nach dem Regelwerk.")),
    "m3", s("m3", "pruefung", "Inhalt prüfen", "Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung: Ist alles Wesentliche da, ist nichts dazugekommen, bleibt Offenes offen? Ein anderer Satzbau ist kein Mangel.", prueft=["gleiche Bedeutung wie der Urtext", "nichts Wesentliches weggelassen oder dazugedeutet"], zurueck=("m1", "Abweichung"))),
    "m4", s("m4", "pruefung", "Sprache prüfen", "Eine weitere Instanz liest nur die Mundart, ohne Urtext: Versteht man es beim ersten Hören, und redet man so? Danach Wortwahl und Formen gegen das Regelwerk. Ungeregelte Fälle werden als Regelvorschlag gemeldet, festgelegt und dann für alle Texte gleich angewendet.", prueft=["beim ersten Hören verständlich", "Regelwerk eingehalten", "keine Einzelkorrektur ohne Regel"], zurueck=("m1", "Mangel")))
_m1 = next(x for x in m30 if x["id"] == "m1")
m31 = ersetze(ersetze(m30,
    "m1", s("m1", "bearbeitung", _m1["title_de"], _m1["do_de"].replace(" Schreibung, Formen und Wortwahl", " Ist der Sinn sicher, steht der heutige Ausdruck im Text; gibt es mehrere begründbare Deutungen, bleibt der Wortlaut des Urtexts, und die Deutungen stehen beim Vers. Was man heute nicht mehr kennt, erklärt der Kontext. Schreibung, Formen und Wortwahl"))),
    "m3", s("m3", "pruefung", "Inhalt prüfen", "Eine weitere Instanz vergleicht mit dem Urtext und der Kontrollübersetzung: Ist alles Wesentliche da, ist nichts dazugekommen, bleibt Offenes offen? Sagt die Mundart etwas, das im Hochdeutschen offen ist, geht sie zurück zum Wortlaut. Ein anderer Satzbau ist kein Mangel.", prueft=["gleiche Bedeutung wie der Urtext", "nichts Wesentliches weggelassen oder dazugedeutet", "keine Deutung im Lesetext"], zurueck=("m1", "Abweichung")))
P["PROC-MUNDART"] = {"names": {"de": "Weitere Sprachen und Mundarten", "en": "Further languages and dialects"}, "group": "text",
    "purpose_de": "Jede Sprache und Mundart eigenständig aus dem Urtext, nicht aus dem Hochdeutschen abgeleitet.",
    "versions": [fassung("1.0", "2026-10-13", "Erste Fassung (Züritüütsch).", m10, "Inhaltlich und sprachlich geprüft; muttersprachliche Prüfung vorgesehen.", ENTWURF),
                 fassung("2.0", "2026-11-21", "Züritüütsch nach verbindlichem Regelwerk (Gallmann, Zürichdeutsches Wörterbuch, für Formen und Wortschatz; SRF-Merkblatt für die Schreibung, im Zweifel nahe am Hochdeutschen); Rückmeldungen werden als allgemeine Regel gefasst und maschinell geprüft, nicht als Einzelkorrektur (Entscheid Herausgeber).",
                         m20, "Regelwerk eingehalten (Werkzeug), inhaltlich und sprachlich geprüft; muttersprachliche Prüfung vorgesehen.", ENTWURF,
                         docs=["docs/ZUERITUEUETSCH.md"]),
                 fassung("3.0", "2027-01-01", "Im Züritüütsch geht der Lesefluss vor der Wörtlichkeit: zuerst so, wie man es mündlich sagen würde, dann gegen den Urtext geprüft. Das Hochdeutsche bleibt nahe am Wortlaut. Grundlage ist ein Blindvergleich von 22 Abschnitten (Entscheid Herausgeber).",
                         m30, "Beim ersten Hören verständlich, gleiche Bedeutung wie der Urtext, Regelwerk eingehalten (Werkzeug); muttersprachliche Prüfung vorgesehen.", ENTWURF,
                         docs=["docs/ZUERITUEUETSCH.md"]),
                 fassung("3.1", "2027-01-02", "Klar oder gedeutet: Was sicher ist, steht so da, wie man heute spricht (auch Tageszeiten und alte Masse); wo es eine Deutung würde, bleibt die Mundart nahe am Urtext, und der Kontext erklärt (Entscheid Herausgeber).",
                         m31, "Beim ersten Hören verständlich, gleiche Bedeutung wie der Urtext, keine Deutung als Text, Regelwerk eingehalten (Werkzeug); muttersprachliche Prüfung vorgesehen.", ENTWURF,
                         docs=["docs/ZUERITUEUETSCH.md"])]}

# ------------------------------------------------------------------ Studie
st11 = [
    s("t1", "bearbeitung", "Befunde", "Was im Text steht: Wortbedeutung, Grammatik, Aufbau, wiederkehrende Begriffe – getrennt von jeder Deutung."),
    s("t2", "bearbeitung", "Deutungen", "Wie man den Text verstehen kann: mehrere begründbare Verständnisse mit Befunden, Gegenargumenten und Gesichertheit; keine Entscheidung über richtig oder falsch."),
    s("t3", "bearbeitung", "Hintergrund damals", "Zeit, Ort, Kultur und Sprachgebrauch der Adressaten mit antiken Quellen."),
    s("t4", "pruefung", "Quellen nachschlagen", "Eine weitere Instanz schlägt jede antike Quelle in frei zugänglichen Ausgaben nach: bestätigt, berichtigt, teilweise oder nicht prüfbar. Was sich nicht belegen lässt, wird abgeschwächt oder gestrichen.",
      "Prüfvermerk je Notiz", ["Stelle sagt, was die Notiz behauptet"], ("t3", "Angabe falsch oder nicht belegt")),
    s("t5", "pruefung", "Gegen den Text prüfen", "Eine weitere Instanz prüft Befunde und Deutungen gegen den Text und auf Trennung der Ebenen.", prueft=["Befund ≠ Deutung", "Alternativen sichtbar"], zurueck=("t1", "Vermischung oder Fehler")),
    s("t6", "werkzeug", "Validator", "Stellenmarken, Verweise und Ursprachwörter prüfen.", prueft=["Stellen gültig", "Ursprachwörter erfasst"]),
]
st12 = ersetze(ersetze(st11, "t1", s("t1", "bearbeitung", "Befunde", "Was im Text steht: Wortbedeutung, Grammatik, Aufbau, wiederkehrende Begriffe – getrennt von jeder Deutung. Jeder Satz ist für sich verständlich, denn die ersten Sätze erscheinen gekürzt unter «Was auffällt».")),
               "t3", s("t3", "bearbeitung", "Hintergrund damals", "Zeit, Ort, Kultur und Sprachgebrauch der Adressaten mit antiken Quellen; Thema kurz und sprechend, es dient als Anriss der Zeile «Umfeld damals»."))
st12.append(s("t7", "werkzeug", "Einordnen", "Die Projektion ordnet jeden Befund, jede Deutung, jeden Hintergrund und jede ähnliche Stelle seiner Texteinheit zu; Kapitel und Buch sammeln alles aus den Ebenen darunter, mit Stelle.",
              prueft=["jeder Inhalt einer Texteinheit zugeordnet", "auf Kapitel- und Buchebene mit Stelle sichtbar"], zurueck=("t1", "Inhalt hängt an keiner ausgearbeiteten Texteinheit")))
P["PROC-STUDIE"] = {"names": {"de": "Befunde, Deutungen, Hintergrund", "en": "Findings, interpretations, background"}, "group": "inhalt",
    "purpose_de": "Was dasteht, wie man es verstehen kann und was damals galt – sauber getrennt und belegt.",
    "versions": [
        fassung("1.0", "2026-10-12", "Erste Fassung.", ohne(st11, "t4"), "Ebenen getrennt, gegen den Text geprüft.", ENTWURF, docs=["docs/GESICHERTHEIT.md"]),
        fassung("1.1", "2026-10-18", "Antike Quellen werden am Text nachgeschlagen; Ergebnis als Prüfvermerk bei jeder Notiz.", st11, "Ebenen getrennt, Quellen nachgeschlagen, gegen den Text geprüft.", ENTWURF,
                docs=["docs/QUELLENPRUEFUNG.md", "docs/GESICHERTHEIT.md"]),
        fassung("1.2", "2026-10-28", "Darstellung unter «Vertiefen › Verstehen»: Befunde liefern «Was auffällt», Hintergrund steht unter «Umfeld damals», Deutungen unter «Wie man es verstehen kann»; Kapitel und Buch sammeln die Inhalte aller Teile darunter mit Stelle (Entscheid Herausgeber).",
                st12, "Ebenen getrennt, Quellen nachgeschlagen, gegen den Text geprüft, auf allen Ebenen darüber auffindbar.", ENTWURF,
                docs=["docs/QUELLENPRUEFUNG.md", "docs/GESICHERTHEIT.md", "docs/LESEN-UND-VERTIEFEN.md"])]}

d10 = [
    s("d1", "bearbeitung", "Damals", "Hintergrund der ersten Leser: Situation, Sitte, Bedeutung damals."),
    s("d2", "bearbeitung", "Prinzip", "Den Grundsatz ableiten, der über die damalige Situation hinaus gilt, mit Begründung."),
    s("d3", "bearbeitung", "Heute", "Anwendung je Zielgruppe mit Grenze. Heutiges steht nie im Bibeltext, in Zusammenfassung oder Bild."),
    s("d4", "pruefung", "Prüfen", "Eine weitere Instanz prüft die Herleitung Damals → Prinzip → Heute und die Kennzeichnung.", prueft=["Text bleibt treu", "Stufen gekennzeichnet"], zurueck=("d2", "Herleitung trägt nicht")),
]
d20 = [
    s("d1", "bearbeitung", "Brücke je Textart", "Aus der Textart der Kernanalyse den Titel der Brücke bestimmen: Weisung, Brief, Weisheit → «Grundsatz»; Erzählung → «Was die Erzählung zeigt»; Gleichnis → «Was das Gleichnis zeigt»; Gesetz → «Wie Traditionen damit umgehen»; Psalm, Gebet → «Mitbeten»; Prophetie, Apokalyptik → «Wie es gelesen wurde»; Listen, Genealogien → keine Brücke."),
    s("d2", "bearbeitung", "Grundsatz", "Den Grundsatz ableiten, der über die damalige Situation hinaus gilt, mit Begründung; in derived_from alle Befunde und Deutungen nennen, auf die er sich stützt – er erscheint bei jedem dieser Abschnitte.", "principle"),
    s("d3", "bearbeitung", "Anwendung (nur auf Wunsch)", "Anwendung je Zielgruppe mit Grenze. Sie erscheint nur, wenn Lesende «Anwendungsideen zeigen» einschalten (Standard aus). Heutiges steht nie im Bibeltext, in Zusammenfassung oder Bild.", "application"),
    s("d4", "pruefung", "Prüfen", "Eine weitere Instanz prüft die Herleitung Text → Grundsatz → Anwendung, die Kennzeichnung als Folgerung und den Titel der Brücke.", prueft=["Text bleibt treu", "Grundsatz als Folgerung gekennzeichnet", "Anwendung mit Zielgruppe und Grenze"], zurueck=("d2", "Herleitung trägt nicht")),
    s("d5", "werkzeug", "Zuordnen", "Projektion und Validator: Grundsatz bei allen Abschnitten seiner Befunde und Deutungen, Anwendung nur mit Grundsatz und Zielgruppe; Stellenmarken gültig.", prueft=["bei allen betroffenen Abschnitten sichtbar", "Verweise lösen auf"], zurueck=("d2", "derived_from unvollständig")),
    s("d6", "herausgabe", "Grundsatzfragen", "Der Herausgeber entscheidet, welche Zielgruppen es gibt und wo eine Übertragung zu weit geht."),
]
P["PROC-DAMALS-HEUTE"] = {"names": {"de": "Grundsatz und Anwendung (Damals → Prinzip → Heute)", "en": "Principle and application (then → principle → today)"}, "group": "inhalt",
    "purpose_de": "Den Text treu lassen und daneben gekennzeichnet übertragen.",
    "versions": [fassung("1.0", "2026-10-23", "Erste Fassung.", d10, "Drei Stufen getrennt und geprüft.", ENTWURF, docs=["docs/DAMALS-PRINZIP-HEUTE.md"]),
                 fassung("2.0", "2026-10-28", "Neu unter «Vertiefen › Weiterdenken» (Entscheid Herausgeber): «Damals» (Hintergrund) steht unter «Verstehen › Umfeld damals»; der Grundsatz ist die Brücke mit Titel je Textart und erscheint bei allen Abschnitten, aus denen er abgeleitet ist; Anwendungen nur auf Wunsch (Einstellung, Standard aus).",
                         d20, "Brücke und Anwendung getrennt, gekennzeichnet und geprüft.", ENTWURF, docs=["docs/WEITERDENKEN.md", "docs/LESEN-UND-VERTIEFEN.md"])]}

# ------------------------------------------------------------------ Weiterdenken
w10 = [
    s("w1", "bearbeitung", "Fragen formulieren", "Je Abschnitt zwei bis vier offene Fragen zum Weiterdenken, aus dem Text gewonnen (offenes Ende, Leerstelle, Frage des Textes selbst, Wer-zu-wem); je höchstens ein Satz Hintergrund mit Stelle. Keine Suggestivfrage, keine Antwort vorwegnehmen. Kapitel und höhere Ebenen: eine Frage der Ebene; die erste Frage jeder Ebene ist die Tür von oben.", "reflection"),
    s("w2", "bearbeitung", "Wie man es gelesen hat", "Rezeption je Tradition (jüdische Auslegung, Kirchenväter, Liturgie, Kunst, Musik, Literatur, Reformation, heutige Forschung) mit Zeitraum, in eigenen Worten. Stimmen nebeneinander, keine wird als richtig gewertet; problematische Wirkungen (z. B. judenfeindliche Lesarten) benennen. Quellen nur, wo sicher; sonst ohne Stellenangabe und als ungeprüft gekennzeichnet.", "reception"),
    s("w3", "pruefung", "Quellen nachschlagen", "Eine weitere Instanz schlägt die genannten Quellen in frei zugänglichen Ausgaben nach (docs/QUELLENPRUEFUNG.md): bestätigt, berichtigt, teilweise oder nicht prüfbar. Bis dahin zeigt die App «noch nicht nachgeschlagen».",
      "source_check", ["Quelle sagt, was der Eintrag behauptet", "Zeitraum und Tradition stimmen"], ("w2", "Angabe falsch oder nicht belegt")),
    s("w4", "pruefung", "Gegen den Text prüfen", "Eine weitere Instanz prüft Fragen und Rezeption gegen den Text: Ist die Frage am Text belegt und wirklich offen? Wird keine Deutung als Tatsache ausgegeben? Ist der Hintergrundsatz richtig?",
      prueft=["Frage offen und belegt", "keine versteckte Deutung", "Rezeption richtig zugeordnet"], zurueck=("w1", "Frage suggestiv, unbelegt oder schief")),
    s("w5", "bearbeitung", "Mundart und weitere Sprachen", "Fragen und Rezeption als Lokalisierung mit Fingerabdruck (Züritüütsch und weitere); muttersprachliche Prüfung wird nicht behauptet."),
    s("w6", "werkzeug", "Validator", "ID, Bezug auf Texteinheit oder Zusammenfassung der Ebene, Frage endet mit «?», Tradition und Gesichertheit gültig, Quellenprüfung vollständig, Stellenmarken und Prozessverweis lösen auf.",
      prueft=["Struktur gültig", "Verweise lösen auf"], zurueck=("w1", "Fehler im Datensatz")),
    s("w7", "herausgabe", "Auswahl", "Der Herausgeber entscheidet über die Auswahl der Traditionen und über heikle Rezeption."),
]
_w2 = next(x for x in w10 if x["id"] == "w2")
w11 = ersetze(ersetze(ersetze(ersetze(w10, "w2", {**_w2, "do_de": _w2["do_de"].replace("heutige Forschung)", "heutige Forschung, kirchliche Lehre wie Konzilien, Enzykliken, Bekenntnisschriften)")}),
    "w4", s("w4", "pruefung", "Gegen den Text prüfen", "Eine weitere Instanz prüft Fragen und Rezeption gegen den Text: Ist die Frage am Text belegt und wirklich offen? Wird keine Deutung als Tatsache ausgegeben? Ist der Hintergrundsatz richtig? Stehen Zitate wörtlich in der Arbeitsübersetzung (Hochdeutsch und Mundart)? Ergebnis, Datum und Grenzen der Prüfung als Prüfvermerk (check) am Eintrag; berichtigte Einträge mit revision_log.",
      prueft=["Frage offen und belegt", "keine versteckte Deutung", "Rezeption richtig zugeordnet", "Zitate wörtlich"], zurueck=("w1", "Frage suggestiv, unbelegt oder schief"))),
    "w5", s("w5", "bearbeitung", "Mundart und weitere Sprachen", "Fragen, Rezeption und die Kernaussage (gist_de) der Kernanalyse als Lokalisierung mit Fingerabdruck (Züritüütsch und weitere); Zitate wörtlich aus der Übersetzungsschicht dieser Sprache; muttersprachliche Prüfung wird nicht behauptet.")),
    "w6", s("w6", "werkzeug", "Validator", "ID, Bezug auf Texteinheit oder Zusammenfassung der Ebene, Frage endet mit «?» (auch «…?» bzw. «?»»), Tradition und Gesichertheit gültig, Quellenprüfung und Prüfvermerk vollständig, Zitate in «…» wörtlich im Bibeltext der Stelle (Hochdeutsch gegen die hochdeutsche, Lokalisierung gegen die Arbeitsübersetzung ihrer Sprache; Unübersetztes nur als Hinweis), Stellenmarken und Prozessverweis lösen auf.",
      prueft=["Struktur gültig", "Zitate wörtlich", "Verweise lösen auf"], zurueck=("w1", "Fehler im Datensatz")))
P["PROC-WEITERDENKEN"] = {"names": {"de": "Weiterdenken: Fragen und Rezeption", "en": "Thinking further: questions and reception"}, "group": "inhalt",
    "purpose_de": "Zum Weiterdenken anregen, ohne die Antwort vorwegzunehmen, und zeigen, wie der Text gelesen wurde.",
    "versions": [fassung("1.0", "2026-10-28", "Erste Fassung: Fragen zum Weiterdenken (reflection) und «Wie man es gelesen hat» (reception), dargestellt unter «Vertiefen › Weiterdenken» (Entscheid Herausgeber).",
                         w10, "Fragen offen und am Text belegt, Rezeption zugeordnet und gekennzeichnet, Validator bestanden.", ENTWURF,
                         docs=["docs/WEITERDENKEN.md", "docs/LESEN-UND-VERTIEFEN.md", "docs/QUELLENPRUEFUNG.md"]),
                 fassung("1.1", "2026-10-29", "Prüfvermerk (check) am Eintrag, Zitat-Prüfung im Validator (Hochdeutsch und Mundart wörtlich nach der Arbeitsübersetzung), Kernaussage auch in Mundart, Tradition «Kirchliche Lehre» (church_teaching).",
                         w11, "Fragen offen und am Text belegt, Zitate wörtlich, Rezeption zugeordnet und gekennzeichnet, Prüfvermerk eingetragen, Validator bestanden.", ENTWURF,
                         docs=["docs/WEITERDENKEN.md", "docs/LESEN-UND-VERTIEFEN.md", "docs/QUELLENPRUEFUNG.md"])]}

# ------------------------------------------------------------------ Verdichtung
v22 = [
    s("v1", "bearbeitung", "Struktur bestimmen", "Wie der Text gebaut ist: Reihe, Gegensatz, Bedingung und Folge, Baum, Raum, Weg, Rahmen, Dialog … (Strukturkatalog).", "Strukturanalyse"),
    s("v2", "bearbeitung", "Kernanalyse", "Kernaussage, tragende Momente in Reihenfolge, Sprecher, bewusst Weggelassenes; kein Glied der Struktur fällt weg.", "Kernanalyse"),
    s("v3", "pruefung", "Kernanalyse prüfen", "Eine weitere Instanz prüft gegen den Text: Handelnde, Wer-zu-wem, Zeitform, Ankündigung statt Bericht, nichts Wesentliches fehlt.", prueft=["gibt wieder, was dasteht", "Struktur vollständig"],
      zurueck=("v2", "Abweichung")),
    s("v4", "bearbeitung", "Zusammenfassen", "Aus der Kernanalyse die Zusammenfassung je Ebene mit festem Umfang; Abschnitt: keine relevante Information geht verloren; Kapitel: Kernaussage jedes Abschnitts.", "Zusammenfassung"),
    s("v5", "pruefung", "Zusammenfassung prüfen", "Eine weitere Instanz prüft gegen den übersetzten Text, dann sprachlich in allen Sprachen.", prueft=["treu", "Umfang je Ebene", "sprachlich richtig"], zurueck=("v4", "Mangel")),
    s("v6", "werkzeug", "Gleichlauf", "Fingerabdrücke der Verse; ändert sich der Text, meldet der Validator die Zusammenfassung als veraltet.", prueft=["Text unverändert seit Prüfung"], zurueck=("v2", "Text geändert")),
]
v23 = v22[:5] + [s("v5b", "werkzeug", "Merkbild zeichnen", "Der Aufbau des Abschnitts wird aus der Kernanalyse gezeichnet, mit Kerngedanke und den Stellen der Glieder.", "Merkbild")] + v22[5:]
v10 = [s("v4", "bearbeitung", "Zusammenfassen", "Zusammenfassung je Ebene direkt aus dem Text."),
       s("v5", "pruefung", "Prüfen", "Eine weitere Instanz prüft gegen den Text.", prueft=["treu"], zurueck=("v4", "Mangel"))]
P["PROC-VERDICHTUNG"] = {"names": {"de": "Kernanalyse und Zusammenfassungen", "en": "Core analysis and summaries"}, "group": "inhalt",
    "purpose_de": "Auf jeder Ebene verdichten, nicht nacherzählen; Zusammenfassung und Merkbild aus derselben Kernanalyse.",
    "versions": [
        fassung("1.0", "2026-10-12", "Erste Fassung: Zusammenfassungen direkt aus dem Text.", v10, "Gegen den Text geprüft.", ENTWURF),
        fassung("2.0", "2026-10-23", "Kernanalyse als gemeinsame Grundlage von Zusammenfassung und Bild; feste Umfänge je Ebene.", ohne(v22, "v1"), "Kernanalyse und Zusammenfassung geprüft.", ENTWURF, docs=["docs/VERDICHTUNG.md"]),
        fassung("2.1", "2026-10-24", "Struktur zuerst: Strukturanalyse vor der Kernanalyse; kein Glied der Logik fällt weg.", v22, "Struktur, Kernanalyse und Zusammenfassung geprüft.", ENTWURF, docs=["docs/VERDICHTUNG.md", "docs/STRUKTURKATALOG.md"]),
        fassung("2.2", "2026-10-25", "Umfang je Ebene geschärft: Abschnitt verliert keine relevante Information; Kapitel enthält jede Abschnitts-Kernaussage.", v22, "Struktur, Kernanalyse und Zusammenfassung geprüft.", ENTWURF, docs=["docs/VERDICHTUNG.md", "docs/STRUKTURKATALOG.md"]),
        fassung("2.3", "2026-12-26", "Ohne eigene Bilder (Entscheid Herausgeber): Aus der Kernanalyse entstehen Zusammenfassung und Merkbild (Aufbau des Abschnitts als gezeichnete Struktur mit Kerngedanke).", v23, "Struktur, Kernanalyse, Zusammenfassung und Merkbild geprüft.", ENTWURF, docs=["docs/VERDICHTUNG.md", "docs/STRUKTURKATALOG.md", "docs/LESEFLUSS.md"])]}

# ------------------------------------------------------------------ Bildauftrag
b20 = [
    s("a1", "bearbeitung", "Auftrag aus der Kernanalyse", "Je tragendem Moment ein Bildfeld: wer, was, wer zu wem, Reihenfolge; Personen und Dinge nur aus dem Bildlexikon.", "Bildauftrag"),
    s("a2", "bearbeitung", "Worte im Bild", "Stichwortband und Sprechblasen aus dem Lesetext, für sich verständlich, in allen Sprachen."),
    s("a3", "pruefung", "Auftrag prüfen", "Eine weitere Instanz prüft den Auftrag wie eine Zusammenfassung gegen den Text und die Worte sprachlich.", prueft=["Wer-zu-wem", "Reihenfolge", "keine Satzfragmente"], zurueck=("a1", "Abweichung")),
    s("a4", "werkzeug", "Gleichlauf", "Fingerabdrücke von Versen und Zusammenfassung; ändert sich der Text, meldet der Validator «Bildauftrag veraltet».", prueft=["Text unverändert"], zurueck=("a1", "Text geändert")),
]
P["PROC-BILDAUFTRAG"] = {"names": {"de": "Bildauftrag", "en": "Picture brief"}, "group": "bild",
    "purpose_de": "Vor jedem Bild steht ein stilunabhängiger Auftrag, der gegen den Text geprüft ist.",
    "versions": [
        fassung("1.0", "2026-10-14", "Erste Fassung: Bildlexikon und Bildaufträge.", [x for x in b20 if x["id"] != "a2"], "Auftrag geprüft.", docs=["archive/bilder-2026-12/docs/BILDSPRACHE.md", "archive/bilder-2026-12/docs/BILDAUFTRAEGE-ANLEITUNG.md"]),
        fassung("2.0", "2026-10-23", "Aus der Kernanalyse; Worte im Bild (Stichwortband, Sprechblasen) in allen Sprachen.", b20, "Auftrag und Worte geprüft.", docs=["archive/bilder-2026-12/docs/BILDAUFTRAEGE-ANLEITUNG.md", "docs/VERDICHTUNG.md"])]}

z20 = [
    s("z1", "werkzeug", "Zeichnen", "Das Werkzeug zeichnet das Bild aus Bildauftrag und Zeichen des Bildlexikons (Stil Symbol bzw. Anime)."),
    s("z2", "werkzeug", "Anordnung prüfen", "Im Browser: Text ragt nicht über Zellen, Blasen und Pfeile überdecken nichts."),
    s("z3", "pruefung", "Blindtest ohne Legende", "Eine weitere Instanz sieht nur das Bild: Welche Stelle? Was geschieht? Wer ist wer? Ein Vergleich mit der Kernanalyse vergibt Punkte.", prueft=["Stelle erkannt", "Kernaussage getroffen", "Wer-zu-wem ohne Fehler"],
      zurueck=("z1", "Zielwert nicht erreicht (höchstens drei Runden)")),
    s("z4", "herausgabe", "Liste offener Punkte", "Was nach drei Runden offen ist, kommt auf eine kurze Liste für den Herausgeber."),
]
P["PROC-BILD-ZEICHNUNG"] = {"names": {"de": "Gezeichnete Bilder (Symbol, Anime)", "en": "Drawn pictures (symbol, anime)"}, "group": "bild",
    "purpose_de": "Bilder aus Zeichen des Bildlexikons, mit Blindtest geprüft. Abgelöst durch den Aquarellstil, wo dieser vorliegt.",
    "versions": [
        fassung("1.0", "2026-10-14", "Erste Fassung: Blindtest mit Legende.", ersetze(ohne(z20, "z2"), "z3", s("z3", "pruefung", "Blindtest", "Eine weitere Instanz beschreibt das Bild mit der Legende, ohne den Auftrag.", prueft=["Handelnde", "Wer-zu-wem", "Reihenfolge"], zurueck=("z1", "Abweichung"))),
                "Blindtest ohne Abweichung oder Restpunkte vermerkt.", docs=["archive/bilder-2026-12/docs/BILDSPRACHE.md"]),
        fassung("2.0", "2026-10-22", "Blindtest ohne Legende mit Zielwerten; Anordnung im Browser geprüft.", z20, "Zielwerte erreicht oder Restpunkte vermerkt.", docs=["archive/bilder-2026-12/docs/BILDPROZESS.md", "archive/bilder-2026-12/docs/SYMBOLPROZESS.md"])]}

# ------------------------------------------------------------------ Aquarell
aq21 = [
    s("w1", "bearbeitung", "Szenenplan", "Je Bildfeld: Malauftrag (Personen links/rechts nach Reihenfolge der Reden, Gefühle über Körper und Geste), wörtliche Rede aus dem Lesetext, Belege B/R/I und Feldregeln (was der Text verlangt oder verbietet).",
      "Szenenplan mit Prüfregeln"),
    s("w2", "werkzeug", "Zitate und Band", "Jede Blase steht wörtlich im Vers (… für Kürzungen); Stichwortband höchstens 54 Zeichen.", prueft=["Zitat wörtlich", "Band lesbar"], zurueck=("w1", "Abweichung")),
    s("w3", "modell", "Malen", "Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz und Figurenblatt."),
    s("w4", "pruefung", "Blind beschreiben", "Eine weitere Instanz sieht nur das Bild: Personen, Gegenstände, Handlung, vermutete Bibelstelle."),
    s("w5", "pruefung", "Regeln prüfen", "Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln werden zweimal neu gefragt, die Mehrheit gilt.",
      prueft=["alle Pflichtregeln erfüllt"]),
    s("w6", "pruefung", "Köpfe orten", "Auf einem eingeblendeten Koordinatengitter werden alle Köpfe geortet und die erwarteten Figuren zugeordnet."),
    s("w7", "werkzeug", "Variante wählen", "Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt, Platz für alle Blasen hat und die Reihenfolge der Sprecher einhält; gewählt wird die mit den meisten Punkten.",
      prueft=["Pflichtregeln", "Platz für Blasen", "wer zuerst spricht, steht links"], zurueck=("w3", "keine brauchbare Variante: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden")),
    s("w8", "werkzeug", "Blasen setzen", "Beste Anordnung aller Blasen über den Köpfen, Schrift mindestens 19, Gedanken als Wolke."),
    s("w9", "pruefung", "Schlussprüfung", "Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2).",
      prueft=["Sprecher richtig", "nichts verdeckt", "lesbar", "Moment"], zurueck=("w8", "zweiter Blasenversuch nur im oberen Band")),
    s("w10", "werkzeug", "Prüfvermerk", "Ergebnis mit Fingerabdruck von Bild, Regeln, Szenenplan und Verfahren im Datensatz; Stufe «geprüft» nur, wenn alle Felder bestanden. Ändert sich etwas, gilt die Prüfung als veraltet.",
      "Prüfstufe im Datensatz"),
]
aq22 = ersetze(ersetze(aq21, "w8", s("w8", "werkzeug", "Blasen setzen", "Blasen nur auf leerem Papier: eine Belegungskarte aus dem Bild selbst zeigt, wo gemalt ist (Figuren, Hände, gehaltene Dinge, Bauten); dazu die georteten Köpfe. Beste Anordnung aller Blasen über den Köpfen, mindestens 12 Punkte vom Bildrand, Schrift mindestens 19, keine Spitze läuft durch eine andere Blase. Umriss und Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen; Gedanken als Wolke.")),
               "w9", s("w9", "pruefung", "Schlussprüfung", "Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste, gehaltenem Gegenstand oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2).",
                       prueft=["Sprecher richtig", "nichts verdeckt", "lesbar", "Moment"], zurueck=("w8", "zweiter Blasenversuch nur im oberen Band")))
aq23 = ersetze(ersetze(aq22, "w5", s("w5", "pruefung", "Regeln prüfen", "Dieselbe Instanz beantwortet jede Regel einzeln: allgemeine Regeln, Figurenregeln, Feldregeln; zählt verlangte Dinge. Verfehlte Pflichtregeln fragt eine zweite, genauere Instanz noch zweimal; die Mehrheit der drei Antworten gilt.",
                                             prueft=["alle Pflichtregeln erfüllt"])),
               "w9", s("w9", "pruefung", "Schlussprüfung", "Eine weitere Instanz prüft die fertige Kachel: Spitze beim richtigen Sprecher, keine Blase über Gesicht, Geste, gehaltenem Gegenstand oder Haupthandlung, alle Worte lesbar, Moment getroffen (mindestens 1 von 2). Was nicht besteht, fragt die zweite Instanz noch zweimal; die Mehrheit gilt.",
                       prueft=["Sprecher richtig", "nichts verdeckt", "lesbar", "Moment"], zurueck=("w8", "zweiter Blasenversuch nur im oberen Band")))
aq24 = [
    s("p1", "werkzeug", "Einträge fürs Bildlexikon", "Jeder Lexikon-Eintrag, den der Aquarellstil zeichnet, erhält ein Einzelbild: Personen als Ganzkörper- oder Kniestück-Porträt, Gruppen als kleine Gruppe, Gegenstände, Orte und Zeichen als Vignette, auf warmweissem Papier. Gemalt wird nach der Beschreibung des Stils, der Stilreferenz und, für die Personen von Joh 2, dem Figurenblatt.",
      "Malauftrag und Porträtregeln je Eintrag"),
    s("p2", "modell", "Porträt malen", "Das Bildmodell malt zwei Varianten im Hochformat."),
    s("p3", "pruefung", "Porträt blind beschreiben", "Eine weitere Instanz sieht nur das Bild und beschreibt Personen bzw. Gegenstände, ohne Beschreibung oder Namen zu kennen."),
    s("p4", "pruefung", "Porträt prüfen", "Dieselbe Instanz beantwortet die Regeln einzeln: allgemeine Regeln, Porträtregeln (eine Person bzw. kleine Gruppe bzw. Vignette, entspricht der Beschreibung, keine Attribute ausser denen von Beschreibung und Lexikon, passt zu den Erkennungsmerkmalen im Lexikon) und Figurenregeln (z. B. Maria sichtbar älter, Gesicht Jesu voll sichtbar). Verfehlte Pflichtregeln fragt die zweite Instanz noch zweimal, die Mehrheit gilt; ein Textvergleich bewertet, ob die Blindbeschreibung zur Beschreibung passt (mindestens 1 von 2).",
      prueft=["alle Pflichtregeln erfüllt", "Blindbeschreibung passt"]),
    s("p5", "werkzeug", "Porträt wählen und ablegen", "Gewählt wird die bestandene Variante mit den meisten Punkten; abgelegt klein (384 × 576) mit Prüfvermerk im Stil-Datensatz (Datum, Ergebnis, Regeln, Grenzen, Fingerabdrücke von Bild und Auftrag). Ändern sich Beschreibung oder Regeln, gilt das Porträt als veraltet.",
      "Einzelporträt im Bildlexikon", zurueck=("p2", "keine Variante bestanden: neu malen mit Hinweis aus den verfehlten Regeln, höchstens drei Runden; danach bleibt der Eintrag offen")),
] + ersetze(aq23, "w3", s("w3", "modell", "Malen", "Das Bildmodell malt zwei Varianten nach Malauftrag, Stilreferenz, Figurenblatt und den geprüften Einzelporträts der vorkommenden Figuren (nur wenn die Figur im Szenenplan dieselbe Beschreibung hat wie im Porträt)."))
aq24 = [aq23[0], s("w1b", "bearbeitung", "Form je Feld", "Aus dem Inhalt wird für jedes Feld die Form gewählt und begründet: gemalte Szene, wo der Text erzählt oder ein Geschehen schildert; sonst ein gezeichnetes Strukturbild (Spalten, Kette, Raster, Kurve, Spiegel, Reihe, Ebenen, Ringe).",
                  "Form und Begründung im Szenenplan")] + aq23[1:2] + [
    s("w2b", "werkzeug", "Strukturbild zeichnen", "Strukturfelder zeichnet das Werkzeug aus den Elementen des Szenenplans, zweisprachig, im Format der gemalten Kacheln.",
      prueft=["Beschriftungen passen", "alle Stellen gültig", "jede Beschriftung auch auf Züritüütsch"])] + aq23[2:]
aq25 = aq24[:aq24.index(next(x for x in aq24 if x["id"] == "w2b")) + 1] + [
    s("w2c", "werkzeug", "Bilder aus dem Bildlexikon", "Glieder eines Strukturbilds nennen Einträge des Bildlexikons (Person, Gruppe, Ort, Gegenstand, Zeichen). Gezeigt wird das gemalte und geprüfte Einzelbild des Eintrags (Schritte p1–p5), dasselbe wie im Bildlexikon; Gott als goldener Strahlenkranz mit dem Gottesnamen, gezeichnet, nie als Mensch. Fehlt das Bild noch, bleibt das Glied ohne Bild.")] + aq24[aq24.index(next(x for x in aq24 if x["id"] == "w2b")) + 1:]
aq20 = ersetze(ersetze(ohne(aq21, "w6"), "w5", s("w5", "pruefung", "Regeln prüfen", "Dieselbe Instanz beantwortet jede Regel einzeln (allgemein, Figur, Feld), zählt verlangte Dinge und gibt Kopfpositionen an.", prueft=["alle Pflichtregeln erfüllt"])),
               "w7", s("w7", "werkzeug", "Variante wählen", "Brauchbar ist eine Variante, die alle Pflichtregeln erfüllt; gewählt wird die mit den meisten Punkten.", prueft=["Pflichtregeln"],
                       zurueck=("w3", "keine brauchbare Variante: neu malen mit Hinweis, höchstens drei Runden")))
aq20 = ersetze(aq20, "w8", s("w8", "werkzeug", "Blasen setzen", "Blasen nacheinander über oder neben dem Kopf der sprechenden Person."))
aq10 = [
    s("w1", "bearbeitung", "Szenenplan", "Je Bildfeld: Malauftrag, wörtliche Rede aus dem Lesetext, Belege B/R/I."),
    s("w2", "werkzeug", "Zitate", "Jede Blase steht wörtlich im Vers.", prueft=["Zitat wörtlich"], zurueck=("w1", "Abweichung")),
    s("w3", "modell", "Malen", "Das Bildmodell malt Varianten nach Malauftrag, Stilreferenz und Figurenblatt."),
    s("w4", "bearbeitung", "Auswählen und Blasen setzen", "Die bearbeitende Instanz wählt eine Variante und setzt die Blasen."),
    s("w9", "pruefung", "Blindtest", "Eine weitere Instanz beschreibt die fertigen Felder ohne Auftrag; Abweichungen führen zu neuem Malen.", prueft=["Stelle", "Wer-zu-wem", "Figuren"], zurueck=("w3", "Abweichung")),
    s("w10", "bearbeitung", "Prüfvermerk", "Ergebnis und offene Punkte im Datensatz."),
]
P["PROC-BILD-AQUARELL"] = {"names": {"de": "Bilder im Aquarellstil", "en": "Watercolour pictures"}, "group": "bild",
    "purpose_de": "Gemalte Szenen nach dem Styleguide «Visuelle Bibel», geprüft nach festen Regeln, bis kein Mensch mehr drüberschauen muss.",
    "versions": [
        fassung("1.0", "2026-10-27", "Styleguide V1.2 übernommen; Auswahl und Blasen von Hand, Blindtest.", aq10, "Blindtest ohne Abweichung, offene Punkte vermerkt.", docs=["archive/bilder-2026-12/docs/BILDSTIL.md"]),
        fassung("2.0", "2026-10-28", "Automatische Prüfung: Regeln auf drei Ebenen, Wahl der Variante, Blasen und Schlussprüfung ohne Handarbeit.", aq20,
                "Alle Pflichtregeln und die Schlussprüfung bestanden.", regeln=["archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28"], docs=["archive/bilder-2026-12/docs/BILDSTIL.md"]),
        fassung("2.1", "2026-10-28", "Köpfe auf Koordinatengitter, Zweitmeinung (Mehrheit aus drei), beste Blasenanordnung, feste Regeln für Platz, Schriftgrösse und Reihenfolge schon bei der Wahl.", aq21,
                "Alle Pflichtregeln und die Schlussprüfung bestanden.", regeln=["archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28b"], docs=["archive/bilder-2026-12/docs/BILDSTIL.md"]),
        fassung("2.2", "2026-10-28", "Blasen nur auf leerem Papier (Belegungskarte aus dem Bild), Mindestabstand zum Rand, keine Spitze durch eine andere Blase; Umriss mit Spitze als eine Linie, abgeschwächt und leicht von Hand gezogen (Hinweise Herausgeber).", aq22,
                "Alle Pflichtregeln und die Schlussprüfung bestanden.", regeln=["archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28b"], docs=["archive/bilder-2026-12/docs/BILDSTIL.md"]),
        fassung("2.3", "2026-10-28", "Zwei prüfende Instanzen: eine günstige prüft alles, eine genauere entscheidet nur, wo eine Pflichtregel nicht besteht (Messung am Prüfsatz mit 20 Bildern bekannten Urteils). Gesicht Jesu: auch schräg oder im Profil gilt als sichtbar.", aq23,
                "Alle Pflichtregeln und die Schlussprüfung bestanden.", regeln=["archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d"], docs=["archive/bilder-2026-12/docs/BILDSTIL.md"]),
        fassung("2.4", "2026-10-28", "Bildlexikon im Aquarellstil (Entscheid Herausgeber): je Lexikon-Eintrag ein gemaltes Einzelporträt bzw. eine Vignette, automatisch geprüft wie die Szenen (Blindbeschreibung, Regeln, Vergleich mit Beschreibung und Lexikon); geprüfte Porträts gehen beim Malen der Szenen als Vorlage mit.", aq24,
                "Alle Pflichtregeln und die Schlussprüfung bestanden; Porträts: alle Pflichtregeln bestanden.",
                regeln=["archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d", "archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/portraets.json@2026-10-28"], docs=["archive/bilder-2026-12/docs/BILDSTIL.md"]),
        fassung("2.4", "2026-11-21", "Form je Feld (Entscheid Herausgeber nach der Analyse Visuelle Sprache): gemalt wird nur, was erzählt wird; Strukturbilder zeichnet das Werkzeug aus Daten. Buchgerüst aller 66 Bücher, vorläufig von oben, wo Abschnittsanalysen fehlen.", aq24,
                "Gemalte Felder: alle Pflichtregeln und die Schlussprüfung bestanden; Strukturfelder: feste Prüfungen des Werkzeugs bestanden.", regeln=["archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d"], docs=["archive/bilder-2026-12/docs/BILDSTIL.md", "archive/bilder-2026-12/docs/VISUELLE-SPRACHE.md"]),
        fassung("2.5", "2026-11-21", "Strukturbilder mit Bildern aus dem Bildlexikon (Rückmeldung Herausgeber): die Anordnung zeichnet das Werkzeug aus Daten, Personen, Orte, Gegenstände und Zeichen der Glieder sind die gemalten, geprüften Einzelbilder des Bildlexikons, Gott der gezeichnete Strahlenkranz; Rahmen und Mitte als ineinanderliegende Rahmen; Betonung als Fläche statt Rahmen, Layoutprüfung aller Kacheln auf Überlappungen.", aq25,
                "Gemalte Felder: alle Pflichtregeln und die Schlussprüfung bestanden; Strukturfelder: feste Prüfungen und Layoutprüfung bestanden; Bilder des Bildlexikons: alle Pflichtregeln bestanden.", regeln=["archive/bilder-2026-12/scripts/authoring/bilder_aquarell_daten/pruefregeln.json@2026-10-28d"], docs=["archive/bilder-2026-12/docs/BILDSTIL.md", "archive/bilder-2026-12/docs/VISUELLE-SPRACHE.md"])]}

# ------------------------------------------------------------------ Wege in den Text
P["PROC-WEGE"] = {"names": {"de": "Wege in den Text", "en": "Ways into the text"}, "group": "inhalt",
    "purpose_de": "Dieselbe Stelle auf verschiedene Arten lesen: zur Ruhe kommen, entdecken, verstehen, etwas mitnehmen, zusammen lesen.",
    "versions": [fassung("1.0", "2026-12-27", "Erste Fassung (Prototyp): fünf Wege je Abschnitt, Einstieg mit drei Fragen, Pfade, Aufgaben nach festen Regeln.", [
        s("g1", "bearbeitung", "Stellen für die Pfade auswählen", "Kurze Pfade aus bestehenden Abschnitten zusammenstellen, je Stelle ein Satz, der neugierig macht, ohne die Pointe zu verraten. Nur Stellen, die übersetzt sind. Wörtliche Fragen aus dem Text stehen genau so im Vers.", "Pfad"),
        s("g2", "werkzeug", "Einen Weg zusammenstellen", "Jeder Weg nimmt nur, was zum Abschnitt schon vorliegt: Bibeltext, Kernaussage, Aufbau, Hintergrund, Deutungen, Fragen. Text, Hintergrund und Deutung bleiben getrennt und sind so benannt. Was fehlt, wird ausgelassen und nicht erfunden."),
        s("g3", "werkzeug", "Aufgaben bilden", "Aufgaben entstehen nach festen Regeln aus dem Text: fehlendes Wort, nächster Satz, fremder Satz, Reihenfolge, Menschen, Orte, Zeit. Gefragt wird nur, was dasteht, nie ein Glaube oder eine Deutung. Genau eine Antwort ist richtig, und zu jeder Antwort steht, woran man sie erkennt.",
          prueft=["genau eine richtige Antwort", "keine falsche Antwort ist auch richtig"], zurueck=("g2", "eine Aufgabe mehrdeutig ist")),
        s("g4", "werkzeug", "Alle Abschnitte durchspielen", "Eine Prüfung baut jeden Weg für jeden Abschnitt auf und sucht Lücken, doppelte Antworten und fehlende Texte.",
          prueft=["jeder Weg läuft bei jedem Abschnitt", "Pfade zeigen auf vorhandene Stellen", "Zitate wörtlich"], zurueck=("g2", "ein Fehler gefunden wird")),
        s("g5", "herausgabe", "Auswahl und Ton", "Der Herausgeber entscheidet über die Pfade, die Wege und ihren Ton."),
    ], "Jeder Weg läuft bei jedem Abschnitt, jede Aufgabe hat genau eine richtige Antwort.",
        "Stand Entwurf: Auswahl der Pfade, Reihenfolge der Schritte und Schwierigkeit der Aufgaben sind noch nicht mit Leserinnen und Lesern erprobt und nicht fachlich geprüft.",
        docs=["docs/ZUGAENGE.md", "docs/LESEFLUSS.md"])]}

# ------------------------------------------------------------------ Freigabe
f20 = [
    s("r1", "werkzeug", "Validator", "Schema, IDs, Verweise, Bibelstellen, Quellen, Gleichlauf mit dem Text, Prüfvermerke.", prueft=["keine Fehler"]),
    s("r2", "werkzeug", "App-Tests", "Bau der App und automatische Tests im Browser.", prueft=["alle Tests bestanden"]),
    s("r3", "werkzeug", "Zusammenführen", "Läufe der Bildwerkstatt werden automatisch in den Hauptstand übernommen, wenn alle Prüfungen bestanden sind; bei Widersprüchen bricht das Zusammenführen ab."),
    s("r4", "werkzeug", "Veröffentlichen", "Jeder Stand des Hauptzweigs wird gebaut, geprüft und veröffentlicht; jede Änderung bleibt mit Grund in der Versionsgeschichte."),
    s("r5", "herausgabe", "Grundsätze", "Der Herausgeber entscheidet Grundsätze und offene Fragen; Entscheide stehen mit Datum in der Dokumentation."),
]
P["PROC-FREIGABE"] = {"names": {"de": "Prüfen und veröffentlichen", "en": "Check and publish"}, "group": "freigabe",
    "purpose_de": "Jeder Stand ist geprüft, versioniert und nachvollziehbar.",
    "versions": [
        fassung("1.0", "2026-10-09", "Erste Fassung: bearbeitende Instanz führt Änderungen nach bestandenen Prüfungen zusammen.",
                ersetze(f20, "r3", s("r3", "bearbeitung", "Zusammenführen", "Die bearbeitende Instanz führt geprüfte Änderungen in den Hauptstand.")), "Validator und Tests bestanden.", docs=["AGENTS.md"]),
        fassung("2.0", "2026-10-28", "Bildläufe werden automatisch zusammengeführt, wenn alle Prüfungen bestanden sind (Entscheid Herausgeber).", f20, "Validator und Tests bestanden.", docs=["AGENTS.md"]),
        fassung("3.0", "2026-12-26", "Bildwerkstatt archiviert (Entscheid Herausgeber): Zusammenführen wieder durch die bearbeitende Instanz; Änderungen gehen zuerst auf eine Vorschau.",
                ersetze(f20, "r3", s("r3", "bearbeitung", "Vorschau und Zusammenführen", "Eine Änderung wird auf der Vorschau veröffentlicht und nach bestandenen Prüfungen in den Hauptstand geführt; fremde Änderungen bleiben erhalten.")),
                "Validator und Tests bestanden.", docs=["AGENTS.md", "docs/LESEFLUSS.md"]),
        fassung("3.1", "2026-12-27", "Neue Fassungen von Übersetzungen erhalten beim Veröffentlichen ihr Datum; veröffentlichte Fassungen dürfen nicht verschwinden.",
                ersetze(f20, "r3", s("r3", "bearbeitung", "Vorschau und Zusammenführen", "Eine Änderung wird auf der Vorschau veröffentlicht und nach bestandenen Prüfungen in den Hauptstand geführt; fremde Änderungen bleiben erhalten. Neue Fassungen von Übersetzungen erhalten davor das Datum des Tages.")),
                "Validator und Tests bestanden, alle Fassungen datiert.", docs=["AGENTS.md", "docs/LESEFLUSS.md", "docs/VERSIONIERUNG.md"])]}


def aktuelle(pid):
    return P[pid]["versions"][-1]["version"]


def fassung_am(pid, datum):
    """Fassung, die an einem Datum galt (letzte mit valid_from ≤ Datum, sonst die erste)."""
    vs = P[pid]["versions"]
    gilt = [v for v in vs if v["valid_from"] <= (datum or "9999")]
    return (gilt[-1] if gilt else vs[0])["version"]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    md = ["# Prozesse", "", "Versionierte Beschreibung, wie gearbeitet wird. Erzeugt aus `scripts/authoring/prozesse.py` (Daten: `data/processes/`);",
          "in der App unter «So arbeiten wir» als Ablauf dargestellt. Die Bildprozesse sind seit 2026-12-26 archiviert (`archive/bilder-2026-12/`). Inhalte verweisen auf die Fassung, nach der sie entstanden sind;",
          "frühere Fassungen bleiben abrufbar.", "", "Rollen: " + "; ".join(f"**{v}**" for v in ROLLEN.values()) + ".", ""]
    for pid, p in P.items():
        rec = {"id": pid, "type": "process", "status": "draft", "tags": [], "names": p["names"], "group": p["group"], "purpose_de": p["purpose_de"],
               "current": p["versions"][-1]["version"], "versions": p["versions"]}
        (OUT / f"{pid}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        md += [f"## {p['names']['de']} (`{pid}`)", "", p["purpose_de"], ""]
        for v in reversed(p["versions"]):
            md += [f"### Fassung {v['version']} – gültig ab {v['valid_from']}{' (aktuell)' if v is p['versions'][-1] else ''}", "", f"*Änderung:* {v['change_de']}", ""]
            for i, x in enumerate(v["steps"], 1):
                extra = (f" Prüft: {', '.join(x['checks_de'])}." if x.get("checks_de") else "") + (f" Zurück zu «{next(y['title_de'] for y in v['steps'] if y['id'] == x['back']['to'])}», wenn {x['back']['when_de']}." if x.get("back") else "")
                md.append(f"{i}. **{x['title_de']}** ({ROLLEN[x['role']]}): {x['do_de']}{extra}")
            md += ["", f"*Weiter, wenn:* {v['gate_de']}"] + ([f"*Stand:* {v['limits_de']}"] if v.get("limits_de") else []) + \
                  ([f"*Regeln:* {', '.join(v['rules'])}"] if v.get("rules") else []) + ([f"*Ausführlich:* {', '.join(v['docs'])}"] if v.get("docs") else []) + [""]
    (ROOT / "docs/PROZESSE.md").write_text("\n".join(md), encoding="utf-8")
    print(f"PASS: {len(P)} Prozesse, {sum(len(p['versions']) for p in P.values())} Fassungen")


if __name__ == "__main__":
    main()
