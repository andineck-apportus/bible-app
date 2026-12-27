"""Nachtrag: Hinweise zu anderen Lesarten nennen, was in den Abschriften der Handschriften steht.

Aufruf: python3 scripts/authoring/nachtrag_handschriften_2026_12.py
Bis 2026-12-27 las die maschinelle Zuordnung abgekürzte heilige Namen und Zahlzeichen falsch (berichtigt in METHOD-AUTO-COLLATION-V1, Fassung
1.2). Ein Teil der Hinweise nannte deshalb falsche Handschriften (z. B. Joh 4,42; 18,5; Mt 8,7; 28,6; Mk 3,16), andere beschrieben den Mangel
des Werkzeugs statt den Befund. Ein zweiter Durchgang vom selben Tag berichtigt die Angaben zu zusätzlichen Versen (z. B. Mt 17,21; 18,11;
Mk 9,44.46; 11,26), die das Werkzeug erst danach verglich, und zu Mischformen. Ein dritter vom 2026-12-28 nimmt Handschriften aus der
Aufzählung, deren entscheidender Wortlaut in der Abschrift nur ergänzt ist. Regel: docs/UEBERSETZEN.md, «Handschriften in Hinweisen».
Geprüft am Wortlaut der CNTR-Transkriptionen in data/witness-texts, nicht an den Handschriften. Lesetext, readings, effect und note bleiben
unverändert; ein erneuter Lauf ändert nichts.
"""
import json
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _lib  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
os.environ.setdefault("BIBLE_SOURCES", "SRC-SBLGNT-2010,SRC-SBLGNT-APPARATUS,SRC-CNTR-TRANSCRIPTIONS")
os.environ.setdefault("BIBLE_REVISION_REASON", "Handschriftenangaben zu anderen Lesarten nach den Abschriften berichtigt; Lesetext unverändert")

# (Lesart, Schicht): [(alt, neu), …] im letzten Herkunftssatz
N = {
    "1JN-001-007-02": {
        "DE": [("Laut der automatischen Zuordnung lesen Vaticanus und Ephraemi den kurzen Namen; der Sinaiticus hat im erfassten Wortlaut ebenfalls nur "
                "«Jesus» (wegen eines Kürzels nicht zugeordnet). Beim Alexandrinus enthält der erfasste Wortlaut das Kürzel für «Christus», obwohl die "
                "automatische Zuordnung den kurzen Text angibt; die Zuordnung ist dort fraglich (Sekundärtranskription, keine eigene Prüfung).",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus, Vaticanus und Ephraemi den kurzen Namen, der Alexandrinus «Jesus Christus» "
                "(Sekundärtranskription, keine eigene Prüfung).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Vaticanus und de Ephraemi de churz Name; de Sinaiticus hät im erfasste Wortluut au nu «Jesus» "
                    "(wäge me Chürzel nöd zueteilt). Bim Alexandrinus staat im erfasste Wortluut s Chürzel für «Christus», obwohl d automatisch Zueornig de "
                    "churz Text aagit; d Zueornig isch dört fraglich (Sekundärtranskription, kei eigeti Prüefig).",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus, de Vaticanus und de Ephraemi de churz Name, de Alexandrinus «Jesus Christus» "
                    "(Sekundärtranskription, kei eigeti Prüefig).")]},
    "1JN-004-003-02": {
        "DE": [("Die automatische Zuordnung wies die Handschriften keiner Lesart zu (Ephraemi und 𝔓9 sind hier nicht erhalten). Im",
                "Ephraemi und 𝔓9 sind hier nicht erhalten. Im")],
        "GSW-ZH": [("D automatisch Zueornig hät d Handschrifte keinere Läsart zueteilt (de Ephraemi und 𝔓9 sind da nöd erhalte). Im",
                    "De Ephraemi und 𝔓9 sind da nöd erhalte. Im")]},
    "1JN-004-015-02": {
        "DE": [("Die automatische Zuordnung wies die Handschriften wegen der Kürzel keiner Lesart zu. Im", "Im")],
        "GSW-ZH": [("D automatisch Zueornig hät d Handschrifte wäge de Chürzel keinere Läsart zueteilt. Im", "Im")]},
    "1JN-005-013-01": {
        "DE": [("Die automatische Zuordnung wies die Handschriften keiner Lesart zu. Im", "Im")],
        "GSW-ZH": [("D automatisch Zueornig hät d Handschrifte keinere Läsart zueteilt. Im", "Im")]},
    "JHN-003-016-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 𝔓75 ohne αὐτοῦ, 02 und 029 mit ihm. 01, 032 und 𝔓66 hat die Zuordnung keiner Lesart "
                "zugewiesen; nach den CNTR-Transkriptionen steht dort kein αὐτοῦ.",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 032, 𝔓66 und 𝔓75 ohne αὐτοῦ, 02 und 029 mit ihm.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 𝔓75 ohni αὐτοῦ, 02 und 029 mit; nach de CNTR-Transkriptione au 01, 032 und 𝔓66 ohni.",
                    "Nach de CNTR-Transkriptione läsed 01, 03, 032, 𝔓66 und 𝔓75 ohni αὐτοῦ, 02 und 029 mit.")]},
    "JHN-004-001-01": {
        "DE": [(" Die automatische Zuordnung hat diese Abkürzungen keiner Lesart zugeordnet («liest anders»); die Angabe beruht auf dem erfassten Wortlaut.", "")]},
    "JHN-004-042-01": {
        "DE": [("Laut der automatischen Zuordnung haben 01, 02, 03, 04, 032, 𝔓66 und 𝔓75 keinen Zusatz, 05 hat ihn; unter",
                "Nach den CNTR-Transkriptionen haben 02 und 05 den Zusatz, 01, 03, 04, 032, 𝔓66 und 𝔓75 nicht; unter")],
        "GSW-ZH": [("Nach de automatische Zueornig händ 01, 02, 03, 04, 032, 𝔓66 und 𝔓75 kei Zuesatz, 05 hät en.",
                    "Nach de CNTR-Transkriptione händ 02 und 05 de Zuesatz, 01, 03, 04, 032, 𝔓66 und 𝔓75 nöd.")]},
    "JHN-005-016-01": {
        "DE": [(" haben ihn nicht (die automatische Zuordnung führt die meisten wegen des vorangestellten καί als «liest anders»).", " haben ihn nicht.")]},
    "JHN-006-040-02": {
        "DE": [(" (teils abgekürzt =πρσ, weshalb die automatische Zuordnung einige als «liest anders» führt)", " (teils abgekürzt)")]},
    "JHN-007-039-03": {
        "DE": [(" Die automatische Zuordnung führt die meisten dieser Zeugen als «liest anders», weil ihr Wortlaut keiner Apparat-Lesart genau entspricht.", "")]},
    "JHN-008-038-04": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 𝔓75 ohne «euer», 01 und 04 mit «euer» (R2), 05 «bei eurem Vater» (R3); 032 und 𝔓66 sind "
                "als «liest anders» geführt, haben im erfassten Wortlaut aber τοῦ πατρός ohne ὑμῶν.",
                "Nach den CNTR-Transkriptionen lesen 03, 032, 𝔓66 und 𝔓75 ohne «euer», 01 und 04 mit «euer», 05 «bei eurem Vater».")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 𝔓75 ohni «öie», 01 und 04 mit (R2), 05 «bi öiem Vatter» (R3); 032 und 𝔓66 händ im erfasste "
                    "Wortluut τοῦ πατρός ohni ὑμῶν.",
                    "Nach de CNTR-Transkriptione läsed 03, 032, 𝔓66 und 𝔓75 ohni «öie», 01 und 04 mit, 05 «bi öiem Vatter».")]},
    "JHN-009-035-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 05 ἀνθρώπου. 032, 𝔓66 und 𝔓75 sind als «liest anders» geführt; im erfassten Wortlaut "
                "steht dort die Kurzform ανου (für ἀνθρώπου). 02 ist ebenfalls als «liest anders» geführt und hat die Kurzform θυ (für θεοῦ). 04",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 05 und (mit der Kurzform ανου) 032, 𝔓66 und 𝔓75 ἀνθρώπου, 02 (mit der Kurzform θυ) θεοῦ. 04")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 05 ἀνθρώπου; 032,", "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ἀνθρώπου; 032,")]},
    "JHN-016-027-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 05 πατρός. Die übrigen Zeugen schreiben die Wörter abgekürzt (Nomina sacra), die die "
                "Zuordnung nicht erkennt; nach der CNTR-Transkription steht in 01, 02, 032, 𝔓5, 𝔓22 und 𝔓66 die Kurzform für θεοῦ, in 04 die Kurzform "
                "für πατρός.",
                "Nach den CNTR-Transkriptionen lesen 03, 05 und (mit der Kurzform) 04 πατρός; in 01, 02, 032, 𝔓5, 𝔓66 und 𝔓22 (dort ergänzt) steht "
                "die Kurzform für θεοῦ.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 05 πατρός; nach de CNTR-Transkription händ 01, 02, 032, 𝔓5, 𝔓22 und 𝔓66 d Churzform",
                    "Nach de CNTR-Transkriptione läsed 03 und 05 πατρός; 01, 02, 032, 𝔓5, 𝔓66 und 𝔓22 (dört ergänzt) händ d Churzform")]},
    "JHN-018-005-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 03, 032, 04, 05 und 𝔓66 ohne den Namen; den Zusatz haben unter den erfassten Texten nur die "
                "gedruckten Ausgaben KJTR, RP und Stephanus.",
                "Nach den CNTR-Transkriptionen nennen 01 (ohne Artikel), 02, 04 und 032 «Jesus» hier; 05 und 𝔓66 (weitgehend ergänzt) nicht. In 03 steht der "
                "Name erst nach «Ich bin es». Unter den gedruckten Ausgaben haben ihn KJTR, RP und Stephanus.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 03, 032, 04, 05 und 𝔓66 ohni Name; de Zuesatz händ nu di druckte Usgabe KJTR, RP und Stephanus.",
                    "Nach de CNTR-Transkriptione staat «Jesus» da in 01 (ohni Artikel), 02, 04 und 032; 05 und 𝔓66 (zum grosse Teil ergänzt) händ de Name nöd. In 03 "
                    "staat er erscht nachher. Vo de druckte Usgabe händ en KJTR, RP und Stephanus.")]},
    "JHN-019-016-02": {
        "DE": [("in verschiedenem Satzbau (deshalb ordnet die automatische Zuordnung sie keiner der beiden erfassten Lesarten zu). καὶ ἤγαγον haben "
                "unter den erfassten Texten die Ausgaben KJTR, RP und Stephanus.",
                "in verschiedenem Satzbau. Unter den gedruckten Ausgaben hat RP καὶ ἤγαγον; KJTR und Stephanus haben καὶ ἀπήγαγον.")],
        "GSW-ZH": [("καὶ ἤγαγον händ KJTR, RP und Stephanus.", "Vo de druckte Usgabe hät RP καὶ ἤγαγον; KJTR und Stephanus händ καὶ ἀπήγαγον.")]},
    "JHN-020-017-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 ohne μου, 05 mit; 02 und 𝔓66 haben im erfassten Wortlaut ebenfalls πατέρα μου, werden aber "
                "wegen weiterer Abweichungen keiner Lesart zugeordnet; 032 hat im erfassten Wortlaut kein μου (ebenfalls nicht zugeordnet); 04",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 032 ohne μου, 02, 05 und 𝔓66 mit; 04")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 ohni μου, 05 mit; 02 und 𝔓66 händ im erfasste Wortluut au πατέρα μου (nöd zuegordnet), 032 ohni; 04",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 032 ohni μου, 02, 05 und 𝔓66 mit; 04")]},
    "LUK-004-041-02": {
        "DE": [("(ὁ χριστός, abgekürzt ΧΣ); die automatische Zuordnung erkennt die Abkürzung nicht und führt 02 fälschlich ohne Zusatz. 01", "(ὁ χριστός, abgekürzt ΧΣ). 01")],
        "GSW-ZH": [("(abkürzt ΧΣ); d automatisch Zueornig erchännt d Abkürzig nöd. 01", "(abkürzt ΧΣ). 01")]},
    "LUK-010-001-02": {
        "DE": [("05, 𝔓45 und 𝔓75 das Zahlzeichen", "05, 𝔓75 und 𝔓45 (dort ergänzt) das Zahlzeichen"),
               (" Die automatische Zuordnung erkennt die Zahlzeichen nicht und führt 05 irrtümlich bei «siebzig», 𝔓45 und 𝔓75 als «andere Form».", "")],
        "GSW-ZH": [("05, 𝔓45 und 𝔓75 s Zahlzeiche", "05, 𝔓75 und 𝔓45 (dört ergänzt) s Zahlzeiche"),
                   (" D automatisch Zueornig erkännt d Zahlzeiche nöd.", "")]},
    "LUK-010-017-01": {
        "DE": [(" Die automatische Zuordnung führt 05, 𝔓45 und 𝔓75 hier irrtümlich bei «siebzig».", "")]},
    "LUK-010-039-03": {
        "DE": [(" Die automatische Zuordnung konnte die Abkürzungen keiner Lesart zuordnen.", "")]},
    "LUK-018-024-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 02 und 032 mit dem Zusatz, 05 ebenfalls, aber in anderer Wortstellung. 01 und 03 haben ihn im erfassten "
                "Wortlaut nicht; die Zuordnung führt sie unter «andere Form».",
                "Nach den CNTR-Transkriptionen lesen 02 und 032 mit dem Zusatz, 05 ebenfalls, aber in anderer Wortstellung; 01 und 03 haben ihn nicht.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 02 und 032 mit Zuesatz, 05 au, aber i anderer Wortstellig; 01 und 03 händ en im erfasste Wortluut nöd.",
                    "Nach de CNTR-Transkriptione läsed 02 und 032 mit Zuesatz, 05 au, aber i anderer Wortstellig; 01 und 03 händ en nöd.")]},
    "LUK-023-034-01": {
        "DE": [(" Die automatische Zuordnung führt 02 bei R2, weil der Wortlaut dort abweicht.", "")]},
    "LUK-024-003-02": {
        "DE": [(" Die automatische Zuordnung führt hier alle bei R1, weil sie den Zusatz nicht erkennt.", "")]},
    "LUK-024-053-02": {
        "DE": [(" Die automatische Zuordnung kann das Wort am Buchende nicht zuordnen.", "")]},
    "MAT-001-018-01": {
        "DE": [("Die automatische Zuordnung führt 01, 03, 04 und 032 bei der Auslassung. Das stimmt mit den CNTR-Transkriptionen nicht überein: Danach lesen 01",
                "Nach den CNTR-Transkriptionen lesen 01"),
               ("Demnach hat keine dieser Handschriften die Lesart von Treg; die automatische Zuordnung ist hier unsicher. 05", "Keine dieser Handschriften hat die Lesart von Treg. 05")],
        "GSW-ZH": [("D automatisch Zueornig füert 01, 03, 04 und 032 bi de Uslassig. Das stimmt mit de CNTR-Transkriptione nöd überii: Nach dene läsed 01",
                    "Nach de CNTR-Transkriptione läsed 01"),
                   ("Kei vo dene Handschrifte hät also d Läsart vom Treg; d Zueornig isch da unsicher. 05", "Kei vo dene Handschrifte hät d Läsart vom Treg. 05")]},
    "MAT-016-021-01": {
        "DE": [("Die automatische Zuordnung hat keine Handschrift eindeutig zugewiesen. Nach", "Nach")],
        "GSW-ZH": [("D automatisch Zueornig hät kei Handschrift eidüütig zuegwise. Nach", "Nach")]},
    "MRK-001-001-01": {
        "DE": [("Die automatische Zuordnung konnte die Handschriften hier wegen der Kürzel keiner Lesart zuweisen. Im", "Im"),
               ("(PSI 6.719) wird dem Zusatz zugeordnet.", "(PSI 6.719) hat den Zusatz ohne Artikel.")],
        "GSW-ZH": [("D automatisch Zueornig hät d Handschrifte da wäge de Chürzel keinere Läsart chöne zueteile. Im", "Im"),
                   ("(PSI 6.719) wird em Zuesatz zueteilt.", "(PSI 6.719) hät de Zuesatz ohni Artikel.")]},
    "MRK-007-008-02": {
        "DE": [("Laut der automatischen Zuordnung hat Alexandrinus den Zusatz, Vaticanus nicht; im erfassten Wortlaut von Bezae stehen ähnliche Worte vor dem "
                "Satz; Sinaiticus und Washingtonianus sind nicht eindeutig zugeordnet.",
                "Nach den CNTR-Transkriptionen hat der Alexandrinus den Zusatz; Sinaiticus, Vaticanus, Washingtonianus und 𝔓45 haben ihn nicht. Im Bezae stehen "
                "ähnliche Worte vor dem Satz.")],
        "GSW-ZH": [("Nach de automatische Zueornig hät de Alexandrinus de Zuesatz, de Vaticanus nöd; bim Bezae staat öppis Ähnlichs vor em Satz; de Sinaiticus und "
                    "de Washingtonianus sind nöd eidüütig zueornet.",
                    "Nach de CNTR-Transkriptione hät de Alexandrinus de Zuesatz; de Sinaiticus, de Vaticanus, de Washingtonianus und 𝔓45 händ en nöd. Bim Bezae staat "
                    "öppis Ähnlichs vor em Satz.")]},
    "MRK-007-028-01": {
        "DE": [("Die automatische Zuordnung ordnet hier keine Handschrift einer Lesart zu (alle «andere Form»). Im erfassten Wortlaut lesen",
                "Nach den CNTR-Transkriptionen lesen")],
        "GSW-ZH": [("D automatisch Zueornig ordnet da kei Handschrift zue. Im erfasste Wortluut läsed", "Nach de CNTR-Transkriptione läsed")]},
    "PHP-002-030-01": {
        "DE": [("Die automatische Zuordnung konnte die Handschriften hier keiner Lesart zuweisen. Im", "Im")],
        "GSW-ZH": [("D automatisch Zueornig hät d Handschrifte da keinere Läsart chöne zueteile. Im", "Im")]},
    "PHP-003-012-01": {
        "DE": [("Die automatische Zuordnung wies die Handschriften keiner Lesart zu. Im", "Im")],
        "GSW-ZH": [("D automatisch Zueornig hät d Handschrifte keinere Läsart zueteilt. Im", "Im")]},
    "PHP-004-023-01": {
        "DE": [("Die automatische Zuordnung wies die Handschriften wegen der Kürzel keiner Lesart zu; im", "Im")],
        "GSW-ZH": [("D automatisch Zueornig hät d Handschrifte wäge de Chürzel keinere Läsart zueteilt; im", "Im")]},
    "2JN-001-009-02": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus, Alexandrinus und Vaticanus ohne Zusatz. 0232 wird dem Zusatz zugeordnet; "
                "der dabei erfasste Wortlaut stammt aber offenbar aus der ersten Satzhälfte («Lehre Christi hat Gott nicht»), die Zuordnung "
                "ist deshalb fraglich.",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus, Alexandrinus und Vaticanus ohne Zusatz; in 0232 ist die Stelle nach διδαχῇ "
                "nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus, de Alexandrinus und de Vaticanus ohni Zuesatz. 0232 wird em Zuesatz "
                    "zueteilt; de erfasst Wortluut stammt aber offebar us de erschte Satzhälfti («Lehr vo Christus hät Gott nöd»), drum isch "
                    "d Zueornig fraglich.",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus, de Alexandrinus und de Vaticanus ohni Zuesatz; bi 0232 isch d Stell "
                    "nach διδαχῇ nöd erhalte.")]},
    "JHN-007-046-02": {
        "DE": [("Nach den Transkriptionen haben 01 («wie dieser redet, der Mensch»), 05 («wie dieser redet») und 𝔓66 in der Erstschrift "
                "einen Vergleich; 03, 029, 032, 𝔓75 und 𝔓66 nach Korrektur lesen ohne. Die automatische Zuordnung führt 01, 05 und 𝔓66 "
                "abweichend davon bei R1; die Angaben hier stützen sich auf die Transkriptionen.",
                "Nach den Transkriptionen haben 01 («wie dieser redet, der Mensch»), 05 («wie dieser redet») und 𝔓66 in der Erstschrift "
                "einen Vergleich; 03, 029, 032, 𝔓75 und 𝔓66 nach Korrektur lesen ohne.")]},
    "LUK-004-004-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 ohne Zusatz, 02 und 05 mit ihm; 032 lässt sich keiner Lesart zuordnen. "
                "Unter den Ausgaben haben ihn Treg und RP.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 032 ohne Zusatz, 02 und 05 mit ihm. Unter den Ausgaben haben ihn Treg und RP.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 ohni Zuesatz, 02 und 05 mit.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 032 ohni Zuesatz, 02 und 05 mit.")]},
    "LUK-004-008-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 032 wie R1, 02 wie R3 (mit Zusatz); 03 und 05 lassen sich keiner Lesart "
                "eindeutig zuordnen. Treg liest R2, RP R3.",
                "Nach den CNTR-Transkriptionen lesen 01 und 032 wie R1, 03 (ohne Artikel) wie R2, 02 mit dem Zusatz wie R3; 05 hat eine "
                "eigene Wortfolge (αὐτῷ ὁ Ἰησοῦς εἶπεν), ebenfalls ohne Zusatz. Treg liest R2, RP R3.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 032 wie R1, 02 wie R3 (mit Zuesatz).",
                    "Nach de CNTR-Transkriptione läsed 01 und 032 wie R1, 03 wie R2, 02 wie R3 (mit Zuesatz); 05 hät en eigeti Wortfolg, au "
                    "ohni Zuesatz.")]},
    "LUK-008-043-01": {
        "DE": [("Laut der automatischen Zuordnung fehlt sie in 03 und 𝔓75 (beschädigt, teils ergänzt); 01 (mit «ihr ganzes Vermögen»), 02, "
                "04 und 032 haben sie; 05 formuliert den Satz anders.",
                "Nach den CNTR-Transkriptionen fehlt sie in 03, 𝔓75 (beschädigt, teils ergänzt) und 05 (mit anderem Satzbau); 01 (mit «ihr "
                "ganzes Vermögen»), 02, 04 und 032 haben sie.")],
        "GSW-ZH": [("Nach de automatische Zueornig fehlt si in 03 und 𝔓75; 01, 02, 04 und 032 händ si.",
                    "Nach de CNTR-Transkriptione fehlt si in 03, 05 und 𝔓75; 01, 02, 04 und 032 händ si.")]},
    "MAT-004-023-01": {
        "DE": [("Laut der automatischen Zuordnung liest 03 wie der SBLGNT, 04 und 05 wie Treg (R2), 032 wie RP (R3). 01 ist beim SBLGNT-Text "
                "geführt, hat nach dem erfassten Wortlaut aber ὁ Ἰησοῦς ohne ὅλῃ; die Korrektur von 01 und 05 haben ὅλην τὴν Γαλιλαίαν. Die "
                "Zuordnung ist hier unsicher.",
                "Nach den CNTR-Transkriptionen liest 03 wie der SBLGNT, 04 wie Treg (R2), 032 wie RP (R3). 01 hat ὁ Ἰησοῦς ἐν τῇ Γαλιλαίᾳ "
                "(ohne ὅλῃ); die Korrektur in 01 und 05 haben ὁ Ἰησοῦς ὅλην τὴν Γαλιλαίαν.")],
        "GSW-ZH": [("Nach de automatische Zueornig list 03 wie de SBLGNT, 04 und 05 wie Treg, 032 wie RP. 01 isch bim SBLGNT-Text gfüert, "
                    "hät nach em erfasste Wortluut aber ὁ Ἰησοῦς ohni ὅλῃ. D Zueornig isch da unsicher.",
                    "Nach de CNTR-Transkriptione list 03 wie de SBLGNT, 04 wie Treg, 032 wie RP. 01 hät ὁ Ἰησοῦς ἐν τῇ Γαλιλαίᾳ (ohni ὅλῃ); "
                    "d Korrektur in 01 und 05 händ ὁ Ἰησοῦς ὅλην τὴν Γαλιλαίαν.")]},
    "MAT-008-003-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 (auch die Korrektur), 03, 04 und 032 ohne den Namen.",
                "Nach den CNTR-Transkriptionen lesen 01 (auch die Korrektur), 03 und 04 ohne den Namen, 032 mit ὁ Ἰησοῦς.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 (au d Korrektur), 03, 04 und 032 ohni Name.",
                    "Nach de CNTR-Transkriptione läsed 01 (au d Korrektur), 03 und 04 ohni Name, 032 mit ὁ Ἰησοῦς.")]},
    "MAT-008-007-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04 und 032 ohne den Namen.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne den Namen, 04 und 032 mit ὁ Ἰησοῦς.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04 und 032 ohni Name.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ohni Name, 04 und 032 mit ὁ Ἰησοῦς.")]},
    "MAT-008-029-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 (auch die Korrektur), 03, 04 und 032 ohne den Namen.",
                "Nach den CNTR-Transkriptionen lesen 01 (auch die Korrektur), 03 und 04 ohne den Namen, 032 mit Ἰησοῦ.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 (au d Korrektur), 03, 04 und 032 ohni Name.",
                    "Nach de CNTR-Transkriptione läsed 01 (au d Korrektur), 03 und 04 ohni Name, 032 mit Ἰησοῦ.")]},
    "MAT-009-012-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04, 032 und 05 ohne den Namen.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ohne den Namen, 04 und 032 mit Ἰησοῦς.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04, 032 und 05 ohni Name.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ohni Name, 04 und 032 mit Ἰησοῦς.")]},
    "MAT-009-032-01": {
        "DE": [("Laut der automatischen Zuordnung liest 05 ἄνθρωπον, 01, 03, 04 und 032 lesen ohne.",
                "Nach den CNTR-Transkriptionen lesen 04, 05 und 032 ἄνθρωπον, 01 und 03 lesen ohne.")],
        "GSW-ZH": [("Nach de automatische Zueornig list 05 ἄνθρωπον, 01, 03, 04 und 032 läsed ohni.",
                    "Nach de CNTR-Transkriptione läsed 04, 05 und 032 ἄνθρωπον, 01 und 03 läsed ohni.")]},
    "MAT-010-003-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 04 Θαδδαῖος, 032 Λεββαῖος ὁ ἐπικληθεὶς Θαδδαῖος. 05 hat die Zuordnung "
                "keiner der beiden Lesarten zugewiesen; nach der CNTR-Transkription steht dort λεββεος (Lebbäus) allein.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 Θαδδαῖος, 032 Λεββαῖος ὁ ἐπικληθεὶς Θαδδαῖος, 05 nur λεββεος (Lebbäus). In 04 "
                "steht Θαδδαῖος; davor ergänzt die Transkription καὶ Λεββαῖος.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 04 Θαδδαῖος, 032 Λεββαῖος ὁ ἐπικληθεὶς Θαδδαῖος; 05 hät nach de "
                    "CNTR-Transkription λεββεος (Lebbäus) elei.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 Θαδδαῖος, 032 Λεββαῖος ὁ ἐπικληθεὶς Θαδδαῖος, 05 nu λεββεος (Lebbäus). I 04 "
                    "staat Θαδδαῖος; devor ergänzt d Transkription καὶ Λεββαῖος.")]},
    "MAT-011-020-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04, 032 und 05 ohne den Namen; der Apparat nennt für den Zusatz nur NIV (den "
                "griechischen Text hinter der NIV).",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ohne den Namen, 04 und 032 mit ὁ Ἰησοῦς; der Apparat nennt für den Zusatz "
                "nur NIV (den griechischen Text hinter der NIV).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04, 032 und 05 ohni de Name; de Apparat nännt für de Zuesatz nu NIV.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ohni de Name, 04 und 032 mit ὁ Ἰησοῦς; de Apparat nännt für de Zuesatz "
                    "nu NIV.")]},
    "MAT-012-010-01": {
        "DE": [("Laut der automatischen Zuordnung liest 03 ohne Zusatz; 05 hat ἦν ἐκεῖ τὴν («war dort, die …») und wird R2 zugeordnet. 01, "
                "04 und 032 führt die Zuordnung als «anders»; nach dem dort erfassten Wortlaut steht ἄνθρωπος als Kürzel ohne Zusatz, also "
                "wie im SBLGNT-Text.",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 04 und 032 ohne Zusatz; 05 hat ἦν ἐκεῖ τὴν («war dort, die …»).")],
        "GSW-ZH": [("Nach de automatische Zueornig liist 03 ohni Zuesatz; 05 hät ἦν ἐκεῖ τὴν. 01, 04 und 032 füert d Zueornig als "
                    "«andersch»; nach em erfasste Wortluut staat ἄνθρωπος als Chürzel ohni Zuesatz.",
                    "Nach de CNTR-Transkriptione läsed 01, 03, 04 und 032 ohni Zuesatz; 05 hät ἦν ἐκεῖ τὴν.")]},
    "MAT-012-025-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 (auch korrigiert), 03, 04, 05 und 032 ohne den Namen.",
                "Nach den CNTR-Transkriptionen lesen 01 (auch korrigiert), 03 und 05 ohne den Namen, 04 und 032 mit ὁ Ἰησοῦς.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04, 05 und 032 ohni de Name.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ohni de Name, 04 und 032 mit ὁ Ἰησοῦς.")]},
    "MAT-012-031-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 ohne Zusatz, 04, 05 und 032 mit ihm. 01 führt sie als «anders»; der erfasste "
                "Wortlaut endet mit ουκ αφεθησετε. Auch für die Ausgaben WH und SR meldet sie «anders»; der Apparat führt WH bei R1, das "
                "gilt, die Abweichung der Zuordnung ist ungeklärt.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne Zusatz, 04, 05 und 032 mit ihm.")],
        "GSW-ZH": [("Nach de automatische Zueornig liist 03 ohni Zuesatz, 04, 05 und 032 mit. 01 füert si als «andersch». Au für d Usgabe WH "
                    "und SR meldet si «andersch»; de Apparat füert WH bi R1, das gilt.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ohni Zuesatz, 04, 05 und 032 mit.")]},
    "MAT-012-032-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04, 05 und 032 τούτῳ τῷ. Sie ordnet auch den Text von RP (ED-RP) R1 zu, "
                "gegen den Apparat; es gilt der Apparat, die Unsicherheit bleibt (möglicherweise liegen verschiedene Fassungen von RP "
                "zugrunde).",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 04, 05 und 032 τούτῳ τῷ.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04, 05 und 032 τούτῳ τῷ. Si ordnet au de Text vo RP R1 zue, gäge de "
                    "Apparat; es gilt de Apparat, d Unsicherheit bliibt.",
                    "Nach de CNTR-Transkriptione läsed 01, 03, 04, 05 und 032 τούτῳ τῷ.")]},
    "MAT-013-036-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032, 04 und 05 ohne den Namen.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ohne den Namen, 04 und 032 mit ὁ Ἰησοῦς.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032, 04 und 05 ohni de Name.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ohni de Name, 04 und 032 mit ὁ Ἰησοῦς.")]},
    "MAT-013-051-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032, 04 und 05 ohne κύριε.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ohne κύριε, 04 und 032 mit ihm.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032, 04 und 05 ohni κύριε.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ohni κύριε, 04 und 032 mit.")]},
    "MAT-016-002-01": {
        "DE": [("Laut der automatischen Zuordnung fehlen die Worte in 01, 03 und 032; 04 und 05 haben sie. Die Zuordnung behandelt die "
                "Lesart von WH als Auslassung; WH hat die Worte aber in Klammern im Text (bei den Editionen gilt der Apparat). Für 032 "
                "widerspricht die Zuordnung der CNTR-Transkription: Danach hat 032 die Worte, springt aber von πυρράζει γάρ ([[MAT.16.2]]) "
                "zu στυγνάζων ([[MAT.16.3]]); die Zuordnung von 032 ist hier unsicher.",
                "Nach den CNTR-Transkriptionen fehlen die Worte in 01 und 03; 04, 05 und 032 haben sie (032 mit einem Sprung von πυρράζει "
                "γάρ in [[MAT.16.2]] zu στυγνάζων in [[MAT.16.3]]).")],
        "GSW-ZH": [("Nach de automatische Zueornig fehled d Wort i 01, 03 und 032; 04 und 05 händ si. D Zueornig nimmt d Läsart vo WH als "
                    "Uslassig; WH hät d Wort aber i Chlammere im Text (bi de Usgabe gilt de Apparat). Bi 032 widerspricht d Zueornig de "
                    "CNTR-Transkription: Nach dere hät 032 d Wort, springt aber vo πυρράζει γάρ ([[MAT.16.2]]) zu στυγνάζων ([[MAT.16.3]]); "
                    "d Zueornig vo 032 isch da unsicher.",
                    "Nach de CNTR-Transkriptione fehled d Wort i 01 und 03; 04, 05 und 032 händ si (032 mit eme Sprung vo πυρράζει γάρ i "
                    "[[MAT.16.2]] zu στυγνάζων i [[MAT.16.3]]).")]},
    "MAT-016-020-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032, 04 und 05 ohne den Namen; unter den erfassten Ausgaben haben ihn RP, "
                "KJTR und Stephanus.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ohne den Namen, 04 und 032 mit ihm; unter den erfassten Ausgaben haben "
                "ihn RP, KJTR und Stephanus.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032, 04 und 05 ohni de Name.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ohni de Name, 04 und 032 mit.")]},
    "MAT-017-026-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 εἰπόντος δέ, 032 die Form mit Petrus. 04 und 05 hat sie keiner Lesart "
                "zugewiesen: Nach den CNTR-Transkriptionen hat 04 beide Wendungen nacheinander, 05 «er sagt zu ihm» ohne Namen; auch die "
                "Erstschrift von 01 verbindet nach der CNTR-Transkription zwei Wendungen.",
                "Nach den CNTR-Transkriptionen liest 03 εἰπόντος δέ, 032 die Form mit Petrus. 04 hat beide Wendungen nacheinander, 05 «er "
                "sagt zu ihm» ohne Namen; in 01 steht vor εἰπόντος δέ noch ὁ δὲ ἔφη ἀπὸ τῶν ἀλλοτρίων («er aber sagte: Von den Fremden»).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 εἰπόντος δέ, 032 d Form mit em Petrus; 04 hät nach de CNTR-Transkription "
                    "beidi Wändige, 05 «er seit zu ihm» ohni Name.",
                    "Nach de CNTR-Transkriptione list 03 εἰπόντος δέ, 032 d Form mit em Petrus; 04 hät beidi Wändige, 05 «er seit zu ihm» "
                    "ohni Name; i 01 staat vor εἰπόντος δέ no ὁ δὲ ἔφη ἀπὸ τῶν ἀλλοτρίων.")]},
    "MAT-018-007-02": {
        "DE": [("Laut der automatischen Zuordnung liest 03 mit ἐκείνῳ, 05 ohne. 01 und 032 hat die Zuordnung keiner Lesart zugewiesen; nach "
                "den CNTR-Transkriptionen steht in 01 kein ἐκείνῳ, in 032 steht es an anderer Stelle (vor «wehe»).",
                "Nach den CNTR-Transkriptionen liest 03 mit ἐκείνῳ, 01 und 05 ohne; in 032 steht es an anderer Stelle (vor «wehe»).")],
        "GSW-ZH": [("Nach de automatische Zueornig list 03 mit ἐκείνῳ, 05 ohni; nach de CNTR-Transkriptione staat s i 01 nöd und i 032 a "
                    "andere Stell.",
                    "Nach de CNTR-Transkriptione list 03 mit ἐκείνῳ, 01 und 05 ohni; i 032 staat s a andere Stell.")]},
    "MAT-018-026-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 05 ohne Anrede; bei 01 und 032 ist die Zuordnung unklar, nach den "
                "CNTR-Transkriptionen steht dort die Anrede als abgekürztes Kürzel (ΚΕ).",
                "Nach den CNTR-Transkriptionen lesen 03 und 05 ohne Anrede, 01 und 032 mit ihr (als Kürzel ΚΕ).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 05 ohni Aared; i 01 und 032 staat si nach de CNTR-Transkriptione als Chürzel.",
                    "Nach de CNTR-Transkriptione läsed 03 und 05 ohni Aared, 01 und 032 mit (als Chürzel).")]},
    "MAT-019-021-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 03, 04 und 05 οὐρανοῖς, 032 οὐρανῷ; 01 hat die Zuordnung keiner Lesart zugewiesen, "
                "nach der CNTR-Transkription steht dort ein abgekürztes οὐρανῷ.",
                "Nach den CNTR-Transkriptionen lesen 03, 04 und 05 οὐρανοῖς, 01 (abgekürzt) und 032 οὐρανῷ.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03, 04 und 05 οὐρανοῖς, 032 οὐρανῷ.",
                    "Nach de CNTR-Transkriptione läsed 03, 04 und 05 οὐρανοῖς, 01 und 032 οὐρανῷ.")]},
    "MAT-022-030-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 05 ohne θεοῦ, 032 τοῦ θεοῦ (04 ist hier nicht erhalten). Der von der "
                "Zuordnung erfasste Wortlaut von 01 enthält jedoch das Kürzel für θεοῦ (αγγελοι θυ); die Zuordnung von 01 zur Lesart ohne "
                "θεοῦ ist deshalb fraglich.",
                "Nach den CNTR-Transkriptionen liest 01 θεοῦ (abgekürzt, ohne Artikel), 032 τοῦ θεοῦ; 03 und 05 lesen ohne θεοῦ. 04 ist hier "
                "nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 05 ohni θεοῦ, 032 τοῦ θεοῦ. De erfasst Wortluut vo 01 hät aber s Chürzel "
                    "für θεοῦ; d Zueornig vo 01 isch drum fraglich.",
                    "Nach de CNTR-Transkriptione list 01 θεοῦ (abkürzt, ohni Artikel), 032 τοῦ θεοῦ; 03 und 05 läsed ohni θεοῦ.")]},
    "MAT-024-002-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 05 ἀποκριθείς; 032 und 04 hat die Zuordnung keiner der beiden Lesarten "
                "zugewiesen.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ἀποκριθείς, 04 und 032 Ἰησοῦς.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 05 ἀποκριθείς; 032 und 04 hät si keinere Läsart zuegwise.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ἀποκριθείς, 04 und 032 Ἰησοῦς.")]},
    "MAT-024-048-01": {
        "DE": [("Laut der automatischen Zuordnung liest 04 ohne ἐλθεῖν, 032 mit ihm; 01, 03 und 05 hat die Zuordnung keiner der beiden "
                "Lesarten zugewiesen.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne ἐλθεῖν, 04, 05 und 032 mit ihm (04 und 05 in der Wortfolge μου ὁ κύριος).")],
        "GSW-ZH": [("Nach de automatische Zueornig list 04 ohni ἐλθεῖν, 032 mit; 01, 03 und 05 hät si keinere Läsart zuegwise.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ohni ἐλθεῖν, 04, 05 und 032 mit (04 und 05 i de Wortfolg μου ὁ κύριος).")]},
    "MAT-026-020-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02 und 032 μαθητῶν, 03 und 𝔓45 nicht; 05 hat einen anderen Wortlaut, 04 ist hier "
                "nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 01, 02 und 032 μαθητῶν, 03, 05, 𝔓37 und 𝔓45 nicht; 04 ist hier nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02 und 032 μαθητῶν, 03 und 𝔓45 nöd; 05 hät en andere Wortlaut, 04 isch da nöd "
                    "erhalte.",
                    "Nach de CNTR-Transkriptione läsed 01, 02 und 032 μαθητῶν, 03, 05, 𝔓37 und 𝔓45 nöd; 04 isch da nöd erhalte.")]},
    "MAT-026-060-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und die Erstschrift von 02 wie der SBLGNT, die Korrektur in 02 und 032 die "
                "längere Fassung; 04 und 05 führt sie als «liest anders» (05 nach dem erfassten Wortlaut καὶ πολλοὶ προσῆλθον ψευδομάρτυρες "
                "… ἦλθον δύο ψευδομάρτυρες). Der erfasste Wortlaut der Erstschrift von 02 hat aber ebenfalls das wiederholte οὐχ εὗρον; ihre "
                "Zuordnung ist hier unsicher. 𝔓45 ist hier nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 wie der SBLGNT, 02 und 032 die längere Fassung mit dem wiederholten οὐχ εὗρον "
                "(02 am Schluss in der Erstschrift μάρτυρες, in der Korrektur ψευδομάρτυρες). 04 hat kein zweites οὐχ εὗρον, am Schluss aber "
                "δύο ψευδομάρτυρες; 05 formuliert anders (καὶ πολλοὶ προσῆλθον ψευδομάρτυρες … ἦλθον δύο ψευδομάρτυρες). 𝔓45 ist hier nicht "
                "erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und d Erschtschrift vo 02 wie de SBLGNT, d Korrektur i 02 und 032 di länger "
                    "Fassig; 04 und 05 füert si als «liist anders». De erfasst Wortlaut vo de Erschtschrift vo 02 hät aber au s widerholt "
                    "οὐχ εὗρον; iri Zueornig isch da unsicher. 𝔓45 isch da nöd erhalte.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 wie de SBLGNT, 02 und 032 di länger Fassig mit em widerholte οὐχ εὗρον (02 "
                    "am Schluss i de Erschtschrift μάρτυρες, i de Korrektur ψευδομάρτυρες). 04 hät kei zweits οὐχ εὗρον, am Schluss aber δύο "
                    "ψευδομάρτυρες; 05 formuliert anders. 𝔓45 isch da nöd erhalte.")]},
    "MAT-028-006-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 03, 04, 05 und 032 ohne ὁ κύριος.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne ὁ κύριος, 02, 04, 05 und 032 mit ihm.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 03, 04, 05 und 032 ohni ὁ κύριος.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ohni ὁ κύριος, 02, 04, 05 und 032 mit.")]},
    "MRK-003-014-01": {
        "DE": [("Laut der automatischen Zuordnung (WREAD-CNTR-MRK-…) haben Sinaiticus, Vaticanus, Washingtonianus und Ephraemi den Zusatz, "
                "Alexandrinus nicht; Bezae liest anders als beide. 0315 ist nicht erhalten.",
                "Nach den CNTR-Transkriptionen haben Sinaiticus, Vaticanus, Washingtonianus (erst nach μετʼ αὐτοῦ) und Ephraemi (dort "
                "ergänzt) den Zusatz, Alexandrinus und Bezae (mit anderer Wortfolge) nicht. 0315 ist nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig händ de Sinaiticus, de Vaticanus, de Washingtonianus und de Ephraemi de Zuesatz, de "
                    "Alexandrinus nöd; de Bezae list andersch. 0315 isch nöd erhalte.",
                    "Nach de CNTR-Transkriptione händ de Sinaiticus, de Vaticanus, de Washingtonianus (erscht nach μετʼ αὐτοῦ) und de "
                    "Ephraemi (dört ergänzt) de Zuesatz, de Alexandrinus und de Bezae (mit andere Wortfolg) nöd. 0315 isch nöd erhalte.")]},
    "MRK-003-016-01": {
        "DE": [("Laut der automatischen Zuordnung (WREAD-CNTR-MRK-…) haben Vaticanus und Ephraemi den Satz, Sinaiticus, Alexandrinus, "
                "Washingtonianus und Bezae nicht. 0315 ist nicht erhalten.",
                "Nach den CNTR-Transkriptionen haben Sinaiticus, Vaticanus und Ephraemi (dort am Anfang ergänzt) den Satz, Alexandrinus, "
                "Washingtonianus und Bezae nicht. 0315 ist nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig händ de Vaticanus und de Ephraemi de Satz, de Sinaiticus, de Alexandrinus, de "
                    "Washingtonianus und de Bezae nöd. 0315 isch nöd erhalte.",
                    "Nach de CNTR-Transkriptione händ de Sinaiticus, de Vaticanus und de Ephraemi (dört am Aafang ergänzt) de Satz, de "
                    "Alexandrinus, de Washingtonianus und de Bezae nöd. 0315 isch nöd erhalte.")]},
    "MRK-007-015-03": {
        "DE": [("Die automatische Zuordnung vergleicht nur ein Fenster um die Stelle innerhalb des Verses; ein zusätzlicher Vers liegt "
                "ausserhalb und wird von ihr nicht erfasst. Über die Handschriften lässt sich hier aus den Daten nichts sagen.",
                "Nach den CNTR-Transkriptionen steht der zusätzliche Vers im Alexandrinus, im Bezae und im Washingtonianus; im Sinaiticus "
                "und im Vaticanus fehlt er.")],
        "GSW-ZH": [("D automatisch Zueornig vergliicht nu es Fänschter um d Stell im Vers; en zuesätzliche Vers liit dusse und wird nöd "
                    "erfasst. Über d Handschrifte cha me da us de Date nüüt säge.",
                    "Nach de CNTR-Transkriptione staat de zuesätzlich Vers im Alexandrinus, im Bezae und im Washingtonianus; im Sinaiticus "
                    "und im Vaticanus fehlt er.")]},
    # Zweiter Durchgang: zusätzliche Verse, Mischformen und Hinweise auf Mängel des Werkzeugs
    "1JN-002-018-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus, Alexandrinus, Vaticanus und Ephraemi ohne Artikel. Beim Alexandrinus "
                "steht im erfassten Wortlaut allerdings ὁ ἀντίχριστος ohne ὅτι («ihr habt gehört: der Antichrist kommt»); die Zuordnung ist "
                "dort fraglich (Sekundärtranskription, keine eigene Prüfung).",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus, Vaticanus und Ephraemi ohne Artikel, der Alexandrinus ὁ ἀντίχριστος ohne "
                "ὅτι («ihr habt gehört: der Antichrist kommt») (Sekundärtranskription, keine eigene Prüfung).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus, de Alexandrinus, de Vaticanus und de Ephraemi ohni Artikel. Bim "
                    "Alexandrinus staat im erfasste Wortluut aber ὁ ἀντίχριστος ohni ὅτι («ir händ ghört: de Antichrischt chunnt»); d "
                    "Zueornig isch dört fraglich (Sekundärtranskription, kei eigeti Prüefig).",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus, de Vaticanus und de Ephraemi ohni Artikel, de Alexandrinus ὁ "
                    "ἀντίχριστος ohni ὅτι («ir händ ghört: de Antichrischt chunnt») (Sekundärtranskription, kei eigeti Prüefig).")]},
    "2JN-001-003-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Alexandrinus, Vaticanus und 0232 (5./6. Jh.) ohne «Herr». Beim Sinaiticus steht im "
                "erfassten Wortlaut das Kürzel für «Herr» (automatische Zuordnung: abweichend, wohl weil dort παρά fehlt; "
                "Sekundärtranskription).",
                "Nach den CNTR-Transkriptionen lesen Alexandrinus, Vaticanus und 0232 (5./6. Jh.) ohne «Herr». Der Sinaiticus hat das Kürzel "
                "für «Herr», aber davor kein παρά («von») (Sekundärtranskription).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Alexandrinus, de Vaticanus und 0232 (5./6. Jh.) ohni «Herr». Bim Sinaiticus "
                    "staat im erfasste Wortluut s Chürzel für «Herr» (automatischi Zueornig: abwiichend, wohl wil dört παρά fählt; "
                    "Sekundärtranskription).",
                    "Nach de CNTR-Transkriptione läsed de Alexandrinus, de Vaticanus und 0232 (5./6. Jh.) ohni «Herr». De Sinaiticus hät s "
                    "Chürzel für «Herr», aber devor kei παρά («vo») (Sekundärtranskription).")]},
    "JHN-001-015-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 02, 05, 032, 𝔓66 und 𝔓75 ὃν εἶπον, 03 und 04 ὁ εἰπών. Die Erstschrift von 01 hat die "
                "Worte nicht; nach der CNTR-Transkription ergänzen Korrekturen ὁ εἰπών bzw. ον ειπων (von der Zuordnung bei ὃν εἶπον "
                "geführt).",
                "Nach den CNTR-Transkriptionen lesen 02, 05, 032, 𝔓66 und 𝔓75 ὃν εἶπον, 03 und 04 ὁ εἰπών. Die Erstschrift von 01 hat die "
                "Worte nicht; Korrekturen ergänzen ὁ εἰπών bzw. ον ειπων.")]},
    "JHN-005-002-01": {
        "DE": [("Im erfassten Wortlaut der CNTR-Transkriptionen: 02 und 04 βηθεσδα; 01 βηθζαθα; 03, 029, 032 und 𝔓75 βηθσαιδα («Betsaida»); "
                "𝔓66 βηδσαιδα(ν); 05 βελζεθα. Die automatische Zuordnung führt die Betsaida-Formen bei R1, sie sind aber ein dritter Name.",
                "Im erfassten Wortlaut der CNTR-Transkriptionen: 02 und 04 βηθεσδα; 01 βηθζαθα; 03, 029, 032 und 𝔓75 βηθσαιδα («Betsaida»); "
                "𝔓66 βηδσαιδα(ν); 05 βελζεθα. Betsaida ist ein dritter Name.")]},
    "JHN-005-003-02": {
        "DE": [(" (die automatische Kollation erfasst den Zusatz nicht, weil ihr Vergleichsfenster bei ξηρῶν endet)", "")]},
    "JHN-006-023-01": {
        "DE": [("Die automatische Zuordnung kann 03 und 𝔓75 (ΑΛΛΑ) deshalb keiner Lesart sicher zuordnen; 02 und 032 lesen αλλα δε. 01 und "
                "05 bauen den Satz anders (Genitivus absolutus: 01 «als nun die Boote aus Tiberias herankamen», 05 «als andere Boote aus "
                "Tiberias kamen»).",
                "03 und 𝔓75 haben ΑΛΛΑ, was beides heissen kann; 02 und 032 lesen αλλα δε. 01 und 05 bauen den Satz anders (Genitivus "
                "absolutus: 01 «als nun die Boote aus Tiberias herankamen», 05 «als andere Boote aus Tiberias kamen»).")],
        "GSW-ZH": [("D automatisch Zueornig cha 03 und 𝔓75 drum keinere Läsart sicher zueordne; 02 und 032 läsed αλλα δε; 01 und 05 bouet de "
                    "Satz anders.",
                    "03 und 𝔓75 händ ΑΛΛΑ, wo beides cha heisse; 02 und 032 läsed αλλα δε; 01 und 05 bouet de Satz anders.")]},
    "JHN-007-050-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03, 029, 032, 05 und 𝔓75 ohne «bei Nacht»; nach der Transkription hat 05 aber νυκτὸς "
                "τὸ πρῶτον («bei Nacht, das erste Mal») an anderer Stelle im Satz. 01 hat die Wendung «der früher zu ihm gekommen war» nicht.",
                "Nach den CNTR-Transkriptionen lesen 03, 029, 032, 𝔓66 und 𝔓75 ohne «bei Nacht»; 05 hat νυκτὸς τὸ πρῶτον («bei Nacht, das "
                "erste Mal») an anderer Stelle im Satz. 01 hat die Wendung «der früher zu ihm gekommen war» nicht.")]},
    "JHN-010-026-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 02, 05 und 𝔓66 (Erstschrift; die Korrektur ohne) mit dem Zusatz, 01, 03, 032 und 𝔓75 "
                "ohne; 0258 ist als «liest anders» geführt, sein erfasster Wortlaut bricht aber vor der Stelle ab.",
                "Nach den CNTR-Transkriptionen lesen 02, 05 und 𝔓66 (Erstschrift; die Korrektur ohne) mit dem Zusatz, 01, 03, 032 und 𝔓75 "
                "ohne; 0258 bricht vor der Stelle ab.")]},
    "JHN-012-013-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032 und 𝔓75 mit καὶ ὁ; 02 ohne beides; 05 und 𝔓66 haben im erfassten "
                "Wortlaut ὁ βασιλεύς ohne καί (beide werden bei R2 geführt).",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 032 und 𝔓75 mit καὶ ὁ; 02 ohne beides; 05 und 𝔓66 haben ὁ βασιλεύς ohne καί.")]},
    "JHN-013-024-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 02, 032, 05 und die Korrektur in 𝔓66 πυθέσθαι τίς ἂν εἴη; 03 und 04 die direkte "
                "Rede. 01 hat nach der CNTR-Transkription beide Formulierungen hintereinander und wird bei R2 geführt; die Erstschrift von "
                "𝔓66 weicht anders ab; 𝔓75 ist hier nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 02, 032, 05 und die Korrektur in 𝔓66 πυθέσθαι τίς ἂν εἴη, 03 und 04 die direkte Rede. "
                "01 hat beide Formulierungen hintereinander; die Erstschrift von 𝔓66 liest λέγει αὐτῷ τίς ἐστιν (zum Teil ergänzt); 𝔓75 ist "
                "hier nicht erhalten.")]},
    "JHN-014-015-01": {
        "DE": [(("Laut der automatischen Zuordnung lesen 03 und 𝔓75 das Futur, 02, 05 und 032 den Imperativ; bei 01 und 𝔓66 ist die Zuordnung unklar, 04 hat hier keinen erhaltenen Text.",
                 "Nach den CNTR-Transkriptionen lesen 03 und 𝔓75 das Futur, 02, 05 und 032 den Imperativ; 01 und 𝔓66 haben die Form τηρήσητε (Konjunktiv; 𝔓66 schreibt τηρησηται). 04 ist hier nicht erhalten."),
                "Nach den CNTR-Transkriptionen liest 03 das Futur, 02, 05 und 032 lesen den Imperativ; 01 und 𝔓66 haben die Form τηρήσητε (Konjunktiv; 𝔓66 schreibt τηρησηται). In 𝔓75 fehlt der entscheidende Buchstabe, 04 ist hier nicht erhalten.")],
        "GSW-ZH": [(("Nach de automatische Zueornig läsed 03 und 𝔓75 d Zuekunft, 02, 05 und 032 de Befähl; bi 01 und 𝔓66 isch d Zueornig unklar.",
                 "Nach de CNTR-Transkriptione läsed 03 und 𝔓75 d Zuekunft, 02, 05 und 032 de Befähl; 01 und 𝔓66 händ d Form τηρήσητε (Konjunktiv)."),
                "Nach de CNTR-Transkriptione lisst 03 d Zuekunft, 02, 05 und 032 läsed de Befähl; 01 und 𝔓66 händ d Form τηρήσητε (Konjunktiv). In 𝔓75 fehlt de entscheidend Buechstabe.")]},
    "JHN-018-030-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03, 032, 04 und 𝔓66 κακὸν ποιῶν, 02 κακοποιός; 01 liest anders als beide erfassten "
                "Lesarten.",
                "Nach den CNTR-Transkriptionen lesen 03 und 032 κακὸν ποιῶν, 02 κακοποιός, 04 und 𝔓66 (dort beschädigt und zum Teil ergänzt) "
                "κακοποιῶν, 01 κακὸν ποιήσας.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03, 032, 04 und 𝔓66 κακὸν ποιῶν, 02 κακοποιός; 01 lisst anders.",
                    "Nach de CNTR-Transkriptione läsed 03 und 032 κακὸν ποιῶν, 02 κακοποιός, 04 und 𝔓66 (dört beschädiget und zum Teil "
                    "ergänzt) κακοποιῶν, 01 κακὸν ποιήσας.")]},
    "JHN-018-040-01": {
        "DE": [(("Laut der automatischen Zuordnung lesen 01, 03, 032, 𝔓66 (Erstschrift) und 𝔓90 ohne «alle», 02 und die Korrektur in 𝔓66 mit ihm.",
                 "Nach den CNTR-Transkriptionen lesen 01, 03, 032 und 𝔓90 ohne «alle», 02 und 𝔓66 mit (in der Erstschrift von 𝔓66 fehlt λέγοντες, das die Korrektur ergänzt)."),
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 032 ohne «alle», 02 und 𝔓66 mit (in der Erstschrift von 𝔓66 fehlt λέγοντες, das die Korrektur ergänzt). In 𝔓90 ist der entscheidende Wortlaut zu stark beschädigt.")],
        "GSW-ZH": [(("Nach de automatische Zueornig läsed 01, 03, 032, 𝔓66 (Erschtschrift) und 𝔓90 ohni «alli», 02 und d Korrektur in 𝔓66 mit.",
                 "Nach de CNTR-Transkriptione läsed 01, 03, 032 und 𝔓90 ohni «alli», 02 und 𝔓66 mit (i de Erschtschrift vo 𝔓66 fehlt λέγοντες, d Korrektur ergänzt s)."),
                "Nach de CNTR-Transkriptione läsed 01, 03 und 032 ohni «alli», 02 und 𝔓66 mit (i de Erschtschrift vo 𝔓66 fehlt λέγοντες, d Korrektur ergänzt s). In 𝔓90 isch de entscheidend Wortluut z starch beschädiget.")]},
    "JHN-021-025-03": {
        "DE": [("(𝔓109 lässt sich keiner Lesart zuordnen)", "(𝔓109 bricht vorher ab)")]},
    "LUK-001-028-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 032 ohne Zusatz, 02, 04 und 05 mit ihm; unter den Ausgaben haben ihn Treg "
                "und RP.",
                "Nach den CNTR-Transkriptionen lesen 03 und 032 ohne Zusatz, 02, 04 und 05 mit ihm; 01 hat «der Engel» an anderer Stelle "
                "(nach πρὸς αὐτήν). Unter den Ausgaben haben ihn Treg und RP.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 032 ohni Zuesatz, 02, 04 und 05 mit; Treg und RP händ en.",
                    "Nach de CNTR-Transkriptione läsed 03 und 032 ohni Zuesatz, 02, 04 und 05 mit; 01 hät «de Ängel» a ere andere Stell "
                    "(nach πρὸς αὐτήν). Treg und RP händ en.")]},
    "LUK-004-005-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032 und 05 ohne Zusatz, 02 mit ihm; RP hat ihn. Nach den "
                "CNTR-Transkriptionen haben aber 032 «auf einen Berg» (εἰς ὄρος) und 05 «auf einen sehr hohen Berg» (εἰς ὄρος ὑψηλὸν λίαν), "
                "und ein Korrektor von 01 ergänzt «auf einen hohen Berg»; «der Teufel» steht unter den erfassten Handschriften nur in 02.",
                "Nach den CNTR-Transkriptionen lesen 01 (Erstschrift) und 03 ohne Zusatz, 02 mit ihm; RP hat ihn. 032 hat «auf einen Berg» "
                "(εἰς ὄρος), 05 «auf einen sehr hohen Berg» (εἰς ὄρος ὑψηλὸν λίαν), und ein Korrektor von 01 ergänzt «auf einen hohen Berg»; "
                "«der Teufel» steht unter den erfassten Handschriften nur in 02.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032 und 05 ohni Zuesatz, 02 mit; nach de CNTR-Transkriptione händ aber 032 "
                    "und 05 «uf en Bärg» (05 «uf en sehr hoche Bärg»), und en Korrektor vo 01 ergänzt «uf en hoche Bärg».",
                    "Nach de CNTR-Transkriptione läsed 01 (Erschtschrift) und 03 ohni Zuesatz, 02 mit; 032 hät «uf en Bärg», 05 «uf en sehr "
                    "hoche Bärg», und en Korrektor vo 01 ergänzt «uf en hoche Bärg».")]},
    "LUK-008-045-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 05 und 𝔓75 (beschädigt) ohne Zusatz, 02, 04 und 032 mit ihm.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 𝔓75 (beschädigt) ohne Zusatz, 02, 04 und 032 mit ihm; 05 hat ihn in eigener "
                "Form (καὶ λέγεις τίς μου ἥψατο).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 05 und 𝔓75 ohni Zuesatz, 02, 04 und 032 mit.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 𝔓75 ohni Zuesatz, 02, 04 und 032 mit; 05 hät en in eigeter Form (καὶ "
                    "λέγεις τίς μου ἥψατο).")]},
    "LUK-008-054-01": {
        "DE": [(" Die automatische Zuordnung führt 02 und 032 wegen der Wortfolge fälschlich bei R1.", "")]},
    "LUK-009-010-01": {
        "DE": [(" Die automatische Zuordnung führt 01 und 05 als «andere Form».", "")]},
    "LUK-010-015-01": {
        "DE": [(" Die automatische Zuordnung führt 04 bei der Frage; nach dem erfassten Wortlaut (η εως ουρανου υψωθεισα) hat 04 die Aussage.",
                "")]},
    "LUK-014-017-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 𝔓45 (beschädigt) ohne «alles», 02 und 032 mit; 01 und 𝔓75 lesen εἰσιν «sind» "
                "ohne «alles», ein Korrektor in 01 ergänzt πάντα. 05 führt die Zuordnung ohne «alles»; nach dem erfassten Wortlaut (ηδη "
                "παντα ετοιμα εστιν) hat 05 «alles» an anderer Stelle.",
                "Nach den CNTR-Transkriptionen lesen 03 und 𝔓45 (beschädigt) ohne «alles», 02 und 032 mit; 01 und 𝔓75 lesen εἰσιν «sind» "
                "ohne «alles», ein Korrektor in 01 ergänzt πάντα. 05 hat «alles» an anderer Stelle (ηδη παντα ετοιμα εστιν).")]},
    "LUK-015-022-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 𝔓75 mit Ταχύ, 02 und 032 ohne. 05 führt die Zuordnung ebenfalls ohne; "
                "nach dem erfassten Wortlaut hat 05 aber ταχέως «schnell» (andere Wortform).",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 𝔓75 mit Ταχύ, 02 und 032 ohne; 05 hat ταχέως «schnell» (andere Wortform).")]},
    "LUK-017-035-04": {
        "DE": [(" Die automatische Zuordnung zu 17,35 erfasst ihn nicht, weil er als eigener Vers geführt wird.", "")]},
    "LUK-023-016-01": {
        "DE": [("Nach den CNTR-Transkriptionen steht der Vers in 01 (Erstschrift ἵνα, korrigiert ἕνα), 032 und 05 (in anderer Wortfolge); in "
                "02, 03 und 𝔓75 fehlt er, 04 ist hier nicht erhalten. Die automatische Zuordnung erfasst den eigenen Vers 23,17 nicht und "
                "führt alle Zeugen bei R1.",
                "Nach den CNTR-Transkriptionen steht der Vers in 01 (Erstschrift ἵνα, korrigiert ἕνα), 032 und 05 (in anderer Wortfolge); in "
                "02, 03, 029 und 𝔓75 fehlt er, 04 ist hier nicht erhalten.")],
        "GSW-ZH": [("Nach de CNTR-Transkriptione staat de Vers in 01, 032 und 05 (in andrer Wortfolg); in 02, 03 und 𝔓75 fehlt er. D "
                    "automatisch Zueornig erfasst de eiget Vers nöd.",
                    "Nach de CNTR-Transkriptione staat de Vers in 01, 032 und 05 (in andrer Wortfolg); in 02, 03, 029 und 𝔓75 fehlt er.")]},
    "MAT-002-017-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04 und 032 διά, 05 ὑπό. Nach der CNTR-Transkription hat 05 aber ὑπὸ κυρίου "
                "διά («vom Herrn durch»), also beides; die Zuordnung von 05 ist deshalb unsicher.",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 04 und 032 διά; 05 hat ὑπὸ κυρίου διά («vom Herrn durch»), also beides.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04 und 032 διά, 05 ὑπό. Nach de CNTR-Transkription hät 05 aber ὑπὸ κυρίου "
                    "διά («vom Herr dur»), also beides; d Zueornig vo 05 isch drum unsicher.",
                    "Nach de CNTR-Transkriptione läsed 01, 03, 04 und 032 διά; 05 hät ὑπὸ κυρίου διά («vom Herr dur»), also beides.")]},
    "MAT-003-006-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 04 mit ποταμῷ, 05 und 032 ohne. Bei 01 ist die Erstschrift nicht eindeutig "
                "zugeordnet: Nach dem erfassten Wortlaut steht ποταμῷ dort, es fehlt aber ὑπʼ αὐτοῦ («von ihm»); die Korrektur liest wie der "
                "SBLGNT.",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 04 und 032 (dort verschrieben παταμω) mit ποταμῷ, 05 ohne. In der Erstschrift "
                "von 01 fehlt ὑπʼ αὐτοῦ («von ihm»); die Korrektur ergänzt es.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 04 mit ποταμῷ, 05 und 032 ohni. Bi 01 isch d Erschtschrift nöd eidüütig "
                    "zueornet: Nach em erfasste Wortluut staat ποταμῷ, aber ὑπʼ αὐτοῦ («vo ihm») fehlt; d Korrektur list wie de SBLGNT.",
                    "Nach de CNTR-Transkriptione läsed 01, 03, 04 und 032 (dört verschribe παταμω) mit ποταμῷ, 05 ohni. I de Erschtschrift "
                    "vo 01 fehlt ὑπʼ αὐτοῦ («vo ihm»); d Korrektur ergänzt s.")]},
    "MAT-005-011-01": {
        "DE": [("Laut der automatischen Zuordnung (WREAD-CNTR-MAT-005-001-048) lesen 01 und 03 ohne Zusatz, 04 und 032 mit ῥῆμα. 05 hat die "
                "Zuordnung keiner der beiden Lesarten zugewiesen; der dort erfasste Wortlaut weicht in der Wortfolge ab.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne Zusatz, 04 und 032 mit ῥῆμα; 05 ebenfalls ohne, in anderer Wortfolge "
                "(καθʼ ὑμῶν πᾶν πονηρόν).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 ohni Zuesatz, 04 und 032 mit ῥῆμα; 05 hät si keinere Läsart zueteilt.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ohni Zuesatz, 04 und 032 mit ῥῆμα; 05 au ohni, in anderer Wortfolg (καθʼ "
                    "ὑμῶν πᾶν πονηρόν).")]},
    "MAT-005-044-02": {
        "DE": [("Laut der automatischen Zuordnung (WREAD-CNTR-MAT-005-001-048) lesen 01, 03 und 05 ohne Zusatz, 032 mit ihm. 04 ist an "
                "dieser Stelle nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne Zusatz, 032 mit ihm; 05 hat ihn ohne ὑμᾶς. 04 ist an dieser Stelle nicht "
                "erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 05 ohni Zuesatz, 032 mit. 04 isch a dere Stell nöd erhalte.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ohni Zuesatz, 032 mit; 05 hät en ohni ὑμᾶς. 04 isch a dere Stell nöd "
                    "erhalte.")]},
    "MAT-005-048-02": {
        "DE": [("Laut der automatischen Zuordnung (WREAD-CNTR-MAT-005-001-048) lesen 01, 03, 05 und 032 ὁ οὐράνιος. 04 ist an dieser Stelle "
                "nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ὁ οὐράνιος, 05 ἐν οὐρανοῖς; 032 schreibt ο ουρανοισ, keine der beiden Formen. "
                "04 ist an dieser Stelle nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 05 und 032 ὁ οὐράνιος. 04 isch a dere Stell nöd erhalte.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ὁ οὐράνιος, 05 ἐν οὐρανοῖς; 032 schriibt ο ουρανοισ, keini vo de beide "
                    "Forme. 04 isch a dere Stell nöd erhalte.")]},
    "MAT-006-001-02": {
        "DE": [("; die automatische Zuordnung führt sie als «liest anders»", "")]},
    "MAT-007-014-01": {
        "DE": [("Laut der automatischen Zuordnung (WREAD-CNTR-MAT-…) liest Sinaiticus in der Erstschrift ὅτι, eine Korrektur τί; Vaticanus "
                "ὅτι δέ. Eine Korrektur im Vaticanus hat nach dem erfassten Wortlaut τι δε; die automatische Zuordnung rechnet sie zu ὅτι "
                "δέ, was unsicher ist. Washingtonianus und Ephraemi lesen τί.",
                "Nach den CNTR-Transkriptionen liest Sinaiticus in der Erstschrift ὅτι, eine Korrektur τί; Vaticanus ὅτι δέ, eine Korrektur "
                "τί δέ. Washingtonianus und Ephraemi lesen τί.")],
        "GSW-ZH": [("Nach de automatische Zueornig list de Sinaiticus i de Erschtschrift ὅτι, e Korrektur τί; de Vaticanus ὅτι δέ. E "
                    "Korrektur im Vaticanus hät nach em erfasste Wortluut τι δε; d automatisch Zueornig rächnet si zu ὅτι δέ, was unsicher "
                    "isch. De Washingtonianus und de Ephraemi läsed τί.",
                    "Nach de CNTR-Transkriptione list de Sinaiticus i de Erschtschrift ὅτι, e Korrektur τί; de Vaticanus ὅτι δέ, e Korrektur "
                    "τί δέ. De Washingtonianus und de Ephraemi läsed τί.")]},
    "MAT-008-018-01": {
        "DE": [("Laut der automatischen Zuordnung liest 04 πολλοὺς ὄχλους, 03 und 032 ὄχλον; 01 hat einen anderen Wortlaut, den die "
                "Zuordnung keiner der beiden Lesarten zuweist.",
                "Nach den CNTR-Transkriptionen liest 04 πολλοὺς ὄχλους, 01 ὄχλους (ohne πολλούς), 03 ὄχλον, 032 ὄχλον πολύν.")],
        "GSW-ZH": [("Nach de automatische Zueornig list 04 πολλοὺς ὄχλους, 03 und 032 ὄχλον; 01 hät en andere Wortluut.",
                    "Nach de CNTR-Transkriptione list 04 πολλοὺς ὄχλους, 01 ὄχλους (ohni πολλούς), 03 ὄχλον, 032 ὄχλον πολύν.")]},
    "MAT-009-001-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 04 ohne den Namen; 032 hat einen anderen Wortlaut, 05 hat hier eine Lücke.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 032 ohne den Namen, 04 mit ὁ Ἰησοῦς (nach τὸ πλοῖον); 05 hat hier eine Lücke.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 04 ohni Name; 032 hät en andere Wortluut, 05 hät da e Lugge.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 032 ohni Name, 04 mit ὁ Ἰησοῦς (nach τὸ πλοῖον); 05 hät da e Lugge.")]},
    "MAT-011-016-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04, 032 und 05 die Form des SBLGNT; die andere führt sie nur für KJTR, RP "
                "und Stephanus. Nach der CNTR-Transkription hat 032 allerdings καὶ προσφωνουσιν τοις ετεροις αυτων, also Teile beider Formen.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 die Form des SBLGNT (05 mit ἐν τῇ ἀγορᾷ); die andere haben KJTR, RP und "
                "Stephanus. 032 (ἐν ἀγοραῖς καὶ προσφωνοῦσιν τοῖς ἑτέροις αὐτῶν) und 04 (ἐν ἀγοραῖς ἃ προσφωνοῦσιν τοῖς ἑτέροις αὐτῶν) haben "
                "Teile beider Formen.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04, 032 und 05 d Form vom SBLGNT; 032 hät nach de CNTR-Transkription aber "
                    "Teil vo beidne Forme.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 d Form vom SBLGNT (05 mit ἐν τῇ ἀγορᾷ); 04 und 032 händ Teil vo beidne "
                    "Forme.")]},
    "MAT-012-004-01": {
        "DE": [("Laut der automatischen Zuordnung liest 03 ἔφαγον ὃ, 05 und 032 ἔφαγεν ὃ, 04 ἔφαγεν οὕς. Für 01 ist die Zuordnung unklar; "
                "der erfasste Wortlaut lautet εφαγο¯ ουσ, also ἔφαγον mit οὕς.",
                "Nach den CNTR-Transkriptionen liest 03 ἔφαγον ὃ, 05 und 032 ἔφαγεν ὃ, 04 ἔφαγεν οὕς, 01 ἔφαγον οὕς.")],
        "GSW-ZH": [("Nach de automatische Zueornig liist 03 ἔφαγον ὃ, 05 und 032 ἔφαγεν ὃ, 04 ἔφαγεν οὕς. Bi 01 isch d Zueornig unklar; de "
                    "erfasst Wortluut isch εφαγο¯ ουσ.",
                    "Nach de CNTR-Transkriptione liist 03 ἔφαγον ὃ, 05 und 032 ἔφαγεν ὃ, 04 ἔφαγεν οὕς, 01 ἔφαγον οὕς.")]},
    "MAT-012-022-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 05 und 032 κωφόν allein, 04 mit Zusatz. Nach dem erfassten Wortlaut hat 032 "
                "allerdings κωφὸν καὶ τυφλόν (in umgekehrter Reihenfolge), was die Zuordnung dennoch R1 zuweist.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 κωφόν allein, 04 mit Zusatz; 032 hat beides in umgekehrter Reihenfolge "
                "(κωφὸν καὶ τυφλόν).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 05 und 032 κωφόν elei, 04 mit Zuesatz. Nach em erfasste Wortluut hät 032 "
                    "aber κωφὸν καὶ τυφλόν (umgekehrti Reihefolg), wo d Zueornig glich R1 zuewiist.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 κωφόν elei, 04 mit Zuesatz; 032 hät beides i de umgekehrte Reihefolg "
                    "(κωφὸν καὶ τυφλόν).")]},
    "MAT-012-047-01": {
        "DE": [("Laut der automatischen Zuordnung fehlt der Vers in 01 (Erstschrift); 04, 05 und 032 haben ihn (05 nach dem erfassten "
                "Wortlaut mit εἱστήκεισαν ἔξω und ohne σοι). Für 03 meldet die Zuordnung die Stelle als nicht erhalten (lacuna); ob das eine "
                "Auslassung des Verses wiedergibt oder auf die Zuordnung zurückgeht, ist hier nicht geprüft.",
                "Nach den CNTR-Transkriptionen fehlt der Vers in 01 (Erstschrift) und 03; 04, 05 und 032 haben ihn (05 mit εἱστήκεισαν ἔξω). "
                "Eine Korrektur in 01 ergänzt ihn in eigener Form («einer seiner Jünger»).")],
        "GSW-ZH": [("Nach de automatische Zueornig fehlt de Vers i 01 (Erschtschrift); 04, 05 und 032 händ en. Für 03 meldet d Zueornig d "
                    "Stell als nöd erhalte (lacuna); öb das e Uslassig vom Vers widergit oder vo de Zueornig chunnt, isch da nöd prüeft.",
                    "Nach de CNTR-Transkriptione fehlt de Vers i 01 (Erschtschrift) und 03; 04, 05 und 032 händ en. E Korrektur in 01 "
                    "ergänzt en in eigeter Form («eine vo sine Jünger»).")]},
    "MAT-013-028-01": {
        "DE": [("Laut der automatischen Zuordnung liest 03 ohne δοῦλοι, 04 wie der SBLGNT, 01 wie NA28, 032 wie RP; 05 hat die Zuordnung "
                "keiner Lesart zugewiesen.",
                "Nach den CNTR-Transkriptionen liest 03 ohne δοῦλοι, 04 wie der SBLGNT, 01 wie NA28, 032 wie RP; 05 hat λέγουσιν αὐτῷ οἱ "
                "δοῦλοι.")],
        "GSW-ZH": [("Nach de automatische Zueornig list 03 ohni δοῦλοι, 04 wie de SBLGNT, 01 wie NA28, 032 wie RP; 05 hät si keinere Läsart "
                    "zuegordnet.",
                    "Nach de CNTR-Transkriptione list 03 ohni δοῦλοι, 04 wie de SBLGNT, 01 wie NA28, 032 wie RP; 05 hät λέγουσιν αὐτῷ οἱ "
                    "δοῦλοι.")]},
    "MAT-013-055-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 03, 04 und die Korrektur von 01 Ἰωσήφ, 032 Ἰωσῆς. Die Erstschrift von 01 und 05 hat "
                "die Zuordnung keiner Lesart zugewiesen; nach den CNTR-Transkriptionen steht dort Ἰωάννης (Johannes).",
                "Nach den CNTR-Transkriptionen lesen 03, 04 und die Korrektur von 01 Ἰωσήφ, 032 Ἰωσῆς; in der Erstschrift von 01 und in 05 "
                "steht Ἰωάννης (Johannes).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03, 04 und d Korrektur vo 01 Ἰωσήφ, 032 Ἰωσῆς. D Erschtschrift vo 01 und 05 sind "
                    "keinere Läsart zuegordnet; nach de CNTR-Transkriptione staat dört Ἰωάννης (Johannes).",
                    "Nach de CNTR-Transkriptione läsed 03, 04 und d Korrektur vo 01 Ἰωσήφ, 032 Ἰωσῆς; i de Erschtschrift vo 01 und in 05 "
                    "staat Ἰωάννης (Johannes).")]},
    "MAT-014-029-02": {
        "DE": [(", und ist von der Zuordnung bei R2 geführt", "")],
        "GSW-ZH": [(" und isch bi R2 gfüert", "")]},
    "MAT-015-006-04": {
        "DE": [(" und sind keiner Lesart zugeordnet", "")],
        "GSW-ZH": [(" und sind keiner Läsart zueordnet", "")]},
    "MAT-015-014-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 05 R2, 01, 04 und 032 R3; den Wortlaut von R1 hat keine der erfassten "
                "Handschriften genau so.",
                "Nach den CNTR-Transkriptionen lesen 03 und 05 R2, 04 und 032 R3, ebenso 01, aber ohne τυφλῶν; den Wortlaut von R1 hat keine "
                "der erfassten Handschriften genau so.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 05 R2, 01, 04 und 032 R3; de Wortluut vo R1 hät keini vo de erfasste "
                    "Handschrifte gnau eso.",
                    "Nach de CNTR-Transkriptione läsed 03 und 05 R2, 04 und 032 R3, au 01, aber ohni τυφλῶν; de Wortluut vo R1 hät keini vo "
                    "de erfasste Handschrifte gnau eso.")]},
    "MAT-015-022-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 05 ἔκραζεν (05 mit dem Zusatz ὀπίσω αὐτοῦ, «hinter ihm her»), 032 ἐκραύγασεν "
                "αὐτῷ; 01 (ἔκραξεν) und 04 (ἐκραύγασεν ohne αὐτῷ) sind keiner Lesart zugeordnet.",
                "Nach den CNTR-Transkriptionen lesen 03 und 05 ἔκραζεν (05 mit dem Zusatz ὀπίσω αὐτοῦ, «hinter ihm her»), 032 ἐκραύγασεν "
                "αὐτῷ, 01 ἔκραξεν und 04 ἐκραύγασεν ohne αὐτῷ.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 05 ἔκραζεν, 032 ἐκραύγασεν αὐτῷ; 01 und 04 sind keiner Läsart zueordnet.",
                    "Nach de CNTR-Transkriptione läsed 03 und 05 ἔκραζεν, 032 ἐκραύγασεν αὐτῷ, 01 ἔκραξεν und 04 ἐκραύγασεν ohni αὐτῷ.")]},
    "MAT-016-012-01": {
        "DE": [("Laut der automatischen Zuordnung liest 03 den Plural, 04 und 032 den Singular. 01 und 05 hat die Zuordnung keiner Lesart "
                "zugewiesen: Nach der CNTR-Transkription steht in 05 «vor dem Sauerteig» ohne Zusatz, in der korrigierten Fassung von 01 "
                "«vor dem Sauerteig der Pharisäer und Sadduzäer».",
                "Nach den CNTR-Transkriptionen liest 03 den Plural, 04 und 032 den Singular. In 05 steht «vor dem Sauerteig» ohne Zusatz, in "
                "der korrigierten Fassung von 01 «vor dem Sauerteig der Pharisäer und Sadduzäer».")]},
    "MAT-016-013-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032 und 04 ohne Fürwort; für 05 ergab sie keine eindeutige Zuordnung.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne Fürwort; 04, 05 und 032 haben με (04 und 032 nach λέγουσιν).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032 und 04 ohni Fürwort; bi 05 isch d Zueornig nöd eidüütig.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 ohni Fürwort; 04, 05 und 032 händ με (04 und 032 nach λέγουσιν).")]},
    "MAT-017-020-04": {
        "DE": [("Die automatische Zuordnung ordnet alle Zeugen dem kurzen Text zu, auch die Ausgabe RP, die den Vers laut SBLGNT-Apparat "
                "hat; sie vergleicht nur den Wortlaut bis zum Ende von [[MAT.17.20]] und sieht den zusätzlichen Vers nicht. Es gilt der "
                "Apparat. Nach den CNTR-Transkriptionen steht der Vers in 04, 05 und 032 sowie in den Ausgaben RP, KJTR und Stephanus; in 01 "
                "und 03 sowie bei WH und SR fehlt er.",
                "Nach den CNTR-Transkriptionen steht der Vers in 04, 05 und 032 sowie in den Ausgaben RP, KJTR und Stephanus; in 01 und 03 "
                "sowie bei WH und SR fehlt er.")],
        "GSW-ZH": [("D automatisch Zueornig ordnet alli Züüge em churze Text zue, au de RP, wo de Vers nach em Apparat hät; si vergliicht nu "
                    "bis as Änd vo [[MAT.17.20]]. Es gilt de Apparat. Nach de CNTR-Transkriptione staat de Vers i 04, 05 und 032, nöd aber i "
                    "01 und 03.",
                    "Nach de CNTR-Transkriptione staat de Vers i 04, 05 und 032 und i de Usgabe RP, KJTR und Stephanus; in 01 und 03 fehlt "
                    "er.")]},
    "MAT-018-010-01": {
        "DE": [("Die automatische Zuordnung ordnet alle erfassten Handschriften und auch RP dem kurzen Text zu; das widerspricht dem "
                "Apparat, der RP für den Zusatz nennt. Sie vergleicht nur den Wortlaut bis zum Ende von [[MAT.18.10]] und kann einen "
                "zusätzlichen Vers nicht sehen. Über die Handschriften lässt sich hier aus den Daten nichts sagen; es gilt die Angabe des "
                "Apparats.",
                "Nach den CNTR-Transkriptionen steht der Vers in 05 und 032 sowie in den Ausgaben RP, KJTR und Stephanus; in 01 und 03 sowie "
                "bei WH und SR fehlt er. 04 ist hier nicht erhalten.")],
        "GSW-ZH": [("D automatisch Zueornig ordnet alli Handschrifte und au RP em churze Text zue; das widerspricht em Apparat. Si "
                    "vergliicht nu bis as Änd vo [[MAT.18.10]] und gseht de zuesätzlich Vers nöd. Über d Handschrifte laat sich us de Date "
                    "nüüt säge.",
                    "Nach de CNTR-Transkriptione staat de Vers i 05 und 032 und i de Usgabe RP, KJTR und Stephanus; in 01 und 03 fehlt er. "
                    "04 isch da nöd erhalte.")]},
    "MAT-021-044-01": {
        "DE": [("Laut der automatischen Zuordnung haben 01, 03, 032 und 04 den Vers (01 in der Erstschrift ohne einleitendes καί). Für 05 "
                "und 𝔓45 führt die Zuordnung «nicht erhalten», weil die Transkription für diesen Vers keinen Text enthält; ob der Vers in 05 "
                "fehlt oder die Stelle nicht erhalten ist, lässt sich daraus nicht entscheiden.",
                "Nach den CNTR-Transkriptionen haben 01, 03, 04 und 032 den Vers; in 05 fehlt er (auf [[MAT.21.43]] folgt [[MAT.21.45]]). "
                "𝔓45 ist hier nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig händ 01, 03, 032 und 04 de Vers. Für 05 und 𝔓45 füert d Zueornig «nöd erhalte», wil d "
                    "Transkription für dä Vers kei Text hät; öb de Vers i 05 fehlt oder d Stell nöd erhalte isch, cha mer drus nöd "
                    "entscheide.",
                    "Nach de CNTR-Transkriptione händ 01, 03, 04 und 032 de Vers; in 05 fehlt er (uf [[MAT.21.43]] folgt [[MAT.21.45]]). 𝔓45 "
                    "isch da nöd erhalte.")]},
    "MAT-022-007-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 05 die kürzere Lesart, 032 und 04 die längere.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 die kürzere Lesart, 04 und 032 die längere; 05 hat den Zusatz in anderer "
                "Wortfolge (ἐκεῖνος ὁ βασιλεὺς ἀκούσας).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 05 di chürzer Läsart, 032 und 04 di länger.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 di chürzer Läsart, 04 und 032 di länger; 05 hät de Zuesatz in anderer "
                    "Wortfolg (ἐκεῖνος ὁ βασιλεὺς ἀκούσας).")]},
    "MAT-022-013-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 05 die kürzere Lesart, 032 und 04 die längere.",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 die kürzere Lesart, 04 und 032 die längere; 05 hat eine eigene Form (ἄρατε "
                "αὐτὸν ποδῶν καὶ χειρῶν καὶ βάλετε αὐτόν).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 05 di chürzer Läsart, 032 und 04 di länger.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 di chürzer Läsart, 04 und 032 di länger; 05 hät en eigeti Form (ἄρατε αὐτὸν "
                    "ποδῶν καὶ χειρῶν καὶ βάλετε αὐτόν).")]},
    "MAT-023-003-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 05 die Lesart des SBLGNT, 032 die längere. Die Erstschrift von 01 hat die "
                "Zuordnung keiner Lesart zugewiesen (ihr erfasster Wortlaut hat nur ποιήσατε); eine Korrektur in 01 liest wie der SBLGNT.",
                "Nach den CNTR-Transkriptionen lesen 03 und eine Korrektur in 01 wie der SBLGNT, 032 die längere Lesart; die Erstschrift von "
                "01 hat nur ποιήσατε, 05 ποιεῖτε καὶ τηρεῖτε.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 05 wie de SBLGNT, 032 di länger Läsart. D Erschtschrift vo 01 isch keiner "
                    "Läsart zueteilt; e Korrektur in 01 list wie de SBLGNT.",
                    "Nach de CNTR-Transkriptione läsed 03 und e Korrektur in 01 wie de SBLGNT, 032 di länger Läsart; d Erschtschrift vo 01 "
                    "hät nu ποιήσατε, 05 ποιεῖτε καὶ τηρεῖτε.")]},
    "MAT-023-008-01": {
        "DE": [("Laut der automatischen Zuordnung liest 03 διδάσκαλος (04 ist hier nicht erhalten). 01, 032 und 05 hat die Zuordnung einer "
                "anderen Lesart zugewiesen; ihr erfasster Wortlaut hat καθηγητής ohne ὁ χριστός.",
                "Nach den CNTR-Transkriptionen liest 03 διδάσκαλος; 01, 05 und 032 haben καθηγητής ohne ὁ χριστός. 04 ist hier nicht "
                "erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig list 03 διδάσκαλος. 01, 032 und 05 sind ere andere Läsart zueteilt; ire erfasst Wortluut "
                    "hät καθηγητής ohni ὁ χριστός.",
                    "Nach de CNTR-Transkriptione list 03 διδάσκαλος; 01, 05 und 032 händ καθηγητής ohni ὁ χριστός.")]},
    "MAT-023-009-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032 und 05 οὐράνιος (04 ist hier nicht erhalten).",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 οὐράνιος, 05 und 032 ἐν οὐρανοῖς (04 ist hier nicht erhalten).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032 und 05 οὐράνιος.",
                    "Nach de CNTR-Transkriptione läsed 01 und 03 οὐράνιος, 05 und 032 ἐν οὐρανοῖς.")]},
    "MAT-023-012-01": {
        "DE": [("Die automatische Zuordnung hat nur den Wortlaut am Ende von [[MAT.23.12]] bzw. [[MAT.23.13]] verglichen und 01, 03, 032 und "
                "05 der Lesart ohne Zusatz zugeordnet (04 ist hier nicht erhalten); ob in ihnen der zusätzliche Vers steht, lässt sich "
                "daraus nicht ablesen. Sie ordnet auch die Ausgaben RP und KJTR der Lesart ohne Zusatz zu; nach dem Apparat hat RP den Vers. "
                "Es gilt der Apparat; die Zuordnung ist an dieser Stelle unzuverlässig.",
                "Nach den CNTR-Transkriptionen steht der zusätzliche Weheruf in 032, dort wie bei RP und Stephanus vor [[MAT.23.13]]; in 01, "
                "03 und 05 sowie bei WH und SR fehlt er. 04 ist hier nicht erhalten.")],
        "GSW-ZH": [("D automatisch Zueornig hät nu de Wortluut am Änd vo [[MAT.23.12]] bzw. [[MAT.23.13]] vergliche und 01, 03, 032 und 05 "
                    "de Läsart ohni Zuesatz zueteilt; öb bi ine de zuesätzlich Vers staat, cha mer drus nöd abläse. Si teilt au d Usgabe RP "
                    "und KJTR ohni Zuesatz ii; nach em Apparat hät RP de Vers. Es gilt de Apparat.",
                    "Nach de CNTR-Transkriptione staat de zuesätzlich Weheruef in 032, dört wie bi RP und Stephanus vor [[MAT.23.13]]; in "
                    "01, 03 und 05 fehlt er. 04 isch da nöd erhalte.")]},
    "MAT-023-013-02": {
        "DE": [("Die automatische Zuordnung hat nur den Wortlaut am Ende von [[MAT.23.12]] bzw. [[MAT.23.13]] verglichen und 01, 03, 032 und "
                "05 der Lesart ohne Zusatz zugeordnet (04 ist hier nicht erhalten); ob in ihnen der zusätzliche Vers steht, lässt sich "
                "daraus nicht ablesen. Sie ordnet auch die Ausgaben RP und KJTR der Lesart ohne Zusatz zu; nach dem Apparat hat RP den Vers. "
                "Es gilt der Apparat; die Zuordnung ist an dieser Stelle unzuverlässig.",
                "Nach den CNTR-Transkriptionen steht der zusätzliche Weheruf in 032, dort aber wie bei RP und Stephanus vor [[MAT.23.13]]; "
                "nach [[MAT.23.13]] hat ihn die Ausgabe KJTR. In 01, 03 und 05 sowie bei WH und SR fehlt er. 04 ist hier nicht erhalten.")],
        "GSW-ZH": [("D automatisch Zueornig hät nu de Wortluut am Änd vo [[MAT.23.12]] bzw. [[MAT.23.13]] vergliche und 01, 03, 032 und 05 "
                    "de Läsart ohni Zuesatz zueteilt; öb bi ine de zuesätzlich Vers staat, cha mer drus nöd abläse. Si teilt au d Usgabe RP "
                    "und KJTR ohni Zuesatz ii; nach em Apparat hät RP de Vers. Es gilt de Apparat.",
                    "Nach de CNTR-Transkriptione staat de zuesätzlich Weheruef in 032, dört aber wie bi RP und Stephanus vor [[MAT.23.13]]; "
                    "nach [[MAT.23.13]] hät en d Usgab KJTR. In 01, 03 und 05 fehlt er. 04 isch da nöd erhalte.")]},
    "MAT-023-025-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032 und 05 ἀκρασίας, 04 ἀδικίας.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ἀκρασίας, 04 ἀδικίας; 032 hat beides (ἀκρασίας ἀδικείας).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032 und 05 ἀκρασίας, 04 ἀδικίας.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ἀκρασίας, 04 ἀδικίας; 032 hät beides (ἀκρασίας ἀδικείας).")]},
    "MAT-024-024-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 032 πλανῆσαι; 01 und 05 hat die Zuordnung keiner der beiden Lesarten "
                "zugewiesen; 04 ist hier nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 03 und 032 πλανῆσαι, 01 und 05 πλανηθῆναι; 04 ist hier nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 032 πλανῆσαι; 01 und 05 hät si keinere Läsart zuegwise; 04 isch da nöd "
                    "erhalte.",
                    "Nach de CNTR-Transkriptione läsed 03 und 032 πλανῆσαι, 01 und 05 πλανηθῆναι; 04 isch da nöd erhalte.")]},
    "MAT-025-006-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04 und 05 (auch die Korrektur in 05) ohne ἔρχεται, 032 mit ihm; 02 hat die "
                "Zuordnung keiner der beiden Lesarten zugewiesen.",
                "Nach den CNTR-Transkriptionen lesen 01, 03, 04 und 05 (auch die Korrektur in 05) ohne ἔρχεται, 032 mit ihm; 02 setzt erst "
                "nach dieser Stelle ein.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04 und 05 ohni ἔρχεται, 032 mit; 02 hät si keinere Läsart zuegwise.",
                    "Nach de CNTR-Transkriptione läsed 01, 03, 04 und 05 ohni ἔρχεται, 032 mit; 02 faat erscht nach dere Stell aa.")]},
    "MAT-026-003-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 03, 05, 032 und 𝔓45 ohne den Zusatz; keine der zugeordneten Handschriften "
                "hat ihn. 04 ist hier nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 01, 02, 03, 05 und 𝔓45 ohne den Zusatz; 032 hat stattdessen «und die Pharisäer» (καὶ οἱ "
                "φαρισαῖοι). 04 ist hier nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 03, 05, 032 und 𝔓45 ohni Zuesatz; keini vo de zueordnete Handschrifte hät "
                    "en. 04 isch da nöd erhalte.",
                    "Nach de CNTR-Transkriptione läsed 01, 02, 03, 05 und 𝔓45 ohni Zuesatz; 032 hät statt desse «und d Pharisäer» (καὶ οἱ "
                    "φαρισαῖοι). 04 isch da nöd erhalte.")]},
    "MAT-026-042-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 03, 04, 05 und 032 ohne den Zusatz. 𝔓45 ist hier nicht erhalten.",
                "Nach den CNTR-Transkriptionen lesen 01, 02, 03, 04, 032 und 𝔓37 ohne den Zusatz, 05 mit τὸ ποτήριον (vor τοῦτο). 𝔓45 ist "
                "hier nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 03, 04, 05 und 032 ohni Zuesatz. 𝔓45 isch da nöd erhalte.",
                    "Nach de CNTR-Transkriptione läsed 01, 02, 03, 04, 032 und 𝔓37 ohni Zuesatz, 05 mit τὸ ποτήριον (vor τοῦτο). 𝔓45 isch da "
                    "nöd erhalte.")]},
    "MAT-026-061-01": {
        "DE": [("Laut der automatischen Zuordnung liest 03 ohne αὐτόν, 02, 05 und 032 lesen οἰκοδομῆσαι αὐτόν. 01 und 04 führt sie beim "
                "kurzen Text, obwohl der erfasste Wortlaut αὐτὸν vor οἰκοδομῆσαι hat; die beiden haben das Fürwort also an anderer Stelle, "
                "ihre Zuordnung ist hier unsicher. 𝔓45 ist hier nicht erhalten.",
                "Nach den CNTR-Transkriptionen liest 03 ohne αὐτόν; 02, 05 und 032 lesen οἰκοδομῆσαι αὐτόν, 01 und 04 haben αὐτόν vor "
                "οἰκοδομῆσαι. 𝔓45 ist hier nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig liist 03 ohni αὐτόν, 02, 05 und 032 läsed οἰκοδομῆσαι αὐτόν. 01 und 04 füert si bim "
                    "churze Text, obwohl de erfasst Wortlaut αὐτὸν vor οἰκοδομῆσαι hät; die zwei händ s Fürwort also a ere andere Stell, iri "
                    "Zueornig isch da unsicher. 𝔓45 isch da nöd erhalte.",
                    "Nach de CNTR-Transkriptione liist 03 ohni αὐτόν; 02, 05 und 032 läsed οἰκοδομῆσαι αὐτόν, 01 und 04 händ αὐτόν vor "
                    "οἰκοδομῆσαι. 𝔓45 isch da nöd erhalte.")]},
    "MAT-027-024-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 032 τοῦ δικαίου, 02, 03 und 05 nicht; 04 hat hier eine Lücke.",
                "Nach den CNTR-Transkriptionen lesen 01, 032 und 02 τοῦ δικαίου (02 nach τούτου), 03 und 05 nicht; 04 hat hier eine Lücke.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 032 τοῦ δικαίου, 02, 03 und 05 nöd; 04 hät e Lücke.",
                    "Nach de CNTR-Transkriptione läsed 01, 032 und 02 τοῦ δικαίου (02 nach τούτου), 03 und 05 nöd; 04 hät e Lücke.")]},
    "MAT-027-041-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 02 und 03 ohne Zusatz; 01, 05 und 032 sind keiner Lesart zugeordnet. Nach den "
                "CNTR-Transkriptionen hat 01 «mit den Ältesten und Schriftgelehrten», 05 und 032 haben «mit den Schriftgelehrten und "
                "Pharisäern» (ohne die Ältesten). 04 hat hier eine Lücke.",
                "Nach den CNTR-Transkriptionen lesen 02 und 03 ohne Zusatz; 01 hat «mit den Ältesten und Schriftgelehrten», 05 und 032 haben "
                "«mit den Schriftgelehrten und Pharisäern» (ohne die Ältesten). 04 hat hier eine Lücke.")]},
    "MAT-027-049-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 04 den Zusatz, 02, 05 und 032 nicht. Die Zuordnung führt die Ausgabe WH "
                "bei R1; nach dem SBLGNT-Apparat steht der Zusatz in WH (in Doppelklammern). Es gilt der Apparat; die Abweichung kommt wohl "
                "daher, dass die Kollation den geklammerten Text nicht als Text der Ausgabe erfasst.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 04 den Zusatz, 02, 05 und 032 nicht. Unter den Ausgaben hat ihn WH (in "
                "Doppelklammern).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 04 de Zuesatz, 02, 05 und 032 nöd. D Zueornig füert d Usgab WH bi R1; "
                    "nach em Apparat staat de Zuesatz aber i WH (i Doppelklammere). Es gilt de Apparat.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 04 de Zuesatz, 02, 05 und 032 nöd. Vo de Usgabe hät en WH (i "
                    "Doppelklammere).")]},
    "MRK-004-024-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus, Vaticanus und Ephraemi ohne Zusatz, Alexandrinus mit Zusatz; "
                "Washingtonianus und Bezae sind keiner Lesart zugeordnet.",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus, Vaticanus und Ephraemi ohne Zusatz, Alexandrinus mit Zusatz; in "
                "Washingtonianus und Bezae fehlt der ganze Satzteil «und euch wird noch hinzugefügt werden».")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus, de Vaticanus und de Ephraemi ohni Zuesatz, de Alexandrinus mit; de "
                    "Washingtonianus und de Bezae sind keiner Läsart zueordnet.",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus, de Vaticanus und de Ephraemi ohni Zuesatz, de Alexandrinus mit; im "
                    "Washingtonianus und im Bezae fehlt de ganz Satzteil «und es wird öi no dezue gää».")]},
    "MRK-004-040-01": {
        "DE": [(" und ist keiner Lesart zugeordnet", "")],
        "GSW-ZH": [(" und isch keiner Läsart zueordnet", "")]},
    "MRK-005-001-01": {
        "DE": [(" und ist keiner Lesart zugeordnet", "")],
        "GSW-ZH": [(" und isch keiner Läsart zueordnet", "")]},
    "MRK-006-011-02": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus, Vaticanus, Ephraemi und Bezae ohne den Zusatz, Alexandrinus mit ihm; "
                "Washingtonianus ist keiner Lesart zugeordnet.",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus, Vaticanus, Ephraemi, Washingtonianus und Bezae ohne den Zusatz, "
                "Alexandrinus mit ihm.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus, de Vaticanus, de Ephraemi und de Bezae ohni Zuesatz, de Alexandrinus "
                    "mit; de Washingtonianus isch keiner Läsart zueordnet.",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus, de Vaticanus, de Ephraemi, de Washingtonianus und de Bezae ohni "
                    "Zuesatz, de Alexandrinus mit.")]},
    "MRK-006-014-01": {
        "DE": [(" und ist keiner Lesart zugeordnet", "")],
        "GSW-ZH": [(" und isch keiner Läsart zueordnet", "")]},
    "MRK-006-020-01": {
        "DE": [(" und ist keiner Lesart zugeordnet", ""),
               ("lesen Sinaiticus, Vaticanus und 𝔓45 (3. Jh.; dort teilweise beschädigt) «war ratlos»;", "lesen Sinaiticus und Vaticanus «war ratlos»;"),
               ("desselben Verbs wie R1 (ηπορειτο).", "desselben Verbs wie R1 (ηπορειτο); in 𝔓45 (3. Jh.) fehlen die entscheidenden Buchstaben.")],
        "GSW-ZH": [(" und isch keiner Läsart zueordnet", ""),
                   ("läsed de Sinaiticus, de Vaticanus und 𝔓45 (3. Jh.; dört zum Teil beschädiget) «isch ratlos gsii»;",
                    "läsed de Sinaiticus und de Vaticanus «isch ratlos gsii»;"),
                   ("vom gliiche Verb wie R1.", "vom gliiche Verb wie R1; in 𝔓45 (3. Jh.) fehled di entscheidende Buechstabe.")]},
    "MRK-006-022-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Alexandrinus und Ephraemi wie SBLGNT (R1); Sinaiticus, Vaticanus und Bezae lesen "
                "«seine Tochter Herodias» (R2); Washingtonianus hat αὐτῆς ohne Artikel und ist keiner Lesart zugeordnet. 𝔓45 wird nicht "
                "genannt, weil das entscheidende Wort dort als ergänzt markiert ist.",
                "Nach den CNTR-Transkriptionen lesen Alexandrinus und Ephraemi wie SBLGNT (R1); Sinaiticus, Vaticanus und Bezae lesen «seine "
                "Tochter Herodias» (R2); Washingtonianus hat αὐτῆς ohne Artikel. In 𝔓45 ist das entscheidende Wort ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Alexandrinus und de Ephraemi wie SBLGNT (R1); de Sinaiticus, de Vaticanus und de "
                    "Bezae läsed «sini Tochter Herodias» (R2); de Washingtonianus hät αὐτῆς ohni Artikel und isch keiner Läsart zueordnet. "
                    "𝔓45 wird nöd gnännt, wil s entscheidend Wort dört als ergänzt markiert isch.",
                    "Nach de CNTR-Transkriptione läsed de Alexandrinus und de Ephraemi wie SBLGNT (R1); de Sinaiticus, de Vaticanus und de "
                    "Bezae läsed «sini Tochter Herodias» (R2); de Washingtonianus hät αὐτῆς ohni Artikel. In 𝔓45 isch s entscheidend Wort "
                    "ergänzt.")]},
    "MRK-006-023-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus, Alexandrinus und Vaticanus ohne πολλά; Bezae und 𝔓45 (3. Jh.) haben es; "
                "Washingtonianus und Ephraemi sind keiner Lesart zugeordnet.",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus, Alexandrinus und Vaticanus ohne πολλά; Bezae und 𝔓45 (3. Jh.) haben es. Im "
                "Washingtonianus fehlt der Schwursatz bis auf «bis zur Hälfte des Königreichs»; in Ephraemi ist die Stelle nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus, de Alexandrinus und de Vaticanus ohni πολλά; de Bezae und 𝔓45 (3. "
                    "Jh.) händ s; de Washingtonianus und de Ephraemi sind keiner Läsart zueordnet.",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus, de Alexandrinus und de Vaticanus ohni πολλά; de Bezae und 𝔓45 (3. Jh.) "
                    "händ s. Im Washingtonianus fehlt de Satz bis uf «bis zur Hälfti vom Chönigriich»; im Ephraemi isch d Stell nöd erhalte.")]},
    "MRK-006-033-02": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus, Alexandrinus und Vaticanus ohne Zusatz; Bezae ist ebenfalls R1 "
                "zugeordnet, hat aber statt «kamen ihnen zuvor» «kamen dort zusammen» (συνῆλθον). Den vollen Zusatz hat keine der erfassten "
                "Handschriften, nur die Ausgaben RP, Stephanus und KJTR.",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus und Vaticanus ohne Zusatz; der Alexandrinus hat einen ähnlichen (καὶ "
                "συνέδραμον πρὸς αὐτόν, «und liefen zu ihm zusammen»). Bezae hat statt «kamen ihnen zuvor» «kamen dort zusammen» (συνῆλθον), "
                "im Washingtonianus fehlt auch «und kamen ihnen zuvor». Den Zusatz in diesem Wortlaut haben nur die Ausgaben RP, Stephanus "
                "und KJTR.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus, de Alexandrinus und de Vaticanus ohni Zuesatz; de Bezae isch au R1 "
                    "zueordnet, hät aber statt «vor ine aachoo» «dört zämecho». De ganz Zuesatz hät keini vo de erfasste Handschrifte, nu d "
                    "Usgabe RP, Stephanus und KJTR.",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus und de Vaticanus ohni Zuesatz; de Alexandrinus hät en ähnliche (καὶ "
                    "συνέδραμον πρὸς αὐτόν, «und sind zu ihm zämegloffe»). De Bezae hät statt «vor ine aachoo» «dört zämecho», im "
                    "Washingtonianus fehlt au «und sind vor ine aachoo». De Zuesatz i däm Wortluut händ nu d Usgabe RP, Stephanus und KJTR.")]},
    "MRK-007-019-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus, Alexandrinus, Vaticanus und Washingtonianus καθαρίζων; Bezae ist unklar. "
                "Weil sich die Lesarten nur in einem Buchstaben unterscheiden, ist die Zuordnung bei Handschriften unsicher.",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus, Alexandrinus, Vaticanus und Washingtonianus καθαρίζων, Bezae καθαρίζει "
                "(«reinigt»).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus, de Alexandrinus, de Vaticanus und de Washingtonianus καθαρίζων; de "
                    "Bezae isch unklar. Will sich d Läsarte nu i eim Buechstabe underscheided, isch d Zueornig unsicher.",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus, de Alexandrinus, de Vaticanus und de Washingtonianus καθαρίζων, de "
                    "Bezae καθαρίζει («macht rein»).")]},
    "MRK-009-043-04": {
        "DE": [("Die automatische Zuordnung vergleicht nur ein Fenster um die Stelle innerhalb des Verses; ein zusätzlicher Vers liegt "
                "ausserhalb und wird von ihr nicht erfasst. Über die Handschriften lässt sich hier aus den Daten nichts sagen.",
                "Nach den CNTR-Transkriptionen steht der zusätzliche Vers in Alexandrinus und Bezae; in Sinaiticus, Vaticanus, Ephraemi und "
                "Washingtonianus fehlt er.")],
        "GSW-ZH": [("D automatisch Zueornig vergliicht nu es Fänschter um d Stell im Vers; en zuesätzliche Vers liit dusse und wird nöd "
                    "erfasst. Über d Handschrifte cha me da us de Date nüüt säge.",
                    "Nach de CNTR-Transkriptione staat de zuesätzlich Vers im Alexandrinus und im Bezae; im Sinaiticus, im Vaticanus, im "
                    "Ephraemi und im Washingtonianus fehlt er.")]},
    "MRK-009-045-02": {
        "DE": [("Die automatische Zuordnung ordnet die Handschriften dem kurzen Text zu; sie vergleicht aber nur bis zum Versende, den "
                "zusätzlichen Vers kann sie nicht sehen. Über die Handschriften lässt sich hier aus den Daten nichts sagen.",
                "Nach den CNTR-Transkriptionen steht der Zusatz samt dem Vers in Alexandrinus und Bezae; in Sinaiticus, Vaticanus, Ephraemi "
                "und Washingtonianus fehlt beides.")],
        "GSW-ZH": [("D automatisch Zueornig ordnet d Handschrifte em churze Text zue; si vergliicht aber nu bis as Versänd, de zuesätzlich "
                    "Vers gseht si nöd.",
                    "Nach de CNTR-Transkriptione staat de Zuesatz mitsamt em Vers im Alexandrinus und im Bezae; im Sinaiticus, im Vaticanus, "
                    "im Ephraemi und im Washingtonianus fehlt beides.")]},
    "MRK-009-049-01": {
        "DE": [("Laut der automatischen Zuordnung haben Alexandrinus und Ephraemi den Zusatz, Sinaiticus, Vaticanus und Washingtonianus "
                "nicht. Bezae wird dem kurzen Text zugeordnet; im erfassten Wortlaut steht dort aber statt des Feuer-Satzes nur «denn jedes "
                "Opfer wird mit Salz gesalzen werden», die Zuordnung ist hier fraglich.",
                "Nach den CNTR-Transkriptionen haben Alexandrinus und Ephraemi den Zusatz, Sinaiticus, Vaticanus und Washingtonianus nicht. "
                "In Bezae steht statt des Feuer-Satzes nur «denn jedes Opfer wird mit Salz gesalzen werden».")],
        "GSW-ZH": [("Nach de automatische Zueornig händ de Alexandrinus und de Ephraemi de Zuesatz, de Sinaiticus, de Vaticanus und de "
                    "Washingtonianus nöd. Bim Bezae staat im erfasste Wortluut statt em Füür-Satz nu de Opfer-Satz; d Zueornig isch fraglich.",
                    "Nach de CNTR-Transkriptione händ de Alexandrinus und de Ephraemi de Zuesatz, de Sinaiticus, de Vaticanus und de "
                    "Washingtonianus nöd. Im Bezae staat statt em Füür-Satz nu de Opfer-Satz.")]},
    "MRK-011-003-03": {
        "DE": [("Laut der automatischen Zuordnung haben Sinaiticus, Vaticanus (mit anderer Wortfolge) und Bezae «wieder», Alexandrinus und "
                "Washingtonianus nicht. Ephraemi wird knapp der Lesart ohne «wieder» zugeordnet, obwohl der erfasste Wortlaut πάλιν "
                "(teilweise unsicher gelesen) enthält; die Zuordnung ist dort unsicher.",
                "Nach den CNTR-Transkriptionen haben Sinaiticus und Bezae «wieder», mit anderer Wortfolge auch Vaticanus und Ephraemi (dort "
                "ist πάλιν teilweise unsicher gelesen); Alexandrinus und Washingtonianus haben es nicht.")],
        "GSW-ZH": [("Nach de automatische Zueornig händ de Sinaiticus, de Vaticanus (mit andere Wortfolg) und de Bezae «wider», de "
                    "Alexandrinus und de Washingtonianus nöd. De Ephraemi wird knapp de Läsart ohni «wider» zueteilt, obwohl im erfasste "
                    "Wortluut πάλιν staat (zum Teil unsicher gläse); d Zueornig isch dört unsicher.",
                    "Nach de CNTR-Transkriptione händ de Sinaiticus und de Bezae «wider», mit anderer Wortfolg au de Vaticanus und de "
                    "Ephraemi (dört isch πάλιν zum Teil unsicher gläse); de Alexandrinus und de Washingtonianus händ s nöd.")]},
    "MRK-011-025-02": {
        "DE": [("Die automatische Zuordnung hat nur den Wortlaut bis zum Ende von [[MRK.11.25]] verglichen und alle erfassten Handschriften "
                "der Lesart ohne Zusatz zugeordnet. Ob in ihnen [[MRK.11.26]] folgt, lässt sich daraus nicht ablesen.",
                "Nach den CNTR-Transkriptionen folgt [[MRK.11.26]] in Alexandrinus, Ephraemi und Bezae; in Sinaiticus, Vaticanus und "
                "Washingtonianus fehlt der Vers.")],
        "GSW-ZH": [("D automatisch Zueornig hät nu de Wortluut bis as Änd vo [[MRK.11.25]] vergliche und alli erfasste Handschrifte de "
                    "Läsart ohni Zuesatz zueteilt. Öb bi ine [[MRK.11.26]] folgt, cha me drus nöd abläse.",
                    "Nach de CNTR-Transkriptione folgt [[MRK.11.26]] im Alexandrinus, im Ephraemi und im Bezae; im Sinaiticus, im Vaticanus "
                    "und im Washingtonianus fehlt de Vers.")]},
    "MRK-012-033-02": {
        "DE": [("Die automatische Zuordnung ordnet hier alle erfassten Handschriften der Lesart mit Zusatz zu, aber mit sehr knappem Abstand "
                "und ebenso die Ausgabe von Westcott/Hort, deren Text den Zusatz nicht hat; die Zuordnung ist an dieser Stelle "
                "unzuverlässig. Im erfassten Wortlaut steht «Seele» bei Alexandrinus und Bezae (Bezae auch sonst abweichend), nicht bei "
                "Sinaiticus, Vaticanus und Washingtonianus.",
                "Nach den CNTR-Transkriptionen steht «Seele» in Alexandrinus und Bezae (Bezae auch sonst abweichend), nicht in Sinaiticus, "
                "Vaticanus und Washingtonianus.")],
        "GSW-ZH": [("D automatisch Zueornig teilt da alli erfasste Handschrifte de Läsart mit Zuesatz zue, aber mit sehr knappem Abstand und "
                    "gliich au d Usgab vo Westcott/Hort, wo de Zuesatz nöd hät; d Zueornig isch a dere Stell unzueverlässig. Im erfasste "
                    "Wortluut staat «Seel» bim Alexandrinus und bim Bezae (dä au suscht abwiichend), nöd bim Sinaiticus, bim Vaticanus und "
                    "bim Washingtonianus.",
                    "Nach de CNTR-Transkriptione staat «Seel» im Alexandrinus und im Bezae (dä au suscht abwiichend), nöd im Sinaiticus, im "
                    "Vaticanus und im Washingtonianus.")]},
    "MRK-013-008-03": {
        "DE": [("Laut der automatischen Zuordnung hat Alexandrinus (Erstschrift und Korrektur) den Zusatz, Vaticanus und Bezae nicht. "
                "Sinaiticus liest anders (im erfassten Wortlaut ohne «Hungersnöte»); Washingtonianus liest ebenfalls anders, im erfassten "
                "Wortlaut stehen dort «Hungersnöte» und «Unruhen» in anderer Anordnung. Ephraemi ist hier nicht erhalten.",
                "Nach den CNTR-Transkriptionen hat Alexandrinus (Erstschrift und Korrektur) den Zusatz, Vaticanus und Bezae nicht. Im "
                "Sinaiticus fehlen die «Hungersnöte»; Washingtonianus hat λιμοί ταραχαί («Hungersnöte, Unruhen») ohne «und». Ephraemi ist "
                "hier nicht erhalten.")],
        "GSW-ZH": [("Nach de automatische Zueornig hät de Alexandrinus (Erschtschrift und Korrektur) de Zuesatz, de Vaticanus und de Bezae "
                    "nöd. De Sinaiticus list anders (im erfasste Wortluut ohni «Hungersnöt»); de Washingtonianus list au anders, im erfasste "
                    "Wortluut stönd dört «Hungersnöt» und «Unrue» i andere Aaornig. De Ephraemi isch da nöd erhalte.",
                    "Nach de CNTR-Transkriptione hät de Alexandrinus (Erschtschrift und Korrektur) de Zuesatz, de Vaticanus und de Bezae "
                    "nöd. Im Sinaiticus fehled d «Hungersnöt»; de Washingtonianus hät λιμοί ταραχαί («Hungersnöt, Unrue») ohni «und». De "
                    "Ephraemi isch da nöd erhalte.")]},
    "MRK-015-039-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 ohne Zusatz, 02 und 04 mit ihm. 032 wird bei R1 geführt, hat aber im "
                "erfassten Wortlaut κράξας ohne οὕτως; 05 liest anders (mit κράξαντα).",
                "Nach den CNTR-Transkriptionen lesen 01 und 03 ohne Zusatz, 02 und 04 mit ihm; 032 hat κράξας ohne οὕτως, 05 baut den Satz "
                "anders (mit κράξαντα).")]},
    "PHP-003-013-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus und Alexandrinus οὔπω, Vaticanus und 𝔓46 οὐ; 𝔓15/16 (3./4. Jh.) wird – "
                "bei unsicherer Erhaltung – οὔπω zugeordnet.",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus und Alexandrinus οὔπω, Vaticanus und 𝔓46 οὐ; in 𝔓15/16 (3./4. Jh.) ist das "
                "Wort ergänzt (οὔπω).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus und de Alexandrinus οὔπω, de Vaticanus und 𝔓46 οὐ; 𝔓15/16 (3./4. Jh.) "
                    "wird – bi unsicherer Erhaltig – οὔπω zueteilt.",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus und de Alexandrinus οὔπω, de Vaticanus und 𝔓46 οὐ; in 𝔓15/16 (3./4. "
                    "Jh.) isch s Wort ergänzt (οὔπω).")]},
    # Dritter Durchgang: In der Abschrift nur ergänzter Wortlaut zählt nicht als Zeugnis; dazu Berichtigungen nach der neuen Zuordnung
    "JHN-001-027-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04, 029, 032, 𝔓5, 𝔓66, 𝔓75, 𝔓119 und 𝔓120 ohne Zusatz, 02 mit ihm.",
                "Laut der automatischen Zuordnung lesen 01, 03, 04, 029, 032, 𝔓5, 𝔓66 und 𝔓75 ohne Zusatz, 02 mit ihm. In 𝔓119 und 𝔓120 ist "
                "der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04, 029, 032, 𝔓5, 𝔓66, 𝔓75, 𝔓119 und 𝔓120 ohni Zuesatz, 02 mit.",
                    "Nach de automatische Zueornig läsed 01, 03, 04, 029, 032, 𝔓5, 𝔓66 und 𝔓75 ohni Zuesatz, 02 mit. In 𝔓119 und 𝔓120 isch "
                    "de entscheidend Wortluut nu ergänzt.")]},
    "JHN-001-034-01": {
        "DE": [(("Laut der automatischen Zuordnung lesen 01, 𝔓5 und 𝔓106 ἐκλεκτός, 02, 03 und 𝔓120 υἱός. 04, 032, 𝔓66 und 𝔓75 hat die "
                 "Zuordnung keiner Lesart zugewiesen; nach den CNTR-Transkriptionen steht dort ebenfalls υἱός (als Kürzel).",
                 "Nach den CNTR-Transkriptionen lesen 01, 𝔓5 und 𝔓106 ἐκλεκτός, 02, 03, 04, 032, 𝔓66, 𝔓75 und 𝔓120 υἱός (teils als Kürzel)."),
                "Nach den CNTR-Transkriptionen lesen 01 und 𝔓106 ἐκλεκτός, 02, 03, 04, 032, 𝔓66, 𝔓75 und 𝔓120 υἱός (teils als Kürzel). In 𝔓5 "
                "ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [(("Nach de automatische Zueornig läsed 01, 𝔓5 und 𝔓106 ἐκλεκτός, 02, 03 und 𝔓120 υἱός; nach de CNTR-Transkriptione au 04, "
                     "032, 𝔓66 und 𝔓75.",
                     "Nach de CNTR-Transkriptione läsed 01, 𝔓5 und 𝔓106 ἐκλεκτός, 02, 03, 04, 032, 𝔓66, 𝔓75 und 𝔓120 υἱός (zum Teil als "
                     "Chürzel)."),
                    "Nach de CNTR-Transkriptione läsed 01 und 𝔓106 ἐκλεκτός, 02, 03, 04, 032, 𝔓66, 𝔓75 und 𝔓120 υἱός (zum Teil als Chürzel). "
                    "In 𝔓5 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-001-041-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 02, 03, 𝔓66, 𝔓75, 𝔓106 und 𝔓119 πρῶτον, 01 und 032 πρῶτος.",
                "Laut der automatischen Zuordnung lesen 02, 03, 𝔓66 und 𝔓75 πρῶτον, 01 und 032 πρῶτος. In 𝔓106 und 𝔓119 ist der "
                "entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 02, 03, 𝔓66, 𝔓75, 𝔓106 und 𝔓119 πρῶτον, 01 und 032 πρῶτος.",
                    "Nach de automatische Zueornig läsed 02, 03, 𝔓66 und 𝔓75 πρῶτον, 01 und 032 πρῶτος. In 𝔓106 und 𝔓119 isch de "
                    "entscheidend Wortluut nu ergänzt.")]},
    "JHN-001-042-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032, 𝔓66, 𝔓75, 𝔓106 und 𝔓119 Ἰωάννου, 02 Ἰωνᾶ.",
                "Laut der automatischen Zuordnung lesen 01, 03, 032, 𝔓66, 𝔓75 und 𝔓106 Ἰωάννου, 02 Ἰωνᾶ. In 𝔓119 ist der entscheidende "
                "Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032, 𝔓66, 𝔓75, 𝔓106 und 𝔓119 Ἰωάννου, 02 Ἰωνᾶ.",
                    "Nach de automatische Zueornig läsed 01, 03, 032, 𝔓66, 𝔓75 und 𝔓106 Ἰωάννου, 02 Ἰωνᾶ. In 𝔓119 isch de entscheidend "
                    "Wortluut nu ergänzt.")]},
    "JHN-004-051-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 03, 04, 032, 𝔓45, 𝔓66 (Erstschrift) und 𝔓75 αὐτοῦ; 05 und die Korrektur in "
                "𝔓66 haben σου, zusammen mit υἱός «Sohn» statt παῖς.",
                "Laut der automatischen Zuordnung lesen 01, 02, 03, 04, 032, 𝔓66 (Erstschrift) und 𝔓75 αὐτοῦ; 05 und die Korrektur in 𝔓66 "
                "haben σου, zusammen mit υἱός «Sohn» statt παῖς. In 𝔓45 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 03, 04, 032, 𝔓45, 𝔓66 (Erschtschrift) und 𝔓75 αὐτοῦ; 05 und d Korrektur i "
                    "𝔓66 händ σου.",
                    "Nach de automatische Zueornig läsed 01, 02, 03, 04, 032, 𝔓66 (Erschtschrift) und 𝔓75 αὐτοῦ; 05 und d Korrektur i 𝔓66 "
                    "händ σου. In 𝔓45 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-005-001-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 04 mit Artikel, 02, 03, 05, 029, 032, 𝔓45, 𝔓66 und 𝔓75 ohne.",
                "Laut der automatischen Zuordnung lesen 01 und 04 mit Artikel, 02, 03, 05, 029, 032, 𝔓66 und 𝔓75 ohne. In 𝔓45 ist der "
                "entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 04 mit Artikel, 02, 03, 05, 029, 032, 𝔓45, 𝔓66 und 𝔓75 ohni.",
                    "Nach de automatische Zueornig läsed 01 und 04 mit Artikel, 02, 03, 05, 029, 032, 𝔓66 und 𝔓75 ohni. In 𝔓45 isch de "
                    "entscheidend Wortluut nu ergänzt.")]},
    "JHN-010-016-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 𝔓66 und 𝔓75 den Singular, 03, 05, 032 und 𝔓45 den Plural.",
                "Laut der automatischen Zuordnung lesen 01, 02 und 𝔓66 den Singular, 03, 05, 032 und 𝔓45 den Plural. In 𝔓75 ist der "
                "entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 𝔓66 und 𝔓75 de Singular, 03, 05, 032 und 𝔓45 de Plural.",
                    "Nach de automatische Zueornig läsed 01, 02 und 𝔓66 de Singular, 03, 05, 032 und 𝔓45 de Plural. In 𝔓75 isch de "
                    "entscheidend Wortluut nu ergänzt.")]},
    "JHN-010-018-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 𝔓45 und 𝔓75 ἦρεν, 02, 05, 032 und 𝔓66 αἴρει.",
                "Laut der automatischen Zuordnung lesen 01, 03 und 𝔓45 ἦρεν, 02, 05, 032 und 𝔓66 αἴρει. In 𝔓75 ist der entscheidende "
                "Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 𝔓45 und 𝔓75 ἦρεν, 02, 05, 032 und 𝔓66 αἴρει.",
                    "Nach de automatische Zueornig läsed 01, 03 und 𝔓45 ἦρεν, 02, 05, 032 und 𝔓66 αἴρει. In 𝔓75 isch de entscheidend "
                    "Wortluut nu ergänzt.")]},
    "JHN-011-050-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 03, 05, 𝔓45, 𝔓66 und 𝔓75 «euch», 02 und 032 «uns»; in 01 fehlt das Fürwort nach der "
                "CNTR-Transkription ganz.",
                "Laut der automatischen Zuordnung lesen 03, 05, 𝔓45 und 𝔓66 «euch», 02 und 032 «uns»; in 01 fehlt das Fürwort nach der "
                "CNTR-Transkription ganz. In 𝔓75 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03, 05, 𝔓45, 𝔓66 und 𝔓75 «öi», 02 und 032 «öis»; in 01 fehlt s Fürwort ganz.",
                    "Nach de automatische Zueornig läsed 03, 05, 𝔓45 und 𝔓66 «öi», 02 und 032 «öis»; in 01 fehlt s Fürwort ganz. In 𝔓75 isch "
                    "de entscheidend Wortluut nu ergänzt.")]},
    "JHN-013-002-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032 und 𝔓75 γινομένου; 02, 05 und 𝔓66 (dort γεναμενου) die Aoristform; 04 "
                "ist hier nicht erhalten.",
                "Laut der automatischen Zuordnung lesen 01, 03 und 032 γινομένου; 02, 05 und 𝔓66 (dort γεναμενου) die Aoristform; 04 ist "
                "hier nicht erhalten. In 𝔓75 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032 und 𝔓75 γινομένου; 02, 05 und 𝔓66 d Aoristform; 04 isch da nöd erhalte.",
                    "Nach de automatische Zueornig läsed 01, 03 und 032 γινομένου; 02, 05 und 𝔓66 d Aoristform; 04 isch da nöd erhalte. In "
                    "𝔓75 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-014-014-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 032, 𝔓66 und 𝔓75 mit «mich», 02 und 05 ohne; 04 hat hier keinen erhaltenen "
                "Text.",
                "Laut der automatischen Zuordnung lesen 01, 03, 032 und 𝔓66 mit «mich», 02 und 05 ohne; 04 hat hier keinen erhaltenen Text. "
                "In 𝔓75 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032, 𝔓66 und 𝔓75 mit «mich», 02 und 05 ohni.",
                    "Nach de automatische Zueornig läsed 01, 03, 032 und 𝔓66 mit «mich», 02 und 05 ohni. In 𝔓75 isch de entscheidend "
                    "Wortluut nu ergänzt.")]},
    "JHN-014-017-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02 und die Korrektur in 𝔓66 das Futur, 03, 05, 032, 𝔓66 (Erstschrift) und 𝔓75 "
                "das Präsens; 04 hat hier keinen erhaltenen Text.",
                "Laut der automatischen Zuordnung lesen 01, 02 und die Korrektur in 𝔓66 das Futur, 03, 05, 032 und 𝔓66 (Erstschrift) das "
                "Präsens; 04 hat hier keinen erhaltenen Text. In 𝔓75 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02 und d Korrektur in 𝔓66 d Zuekunft, 03, 05, 032, 𝔓66 und 𝔓75 d Gägewart.",
                    "Nach de automatische Zueornig läsed 01, 02 und d Korrektur in 𝔓66 d Zuekunft, 03, 05, 032 und 𝔓66 d Gägewart. In 𝔓75 "
                    "isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-015-007-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 02, 03, 05, 𝔓66 und 𝔓75 den Imperativ, 01 das Futur; 𝔓22 hat hier keinen erhaltenen "
                "Text.",
                "Laut der automatischen Zuordnung lesen 02, 03, 05 und 𝔓75 den Imperativ, 01 das Futur; 𝔓22 hat hier keinen erhaltenen Text. "
                "In 𝔓66 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 02, 03, 05, 𝔓66 und 𝔓75 de Befähl, 01 d Zuekunft.",
                    "Nach de automatische Zueornig läsed 02, 03, 05 und 𝔓75 de Befähl, 01 d Zuekunft. In 𝔓66 isch de entscheidend Wortluut "
                    "nu ergänzt.")]},
    "JHN-015-008-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03, 05, 𝔓66 und 𝔓75 den Konjunktiv, 01 und 02 das Futur; 𝔓22 hat hier keinen "
                "erhaltenen Text.",
                "Laut der automatischen Zuordnung lesen 03, 05 und 𝔓66 den Konjunktiv, 01 und 02 das Futur; 𝔓22 hat hier keinen erhaltenen "
                "Text. In 𝔓75 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03, 05, 𝔓66 und 𝔓75 γένησθε, 01 und 02 γενήσεσθε.",
                    "Nach de automatische Zueornig läsed 03, 05 und 𝔓66 γένησθε, 01 und 02 γενήσεσθε. In 𝔓75 isch de entscheidend Wortluut "
                    "nu ergänzt.")]},
    "JHN-015-011-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 02, 03, 05 und 𝔓66 ᾖ, 01 μείνῃ; 𝔓22 und 𝔓75 haben hier keinen erhaltenen Text.",
                "Laut der automatischen Zuordnung lesen 02, 03 und 05 ᾖ, 01 μείνῃ; 𝔓22 und 𝔓75 haben hier keinen erhaltenen Text. In 𝔓66 ist "
                "der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 02, 03, 05 und 𝔓66 ᾖ, 01 μείνῃ.",
                    "Nach de automatische Zueornig läsed 02, 03 und 05 ᾖ, 01 μείνῃ. In 𝔓66 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-016-013-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 03, 05, 032 und 𝔓66 das Futur, 01 das Präsens, 02 ἂν ἀκούσῃ; 04, 𝔓5 und 𝔓22 haben "
                "hier keinen erhaltenen Text.",
                "Laut der automatischen Zuordnung lesen 03, 05 und 032 das Futur, 01 das Präsens, 02 ἂν ἀκούσῃ; 04, 𝔓5 und 𝔓22 haben hier "
                "keinen erhaltenen Text. In 𝔓66 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03, 05, 032 und 𝔓66 d Zuekunft, 01 d Gägewart, 02 ἂν ἀκούσῃ.",
                    "Nach de automatische Zueornig läsed 03, 05 und 032 d Zuekunft, 01 d Gägewart, 02 ἂν ἀκούσῃ. In 𝔓66 isch de entscheidend "
                    "Wortluut nu ergänzt.")]},
    "JHN-016-016-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 05, 032, 𝔓5 und 𝔓66 ohne den Zusatz, 02 mit ihm; 04 und 𝔓22 haben hier "
                "keinen erhaltenen Text.",
                "Laut der automatischen Zuordnung lesen 01, 03, 05, 032 und 𝔓66 ohne den Zusatz, 02 mit ihm; 04 und 𝔓22 haben hier keinen "
                "erhaltenen Text. In 𝔓5 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 05, 032, 𝔓5 und 𝔓66 ohni Zuesatz, 02 mit.",
                    "Nach de automatische Zueornig läsed 01, 03, 05, 032 und 𝔓66 ohni Zuesatz, 02 mit. In 𝔓5 isch de entscheidend Wortluut "
                    "nu ergänzt.")]},
    "JHN-016-023-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04 und 𝔓5 wie der SBLGNT, 02, 05, 032, 𝔓22 und 𝔓66 die andere Stellung.",
                "Laut der automatischen Zuordnung lesen 01, 03 und 04 wie der SBLGNT, 02, 05, 032 und 𝔓22 die andere Stellung. In 𝔓5 und 𝔓66 "
                "ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04 und 𝔓5 wie de SBLGNT, 02, 05, 032, 𝔓22 und 𝔓66 di ander Stellig.",
                    "Nach de automatische Zueornig läsed 01, 03 und 04 wie de SBLGNT, 02, 05, 032 und 𝔓22 di ander Stellig. In 𝔓5 und 𝔓66 "
                    "isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-017-024-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 05, 032, 𝔓66 und 𝔓108 ὅ, 02 und 04 οὕς; 𝔓107 hat hier keinen erhaltenen Text.",
                "Laut der automatischen Zuordnung lesen 01, 03, 05 und 032 ὅ, 02 und 04 οὕς; 𝔓107 hat hier keinen erhaltenen Text. In 𝔓66 "
                "und 𝔓108 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 05, 032, 𝔓66 und 𝔓108 ὅ, 02 und 04 οὕς.",
                    "Nach de automatische Zueornig läsed 01, 03, 05 und 032 ὅ, 02 und 04 οὕς. In 𝔓66 und 𝔓108 isch de entscheidend Wortluut "
                    "nu ergänzt.")]},
    "JHN-018-001-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 032, 05 und 𝔓66 τοῦ (R1), 03 und 04 τῶν (R2).",
                "Laut der automatischen Zuordnung lesen 01, 02, 032 und 05 τοῦ (R1), 03 und 04 τῶν (R2). In 𝔓66 ist der entscheidende "
                "Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 032, 05 und 𝔓66 τοῦ, 03 und 04 τῶν.",
                    "Nach de automatische Zueornig läsed 01, 02, 032 und 05 τοῦ, 03 und 04 τῶν. In 𝔓66 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "JHN-018-020-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 03, 032, 04 und 𝔓66 πάντες; πάντοτε haben unter den erfassten Texten nur die "
                "Ausgaben KJTR, RP und Stephanus.",
                "Laut der automatischen Zuordnung lesen 01, 02, 03, 032 und 04 πάντες; πάντοτε haben unter den erfassten Texten nur die "
                "Ausgaben KJTR, RP und Stephanus. In 𝔓66 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 03, 032, 04 und 𝔓66 πάντες; πάντοτε händ nu KJTR, RP und Stephanus.",
                    "Nach de automatische Zueornig läsed 01, 02, 03, 032 und 04 πάντες; πάντοτε händ nu KJTR, RP und Stephanus. In 𝔓66 isch "
                    "de entscheidend Wortluut nu ergänzt.")]},
    "JHN-019-011-04": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 𝔓66 παραδούς, 02 und 032 παραδιδούς.",
                "Laut der automatischen Zuordnung lesen 01 und 03 παραδούς, 02 und 032 παραδιδούς. In 𝔓66 ist der entscheidende Wortlaut nur "
                "ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 𝔓66 παραδούς, 02 und 032 παραδιδούς.",
                    "Nach de automatische Zueornig läsed 01 und 03 παραδούς, 02 und 032 παραδιδούς. In 𝔓66 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "JHN-019-024-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 ohne, 02, 032 und 𝔓66 mit «die sagt».",
                "Laut der automatischen Zuordnung lesen 01 und 03 ohne, 02 und 032 mit «die sagt». In 𝔓66 ist der entscheidende Wortlaut nur "
                "ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 ohni, 02, 032 und 𝔓66 mit «wo seit».",
                    "Nach de automatische Zueornig läsed 01 und 03 ohni, 02 und 032 mit «wo seit». In 𝔓66 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "JHN-020-016-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 05, 032, 𝔓5 und 𝔓66 mit Ἑβραϊστί, 02 ohne; 04 ist hier nicht erhalten.",
                "Laut der automatischen Zuordnung lesen 01, 03, 05 und 032 mit Ἑβραϊστί, 02 ohne; 04 ist hier nicht erhalten. In 𝔓5 und 𝔓66 "
                "ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 05, 032, 𝔓5 und 𝔓66 mit Ἑβραϊστί, 02 ohni; 04 isch da nöd erhalte.",
                    "Nach de automatische Zueornig läsed 01, 03, 05 und 032 mit Ἑβραϊστί, 02 ohni; 04 isch da nöd erhalte. In 𝔓5 und 𝔓66 "
                    "isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-020-023-01": {
        "DE": [(("Laut der automatischen Zuordnung lesen 02, 05, 𝔓5 und 𝔓66 ἀφέωνται, 032 ἀφίενται; 03 (ἀφειονται) liess sich nicht "
                 "eindeutig zuordnen; 01 hat im erfassten Wortlaut die Zukunftsform ἀφεθήσεται («wird vergeben werden»); 04 ist hier nicht "
                 "erhalten.",
                 "Nach den CNTR-Transkriptionen lesen 02, 05, 𝔓5 und 𝔓66 ἀφέωνται, 032 ἀφίενται; 03 schreibt αφειονται; 01 hat die "
                 "Zukunftsform ἀφεθήσεται («wird vergeben werden»); 04 ist hier nicht erhalten."),
                "Nach den CNTR-Transkriptionen lesen 02 und 05 ἀφέωνται, 032 ἀφίενται; 03 schreibt αφειονται; 01 hat die Zukunftsform "
                "ἀφεθήσεται («wird vergeben werden»); 04 ist hier nicht erhalten. In 𝔓5 und 𝔓66 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [(("Nach de automatische Zueornig läsed 02, 05, 𝔓5 und 𝔓66 ἀφέωνται, 032 ἀφίενται; 03 isch nöd eidüütig, 01 hät d "
                     "Zuekunftsform ἀφεθήσεται.",
                     "Nach de CNTR-Transkriptione läsed 02, 05, 𝔓5 und 𝔓66 ἀφέωνται, 032 ἀφίενται; 03 schriibt αφειονται, 01 hät d "
                     "Zuekunftsform ἀφεθήσεται."),
                    "Nach de CNTR-Transkriptione läsed 02 und 05 ἀφέωνται, 032 ἀφίενται; 03 schriibt αφειονται, 01 hät d Zuekunftsform "
                    "ἀφεθήσεται. In 𝔓5 und 𝔓66 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-021-003-01": {
        "DE": [("Laut der automatischen Zuordnung haben unter den Handschriften nur 02 εὐθύς; 01, 03, 04, 05, 032 und 𝔓66 lesen ohne.",
                "Laut der automatischen Zuordnung haben unter den Handschriften nur 02 εὐθύς; 01, 03, 04, 05 und 032 lesen ohne. In 𝔓66 ist "
                "der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig hät under de Handschrifte nu 02 εὐθύς; 01, 03, 04, 05, 032 und 𝔓66 läsed ohni.",
                    "Nach de automatische Zueornig hät under de Handschrifte nu 02 εὐθύς; 01, 03, 04, 05 und 032 läsed ohni. In 𝔓66 isch de "
                    "entscheidend Wortluut nu ergänzt.")]},
    "LUK-017-003-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02, 03, 032 und 𝔓75 ohne Zusatz, 05 mit.",
                "Laut der automatischen Zuordnung lesen 01, 02, 03 und 032 ohne Zusatz, 05 mit. In 𝔓75 ist der entscheidende Wortlaut nur "
                "ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02, 03, 032 und 𝔓75 ohni Zuesatz, 05 mit.",
                    "Nach de automatische Zueornig läsed 01, 02, 03 und 032 ohni Zuesatz, 05 mit. In 𝔓75 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "LUK-018-014-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 𝔓75 R1, 02 R2; 032 hat ἢ ἐκεῖνος ohne γάρ, 05 μᾶλλον παρʼ ἐκεῖνον τὸν "
                "Φαρισαῖον («mehr als jener Pharisäer»).",
                "Laut der automatischen Zuordnung lesen 01 und 03 R1, 02 R2; 032 hat ἢ ἐκεῖνος ohne γάρ, 05 μᾶλλον παρʼ ἐκεῖνον τὸν "
                "Φαρισαῖον («mehr als jener Pharisäer»). In 𝔓75 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 𝔓75 R1, 02 R2; 032 hät ἢ ἐκεῖνος ohni γάρ, 05 «meh als säbe Pharisäer».",
                    "Nach de automatische Zueornig läsed 01 und 03 R1, 02 R2; 032 hät ἢ ἐκεῖνος ohni γάρ, 05 «meh als säbe Pharisäer». In "
                    "𝔓75 isch de entscheidend Wortluut nu ergänzt.")]},
    "MAT-004-010-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04 und 032 ohne, 05 mit ὀπίσω μου. Sie führt ED-RP mit den Worten (wie der "
                "Apparat), KJTR und Stephanus ohne.",
                "Laut der automatischen Zuordnung lesen 01, 03 und 032 ohne, 05 mit ὀπίσω μου. Sie führt ED-RP mit den Worten (wie der "
                "Apparat), KJTR und Stephanus ohne. In 04 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04 und 032 ohni, 05 mit ὀπίσω μου.",
                    "Nach de automatische Zueornig läsed 01, 03 und 032 ohni, 05 mit ὀπίσω μου. In 04 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "MAT-004-012-01": {
        "DE": [(("Laut der automatischen Zuordnung lesen alle erfassten Handschriften (01, 03, 04, 05, 032) ohne den Namen. Nach dem "
                 "erfassten Wortlaut hat 032 aber ὁ Ἰησοῦς; die Zuordnung ist hier also unsicher.",
                 "Nach den CNTR-Transkriptionen lesen 01, 03, 04 und 05 ohne den Namen, 032 mit ὁ Ἰησοῦς."),
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 05 ohne den Namen, 032 mit ὁ Ἰησοῦς. In 04 ist der entscheidende Wortlaut "
                "nur ergänzt.")],
        "GSW-ZH": [(("Nach de automatische Zueornig läsed all erfasste Handschrifte (01, 03, 04, 05, 032) ohni de Name. Nach em erfasste "
                     "Wortluut hät 032 aber ὁ Ἰησοῦς; d Zueornig isch da also unsicher.",
                     "Nach de CNTR-Transkriptione läsed 01, 03, 04 und 05 ohni de Name, 032 mit ὁ Ἰησοῦς."),
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 05 ohni de Name, 032 mit ὁ Ἰησοῦς. In 04 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "MAT-008-025-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 ohne Zusatz, 04 und 032 mit ihm.",
                "Laut der automatischen Zuordnung lesen 01 und 03 ohne Zusatz, 032 mit ihm. In 04 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 ohni Zuesatz, 04 und 032 mit.",
                    "Nach de automatische Zueornig läsed 01 und 03 ohni Zuesatz, 032 mit. In 04 isch de entscheidend Wortluut nu ergänzt.")]},
    "MAT-014-025-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 ἦλθεν, 04, 032 und 05 ἀπῆλθεν (05 ohne πρὸς αὐτούς).",
                "Laut der automatischen Zuordnung lesen 01 und 03 ἦλθεν, 032 und 05 ἀπῆλθεν (05 ohne πρὸς αὐτούς). In 04 ist der "
                "entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 ἦλθεν, 04, 032 und 05 ἀπῆλθεν.",
                    "Nach de automatische Zueornig läsed 01 und 03 ἦλθεν, 032 und 05 ἀπῆλθεν. In 04 isch de entscheidend Wortluut nu ergänzt.")]},
    "MAT-018-029-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04 und 05 ohne Zusatz, 032 mit.",
                "Laut der automatischen Zuordnung lesen 01, 03 und 05 ohne Zusatz, 032 mit. In 04 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04 und 05 ohni Zuesatz, 032 mit.",
                    "Nach de automatische Zueornig läsed 01, 03 und 05 ohni Zuesatz, 032 mit. In 04 isch de entscheidend Wortluut nu ergänzt.")]},
    "MAT-020-026-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 (Schreibung εστε), 032 und 𝔓45 ἔσται, 04 δὲ ἔσται, 03 und 05 ἐστίν.",
                "Laut der automatischen Zuordnung lesen 01 (Schreibung εστε) und 032 ἔσται, 04 δὲ ἔσται, 03 und 05 ἐστίν. In 𝔓45 ist der "
                "entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 032 und 𝔓45 ἔσται, 04 δὲ ἔσται, 03 und 05 ἐστίν.",
                    "Nach de automatische Zueornig läsed 01 und 032 ἔσται, 04 δὲ ἔσται, 03 und 05 ἐστίν. In 𝔓45 isch de entscheidend "
                    "Wortluut nu ergänzt.")]},
    "MAT-021-013-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 𝔓45 ποιεῖτε, 032, 04 und 05 ἐποιήσατε.",
                "Laut der automatischen Zuordnung lesen 01 und 03 ποιεῖτε, 032, 04 und 05 ἐποιήσατε. In 𝔓45 ist der entscheidende Wortlaut "
                "nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 𝔓45 ποιεῖτε, 032, 04 und 05 ἐποιήσατε.",
                    "Nach de automatische Zueornig läsed 01 und 03 ποιεῖτε, 032, 04 und 05 ἐποιήσατε. In 𝔓45 isch de entscheidend Wortluut "
                    "nu ergänzt.")]},
    "MAT-026-028-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03 und 𝔓45 ohne καινῆς, 02, 04, 05 und 032 mit ihm.",
                "Laut der automatischen Zuordnung lesen 01 und 03 ohne καινῆς, 02, 04, 05 und 032 mit ihm. In 𝔓45 ist der entscheidende "
                "Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03 und 𝔓45 ohni καινῆς, 02, 04, 05 und 032 mit.",
                    "Nach de automatische Zueornig läsed 01 und 03 ohni καινῆς, 02, 04, 05 und 032 mit. In 𝔓45 isch de entscheidend Wortluut "
                    "nu ergänzt.")]},
    "MAT-027-002-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 und 03 ohne Zusatz, 02, 04, 05 und 032 mit ihm.",
                "Laut der automatischen Zuordnung lesen 01 und 03 ohne Zusatz, 02, 04 und 032 mit ihm. In 05 ist der entscheidende Wortlaut "
                "nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 und 03 ohni Zuesatz, 02, 04, 05 und 032 mit.",
                    "Nach de automatische Zueornig läsed 01 und 03 ohni Zuesatz, 02, 04 und 032 mit. In 05 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "JHN-013-002-03": {
        "DE": [("Laut der automatischen Zuordnung lesen 02 und 05 Ἰσκαριώτου; 01, 03, 032, 𝔓66 und 𝔓75 Ἰσκαριώτης; 04 ist hier nicht "
                "erhalten.",
                "Nach den CNTR-Transkriptionen lesen 01, 03 und 𝔓66 Ἰσκαριώτης, 02 Ἰσκαριώτου; 05 hat ἀπὸ Καρυώτου, 032 ισκαριωτη. 04 ist "
                "hier nicht erhalten. In 𝔓75 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 02 und 05 Ἰσκαριώτου; 01, 03, 032, 𝔓66 und 𝔓75 Ἰσκαριώτης; 04 isch da nöd erhalte.",
                    "Nach de CNTR-Transkriptione läsed 01, 03 und 𝔓66 Ἰσκαριώτης, 02 Ἰσκαριώτου; 05 hät ἀπὸ Καρυώτου, 032 ισκαριωτη. 04 isch "
                    "da nöd erhalte. In 𝔓75 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-013-032-01": {
        "GSW-ZH": [("Nach de automatische Zueornig hät under de erfasste Handschrifte nu 02 de Bedingigssatz; 01, 03, 032, 04, 05 und 𝔓66 "
                    "läsed ohni.",
                    "Nach de automatische Zueornig hät under de erfasste Handschrifte nu 02 de Bedingigssatz; 01, 03, 032, 05 und 𝔓66 läsed "
                    "ohni. In 04 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-016-013-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 05, 032 und 𝔓66 ἐν τῇ ἀληθείᾳ πάσῃ, 02 und 03 εἰς τὴν ἀλήθειαν πᾶσαν; 04, 𝔓5 und "
                "𝔓22 haben hier keinen erhaltenen Text.",
                "Nach den CNTR-Transkriptionen lesen 05 und 032 ἐν τῇ ἀληθείᾳ πάσῃ, 01 ἐν τῇ ἀληθείᾳ ohne πάσῃ, 02 und 03 εἰς τὴν ἀλήθειαν "
                "πᾶσαν; 04, 𝔓5 und 𝔓22 haben hier keinen erhaltenen Text. In 𝔓66 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 05, 032 und 𝔓66 ἐν, 02 und 03 εἰς.",
                    "Nach de CNTR-Transkriptione läsed 01 (ohni πάσῃ), 05 und 032 ἐν, 02 und 03 εἰς. In 𝔓66 isch de entscheidend Wortluut nu "
                    "ergänzt.")]},
    "JHN-017-012-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 03, 04, 032 und die Korrektur in 𝔓66 ᾧ, 02 und 05 οὕς; 𝔓66 (Erstschrift) lässt "
                "sich keiner Lesart zuordnen.",
                "Nach den CNTR-Transkriptionen lesen 03, 04 und 032 ᾧ, 02 und 05 οὕς; in 01 und in der Erstschrift von 𝔓66 fehlt der ganze "
                "Satzteil «ᾧ δέδωκάς μοι». In der Korrektur von 𝔓66 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 04, 032 und d Korrektur in 𝔓66 ᾧ, 02 und 05 οὕς.",
                    "Nach de CNTR-Transkriptione läsed 03, 04 und 032 ᾧ, 02 und 05 οὕς; in 01 und i de Erschtschrift vo 𝔓66 fehlt de ganz "
                    "Satzteil «ᾧ δέδωκάς μοι». I de Korrektur vo 𝔓66 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-019-028-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 02 und 032 εἰδώς, 03 und 𝔓66 ἰδών.",
                "Nach den CNTR-Transkriptionen lesen 01, 02, 03 (in anderer Wortfolge) und 032 (geschrieben ιδωσ) εἰδώς; ἰδών hat keine der "
                "erfassten Handschriften. In 𝔓66 ist εἰδώς zum Teil ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 02 und 032 εἰδώς, 03 und 𝔓66 ἰδών.",
                    "Nach de CNTR-Transkriptione läsed 01, 02, 03 (in anderer Wortfolg) und 032 (gschribe ιδωσ) εἰδώς; ἰδών hät keini vo de "
                    "erfasste Handschrifte. In 𝔓66 isch εἰδώς zum Teil ergänzt.")]},
    "JHN-020-019-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01 (Erstschrift), 02, 03, 05 und 032 ohne, die Korrektur in 01 und 𝔓66 mit "
                "συνηγμένοι; 04 ist hier nicht erhalten.",
                "Laut der automatischen Zuordnung lesen 01 (Erstschrift), 02, 03, 05 und 032 ohne, die Korrektur in 01 mit συνηγμένοι; 04 "
                "ist hier nicht erhalten. In 𝔓66 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01 (Erschtschrift), 02, 03, 05 und 032 ohni, d Korrektur in 01 und 𝔓66 mit "
                    "συνηγμένοι.",
                    "Nach de automatische Zueornig läsed 01 (Erschtschrift), 02, 03, 05 und 032 ohni, d Korrektur in 01 mit συνηγμένοι. In "
                    "𝔓66 isch de entscheidend Wortluut nu ergänzt.")]},
    "LUK-005-038-01": {
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 𝔓75 ohni Zuesatz, 02 und 04 mit; 05 hät de Zuesatz mit eme andere Verb.",
                    "Nach de automatische Zueornig list 03 ohni Zuesatz, 02 und 04 läsed mit; 05 hät de Zuesatz mit eme andere Verb. In 𝔓75 "
                    "isch de entscheidend Wortluut nu ergänzt.")]},
    "LUK-005-039-03": {
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 032 und 𝔓75 «guet», 02 und 04 «besser»; in 05 fehlt de ganz Vers.",
                    "Nach de automatische Zueornig läsed 01, 03 und 032 «guet», 02 und 04 «besser»; in 05 fehlt de ganz Vers. In 𝔓75 isch de "
                    "entscheidend Wortluut nu ergänzt.")]},
    "LUK-007-019-01": {
        "DE": [(" Die automatische Zuordnung erkennt die Abkürzungen nicht und führt alle Handschriften unter «liest anders».",
                "")],
        "GSW-ZH": [("Nach de CNTR-Transkriptione händ 03 und 𝔓75 d Abchürzig für «Herr», 01, 02 und 032 die für «Jesus».",
                    "Nach de CNTR-Transkriptione hät 03 d Abchürzig für «Herr», 01, 02 und 032 händ die für «Jesus». In 𝔓75 isch de "
                    "entscheidend Wortluut nu ergänzt.")]},
    "LUK-008-048-01": {
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 03, 05 und 𝔓75 ohni, 02, 04 und 032 mit.",
                    "Nach de automatische Zueornig läsed 01, 03, 05 und 𝔓75 (beschädiget) ohni, 02, 04 und 032 mit.")]},
    "MAT-010-008-01": {
        "DE": [(("Laut der automatischen Zuordnung lesen 01, 03, 04 und 05 die Worte, 032 nicht. Die Zuordnung führt auch KJTR und Stephanus "
                 "ohne die Worte; nach den CNTR-Texten haben diese Ausgaben sie aber an anderer Stelle (nach «macht Aussätzige rein»). Der "
                 "Apparat nennt für die Auslassung nur RP.",
                 "Nach den CNTR-Transkriptionen haben 01, 03, 04 und 05 die Worte an dieser Stelle, 032 am Schluss der Reihe (nach «treibt "
                 "Dämonen aus»); die Ausgaben KJTR und Stephanus haben sie nach «macht Aussätzige rein». Der Apparat nennt für die "
                 "Auslassung nur RP."),
                "Nach den CNTR-Transkriptionen haben 01 (in der Erstschrift verschrieben λεπρούς statt νεκρούς), 03, 04 und 05 die Worte an "
                "dieser Stelle, 032 am Schluss der Reihe (nach «treibt Dämonen aus»); die Ausgaben KJTR und Stephanus haben sie nach «macht "
                "Aussätzige rein». Der Apparat nennt für die Auslassung nur RP.")],
        "GSW-ZH": [(("Nach de automatische Zueornig läsed 01, 03, 04 und 05 d Wort, 032 nöd. KJTR und Stephanus händ si nach de CNTR-Text a "
                     "ere andere Stell (nach «mached Ussätzigi rein»).",
                     "Nach de CNTR-Transkriptione händ 01, 03, 04 und 05 d Wort a dere Stell, 032 am Schluss vo de Reihe (nach «triibed "
                     "Dämone uus»). KJTR und Stephanus händ si nach «mached Ussätzigi rein»."),
                    "Nach de CNTR-Transkriptione händ 01 (i de Erschtschrift verschribe λεπρούς statt νεκρούς), 03, 04 und 05 d Wort a dere "
                    "Stell, 032 am Schluss vo de Reihe (nach «triibed Dämone uus»). KJTR und Stephanus händ si nach «mached Ussätzigi rein».")]},
    "MAT-018-014-02": {
        "DE": [("Laut der automatischen Zuordnung lesen 01, 05 und 032 ὑμῶν, 03 μου.",
                "Nach den CNTR-Transkriptionen lesen 01 und 032 ὑμῶν, 03 μου, 05 ἡμῶν («unser»).")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 01, 05 und 032 ὑμῶν, 03 μου.",
                    "Nach de CNTR-Transkriptione läsed 01 und 032 ὑμῶν, 03 μου, 05 ἡμῶν («öise»).")]},
    "MAT-026-039-01": {
        "DE": [("Laut der automatischen Zuordnung lesen 03 und 𝔓45 προελθών, 01, 02, 04, 05 und 032 προσελθών.",
                "Laut der automatischen Zuordnung liest 03 προελθών, 01, 02, 04, 05 und 032 lesen προσελθών. In 𝔓45 ist der entscheidende "
                "Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed 03 und 𝔓45 προελθών, 01, 02, 04, 05 und 032 προσελθών.",
                    "Nach de automatische Zueornig list 03 προελθών, 01, 02, 04, 05 und 032 läsed προσελθών. In 𝔓45 isch de entscheidend "
                    "Wortluut nu ergänzt.")]},
    "MRK-004-011-01": {
        "DE": [("Laut der automatischen Zuordnung lesen Sinaiticus und Vaticanus (4. Jh.) den kürzeren Text. Alexandrinus, Washingtonianus "
                "und Ephraemi (4./5. Jh.) sind R2 zugeordnet, haben nach ihrem Wortlaut aber nur die Umstellung (δέδοται vor τὸ μυστήριον) "
                "ohne «zu erkennen»; γνῶναι selbst hat von den erfassten Handschriften nur Bezae (um 400 bzw. 5. Jh.).",
                "Nach den CNTR-Transkriptionen lesen Sinaiticus und Vaticanus (4. Jh.) den kürzeren Text. Alexandrinus und Washingtonianus "
                "haben nur die Umstellung (δέδοται vor τὸ μυστήριον) ohne «zu erkennen»; γνῶναι selbst hat von den erfassten Handschriften "
                "nur Bezae (um 400 bzw. 5. Jh.). In Ephraemi ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig läsed de Sinaiticus und de Vaticanus (4. Jh.) de chürzer Text. De Alexandrinus, de "
                    "Washingtonianus und de Ephraemi sind R2 zueordnet, händ aber nach irem Wortluut nu d Umstellig ohni «z erchänne»; "
                    "γνῶναι sälber hät vo de erfasste Handschrifte nu de Bezae (um 400 bzw. 5. Jh.).",
                    "Nach de CNTR-Transkriptione läsed de Sinaiticus und de Vaticanus (4. Jh.) de chürzer Text. De Alexandrinus und de "
                    "Washingtonianus händ nu d Umstellig ohni «z erchänne»; γνῶναι sälber hät vo de erfasste Handschrifte nu de Bezae (um "
                    "400 bzw. 5. Jh.). Im Ephraemi isch de entscheidend Wortluut nu ergänzt.")]},
    "MRK-009-029-01": {
        "DE": [("Laut der automatischen Zuordnung haben Sinaiticus und Vaticanus (4. Jh.) den kurzen Text, Alexandrinus, Ephraemi, Bezae und "
                "Washingtonianus den Zusatz (Washingtonianus ohne «und»). 𝔓45 (3. Jh.) wird dem Zusatz zugeordnet; dort sind aber gerade "
                "«und Fasten» als ergänzt markiert, die Stelle ist also nicht sicher erhalten.",
                "Laut der automatischen Zuordnung haben Sinaiticus und Vaticanus (4. Jh.) den kurzen Text, Alexandrinus, Ephraemi, Bezae und "
                "Washingtonianus den Zusatz. In 𝔓45 (3. Jh.) sind gerade die Worte «und Fasten» nur ergänzt.")],
        "GSW-ZH": [("Nach de automatische Zueornig händ de Sinaiticus und de Vaticanus (4. Jh.) de churz Text, de Alexandrinus, de Ephraemi, "
                    "de Bezae und de Washingtonianus de Zuesatz. 𝔓45 (3. Jh.) wird em Zuesatz zueornet; dört sind aber grad «und Faschte» "
                    "als ergänzt markiert.",
                    "Nach de automatische Zueornig händ de Sinaiticus und de Vaticanus (4. Jh.) de churz Text, de Alexandrinus, de Ephraemi, "
                    "de Bezae und de Washingtonianus de Zuesatz. In 𝔓45 (3. Jh.) sind grad d Wort «und Faschte» nu ergänzt.")]},
    "MRK-015-027-01": {
        "DE": [(("In den CNTR-Transkriptionen von 01, 02, 03, 04 und 05 fehlt Vers 28 (die automatische Zuordnung führt diese Handschriften "
                 "bei R1); bei 032 ist die Stelle nicht erhalten, 059 hat hier R1 mit teils beschädigtem bzw. ergänztem Wortlaut. Die "
                 "gedruckten Ausgaben, die den Vers enthalten, führen ihn als eigenen Vers; die Kollation zu 15,27 erfasst ihn deshalb nicht.",
                 "Nach den CNTR-Transkriptionen fehlt Vers 28 in 01, 02, 03, 04, 05 und 059; bei 032 ist die Stelle nicht erhalten. Den Vers "
                 "haben die Ausgaben RP, KJTR und Stephanus."),
                "Nach den CNTR-Transkriptionen fehlt Vers 28 in 01, 02, 03, 04 und 05; bei 032 ist die Stelle nicht erhalten, bei 059 ist "
                "der Übergang zu [[MRK.15.29]] beschädigt und zum Teil ergänzt. Den Vers haben die Ausgaben RP, KJTR und Stephanus.")],
        "GSW-ZH": [(("I de CNTR-Transkriptione vo 01, 02, 03, 04 und 05 fehlt de Vers 28; bi 032 isch d Stell nöd erhalte. Di druckte Usgabe "
                     "mit em Vers füered en als eigete Vers; d Kollation zu 15,27 erfasst en drum nöd.",
                     "Nach de CNTR-Transkriptione fehlt de Vers 28 in 01, 02, 03, 04, 05 und 059; bi 032 isch d Stell nöd erhalte. De Vers "
                     "händ d Usgabe RP, KJTR und Stephanus."),
                    "Nach de CNTR-Transkriptione fehlt de Vers 28 in 01, 02, 03, 04 und 05; bi 032 isch d Stell nöd erhalte, bi 059 isch de "
                    "Übergang zu [[MRK.15.29]] beschädiget und zum Teil ergänzt. De Vers händ d Usgabe RP, KJTR und Stephanus.")]},
    # Beschädigte Papyri nach den erhaltenen Buchstaben (2026-12-28)
    "JHN-019-006-01": {
        "DE": [("03, 032 und 𝔓90 ohne; 𝔓66 liest anders als beide erfassten Lesarten.",
                "03 und 032 ohne; 𝔓66 liest anders als beide erfassten Lesarten. 𝔓90 ist beschädigt, der erhaltene Rest passt eher zu «ihn».")],
        "GSW-ZH": [("03, 032 und 𝔓90 ohni; 𝔓66 lisst anders.",
                "03 und 032 ohni; 𝔓66 lisst anders. 𝔓90 isch beschädiget, de erhalteni Räscht passt ender zu «en».")]},
    "JHN-019-007-01": {
        "DE": [("02 mit ihm; 𝔓90 liest anders als beide erfassten Lesarten.",
                "02 mit ihm. In 𝔓90 ist der entscheidende Wortlaut nur ergänzt.")],
        "GSW-ZH": [("02 mit; 𝔓90 lisst anders.",
                "02 mit. In 𝔓90 isch de entscheidend Wortluut nu ergänzt.")]},
    "JHN-019-035-03": {
        "DE": [("lesen 01 (Erstschrift), 03 und 𝔓66 πιστεύητε, die Korrektur in 01 sowie 02 und 032 πιστεύσητε.",
                "lesen 01 (Erstschrift) und 03 πιστεύητε, die Korrektur in 01 sowie 02 und 032 πιστεύσητε. In 𝔓66 fehlen die entscheidenden Buchstaben.")],
        "GSW-ZH": [("läsed 01 (Erschtschrift), 03 und 𝔓66 πιστεύητε, d Korrektur in 01 sowie 02 und 032 πιστεύσητε.",
                "läsed 01 (Erschtschrift) und 03 πιστεύητε, d Korrektur in 01 sowie 02 und 032 πιστεύσητε. In 𝔓66 fehled di entscheidende Buechstabe.")]},
    "LUK-006-048-01": {
        "DE": [("; 𝔓45 liest hier anders (beschädigt).",
                ". In 𝔓45 ist der entscheidende Wortlaut nur ergänzt.")]},
    "MAT-016-011-01": {
        "DE": [("lesen 01 und 03 den Plural, 04, 032 und 05 den Singular.",
                "lesen 01, 03 und 04 den Plural, 032 und 05 den Singular.")],
        "GSW-ZH": [("läsed 01 und 03 d Mehrzahl, 04, 032 und 05 d Einzahl.",
                "läsed 01, 03 und 04 d Mehrzahl, 032 und 05 d Einzahl.")]},
    "MRK-007-004-02": {
        "DE": [("; 𝔓45 (3. Jh.) wird «waschen» zugeordnet, ist an der Stelle aber beschädigt und teilweise ergänzt.",
                ". In 𝔓45 (3. Jh.) fehlen die entscheidenden Buchstaben.")],
        "GSW-ZH": [("; 𝔓45 (3. Jh.) wird «wäsche» zueornet, isch a dere Stell aber beschädiget und zum Teil ergänzt.",
                ". In 𝔓45 (3. Jh.) fehled di entscheidende Buechstabe.")]},
}
# Sätze in Übersetzungsentscheiden und Übersetzungsnotizen, die durch die Berichtigung überholt sind: ((Kapitel, …), Schicht, Feld, alt, neu)
SAETZE = [
    (("JHN-006", "JHN-007"), "DE", "translation_notes",
     " Wo Transkription und automatische Zuordnung auseinandergehen ([[JHN.6.40]], [[JHN.7.39]], [[JHN.7.46]]), ist das bei der Alternative vermerkt.", ""),
    (("JHN-013",), "DE", "decisions",
     "02, 04 und 05 haben nach der automatischen Zuordnung ἑαυτῷ «in sich selbst»; 032 hat im erfassten Wortlaut ebenfalls εαυτω, ist aber als «liest "
     "anders» geführt.",
     "Nach den CNTR-Transkriptionen haben 02, 05, 032 und 04 (dort ergänzt) ἑαυτῷ «in sich selbst»."),
    (("LUK-005", "LUK-006", "LUK-007", "LUK-008"), "DE", "translation_notes",
     ("Wo die Zuordnung offensichtlich fehlgeht (Abkürzungen der Gottes- und Jesusnamen, andere Wortfolge), ist das bei der Alternative vermerkt.",
      "Wo die Zuordnung offensichtlich fehlgeht (andere Wortfolge), ist das bei der Alternative vermerkt."),
     "Wo Zuordnung und Wortlaut auseinandergehen, gilt der Wortlaut."),
    (("LUK-009", "LUK-010", "LUK-011", "LUK-012"), "DE", "translation_notes",
     ("Wo beide abweichen, ist das gesagt: Die automatische Zuordnung erkennt Zahlzeichen (οβʹ = 72 in [[LUK.10.1]] und [[LUK.10.17]]) und die "
      "Abkürzungen der Gottes- und Jesusnamen ([[LUK.10.39]]) nicht zuverlässig.",
      "Wo beide abweichen, ist das gesagt."),
     "Wo beide abweichen, gilt der erfasste Wortlaut."),
    (("MAT-001", "MAT-002"), "DE", "translation_notes",
     (" In [[MAT.1.18]] (Ἰησοῦ) und [[MAT.2.17]] (05) widerspricht die automatische Zuordnung den CNTR-Transkriptionen; die Alternativen "
      "benennen das.",
      " In [[MAT.2.17]] (05) widerspricht die automatische Zuordnung der CNTR-Transkription; die Alternative benennt das."), ""),
    (("MAT-001", "MAT-002"), "GSW-ZH", "translation_notes",
     (" I [[MAT.1.18]] und [[MAT.2.17]] widerspricht d automatisch Zueornig de Transkriptione; d Alternative säged das.",
      " I [[MAT.2.17]] widerspricht d automatisch Zueornig de Transkription; d Alternative seit das."), ""),
    (("MAT-003", "MAT-004"), "DE", "translation_notes",
     "Wo die Zuordnung dem erfassten Wortlaut oder den Sigla des Apparats widerspricht, ist das bei der Alternative benannt ([[MAT.4.12]], "
     "[[MAT.4.23]]); massgeblich für die Ausgaben sind",
     "Massgeblich für die Ausgaben sind"),
    (("MAT-003",), "DE", "decisions",
     "Laut der automatischen Zuordnung lesen 032 und 04 mit Artikeln; 01 und 03 sind als «liest anders» geführt, haben im erfassten Wortlaut aber "
     "πνεῦμα θεοῦ ohne Artikel (als Kürzel).",
     "Nach den CNTR-Transkriptionen lesen 04 und 032 mit Artikeln, 01 und 03 πνεῦμα θεοῦ ohne Artikel (alle als Kürzel)."),
    (("MAT-012",), "DE", "translation_notes",
     "Widerspricht die Zuordnung den Sigla des SBLGNT-Apparats (in Kapitel 12 bei RP in [[MAT.12.32]], bei WH in [[MAT.12.31]]), gilt der Apparat; die "
     "Unsicherheit ist bei der Alternative genannt.",
     "Widerspricht die Zuordnung den Sigla des SBLGNT-Apparats, gilt der Apparat; in Kapitel 12 stimmen die Ausgaben WH und RP überein."),
    (("MAT-013",), "DE", "translation_notes",
     " In [[MAT.13.45]] führt die automatische Zuordnung 032 und 04 bei der Lesart ohne ἀνθρώπῳ, obwohl dort nach den Transkriptionen die Abkürzung "
     "ανω steht; die Unsicherheit ist in decisions benannt.", ""),
    (("MAT-013",), "DE", "decisions",
     "Laut der automatischen Zuordnung lassen auch 01 (Erstschrift), 03, 032 und 04 das Wort aus; nach den CNTR-Transkriptionen steht in 032 und 04 "
     "jedoch die Abkürzung ανω (ἀνθρώπῳ), die die Zuordnung offenbar nicht erkannt hat. Die Korrektur von 01 und 05 haben das Wort.",
     "Nach den CNTR-Transkriptionen fehlt das Wort auch in 01 (Erstschrift) und 03; 04 und 032 (beide mit der Abkürzung ανω), 05 und die Korrektur "
     "von 01 haben es."),
    (("MAT-013",), "GSW-ZH", "decisions",
     "Zur automatische Zueornig vo de Handschrifte lueg d hochtüütschi Entscheidig.",
     "Nach de CNTR-Transkriptione fehlt ἀνθρώπῳ in 01 (Erschtschrift) und 03; 04, 05, 032 und d Korrektur in 01 händ s."),
    (("MAT-016", "MAT-017"), "DE", "translation_notes",
     " Die automatische Zuordnung führt 032 dagegen bei der Auslassung; die Alternative benennt den Widerspruch.", ""),
    (("MAT-016",), "DE", "decisions", " Die automatische Zuordnung führt 032 dagegen bei der Auslassung.", ""),
    (("MAT-016",), "GSW-ZH", "decisions", " D automatisch Zueornig füert 032 aber bi de Uslassig.", ""),
    (("MAT-022", "MAT-023"), "DE", "translation_notes",
     ("Wo sie den Sigla des SBLGNT-Apparats widerspricht oder ihr erfasster Wortlaut der Zuordnung nicht entspricht (z. B. [[MAT.22.30]], "
      "[[MAT.23.12]]), ist das bei der Alternative vermerkt; es gilt der Apparat.",
      "Wo sie den Sigla des SBLGNT-Apparats widerspricht oder ihr erfasster Wortlaut der Zuordnung nicht entspricht (z. B. [[MAT.23.12]]), ist das "
      "bei der Alternative vermerkt; es gilt der Apparat."),
     "Für die Ausgaben gilt der SBLGNT-Apparat, für die Handschriften der Wortlaut der CNTR-Transkriptionen."),
    # Zweiter Durchgang
    (("MRK-014", "MRK-015", "MRK-016"), "DE", "translation_notes",
     "für 16,9–20 ist dort kein Text erfasst (die automatische Kollation führt diese Verse dort als «nicht erhalten», unterscheidet also nicht "
     "zwischen Auslassung und Verlust).", "16,9–20 fehlt dort."),
    (("MRK-014", "MRK-015", "MRK-016"), "DE", "translation_notes",
     "Die Kollation zu VAR-SBLGNTAPP-MRK-016-008-02 konnte die Zeugen keiner Lesart zuordnen; die Angaben hier stützen sich deshalb auf die "
     "Transkriptionen selbst.", "Die Angaben hier stützen sich auf die Transkriptionen selbst."),
    (("MAT-006", "MAT-007"), "DE", "translation_notes",
     "Wo die automatische Zuordnung unsicher ist (z. B. eine Korrektur im Vaticanus zu [[MAT.7.14]]), ist das bei der Alternative gesagt.",
     "Wo Zuordnung und Wortlaut auseinandergehen (z. B. bei einer Korrektur im Vaticanus zu [[MAT.7.14]]), gilt der Wortlaut."),
    (("MAT-016", "MAT-017"), "DE", "translation_notes",
     " Die automatische Zuordnung ordnet dort alle Zeugen dem kurzen Text zu, weil sie nur bis zum Ende von [[MAT.17.20]] vergleicht; es gilt der "
     "Apparat.", ""),
    (("MAT-018", "MAT-019"), "DE", "translation_notes", "gilt der Apparat (so bei [[MAT.18.11]]).", "gilt der Apparat."),
    (("MAT-024", "MAT-025"), "DE", "translation_notes",
     "wo die Zuordnung eine Handschrift keiner Lesart zuweist, ist das bei der Alternative vermerkt.",
     "wo die Zuordnung eine Handschrift keiner Lesart zuweist, nennt die Alternative den Wortlaut."),
    (("MAT-026",), "DE", "translation_notes",
     "(mit automatischer Zuordnung der Handschriften; Unsicherheiten benennen die Alternativen)",
     "(Handschriften nach den CNTR-Transkriptionen)"),
    (("1JN-001", "1JN-002", "1JN-003", "1JN-004", "1JN-005", "2JN-001", "3JN-001"), "DE", "translation_notes",
     "Wo erfasster Wortlaut und automatische Zuordnung auseinandergehen, ist das in der Alternative vermerkt.",
     "Wo erfasster Wortlaut und automatische Zuordnung auseinandergehen, gilt der Wortlaut."),
    (("1JN-001", "1JN-002", "1JN-003", "1JN-004", "1JN-005", "2JN-001", "3JN-001"), "GSW-ZH", "translation_notes",
     "Wo erfasste Wortluut und automatischi Zueornig usenand gönd, isch das i de Alternative vermerkt.",
     "Wo erfasste Wortluut und automatischi Zueornig usenand gönd, gilt de Wortluut."),
]


def fruehere(alt):
    return (alt,) if isinstance(alt, str) else alt


def ersetze(text, alt, neu, wo):
    """Ersetzt alt (eine Fassung oder ein Tupel früherer Fassungen) durch neu und meldet, ob es etwas zu tun gab.
    Fehlen beide, stimmt die Tabelle nicht mehr mit den Daten überein."""
    for a in fruehere(alt):
        assert a not in neu, (wo, a[:60])
        if a in text:
            assert text.count(a) == 1, (wo, a[:60])
            return text.replace(a, neu), 1
    assert neu in text, (wo, fruehere(alt)[0][:60])
    return text, 0


def main():
    zahl = {"DE": [0, 0], "GSW-ZH": [0, 0]}   # geänderte Hinweise, geänderte Sätze
    for kapitel in sorted({v[:7] for v in N} | {k for ks, *_ in SAETZE for k in ks}):
        for schicht in ("DE", "GSW-ZH"):
            recs = {p: json.loads(p.read_text(encoding="utf-8"))
                    for p in sorted((ROOT / "data/translations").rglob(f"TRANS-{kapitel}-*-{schicht}-WORKING.json"))}
            for vid, je_schicht in N.items():
                if vid[:7] != kapitel or schicht not in je_schicht:
                    continue
                da = [a for r in recs.values() for a in r.get("alternatives", []) if a["reading"].startswith(f"VAR-SBLGNTAPP-{vid}:")]
                assert da, (vid, schicht)
                for a in da:   # mehrere, wenn sich die Lesart über mehrere Verse erstreckt (Mt 16,2–3)
                    neu = 0
                    for alt, ersatz in je_schicht[schicht]:
                        a["origin"][-1], n = ersetze(a["origin"][-1], alt, ersatz, (vid, schicht))
                        neu += n
                    zahl[schicht][0] += neu > 0
            for kapitelliste, s, feld, alt, ersatz in SAETZE:
                if kapitel not in kapitelliste or s != schicht:
                    continue
                roh = {p: json.dumps(r[feld], ensure_ascii=False) for p, r in recs.items()}
                da = [p for p in recs if ersatz in roh[p] or any(a in roh[p] for a in fruehere(alt))]   # Lk 11 hat zwei Dateien, der Satz steht nur in einer
                assert da, (kapitel, schicht, feld, fruehere(alt)[0][:60])
                for p in da:
                    text, n = ersetze(roh[p], alt, ersatz, (kapitel, schicht, feld))
                    recs[p][feld] = json.loads(text)
                    zahl[schicht][1] += n
            for p, rec in recs.items():
                if _lib.write(p, rec):
                    print("neu", p.name)
    for schicht, (hinweise, saetze) in zahl.items():
        print(f"{schicht}: {hinweise} Hinweise und {saetze} Sätze geändert")


if __name__ == "__main__":
    main()
