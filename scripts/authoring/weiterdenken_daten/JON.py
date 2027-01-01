"""Weiterdenken zu Jona (Entscheid Andi Neck 2026-10-28): Fragen zum Weiterdenken und «Wie man es gelesen hat» für alle
Abschnitte, Kapitel und das Buch. KI-Entwürfe ohne fachliche Prüfung; Quellen in frei zugänglichen Ausgaben nachgeschlagen
(source_check), soweit möglich. Jona 2 ist ein Gebet: dort auch Fragen zum Mitbeten.

Prüfvermerk (PROC-WEITERDENKEN@1.0, Schritte 3 und 4): Am 2026-10-29 von einer weiteren Instanz (getrennte KI-Prüfung,
Claude) gegen die hochdeutsche Arbeitsübersetzung geprüft: alle 29 Fragen und Hintergrundsätze (offen, nicht suggestiv,
am Text belegt, Zitate per Skript wörtlich verglichen, Stellenmarken), Mundart nach pruefe_mundart; Kernaussagen (gist_de)
der Kernanalysen gegen den Text;
Quellen von 2 der 5 Einträge «Wie man es gelesen hat» erneut
nachgeschlagen (Vermerk im source_check). Grenzen: nicht gegen den Urtext geprüft; Zitate aus Büchern ohne
Arbeitsübersetzung nicht verglichen; Mundart-Zitate nicht an die Mundart-Übersetzungsschicht angeglichen; keine fachliche
und keine muttersprachliche Prüfung durch eine Person."""
DATE = "2026-10-28"
PROCESS = "PROC-WEITERDENKEN@1.0"
TAGS = ["TAG-JONAH"]
AUTHORSHIP_DE = "KI-Entwurf (Claude) vom 2026-10-28 (Weiterdenken Jona, Entscheid Andi Neck); keine fachliche Prüfung."

REFLECTIONS = [
    # Buch
    {"id": "REFL-JON-0001", "subject": "SUM-BOOK-JON", "order": 1,
     "question_de": "Was würdest du Gott auf seine letzte Frage antworten?",
     "note_de": "Das Buch endet mit Gottes Frage an Jona ([[JON.4.11]]); eine Antwort Jonas wird nicht erzählt.",
     "gsw": {"question_de": "Was würdsch du Gott uf sini letscht Frag antworte?",
             "note_de": "Am Schluss vom Buech staat d Frag vo Gott a de Jona ([[JON.4.11]]); en Antwort vom Jona wird nöd verzellt."}},
    {"id": "REFL-JON-0002", "subject": "SUM-BOOK-JON", "order": 2,
     "question_de": "Wie verhalten sich die Fremden in diesem Buch – und wie der Prophet?",
     "note_de": "Die Seeleute beten und fürchten JHWH ([[JON.1.14-JON.1.16]]), Ninive kehrt um ([[JON.3.5]]) – Jona flieht und zürnt.",
     "gsw": {"question_de": "Wie verhalted sich d Frömde i däm Buech – und wie de Prophet?",
             "note_de": "D Matrose bätted und händ Ehrfurcht vor JHWH ([[JON.1.14-JON.1.16]]), Ninive chehrt um ([[JON.3.5]]) – de Jona flüchtet und isch wüetend."}},
    {"id": "REFL-JON-0003", "subject": "SUM-BOOK-JON", "order": 3,
     "question_de": "Ist das Buch eher eine ernste oder eine humorvolle Erzählung?",
     "note_de": "Ein Prophet flieht vor Gott aufs Meer, ein Fisch verschluckt ihn, sogar das Vieh trägt Sacktuch ([[JON.3.8]]).",
     "gsw": {"question_de": "Isch s Buech eher en ärnschti oder e luschtigi Gschicht?",
             "note_de": "En Prophet flüchtet vor Gott uf s Meer, en Fisch verschluckt en, sogar s Veh treit es Truurgwand ([[JON.3.8]])."}},
    # Kapitel
    {"id": "REFL-JON-0004", "subject": "SUM-CH-JON-001", "order": 1,
     "question_de": "Kann man vor Gott weglaufen?",
     "note_de": "Zweimal heisst es, Jona fliehe «weg vom Angesicht JHWHs» ([[JON.1.3]]); dabei geht es immer weiter hinab: nach Jafo, ins Schiff, in den Schiffsbauch, ins Meer.",
     "gsw": {"question_de": "Cha me vor Gott devoläufe?",
             "note_de": "Zweimal heisst s, de Jona heb wele flüchte, «wäg vo JHWH» ([[JON.1.3]]); debii gaat s immer wiiter abe: uf Jafo, is Schiff, in hinderschte Egge vom Schiff, is Meer."}},
    {"id": "REFL-JON-0005", "subject": "SUM-CH-JON-002", "order": 1,
     "question_de": "Passt Jonas Dankgebet zu seiner Lage im Bauch des Fisches?",
     "note_de": "Jona dankt, als wäre er schon gerettet ([[JON.2.6]]), und ist doch noch im Fisch ([[JON.2.1]]).",
     "gsw": {"question_de": "Passt s Dankgebät vom Jona zu sinere Lag im Buuch vom Fisch?",
             "note_de": "De Jona dankt, wie wänn er scho grettet wär ([[JON.2.6]]), und isch doch no im Fisch ([[JON.2.1]])."}},
    {"id": "REFL-JON-0006", "subject": "SUM-CH-JON-003", "order": 1,
     "question_de": "Hat Jona falsch prophezeit, wenn Ninive nicht umgestürzt wird?",
     "note_de": "Jona ruft: «Noch vierzig Tage, und Ninive wird umgestürzt!» ([[JON.3.4]]); dann reut Gott das Unheil ([[JON.3.10]]).",
     "gsw": {"question_de": "Hät de Jona falsch prophezeit, wänn Ninive nöd umgstürzt wird?",
             "note_de": "De Jona rüeft: «No vierzg Täg, dänn wird Ninive umgstürzt!» ([[JON.3.4]]); dänn röit Gott s Unheil ([[JON.3.10]])."}},
    {"id": "REFL-JON-0007", "subject": "SUM-CH-JON-004", "order": 1,
     "question_de": "Kann man jemandem Gottes Gnade missgönnen?",
     "note_de": "Jona sagt, er sei geflohen, weil er wusste, dass Gott gnädig und barmherzig ist ([[JON.4.2]]).",
     "gsw": {"question_de": "Cha me öpperem d Gnad vo Gott missgönne?",
             "note_de": "De Jona seit, er seig gflüchtet, wil er gwüsst heb, dass Gott gnädig und barmherzig isch ([[JON.4.2]])."}},
    # 1,1–3
    {"id": "REFL-JON-0008", "subject": "TU-JON-001-001-003", "order": 1,
     "question_de": "Warum flieht Jona?",
     "note_de": "Hier sagt der Text es nicht; Jona nennt seinen Grund erst am Ende ([[JON.4.2]]).",
     "gsw": {"question_de": "Wieso flüchtet de Jona?",
             "note_de": "Da seit s de Text nöd; de Jona nännt sin Grund erscht am Schluss ([[JON.4.2]])."}},
    {"id": "REFL-JON-0009", "subject": "TU-JON-001-001-003", "order": 2,
     "question_de": "Vor welchem Auftrag würdest du am liebsten davonlaufen?",
     "gsw": {"question_de": "Vor welem Uftrag würdsch du am liebschte devoläufe?"}},
    # 1,4–16
    {"id": "REFL-JON-0010", "subject": "TU-JON-001-004-016", "order": 1,
     "question_de": "Wie kann Jona schlafen, während alle anderen um ihr Leben kämpfen?",
     "note_de": "Die Seeleute schreien jeder zu seinem Gott, Jona liegt in tiefem Schlaf ([[JON.1.5]]); der Kapitän muss ihn wecken ([[JON.1.6]]).",
     "gsw": {"question_de": "Wie cha de Jona schlafe, während alli andere um ires Läbe kämpfed?",
             "note_de": "D Matrose schreied, jede zu sim Gott, und de Jona schlaft tüüf ([[JON.1.5]]); de Kapitän mues en wecke ([[JON.1.6]])."}},
    {"id": "REFL-JON-0011", "subject": "TU-JON-001-004-016", "order": 2,
     "question_de": "Warum zögern die Seeleute, Jona ins Meer zu werfen, obwohl er es selbst verlangt?",
     "note_de": "Sie rudern zuerst gegen den Sturm und bitten JHWH, kein unschuldiges Blut auf sie zu legen ([[JON.1.13-JON.1.14]]).",
     "gsw": {"question_de": "Wieso zögered d Matrose, de Jona is Meer z rüere, obwohl er s sälber verlangt?",
             "note_de": "Si legged sich zerscht gäge de Sturm i d Rueder und bitted JHWH, er söll keis unschuldigs Bluet über si bringe ([[JON.1.13-JON.1.14]])."}},
    {"id": "REFL-JON-0012", "subject": "TU-JON-001-004-016", "order": 3,
     "question_de": "Jona sagt, er fürchte JHWH, und am Ende fürchten die Seeleute JHWH – was heisst Fürchten bei den einen und bei den anderen?",
     "note_de": "Jona bekennt: «JHWH … fürchte ich» ([[JON.1.9]]); am Schluss heisst es von den Seeleuten: «Da fürchteten die Männer JHWH mit grosser Furcht» ([[JON.1.16]]).",
     "gsw": {"question_de": "De Jona seit, er heb Ehrfurcht vor JHWH, und am Schluss händ d Matrose Ehrfurcht vor JHWH – was heisst Ehrfurcht bi ihm, und was heisst si bi ine?",
             "note_de": "De Jona bekännt: «ich han Ehrfurcht vor JHWH» ([[JON.1.9]]); am Schluss heisst s vo de Matrose: «Da händ d Manne grossi Ehrfurcht vor JHWH überchoo» ([[JON.1.16]])."}},
    # 1,17
    {"id": "REFL-JON-0013", "subject": "TU-JON-001-017-017", "order": 1,
     "question_de": "Ist der Fisch eine Strafe oder eine Rettung?",
     "note_de": "Der Text sagt nur: «JHWH bestimmte einen grossen Fisch, um Jona zu verschlingen» ([[JON.1.17]]).",
     "gsw": {"question_de": "Isch de Fisch e Straf oder e Rettig?",
             "note_de": "De Text seit nur: «JHWH hät en grosse Fisch la choo, zum de Jona verschlucke» ([[JON.1.17]])."}},
    {"id": "REFL-JON-0014", "subject": "TU-JON-001-017-017", "order": 2,
     "question_de": "Was geschieht in drei Tagen, in denen äusserlich nichts geschieht?",
     "note_de": "Jona ist «drei Tage und drei Nächte» im Bauch des Fisches ([[JON.1.17]]).",
     "gsw": {"question_de": "Was passiert i drü Täg, wo vo usse gseh nüüt passiert?",
             "note_de": "De Jona isch «drü Täg und drü Nächt» im Buuch vom Fisch ([[JON.1.17]])."}},
    # 2,1–9 (Gebet)
    {"id": "REFL-JON-0015", "subject": "TU-JON-002-001-009", "order": 1,
     "question_de": "Wann hast du aus einer Tiefe heraus gerufen – und wer hat dich gehört?",
     "note_de": "Jona betet: «Ich rief aus meiner Not zu JHWH, und er antwortete mir» ([[JON.2.2]]).",
     "gsw": {"question_de": "Wänn häsch du scho us ere Tüüfi grüeft – und wär hät dich ghört?",
             "note_de": "De Jona bättet: «I minere Not han ich zu JHWH grüeft, und er hät mir Antwort gää» ([[JON.2.2]])."}},
    {"id": "REFL-JON-0016", "subject": "TU-JON-002-001-009", "order": 2,
     "question_de": "Welche Worte dieses Gebets könntest du mitbeten, welche nicht?",
     "note_de": "Das Gebet klagt («Verstossen bin ich aus deinen Augen», [[JON.2.4]]) und dankt («Die Rettung gehört JHWH», [[JON.2.9]]).",
     "gsw": {"question_de": "Weli Wort vo däm Gebät chönntsch du mitbätte, weli nöd?",
             "note_de": "S Gebät chlagt («Ich bi verstosse, wäg vo dine Auge», [[JON.2.4]]) und dankt («D Rettig ghört JHWH», [[JON.2.9]])."}},
    {"id": "REFL-JON-0017", "subject": "TU-JON-002-001-009", "order": 3,
     "question_de": "Warum sagt Jona nichts von seiner Flucht?",
     "note_de": "Im Gebet ist es JHWH, der ihn in die Tiefe geworfen hat ([[JON.2.3]]); von Schuld oder Ungehorsam spricht Jona nicht.",
     "gsw": {"question_de": "Wieso seit de Jona nüüt vo sinere Flucht?",
             "note_de": "Im Gebät isch es JHWH, won en i d Tüüfi gworfe hät ([[JON.2.3]]); vo Schuld oder Ungehorsam redt de Jona nöd."}},
    # 2,10
    {"id": "REFL-JON-0018", "subject": "TU-JON-002-010-010", "order": 1,
     "question_de": "Warum gehorcht der Fisch sofort, der Prophet aber nicht?",
     "note_de": "JHWH spricht zum Fisch, und der speit Jona aus ([[JON.2.10]]); Jona hatte auf JHWHs Wort die Flucht ergriffen ([[JON.1.3]]).",
     "gsw": {"question_de": "Wieso folget de Fisch sofort, de Prophet aber nöd?",
             "note_de": "JHWH redt zum Fisch, und dä spuckt de Jona uus ([[JON.2.10]]); de Jona aber isch uf s Wort vo JHWH hii gflüchtet ([[JON.1.3]])."}},
    {"id": "REFL-JON-0019", "subject": "TU-JON-002-010-010", "order": 2,
     "question_de": "Wie fühlt es sich an, nach einer Rettung wieder festen Boden unter den Füssen zu haben?",
     "gsw": {"question_de": "Wie fühlt sich s aa, wänn me nach ere Rettig wider feschte Bode under de Füess hät?"}},
    # 3,1–4
    {"id": "REFL-JON-0020", "subject": "TU-JON-003-001-004", "order": 1,
     "question_de": "Was bedeutet es, dass Gott Jona ein zweites Mal ruft?",
     "note_de": "Der Auftrag beginnt wörtlich wie der erste ([[JON.3.2]]; [[JON.1.2]]); ein Vorwurf fällt nicht.",
     "gsw": {"question_de": "Was bedüütet s, dass Gott de Jona zum zweite Mal rüeft?",
             "note_de": "De Uftrag fangt wörtlich gliich aa wie de erscht ([[JON.3.2]]; [[JON.1.2]]); en Vorwurf ghört me nöd."}},
    {"id": "REFL-JON-0021", "subject": "TU-JON-003-001-004", "order": 2,
     "question_de": "Warum ist Jonas Botschaft so kurz?",
     "note_de": "Im hebräischen Text sind es nur fünf Wörter ([[JON.3.4]]); von Umkehr oder Gnade sagt Jona nichts.",
     "gsw": {"question_de": "Wieso isch d Botschaft vom Jona so churz?",
             "note_de": "Im hebräische Text sind s nur föif Wörter ([[JON.3.4]]); vo Umkehr oder Gnad seit de Jona nüüt."}},
    # 3,5–10
    {"id": "REFL-JON-0022", "subject": "TU-JON-003-005-010", "order": 1,
     "question_de": "«Wer weiss, ob Gott umkehrt» – worauf hofft der König?",
     "note_de": "Der König weiss nicht, ob Gott sich erbarmt, und ruft trotzdem alle zur Umkehr auf ([[JON.3.8-JON.3.9]]).",
     "gsw": {"question_de": "«Wär weiss, villicht chehrt Gott um» – uf was hoffet de Chönig?",
             "note_de": "De Chönig weiss nöd, öb Gott sich erbarmet, und rüeft glich alli uuf, si söled umchehre ([[JON.3.8-JON.3.9]])."}},
    {"id": "REFL-JON-0023", "subject": "TU-JON-003-005-010", "order": 2,
     "question_de": "Kann Gott seine Meinung ändern?",
     "note_de": "«Da reute Gott das Unheil, das er angekündigt hatte» ([[JON.3.10]]) – derselbe Ausdruck wie in Jonas Klage ([[JON.4.2]]).",
     "gsw": {"question_de": "Cha Gott sini Meinig ändere?",
             "note_de": "«Da hät Gott s Unheil gröit, won er ine aagchündet hät» ([[JON.3.10]]) – de gliich Usdruck wie i de Chlag vom Jona ([[JON.4.2]])."}},
    {"id": "REFL-JON-0024", "subject": "TU-JON-003-005-010", "order": 3,
     "question_de": "Woran sieht Gott die Umkehr der Stadt?",
     "note_de": "«Gott sah ihre Taten, dass sie umkehrten von ihrem bösen Weg» ([[JON.3.10]]); der König nennt auch die Gewalttat an ihren Händen ([[JON.3.8]]).",
     "gsw": {"question_de": "Wora gseht Gott d Umkehr vo de Stadt?",
             "note_de": "«Gott hät gseh, was si gmacht händ: Si sind umgchehrt vo irem böse Wäg» ([[JON.3.10]]); de Chönig nännt au d Gwalttat, wo a ire Händ chläbt ([[JON.3.8]])."}},
    # 4,1–4
    {"id": "REFL-JON-0025", "subject": "TU-JON-004-001-004", "order": 1,
     "question_de": "Warum macht ausgerechnet Gottes Barmherzigkeit Jona so zornig?",
     "note_de": "Jona zitiert ein altes Bekenntnis: «ein gnädiger und barmherziger Gott …, langsam zum Zorn und reich an Treue» ([[JON.4.2]], vgl. [[EXO.34.6]]).",
     "gsw": {"question_de": "Wieso macht usgrächnet d Barmherzigkeit vo Gott de Jona so wüetend?",
             "note_de": "De Jona zitiert es alts Bekänntnis: «en gnädige und barmherzige Gott, langsam zum Zorn und riich a Tröii» ([[JON.4.2]], vgl. [[EXO.34.6]])."}},
    {"id": "REFL-JON-0026", "subject": "TU-JON-004-001-004", "order": 2,
     "question_de": "Was bewirkt eine Frage, wo man einen Vorwurf erwarten würde?",
     "note_de": "Gott fragt nur: «Ist es recht, dass du zornig bist?» ([[JON.4.4]]).",
     "gsw": {"question_de": "Was bewürkt e Frag, wo me en Vorwurf erwarte würd?",
             "note_de": "Gott fröget nur: «Isch es rächt, dass du wüetend bisch?» ([[JON.4.4]])."}},
    # 4,5–11
    {"id": "REFL-JON-0027", "subject": "TU-JON-004-005-011", "order": 1,
     "question_de": "Worauf wartet Jona in seiner Hütte vor der Stadt?",
     "note_de": "Er setzt sich östlich der Stadt hin, «bis er sähe, was in der Stadt geschehen würde» ([[JON.4.5]]).",
     "gsw": {"question_de": "Uf was wartet de Jona i sinere Hütte vor de Stadt?",
             "note_de": "Er setzt sich im Oschte vo de Stadt hii und wartet, «bis er gseht, was i de Stadt passiert» ([[JON.4.5]])."}},
    {"id": "REFL-JON-0028", "subject": "TU-JON-004-005-011", "order": 2,
     "question_de": "Warum erwähnt Gott am Schluss auch das viele Vieh?",
     "note_de": "Gottes letzte Worte nennen die Menschen, die rechts und links nicht unterscheiden können, «und dazu viel Vieh» ([[JON.4.11]]).",
     "gsw": {"question_de": "Wieso erwähnt Gott am Schluss au s vile Veh?",
             "note_de": "Di letschte Wort vo Gott nänned d Mänsche, wo rächts und links nöd chönd underscheide, und «so vil Veh» ([[JON.4.11]])."}},
    {"id": "REFL-JON-0029", "subject": "TU-JON-004-005-011", "order": 3,
     "question_de": "Wem gilt dein Mitleid – und wem gilt es nicht?",
     "note_de": "Gott vergleicht Jonas Mitleid mit dem Rizinus mit seinem eigenen Mitleid mit Ninive ([[JON.4.10-JON.4.11]]).",
     "gsw": {"question_de": "Wäm gilt dis Mitliid – und wäm gilt s nöd?",
             "note_de": "Gott vergliicht s Mitliid vom Jona mit em Rizinus mit sim eigene Mitliid mit Ninive ([[JON.4.10-JON.4.11]])."}},
]

RECEPTIONS = [
    {"id": "RCPT-JON-0001", "subject": "SUM-BOOK-JON", "tradition": "liturgy", "period_de": "seit der Spätantike, bis heute",
     "text_de": "Am Versöhnungstag (Jom Kippur) wird in der Synagoge am Nachmittag das ganze Buch Jona als Prophetenlesung vorgetragen; schon der Talmud nennt diesen Brauch. Das Buch erzählt dort von Umkehr und von Gottes Erbarmen.",
     "sources_de": ["Babylonischer Talmud, Megilla 31a"],
     "confidence": "high",
     "gsw": {"period_de": "sit de Spätantike, bis hüt",
             "text_de": "Am Versöhnigstag (Jom Kippur) list me i de Synagoge am Namittag s ganz Buech Jona als Prophetelesig vor; scho de Talmud nännt dä Bruuch. S Buech verzellt deet vo Umkehr und vom Erbarme vo Gott."}},
    {"id": "RCPT-JON-0002", "subject": "TU-JON-001-001-003", "tradition": "jewish", "period_de": "frühes Mittelalter",
     "text_de": "Der Midrasch Pirke de-Rabbi Elieser erklärt Jonas Flucht: Jona habe erlebt, dass Gott angekündigtes Unheil zurücknahm, und befürchtet, man werde ihn einen Lügenpropheten nennen; die Völker seien der Umkehr nahe. Darum sei er geflohen. Der Text selbst nennt den Grund erst in [[JON.4.2]].",
     "sources_de": ["Pirke de-Rabbi Elieser, Kapitel 10"],
     "confidence": "high",
     "gsw": {"period_de": "frües Mittelalter",
             "text_de": "De Midrasch Pirke de-Rabbi Elieser erchlärt d Flucht vom Jona: De Jona heb erläbt, dass Gott aagchündets Unheil zruggnoo hät, und heb Angscht ghaa, me säg ihm en Lügeprophet; d Völker seiged nöch a de Umkehr. Drum seig er gflüchtet. De Text sälber nännt de Grund erscht i [[JON.4.2]]."}},
    {"id": "RCPT-JON-0003", "subject": "TU-JON-004-005-011", "tradition": "church_fathers", "period_de": "um 403",
     "text_de": "Augustinus berichtet Hieronymus von einem Aufruhr in der Gemeinde von Oea (heute Tripolis): Als dort die neue lateinische Übersetzung des Hieronymus gelesen wurde, nannte sie die Pflanze über Jona «Efeu» statt des gewohnten «Kürbis», und die Gemeinde protestierte. Hieronymus verteidigte seine Wahl in seiner Antwort.",
     "sources_de": ["Augustinus, Brief 71,5 (an Hieronymus)", "Hieronymus, Brief an Augustinus (Augustinus, Brief 75)"],
     "confidence": "high",
     "gsw": {"period_de": "um 403",
             "text_de": "De Augustinus verzellt em Hieronymus vomene Ufruer i de Gmeind vo Oea (hüt Tripolis): Wo me deet di nöi latiinisch Übersetzig vom Hieronymus gläse hät, hät si d Pflanze über em Jona «Efeu» statt em gwohnte «Chürbis» gnännt, und d Gmeind hät protestiert. De Hieronymus hät sini Wahl i sinere Antwort verteidiget."}},
    {"id": "RCPT-JON-0004", "subject": "SUM-CH-JON-002", "tradition": "art", "period_de": "3.–4. Jahrhundert; 1508–1512",
     "text_de": "In der frühchristlichen Kunst, in Katakomben und auf Sarkophagen, ist Jona oft in einer Bildfolge zu sehen: ins Meer geworfen, vom Seeungeheuer verschlungen und ausgespien, unter der Laube ruhend – gelesen als Bild für Tod und Auferstehung (vgl. [[MAT.12.40]]). Michelangelo malt Jona mit dem grossen Fisch an die Decke der Sixtinischen Kapelle, über den Altar.",
     "sources_de": ["Jona-Szenen in den römischen Katakomben (z. B. Katakombe der Heiligen Marcellinus und Petrus)", "Michelangelo, Prophet Jona, Deckenfresko der Sixtinischen Kapelle, Vatikan"],
     "confidence": "high",
     "gsw": {"period_de": "3.–4. Jahrhundert; 1508–1512",
             "text_de": "I de früechrischtliche Kunscht, i Katakombe und uf Sarkophag, gseht me de Jona oft i ere Bilderfolg: is Meer grüert, vom Seeungheuer verschluckt und usgspuckt, under de Laube am Usrue – gläse als Bild für Tod und Uferstehig (vgl. [[MAT.12.40]]). De Michelangelo malt de Jona mit em grosse Fisch a d Decki vo de Sixtinische Kapelle, über de Altar."}},
    {"id": "RCPT-JON-0005", "subject": "SUM-CH-JON-001", "tradition": "literature", "period_de": "1851",
     "text_de": "In Herman Melvilles Roman «Moby-Dick» hält Pater Mapple in der Walfängerkapelle eine Predigt über Jona: über einen Menschen, der vor Gottes Auftrag flieht. Er folgert: Wer Gott gehorchen will, muss sich selbst ungehorsam sein.",
     "sources_de": ["Herman Melville, Moby-Dick, Kapitel 9 «The Sermon»"],
     "confidence": "high",
     "gsw": {"period_de": "1851",
             "text_de": "Im Roman «Moby-Dick» vom Herman Melville hät de Pater Mapple i de Kapelle vo de Walfänger e Predig über de Jona: über en Mänsch, wo vor em Uftrag vo Gott flüchtet. Er folgeret: Wär Gott wott folge, mues sich sälber nöd folge."}},
]

# Quellenprüfung (docs/QUELLENPRUEFUNG.md)
SOURCE_CHECKS = {
 "RCPT-JON-0001": {
  "date": "2026-10-29",
  "result": "confirmed",
  "method_de": "KI-Prüfung (Claude) vom 2026-10-29: Angaben mit Websuche in frei zugänglichen Textausgaben bzw. Nachschlagewerken nachgeschlagen; nur Fundstelle und eigene Zusammenfassung übernommen; keine fachliche Prüfung.",
  "checked": [
   {
    "source": "Babylonischer Talmud, Megilla 31a",
    "found_at": "https://steinsaltz.org/daf/megilla31/ (englische Übersetzung)",
    "finding_de": "Am Jom Kippur zur Mincha liest man Lev 18 und als Haftara das ganze Buch Jona."
   }
  ]
 },
 "RCPT-JON-0002": {
  "date": "2026-10-29",
  "result": "confirmed",
  "method_de": "KI-Prüfung (Claude) vom 2026-10-29: Angaben mit Websuche in frei zugänglichen Textausgaben bzw. Nachschlagewerken nachgeschlagen; nur Fundstelle und eigene Zusammenfassung übernommen; keine fachliche Prüfung.",
  "checked": [
   {
    "source": "Pirke de-Rabbi Elieser 10",
    "found_at": "https://torahinmotion.org/sites/default/files/Jonah%20NEW%20session%201%20handout.pdf (Quellenblatt mit Übersetzung)",
    "finding_de": "Jona flieht, weil er erlebt hat, dass Gott Unheil zurücknahm, und fürchtet, Lügenprophet genannt zu werden; die Völker seien der Umkehr nahe."
   }
  ]
 },
 "RCPT-JON-0003": {
  "date": "2026-10-29",
  "result": "confirmed",
  "method_de": "KI-Prüfung (Claude) vom 2026-10-29: Angaben mit Websuche in frei zugänglichen Textausgaben bzw. Nachschlagewerken nachgeschlagen; nur Fundstelle und eigene Zusammenfassung übernommen; keine fachliche Prüfung.",
  "checked": [
   {
    "source": "Augustinus, Brief 71,5",
    "found_at": "https://www.newadvent.org/fathers/1102071.htm",
    "finding_de": "Bericht über den Bischof von Oea und den Aufruhr wegen eines Wortes im Buch Jona in der Übersetzung des Hieronymus."
   },
   {
    "source": "Hieronymus an Augustinus (Augustinus, Brief 75)",
    "found_at": "https://www.newliturgicalmovement.org/2016/02/rioting-over-jonah.html (Darstellung mit Zitaten aus Brief 71 und 75)",
    "finding_de": "Strittig war «Kürbis» (Septuaginta, ältere lateinische Bibel) gegenüber «Efeu» (Hieronymus); Hieronymus verteidigt seine Wahl."
   }
  ]
 },
 "RCPT-JON-0004": {
  "date": "2026-10-29",
  "result": "confirmed",
  "method_de": "KI-Prüfung (Claude) vom 2026-10-29: Angaben mit Websuche in frei zugänglichen Textausgaben bzw. Nachschlagewerken nachgeschlagen; nur Fundstelle und eigene Zusammenfassung übernommen; keine fachliche Prüfung.",
  "checked": [
   {
    "source": "Jona in der frühchristlichen Kunst",
    "found_at": "https://friarmusings.com/2020/10/12/jonah-in-early-art/",
    "finding_de": "Jona-Szenen gehören zu den frühesten christlichen Bildern (Katakombe der Heiligen Marcellinus und Petrus, Sarkophage): Wurf ins Meer, Ausspeien, Ruhe unter der Laube; als Bild der Auferstehung verstanden."
   },
   {
    "source": "Michelangelo, Prophet Jona",
    "found_at": "https://en.wikipedia.org/wiki/Prophet_Jonah_(Michelangelo)",
    "finding_de": "Deckenfresko der Sixtinischen Kapelle, um 1508–1512, über dem Altar, mit grossem Fisch."
   }
  ]
 },
 "RCPT-JON-0005": {
  "date": "2026-10-29",
  "result": "confirmed",
  "method_de": "KI-Prüfung (Claude) vom 2026-10-29: Angaben mit Websuche in frei zugänglichen Textausgaben bzw. Nachschlagewerken nachgeschlagen; nur Fundstelle und eigene Zusammenfassung übernommen; keine fachliche Prüfung.",
  "checked": [
   {
    "source": "Herman Melville, Moby-Dick, Kapitel 9",
    "found_at": "https://etc.usf.edu/lit2go/42/moby-dick/634/chapter-9-the-sermon/",
    "finding_de": "Pater Mapple predigt über Jona; «And if we obey God, we must disobey ourselves»."
   }
  ]
 }
}
for _x in RECEPTIONS:
    _x["source_check"] = SOURCE_CHECKS[_x["id"]]

# Zweite Quellenprüfung durch eine weitere Instanz (2026-10-29)
RECHECK_DE = " Am 2026-10-29 von einer weiteren Instanz (getrennte KI-Prüfung, Claude) erneut nachgeschlagen; keine fachliche Prüfung."
RECHECKED = ["RCPT-JON-0001", "RCPT-JON-0003"]
RECHECK_EXTRA = {}
for _x in RECEPTIONS:
    if _x["id"] in RECHECKED:
        _sc = dict(_x["source_check"])
        _sc["method_de"] = _sc["method_de"] + RECHECK_DE
        if _x["id"] in RECHECK_EXTRA:
            _sc["checked"] = _sc["checked"] + [RECHECK_EXTRA[_x["id"]]]
        _x["source_check"] = _sc

# Prüfvermerk der Prüfrunde vom 2026-10-29 (getrennte Instanz; docs/WEITERDENKEN.md, Feld check)
CHECK = {"date": "2026-10-29", "by": "weitere Instanz (KI)", "limits_de": "Nicht gegen den Urtext geprüft, sondern gegen die hochdeutsche und die Mundart-Arbeitsübersetzung (Zitate per Skript wörtlich verglichen); Quellen der Rezeption nur in frei zugänglichen Ausgaben nachgeschlagen; keine fachliche und keine muttersprachliche Prüfung durch eine Person.", "process": "PROC-WEITERDENKEN@1.0"}
# in der Prüfung (oder bei der Zitat-Prüfung am selben Tag) berichtigt
CHECK_CORRECTED = ["RCPT-JON-0001", "RCPT-JON-0003", "REFL-JON-0002", "REFL-JON-0012", "REFL-JON-0013", "REFL-JON-0015", "REFL-JON-0020", "REFL-JON-0022", "REFL-JON-0023", "REFL-JON-0025", "REFL-JON-0027"]
