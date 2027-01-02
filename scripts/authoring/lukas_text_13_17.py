#!/usr/bin/env python3
"""Autorenwerkzeug: Lukas 13–17 (Ruf zur Umkehr, Sabbatheilungen, Gastmahl-Reden, Gleichnisse vom Verlorenen, vom
Verwalter und vom reichen Mann, zehn Aussätzige, Kommen des Reiches) – Texteinheiten, Arbeitsübersetzungen
(Hochdeutsch, Züritüütsch) aus dem SBLGNT, Übersetzungsentscheidungen, Lesarten-Alternativen und vollständige
Wortzuordnung.

Aufruf: python3 scripts/authoring/lukas_text_13_17.py

Die Übersetzung steht als Auszeichnung je Vers (siehe scripts/authoring/_lib.py); Text und Wortzuordnung entstehen
daraus und stimmen deshalb überein. Idempotent; bei Änderungen kommt die frühere Fassung ins revision_log.
WORK-LUK besteht bereits (scripts/authoring/vaterunser.py) und wird hier nur referenziert, nicht geschrieben.

Besonderheiten:
- [[LUK.17.36]] fehlt im SBLGNT (keine Tokens); der Vers erhält keinen Text. Der Zusatz steht als Alternative bei
  [[LUK.17.35]] (wie [[MRK.15.28]] bei [[MRK.15.27]]).
- An einigen Stellen folgt der Token-Text des SBLGNT nicht der Mehrheit von WH, Treg und NA28 (z. B. [[LUK.15.16]]);
  die Übersetzung folgt immer dem Token-Text, die anderen Wortlaute stehen als Alternativen.
- Die Handschriftenangaben in den Alternativen stammen aus der maschinellen Zuordnung (METHOD-AUTO-COLLATION-V1,
  data/witness-readings/WREAD-CNTR-LUK-0NN-…; mit scripts/collate_witnesses.py für Lk 13–17 erzeugt) bzw. aus den
  CNTR-Transkriptionen in data/witness-texts.

KI-Gegenlesung durch eine getrennte KI-Instanz am 2026-10-26 (Treue, Wortzuordnung in Stichproben, Sprache de/gsw,
Zusammenfassungen, Lesarten-Angaben gegen data/witness-readings und data/witness-texts); Korrekturen mit
BIBLE_REVISION_DATE/BIBLE_REVISION_REASON im revision_log. Keine fachliche oder muttersprachliche Prüfung.

KI-Entwurf (Claude) vom 2026-10-26 auf Wunsch von Andi Neck; keine fachliche Prüfung erfolgt. Die Mundart ist noch
nicht muttersprachlich geprüft. Handschriftenangaben stammen aus der maschinellen Zuordnung (METHOD-AUTO-COLLATION-V1)
bzw. aus der CNTR-Transkription (Sekundärtranskription), nicht aus eigener Prüfung der Handschriften.

Neuübersetzung der Mundart am 2026-11-21 (KI-Entwurf, Claude): Mundart-Schicht Vers für Vers neu aus dem SBLGNT nach
docs/ZUERITUEUETSCH.md (Gallmann, SRF-Merkblatt; Pilot Johannes 1–3). Die Mundart-Schreibung unten (Mehrheitsentscheide
vom 2026-10-26, z. B. «fäält», «zie», «ggässe») ist damit abgelöst; run() prüft mit scripts/mundart.py
(lukas_einheitlich.pruefe_mundart). Hochdeutsch unverändert.

Vereinheitlichung 2026-10-26 (gemeinsam für alle sechs Lukas-Werkzeuge; Texte und Begründungen in
scripts/authoring/lukas_einheitlich.py, Zählung dort):
- ἐγένετο als Erzählformel am Abschnittsbeginn wiedergegeben (καὶ ἐγένετο «Und es geschah» / «Und es isch gsii»,
  ἐγένετο δέ «Es geschah aber» / «Es isch aber gsii», wie [[LUK.11.1]]), innerhalb eines Abschnitts nicht eigens (~n).
- ἰδού: Erzählung «siehe» / «lueg»; direkte Rede «sieh» / «seht» bzw. «lueg» / «lueged» nach Zahl der Angesprochenen.
- μὴ φοβοῦ / μὴ φοβεῖσθε: Mundart «Häb kei Angscht» / «Händ kei Angscht».
- οἱ ὄχλοι «die Menschenmengen» / «d Lüüt»; ὄχλος «die Menge» / «d Mängi»; νομικός «Gesetzeslehrer» / «Gsetzeslehrer».
- οὐαί «Weh»; ἀληθῶς «Wahrhaftig»; ἀποκριθεὶς ohne Frage «ergriff das Wort» / «hät s Wort gnoo»; εὐθέως «sofort» /
  «grad», παραχρῆμα «sofort» / «sofort»; πλήν Mundart «aber».
- Mundart-Schreibung nach der Mehrheit in Markus und Johannes (run() prüft sie mit pruefe_mundart):
  userwählt (statt uuserwäält/uuserwählt) · userwählte (statt uuserwäälte) · lehrt (statt leert) · glehrt (statt
  gleert) · lehre (statt leere) · lehr (statt leer) · dört (statt det) · chnü (statt chnüü) · usggää (statt usgää) ·
  gscheh (statt gschee) · mueterliib (statt muetterliib) · wiitergange (statt witergange) · fürchte (statt förchte) ·
  fürchted (statt förchted) · fürcht (statt förcht) · gfürchtet (statt gförchtet) · elei (statt ellei) · frömde (statt
  fremde) · ggässe (statt gässe) · ghöre (statt ghööre) · ghöred (statt ghööred) · ghüratet (statt ghüraatet) ·
  hüratet (statt hüraatet) · verhüratet (statt verhüraatet) · glöst (statt glööst) · gmäldet (statt gmeldet) · mäldet
  (statt meldet) · höchi (statt hööchi) · gröscht (statt grööscht) · grössi (statt gröössi) · herde (statt härde) ·
  iigschlaafe (statt iigschlafe) · chöm (statt chömm) · chömende (statt chömmende) · chönt (statt chönnt) · chönted
  (statt chönnted) · fälder (statt felder) · riitet (statt rittet) · schaf (statt schaaf) · städt (statt stedt) ·
  stärbe (statt sterbe) · strited (statt striited) · tüüre (statt türe) · ufgläse (statt ufglääse) · uftrete (statt
  ufträte) · umkehr (statt umchehr) · ungläubig (statt unglöubig) · ussendig (statt uussändig) · usfüerlich (statt
  uusfüerlich) · usgaat (statt uusgaat) · usrichte (statt uusrichte) · ustriibed (statt uustriibed) · verdorret (statt
  verdoret) · verdorreti (statt verdoreti) · verdorrete (statt verdorete) · verrisse (statt verriisse) · villicht
  (statt vilicht) · wäggange (statt weggange) · wäg (statt wägg) · wem (statt wäm) · wän (statt wen) · wärdi (statt
  werdi) · wärfed (statt werfed) · zrugggange (statt zruggange) · zruggchoo (statt zruggcho) · anechoo (statt anecho)
  · choo (statt cho) · zügnis (statt züügnis) · böse (statt bööse) · böses (statt bööses) · greber (statt gräber) ·
  schnell (statt schnäll) · jahr (statt jaar) · ohre (statt oore) · lohn (statt loon) · söhn (statt söön) · glähmt
  (statt gläämt) · glähmte (statt gläämte) · zie (statt zieh) · ziend (statt ziehnd) · zieht (statt ziet) · wonige
  (statt wohnige) · fahr (statt faar) · fahred (statt faared) · fahrt (statt faart) · gfahre (statt gfaare) · befole
  (statt befohle) · fehlt (statt fehlt) · nöi (statt nöii) · da (statt daa) · häre (statt here) · liide (statt lide) ·
  legged (statt leged) · söle (statt sölle) · nöch (statt nööch) · nöchi (statt nööchi) · fäschtässe (statt
  feschtässe)
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _lib import D, alignment_entries, load_tokens, write  # noqa: E402
from lukas_einheitlich import (EGEN_DE, EGEN_GSW, EGEN_SKIP_DE, EGEN_SKIP_GSW, IDOU_DE, IDOU_GSW, FURCHT_GSW,  # noqa: E402,F401
                              OCHLOI_DE, pruefe_mundart)

DATE = "2026-10-26"
AUTH = "KI-Entwurf (Claude) vom 2026-10-26 auf Wunsch von Andi Neck; keine fachliche Prüfung erfolgt."
AUTH_GSW = ("KI-Entwurf (Claude) vom 2026-10-26 auf Wunsch von Andi Neck; am 2026-11-21 neu übersetzt (KI-Entwurf, Claude) aus dem "
            "griechischen Text (SBLGNT) nach docs/ZUERITUEUETSCH.md (Gallmann, SRF-Merkblatt). Prüfung der Mundart durch eine "
            "muttersprachliche Person (vorgesehen: Andi Neck) noch nicht erfolgt.")
TAGS = ["TAG-LUKE"]
CHAPTERS = ((13, 35), (14, 35), (15, 32), (16, 31), (17, 37))
MISSING = {"LUK.17.36"}  # im SBLGNT nicht enthalten
RIGHT = "ὅτι leitet die direkte Rede ein"
RIGHT_G = "ὅτι leitet di direkt Red ii"

DE = {
 # ------------------------------------------------------------ Kapitel 13
 "LUK.13.1": "[Zu]{4} [derselben]{5,6} [Zeit]{7} [waren]{1} [aber]{2} [einige]{3} [da]{1}, [die]{8} [ihm]{9} [von]{10} [den]{11} [Galiläern]{12} [berichteten]{8}, [deren]{13} [Blut]{14,15} [Pilatus]{16} [mit]{18} [ihren]{19,21} [Opfern]{20} [vermischt hatte]{17}.",
 "LUK.13.2": "Und{1} [er antwortete]{2} [und sagte]{3} [zu ihnen]{4}: «[Meint ihr]{5}, [dass]{6} [diese]{9} [Galiläer]{7,8} [grössere Sünder]{10} [waren]{15} [als]{11} [alle anderen]{12,13} [Galiläer]{14}, [weil]{16} [sie]{18} [das]{17} [erlitten haben]{18}?",
 "LUK.13.3": "[Nein]{1}, [sage ich]{2} [euch]{3}; [aber]{4} [wenn]{5} [ihr]{7} [nicht]{6} [umkehrt]{7}, [werdet ihr]{10} [alle]{8} [ebenso]{9} [umkommen]{10}.",
 "LUK.13.4": "[Oder]{1} [jene]{2,3} [achtzehn]{4}, [auf]{5} [die]{6} [der Turm]{8,9} [in]{10,11} [Siloah]{12} [stürzte]{7} und{13} [sie]{15} [tötete]{14}: [Meint ihr]{16}, [dass]{17} [sie]{18} [schuldiger]{19} [waren]{20} [als]{21} [alle anderen]{22,23} [Menschen]{24}, [die]{25} [in Jerusalem]{27} [wohnen]{26}?",
 "LUK.13.5": "[Nein]{1}, [sage ich]{2} [euch]{3}; [aber]{4} [wenn]{5} [ihr]{7} [nicht]{6} [umkehrt]{7}, [werdet ihr]{10} [alle]{8} [genauso]{9} [umkommen]{10}.»",
 "LUK.13.6": "[Er erzählte]{1} [aber]{2} [dieses]{3} [Gleichnis]{4,5}: «[Jemand]{8} [hatte]{7} [einen Feigenbaum]{6}, [der]{9} [in]{10} [seinem]{11,13} [Weinberg]{12} [gepflanzt war]{9}; und{14} [er kam]{15} [und suchte]{16} [Frucht]{17} [an]{18} [ihm]{19} und{20} [fand]{22} [keine]{21}.",
 "LUK.13.7": "[Da]{2} [sagte er]{1} [zum]{3,4} [Weingärtner]{5}: ‹[Sieh]{6}, [seit]{9,10} [drei]{7} [Jahren]{8} [komme ich]{11} [und suche]{12} [Frucht]{13} [an]{14} [diesem]{15,17} [Feigenbaum]{16} und{18} [finde]{20} [keine]{19}. [Hau]{21} [ihn]{22} [um]{21}! [Wozu]{23} [nimmt er]{27} [auch noch]{24} [dem Boden]{25,26} [die Kraft]{27}?›",
 "LUK.13.8": "[Er]{1} [aber]{2} [antwortet]{3} [und sagt]{4} [zu ihm]{5}: ‹[Herr]{6}, [lass]{7} [ihn]{8} [noch]{9} [dieses]{10,11} [Jahr]{12} [stehen]{7}, [bis]{13,14} [ich]{15} [rings um]{16} [ihn]{17} [umgegraben]{15} und{18} [Dünger]{20} [eingebracht habe]{19}.",
 "LUK.13.9": "[Und wenn]{1} [er]{3} [künftig]{5-7} [doch]{2} [Frucht]{4} [bringt]{3} – gut; [wenn]{8} [aber]{9} [nicht]{10}, [dann wirst du]{11} [ihn]{12} [umhauen]{11}.›»",
 "LUK.13.10": "[Er lehrte]{1,3} [aber]{2} [an einem Sabbat]{8-10} [in]{4} [einer]{5} [der Synagogen]{6,7}.",
 "LUK.13.11": "Und{1} [siehe]{2}, da war [eine Frau]{3}, [die]{5} [seit achtzehn]{8} [Jahren]{7} [einen Geist]{4} [der Krankheit]{6} [hatte]{5}; und{9} [sie war]{10} [verkrümmt]{11} und{12} [konnte]{14} [sich]{15} [nicht]{13} [ganz]{16-18} [aufrichten]{15}.",
 "LUK.13.12": "[Als]{1} [Jesus]{4,5} [sie]{3} [aber]{2} [sah]{1}, [rief er sie zu sich]{6} und{7} [sagte]{8} [zu ihr]{9}: «[Frau]{10}, [du bist]{11} [von]{12} [deiner]{14} [Krankheit]{13} [befreit]{11}!»",
 "LUK.13.13": "Und{1} [er legte]{2} [ihr]{3} [die]{4} [Hände]{5} [auf]{2}; und{6} [sofort]{7} [richtete sie sich auf]{8}, und{9} [sie pries]{10} [Gott]{11,12}.",
 "LUK.13.14": "[Der Synagogenvorsteher]{3,4} [aber]{2}, [empört]{5}, [dass]{6} [Jesus]{10,11} [am]{7} [Sabbat]{8} [geheilt hatte]{9}, [ergriff das Wort]{1} [und sagte]{12} [zur]{13} [Menge]{14}: «[Sechs]{16} [Tage]{17} [gibt es]{18}, [an denen]{19,20} [man arbeiten]{22} [soll]{21}. [An]{23} [ihnen]{24} [also]{25} [kommt]{26} [und lasst euch heilen]{27}, und{28} [nicht]{29} [am]{30} [Sabbattag]{31-33}!» ~15(" + RIGHT + ")",
 "LUK.13.15": "[Der Herr]{4,5} [aber]{2} [antwortete]{1} [ihm]{3} und{6} [sagte]{7}: «[Ihr Heuchler]{8}! [Bindet]{14} [nicht]{13} [jeder]{9} [von euch]{10} [am]{11} [Sabbat]{12} [seinen]{17} [Ochsen]{15,16} [oder]{18} [seinen Esel]{19,20} [von]{21} [der]{22} [Krippe]{23} [los]{14} und{24} [führt ihn hinaus]{25} [und tränkt ihn]{26}?",
 "LUK.13.16": "[Diese]{1} [aber]{2}, [die]{5} [eine Tochter]{3} [Abrahams]{4} [ist]{5}, [die]{6} [der Satan]{8,9} [gebunden hat]{7} – [seht]{10}, [achtzehn]{11-13} [Jahre]{14} lang –, [musste]{16} sie [nicht]{15} [am Sabbattag]{22-25} [von]{18} [dieser]{19,21} [Fessel]{20} [gelöst werden]{17}?»",
 "LUK.13.17": "Und{1} [als er]{4} [das]{2} [sagte]{3}, [schämten sich]{5} [alle]{6} [seine]{9} [Gegner]{7,8}; und{10} [die ganze]{11,12} [Menge]{13} [freute sich]{14} [über]{15} [all]{16} [die]{17} [herrlichen Taten]{18}, [die]{19} [durch]{21} [ihn]{22} [geschahen]{20}.",
 "LUK.13.18": "[Nun]{2} [sagte er]{1}: «[Wem]{3} [gleicht]{4,5} [das Reich]{6,7} [Gottes]{8,9}, und{10} [womit]{11} [soll ich]{12} [es]{13} [vergleichen]{12}?",
 "LUK.13.19": "[Es gleicht]{1,2} [einem Senfkorn]{3,4}, [das]{5} [ein Mensch]{7} [nahm]{6} [und in]{9} [seinen]{11} [Garten]{10} [säte]{8}; und{12} [es wuchs]{13} und{14} [wurde]{15} [zu einem]{16} [Baum]{17}, und{18} [die Vögel]{19,20} [des Himmels]{21,22} [nisteten]{23} [in]{24} [seinen]{25,27} [Zweigen]{26}.»",
 "LUK.13.20": "Und{1} [wieder]{2} [sagte er]{3}: «[Womit]{4} [soll ich]{5} [das Reich]{6,7} [Gottes]{8,9} [vergleichen]{5}?",
 "LUK.13.21": "[Es gleicht]{1,2} [dem Sauerteig]{3}, [den]{4} [eine Frau]{6} [nahm]{5} [und unter]{8} [drei]{11} [Mass]{10} [Mehl]{9} [mischte]{7}, [bis]{12,13} [das Ganze]{15} [durchsäuert war]{14}.»",
 "LUK.13.22": "Und{1} [er zog]{2} [durch]{3} [Städte]{4} und{5} [Dörfer]{6} [und lehrte]{7}, und{8} [er nahm]{10} [seinen Weg]{9} [nach]{11} [Jerusalem]{12}.",
 "LUK.13.23": "[Da]{2} [sagte]{1} [jemand]{3} [zu ihm]{4}: «[Herr]{5}, sind es [nur wenige]{7}, [die]{8} [gerettet werden]{9}?» [Er]{10} [aber]{11} [sagte]{12} [zu]{13} [ihnen]{14}: ~6(εἰ leitet die direkte Frage ein)",
 "LUK.13.24": "«[Setzt alles daran]{1}, [durch]{3} [die enge]{4,5} [Tür]{6} [hineinzukommen]{2}! [Denn]{7} [viele]{8}, [sage ich]{9} [euch]{10}, [werden versuchen]{11} [hineinzukommen]{12} und{13} [es]{15} [nicht]{14} [schaffen]{15}.",
 "LUK.13.25": "[Sobald]{1-3} [der Hausherr]{5,6} [aufgestanden ist]{4} und{7} [die]{9} [Tür]{10} [verschlossen hat]{8} [und ihr]{11} [anfangt]{12}, [draussen]{13} [zu stehen]{14} und{15} [an]{17} [die Tür]{18} [zu klopfen]{16} [und zu sagen]{19}: ‹[Herr]{20}, [mach]{21} [uns]{22} [auf]{21}!›, [dann]{23} [wird er]{24,25} [euch]{26} [antworten]{24,25}: ‹[Ich weiss]{28} [nicht]{27}, [woher]{30} [ihr]{29} [seid]{31}.›",
 "LUK.13.26": "[Dann]{1} [werdet ihr anfangen]{2} [zu sagen]{3}: ‹[Wir haben]{4} [vor]{5} [dir]{6} [gegessen]{4} und{7} [getrunken]{8}, und{9} [auf]{10} [unseren]{11,13} [Strassen]{12} [hast du gelehrt]{14}.›",
 "LUK.13.27": "Und{1} [er wird]{2,3} [zu euch]{4} [sagen]{2,3}: ‹[Ich weiss]{6} [nicht]{5}, [woher]{7} [ihr seid]{8}. [Geht weg]{9} [von]{10} [mir]{11}, [ihr alle]{12}, [die ihr Unrecht tut]{13,14}!›",
 "LUK.13.28": "[Dort]{1} [wird]{2} [das Weinen]{3,4} und{5} [das Zähneknirschen]{6-9} [sein]{2}, [wenn]{10} [ihr]{11} [Abraham]{12} und{13} [Isaak]{14} und{15} [Jakob]{16} und{17} [alle]{18} [Propheten]{19,20} [im]{21,22} [Reich]{23} [Gottes]{24,25} [seht]{11}, [während]{27} [ihr selbst]{26} [hinausgeworfen werdet]{28,29}.",
 "LUK.13.29": "Und{1} [sie werden]{2} [von]{3} [Osten]{4} und{5} [Westen]{6} und{7} [von]{8} [Norden]{9} und{10} [Süden]{11} [kommen]{2} und{12} [im]{14,15} [Reich]{16} [Gottes]{17,18} [zu Tisch liegen]{13}.",
 "LUK.13.30": "Und{1} [seht]{2}, [es gibt]{3} [Letzte]{4}, [die]{5} [Erste]{7} [sein werden]{6}, und{8} [es gibt]{9} [Erste]{10}, [die]{11} [Letzte]{13} [sein werden]{12}.»",
 "LUK.13.31": "[In]{1} [derselben]{2,3} [Stunde]{4} [kamen]{5} [einige]{6} [Pharisäer]{7} [und sagten]{8} [zu ihm]{9}: «[Brich auf]{10} und{11} [geh]{12} [weg von hier]{13}, [denn]{14} [Herodes]{15} [will]{16} [dich]{17} [töten]{18}!»",
 "LUK.13.32": "Und{1} [er sagte]{2} [zu ihnen]{3}: «[Geht]{4} [und sagt]{5} [diesem]{6,8} [Fuchs]{7}: ‹[Sieh]{9}, [ich treibe]{10} [Dämonen]{11} [aus]{10} und{12} [vollbringe]{14} [Heilungen]{13} [heute]{15} und{16} [morgen]{17}, und{18} [am dritten Tag]{19,20} [bin ich am Ziel]{21}.›",
 "LUK.13.33": "[Doch]{1} [ich]{3} [muss]{2} [heute]{4} und{5} [morgen]{6} und{7} [am folgenden Tag]{8,9} [weiterziehen]{10}; [denn]{11} [es geht]{13} [nicht]{12} [an]{13}, [dass ein Prophet]{14} [ausserhalb]{16} [von Jerusalem]{17} [umkommt]{15}.",
 "LUK.13.34": "[Jerusalem]{1}, [Jerusalem]{2}, [die du]{3} [die Propheten]{5,6} [tötest]{4} und{7} [die]{9} [zu]{11} [dir]{12} [Gesandten]{10} [steinigst]{8} – [wie oft]{13} [habe ich]{14} [deine]{18} [Kinder]{16,17} [sammeln]{15} [wollen]{14}, [wie]{19,20} [eine Henne]{21} [ihre]{22,23} [Küken]{24} [unter]{25} [die]{26} [Flügel]{27} nimmt, und{28} [ihr habt]{30} [nicht]{29} [gewollt]{30}!",
 "LUK.13.35": "[Seht]{1}, [euer]{6} [Haus]{4,5} [wird]{2} [euch]{3} [überlassen]{2}. [Ich sage]{7} [euch]{9} [aber]{8}: [Ihr werdet]{12} [mich]{13} [nicht mehr]{10,11} [sehen]{12}, [bis]{14} [die Zeit kommt]{15}, [da]{16} [ihr sagt]{17}: ‹[Gesegnet]{18} sei, [der]{19} [kommt]{20} [im]{21} [Namen]{22} [des Herrn]{23}!›»",
 # ------------------------------------------------------------ Kapitel 14
 "LUK.14.1": "Und{1} [es geschah]{2}: [Als]{3,4} [er]{6} [an einem Sabbat]{14} [in]{7} [das Haus]{8} [eines]{9} [der führenden]{10,11} [Pharisäer]{12,13} [zum Essen]{15,16} [kam]{5}, [da]{17} [beobachteten]{19,20} [sie]{18} [ihn]{21} [genau]{19,20}.",
 "LUK.14.2": "Und{1} [siehe]{2}, [vor]{7} [ihm]{8} [war]{5} [ein]{4} [Mensch]{3}, [der an Wassersucht litt]{6}.",
 "LUK.14.3": "Und{1} [Jesus]{3,4} [ergriff das Wort]{2} und [sagte]{5} [zu]{6} [den]{7} [Gesetzeslehrern]{8} und{9} [Pharisäern]{10}: «[Ist es erlaubt]{12}, [am]{13} [Sabbat]{14} [zu heilen]{15}, [oder]{16} [nicht]{17}?» ~11(λέγων «sagend» nicht eigens wiedergegeben)",
 "LUK.14.4": "[Sie]{1} [aber]{2} [schwiegen]{3}. Und{4} [er fasste ihn an]{5}, [heilte]{6} [ihn]{7} und{8} [liess ihn gehen]{9}.",
 "LUK.14.5": "Und{1} [er sagte]{4} [zu]{2} [ihnen]{3}: «[Wer]{5} [von euch]{6}, [dessen]{5} [Sohn]{7} [oder]{8} [Ochse]{9} [am]{18} [Sabbattag]{19-21} [in]{10} [einen Brunnen]{11} [fällt]{12}, [wird]{16} [ihn]{17} [nicht]{14} [sofort]{15} [herausziehen]{16}?» ~13(καί verbindet die Satzteile; im Deutschen durch die Satzstellung ausgedrückt)",
 "LUK.14.6": "Und{1} [sie konnten]{3} [darauf]{5,6} [nichts]{2} [erwidern]{4}.",
 "LUK.14.7": "[Er erzählte]{1} [aber]{2} [den]{3,4} [Eingeladenen]{5} [ein Gleichnis]{6}, [weil er bemerkte]{7}, [wie]{8} [sie sich]{11} [die]{9} [Ehrenplätze]{10} [aussuchten]{11}, [und sagte]{12} [zu]{13} [ihnen]{14}:",
 "LUK.14.8": "«[Wenn]{1} [du]{2} [von]{3} [jemandem]{4} [zu]{5} [einer Hochzeit]{6} [eingeladen wirst]{2}, [setz dich]{8} [nicht]{7} [auf]{9} [den]{10} [Ehrenplatz]{11}; [womöglich]{12} [hat er]{17,18} [einen Vornehmeren]{13} [als dich]{14} [eingeladen]{15,16},",
 "LUK.14.9": "und{1} [der]{3}, [der]{7} [dich]{4} und{5} [ihn]{6} [eingeladen hat]{7}, [wird]{8} [kommen]{2} [und zu dir]{9} [sagen]{8}: ‹[Mach]{10} [diesem]{11} [Platz]{12}!›, und{13} [dann]{14} [wirst du anfangen]{15}, [beschämt]{16,17} [den]{18} [letzten]{19} [Platz]{20} [einzunehmen]{21}.",
 "LUK.14.10": "[Sondern]{1} [wenn]{2} [du eingeladen wirst]{3}, [geh hin]{4} [und setz dich]{5} [auf]{6} [den]{7} [letzten]{8} [Platz]{9}, [damit]{10} [der]{13}, [der]{14} [dich]{15} [eingeladen hat]{14}, [wenn]{11} [er kommt]{12}, [zu dir]{17} [sagt]{16}: ‹[Freund]{18}, [rück]{19} [weiter hinauf]{20}!› [Dann]{21} [wirst du]{22,23} [Ehre]{24} [haben]{22,23} [vor]{25} [allen]{26}, [die]{27} [mit dir]{29} [zu Tisch liegen]{28}.",
 "LUK.14.11": "[Denn]{1} [jeder]{2}, [der]{3} [sich]{5} [selbst erhöht]{4}, [wird erniedrigt werden]{6}, und{7} [wer]{8} [sich]{10} [selbst erniedrigt]{9}, [wird erhöht werden]{11}.»",
 "LUK.14.12": "[Er sagte]{1} [aber]{2} [auch]{3} [zu dem]{4}, [der]{5} [ihn]{6} [eingeladen hatte]{5}: «[Wenn]{7} [du]{8} [ein Mittagessen]{9} [oder]{10} [ein Abendessen]{11} [gibst]{8}, [lade]{13} [nicht]{12} [deine]{14,16} [Freunde]{15} [ein]{13} [und auch nicht]{17} [deine]{18,20} [Brüder]{19} [und auch nicht]{21} [deine]{22,24} [Verwandten]{23} [und auch nicht]{25} [reiche]{27} [Nachbarn]{26}; [sonst]{28} [laden]{31} [sie]{30} [dich]{32} [ihrerseits]{29} [wieder ein]{31}, und{33} [es wird]{34} [dir]{36} [vergolten]{35}.",
 "LUK.14.13": "[Sondern]{1} [wenn]{2} [du]{4} [ein Fest]{3} [gibst]{4}, [lade]{5} [Arme]{6}, [Versehrte]{7}, [Lahme]{8} und [Blinde]{9} [ein]{5};",
 "LUK.14.14": "und{1} [du wirst]{3} [selig]{2} [sein]{3}, [weil]{4} [sie]{6} [nichts]{5} [haben]{6}, [um es]{7} [dir]{8} [zu vergelten]{7}; [denn]{10} [es wird]{9} [dir]{11} [vergolten werden]{9} [bei]{12} [der]{13} [Auferstehung]{14} [der Gerechten]{15,16}.»",
 "LUK.14.15": "[Als]{1} [aber]{2} [einer]{3} [der]{4} [Tischgenossen]{5} [das]{6} [hörte]{1}, [sagte er]{7} [zu ihm]{8}: «[Selig]{9}, [wer]{10} [im]{13,14} [Reich]{15} [Gottes]{16,17} [Brot]{12} [essen wird]{11}!»",
 "LUK.14.16": "[Er]{1} [aber]{2} [sagte]{3} [zu ihm]{4}: «[Ein]{6} [Mensch]{5} [gab]{7} [ein grosses]{9} [Gastmahl]{8} und{10} [lud]{11} [viele]{12} [ein]{11}.",
 "LUK.14.17": "Und{1} [zur]{6} [Stunde]{7} [des Mahls]{8,9} [schickte er]{2} [seinen]{3,5} [Knecht]{4} [aus]{2}, [um]{10} [den Eingeladenen]{11,12} [zu sagen]{10}: ‹[Kommt]{13}, [denn]{14} [es ist]{17} [schon]{15} [bereit]{16}!›",
 "LUK.14.18": "Und{1} [sie fingen]{2} [alle]{5} [wie aus einem Mund]{3,4:idiom} [an]{2}, [sich zu entschuldigen]{6}. [Der Erste]{7,8} [sagte]{9} [zu ihm]{10}: ‹[Ich habe]{12} [einen Acker]{11} [gekauft]{12} und{13} [muss]{14,15} [hinausgehen]{16} [und ihn]{18} [besichtigen]{17}. [Ich bitte]{19} [dich]{20}, [betrachte]{21} [mich]{22} [als entschuldigt]{23}!›",
 "LUK.14.19": "Und{1} [ein anderer]{2} [sagte]{3}: ‹[Ich habe]{6} [fünf]{7} [Ochsengespanne]{4,5} [gekauft]{6} und{8} [bin auf dem Weg]{9}, [um sie]{11} [zu prüfen]{10}. [Ich bitte]{12} [dich]{13}, [betrachte]{14} [mich]{15} [als entschuldigt]{16}!›",
 "LUK.14.20": "Und{1} [ein anderer]{2} [sagte]{3}: ‹[Ich habe]{5} [eine Frau]{4} [geheiratet]{5}, und{6} [darum]{7,8} [kann ich]{10} [nicht]{9} [kommen]{11}.›",
 "LUK.14.21": "Und{1} [der Knecht]{3,4} [kam zurück]{2} [und berichtete]{5} [das]{9} [seinem]{6,8} [Herrn]{7}. [Da]{10} [wurde]{11} [der Hausherr]{12,13} [zornig]{11} [und sagte]{14} [zu seinem]{15,17} [Knecht]{16}: ‹[Geh]{18} [schnell]{19} [hinaus]{18} [auf]{20} [die]{21} [Strassen]{22} und{23} [Gassen]{24} [der Stadt]{25,26}, und{27} [bring]{36} [die Armen]{28,29} und{30} [Versehrten]{31} und{32} [Blinden]{33} und{34} [Lahmen]{35} [hierher]{37}!›",
 "LUK.14.22": "Und{1} [der Knecht]{3,4} [sagte]{2}: ‹[Herr]{5}, [es ist geschehen]{6}, [was]{7} [du angeordnet hast]{8}, und{9} [es ist]{12} [noch]{10} [Platz]{11} [da]{12}.›",
 "LUK.14.23": "Und{1} [der Herr]{3,4} [sagte]{2} [zum]{5,6} [Knecht]{7}: ‹[Geh hinaus]{8} [auf]{9} [die]{10} [Landstrassen]{11} und{12} [an die Zäune]{13}, und{14} [nötige]{15} sie [hereinzukommen]{16}, [damit]{17} [mein]{19} [Haus]{20,21} [voll wird]{18}.",
 "LUK.14.24": "[Denn]{2} [ich sage]{1} [euch]{3}: [Keiner]{5} [jener]{6,8} [Männer]{7}, [die]{9} [eingeladen waren]{10}, [wird]{11} [von meinem]{12} [Mahl]{13,14} [kosten]{11}.›» ~4(" + RIGHT + ")",
 "LUK.14.25": "[Es zogen]{1} [aber]{2} [grosse]{5} [Menschenmengen]{4} [mit ihm]{3}; und{6} [er wandte sich um]{7} [und sagte]{8} [zu]{9} [ihnen]{10}:",
 "LUK.14.26": "«[Wenn]{1} [jemand]{2} [zu]{4} [mir]{5} [kommt]{3} und{6} [nicht]{7} [seinen]{9,11} [Vater]{10} [hasst]{8} und{12} [die]{13} [Mutter]{14} und{15} [die]{16} [Frau]{17} und{18} [die]{19} [Kinder]{20} und{21} [die]{22} [Brüder]{23} und{24} [die]{25} [Schwestern]{26}, [ja]{27} [sogar]{28,29} [das eigene]{30,32} [Leben]{31}, [kann er]{34} [nicht]{33} [mein]{36} [Jünger]{37} [sein]{35}.",
 "LUK.14.27": "[Wer]{1} [nicht]{2} [sein]{6} [Kreuz]{4,5} [trägt]{3} und{7} [hinter]{9} [mir]{10} [hergeht]{8}, [kann]{12} [nicht]{11} [mein]{14} [Jünger]{15} [sein]{13}.",
 "LUK.14.28": "[Denn]{2} [wer]{1} [von]{3} [euch]{4}, [der]{5} [einen Turm]{6} [bauen]{7} [will]{5}, [setzt sich]{10} [nicht]{8} [zuerst]{9} [hin]{10} [und berechnet]{11} [die]{12} [Kosten]{13}, [ob]{14} [er genug hat]{15} [für]{16} [die Fertigstellung]{17}?",
 "LUK.14.29": "[Sonst]{1,2}, [wenn er]{4} [das Fundament]{5} [gelegt hat]{3} und{6} es [nicht]{7} [fertigbauen]{9} [kann]{8}, [fangen]{13} [alle]{10}, [die]{11} [es sehen]{12}, [an]{13}, [ihn]{14} [zu verspotten]{15}",
 "LUK.14.30": "[und zu sagen]{1}: ‹[Dieser]{3} [Mensch]{4,5} [hat angefangen]{6} [zu bauen]{7}, und{8} [er konnte]{10} [es nicht]{9} [vollenden]{11}.› ~2(" + RIGHT + ")",
 "LUK.14.31": "[Oder]{1} [welcher]{2} [König]{3}, [der]{4} [in]{8} [den Krieg]{9} [zieht]{4}, [um]{7} [gegen einen anderen]{5} [König]{6} [zu kämpfen]{7}, [setzt sich]{11} [nicht]{10} [zuerst]{12} [hin]{11} [und überlegt]{13}, [ob]{14} [er]{16} [imstande]{15} [ist]{16}, [mit]{17} [zehntausend]{18,19} [dem]{21} [entgegenzutreten]{20}, [der]{21} [mit]{22} [zwanzigtausend]{23,24} [gegen]{26} [ihn]{27} [anrückt]{25}?",
 "LUK.14.32": "[Wenn]{1} [aber]{2} [nicht]{3}, [schickt er]{9} [eine Gesandtschaft]{8}, [solange]{4} [jener]{5} [weit weg]{6} [ist]{7}, [und bittet]{10} [um]{11,12} [Frieden]{13}.",
 "LUK.14.33": "[So]{1} [kann]{14} [also]{2} [keiner]{3,13} [von]{4} [euch]{5} [mein]{16} [Jünger]{17} [sein]{15}, [der]{6} [nicht]{7} [auf]{8} [alles]{9} [verzichtet]{8}, [was]{10} [er]{11} [besitzt]{12}.",
 "LUK.14.34": "[Gut]{1} ist [also]{2} [das Salz]{3,4}; [wenn]{5} [aber]{6} [auch]{7} [das Salz]{8,9} [fade wird]{10}, [womit]{11,12} [soll man es]{13} [würzen]{13}?",
 "LUK.14.35": "[Es taugt]{7,8} [weder]{1} [für]{2} [den Acker]{3} [noch]{4} [für]{5} [den Misthaufen]{6}; [man wirft]{10} [es]{11} [hinaus]{9}. [Wer]{12} [Ohren]{14} [hat]{13} [zum Hören]{15}, [der höre]{16}!»",
 # ------------------------------------------------------------ Kapitel 15
 "LUK.15.1": "[Es kamen]{1,4} [aber]{2} [alle]{5} [Zöllner]{6,7} und{8} [Sünder]{9,10} [zu ihm]{3}, [um]{11} [ihn]{12} [zu hören]{11}.",
 "LUK.15.2": "Und{1} [sowohl]{4} [die Pharisäer]{3,5} [als auch]{6} [die Schriftgelehrten]{7,8} [murrten]{2} [und sagten]{9}: «[Der]{11} [nimmt]{13} [Sünder]{12} [an]{13} und{14} [isst]{15} [mit ihnen]{16}!» ~10(" + RIGHT + ")",
 "LUK.15.3": "[Da]{2} [erzählte er]{1} [ihnen]{3,4} [dieses]{5,7} [Gleichnis]{6}: ~8(λέγων «sagend» nicht eigens wiedergegeben)",
 "LUK.15.4": "«[Welcher]{1} [Mensch]{2} [unter]{3} [euch]{4}, [der]{5} [hundert]{6} [Schafe]{7} [hat]{5} und{8} [eines]{12} [von]{10} [ihnen]{11} [verloren hat]{9}, [lässt]{14} [nicht]{13} [die]{15} [neunundneunzig]{16,17} [in]{18} [der]{19} [Steppe]{20} [zurück]{14} und{21} [geht]{22} [dem]{24} [verlorenen]{25} [nach]{23}, [bis]{26} [er]{27} [es]{28} [findet]{27}?",
 "LUK.15.5": "Und{1} [wenn er es gefunden hat]{2}, [legt er es]{3} [voller Freude]{8} [auf]{4} [seine]{5,7} [Schultern]{6},",
 "LUK.15.6": "und{1} [wenn er]{2} [nach Hause]{3-5} [kommt]{2}, [ruft er]{6} [die]{7} [Freunde]{8} und{9} [die]{10} [Nachbarn]{11} [zusammen]{6} [und sagt]{12} [zu ihnen]{13}: ‹[Freut euch mit]{14} [mir]{15}, [denn]{16} [ich habe]{17} [mein]{18,20} [Schaf]{19} [gefunden]{17}, [das]{21} [verloren war]{22}!›",
 "LUK.15.7": "[Ich sage]{1} [euch]{2}: [Ebenso]{4} [wird]{9} [im]{6,7} [Himmel]{8} [mehr]{14} [Freude]{5} [sein]{9} [über]{10} [einen]{11} [Sünder]{12}, [der umkehrt]{13}, [als]{14} [über]{15} [neunundneunzig]{16,17} [Gerechte]{18}, [die]{19} [keine]{20} [Umkehr]{23} [nötig]{21} [haben]{22}. ~3(" + RIGHT + ")",
 "LUK.15.8": "[Oder]{1} [welche]{2} [Frau]{3}, [die]{5} [zehn]{6} [Drachmen]{4} [hat]{5}, [wenn]{7} [sie]{8} [eine]{10} [Drachme]{9} [verliert]{8}, [zündet]{12} [nicht]{11} [eine Lampe]{13} [an]{12} und{14} [fegt]{15} [das]{16} [Haus]{17} und{18} [sucht]{19} [sorgfältig]{20}, [bis]{21,22} [sie]{23} sie [findet]{23}?",
 "LUK.15.9": "Und{1} [wenn sie sie gefunden hat]{2}, [ruft sie]{3} [die]{4} [Freundinnen]{5} und{6} [Nachbarinnen]{7} [zusammen]{3} [und sagt]{8}: ‹[Freut euch mit]{9} [mir]{10}, [denn]{11} [ich habe]{12} [die]{13} [Drachme]{14} [gefunden]{12}, [die]{15} [ich verloren hatte]{16}!›",
 "LUK.15.10": "[Ebenso]{1}, [sage ich]{2} [euch]{3}, [ist]{4} [Freude]{5} [vor]{6} [den Engeln]{7,8} [Gottes]{9,10} [über]{11} [einen]{12} [Sünder]{13}, [der umkehrt]{14}.»",
 "LUK.15.11": "[Weiter]{2} [sagte er]{1}: «[Ein]{4} [Mensch]{3} [hatte]{5} [zwei]{6} [Söhne]{7}.",
 "LUK.15.12": "Und{1} [der Jüngere]{3,4} [von ihnen]{5} [sagte]{2} [zum]{6} [Vater]{7}: ‹[Vater]{8}, [gib]{9} [mir]{10} [den]{11} [Anteil]{13} [am]{14} [Vermögen]{15}, [der mir zusteht]{12}!› [Da]{17} [teilte er]{16,18} [ihnen]{19} [sein]{20} [Hab und Gut]{21} [auf]{16,18}.",
 "LUK.15.13": "Und{1} [wenige]{3,4} [Tage]{5} [danach]{2} [packte]{6} [der jüngere]{8,9} [Sohn]{10} [alles]{7} [zusammen]{6} [und zog]{11} [in]{12} [ein fernes]{14} [Land]{13}; und{15} [dort]{16} [verschleuderte er]{17} [sein]{18,20} [Vermögen]{19} [mit einem zügellosen Leben]{21,22}.",
 "LUK.15.14": "[Als]{1} [er]{3} [aber]{2} [alles]{4} [ausgegeben hatte]{1}, [kam]{5} [eine schwere]{7} [Hungersnot]{6} [über]{8} [jenes]{9,11} [Land]{10}, und{12} [er]{13} [fing an]{14}, [Not zu leiden]{15}.",
 "LUK.15.15": "Und{1} [er ging hin]{2} [und verdingte sich bei]{3} [einem]{4} [der Bürger]{5,6} [jenes]{7,9} [Landes]{8}; und{10} [der schickte]{11} [ihn]{12} [auf]{13} [seine]{14,16} [Felder]{15}, [um Schweine]{18} [zu hüten]{17}.",
 "LUK.15.16": "Und{1} [er hätte gern]{2} [seinen]{4,6} [Bauch]{5} [mit]{7} [den]{8} [Schoten]{9} [gefüllt]{3}, [die]{10} [die Schweine]{12,13} [frassen]{11}; und{14} [niemand]{15} [gab]{16} [ihm]{17} davon.",
 "LUK.15.17": "[Da]{3} [ging er in sich]{1,2,4:idiom} [und sagte]{5}: ‹[Wie viele]{6} [Tagelöhner]{7} [meines]{8,10} [Vaters]{9} [haben]{11} [Brot]{12} [im Überfluss]{11}, [ich]{13} [aber]{14} [komme]{17} [hier]{16} [vor Hunger]{15} [um]{17}!",
 "LUK.15.18": "[Ich werde]{2} [mich aufmachen]{1}, [zu]{3} [meinem]{4,6} [Vater]{5} [gehen]{2} und{7} [zu ihm]{9} [sagen]{8}: „[Vater]{10}, [ich habe gesündigt]{11} [gegen]{12} [den Himmel]{13,14} und{15} [vor]{16} [dir]{17};",
 "LUK.15.19": "[ich bin]{2} [es nicht mehr]{1} [wert]{3}, [dein]{6} [Sohn]{5} [zu heissen]{4}; [stell]{7} [mich]{8} [wie]{9} [einen]{10} [deiner]{11,13} [Tagelöhner]{12} [an]{7}!“›",
 "LUK.15.20": "Und{1} [er machte sich auf]{2} [und ging]{3} [zu]{4} [seinem]{5,7} [Vater]{6}. [Er]{10} [war]{12} [aber]{9} [noch]{8} [weit]{11} [weg]{12}, [da sah]{13} [ihn]{14} [sein]{15,17} [Vater]{16}, und{18} [er hatte Erbarmen]{19}, und{20} [er lief hin]{21}, [fiel]{22} [ihm]{26} [um]{23} [den]{24} [Hals]{25} und{27} [küsste]{28} [ihn]{29}.",
 "LUK.15.21": "[Der Sohn]{3,4} [aber]{2} [sagte]{1} [zu ihm]{5}: ‹[Vater]{6}, [ich habe gesündigt]{7} [gegen]{8} [den Himmel]{9,10} und{11} [vor]{12} [dir]{13}; [ich bin]{15} [es nicht mehr]{14} [wert]{16}, [dein]{19} [Sohn]{18} [zu heissen]{17}.›",
 "LUK.15.22": "[Der Vater]{3,4} [aber]{2} [sagte]{1} [zu]{5} [seinen]{6,8} [Knechten]{7}: ‹[Schnell]{9}, [bringt]{10} [das beste]{12,13} [Gewand]{11} [heraus]{10} und{14} [zieht es]{15} [ihm]{16} [an]{15}, und{17} [gebt]{18} [einen Ring]{19} [an]{20} [seine]{21,23} [Hand]{22} und{24} [Sandalen]{25} [an]{26} [die]{27} [Füsse]{28},",
 "LUK.15.23": "und{1} [holt]{2} [das Mastkalb]{3-6} [und schlachtet es]{7}, und{8} [wir wollen]{10} [essen]{9} [und feiern]{10},",
 "LUK.15.24": "[denn]{1} [dieser]{2} [mein]{3,5} [Sohn]{4} [war]{7} [tot]{6} und{8} [ist wieder lebendig geworden]{9}; [er war]{10} [verloren]{11} und{12} [ist gefunden worden]{13}.› Und{14} [sie fingen an]{15} [zu feiern]{16}.",
 "LUK.15.25": "[Sein]{3,5} [älterer]{6,7} [Sohn]{4} [aber]{2} [war]{1} [auf]{8} [dem Feld]{9}; und{10} [als]{11} [er auf dem Heimweg]{12} [in die Nähe]{13} [des Hauses]{14,15} [kam]{13}, [hörte er]{16} [Musik]{17} und{18} [Tanz]{19}.",
 "LUK.15.26": "Und{1} [er rief]{2} [einen]{3} [der Diener]{4,5} [herbei]{2} [und fragte]{6}, [was]{7} [das]{10} [wohl]{8} [sei]{9}.",
 "LUK.15.27": "[Der]{1} [aber]{2} [sagte]{3} [zu ihm]{4}: ‹[Dein]{6,8} [Bruder]{7} [ist gekommen]{9}, und{10} [dein]{12,14} [Vater]{13} [hat]{11} [das Mastkalb]{15-18} [geschlachtet]{11}, [weil]{19} er [ihn]{21} [gesund]{20} [zurückbekommen hat]{22}.› ~5(" + RIGHT + ")",
 "LUK.15.28": "[Da]{2} [wurde er zornig]{1} und{3} [wollte]{5} [nicht]{4} [hineingehen]{6}. [Sein]{7,10} [Vater]{9} [aber]{8} [kam heraus]{11} [und redete]{12} [ihm]{13} [zu]{12}.",
 "LUK.15.29": "[Er]{1} [aber]{2} [antwortete]{3} [seinem]{5,7} [Vater]{6} [und sagte]{4}: ‹[Sieh]{8}, [so viele]{9} [Jahre]{10} [diene ich]{11} [dir]{12} schon, und{13} [nie]{14} [habe ich]{17} [dein]{16} [Gebot]{15} [übertreten]{17}, und{18} [mir]{19} [hast du]{21} [nie]{20} [ein Zicklein]{22} [gegeben]{21}, [damit]{23} [ich]{28} [mit]{24} [meinen]{25,27} [Freunden]{26} [feiern könnte]{28}.",
 "LUK.15.30": "[Als]{1} [aber]{2} [dieser]{6} [dein]{3,5} [Sohn]{4} [gekommen ist]{14}, [der]{7} [dein]{9} [Hab und Gut]{10,11} [mit]{12} [Prostituierten]{13} [verprasst hat]{8}, [hast du]{15} [ihm]{16} [das Mastkalb]{17-19} [geschlachtet]{15}.›",
 "LUK.15.31": "[Er]{1} [aber]{2} [sagte]{3} [zu ihm]{4}: ‹[Kind]{5}, [du]{6} [bist]{10} [immer]{7} [bei]{8} [mir]{9}, und{11} [alles]{12}, [was]{13} [mein ist]{14}, [ist]{16} [dein]{15}.",
 "LUK.15.32": "[Man musste]{5} [aber]{2} [feiern]{1} und{3} [sich freuen]{4}; [denn]{6} [dieser]{10} [dein]{7,9} [Bruder]{8} [war]{12} [tot]{11} und{13} [ist lebendig geworden]{14}, und{15} war [verloren]{16} und{17} [ist gefunden worden]{18}.›»",
 # ------------------------------------------------------------ Kapitel 16
 "LUK.16.1": "[Er sagte]{1} [aber]{2} [auch]{3} [zu]{4} [den Jüngern]{5,6}: «[Es war]{9} [ein]{8} [reicher]{10} [Mensch]{7}, [der]{11} [einen Verwalter]{13} [hatte]{12}; und{14} [dieser]{15} [wurde]{16} [bei ihm]{17} [angezeigt]{16}, [dass er]{18} [sein]{20,22} [Vermögen]{21} [verschleudere]{19}.",
 "LUK.16.2": "Und{1} [er rief]{2} [ihn]{3} [zu sich]{2} [und sagte]{4} [zu ihm]{5}: ‹[Was]{6} [höre ich]{8} [da]{7} [über]{9} [dich]{10}? [Leg]{11} [die]{12} [Abrechnung]{13} [über]{14} [deine]{16} [Verwaltung]{15} [vor]{11}; [denn]{18} [du kannst]{19} [nicht]{17} [länger]{20} [Verwalter sein]{21}!›",
 "LUK.16.3": "[Da]{2} [sagte]{1} [der Verwalter]{5,6} [bei sich]{3,4}: ‹[Was]{7} [soll ich tun]{8}, [da]{9} [mein]{10,12} [Herr]{11} [mir]{16,17} [die]{14} [Verwaltung]{15} [wegnimmt]{13}? [Graben]{18} [kann ich]{20} [nicht]{19}, [zu betteln]{21} [schäme ich mich]{22}.",
 "LUK.16.4": "[Ich weiss]{1}, [was]{2} [ich tun werde]{3}, [damit]{4} [sie]{10} [mich]{11}, [wenn]{5} [ich]{6} [von]{7} [der]{8} [Verwaltung]{9} [abgesetzt bin]{6}, [in]{12} [ihre]{13,15} [Häuser]{14} [aufnehmen]{10}.›",
 "LUK.16.5": "Und{1} [er rief]{2} [die Schuldner]{5,6} [seines]{7,9} [Herrn]{8} [einzeln]{3,4} [zu sich]{2} [und sagte]{10} [zum]{11} [ersten]{12}: ‹[Wie viel]{13} [schuldest du]{14} [meinem]{15,17} [Herrn]{16}?›",
 "LUK.16.6": "[Der]{1} [aber]{2} [sagte]{3}: ‹[Hundert]{4} [Fass]{5} [Öl]{6}.› [Er]{7} [aber]{8} [sagte]{9} [zu ihm]{10}: ‹[Nimm]{11} [deinen]{12} [Schuldschein]{13,14} und{15} [setz dich]{16} [schnell]{17} [hin]{16}, [schreib]{18} [fünfzig]{19}!›",
 "LUK.16.7": "[Dann]{1} [sagte er]{3} [zu einem anderen]{2}: ‹[Und du]{4,5}, [wie viel]{6} [schuldest du]{7}?› [Der]{8} [aber]{9} [sagte]{10}: ‹[Hundert]{11} [Sack]{12} [Weizen]{13}.› [Er sagt]{14} [zu ihm]{15}: ‹[Nimm]{16} [deinen]{17} [Schuldschein]{18,19} und{20} [schreib]{21} [achtzig]{22}!›",
 "LUK.16.8": "Und{1} [der Herr]{3,4} [lobte]{2} [den unehrlichen]{7,8} [Verwalter]{5,6}, [weil]{9} [er]{11} [klug]{10} [gehandelt hatte]{11}; [denn]{12} [die Kinder]{13,14} [dieser]{15,17} [Welt]{16} [sind]{29} [im Umgang mit]{24} [ihresgleichen]{25-28} [klüger]{18} [als]{19} [die Kinder]{20,21} [des Lichts]{22,23}.",
 "LUK.16.9": "Und{1} [ich]{2} [sage]{4} [euch]{3}: [Macht]{6} [euch]{5} [Freunde]{7} [mit]{8} [dem]{9} [ungerechten]{11,12} [Mammon]{10}, [damit]{13} [sie]{16} [euch]{17}, [wenn]{14} er [zu Ende geht]{15}, [in]{18} [die]{19} [ewigen]{20} [Wohnungen]{21} [aufnehmen]{16}.",
 "LUK.16.10": "[Wer]{1} [im]{3} [Kleinsten]{4} [treu]{2} ist, [ist]{9} [auch]{5} [im]{6} [Grossen]{7} [treu]{8}; und{10} [wer]{11} [im]{12} [Kleinsten]{13} [unehrlich]{14} ist, [ist]{19} [auch]{15} [im]{16} [Grossen]{17} [unehrlich]{18}.",
 "LUK.16.11": "[Wenn]{1} [ihr]{9} [also]{2} [im Umgang mit]{3} [dem]{4} [ungerechten]{5} [Mammon]{6} [nicht]{8} [treu]{7} [gewesen seid]{9}, [wer]{12} [wird]{14} [euch]{13} [das]{10} [Wahre]{11} [anvertrauen]{14}?",
 "LUK.16.12": "Und{1} [wenn]{2} [ihr]{8} [mit]{3} [dem]{4} [fremden Gut]{5} [nicht]{7} [treu]{6} [gewesen seid]{8}, [wer]{11} [wird]{12} [euch]{13} [das]{9} [Eure]{10} [geben]{12}?",
 "LUK.16.13": "[Kein]{1} [Diener]{2} [kann]{3} [zwei]{4} [Herren]{5} [dienen]{6}; [denn]{8} [entweder]{7} [wird er]{11} [den]{9} [einen]{10} [hassen]{11} und{12} [den]{13} [anderen]{14} [lieben]{15}, [oder]{16} [er wird]{18} [zu dem einen]{17} [halten]{18} und{19} [den]{20} [anderen]{21} [verachten]{22}. [Ihr könnt]{24} [nicht]{23} [Gott]{25} [dienen]{26} und{27} [dem Mammon]{28}.»",
 "LUK.16.14": "[Das alles]{3,4} [hörten]{1} [aber]{2} [die Pharisäer]{5,6}, [die]{8} [geldgierig]{7} [waren]{8}, und{9} [sie rümpften die Nase]{10} [über ihn]{11}.",
 "LUK.16.15": "Und{1} [er sagte]{2} [zu ihnen]{3}: «[Ihr]{4} [seid]{5} [die]{6}, [die sich]{8} [vor]{9} [den Menschen]{10,11} [als gerecht hinstellen]{7}; [Gott]{12,14} [aber]{13} [kennt]{15} [eure]{16,18} [Herzen]{17}. [Denn]{19} [was]{20} [bei]{21} [den Menschen]{22} [hoch angesehen ist]{23}, ist [ein Gräuel]{24} [vor]{25} [Gott]{26,27}.",
 "LUK.16.16": "[Das Gesetz]{1,2} und{3} [die Propheten]{4,5} [reichen bis]{6} [zu Johannes]{7}; [von da an]{8,9} [wird]{14} [das Reich]{10,11} [Gottes]{12,13} [verkündigt]{14}, und{15} [jeder]{16} [drängt sich]{19} [hinein]{17,18}.",
 "LUK.16.17": "[Es ist]{3} [aber]{2} [leichter]{1}, [dass Himmel]{4,5} und{6} [Erde]{7,8} [vergehen]{9}, [als dass]{10} [ein einziges]{13} [Strichlein]{14} [des Gesetzes]{11,12} [wegfällt]{15}.",
 "LUK.16.18": "[Jeder]{1}, [der]{2} [seine]{4,6} [Frau]{5} [entlässt]{3} und{7} [eine andere]{9} [heiratet]{8}, [bricht die Ehe]{10}; und{11} [wer]{12} [eine]{13} [heiratet]{16}, [die]{13} [von]{14} [ihrem Mann]{15} [entlassen worden ist]{13}, [bricht die Ehe]{17}.",
 "LUK.16.19": "[Es war]{4} [aber]{2} [ein]{3} [reicher]{5} [Mensch]{1}; und{6} [er kleidete sich]{7} [in Purpur]{8} und{9} [feines Leinen]{10} [und feierte]{11} [Tag für Tag]{12,13} [in Saus und Braus]{14}.",
 "LUK.16.20": "[Ein]{3} [Armer]{1} [aber]{2} [namens]{4} [Lazarus]{5} [lag]{6} [vor]{7} [seinem]{8,10} [Tor]{9}, [voller Geschwüre]{11},",
 "LUK.16.21": "und{1} [er hätte sich gern]{2} [satt gegessen]{3} [an]{4} [dem]{5}, was [vom]{7,8} [Tisch]{9} [des Reichen]{10,11} [fiel]{6}; [ja]{12} [sogar]{13} [die Hunde]{14,15} [kamen]{16} [und leckten]{17} [seine]{18,20} [Geschwüre]{19}.",
 "LUK.16.22": "[Der Arme]{4,5} [aber]{2} [starb]{3} und{6} [wurde]{7} [von]{9} [den Engeln]{10,11} [in]{12} [Abrahams]{15} [Schoss]{13,14} [getragen]{7}. [Es starb]{16} [aber]{17} [auch]{18} [der Reiche]{19,20} und{21} [wurde begraben]{22}. ~8(αὐτόν «ihn» als Subjekt des Infinitivs; nicht eigens wiedergegeben) ~1(" + EGEN_SKIP_DE + ")",
 "LUK.16.23": "Und{1} [als er]{5} [im]{2,3} [Totenreich]{4}, [wo er]{9} [Qualen litt]{10,11}, [seine]{6,8} [Augen]{7} [erhob]{5}, [sieht er]{12} [Abraham]{13} [von]{14} [ferne]{15} und{16} [Lazarus]{17} [in]{18} [seinem]{19,21} [Schoss]{20}.",
 "LUK.16.24": "Und{1} [er]{2} [rief]{3} [und sagte]{4}: ‹[Vater]{5} [Abraham]{6}, [hab Erbarmen mit]{7} [mir]{8}, und{9} [schick]{10} [Lazarus]{11}, [damit]{12} [er]{13} [die]{14} [Spitze]{15} [seines]{16,18} [Fingers]{17} [ins Wasser]{19} [taucht]{13} und{20} [meine]{22,24} [Zunge]{23} [kühlt]{21}; [denn]{25} [ich leide]{26} [in]{27} [dieser]{28,30} [Flamme]{29}.›",
 "LUK.16.25": "[Abraham]{3} [aber]{2} [sagte]{1}: ‹[Kind]{4}, [denk daran]{5}, [dass]{6} [du]{7} [dein]{8,10} [Gutes]{9} [in]{11} [deinem]{12,14} [Leben]{13} [empfangen hast]{7}, und{15} [Lazarus]{16} [ebenso]{17} [das]{18} [Schlechte]{19}. [Jetzt]{20} [aber]{21} [wird er]{23} [hier]{22} [getröstet]{23}, [du]{24} [aber]{25} [leidest]{26}.",
 "LUK.16.26": "Und{1} [zu]{2} [alledem]{3,4} [ist]{11} [zwischen]{5} [uns]{6} und{7} [euch]{8} [eine grosse]{10} [Kluft]{9} [festgelegt]{11}, [damit]{12} [die]{13}, die [von hier]{16} [zu]{17} [euch]{18} [hinübergehen]{15} [wollen]{14}, [es nicht]{19} [können]{20} [und auch keiner]{21} [von dort]{22} [zu]{23} [uns]{24} [herüberkommt]{25}.›",
 "LUK.16.27": "[Da]{2} [sagte er]{1}: ‹[Dann]{5} [bitte ich]{3} [dich]{4}, [Vater]{6}, [dass]{7} [du]{8} [ihn]{9} [in]{10} [das Haus]{11,12} [meines]{13,15} [Vaters]{14} [schickst]{8};",
 "LUK.16.28": "[ich habe]{1} [nämlich]{2} [fünf]{3} [Brüder]{4} – [er soll]{5} [sie]{7} [eindringlich warnen]{6}, [damit]{8} [nicht]{9} [auch]{10} [sie]{11} [an]{13} [diesen]{14,16} [Ort]{15} [der Qual]{17,18} [kommen]{12}.›",
 "LUK.16.29": "[Abraham]{3} [aber]{2} [sagt]{1}: ‹[Sie haben]{4} [Mose]{5} und{6} [die Propheten]{7,8}; [auf die]{10} [sollen sie hören]{9}!›",
 "LUK.16.30": "[Er]{1} [aber]{2} [sagte]{3}: ‹[Nein]{4}, [Vater]{5} [Abraham]{6}; [aber]{7} [wenn]{8} [jemand]{9} [von]{10} [den Toten]{11} [zu]{13} [ihnen]{14} [kommt]{12}, [werden sie umkehren]{15}.›",
 "LUK.16.31": "[Da]{2} [sagte er]{1} [zu ihm]{3}: ‹[Wenn]{4} [sie]{10} [auf Mose]{5} und{6} [die Propheten]{7,8} [nicht]{9} [hören]{10}, [werden sie sich]{17} [auch nicht]{11} [überzeugen lassen]{17}, [wenn]{12} [jemand]{13} [von]{14} [den Toten]{15} [aufersteht]{16}.›»",
 # ------------------------------------------------------------ Kapitel 17 (17,36 fehlt im SBLGNT)
 "LUK.17.1": "[Er sagte]{1} [aber]{2} [zu]{3} [seinen]{4,6} [Jüngern]{5}: «[Es ist unvermeidlich]{7,8,12}, [dass]{9} [Verführungen]{10,11} [kommen]{13}; [doch]{14} [weh]{15} dem, [durch]{16} [den]{17} [sie kommen]{18}!",
 "LUK.17.2": "[Es wäre besser]{1} [für ihn]{2}, [wenn]{3} [ihm]{10} [ein Mühlstein]{4,5} [um]{7} [den]{8} [Hals]{9} [gelegt]{6} und{11} er [ins]{13,14} [Meer]{15} [geworfen würde]{12}, [als dass]{16,17} [er]{18} [einen]{22} [dieser]{19,21} [Kleinen]{20} [zu Fall bringt]{18}.",
 "LUK.17.3": "[Gebt acht]{1} [auf euch selbst]{2}! [Wenn]{3} [dein]{5,7} [Bruder]{6} [sündigt]{4}, [weise]{8} [ihn]{9} [zurecht]{8}; und{10} [wenn]{11} [er umkehrt]{12}, [vergib]{13} [ihm]{14}.",
 "LUK.17.4": "Und{1} [wenn]{2} [er]{6} [siebenmal]{3} [am]{4} [Tag]{5} [gegen]{7} [dich]{8} [sündigt]{6} und{9} [siebenmal]{10} [zu]{12} [dir]{13} [zurückkommt]{11} [und sagt]{14}: ‹[Es tut mir leid]{15}›, [sollst du]{16} [ihm]{17} [vergeben]{16}.»",
 "LUK.17.5": "Und{1} [die Apostel]{3,4} [sagten]{2} [zum]{5} [Herrn]{6}: «[Gib]{7} [uns]{8} [mehr]{7} [Glauben]{9}!»",
 "LUK.17.6": "[Der Herr]{3,4} [aber]{2} [sagte]{1}: «[Wenn]{5} [ihr]{6} [Glauben]{7} [hättet]{6} [wie]{8} [ein Senfkorn]{9,10}, [würdet ihr]{11,12} [zu]{13} [diesem]{15} [Maulbeerbaum]{14} [sagen]{11,12}: ‹[Entwurzle dich]{16} und{17} [verpflanze dich]{18} [ins]{19,20} [Meer]{21}!›, und{22} [er würde]{23,24} [euch]{25} [gehorchen]{23,24}.",
 "LUK.17.7": "[Wer]{1} [aber]{2} [von]{3} [euch]{4}, [der]{6} [einen Knecht]{5} [hat]{6}, [der pflügt]{7} [oder]{8} [Vieh hütet]{9}, [wird]{15} [zu ihm]{16}, [wenn er]{11} [vom]{12,13} [Feld]{14} [hereinkommt]{11}, [sagen]{15}: ‹[Komm]{18} [sofort]{17} [her]{18} [und setz dich zu Tisch]{19}›? ~10(ὅς nimmt τίς wieder auf; nicht eigens wiedergegeben)",
 "LUK.17.8": "[Wird er]{3} [nicht]{2} [vielmehr]{1} [zu ihm]{4} [sagen]{3}: ‹[Bereite vor]{5}, [was]{6} [ich zu Abend esse]{7}, und{8} [binde dir die Schürze um]{9} [und bediene]{10} [mich]{11}, [bis]{12} [ich gegessen]{13} und{14} [getrunken habe]{15}; und{16} [danach]{17,18} [wirst]{19} [du]{22} [essen]{19} und{20} [trinken]{21}›?",
 "LUK.17.9": "[Dankt er]{2,3} [etwa]{1} [dem]{4} [Knecht]{5}, [weil]{6} [er]{7} [getan hat]{7}, [was]{8} [ihm aufgetragen war]{9}?",
 "LUK.17.10": "[So]{1} [auch]{2} [ihr]{3}: [Wenn]{4} [ihr]{5} [alles]{6} [getan habt]{5}, [was]{7} [euch]{9} [aufgetragen ist]{8}, [sagt]{10}: ‹[Wir sind]{14} [unnütze]{13} [Knechte]{12}; [wir haben getan]{18}, [was]{15} [wir]{16} [zu tun]{17} [schuldig waren]{16}.›» ~11(" + RIGHT + ")",
 "LUK.17.11": "Und{1} [es geschah]{2} [auf]{3,4} [dem Weg]{5} [nach]{6} [Jerusalem]{7}, [da]{8} [zog]{10} [er]{9} [mitten]{12} [durch]{11} [Samarien]{13} und{14} [Galiläa]{15}.",
 "LUK.17.12": "Und{1} [als er]{3} [in]{4} [ein]{5} [Dorf]{6} [hineinging]{2}, [kamen ihm]{7} [zehn]{8} [aussätzige]{9} [Männer]{10} [entgegen]{7}; [die]{11} [blieben]{12} [in der Ferne]{13} [stehen]{12}.",
 "LUK.17.13": "Und{1} [sie]{2} [erhoben]{3} [die Stimme]{4} [und riefen]{5}: «[Jesus]{6}, [Meister]{7}, [hab Erbarmen mit]{8} [uns]{9}!»",
 "LUK.17.14": "Und{1} [als er sie sah]{2}, [sagte er]{3} [zu ihnen]{4}: «[Geht]{5} [und zeigt]{6} [euch]{7} [den Priestern]{8,9}!» Und{10} [während]{12,13} [sie]{15} [hingingen]{14}, [wurden sie rein]{16}. ~11(" + EGEN_SKIP_DE + ")",
 "LUK.17.15": "[Einer]{1} [von]{3} [ihnen]{4} [aber]{2}, [als er sah]{5}, [dass]{6} [er geheilt war]{7}, [kehrte um]{8} [und pries]{12} [Gott]{13,14} [mit]{9} [lauter]{11} [Stimme]{10},",
 "LUK.17.16": "und{1} [er fiel]{2} [auf]{3} [das Gesicht]{4} [zu]{5} [seinen]{6,8} [Füssen]{7} [und dankte]{9} [ihm]{10}. Und{11} [er]{12} [war]{13} [ein Samaritaner]{14}.",
 "LUK.17.17": "[Jesus]{3,4} [aber]{2} [antwortete]{1} [und sagte]{5}: «[Sind]{9} [nicht]{6} [die zehn]{7,8} [rein geworden]{9}? [Wo]{13} sind [aber]{11} [die neun]{10,12}?",
 "LUK.17.18": "[Hat sich]{2} [keiner]{1} [gefunden]{2}, [der zurückkehrte]{3}, [um]{4} [Gott]{6,7} [die Ehre]{5} [zu geben]{4}, [ausser]{8,9} [diesem]{10,12} [Fremden]{11}?»",
 "LUK.17.19": "Und{1} [er sagte]{2} [zu ihm]{3}: «[Steh auf]{4} [und geh]{5}! [Dein]{6,8} [Glaube]{7} [hat]{9} [dich]{10} [gerettet]{9}.»",
 "LUK.17.20": "[Als er]{1} [aber]{2} [von]{3} [den Pharisäern]{4,5} [gefragt wurde]{1}, [wann]{6} [das Reich]{8,9} [Gottes]{10,11} [kommt]{7}, [antwortete er]{12} [ihnen]{13} und{14} [sagte]{15}: «[Das Reich]{18,19} [Gottes]{20,21} [kommt]{17} [nicht]{16} [so, dass man es beobachten könnte]{22,23};",
 "LUK.17.21": "[man wird]{2} [auch nicht]{1} [sagen]{2}: ‹[Seht]{3}, [hier]{4}!› [oder]{5}: ‹[Dort]{6}!› [Denn]{8} [seht]{7}, [das Reich]{9,10} [Gottes]{11,12} [ist]{15} [mitten unter]{13} [euch]{14}.»",
 "LUK.17.22": "[Zu]{3} [den Jüngern]{4,5} [aber]{2} [sagte er]{1}: «[Es werden]{6} [Tage]{7} [kommen]{6}, [da]{8} [werdet ihr euch danach sehnen]{9}, [einen]{10} [der Tage]{11,12} [des Menschensohns]{13-16} [zu sehen]{17}, und{18} [ihr werdet]{20} ihn [nicht]{19} [sehen]{20}.",
 "LUK.17.23": "Und{1} [man wird]{2} [euch]{3} [sagen]{2}: ‹[Seht]{4}, [dort]{5}!› ‹[Seht]{6}, [hier]{7}!› [Geht]{9} [nicht]{8} [hin]{9}, [und lauft]{11} [nicht]{10} [hinterher]{11}!",
 "LUK.17.24": "[Denn]{2} [wie]{1} [der Blitz]{3,4}, [wenn er aufzuckt]{5}, [von]{6} [einem Ende]{7} [des Himmels]{8-10} [bis zum anderen]{11-14} [leuchtet]{15}, [so]{16} [wird]{17} [der Menschensohn]{18-21} [sein]{17} [an]{22} [seinem]{23,25} [Tag]{24}.",
 "LUK.17.25": "[Zuerst]{1} [aber]{2} [muss]{3} [er]{4} [viel]{5} [leiden]{6} und{7} [von]{9} [diesem]{10,12} [Geschlecht]{11} [verworfen werden]{8}.",
 "LUK.17.26": "Und{1} [wie]{2} [es]{3} [in]{4} [den Tagen]{5,6} [Noahs]{7} [war]{3}, [so]{8} [wird es]{9} [auch]{10} [in]{11} [den Tagen]{12,13} [des Menschensohns]{14-17} [sein]{9}:",
 "LUK.17.27": "[Sie assen]{1}, [sie tranken]{2}, [sie heirateten]{3} [und wurden verheiratet]{4}, [bis]{5} [zu dem Tag]{7}, [an dem]{6} [Noah]{9} [in]{10} [die Arche]{11,12} [ging]{8}; und{13} [die Flut]{15,16} [kam]{14} und{17} [vernichtete]{18} [alle]{19}.",
 "LUK.17.28": "[Ebenso]{1}, [wie]{2} [es]{3} [in]{4} [den Tagen]{5,6} [Lots]{7} [war]{3}: [Sie assen]{8}, [sie tranken]{9}, [sie kauften]{10}, [sie verkauften]{11}, [sie pflanzten]{12}, [sie bauten]{13};",
 "LUK.17.29": "[an dem Tag]{1,3} [aber]{2}, als [Lot]{5} [aus]{6} [Sodom]{7} [wegging]{4}, [regnete es]{8} [Feuer]{9} und{10} [Schwefel]{11} [vom]{12} [Himmel]{13} und{14} [vernichtete]{15} [alle]{16}.",
 "LUK.17.30": "[Genauso]{1-3} [wird es]{4} [an dem Tag]{6} [sein]{4}, [an dem]{5} [der Menschensohn]{7-10} [offenbart wird]{11}.",
 "LUK.17.31": "[An]{1} [jenem]{2,3} [Tag]{4}: [Wer]{5} [auf]{7} [dem]{8} [Dach]{9} [ist]{6} und{10} [seine]{11,13} [Sachen]{12} [im]{14,15} [Haus]{16} hat, [der steige]{18} [nicht]{17} [hinab]{18}, [um sie]{20} [zu holen]{19}; und{21} [wer]{22} [auf]{23} [dem Feld]{24} ist, [der kehre]{27} [ebenso]{25} [nicht]{26} [zurück]{27} [zu dem]{28,29}, [was hinter ihm liegt]{30}.",
 "LUK.17.32": "[Denkt an]{1} [die Frau]{2,3} [Lots]{4}!",
 "LUK.17.33": "[Wer]{1,2} [sein]{4,6} [Leben]{5} [zu bewahren]{7} [sucht]{3}, [wird]{8} [es]{9} [verlieren]{8}; [wer]{10,12} es [aber]{11} [verliert]{13}, [wird]{14} [es]{15} [am Leben erhalten]{14}.",
 "LUK.17.34": "[Ich sage]{1} [euch]{2}: In [dieser]{3,4} [Nacht]{5} [werden]{6} [zwei]{7} [in]{8} [einem]{10} [Bett]{9} [liegen]{6}; [der eine]{11,12} [wird mitgenommen]{13} und{14} [der andere]{15,16} [zurückgelassen]{17}.",
 "LUK.17.35": "[Zwei Frauen]{2} [werden]{1} [zusammen]{4-6} [Korn mahlen]{3}; [die eine]{7,8} [wird mitgenommen]{9}, [die andere]{10,12} [aber]{11} [zurückgelassen]{13}.»",
 "LUK.17.37": "Und{1} [sie antworten]{2} [und sagen]{3} [zu ihm]{4}: «[Wo]{5}, [Herr]{6}?» [Er]{7} [aber]{8} [sagte]{9} [zu ihnen]{10}: «[Wo]{11} [der Leichnam]{12,13} ist, [dort]{14} [werden sich]{18} [auch]{15} [die Geier]{16,17} [sammeln]{18}.»",
}

GSW = {
 # ------------------------------------------------------------ Kapitel 13
 "LUK.13.1": "[Zur]{4} [gliiche]{5,6} [Ziit]{7} [sind]{1} [aber]{2} [es paar]{3} [da gsii]{1}, [wo]{8} [ihm]{9} [vo]{10} [de]{11} [Galiläer]{12} [verzellt händ]{8}, [wo]{13} [de Pilatus]{16} [ires Bluet]{14,15} [mit]{18} [ire]{19,21} [Opfer]{20} [vermischt hät]{17}.",
 "LUK.13.2": "Und{1} [er hät]{3} [ine]{4} [gantwortet]{2}: «[Meined ir]{5}, [dass]{6} [die]{9} [Galiläer]{7,8} [grösseri Sünder]{10} [gsii sind]{15} [als]{11} [all di andere]{12,13} [Galiläer]{14}, [wil]{16} [si]{18} [das]{17} [händ müese erliide]{18}?",
 "LUK.13.3": "[Nei]{1}, [säg ich]{2} [öi]{3}; [aber]{4} [wänn]{5} [ir]{7} [nöd]{6} [umchehred]{7}, [gönd ir]{10} [alli]{8} [gliich]{9} [zgrund]{10}.",
 "LUK.13.4": "[Oder]{1} [di]{2,3} [achtzäh]{4}, [wo]{6} [de Turm]{8,9} [z]{10,11} [Siloah]{12} [uf si]{5} [gheit isch]{7} und{13} [si]{15} [umbracht hät]{14}: [Meined ir]{16}, [dass]{17} [die]{18} [schuldiger]{19} [gsii sind]{20} [als]{21} [all di andere]{22,23} [Lüüt]{24}, [wo]{25} [z Jerusalem]{27} [wohned]{26}?",
 "LUK.13.5": "[Nei]{1}, [säg ich]{2} [öi]{3}; [aber]{4} [wänn]{5} [ir]{7} [nöd]{6} [umchehred]{7}, [gönd ir]{10} [alli]{8} [gnau eso]{9} [zgrund]{10}.»",
 "LUK.13.6": "[Er hät]{1} [aber]{2} [das]{3} [Gliichnis]{4,5} [verzellt]{1}: «[Öpper]{8} [hät]{7} [i]{10} [sim]{11,13} [Wiibärg]{12} [en Fiigebaum]{6} [pflanzt]{9} [ghaa]{7}; und{14} [er isch]{15} [choo]{15} [und hät]{16} [a]{18} [ihm]{19} [Frucht]{17} [gsuecht]{16} und{20} [hät]{22} [keini]{21} [gfunde]{22}.",
 "LUK.13.7": "[Da]{2} [hät er]{1} [zum]{3,4} [Wiigärtner]{5} [gseit]{1}: ‹[Lueg]{6}, [sit]{9,10} [drü]{7} [Jahr]{8} [chume ich]{11} [und sueche]{12} [Frucht]{13} [a]{14} [däm]{15,17} [Fiigebaum]{16} und{18} [finde]{20} [keini]{19}. [Hau]{21} [en]{22} [um]{21}! [Für was]{23} [nimmt er]{27} [au no]{24} [em Bode]{25,26} [d Chraft]{27} [wäg]{27}?›",
 "LUK.13.8": "[Er]{1} [git]{3,4} [em]{5} [aber]{2} [zur Antwort]{3,4}: ‹[Herr]{6}, [la]{7} [en]{8} [no]{9} [das]{10,11} [Jahr]{12} [staa]{7}, [bis]{13,14} [ich]{15} [rund um]{16} [en]{17} [umegrabe]{15} und{18} [Mischt]{20} [driitaa han]{19}.",
 "LUK.13.9": "[Und wänn]{1} [er]{3} [i Zuekunft]{5-7} [doch]{2} [Frucht]{4} [bringt]{3} – guet; [wänn]{8} [aber]{9} [nöd]{10}, [dänn hausch]{11} [en]{12} [um]{11}.›»",
 "LUK.13.10": "[Er hät]{1,3} [aber]{2} [amene Sabbat]{8-10} [i]{4} [einere]{5} [vo de Synagoge]{6,7} [glehrt]{1,3}.",
 "LUK.13.11": "Und{1} [lueg]{2}, da isch [e Frau]{3} gsii, [wo]{5} [sit achtzäh]{8} [Jahr]{7} [en Geischt]{4} [vo Chrankheit]{6} [ghaa hät]{5}; und{9} [si isch]{10} [chrumm]{11} [gsii]{10} und{12} [hät sich]{15} [nöd]{13} [ganz]{16-18} [chöne]{14} [ufrichte]{15}.",
 "LUK.13.12": "[Wo]{1} [aber]{2} [Jesus]{4,5} [si]{3} [gseh hät]{1}, [hät er si zu sich grüeft]{6} und{7} [zu ere]{9} [gseit]{8}: «[Frau]{10}, [du bisch]{11} [vo]{12} [dinere]{14} [Chrankheit]{13} [befreit]{11}!»",
 "LUK.13.13": "Und{1} [er hät]{2} [ere]{3} [d]{4} [Händ]{5} [ufgleit]{2}; und{6} [sofort]{7} [hät si sich ufgrichtet]{8}, und{9} [si hät]{10} [Gott]{11,12} [globt]{10}.",
 "LUK.13.14": "[De Vorsteher vo de Synagoge]{3,4} [isch]{5} [aber]{2} [hässig gsii]{5}, [dass]{6} [Jesus]{10,11} [am]{7} [Sabbat]{8} [gheilt hät]{9}; [er hät s Wort gnoo]{1} [und hät]{12} [zur]{13} [Mängi]{14} [gseit]{12}: «[Es git]{18} [sächs]{16} [Täg]{17}, [wo]{19,20} [me schaffe]{22} [mues]{21}. [A dene]{23,24} [chömed]{26} [also]{25} [und lönd öi heile]{27}, und{28} [nöd]{29} [am]{30} [Sabbattag]{31-33}!» ~15(" + RIGHT_G + ")",
 "LUK.13.15": "[De Herr]{4,5} [hät]{1} [ihm]{3} [aber]{2} [gantwortet]{1} und{6} [gseit]{7}: «[Ir Hüüchler]{8}! [Bindt]{14} [nöd]{13} [jede]{9} [vo öi]{10} [am]{11} [Sabbat]{12} [sin]{17} [Ochs]{15,16} [oder]{18} [sin Esel]{19,20} [vo]{21} [de]{22} [Chrippe]{23} [ab]{14} und{24} [füert en use]{25} [und git em z trinke]{26}?",
 "LUK.13.16": "[Die]{1} [isch]{5} [aber]{2} [e Tochter]{3} [vom Abraham]{4}, und [de Satan]{8,9} [hät si bunde]{6,7} – [lueged]{10}, [achtzäh]{11-13} [Jahr]{14} lang! [Hett]{16} si [nöd]{15} [am Sabbattag]{22-25} [vo]{18} [dere]{19,21} [Fessle]{20} [müese]{16} [glöst wärde]{17}?»",
 "LUK.13.17": "Und{1} [won er]{4} [das]{2} [gseit hät]{3}, [händ sich]{5} [alli]{6} [sini]{9} [Gägner]{7,8} [gschämt]{5}; und{10} [di ganz]{11,12} [Mängi]{13} [hät sich gfröit]{14} [über]{15} [all]{16} [di]{17} [herrliche Sache]{18}, [wo]{19} [dur]{21} [ihn]{22} [passiert sind]{20}.",
 "LUK.13.18": "[Dänn]{2} [hät er gseit]{1}: «[Wäm]{3} [gliicht]{4,5} [s Riich]{6,7} [vo Gott]{8,9}, und{10} [mit was]{11} [söll ich]{12} [s]{13} [vergliiche]{12}?",
 "LUK.13.19": "[Es gliicht]{1,2} [eme Sänfchorn]{3,4}, [won]{5} [en Mänsch]{7} [gnoo]{6} [und i]{9} [sin]{11} [Garte]{10} [gsetzt hät]{8}; und{12} [es isch gwachse]{13} und{14} [isch]{15} [en]{16} [Baum]{17} [worde]{15}, und{18} [d Vögel]{19,20} [vom Himmel]{21,22} [händ]{23} [i]{24} [sine]{25,27} [Äscht]{26} [gnischtet]{23}.»",
 "LUK.13.20": "Und{1} [wider]{2} [hät er gseit]{3}: «[Mit was]{4} [söll ich]{5} [s Riich]{6,7} [vo Gott]{8,9} [vergliiche]{5}?",
 "LUK.13.21": "[Es gliicht]{1,2} [em Suurteig]{3}, [wo]{4} [e Frau]{6} [gnoo]{5} [und under]{8} [drü]{11} [Mass]{10} [Mehl]{9} [gmischt hät]{7}, [bis]{12,13} [s Ganze]{15} [dursüüret gsii isch]{14}.»",
 "LUK.13.22": "Und{1} [er isch]{2} [dur]{3} [Städt]{4} und{5} [Dörfer]{6} [zoge]{2} [und hät glehrt]{7}, und{8} [er hät]{10} [sin Wäg]{9} [uf]{11} [Jerusalem]{12} [gnoo]{10}.",
 "LUK.13.23": "[Da]{2} [hät]{1} [öpper]{3} [zuen em]{4} [gseit]{1}: «[Herr]{5}, sind s [nur wenigi]{7}, [wo]{8} [grettet wärded]{9}?» [Er]{10} [hät]{12} [aber]{11} [zu]{13} [ine]{14} [gseit]{12}: ~6(εἰ leitet di direkt Frag ii)",
 "LUK.13.24": "«[Gänd alles]{1}, [dass ir]{2} [dur]{3} [di äng]{4,5} [Tür]{6} [ine chömed]{2}! [Dänn]{7} [ich säge]{9} [öi]{10}: [Vili]{8} [wärded probiere]{11} [ine z choo]{12} und{13} [s]{15} [nöd]{14} [schaffe]{15}.",
 "LUK.13.25": "[Sobald]{1-3} [de Huusherr]{5,6} [ufgstande isch]{4} und{7} [d]{9} [Tür]{10} [bschlosse hät]{8} [und ir]{11} [aafanged]{12}, [dusse]{13} [z staa]{14} und{15} [a]{17} [d Tür]{18} [z chlopfe]{16} [und z säge]{19}: ‹[Herr]{20}, [mach]{21} [öis]{22} [uuf]{21}!›, [dänn]{23} [wird er]{24,25} [öi]{26} [antworte]{24,25}: ‹[Ich weiss]{28} [nöd]{27}, [wohär]{30} [ir]{29} [sind]{31}.›",
 "LUK.13.26": "[Dänn]{1} [wärded ir aafange]{2} [z säge]{3}: ‹[Mir händ]{4} [vor]{5} [dir]{6} [gässe]{4} und{7} [trunke]{8}, und{9} [uf]{10} [öise]{11,13} [Strasse]{12} [häsch glehrt]{14}.›",
 "LUK.13.27": "Und{1} [er wird]{2,3} [zu öi]{4} [säge]{2,3}: ‹[Ich weiss]{6} [nöd]{5}, [wohär]{7} [ir sind]{8}. [Gönd wäg]{9} [vo]{10} [mir]{11}, [ir alli]{12}, [wo Unrächt tüend]{13,14}!›",
 "LUK.13.28": "[Deet]{1} [wird]{2} [es Briegge]{3,4} und{5} [es Zähnechnirsche]{6-9} [sii]{2}, [wänn]{10} [ir]{11} [de Abraham]{12} und{13} [de Isaak]{14} und{15} [de Jakob]{16} und{17} [alli]{18} [Prophete]{19,20} [im]{21,22} [Riich]{23} [vo Gott]{24,25} [gsehnd]{11}, [während]{27} [ir sälber]{26} [usegrüert wärded]{28,29}.",
 "LUK.13.29": "Und{1} [si wärded]{2} [vo]{3} [Oschte]{4} und{5} [Weschte]{6} und{7} [vo]{8} [Norde]{9} und{10} [Süde]{11} [choo]{2} und{12} [im]{14,15} [Riich]{16} [vo Gott]{17,18} [am Tisch ligge]{13}.",
 "LUK.13.30": "Und{1} [lueged]{2}, [es git]{3} [Letschti]{4}, [wo]{5} [Erschti]{7} [sii wärded]{6}, und{8} [es git]{9} [Erschti]{10}, [wo]{11} [Letschti]{13} [sii wärded]{12}.»",
 "LUK.13.31": "[Grad i dere]{1-3} [Stund]{4} [sind]{5} [es paar]{6} [Pharisäer]{7} [choo]{5} [und händ]{8} [zuen em]{9} [gseit]{8}: «[Brich uuf]{10} und{11} [gang]{12} [vo da wäg]{13}, [dänn]{14} [de Herodes]{15} [wott]{16} [dich]{17} [umbringe]{18}!»",
 "LUK.13.32": "Und{1} [er hät]{2} [zu ine]{3} [gseit]{2}: «[Gönd]{4} [und säged]{5} [däm]{6,8} [Fuchs]{7}: ‹[Lueg]{9}, [ich triibe]{10} [Dämone]{11} [uus]{10} und{12} [heile Chranki]{13,14} [hüt]{15} und{16} [morn]{17}, und{18} [am dritte Tag]{19,20} [bin ich am Ziil]{21}.›",
 "LUK.13.33": "[Aber]{1} [ich]{3} [mues]{2} [hüt]{4} und{5} [morn]{6} und{7} [am nöchschte Tag]{8,9} [wiiterzieh]{10}; [dänn]{11} [es gaat]{13} [nöd]{12} [aa]{13}, [dass en Prophet]{14} [usserhalb]{16} [vo Jerusalem]{17} [umchunnt]{15}.",
 "LUK.13.34": "[Jerusalem]{1}, [Jerusalem]{2}, [du, wo]{3} [d Prophete]{5,6} [umbringsch]{4} und{7} [die]{9} [steinigisch]{8}, [wo zu]{11} [dir]{12} [gschickt wärded]{10} – [wie mängisch]{13} [han ich]{14} [dini]{18} [Chind]{16,17} [wele]{14} [sammle]{15}, [wien]{19,20} [es Huen]{21} [sini]{22,23} [Bibeli]{24} [under]{25} [d]{26} [Flügel]{27} nimmt, und{28} [ir händ]{30} [nöd]{29} [wele]{30}!",
 "LUK.13.35": "[Lueged]{1}, [öies]{6} [Huus]{4,5} [wird]{2} [öi]{3} [überlaa]{2}. [Ich säge]{7} [öi]{9} [aber]{8}: [Ir wärded]{12} [mich]{13} [nüme]{10,11} [gseh]{12}, [bis]{14} [d Ziit chunnt]{15}, [wo]{16} [ir säged]{17}: ‹[Gsägnet]{18} seig [dä]{19}, [wo]{20} [im]{21} [Name]{22} [vom Herr]{23} [chunnt]{20}!›»",
 # ------------------------------------------------------------ Kapitel 14
 "LUK.14.1": "Und{1} [es isch gsii]{2}: [Won]{3,4} [er]{6} [amene Sabbat]{14} [is]{7} [Huus]{8} [vo eim]{9} [vo de füerende]{10,11} [Pharisäer]{12,13} [zum Ässe]{15,16} [choo isch]{5}, [da]{17} [händ]{19,20} [si]{18} [en]{21} [gnau beobachtet]{19,20}.",
 "LUK.14.2": "Und{1} [lueg]{2}, [vor]{7} [ihm]{8} [isch]{5} [en]{4} [Mänsch]{3} [gsii]{5}, [wo Wassersucht ghaa hät]{6}.",
 "LUK.14.3": "Und{1} [Jesus]{3,4} [hät s Wort gnoo]{2} und [hät]{5} [zu]{6} [de]{7} [Gsetzeslehrer]{8} und{9} [Pharisäer]{10} [gseit]{5}: «[Isch es erlaubt]{12}, [am]{13} [Sabbat]{14} [z heile]{15}, [oder]{16} [nöd]{17}?» ~11(λέγων «sägend» nöd eigens widergää)",
 "LUK.14.4": "[Si]{1} [händ]{3} [aber]{2} [gschwige]{3}. Und{4} [er hät en aagfasst]{5}, [hät]{6} [en]{7} [gheilt]{6} und{8} [hät en la gaa]{9}.",
 "LUK.14.5": "Und{1} [er hät]{4} [zu]{2} [ine]{3} [gseit]{4}: «[Wär]{5} [vo öi]{6} [zieht]{16} [sin]{5} [Sohn]{7} [oder]{8} [Ochs]{9} [nöd]{14} [grad]{15} [use]{16}, wänn [er]{17} [am]{18} [Sabbattag]{19-21} [in]{10} [e Brunne]{11} [gheit]{12}?» ~13(καί verbindet d Satzteil; nöd eigens widergää)",
 "LUK.14.6": "Und{1} [si händ]{3} [dadruf]{5,6} [nüüt]{2} [chöne]{3} [erwidere]{4}.",
 "LUK.14.7": "[Er hät]{1} [aber]{2} [de]{3,4} [Iigladne]{5} [es Gliichnis]{6} [verzellt]{1}, [wil er gmerkt hät]{7}, [wie]{8} [si sich]{11} [d]{9} [Ehreplätz]{10} [usgsuecht händ]{11}, [und hät]{12} [zu]{13} [ine]{14} [gseit]{12}:",
 "LUK.14.8": "«[Wänn]{1} [di]{2} [öpper]{4} [a]{5} [e Hochziit]{6} [iiladt]{2}, [sitz]{8} [nöd]{7} [uf]{9} [de]{10} [Ehreplatz]{11}; [villicht]{12} [hät er]{17,18} [en Vornähmere]{13} [als dich]{14} [iiglade]{15,16}, ~3(ὑπό «vo» isch im Aktiv nöd nötig)",
 "LUK.14.9": "und{1} [dä]{3}, [wo]{7} [dich]{4} und{5} [ihn]{6} [iiglade hät]{7}, [wird]{8} [choo]{2} [und zu dir]{9} [säge]{8}: ‹[Mach]{10} [däm]{11} [Platz]{12}!›, und{13} [dänn]{14} [faasch]{15} [mit Schand]{16,17} [aa]{15}, [de]{18} [letscht]{19} [Platz]{20} [z näh]{21}.",
 "LUK.14.10": "[Sondern]{1} [wänn]{2} [me dich iiladt]{3}, [gang ane]{4} [und sitz]{5} [uf]{6} [de]{7} [letscht]{8} [Platz]{9}, [damit]{10} [dä]{13}, [wo]{14} [dich]{15} [iiglade hät]{14}, [zu dir]{17} [seit]{16}, [wänn]{11} [er chunnt]{12}: ‹[Fründ]{18}, [rutsch]{19} [wiiter ufe]{20}!› [Dänn]{21} [häsch du]{22,23} [Ehr]{24} [vor]{25} [allne]{26}, [wo]{27} [mit dir]{29} [am Tisch sind]{28}.",
 "LUK.14.11": "[Dänn]{1} [jede]{2}, [wo]{3} [sich]{5} [sälber erhöcht]{4}, [wird ernidriget]{6}, und{7} [wär]{8} [sich]{10} [sälber ernidriget]{9}, [wird erhöcht]{11}.»",
 "LUK.14.12": "[Er hät]{1} [aber]{2} [au]{3} [zu däm]{4} [gseit]{1}, [won]{5} [en]{6} [iiglade hät]{5}: «[Wänn]{7} [du]{8} [es Zmittag]{9} [oder]{10} [es Znacht]{11} [gisch]{8}, [lad]{13} [nöd]{12} [dini]{14,16} [Fründ]{15} [ii]{13} [und au nöd]{17} [dini]{18,20} [Brüeder]{19} [und au nöd]{21} [dini]{22,24} [Verwandte]{23} [und au nöd]{25} [riichi]{27} [Nachbere]{26}; [suscht]{28} [laded]{31} [si]{30} [dich]{32} [au]{29} [wider ii]{31}, und{33} [es wird]{34} [dir]{36} [vergolte]{35}.",
 "LUK.14.13": "[Sondern]{1} [wänn]{2} [du]{4} [es Fäscht]{3} [gisch]{4}, [lad]{5} [Armi]{6}, [Versehrti]{7}, [Lahmi]{8} und [Blindi]{9} [ii]{5};",
 "LUK.14.14": "und{1} [du bisch]{3} [selig]{2}, [wil]{4} [si]{6} [nüüt]{5} [händ]{6}, [zum]{7} [dir]{8} [s zruggzgää]{7}; [dänn]{10} [es wird]{9} [dir]{11} [vergolte]{9} [bi]{12} [de]{13} [Uferstehig]{14} [vo de Grächte]{15,16}.»",
 "LUK.14.15": "[Wo]{1} [aber]{2} [eine]{3} [vo de]{4} [Tischgnosse]{5} [das]{6} [ghört hät]{1}, [hät er]{7} [zuen em]{8} [gseit]{7}: «[Selig]{9} isch, [wär]{10} [im]{13,14} [Riich]{15} [vo Gott]{16,17} [Brot]{12} [isst]{11}!»",
 "LUK.14.16": "[Er]{1} [hät]{3} [aber]{2} [zuen em]{4} [gseit]{3}: «[En]{6} [Mänsch]{5} [hät]{7} [es grosses]{9} [Fäschtässe]{8} [gää]{7} und{10} [hät]{11} [vili]{12} [iiglade]{11}.",
 "LUK.14.17": "Und{1} [wo s Ziit gsii isch für]{6,7} [s Fäschtässe]{8,9}, [hät er]{2} [sin]{3,5} [Chnächt]{4} [gschickt]{2}, [go]{10} [de Iigladne]{11,12} [säge]{10}: ‹[Chömed]{13}, [dänn]{14} [es isch]{17} [scho]{15} [parat]{16}!›",
 "LUK.14.18": "Und{1} [si händ]{2} [alli]{5} [wie us eim Muul]{3,4:idiom} [aagfange]{2}, [sich z entschuldige]{6}. [De Erscht]{7,8} [hät]{9} [zuen em]{10} [gseit]{9}: ‹[Ich han]{12} [en Acher]{11} [kauft]{12} und{13} [mues]{14,15} [usegaa]{16} [und en]{18} [go aaluege]{17}. [Ich bitte]{19} [dich]{20}, [lueg]{21} [mich]{22} [als entschuldiget]{23} [aa]{21}!›",
 "LUK.14.19": "Und{1} [en andere]{2} [hät gseit]{3}: ‹[Ich han]{6} [föif]{7} [Gspann Ochse]{4,5} [kauft]{6} und{8} [gang]{9} [si]{11} [go usprobiere]{10}. [Ich bitte]{12} [dich]{13}, [lueg]{14} [mich]{15} [als entschuldiget]{16} [aa]{14}!›",
 "LUK.14.20": "Und{1} [en andere]{2} [hät gseit]{3}: ‹[Ich han]{5} [e Frau]{4} [ghüratet]{5}, und{6} [drum]{7,8} [chan ich]{10} [nöd]{9} [choo]{11}.›",
 "LUK.14.21": "Und{1} [de Chnächt]{3,4} [isch zruggchoo]{2} [und hät]{5} [das]{9} [sim]{6,8} [Herr]{7} [bricht]{5}. [Dänn]{10} [isch]{11} [de Huusherr]{12,13} [toub worde]{11} [und hät]{14} [zu sim]{15,17} [Chnächt]{16} [gseit]{14}: ‹[Gang]{18} [schnell]{19} [use]{18} [uf]{20} [d]{21} [Strasse]{22} und{23} [Gasse]{24} [vo de Stadt]{25,26}, und{27} [bring]{36} [d Arme]{28,29} und{30} [Versehrte]{31} und{32} [Blinde]{33} und{34} [Lahme]{35} [da ane]{37}!›",
 "LUK.14.22": "Und{1} [de Chnächt]{3,4} [hät gseit]{2}: ‹[Herr]{5}, [es isch gmacht]{6}, [was]{7} [du aagornet häsch]{8}, und{9} [es hät]{12} [no]{10} [Platz]{11}.›",
 "LUK.14.23": "Und{1} [de Herr]{3,4} [hät]{2} [zum]{5,6} [Chnächt]{7} [gseit]{2}: ‹[Gang use]{8} [uf]{9} [d]{10} [Landstrasse]{11} und{12} [a d Häg]{13}, und{14} [nötig]{15} si, [ine z choo]{16}, [damit]{17} [mis]{19} [Huus]{20,21} [voll wird]{18}.",
 "LUK.14.24": "[Dänn]{2} [ich säge]{1} [öi]{3}: [Keine]{5} [vo dene]{6,8} [Manne]{7}, [wo]{9} [iiglade gsii sind]{10}, [wird]{11} [vo mim]{12} [Fäschtässe]{13,14} [versueche]{11}.›» ~4(" + RIGHT_G + ")",
 "LUK.14.25": "[Es sind]{1} [aber]{2} [vili]{5} [Lüüt]{4} [mit ihm]{3} [gange]{1}; und{6} [er hät sich umdräht]{7} [und hät]{8} [zu]{9} [ine]{10} [gseit]{8}:",
 "LUK.14.26": "«[Wänn]{1} [öpper]{2} [zu]{4} [mir]{5} [chunnt]{3} und{6} [nöd]{7} [sin]{9,11} [Vatter]{10} [hasst]{8} und{12} [d]{13} [Mueter]{14} und{15} [d]{16} [Frau]{17} und{18} [d]{19} [Chind]{20} und{21} [d]{22} [Brüeder]{23} und{24} [d]{25} [Schwöschtere]{26}, [ja]{27} [sogar]{28,29} [s eige]{30,32} [Läbe]{31}, [chan er]{34} [nöd]{33} [min]{36} [Jünger]{37} [sii]{35}.",
 "LUK.14.27": "[Wär]{1} [nöd]{2} [sis]{6} [Chrüüz]{4,5} [treit]{3} und{7} [mir]{10} [nachechunnt]{8,9}, [cha]{12} [nöd]{11} [min]{14} [Jünger]{15} [sii]{13}.",
 "LUK.14.28": "[Dänn]{2} [wär]{1} [vo]{3} [öi]{4}, [won]{5} [en Turm]{6} [baue]{7} [wott]{5}, [sitzt]{10} [nöd]{8} [zerscht]{9} [ane]{10} [und rächnet]{11} [d]{12} [Chöschte]{13} [uus]{11}, [öb]{14} [er gnueg hät]{15}, [zum]{16} [en fertig z mache]{17}?",
 "LUK.14.29": "[Suscht]{1,2}, [wänn er]{4} [s Fundament]{5} [gleit hät]{3} und{6} en [nöd]{7} [cha]{8} [fertig baue]{9}, [fanged]{13} [alli]{10}, [wo]{11} [s gsehnd]{12}, [aa]{13}, [en]{14} [uszlache]{15}",
 "LUK.14.30": "[und z säge]{1}: ‹[De]{3} [Mänsch]{4,5} [hät aagfange]{6} [z baue]{7}, und{8} [er hät]{10} [s nöd]{9} [chöne]{10} [fertig mache]{11}.› ~2(" + RIGHT_G + ")",
 "LUK.14.31": "[Oder]{1} [wele]{2} [Chönig]{3}, [wo]{4} [i]{8} [de Chrieg]{9} [zieht]{4}, [zum]{7} [gäge en andere]{5} [Chönig]{6} [z kämpfe]{7}, [sitzt]{11} [nöd]{10} [zerscht]{12} [ane]{11} [und überleit]{13}, [öb]{14} [er]{16} [imstand]{15} [isch]{16}, [mit]{17} [zähtuusig]{18,19} [däm]{21} [entgäge z trete]{20}, [wo]{21} [mit]{22} [zwänzgtuusig]{23,24} [gäge]{26} [ihn]{27} [aarückt]{25}?",
 "LUK.14.32": "[Wänn]{1} [aber]{2} [nöd]{3}, [schickt er]{9} [e Gsandtschaft]{8}, [solang]{4} [de ander]{5} [no wiit wäg]{6} [isch]{7}, [und bittet]{10} [um]{11,12} [Fride]{13}.",
 "LUK.14.33": "[Eso]{1} [cha]{14} [also]{2} [keine]{3,13} [vo]{4} [öi]{5} [min]{16} [Jünger]{17} [sii]{15}, [wo]{6} [nöd]{7} [uf]{8} [alles]{9} [verzichtet]{8}, [was]{10} [er]{11} [hät]{12}.",
 "LUK.14.34": "[Guet]{1} isch [also]{2} [s Salz]{3,4}; [wänn]{5} [aber]{6} [au]{7} [s Salz]{8,9} [fad wird]{10}, [mit was]{11,12} [söll me s]{13} [würze]{13}?",
 "LUK.14.35": "[Es tauget]{7,8} [weder]{1} [für]{2} [de Acher]{3} [no]{4} [für]{5} [de Mischt]{6}; [me rüert]{10} [s]{11} [furt]{9}. [Wär]{12} [Ohre]{14} [hät]{13} [zum Lose]{15}, [söll lose]{16}!»",
 # ------------------------------------------------------------ Kapitel 15
 "LUK.15.1": "[Es sind]{1,4} [aber]{2} [all]{5} [d Zöllner]{6,7} und{8} [d Sünder]{9,10} [zuen em]{3} [choo]{1,4}, [zum]{11} [en]{12} [lose]{11}.",
 "LUK.15.2": "Und{1} [d Pharisäer]{3,5} [und]{4,6} au [d Schriftglehrte]{7,8} [händ gmurret]{2} [und gseit]{9}: «[Dä]{11} [nimmt]{13} [Sünder]{12} [uuf]{13} und{14} [isst]{15} [mit ine]{16}!» ~10(" + RIGHT_G + ")",
 "LUK.15.3": "[Da]{2} [hät er]{1} [ine]{3,4} [das]{5,7} [Gliichnis]{6} [verzellt]{1}: ~8(λέγων «sägend» nöd eigens widergää)",
 "LUK.15.4": "«[Wär]{1,2} [vo]{3} [öi]{4}, [wo]{5} [hundert]{6} [Schaf]{7} [hät]{5} und{8} [eis]{12} [devo]{10,11} [verlüürt]{9}, [laat]{14} [nöd]{13} [di]{15} [nüünenüünzg]{16,17} [i]{18} [de]{19} [Wüeschti]{20} [zrugg]{14} und{21} [gaat]{22} [em]{24} [verlorne]{25} [nache]{23}, [bis]{26} [er]{27} [s]{28} [findt]{27}?",
 "LUK.15.5": "Und{1} [wänn er s gfunde hät]{2}, [leit er s]{3} [voller Fröid]{8} [uf]{4} [sini]{5,7} [Schultere]{6},",
 "LUK.15.6": "und{1} [wänn er]{2} [hei]{3-5} [chunnt]{2}, [rüeft er]{6} [d]{7} [Fründ]{8} und{9} [d]{10} [Nachbere]{11} [zäme]{6} [und seit]{12} [zu ine]{13}: ‹[Fröied öi mit]{14} [mir]{15}, [dänn]{16} [ich han]{17} [mis]{18,20} [Schaf]{19} [gfunde]{17}, [wo]{21} [verlore gsii isch]{22}!›",
 "LUK.15.7": "[Ich säge]{1} [öi]{2}: [Gnau eso]{4} [isch]{9} [im]{6,7} [Himmel]{8} [meh]{14} [Fröid]{5} [über]{10} [en einzige]{11} [Sünder]{12}, [wo umchehrt]{13}, [als]{14} [über]{15} [nüünenüünzg]{16,17} [Grächti]{18}, [wo]{19} [kei]{20} [Umkehr]{23} [nötig]{21} [händ]{22}. ~3(" + RIGHT_G + ")",
 "LUK.15.8": "[Oder]{1} [weli]{2} [Frau]{3}, [wo]{5} [zäh]{6} [Drachme]{4} [hät]{5}, [wänn]{7} [si]{8} [eini]{10} [devo]{9} [verlüürt]{8}, [zündt]{12} [nöd]{11} [e Lampe]{13} [aa]{12} und{14} [wüscht]{15} [s]{16} [Huus]{17} und{18} [suecht]{19} [gründlich]{20}, [bis]{21,22} [si]{23} si [findt]{23}?",
 "LUK.15.9": "Und{1} [wänn si si gfunde hät]{2}, [rüeft si]{3} [d]{4} [Fründinne]{5} und{6} [Nachberinne]{7} [zäme]{3} [und seit]{8}: ‹[Fröied öi mit]{9} [mir]{10}, [dänn]{11} [ich han]{12} [d]{13} [Drachme]{14} [gfunde]{12}, [wo]{15} [ich verlore han]{16}!›",
 "LUK.15.10": "[Ich säge]{2} [öi]{3}: [Gnau eso]{1} [isch]{4} [Fröid]{5} [vor]{6} [de Ängel]{7,8} [vo Gott]{9,10} [über]{11} [en einzige]{12} [Sünder]{13}, [wo umchehrt]{14}.»",
 "LUK.15.11": "[Wiiter]{2} [hät er gseit]{1}: «[En]{4} [Mänsch]{3} [hät]{5} [zwei]{6} [Söhn]{7} [ghaa]{5}.",
 "LUK.15.12": "Und{1} [de Jüngeri]{3,4} [vo ine]{5} [hät]{2} [zum]{6} [Vatter]{7} [gseit]{2}: ‹[Vatter]{8}, [gib]{9} [mer]{10} [de]{11} [Aateil]{13} [vom]{14} [Vermöge]{15}, [wo mer zuestaat]{12}!› [Da]{17} [hät er]{16,18} [ine]{19} [sis]{20} [Hab und Guet]{21} [verteilt]{16,18}.",
 "LUK.15.13": "Und{1} [es paar]{3,4} [Täg]{5} [spöter]{2} [hät]{6} [de jüngeri]{8,9} [Sohn]{10} [alles]{7} [zämepackt]{6} [und isch]{11} [in]{12} [es Land]{13} [wiit wäg]{14} [zoge]{11}; und{15} [deet]{16} [hät er]{17} [sis]{18,20} [Vermöge]{19} [mit eme wilde Läbe]{21,22} [verschläuderet]{17}.",
 "LUK.15.14": "[Won]{1} [er]{3} [aber]{2} [alles]{4} [usgää ghaa hät]{1}, [isch]{5} [e schwäri]{7} [Hungersnot]{6} [über]{8} [säb]{9,11} [Land]{10} [choo]{5}, und{12} [er]{13} [hät aagfange]{14}, [Not z liide]{15}.",
 "LUK.15.15": "Und{1} [er isch gange]{2} [und hät sich]{3} [bi eim]{4} [vo de Bürger]{5,6} [vo säbem]{7,9} [Land]{8} [verdinget]{3}; und{10} [dä hät]{11} [en]{12} [uf]{13} [sini]{14,16} [Fälder]{15} [gschickt]{11}, [go Söi]{18} [hüete]{17}.",
 "LUK.15.16": "Und{1} [er hett gern]{2} [sin]{4,6} [Buuch]{5} [mit]{7} [de]{8} [Schote]{9} [gfüllt]{3}, [wo]{10} [d Söi]{12,13} [gfrässe händ]{11}; und{14} [niemer]{15} [hät]{16} [ihm]{17} devo [gää]{16}.",
 "LUK.15.17": "[Da]{3} [isch er zue sich choo]{1,2,4:idiom} [und hät gseit]{5}: ‹[Wie vili]{6} [Taglöhner]{7} [vo mim]{8,10} [Vatter]{9} [händ]{11} [Brot]{12} [im Überfluss]{11}, [ich]{13} [aber]{14} [gaa]{17} [da]{16} [vor Hunger]{15} [zgrund]{17}!",
 "LUK.15.18": "[Ich mache mich uuf]{1} [und gaa]{2} [zu]{3} [mim]{4,6} [Vatter]{5} und{7} [säg]{8} [zuen em]{9}: „[Vatter]{10}, [ich han gsündiget]{11} [gäge]{12} [de Himmel]{13,14} und{15} [vor]{16} [dir]{17};",
 "LUK.15.19": "[ich bi]{2} [s nüme]{1} [wärt]{3}, [din]{6} [Sohn]{5} [z heisse]{4}; [stell]{7} [mich]{8} [wie]{9} [eine]{10} [vo dine]{11,13} [Taglöhner]{12} [aa]{7}!“›",
 "LUK.15.20": "Und{1} [er hät sich ufgmacht]{2} [und isch]{3} [zu]{4} [sim]{5,7} [Vatter]{6} [gange]{3}. [Er]{10} [isch]{12} [aber]{9} [no]{8} [wiit]{11} [wäg]{12} [gsii]{12}, [da hät]{13} [en]{14} [sin]{15,17} [Vatter]{16} [gseh]{13}, und{18} [er hät Erbarme ghaa]{19}, und{20} [er isch häregrännt]{21}, [isch]{22} [ihm]{26} [um]{23} [de]{24} [Hals]{25} [gfalle]{22} und{27} [hät]{28} [en]{29} [küsst]{28}.",
 "LUK.15.21": "[De Sohn]{3,4} [hät]{1} [aber]{2} [zuen em]{5} [gseit]{1}: ‹[Vatter]{6}, [ich han gsündiget]{7} [gäge]{8} [de Himmel]{9,10} und{11} [vor]{12} [dir]{13}; [ich bi]{15} [s nüme]{14} [wärt]{16}, [din]{19} [Sohn]{18} [z heisse]{17}.›",
 "LUK.15.22": "[De Vatter]{3,4} [hät]{1} [aber]{2} [zu]{5} [sine]{6,8} [Chnächt]{7} [gseit]{1}: ‹[Schnell]{9}, [holed]{10} [s bescht]{12,13} [Gwand]{11} [use]{10} und{14} [legged]{15} s [ihm]{16} [aa]{15}, und{17} [gänd]{18} [en Ring]{19} [a]{20} [sini]{21,23} [Hand]{22} und{24} [Sandale]{25} [a]{26} [d]{27} [Füess]{28},",
 "LUK.15.23": "und{1} [holed]{2} [s Mastchalb]{3-6} [und schlachted s]{7}, und{8} [mir wänd]{10} [ässe]{9} [und fiire]{10},",
 "LUK.15.24": "[dänn]{1} [dä]{2} [min]{3,5} [Sohn]{4} [isch]{7} [tot]{6} [gsii]{7} und{8} [isch wider läbig worde]{9}; [er isch]{10} [verlore]{11} [gsii]{10} und{12} [isch gfunde worde]{13}.› Und{14} [si händ aagfange]{15} [z fiire]{16}.",
 "LUK.15.25": "[Sin]{3,5} [eltere]{6,7} [Sohn]{4} [isch]{1} [aber]{2} [uf]{8} [em Fäld]{9} [gsii]{1}; und{10} [won]{11} [er uf em Heiwäg]{12} [i d Nöchi]{13} [vom Huus]{14,15} [choo isch]{13}, [hät er]{16} [Musig]{17} und{18} [Tanz]{19} [ghört]{16}.",
 "LUK.15.26": "Und{1} [er hät]{2} [eine]{3} [vo de Diener]{4,5} [häre grüeft]{2} [und gfröget]{6}, [was]{7} [das]{10} [ächt]{8} [seig]{9}.",
 "LUK.15.27": "[Dä]{1} [hät]{3} [aber]{2} [zuen em]{4} [gseit]{3}: ‹[Din]{6,8} [Brüeder]{7} [isch choo]{9}, und{10} [din]{12,14} [Vatter]{13} [hät]{11} [s Mastchalb]{15-18} [gschlachtet]{11}, [wil]{19} er [en]{21} [gsund]{20} [zruggüberchoo hät]{22}.› ~5(" + RIGHT_G + ")",
 "LUK.15.28": "[Da]{2} [isch er toub worde]{1} und{3} [hät]{5} [nöd]{4} [wele]{5} [ine gaa]{6}. [Sin]{7,10} [Vatter]{9} [isch]{11} [aber]{8} [usechoo]{11} [und hät]{12} [ihm]{13} [guet zuegredt]{12}.",
 "LUK.15.29": "[Er]{1} [hät]{4} [aber]{2} [sim]{5,7} [Vatter]{6} [gantwortet]{3}: ‹[Lueg]{8}, [so vili]{9} [Jahr]{10} [diene ich]{11} [dir]{12} scho, und{13} [nie]{14} [han ich]{17} [dis]{16} [Gebot]{15} [übertrete]{17}, und{18} [mir]{19} [häsch]{21} [nie]{20} [es Gitzi]{22} [gää]{21}, [damit]{23} [ich]{28} [mit]{24} [mine]{25,27} [Fründ]{26} [hett chöne fiire]{28}.",
 "LUK.15.30": "[Wo]{1} [aber]{2} [dä]{6} [din]{3,5} [Sohn]{4} [choo isch]{14}, [wo]{7} [dis]{9} [Hab und Guet]{10,11} [mit]{12} [Prostituierte]{13} [verputzt hät]{8}, [häsch]{15} [ihm]{16} [s Mastchalb]{17-19} [gschlachtet]{15}.›",
 "LUK.15.31": "[Er]{1} [hät]{3} [aber]{2} [zuen em]{4} [gseit]{3}: ‹[Chind]{5}, [du]{6} [bisch]{10} [immer]{7} [bi]{8} [mir]{9}, und{11} [alles]{12}, [was]{13} [mir ghört]{14}, [ghört]{16} [dir]{15}.",
 "LUK.15.32": "[Me hät]{5} [aber]{2} [müese]{5} [fiire]{1} und{3} [sich fröie]{4}; [dänn]{6} [dä]{10} [din]{7,9} [Brüeder]{8} [isch]{12} [tot]{11} [gsii]{12} und{13} [isch läbig worde]{14}, und{15} isch [verlore]{16} gsii und{17} [isch gfunde worde]{18}.›»",
 # ------------------------------------------------------------ Kapitel 16
 "LUK.16.1": "[Er hät]{1} [aber]{2} [au]{3} [zu]{4} [de Jünger]{5,6} [gseit]{1}: «[Es isch]{9} [en]{8} [riiche]{10} [Mänsch]{7} [gsii]{9}, [won]{11} [en Verwalter]{13} [ghaa hät]{12}; und{14} [me hät]{16} [dä]{15} [bi ihm]{17} [aagschwärzt]{16}, [er]{18} [verschläuderi]{19} [sis]{20,22} [Vermöge]{21}.",
 "LUK.16.2": "Und{1} [er hät]{2} [en]{3} [zu sich grüeft]{2} [und zuen em]{5} [gseit]{4}: ‹[Was]{6} [ghöre ich]{8} [da]{7} [über]{9} [dich]{10}? [Legg]{11} [d]{12} [Abrächnig]{13} [über]{14} [dini]{16} [Verwaltig]{15} [vor]{11}; [dänn]{18} [du chasch]{19} [nüme]{17,20} [Verwalter sii]{21}!›",
 "LUK.16.3": "[Da]{2} [hät]{1} [de Verwalter]{5,6} [bi sich]{3,4} [dänkt]{1}: ‹[Was]{7} [söll ich mache]{8}, [wil]{9} [min]{10,12} [Herr]{11} [mir]{16,17} [d]{14} [Verwaltig]{15} [wägnimmt]{13}? [Grabe]{18} [chan ich]{20} [nöd]{19}, [go bättle]{21} [schäme ich mi]{22}.",
 "LUK.16.4": "[Ich weiss]{1}, [was]{2} [ich mache]{3}, [damit]{4} [si]{10} [mich]{11} [i]{12} [iri]{13,15} [Hüüser]{14} [ufnämed]{10}, [wänn]{5} [ich]{6} [vo]{7} [de]{8} [Verwaltig]{9} [abgsetzt bi]{6}.›",
 "LUK.16.5": "Und{1} [er hät]{2} [d Schuldner]{5,6} [vo sim]{7,9} [Herr]{8} [einzeln]{3,4} [zu sich grüeft]{2} [und hät]{10} [zum]{11} [erschte]{12} [gseit]{10}: ‹[Wie vil]{13} [bisch]{14} [mim]{15,17} [Herr]{16} [schuldig]{14}?›",
 "LUK.16.6": "[Dä]{1} [hät]{3} [aber]{2} [gseit]{3}: ‹[Hundert]{4} [Fass]{5} [Öl]{6}.› [Er]{7} [hät]{9} [aber]{8} [zuen em]{10} [gseit]{9}: ‹[Nimm]{11} [din]{12} [Schuldschii]{13,14} und{15} [sitz]{16} [schnell]{17} [ane]{16}, [schriib]{18} [füfzg]{19}!›",
 "LUK.16.7": "[Dänn]{1} [hät er]{3} [zumene andere]{2} [gseit]{3}: ‹[Und du]{4,5}, [wie vil]{6} [bisch schuldig]{7}?› [Dä]{8} [hät]{10} [aber]{9} [gseit]{10}: ‹[Hundert]{11} [Sack]{12} [Weize]{13}.› [Er seit]{14} [zuen em]{15}: ‹[Nimm]{16} [din]{17} [Schuldschii]{18,19} und{20} [schriib]{21} [achzg]{22}!›",
 "LUK.16.8": "Und{1} [de Herr]{3,4} [hät]{2} [de unehrlich]{7,8} [Verwalter]{5,6} [globt]{2}, [wil]{9} [er]{11} [gschiid]{10} [ghandlet hät]{11}; [dänn]{12} [d Chind]{13,14} [vo dere]{15,17} [Wält]{16} [sind]{29} [im Umgang mit]{24} [iresgliiche]{25-28} [gschiider]{18} [als]{19} [d Chind]{20,21} [vom Liecht]{22,23}.",
 "LUK.16.9": "Und{1} [ich]{2} [säge]{4} [öi]{3}: [Mached]{6} [öi]{5} [Fründ]{7} [mit]{8} [em]{9} [ungrächte]{11,12} [Mammon]{10}, [damit]{13} [si]{16} [öi]{17} [i]{18} [di]{19} [ewige]{20} [Wohnige]{21} [ufnämed]{16}, [wänn]{14} er [usgaat]{15}.",
 "LUK.16.10": "[Wär]{1} [im]{3} [Chliinschte]{4} [tröi]{2} isch, [isch]{9} [au]{5} [im]{6} [Grosse]{7} [tröi]{8}; und{10} [wär]{11} [im]{12} [Chliinschte]{13} [unehrlich]{14} isch, [isch]{19} [au]{15} [im]{16} [Grosse]{17} [unehrlich]{18}.",
 "LUK.16.11": "[Wänn]{1} [ir]{9} [also]{2} [im Umgang mit]{3} [em]{4} [ungrächte]{5} [Mammon]{6} [nöd]{8} [tröi]{7} [gsii sind]{9}, [wär]{12} [wird]{14} [öi]{13} [s]{10} [Wahre]{11} [aavertroue]{14}?",
 "LUK.16.12": "Und{1} [wänn]{2} [ir]{8} [mit]{3} [em]{4} [Frömde]{5} [nöd]{7} [tröi]{6} [gsii sind]{8}, [wär]{11} [wird]{12} [öi]{13} [s]{9} [Öie]{10} [gää]{12}?",
 "LUK.16.13": "[Kein]{1} [Diener]{2} [cha]{3} [zwei]{4} [Herre]{5} [diene]{6}; [dänn]{8} [entweder]{7} [hasst er]{11} [de]{9} [eint]{10} und{12} [liebt]{15} [de]{13} [ander]{14}, [oder]{16} [er hebt]{18} [zum eine]{17} und{19} [verachtet]{22} [de]{20} [ander]{21}. [Ir chönd]{24} [nöd]{23} [Gott]{25} [diene]{26} und{27} [em Mammon]{28}.»",
 "LUK.16.14": "[Das alles]{3,4} [händ]{1} [aber]{2} [d Pharisäer]{5,6} [ghört]{1}, [wo]{8} [gäldgiirig]{7} [gsii sind]{8}, und{9} [si händ d Nase grümpft]{10} [über ihn]{11}.",
 "LUK.16.15": "Und{1} [er hät]{2} [zu ine]{3} [gseit]{2}: «[Ir]{4} [sind]{5} [die]{6}, [wo sich]{8} [vor]{9} [de Lüüt]{10,11} [als grächt hiistelled]{7}; [aber]{13} [Gott]{12,14} [kännt]{15} [öii]{16,18} [Herze]{17}. [Dänn]{19} [was]{20} [bi]{21} [de Mänsche]{22} [höch aagseh isch]{23}, isch [en Gruus]{24} [vor]{25} [Gott]{26,27}.",
 "LUK.16.16": "[S Gsetz]{1,2} und{3} [d Prophete]{4,5} [gälted bis]{6} [zum Johannes]{7}; [vo dänn aa]{8,9} [wird]{14} [s Riich]{10,11} [vo Gott]{12,13} [verchündet]{14}, und{15} [jede]{16} [drängt sich]{19} [ine]{17,18}.",
 "LUK.16.17": "[Es isch]{3} [aber]{2} [liechter]{1}, [dass de Himmel]{4,5} und{6} [d Erde]{7,8} [vergönd]{9}, [als dass]{10} [es einzigs]{13} [Strichli]{14} [vom Gsetz]{11,12} [wägfallt]{15}.",
 "LUK.16.18": "[Jede]{1}, [wo]{2} [sini]{4,6} [Frau]{5} [furtschickt]{3} und{7} [en anderi]{9} [hüratet]{8}, [bricht d Ehe]{10}; und{11} [wär]{12} [eini]{13} [hüratet]{16}, [wo]{13} [vo]{14} [irem Maa]{15} [furtgschickt worde isch]{13}, [bricht d Ehe]{17}.",
 "LUK.16.19": "[Es isch]{4} [aber]{2} [en]{3} [riiche]{5} [Mänsch]{1} [gsii]{4}; und{6} [er hät sich]{7} [in Purpur]{8} und{9} [fiini Liine]{10} [aagleit]{7} [und hät]{11} [Tag für Tag]{12,13} [in Suus und Bruus]{14} [gfiiret]{11}.",
 "LUK.16.20": "[En]{3} [Arme]{1} [mit em Name]{4} [Lazarus]{5} [isch]{6} [aber]{2} [vor]{7} [sim]{8,10} [Tor]{9} [gläge]{6}, [voller Gschwür]{11},",
 "LUK.16.21": "und{1} [er hett sich gern]{2} [satt gässe]{3} [a]{4} [däm]{5}, wo [vom]{7,8} [Tisch]{9} [vom Riiche]{10,11} [abegheit isch]{6}; [ja]{12} [sogar]{13} [d Hünd]{14,15} [sind choo]{16} [und händ]{17} [sini]{18,20} [Gschwür]{19} [abgschleckt]{17}.",
 "LUK.16.22": "[De Arme]{4,5} [isch]{3} [aber]{2} [gstorbe]{3} und{6} [isch]{7} [vo]{9} [de Ängel]{10,11} [i]{12} [de Schoss]{13,14} [vom Abraham]{15} [treit worde]{7}. [Gstorbe isch]{16} [aber]{17} [au]{18} [de Riiche]{19,20}, und{21} [er isch begrabe worde]{22}. ~8(αὐτόν «en» als Subjekt vom Infinitiv; nöd eigens widergää) ~1(ἐγένετο «es isch gsii»: Erzählformle innerhalb vom Abschnitt; nöd eigens widergää)",
 "LUK.16.23": "Und{1} [won er]{9} [im]{2,3} [Totereich]{4} [i Qual]{10,11} [gsii isch]{9} und [sini]{6,8} [Auge]{7} [ufghebt hät]{5}, [gseht er]{12} [de Abraham]{13} [vo]{14} [wiitem]{15} und{16} [de Lazarus]{17} [i]{18} [sim]{19,21} [Schoss]{20}.",
 "LUK.16.24": "Und{1} [er]{2} [hät grüeft]{3} [und gseit]{4}: ‹[Vatter]{5} [Abraham]{6}, [häb Erbarme mit]{7} [mir]{8}, und{9} [schick]{10} [de Lazarus]{11}, [damit]{12} [er]{13} [d]{14} [Spitze]{15} [vo sim]{16,18} [Finger]{17} [is Wasser]{19} [tunkt]{13} und{20} [mini]{22,24} [Zunge]{23} [chüelt]{21}; [dänn]{25} [ich liide]{26} [i]{27} [dere]{28,30} [Flamme]{29}.›",
 "LUK.16.25": "[De Abraham]{3} [hät]{1} [aber]{2} [gseit]{1}: ‹[Chind]{4}, [dänk dra]{5}, [dass]{6} [du]{7} [dis]{8,10} [Guete]{9} [i]{11} [dim]{12,14} [Läbe]{13} [überchoo häsch]{7}, und{15} [de Lazarus]{16} [gliich]{17} [s]{18} [Schlächte]{19}. [Jetzt]{20} [aber]{21} [wird er]{23} [da]{22} [tröschtet]{23}, [du]{24} [aber]{25} [liidsch]{26}.",
 "LUK.16.26": "Und{1} [zu]{2} [all däm]{3,4} [isch]{11} [zwüsche]{5} [öis]{6} und{7} [öi]{8} [e grossi]{10} [Kluft]{9} [feschtgleit]{11}, [damit]{12} [die]{13}, wo [vo da]{16} [zu]{17} [öi]{18} [übere gaa]{15} [wänd]{14}, [s nöd]{19} [chönd]{20} [und au keine]{21} [vo deet]{22} [zu]{23} [öis]{24} [übere chunnt]{25}.›",
 "LUK.16.27": "[Da]{2} [hät er gseit]{1}: ‹[Dänn]{5} [bitte ich]{3} [dich]{4}, [Vatter]{6}, [dass]{7} [du]{8} [en]{9} [is]{10,11} [Huus]{12} [vo mim]{13,15} [Vatter]{14} [schicksch]{8};",
 "LUK.16.28": "[ich han]{1} [nämli]{2} [föif]{3} [Brüeder]{4} – [er söll]{5} [si]{7} [ärnschthaft warne]{6}, [damit]{8} [nöd]{9} [au]{10} [si]{11} [a]{13} [dä]{14,16} [Ort]{15} [vo de Qual]{17,18} [chömed]{12}.›",
 "LUK.16.29": "[De Abraham]{3} [seit]{1} [aber]{2}: ‹[Si händ]{4} [de Mose]{5} und{6} [d Prophete]{7,8}; [uf die]{10} [söled si lose]{9}!›",
 "LUK.16.30": "[Er]{1} [hät]{3} [aber]{2} [gseit]{3}: ‹[Nei]{4}, [Vatter]{5} [Abraham]{6}; [aber]{7} [wänn]{8} [öpper]{9} [vo]{10} [de Tote]{11} [zu]{13} [ine]{14} [chunnt]{12}, [dänn chehred si um]{15}.›",
 "LUK.16.31": "[Da]{2} [hät er]{1} [zuen em]{3} [gseit]{1}: ‹[Wänn]{4} [si]{10} [uf de Mose]{5} und{6} [d Prophete]{7,8} [nöd]{9} [losed]{10}, [lönd si sich]{17} [au nöd]{11} [überzüüge]{17}, [wänn]{12} [öpper]{13} [vo]{14} [de Tote]{15} [ufstaat]{16}.›»",
 # ------------------------------------------------------------ Kapitel 17 (17,36 fehlt im SBLGNT)
 "LUK.17.1": "[Er hät]{1} [aber]{2} [zu]{3} [sine]{4,6} [Jünger]{5} [gseit]{1}: «[Es isch unvermeidlich]{7,8,12}, [dass]{9} [Verfüerige]{10,11} [chömed]{13}; [aber]{14} [weh]{15} däm, [wo]{17} [si]{18} [dur]{16} [ihn]{17} [chömed]{18}!",
 "LUK.17.2": "[Es wär besser]{1} [für ihn]{2}, [wänn]{3} [ihm]{10} [en Mülistei]{4,5} [um]{7} [de]{8} [Hals]{9} [ghänkt]{6} und{11} er [is]{13,14} [Meer]{15} [gworfe würd]{12}, [als dass]{16,17} [er]{18} [eine]{22} [vo dene]{19,21} [Chliine]{20} [z Fall bringt]{18}.",
 "LUK.17.3": "[Gänd acht]{1} [uf öi sälber]{2}! [Wänn]{3} [din]{5,7} [Brüeder]{6} [sündiget]{4}, [wiis]{8} [en]{9} [zrächt]{8}; und{10} [wänn]{11} [er umchehrt]{12}, [vergib]{13} [ihm]{14}.",
 "LUK.17.4": "Und{1} [wänn]{2} [er]{6} [sibemal]{3} [am]{4} [Tag]{5} [gäge]{7} [dich]{8} [sündiget]{6} und{9} [sibemal]{10} [zu]{12} [dir]{13} [zruggchunnt]{11} [und seit]{14}: ‹[Es tuet mer leid]{15}›, [söllsch]{16} [ihm]{17} [vergää]{16}.»",
 "LUK.17.5": "Und{1} [d Apostel]{3,4} [händ]{2} [zum]{5} [Herr]{6} [gseit]{2}: «[Gib]{7} [öis]{8} [meh]{7} [Glaube]{9}!»",
 "LUK.17.6": "[De Herr]{3,4} [hät]{1} [aber]{2} [gseit]{1}: «[Wänn]{5} [ir]{6} [Glaube]{7} [hettet]{6} [wien]{8} [es Sänfchorn]{9,10}, [würded ir]{11,12} [zu]{13} [däm]{15} [Muulbeeribaum]{14} [säge]{11,12}: ‹[Riiss di mitsamt de Wurzle uus]{16} und{17} [verpflanz di]{18} [is]{19,20} [Meer]{21}!›, und{22} [er würd]{23,24} [öi]{25} [folge]{23,24}.",
 "LUK.17.7": "[Wär]{1} [aber]{2} [vo]{3} [öi]{4}, [won]{6} [en Chnächt]{5} [hät]{6}, [wo pflüeget]{7} [oder]{8} [s Veh hüetet]{9}, [seit]{15} [zuen em]{16}, [wänn er]{11} [vom]{12,13} [Fäld]{14} [ine chunnt]{11}: ‹[Chumm]{18} [grad]{17} [häre]{18} [und sitz a Tisch]{19}›? ~10(ὅς nimmt τίς wider uuf; nöd eigens widergää)",
 "LUK.17.8": "[Seit er]{3} [nöd]{2} [vilmeh]{1} [zuen em]{4}: ‹[Mach parat]{5}, [was]{6} [ich znacht ässe]{7}, und{8} [bind der d Schürze um]{9} [und bedien]{10} [mich]{11}, [bis]{12} [ich gässe]{13} und{14} [trunke han]{15}; und{16} [nachher]{17,18} [chasch]{19} [du]{22} [ässe]{19} und{20} [trinke]{21}›?",
 "LUK.17.9": "[Dankt er]{2,3} [öppe]{1} [em]{4} [Chnächt]{5}, [wil]{6} [er]{7} [gmacht hät]{7}, [was]{8} [me ihm gheisse hät]{9}?",
 "LUK.17.10": "[Eso]{1} [au]{2} [ir]{3}: [Wänn]{4} [ir]{5} [alles]{6} [gmacht händ]{5}, [was]{7} [me öi]{9} [gheisse hät]{8}, [säged]{10}: ‹[Mir sind]{14} [unnützi]{13} [Chnächt]{12}; [mir händ gmacht]{18}, [was]{15} [mir]{16} [z mache]{17} [schuldig gsii sind]{16}.›» ~11(" + RIGHT_G + ")",
 "LUK.17.11": "Und{1} [es isch gsii]{2} [uf]{3,4} [em Wäg]{5} [uf]{6} [Jerusalem]{7}, [da]{8} [isch]{10} [er]{9} [zmitzt]{12} [dur]{11} [Samarie]{13} und{14} [Galiläa]{15} [zoge]{10}.",
 "LUK.17.12": "Und{1} [won er]{3} [in]{4} [es]{5} [Dorf]{6} [ine gange isch]{2}, [sind ihm]{7} [zäh]{8} [ussätzigi]{9} [Manne]{10} [entgägechoo]{7}; [die]{11} [sind]{12} [vo wiitem]{13} [blibe staa]{12}.",
 "LUK.17.13": "Und{1} [si]{2} [händ]{3} [d Stimm]{4} [erhobe]{3} [und grüeft]{5}: «[Jesus]{6}, [Meischter]{7}, [häb Erbarme mit]{8} [öis]{9}!»",
 "LUK.17.14": "Und{1} [won er si gseh hät]{2}, [hät er]{3} [zu ine]{4} [gseit]{3}: «[Gönd]{5} [und zeiged]{6} [öi]{7} [de Prieschter]{8,9}!» Und{10} [während]{12,13} [si]{15} [gange sind]{14}, [sind si rein worde]{16}. ~11(ἐγένετο «es isch gsii»: Erzählformle innerhalb vom Abschnitt; nöd eigens widergää)",
 "LUK.17.15": "[Eine]{1} [vo]{3} [ine]{4} [isch]{8} [aber]{2} [umgchehrt]{8}, [won er gseh hät]{5}, [dass]{6} [er gheilt isch]{7}, [und hät]{12} [Gott]{13,14} [mit]{9} [luuter]{11} [Stimm]{10} [globt]{12},",
 "LUK.17.16": "und{1} [er isch]{2} [uf]{3} [s Gsicht]{4} [zu]{5} [sine]{6,8} [Füess]{7} [gfalle]{2} [und hät]{9} [ihm]{10} [dankt]{9}. Und{11} [dä]{12} [isch]{13} [en Samaritaner]{14} [gsii]{13}.",
 "LUK.17.17": "[Jesus]{3,4} [hät]{1} [aber]{2} [gantwortet]{1} [und gseit]{5}: «[Sind]{9} [nöd]{6} [di zäh]{7,8} [rein worde]{9}? [Wo]{13} sind [aber]{11} [di nüün]{10,12}?",
 "LUK.17.18": "[Hät sich]{2} [keine]{1} [gfunde]{2}, [wo zruggchoo isch]{3}, [zum]{4} [Gott]{6,7} [d Ehr]{5} [z gää]{4}, [usser]{8,9} [däm]{10,12} [Frömde]{11}?»",
 "LUK.17.19": "Und{1} [er hät]{2} [zuen em]{3} [gseit]{2}: «[Stand uuf]{4} [und gang]{5}! [Din]{6,8} [Glaube]{7} [hät]{9} [dich]{10} [grettet]{9}.»",
 "LUK.17.20": "[Wo]{1} [aber]{2} [d Pharisäer]{3-5} [en]{1} [gfröget händ]{1}, [wänn]{6} [s Riich]{8,9} [vo Gott]{10,11} [chunnt]{7}, [hät er]{12} [ine]{13} [gantwortet]{12} und{14} [gseit]{15}: «[S Riich]{18,19} [vo Gott]{20,21} [chunnt]{17} [nöd]{16} [eso, dass me s chönnt beobachte]{22,23};",
 "LUK.17.21": "[me seit]{2} [au nöd]{1}: ‹[Lueged]{3}, [da]{4}!› [oder]{5}: ‹[Deet]{6}!› [Dänn]{8} [lueged]{7}, [s Riich]{9,10} [vo Gott]{11,12} [isch]{15} [zmitzt under]{13} [öi]{14}.»",
 "LUK.17.22": "[Zu]{3} [de Jünger]{4,5} [hät er]{1} [aber]{2} [gseit]{1}: «[Es chömed]{6} [Täg]{7}, [wo]{8} [ir öi dernach sehned]{9}, [eine]{10} [vo de Täg]{11,12} [vom Mänschesohn]{13-16} [z gseh]{17}, und{18} [ir gsehnd]{20} en [nöd]{19}.",
 "LUK.17.23": "Und{1} [me seit]{2} [öi]{3}: ‹[Lueged]{4}, [deet]{5}!› ‹[Lueged]{6}, [da]{7}!› [Gönd]{9} [nöd]{8} [hii]{9}, [und laufed]{11} [nöd]{10} [hinedrii]{11}!",
 "LUK.17.24": "[Dänn]{2} [wie]{1} [de Blitz]{3,4} [ufzuckt]{5} und [vo]{6} [eim Änd]{7} [vom Himmel]{8-10} [bis zum andere]{11-14} [lüüchtet]{15}, [so]{16} [wird]{17} [de Mänschesohn]{18-21} [sii]{17} [a]{22} [sim]{23,25} [Tag]{24}.",
 "LUK.17.25": "[Zerscht]{1} [mues]{3} [er]{4} [aber]{2} [vil]{5} [liide]{6} und{7} [vo]{9} [dere]{10,12} [Generation]{11} [verworfe wärde]{8}.",
 "LUK.17.26": "Und{1} [wie]{2} [s]{3} [i]{4} [de Täg]{5,6} [vom Noah]{7} [gsii isch]{3}, [so]{8} [wird s]{9} [au]{10} [i]{11} [de Täg]{12,13} [vom Mänschesohn]{14-17} [sii]{9}:",
 "LUK.17.27": "[Si händ gässe]{1}, [si händ trunke]{2}, [si händ ghüratet]{3} [und sind verhüratet worde]{4}, [bis]{5} [zu däm Tag]{7}, [wo]{6} [de Noah]{9} [i]{10} [d Arche]{11,12} [gange isch]{8}; und{13} [d Flut]{15,16} [isch choo]{14} und{17} [hät]{18} [alli]{19} [vernichtet]{18}.",
 "LUK.17.28": "[Gliich]{1}, [wie]{2} [s]{3} [i]{4} [de Täg]{5,6} [vom Lot]{7} [gsii isch]{3}: [Si händ gässe]{8}, [si händ trunke]{9}, [si händ kauft]{10}, [si händ verchauft]{11}, [si händ pflanzt]{12}, [si händ baut]{13};",
 "LUK.17.29": "[aber]{2} [a däm Tag]{1,3}, wo [de Lot]{5} [us]{6} [Sodom]{7} [wäggange isch]{4}, [hät s]{8} [Füür]{9} und{10} [Schwäfel]{11} [vom]{12} [Himmel]{13} [grägnet]{8} und{14} [hät]{15} [alli]{16} [vernichtet]{15}.",
 "LUK.17.30": "[Gnau eso]{1-3} [wird s]{4} [a däm Tag]{6} [sii]{4}, [wo]{5} [de Mänschesohn]{7-10} [offebaret wird]{11}.",
 "LUK.17.31": "[A]{1} [säbem]{2,3} [Tag]{4}: [Wär]{5} [uf]{7} [em]{8} [Dach]{9} [isch]{6} und{10} [sini]{11,13} [Sache]{12} [im]{14,15} [Huus]{16} hät, [söll]{18} [nöd]{17} [abestiige]{18}, [go]{19} [si]{20} [hole]{19}; und{21} [wär]{22} [uf]{23} [em Fäld]{24} isch, [söll]{27} [gliich]{25} [nöd]{26} [umchehre]{27} [zu däm]{28,29}, [was hinder ihm liit]{30}.",
 "LUK.17.32": "[Dänked a]{1} [d Frau]{2,3} [vom Lot]{4}!",
 "LUK.17.33": "[Wär]{1,2} [sis]{4,6} [Läbe]{5} [probiert]{3} [z sichere]{7}, [wird]{8} [s]{9} [verlüüre]{8}; [wär]{10,12} s [aber]{11} [verlüürt]{13}, [wird]{14} [s]{15} [am Läbe bhalte]{14}.",
 "LUK.17.34": "[Ich säge]{1} [öi]{2}: I [dere]{3,4} [Nacht]{5} [wärded]{6} [zwei]{7} [i]{8} [eim]{10} [Bett]{9} [ligge]{6}; [de eint]{11,12} [wird mitgnoo]{13} und{14} [de ander]{15,16} [zrugglaa]{17}.",
 "LUK.17.35": "[Zwei Fraue]{2} [wärded]{1} [mitenand]{4-6} [Chorn mahle]{3}; [di eint]{7,8} [wird mitgnoo]{9}, [di ander]{10,12} [aber]{11} [zrugglaa]{13}.»",
 "LUK.17.37": "Und{1} [si antworted]{2} [und säged]{3} [zuen em]{4}: «[Wo]{5}, [Herr]{6}?» [Er]{7} [hät]{9} [aber]{8} [zu ine]{10} [gseit]{9}: «[Wo]{11} [de Liichnam]{12,13} isch, [deet]{14} [wärded sich]{18} [au]{15} [d Geier]{16,17} [sammle]{18}.»",
}

# (Stelle, Zieltext, Art, griechische Wörter, wörtlicher, weitere Möglichkeiten, Begründung)
DEC_DE = [
 ("LUK.13.1", "deren Blut Pilatus mit ihren Opfern vermischt hatte", "literal", "ὧν τὸ αἷμα Πιλᾶτος ἔμιξεν μετὰ τῶν θυσιῶν αὐτῶν", None, None, "Gemeint ist wohl, dass Pilatus Galiläer beim Opfern im Tempel töten liess. Ausserhalb des Lukasevangeliums ist dieser Vorfall nicht überliefert; andere Quellen (etwa Josephus) berichten von ähnlich harten Eingriffen des Pilatus."),
 ("LUK.13.2", "grössere Sünder", "adapted", "ἁμαρτωλοὶ παρὰ", "Sünder über alle Galiläer hinaus", None, "παρά mit Akkusativ drückt hier den Vergleich aus."),
 ("LUK.13.3", "umkehrt", "interpretive", "μετανοῆτε", None, ["Busse tut", "euer Denken ändert"], "μετανοέω heisst wörtlich «umdenken»; in der Bibel meint es die Hinwendung zu Gott mit Denken und Leben und nimmt den prophetischen Ruf zur Umkehr auf. «Busse tun» ist die ältere kirchliche Wiedergabe. Ebenso [[LUK.13.5]], [[LUK.15.7]], [[LUK.15.10]], [[LUK.16.30]], [[LUK.17.3]]."),
 ("LUK.13.4", "Siloah", "literal", "Σιλωὰμ", None, ["Schiloach"], "Teich und Quartier im Süden Jerusalems (vgl. [[JHN.9.7]]). Der Einsturz des Turms ist sonst nicht überliefert."),
 ("LUK.13.4", "schuldiger", "adapted", "ὀφειλέται", "Schuldner", ["mehr Schuld auf sich geladen"], "ὀφειλέτης heisst «Schuldner»; «Schuld» steht in jüdischer Sprache oft für Sünde (vgl. [[LUK.11.4]]). Parallel zu «Sünder» in [[LUK.13.2]]."),
 ("LUK.13.7", "nimmt er auch noch dem Boden die Kraft", "interpretive", "καὶ τὴν γῆν καταργεῖ", "macht er auch den Boden unwirksam", ["besetzt er auch noch nutzlos den Boden"], "καταργέω «unwirksam machen»: Der Baum bringt nicht nur nichts, er zehrt auch den Boden aus oder nimmt einem anderen Baum den Platz."),
 ("LUK.13.9", "– gut", "adapted", "εἰς τὸ μέλλον", None, None, "Der griechische Satz bricht nach «künftig» ab; das «gut» ist ergänzt, um den abgebrochenen Satz verständlich zu machen."),
 ("LUK.13.11", "einen Geist der Krankheit", "literal", "πνεῦμα ἔχουσα ἀσθενείας", None, ["einen Geist, der sie krank machte"], "Die Krankheit wird auf einen Geist zurückgeführt; in [[LUK.13.16]] sagt Jesus, der Satan habe sie gebunden. Eine Austreibung wird aber nicht erzählt: Jesus legt ihr die Hände auf."),
 ("LUK.13.11", "sich nicht ganz aufrichten", "interpretive", "μὴ δυναμένη ἀνακύψαι εἰς τὸ παντελές", None, ["sich überhaupt nicht aufrichten"], "εἰς τὸ παντελές kann zu «aufrichten» gehören («nicht ganz») oder die Verneinung verstärken («überhaupt nicht»)."),
 ("LUK.13.13", "richtete sie sich auf", "adapted", "ἀνωρθώθη", "wurde sie aufgerichtet", None, "Passiv; dahinter kann Gott als Handelnder stehen."),
 ("LUK.13.14", "Synagogenvorsteher", "literal", "ἀρχισυνάγωγος", None, None, "Er leitete die Versammlungen der Synagoge und bestimmte, wer las und lehrte."),
 ("LUK.13.15", "Der Herr", "literal", "κύριος", None, ["Jesus"], "Lukas nennt Jesus in der Erzählung öfter «der Herr» (vgl. [[LUK.7.13]], [[LUK.10.1]]); ebenso [[LUK.17.5]] und [[LUK.17.6]]."),
 ("LUK.13.15", "Ihr Heuchler", "literal", "Ὑποκριταί", None, None, "ὑποκριτής hiess ursprünglich «Schauspieler»: einer, der eine Rolle spielt."),
 ("LUK.13.16", "eine Tochter Abrahams", "literal", "θυγατέρα Ἀβραὰμ", None, None, "Sie gehört zum Volk Israel, zu den Nachkommen Abrahams (vgl. [[LUK.19.9]])."),
 ("LUK.13.16", "musste", "literal", "ἔδει", None, ["sollte"], "Jesus nimmt das «man soll» (δεῖ) auf, mit dem der Vorsteher die sechs Arbeitstage begründet hat ([[LUK.13.14]]), und wendet es auf die Heilung am Sabbat an."),
 ("LUK.13.18", "das Reich Gottes", "traditional", "βασιλεία τοῦ θεοῦ", None, ["die Herrschaft Gottes", "das Königreich Gottes"], "βασιλεία meint zuerst die Königsherrschaft Gottes, dann auch den Bereich, in dem sie gilt. Ebenso in allen Kapiteln."),
 ("LUK.13.19", "säte", "adapted", "ἔβαλεν", "warf", None, None),
 ("LUK.13.19", "nisteten", "adapted", "κατεσκήνωσεν", "liessen sich nieder", None, "Das Bild der Vögel in den Zweigen klingt an [[DAN.4.12]] und [[EZK.17.23]] an."),
 ("LUK.13.21", "unter drei Mass Mehl mischte", "adapted", "ἔκρυψεν εἰς ἀλεύρου σάτα τρία", "in drei Sea Mehl verbarg", None, "Ein Sea (σάτον) fasst etwa 13 Liter; drei Sea sind rund 40 Liter Mehl, Brot für sehr viele Menschen. «Verbergen» betont, dass der Sauerteig unsichtbar wirkt."),
 ("LUK.13.24", "Setzt alles daran", "adapted", "Ἀγωνίζεσθε", "Kämpft", ["Ringt darum"], "ἀγωνίζομαι ist das Wort für den sportlichen Wettkampf."),
 ("LUK.13.27", "die ihr Unrecht tut", "adapted", "ἐργάται ἀδικίας", "Arbeiter der Ungerechtigkeit", None, "Klingt an [[PSA.6.8]] an."),
 ("LUK.13.28", "das Weinen und das Zähneknirschen", "literal", "κλαυθμὸς βρυγμὸς ὀδόντων", None, None, "Bildhafte Wendung für Verzweiflung und ohnmächtige Wut."),
 ("LUK.13.29", "zu Tisch liegen", "literal", "ἀνακλιθήσονται", None, ["zu Tisch sitzen"], "Beim Festmahl lag man auf Polstern zu Tisch; das Bild ist das grosse Mahl im Reich Gottes (vgl. [[ISA.25.6]])."),
 ("LUK.13.32", "diesem Fuchs", "literal", "ἀλώπεκι ταύτῃ", None, None, "Der Fuchs galt als listig und zugleich als gering, im Gegensatz etwa zum Löwen. Gemeint ist Herodes Antipas, der Landesfürst von Galiläa."),
 ("LUK.13.32", "bin ich am Ziel", "interpretive", "τελειοῦμαι", "werde ich vollendet", ["komme ich zum Ende"], "τελειόω «vollenden, ans Ziel bringen». «Heute, morgen und am dritten Tag» meint eine kurze, bestimmte Zeit; viele Ausleger hören darin zugleich einen Hinweis auf Jesu Tod und Auferweckung in Jerusalem."),
 ("LUK.13.33", "es geht nicht an", "adapted", "οὐκ ἐνδέχεται", "es ist nicht möglich", None, "Bittere Ironie: Jerusalem ist der Ort, an dem Propheten umkommen (vgl. [[LUK.13.34]])."),
 ("LUK.13.34", "wie eine Henne ihre Küken unter die Flügel nimmt", "literal", "ὄρνις τὴν ἑαυτῆς νοσσιὰν ὑπὸ τὰς πτέρυγας", None, None, "Der Schutz unter Flügeln steht in der Schrift oft für Gottes Schutz (vgl. [[PSA.91.4]]). «Nimmt» ist ergänzt."),
 ("LUK.13.35", "wird euch überlassen", "interpretive", "ἀφίεται ὑμῖν", None, ["wird euch verlassen", "wird euch preisgegeben"], "Mit «Haus» kann der Tempel oder Jerusalem gemeint sein; ἀφίημι heisst «lassen, verlassen, überlassen». Klingt an [[JER.22.5]] an."),
 ("LUK.13.35", "nicht mehr", "adapted", "οὐ μὴ", "gewiss nicht", None, "Verstärkte Verneinung; «mehr» ist aus dem Zusammenhang ergänzt."),
 ("LUK.13.35", "Gesegnet sei, der kommt im Namen des Herrn", "literal", "Εὐλογημένος ὁ ἐρχόμενος ἐν ὀνόματι κυρίου", None, None, "Zitat aus [[PSA.118.26]]; vgl. [[LUK.19.38]]."),
 ("LUK.14.1", "Und es geschah", "literal", "Καὶ ἐγένετο", None, None, EGEN_DE),
 ("LUK.14.1", "eines der führenden Pharisäer", "interpretive", "τινος τῶν ἀρχόντων τῶν Φαρισαίων", None, ["eines Oberen der Pharisäer"], "ἄρχων «Anführer, Vorsteher»; ob er ein Amt hatte oder nur angesehen war, sagt der Text nicht."),
 ("LUK.14.1", "zum Essen", "adapted", "φαγεῖν ἄρτον", "Brot zu essen", None, "«Brot essen» heisst «eine Mahlzeit halten»."),
 ("LUK.14.2", "der an Wassersucht litt", "literal", "ὑδρωπικὸς", None, None, "Wassersucht: krankhafte Ansammlung von Wasser im Körper."),
 ("LUK.14.3", "Gesetzeslehrern", "literal", "νομικοὺς", None, ["Schriftgelehrten"], "Kenner und Ausleger des Gesetzes des Mose."),
 ("LUK.14.5", "Sohn", "literal", "υἱὸς", None, ["Esel"], "In der CNTR-Transkription von 01 steht ὄνος «Esel» (ebenso in den Ausgaben KJTR und Stephanus), in 05 πρόβατον «Schaf»; 02, 03, 032, 𝔓45 und 𝔓75 haben υἱός. Der SBLGNT-Apparat führt die Stelle nicht; deshalb steht hier keine Lesarten-Alternative. «Esel» passt zu [[LUK.13.15]], «Sohn» ist die überraschendere Wendung."),
 ("LUK.14.7", "Ehrenplätze", "adapted", "πρωτοκλισίας", "die ersten Liegeplätze", None, "Bei Festmahlen lag man auf Polstern; die Plätze nahe beim Gastgeber galten als die vornehmsten."),
 ("LUK.14.8", "setz dich", "adapted", "κατακλιθῇς", "leg dich zu Tisch", None, None),
 ("LUK.14.8", "womöglich hat er einen Vornehmeren als dich eingeladen", "adapted", "μήποτε ἐντιμότερός σου ᾖ κεκλημένος ὑπʼ αὐτοῦ", "damit nicht etwa ein Vornehmerer als du von ihm eingeladen ist", None, "Das Passiv ist aktiv wiedergegeben."),
 ("LUK.14.11", "wird erniedrigt werden", "literal", "ταπεινωθήσεται", None, None, "Passiv: Gott ist der Handelnde. Derselbe Satz steht in [[LUK.18.14]]."),
 ("LUK.14.13", "Versehrte", "adapted", "ἀναπείρους", None, ["Verkrüppelte", "Menschen mit Behinderung"], "ἀνάπειρος bezeichnet Menschen mit verstümmelten oder gelähmten Gliedern. Ebenso [[LUK.14.21]]."),
 ("LUK.14.14", "selig", "traditional", "μακάριος", None, ["glücklich"], "μακάριος bezeichnet das Glück, das Gott schenkt; wie sonst bei Lukas (z. B. [[LUK.6.20]], [[LUK.10.23]], [[LUK.11.28]]) mit der vertrauten Wiedergabe «selig». Ebenso [[LUK.14.15]]."),
 ("LUK.14.16", "Gastmahl", "literal", "δεῖπνον", None, ["Abendessen", "Festmahl"], "δεῖπνον ist die Hauptmahlzeit am Abend, bei Einladungen ein Festmahl. In [[LUK.14.12]] neben ἄριστον «Mittagessen» als «Abendessen» wiedergegeben."),
 ("LUK.14.17", "Knecht", "traditional", "δοῦλον", "Sklaven", ["Diener"], "δοῦλος bezeichnet einen unfreien Menschen im Dienst eines Herrn. «Knecht» ist die vertraute Wiedergabe; ebenso [[LUK.15.22]] und [[LUK.17.7]]–[[LUK.17.10]]."),
 ("LUK.14.18", "wie aus einem Mund", "interpretive", "ἀπὸ μιᾶς", None, ["einer nach dem anderen", "ohne Ausnahme"], "Die Wendung ist verkürzt; zu ergänzen ist etwa «Stimme» oder «Absicht»."),
 ("LUK.14.19", "Ochsengespanne", "literal", "Ζεύγη βοῶν", "Joch Ochsen", None, "Fünf Gespanne zum Pflügen setzen einen grossen Hof voraus."),
 ("LUK.14.23", "nötige", "literal", "ἀνάγκασον", None, ["dränge"], "Im Bild meint das Wort dringendes Einladen von Menschen, die nicht damit rechnen, eingeladen zu sein. In der Kirchengeschichte wurde der Vers auch herangezogen, um Zwang in Glaubensfragen zu rechtfertigen; das ist eine spätere Auslegung, nicht der Wortlaut des Gleichnisses."),
 ("LUK.14.24", "euch", "literal", "ὑμῖν", None, None, "Der Hausherr redet hier in der Mehrzahl; der Satz kann zugleich als Wort Jesu an die Tischgesellschaft gehört werden."),
 ("LUK.14.26", "hasst", "literal", "μισεῖ", None, ["hintanstellt", "weniger liebt"], "Semitische Ausdrucksweise für eine klare Rangfolge (vgl. [[GEN.29.30]]–[[GEN.29.31]]): Die Bindung an Jesus geht allen anderen vor. Wörtlich belassen, weil die Schärfe beabsichtigt ist."),
 ("LUK.14.26", "Leben", "interpretive", "ψυχὴν", None, ["Seele", "sich selbst"], "ψυχή meint hier das eigene Leben, das ganze Selbst; ebenso [[LUK.17.33]]."),
 ("LUK.14.27", "Kreuz", "literal", "σταυρὸν", None, None, "Wer zur Kreuzigung geführt wurde, musste den Querbalken selbst tragen."),
 ("LUK.14.33", "So kann also keiner von euch mein Jünger sein", "adapted", "πᾶς ἐξ ὑμῶν ὃς οὐκ", "Jeder von euch, der nicht …, kann nicht", None, "Die doppelte Verneinung ist zusammengezogen."),
 ("LUK.14.33", "verzichtet", "interpretive", "ἀποτάσσεται", None, ["sich verabschiedet von", "sich lossagt von"], "ἀποτάσσομαι heisst «sich verabschieden, Abschied nehmen»."),
 ("LUK.14.34", "fade wird", "interpretive", "μωρανθῇ", "töricht wird", ["seine Kraft verliert"], "μωραίνω heisst «töricht werden» und «fade werden». Reines Salz verliert seinen Geschmack nicht; gemeint ist wohl mit anderen Stoffen vermischtes Salz, oder das Bild ist bewusst unmöglich."),
 ("LUK.15.1", "Es kamen", "adapted", "Ἦσαν ἐγγίζοντες", "Es waren nahekommend", ["Immer wieder kamen"], "«Sein» mit Partizip beschreibt einen andauernden Vorgang."),
 ("LUK.15.1", "Zöllner", "traditional", "τελῶναι", None, ["Steuereinnehmer"], "Zolleinnehmer im Dienst der Herrschenden; sie galten als Betrüger und Kollaborateure."),
 ("LUK.15.2", "murrten", "literal", "διεγόγγυζον", None, None, "Das Wort erinnert an das Murren Israels in der Wüste (vgl. [[EXO.16.7]])."),
 ("LUK.15.4", "Steppe", "interpretive", "ἐρήμῳ", "Wüste", ["Weideland"], "ἔρημος ist unbewohntes Land, auch die Steppe, in der Herden weiden."),
 ("LUK.15.7", "mehr Freude", "adapted", "χαρὰ ἢ", "Freude … als", None, "ἤ «als» ohne Komparativ; «mehr» ist ergänzt."),
 ("LUK.15.7", "Gerechte, die keine Umkehr nötig haben", "literal", "δικαίοις οἵτινες οὐ χρείαν ἔχουσιν μετανοίας", None, None, "Ob das ernst oder ironisch gemeint ist (im Blick auf die Murrenden von [[LUK.15.2]]), wird verschieden ausgelegt."),
 ("LUK.15.8", "Drachmen", "literal", "δραχμὰς", None, ["Silbermünzen"], "Die Drachme war eine griechische Silbermünze, etwa so viel wert wie ein Denar, der Tageslohn eines Arbeiters."),
 ("LUK.15.10", "vor den Engeln Gottes", "literal", "ἐνώπιον τῶν ἀγγέλων τοῦ θεοῦ", None, ["bei den Engeln Gottes"], "Kann die Freude der Engel meinen oder ehrfürchtig die Freude Gottes selbst umschreiben."),
 ("LUK.15.12", "der mir zusteht", "literal", "ἐπιβάλλον", None, None, "Nach [[DEU.21.17]] erhielt der Erstgeborene einen doppelten Anteil; bei zwei Söhnen wäre der Anteil des jüngeren ein Drittel. Das Erbe schon zu Lebzeiten des Vaters zu verlangen, war ungewöhnlich."),
 ("LUK.15.12", "Hab und Gut", "literal", "βίον", None, ["Lebensunterhalt"], "βίος «Leben, Lebensunterhalt, Besitz»; ebenso [[LUK.15.30]]."),
 ("LUK.15.13", "packte", "interpretive", "συναγαγὼν", None, ["machte alles zu Geld"], "συνάγω «zusammenbringen»; gemeint sein kann auch, dass er seinen Anteil zu Geld machte."),
 ("LUK.15.13", "mit einem zügellosen Leben", "interpretive", "ζῶν ἀσώτως", "indem er heillos lebte", ["verschwenderisch"], "ἀσώτως «heillos, liederlich». Was genau er tat, sagt der Erzähler nicht; den Vorwurf mit den Prostituierten erhebt erst der ältere Bruder ([[LUK.15.30]])."),
 ("LUK.15.15", "verdingte sich", "adapted", "ἐκολλήθη", "hängte sich an", None, None),
 ("LUK.15.15", "Schweine", "literal", "χοίρους", None, None, "Schweine galten nach dem Gesetz als unrein ([[LEV.11.7]]); tiefer konnte ein jüdischer Sohn kaum sinken."),
 ("LUK.15.16", "Schoten", "interpretive", "κερατίων", None, ["Johannisbrot", "Futterschoten"], "Wohl die Schoten des Johannisbrotbaums, ein Viehfutter, in Notzeiten auch Nahrung der Ärmsten."),
 ("LUK.15.17", "ging er in sich", "literal", "εἰς ἑαυτὸν ἐλθὼν", "kam er zu sich selbst", None, None),
 ("LUK.15.17", "Tagelöhner", "literal", "μίσθιοι", None, None, "Lohnarbeiter, die für einzelne Tage angestellt wurden; sie standen unter den Knechten des Hauses."),
 ("LUK.15.18", "gegen den Himmel", "literal", "εἰς τὸν οὐρανὸν", None, ["gegen Gott"], "«Der Himmel» umschreibt ehrfürchtig Gott."),
 ("LUK.15.20", "er hatte Erbarmen", "literal", "ἐσπλαγχνίσθη", None, ["es ergriff ihn tiefes Mitleid"], "σπλαγχνίζομαι: im Innersten bewegt werden; dasselbe Wort beim Samariter ([[LUK.10.33]])."),
 ("LUK.15.22", "das beste Gewand", "interpretive", "στολὴν τὴν πρώτην", "das erste Gewand", None, "Gewand, Ring und Sandalen kennzeichnen ihn als Sohn, nicht als Tagelöhner."),
 ("LUK.15.23", "feiern", "adapted", "εὐφρανθῶμεν", "fröhlich sein", ["uns freuen"], "εὐφραίνομαι «fröhlich sein» meint hier das Festmahl; ebenso [[LUK.15.24]], [[LUK.15.29]], [[LUK.15.32]] und [[LUK.16.19]] (vom reichen Mann)."),
 ("LUK.15.26", "Diener", "literal", "παίδων", None, ["Burschen", "Knechte"], "παῖς «Kind, Bursche, Diener»; ein anderes Wort als δοῦλος in [[LUK.15.22]]."),
 ("LUK.15.29", "diene ich dir", "literal", "δουλεύω", None, ["schufte ich für dich"], "δουλεύω: wie ein δοῦλος, ein Knecht, dienen. Der ältere Sohn versteht sich selbst als Knecht."),
 ("LUK.15.29", "ein Zicklein", "literal", "ἔριφον", None, None, "Ein junger Ziegenbock, viel weniger wert als das Mastkalb."),
 ("LUK.15.30", "verprasst", "adapted", "καταφαγών", "aufgefressen", None, None),
 ("LUK.15.30", "dieser dein Sohn", "literal", "ὁ υἱός σου οὗτος", None, None, "Der ältere Bruder sagt nicht «mein Bruder»; der Vater antwortet mit «dieser dein Bruder» ([[LUK.15.32]])."),
 ("LUK.15.31", "Kind", "literal", "Τέκνον", None, ["mein Sohn"], "Zärtliche Anrede; ebenso Abraham in [[LUK.16.25]]."),
 ("LUK.15.32", "Man musste", "literal", "ἔδει", None, ["Es war nötig", "Wir mussten"], "Das Gleichnis endet offen: Ob der ältere Sohn hineingeht, wird nicht erzählt."),
 ("LUK.16.1", "Verwalter", "literal", "οἰκονόμον", None, ["Haushalter"], "Ein Verwalter führte die Geschäfte eines Gutsherrn, oft mit weitgehender Vollmacht."),
 ("LUK.16.1", "angezeigt", "interpretive", "διεβλήθη", None, ["verleumdet"], "διαβάλλω kann eine berechtigte Anzeige oder eine Verleumdung bezeichnen."),
 ("LUK.16.4", "Ich weiss", "adapted", "ἔγνων", "Ich habe erkannt", None, "Aorist: der plötzliche Einfall."),
 ("LUK.16.6", "Fass", "adapted", "βάτους", "Bat", None, "Ein Bat (hebräisches Flüssigkeitsmass) fasst etwa 22 bis 45 Liter; hundert Bat Öl sind eine grosse Menge."),
 ("LUK.16.7", "Sack", "adapted", "κόρους", "Kor", None, "Ein Kor (hebräisches Trockenmass) fasst etwa 220 bis 450 Liter; «Sack» gibt nur die Art des Masses wieder, nicht seine Grösse. Hundert Kor Weizen sind der Ertrag einer grossen Fläche."),
 ("LUK.16.8", "der Herr", "interpretive", "ὁ κύριος", None, ["Jesus"], "Gemeint ist wohl der Herr im Gleichnis (vgl. [[LUK.16.3]], [[LUK.16.5]]); manche beziehen es auf Jesus, der die Erzählung kommentiert. Wo das Gleichnis endet und die Deutung beginnt, ist umstritten."),
 ("LUK.16.8", "den unehrlichen Verwalter", "interpretive", "τὸν οἰκονόμον τῆς ἀδικίας", "den Verwalter der Ungerechtigkeit", None, "Semitische Genitivverbindung: der Verwalter, der unehrlich handelt. Gelobt wird seine Klugheit, nicht seine Unehrlichkeit."),
 ("LUK.16.8", "die Kinder dieser Welt", "interpretive", "οἱ υἱοὶ τοῦ αἰῶνος τούτου", "die Söhne dieses Zeitalters", None, "Ihnen stehen «die Kinder des Lichts» gegenüber: Menschen, die von der jetzigen Weltzeit bzw. von Gottes Licht geprägt sind."),
 ("LUK.16.9", "Mammon", "traditional", "μαμωνᾶ", None, ["Geld", "Reichtum", "Besitz"], "μαμωνᾶς ist ein aramäisches Wort für Besitz, Vermögen, im Griechischen nicht übersetzt. Ebenso [[LUK.16.11]] und [[LUK.16.13]]."),
 ("LUK.16.9", "ungerechten", "interpretive", "τῆς ἀδικίας", "der Ungerechtigkeit", None, "Wie in [[LUK.16.8]]: Geld, das oft mit Unrecht verbunden ist und nicht das wahre Gut ist (vgl. [[LUK.16.11]])."),
 ("LUK.16.9", "wenn er zu Ende geht", "interpretive", "ἐκλίπῃ", None, ["wenn es ausgeht"], "Bezugswort ist der Mammon. Die Ausgabe RP liest ἐκλίπητε «wenn ihr sterbt» und bezieht es auf die Hörer."),
 ("LUK.16.9", "Wohnungen", "literal", "σκηνάς", "Zelte", None, None),
 ("LUK.16.13", "Diener", "literal", "οἰκέτης", None, ["Hausknecht"], None),
 ("LUK.16.14", "rümpften die Nase", "literal", "ἐξεμυκτήριζον", None, ["verhöhnten"], "ἐκμυκτηρίζω kommt von μυκτήρ «Nase»."),
 ("LUK.16.15", "als gerecht hinstellen", "interpretive", "δικαιοῦντες", None, ["rechtfertigen"], None),
 ("LUK.16.15", "ein Gräuel", "literal", "βδέλυγμα", None, ["ein Abscheu"], "Das Wort steht in der griechischen Bibel für das, was Gott verabscheut, oft für Götzendienst."),
 ("LUK.16.16", "reichen bis", "adapted", "μέχρι", None, ["gelten bis"], "Im Griechischen fehlt das Verb; es ist ergänzt."),
 ("LUK.16.16", "drängt sich hinein", "interpretive", "βιάζεται", None, ["wird gedrängt hineinzukommen", "tut ihm Gewalt an"], "βιάζομαι kann aktiv («sich gewaltsam hineindrängen») oder passiv («gedrängt werden») verstanden werden; die Stelle ist schwierig. Die anders formulierte Parallele [[MAT.11.12]] ist nicht eingetragen."),
 ("LUK.16.17", "Strichlein", "literal", "κεραίαν", None, ["Häkchen"], "κεραία «Hörnchen» ist ein kleiner Strich an einem Buchstaben, der zwei hebräische Buchstaben unterscheiden kann."),
 ("LUK.16.18", "entlässt", "literal", "ἀπολύων", None, ["sich scheiden lässt von"], "Nach damaligem jüdischem Recht konnte der Mann die Frau mit einem Scheidebrief entlassen ([[DEU.24.1]])."),
 ("LUK.16.19", "Purpur und feines Leinen", "literal", "πορφύραν βύσσον", None, None, "Purpurgefärbte Wolle und feines Leinen waren Kleidung der Reichsten."),
 ("LUK.16.19", "in Saus und Braus", "adapted", "λαμπρῶς", "glänzend", None, None),
 ("LUK.16.20", "lag", "adapted", "ἐβέβλητο", "war hingeworfen", None, "Plusquamperfekt Passiv: Man hatte ihn dort hingelegt, und er lag da."),
 ("LUK.16.20", "Lazarus", "literal", "Λάζαρος", None, None, "Griechische Form des Namens Eleasar («Gott hilft»). In den Gleichnissen der Evangelien ist er die einzige Gestalt mit Namen."),
 ("LUK.16.22", "in Abrahams Schoss", "literal", "κόλπον Ἀβραάμ", None, ["an Abrahams Seite"], "Bild vom Ehrenplatz beim Festmahl, an der Brust des Gastgebers (vgl. [[JHN.13.23]]), und zugleich der Geborgenheit."),
 ("LUK.16.23", "Totenreich", "interpretive", "ᾅδῃ", None, ["Hades", "Unterwelt"], "ᾅδης ist in der griechischen Bibel das Totenreich. Das Gleichnis zeichnet es für den Reichen als Ort der Qual; wie weit daraus eine Lehre über das Jenseits abzuleiten ist, wird verschieden beurteilt."),
 ("LUK.16.29", "Mose und die Propheten", "literal", "Μωϋσέα προφήτας", None, None, "Die Schriften Israels, Gesetz und Propheten."),
 ("LUK.17.1", "Es ist unvermeidlich", "adapted", "Ἀνένδεκτόν ἐστιν μὴ", "Es ist unmöglich, dass … nicht", None, "Die doppelte Verneinung ist zusammengezogen."),
 ("LUK.17.1", "Verführungen", "interpretive", "σκάνδαλα", None, ["Anlässe zum Fall", "Ärgernisse"], "σκάνδαλον ist ursprünglich das Stellholz einer Falle, dann alles, was zu Fall bringt; hier: was Menschen vom Glauben abbringt. Das Verb σκανδαλίζω ist in [[LUK.17.2]] mit «zu Fall bringen» wiedergegeben."),
 ("LUK.17.2", "Es wäre besser", "adapted", "λυσιτελεῖ", "Es nützt", None, None),
 ("LUK.17.2", "dieser Kleinen", "literal", "μικρῶν τούτων", None, None, "Gemeint sind wohl einfache, im Glauben schwache Menschen, nicht nur Kinder."),
 ("LUK.17.3", "Bruder", "literal", "ἀδελφός", None, ["Bruder oder Schwester", "Glaubensgeschwister"], "Gemeint ist ein Mitglied der Gemeinschaft, Mann oder Frau."),
 ("LUK.17.4", "Es tut mir leid", "adapted", "Μετανοῶ", "Ich kehre um", ["Ich bereue es"], "Dasselbe Verb, das sonst mit «umkehren» wiedergegeben ist ([[LUK.17.3]])."),
 ("LUK.17.4", "sollst du ihm vergeben", "adapted", "ἀφήσεις αὐτῷ", "wirst du ihm vergeben", None, "Futur mit dem Sinn eines Gebots."),
 ("LUK.17.5", "Apostel", "literal", "ἀπόστολοι", None, None, "Lukas nennt die Zwölf oft «Apostel», «Gesandte» (vgl. [[LUK.6.13]])."),
 ("LUK.17.5", "Gib uns mehr Glauben", "adapted", "Πρόσθες ἡμῖν πίστιν", "Füge uns Glauben hinzu", ["Stärke unseren Glauben"], None),
 ("LUK.17.6", "Wenn ihr Glauben hättet", "adapted", "Εἰ ἔχετε", "Wenn ihr Glauben habt", None, "Gemischter Bedingungssatz: Indikativ in der Bedingung, unwirklicher Hauptsatz. Jesus deutet an, dass ihr Glaube nicht einmal so gross ist."),
 ("LUK.17.6", "Maulbeerbaum", "literal", "συκαμίνῳ", None, ["Maulbeerfeigenbaum"], "Ein Baum mit tiefen, weitreichenden Wurzeln."),
 ("LUK.17.8", "binde dir die Schürze um", "adapted", "περιζωσάμενος", "gürte dich", None, "Man schürzte das lange Gewand mit dem Gürtel auf, um arbeiten zu können."),
 ("LUK.17.10", "unnütze Knechte", "literal", "Δοῦλοι ἀχρεῖοί", None, ["geringe Knechte", "Knechte, nichts weiter"], "ἀχρεῖος «unnütz»; gemeint ist: Knechte, die keinen Anspruch auf besonderen Dank haben, weil sie nur ihre Pflicht getan haben."),
 ("LUK.17.11", "mitten durch Samarien und Galiläa", "interpretive", "διὰ μέσον Σαμαρείας καὶ Γαλιλαίας", None, ["durch das Grenzgebiet zwischen Samarien und Galiläa"], "διὰ μέσον kann «mitten durch» oder «zwischen … hindurch» heissen; die Reihenfolge Samarien vor Galiläa ist geografisch auffällig."),
 ("LUK.17.12", "aussätzige", "traditional", "λεπροὶ", None, ["hautkranke"], "λέπρα bezeichnet verschiedene Hautkrankheiten, nicht nur die heutige Lepra; Betroffene mussten ausserhalb der Siedlungen leben und Abstand halten ([[LEV.13.45]]–[[LEV.13.46]])."),
 ("LUK.17.13", "Meister", "literal", "ἐπιστάτα", None, ["Vorsteher"], "Anrede, die nur Lukas verwendet (vgl. [[LUK.5.5]])."),
 ("LUK.17.14", "zeigt euch den Priestern", "literal", "ἐπιδείξατε ἑαυτοὺς τοῖς ἱερεῦσιν", None, None, "Die Priester stellten die Heilung fest ([[LEV.14.2]]–[[LEV.14.32]])."),
 ("LUK.17.14", "wurden sie rein", "adapted", "ἐκαθαρίσθησαν", "wurden sie gereinigt", None, None),
 ("LUK.17.16", "Samaritaner", "literal", "Σαμαρίτης", None, None, "Die Samaritaner verehrten den Gott Israels, standen aber in scharfem Gegensatz zu den Juden (vgl. [[LUK.9.52]]–[[LUK.9.53]])."),
 ("LUK.17.18", "Fremden", "literal", "ἀλλογενὴς", None, ["Ausländer"], "Dasselbe Wort stand auf Warntafeln am Tempel, die Nichtjuden den Zutritt zum inneren Bereich verboten."),
 ("LUK.17.19", "hat dich gerettet", "interpretive", "σέσωκέν σε", None, ["hat dich geheilt"], "σῴζω heisst «retten» und «heilen». Rein geworden sind alle zehn; beim Zurückgekehrten meint es hier wohl mehr als die Heilung."),
 ("LUK.17.20", "so, dass man es beobachten könnte", "interpretive", "μετὰ παρατηρήσεως", "mit Beobachtung", ["so, dass man es an Zeichen berechnen könnte"], None),
 ("LUK.17.21", "mitten unter euch", "interpretive", "ἐντὸς ὑμῶν", None, ["in euch", "in eurer Reichweite"], "ἐντός heisst meist «innen, inwendig». Weil die Worte den Pharisäern gelten und das Reich mit Jesus schon gegenwärtig ist, verstehen viele: «mitten unter euch». Beide Deutungen werden vertreten; redaktionelle Entscheidung."),
 ("LUK.17.22", "des Menschensohns", "traditional", "υἱοῦ τοῦ ἀνθρώπου", "des Sohnes des Menschen", ["des Menschen"], "«Sohn eines Menschen» heisst hebräisch und aramäisch einfach «Mensch». Bei Jesus ist es eine Selbstbezeichnung, oft mit Anklang an [[DAN.7.13]]. Ebenso [[LUK.17.24]], [[LUK.17.26]] und [[LUK.17.30]]."),
 ("LUK.17.25", "Geschlecht", "literal", "γενεᾶς", None, ["Generation"], "Wie [[LUK.9.41]] und [[LUK.11.29]]–[[LUK.11.32]]: γενεά meint die Zeitgenossen."),
 ("LUK.17.27", "wurden verheiratet", "literal", "ἐγαμίζοντο", None, None, "Gemeint sind vor allem die Frauen, die von ihren Vätern verheiratet wurden."),
 ("LUK.17.29", "regnete es", "literal", "ἔβρεξεν", None, ["liess er regnen"], "Kann unpersönlich («es regnete») oder mit Gott als Subjekt verstanden werden (vgl. [[GEN.19.24]])."),
 ("LUK.17.31", "Dach", "literal", "δώματος", None, None, "Das flache Dach diente als Arbeits- und Wohnraum; eine Aussentreppe führte hinunter."),
 ("LUK.17.32", "die Frau Lots", "literal", "γυναικὸς Λώτ", None, None, "Sie blickte bei der Flucht aus Sodom zurück ([[GEN.19.26]])."),
 ("LUK.17.33", "am Leben erhalten", "literal", "ζῳογονήσει", None, ["lebendig erhalten", "retten"], None),
 ("LUK.17.34", "wird mitgenommen", "interpretive", "παραλημφθήσεται", "wird mitgenommen werden", ["wird angenommen"], "Ob «mitgenommen» Rettung oder Gericht bedeutet, sagt der Text nicht; die Ausleger urteilen verschieden."),
 ("LUK.17.37", "Leichnam", "interpretive", "σῶμα", "Leib", None, "Im Bild der Geier ist ein toter Körper gemeint."),
 ("LUK.17.37", "Geier", "interpretive", "ἀετοὶ", "Adler", None, "ἀετός bezeichnet den Adler, aber auch Geier; zu einem Aas passen Geier. Das Bild sagt: Wenn es so weit ist, wird es unübersehbar sein."),
]

DEC_GSW = [
 ('LUK.15.8', 'Drachme', 'literal', 'δραχμὰς', None, None, 'D Drachme (Mehrzahl «Drachme») isch e griechischi Silbermünz gsii, öppe so vil wärt wien en Denar, de Taglohn vomene Arbeiter ([[MAT.20.2]]). Damalige Münzname im Text, de Wärt i de Erklärig (Entscheid Andi Neck 2026-10-26).'),
 ("LUK.13.3", "umchehred", "interpretive", "μετανοῆτε", None, ["Buess tüend"], "μετανοέω heisst wörtlich «umdänke»; gmeint isch d Umkehr zu Gott mit Dänke und Läbe. Gliich i [[LUK.13.5]], [[LUK.15.7]], [[LUK.15.10]], [[LUK.16.30]], [[LUK.17.3]]."),
 ("LUK.13.4", "schuldiger", "adapted", "ὀφειλέται", "Schuldner", None, "Parallel zu «Sünder» i [[LUK.13.2]]."),
 ("LUK.13.15", "Ir Hüüchler", "literal", "Ὑποκριταί", None, None, "ὑποκριτής hät ursprünglich «Schauspiler» gheisse."),
 ("LUK.13.16", "Die isch aber e Tochter vom Abraham, und de Satan hät si bunde", "adapted", "ταύτην δὲ θυγατέρα Ἀβραὰμ οὖσαν ἣν ἔδησεν ὁ Σατανᾶς",
  "Die aber, wo e Tochter vom Abraham isch, wo de Satan bunde hät", None,
  "Satzbau wie me s verzellt (docs/ZUERITUEUETSCH.md, «Satzbau», Entscheid Andi Neck 2026-11-24): d Partizip- und Relativwändig sind as Hauptsätz vorab gstellt, d Frag «Hett si nöd … müese glöst wärde?» bliibt d Frag."),
 ("LUK.13.18", "s Riich vo Gott", "traditional", "βασιλεία τοῦ θεοῦ", None, ["d Herrschaft vo Gott"], None),
 ("LUK.13.32", "bin ich am Ziil", "interpretive", "τελειοῦμαι", "wird ich vollendet", None, None),
 ("LUK.13.34", "Bibeli", "adapted", "νοσσιὰν", "Bruet", None, "«Bibeli» isch s Mundartwort für jungi Hüener."),
 ("LUK.14.1", "Und es isch gsii", "literal", "Καὶ ἐγένετο", None, None, EGEN_GSW),
 ("LUK.14.14", "selig", "traditional", "μακάριος", None, ["glücklich"], "Wie suscht bim Lukas «selig». Gliich [[LUK.14.15]]."),
 ("LUK.14.17", "Chnächt", "traditional", "δοῦλον", "Sklav", None, "δοῦλος isch en unfreie Mänsch im Dienscht vo me Herr."),
 ("LUK.14.18", "wie us eim Muul", "interpretive", "ἀπὸ μιᾶς", None, ["eine nach em andere"], None),
 ("LUK.14.23", "a d Häg", "adapted", "φραγμοὺς", "a d Züün", None, None),
 ("LUK.14.26", "hasst", "literal", "μισεῖ", None, ["hindeschtellt"], "Semitischi Usdrucksiis für e klari Rangfolg; wörtlich bhalte, wil d Schärfi gwollt isch."),
 ("LUK.14.35", "lose", "adapted", "ἀκουέτω", "ghöre", None, "«Lose» isch s Mundartwort für «zuehöre»."),
 ("LUK.15.12", "de Jüngeri", "adapted", "ὁ νεώτερος", None, None, "«De Jüngeri», damit me s nöd mit «Jünger» (μαθητής) verwächslet."),
 ("LUK.15.16", "Schote", "interpretive", "κερατίων", None, ["Johannisbrot"], None),
 ("LUK.15.29", "es Gitzi", "literal", "ἔριφον", None, None, "Es jungs Geissböckli, vil weniger wärt als s Mastchalb."),
 ("LUK.15.30", "verputzt", "adapted", "καταφαγών", "ufgfrässe", None, None),
 ("LUK.16.8", "de Herr", "interpretive", "ὁ κύριος", None, ["Jesus"], "Wahrschiinli de Herr im Gliichnis; mängi beziehnd s uf Jesus."),
 ("LUK.16.9", "Mammon", "traditional", "μαμωνᾶ", None, ["Gäld", "Riichtum"], "Aramäischs Wort für Bsitz."),
 ("LUK.16.15", "en Gruus", "adapted", "βδέλυγμα", "en Gräuel", None, None),
 ("LUK.16.16", "drängt sich ine", "interpretive", "βιάζεται", None, ["wird drängt, ine z choo"], None),
 ("LUK.16.23", "Totereich", "interpretive", "ᾅδῃ", None, ["Hades"], None),
 ("LUK.17.4", "Es tuet mer leid", "adapted", "Μετανοῶ", "Ich chehre um", None, None),
 ("LUK.17.21", "zmitzt under öi", "interpretive", "ἐντὸς ὑμῶν", None, ["in öi"], "ἐντός heisst meischt «inne»; vili verstönd da «zmitzt under öi». Redaktionelle Entscheid."),
 ("LUK.17.22", "vom Mänschesohn", "traditional", "υἱοῦ τοῦ ἀνθρώπου", "vom Sohn vom Mänsch", None, None),
 ("LUK.17.37", "d Geier", "interpretive", "ἀετοὶ", "d Adler", None, None),
]

# (Lesart, Stelle, von de, zu de, von gsw, zu gsw, Wirkung, Hinweis de, Hinweis gsw, Wortlaute de, Wortlaute gsw,
#  Entstehung de, Entstehung gsw). Handschriftenangaben nur aus data/witness-readings (maschinelle Zuordnung) bzw.
#  aus den CNTR-Transkriptionen in data/witness-texts.
AUTO = "Laut der automatischen Zuordnung"
AUTO_G = "Nach de automatische Zueornig"
ALTS = [
 ("VAR-SBLGNTAPP-LUK-013-019-01:R2", "LUK.13.19", "zu einem Baum", "zu einem grossen Baum", "en Baum", "en grosse Baum", "gering",
  "Mit «gross» wird das Wachstum noch betont.", "Mit «gross» wird s Wachstum no betont.",
  {"R1": [("δένδρον", "Baum", None)], "R2": [("δένδρον μέγα", "grosser Baum", "Treg, RP")]},
  {"R1": [("δένδρον", "Baum", None)], "R2": [("δένδρον μέγα", "grosse Baum", "Treg, RP")]},
  ["«Gross» kann zur Verdeutlichung ergänzt sein, vielleicht unter dem Einfluss von [[MAT.13.32]]; es kann auch beim Abschreiben ausgefallen sein.",
   AUTO + " lesen 01, 03, 05 und 𝔓75 (beschädigt) ohne «gross», 02, 032 und 𝔓45 mit."],
  ["«Gross» cha zur Verdüütlichig ergänzt sii, villicht under em Iifluss vo [[MAT.13.32]].",
   AUTO_G + " läsed 01, 03, 05 und 𝔓75 ohni «gross», 02, 032 und 𝔓45 mit."]),
 ("VAR-SBLGNTAPP-LUK-013-024-01:R2", "LUK.13.24", "die enge Tür", "die enge Pforte", "di äng Tür", "di äng Porte", "gering",
  "πύλη («Tor, Pforte») statt θύρα («Tür»).", "πύλη («Tor, Porte») statt θύρα («Tür»).",
  {"R1": [("θύρας", "Tür", None)], "R2": [("πύλης", "Pforte", "RP")]},
  {"R1": [("θύρας", "Tür", None)], "R2": [("πύλης", "Porte", "RP")]},
  ["«Pforte» kann aus [[MAT.7.13]] übernommen sein; «Tür» passt zur Tür, die der Hausherr in [[LUK.13.25]] verschliesst.",
   AUTO + " lesen 01, 03, 05, 𝔓45 und 𝔓75 θύρα, 02 und 032 πύλη."],
  ["«Porte» cha us [[MAT.7.13]] übernoo sii; «Tür» passt zur Tür, wo de Huusherr i [[LUK.13.25]] bschlüüsst.",
   AUTO_G + " läsed 01, 03, 05, 𝔓45 und 𝔓75 θύρα, 02 und 032 πύλη."]),
 ("VAR-SBLGNTAPP-LUK-013-035-01:R2", "LUK.13.35", "euer Haus wird euch überlassen", "euer Haus wird euch verödet überlassen",
  "öies Huus wird öi überlaa", "öies Huus wird öi verödet überlaa", "mittel",
  "Mit ἔρημος («öde, verlassen») wird ausdrücklich, dass das Haus leer zurückbleibt.", "Mit ἔρημος («öd, verlaa») wird usdrücklich, dass s Huus leer zruggbliibt.",
  {"R1": [("ὑμῶν", "(ohne Zusatz)", None)], "R2": [("ὑμῶν ἔρημος", "verödet", "RP, NIV")]},
  {"R1": [("ὑμῶν", "(ohni Zuesatz)", None)], "R2": [("ὑμῶν ἔρημος", "verödet", "RP, NIV")]},
  ["Der Zusatz kann aus [[MAT.23.38]] stammen oder an [[JER.22.5]] angleichen; er kann auch beim Abschreiben ausgefallen sein.",
   AUTO + " lesen 01, 02, 03, 032, 𝔓45 (beschädigt) und 𝔓75 ohne Zusatz; 05 hat ἔρημος."],
  ["De Zuesatz cha us [[MAT.23.38]] stamme oder a [[JER.22.5]] aagliiche.",
   AUTO_G + " läsed 01, 02, 03, 032, 𝔓45 und 𝔓75 ohni Zuesatz; 05 hät ἔρημος."]),
 ("VAR-SBLGNTAPP-LUK-013-035-05:R2", "LUK.13.35", "bis die Zeit kommt, da ihr sagt", "bis ihr sagt", "bis d Ziit chunnt, wo ir säged", "bis ir säged", "gering",
  "Ohne «die Zeit kommt, da» (WH). RP liest ἄν ἥξει ὅτε, mit gleichem Sinn wie der SBLGNT.", "Ohni «d Ziit chunnt, wo» (WH). RP lisst ἄν ἥξει ὅτε, mit em gliiche Sinn wie de SBLGNT.",
  {"R1": [("ἥξει ὅτε", "die Zeit kommt, da", "Treg, NA28")], "R2": [("–", "(fehlt)", "WH, NIV")], "R3": [("ἄν ἥξει ὅτε", "die Zeit kommt, da", "RP")]},
  {"R1": [("ἥξει ὅτε", "d Ziit chunnt, wo", "Treg, NA28")], "R2": [("–", "(fehlt)", "WH, NIV")], "R3": [("ἄν ἥξει ὅτε", "d Ziit chunnt, wo", "RP")]},
  ["Die Wendung kann ergänzt sein, um den kurzen Satz zu glätten, oder ausgefallen sein. Auffällig ist, dass unter den erfassten Handschriften nur 05 genau den SBLGNT-Wortlaut hat.",
   AUTO + " lesen 01, 03, 𝔓45 (beschädigt) und 𝔓75 ohne die Wendung (R2), 02 und 032 mit ἄν (R3), 05 wie der SBLGNT (R1)."],
  ["D Wändig cha ergänzt worde sii, zum de churz Satz glätte, oder usgfalle sii.",
   AUTO_G + " läsed 01, 03, 𝔓45 und 𝔓75 ohni d Wändig (R2), 02 und 032 mit ἄν (R3), 05 wie de SBLGNT (R1)."]),
 ("VAR-SBLGNTAPP-LUK-014-003-02:R2", "LUK.14.3", "zu heilen, oder nicht?", "zu heilen?", "z heile, oder nöd?", "z heile?", "gering",
  "Ohne «oder nicht» und mit Infinitiv Präsens θεραπεύειν.", "Ohni «oder nöd» und mit Infinitiv Präsens θεραπεύειν.",
  {"R1": [("θεραπεῦσαι ἢ οὔ", "zu heilen oder nicht", None)], "R2": [("θεραπεύειν", "zu heilen", "RP")]},
  {"R1": [("θεραπεῦσαι ἢ οὔ", "z heile oder nöd", None)], "R2": [("θεραπεύειν", "z heile", "RP")]},
  ["Die kürzere Frage kann an [[MAT.12.10]] angeglichen sein; «oder nicht» kann auch als Verdeutlichung hinzugekommen sein.",
   AUTO + " lesen 01, 03, 05 und 𝔓75 (beschädigt) mit «oder nicht», 02 und 032 ohne; 𝔓45 liest anders."],
  ["Di chürzer Frag cha a [[MAT.12.10]] aaglichen sii.",
   AUTO_G + " läsed 01, 03, 05 und 𝔓75 mit «oder nöd», 02 und 032 ohni."]),
 ("VAR-SBLGNTAPP-LUK-014-015-02:R2", "LUK.14.15", "Brot essen wird", "ein Mahl halten wird", "Brot isst", "es Zmittag isst", "gering",
  "ἄριστον («Mahlzeit, Mittagessen») statt ἄρτον («Brot»).", "ἄριστον («Zmittag») statt ἄρτον («Brot»).",
  {"R1": [("ἄρτον", "Brot", None)], "R2": [("ἄριστον", "Mahlzeit", "RP, NIV")]},
  {"R1": [("ἄρτον", "Brot", None)], "R2": [("ἄριστον", "Zmittag", "RP, NIV")]},
  ["Die beiden Wörter unterscheiden sich nur durch einen Buchstaben; ἄριστον kann von [[LUK.14.12]] beeinflusst sein.",
   AUTO + " lesen 03, 05 und 𝔓75 ἄρτον, ebenso die Korrekturen in 01 und 02; die Erstschrift von 02 (beschädigt) und 032 haben ἄριστον, die Erstschrift von 01 liest anders."],
  ["Di beide Wörter underscheided sich nu i eim Buechstabe.",
   AUTO_G + " läsed 03, 05 und 𝔓75 ἄρτον, au d Korrekture i 01 und 02; d Erschtschrift vo 02 und 032 händ ἄριστον."]),
 ("VAR-SBLGNTAPP-LUK-014-017-01:R2", "LUK.14.17", "es ist schon bereit", "es ist schon alles bereit", "es isch scho parat", "es isch scho alles parat", "gering",
  "Mit πάντα («alles»).", "Mit πάντα («alles»).",
  {"R1": [("ἐστιν", "(ohne «alles»)", None)], "R2": [("ἐστιν πάντα", "es ist alles", "Treg, RP")]},
  {"R1": [("ἐστιν", "(ohni «alles»)", None)], "R2": [("ἐστιν πάντα", "es isch alles", "Treg, RP")]},
  ["«Alles» kann als natürliche Ergänzung hinzugekommen oder ausgefallen sein.",
   AUTO + " lesen 03 und 𝔓45 (beschädigt) ohne «alles», 02 und 032 mit; 01 und 𝔓75 lesen εἰσιν «sind» ohne «alles», ein Korrektor in 01 ergänzt πάντα. 05 führt die Zuordnung ohne «alles»; nach dem erfassten Wortlaut (ηδη παντα ετοιμα εστιν) hat 05 «alles» an anderer Stelle."],
  ["«Alles» cha als natürlichi Ergänzig dezuechoo oder usgfalle sii.",
   AUTO_G + " läsed 03 und 𝔓45 ohni «alles», 02 und 032 mit; 01 und 𝔓75 läsed εἰσιν ohni «alles». 05 hät nach em erfasste Wortluut «alles» a andere Stell."]),
 ("VAR-SBLGNTAPP-LUK-014-024-01:R2", "LUK.14.24", "wird von meinem Mahl kosten.›»", "wird von meinem Mahl kosten. Denn viele sind berufen, wenige aber auserwählt.›»",
  "wird vo mim Fäschtässe versueche.›»", "wird vo mim Fäschtässe versueche. Dänn vili sind grüeft, aber wenigi userwählt.›»", "mittel",
  "Mit dem Zusatz endet das Gleichnis mit einem Grundsatz über Berufung und Erwählung.", "Mit em Zuesatz hört s Gliichnis mit eme Grundsatz über Berüefig und Erwählig uuf.",
  {"R1": [("δείπνου", "(ohne Zusatz)", None)], "R2": [("δείπνου. Πολλοί γὰρ εἰσιν κλητοί ὀλίγοι δέ ἐκλεκτοί", "Denn viele sind berufen, wenige aber auserwählt", "RP")]},
  {"R1": [("δείπνου", "(ohni Zuesatz)", None)], "R2": [("δείπνου. Πολλοί γὰρ εἰσιν κλητοί ὀλίγοι δέ ἐκλεκτοί", "Dänn vili sind grüeft, aber wenigi userwählt", "RP")]},
  ["Der Satz steht in [[MAT.22.14]] am Ende eines ähnlichen Gleichnisses und kann von dort übernommen sein.",
   AUTO + " lesen alle erfassten Handschriften (01, 02, 03, 032, 05, 𝔓45, 𝔓75) und auch die Ausgaben KJTR und Stephanus ohne Zusatz; unter den erfassten Texten hat ihn nur die Ausgabe RP."],
  ["De Satz staat i [[MAT.22.14]] am Änd vo me ähnliche Gliichnis und cha vo deet übernoo sii.",
   AUTO_G + " läsed alli erfasste Handschrifte (01, 02, 03, 032, 05, 𝔓45, 𝔓75) ohni Zuesatz; nur d Usgab RP hät en."]),
 ("VAR-SBLGNTAPP-LUK-015-016-01:R2", "LUK.15.16", "seinen Bauch mit den Schoten gefüllt", "sich an den Schoten satt gegessen",
  "sin Buuch mit de Schote gfüllt", "sich a de Schote satt gässe", "gering",
  "Hier folgt der SBLGNT-Text Treg und RP; WH und NA28 lesen χορτασθῆναι ἐκ («sich satt essen an»).", "Da folgt de SBLGNT-Text em Treg und em RP; WH und NA28 läsed χορτασθῆναι ἐκ («sich satt ässe a»).",
  {"R1": [("γεμίσαι τὴν κοιλίαν αὐτοῦ ἀπὸ", "seinen Bauch füllen mit", "SBLGNT, Treg, RP")], "R2": [("χορτασθῆναι ἐκ", "sich satt essen an", "WH, NA28")]},
  {"R1": [("γεμίσαι τὴν κοιλίαν αὐτοῦ ἀπὸ", "sin Buuch fülle mit", "SBLGNT, Treg, RP")], "R2": [("χορτασθῆναι ἐκ", "sich satt ässe a", "WH, NA28")]},
  ["«Den Bauch füllen» ist derber; es kann eine ursprüngliche, später geglättete Wendung sein oder eine spätere Verdeutlichung. χορτασθῆναι steht auch in [[LUK.16.21]].",
   AUTO + " lesen 01, 03, 05, 032 und 𝔓75 (beschädigt) χορτασθῆναι ἐκ (R2; 032 mit ἀπό statt ἐκ); nur 02 hat den Wortlaut des SBLGNT-Texts (R1)."],
  ["«De Buuch fülle» isch derber; s cha ursprünglich sii und spöter glättet worde sii oder umgekehrt.",
   AUTO_G + " läsed 01, 03, 05, 032 und 𝔓75 χορτασθῆναι ἐκ (R2); nur 02 hät de Wortluut vom SBLGNT-Text (R1)."]),
 ("VAR-SBLGNTAPP-LUK-015-021-03:R2", "LUK.15.21", "dein Sohn zu heissen.›", "dein Sohn zu heissen; stell mich wie einen deiner Tagelöhner an!›",
  "din Sohn z heisse.›", "din Sohn z heisse; stell mich wie eine vo dine Taglöhner aa!›", "bedeutsam",
  "Mit dem Zusatz spricht der Sohn die vorbereitete Bitte ([[LUK.15.19]]) ganz aus; ohne ihn kommt der Vater ihm zuvor.", "Mit em Zuesatz seit de Sohn di vorbereitet Bitt ([[LUK.15.19]]) ganz; ohni chunnt em de Vatter zvor.",
  {"R1": [("σου", "(ohne Zusatz)", "Treg, NA28, RP")], "R2": [("σου· ποίησόν με ὡς ἕνα τῶν μισθίων σου", "stell mich wie einen deiner Tagelöhner an", "WH (in Klammern)")]},
  {"R1": [("σου", "(ohni Zuesatz)", "Treg, NA28, RP")], "R2": [("σου· ποίησόν με ὡς ἕνα τῶν μισθίων σου", "stell mich wie eine vo dine Taglöhner aa", "WH (i Klammere)")]},
  ["Der Satz kann aus [[LUK.15.19]] ergänzt sein, um die Rede zu vervollständigen; er kann auch ausgefallen sein, weil er wie der vorangehende Satz mit σου endet.",
   AUTO + " lesen 01, 03 und 05 mit dem Zusatz, 02, 032 und 𝔓75 ohne ihn."],
  ["De Satz cha us [[LUK.15.19]] ergänzt sii; er cha au usgfalle sii, wil er wie de vorig Satz mit σου ufhört.",
   AUTO_G + " läsed 01, 03 und 05 mit em Zuesatz, 02, 032 und 𝔓75 ohni."]),
 ("VAR-SBLGNTAPP-LUK-015-022-01:R2", "LUK.15.22", "Schnell, bringt", "Bringt", "Schnell, holed", "Holed", "gering",
  "Ohne «schnell».", "Ohni «schnell».",
  {"R1": [("Ταχὺ", "schnell", None)], "R2": [("–", "(fehlt)", "RP")]},
  {"R1": [("Ταχὺ", "schnell", None)], "R2": [("–", "(fehlt)", "RP")]},
  ["Das Wort kann als Verdeutlichung ergänzt oder als entbehrlich weggelassen worden sein.",
   AUTO + " lesen 01, 03 und 𝔓75 mit Ταχύ, 02 und 032 ohne. 05 führt die Zuordnung ebenfalls ohne; nach dem erfassten Wortlaut hat 05 aber ταχέως «schnell» (andere Wortform)."],
  ["S Wort cha ergänzt oder wägglaa worde sii.",
   AUTO_G + " läsed 01, 03 und 𝔓75 mit Ταχύ, 02 und 032 ohni; 05 hät nach em erfasste Wortluut ταχέως (anderi Wortform)."]),
 ("VAR-SBLGNTAPP-LUK-016-012-01:R2", "LUK.16.12", "das Eure", "das Unsere", "s Öie", "s Öise", "mittel",
  "ἡμέτερον («das Unsere») statt ὑμέτερον («das Eure»); dann wären Gott und Jesus die Geber.", "ἡμέτερον («s Öise») statt ὑμέτερον («s Öie»).",
  {"R1": [("ὑμέτερον", "das Eure", "Treg, NA28, RP")], "R2": [("ἡμέτερον", "das Unsere", "WH")]},
  {"R1": [("ὑμέτερον", "s Öie", "Treg, NA28, RP")], "R2": [("ἡμέτερον", "s Öise", "WH")]},
  ["ἡμ- und ὑμ- wurden in späterer Zeit gleich ausgesprochen und deshalb leicht verwechselt.",
   AUTO + " hat nur 03 ἡμέτερον; 01, 02, 05, 032 und 𝔓75 lesen ὑμέτερον."],
  ["ἡμ- und ὑμ- sind spöter gliich usgsproche und drum liecht verwächslet worde.",
   AUTO_G + " hät nur 03 ἡμέτερον; 01, 02, 05, 032 und 𝔓75 läsed ὑμέτερον."]),
 ("VAR-SBLGNTAPP-LUK-016-021-01:R2", "LUK.16.21", "an dem, was vom Tisch des Reichen fiel", "an den Krümeln, die vom Tisch des Reichen fielen",
  "a däm, wo vom Tisch vom Riiche abegheit isch", "a de Brösmeli, wo vom Tisch vom Riiche abegheit sind", "gering",
  "Mit τῶν ψιχίων («den Krümeln»).", "Mit τῶν ψιχίων («de Brösmeli»).",
  {"R1": [("ἀπὸ", "(ohne Zusatz)", None)], "R2": [("ἀπὸ τῶν ψιχίων", "von den Krümeln", "Treg, RP")]},
  {"R1": [("ἀπὸ", "(ohni Zuesatz)", None)], "R2": [("ἀπὸ τῶν ψιχίων", "vo de Brösmeli", "Treg, RP")]},
  ["«Krümel» kann aus [[MAT.15.27]] übernommen sein.",
   AUTO + " lesen 01, 03 und 𝔓75 ohne «Krümel», 02, 032 und 05 mit."],
  ["«Brösmeli» cha us [[MAT.15.27]] übernoo sii.",
   AUTO_G + " läsed 01, 03 und 𝔓75 ohni «Brösmeli», 02, 032 und 05 mit."]),
 ("VAR-SBLGNTAPP-LUK-017-003-01:R2", "LUK.17.3", "Wenn dein Bruder sündigt", "Wenn aber dein Bruder gegen dich sündigt",
  "Wänn din Brueder sündiget", "Wänn aber din Brueder gäge dich sündiget", "gering",
  "Mit «gegen dich» wird die Sünde ausdrücklich zur Kränkung des Angesprochenen.", "Mit «gäge dich» gaat s usdrücklich um e Chränkig vo däm, wo aagredt wird.",
  {"R1": [("ἁμάρτῃ", "sündigt", None)], "R2": [("δὲ ἁμάρτῃ εἰς σὲ", "aber gegen dich sündigt", "RP")]},
  {"R1": [("ἁμάρτῃ", "sündiget", None)], "R2": [("δὲ ἁμάρτῃ εἰς σὲ", "aber gäge dich sündiget", "RP")]},
  ["«Gegen dich» kann aus [[LUK.17.4]] oder [[MAT.18.15]] ergänzt sein.",
   AUTO + " lesen 01, 02, 03, 032 und 𝔓75 ohne Zusatz, 05 mit."],
  ["«Gäge dich» cha us [[LUK.17.4]] oder [[MAT.18.15]] ergänzt sii.",
   AUTO_G + " läsed 01, 02, 03, 032 und 𝔓75 ohni Zuesatz, 05 mit."]),
 ("VAR-SBLGNTAPP-LUK-017-009-03:R2", "LUK.17.9", "was ihm aufgetragen war?", "was ihm aufgetragen war? Ich meine nicht.",
  "was me ihm gheisse hät?", "was me ihm gheisse hät? Ich glaube nöd.", "gering",
  "Mit der Antwort οὐ δοκῶ («ich meine nicht»).", "Mit de Antwort οὐ δοκῶ («ich glaube nöd»).",
  {"R1": [("διαταχθέντα", "(ohne Zusatz)", None)], "R2": [("διαταχθέντα οὐ δοκῶ", "Ich meine nicht", "RP")]},
  {"R1": [("διαταχθέντα", "(ohni Zuesatz)", None)], "R2": [("διαταχθέντα οὐ δοκῶ", "Ich glaube nöd", "RP")]},
  ["Die kurze Antwort kann ergänzt sein, um die Frage ausdrücklich zu beantworten.",
   AUTO + " lesen 01, 03 und 𝔓75 ohne Zusatz, 02, 032 und 05 mit."],
  ["Di churz Antwort cha ergänzt sii.",
   AUTO_G + " läsed 01, 03 und 𝔓75 ohni Zuesatz, 02, 032 und 05 mit."]),
 ("VAR-SBLGNTAPP-LUK-017-024-03:R2", "LUK.17.24", "so wird der Menschensohn sein an seinem Tag.", "so wird der Menschensohn sein.",
  "so wird de Mänschesohn sii a sim Tag.", "so wird de Mänschesohn sii.", "gering",
  "Ohne «an seinem Tag» (WH).", "Ohni «a sim Tag» (WH).",
  {"R1": [("ἐν τῇ ἡμέρᾳ αὐτοῦ", "an seinem Tag", "Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH")]},
  {"R1": [("ἐν τῇ ἡμέρᾳ αὐτοῦ", "a sim Tag", "Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH")]},
  ["Die Worte können beim Abschreiben ausgefallen sein (ähnliche Wortenden) oder verdeutlichend hinzugekommen sein; vgl. «die Tage des Menschensohns» in [[LUK.17.22]] und [[LUK.17.26]].",
   AUTO + " lesen 01, 02 und 032 mit den Worten, 03, 05 und 𝔓75 ohne."],
  ["D Wort chönd usgfalle oder dezuechoo sii.",
   AUTO_G + " läsed 01, 02 und 032 mit de Wort, 03, 05 und 𝔓75 ohni."]),
 ("VAR-SBLGNTAPP-LUK-017-033-01:R2", "LUK.17.33", "zu bewahren", "zu retten", "z sichere", "z rette", "gering",
  "σῶσαι («retten») statt περιποιήσασθαι («bewahren, für sich gewinnen»).", "σῶσαι («rette») statt περιποιήσασθαι («sichere»).",
  {"R1": [("περιποιήσασθαι", "bewahren", None)], "R2": [("σῶσαι", "retten", "RP")]},
  {"R1": [("περιποιήσασθαι", "sichere", None)], "R2": [("σῶσαι", "rette", "RP")]},
  ["σῶσαι entspricht dem Wortlaut von [[LUK.9.24]] und kann von dort beeinflusst sein.",
   AUTO + " lesen 03 und 𝔓75 (beschädigt) περιποιήσασθαι, 01, 02 und 032 σῶσαι; 05 liest anders."],
  ["σῶσαι entspricht em Wortluut vo [[LUK.9.24]].",
   AUTO_G + " läsed 03 und 𝔓75 περιποιήσασθαι, 01, 02 und 032 σῶσαι; 05 lisst anders."]),
 ("VAR-SBLGNTAPP-LUK-017-035-04:R2", "LUK.17.35", "die andere aber zurückgelassen.»",
  "die andere aber zurückgelassen. [36] Zwei werden auf dem Feld sein; der eine wird mitgenommen und der andere zurückgelassen.»",
  "di ander aber zrugglaa.»", "di ander aber zrugglaa. [36] Zwei wärded uf em Fäld sii; de eint wird mitgnoo und de ander zrugglaa.»", "bedeutsam",
  "Mit dem Zusatz steht ein eigener Vers 17,36 mit einem dritten Beispiel. Im SBLGNT fehlt der Vers; deshalb hat [[LUK.17.36]] hier keinen Text.",
  "Mit em Zuesatz staat en eigene Vers 17,36 mit eme dritte Biispiil. Im SBLGNT fehlt de Vers; drum hät [[LUK.17.36]] da kein Text.",
  {"R1": [("ἀφεθήσεται", "(ohne Vers 36)", "WH, Treg, NA28, RP")], "R2": [("ἀφεθήσεται. δύο ἐν ἀγρῷ· εἷς παραλημφθήσεται καὶ ὁ ἕτερος ἀφεθήσεται", "Zwei auf dem Feld: der eine wird mitgenommen und der andere zurückgelassen", "Vers 36, TR")]},
  {"R1": [("ἀφεθήσεται", "(ohni Vers 36)", "WH, Treg, NA28, RP")], "R2": [("ἀφεθήσεται. δύο ἐν ἀγρῷ· εἷς παραλημφθήσεται καὶ ὁ ἕτερος ἀφεθήσεται", "Zwei uf em Fäld: de eint wird mitgnoo und de ander zrugglaa", "Vers 36, TR")]},
  ["Der Satz entspricht [[MAT.24.40]] und kann von dort übernommen sein.",
   "In den CNTR-Transkriptionen steht Vers 36 in 05; in 01, 02, 03, 032 und 𝔓75 fehlt er (in der Erstschrift von 01 fehlt nach der Transkription auch Vers 35, er steht dort als Korrektur); für 04 und 𝔓45 ist die Stelle nicht erfasst. Von den gedruckten Ausgaben hat ihn KJTR, nicht aber RP, Stephanus und WH. Die automatische Zuordnung zu 17,35 erfasst ihn nicht, weil er als eigener Vers geführt wird."],
  ["De Satz entspricht [[MAT.24.40]] und cha vo deet übernoo sii.",
   "I de CNTR-Transkriptione staat de Vers 36 in 05; in 01, 02, 03, 032 und 𝔓75 fehlt er. Vo de druckte Usgabe hät en KJTR, nöd aber RP, Stephanus und WH."]),
]

SEG = "Gliederungsvorschlag; die Abgrenzung der Abschnitte ist eine redaktionelle Entscheidung."
UNITS = [
 # (id, Bereich, Art, Titel, Teile, Zusammenfassung, Gliederungshinweis)
 ("TU-LUK-013-001-035", "LUK.13.1-LUK.13.35", "section", "Ruf zur Umkehr, Heilung am Sabbat und Klage über Jerusalem",
  ["TU-LUK-013-001-005", "TU-LUK-013-006-009", "TU-LUK-013-010-017", "TU-LUK-013-018-021", "TU-LUK-013-022-030", "TU-LUK-013-031-035"],
  "Jesus deutet zwei Unglücksfälle als Ruf zur Umkehr und erzählt vom Feigenbaum, für den der Weingärtner noch ein Jahr Zeit erbittet. Am Sabbat heilt er eine seit achtzehn Jahren verkrümmte Frau und weist den Einwand des Synagogenvorstehers zurück. Mit Senfkorn und Sauerteig vergleicht er das Reich Gottes. Auf dem Weg nach Jerusalem mahnt er, durch die enge Tür hineinzukommen, bevor sie verschlossen wird. Einer Warnung vor Herodes antwortet er, er müsse seinen Weg nach Jerusalem gehen, und klagt über die Stadt, die ihre Propheten tötet.", SEG),
 ("TU-LUK-013-001-005", "LUK.13.1-LUK.13.5", "dialogue", "Umkehr oder Untergang", None,
  "Man berichtet Jesus von Galiläern, deren Blut Pilatus mit ihren Opfern vermischt hatte. Jesus fragt, ob sie oder die achtzehn, auf die der Turm in Siloah stürzte, schuldiger waren als andere, und verneint es: Wer nicht umkehrt, wird ebenso umkommen.", None),
 ("TU-LUK-013-006-009", "LUK.13.6-LUK.13.9", "parable", "Der Feigenbaum ohne Frucht", None,
  "Ein Mann findet an seinem Feigenbaum drei Jahre lang keine Frucht und will ihn umhauen lassen. Der Weingärtner bittet um ein weiteres Jahr, um ihn zu pflegen; bringt er dann keine Frucht, soll er umgehauen werden. Wie es ausgeht, erzählt das Gleichnis nicht.", None),
 ("TU-LUK-013-010-017", "LUK.13.10-LUK.13.17", "narrative", "Heilung einer verkrümmten Frau am Sabbat", None,
  "In einer Synagoge heilt Jesus am Sabbat eine Frau, die seit achtzehn Jahren verkrümmt ist; sie richtet sich auf und preist Gott. Der Synagogenvorsteher verweist die Leute auf die sechs Arbeitstage. Jesus hält ihm entgegen, dass jeder am Sabbat sein Vieh losbindet und tränkt; umso mehr musste diese Tochter Abrahams, die der Satan gebunden hatte, gelöst werden. Seine Gegner schämen sich, die Menge freut sich.", None),
 ("TU-LUK-013-018-021", "LUK.13.18-LUK.13.21", "parable", "Senfkorn und Sauerteig", None,
  "Jesus vergleicht das Reich Gottes mit einem Senfkorn, das zu einem Baum wird, in dessen Zweigen die Vögel nisten, und mit Sauerteig, den eine Frau unter eine grosse Menge Mehl mischt, bis alles durchsäuert ist.", None),
 ("TU-LUK-013-022-030", "LUK.13.22-LUK.13.30", "discourse", "Die enge Tür", None,
  "Auf dem Weg nach Jerusalem wird Jesus gefragt, ob nur wenige gerettet werden. Er mahnt, alles daranzusetzen, durch die enge Tür hineinzukommen: Ist sie verschlossen, wird der Hausherr die Draussenstehenden nicht kennen, obwohl sie mit ihm gegessen haben. Menschen aus allen Himmelsrichtungen werden im Reich Gottes zu Tisch liegen; Letzte werden Erste sein und Erste Letzte.", None),
 ("TU-LUK-013-031-035", "LUK.13.31-LUK.13.35", "narrative_with_saying", "Warnung vor Herodes und Klage über Jerusalem", None,
  "Pharisäer warnen Jesus, Herodes wolle ihn töten. Jesus lässt dem «Fuchs» ausrichten, er wirke weiter, bis er am Ziel sei; ein Prophet komme nicht ausserhalb Jerusalems um. Er klagt über Jerusalem, das die Propheten tötet und sich nicht sammeln lassen wollte, und sagt, sie würden ihn nicht mehr sehen, bis sie sprechen: «Gesegnet sei, der kommt im Namen des Herrn!»", None),
 ("TU-LUK-014-001-035", "LUK.14.1-LUK.14.35", "section", "Beim Mahl eines Pharisäers; was Nachfolge kostet",
  ["TU-LUK-014-001-006", "TU-LUK-014-007-014", "TU-LUK-014-015-024", "TU-LUK-014-025-035"],
  "An einem Sabbat ist Jesus bei einem führenden Pharisäer zum Essen. Er heilt einen Wassersüchtigen und fragt, wer seinen Sohn oder seinen Ochsen am Sabbat nicht sofort aus dem Brunnen zöge. Den Gästen rät er, sich nicht auf die Ehrenplätze zu setzen, dem Gastgeber, Arme und Versehrte einzuladen, die nichts zurückgeben können. Im Gleichnis vom grossen Gastmahl entschuldigen sich die Geladenen; an ihrer Stelle lässt der Hausherr Arme und Leute von den Landstrassen holen, damit sein Haus voll wird. Der Menge, die mit ihm zieht, sagt Jesus, was es kostet, sein Jünger zu sein.", SEG),
 ("TU-LUK-014-001-006", "LUK.14.1-LUK.14.6", "narrative", "Heilung eines Wassersüchtigen am Sabbat", None,
  "Bei einem Mahl am Sabbat im Haus eines führenden Pharisäers steht ein Wassersüchtiger vor Jesus. Jesus fragt die Gesetzeslehrer und Pharisäer, ob man am Sabbat heilen darf; sie schweigen. Er heilt den Mann und fragt, wer von ihnen seinen Sohn oder seinen Ochsen am Sabbat nicht sofort aus dem Brunnen zöge. Sie können nichts erwidern.", None),
 ("TU-LUK-014-007-014", "LUK.14.7-LUK.14.14", "discourse", "Von Ehrenplätzen und Gästen", None,
  "Jesus sieht, wie die Eingeladenen sich die Ehrenplätze aussuchen, und rät, sich auf den letzten Platz zu setzen: Wer sich selbst erhöht, wird erniedrigt werden, und wer sich selbst erniedrigt, wird erhöht werden. Dem Gastgeber rät er, nicht Freunde, Verwandte und reiche Nachbarn einzuladen, sondern Arme, Versehrte, Lahme und Blinde; vergolten wird es ihm bei der Auferstehung der Gerechten.", None),
 ("TU-LUK-014-015-024", "LUK.14.15-LUK.14.24", "parable", "Das grosse Gastmahl", None,
  "Ein Tischgenosse preist selig, wer im Reich Gottes essen wird. Jesus erzählt von einem Mann, dessen Geladene sich alle entschuldigen: wegen eines Ackers, wegen Ochsen, wegen einer Heirat. Zornig lässt er Arme, Versehrte, Blinde und Lahme aus der Stadt holen und dann die Leute von den Landstrassen nötigen, damit sein Haus voll wird; keiner der Geladenen soll von seinem Mahl kosten.", None),
 ("TU-LUK-014-025-035", "LUK.14.25-LUK.14.35", "discourse", "Was Nachfolge kostet", None,
  "Zu der Menge, die mit ihm zieht, sagt Jesus: Wer nicht Vater, Mutter, Familie und das eigene Leben hasst und nicht sein Kreuz trägt, kann nicht sein Jünger sein. Wie ein Bauherr oder ein König vorher die Kosten überschlägt, so soll man wissen: Jünger kann nur sein, wer auf allen Besitz verzichtet. Salz, das fade wird, taugt zu nichts mehr.", None),
 ("TU-LUK-015-001-032", "LUK.15.1-LUK.15.32", "section", "Verloren und wiedergefunden",
  ["TU-LUK-015-001-007", "TU-LUK-015-008-010", "TU-LUK-015-011-032"],
  "Weil Jesus Zöllner und Sünder annimmt und mit ihnen isst, murren Pharisäer und Schriftgelehrte. Jesus antwortet mit drei Gleichnissen vom Verlorenen und Wiedergefundenen: vom Schaf, von der Drachme und vom Vater mit zwei Söhnen. Im Himmel ist Freude über einen Sünder, der umkehrt. Der Vater nimmt den heimkehrenden jüngeren Sohn mit einem Fest auf und bittet den älteren, sich mitzufreuen; ob dieser hineingeht, bleibt offen.", SEG),
 ("TU-LUK-015-001-007", "LUK.15.1-LUK.15.7", "parable", "Das verlorene Schaf", None,
  "Zöllner und Sünder kommen zu Jesus, um ihn zu hören; Pharisäer und Schriftgelehrte murren, dass er mit ihnen isst. Jesus fragt, wer nicht die neunundneunzig Schafe zurücklässt, um das verlorene zu suchen, und sich mit Freunden und Nachbarn freut, wenn er es findet. Ebenso wird im Himmel mehr Freude sein über einen Sünder, der umkehrt.", None),
 ("TU-LUK-015-008-010", "LUK.15.8-LUK.15.10", "parable", "Die verlorene Drachme", None,
  "Eine Frau verliert eine von zehn Drachmen, sucht das ganze Haus ab und freut sich mit Freundinnen und Nachbarinnen, als sie sie findet. Ebenso ist Freude vor den Engeln Gottes über einen Sünder, der umkehrt.", None),
 ("TU-LUK-015-011-032", "LUK.15.11-LUK.15.32", "parable", "Der Vater und seine zwei Söhne", None,
  "Der jüngere von zwei Söhnen lässt sich seinen Anteil geben und verschleudert ihn in einem fernen Land. In der Hungersnot hütet er Schweine, geht in sich und kehrt heim, um den Vater zu bitten, ihn als Tagelöhner anzustellen. Der Vater sieht ihn von weitem, läuft ihm entgegen, küsst ihn und lässt ein Fest feiern: Der Sohn war tot und ist lebendig geworden. Der ältere Sohn ist zornig und will nicht hineingehen; der Vater kommt heraus und sagt ihm, alles Seine gehöre ihm, doch man müsse sich über den wiedergefundenen Bruder freuen. Wie der ältere Sohn sich entscheidet, wird nicht erzählt.", None),
 ("TU-LUK-016-001-031", "LUK.16.1-LUK.16.31", "section", "Vom Umgang mit Besitz",
  ["TU-LUK-016-001-013", "TU-LUK-016-014-018", "TU-LUK-016-019-031"],
  "Jesus erzählt den Jüngern vom Verwalter, der vor seiner Absetzung die Schulden der Schuldner seines Herrn herabsetzt und dafür wegen seiner Klugheit gelobt wird, und mahnt, mit dem Mammon treu umzugehen: Niemand kann Gott und dem Mammon dienen. Den geldgierigen Pharisäern hält er vor, dass Gott ihre Herzen kennt, und spricht vom Gesetz, vom Reich Gottes und von der Ehe. Im Gleichnis vom reichen Mann und dem armen Lazarus kehrt der Tod ihre Lage um; der Reiche bittet vergeblich um Linderung und um eine Warnung für seine Brüder.", SEG),
 ("TU-LUK-016-001-013", "LUK.16.1-LUK.16.13", "parable", "Der kluge Verwalter", None,
  "Ein Verwalter wird angezeigt, er verschleudere das Vermögen seines Herrn, und soll abgesetzt werden. Um sich Freunde zu machen, lässt er die Schuldner seines Herrn ihre Schuldscheine herabsetzen. Der Herr lobt ihn, weil er klug gehandelt hat. Jesus folgert: Macht euch mit dem Mammon Freunde; wer im Kleinsten treu ist, ist es auch im Grossen; niemand kann zwei Herren dienen, Gott und dem Mammon.", None),
 ("TU-LUK-016-014-018", "LUK.16.14-LUK.16.18", "discourse", "Gesetz, Reich Gottes und Ehe", None,
  "Die geldgierigen Pharisäer rümpfen die Nase über Jesus. Er sagt, Gott kenne ihre Herzen, und was bei Menschen hoch angesehen sei, sei vor Gott ein Gräuel. Gesetz und Propheten reichen bis Johannes, seither wird das Reich Gottes verkündigt; doch eher vergehen Himmel und Erde, als dass ein Strichlein des Gesetzes wegfällt. Wer seine Frau entlässt und eine andere heiratet, bricht die Ehe.", None),
 ("TU-LUK-016-019-031", "LUK.16.19-LUK.16.31", "parable", "Der reiche Mann und der arme Lazarus", None,
  "Ein Reicher feiert Tag für Tag, vor seinem Tor liegt der arme, kranke Lazarus. Nach dem Tod wird Lazarus in Abrahams Schoss getragen, der Reiche leidet im Totenreich. Abraham lehnt seine Bitte um Linderung ab: Eine grosse Kluft trennt sie. Auch einen Boten zu den fünf Brüdern verweigert er: Sie haben Mose und die Propheten; wer auf diese nicht hört, lässt sich auch nicht überzeugen, wenn jemand von den Toten aufersteht.", None),
 ("TU-LUK-017-001-037", "LUK.17.1-LUK.17.37", "section", "Vergebung, Dank und das Kommen des Reiches",
  ["TU-LUK-017-001-010", "TU-LUK-017-011-019", "TU-LUK-017-020-037"],
  "Jesus warnt die Jünger davor, andere zu Fall zu bringen, und fordert, dem umkehrenden Bruder immer wieder zu vergeben. Den Aposteln, die um mehr Glauben bitten, spricht er vom Glauben wie ein Senfkorn und vom Knecht, der nur seine Pflicht tut. Von zehn geheilten Aussätzigen kehrt nur ein Samaritaner zurück, um Gott zu danken. Den Pharisäern sagt er, das Reich Gottes komme nicht so, dass man es beobachten könne; es sei mitten unter ihnen. Den Jüngern kündigt er den Tag des Menschensohns an, der plötzlich kommt wie in den Tagen Noahs und Lots. [[LUK.17.36]] steht nicht im SBLGNT.", SEG),
 ("TU-LUK-017-001-010", "LUK.17.1-LUK.17.10", "discourse", "Verführung, Vergebung, Glaube und Dienst", None,
  "Verführungen kommen unvermeidlich; doch weh dem, der einen der Kleinen zu Fall bringt. Dem Bruder, der sündigt und umkehrt, soll man vergeben, auch siebenmal am Tag. Auf die Bitte der Apostel um mehr Glauben sagt Jesus, schon ein Glaube wie ein Senfkorn könnte einen Maulbeerbaum ins Meer versetzen. Wie ein Knecht, der seine Arbeit getan hat, sollen die Jünger sagen: Wir haben nur getan, was wir schuldig waren.", None),
 ("TU-LUK-017-011-019", "LUK.17.11-LUK.17.19", "narrative", "Die zehn Aussätzigen", None,
  "Auf dem Weg nach Jerusalem rufen zehn Aussätzige Jesus um Erbarmen an. Er schickt sie zu den Priestern; unterwegs werden sie rein. Nur einer, ein Samaritaner, kehrt um, preist Gott und dankt Jesus. Jesus fragt nach den neun anderen und sagt zu ihm: «Dein Glaube hat dich gerettet.»", None),
 ("TU-LUK-017-020-037", "LUK.17.20-LUK.17.37", "discourse", "Das Kommen des Reiches und der Tag des Menschensohns", None,
  "Auf die Frage der Pharisäer, wann das Reich Gottes komme, sagt Jesus, es komme nicht so, dass man es beobachten könne; es sei mitten unter ihnen. Den Jüngern kündigt er an: Der Tag des Menschensohns wird kommen wie ein Blitz, der den ganzen Himmel erhellt; zuvor muss er viel leiden und verworfen werden. Wie in den Tagen Noahs und Lots wird er die Menschen mitten im Alltag treffen; man soll nicht zurückschauen wie Lots Frau. Von zweien wird einer mitgenommen, der andere zurückgelassen. Auf die Frage «Wo?» antwortet Jesus mit dem Bild von den Geiern beim Leichnam. [[LUK.17.36]] steht nicht im SBLGNT.", None),
]
UNITS_GSW = {
 "TU-LUK-013-001-035": ("Ruef zur Umkehr, Heilig am Sabbat und Klag über Jerusalem", "Jesus deutet zwei Unglück als Ruef zur Umkehr und verzellt vom Fiigebaum, wo de Wiigärtner no es Jahr Ziit für en erbittet. Am Sabbat heilt er e Frau, wo sit achtzäh Jahr chrumm isch, und wiist de Iiwand vom Vorsteher vo de Synagoge zrugg. Mit em Sänfchorn und em Suurteig vergliicht er s Riich vo Gott. Uf em Wäg uf Jerusalem mahnt er, dur di äng Tür ine z choo, bevor si bschlosse wird. Uf e Warnig vor em Herodes antwortet er, er mües sin Wäg uf Jerusalem gaa, und chlagt über d Stadt, wo iri Prophete umbringt."),
 "TU-LUK-013-001-005": ("Umkehr oder Undergang", "Me verzellt Jesus vo Galiläer, wo de Pilatus ires Bluet mit ire Opfer vermischt hät. Jesus fröget, öb die oder di achtzäh, wo de Turm z Siloah uf si gheit isch, schuldiger gsii seiged als anderi, und seit Nei: Wär nöd umchehrt, gaat gliich zgrund."),
 "TU-LUK-013-006-009": ("De Fiigebaum ohni Frucht", "En Maa findt drü Jahr lang kei Frucht a sim Fiigebaum und wott en umhaue. De Wiigärtner bittet um es wiiters Jahr, zum en pflege; bringt er dänn kei Frucht, söll er umghaue wärde. Wie s usegaat, verzellt s Gliichnis nöd."),
 "TU-LUK-013-010-017": ("D Heilig vo ere chrumme Frau am Sabbat", "I ere Synagoge heilt Jesus am Sabbat e Frau, wo sit achtzäh Jahr chrumm isch; si richtet sich uuf und lobt Gott. De Vorsteher vo de Synagoge wiist d Lüüt uf di sächs Wärchtig hii. Jesus hebt em entgäge, dass jede am Sabbat sis Veh abbindt und tränkt; umso meh hät die Tochter vom Abraham, wo de Satan bunde hät, müese glöst wärde. Sini Gägner schämed sich, d Mängi fröit sich."),
 "TU-LUK-013-018-021": ("Sänfchorn und Suurteig", "Jesus vergliicht s Riich vo Gott mit eme Sänfchorn, won en Baum wird, wo d Vögel i sine Äscht nischted, und mit Suurteig, wo e Frau under e grossi Mängi Mehl mischt, bis alles dursüüret isch."),
 "TU-LUK-013-022-030": ("Di äng Tür", "Uf em Wäg uf Jerusalem fröget öpper Jesus, öb nur wenigi grettet wärded. Er mahnt, alles z gää, zum dur di äng Tür ine z choo: Wänn si bschlosse isch, kännt de Huusherr die nöd, wo dusse stönd, au wänn si mit ihm gässe händ. Lüüt us allne Himmelsrichtige wärded im Riich vo Gott am Tisch ligge; Letschti wärded Erschti sii und Erschti Letschti."),
 "TU-LUK-013-031-035": ("Warnig vor em Herodes und Klag über Jerusalem", "Pharisäer warned Jesus, de Herodes well en umbringe. Jesus laat em «Fuchs» usrichte, er wirki wiiter, bis er am Ziil seig; en Prophet chöm nöd usserhalb vo Jerusalem um. Er chlagt über Jerusalem, wo d Prophete umbringt und sich nöd hät wele sammle la, und seit, si wärded en nüme gseh, bis si säged: «Gsägnet seig dä, wo im Name vom Herr chunnt!»"),
 "TU-LUK-014-001-035": ("Bim Ässe bi me Pharisäer; was d Nachfolg choschtet", "Amene Sabbat isch Jesus bi me füerende Pharisäer zum Ässe. Er heilt en Wassersüchtige und fröget, wär sin Sohn oder sin Ochs am Sabbat nöd sofort us em Brunne zieh würd. De Gäscht rätet er, sich nöd uf d Ehreplätz z sitze, em Gaschtgeber, Armi und Versehrti iizlade, wo nüüt chönd zrugggää. Im Gliichnis vom grosse Fäschtässe entschuldiged sich d Iigladne; a irem Platz laat de Huusherr Armi und Lüüt vo de Landstrasse hole, damit sis Huus voll wird. De Mängi, wo mit ihm zieht, seit Jesus, was es choschtet, sin Jünger z sii."),
 "TU-LUK-014-001-006": ("D Heilig vo me Wassersüchtige am Sabbat", "Bi me Ässe am Sabbat im Huus vo me füerende Pharisäer staat en Wassersüchtige vor Jesus. Jesus fröget d Gsetzeslehrer und d Pharisäer, öb me am Sabbat dörf heile; si schwiiged. Er heilt de Maa und fröget, wär vo ine sin Sohn oder sin Ochs am Sabbat nöd sofort us em Brunne zieh würd. Si chönd nüüt erwidere."),
 "TU-LUK-014-007-014": ("Vo Ehreplätz und Gäscht", "Jesus gseht, wie d Iigladne sich d Ehreplätz ussueched, und rätet, sich uf de letscht Platz z sitze: Wär sich sälber erhöcht, wird ernidriget, und wär sich sälber ernidriget, wird erhöcht. Em Gaschtgeber rätet er, nöd Fründ, Verwandti und riichi Nachbere iizlade, sondern Armi, Versehrti, Lahmi und Blindi; vergolte wird s ihm bi de Uferstehig vo de Grächte."),
 "TU-LUK-014-015-024": ("S grosse Fäschtässe", "En Tischgnoss priist selig, wär im Riich vo Gott isst. Jesus verzellt vo me Maa, wo sich alli Iigladne entschuldiged: wäge me Acher, wäge Ochse, wäge ere Hochziit. Toub laat er Armi, Versehrti, Blindi und Lahmi us de Stadt hole und dänn d Lüüt vo de Landstrasse nötige, damit sis Huus voll wird; keine vo de Iigladne söll vo sim Ässe versueche."),
 "TU-LUK-014-025-035": ("Was d Nachfolg choschtet", "Zu de Mängi, wo mit ihm zieht, seit Jesus: Wär nöd Vatter, Mueter, Familie und s eige Läbe hasst und nöd sis Chrüüz treit, cha nöd sin Jünger sii. Wien en Bauherr oder en Chönig vorher d Chöschte überschlaat, so söll me wüsse: Jünger cha nur sii, wär uf allen Bsitz verzichtet. Salz, wo fad wird, tauget zu nüüt meh."),
 "TU-LUK-015-001-032": ("Verlore und wider gfunde", "Wil Jesus Zöllner und Sünder ufnimmt und mit ine isst, murred d Pharisäer und d Schriftglehrte. Jesus antwortet mit drü Gliichnis vom Verlorne und wider Gfundne: vom Schaf, vo de Drachme und vom Vatter mit zwei Söhn. Im Himmel isch Fröid über en Sünder, wo umchehrt. De Vatter nimmt de jüngeri Sohn, wo heichunnt, mit eme Fäscht uuf und bittet de elter, sich mitzfröie; öb dä ine gaat, bliibt offe."),
 "TU-LUK-015-001-007": ("S verlore Schaf", "Zöllner und Sünder chömed zu Jesus, zum en lose; Pharisäer und Schriftglehrti murred, dass er mit ine isst. Jesus fröget, wär nöd di nüünenüünzg Schaf zrugglaat, zum s verlore sueche, und sich mit Fründ und Nachbere fröit, wänn er s findt. Gliich wird im Himmel meh Fröid sii über en Sünder, wo umchehrt."),
 "TU-LUK-015-008-010": ("D verlore Drachme", "E Frau verlüürt eini vo zäh Drachme, suecht s ganz Huus ab und fröit sich mit Fründinne und Nachberinne, wo si si findt. Gliich isch Fröid vor de Ängel vo Gott über en Sünder, wo umchehrt."),
 "TU-LUK-015-011-032": ("De Vatter und sini zwei Söhn", "De jüngeri vo zwei Söhn laat sich sin Aateil gää und verschläuderet en imene Land wiit wäg. I de Hungersnot hüetet er Söi, chunnt zue sich und gaat hei, zum de Vatter bitte, en als Taglöhner aazstelle. De Vatter gseht en vo wiitem, rännt em entgäge, küsst en und laat es Fäscht fiire: De Sohn isch tot gsii und isch wider läbig worde. De elter Sohn isch toub und wott nöd ine gaa; de Vatter chunnt use und seit em, alles vo ihm ghöri ihm, aber me mües sich über de Brüeder fröie, wo wider gfunde isch. Wie sich de elter Sohn entscheidet, wird nöd verzellt."),
 "TU-LUK-016-001-031": ("Vom Umgang mit Bsitz", "Jesus verzellt de Jünger vom Verwalter, wo vor sinere Absetzig d Schulde vo de Schuldner vo sim Herr abesetzt und drum wäge sinere Gschiidi globt wird, und mahnt, mit em Mammon tröi umzgaa: Niemer cha Gott und em Mammon diene. De gäldgiirige Pharisäer hebt er vor, dass Gott iri Herze kännt, und redt vom Gsetz, vom Riich vo Gott und vo de Ehe. Im Gliichnis vom riiche Maa und em arme Lazarus chehrt de Tod iri Lag um; de Riich bittet vergäbe um Linderig und um e Warnig für sini Brüeder."),
 "TU-LUK-016-001-013": ("De gschiid Verwalter", "En Verwalter wird aazeigt, er verschläuderi s Vermöge vo sim Herr, und söll abgsetzt wärde. Zum sich Fründ z mache, laat er d Schuldner vo sim Herr iri Schuldschii abesetze. De Herr lobt en, wil er gschiid ghandlet hät. Jesus folgeret: Mached öi mit em Mammon Fründ; wär im Chliinschte tröi isch, isch es au im Grosse; niemer cha zwei Herre diene, Gott und em Mammon."),
 "TU-LUK-016-014-018": ("Gsetz, Riich vo Gott und Ehe", "D gäldgiirige Pharisäer rümpfed d Nase über Jesus. Er seit, Gott känni iri Herze, und was bi de Mänsche höch aagseh seig, seig vor Gott en Gruus. S Gsetz und d Prophete gälted bis zum Johannes, sit dänn wird s Riich vo Gott verchündet; aber eher vergönd Himmel und Erde, als dass es Strichli vom Gsetz wägfallt. Wär sini Frau furtschickt und en anderi hüratet, bricht d Ehe."),
 "TU-LUK-016-019-031": ("De riich Maa und de arm Lazarus", "En Riiche fiiret Tag für Tag, vor sim Tor liit de arm, chrank Lazarus. Nach em Tod wird de Lazarus i de Schoss vom Abraham treit, de Riich liidet im Totereich. De Abraham lehnt sini Bitt um Linderig ab: E grossi Kluft trännt si. Au en Bott zu de föif Brüeder verweigeret er: Si händ de Mose und d Prophete; wär uf die nöd lost, laat sich au nöd überzüüge, wänn öpper vo de Tote ufstaat."),
 "TU-LUK-017-001-037": ("Vergäbig, Dank und s Choo vom Riich", "Jesus warnt d Jünger dervor, anderi z Fall z bringe, und verlangt, em Brüeder, wo umchehrt, immer wider z vergää. De Apostel, wo um meh Glaube bitted, redt er vom Glaube wien es Sänfchorn und vom Chnächt, wo nur sini Pflicht tuet. Vo zäh gheilte Ussätzige chunnt nur en Samaritaner zrugg, zu Gott danke. De Pharisäer seit er, s Riich vo Gott chöm nöd eso, dass me s chönn beobachte; es seig zmitzt under ine. De Jünger seit er de Tag vom Mänschesohn aa, wo plötzlich chunnt wie i de Täg vom Noah und vom Lot. [[LUK.17.36]] staat nöd im SBLGNT."),
 "TU-LUK-017-001-010": ("Verfüerig, Vergäbig, Glaube und Dienscht", "Verfüerige chömed unvermeidlich; aber weh däm, wo eine vo de Chliine z Fall bringt. Em Brüeder, wo sündiget und umchehrt, söll me vergää, au sibemal am Tag. Uf d Bitt vo de Apostel um meh Glaube seit Jesus, scho en Glaube wien es Sänfchorn chönnt en Muulbeeribaum is Meer versetze. Wien en Chnächt, wo sini Arbet gmacht hät, söled d Jünger säge: Mir händ nur gmacht, was mir schuldig gsii sind."),
 "TU-LUK-017-011-019": ("Di zäh Ussätzige", "Uf em Wäg uf Jerusalem rüefed zäh Ussätzigi Jesus um Erbarme aa. Er schickt si zu de Prieschter; underwägs wärded si rein. Nur eine, en Samaritaner, chehrt um, lobt Gott und dankt Jesus. Jesus fröget nach de nüün andere und seit zuen em: «Din Glaube hät dich grettet.»"),
 "TU-LUK-017-020-037": ("S Choo vom Riich und de Tag vom Mänschesohn", "Uf d Frag vo de Pharisäer, wänn s Riich vo Gott chöm, seit Jesus, es chöm nöd eso, dass me s chönn beobachte; es seig zmitzt under ine. De Jünger seit er aa: De Tag vom Mänschesohn chunnt wien en Blitz, wo de ganz Himmel erhällt; vorher mues er vil liide und verworfe wärde. Wie i de Täg vom Noah und vom Lot trifft er d Mänsche zmitzt im Alltag; me söll nöd zruggluege wie d Frau vom Lot. Vo zweine wird eine mitgnoo, de ander zrugglaa. Uf d Frag «Wo?» antwortet Jesus mit em Bild vo de Geier bim Liichnam. [[LUK.17.36]] staat nöd im SBLGNT."),
}

NOTES_DE = [
 "KI-Entwurf ohne fachliche Prüfung.",
 ("KI-Gegenlesung durch eine getrennte KI-Instanz (Claude) am 2026-10-26: Vers für Vers gegen den SBLGNT (Bedeutung, Zeitform, Satzart, Verneinung), Wortzuordnung in Stichproben, Sprache, Zusammenfassungen und Handschriftenangaben gegen data/witness-readings und data/witness-texts; Korrekturen im revision_log. Grenzen: keine fachliche und keine muttersprachliche Prüfung; die Handschriften selbst sind nicht eingesehen."),
 ("Die Zuordnung von Handschriften zu Lesarten beruht auf maschineller Kollation (METHOD-AUTO-COLLATION-V1, "
  "data/witness-readings/WREAD-CNTR-LUK-013-001-035 bis WREAD-CNTR-LUK-017-001-037) bzw. auf den CNTR-Transkriptionen "
  "(Sekundärtranskription, nicht am Faksimile geprüft), nicht auf eigener Prüfung der Handschriften."),
 ("[[LUK.17.36]] steht nicht im SBLGNT und hat deshalb hier keinen Text. Der Zusatz («Zwei werden auf dem Feld sein; der eine "
  "wird mitgenommen und der andere zurückgelassen», vgl. [[MAT.24.40]]) steht nach dem SBLGNT-Apparat im TR; unter den "
  "CNTR-Transkriptionen hat ihn 05. Er ist als Alternative bei [[LUK.17.35]] aufgeführt."),
 ("In [[LUK.15.16]] folgt der Token-Text des SBLGNT Treg und RP gegen WH und NA28; in [[LUK.13.35]] (ἥξει ὅτε) folgt er "
  "Treg und NA28 gegen WH und RP. Die anderen Wortlaute stehen als Alternativen."),
 ("Die lukanische Erzählformel («Und es geschah») ist am Abschnittsbeginn beibehalten, das historische Präsens überall. μετανοέω ist durchgehend mit "
  "«umkehren» wiedergegeben, δοῦλος mit «Knecht», βασιλεία τοῦ θεοῦ mit «Reich Gottes», μακάριος mit «selig». ὅτι vor "
  "direkter Rede ist nicht eigens übersetzt. In Gleichnissen stehen die Reden der Figuren in ‹ ›, Reden in diesen Reden in „ “."),
]
NOTES_GSW = [
 "KI-Entwurf ohni fachlichi Prüefig.",
 ("KI-Gegeläsig dur e getrennti KI-Instanz (Claude) am 2026-10-26: Vers für Vers gäge de SBLGNT, Wortzueornig i Stichprobe, Sprach, Zämefassige und Handschrifte-Aagabe; Korrekture im revision_log. Kei fachlichi und kei muettersprachlichi Prüefig."),
 ("D Mundart isch nonig vo ere muettersprachliche Person prüeft. Nöi übersetzt am 2026-11-21 us em Griechische nach "
  "de Regle i docs/ZUERITUEUETSCH.md (Gallmann, SRF-Merkblatt); di früener Fassig staat im revision_log."),
 ("Mundart nach docs/ZUERITUEUETSCH.md: Schriibig nöch am Hochtüütsche (nu ä, ö, ü; ei und Dehnigs-h wie im Hochtüütsche); "
  "Näme mit Artikel; Perfekt statt Präteritum; «wo» als Relativwort; kein Genitiv; «öis», «öi»; Künftigs meischtens im "
  "Präsens; Passiv nu, wo s de Urtext bruucht (göttlichs Passiv)."),
 ("D Zueornig vo Handschrifte zu Läsarte beruet uf maschineller Kollation (METHOD-AUTO-COLLATION-V1) oder uf de "
  "CNTR-Transkriptione, nöd uf eigener Prüefig vo de Handschrifte."),
 ("[[LUK.17.36]] staat nöd im SBLGNT und hät drum da kein Text; de Vers staat als Alternative bi [[LUK.17.35]]."),
 ("Mundart hät keis Präteritum: Gschichte staat im Perfekt, s historisch Präsens bliibt Präsens. μετανοέω isch durgehend "
  "«umchehre», δοῦλος «Chnächt», βασιλεία τοῦ θεοῦ «Riich vo Gott»."),
]


def run():
    import json
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
    from _lib import localize  # noqa: E402
    n = 0
    def flach(o):  # alle Zeichenketten einzeln (str() eines Tupels brächte Python-Apostrophe in die Prüfung)
        if isinstance(o, str):
            return [o]
        if isinstance(o, dict):
            o = list(o.values())
        return [x for e in (o or []) for x in flach(e)]
    pruefe_mundart(list(GSW.values()) + flach(list(UNITS_GSW.values())) + flach([d[1:2] + d[4:] for d in DEC_GSW])
                   + flach(NOTES_GSW) + flach([a[4:6] + a[8:9] + a[10:11] + a[12:] for a in ALTS]),
                   pathlib.Path(__file__).name)
    if not (D / "works" / "WORK-LUK.json").exists():
        raise SystemExit("WORK-LUK fehlt")
    for uid, rng, kind, title, parts, summary, seg in UNITS:
        rec = {"id": uid, "type": "text_unit", "status": "draft", "tags": TAGS, "work": "WORK-LUK", "range": rng, "kind": kind,
               "title": title, **({"parts": parts} if parts else {}), "segmentation_note_de": seg,
               "knowledge": {"asserted_at": DATE, "supersedes": None}, "summary_de": summary, "summary_authorship_de": AUTH}
        rec = {k: v for k, v in rec.items() if v is not None}
        n += write(D / "text-units" / f"{uid}.json", rec)
        gt, gs = UNITS_GSW[uid]
        n += localize(uid, rec, {"title": gt, "summary_de": gs}, "gsw-u-sd-chzh", "GSW-ZH", "CTX-CH-ZH-GSW-2026",
                      "KI-Entwurf (Claude) vom 2026-10-26; aus dem Hochdeutschen in Züritüütsch gefasst, am 2026-11-21 an docs/ZUERITUEUETSCH.md und den neu übersetzten Text angepasst; Mundart noch nicht muttersprachlich geprüft.", DATE)
    variants = {}
    for p in (D / "variants" / "sblgntapp-luk").glob("*.json"):
        v = json.loads(p.read_text(encoding="utf-8"))
        variants[v["id"]] = v
    for c, last in CHAPTERS:
        ts_id, toks = load_tokens(D / "tokens" / f"SBLGNT-LUK-{c:03d}.json")
        refs_c = [f"LUK.{c}.{v}" for v in range(1, last + 1) if f"LUK.{c}.{v}" in toks]  # 17,36 fehlt im SBLGNT
        expected = [f"LUK.{c}.{v}" for v in range(1, last + 1) if f"LUK.{c}.{v}" not in MISSING]
        if refs_c != expected:
            raise SystemExit(f"LUK {c}: unerwartete Verse ohne Tokens: {sorted(set(expected) ^ set(refs_c))}")
        follows = sorted(f"{vid}:R1" for vid, v in variants.items() if v["reference"] in refs_c)
        for lang, markup, decs, code in (("de", DE, DEC_DE, "DE"), ("gsw", GSW, DEC_GSW, "GSW-ZH")):
            texts, aligns = {}, []
            for r in refs_c:
                words = {pos: t["word"] for pos, t in toks[r].items()}
                text, al = alignment_entries(r, markup[r], words, lambda p, r=r: toks[r][p]["id"])
                texts[r], aligns = text, aligns + al
            tid = f"TRANS-LUK-{c:03d}-001-{last:03d}-{code}-WORKING"
            dec = [{"reference": r, "target": tg, "kind": kd, "grc": grc, **({"more_literal": ml} if ml else {}),
                    **({"other_options": oo} if oo else {}), **({"note": nt} if nt else {})}
                   for r, tg, kd, grc, ml, oo, nt in decs if r in refs_c]
            for d in dec:
                if d["target"] not in texts[d["reference"]]:
                    raise SystemExit(f"{tid}: Entscheidung {d['target']!r} nicht im Text {d['reference']}")
            alts = []
            for a in ALTS:
                vid, ref, f_de, t_de, f_g, t_g, eff, n_de, n_g, w_de, w_g, o_de, o_g = a
                if ref not in refs_c:
                    continue
                if vid.split(":")[0] not in variants:
                    raise SystemExit(f"{tid}: Variante {vid} nicht im Apparat")
                rids = {r["reading_id"] for r in variants[vid.split(":")[0]]["readings"]}
                if vid.split(":")[1] not in rids or not set(w_de) <= rids or not set(w_g) <= rids:
                    raise SystemExit(f"{tid}: Lesart in {vid} nicht im Apparat")
                f_, t_, nt, ws, og = (f_de, t_de, n_de, w_de, o_de) if lang == "de" else (f_g, t_g, n_g, w_g, o_g)
                if f_ not in texts[ref]:
                    raise SystemExit(f"{tid}: Alternative {f_!r} nicht im Text {ref}")
                alts.append({"reading": vid, "reference": ref, "from_text": f_, "to_text": t_, "effect": eff, "note": nt,
                             "readings": {k: [{"grc": g, "text": x, **({"note": h} if h else {})} for g, x, h in v] for k, v in ws.items()},
                             "origin": og})
            rec = {"id": tid, "type": "translation", "status": "draft", "tags": TAGS, "reference": f"LUK.{c}.1-LUK.{c}.{last}",
                   "language": "de-CH" if lang == "de" else "gsw-u-sd-chzh", "translation_kind": "literal_original_working"}
            if lang == "gsw":
                rec.update({"language_label_de": "Züritüütsch", "language_name_de": "Zürichdeutsch", "target_context": "CTX-CH-ZH-GSW-2026",
                            "orthography_de": "Nach docs/ZUERITUEUETSCH.md (Stand 2026-11-21): Schreibung nahe am Hochdeutschen nach dem SRF-Merkblatt (nur ä, ö, ü als Sonderzeichen; ei und Dehnungs-h wie im Hochdeutschen; lange Vokale doppelt, wo das Hochdeutsche keine Hilfe gibt: Liecht, Riich, Huus); Wortformen nach Gallmann, Zürichdeutsches Wörterbuch.",
                            "register_de": "Nah am griechischen Wortlaut, aber so, wie man es heute in Zürich erzählt: Mundart-Satzbau, Perfekt statt Präteritum, «wo» als Relativpartikel, kein Genitiv, Namen mit Artikel, Mundartwörter statt Hochdeutsch mit Mundart-Endung, Zukunft meist im Präsens, Aktiv statt Passiv ausser beim göttlichen Passiv. Jede Abweichung vom Wörtlichen ist in decisions markiert.",
                            "control_translation": f"TRANS-LUK-{c:03d}-001-{last:03d}-DE-WORKING",
                            "review_de": "Mundart noch nicht geprüft. Vorgesehen: Prüfung durch Andi Neck (Muttersprachler), mit Datum einzutragen."})
            rec.update({"method_de": ("Wörtlich orientierte Arbeitsübersetzung aus dem SBLGNT: Satzbau und Wortwahl des Griechischen möglichst sichtbar, verständliches, zeitgemässes Deutsch; lukanische Erzählformeln und historisches Präsens beibehalten. Schweizer Rechtschreibung. Eigene Formulierung; nicht aus einer veröffentlichten deutschen Bibel übernommen; nicht an Paralleltexte anderer Evangelien angeglichen."
                                       if lang == "de" else "Direkt aus dem SBLGNT übersetzt, mit Wortzuordnung zu den Token; die hochdeutsche Arbeitsübersetzung dient nur als Kontrolle. Nicht aus einer veröffentlichten Mundart-Bibel übernommen."),
                        "based_on_edition": "ED-SBLGNT", "based_on_tokens": ts_id, "follows_readings": follows,
                        "text_by_reference": texts, "authorship_de": AUTH if lang == "de" else AUTH_GSW,
                        "translation_notes": NOTES_DE if lang == "de" else NOTES_GSW,
                        "knowledge": {"asserted_at": DATE, "supersedes": None}, "decisions": dec,
                        "decisions_note_de": "Übersetzungsentscheidungen: wörtlich (literal), sprachlich angepasst (adapted), Deutungsentscheidung (interpretive) oder der vertrauten Wiedergabe folgend (traditional). " + (AUTH if lang == "de" else AUTH_GSW)})
            if alts:
                rec["alternatives"] = alts
                rec["alternatives_note_de"] = "Wiedergabe abweichender Lesarten, soweit sie die Übersetzung verändern. " + (AUTH if lang == "de" else AUTH_GSW)
                rec["alternatives_origin_note"] = ("Mögliche Erklärungen, wie die Unterschiede entstanden sein könnten. Sie stehen nebeneinander; keine ist als richtig entschieden."
                                                   if lang == "de" else "Möglichi Erchlärige, wie d Underschiid entstande sii chönnted. Si stönd näbenand; keini isch als richtig entschide.")
            n += write(D / "translations" / f"{tid}.json", rec)
            aid = f"ALIGN-LUK-{c:03d}-001-{last:03d}-{code}-001"
            n += write(D / "alignments" / f"{aid}.json", {
                "id": aid, "type": "alignment", "status": "draft", "tags": TAGS, "reference": f"LUK.{c}.1-LUK.{c}.{last}",
                "source_language": "grc", "target_language": rec["language"], "source_basis": "ED-SBLGNT", "source_tokens_set": ts_id,
                "target_translation": tid, "coverage": "complete",
                "coverage_de": f"Jedes der {sum(len(toks[r]) for r in refs_c)} SBLGNT-Tokens ist genau einer Zuordnung zugewiesen.",
                "target_convention_de": "« … » trennt nicht zusammenhängende Teile des Wortlauts. Text und Zuordnung sind aus derselben Auszeichnung erzeugt (scripts/authoring/lukas_text_13_17.py).",
                "authorship_de": AUTH if lang == "de" else AUTH_GSW, "knowledge": {"asserted_at": DATE, "supersedes": None},
                "alignments": aligns})
    print(f"PASS: Lukas 13–17 – Texteinheiten, Übersetzungen de/gsw, Wortzuordnung; {n} Dateien geschrieben")


if __name__ == "__main__":
    sys.exit("Stillgelegt am 2027-01-02: Der Text steht in scripts/authoring/texte_daten/LUK/, geschrieben wird mit buch_text.py LUK (docs/UEBERSETZEN.md, «Frühe Bücher überführen»)")
