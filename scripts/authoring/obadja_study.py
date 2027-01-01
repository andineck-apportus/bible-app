#!/usr/bin/env python3
"""Autorenwerkzeug: Obadja – Befunde, Deutungen, Grundsätze, Anwendungen, offene Fragen, Beziehungen, Hintergrund
(Abschnitte und Buch), Kapitel-Zusammenfassung, Kontext und Studie; jeweils mit Züritüütsch-Lokalisierung.

Aufruf: python3 scripts/authoring/obadja_study.py
KI-Entwurf (Claude) vom 2026-10-13 auf Wunsch von Andi Neck; keine fachliche Prüfung erfolgt.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

TAGS = ["TAG-OBADIAH"]
CONTEXT = {"id": "CTX-OBA-AFTER-587", "type": "context", "status": "draft", "tags": TAGS + ["TAG-UNCERTAINTY"],
           "period": {"from": -587, "to": -500, "era": "BCE", "approx": True}, "region": "Juda und Edom",
           "language_context": ["he"], "audience": "Judäer nach der Zerstörung Jerusalems durch die Babylonier",
           "note_de": "Die meisten Ausleger datieren das Buch bald nach 587/586 v. Chr.; frühere und spätere Ansetzungen werden ebenfalls vertreten."}

FINDINGS = [
 ("FIND-OBA-0001", "TU-OBA-001-001-021", "form",
  "Obadja ist mit 21 Versen das kürzeste Buch des Alten Testaments. Es richtet sich fast ganz gegen ein einziges Volk, Edom.",
  ["OBA.1.1-OBA.1.21"], "high", "Zählung nach dem Westminster Leningrad Codex.",
  "S Buech Obadja isch mit 21 Värs s chürzischt vom Alte Teschtamänt. Es richtet sich fascht ganz gäge es einzigs Volk, gäge Edom.",
  "Zellt nach em Westminster Leningrad Codex."),
 ("FIND-OBA-0002", "TU-OBA-001-001-004", "parallel_text",
  "Die Verse 1–5 stimmen teilweise wörtlich mit [[JER.49.14-JER.49.16]] und [[JER.49.9]] überein, dort ebenfalls in einem Wort gegen Edom.",
  ["OBA.1.1-OBA.1.5", "JER.49.9", "JER.49.14-JER.49.16"], "high", "Vergleich der hebräischen Texte; Reihenfolge und Einzelheiten weichen ab.",
  "D Värs 1–5 sind teilwiis wörtlich gliich wie [[JER.49.14-JER.49.16]] und [[JER.49.9]]; au deet isch es es Wort gäge Edom.",
  "Di hebräische Text mitenand vergliche; d Reihefolg und Einzelheite sind verschide."),
 ("FIND-OBA-0003", "TU-OBA-001-010-014", "repetition",
  "In den Versen 11–14 steht «Tag» zehnmal, meist als «am Tag …» mit einem Wort für Unheil (Unglück, Untergang, Not, Verderben). Dazwischen stehen acht Verbote «nicht …»: nicht zuschauen (zweimal), sich nicht freuen, nicht prahlen, nicht eindringen, nicht plündern, nicht auflauern, nicht ausliefern.",
  ["OBA.1.11-OBA.1.14"], "high", "Zählung nach den MACULA-Lemmata (Lemma «Tag» 10-mal in V. 11–14).",
  "I de Värs 11–14 staat zähmal «Tag», meischtens als «am Tag …» mit eme Wort für Unheil (Unglück, Undergang, Not, Verderbe). Dezwüsche stönd acht Verbot mit «nöd …»: nöd schadefroh zueluege (zweimal), sich nöd fröie, nöd prahle, nöd iidringe, nöd plündere, nöd uflaure, nöd uslifere.",
  "Zellt nach de MACULA-Lemmata (Lemma «Tag» 10-mal i V. 11–14)."),
 ("FIND-OBA-0004", "TU-OBA-001-015-018", "argument_structure",
  "[[OBA.1.15]] fasst das Gericht in einer Entsprechungsregel zusammen: «Wie du getan hast, wird dir getan werden». Was Edom nach V. 10–14 getan hat, fällt auf es zurück.",
  ["OBA.1.10-OBA.1.15"], "high", "Beobachtung am Wortlaut.",
  "[[OBA.1.15]] fasst s Gricht i ere Regle zäme: «Wie du s gmacht häsch, so wird s mit dir gmacht.» Was Edom nach V. 10–14 gmacht hät, fallt uf Edom zrugg.",
  "Beobachtig am Wortluut."),
 ("FIND-OBA-0005", "TU-OBA-001-001-021", "names",
  "Edom heisst auch «Esau» (siebenmal) und wird «deinem Bruder Jakob» gegenübergestellt ([[OBA.1.10]]; vgl. «deines Bruders» in [[OBA.1.12]]). Das erinnert an die Zwillingsbrüder Jakob und Esau ([[GEN.25.23-GEN.25.26]]); Esau gilt als Stammvater Edoms ([[GEN.36.1]]).",
  ["OBA.1.10", "OBA.1.12", "GEN.25.23-GEN.25.26", "GEN.36.1"], "high", "Beobachtung am Wortlaut.",
  "Edom heisst au «Esau» (sibemal) und wird «dim Brüeder Jakob» gägenübergstellt ([[OBA.1.10]]; vgl. «vo dim Brüeder» i [[OBA.1.12]]). Das erinneret a d Zwillingsbrüeder Jakob und Esau ([[GEN.25.23-GEN.25.26]]); de Esau gilt als Stammvatter vo Edom ([[GEN.36.1]]).",
  "Beobachtig am Wortluut."),
 ("FIND-OBA-0006", "TU-OBA-001-001-004", "argument_structure",
  "Edoms Selbstgespräch «Wer stürzt mich zu Boden?» ([[OBA.1.3]]) beantwortet Gott im nächsten Vers: «von dort stürze ich dich hinab» ([[OBA.1.4]]). Beide Male steht dasselbe hebräische Verb «hinabbringen».",
  ["OBA.1.3-OBA.1.4"], "high", "Beobachtung am Wortlaut (Verb ירד im Kausativstamm).",
  "Edom fröget sich sälber: «Wär holt mich uf de Bode abe?» ([[OBA.1.3]]). D Antwort git Gott im nöchschte Värs: «Vo deet hol ich dich abe» ([[OBA.1.4]]). Beidi Mal staat s gliich hebräisch Verb, «abebringe».",
  "Beobachtig am Wortluut (Verb ירד im Kausativstamm)."),
]

INTERPRETATIONS = [
 ("INT-OBA-0001", "TU-OBA-001-010-014", ["FIND-OBA-0003"],
  "Die Verse 11–14 meinen die Eroberung Jerusalems durch die Babylonier 587/586 v. Chr., bei der Edomiter nach anderen Stellen Partei gegen Juda ergriffen ([[PSA.137.7]]; [[LAM.4.21-LAM.4.22]]; [[EZK.25.12-EZK.25.14]]).",
  "probable", "Babylon wird im Buch nicht genannt.",
  ["Wer früh datiert, denkt an die Zeit Jorams: Edom fiel damals von Juda ab ([[2KI.8.20-2KI.8.22]]), und Jerusalem wurde von Philistern und Arabern überfallen ([[2CH.21.16-2CH.21.17]]).",
   "Die jüdische Überlieferung im Talmud setzt Obadja mit dem Hofbeamten Obadja zur Zeit Ahabs gleich ([[1KI.18.3-1KI.18.4]]) und datiert das Buch damit viel früher."],
  [],
  "D Värs 11–14 meined d Eroberig vo Jerusalem dur d Babylonier 587/586 v. Chr. Nach andere Stelle händ sich Edomiter debii gäge Juda gstellt ([[PSA.137.7]]; [[LAM.4.21-LAM.4.22]]; [[EZK.25.12-EZK.25.14]]).",
  "Babylon chunnt im Buech nöd vor.",
  ["Wär s Buech früe datiert, dänkt a d Ziit vom Joram: Dozmal isch Edom vo Juda abgfalle ([[2KI.8.20-2KI.8.22]]), und Philister und Araber händ Jerusalem überfalle ([[2CH.21.16-2CH.21.17]]).",
   "Di jüdisch Überliferig im Talmud setzt de Obadja mit em Hofbeamte Obadja us de Ziit vom Ahab gliich ([[1KI.18.3-1KI.18.4]]). Eso wär s Buech vil elter."],
  []),
 ("INT-OBA-0002", "TU-OBA-001-010-014", ["FIND-OBA-0003"],
  "Die Verbote «schau nicht …, freu dich nicht …» sind ein rhetorisches Mittel: Sie schildern, was Edom getan hat, so, als würde es noch davor gewarnt. Dadurch wird jede einzelne Tat vor Augen gestellt.",
  "probable", "Grammatisch sind es Verbote (אַל mit Jussiv); die Deutung als Rückblick stützt sich auf den Zusammenhang ([[OBA.1.11]]; [[OBA.1.15]]).",
  ["Wer das Buch früh datiert, liest die Verse als Warnung vor einer Tat, die noch bevorsteht."],
  [("heb", "אַל", "nicht (Verbot)", "al")],
  "D Verbot «Lueg nöd …» und «Fröi dich nöd …» sind es rhetorischs Mittel: Si verzelled, was Edom gmacht hät, aber eso, wie wänn me s no devor warne würd. Eso gseht me jedi einzelni Tat vor sich.",
  "Grammatisch sind s Verbot (אַל mit Jussiv); d Düütig als Rückblick stützt sich uf de Zämehang ([[OBA.1.11]]; [[OBA.1.15]]).",
  ["Wär s Buech früe datiert, list d Värs als Warnig vor ere Tat, wo erscht no chunnt."],
  ["nöd (Verbot)"]),
 ("INT-OBA-0003", "TU-OBA-001-015-018", ["FIND-OBA-0004", "FIND-OBA-0005"],
  "Edom steht im Buch nicht nur für ein Nachbarvolk, sondern beispielhaft für alle Nationen, die am Tag JHWHs gerichtet werden ([[OBA.1.15-OBA.1.16]]). Spätere jüdische Ausleger haben «Edom» auf Rom bezogen.",
  "possible", "Der Übergang von Edom zu allen Nationen in V. 15 kann auch eine spätere Erweiterung des Buches sein.",
  ["Andere betonen, dass das Buch konkret bleibt: Es geht um die Schuld eines bestimmten Nachbarn an einem bestimmten Tag."],
  [("heb", "יוֹם יְהוָה", "Tag JHWHs", "jom JHWH")],
  "Edom staat im Buech nöd nur für es Nachbervolk. Es isch es Biispil für alli Natione, wo am Tag vo JHWH grichtet wärded ([[OBA.1.15-OBA.1.16]]). Spöteri jüdischi Usleger händ «Edom» uf Rom bezoge.",
  "Dass es i V. 15 vo Edom zu allne Natione überegaat, cha au e spöteri Erwiiterig vom Buech sii.",
  ["Anderi betoned, dass s Buech konkret bliibt: Es gaat um d Schuld vomene bestimmte Nachber amene bestimmte Tag."],
  ["Tag vo JHWH"]),
 ("INT-OBA-0004", "TU-OBA-001-019-021", ["FIND-OBA-0004"],
  "Der Schluss «die Königsherrschaft wird JHWH gehören» ([[OBA.1.21]]) stellt die Rückgewinnung des Landes unter Gottes Herrschaft: Ziel ist nicht Israels Vorherrschaft, sondern dass Gott König ist.",
  "possible", "Die Verse 19–21 beschreiben zugleich eine Ausdehnung des Landes und ein Gericht über Esau.",
  ["Kritische Stimmen sehen in den Versen einen Ausdruck nationaler Hoffnung und Vergeltung, der nicht durch den letzten Satz entschärft wird."],
  [("heb", "מְלוּכָה", "Königsherrschaft", "melucha")],
  "Israel überchunnt s Land zrugg, aber am Schluss staat: «D Chönigsherrschaft wird JHWH ghöre» ([[OBA.1.21]]). S Ziil isch also nöd, dass Israel über anderi herrscht, sondern dass Gott Chönig isch.",
  "D Värs 19–21 reded zuegliich devo, dass s Land grösser wird und dass de Esau grichtet wird.",
  ["Kritischi Stimme gsehnd i dene Värs nationali Hoffnig und Vergeltig, und de letscht Satz macht das für si nöd milder."],
  ["Chönigsherrschaft"]),
]

PRINCIPLES = [
 ("PRIN-OBA-0001", ["FIND-OBA-0003", "INT-OBA-0002"],
  "Wer bei der Not eines Nahestehenden zuschaut, sich freut oder davon profitiert, ist nicht unbeteiligt: «… warst auch du wie einer von ihnen» ([[OBA.1.11]]).", "probable",
  "Wär zueluegt, wänn öpper Nöchs i de Not isch, sich drüber fröit oder devo profitiert, isch nöd unbeteiligt: «Da bisch au du gsii wien eine vo ine» ([[OBA.1.11]])."),
 ("PRIN-OBA-0002", ["FIND-OBA-0006"],
  "Übermut und das Gefühl, unangreifbar zu sein, sind keine Sicherheit ([[OBA.1.3-OBA.1.4]]).", "probable",
  "Übermuet und s Gfühl, dass eim niemer öppis cha aatue, sind kei Sicherheit ([[OBA.1.3-OBA.1.4]])."),
]
APPLICATIONS = [
 ("APP-OBA-0001", "PRIN-OBA-0001",
  "Heute kann das heissen: Schadenfreude über das Unglück anderer, auch in sozialen Medien, und schweigendes Zuschauen bei Unrecht in der Nachbarschaft oder unter Bekannten sind nicht harmlos.",
  "Obadja spricht von Völkern im Krieg; der Text lässt sich nicht einfach auf persönliche Beziehungen übertragen. Er darf auch nicht dazu dienen, heutige Völker als «Edom» zu brandmarken oder Rache zu rechtfertigen.",
  "Hüt cha das heisse: Schadefröid über s Unglück vo andere isch nöd harmlos, au i de soziale Medie nöd. Und es isch au nöd harmlos, wänn me bi Unrächt i de Nachberschaft oder under Bekannte schwiigt und nur zueluegt.",
  "De Obadja redt vo Völker im Chrieg; das cha me nöd eifach uf persönlichi Beziehige übertrage. Me darf de Text au nöd bruuche, zum hütigi Völker als «Edom» brandmarke oder Raach rächtfertige."),
 ("APP-OBA-0002", "PRIN-OBA-0002",
  "Wer sich sicher fühlt, weil er stark, reich oder gut vernetzt ist, kann sich an Edom erinnern: Gerade die Verbündeten haben es getäuscht ([[OBA.1.7]]).",
  "Das ist eine Übertragung; der Text spricht vom Gericht Gottes über ein Volk, nicht von Lebensklugheit.",
  "Wär sich sicher fühlt, wil er starch, riich oder guet vernetzt isch, cha a Edom dänke: Grad di eigene Verbündete händ s tüüscht ([[OBA.1.7]]).",
  "Das isch en Übertragig; im Text gaat s um s Gricht vo Gott über es Volk, nöd um Läbesklugheit."),
]
QUESTIONS = [
 ("QUESTION-OBA-0001", "TU-OBA-001-001-021", "Wann ist das Buch Obadja entstanden?",
  "Meist wird es bald nach 587/586 v. Chr. angesetzt; vertreten werden aber auch das 9. Jahrhundert v. Chr. und eine spätere Bearbeitung in persischer Zeit.",
  "Wänn isch s Buech Obadja entstande?",
  "Meischtens seit me: bald nach 587/586 v. Chr. Es git aber au Stimme für s 9. Jahrhundert v. Chr. und für e spöteri Bearbeitig i de persische Ziit."),
 ("QUESTION-OBA-0002", "TU-OBA-001-001-004", "Hat Obadja aus Jeremia 49 geschöpft, Jeremia aus Obadja, oder beide aus einem älteren Spruch gegen Edom?",
  "Alle drei Möglichkeiten werden vertreten; der Wortlaut allein entscheidet die Frage nicht.",
  "Hät de Obadja us em Jeremia 49 gschöpft, de Jeremia us em Obadja, oder händ beidi en eltere Spruch gäge Edom kännt?",
  "Es git Stimme für alli drü Möglichkeite; us em Wortluut elei cha me s nöd entscheide."),
]
RELATIONS = [
 ("REL-OBA-0001", "TU-OBA-001-001-004", "JER.49.14-JER.49.16", "parallel_text", "high"),
 ("REL-OBA-0002", "TU-OBA-001-005-009", "JER.49.9-JER.49.10", "parallel_text", "high"),
 ("REL-OBA-0003", "TU-OBA-001-010-014", "PSA.137.7", "same_event", "probable"),
 ("REL-OBA-0004", "TU-OBA-001-001-021", "GEN.25.19-GEN.25.34", "background", "high"),
 ("REL-OBA-0005", "TU-OBA-001-015-018", "JOL.2.32", "parallel_text", "probable"),
 ("REL-OBA-0006", "TU-OBA-001-001-021", "AMO.9.12", "canonical_context", "probable"),
]

BACKGROUND = [
 ("BG-OBA-0001", "TU-OBA-001-001-004", "OBA.1.3", "CTX-OBA-AFTER-587", "probable", "Edom und seine Felsen",
  "Edom lag südöstlich des Toten Meeres in einem Bergland aus rotem Sandstein mit schwer zugänglichen Höhen; Hauptstadt war Bozra. Durch das Land führten Handelswege. Die Lage galt als sicher, daran knüpft «der du in den Klüften des Felsens wohnst» an.",
  "Ob mit «Sela» ein bestimmter Ort gemeint ist, ist offen. Vorgeschlagen werden die edomitische Siedlung auf dem Umm el-Biyara im Talkessel des späteren Petra und es-Sela bei Bozra; Petra selbst ist eine jüngere Gründung der Nabatäer.",
  ["OBA.1.3", "GEN.36.33", "JER.49.13"], [], [("heb", "סֶלַע", "Fels; vielleicht Ortsname Sela", "sela")],
  "Edom und sini Felse",
  "Edom isch südöschtlich vom Tote Meer gläge, imene Bärgland us rotem Sandstei, wo me schwär ufechunnt; d Hauptstadt isch Bozra gsii. Dur s Land händ Handelswäg gfüert. D Lag hät als sicher gulte, und uf das spilt «Du wohnsch i de Chlüft vom Fels» aa.",
  "Öb mit «Sela» en bestimmte Ort gmeint isch, isch offe. Vorgschlage wärded di edomitisch Siidlig uf em Umm el-Biyara im Talkessel vom spötere Petra und es-Sela bi Bozra; Petra sälber händ d Nabatäer erscht spöter gründet.", ["Fels; villicht Ortsname Sela"]),
 ("BG-OBA-0002", "TU-OBA-001-010-014", "OBA.1.11", "CTX-OBA-AFTER-587", "probable", "Edom und der Untergang Jerusalems",
  "Als die Babylonier 587/586 v. Chr. Jerusalem eroberten, standen die Edomiter nach mehreren biblischen Stellen auf der Seite der Sieger ([[PSA.137.7]]; [[EZK.35.10-EZK.35.15]]). Danach siedelten Edomiter im Süden Judas; das Gebiet hiess später Idumäa. Eine Tonscherbe aus der judäischen Festung Arad warnt schon vor 587 davor, dass «Edom kommen» könnte.",
  "Wie weit sich Edom aktiv an der Eroberung beteiligte, lässt sich ausserhalb der Bibel nicht nachweisen.",
  ["PSA.137.7", "EZK.35.10-EZK.35.15", "LAM.4.21-LAM.4.22"], ["Arad-Ostrakon 24 (um 600 v. Chr.)"], [],
  "Edom und de Undergang vo Jerusalem",
  "Wo d Babylonier 587/586 v. Chr. Jerusalem eroberet händ, sind d Edomiter nach mehrere biblische Stelle uf de Siite vo de Sieger gstande ([[PSA.137.7]]; [[EZK.35.10-EZK.35.15]]). Nachane händ sich Edomiter im Süde vo Juda aagsidlet; s Gebiet hät spöter Idumäa gheisse. Scho vor 587 warnt e Tonschärbe us de judäische Feschtig Arad devor, dass «Edom chönnt choo».",
  "Wie fescht Edom sälber bi de Eroberig mitgmacht hät, cha me usserhalb vo de Bible nöd nachwiise.", []),
 ("BG-OBA-0003", "TU-OBA-001-005-009", "OBA.1.8", "CTX-OBA-AFTER-587", "high", "Die Weisheit Edoms und Teman",
  "Edom war für seine Weisheit bekannt ([[JER.49.7]]); Elifas, einer der Freunde Hiobs, stammt aus Teman ([[JOB.2.11]]). Teman ist ein Landesteil oder eine Sippe Edoms ([[GEN.36.11]]) und steht in V. 9 für das ganze Land. Darauf spielt die Drohung an, die Weisen Edoms zu vernichten.",
  None, ["JER.49.7", "JOB.2.11", "GEN.36.11"], [], [],
  "D Wiisheit vo Edom und Teman",
  "Edom isch für sini Wiisheit bekannt gsii ([[JER.49.7]]); de Elifas, eine vo de Fründe vom Hiob, chunnt us Teman ([[JOB.2.11]]). Teman isch en Landesteil oder e Sippe vo Edom ([[GEN.36.11]]) und staat i V. 9 für s ganz Land. Uf die Wiisheit spilt d Drohig aa: JHWH wott di wiise Lüüt in Edom vernichte.",
  None, []),
 ("BG-OBA-0004", "TU-OBA-001-015-018", "OBA.1.16", "CTX-OBA-AFTER-587", "high", "Der Becher des Gerichts",
  "«Trinken» ist bei den Propheten ein Bild für das Gericht: Gott reicht den Nationen einen Becher, den sie leeren müssen ([[JER.25.15-JER.25.29]]); auch Edom wird ihn trinken ([[LAM.4.21]]). «Ihr» in V. 16 kann Juda meinen, das den Becher schon getrunken hat, oder Edom, das auf dem Zion gefeiert hat.",
  "Wer mit «ihr» gemeint ist, ist umstritten.",
  ["JER.25.15-JER.25.29", "LAM.4.21"], [], [],
  "De Bächer vom Gricht",
  "«Trinke» isch bi de Prophete es Bild für s Gricht: Gott git de Natione en Bächer, und si müend en leertrinke ([[JER.25.15-JER.25.29]]); au Edom wird drus trinke ([[LAM.4.21]]). «Ir» i V. 16 cha Juda meine, wo de Bächer scho trunke hät, oder Edom, wo uf em Zion gfiiret hät.",
  "Wär mit «ir» gmeint isch, isch umstritte.", []),
 ("BG-OBA-0005", "TU-OBA-001-019-021", "OBA.1.20", "CTX-OBA-AFTER-587", "possible", "Verbannte in der Ferne: Sarepta und Sefarad",
  "Sarepta war eine phönizische Stadt bei Sidon ([[1KI.17.9]]). Wo Sefarad lag, ist unbekannt; es wird auch an Sardes in Westkleinasien gedacht, dessen Name in einer lydischen Inschrift ähnlich geschrieben wird. Seit der Spätantike (schon im aramäischen Targum) wurde «Sefarad» auf Spanien bezogen; daher heissen die spanisch-portugiesischen Juden «Sefarden».",
  "Die Gleichsetzung mit Sardes ist eine Vermutung.",
  ["1KI.17.9"], [], [("heb", "סְפָרַד", "Sefarad", "sefarad")],
  "Verbannti i de Färni: Sarepta und Sefarad",
  "Sarepta isch e phönizischi Stadt bi Sidon gsii ([[1KI.17.9]]). Wo Sefarad gläge isch, weiss me nöd; es wird au a Sardes im Weschte vo Chliiasie dänkt, wil de Name i ere lydische Inschrift ähnlich gschribe wird. Sit de Spätantike (scho im aramäische Targum) hät me «Sefarad» uf Spanie bezoge; drum heissed di spanisch-portugiesische Jude «Sefarde».",
  "Dass Sefarad und Sardes s Gliiche sind, isch e Vermuetig.", ["Sefarad"]),
 ("BG-OBA-BOOK-0001", None, "OBA", "CTX-OBA-AFTER-587", "probable", "Obadja: Name, Zeit und Platz im Buch der Zwölf",
  "Der Name Obadja bedeutet «Diener JHWHs»; über den Propheten selbst ist nichts bekannt. Meist wird das Buch bald nach der Zerstörung Jerusalems 587/586 v. Chr. angesetzt. Im hebräischen Buch der Zwölf steht es nach Amos, dessen Schluss Edom nennt ([[AMO.9.12]]); in der griechischen Bibel ist die Reihenfolge der ersten sechs Bücher anders.",
  "Die Datierung ist umstritten (siehe die offene Frage zum Buch).",
  ["AMO.9.12"], [], [("heb", "עֹבַדְיָה", "Obadja: «Diener JHWHs»", "owadja")],
  "Obadja: Name, Ziit und Platz im Buech vo de Zwölf",
  "De Name Obadja heisst «Diener vo JHWH»; über de Prophet sälber weiss me nüüt. Meischtens seit me, s Buech seig bald nach de Zerstörig vo Jerusalem 587/586 v. Chr. entstande. Im hebräische Buech vo de Zwölf staat s nach em Amos, wo am Schluss Edom nännt ([[AMO.9.12]]); i de griechische Bible isch d Reihefolg vo de erschte sächs Büecher anders.",
  "Vo wänn s Buech isch, isch umstritte (lueg di offe Frag zum Buech).", ["Obadja: «Diener vo JHWH»"]),
 ("BG-OBA-BOOK-0002", None, "OBA", "CTX-OBA-AFTER-587", "probable", "Was aus Edom wurde",
  "Im 4. Jahrhundert v. Chr. übernahmen die Nabatäer das alte Kerngebiet Edoms. Die Edomiter im Süden Judas, nun Idumäer genannt, wurden zwischen etwa 128 und 111 v. Chr. (die Datierung ist umstritten) vom hasmonäischen Herrscher Johannes Hyrkan unterworfen und zur Beschneidung gezwungen. Herodes der Grosse stammte aus einer idumäischen Familie. In der rabbinischen Literatur steht «Edom» später für Rom.",
  None, [], ["Flavius Josephus, Jüdische Altertümer 13,257–258"], [],
  "Was us Edom worde isch",
  "Im 4. Jahrhundert v. Chr. händ d Nabatäer s alt Kärngebiet vo Edom übernoo. D Edomiter im Süde vo Juda händ jetzt Idumäer gheisse. Öppe zwüsche 128 und 111 v. Chr. (d Datierig isch umstritte) hät si de hasmonäisch Herrscher Johannes Hyrkan underworfe und zur Beschniidig zwunge. De Herodes de Gross isch us ere idumäische Familie choo. I de rabbinische Literatur staat «Edom» spöter für Rom.",
  None, []),
]

SUMMARIES = [
 ("SUM-CH-OBA-001", "Ein Bote ruft die Nationen zum Kampf gegen Edom, und JHWH sagt dem hochmütigen Edom, das hoch im Felsen wohnt: «Von dort stürze ich dich hinab.» Edom wird ganz ausgeplündert und von seinen Verbündeten getäuscht, und JHWH wird die Weisen aus Edom vernichten. Der Grund ist die Gewalttat an seinem Bruder Jakob: Am Tag von Jerusalems Unglück stand Edom abseits und war wie die Fremden, und acht Verbote, immer wieder mit «am Tag …», reichen vom Zuschauen bis zum Ausliefern der Überlebenden. Nahe ist der Tag JHWHs über alle Nationen, an dem Edom geschieht, wie es getan hat; auf dem Berg Zion aber wird es Gerettete geben, das Haus Jakob wird Feuer und das Haus Esau Stroh. Israel wird das Land nach allen Seiten in Besitz nehmen, Retter werden auf den Berg Zion ziehen, und die Königsherrschaft wird JHWH gehören.",
  "En Bote rüeft d Natione zum Kampf gäge Edom, und JHWH seit em hochmüetige Edom, wo höch obe im Fels wohnt: «Vo deet hol ich dich abe.» Edom wird ganz usplünderet, sini Verbündete tüüsched s, und JHWH vernichtet di wiise Lüüt in Edom. De Grund isch d Gwalttat a sim Brüeder Jakob: Am Tag, wo s Unglück über Jerusalem choo isch, isch Edom abseits gstande und isch gsii wie di Frömde. Acht Verbot, immer wider mit «am Tag …», gönd vom Zueluege bis zum Uslifere vo de Überläbende. De Tag vo JHWH isch nöch, er chunnt über alli Natione, und wie s Edom gmacht hät, so wird s mit Edom gmacht; uf em Bärg Zion aber git s Gretteti, s Huus Jakob wird zum Füür und s Huus Esau zu Stroh. Israel nimmt s Land uf alli Siite in Bsitz, Retter ziehnd uf de Bärg Zion ufe, und d Chönigsherrschaft wird JHWH ghöre."),
]


def run():
    from _study import write_study
    write_study({"TAGS": TAGS, "CONTEXT": CONTEXT, "FINDINGS": FINDINGS, "INTERPRETATIONS": INTERPRETATIONS,
                 "PRINCIPLES": PRINCIPLES, "APPLICATIONS": APPLICATIONS, "QUESTIONS": QUESTIONS, "RELATIONS": RELATIONS,
                 "BACKGROUND": BACKGROUND, "SUMMARIES": SUMMARIES,
                 "STUDY": ("STUDY-OBA-0001", "Obadja: ganzes Buch als Muster (Hebräisch)", "TU-OBA-001-001-021",
                           ["TRANS-OBA-001-001-021-DE-WORKING", "TRANS-OBA-001-001-021-GSW-ZH-WORKING"],
                           ["Mundart muttersprachlich prüfen", "Textkritische Daten (Qumran, Septuaginta) aus freien Quellen ergänzen",
                            "Fachliche Prüfung der Deutungen und des Hintergrunds"])}, "Obadja")


if __name__ == "__main__":
    run()
