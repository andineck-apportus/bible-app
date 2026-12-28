"""Nachtrag: andere Lesarten beim Vers für Apparat-Einträge, die der Import bis 2026-12-27 nicht zuordnen konnte.

Aufruf: python3 scripts/authoring/nachtrag_lesarten_2026_12.py
Der Lesetext bleibt unverändert. Ein erneuter Lauf ändert nichts. Quellen und Grund der Fassung stehen unten; der Regelstand bleibt, wie er
war: Die Abschnitte sind nicht als Ganzes nach den heutigen Regeln neu geprüft.

Elf Einträge kamen dazu (1–3 Joh, Lk 24, Mk 7,21). Als Alternative steht eine Lesart nur, wenn sie die Übersetzung verändert. Ohne
Alternative bleiben deshalb: 1 Joh 3,7 (τεκνία/παιδία, beides «Kinder»), 1 Joh 5,10 (αὑτῷ/αὐτῷ/ἑαυτῷ, «in sich»), 2 Joh 5 und 12
(Wortstellung), 3 Joh 4 (Artikel; auch ohne Artikel «in der Wahrheit» wie 2 Joh 4).
"""
import json
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _lib  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
os.environ.setdefault("BIBLE_SOURCES", "SRC-SBLGNT-2010,SRC-SBLGNT-APPARATUS,SRC-CNTR-TRANSCRIPTIONS")
os.environ.setdefault("BIBLE_REVISION_REASON", "Andere Lesarten nachgetragen, die im importierten Apparat bisher fehlten; Lesetext unverändert")
WH = "WH in Doppelklammern"
ALLE = "SBLGNT, Treg, NA28, RP"

# Lesart: (Stelle, Wirkung, griechisch R1, Ausgaben R1, griechisch R2, Ausgaben R2, {Schicht: (von, zu, Hinweis, Text R1, Text R2, [Herkunft])})
NEU = {
    "1JN-001-007-01": ("1JN.1.7", "gering", "δέ", "SBLGNT, WH, Treg, RP", "–", "NA28", {
        "DE": ("Wenn wir aber im Licht leben", "Wenn wir im Licht leben",
               "Ohne «aber» ist der Gegensatz zu [[1JN.1.6]] nicht eigens ausgedrückt.", "aber", "(fehlt)",
               ["Ein verbindendes «aber» konnte beim Abschreiben leicht ergänzt werden oder ausfallen.",
                "Laut der automatischen Zuordnung haben Sinaiticus, Alexandrinus, Vaticanus und Ephraemi das Wort."]),
        "GSW-ZH": ("Wänn mir aber im Liecht läbed", "Wänn mir im Liecht läbed",
                   "Ohni «aber» isch de Gägesatz zu [[1JN.1.6]] nöd eige usdruckt.", "aber", "(fehlt)",
                   ["Es «aber» hät me bim Abschriibe liecht chöne ergänze oder uuslaa.",
                    "Nach de automatische Zueornig händ de Sinaiticus, de Alexandrinus, de Vaticanus und de Ephraemi s Wort."])}),
    "1JN-005-018-01": ("1JN.5.18", "mittel", "αὐτόν", "SBLGNT, WH, Treg", "ἑαυτόν", "NA28, RP", {
        "DE": ("sondern der aus Gott Geborene bewahrt ihn", "sondern wer aus Gott geboren ist, bewahrt sich selbst",
               "Mit «sich selbst» ist der Glaubende gemeint, der sich bewahrt. Mit «ihn» denken viele an Christus, der den Glaubenden bewahrt.",
               "ihn", "sich selbst",
               ["Die Formen unterscheiden sich nur in einem Buchstaben. Ohne Akzente geschrieben kann αυτον auch «sich selbst» heissen (αὑτόν).",
                "Laut der automatischen Zuordnung lesen Vaticanus und die Erstschrift des Alexandrinus «ihn», Sinaiticus und die Korrektur im "
                "Alexandrinus «sich selbst»."]),
        "GSW-ZH": ("sondern dä, wo us Gott gebore isch, bewahrt en", "sondern wär us Gott gebore isch, bewahrt sich sälber",
                   "Mit «sich sälber» isch de Gläubig gmeint, wo sich bewahrt. Mit «en» dänked vili a Christus, wo de Gläubig bewahrt.",
                   "en", "sich sälber",
                   ["D Forme underscheided sich nu i eim Buechstabe. Ohni Akzänt gschribe cha αυτον au «sich sälber» heisse (αὑτόν).",
                    "Nach de automatische Zueornig läsed de Vaticanus und di erscht Schrift vom Alexandrinus «en», de Sinaiticus und d Korrektur "
                    "im Alexandrinus «sich sälber»."])}),
    "LUK-024-040-01": ("LUK.24.40", "mittel", "καὶ τοῦτο … τοὺς πόδας", ALLE, "–", WH, {
        "DE": ("Und als er das gesagt hatte, zeigte er ihnen die Hände und die Füsse.", "(fehlt)",
               "Ohne den Vers zeigt Jesus die Hände und Füsse nicht eigens; die Aufforderung, sie anzusehen, steht schon in [[LUK.24.39]].",
               "Vers 40", "(fehlt)",
               ["Der Vers berührt sich eng mit [[JHN.20.20]]; er kann daraus angeglichen sein. Er kann aber auch weggelassen worden sein, weil "
                "[[LUK.24.39]] schon von Händen und Füssen spricht.",
                "Nach den CNTR-Transkriptionen fehlt der Vers nur in 05; 01, 02, 03, 032 und 𝔓75 haben ihn, 04 ist hier nicht erhalten."]),
        "GSW-ZH": ("Und won er das gseit hät, hät er ine d Händ und d Füess zeigt.", "(fehlt)",
                   "Ohni de Vers zeigt de Jesus d Händ und d Füess nöd eige; dass si söled luege, staat scho i [[LUK.24.39]].",
                   "Vers 40", "(fehlt)",
                   ["De Vers berüert sich äng mit [[JHN.20.20]]; er cha vo deet choo. Er cha aber au wäggfalle sii, wil [[LUK.24.39]] scho vo Händ und "
                    "Füess redt.",
                    "Nach de CNTR-Transkriptione fehlt de Vers nu in 05."])}),
    "LUK-024-051-01": ("LUK.24.51", "bedeutsam", "καὶ ἀνεφέρετο εἰς τὸν οὐρανόν", ALLE, "–", WH, {
        "DE": ("und wurde in den Himmel emporgehoben", "(fehlt)",
               "Ohne diese Worte erzählt das Evangelium nur den Abschied; die Himmelfahrt steht dann erst in [[ACT.1.9]].",
               "und wurde in den Himmel emporgehoben", "(fehlt)",
               ["Die Worte können mit Blick auf [[ACT.1.9]] ergänzt worden sein. Sie können aber auch weggelassen worden sein, weil "
                "[[ACT.1.3]] von vierzig Tagen bis zur Himmelfahrt spricht.",
                "Nach den CNTR-Transkriptionen fehlen die Worte in 01 und 05; 02, 03, 04, 032 und 𝔓75 haben sie."]),
        "GSW-ZH": ("und isch in Himmel ufetreit worde", "(fehlt)",
                   "Ohni di Wort verzellt s Evangelium nu de Abschid; d Himmelfahrt staat dänn erscht i [[ACT.1.9]].",
                   "und isch in Himmel ufetreit worde", "(fehlt)",
                   ["Di Wort chönd wäge [[ACT.1.9]] ergänzt worde sii. Si chönd aber au wäggfalle sii, wil [[ACT.1.3]] vo vierzg Tag bis zur Himmelfahrt redt.",
                    "Nach de CNTR-Transkriptione fehled di Wort in 01 und 05; 02, 03, 04, 032 und 𝔓75 händ si."])}),
    "LUK-024-052-01": ("LUK.24.52", "mittel", "προσκυνήσαντες αὐτὸν", ALLE, "–", WH, {
        "DE": ("Und sie fielen vor ihm nieder und kehrten", "Und sie kehrten", "Ohne das Niederfallen vor Jesus.",
               "fielen vor ihm nieder", "(fehlt)",
               ["Die Worte können aus [[MAT.28.9]] und [[MAT.28.17]] angeglichen sein; sie können aber auch in 05 ausgefallen sein.",
                "Nach den CNTR-Transkriptionen fehlen sie nur in 05; 01, 02, 03, 04, 032 und 𝔓75 haben sie."]),
        "GSW-ZH": ("Und si sind vor ihm abegchnület und sind", "Und si sind", "Ohni dass si vor em Jesus abegchnület sind.",
                   "sind vor ihm abegchnület", "(fehlt)",
                   ["Di Wort chönd vo [[MAT.28.9]] und [[MAT.28.17]] choo; si chönd aber au in 05 usgfalle sii.",
                    "Nach de CNTR-Transkriptione fehled si nu in 05."])}),
    "MRK-007-021-01": ("MRK.7.21", "gering", "πορνεῖαι κλοπαί φόνοι μοιχεῖαι", "SBLGNT, WH, Treg, NA28", "μοιχεῖαι πορνεῖαι φόνοι κλοπαί", "RP", {
        "DE": ("Unzucht, Diebstähle, Morde,", "Ehebrüche, Unzucht, Morde, Diebstähle,",
               "Nur die Reihenfolge ist anders; «Ehebrüche» steht dann nicht erst in [[MRK.7.22]].",
               "Unzucht, Diebstähle, Morde, Ehebrüche", "Ehebrüche, Unzucht, Morde, Diebstähle",
               ["In langen Aufzählungen verschob sich beim Abschreiben leicht die Reihenfolge; auch [[MAT.15.19]] hat eine eigene.",
                "Laut der automatischen Zuordnung lesen Sinaiticus und Vaticanus wie der SBLGNT. Alexandrinus und Washingtonianus beginnen mit "
                "«Ehebrüche», der Washingtonianus stellt danach «Diebstähle» vor «Morde». Bezae hat eine eigene Reihe."]),
        "GSW-ZH": ("Unzucht, Diebstähl, Mord,", "Ehebrüch, Unzucht, Mord, Diebstähl,",
                   "Nur d Reihefolg isch anders; «Ehebrüch» staat dänn nöd erscht i [[MRK.7.22]].",
                   "Unzucht, Diebstähl, Mord, Ehebrüch", "Ehebrüch, Unzucht, Mord, Diebstähl",
                   ["I lange Ufzellige hät sich bim Abschriibe d Reihefolg liecht verschobe; au [[MAT.15.19]] hät en eigeti.",
                    "Nach de automatische Zueornig läsed de Sinaiticus und de Vaticanus wie de SBLGNT. De Alexandrinus und de Washingtonianus fanged "
                    "mit «Ehebrüch» aa; de Bezae hät en eigeti Reihe."])}),
}
# Sätze, die durch den Nachtrag überholt sind: (Übersetzung, Schicht, Feld, alt, neu)
SAETZE = [
    ("1JN-005", "DE", "decisions",
     "Die SBLGNT-Ausgabe markiert bei αὐτόν eine Variante, die im importierten Apparat nicht als Datensatz vorliegt. Im erfassten Wortlaut der "
     "CNTR-Transkriptionen liest der Sinaiticus ἑαυτόν («sich selbst»), der Vaticanus αὐτόν; der Alexandrinus ist an der Stelle korrigiert. Die "
     "Ausgabentexte Robinson-Pierpont und Scrivener lesen ἑαυτόν. Mit ἑαυτόν",
     "Ein Teil der Textzeugen liest ἑαυτόν («sich selbst»; siehe die andere Lesart bei diesem Vers). Mit ἑαυτόν"),
    ("1JN-005", "GSW-ZH", "decisions",
     "D SBLGNT-Usgab markiert bi αὐτόν e Variante, wo im importierte Apparat nöd als Datesatz vorliit. Im erfasste Wortluut vo de "
     "CNTR-Transkriptione list de Sinaiticus ἑαυτόν («sich sälber»), de Vaticanus αὐτόν; de Alexandrinus isch a dere Stell korrigiert. D "
     "Usgabetext Robinson-Pierpont und Scrivener läsed ἑαυτόν. Mit ἑαυτόν",
     "En Teil vo de Textzüüge list ἑαυτόν («sich sälber»; lueg di ander Läsart bi dem Vers). Mit ἑαυτόν"),
    ("LUK-024", "DE", "translation_notes",
     "Die Apparateinträge zu [[LUK.22.19]]–[[LUK.22.20]], [[LUK.22.43]]–[[LUK.22.44]], [[LUK.24.40]], [[LUK.24.51]] und [[LUK.24.52]] hat der Import "
     "nicht ausgewertet (reports/sblgntapp-LUK-nicht-zugeordnet.json); sie sind deshalb nicht als Alternativen, sondern in decisions beschrieben.",
     "Die Apparateinträge zu [[LUK.22.19]]–[[LUK.22.20]] und [[LUK.22.43]]–[[LUK.22.44]] hat der Import nicht ausgewertet "
     "(reports/sblgntapp-LUK-nicht-zugeordnet.json); sie sind deshalb nicht als Alternativen, sondern in decisions beschrieben. Zu [[LUK.24.40]], "
     "[[LUK.24.51]] und [[LUK.24.52]] stehen seit dem 27.12.2026 auch Alternativen."),
]


def datei(kapitel, schicht):
    treffer = sorted((ROOT / "data/translations").rglob(f"TRANS-{kapitel}-*-{schicht}-WORKING.json"))
    assert len(treffer) == 1, (kapitel, schicht, treffer)
    return treffer[0]


for kapitel in sorted({v[:7] for v in NEU}):
    for schicht in ("DE", "GSW-ZH"):
        p = datei(kapitel, schicht)
        rec = json.loads(p.read_text(encoding="utf-8"))
        da = {a["reading"]: a for a in rec["alternatives"]}
        for vid, (ref, wirkung, g1, e1, g2, e2, texte) in NEU.items():
            if vid[:7] != kapitel:
                continue
            von, zu, hinweis, t1, t2, herkunft = texte[schicht]
            lesart = f"VAR-SBLGNTAPP-{vid}:R2"
            assert von in rec["text_by_reference"][ref], (lesart, schicht, von)
            da[lesart] = {"reading": lesart, "reference": ref, "from_text": von, "to_text": zu, "effect": wirkung, "note": hinweis,
                          "readings": {"R1": [{"grc": g1, "text": t1, "note": e1}], "R2": [{"grc": g2, "text": t2, "note": e2}]}, "origin": herkunft}
        rec["alternatives"] = sorted(da.values(), key=lambda a: [int(x) for x in a["reference"].split("-")[0].split(".")[1:]])
        roh = json.dumps(rec, ensure_ascii=False)
        for k, s, _, alt, neu in SAETZE:
            if (k, s) == (kapitel, schicht) and neu not in roh:
                assert roh.count(alt) == 1, (k, s, alt[:60])
                roh = roh.replace(alt, neu)
        print("neu" if _lib.write(p, json.loads(roh)) else "unverändert", p.name)
