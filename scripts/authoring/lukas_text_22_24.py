#!/usr/bin/env python3
"""Autorenwerkzeug: Lukas 22–24 (Passamahl, Passion, Begräbnis, Auferweckung, Emmaus, Abschied) – Texteinheiten,
Arbeitsübersetzungen (Hochdeutsch, Züritüütsch) aus dem SBLGNT, Übersetzungsentscheidungen, Lesarten-Alternativen und
vollständige Wortzuordnung.

Aufruf: python3 scripts/authoring/lukas_text_22_24.py

Die Übersetzung steht als Auszeichnung je Vers (siehe scripts/authoring/_lib.py); Text und Wortzuordnung entstehen
daraus und stimmen deshalb überein. Idempotent; bei Änderungen kommt die frühere Fassung ins revision_log.
WORK-LUK besteht bereits (scripts/authoring/vaterunser.py) und wird hier nur referenziert, nicht geschrieben.

Besonderheiten:
- [[LUK.23.17]] fehlt im SBLGNT (keine Tokens); der Vers erhält keinen Text. Der Zusatz steht als Alternative bei
  [[LUK.23.16]].
- Der SBLGNT setzt [[LUK.22.19]]–[[LUK.22.20]] (ab τὸ ὑπὲρ ὑμῶν), [[LUK.24.40]] sowie Teile von [[LUK.24.51]] und
  [[LUK.24.52]] in eckige Klammern [ ]. Die Tokens werden vollständig übersetzt; die Klammern stehen nicht im
  Übersetzungstext, weil die Auszeichnung eckige Klammern für die Wortzuordnung braucht. decisions und
  translation_notes weisen die Stellen aus. Dasselbe gilt für [[LUK.22.43]]–[[LUK.22.44]], die der SBLGNT ohne
  Klammern druckt, WH aber in Doppelklammern ⟦ ⟧. Die Apparateinträge zu diesen Stellen hat der Import nicht
  ausgewertet (reports/sblgntapp-LUK-nicht-zugeordnet.json); Handschriftenangaben dazu stammen aus den
  CNTR-Transkriptionen.
- Die Erzählformel ἐγένετο («es geschah») steht in Kapitel 24 nur innerhalb von Abschnitten und ist dort nach der
  gemeinsamen Regel für ganz Lukas nicht eigens wiedergegeben (~n mit Hinweis; siehe decisions).

KI-Entwurf (Claude) vom 2026-10-26 auf Wunsch von Andi Neck; keine fachliche Prüfung erfolgt. Die Mundart ist noch
nicht muttersprachlich geprüft. Handschriftenangaben stammen aus der maschinellen Zuordnung (METHOD-AUTO-COLLATION-V1,
data/witness-readings/WREAD-CNTR-LUK-022…024) bzw. aus den CNTR-Transkriptionen (Sekundärtranskription), nicht aus
eigener Prüfung der Handschriften.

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
CHAPTERS = ((22, 71), (23, 56), (24, 53))

DE = {
 # ------------------------------------------------------------ Kapitel 22
 "LUK.22.1": "[Das Fest]{3,4} [der Ungesäuerten Brote]{5,6} [aber]{2}, [das]{7} [Passa]{9} [genannt wird]{8}, [rückte näher]{1}.",
 "LUK.22.2": "Und{1} [die Hohepriester]{3,4} und{5} [die Schriftgelehrten]{6,7} [suchten]{2}, [wie]{8,9} [sie]{10} [ihn]{11} [beseitigen könnten]{10}; [denn]{13} [sie fürchteten]{12} [das Volk]{14,15}.",
 "LUK.22.3": "[Da]{2} [fuhr]{1} [der Satan]{3} [in]{4} [Judas]{5}, [genannt]{6,7} [Iskariot]{8}, [der]{9} [zur]{10,11} [Zahl]{12} [der Zwölf]{13,14} [gehörte]{9}.",
 "LUK.22.4": "Und{1} [er ging hin]{2} und [besprach sich]{3} [mit den]{4} [Hohepriestern]{5} und{6} [Hauptleuten]{7}, [wie]{8,9} [er]{11} [ihn]{12} [ihnen]{10} [ausliefern könnte]{11}.",
 "LUK.22.5": "Und{1} [sie freuten sich]{2} und{3} [kamen überein]{4}, [ihm]{5} [Silber]{6} [zu geben]{7}.",
 "LUK.22.6": "Und{1} [er willigte ein]{2} und{3} [suchte]{4} [eine günstige Gelegenheit]{5}, [ihn]{8} [ihnen]{11} [abseits]{9} [der Menge]{10} [auszuliefern]{6,7}.",
 "LUK.22.7": "[Es kam]{1} [aber]{2} [der Tag]{3,4} [der Ungesäuerten Brote]{5,6}, [an dem]{7} [das Passalamm]{10,11} [geschlachtet werden musste]{8,9}.",
 "LUK.22.8": "Und{1} [er sandte]{2} [Petrus]{3} und{4} [Johannes]{5} [und sagte]{6}: «[Geht]{7} und [bereitet]{8} [uns]{9} [das Passamahl]{10,11} [vor]{8}, [damit]{12} [wir es essen können]{13}.»",
 "LUK.22.9": "[Sie]{1} [aber]{2} [sagten]{3} [zu ihm]{4}: «[Wo]{5} [willst du]{6}, [dass wir es vorbereiten]{7}?»",
 "LUK.22.10": "[Er]{1} [aber]{2} [sagte]{3} [zu ihnen]{4}: «[Seht]{5}, [wenn]{6} [ihr]{7} [in]{8} [die Stadt]{9,10} [hineinkommt]{6}, [wird]{11} [euch]{12} [ein Mann]{13} [begegnen]{11}, [der]{16} [einen Wasserkrug]{14,15} [trägt]{16}. [Folgt]{17} [ihm]{18} [in]{19} [das Haus]{20,21}, [in das]{22,23} [er hineingeht]{24},",
 "LUK.22.11": "und{1} [sagt]{2} [dem]{3} [Herrn]{4} [des Hauses]{5,6}: ‹[Der Lehrer]{9,10} [sagt]{7} [dir]{8}: [Wo]{11} [ist]{12} [der Gastraum]{13,14}, [in dem]{15} [ich]{22} [mit]{18} [meinen]{19,21} [Jüngern]{20} [das Passamahl]{16,17} [essen kann]{22}?›",
 "LUK.22.12": "[Und er]{1} [wird]{3} [euch]{2} [einen grossen]{5} [Obersaal]{4} [zeigen]{3}, [mit Polstern ausgelegt]{6}; [dort]{7} [bereitet es vor]{8}.»",
 "LUK.22.13": "[Da]{2} [gingen sie hin]{1} und [fanden es]{3}, [wie]{4} [er]{5} [ihnen]{6} [gesagt hatte]{5}, und{7} [bereiteten]{8} [das Passamahl]{9,10} [vor]{8}.",
 "LUK.22.14": "Und{1} [als]{2} [die Stunde]{4,5} [gekommen war]{3}, [legte er sich zu Tisch]{6}, und{7} [die Apostel]{8,9} [mit]{10} [ihm]{11}.",
 "LUK.22.15": "Und{1} [er sagte]{2} [zu]{3} [ihnen]{4}: «[Ich habe mich sehr danach gesehnt]{5,6}, [dieses]{7} [Passamahl]{8,9} [mit]{11} [euch]{12} [zu essen]{10}, [bevor]{13,14} [ich]{15} [leide]{16}.",
 "LUK.22.16": "[Denn]{2} [ich sage]{1} [euch]{3}: [Ich werde]{7} [es]{8} [gewiss nicht]{5,6} [essen]{7}, [bis]{9,10} es [im]{12,13} [Reich]{14} [Gottes]{15,16} [erfüllt wird]{11}.» ~4(ὅτι leitet die direkte Rede ein)",
 "LUK.22.17": "Und{1} [er nahm]{2} [einen Becher]{3}, [sprach das Dankgebet]{4} und [sagte]{5}: «[Nehmt]{6} [diesen]{7} und{8} [teilt ihn]{9} [unter]{10} [euch]{11}!",
 "LUK.22.18": "[Denn]{2} [ich sage]{1} [euch]{3}: [Ich werde]{6} [von nun an]{7-9} [gewiss nicht]{4,5} [vom]{10,11} [Gewächs]{12} [des Weinstocks]{13,14} [trinken]{6}, [bis]{15,16} [das Reich]{17,18} [Gottes]{19,20} [kommt]{21}.»",
 "LUK.22.19": "Und{1} [er nahm]{2} [Brot]{3}, [sprach das Dankgebet]{4}, [brach es]{5} und{6} [gab es]{7} [ihnen]{8} [und sagte]{9}: «[Das]{10} [ist]{11} [mein]{14} [Leib]{12,13}, [der]{15} [für]{16} [euch]{17} [gegeben wird]{18}. [Das]{19} [tut]{20} [zur]{21,22} [Erinnerung]{24} [an mich]{23}!»",
 "LUK.22.20": "Und{1} [ebenso]{4} nahm er [nach]{5} [dem Mahl]{6,7} [den Becher]{2,3} [und sagte]{8}: «[Dieser]{9} [Becher]{10,11} ist [der neue]{12,13} [Bund]{14} [in]{15} [meinem]{16,18} [Blut]{17}, [das]{19} [für]{20} [euch]{21} [vergossen wird]{22}.",
 "LUK.22.21": "[Doch]{1} [seht]{2}, [die Hand]{3,4} [dessen]{5}, der [mich]{7} [ausliefert]{6}, ist [mit]{8} [mir]{9} [auf]{10} [dem Tisch]{11,12}.",
 "LUK.22.22": "[Denn]{1} [der Menschensohn]{2,3,5,6} [geht]{10} [zwar]{4} [dahin]{10}, [wie]{7} [es]{8} [bestimmt ist]{9}; [doch]{11} [weh]{12} [jenem]{15} [Menschen]{13,14}, [durch]{16} [den]{17} [er ausgeliefert wird]{18}!»",
 "LUK.22.23": "Und{1} [sie]{2} [fingen an]{3}, [untereinander]{5,6} [zu fragen]{4}, [wer]{7,8} [von]{11} [ihnen]{12} es [wohl]{9} [sei]{10}, [der]{13} [das]{14} [tun werde]{15,16}.",
 "LUK.22.24": "[Es entstand]{1} [aber]{2} [auch]{3} [ein Streit]{4} [unter]{5} [ihnen]{6}, [wer]{7,8} [von ihnen]{9} [als der Grösste]{11,12} [gelte]{10}.",
 "LUK.22.25": "[Er]{1} [aber]{2} [sagte]{3} [zu ihnen]{4}: «[Die Könige]{5,6} [der Völker]{7,8} [herrschen]{9} [über sie]{10}, und{11} [die]{12} [über sie]{14} [Macht haben]{13}, [lassen sich]{16} [Wohltäter]{15} [nennen]{16}.",
 "LUK.22.26": "[Bei euch]{1} [aber]{2} [nicht]{3} [so]{4}! [Sondern]{5} [der Grösste]{6,7} [unter]{8} [euch]{9} [soll]{10} [wie]{11} [der Jüngste]{12,13} [werden]{10}, und{14} [wer führt]{15,16}, [wie]{17} [einer, der]{18} [dient]{19}.",
 "LUK.22.27": "[Denn]{2} [wer]{1} ist [grösser]{3}: [wer]{4} [zu Tisch liegt]{5} [oder]{6} [wer]{7} [bedient]{8}? [Ist es nicht]{9} [der]{10}, [der zu Tisch liegt]{11}? [Ich]{12} [aber]{13} [bin]{17} [mitten]{14,15} [unter euch]{16} [wie]{18} [einer, der]{19} [dient]{20}.",
 "LUK.22.28": "[Ihr]{1} [aber]{2} [seid]{3} es, [die]{4} [mit]{6} [mir]{7} [ausgeharrt haben]{5} [in]{8} [meinen]{9,11} [Prüfungen]{10}.",
 "LUK.22.29": "[Und ich]{1} [übertrage]{2} [euch]{3} [die Königsherrschaft]{10}, [wie]{4} [mein]{7,9} [Vater]{8} sie [mir]{6} [übertragen hat]{5},",
 "LUK.22.30": "[damit]{1} [ihr]{2} [an]{5} [meinem]{6,8} [Tisch]{7} [esst]{2} und{3} [trinkt]{4} [in]{9} [meinem]{10,12} [Reich]{11}, und{13} [ihr werdet]{14} [auf]{15} [Thronen]{16} [sitzen]{14} und [die zwölf]{17,18} [Stämme]{19} [Israels]{21,22} [richten]{20}.",
 "LUK.22.31": "[Simon]{1}, [Simon]{2}, [sieh]{3}, [der Satan]{4,5} [hat]{6} [euch]{7} [für sich gefordert]{6}, [um]{8} euch [zu sieben]{9} [wie]{10} [den Weizen]{11,12}.",
 "LUK.22.32": "[Ich]{1} [aber]{2} [habe]{3} [für]{4} [dich]{5} [gebetet]{3}, [dass]{6} [dein]{9,11} [Glaube]{10} [nicht]{7} [aufhört]{8}. Und{12} [du]{13}, [wenn du]{15} [einst]{14} [umgekehrt bist]{15}, [stärke]{16} [deine]{17,19} [Brüder]{18}!»",
 "LUK.22.33": "[Er]{1} [aber]{2} [sagte]{3} [zu ihm]{4}: «[Herr]{5}, [ich bin]{9} [bereit]{8}, [mit]{6} [dir]{7} [sowohl]{10} [ins]{11} [Gefängnis]{12} [als auch]{13} [in]{14} [den Tod]{15} [zu gehen]{16}.»",
 "LUK.22.34": "[Er]{1} [aber]{2} [sagte]{3}: «[Ich sage]{4} [dir]{5}, [Petrus]{6}: [Der Hahn]{10} [wird]{8} [heute]{9} [nicht]{7} [krähen]{8}, [bis]{11} [du]{14} [dreimal]{12} [geleugnet hast]{14}, [mich]{13} [zu kennen]{15}.»",
 "LUK.22.35": "Und{1} [er sagte]{2} [zu ihnen]{3}: «[Als]{4} [ich]{5} [euch]{6} [ohne]{7} [Geldbeutel]{8} und{9} [Tasche]{10} und{11} [Sandalen]{12} [ausgesandt habe]{5}, [habt ihr]{15} [da etwa]{13} [an etwas]{14} [Mangel gehabt]{15}?» [Sie]{16} [aber]{17} [sagten]{18}: «[An nichts]{19}.»",
 "LUK.22.36": "[Da]{2} [sagte er]{1} [zu ihnen]{3}: «[Aber]{4} [jetzt]{5}: [Wer]{6} [einen Geldbeutel]{8} [hat]{7}, [soll ihn mitnehmen]{9}, [ebenso]{10} [auch]{11} [eine Tasche]{12}; und{13} [wer]{14} [keines]{15} [hat]{16}, [soll]{17} [seinen]{18,20} [Mantel]{19} [verkaufen]{17} und{21} [ein Schwert]{23} [kaufen]{22}.",
 "LUK.22.37": "[Denn]{2} [ich sage]{1} [euch]{3}: [Dies]{5}, [was]{6} [geschrieben steht]{7}, [muss]{8} sich [an]{10} [mir]{11} [erfüllen]{9}, [nämlich]{12}: ‹[Und]{13} [er wurde]{16} [zu]{14} [den Gesetzlosen]{15} [gerechnet]{16}.› [Denn]{17,18} [was]{19} [über]{20} [mich]{21} gesagt ist, [geht in Erfüllung]{22,23}.» ~4(ὅτι leitet die direkte Rede ein)",
 "LUK.22.38": "[Sie]{1} [aber]{2} [sagten]{3}: «[Herr]{4}, [sieh]{5}, [hier]{7} sind [zwei]{8} [Schwerter]{6}.» [Er]{9} [aber]{10} [sagte]{11} [zu ihnen]{12}: «[Es ist]{14} [genug]{13}.»",
 "LUK.22.39": "Und{1} [er ging hinaus]{2} und [begab sich]{3}, [wie er es gewohnt war]{4-6}, [zum]{7,8} [Ölberg]{9-11}; [es folgten]{12} [ihm]{14} [aber]{13} [auch]{15} [die Jünger]{16,17}.",
 "LUK.22.40": "[Als er]{1} [aber]{2} [an]{3} [den Ort]{4,5} [kam]{1}, [sagte er]{6} [zu ihnen]{7}: «[Betet]{8}, [dass ihr]{10} [nicht]{9} [in]{11} [Versuchung]{12} [kommt]{10}!»",
 "LUK.22.41": "Und{1} [er]{2} [entfernte sich]{3} [von]{4} [ihnen]{5} [etwa]{6} [einen Steinwurf]{7,8} weit und{9} [kniete nieder]{10-12} und [betete]{13}:",
 "LUK.22.42": "«[Vater]{2}, [wenn]{3} [du willst]{4}, [nimm]{5} [diesen]{6} [Becher]{7,8} [von]{9} [mir]{10} [weg]{5}! [Doch]{11} [nicht]{12} [mein]{13,15} [Wille]{14}, [sondern]{16} [deiner]{17,18} [soll geschehen]{19}!» ~1(λέγων leitet die direkte Rede ein)",
 "LUK.22.43": "[Da]{2} [erschien]{1} [ihm]{3} [ein Engel]{4} [vom]{5} [Himmel]{6} [und stärkte]{7} [ihn]{8}.",
 "LUK.22.44": "Und{1} [er geriet]{2} [in]{3} [Todesangst]{4} und [betete]{6} [noch inständiger]{5}; und{7} [sein]{9,11} [Schweiss]{10} [wurde]{8} [wie]{12} [Blutstropfen]{13,14}, die [auf]{16} [die Erde]{17,18} [fielen]{15}.",
 "LUK.22.45": "Und{1} [er stand]{2} [vom]{3,4} [Gebet]{5} [auf]{2}, [kam]{6} [zu]{7} [den Jüngern]{8,9} und [fand]{10} [sie]{12} [vor]{13} [Kummer]{14,15} [eingeschlafen]{11}.",
 "LUK.22.46": "Und{1} [er sagte]{2} [zu ihnen]{3}: «[Warum]{4} [schlaft ihr]{5}? [Steht auf]{6} und [betet]{7}, [damit]{8} [ihr]{10} [nicht]{9} [in]{11} [Versuchung]{12} [kommt]{10}!»",
 "LUK.22.47": "[Noch]{1} [während er]{2} [redete]{3}, [siehe]{4}, da kam [eine Menge]{5}; und{6} [einer]{10} [der Zwölf]{11,12}, [der]{7} [Judas]{9} [hiess]{8}, [ging]{13} [ihnen]{14} [voran]{13}. Und{15} [er näherte sich]{16} [Jesus]{17,18}, [um]{19} [ihn]{20} [zu küssen]{19}.",
 "LUK.22.48": "[Jesus]{1} [aber]{2} [sagte]{3} [zu ihm]{4}: «[Judas]{5}, [mit einem Kuss]{6} [lieferst du]{11} [den Menschensohn]{7-10} [aus]{11}?»",
 "LUK.22.49": "[Als]{1} [aber]{2} [seine Begleiter]{3-5} [sahen]{1}, [was]{6} [kommen würde]{7}, [sagten sie]{8}: «[Herr]{9}, [sollen wir]{11} [mit]{12} [dem Schwert]{13} [zuschlagen]{11}?» ~10(εἰ leitet die direkte Frage ein)",
 "LUK.22.50": "Und{1} [einer]{3,4} [von]{5} [ihnen]{6} [schlug]{2} [den Knecht]{9,10} [des Hohepriesters]{7,8} und{11} [hieb]{12} [ihm]{15} [das rechte]{16,17} [Ohr]{13,14} [ab]{12}.",
 "LUK.22.51": "[Jesus]{3,4} [aber]{2} [ergriff das Wort]{1} und [sagte]{5}: «[Lasst ab]{6}! [Nicht weiter]{7,8}!» Und{9} [er berührte]{10} [das]{11} [Ohr]{12} und [heilte]{13} [ihn]{14}.",
 "LUK.22.52": "[Jesus]{3} [aber]{2} [sagte]{1} [zu]{4} [den Hohepriestern]{9} und{10} [Hauptleuten]{11} [des Tempels]{12,13} und{14} [Ältesten]{15}, [die]{5} [gegen]{7} [ihn]{8} [gekommen waren]{6}: «[Wie]{16} [gegen]{17} [einen Räuber]{18} [seid ihr ausgezogen]{19} [mit]{20} [Schwertern]{21} und{22} [Knüppeln]{23}?",
 "LUK.22.53": "[Als]{3} [ich]{4} [täglich]{1,2} [bei]{5} [euch]{6} [im]{7,8} [Tempel]{9} [war]{3}, [habt ihr]{11} [die Hände]{12,13} [nicht]{10} [nach]{14} [mir]{15} [ausgestreckt]{11}. [Aber]{16} [das]{17} [ist]{18} [eure]{19} [Stunde]{20,21} und{22} [die Macht]{23,24} [der Finsternis]{25,26}.»",
 "LUK.22.54": "[Da]{2} [nahmen sie]{1} [ihn]{3} [fest]{1}, [führten ihn ab]{4} und{5} [brachten ihn]{6} [in]{7} [das Haus]{8,9} [des Hohepriesters]{10,11}. [Petrus]{12,14} [aber]{13} [folgte]{15} [von ferne]{16}.",
 "LUK.22.55": "[Als sie]{1} [aber]{2} [mitten]{4,5} [im Hof]{6,7} [ein Feuer]{3} [angezündet]{1} und{8} [sich zusammengesetzt hatten]{9}, [sass]{10} [Petrus]{11,12} [mitten]{13} [unter ihnen]{14}.",
 "LUK.22.56": "[Eine]{5} [Magd]{4} [aber]{2} [sah]{1} [ihn]{3} [am]{7,8} [Feuer]{9} [sitzen]{6}, und{10} [sie blickte]{11} [ihn]{12} [genau an]{11} und [sagte]{13}: «[Auch]{14} [der]{15} [war]{18} [mit]{16} [ihm]{17}!»",
 "LUK.22.57": "[Er]{1} [aber]{2} [leugnete]{3} [und sagte]{4}: «[Ich kenne]{6} [ihn]{7} [nicht]{5}, [Frau]{8}!»",
 "LUK.22.58": "Und{1} [nach]{2} [kurzer Zeit]{3} [sah]{5} [ihn]{6} [ein anderer]{4} und [sagte]{7}: «[Auch]{8} [du]{9} [bist]{12} [einer von]{10} [ihnen]{11}!» [Petrus]{13,15} [aber]{14} [sagte]{16}: «[Mensch]{17}, [ich bin es]{19} [nicht]{18}!»",
 "LUK.22.59": "Und{1} [als]{2} [etwa]{3} [eine]{5} [Stunde]{4} [vergangen war]{2}, [beteuerte]{8} [ein anderer]{6,7} [und sagte]{9}: «[Wirklich]{10,11}, [auch]{12} [der]{13} [war]{16} [mit]{14} [ihm]{15}; [er ist]{20} [ja]{18} [auch]{17} [ein Galiläer]{19}!»",
 "LUK.22.60": "[Petrus]{3,4} [aber]{2} [sagte]{1}: «[Mensch]{5}, [ich weiss]{7} [nicht]{6}, [was]{8} [du sagst]{9}!» Und{10} [sofort]{11}, [noch]{12} [während er]{14} [redete]{13}, [krähte]{15} [ein Hahn]{16}.",
 "LUK.22.61": "Und{1} [der Herr]{3,4} [wandte sich um]{2} und [blickte]{5} [Petrus]{6,7} [an]{5}. Und{8} [Petrus]{10,11} [erinnerte sich]{9} [an das]{12} [Wort]{13} [des Herrn]{14,15}, [wie]{16} [er]{17} [zu ihm]{18} [gesagt hatte]{17}: «[Bevor]{20} [der Hahn]{21} [heute]{23} [kräht]{22}, [wirst du]{24} [mich]{25} [dreimal]{26} [verleugnen]{24}.» ~19(ὅτι leitet die direkte Rede ein)",
 "LUK.22.62": "Und{1} [er ging]{2} [hinaus]{3} und [weinte]{4} [bitterlich]{5}.",
 "LUK.22.63": "Und{1} [die Männer]{2,3}, [die]{4} [ihn]{6} [bewachten]{5}, [verspotteten]{7} [ihn]{8} und [schlugen ihn]{9};",
 "LUK.22.64": "und{1} [sie verbanden]{2} [ihm]{3} [die Augen]{2} und [fragten]{4}: «[Weissage]{6}! [Wer]{7} [ist es]{8}, [der]{9} [dich]{11} [geschlagen hat]{10}?» ~5(λέγοντες leitet die direkte Rede ein)",
 "LUK.22.65": "Und{1} [noch vieles]{3} [andere]{2} [sagten sie]{5} [lästernd]{4} [gegen]{6} [ihn]{7}.",
 "LUK.22.66": "Und{1} [als]{2} [es]{3} [Tag]{4} [wurde]{3}, [versammelte sich]{5} [der Ältestenrat]{6,7} [des Volkes]{8,9}, [sowohl]{11} [Hohepriester]{10} [als auch]{12} [Schriftgelehrte]{13}, und{14} [sie führten]{15} [ihn]{16} [vor]{17} [ihren]{18,20} [Hohen Rat]{19}",
 "LUK.22.67": "[und sagten]{1}: «[Wenn]{2} [du]{3} [der Christus]{5,6} [bist]{4}, [sag es]{7} [uns]{8}!» Er [aber]{10} [sagte]{9} [zu ihnen]{11}: «[Wenn]{12} [ich es]{14} [euch]{13} [sage]{14}, [werdet ihr]{17} [es gewiss nicht]{15,16} [glauben]{17};",
 "LUK.22.68": "[wenn]{1} [ich]{3} [aber]{2} [frage]{3}, [werdet ihr]{6} [gewiss nicht]{4,5} [antworten]{6}.",
 "LUK.22.69": "[Von nun an]{1-3} [aber]{4} [wird]{5} [der Menschensohn]{6-9} [zur]{11} [Rechten]{12} [der Macht]{13,14} [Gottes]{15,16} [sitzen]{10}.»",
 "LUK.22.70": "[Da]{2} [sagten]{1} [alle]{3}: «[Du]{4} [bist]{6} [also]{5} [der Sohn]{7,8} [Gottes]{9,10}?» [Er]{11} [aber]{12} [sagte]{15} [zu]{13} [ihnen]{14}: «[Ihr]{16} [sagt]{17}, [dass]{18} [ich]{19} [es bin]{20}.»",
 "LUK.22.71": "[Sie]{1} [aber]{2} [sagten]{3}: «[Wozu]{4} [brauchen wir]{6,8} [noch]{5} [ein Zeugnis]{7}? [Wir haben es]{11} [ja]{10} [selbst]{9} [aus]{12} [seinem]{13,15} [Mund]{14} [gehört]{11}.»",
 # ------------------------------------------------------------ Kapitel 23 (23,17 fehlt im SBLGNT)
 "LUK.23.1": "Und{1} [die ganze]{3,4} [Versammlung]{5,6} [stand auf]{2}, und [sie führten]{7} [ihn]{8} [vor]{9} [Pilatus]{10,11}.",
 "LUK.23.2": "[Sie fingen]{1} [aber]{2} [an]{1}, [ihn]{4} [anzuklagen]{3}, [und sagten]{5}: «[Diesen]{6} [haben wir]{7} [dabei ertappt]{7}, [wie er]{8} [unser]{9,11} [Volk]{10} [aufwiegelt]{8} und{12} [verbietet]{13}, [dem Kaiser]{15} [Steuern]{14} [zu zahlen]{16}, und{17} [sagt]{18}, [er]{19} [sei]{22} [Christus]{20}, [ein König]{21}.»",
 "LUK.23.3": "[Pilatus]{1,3} [aber]{2} [fragte]{4} [ihn]{5} [und sagte]{6}: «[Bist]{8} [du]{7} [der König]{9,10} [der Juden]{11,12}?» [Er]{13} [aber]{14} [antwortete]{15} [ihm]{16} [und sagte]{17}: «[Du]{18} [sagst es]{19}.»",
 "LUK.23.4": "[Pilatus]{1,3} [aber]{2} [sagte]{4} [zu]{5} [den Hohepriestern]{6,7} und{8} [den Menschenmengen]{9,10}: «[Ich finde]{12} [keine]{11} [Schuld]{13} [an]{14} [diesem]{15,17} [Menschen]{16}.»",
 "LUK.23.5": "[Sie]{1} [aber]{2} [bestanden darauf]{3} [und sagten]{4}: «[Er wiegelt]{6} [das Volk]{7,8} [auf]{6}; [er lehrt]{9} [in]{10} [ganz]{11} [Judäa]{12,13}, und{14} das [von]{16} [Galiläa]{17,18} [an]{15} [bis]{19} [hierher]{20}!» ~5(ὅτι leitet die direkte Rede ein)",
 "LUK.23.6": "[Als]{3} [Pilatus]{1} [aber]{2} [das hörte]{3}, [fragte er]{4}, [ob]{5} [der Mann]{6,7} [ein Galiläer]{8} [sei]{9}.",
 "LUK.23.7": "Und{1} [als er erfuhr]{2}, [dass]{3} [er]{8} [aus]{4} [dem Herrschaftsgebiet]{5,6} [des Herodes]{7} [war]{8}, [schickte er]{9} [ihn]{10} [zu]{11} [Herodes]{12}, [der]{13} [in]{18} [diesen]{19} [Tagen]{20,21} [ebenfalls]{14,15} [in]{16} [Jerusalem]{17} [war]{13}.",
 "LUK.23.8": "[Als]{4} [Herodes]{1,3} [aber]{2} [Jesus]{5,6} [sah]{4}, [freute er sich]{7} [sehr]{8}; [denn]{10} [er wollte]{9,14} [ihn]{16} [schon]{11} [seit langer]{12} [Zeit]{13} [sehen]{15}, [weil]{17,18} er [von]{20} [ihm]{21} [gehört hatte]{19}, und{22} [er hoffte]{23}, [ein]{24} [Zeichen]{25} [zu sehen]{26}, das [von]{27} [ihm]{28} [vollbracht würde]{29}.",
 "LUK.23.9": "[Er befragte]{1} [ihn]{3} [aber]{2} [ausführlich]{4-6}; [er]{7} [jedoch]{8} [antwortete]{10} [ihm]{11} [nichts]{9}.",
 "LUK.23.10": "[Die Hohepriester]{3,4} und{5} [die Schriftgelehrten]{6,7} [aber]{2} [standen]{1} [dabei]{1} und [klagten]{9} [ihn]{10} [heftig]{8} [an]{9}.",
 "LUK.23.11": "[Da]{2} [behandelte]{1} [ihn]{3} [auch]{4} [Herodes]{5,6} [mit]{7} [seinen]{8,10} [Soldaten]{9} [verächtlich]{1} und{11} [verspottete ihn]{12}; [er legte]{13} ihm [ein prächtiges]{15} [Gewand]{14} [um]{13} und [schickte]{16} [ihn]{17} [zu]{18} [Pilatus]{19} [zurück]{16}.",
 "LUK.23.12": "[An]{10} [eben]{11} [diesem]{12} [Tag]{13} [aber]{2} [wurden]{1} [Herodes]{4,6} [und]{5,7} [Pilatus]{8,9} [miteinander]{14,15} [Freunde]{3}; [denn]{17} [zuvor]{16} [hatten sie]{20} [gegeneinander]{21,22} [in]{18} [Feindschaft]{19} [gestanden]{20}.",
 "LUK.23.13": "[Pilatus]{1} [aber]{2} [rief]{3} [die Hohepriester]{4,5} und{6} [die führenden Männer]{7,8} und{9} [das Volk]{10,11} [zusammen]{3}",
 "LUK.23.14": "[und sagte]{1} [zu]{2} [ihnen]{3}: «[Ihr habt]{4} [mir]{5} [diesen]{6,8} [Menschen]{7} [gebracht]{4} [als einen]{9}, der [das Volk]{11,12} [aufwiegelt]{10}; und{13} [seht]{14}, [ich]{15} [habe]{18} ihn [vor]{16} [euch]{17} [verhört]{18} und [an]{21} [diesem]{22,24} [Menschen]{23} [keine]{19} [Schuld]{25} [gefunden]{20} [in dem]{26}, was [ihr]{27} [ihm]{28,29} [vorwerft]{27}.",
 "LUK.23.15": "[Und]{1} [auch]{2} [Herodes]{3} [nicht]{2}; [denn]{5} [er hat]{4} [ihn]{6} [zu]{7} [uns]{8} [zurückgeschickt]{4}. Und{9} [seht]{10}, [nichts]{11} [Todeswürdiges]{12,13} [ist]{14} [von ihm]{16} [getan worden]{15}.",
 "LUK.23.16": "[Ich werde]{4} [ihn]{3} [also]{2} [züchtigen lassen]{1} und [freilassen]{4}.»",
 "LUK.23.18": "[Da]{2} [schrien sie]{1} [alle miteinander]{3} [auf]{1}: «[Weg]{5} [mit dem]{6}! [Gib]{7} [uns]{9} [dafür]{8} [den Barabbas]{10,11} [frei]{7}!» ~4(λέγοντες leitet die direkte Rede ein)",
 "LUK.23.19": "[Der]{1} [war]{2} [wegen]{3} [eines]{5} [Aufruhrs]{4}, der [in]{7} [der Stadt]{8,9} [stattgefunden hatte]{6}, und{10} [wegen Mordes]{11} [ins]{13,14} [Gefängnis]{15} [geworfen worden]{12}.",
 "LUK.23.20": "[Pilatus]{3,4} [aber]{2} [rief]{5} ihnen [wieder]{1} [zu]{5}, [weil er]{6} [Jesus]{8,9} [freilassen]{7} [wollte]{6}.",
 "LUK.23.21": "[Sie]{1} [aber]{2} [schrien]{3}: «[Kreuzige]{5}, [kreuzige]{6} [ihn]{7}!» ~4(λέγοντες leitet die direkte Rede ein)",
 "LUK.23.22": "[Er]{1} [aber]{2} [sagte]{4} [zum dritten Mal]{3} [zu]{5} [ihnen]{6}: «[Was]{7} [hat]{10} [der]{11} [denn]{8} [Böses]{9} [getan]{10}? [Ich habe]{15} [an]{16} [ihm]{17} [keine]{12} [todeswürdige]{14} [Schuld]{13} [gefunden]{15}. [Ich werde]{21} [ihn]{20} [also]{19} [züchtigen lassen]{18} und [freilassen]{21}.»",
 "LUK.23.23": "[Sie]{1} [aber]{2} [setzten ihm zu]{3} [mit lautem]{5} [Geschrei]{4} [und forderten]{6}, [dass er]{7} [gekreuzigt werde]{8}; und{9} [ihr]{11,13} [Geschrei]{12} [setzte sich durch]{10}.",
 "LUK.23.24": "Und{1} [Pilatus]{2} [entschied]{3}, [ihrer]{5,7} [Forderung]{6} [stattzugeben]{4}.",
 "LUK.23.25": "[So]{2} [liess er]{1} [den]{3} [frei]{1}, der [wegen]{4} [Aufruhr]{5} und{6} [Mord]{7} [ins]{9} [Gefängnis]{10} [geworfen worden war]{8}, [den]{11} [sie verlangt hatten]{12}; [Jesus]{13,15} [aber]{14} [lieferte er]{16} [ihrem]{17,19} [Willen]{18} [aus]{16}.",
 "LUK.23.26": "Und{1} [als]{2} [sie]{3} [ihn]{4} [abführten]{3}, [ergriffen sie]{5} [einen]{7} [Simon]{6} [aus Kyrene]{8}, der [vom]{10} [Feld]{11} [kam]{9}, und [legten]{12} [ihm]{13} [das Kreuz]{14,15} [auf]{12}, um es [hinter]{17} [Jesus]{18,19} [herzutragen]{16}.",
 "LUK.23.27": "[Es folgte]{1} [ihm]{3} [aber]{2} [eine grosse]{4} [Menge]{5} [Volk]{6,7} und{8} [Frauen]{9}, [die]{10} [sich an die Brust schlugen]{11} und{12} [um ihn]{14} [klagten]{13}.",
 "LUK.23.28": "[Jesus]{5,6} [aber]{2} [wandte sich]{1} [zu]{3} [ihnen]{4} [um]{1} und [sagte]{7}: «[Töchter]{8} [Jerusalems]{9}, [weint]{11} [nicht]{10} [über]{12} [mich]{13}! [Weint]{17} [vielmehr]{14} [über]{15} [euch selbst]{16} und{18} [über]{19} [eure]{20,22} [Kinder]{21}!",
 "LUK.23.29": "[Denn]{1} [seht]{2}, [es kommen]{3} [Tage]{4}, [an]{5} [denen]{6} [man sagen wird]{7}: ‹[Selig]{8} [die Unfruchtbaren]{9,10} und{11} [die Mutterleiber]{12,13}, [die]{14} [nicht]{15} [geboren haben]{16}, und{17} [die Brüste]{18}, [die]{19} [nicht]{20} [gestillt haben]{21}!›",
 "LUK.23.30": "[Dann]{1} [werden sie anfangen]{2}, [zu den Bergen]{4,5} [zu sagen]{3}: ‹[Fallt]{6} [auf]{7} [uns]{8}!›, und{9} [zu den Hügeln]{10,11}: ‹[Bedeckt]{12} [uns]{13}!›",
 "LUK.23.31": "[Denn]{1} [wenn]{2} [sie]{8} [das]{7} [am]{3,4} [grünen]{5} [Holz]{6} [tun]{8}, [was]{12} [wird]{13} dann [am]{9,10} [dürren]{11} [geschehen]{13}?»",
 "LUK.23.32": "[Es wurden]{1} [aber]{2} [auch]{3} [zwei]{6} [andere]{4}, [Verbrecher]{5}, [mit]{7} [ihm]{8} [abgeführt]{1}, um [hingerichtet zu werden]{9}.",
 "LUK.23.33": "Und{1} [als]{2} [sie]{3} [an]{4} [den Ort]{5,6} [kamen]{3}, [der]{7} «[Schädel]{9}» [genannt wird]{8}, [kreuzigten sie]{11} [ihn]{12} [dort]{10} und{13} [die Verbrecher]{14,15}, [den einen]{16,17} [zur]{18} [Rechten]{19}, [den anderen]{20,21} [zur]{22} [Linken]{23}.",
 "LUK.23.34": "[Jesus]{1,3} [aber]{2} [sagte]{4}: «[Vater]{5}, [vergib]{6} [ihnen]{7}, [denn]{9} [sie wissen]{10} [nicht]{8}, [was]{11} [sie tun]{12}!» [Sie verteilten]{13} [aber]{14} [seine]{15,17} [Kleider]{16} und [warfen]{18} [Lose]{19}.",
 "LUK.23.35": "Und{1} [das Volk]{3,4} [stand da]{2} und [schaute zu]{5}. [Es spotteten]{6} [aber]{7} [auch]{8} [die führenden Männer]{9,10} [und sagten]{11}: «[Andere]{12} [hat er gerettet]{13}; [er soll]{14} [sich selbst]{15} [retten]{14}, [wenn]{16} [dieser]{17} [der Christus]{19,20} [Gottes]{21,22} [ist]{18}, [der Erwählte]{23,24}!»",
 "LUK.23.36": "[Auch]{4} [die Soldaten]{5,6} [aber]{2} [verspotteten]{1} [ihn]{3}; [sie traten heran]{7}, [hielten]{9} [ihm]{10} [Essig]{8} [hin]{9}",
 "LUK.23.37": "und{1} [sagten]{2}: «[Wenn]{3} [du]{4} [der König]{6,7} [der Juden]{8,9} [bist]{5}, [rette]{10} [dich selbst]{11}!»",
 "LUK.23.38": "[Über]{5} [ihm]{6} [war]{1} [aber]{2} [auch]{3} [eine Aufschrift]{4}: «[Das]{11} ist [der König]{7,8} [der Juden]{9,10}.»",
 "LUK.23.39": "[Einer]{1} [der]{3} [Verbrecher]{5} [aber]{2}, die [dort hingen]{4}, [lästerte]{6} [ihn]{7} [und sagte]{8}: «[Bist]{11} [du]{10} [nicht]{9} [der Christus]{12,13}? [Rette]{14} [dich selbst]{15} und{16} [uns]{17}!»",
 "LUK.23.40": "[Der andere]{3,4} [aber]{2} [antwortete]{1}, [wies]{5} [ihn]{6} [zurecht]{5} und [sagte]{7}: «[Fürchtest]{9} [du]{10} [nicht einmal]{8} [Gott]{11,12}, [wo]{13} [du]{18} doch [unter]{14} [demselben]{15,16} [Urteil]{17} [stehst]{18}?",
 "LUK.23.41": "Und{1} bei [uns]{2} geschieht es [zwar]{3} [zu Recht]{4}, [denn]{6} [wir empfangen]{9}, [was]{7} [unsere Taten]{8} [verdienen]{5}; [dieser]{10} [aber]{11} [hat]{14} [nichts]{12} [Unrechtes]{13} [getan]{14}.»",
 "LUK.23.42": "Und{1} [er sagte]{2}: «[Jesus]{3}, [denk]{4} [an mich]{5}, [wenn]{6} [du]{7} [mit]{8} [deiner]{9,11} [Königsherrschaft]{10} [kommst]{7}!»",
 "LUK.23.43": "Und{1} [er sagte]{2} [zu ihm]{3}: «[Amen]{4}, [ich sage]{6} [dir]{5}: [Heute]{7} [wirst du]{10} [mit]{8} [mir]{9} [im]{11,12} [Paradies]{13} [sein]{10}.»",
 "LUK.23.44": "Und{1} [es war]{2} [schon]{3} [etwa]{4} [die sechste]{6} [Stunde]{5}, und{7} [eine Finsternis]{8} [kam]{9} [über]{10} [das ganze]{11,12} [Land]{13} [bis]{14} [zur neunten]{16} [Stunde]{15},",
 "LUK.23.45": "weil [die Sonne]{1,2} [ihren Schein verlor]{3}. [Der Vorhang]{6,7} [des Tempels]{8,9} [aber]{5} [riss]{4} [mitten entzwei]{10}.",
 "LUK.23.46": "Und{1} [Jesus]{5,6} [rief]{2} [mit lauter]{4} [Stimme]{3} und [sagte]{7}: «[Vater]{8}, [in]{9} [deine]{11} [Hände]{10} [übergebe ich]{12} [meinen]{13,15} [Geist]{14}!» [Als er]{18} [das]{16} [aber]{17} [gesagt hatte]{18}, [verschied er]{19}.",
 "LUK.23.47": "[Als]{1} [der Hauptmann]{3,4} [aber]{2} [sah]{1}, [was]{5} [geschehen war]{6}, [pries er]{7} [Gott]{8,9} [und sagte]{10}: «[Dieser]{14} [Mensch]{12,13} [war]{16} [wirklich]{11} [gerecht]{15}!»",
 "LUK.23.48": "Und{1} [alle]{2} [Menschenmengen]{5}, [die]{3} [zu]{6} [diesem]{7,9} [Schauspiel]{8} [zusammengekommen waren]{4}, [sahen]{10}, [was]{11} [geschehen war]{12}, [schlugen sich]{13} [an die Brust]{14,15} und [kehrten zurück]{16}.",
 "LUK.23.49": "[Alle]{3} [aber]{2}, [die]{4} [ihn]{6} [kannten]{5}, [standen]{1} [von ferne]{7}, [auch]{8} [Frauen]{9}, [die]{10} [ihm]{12} [von]{13} [Galiläa]{14,15} her [gefolgt waren]{11}, [und sahen]{16} [das]{17}.",
 "LUK.23.50": "Und{1} [siehe]{2}, da war [ein Mann]{3} [mit Namen]{4} [Josef]{5}, der [Ratsmitglied]{6} [war]{7}, [ein]{8} [guter]{9} und{10} [gerechter]{11} [Mann]{8} –",
 "LUK.23.51": "[der]{1} [hatte]{3} [ihrem]{5,10} [Beschluss]{6} und{7} [Vorgehen]{8,9} [nicht]{2} [zugestimmt]{4} –, [aus]{11} [Arimatäa]{12}, [einer Stadt]{13} [in Judäa]{14,15}, [der]{16} auf [das Reich]{18,19} [Gottes]{20,21} [wartete]{17}.",
 "LUK.23.52": "[Dieser]{1} [ging]{2} [zu]{3} [Pilatus]{4} und [bat um]{5} [den Leib]{6,7} [Jesu]{8,9}.",
 "LUK.23.53": "Und{1} [er nahm ihn ab]{2}, [wickelte]{3} [ihn]{4} [in ein Leinentuch]{5} und{6} [legte]{7} [ihn]{8} [in]{9} [ein in den Felsen gehauenes]{11} [Grab]{10}, [in dem]{12} [noch]{16} [niemand]{13,15} [gelegen hatte]{14,17}.",
 "LUK.23.54": "Und{1} [es war]{3} [Rüsttag]{2,4}, und{5} [der Sabbat]{6} [brach an]{7}.",
 "LUK.23.55": "[Die Frauen]{3,4} [aber]{2}, [die]{5} [mit ihm]{11} [aus]{8} [Galiläa]{9,10} [gekommen waren]{6,7}, [folgten nach]{1} und [sahen]{12} [das Grab]{13,14} und{15} [wie]{16} [sein]{18,20} [Leib]{19} [hineingelegt wurde]{17}.",
 "LUK.23.56": "[Dann]{2} [kehrten sie zurück]{1} und [bereiteten]{3} [Duftstoffe]{4} und{5} [Salböle]{6} [vor]{3}. Und{7} [am Sabbat]{8,10} [ruhten sie]{11} [zwar]{9}, [nach]{12} [dem Gebot]{13,14}.",
 # ------------------------------------------------------------ Kapitel 24
 "LUK.24.1": "[Am]{1} [ersten Tag]{3} [der Woche]{4,5} [aber]{2} [kamen sie]{11} [ganz]{7} [früh am Morgen]{6} [zum]{8,9} [Grab]{10} und [brachten]{12} [die Duftstoffe]{15} [mit]{12}, [die]{13} [sie vorbereitet hatten]{14}.",
 "LUK.24.2": "[Sie fanden]{1} [aber]{2} [den Stein]{3,4} [vom]{6,7} [Grab]{8} [weggewälzt]{5}.",
 "LUK.24.3": "[Als sie]{1} [aber]{2} [hineingingen]{1}, [fanden sie]{4} [den Leib]{5,6} [nicht]{3}.",
 "LUK.24.4": "Und{1} [während]{3,4} [sie]{6} [darüber]{7,8} [ratlos waren]{5}, [siehe]{10}, [da]{9} [traten]{13} [zwei]{12} [Männer]{11} [in]{15} [strahlendem]{17} [Gewand]{16} [zu ihnen]{14}. ~2(" + EGEN_SKIP_DE + ")",
 "LUK.24.5": "[Sie]{4} [aber]{2} [erschraken]{1,3} und{5} [neigten]{6} [das Gesicht]{7,8} [zur]{9,10} [Erde]{11}. [Da sagten]{12} die Männer [zu]{13} [ihnen]{14}: «[Warum]{15} [sucht ihr]{16} [den Lebenden]{17,18} [bei]{19} [den Toten]{20,21}?",
 "LUK.24.6": "[Er ist]{2} [nicht]{1} [hier]{3}, [sondern]{4} [er ist auferweckt worden]{5}. [Erinnert euch]{6}, [wie]{7} [er]{8} [zu euch]{9} [geredet hat]{8}, [als er]{11} [noch]{10} [in]{12} [Galiläa]{13,14} [war]{11}",
 "LUK.24.7": "[und sagte]{1}: ‹[Der Menschensohn]{2-5} [muss]{7} [in]{9} [die Hände]{10} [sündiger]{12} [Menschen]{11} [ausgeliefert werden]{8} und{13} [gekreuzigt werden]{14} und{15} [am dritten]{16,17} [Tag]{18} [auferstehen]{19}.›» ~6(ὅτι leitet die direkte Rede ein)",
 "LUK.24.8": "Und{1} [sie erinnerten sich]{2} [an seine]{3,5} [Worte]{4}.",
 "LUK.24.9": "Und{1} [sie kehrten]{2} [vom]{3,4} [Grab]{5} [zurück]{2} und [berichteten]{6} [das]{7} [alles]{8} [den Elf]{9,10} und{11} [allen]{12} [anderen]{13,14}.",
 "LUK.24.10": "[Es waren]{1} [aber]{2} [Maria]{5} [aus Magdala]{3,4} und{6} [Johanna]{7} und{8} [Maria]{9}, [die Mutter des Jakobus]{10,11}, und{12} [die übrigen]{13,14} [mit]{15} [ihnen]{16}; [sie erzählten]{17} [das]{21} [den Aposteln]{18-20}.",
 "LUK.24.11": "Und{1} [diese]{9} [Worte]{7,8} [kamen]{2} [ihnen]{3,4} [vor]{2} [wie]{5} [leeres Gerede]{6}, und{10} [sie glaubten]{11} [ihnen]{12} [nicht]{11}.",
 "LUK.24.12": "[Petrus]{1,3} [aber]{2} [stand auf]{4} und [lief]{5} [zum]{6,7} [Grab]{8}; und{9} [er beugte sich vor]{10} und [sieht]{11} [nur]{14} [die Leinentücher]{12,13}; und{15} [er ging]{16} [nach Hause]{17,18}, [voll Staunen]{19} [über das]{20}, was [geschehen war]{21}.",
 "LUK.24.13": "Und{1} [siehe]{2}, [zwei]{3} [von]{4} [ihnen]{5} [waren]{10} [am selben]{6-8} [Tag]{9} [unterwegs]{11} [zu]{12} [einem Dorf]{13} [namens]{19,20} [Emmaus]{21}, [sechzig]{16} [Stadien]{15} [von]{17} [Jerusalem]{18} [entfernt]{14}.",
 "LUK.24.14": "Und{1} [sie]{2} [redeten]{3} [miteinander]{4,5} [über]{6} [all]{7} [das]{8,10}, was [geschehen war]{9}.",
 "LUK.24.15": "Und{1} [während]{3,4} [sie]{6} [so redeten]{5} und{7} [sich besprachen]{8}, [da]{9} [kam]{12} [Jesus]{11} [selbst]{10} [hinzu]{12} und [ging]{13} [mit ihnen]{14}. ~2(" + EGEN_SKIP_DE + ")",
 "LUK.24.16": "[Ihre]{1,4} [Augen]{3} [aber]{2} [wurden gehalten]{5}, [sodass]{6} sie [ihn]{9} [nicht]{7} [erkannten]{8}.",
 "LUK.24.17": "[Er sagte]{1} [aber]{2} [zu]{3} [ihnen]{4}: «[Was]{5} [sind das]{6,8} [für Worte]{7}, [die]{9} ihr [unterwegs]{13} [miteinander]{11,12} [wechselt]{10}?» Und{14} [sie blieben]{15} [traurig]{16} [stehen]{15}.",
 "LUK.24.18": "[Einer]{3} [aber]{2}, [mit Namen]{4} [Kleopas]{5}, [antwortete]{1} und [sagte]{6} [zu]{7} [ihm]{8}: «[Bist du]{9} [als Einziger]{10} [fremd]{11} in [Jerusalem]{12} und{13} [hast]{15} [nicht]{14} [erfahren]{15}, [was]{16} [dort]{18,19} [in]{20} [diesen]{21,23} [Tagen]{22} [geschehen ist]{17}?»",
 "LUK.24.19": "Und{1} [er sagte]{2} [zu ihnen]{3}: «[Was denn]{4}?» [Sie]{5} [aber]{6} [sagten]{7} [zu ihm]{8}: «[Das]{9} [mit]{10} [Jesus]{11} [von Nazaret]{12,13}, [der]{14} [ein Prophet]{16,17} [war]{15}, [mächtig]{18} [in]{19} [Tat]{20} und{21} [Wort]{22} [vor]{23} [Gott]{24,25} und{26} [dem ganzen]{27,28} [Volk]{29},",
 "LUK.24.20": "[und]{2} [wie]{1} [ihn]{4} [die Hohepriester]{5,6} und{7} [unsere]{10} [führenden Männer]{8,9} [zum]{11} [Todesurteil]{12,13} [ausgeliefert]{3} und{14} [ihn]{16} [gekreuzigt haben]{15}.",
 "LUK.24.21": "[Wir]{1} [aber]{2} [hofften]{3}, [dass]{4} [er]{5} [es sei]{6}, [der]{7} [Israel]{10,11} [erlösen]{9} [werde]{8}. [Aber]{12} [zu]{15} [alledem]{16,17} [kommt]{13} [noch]{14} [hinzu]{13}: [Es ist]{21} [heute]{19} [schon der dritte]{18} [Tag]{20}, [seit]{22,23} [dies]{24} [geschehen ist]{25}.",
 "LUK.24.22": "[Zudem]{1} [haben]{7} [uns]{8} [auch]{2} [einige]{4} [Frauen]{3} [aus]{5} [unserem Kreis]{6} [in Aufregung versetzt]{7}; [sie waren]{9} [früh am Morgen]{10} [beim]{11,12} [Grab]{13}",
 "LUK.24.23": "und{1} [fanden]{3} [seinen]{4,6} [Leib]{5} [nicht]{2}; [sie kamen]{7} und [sagten]{8}, [sie hätten]{12} [sogar]{9} [eine Erscheinung]{10} [von Engeln]{11} [gesehen]{12}, [die]{13} [sagen]{14}, [er]{15} [lebe]{16}.",
 "LUK.24.24": "Und{1} [einige]{3} [der Unseren]{4-6} [gingen]{2} [zum]{7,8} [Grab]{9} und{10} [fanden es]{11} [so]{12}, [wie]{13} [auch]{14} [die Frauen]{15,16} [gesagt hatten]{17}; [ihn]{18} [aber]{19} [sahen sie]{21} [nicht]{20}.»",
 "LUK.24.25": "Und{1} [er]{2} [sagte]{3} [zu]{4} [ihnen]{5}: «[Wie unverständig]{6,7} seid ihr und{8} [wie träge]{9} [im]{10} [Herzen]{11}, [an]{14} [alles]{15} [zu glauben]{12,13}, [was]{16} [die Propheten]{18,19} [gesagt haben]{17}!",
 "LUK.24.26": "[Musste]{3} [der Christus]{5,6} [nicht]{1} [dies]{2} [erleiden]{4} und{7} [in]{9} [seine]{10,12} [Herrlichkeit]{11} [eingehen]{8}?»",
 "LUK.24.27": "Und{1} [er begann]{2} [bei]{3} [Mose]{4} und{5} [bei]{6} [allen]{7} [Propheten]{8,9} und [legte]{10} [ihnen]{11} [aus]{10}, [was]{16} [in]{12} [allen]{13} [Schriften]{14,15} [über]{17} [ihn selbst]{18} steht.",
 "LUK.24.28": "Und{1} [sie näherten sich]{2} [dem]{3,4} [Dorf]{5}, [wohin]{6} [sie unterwegs waren]{7}, und{8} [er]{9} [tat so]{10}, [als ginge er]{12} [weiter]{11}.",
 "LUK.24.29": "Und{1} [sie drängten]{2} [ihn]{3} [und sagten]{4}: «[Bleib]{5} [bei]{6} [uns]{7}, [denn]{8} [es ist]{11} [gegen]{9} [Abend]{10}, und{12} [der Tag]{15,16} [hat sich]{13} [schon]{14} [geneigt]{13}!» Und{17} [er ging hinein]{18}, [um]{19} [bei]{21} [ihnen]{22} [zu bleiben]{20}.",
 "LUK.24.30": "Und{1} [als]{3,4} [er]{6} [mit]{7} [ihnen]{8} [zu Tisch lag]{5}, [nahm er]{9} [das Brot]{10,11}, [sprach den Lobpreis]{12}, [brach es]{14} und{13} [reichte es]{15} [ihnen]{16}. ~2(" + EGEN_SKIP_DE + ")",
 "LUK.24.31": "[Da]{2} [wurden]{3} [ihnen]{1} [die Augen]{4,5} [geöffnet]{3}, und{6} [sie erkannten]{7} [ihn]{8}; und{9} [er]{10} [wurde]{12} [für]{13} [sie]{14} [unsichtbar]{11}.",
 "LUK.24.32": "Und{1} [sie sagten]{2} [zueinander]{3,4}: «[Brannte]{9,10} [nicht]{5} [unser]{6,8} [Herz]{7} [in]{11} [uns]{12}, [als]{13} [er]{14} [auf]{16} [dem Weg]{17,18} [mit uns]{15} [redete]{14}, [als]{19} [er]{20} [uns]{21} [die Schriften]{22,23} [aufschloss]{20}?»",
 "LUK.24.33": "Und{1} [sie brachen]{2} [noch in derselben]{3,4} [Stunde]{5} [auf]{2} und [kehrten]{6} [nach]{7} [Jerusalem]{8} [zurück]{6}. Und{9} [sie fanden]{10} [die Elf]{12,13} und{14} [ihre Gefährten]{15-17} [versammelt]{11},",
 "LUK.24.34": "[die sagten]{1}: «[Der Herr]{5,6} [ist]{4} [wirklich]{3} [auferweckt worden]{4} und{7} [ist]{8} [Simon]{9} [erschienen]{8}!» ~2(ὅτι leitet die direkte Rede ein)",
 "LUK.24.35": "Und{1} [sie]{2} [erzählten]{3}, [was]{4} [auf]{5} [dem Weg]{6,7} geschehen war, und{8} [wie]{9} er [von ihnen]{11} [erkannt worden war]{10} [beim]{12,13} [Brechen]{14} [des Brotes]{15,16}.",
 "LUK.24.36": "[Während]{4} [sie]{3} [aber]{2} [davon]{1} [redeten]{4}, [stand]{6} [er selbst]{5} [mitten]{7,8} [unter ihnen]{9}.",
 "LUK.24.37": "[Sie erschraken]{1} [aber]{2} und{3} [gerieten in Furcht]{4,5} und [meinten]{6}, [einen Geist]{7} [zu sehen]{8}.",
 "LUK.24.38": "Und{1} [er sagte]{2} [zu ihnen]{3}: «[Warum]{4} [seid ihr]{6} [so verstört]{5}, und{7} [warum]{8,9} [steigen]{11} [Zweifel]{10} [in]{12} [eurem]{13,15} [Herzen]{14} [auf]{11}?",
 "LUK.24.39": "[Seht]{1} [meine]{2,4} [Hände]{3} und{5} [meine]{6,8} [Füsse]{7} [an]{1}, [dass]{9} [ich]{10} es [selbst]{12} [bin]{11}! [Fasst]{13} [mich]{14} [an]{13} und{15} [seht]{16}, [denn]{17} [ein Geist]{18} [hat]{23} [nicht]{22} [Fleisch]{19} und{20} [Knochen]{21}, [wie]{24} [ihr seht]{26}, [dass ich]{25} [sie habe]{27}.»",
 "LUK.24.40": "Und{1} [als er]{3} [das]{2} [gesagt hatte]{3}, [zeigte er]{4} [ihnen]{5} [die Hände]{6,7} und{8} [die Füsse]{9,10}.",
 "LUK.24.41": "Als [sie]{4} [aber]{2} [vor]{5} [Freude]{6,7} [noch]{1} [nicht glauben konnten]{3} und{8} [staunten]{9}, [sagte er]{10} [zu ihnen]{11}: «[Habt ihr]{12} [hier]{15} [etwas]{13} [zu essen]{14}?»",
 "LUK.24.42": "[Da]{2} [gaben sie]{1,3} [ihm]{4} [ein Stück]{7} [gebratenen]{6} [Fisch]{5}.",
 "LUK.24.43": "Und{1} [er nahm es]{2} und [ass es]{5} [vor]{3} [ihnen]{4}.",
 "LUK.24.44": "[Er sagte]{1} [aber]{2} [zu]{3} [ihnen]{4}: «[Das]{5} sind [meine]{6,8} [Worte]{7}, [die]{9} [ich]{10} [zu]{11} [euch]{12} [gesagt habe]{10}, [als ich]{14} [noch]{13} [bei]{15} [euch]{16} [war]{14}: ‹[Alles]{20} [muss]{18} [erfüllt werden]{19}, [was]{21} [im]{23,24} [Gesetz]{25} [des Mose]{26} und{27} [in den Propheten]{28} und{29} [in den Psalmen]{30} [über]{31} [mich]{32} [geschrieben steht]{22}.›» ~17(ὅτι leitet den Inhalt der Worte ein)",
 "LUK.24.45": "[Da]{1} [öffnete er]{2} [ihnen]{3} [den Verstand]{4,5}, [damit]{6} sie [die Schriften]{8,9} [verstanden]{7}.",
 "LUK.24.46": "Und{1} [er sagte]{2} [zu ihnen]{3}: «[So]{5} [steht es geschrieben]{6}: [Der Christus]{8,9} [wird leiden]{7} und{10} [am dritten]{14,15} [Tag]{16} [von]{12} [den Toten]{13} [auferstehen]{11}, ~4(ὅτι leitet die direkte Rede ein)",
 "LUK.24.47": "und{1} [in]{3} [seinem]{4,6} [Namen]{5} [wird]{2} [Umkehr]{7} und{8} [Vergebung]{9} [der Sünden]{10} [verkündigt werden]{2} [unter]{11} [allen]{12} [Völkern]{13,14} – [angefangen]{15} [in]{16} [Jerusalem]{17}.",
 "LUK.24.48": "[Ihr]{1} [seid]{2} [Zeugen]{3} [dafür]{4}.",
 "LUK.24.49": "Und{1} [seht]{2}, [ich]{3} [sende]{4} [auf]{10} [euch]{11} [die Verheissung]{5,6} [meines]{7,9} [Vaters]{8}. [Ihr]{12} [aber]{13} [bleibt]{14} [in]{15} [der Stadt]{16,17}, [bis]{18,19} [ihr]{20} [mit Kraft]{23} [aus]{21} [der Höhe]{22} [bekleidet werdet]{20}.»",
 "LUK.24.50": "[Er führte]{1} [sie]{3} [aber]{2} [hinaus]{1} [bis]{4} [in die Nähe von]{5} [Betanien]{6}; und{7} [er hob]{8} [seine]{9,11} [Hände]{10} und [segnete]{12} [sie]{13}.",
 "LUK.24.51": "Und{1} [während]{3,4} [er]{6} [sie]{7} [segnete]{5}, [schied er]{8} [von]{9} [ihnen]{10} und{11} [wurde]{12} [in]{13} [den Himmel]{14,15} [emporgehoben]{12}. ~2(" + EGEN_SKIP_DE + ")",
 "LUK.24.52": "Und{1} [sie]{2} [fielen vor]{3} [ihm]{4} [nieder]{3} und [kehrten]{5} [mit]{8} [grosser]{10} [Freude]{9} [nach]{6} [Jerusalem]{7} [zurück]{5},",
 "LUK.24.53": "und{1} [sie waren]{2} [die ganze Zeit]{3,4} [im]{5,6} [Tempel]{7} und [priesen]{8} [Gott]{9,10}.",
}

GSW = {
 # ------------------------------------------------------------ Kapitel 22
 "LUK.22.1": "[S Fäscht]{3,4} [vo de ungsüürete Brot]{5,6}, [wo]{7} [me]{8} [Passa]{9} [seit]{8}, [isch]{1} [aber]{2} [nöcher choo]{1}.",
 "LUK.22.2": "Und{1} [d Hoheprieschter]{3,4} und{5} [d Schriftglehrte]{6,7} [händ gsuecht]{2}, [wie]{8,9} [si]{10} [en]{11} [chönnted us em Wäg rume]{10}; [dänn]{13} [si händ]{12} [vor em Volk]{14,15} [Angscht ghaa]{12}.",
 "LUK.22.3": "[Dänn]{2} [isch]{1} [de Satan]{3} [i]{4} [de Judas]{5} [gfahre]{1}, [wo me]{6} [Iskariot]{8} [gseit hät]{7} [und wo]{9} [zum]{10,11} [Chreis]{12} [vo de Zwölf]{13,14} [ghört hät]{9}.",
 "LUK.22.4": "Und{1} [er isch gange]{2} und [hät]{3} [mit de]{4} [Hoheprieschter]{5} und{6} [Hauptlüüt]{7} [bsproche]{3}, [wien]{8,9} [er]{11} [en]{12} [ine]{10} [chönnt uslifere]{11}.",
 "LUK.22.5": "Und{1} [si händ sich gfröit]{2} und{3} [sind überiichoo]{4}, [ihm]{5} [Silber]{6} [z gää]{7}.",
 "LUK.22.6": "Und{1} [er hät iigwilliget]{2} und{3} [hät]{4} [e gueti Glägeheit]{5} [gsuecht]{4}, [zum]{6} [en]{8} [ine]{11} [uszlifere]{7}, [ohni dass]{9} [d Mängi]{10} [debii isch]{9}.",
 "LUK.22.7": "[Es isch]{1} [aber]{2} [de Tag]{3,4} [vo de ungsüürete Brot]{5,6} [choo]{1}, [wo]{7} [me]{9} [s Passalamm]{10,11} [hät müese]{8} [schlachte]{9}.",
 "LUK.22.8": "Und{1} [er hät]{2} [de Petrus]{3} und{4} [de Johannes]{5} [gschickt]{2} [und gseit]{6}: «[Gönd]{7} und [mached]{8} [öis]{9} [s Passamahl]{10,11} [parat]{8}, [dass]{12} [mer s chönd ässe]{13}.»",
 "LUK.22.9": "[Si]{1} [händ]{3} [aber]{2} [zuen em]{4} [gseit]{3}: «[Wo]{5} [wottsch du]{6}, [dass mer s parat mached]{7}?»",
 "LUK.22.10": "[Er]{1} [hät]{3} [aber]{2} [zu ine]{4} [gseit]{3}: «[Lueged]{5}, [wänn]{6} [ir]{7} [i]{8} [d Stadt]{9,10} [ine chömed]{6}, [chunnt]{11} [öi]{12} [en Maa]{13} [entgäge]{11}, [won]{16} [en Wasserchrueg]{14,15} [treit]{16}. [Gönd]{17} [em]{18} [nach]{17} [is]{19,20} [Huus]{21}, [won]{22,23} [er ine gaat]{24},",
 "LUK.22.11": "und{1} [säged]{2} [em]{3} [Herr]{4} [vom Huus]{5,6}: ‹[De Lehrer]{9,10} [seit]{7} [dir]{8}: [Wo]{11} [isch]{12} [de Gaschtruum]{13,14}, [wo]{15} [ich]{22} [mit]{18} [mine]{19,21} [Jünger]{20} [s Passamahl]{16,17} [cha ässe]{22}?›",
 "LUK.22.12": "[Und dä]{1} [zeigt]{3} [öi]{2} [en grosse]{5} [Saal im obere Stock]{4}, [mit Polschter usgleit]{6}; [deet]{7} [mached s parat]{8}.»",
 "LUK.22.13": "[Dänn]{2} [sind s gange]{1} und [händ s eso gfunde]{3}, [wien]{4} [er]{5} [ine]{6} [gseit ghaa hät]{5}, und{7} [händ]{8} [s Passamahl]{9,10} [parat gmacht]{8}.",
 "LUK.22.14": "Und{1} [wo]{2} [d Stund]{4,5} [choo isch]{3}, [hät er sich a Tisch gleit]{6}, und{7} [d Apostel]{8,9} [mit]{10} [ihm]{11}.",
 "LUK.22.15": "Und{1} [er hät]{2} [zu]{3} [ine]{4} [gseit]{2}: «[Ich han mich fescht dra gsehnt]{5,6}, [das]{7} [Passamahl]{8,9} [mit]{11} [öi]{12} [z ässe]{10}, [bevor]{13,14} [ich]{15} [liide]{16}.",
 "LUK.22.16": "[Dänn]{2} [ich säge]{1} [öi]{3}: [Ich isse]{7} [es]{8} [sicher nöd]{5,6}, [bis]{9,10} es [im]{12,13} [Riich]{14} [vo Gott]{15,16} [erfüllt wird]{11}.» ~4(ὅτι leitet di direkt Red ii)",
 "LUK.22.17": "Und{1} [er hät]{2} [en Bächer]{3} [gnoo]{2}, [s Dankgebät gsproche]{4} und [gseit]{5}: «[Nämed]{6} [dä]{7} und{8} [teiled en]{9} [under]{10} [öi]{11}!",
 "LUK.22.18": "[Dänn]{2} [ich säge]{1} [öi]{3}: [Ich trinke]{6} [vo jetzt aa]{7-9} [sicher nöd]{4,5} [vom]{10,11} [Gwächs]{12} [vom Wiistock]{13,14}, [bis]{15,16} [s Riich]{17,18} [vo Gott]{19,20} [chunnt]{21}.»",
 "LUK.22.19": "Und{1} [er hät]{2} [Brot]{3} [gnoo]{2}, [s Dankgebät gsproche]{4}, [s broche]{5} und{6} [ine]{8} [gää]{7} [und gseit]{9}: «[Das]{10} [isch]{11} [min]{14} [Liib]{12,13}, [wo]{15} [für]{16} [öi]{17} [gää wird]{18}. [Das]{19} [tüend]{20} [zur]{21,22} [Erinnerig]{24} [a mich]{23}!»",
 "LUK.22.20": "Und{1} [gnauso]{4} hät er [nach]{5} [em Ässe]{6,7} [de Bächer]{2,3} gnoo [und gseit]{8}: «[Dä]{9} [Bächer]{10,11} isch [de nöi]{12,13} [Bund]{14} [i]{15} [mim]{16,18} [Bluet]{17}, [wo]{19} [für]{20} [öi]{21} [vergosse wird]{22}.",
 "LUK.22.21": "[Aber]{1} [lueged]{2}, [d Hand]{3,4} [vo däm]{5}, wo [mich]{7} [usliferet]{6}, isch [mit]{8} [mir]{9} [uf]{10} [em Tisch]{11,12}.",
 "LUK.22.22": "[Dänn]{1} [de Mänschesohn]{2,3,5,6} [gaat]{10} [zwar]{4} [sin Wäg]{10}, [wie]{7} [s]{8} [bestimmt isch]{9}; [aber]{11} [weh]{12} [däm]{15} [Mänsch]{13,14}, [won]{16,17} en [usliferet]{18}!»",
 "LUK.22.23": "Und{1} [si]{2} [händ aagfange]{3}, [undereinand]{5,6} [z fröge]{4}, [wär]{7,8} [vo]{11} [ine]{12} s [ächt]{9} [seig]{10}, [wo]{13} [das]{14} [wird tue]{15,16}.",
 "LUK.22.24": "[Es isch]{1} [aber]{2} [au]{3} [en Striit]{4} [under]{5} [ine]{6} [entstande]{1}, [wär]{7,8} [vo ine]{9} [als de Gröscht]{11,12} [gälti]{10}.",
 "LUK.22.25": "[Er]{1} [hät]{3} [aber]{2} [zu ine]{4} [gseit]{3}: «[D Chönige]{5,6} [vo de Völker]{7,8} [herrsched]{9} [über si]{10}, und{11} [die]{12}, wo [über si]{14} [Macht händ]{13}, [lönd sich]{16} [Wohltäter]{15} [nänne]{16}.",
 "LUK.22.26": "[Bi öi]{1} [aber]{2} [nöd]{3} [eso]{4}! [Sondern]{5} [de Gröscht]{6,7} [under]{8} [öi]{9} [söll]{10} [wie]{11} [de Jüngscht]{12,13} [wärde]{10}, und{14} [wär füert]{15,16}, [wie]{17} [eine, wo]{18} [dient]{19}.",
 "LUK.22.27": "[Dänn]{2} [wär]{1} isch [grösser]{3}: [wär]{4} [am Tisch liit]{5} [oder]{6} [wär]{7} [bedient]{8}? [Isch es nöd]{9} [dä]{10}, [wo am Tisch liit]{11}? [Aber]{13} [ich]{12} [bi]{17} [zmitzt]{14,15} [under öi]{16} [wie]{18} [eine, wo]{19} [dient]{20}.",
 "LUK.22.28": "[Ir]{1} [sind]{3} [aber]{2} [die]{4}, wo [i]{8} [mine]{9,11} [Prüefige]{10} [bi]{6} [mir]{7} [usghalte händ]{5}.",
 "LUK.22.29": "[Und ich]{1} [übergib]{2} [öi]{3} [d Chönigsherrschaft]{10}, [wie]{4} si [mir]{6} [min]{7,9} [Vatter]{8} [übergää hät]{5},",
 "LUK.22.30": "[dass]{1} [ir]{2} [a]{5} [mim]{6,8} [Tisch]{7} [i]{9} [mim]{10,12} [Riich]{11} [ässed]{2} und{3} [trinked]{4}, und{13} [ir sitzed]{14} [uf]{15} [Throne]{16} und [richted]{20} [di zwölf]{17,18} [Stämm]{19} [vo Israel]{21,22}.",
 "LUK.22.31": "[Simon]{1}, [Simon]{2}, [lueg]{3}, [de Satan]{4,5} [hät]{6} [öi]{7} [für sich verlangt]{6}, [zum]{8} öi [sibe]{9} [wie]{10} [de Weize]{11,12}.",
 "LUK.22.32": "[Aber]{2} [ich]{1} [han]{3} [für]{4} [dich]{5} [bättet]{3}, [dass]{6} [din]{9,11} [Glaube]{10} [nöd]{7} [ufhört]{8}. Und{12} [wänn du]{15} [dänn eimal]{14} [umgchehrt bisch]{15}, [stärch]{16} [du]{13} [dini]{17,19} [Brüeder]{18}!»",
 "LUK.22.33": "[Er]{1} [hät]{3} [aber]{2} [zuen em]{4} [gseit]{3}: «[Herr]{5}, [ich bi]{9} [parat]{8}, [mit]{6} [dir]{7} [nöd nur]{10} [is]{11} [Gfängnis]{12}, [sondern au]{13} [in]{14} [Tod]{15} [z gaa]{16}.»",
 "LUK.22.34": "[Er]{1} [hät]{3} [aber]{2} [gseit]{3}: «[Ich säge]{4} [dir]{5}, [Petrus]{6}: [De Güggel]{10} [chräht]{8} [hüt]{9} [nöd]{7}, [bis]{11} [du]{14} [drümal]{12} [abgstritte häsch]{14}, dass du [mich]{13} [kännsch]{15}.»",
 "LUK.22.35": "Und{1} [er hät]{2} [zu ine]{3} [gseit]{2}: «[Wo]{4} [ich]{5} [öi]{6} [ohni]{7} [Gäldseckel]{8} und{9} [Täsche]{10} und{11} [Sandale]{12} [usgschickt han]{5}, [händ ir]{15} [da öppe]{13} [a öppisem]{14} [Mangel ghaa]{15}?» [Si]{16} [händ]{18} [aber]{17} [gseit]{18}: «[A nüüt]{19}.»",
 "LUK.22.36": "[Dänn]{2} [hät er]{1} [zu ine]{3} [gseit]{1}: «[Aber]{4} [jetzt]{5}: [Wär]{6} [en Gäldseckel]{8} [hät]{7}, [söll en mitnäh]{9}, [und gnauso]{10} [au]{11} [e Täsche]{12}; und{13} [wär]{14} [keis]{15} [hät]{16}, [söll]{17} [sin]{18,20} [Mantel]{19} [verchaufe]{17} und{21} [es Schwärt]{23} [chaufe]{22}.",
 "LUK.22.37": "[Dänn]{2} [ich säge]{1} [öi]{3}: [Das]{5}, [wo]{6} [gschribe staat]{7}, [mues]{8} [a]{10} [mir]{11} [erfüllt wärde]{9}, [nämli]{12}: ‹[Und]{13} [er isch]{16} [zu]{14} [de Gsetzlose]{15} [zellt worde]{16}.› [Dänn]{17,18} [das]{19}, wo [über]{20} [mich]{21} gseit isch, [gaat in Erfüllig]{22,23}.» ~4(ὅτι leitet di direkt Red ii)",
 "LUK.22.38": "[Si]{1} [händ]{3} [aber]{2} [gseit]{3}: «[Herr]{4}, [lueg]{5}, [da]{7} sind [zwei]{8} [Schwärter]{6}.» [Er]{9} [hät]{11} [aber]{10} [zu ine]{12} [gseit]{11}: «[Es isch]{14} [gnueg]{13}.»",
 "LUK.22.39": "Und{1} [er isch usegange]{2} und [isch]{3} [zum]{7,8} [Ölbärg]{9-11} [gange]{3}, [wien er s gwohnt gsii isch]{4-6}; [es sind]{12} [em]{14} [aber]{13} [au]{15} [d Jünger]{16,17} [gfolgt]{12}.",
 "LUK.22.40": "[Won er]{1} [aber]{2} [a]{3} [dä Ort]{4,5} [choo isch]{1}, [hät er]{6} [zu ine]{7} [gseit]{6}: «[Bätted]{8}, [dass ir]{10} [nöd]{9} [i]{11} [Versuechig]{12} [chömed]{10}!»",
 "LUK.22.41": "Und{1} [er]{2} [isch]{3} [öppe]{6} [en Steiwurf]{7,8} wiit [vo]{4} [ine]{5} [wäggange]{3} und{9} [isch abegchnület]{10-12} und hät [bättet]{13}:",
 "LUK.22.42": "«[Vatter]{2}, [wänn]{3} [du wottsch]{4}, [nimm]{5} [dä]{6} [Bächer]{7,8} [vo]{9} [mir]{10} [wäg]{5}! [Aber]{11} [nöd]{12} [min]{13,15} [Wille]{14}, [sondern]{16} [dine]{17,18} [söll gscheh]{19}!» ~1(λέγων leitet di direkt Red ii)",
 "LUK.22.43": "[Dänn]{2} [isch]{1} [em]{3} [en Ängel]{4} [vom]{5} [Himmel]{6} [erschine]{1} [und hät]{7} [en]{8} [gstärcht]{7}.",
 "LUK.22.44": "Und{1} [er isch]{2} [i]{3} [Todesangscht]{4} [choo]{2} und [hät]{6} [no inständiger]{5} [bättet]{6}; und{7} [sin]{9,11} [Schweiss]{10} [isch]{8} [wie]{12} [Bluetstropfe]{13,14} [worde]{8}, wo [uf]{16} [de Bode]{17,18} [gfalle sind]{15}.",
 "LUK.22.45": "Und{1} [er isch]{2} [vom]{3,4} [Gebät]{5} [ufgstande]{2}, [isch]{6} [zu]{7} [de Jünger]{8,9} [choo]{6} und [hät]{10} [si]{12} [vor]{13} [Chummer]{14,15} [iigschlafe]{11} [gfunde]{10}.",
 "LUK.22.46": "Und{1} [er hät]{2} [zu ine]{3} [gseit]{2}: «[Wieso]{4} [schlafed ir]{5}? [Stönd uuf]{6} und [bätted]{7}, [dass]{8} [ir]{10} [nöd]{9} [i]{11} [Versuechig]{12} [chömed]{10}!»",
 "LUK.22.47": "[No]{1} [während er]{2} [gredt hät]{3}, [lueg]{4}, da isch [e Mängi]{5} choo; und{6} [eine]{10} [vo de Zwölf]{11,12}, [wo]{7} [Judas]{9} [gheisse hät]{8}, [isch]{13} [ine]{14} [voruus gange]{13}. Und{15} [er isch]{16} [zu Jesus]{17,18} [härechoo]{16}, [zum]{19} [en]{20} [küsse]{19}.",
 "LUK.22.48": "[Jesus]{1} [hät]{3} [aber]{2} [zuen em]{4} [gseit]{3}: «[Judas]{5}, [mit eme Kuss]{6} [liferisch du]{11} [de Mänschesohn]{7-10} [uus]{11}?»",
 "LUK.22.49": "[Wo]{1} [aber]{2} [sini Begleiter]{3-5} [gseh händ]{1}, [was]{6} [chunnt]{7}, [händ si gseit]{8}: «[Herr]{9}, [söled mer]{11} [mit]{12} [em Schwärt]{13} [dreischlaa]{11}?» ~10(εἰ leitet di direkt Frag ii)",
 "LUK.22.50": "Und{1} [eine]{3,4} [vo]{5} [ine]{6} [hät]{2} [de Chnächt]{9,10} [vom Hoheprieschter]{7,8} [gschlage]{2} und{11} [em]{15} [s rächt]{16,17} [Ohr]{13,14} [abghaue]{12}.",
 "LUK.22.51": "[Jesus]{3,4} [hät]{1} [aber]{2} [s Wort gnoo]{1} und [gseit]{5}: «[Höred uuf]{6}! [Nöd wiiter]{7,8}!» Und{9} [er hät]{10} [s]{11} [Ohr]{12} [aagrüert]{10} und [en]{14} [gheilt]{13}.",
 "LUK.22.52": "[Jesus]{3} [hät]{1} [aber]{2} [zu]{4} [de Hoheprieschter]{9} und{10} [Hauptlüüt]{11} [vom Tempel]{12,13} und{14} [Ältischte]{15} [gseit]{1}, [wo]{5} [gäge]{7} [ihn]{8} [choo sind]{6}: «[Wie]{16} [gäge]{17} [en Röiber]{18} [sind ir uszoge]{19} [mit]{20} [Schwärter]{21} und{22} [Chnüppel]{23}?",
 "LUK.22.53": "[Wo]{3} [ich]{4} [all Tag]{1,2} [bi]{5} [öi]{6} [im]{7,8} [Tempel]{9} [gsii bi]{3}, [händ ir]{11} [d Händ]{12,13} [nöd]{10} [nach]{14} [mir]{15} [usgstreckt]{11}. [Aber]{16} [das]{17} [isch]{18} [öii]{19} [Stund]{20,21} und{22} [d Macht]{23,24} [vo de Dunkelheit]{25,26}.»",
 "LUK.22.54": "[Dänn]{2} [händ s]{1} [en]{3} [feschtgnoo]{1}, [abgfüert]{4} und{5} [is]{7,8} [Huus]{9} [vom Hoheprieschter]{10,11} [bracht]{6}. [De Petrus]{12,14} [isch]{15} [aber]{13} [vo wiitem]{16} [nachegange]{15}.",
 "LUK.22.55": "[Wo s]{1} [aber]{2} [zmitzt]{4,5} [im Hof]{6,7} [es Füür]{3} [aazündt]{1} und{8} [sich zämegsetzt händ]{9}, [isch]{10} [de Petrus]{11,12} [zmitzt]{13} [under ine]{14} [gsässe]{10}.",
 "LUK.22.56": "[E]{5} [Magd]{4} [hät]{1} [en]{3} [aber]{2} [am]{7,8} [Füür]{9} [gseh]{1} [sitze]{6}, und{10} [si hät]{11} [en]{12} [gnau aagluegt]{11} und [gseit]{13}: «[Dä da]{15} [isch]{18} [au]{14} [mit]{16} [ihm]{17} [gsii]{18}!»",
 "LUK.22.57": "[Er]{1} [hät s]{3} [aber]{2} [abgstritte]{3} [und gseit]{4}: «[Ich känne]{6} [en]{7} [nöd]{5}, [Frau]{8}!»",
 "LUK.22.58": "Und{1} [churz]{3} [drufabe]{2} [hät]{5} [en]{6} [en andere]{4} [gseh]{5} und [gseit]{7}: «[Du]{9} [bisch]{12} [au]{8} [eine vo]{10} [ine]{11}!» [De Petrus]{13,15} [hät]{16} [aber]{14} [gseit]{16}: «[Mänsch]{17}, [ich bi s]{19} [nöd]{18}!»",
 "LUK.22.59": "Und{1} [wo]{2} [öppe]{3} [e]{5} [Stund]{4} [verbii gsii isch]{2}, [hät]{8} [en andere]{6,7} [beteuret]{8} [und gseit]{9}: «[Würkli]{10,11}, [dä da]{13} [isch]{16} [au]{12} [mit]{14} [ihm]{15} [gsii]{16}; [er isch]{20} [ja]{18} [au]{17} [en Galiläer]{19}!»",
 "LUK.22.60": "[De Petrus]{3,4} [hät]{1} [aber]{2} [gseit]{1}: «[Mänsch]{5}, [ich weiss]{7} [nöd]{6}, [was]{8} [du seisch]{9}!» Und{10} [no]{12} [während er]{14} [gredt hät]{13}, [hät]{15} [sofort]{11} [en Güggel]{16} [gchräht]{15}.",
 "LUK.22.61": "Und{1} [de Herr]{3,4} [hät sich umdräht]{2} und [hät]{5} [de Petrus]{6,7} [aagluegt]{5}. Und{8} [de Petrus]{10,11} [hät sich]{9} [as]{12} [Wort]{13} [vom Herr]{14,15} [erinneret]{9}, [wien]{16} [er]{17} [zuen em]{18} [gseit hät]{17}: «[Bevor]{20} [de Güggel]{21} [hüt]{23} [chräht]{22}, [verleugnisch du]{24} [mich]{25} [drümal]{26}.» ~19(ὅτι leitet di direkt Red ii)",
 "LUK.22.62": "Und{1} [er isch usegange]{2,3} und [hät]{4} [bitterli]{5} [briegget]{4}.",
 "LUK.22.63": "Und{1} [d Manne]{2,3}, [won]{4} [en]{6} [bewacht händ]{5}, [händ]{7} [en]{8} [verspottet]{7} und [gschlage]{9};",
 "LUK.22.64": "und{1} [si händ]{2} [em]{3} [d Auge verbunde]{2} und [gfröget]{4}: «[Weissag]{6}! [Wär]{7} [isch es]{8}, [wo]{9} [dich]{11} [gschlage hät]{10}?» ~5(λέγοντες leitet di direkt Red ii)",
 "LUK.22.65": "Und{1} [no vil]{3} [anders]{2} [händ si]{5} [läschterlich]{4} [gäge]{6} [ihn]{7} [gseit]{5}.",
 "LUK.22.66": "Und{1} [won]{2} [es]{3} [Tag]{4} [worde isch]{3}, [hät sich]{5} [de Ältischterat]{6,7} [vom Volk]{8,9} [versammlet]{5}, [Hoheprieschter]{10} [und]{11,12} [Schriftglehrti]{13}, und{14} [si händ]{15} [en]{16} [vor]{17} [ire]{18,20} [Hohe Rat]{19} [gfüert]{15}",
 "LUK.22.67": "[und gseit]{1}: «[Wänn]{2} [du]{3} [de Christus]{5,6} [bisch]{4}, [säg s]{7} [öis]{8}!» Er [hät]{9} [aber]{10} [zu ine]{11} [gseit]{9}: «[Wänn]{12} [ich s]{14} [öi]{13} [säge]{14}, [glaubed ir]{17} [s sicher nöd]{15,16};",
 "LUK.22.68": "[wänn]{1} [ich]{3} [aber]{2} [fröge]{3}, [antworted ir]{6} [sicher nöd]{4,5}.",
 "LUK.22.69": "[Aber]{4} [vo jetzt aa]{1-3} [wird]{5} [de Mänschesohn]{6-9} [zur]{11} [Rächte]{12} [vo de Macht]{13,14} [vo Gott]{15,16} [sitze]{10}.»",
 "LUK.22.70": "[Dänn]{2} [händ]{1} [alli]{3} [gseit]{1}: «[Du]{4} [bisch]{6} [also]{5} [de Sohn]{7,8} [vo Gott]{9,10}?» [Er]{11} [hät]{15} [aber]{12} [zu]{13} [ine]{14} [gseit]{15}: «[Ir]{16} [säged]{17}, [dass]{18} [ich]{19} [s bi]{20}.»",
 "LUK.22.71": "[Si]{1} [händ]{3} [aber]{2} [gseit]{3}: «[Für was]{4} [bruuched mer]{6,8} [no]{5} [es Züügnis]{7}? [Mir händ s]{11} [ja]{10} [sälber]{9} [us]{12} [sim]{13,15} [Mund]{14} [ghört]{11}.»",
 # ------------------------------------------------------------ Kapitel 23 (23,17 fehlt im SBLGNT)
 "LUK.23.1": "Und{1} [di ganz]{3,4} [Versammlig]{5,6} [isch ufgstande]{2}, und [si händ]{7} [en]{8} [vor]{9} [de Pilatus]{10,11} [gfüert]{7}.",
 "LUK.23.2": "[Si händ]{1} [aber]{2} [aagfange]{1}, [en]{4} [aazchlage]{3}, [und händ gseit]{5}: «[Dä]{6} [händ mer]{7} [verwütscht]{7}, [wien er]{8} [öises]{9,11} [Volk]{10} [ufwieglet]{8} und{12} [verbüütet]{13}, [em Kaiser]{15} [Stüüre]{14} [z zahle]{16}, und{17} [seit]{18}, [er]{19} [seig]{22} [Christus]{20}, [en Chönig]{21}.»",
 "LUK.23.3": "[De Pilatus]{1,3} [hät]{4} [en]{5} [aber]{2} [gfröget]{4} [und gseit]{6}: «[Bisch]{8} [du]{7} [de Chönig]{9,10} [vo de Jude]{11,12}?» [Er]{13} [hät]{15} [em]{16} [aber]{14} [gantwortet]{15} [und gseit]{17}: «[Du]{18} [seisch es]{19}.»",
 "LUK.23.4": "[De Pilatus]{1,3} [hät]{4} [aber]{2} [zu]{5} [de Hoheprieschter]{6,7} und{8} [zu de Lüüt]{9,10} [gseit]{4}: «[Ich finde]{12} [kei]{11} [Schuld]{13} [a]{14} [däm]{15,17} [Mänsch]{16}.»",
 "LUK.23.5": "[Si]{1} [händ]{3} [aber]{2} [druf bestande]{3} [und gseit]{4}: «[Er wieglet]{6} [s Volk]{7,8} [uuf]{6}; [er lehrt]{9} [im]{10} [ganze]{11} [Judäa]{12,13}, und{14} das [vo]{16} [Galiläa]{17,18} [aa]{15} [bis]{19} [da häre]{20}!» ~5(ὅτι leitet di direkt Red ii)",
 "LUK.23.6": "[Wo]{3} [aber]{2} [de Pilatus]{1} [das ghört hät]{3}, [hät er]{4} [gfröget]{4}, [öb]{5} [de Maa]{6,7} [en Galiläer]{8} [seig]{9}.",
 "LUK.23.7": "Und{1} [won er erfahre hät]{2}, [dass]{3} [er]{8} [us]{4} [em Herrschaftsgebiet]{5,6} [vom Herodes]{7} [isch]{8}, [hät er]{9} [en]{10} [zum]{11} [Herodes]{12} [gschickt]{9}, [wo]{13} [i]{18} [dene]{19} [Täg]{20,21} [au]{14,15} [z]{16} [Jerusalem]{17} [gsii isch]{13}.",
 "LUK.23.8": "[Wo]{4} [aber]{2} [de Herodes]{1,3} [Jesus]{5,6} [gseh hät]{4}, [hät er sich]{7} [fescht]{8} [gfröit]{7}; [dänn]{10} [er hät]{9} [en]{16} [scho]{11} [sit langer]{12} [Ziit]{13} [wele]{14} [gseh]{15}, [wil]{17,18} er [vo]{20} [ihm]{21} [ghört ghaa hät]{19}, und{22} [er hät ghofft]{23}, [es]{24} [Zeiche]{25} [z gseh]{26}, wo [dur]{27} [ihn]{28} [gscheht]{29}.",
 "LUK.23.9": "[Er hät]{1} [en]{3} [aber]{2} [usfüerlich]{4-6} [usgfröget]{1}; [aber]{8} [er]{7} [hät]{10} [em]{11} [nüüt]{9} [gantwortet]{10}.",
 "LUK.23.10": "[D Hoheprieschter]{3,4} und{5} [d Schriftglehrte]{6,7} [sind]{1} [aber]{2} [debii gstande]{1} und [händ]{9} [en]{10} [heftig]{8} [aagchlagt]{9}.",
 "LUK.23.11": "[Dänn]{2} [hät]{1} [en]{3} [au]{4} [de Herodes]{5,6} [mit]{7} [sine]{8,10} [Soldate]{9} [verachtet]{1} und{11} [verspottet]{12}; [er hät]{13} em [es prächtigs]{15} [Gwand]{14} [umgleit]{13} und [hät]{16} [en]{17} [zum]{18} [Pilatus]{19} [zruggschickt]{16}.",
 "LUK.23.12": "[Am]{10} [gliiche]{11} [Tag]{12,13} [sind]{1} [aber]{2} [de Herodes]{4,6} [und]{5,7} [de Pilatus]{8,9} [mitenand]{14,15} [Fründ]{3} [worde]{1}; [dänn]{17} [vorher]{16} [sind si]{20} [enand]{21,22} [fiind]{18,19} [gsii]{20}.",
 "LUK.23.13": "[De Pilatus]{1} [hät]{3} [aber]{2} [d Hoheprieschter]{4,5} und{6} [di füerende Manne]{7,8} und{9} [s Volk]{10,11} [zämegrüeft]{3}",
 "LUK.23.14": "[und]{1} [zu]{2} [ine]{3} [gseit]{1}: «[Ir händ]{4} [mir]{5} [dä]{6,8} [Mänsch]{7} [bracht]{4} [als eine]{9}, wo [s Volk]{11,12} [ufwieglet]{10}; und{13} [lueged]{14}, [ich]{15} [han]{18} en [vor]{16} [öi]{17} [verhört]{18} und [a]{21} [däm]{22,24} [Mänsch]{23} [kei]{19} [Schuld]{25} [gfunde]{20} [i däm]{26}, was [ir]{27} [em]{28,29} [vorwerfed]{27}.",
 "LUK.23.15": "[Und]{1} [au]{2} [de Herodes]{3} [nöd]{2}; [dänn]{5} [er hät]{4} [en]{6} [zu]{7} [öis]{8} [zruggschickt]{4}. Und{9} [lueged]{10}, [er]{16} [hät]{14} [nüüt]{11} [gmacht]{15}, [wo de Tod verdient]{12,13}.",
 "LUK.23.16": "[Ich laa]{1} [en]{3} [also]{2} [züchtige]{1} und dänn [freilaa]{4}.»",
 "LUK.23.18": "[Dänn]{2} [händ s]{1} [alli mitenand]{3} [ufgschroue]{1}: «[Wäg]{5} [mit däm]{6}! [Gib]{7} [öis]{9} [defür]{8} [de Barabbas]{10,11} [frei]{7}!» ~4(λέγοντες leitet di direkt Red ii)",
 "LUK.23.19": "[Dä]{1} [isch]{2} [wäge]{3} [eme]{5} [Ufruer]{4}, wo [i]{7} [de Stadt]{8,9} [gsii isch]{6}, und{10} [wäge Mord]{11} [is]{13,14} [Gfängnis]{15} [gworfe worde]{12}.",
 "LUK.23.20": "[De Pilatus]{3,4} [hät]{5} ine [aber]{2} [wider]{1} [zuegrüeft]{5}, [wil er]{6} [Jesus]{8,9} [hät wele]{6} [freilaa]{7}.",
 "LUK.23.21": "[Si]{1} [händ]{3} [aber]{2} [gschroue]{3}: «[Chrüüzig]{5}, [chrüüzig]{6} [en]{7}!» ~4(λέγοντες leitet di direkt Red ii)",
 "LUK.23.22": "[Er]{1} [hät]{4} [aber]{2} [zum dritte Mal]{3} [zu]{5} [ine]{6} [gseit]{4}: «[Was]{7} [hät]{10} [dä]{11} [dänn]{8} [Böses]{9} [gmacht]{10}? [Ich han]{15} [a]{16} [ihm]{17} [kei]{12} [Schuld]{13} [gfunde]{15}, [wo de Tod verdient]{14}. [Ich laa]{18} [en]{20} [also]{19} [züchtige]{18} und dänn [freilaa]{21}.»",
 "LUK.23.23": "[Si]{1} [händ em]{3} [aber]{2} [mit luutem]{5} [Gschrei]{4} [zuegsetzt]{3} [und verlangt]{6}, [dass er]{7} [gchrüüziget wird]{8}; und{9} [ires]{11,13} [Gschrei]{12} [hät sich duregsetzt]{10}.",
 "LUK.23.24": "Und{1} [de Pilatus]{2} [hät entschide]{3}, [ire]{5,7} [Forderig]{6} [nachzgää]{4}.",
 "LUK.23.25": "[Eso]{2} [hät er]{1} [dä]{3,11} [freiglaa]{1}, wo [s verlangt händ]{12} und wo [wäge]{4} [Ufruer]{5} und{6} [Mord]{7} [is]{9} [Gfängnis]{10} [gworfe worde gsii isch]{8}; [Jesus]{13,15} [hät er]{16} [aber]{14} [irem]{17,19} [Wille]{18} [usgliferet]{16}.",
 "LUK.23.26": "Und{1} [wo]{2} [s]{3} [en]{4} [abgfüert händ]{3}, [händ s]{5} [en]{7} [Simon]{6} [vo Kyrene]{8} [packt]{5}, wo [vom]{10} [Fäld]{11} [choo isch]{9}, und [händ]{12} [em]{13} [s Chrüüz]{14,15} [ufgleit]{12}, zum s [hinder]{17} [Jesus]{18,19} [härträge]{16}.",
 "LUK.23.27": "[Es isch]{1} [em]{3} [aber]{2} [e grossi]{4} [Mängi]{5} [Volk]{6,7} [gfolgt]{1} und{8} [Fraue]{9}, [wo]{10} [sich a d Bruscht gschlage]{11} und{12} [um ihn]{14} [chlagt händ]{13}.",
 "LUK.23.28": "[Jesus]{5,6} [hät sich]{1} [aber]{2} [zu]{3} [ine]{4} [umdräht]{1} und [gseit]{7}: «[Töchtere]{8} [vo Jerusalem]{9}, [briegged]{11} [nöd]{10} [über]{12} [mich]{13}! [Briegged]{17} [vilmeh]{14} [über]{15} [öi sälber]{16} und{18} [über]{19} [öii]{20,22} [Chind]{21}!",
 "LUK.23.29": "[Dänn]{1} [lueged]{2}, [es chömed]{3} [Täg]{4}, [wo]{5,6} [me seit]{7}: ‹[Selig]{8} [di Unfruchtbare]{9,10} und{11} [d Mueterliib]{12,13}, [wo]{14} [nöd]{15} [gebore händ]{16}, und{17} [d Brüscht]{18}, [wo]{19} [nöd]{20} [gstillt händ]{21}!›",
 "LUK.23.30": "[Dänn]{1} [fanged s aa]{2}, [zu de Bärge]{4,5} [z säge]{3}: ‹[Falled]{6} [uf]{7} [öis]{8}!›, und{9} [zu de Hügel]{10,11}: ‹[Decked]{12} [öis]{13} [zue]{12}!›",
 "LUK.23.31": "[Dänn]{1} [wänn]{2} [si]{8} [das]{7} [am]{3,4} [grüene]{5} [Holz]{6} [mached]{8}, [was]{12} [gscheht]{13} dänn [am]{9,10} [dürre]{11}?»",
 "LUK.23.32": "[Es sind]{1} [aber]{2} [au]{3} [zwei]{6} [anderi]{4}, [Verbrächer]{5}, [mit]{7} [ihm]{8} [abgfüert worde]{1}, zum [hiigrichtet wärde]{9}.",
 "LUK.23.33": "Und{1} [wo]{2} [s]{3} [a]{4} [dä Ort]{5,6} [choo sind]{3}, [wo]{7} «[Schädel]{9}» [heisst]{8}, [händ s]{11} [en]{12} [deet]{10} [gchrüüziget]{11} und{13} [d Verbrächer]{14,15}, [de eint]{16,17} [rächts]{18,19}, [de ander]{20,21} [linggs]{22,23}.",
 "LUK.23.34": "[Jesus]{1,3} [hät]{4} [aber]{2} [gseit]{4}: «[Vatter]{5}, [vergib]{6} [ine]{7}, [dänn]{9} [si wüssed]{10} [nöd]{8}, [was]{11} [si mached]{12}!» [Si händ]{13} [aber]{14} [sini]{15,17} [Chleider]{16} [verteilt]{13} und [Los]{19} [gworfe]{18}.",
 "LUK.23.35": "Und{1} [s Volk]{3,4} [isch dagstande]{2} und [hät zuegluegt]{5}. [Es händ]{6} [aber]{7} [au]{8} [di füerende Manne]{9,10} [gspottet]{6} [und gseit]{11}: «[Anderi]{12} [hät er grettet]{13}; [er söll]{14} [sich sälber]{15} [rette]{14}, [wänn]{16} [dä]{17} [de Christus]{19,20} [vo Gott]{21,22} [isch]{18}, [de Userwählt]{23,24}!»",
 "LUK.23.36": "[Au]{4} [d Soldate]{5,6} [händ]{1} [en]{3} [aber]{2} [verspottet]{1}; [si sind häregchoo]{7}, [händ]{9} [em]{10} [Essig]{8} [anegstreckt]{9}",
 "LUK.23.37": "und{1} [gseit]{2}: «[Wänn]{3} [du]{4} [de Chönig]{6,7} [vo de Jude]{8,9} [bisch]{5}, [rett]{10} [dich sälber]{11}!»",
 "LUK.23.38": "[Über]{5} [ihm]{6} [isch]{1} [aber]{2} [au]{3} [en Ufschrift]{4} [gsii]{1}: «[Das]{11} isch [de Chönig]{7,8} [vo de Jude]{9,10}.»",
 "LUK.23.39": "[Eine]{1} [vo de]{3} [Verbrächer]{5}, wo [deet ghanget sind]{4}, [hät]{6} [aber]{2} [über en]{7} [gläschteret]{6} [und gseit]{8}: «[Bisch]{11} [du]{10} [nöd]{9} [de Christus]{12,13}? [Rett]{14} [dich sälber]{15} und{16} [öis]{17}!»",
 "LUK.23.40": "[De ander]{3,4} [hät]{1} [aber]{2} [gantwortet]{1}, [hät]{5} [en]{6} [zrächtgwise]{5} und [gseit]{7}: «[Fürchtisch]{9} [du]{10} [nöd emal]{8} [Gott]{11,12}, [wo]{13} [du]{18} doch [under]{14} [em gliiche]{15,16} [Urteil]{17} [staasch]{18}?",
 "LUK.23.41": "Und{1} bi [öis]{2} gscheht s [zwar]{3} [zrächt]{4}, [dänn]{6} [mir überchömed]{9}, [was]{7} [öisi Tate]{8} [verdient händ]{5}; [aber]{11} [dä da]{10} [hät]{14} [nüüt]{12} [Unrächts]{13} [gmacht]{14}.»",
 "LUK.23.42": "Und{1} [er hät gseit]{2}: «[Jesus]{3}, [dänk]{4} [a mich]{5}, [wänn]{6} [du]{7} [mit]{8} [dinere]{9,11} [Chönigsherrschaft]{10} [chunnsch]{7}!»",
 "LUK.23.43": "Und{1} [er hät]{2} [zuen em]{3} [gseit]{2}: «[Amen]{4}, [ich säge]{6} [dir]{5}: [Hüt]{7} [bisch du]{10} [mit]{8} [mir]{9} [im]{11,12} [Paradiis]{13}.»",
 "LUK.23.44": "Und{1} [es isch]{2} [scho]{3} [öppe]{4} [di sächst]{6} [Stund]{5} [gsii]{2}, und{7} [e Dunkelheit]{8} [isch]{9} [über]{10} [s ganz]{11,12} [Land]{13} [choo]{9} [bis]{14} [zur nüünte]{16} [Stund]{15},",
 "LUK.23.45": "wil [d Sunne]{1,2} [ire Schii verlore hät]{3}. [De Vorhang]{6,7} [vom Tempel]{8,9} [isch]{4} [aber]{5} [zmitzt entzwei]{10} [verrisse]{4}.",
 "LUK.23.46": "Und{1} [Jesus]{5,6} [hät]{2} [mit luuter]{4} [Stimm]{3} [grüeft]{2} und [gseit]{7}: «[Vatter]{8}, [i]{9} [dini]{11} [Händ]{10} [gib ich]{12} [min]{13,15} [Geischt]{14}!» [Won er]{18} [das]{16} [aber]{17} [gseit hät]{18}, [isch er gstorbe]{19}.",
 "LUK.23.47": "[Wo]{1} [aber]{2} [de Hauptmaa]{3,4} [gseh hät]{1}, [was]{5} [gscheh isch]{6}, [hät er]{7} [Gott]{8,9} [priise]{7} [und gseit]{10}: «[Dä]{14} [Mänsch]{12,13} [isch]{16} [würkli]{11} [grächt]{15} [gsii]{16}!»",
 "LUK.23.48": "Und{1} [all]{2} [d Lüüt]{5}, [wo]{3} [zu]{6} [däm]{7,9} [Schauspiil]{8} [zämechoo sind]{4}, [händ gseh]{10}, [was]{11} [gscheh isch]{12}, [händ sich]{13} [a d Bruscht]{14,15} [gschlage]{13} und [sind zrugggange]{16}.",
 "LUK.23.49": "[Alli]{3}, [won]{4} [en]{6} [kännt händ]{5}, [sind]{1} [aber]{2} [vo wiitem]{7} [gstande]{1}, [au]{8} [Fraue]{9}, [won]{10} [em]{12} [vo]{13} [Galiläa]{14,15} här [gfolgt sind]{11}, [und händ]{16} [das]{17} [gseh]{16}.",
 "LUK.23.50": "Und{1} [lueg]{2}, da isch [en Maa]{3} [mit Name]{4} [Josef]{5} gsii, wo [Ratsmitglid]{6} [gsii isch]{7}, [en]{8} [guete]{9} und{10} [grächte]{11} [Maa]{8};",
 "LUK.23.51": "[dä]{1} [hät]{3} [irem]{5,10} [Beschluss]{6} und{7} [Vorgaa]{8,9} [nöd]{2} [zuegstimmt ghaa]{4}. Er isch [us]{11} [Arimatäa]{12} gsii, [ere Stadt]{13} [z Judäa]{14,15}, und [er]{16} [hät]{17} uf [s Riich]{18,19} [vo Gott]{20,21} [gwartet]{17}.",
 "LUK.23.52": "[Dä]{1} [isch]{2} [zum]{3} [Pilatus]{4} [gange]{2} und [hät um]{5} [de Liib]{6,7} [vo Jesus]{8,9} [bätte]{5}.",
 "LUK.23.53": "Und{1} [er hät en abegnoo]{2}, [hät]{3} [en]{4} [in es Liinetuech]{5} [iigwicklet]{3} und{6} [hät]{7} [en]{8} [in]{9} [es Grab]{10} [gleit]{7}, [wo in Fels ghaue gsii isch]{11}, [wo]{12} [no]{16} [niemer]{13,15} [drin gläge isch]{14,17}.",
 "LUK.23.54": "Und{1} [es isch]{3} [Rüschttag]{2,4} [gsii]{3}, und{5} [de Sabbat]{6} [isch aabroche]{7}.",
 "LUK.23.55": "[D Fraue]{3,4}, [wo]{5} [mit ihm]{11} [us]{8} [Galiläa]{9,10} [choo sind]{6,7}, [sind]{1} [aber]{2} [nachegange]{1} und [händ]{12} [s Grab]{13,14} [gseh]{12} und{15} [wie]{16} [sin]{18,20} [Liib]{19} [drin gleit worde isch]{17}.",
 "LUK.23.56": "[Dänn]{2} [sind s zrugggange]{1} und [händ]{3} [Duftstoff]{4} und{5} [Salböl]{6} [parat gmacht]{3}. Und{7} [am Sabbat]{8,10} [händ s]{11} [zwar]{9} [gruebet]{11}, [nach]{12} [em Gebot]{13,14}.",
 # ------------------------------------------------------------ Kapitel 24
 "LUK.24.1": "[Am]{1} [erschte Tag]{3} [vo de Wuche]{4,5} [sind s]{11} [aber]{2} [ganz]{7} [früe am Morge]{6} [zum]{8,9} [Grab]{10} [choo]{11} und [händ]{12} [d Duftstoff]{15} [mitbracht]{12}, [wo]{13} [s parat gmacht händ]{14}.",
 "LUK.24.2": "[Si händ]{1} [aber]{2} [de Stei]{3,4} [vom]{6,7} [Grab]{8} [wäggwälzt]{5} [gfunde]{1}.",
 "LUK.24.3": "[Wo s]{1} [aber]{2} [ine gange sind]{1}, [händ s]{4} [de Liib]{5,6} [nöd]{3} [gfunde]{4}.",
 "LUK.24.4": "Und{1} [während]{3,4} [si]{6} [drüber]{7,8} [ratlos gsii sind]{5}, [lueg]{10}, [da]{9} [sind]{13} [zwei]{12} [Manne]{11} [i]{15} [schiinigem]{17} [Gwand]{16} [zu ine]{14} [härechoo]{13}. ~2(ἐγένετο «es isch gsii»: Erzählformle innerhalb vom Abschnitt; nöd eigens widergää)",
 "LUK.24.5": "[Si]{4} [sind]{1,3} [aber]{2} [verschrocke]{1,3} und{5} [händ]{6} [s Gsicht]{7,8} [gäge]{9} [de Bode]{10,11} [gsänkt]{6}. [Dänn händ]{12} d Manne [zu]{13} [ine]{14} [gseit]{12}: «[Wieso]{15} [sueched ir]{16} [dä, wo läbt]{17,18}, [bi]{19} [de Tote]{20,21}?",
 "LUK.24.6": "[Er isch]{2} [nöd]{1} [da]{3}, [sondern]{4} [er isch uferweckt worde]{5}. [Dänked dra]{6}, [wien]{7} [er]{8} [zu öi]{9} [gredt hät]{8}, [won er]{11} [no]{10} [in]{12} [Galiläa]{13,14} [gsii isch]{11}",
 "LUK.24.7": "[und gseit hät]{1}: ‹[De Mänschesohn]{2-5} [mues]{7} [i]{9} [d Händ]{10} [vo sündige]{12} [Mänsche]{11} [usgliferet]{8} und{13} [gchrüüziget wärde]{14} und{15} [am dritte]{16,17} [Tag]{18} [uferstaa]{19}.›» ~6(ὅτι leitet di direkt Red ii)",
 "LUK.24.8": "Und{1} [si händ sich]{2} [a sini]{3,5} [Wort]{4} [erinneret]{2}.",
 "LUK.24.9": "Und{1} [si sind]{2} [vom]{3,4} [Grab]{5} [zruggchoo]{2} und [händ]{6} [das]{7} [alles]{8} [de Elf]{9,10} und{11} [allne]{12} [andere]{13,14} [verzellt]{6}.",
 "LUK.24.10": "[Es sind]{1} [aber]{2} [d Maria]{5} [vo Magdala]{3,4} und{6} [d Johanna]{7} und{8} [d Maria]{9}, [d Mueter vom Jakobus]{10,11}, und{12} [di andere]{13,14} [mit]{15} [ine]{16} [gsii]{1}; [die händ]{17} [das]{21} [de Apostel]{18-20} [verzellt]{17}.",
 "LUK.24.11": "Und{1} [die]{9} [Wort]{7,8} [sind]{2} [ine]{3,4} [vorchoo]{2} [wie]{5} [leers Gschwätz]{6}, und{10} [si händ]{11} [ine]{12} [nöd glaubt]{11}.",
 "LUK.24.12": "[De Petrus]{1,3} [isch]{4} [aber]{2} [ufgstande]{4} und [isch]{5} [zum]{6,7} [Grab]{8} [grännt]{5}; und{9} [er hät sich voreböigt]{10} und [gseht]{11} [nur]{14} [d Liinetüecher]{12,13}; und{15} [er isch]{16} [heigange]{17,18}, [voll Stuune]{19} [über das]{20}, wo [gscheh isch]{21}.",
 "LUK.24.13": "Und{1} [lueg]{2}, [zwei]{3} [vo]{4} [ine]{5} [sind]{10} [am gliiche]{6-8} [Tag]{9} [underwägs gsii]{11} [zu]{12} [eme Dorf]{13} [mit Name]{19,20} [Emmaus]{21}, [sächzg]{16} [Stadie]{15} [vo]{17} [Jerusalem]{18} [ewäg]{14}.",
 "LUK.24.14": "Und{1} [si]{2} [händ]{3} [mitenand]{4,5} [über]{6} [all]{7} [das]{8,10} [gredt]{3}, wo [gscheh isch]{9}.",
 "LUK.24.15": "Und{1} [während]{3,4} [si]{6} [eso gredt]{5} und{7} [sich bsproche händ]{8}, [da]{9} [isch]{12} [Jesus]{11} [sälber]{10} [dezuechoo]{12} und [isch]{13} [mit ine]{14} [gange]{13}. ~2(ἐγένετο «es isch gsii»: Erzählformle innerhalb vom Abschnitt; nöd eigens widergää)",
 "LUK.24.16": "[Aber]{2} [iri]{1,4} [Auge]{3} [sind ghalte worde]{5}, [eso dass]{6} si [en]{9} [nöd]{7} [erchännt händ]{8}.",
 "LUK.24.17": "[Er hät]{1} [aber]{2} [zu]{3} [ine]{4} [gseit]{1}: «[Was]{5} [sind das]{6,8} [für Wort]{7}, [wo]{9} ir [underwägs]{13} [mitenand]{11,12} [wächsled]{10}?» Und{14} [si sind]{15} [truurig]{16} [staa blibe]{15}.",
 "LUK.24.18": "[Eine]{3} [mit Name]{4} [Kleopas]{5} [hät]{1} [aber]{2} [gantwortet]{1} und [zuen]{7} [em]{8} [gseit]{6}: «[Bisch du]{9} [als einzige]{10} [frömd]{11} z [Jerusalem]{12} und{13} [häsch]{15} [nöd]{14} [erfahre]{15}, [was]{16} [deet]{18,19} [i]{20} [dene]{21,23} [Täg]{22} [gscheh isch]{17}?»",
 "LUK.24.19": "Und{1} [er hät]{2} [zu ine]{3} [gseit]{2}: «[Was dänn]{4}?» [Si]{5} [händ]{7} [aber]{6} [zuen em]{8} [gseit]{7}: «[Das]{9} [mit]{10} [Jesus]{11} [vo Nazaret]{12,13}, [won]{14} [en Prophet]{16,17} [gsii isch]{15}, [mächtig]{18} [i]{19} [Tat]{20} und{21} [Wort]{22} [vor]{23} [Gott]{24,25} und{26} [em ganze]{27,28} [Volk]{29},",
 "LUK.24.20": "[und]{2} [wien]{1} [en]{4} [d Hoheprieschter]{5,6} und{7} [öisi]{10} [füerende Manne]{8,9} [zum]{11} [Todesurteil]{12,13} [usgliferet]{3} und{14} [en]{16} [gchrüüziget händ]{15}.",
 "LUK.24.21": "[Mir]{1} [händ]{3} [aber]{2} [ghofft]{3}, [dass]{4} [er]{5} [dä seig]{6}, [wo]{7} [Israel]{10,11} [söll]{8} [erlöse]{9}. [Aber]{12} [zu]{15} [all däm]{16,17} [chunnt]{13} [no]{14} [dezue]{13}: [Es isch]{21} [hüt]{19} [scho de dritt]{18} [Tag]{20}, [sit]{22,23} [das]{24} [gscheh isch]{25}.",
 "LUK.24.22": "[Zuedem]{1} [händ]{7} [öis]{8} [au]{2} [es paar]{4} [Fraue]{3} [us]{5} [öisem Chreis]{6} [in Ufregig versetzt]{7}; [si sind]{9} [früe am Morge]{10} [bim]{11,12} [Grab]{13} [gsii]{9}",
 "LUK.24.23": "und{1} [händ]{3} [sin]{4,6} [Liib]{5} [nöd]{2} [gfunde]{3}; [si sind choo]{7} und [händ gseit]{8}, [si hebed]{12} [sogar]{9} [en Erschiinig]{10} [vo Ängel]{11} [gseh]{12}, [wo]{13} [säged]{14}, [er]{15} [läbi]{16}.",
 "LUK.24.24": "Und{1} [es paar]{3} [vo de Öise]{4-6} [sind]{2} [zum]{7,8} [Grab]{9} [gange]{2} und{10} [händ s]{11} [eso]{12} [gfunde]{11}, [wie]{13} [s au]{14} [d Fraue]{15,16} [gseit händ]{17}; [aber]{19} [ihn]{18} [händ s]{21} [nöd]{20} [gseh]{21}.»",
 "LUK.24.25": "Und{1} [er]{2} [hät]{3} [zu]{4} [ine]{5} [gseit]{3}: «[Wie unverständig]{6,7} sind ir und{8} [wie langsam]{9} [im]{10} [Herz]{11}, [a]{14} [all das]{15} [z glaube]{12,13}, [was]{16} [d Prophete]{18,19} [gseit händ]{17}!",
 "LUK.24.26": "[Hät]{3} [de Christus]{5,6} [das]{2} [nöd]{1} [müese]{3} [liide]{4} und{7} [i]{9} [sini]{10,12} [Herrlichkeit]{11} [iigaa]{8}?»",
 "LUK.24.27": "Und{1} [er hät]{2} [bim]{3} [Mose]{4} und{5} [bi]{6} [allne]{7} [Prophete]{8,9} [aagfange]{2} und [ine]{11} [usgleit]{10}, [was]{16} [i]{12} [allne]{13} [Schrifte]{14,15} [über]{17} [ihn sälber]{18} staat.",
 "LUK.24.28": "Und{1} [si sind]{2} [nöch]{3} [zum]{4} [Dorf]{5} [choo]{2}, [wo si häre]{6} [underwägs gsii sind]{7}, und{8} [er]{9} [hät tue]{10}, [wie wänn er]{12} [wiiter]{11} [wett gaa]{12}.",
 "LUK.24.29": "Und{1} [si händ]{2} [en]{3} [drängt]{2} [und gseit]{4}: «[Bliib]{5} [bi]{6} [öis]{7}, [dänn]{8} [es gaat]{11} [gäge]{9} [Abig]{10}, und{12} [de Tag]{15,16} [hät sich]{13} [scho]{14} [gneigt]{13}!» Und{17} [er isch ine gange]{18}, [zum]{19} [bi]{21} [ine]{22} [z bliibe]{20}.",
 "LUK.24.30": "Und{1} [won]{3,4} [er]{6} [mit]{7} [ine]{8} [am Tisch gläge isch]{5}, [hät er]{9} [s Brot]{10,11} [gnoo]{9}, [de Lobpriis gsproche]{12}, [s broche]{14} und{13} [ine]{16} [gää]{15}. ~2(ἐγένετο «es isch gsii»: Erzählformle innerhalb vom Abschnitt; nöd eigens widergää)",
 "LUK.24.31": "[Dänn]{2} [sind]{3} [ine]{1} [d Auge]{4,5} [ufgange]{3}, und{6} [si händ]{7} [en]{8} [erchännt]{7}; und{9} [er]{10} [isch]{12} [für]{13} [si]{14} [unsichtbar]{11} [worde]{12}.",
 "LUK.24.32": "Und{1} [si händ]{2} [zunenand]{3,4} [gseit]{2}: «[Hät]{9,10} [nöd]{5} [öises]{6,8} [Herz]{7} [in]{11} [öis]{12} [brännt]{9,10}, [won]{13} [er]{14} [uf]{16} [em Wäg]{17,18} [mit öis]{15} [gredt hät]{14}, [won]{19} [er]{20} [öis]{21} [d Schrifte]{22,23} [ufgschlosse hät]{20}?»",
 "LUK.24.33": "Und{1} [si sind]{2} [no i de gliiche]{3,4} [Stund]{5} [ufbroche]{2} und [sind]{6} [uf]{7} [Jerusalem]{8} [zruggchehrt]{6}. Und{9} [si händ]{10} [d Elf]{12,13} und{14} [iri Gfährte]{15-17} [versammlet]{11} [aatroffe]{10},",
 "LUK.24.34": "[wo gseit händ]{1}: «[De Herr]{5,6} [isch]{4} [würkli]{3} [uferweckt worde]{4} und{7} [isch]{8} [em Simon]{9} [erschine]{8}!» ~2(ὅτι leitet di direkt Red ii)",
 "LUK.24.35": "Und{1} [si]{2} [händ verzellt]{3}, [was]{4} [uf]{5} [em Wäg]{6,7} gscheh isch, und{8} [wie]{9} [si]{11} en [erchännt händ]{10} [bim]{12,13} [Bräche]{14} [vom Brot]{15,16}.",
 "LUK.24.36": "[Während]{4} [si]{3} [aber]{2} [devo]{1} [gredt händ]{4}, [isch]{6} [er sälber]{5} [zmitzt]{7,8} [under ine]{9} [gstande]{6}.",
 "LUK.24.37": "[Si sind]{1} [aber]{2} [verschrocke]{1} und{3} [händ Angscht überchoo]{4,5} und [händ gmeint]{6}, [si gsäched]{8} [en Geischt]{7}.",
 "LUK.24.38": "Und{1} [er hät]{2} [zu ine]{3} [gseit]{2}: «[Wieso]{4} [sind ir]{6} [eso verstört]{5}, und{7} [wieso]{8,9} [stiiged]{11} [Zwiifel]{10} [i]{12} [öiem]{13,15} [Herz]{14} [uuf]{11}?",
 "LUK.24.39": "[Lueged]{1} [mini]{2,4} [Händ]{3} und{5} [mini]{6,8} [Füess]{7} [aa]{1}, [dass]{9} [ich]{10} s [sälber]{12} [bi]{11}! [Tasted]{13} [mich]{14} [aa]{13} und{15} [lueged]{16}, [dänn]{17} [en Geischt]{18} [hät]{23} [keis]{22} [Fleisch]{19} und{20} [Chnoche]{21}, [wie]{24} [ir gsehnd]{26}, [dass ich]{25} [si han]{27}.»",
 "LUK.24.40": "Und{1} [won er]{3} [das]{2} [gseit hät]{3}, [hät er]{4} [ine]{5} [d Händ]{6,7} und{8} [d Füess]{9,10} [zeigt]{4}.",
 "LUK.24.41": "Wo [si]{4} [aber]{2} [vor]{5} [Fröid]{6,7} [no]{1} [nöd händ chöne glaube]{3} und{8} [gstuunet händ]{9}, [hät er]{10} [zu ine]{11} [gseit]{10}: «[Händ ir]{12} [da]{15} [öppis]{13} [z ässe]{14}?»",
 "LUK.24.42": "[Dänn]{2} [händ]{3} [s]{1} [em]{4} [es Stuck]{7} [brate]{6} [Fisch]{5} [gää]{3}.",
 "LUK.24.43": "Und{1} [er hät s gnoo]{2} und [vor]{3} [ine]{4} [gässe]{5}.",
 "LUK.24.44": "[Er hät]{1} [aber]{2} [zu]{3} [ine]{4} [gseit]{1}: «[Das]{5} sind [mini]{6,8} [Wort]{7}, [wo]{9} [ich]{10} [zu]{11} [öi]{12} [gseit han]{10}, [wo ich]{14} [no]{13} [bi]{15} [öi]{16} [gsii bi]{14}: ‹[Alles]{20} [mues]{18} [erfüllt wärde]{19}, [was]{21} [im]{23,24} [Gsetz]{25} [vom Mose]{26} und{27} [i de Prophete]{28} und{29} [i de Psalme]{30} [über]{31} [mich]{32} [gschribe staat]{22}.›» ~17(ὅτι leitet de Inhalt vo de Wort ii)",
 "LUK.24.45": "[Dänn]{1} [hät er]{2} [ine]{3} [de Verstand]{4,5} [ufgmacht]{2}, [dass]{6} si [d Schrifte]{8,9} [verstönd]{7}.",
 "LUK.24.46": "Und{1} [er hät]{2} [zu ine]{3} [gseit]{2}: «[Eso]{5} [staat s gschribe]{6}: [De Christus]{8,9} [wird liide]{7} und{10} [am dritte]{14,15} [Tag]{16} [vo]{12} [de Tote]{13} [uferstaa]{11}, ~4(ὅτι leitet di direkt Red ii)",
 "LUK.24.47": "und{1} [i]{3} [sim]{4,6} [Name]{5} [wird]{2} [Umkehr]{7} und{8} [Vergäbig]{9} [vo de Sünde]{10} [verchündet]{2} [under]{11} [allne]{12} [Völker]{13,14} – [aagfange]{15} [z]{16} [Jerusalem]{17}.",
 "LUK.24.48": "[Ir]{1} [sind]{2} [Züüge]{3} [defür]{4}.",
 "LUK.24.49": "Und{1} [lueged]{2}, [ich]{3} [schicke]{4} [uf]{10} [öi]{11} [d Verheissig]{5,6} [vo mim]{7,9} [Vatter]{8}. [Bliibed]{14} [ir]{12} [aber]{13} [i]{15} [de Stadt]{16,17}, [bis]{18,19} [ir]{20} [mit Chraft]{23} [us]{21} [de Höchi]{22} [aagleit wärded]{20}.»",
 "LUK.24.50": "[Er hät]{1} [si]{3} [aber]{2} [usegfüert]{1} [bis]{4} [i d Nöchi vo]{5} [Betanie]{6}; und{7} [er hät]{8} [sini]{9,11} [Händ]{10} [ufghebt]{8} und [si]{13} [gsägnet]{12}.",
 "LUK.24.51": "Und{1} [während]{3,4} [er]{6} [si]{7} [gsägnet hät]{5}, [isch er]{8} [vo]{9} [ine]{10} [gschide]{8} und{11} [isch]{12} [in]{13} [Himmel]{14,15} [ufetreit worde]{12}. ~2(ἐγένετο «es isch gsii»: Erzählformle innerhalb vom Abschnitt; nöd eigens widergää)",
 "LUK.24.52": "Und{1} [si]{2} [sind]{3} vor [ihm]{4} [abegchnület]{3} und [sind]{5} [mit]{8} [grosser]{10} [Fröid]{9} [uf]{6} [Jerusalem]{7} [zruggchehrt]{5},",
 "LUK.24.53": "und{1} [si sind]{2} [di ganz Ziit]{3,4} [im]{5,6} [Tempel]{7} [gsii]{2} und [händ]{8} [Gott]{9,10} [globt]{8}.",
}

GRUND_PARA = "παραδίδωμι heisst «übergeben, ausliefern» und ist durchgehend so wiedergegeben"
KLAMMER = ("Der SBLGNT setzt diese Worte in eckige Klammern [ ] und kennzeichnet sie damit als textkritisch unsicher; "
           "Westcott-Hort setzt sie in Doppelklammern ⟦ ⟧. Die Klammern stehen nicht im Übersetzungstext (siehe Hinweise).")

# (Stelle, Zieltext, Art, griechisch, wörtlicher, weitere Möglichkeiten, Begründung)
DEC_DE = [
 ('LUK.22.5', 'Silber', 'literal', 'ἀργύριον', None, ['Geld'], 'ἀργύριον «Silber», Geld in Silbermünzen; wie [[MRK.14.11]]; die Summe nennt nur Matthäus ([[MAT.26.15]]). ἀργύριον einheitlich: Einzahl «Silber», Mehrzahl ἀργύρια «Silberstücke» ([[MAT.26.15]]). Damaliger Münzname im Text, Wert in der Erklärung (Entscheid Andi Neck 2026-10-26).'),
 ("LUK.22.1", "Das Fest der Ungesäuerten Brote", "adapted", "ἡ ἑορτὴ τῶν ἀζύμων", "das Fest der Ungesäuerten", ["das Fest der Mazzot"], "τὰ ἄζυμα («die ungesäuerten [Brote]») ist der Name des siebentägigen Festes, das an das Passa anschliesst ([[LEV.23.5]]–[[LEV.23.6]]). Lukas setzt beides gleich («das Passa genannt wird»)."),
 ("LUK.22.2", "beseitigen könnten", "literal", "ἀνέλωσιν", None, ["töten könnten"], "ἀναιρέω: aus dem Weg räumen, töten. Dasselbe Verb steht in [[LUK.23.32]] («hingerichtet zu werden»)."),
 ("LUK.22.3", "fuhr der Satan in Judas", "literal", "Εἰσῆλθεν δὲ Σατανᾶς εἰς Ἰούδαν", "ging der Satan in Judas hinein", None, "Lukas deutet die Tat des Judas als Werk des Satans; vgl. [[LUK.4.13]], wo der Teufel «bis zu gelegener Zeit» von Jesus ablässt, und [[JHN.13.27]]."),
 ("LUK.22.4", "Hauptleuten", "interpretive", "στρατηγοῖς", None, ["Befehlshabern der Tempelwache", "Offizieren"], "Gemeint sind wohl die Befehlshaber der Tempelwache, wie [[LUK.22.52]] ausdrücklich sagt."),
 ("LUK.22.4", "ausliefern könnte", "literal", "παραδῷ", None, ["verraten könnte"], GRUND_PARA + ": für Judas ([[LUK.22.21]], [[LUK.22.22]], [[LUK.22.48]]), für Pilatus ([[LUK.23.25]]), für die Hohepriester ([[LUK.24.20]]) und in der Leidensansage ([[LUK.24.7]]). «Verraten» ist die vertraute Wiedergabe bei Judas."),
 ("LUK.22.6", "abseits der Menge", "interpretive", "ἄτερ ὄχλου", "ohne Menge", ["ohne Aufsehen", "ohne dass die Menge dabei ist"], "Judas sucht eine Gelegenheit, bei der das Volk nicht dabei ist (vgl. die Furcht vor dem Volk in [[LUK.22.2]])."),
 ("LUK.22.7", "das Passalamm", "interpretive", "τὸ πάσχα", "das Passa", None, "πάσχα bezeichnet das Fest, das Mahl und das Lamm. Mit θύω («schlachten, opfern») ist das Lamm gemeint (vgl. [[EXO.12.6]])."),
 ("LUK.22.8", "das Passamahl", "interpretive", "τὸ πάσχα", "das Passa", None, "Hier und in [[LUK.22.11]], [[LUK.22.13]] und [[LUK.22.15]] ist mit πάσχα das Mahl gemeint."),
 ("LUK.22.10", "ein Mann", "adapted", "ἄνθρωπος", "ein Mensch", None, "ἄνθρωπος heisst allgemein «Mensch»; das männliche Partizip βαστάζων zeigt, dass ein Mann gemeint ist."),
 ("LUK.22.11", "sagt dem Herrn des Hauses", "adapted", "ἐρεῖτε τῷ οἰκοδεσπότῃ τῆς οἰκίας", "ihr werdet dem Hausherrn des Hauses sagen", None, "Das Futur steht hier als Anweisung; die doppelte Nennung des Hauses ist zusammengezogen."),
 ("LUK.22.11", "Gastraum", "literal", "κατάλυμα", None, ["Unterkunft", "Herberge"], "Dasselbe Wort steht in [[LUK.2.7]]."),
 ("LUK.22.12", "Obersaal", "literal", "ἀνάγαιον", None, ["Raum im Obergeschoss"], None),
 ("LUK.22.14", "legte er sich zu Tisch", "literal", "ἀνέπεσεν", None, ["setzte er sich zu Tisch"], "Bei festlichen Mahlzeiten lag man auf Polstern um den Tisch. Ebenso [[LUK.22.27]] und [[LUK.24.30]]."),
 ("LUK.22.15", "Ich habe mich sehr danach gesehnt", "adapted", "Ἐπιθυμίᾳ ἐπεθύμησα", "Mit Sehnsucht habe ich mich gesehnt", None, "Die Verdopplung von Nomen und Verb gleichen Stamms ist eine semitisch geprägte Verstärkung."),
 ("LUK.22.16", "gewiss nicht", "literal", "οὐ μὴ", None, None, "Die doppelte Verneinung οὐ μή ist nachdrücklich: «gewiss nicht, keinesfalls». Ebenso [[LUK.22.18]], [[LUK.22.67]] und [[LUK.22.68]]."),
 ("LUK.22.16", "bis es im Reich Gottes erfüllt wird", "literal", "ἕως ὅτου πληρωθῇ ἐν τῇ βασιλείᾳ τοῦ θεοῦ", None, None, "Subjekt von πληρωθῇ ist das Passa: Es findet seine Erfüllung im Reich Gottes."),
 ("LUK.22.17", "einen Becher", "literal", "ποτήριον", None, ["einen Kelch"], "Lukas erzählt von einem Becher vor dem Brot; der Becher nach dem Mahl ([[LUK.22.20]]) steht in den Worten, die der SBLGNT in eckige Klammern setzt (siehe [[LUK.22.19]]). Vgl. die Abfolge Brot – Becher nach dem Mahl in [[1CO.11.23]]–[[1CO.11.25]]."),
 ("LUK.22.17", "sprach das Dankgebet", "adapted", "εὐχαριστήσας", "dankte", None, "Ebenso [[LUK.22.19]]."),
 ("LUK.22.19", "Das ist mein Leib", "literal", "Τοῦτό ἐστιν τὸ σῶμά μου", None, None, "Wörtlich belassen. Wie das «ist» zu verstehen ist (Gleichsetzung, Zeichen, Vergegenwärtigung), beantworten die kirchlichen Lehrtraditionen unterschiedlich; die Übersetzung entscheidet das nicht."),
 ("LUK.22.19", "der für euch gegeben wird", "literal", "τὸ ὑπὲρ ὑμῶν διδόμενον", None, None, "Von hier bis zum Ende von [[LUK.22.20]]: " + KLAMMER + " Nach den CNTR-Transkriptionen fehlen die Worte in 05 (Codex Bezae), wo der Vers mit «mein Leib» endet und [[LUK.22.20]] fehlt; 01, 02, 03, 032 und 𝔓75 haben sie, 04 ist hier nur teilweise erhalten. Der kürzere Text kennt nur den Becher vor dem Brot ([[LUK.22.17]]). Ob die längere Fassung ursprünglich ist oder nach [[1CO.11.24]]–[[1CO.11.25]] ergänzt wurde, ist umstritten; viele heutige Ausgaben (Treg, NA28, RP) drucken sie ohne Einschränkung."),
 ("LUK.22.19", "zur Erinnerung an mich", "adapted", "εἰς τὴν ἐμὴν ἀνάμνησιν", "zu meinem Gedächtnis", None, "ἀνάμνησις ist das vergegenwärtigende Gedenken (vgl. [[1CO.11.24]])."),
 ("LUK.22.20", "nahm er", "adapted", "ὡσαύτως", "Und den Becher ebenso", None, "Das Verb fehlt im Griechischen und ist aus [[LUK.22.19]] ergänzt."),
 ("LUK.22.20", "der neue Bund in meinem Blut", "literal", "ἡ καινὴ διαθήκη ἐν τῷ αἵματί μου", None, None, "Nimmt den «neuen Bund» aus [[JER.31.31]] auf; so auch [[1CO.11.25]]. διαθήκη ist Gottes verbindliche Zusage und Ordnung, nicht «Testament» im Sinn eines letzten Willens."),
 ("LUK.22.20", "das für euch vergossen wird", "literal", "τὸ ὑπὲρ ὑμῶν ἐκχυννόμενον", None, None, "Das Partizip steht im Nominativ und passt grammatisch zu «Becher»; dem Sinn nach ist das Blut gemeint."),
 ("LUK.22.22", "der Menschensohn", "traditional", "ὁ υἱὸς τοῦ ἀνθρώπου", "der Sohn des Menschen", ["der Mensch"], "«Sohn eines Menschen» heisst hebräisch und aramäisch einfach «Mensch». Bei Jesus ist es eine Selbstbezeichnung, oft mit Anklang an [[DAN.7.13]]. Ebenso [[LUK.22.48]], [[LUK.22.69]] und [[LUK.24.7]]."),
 ("LUK.22.22", "wie es bestimmt ist", "literal", "κατὰ τὸ ὡρισμένον", "nach dem Bestimmten", None, "Das Passiv lässt Gott als den Bestimmenden erkennen, ohne ihn zu nennen."),
 ("LUK.22.24", "als der Grösste", "adapted", "μείζων", "grösser", None, "Der Komparativ steht hier für den Superlativ. Ebenso [[LUK.22.26]]."),
 ("LUK.22.25", "der Völker", "interpretive", "τῶν ἐθνῶν", None, ["der Heiden", "der Nationen"], "ἔθνη sind die nichtjüdischen Völker. Ebenso [[LUK.24.47]]."),
 ("LUK.22.25", "lassen sich Wohltäter nennen", "interpretive", "εὐεργέται καλοῦνται", "werden Wohltäter genannt", None, "εὐεργέτης («Wohltäter») war ein Ehrentitel hellenistischer Herrscher und Stifter. Die Form kann passiv («werden genannt») oder medial («lassen sich nennen») verstanden werden."),
 ("LUK.22.26", "Bei euch aber nicht so", "adapted", "ὑμεῖς δὲ οὐχ οὕτως", "Ihr aber nicht so", None, "Der griechische Satz ist verkürzt."),
 ("LUK.22.27", "zu Tisch liegt", "literal", "ἀνακείμενος", None, ["zu Tisch sitzt"], "Vgl. [[LUK.22.14]]."),
 ("LUK.22.28", "Prüfungen", "interpretive", "πειρασμοῖς", None, ["Versuchungen", "Anfechtungen"], "Dasselbe Wort wie «Versuchung» in [[LUK.22.40]] und [[LUK.22.46]]."),
 ("LUK.22.29", "übertrage", "interpretive", "διατίθεμαι", None, ["vermache", "bestimme"], "διατίθεμαι heisst «verfügen, (testamentarisch) vermachen, festsetzen»; verwandt mit διαθήκη «Bund» ([[LUK.22.20]]). Ebenso «übertragen hat» (διέθετο)."),
 ("LUK.22.29", "die Königsherrschaft", "interpretive", "βασιλείαν", "eine Königsherrschaft", ["ein Reich", "das Königtum"], "βασιλεία meint die Königsherrschaft und den Bereich, in dem sie gilt; in [[LUK.22.30]] ist es mit «Reich» wiedergegeben."),
 ("LUK.22.31", "euch für sich gefordert", "literal", "ἐξῃτήσατο ὑμᾶς", None, None, "ὑμᾶς steht im Plural: Der Satan fordert alle Jünger. In [[LUK.22.32]] spricht Jesus Simon allein an (Singular)."),
 ("LUK.22.31", "zu sieben", "literal", "σινιάσαι", None, None, "Bild vom Getreidesieb, in dem geschüttelt und getrennt wird."),
 ("LUK.22.32", "umgekehrt bist", "interpretive", "ἐπιστρέψας", None, ["zurückgekehrt bist", "dich bekehrt hast"], "ἐπιστρέφω: sich umwenden, zurückkehren, umkehren."),
 ("LUK.22.34", "geleugnet hast, mich zu kennen", "adapted", "με ἀπαρνήσῃ εἰδέναι", "mich verleugnen wirst zu kennen", None, "Das Futur ist nach «bis» mit dem Perfekt wiedergegeben."),
 ("LUK.22.34", "Der Hahn", "adapted", "ἀλέκτωρ", "ein Hahn", None, None),
 ("LUK.22.36", "keines", "interpretive", "ὁ μὴ ἔχων", None, ["kein Schwert"], "Ein Objekt fehlt: Gemeint sein kann, wer keinen Geldbeutel und keine Tasche hat, oder wer kein Schwert hat."),
 ("LUK.22.36", "ein Schwert kaufen", "literal", "ἀγορασάτω μάχαιραν", None, None, "Ob die Aufforderung wörtlich gemeint ist oder bildlich die kommende Bedrängnis ankündigt, ist umstritten; vgl. [[LUK.22.38]] und [[LUK.22.49]]–[[LUK.22.51]]."),
 ("LUK.22.37", "Und er wurde zu den Gesetzlosen gerechnet", "literal", "Καὶ μετὰ ἀνόμων ἐλογίσθη", None, None, "Zitat aus [[ISA.53.12]]."),
 ("LUK.22.37", "was über mich gesagt ist", "adapted", "τὸ περὶ ἐμοῦ", "das über mich", ["was mich betrifft"], "«gesagt» ist ergänzt; gemeint ist wohl das Schriftwort über ihn."),
 ("LUK.22.37", "geht in Erfüllung", "interpretive", "τέλος ἔχει", "hat ein Ende", ["kommt ans Ziel", "geht zu Ende"], "τέλος ist Ende und Ziel; die Wendung kann «wird vollendet» oder «ist am Ende» heissen."),
 ("LUK.22.38", "Es ist genug", "interpretive", "Ἱκανόν ἐστιν", None, ["Das reicht", "Genug davon!"], "Die Antwort kann die zwei Schwerter für ausreichend erklären oder das Gespräch abbrechen."),
 ("LUK.22.40", "Versuchung", "interpretive", "πειρασμόν", None, ["Prüfung", "Anfechtung"], "πειρασμός heisst «Versuchung» und «Prüfung» (vgl. das Vaterunser, [[LUK.11.4]]). Ebenso [[LUK.22.46]]."),
 ("LUK.22.42", "Becher", "literal", "ποτήριον", None, ["Kelch"], "Bild für das zugemessene Geschick, in der Schrift auch für Gottes Gericht (vgl. [[ISA.51.17]])."),
 ("LUK.22.43", "Da erschien ihm ein Engel vom Himmel", "literal", "ὤφθη δὲ αὐτῷ ἄγγελος ἀπʼ οὐρανοῦ", None, None, "Der SBLGNT druckt [[LUK.22.43]]–[[LUK.22.44]] ohne Klammern; Westcott-Hort setzt die beiden Verse in Doppelklammern ⟦ ⟧, Treg, NA28 und RP haben sie (SBLGNT-Apparat; im Projekt nicht als Variantenstelle importiert). Nach den CNTR-Transkriptionen stehen sie in 01 und 05 und fehlen in 02, 03, 032 und 𝔓75; 04 ist hier nicht erhalten. Ob sie ursprünglich sind und später ausgelassen wurden oder früh ergänzt, ist umstritten."),
 ("LUK.22.44", "Todesangst", "interpretive", "ἀγωνίᾳ", None, ["Angst", "Ringen", "Kampf"], "ἀγωνία ist der angespannte Kampf, die Angst vor einer Entscheidung."),
 ("LUK.22.44", "wie Blutstropfen", "literal", "ὡσεὶ θρόμβοι αἵματος", None, ["wie Blutklumpen"], "Ein Vergleich: Der Schweiss fiel «wie» Blutstropfen (θρόμβος: Klumpen, dicker Tropfen). Ob der Schweiss mit Blut vermischt war, sagt der Text nicht."),
 ("LUK.22.49", "seine Begleiter", "adapted", "οἱ περὶ αὐτὸν", "die um ihn", None, None),
 ("LUK.22.49", "sollen wir", "adapted", "εἰ πατάξομεν", "ob wir schlagen werden", None, "εἰ leitet hier eine direkte Frage ein; das Futur fragt nach dem, was geschehen soll."),
 ("LUK.22.50", "Knecht", "traditional", "δοῦλον", "Sklaven", ["Diener"], None),
 ("LUK.22.51", "Lasst ab! Nicht weiter!", "interpretive", "Ἐᾶτε ἕως τούτου", "Lasst bis hierher!", ["Hört auf damit!", "Lasst mich so weit gewähren!"], "Die knappe Wendung kann den Jüngern Einhalt gebieten oder die Häscher bitten, ihn noch gewähren zu lassen, damit er den Knecht heilen kann. Die Übersetzung versteht sie als Einhalt an die Jünger."),
 ("LUK.22.52", "Hauptleuten des Tempels", "literal", "στρατηγοὺς τοῦ ἱεροῦ", None, ["Befehlshabern der Tempelwache"], None),
 ("LUK.22.52", "Räuber", "interpretive", "λῃστὴν", None, ["Banditen", "Aufständischen"], "λῃστής bezeichnet im 1. Jahrhundert oft bewaffnete Banden und Aufständische, nicht nur Diebe."),
 ("LUK.22.52", "Knüppeln", "literal", "ξύλων", "Hölzern", ["Stöcken"], None),
 ("LUK.22.56", "Feuer", "adapted", "φῶς", "Licht", ["Feuerschein"], "Gemeint ist das Feuer im Hof ([[LUK.22.55]])."),
 ("LUK.22.56", "Magd", "literal", "παιδίσκη", None, ["Dienerin", "Sklavin"], None),
 ("LUK.22.58", "Mensch", "literal", "Ἄνθρωπε", None, ["Mann"], "Schroffe Anrede. Ebenso [[LUK.22.60]]."),
 ("LUK.22.61", "der Herr", "literal", "ὁ κύριος", None, None, "Lukas nennt Jesus im Erzähltext öfter «der Herr»."),
 ("LUK.22.63", "die ihn bewachten", "interpretive", "οἱ συνέχοντες αὐτὸν", None, None, "Im SBLGNT steht nur αὐτόν «ihn». Weil zuletzt von Petrus die Rede war, ist der Bezug grammatisch offen; dem Sinn nach ist Jesus gemeint. RP schreibt τὸν Ἰησοῦν."),
 ("LUK.22.64", "Weissage", "literal", "Προφήτευσον", None, ["Prophezeie"], "Mit verbundenen Augen soll Jesus als Prophet erraten, wer ihn geschlagen hat."),
 ("LUK.22.65", "lästernd", "literal", "βλασφημοῦντες", None, ["schmähend"], "βλασφημέω: schmähen, lästern."),
 ("LUK.22.66", "Ältestenrat", "literal", "πρεσβυτέριον", None, ["Rat der Ältesten"], None),
 ("LUK.22.66", "Hohen Rat", "traditional", "συνέδριον", None, ["Synedrium", "Ratsversammlung"], "Das jüdische Ratsgremium in Jerusalem."),
 ("LUK.22.67", "der Christus", "traditional", "ὁ χριστός", None, ["der Messias", "der Gesalbte"], "χριστός übersetzt hebräisch māšîaḥ «Gesalbter». Ebenso [[LUK.23.2]], [[LUK.23.35]], [[LUK.23.39]], [[LUK.24.26]] und [[LUK.24.46]]."),
 ("LUK.22.69", "zur Rechten der Macht Gottes", "literal", "ἐκ δεξιῶν τῆς δυνάμεως τοῦ θεοῦ", None, None, "Nimmt [[PSA.110.1]] auf."),
 ("LUK.22.70", "Ihr sagt, dass ich es bin", "interpretive", "Ὑμεῖς λέγετε ὅτι ἐγώ εἰμι", None, ["Ihr sagt es, denn ich bin es", "Ihr sagt es: Ich bin es"], "ὅτι kann «dass» oder «denn» heissen. Die Antwort ist zurückhaltend; der Rat versteht sie als Bekenntnis ([[LUK.22.71]])."),
 ("LUK.23.2", "aufwiegelt", "interpretive", "διαστρέφοντα", None, ["verführt", "in die Irre führt"], "διαστρέφω: verdrehen, abbringen, aufhetzen."),
 ("LUK.23.2", "dem Kaiser", "traditional", "Καίσαρι", "Caesar", None, "Gemeint ist der römische Kaiser; vgl. [[LUK.20.22]]–[[LUK.20.25]]."),
 ("LUK.23.2", "Christus, ein König", "literal", "χριστὸν βασιλέα", None, ["der Christus, ein König", "ein gesalbter König"], "Die Ankläger übersetzen den Titel «Christus» für Pilatus in einen politischen Anspruch."),
 ("LUK.23.3", "Du sagst es", "literal", "Σὺ λέγεις", None, ["Das sagst du"], "Eine zurückhaltende Antwort; ob sie eher Zustimmung oder Abstand ausdrückt, wird verschieden gedeutet."),
 ("LUK.23.4", "keine Schuld", "interpretive", "Οὐδὲν αἴτιον", None, ["keinen Grund zur Anklage"], "αἴτιον: Ursache, Grund zur Anklage. Ebenso [[LUK.23.14]] und [[LUK.23.22]]."),
 ("LUK.23.4", "den Menschenmengen", "literal", "τοὺς ὄχλους", None, ["der Menge"], OCHLOI_DE + " Ebenso [[LUK.23.48]]."),
 ("LUK.23.7", "Herodes", "literal", "Ἡρῴδου", None, None, "Herodes Antipas, Landesfürst von Galiläa (vgl. [[LUK.3.1]], [[LUK.9.7]]–[[LUK.9.9]], [[LUK.13.31]]); er war zum Fest in Jerusalem."),
 ("LUK.23.7", "schickte er", "interpretive", "ἀνέπεμψεν", None, ["überstellte er"], "ἀναπέμπω: an die zuständige Stelle senden, auch «zurückschicken» ([[LUK.23.11]], [[LUK.23.15]])."),
 ("LUK.23.8", "Zeichen", "literal", "σημεῖον", None, ["Wunder"], None),
 ("LUK.23.11", "ein prächtiges Gewand", "literal", "ἐσθῆτα λαμπρὰν", None, ["ein glänzendes Gewand"], "λαμπρός: glänzend, hell; ein Gewand wie für einen König, zum Spott."),
 ("LUK.23.13", "die führenden Männer", "adapted", "τοὺς ἄρχοντας", "die Herrschenden", ["die Oberen", "die Ratsherren"], "Wohl die führenden Mitglieder des Rates. Ebenso [[LUK.23.35]] und [[LUK.24.20]]."),
 ("LUK.23.16", "züchtigen lassen", "interpretive", "παιδεύσας", "nachdem ich ihn gezüchtigt habe", ["auspeitschen lassen"], "παιδεύω «erziehen, züchtigen» meint hier wohl eine Prügelstrafe als Warnung. «Lassen» ist ergänzt, weil Pilatus sie nicht selbst vollzieht. Ebenso [[LUK.23.22]]."),
 ("LUK.23.18", "Weg mit dem", "adapted", "Αἶρε τοῦτον", "Nimm diesen weg", None, None),
 ("LUK.23.23", "Geschrei", "adapted", "φωναῖς φωναὶ", "Stimmen", None, None),
 ("LUK.23.26", "Simon aus Kyrene", "literal", "Σίμωνά τινα Κυρηναῖον", "einen gewissen Simon, einen Kyrenäer", None, "Kyrene: Stadt in Nordafrika (im heutigen Libyen) mit jüdischer Gemeinde."),
 ("LUK.23.27", "sich an die Brust schlugen", "adapted", "ἐκόπτοντο", "sich schlugen", None, "Trauergebärde."),
 ("LUK.23.29", "Selig", "traditional", "Μακάριαι", None, ["Glücklich", "Wohl"], None),
 ("LUK.23.30", "Fallt auf uns", "literal", "Πέσετε ἐφʼ ἡμᾶς", None, None, "Zitat aus [[HOS.10.8]]."),
 ("LUK.23.31", "am grünen Holz", "interpretive", "ἐν τῷ ὑγρῷ ξύλῳ", "am feuchten Holz", None, "Sprichwortartiges Bild: Wenn schon dem frischen Holz so etwas geschieht, wie viel mehr dem dürren. Wer mit dem grünen und wer mit dem dürren Holz gemeint ist und wer «sie» sind, wird verschieden gedeutet."),
 ("LUK.23.32", "zwei andere, Verbrecher", "adapted", "ἕτεροι κακοῦργοι δύο", "andere Verbrecher, zwei", None, "Das Komma verhindert, dass «andere Verbrecher» Jesus selbst als Verbrecher einordnet; grammatisch ist beides möglich."),
 ("LUK.23.33", "Schädel", "literal", "Κρανίον", None, None, "Lukas gebraucht das griechische Wort Κρανίον «Schädel» als Ortsnamen; den aramäischen Namen nennt er nicht."),
 ("LUK.23.34", "Vater, vergib ihnen", "literal", "Πάτερ, ἄφες αὐτοῖς", None, None, "Die Bitte steht im SBLGNT im Text, in WH in Doppelklammern ⟦ ⟧; siehe Alternative."),
 ("LUK.23.34", "warfen Lose", "literal", "ἔβαλον κλήρους", None, ["losten"], "Klingt an [[PSA.22.18]] an."),
 ("LUK.23.35", "der Christus Gottes", "literal", "ὁ χριστὸς τοῦ θεοῦ", None, None, "Vgl. das Bekenntnis des Petrus in [[LUK.9.20]]."),
 ("LUK.23.35", "der Erwählte", "literal", "ὁ ἐκλεκτός", None, None, "Vgl. [[LUK.9.35]] und [[ISA.42.1]]."),
 ("LUK.23.36", "Essig", "traditional", "ὄξος", None, ["sauren Wein"], "Billiger, saurer Wein, ein übliches Getränk von Soldaten; klingt an [[PSA.69.21]] an."),
 ("LUK.23.38", "Das ist der König der Juden", "adapted", "Ὁ βασιλεὺς τῶν Ἰουδαίων οὗτος", "Der König der Juden ist dieser", None, None),
 ("LUK.23.41", "Und bei uns geschieht es zwar zu Recht", "adapted", "καὶ ἡμεῖς μὲν δικαίως", "Und wir zwar zu Recht", None, "Der griechische Satz ist verkürzt."),
 ("LUK.23.41", "was unsere Taten verdienen", "adapted", "ἄξια ὧν ἐπράξαμεν", "Angemessenes für das, was wir getan haben", None, None),
 ("LUK.23.42", "mit deiner Königsherrschaft", "interpretive", "ἐν τῇ βασιλείᾳ σου", "in deiner Königsherrschaft", ["als König", "in dein Reich"], "Mit ἐν verbunden meint die Wendung wohl das Kommen als König. WH und NA28 lesen εἰς τὴν βασιλείαν «in dein Reich» (siehe Alternative)."),
 ("LUK.23.43", "Heute wirst du", "interpretive", "σήμερον", None, ["Ich sage dir heute: Du wirst"], "Die Handschriften setzen keine Satzzeichen. Fast alle Übersetzungen beziehen σήμερον auf das Folgende; eine Minderheitsdeutung zieht es zu «ich sage dir»."),
 ("LUK.23.43", "Paradies", "literal", "παραδείσῳ", None, None, "παράδεισος (aus dem Persischen: umfriedeter Garten) bezeichnet in der griechischen Bibel den Garten Eden ([[GEN.2.8]]) und im Judentum der Zeit auch den Ort der Gerechten nach dem Tod."),
 ("LUK.23.44", "die sechste Stunde", "literal", "ὥρα ἕκτη", None, ["zwölf Uhr"], "Die Stunden wurden ab Sonnenaufgang gezählt: etwa Mittag; die neunte Stunde ist etwa drei Uhr nachmittags."),
 ("LUK.23.44", "Land", "interpretive", "γῆν", None, ["Erde"], None),
 ("LUK.23.45", "weil die Sonne ihren Schein verlor", "interpretive", "τοῦ ἡλίου ἐκλιπόντος", "als die Sonne ausblieb", ["weil sich die Sonne verfinsterte"], "ἐκλείπω heisst «ausbleiben, aufhören» (daher «Eklipse»). Eine Sonnenfinsternis im astronomischen Sinn ist zur Passazeit bei Vollmond nicht möglich; wie Lukas das Wort meint, ist umstritten. Der Partizipialsatz kann begründend oder begleitend verstanden werden. Siehe Alternative."),
 ("LUK.23.45", "Der Vorhang des Tempels", "literal", "τὸ καταπέτασμα τοῦ ναοῦ", None, None, "ναός ist das Tempelhaus; welcher Vorhang gemeint ist, sagt Lukas nicht."),
 ("LUK.23.46", "Vater, in deine Hände übergebe ich meinen Geist", "literal", "Πάτερ, εἰς χεῖράς σου παρατίθεμαι τὸ πνεῦμά μου", None, ["Vater, in deine Hände befehle ich meinen Geist"], "Nach [[PSA.31.5]], mit der Anrede «Vater»."),
 ("LUK.23.46", "verschied er", "traditional", "ἐξέπνευσεν", "hauchte er aus", ["starb er"], None),
 ("LUK.23.47", "Hauptmann", "traditional", "ἑκατοντάρχης", None, ["Zenturio"], "Offizier über eine Hundertschaft."),
 ("LUK.23.47", "gerecht", "interpretive", "δίκαιος", None, ["unschuldig"], "δίκαιος heisst «gerecht»; nach den Unschuldserklärungen ([[LUK.23.4]], [[LUK.23.14]], [[LUK.23.22]], [[LUK.23.41]]) schwingt «unschuldig» mit."),
 ("LUK.23.48", "schlugen sich an die Brust", "literal", "τύπτοντες τὰ στήθη", None, None, "Gebärde der Trauer und Reue (vgl. [[LUK.18.13]])."),
 ("LUK.23.50", "Ratsmitglied", "interpretive", "βουλευτὴς", None, ["Ratsherr"], "Wohl Mitglied des Hohen Rates."),
 ("LUK.23.51", "in Judäa", "interpretive", "τῶν Ἰουδαίων", "der Juden", ["der Judäer"], "Ἰουδαῖοι bezeichnet hier das Land der Judäer."),
 ("LUK.23.54", "Rüsttag", "literal", "ἡμέρα παρασκευῆς", "Tag der Vorbereitung", ["Freitag"], "Der Tag der Vorbereitung auf den Sabbat."),
 ("LUK.23.54", "der Sabbat brach an", "interpretive", "σάββατον ἐπέφωσκεν", "der Sabbat leuchtete auf", None, "ἐπιφώσκω heisst eigentlich «aufleuchten, dämmern»; hier vom Beginn des Sabbats am Abend gebraucht (der jüdische Tag beginnt mit dem Abend)."),
 ("LUK.23.56", "Duftstoffe", "literal", "ἀρώματα", None, ["wohlriechende Kräuter", "Gewürze"], "Ebenso [[LUK.24.1]]."),
 ("LUK.23.56", "nach dem Gebot", "literal", "κατὰ τὴν ἐντολήν", None, None, "Vgl. [[EXO.20.10]]."),
 ("LUK.24.1", "Am ersten Tag der Woche", "literal", "τῇ μιᾷ τῶν σαββάτων", "am ersten der Sabbate", None, "σάββατα heisst auch «Woche»; gemeint ist der Tag nach dem Sabbat."),
 ("LUK.24.4", "Und während", "adapted", "καὶ ἐγένετο ἐν τῷ", "Und es geschah, während", None, EGEN_DE),
 ("LUK.24.4", "zwei Männer", "literal", "ἄνδρες δύο", None, ["zwei Engel"], "Der Erzähler nennt sie Männer; in [[LUK.24.23]] heissen sie Engel."),
 ("LUK.24.5", "die Männer", "adapted", "εἶπαν", "sie sagten", None, "Das Subjekt ist ergänzt, damit klar ist, wer spricht."),
 ("LUK.24.5", "den Lebenden", "literal", "τὸν ζῶντα", None, None, None),
 ("LUK.24.6", "er ist auferweckt worden", "literal", "ἠγέρθη", None, ["er ist auferstanden"], "Passiv von ἐγείρω «aufwecken»: Gott ist der Handelnde. Ebenso [[LUK.24.34]]; in [[LUK.24.7]] und [[LUK.24.46]] steht ἀναστῆναι «auferstehen»."),
 ("LUK.24.10", "Maria aus Magdala", "interpretive", "ἡ Μαγδαληνὴ Μαρία", "die Magdalenerin Maria", ["Maria Magdalena"], "Herkunftsbezeichnung nach dem Ort Magdala am See Gennesaret."),
 ("LUK.24.10", "die Mutter des Jakobus", "interpretive", "ἡ Ἰακώβου", "die des Jakobus", None, "«Mutter» ist ergänzt; die Beziehung zu Jakobus nennt der Text nicht ausdrücklich."),
 ("LUK.24.11", "leeres Gerede", "literal", "λῆρος", None, ["Geschwätz", "Unsinn"], None),
 ("LUK.24.12", "sieht", "literal", "βλέπει", None, None, "Historisches Präsens, beibehalten."),
 ("LUK.24.12", "nach Hause", "interpretive", "πρὸς αὑτὸν", None, ["staunte bei sich"], "πρὸς αὑτόν kann zu «ging weg» gehören («zu sich nach Hause») oder zu «staunend» («bei sich»)."),
 ("LUK.24.12", "die Leinentücher", "literal", "τὰ ὀθόνια", None, ["die Leinenbinden"], None),
 ("LUK.24.13", "sechzig Stadien", "literal", "σταδίους ἑξήκοντα", None, ["gut elf Kilometer"], "Ein Stadion misst etwa 185 Meter. In der CNTR-Transkription von 01 steht «hundertsechzig» (ἑκατὸν ἑξήκοντα); der SBLGNT-Apparat verzeichnet die Stelle nicht. Die Lage von Emmaus ist umstritten."),
 ("LUK.24.16", "wurden gehalten", "literal", "ἐκρατοῦντο", None, ["waren wie verschlossen"], "Passiv; wer sie hält, sagt der Text nicht. Vgl. [[LUK.24.31]]."),
 ("LUK.24.18", "Bist du als Einziger fremd in Jerusalem", "interpretive", "Σὺ μόνος παροικεῖς Ἰερουσαλὴμ", "Wohnst du allein als Fremder in Jerusalem", ["Bist du der einzige Fremde in Jerusalem"], "παροικέω: als Fremder wohnen, sich aufhalten."),
 ("LUK.24.19", "von Nazaret", "adapted", "τοῦ Ναζαρηνοῦ", "dem Nazarener", None, None),
 ("LUK.24.19", "ein Prophet", "literal", "ἀνὴρ προφήτης", "ein Mann, ein Prophet", None, None),
 ("LUK.24.21", "erlösen", "literal", "λυτροῦσθαι", None, ["befreien", "loskaufen"], "λυτρόω: gegen Lösegeld freikaufen, befreien; vgl. die Erwartung in [[LUK.1.68]] und [[LUK.2.38]]."),
 ("LUK.24.21", "Aber zu alledem kommt noch hinzu", "adapted", "ἀλλά γε καὶ σὺν πᾶσιν τούτοις", "Aber doch auch mit all diesem", None, "Das Subjekt von ἄγει («es/er führt [den dritten Tag]») ist unbestimmt; wiedergegeben mit «Es ist»."),
 ("LUK.24.25", "Wie unverständig seid ihr", "adapted", "Ὦ ἀνόητοι", "O ihr Unverständigen", None, None),
 ("LUK.24.26", "Musste", "literal", "ἔδει", None, None, "δεῖ / ἔδει «es ist nötig» drückt bei Lukas den Plan Gottes aus (vgl. [[LUK.24.7]], [[LUK.24.44]])."),
 ("LUK.24.26", "Herrlichkeit", "literal", "δόξαν", None, None, None),
 ("LUK.24.27", "bei Mose und bei allen Propheten", "literal", "ἀπὸ Μωϋσέως καὶ ἀπὸ πάντων τῶν προφητῶν", None, None, "«Mose» steht für die fünf Bücher Mose."),
 ("LUK.24.30", "sprach den Lobpreis", "interpretive", "εὐλόγησεν", "segnete", ["sprach den Segen"], "εὐλογέω entspricht dem jüdischen Tischsegen, der Gott über dem Brot preist."),
 ("LUK.24.34", "Simon erschienen", "literal", "ὤφθη Σίμωνι", None, None, "Vgl. [[1CO.15.5]]."),
 ("LUK.24.35", "beim Brechen des Brotes", "literal", "ἐν τῇ κλάσει τοῦ ἄρτου", None, None, "Vgl. [[ACT.2.42]]."),
 ("LUK.24.37", "einen Geist", "interpretive", "πνεῦμα", None, ["ein Gespenst"], "Gemeint ist ein Totengeist ohne Leib. Ebenso [[LUK.24.39]]."),
 ("LUK.24.40", "Und als er das gesagt hatte", "literal", "καὶ τοῦτο εἰπὼν", None, None, "[[LUK.24.40]]: " + KLAMMER + " Nach den CNTR-Transkriptionen fehlt der Vers in 05; 01, 02, 03, 032 und 𝔓75 haben ihn."),
 ("LUK.24.41", "vor Freude noch nicht glauben konnten", "adapted", "ἀπιστούντων αὐτῶν ἀπὸ τῆς χαρᾶς", "als sie vor Freude noch ungläubig waren", None, None),
 ("LUK.24.44", "im Gesetz des Mose und in den Propheten und in den Psalmen", "literal", "ἐν τῷ νόμῳ Μωϋσέως καὶ προφήταις καὶ ψαλμοῖς", None, None, "Die Dreiteilung erinnert an die Teile der hebräischen Bibel (Tora, Propheten, Schriften); die Psalmen stehen hier wohl für die Schriften."),
 ("LUK.24.46", "wird leiden", "adapted", "παθεῖν", "dass der Christus leidet", None, "Die Infinitive in [[LUK.24.46]]–[[LUK.24.47]] hängen von «so steht es geschrieben» ab; das Deutsche gibt sie mit dem Futur wieder."),
 ("LUK.24.47", "Umkehr", "literal", "μετάνοιαν", None, ["Busse", "Sinnesänderung"], None),
 ("LUK.24.47", "angefangen in Jerusalem", "interpretive", "ἀρξάμενοι ἀπὸ Ἰερουσαλήμ", "anfangend von Jerusalem", None, "Das Partizip steht im Plural («ihr, anfangend») und bezieht sich wohl auf die Jünger als Zeugen ([[LUK.24.48]])."),
 ("LUK.24.49", "die Verheissung meines Vaters", "literal", "τὴν ἐπαγγελίαν τοῦ πατρός μου", None, None, "Vgl. [[ACT.1.4]]–[[ACT.1.5]] und [[ACT.2.33]], wo sie auf den Heiligen Geist bezogen wird."),
 ("LUK.24.49", "mit Kraft aus der Höhe bekleidet werdet", "literal", "ἐνδύσησθε ἐξ ὕψους δύναμιν", None, None, "«Die Höhe» umschreibt den Himmel bzw. Gott."),
 ("LUK.24.50", "bis in die Nähe von Betanien", "interpretive", "ἕως πρὸς Βηθανίαν", "bis gegen Betanien", ["bis nach Betanien"], None),
 ("LUK.24.51", "wurde in den Himmel emporgehoben", "literal", "ἀνεφέρετο εἰς τὸν οὐρανόν", "wurde in den Himmel hinaufgetragen", None, "Diese Worte: " + KLAMMER + " Nach den CNTR-Transkriptionen fehlen sie in 01 und 05; 02, 03, 04, 032 und 𝔓75 haben sie."),
 ("LUK.24.52", "fielen vor ihm nieder", "interpretive", "προσκυνήσαντες αὐτὸν", None, ["beteten ihn an", "huldigten ihm"], "Diese Worte: " + KLAMMER + " Nach den CNTR-Transkriptionen fehlen sie in 05; 01, 02, 03, 04, 032 und 𝔓75 haben sie."),
 ("LUK.24.53", "priesen", "interpretive", "εὐλογοῦντες", "segneten", ["lobten"], None),
]

DEC_GSW = [
 ('LUK.22.5', 'Silber', 'literal', 'ἀργύριον', None, ['Gäld'], 'ἀργύριον «Silber», Gäld i Silbermünze; wie [[MRK.14.11]]; d Summe nännt nu de Matthäus ([[MAT.26.15]]). ἀργύριον einheitlich: Einzahl «Silber», Mehrzahl ἀργύρια «Silberstück» ([[MAT.26.15]]). Damalige Münzname im Text, de Wärt i de Erklärig (Entscheid Andi Neck 2026-10-26).'),
 ("LUK.22.1", "S Fäscht vo de ungsüürete Brot", "adapted", "ἡ ἑορτὴ τῶν ἀζύμων", "s Fäscht vo de Ungsüürete", None, "Name vom sibetägige Fäscht, wo as Passa aaschlüsst ([[LEV.23.5]]–[[LEV.23.6]]); de Lukas setzt beides gliich."),
 ("LUK.22.3", "isch de Satan i de Judas gfahre", "literal", "Εἰσῆλθεν δὲ Σατανᾶς εἰς Ἰούδαν", None, None, "Vgl. [[LUK.4.13]] und [[JHN.13.27]]."),
 ("LUK.22.4", "Hauptlüüt", "interpretive", "στρατηγοῖς", None, ["Kommandante vo de Tempelwach"], "Wohl d Kommandante vo de Tempelwach ([[LUK.22.52]])."),
 ("LUK.22.4", "uslifere", "literal", "παραδῷ", None, ["verrate"], "παραδίδωμι heisst «übergää, uslifere» und isch überall eso widergää ([[LUK.22.48]], [[LUK.23.25]], [[LUK.24.7]], [[LUK.24.20]])."),
 ("LUK.22.8", "s Passamahl", "interpretive", "τὸ πάσχα", "s Passa", None, "πάσχα isch s Fäscht, s Mahl und s Lamm; da s Mahl."),
 ("LUK.22.14", "hät er sich a Tisch gleit", "literal", "ἀνέπεσεν", None, ["hät er sich a Tisch gsetzt"], "Bi fäschtliche Mahlziite isch me uf Polschter um de Tisch gläge."),
 ("LUK.22.15", "Ich han mich fescht dra gsehnt", "adapted", "Ἐπιθυμίᾳ ἐπεθύμησα", "Mit Sehnsucht han ich mich gsehnt", None, None),
 ("LUK.22.17", "s Dankgebätt gsproche", "adapted", "εὐχαριστήσας", "dankt", None, None),
 ("LUK.22.19", "Das isch min Liib", "literal", "Τοῦτό ἐστιν τὸ σῶμά μου", None, None, "Wörtlich bhalte. Wie s «isch» z verstaa isch, beantwortet di kirchliche Lehrtraditione verschide; d Übersetzig entscheidet das nöd."),
 ("LUK.22.19", "wo für öi gää wird", "literal", "τὸ ὑπὲρ ὑμῶν διδόμενον", None, None, "Vo da bis am Änd vo [[LUK.22.20]] staat de Text im SBLGNT i eckige Klammere [ ], bi Westcott-Hort i Doppelklammere ⟦ ⟧. Nach de CNTR-Transkriptione fehlt er i 05 (Codex Bezae); 01, 02, 03, 032 und 𝔓75 händ en. D Klammere stönd nöd im Übersetzigstext (lueg d Hiiwiis)."),
 ("LUK.22.19", "zur Erinnerig a mich", "adapted", "εἰς τὴν ἐμὴν ἀνάμνησιν", "zu mim Gedächtnis", None, None),
 ("LUK.22.20", "de nöi Bund i mim Bluet", "literal", "ἡ καινὴ διαθήκη ἐν τῷ αἵματί μου", None, None, "Nimmt de «nöi Bund» us [[JER.31.31]] uuf; vgl. [[1CO.11.25]]."),
 ("LUK.22.22", "de Mänschesohn", "traditional", "ὁ υἱὸς τοῦ ἀνθρώπου", "de Sohn vom Mänsch", ["de Mänsch"], "Bi Jesus e Bezeichnig für sich sälber, mit Aaklang a [[DAN.7.13]]."),
 ("LUK.22.22", "won en usliferet", "adapted", "διʼ οὗ παραδίδοται", "dur dä er usgliferet wird", None, "S Passiv isch i de Mundart aktiv widergää."),
 ("LUK.22.25", "lönd sich Wohltäter nänne", "interpretive", "εὐεργέται καλοῦνται", "wärded Wohltäter gnännt", None, "«Wohltäter» isch en Ehretitel vo hellenistische Herrscher gsii."),
 ("LUK.22.29", "d Chönigsherrschaft", "interpretive", "βασιλείαν", None, ["es Riich"], None),
 ("LUK.22.31", "sibe", "literal", "σινιάσαι", None, None, "«Öi» staat im Plural: alli Jünger; i [[LUK.22.32]] redt Jesus nu de Simon aa."),
 ("LUK.22.34", "De Güggel", "adapted", "ἀλέκτωρ", "en Hahn", None, None),
 ("LUK.22.37", "das, wo über mich gseit isch", "adapted", "τὸ περὶ ἐμοῦ", "das über mich", None, "«gseit» isch ergänzt; gmeint isch wohl s Schriftwort über ihn."),
 ("LUK.22.37", "gaat in Erfüllig", "interpretive", "τέλος ἔχει", "hät es Änd", ["chunnt as Ziil"], None),
 ("LUK.22.38", "Es isch gnueg", "interpretive", "Ἱκανόν ἐστιν", None, ["Das längt", "Gnueg devo!"], "Cha d zwei Schwärter als gnueg erchläre oder s Gspröch abbräche."),
 ("LUK.22.40", "Versuechig", "interpretive", "πειρασμόν", None, ["Prüefig"], None),
 ("LUK.22.43", "Dänn isch em en Ängel vom Himmel erschine", "literal", "ὤφθη δὲ αὐτῷ ἄγγελος ἀπʼ οὐρανοῦ", None, None, "[[LUK.22.43]]–[[LUK.22.44]] stönd im SBLGNT ohni Klammere, bi Westcott-Hort i Doppelklammere ⟦ ⟧. Nach de CNTR-Transkriptione stönd d Vers in 01 und 05 und fehled in 02, 03, 032 und 𝔓75."),
 ("LUK.22.44", "wie Bluetstropfe", "literal", "ὡσεὶ θρόμβοι αἵματος", None, None, "En Vergliich: de Schweiss isch «wie» Bluetstropfe gfalle."),
 ("LUK.22.51", "Höred uuf! Nöd wiiter!", "interpretive", "Ἐᾶτε ἕως τούτου", "Lönd bis da häre!", ["Lönd mich no so wiit mache!"], "Di churz Wändig cha de Jünger Halt gebiete oder d Häscher bitte, en no la z mache."),
 ("LUK.22.52", "en Röiber", "interpretive", "λῃστὴν", None, ["en Bandit", "en Ufständische"], None),
 ("LUK.22.56", "Füür", "adapted", "φῶς", "Liecht", None, None),
 ("LUK.22.63", "won en bewacht händ", "interpretive", "οἱ συνέχοντες αὐτὸν", None, None, "Im Griechische staat nur «en»; gmeint isch Jesus."),
 ("LUK.22.70", "Ir säged, dass ich s bi", "interpretive", "Ὑμεῖς λέγετε ὅτι ἐγώ εἰμι", None, ["Ir säged s, dänn ich bi s"], "ὅτι cha «dass» oder «dänn» heisse."),
 ("LUK.23.2", "Christus, en Chönig", "literal", "χριστὸν βασιλέα", None, ["de Christus, en Chönig"], None),
 ("LUK.23.3", "Du seisch es", "literal", "Σὺ λέγεις", None, None, None),
 ("LUK.23.15", "er hät nüüt gmacht, wo de Tod verdient", "adapted", "οὐδὲν ἄξιον θανάτου ἐστὶν πεπραγμένον αὐτῷ", "nüüt, wo de Tod wärt isch, isch vo ihm gmacht worde", None, "S Passiv isch i de Mundart aktiv widergää."),
 ("LUK.23.16", "Ich laa en also züchtige", "interpretive", "παιδεύσας", "nachdem ich en züchtiget han", ["Ich laa en also uspiitsche"], "«Laa» isch ergänzt, wil de Pilatus d Straf nöd sälber vollzieht. Gliich i [[LUK.23.22]]."),
 ("LUK.23.33", "Schädel", "literal", "Κρανίον", None, None, "De Lukas bruucht s griechisch Wort für «Schädel» als Ortsname."),
 ("LUK.23.34", "Vatter, vergib ine", "literal", "Πάτερ, ἄφες αὐτοῖς", None, None, "D Bitt staat im SBLGNT im Text, bi WH i Doppelklammere ⟦ ⟧; lueg d Alternative."),
 ("LUK.23.41", "Und bi öis gscheht s zwar zrächt", "adapted", "καὶ ἡμεῖς μὲν δικαίως", "Und mir zwar zrächt", None, None),
 ("LUK.23.42", "mit dinere Chönigsherrschaft", "interpretive", "ἐν τῇ βασιλείᾳ σου", "i dinere Chönigsherrschaft", ["i dis Riich"], "WH und NA28 läsed εἰς τὴν βασιλείαν «i dis Riich» (lueg d Alternative)."),
 ("LUK.23.43", "Hüt bisch du", "interpretive", "σήμερον", None, ["Ich säge dir hüt: Du bisch"], "D Handschrifte händ kei Satzzeiche; fascht alli beziehnd σήμερον uf das, wo nachechunnt."),
 ("LUK.23.45", "wil d Sunne ire Schii verlore hät", "interpretive", "τοῦ ἡλίου ἐκλιπόντος", "wo d Sunne usbliben isch", ["wil sich d Sunne verdunklet hät"], "ἐκλείπω heisst «usbliibe, ufhöre». Lueg d Alternative."),
 ("LUK.23.46", "isch er gstorbe", "adapted", "ἐξέπνευσεν", "hät er usghuucht", None, None),
 ("LUK.23.47", "grächt", "interpretive", "δίκαιος", None, ["unschuldig"], None),
 ("LUK.23.54", "Rüschttag", "literal", "ἡμέρα παρασκευῆς", "Tag vo de Vorbereitig", ["Friitig"], None),
 ("LUK.24.4", "Und während", "adapted", "καὶ ἐγένετο ἐν τῷ", "Und es isch gsii, während", None, EGEN_GSW),
 ("LUK.24.6", "er isch uferweckt worde", "literal", "ἠγέρθη", None, ["er isch uferstande"], "Passiv: Gott weckt uuf. Gliich i [[LUK.24.34]]."),
 ("LUK.24.10", "d Mueter vom Jakobus", "interpretive", "ἡ Ἰακώβου", "di vom Jakobus", None, "«Mueter» isch ergänzt."),
 ("LUK.24.12", "heigange", "interpretive", "ἀπῆλθεν πρὸς αὑτὸν", None, ["isch wäggange und hät bi sich gstuunet"], "πρὸς αὑτόν cha zu «isch gange» oder zu «stuune» ghöre."),
 ("LUK.24.13", "sächzg Stadie", "literal", "σταδίους ἑξήκοντα", None, ["guet elf Kilometer"], "Es Stadion isch öppe 185 Meter. I de CNTR-Transkription vo 01 staat «hundertsächzg»."),
 ("LUK.24.30", "de Lobpriis gsproche", "interpretive", "εὐλόγησεν", "hät gsägnet", None, None),
 ("LUK.24.35", "wie si en erchännt händ", "adapted", "ὡς ἐγνώσθη αὐτοῖς", "wien er vo ine erchännt worde isch", None, "S Passiv isch i de Mundart aktiv widergää."),
 ("LUK.24.37", "en Geischt", "interpretive", "πνεῦμα", None, ["es Gspängscht"], None),
 ("LUK.24.40", "Und won er das gseit hät", "literal", "καὶ τοῦτο εἰπὼν", None, None, "De Vers staat im SBLGNT i eckige Klammere [ ], bi WH i Doppelklammere ⟦ ⟧; nach de CNTR-Transkriptione fehlt er i 05."),
 ("LUK.24.46", "wird liide", "adapted", "παθεῖν", "dass de Christus liidet", None, None),
 ("LUK.24.47", "Umkehr", "literal", "μετάνοιαν", None, ["Buess"], None),
 ("LUK.24.51", "in Himmel ufetreit worde", "literal", "ἀνεφέρετο εἰς τὸν οὐρανόν", None, None, "Di Wort stönd im SBLGNT i eckige Klammere [ ], bi WH i Doppelklammere ⟦ ⟧; nach de CNTR-Transkriptione fehled si in 01 und 05."),
 ("LUK.24.52", "sind vor ihm abegchnület", "interpretive", "προσκυνήσαντες αὐτὸν", None, ["händ en aabbättet"], "Di Wort stönd im SBLGNT i eckige Klammere [ ], bi WH i Doppelklammere ⟦ ⟧; nach de CNTR-Transkriptione fehled si in 05."),
]

# (Lesart, Stelle, von de, zu de, von gsw, zu gsw, Wirkung, Hinweis de, Hinweis gsw, Wortlaute de, Wortlaute gsw,
#  Entstehung de, Entstehung gsw). Handschriftenangaben aus data/witness-readings (maschinelle Zuordnung) bzw. aus den
#  CNTR-Transkriptionen in data/witness-texts; wo die automatische Zuordnung offensichtlich fehlgeht (Zusätze, eigene
#  Verse), stützen sich die Angaben auf die Transkriptionen selbst und sagen das.
AUTO = "Laut der automatischen Zuordnung"
AUTO_G = "Nach de automatische Zueornig"
TRANS = "Nach den CNTR-Transkriptionen"
TRANS_G = "Nach de CNTR-Transkriptione"
ALTS = [
 ("VAR-SBLGNTAPP-LUK-022-031-01:R2", "LUK.22.31", "Simon, Simon", "Der Herr aber sagte: «Simon, Simon",
  "Simon, Simon", "De Herr aber hät gseit: «Simon, Simon", "gering",
  "Mit einer eigenen Redeeinleitung; der Wechsel vom Rangstreit zu Simon wird so markiert.",
  "Mit ere eigete Redeiileitig; de Wächsel vom Striit zum Simon wird eso markiert.",
  {"R1": [("Σίμων Σίμων", "Simon, Simon", None)], "R2": [("Εἶπεν δὲ ὁ κύριος· Σίμων Σίμων", "Der Herr aber sagte: Simon, Simon", "mit Redeeinleitung")]},
  {"R1": [("Σίμων Σίμων", "Simon, Simon", None)], "R2": [("Εἶπεν δὲ ὁ κύριος· Σίμων Σίμων", "De Herr aber hät gseit: Simon, Simon", "mit Redeiileitig")]},
  ["Die Einleitung kann ergänzt worden sein, um den Neueinsatz der Rede zu kennzeichnen.",
   AUTO + " und nach den CNTR-Transkriptionen haben 01 (mit nur einmal «Simon»), 02, 05 und 032 die Einleitung, 03 und 𝔓75 nicht."],
  ["D Iileitig cha ergänzt worde sii, zum de Nöiaasatz vo de Red z zeige.",
   AUTO_G + " händ 01, 02, 05 und 032 d Iileitig, 03 und 𝔓75 nöd."]),
 ("VAR-SBLGNTAPP-LUK-022-064-01:R2", "LUK.22.64", "verbanden ihm die Augen und fragten", "verbanden ihm die Augen, schlugen ihn ins Gesicht und fragten ihn",
  "händ em d Auge verbunde und gfröget", "händ em d Auge verbunde, en is Gsicht gschlage und en gfröget", "gering",
  "Mit Zusatz: Sie schlagen ihn ins Gesicht.", "Mit Zuesatz: Si schlönd en is Gsicht.",
  {"R1": [("αὐτὸν ἐπηρώτων", "fragten ihn", None)], "R2": [("αὐτὸν ἔτυπτον αὐτοῦ τὸ πρόσωπον καὶ ἐπηρώτων αὐτόν", "schlugen ihn ins Gesicht und fragten ihn", "mit Zusatz")]},
  {"R1": [("αὐτὸν ἐπηρώτων", "händ en gfröget", None)], "R2": [("αὐτὸν ἔτυπτον αὐτοῦ τὸ πρόσωπον καὶ ἐπηρώτων αὐτόν", "händ en is Gsicht gschlage und en gfröget", "mit Zuesatz")]},
  ["Der Zusatz macht die Frage «Wer hat dich geschlagen?» anschaulicher; vgl. [[MRK.14.65]].",
   TRANS + " haben 02 und 032 den Zusatz, 05 eine ähnliche Fassung; 01, 03 und 𝔓75 haben ihn nicht."],
  ["De Zuesatz macht d Frag «Wär hät dich gschlage?» aaschaulicher.",
   TRANS_G + " händ 02 und 032 de Zuesatz, 05 en ähnlichi Fassig; 01, 03 und 𝔓75 nöd."]),
 ("VAR-SBLGNTAPP-LUK-022-068-02:R2", "LUK.22.68", "werdet ihr gewiss nicht antworten", "werdet ihr mir gewiss nicht antworten oder mich freilassen",
  "antworted ir sicher nöd", "antworted ir mir sicher nöd und lönd mich au nöd frei", "gering",
  "Mit dem Zusatz «oder mich freilassen».", "Mit em Zuesatz «oder mich freilaa».",
  {"R1": [("ἀποκριθῆτε", "antworten", "WH, NA28")], "R2": [("ἀποκριθῆτέ μοι ἢ ἀπολύσητε", "mir antworten oder mich freilassen", "Treg, RP")]},
  {"R1": [("ἀποκριθῆτε", "antworte", "WH, NA28")], "R2": [("ἀποκριθῆτέ μοι ἢ ἀπολύσητε", "mir antworte oder mich freilaa", "Treg, RP")]},
  ["Der Zusatz kann den knappen Satz ergänzen oder beim Abschreiben ausgefallen sein.",
   TRANS + " haben 02, 05 und 032 den Zusatz, 01, 03 und 𝔓75 nicht."],
  ["De Zuesatz cha de churz Satz ergänze oder bim Abschriibe usgfalle sii.",
   TRANS_G + " händ 02, 05 und 032 de Zuesatz, 01, 03 und 𝔓75 nöd."]),
 ("VAR-SBLGNTAPP-LUK-023-015-01:R2", "LUK.23.15", "denn er hat ihn zu uns zurückgeschickt", "denn ich habe euch zu ihm geschickt",
  "dänn er hät en zu öis zruggschickt", "dänn ich han öi zuen em gschickt", "mittel",
  "Pilatus begründet anders: Er habe die Ankläger zu Herodes geschickt.", "De Pilatus begründet andersch: Er heb d Ankläger zum Herodes gschickt.",
  {"R1": [("ἀνέπεμψεν γὰρ αὐτὸν πρὸς ἡμᾶς", "denn er hat ihn zu uns zurückgeschickt", "WH, NA28")], "R2": [("ἀνέπεμψα γὰρ ὑμᾶς πρὸς αὐτόν", "denn ich habe euch zu ihm geschickt", "Treg, RP")]},
  {"R1": [("ἀνέπεμψεν γὰρ αὐτὸν πρὸς ἡμᾶς", "dänn er hät en zu öis zruggschickt", "WH, NA28")], "R2": [("ἀνέπεμψα γὰρ ὑμᾶς πρὸς αὐτόν", "dänn ich han öi zuen em gschickt", "Treg, RP")]},
  ["Die beiden Fassungen unterscheiden sich in wenigen Buchstaben (ἀνέπεμψεν/ἀνέπεμψα, αὐτόν/ὑμᾶς, ἡμᾶς/αὐτόν); R1 knüpft an [[LUK.23.11]] an.",
   AUTO + " lesen 01, 03 und 𝔓75 R1, 02, 05 und 032 R2."],
  ["Di beide Fassige underscheided sich i wenige Buechstabe; R1 knüpft a [[LUK.23.11]] aa.",
   AUTO_G + " läsed 01, 03 und 𝔓75 R1, 02, 05 und 032 R2."]),
 ("VAR-SBLGNTAPP-LUK-023-016-01:R2", "LUK.23.16", "freilassen.»", "freilassen.» [17] Er musste ihnen aber zum Fest einen freilassen.",
  "freilaa.»", "freilaa.» [17] Er hät ine aber zum Fäscht müese eine freilaa.", "mittel",
  "Mit dem Zusatz steht ein eigener Vers 23,17, der den Brauch der Freilassung zum Fest erklärt. Im SBLGNT fehlt der Vers; deshalb hat [[LUK.23.17]] hier keinen Text.",
  "Mit em Zuesatz staat en eigene Vers 23,17, wo de Bruuch vo de Freilassig zum Fäscht erchlärt. Im SBLGNT fehlt de Vers; drum hät [[LUK.23.17]] da kein Text.",
  {"R1": [("ἀπολύσω", "(ohne Vers 17)", None)], "R2": [("Ἀνάγκην δὲ εἶχεν ἀπολύειν αὐτοῖς κατὰ ἑορτὴν ἕνα", "Er musste ihnen aber zum Fest einen freilassen.", "Vers 17, RP")]},
  {"R1": [("ἀπολύσω", "(ohni Vers 17)", None)], "R2": [("Ἀνάγκην δὲ εἶχεν ἀπολύειν αὐτοῖς κατὰ ἑορτὴν ἕνα", "Er hät ine aber zum Fäscht müese eine freilaa.", "Vers 17, RP")]},
  ["Der Satz erklärt die Forderung nach Barabbas ([[LUK.23.18]]), die bei Lukas sonst ohne Vorbereitung kommt; ähnliche Angaben stehen in [[MRK.15.6]] und [[MAT.27.15]].",
   TRANS + " steht der Vers in 01 (Erstschrift ἵνα, korrigiert ἕνα), 032 und 05 (in anderer Wortfolge); in 02, 03 und 𝔓75 fehlt er, 04 ist hier nicht erhalten. Die automatische Zuordnung erfasst den eigenen Vers 23,17 nicht und führt alle Zeugen bei R1."],
  ["De Satz erchlärt d Forderig nach em Barabbas ([[LUK.23.18]]); ähnlichi Aagabe stönd i [[MRK.15.6]] und [[MAT.27.15]].",
   TRANS_G + " staat de Vers in 01, 032 und 05 (in andrer Wortfolg); in 02, 03 und 𝔓75 fehlt er. D automatisch Zueornig erfasst de eigene Vers nöd."]),
 ("VAR-SBLGNTAPP-LUK-023-023-01:R2", "LUK.23.23", "ihr Geschrei setzte sich durch", "ihr Geschrei und das der Hohepriester setzte sich durch",
  "ires Gschrei hät sich duregsetzt", "ires Gschrei und das vo de Hoheprieschter hät sich duregsetzt", "gering",
  "Die Hohepriester werden ausdrücklich genannt.", "D Hoheprieschter wärded usdrücklich gnännt.",
  {"R1": [("αὐτῶν", "ihr", "WH, NA28")], "R2": [("αὐτῶν καὶ τῶν ἀρχιερέων", "ihr und das der Hohepriester", "Treg, RP")]},
  {"R1": [("αὐτῶν", "ires", "WH, NA28")], "R2": [("αὐτῶν καὶ τῶν ἀρχιερέων", "ires und das vo de Hoheprieschter", "Treg, RP")]},
  ["Der Zusatz kann verdeutlichen, wer hinter dem Geschrei steht.",
   TRANS + " haben 02, 05 und 032 den Zusatz, 01, 03 und 𝔓75 nicht."],
  ["De Zuesatz cha verdüütliche, wär hinder em Gschrei staat.",
   TRANS_G + " händ 02, 05 und 032 de Zuesatz, 01, 03 und 𝔓75 nöd."]),
 ("VAR-SBLGNTAPP-LUK-023-034-01:R2", "LUK.23.34", "Jesus aber sagte: «Vater, vergib ihnen, denn sie wissen nicht, was sie tun!»", "(fehlt)",
  "Jesus hät aber gseit: «Vatter, vergib ine, dänn si wüssed nöd, was si mached!»", "(fehlt)", "bedeutsam",
  "Ohne die Bitte Jesu um Vergebung für die, die ihn kreuzigen.", "Ohni d Bitt vo Jesus um Vergäbig für die, won en chrüüziged.",
  {"R1": [("ὁ δὲ Ἰησοῦς ἔλεγεν· Πάτερ, ἄφες αὐτοῖς, οὐ γὰρ οἴδασιν τί ποιοῦσιν.", "Jesus aber sagte: Vater, vergib ihnen, denn sie wissen nicht, was sie tun.", "SBLGNT, Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH in Doppelklammern")]},
  {"R1": [("ὁ δὲ Ἰησοῦς ἔλεγεν· Πάτερ, ἄφες αὐτοῖς, οὐ γὰρ οἴδασιν τί ποιοῦσιν.", "Jesus aber hät gseit: Vatter, vergib ine, dänn si wüssed nöd, was si mached.", "SBLGNT, Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH")]},
  ["Erwogen wird beides: dass die Bitte früh ergänzt wurde, oder dass sie gestrichen wurde, etwa weil man nach der Zerstörung Jerusalems eine Vergebung für die Verantwortlichen anstössig fand. Vergleichbar ist die Bitte des Stephanus in [[ACT.7.60]].",
   TRANS + " steht die Bitte in 01, 02 (mit εἶπεν statt ἔλεγεν und ohne «Vater») und 04; sie fehlt in 03, 05, 032 und 𝔓75. Die automatische Zuordnung führt 02 bei R2, weil der Wortlaut dort abweicht."],
  ["Erwoge wird beides: dass d Bitt früe ergänzt oder dass si gstriche worde isch. Vergliichbar isch d Bitt vom Stephanus i [[ACT.7.60]].",
   TRANS_G + " staat d Bitt in 01, 02 (ohni «Vatter») und 04; si fehlt in 03, 05, 032 und 𝔓75."]),
 ("VAR-SBLGNTAPP-LUK-023-038-02:R2", "LUK.23.38", "eine Aufschrift:", "eine Aufschrift in griechischen, lateinischen und hebräischen Buchstaben:",
  "en Ufschrift gsii:", "en Ufschrift gsii i griechische, latiinische und hebräische Buechstabe:", "gering",
  "Mit Angabe der drei Sprachen der Aufschrift.", "Mit de drei Sprache vo de Ufschrift.",
  {"R1": [("αὐτῷ", "über ihm", None)], "R2": [("αὐτῷ γράμμασιν Ἑλληνικοῖς καὶ Ῥωμαϊκοῖς καὶ Ἑβραϊκοῖς Οὗτός ἐστιν", "über ihm in griechischen, lateinischen und hebräischen Buchstaben: Dieser ist", "RP")]},
  {"R1": [("αὐτῷ", "über ihm", None)], "R2": [("αὐτῷ γράμμασιν Ἑλληνικοῖς καὶ Ῥωμαϊκοῖς καὶ Ἑβραϊκοῖς Οὗτός ἐστιν", "über ihm i griechische, latiinische und hebräische Buechstabe: Dä isch", "RP")]},
  ["Die Angabe entspricht [[JHN.19.20]]; Abschreiber haben Paralleltexte oft angeglichen.",
   TRANS + " haben 01, 02, 05 und 032 die Sprachangabe (in unterschiedlicher Form), 03, 04 und 𝔓75 nicht."],
  ["D Aagab entspricht [[JHN.19.20]]; Abschriiber händ Paralleltext oft aaglichen.",
   TRANS_G + " händ 01, 02, 05 und 032 d Sprachaagab, 03, 04 und 𝔓75 nöd."]),
 ("VAR-SBLGNTAPP-LUK-023-042-03:R2", "LUK.23.42", "mit deiner Königsherrschaft kommst", "in dein Reich kommst",
  "mit dinere Chönigsherrschaft chunnsch", "i dis Riich chunnsch", "mittel",
  "Statt vom Kommen als König ist vom Eingehen in das Reich die Rede. Hier folgt der SBLGNT-Text Treg und RP gegen WH und NA28.",
  "Statt vom Choo als Chönig isch vom Iigaa is Riich d Red. Da folgt de SBLGNT-Text em Treg und em RP gäge WH und NA28.",
  {"R1": [("ἐν τῇ βασιλείᾳ", "mit deiner Königsherrschaft", "SBLGNT, Treg, RP")], "R2": [("εἰς τὴν βασιλείαν", "in dein Reich", "WH, NA28")]},
  {"R1": [("ἐν τῇ βασιλείᾳ", "mit dinere Chönigsherrschaft", "SBLGNT, Treg, RP")], "R2": [("εἰς τὴν βασιλείαν", "i dis Riich", "WH, NA28")]},
  ["Die Fassungen setzen verschiedene Vorstellungen voraus: das Kommen Jesu als König oder sein Eingehen in die Herrlichkeit (vgl. [[LUK.24.26]]).",
   AUTO + " lesen 01, 02, 04 und 032 R1, 03 und 𝔓75 R2; 05 hat eine eigene Fassung («am Tag deines Kommens»)."],
  ["D Fassige setzed verschideni Vorstellige voruus: s Choo vo Jesus als Chönig oder s Iigaa i d Herrlichkeit (vgl. [[LUK.24.26]]).",
   AUTO_G + " läsed 01, 02, 04 und 032 R1, 03 und 𝔓75 R2; 05 hät en eigeni Fassig."]),
 ("VAR-SBLGNTAPP-LUK-023-045-01:R2", "LUK.23.45", "weil die Sonne ihren Schein verlor. Der Vorhang des Tempels aber riss", "und die Sonne verfinsterte sich, und der Vorhang des Tempels riss",
  "wil d Sunne ire Schii verlore hät. De Vorhang vom Tempel isch aber", "und d Sunne hät sich verdunklet, und de Vorhang vom Tempel isch", "gering",
  "Ohne das Wort ἐκλείπω, das an eine Sonnenfinsternis denken lässt.", "Ohni s Wort ἐκλείπω, wo a e Sunnefinschternis lat dänke.",
  {"R1": [("τοῦ ἡλίου ἐκλιπόντος, ἐσχίσθη δὲ", "weil die Sonne ihren Schein verlor; es riss aber", "WH, NA28")], "R2": [("καὶ ἐσκοτίσθη ὁ ἥλιος, καὶ ἐσχίσθη", "und die Sonne verfinsterte sich, und es riss", "Treg, RP")]},
  {"R1": [("τοῦ ἡλίου ἐκλιπόντος, ἐσχίσθη δὲ", "wil d Sunne ire Schii verlore hät; es isch aber verrisse", "WH, NA28")], "R2": [("καὶ ἐσκοτίσθη ὁ ἥλιος, καὶ ἐσχίσθη", "und d Sunne hät sich verdunklet, und es isch verrisse", "Treg, RP")]},
  ["Die Fassung R2 kann eine Glättung sein, die das Wort vermeidet, das an eine (zur Passazeit unmögliche) Sonnenfinsternis denken lässt; vgl. die Wendung in [[MRK.13.24]].",
   AUTO + " lesen 01, 03, 04 und 𝔓75 R1, 02 und 032 R2; 05 hat ἐσκοτίσθη δὲ ὁ ἥλιος."],
  ["D Fassig R2 cha e Glättig sii, wo s Wort vermiidet, wo a e Sunnefinschternis lat dänke.",
   AUTO_G + " läsed 01, 03, 04 und 𝔓75 R1, 02 und 032 R2; 05 hät ἐσκοτίσθη δὲ ὁ ἥλιος."]),
 ("VAR-SBLGNTAPP-LUK-024-001-02:R2", "LUK.24.1", "die sie vorbereitet hatten.", "die sie vorbereitet hatten, und einige mit ihnen.",
  "wo s parat gmacht händ.", "wo s parat gmacht händ, und es paar mit ine.", "gering",
  "Weitere Frauen kommen mit.", "Wiiteri Fraue chömed mit.",
  {"R1": [("ἀρώματα", "die Duftstoffe", None)], "R2": [("ἀρώματα καί τινες σὺν αὐταῖς", "die Duftstoffe, und einige mit ihnen", "RP")]},
  {"R1": [("ἀρώματα", "d Duftstoff", None)], "R2": [("ἀρώματα καί τινες σὺν αὐταῖς", "d Duftstoff, und es paar mit ine", "RP")]},
  ["Der Zusatz nimmt «die übrigen mit ihnen» aus [[LUK.24.10]] vorweg.",
   TRANS + " haben 02, 05 und 032 den Zusatz, 01, 03, 04 und 𝔓75 nicht."],
  ["De Zuesatz nimmt «di andere mit ine» us [[LUK.24.10]] vorweg.",
   TRANS_G + " händ 02, 05 und 032 de Zuesatz, 01, 03, 04 und 𝔓75 nöd."]),
 ("VAR-SBLGNTAPP-LUK-024-003-02:R2", "LUK.24.3", "fanden sie den Leib nicht", "fanden sie den Leib des Herrn Jesus nicht",
  "händ s de Liib nöd gfunde", "händ s de Liib vom Herr Jesus nöd gfunde", "mittel",
  "Mit der Bezeichnung «der Herr Jesus». Hier folgt der SBLGNT-Text WH allein gegen Treg, NA28 und RP.",
  "Mit de Bezeichnig «de Herr Jesus». Da folgt de SBLGNT-Text em WH elei gäge Treg, NA28 und RP.",
  {"R1": [("σῶμα", "den Leib", "SBLGNT, WH")], "R2": [("σῶμα τοῦ κυρίου Ἰησοῦ", "den Leib des Herrn Jesus", "Treg, NA28, RP")]},
  {"R1": [("σῶμα", "de Liib", "SBLGNT, WH")], "R2": [("σῶμα τοῦ κυρίου Ἰησοῦ", "de Liib vom Herr Jesus", "Treg, NA28, RP")]},
  ["Die Wendung «der Herr Jesus» steht in den Evangelien sonst kaum (vgl. aber [[MRK.16.19]]), häufig in der Apostelgeschichte; das spricht für manche gegen, für andere gerade für sie als lukanisch. Die kürzere Fassung ist eine der Stellen, an denen WH dem Codex Bezae (05) folgt.",
   TRANS + " haben 01, 02, 03, 04, 032 und 𝔓75 den Zusatz; er fehlt nur in 05. Die automatische Zuordnung führt hier alle bei R1, weil sie den Zusatz nicht erkennt."],
  ["D Wändig «de Herr Jesus» staat i de Evangelie suscht chuum, aber oft i de Apostelgschicht. WH folgt da em Codex Bezae (05).",
   TRANS_G + " händ 01, 02, 03, 04, 032 und 𝔓75 de Zuesatz; er fehlt nur in 05."]),
 ("VAR-SBLGNTAPP-LUK-024-006-01:R2", "LUK.24.6", "Er ist nicht hier, sondern er ist auferweckt worden.", "(fehlt)",
  "Er isch nöd da, sondern er isch uferweckt worde.", "(fehlt)", "mittel",
  "Ohne die ausdrückliche Botschaft der Auferweckung; die Rede geht direkt zur Erinnerung an Jesu Worte über.",
  "Ohni di usdrücklich Botschaft vo de Uferweckig; d Red gaat direkt zur Erinnerig a d Wort vo Jesus.",
  {"R1": [("οὐκ ἔστιν ὧδε, ἀλλὰ ἠγέρθη", "Er ist nicht hier, sondern er ist auferweckt worden", "SBLGNT, Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH in Doppelklammern")]},
  {"R1": [("οὐκ ἔστιν ὧδε, ἀλλὰ ἠγέρθη", "Er isch nöd da, sondern er isch uferweckt worde", "SBLGNT, Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH")]},
  ["Der Satz kann aus [[MRK.16.6]] und [[MAT.28.6]] ergänzt worden sein; er kann aber auch in 05 ausgefallen sein.",
   TRANS + " fehlt der Satz nur in 05; 01, 02, 03, 04, 032 und 𝔓75 haben ihn (032 mit ἀνέστη «er ist auferstanden», 04 ohne «sondern»)."],
  ["De Satz cha us [[MRK.16.6]] und [[MAT.28.6]] ergänzt oder in 05 usgfalle sii.",
   TRANS_G + " fehlt de Satz nu in 05."]),
 ("VAR-SBLGNTAPP-LUK-024-012-01:R2", "LUK.24.12", "Petrus aber stand auf und lief zum Grab; und er beugte sich vor und sieht nur die Leinentücher; und er ging nach Hause, voll Staunen über das, was geschehen war.", "(fehlt)",
  "De Petrus isch aber ufgstande und isch zum Grab grännt; und er hät sich voreböigt und gseht nur d Liinetüecher; und er isch heigange, voll Stuune über das, wo gscheh isch.", "(fehlt)", "mittel",
  "Ohne den Gang des Petrus zum Grab.", "Ohni de Gang vom Petrus zum Grab.",
  {"R1": [("Ὁ δὲ Πέτρος … τὸ γεγονός", "Vers 12", "SBLGNT, Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH in Doppelklammern")]},
  {"R1": [("Ὁ δὲ Πέτρος … τὸ γεγονός", "Vers 12", "SBLGNT, Treg, NA28, RP")], "R2": [("–", "(fehlt)", "WH")]},
  ["Der Vers berührt sich eng mit [[JHN.20.3]]–[[JHN.20.10]]; er kann daraus angeglichen sein. Andererseits setzt [[LUK.24.24]] einen Gang von Jüngern zum Grab voraus.",
   TRANS + " fehlt der Vers nur in 05; 01, 02, 03, 032 und 𝔓75 haben ihn (02 mit κείμενα «liegend»), 04 ist hier nicht erhalten."],
  ["De Vers berüert sich äng mit [[JHN.20.3]]–[[JHN.20.10]]; andersiits setzt [[LUK.24.24]] en Gang zum Grab voruus.",
   TRANS_G + " fehlt de Vers nu in 05."]),
 ("VAR-SBLGNTAPP-LUK-024-036-02:R2", "LUK.24.36", "stand er selbst mitten unter ihnen.", "stand er selbst mitten unter ihnen und sagt zu ihnen: «Friede sei mit euch!»",
  "isch er sälber zmitzt under ine gstande.", "isch er sälber zmitzt under ine gstande und seit zu ine: «Fride mit öi!»", "mittel",
  "Mit dem Friedensgruss. Hier folgt der SBLGNT-Text WH allein gegen Treg, NA28 und RP.",
  "Mit em Friidensgruess. Da folgt de SBLGNT-Text em WH elei gäge Treg, NA28 und RP.",
  {"R1": [("αὐτῶν", "unter ihnen", "SBLGNT, WH")], "R2": [("αὐτῶν καὶ λέγει αὐτοῖς· Εἰρήνη ὑμῖν", "unter ihnen und sagt zu ihnen: Friede euch", "Treg, NA28, RP")]},
  {"R1": [("αὐτῶν", "under ine", "SBLGNT, WH")], "R2": [("αὐτῶν καὶ λέγει αὐτοῖς· Εἰρήνη ὑμῖν", "under ine und seit zu ine: Fride mit öi", "Treg, NA28, RP")]},
  ["Der Gruss entspricht [[JHN.20.19]]; er kann von dort angeglichen oder in 05 ausgefallen sein.",
   TRANS + " haben 01, 02, 03 und 𝔓75 den Gruss, 032 dazu «Ich bin es, fürchtet euch nicht»; er fehlt in 05."],
  ["De Gruess entspricht [[JHN.20.19]].",
   TRANS_G + " händ 01, 02, 03 und 𝔓75 de Gruess, 032 no meh; er fehlt in 05."]),
 ("VAR-SBLGNTAPP-LUK-024-042-01:R2", "LUK.24.42", "ein Stück gebratenen Fisch.", "ein Stück gebratenen Fisch und etwas von einer Honigwabe.",
  "es Stuck brate Fisch gää.", "es Stuck brate Fisch und öppis vo ere Honigwabe gää.", "gering",
  "Mit Honigwabe.", "Mit Honigwabe.",
  {"R1": [("μέρος", "ein Stück", None)], "R2": [("μέρος καὶ ἀπὸ μελισσίου κηρίου", "ein Stück und etwas von einer Honigwabe", "Treg, RP")]},
  {"R1": [("μέρος", "es Stuck", None)], "R2": [("μέρος καὶ ἀπὸ μελισσίου κηρίου", "es Stuck und öppis vo ere Honigwabe", "Treg, RP")]},
  ["Der Zusatz kann aus späterem Gebrauch (Honig bei der Taufe oder beim Mahl) eingedrungen sein.",
   TRANS + " hat keine der erfassten Handschriften (01, 02, 03, 05, 032, 𝔓75) den Zusatz; unter den erfassten Texten steht er nur in den gedruckten Ausgaben KJTR, RP und Stephanus."],
  ["De Zuesatz cha us em spöte Bruuch iidrunge sii.",
   TRANS_G + " hät keini vo de erfasste Handschrifte de Zuesatz; nur di druckte Usgabe KJTR, RP und Stephanus."]),
 ("VAR-SBLGNTAPP-LUK-024-047-01:R2", "LUK.24.47", "Umkehr und Vergebung der Sünden", "Umkehr zur Vergebung der Sünden",
  "Umkehr und Vergäbig vo de Sünde", "Umkehr zur Vergäbig vo de Sünde", "mittel",
  "Die Umkehr führt zur Vergebung, statt neben ihr zu stehen. Hier folgt der SBLGNT-Text Treg und RP gegen WH und NA28.",
  "D Umkehr füert zur Vergäbig, statt näbe ihre z staa. Da folgt de SBLGNT-Text em Treg und em RP gäge WH und NA28.",
  {"R1": [("καὶ", "und", "SBLGNT, Treg, RP")], "R2": [("εἰς", "zur", "WH, NA28")]},
  {"R1": [("καὶ", "und", "SBLGNT, Treg, RP")], "R2": [("εἰς", "zur", "WH, NA28")]},
  ["«Umkehr zur Vergebung der Sünden» entspricht [[LUK.3.3]]; beide Fassungen sind sprachlich lukanisch.",
   AUTO + " lesen 02, 04, 05 und 032 καί, 01, 03 und 𝔓75 εἰς."],
  ["«Umkehr zur Vergäbig vo de Sünde» entspricht [[LUK.3.3]].",
   AUTO_G + " läsed 02, 04, 05 und 032 καί, 01, 03 und 𝔓75 εἰς."]),
 ("VAR-SBLGNTAPP-LUK-024-053-01:R2", "LUK.24.53", "und priesen Gott.", "und lobten und priesen Gott.",
  "und händ Gott globt.", "und händ Gott globt und prise.", "gering",
  "Zwei Verben des Lobens statt einem.", "Zwei Verbe vom Lobe statt eis.",
  {"R1": [("εὐλογοῦντες", "priesen", "WH, NA28")], "R2": [("αἰνοῦντες καὶ εὐλογοῦντες", "lobten und priesen", "Treg, RP")]},
  {"R1": [("εὐλογοῦντες", "händ globt", "WH, NA28")], "R2": [("αἰνοῦντες καὶ εὐλογοῦντες", "händ globt und prise", "Treg, RP")]},
  ["R2 kann zwei ältere Fassungen verbinden: εὐλογοῦντες und αἰνοῦντες (so 05).",
   TRANS + " haben 02 und 032 beide Verben, 05 nur αἰνοῦντες, 01, 03 und 𝔓75 nur εὐλογοῦντες; 04 ist am Ende beschädigt."],
  ["R2 cha zwei elteri Fassige verbinde.",
   TRANS_G + " händ 02 und 032 beidi Verbe, 05 nur αἰνοῦντες, 01, 03 und 𝔓75 nur εὐλογοῦντες."]),
 ("VAR-SBLGNTAPP-LUK-024-053-02:R2", "LUK.24.53", "und priesen Gott.", "und priesen Gott. Amen.",
  "und händ Gott globt.", "und händ Gott globt. Amen.", "gering",
  "Mit abschliessendem «Amen».", "Mit eme «Amen» am Schluss.",
  {"R1": [("θεόν", "Gott", None)], "R2": [("θεόν. Ἀμήν", "Gott. Amen", "RP")]},
  {"R1": [("θεόν", "Gott", None)], "R2": [("θεόν. Ἀμήν", "Gott. Amen", "RP")]},
  ["Ein «Amen» am Buchende entspricht dem gottesdienstlichen Gebrauch.",
   TRANS + " haben 02 und 03 das «Amen», 01, 05, 032 und 𝔓75 nicht. Die automatische Zuordnung kann das Wort am Buchende nicht zuordnen."],
  ["Es «Amen» am Buechänd entspricht em Bruuch im Gottesdienscht.",
   TRANS_G + " händ 02 und 03 s «Amen», 01, 05, 032 und 𝔓75 nöd."]),
]

SEG = "Gliederungsvorschlag; die Abgrenzung der Abschnitte ist eine redaktionelle Entscheidung."
UNITS = [
 # (id, Bereich, Art, Titel, Teile, Zusammenfassung, Gliederungshinweis)
 ("TU-LUK-022-001-071", "LUK.22.1-LUK.22.71", "section", "Passamahl, Ölberg, Gefangennahme und Verhör",
  ["TU-LUK-022-001-006", "TU-LUK-022-007-013", "TU-LUK-022-014-023", "TU-LUK-022-024-030", "TU-LUK-022-031-034",
   "TU-LUK-022-035-038", "TU-LUK-022-039-046", "TU-LUK-022-047-053", "TU-LUK-022-054-062", "TU-LUK-022-063-071"],
  "Die Hohepriester und Schriftgelehrten suchen einen Weg, Jesus zu beseitigen; Judas, in den der Satan gefahren ist, bietet an, ihn auszuliefern. Beim Passamahl lässt Jesus einen Becher unter den Aposteln teilen, gibt ihnen das Brot als seinen Leib und kündigt an, dass der, der ihn ausliefert, mit ihm am Tisch ist. Er weist ihren Rangstreit zurück, sagt ihnen Anteil an seinem Reich zu und Petrus die Verleugnung voraus. Am Ölberg betet er in Todesangst; Judas kommt mit einer Menge, Jesus wird festgenommen. Im Hof des Hohepriesters verleugnet Petrus ihn dreimal. Am Morgen fragt ihn der Rat, ob er der Christus und der Sohn Gottes sei; seine Antwort gilt ihnen als Zeugnis. Die Worte [[LUK.22.19]]–[[LUK.22.20]] (ab «für euch») und [[LUK.22.43]]–[[LUK.22.44]] fehlen in einem Teil der Überlieferung.", SEG),
 ("TU-LUK-022-001-006", "LUK.22.1-LUK.22.6", "narrative", "Der Plan gegen Jesus und das Angebot des Judas", None,
  "Das Fest der Ungesäuerten Brote naht. Die Hohepriester und Schriftgelehrten suchen, wie sie Jesus beseitigen können, fürchten aber das Volk. Der Satan fährt in Judas; er verabredet mit den Hohepriestern und Hauptleuten, Jesus gegen Geld abseits der Menge auszuliefern.", None),
 ("TU-LUK-022-007-013", "LUK.22.7-LUK.22.13", "narrative", "Vorbereitung des Passamahls", None,
  "Am Tag, an dem das Passalamm geschlachtet werden muss, schickt Jesus Petrus und Johannes voraus. Sie folgen einem Mann mit einem Wasserkrug, finden den Raum, wie Jesus es gesagt hat, und bereiten das Passamahl vor.", None),
 ("TU-LUK-022-014-023", "LUK.22.14-LUK.22.23", "narrative", "Das Passamahl", None,
  "Jesus sagt den Aposteln, er habe sich danach gesehnt, dieses Passamahl vor seinem Leiden mit ihnen zu essen; erst im Reich Gottes werde es sich erfüllen. Er lässt einen Becher unter ihnen teilen, gibt ihnen das Brot als seinen Leib, der für sie gegeben wird, und nach dem Mahl den Becher als den neuen Bund in seinem Blut. Dann kündigt er an, dass der, der ihn ausliefert, mit ihm am Tisch ist; die Jünger fragen sich, wer es sei. Die Worte vom Leib «für euch» bis zum Becher nach dem Mahl ([[LUK.22.19]]–[[LUK.22.20]]) fehlen in einem Teil der Überlieferung.", None),
 ("TU-LUK-022-024-030", "LUK.22.24-LUK.22.30", "discourse", "Der Rangstreit der Jünger", None,
  "Die Jünger streiten, wer als der Grösste gelte. Jesus stellt den Herrschern der Völker das Dienen gegenüber: Er selbst ist unter ihnen wie einer, der dient. Weil sie bei ihm ausgeharrt haben, überträgt er ihnen die Königsherrschaft: Sie werden an seinem Tisch essen und trinken und die zwölf Stämme Israels richten.", None),
 ("TU-LUK-022-031-034", "LUK.22.31-LUK.22.34", "narrative", "Ansage der Verleugnung", None,
  "Jesus sagt Simon, der Satan habe die Jünger gefordert, um sie zu sieben; er habe für ihn gebetet, dass sein Glaube nicht aufhöre, und nach seiner Umkehr solle er die Brüder stärken. Petrus beteuert, er sei bereit, mit ihm ins Gefängnis und in den Tod zu gehen; Jesus kündigt an, dass er noch heute dreimal leugnen wird, ihn zu kennen.", None),
 ("TU-LUK-022-035-038", "LUK.22.35-LUK.22.38", "narrative", "Geldbeutel, Tasche und Schwert", None,
  "Jesus erinnert daran, dass den Jüngern bei ihrer Aussendung ohne Geldbeutel und Tasche nichts gefehlt hat. Jetzt aber sollen sie Beutel und Tasche mitnehmen und ein Schwert kaufen, denn an ihm müsse sich das Schriftwort erfüllen: «Er wurde zu den Gesetzlosen gerechnet.» Als die Jünger zwei Schwerter zeigen, sagt er: «Es ist genug.»", None),
 ("TU-LUK-022-039-046", "LUK.22.39-LUK.22.46", "narrative", "Das Gebet am Ölberg", None,
  "Am Ölberg mahnt Jesus die Jünger zu beten, damit sie nicht in Versuchung kommen. Abseits kniet er nieder und bittet den Vater, den Becher wegzunehmen, doch solle dessen Wille geschehen. Ein Engel stärkt ihn; in Todesangst betet er noch inständiger, sein Schweiss wird wie Blutstropfen ([[LUK.22.43]]–[[LUK.22.44]] fehlen in einem Teil der Überlieferung). Die Jünger findet er vor Kummer eingeschlafen und fordert sie erneut zum Gebet auf.", None),
 ("TU-LUK-022-047-053", "LUK.22.47-LUK.22.53", "narrative", "Die Gefangennahme", None,
  "Judas kommt mit einer Menge und nähert sich Jesus, um ihn zu küssen; Jesus fragt ihn, ob er den Menschensohn mit einem Kuss ausliefere. Einer der Jünger schlägt dem Knecht des Hohepriesters das rechte Ohr ab; Jesus gebietet Einhalt und heilt ihn. Den Hohepriestern, Hauptleuten und Ältesten sagt er, jetzt sei ihre Stunde und die Macht der Finsternis.", None),
 ("TU-LUK-022-054-062", "LUK.22.54-LUK.22.62", "narrative", "Petrus verleugnet Jesus", None,
  "Jesus wird in das Haus des Hohepriesters gebracht, Petrus folgt von ferne. Im Hof wird er am Feuer dreimal als Begleiter Jesu erkannt und streitet es ab. Noch während er redet, kräht ein Hahn; der Herr wendet sich um und blickt Petrus an. Petrus erinnert sich an sein Wort, geht hinaus und weint bitterlich.", None),
 ("TU-LUK-022-063-071", "LUK.22.63-LUK.22.71", "narrative", "Verspottung und Verhör vor dem Rat", None,
  "Die Wächter verspotten und schlagen Jesus, verbinden ihm die Augen und fordern ihn auf zu weissagen. Am Morgen führt der Ältestenrat ihn vor den Hohen Rat und fragt, ob er der Christus sei. Jesus antwortet, sie würden ihm nicht glauben; von nun an werde der Menschensohn zur Rechten der Macht Gottes sitzen. Auf die Frage, ob er der Sohn Gottes sei, sagt er: «Ihr sagt, dass ich es bin.» Damit brauchen sie kein weiteres Zeugnis.", None),
 ("TU-LUK-023-001-056", "LUK.23.1-LUK.23.56", "section", "Verurteilung, Kreuzigung und Begräbnis",
  ["TU-LUK-023-001-005", "TU-LUK-023-006-012", "TU-LUK-023-013-025", "TU-LUK-023-026-032", "TU-LUK-023-033-043",
   "TU-LUK-023-044-049", "TU-LUK-023-050-056"],
  "Der Rat bringt Jesus zu Pilatus und klagt ihn an, das Volk aufzuwiegeln und sich als Christus, als König, auszugeben. Pilatus findet keine Schuld an ihm und schickt ihn zu Herodes, der ihn verspottet und zurückschickt. Dreimal erklärt Pilatus ihn für unschuldig, gibt aber dem Geschrei nach: Er lässt Barabbas frei und liefert Jesus ihrem Willen aus. Simon aus Kyrene trägt das Kreuz; Jesus spricht zu den klagenden Frauen. Zwischen zwei Verbrechern gekreuzigt, bittet er um Vergebung für seine Peiniger, wird verspottet und sagt einem der Mitgekreuzigten das Paradies zu. In der Finsternis übergibt er seinen Geist dem Vater und stirbt; der Hauptmann nennt ihn gerecht. Josef aus Arimatäa legt ihn in ein Felsengrab; die Frauen sehen es und halten die Sabbatruhe. [[LUK.23.17]] steht nicht im SBLGNT; die Bitte um Vergebung ([[LUK.23.34]]) fehlt in einem Teil der Überlieferung.",
  SEG + " [[LUK.23.17]] fehlt im SBLGNT und hat keinen Text; der Bereich der Kapiteleinheit und von TU-LUK-023-013-025 schliesst die Versnummer trotzdem ein."),
 ("TU-LUK-023-001-005", "LUK.23.1-LUK.23.5", "narrative", "Vor Pilatus", None,
  "Die ganze Versammlung führt Jesus vor Pilatus und klagt ihn an: Er wiegle das Volk auf, verbiete, dem Kaiser Steuern zu zahlen, und sage, er sei Christus, ein König. Auf die Frage, ob er der König der Juden sei, antwortet Jesus: «Du sagst es.» Pilatus findet keine Schuld an ihm; die Ankläger bestehen darauf, er wiegle mit seiner Lehre das Volk auf, von Galiläa bis hierher.", None),
 ("TU-LUK-023-006-012", "LUK.23.6-LUK.23.12", "narrative", "Vor Herodes", None,
  "Als Pilatus erfährt, dass Jesus aus dem Gebiet des Herodes stammt, schickt er ihn zu diesem, der gerade in Jerusalem ist. Herodes hofft auf ein Zeichen und befragt ihn ausführlich, doch Jesus antwortet nichts, während die Hohepriester und Schriftgelehrten ihn heftig anklagen. Herodes verspottet ihn mit seinen Soldaten, legt ihm ein prächtiges Gewand um und schickt ihn zurück; an diesem Tag werden Herodes und Pilatus Freunde.", None),
 ("TU-LUK-023-013-025", "LUK.23.13-LUK.23.25", "narrative", "Die Verurteilung", None,
  "Pilatus erklärt vor Hohepriestern, führenden Männern und Volk, weder er noch Herodes habe an Jesus eine todeswürdige Schuld gefunden; er wolle ihn züchtigen lassen und freilassen. Sie aber schreien, er solle Barabbas freigeben, der wegen Aufruhr und Mord im Gefängnis sitzt, und fordern die Kreuzigung Jesu. Pilatus erklärt ihn ein drittes Mal für unschuldig, doch ihr Geschrei setzt sich durch: Er lässt Barabbas frei und liefert Jesus ihrem Willen aus. [[LUK.23.17]] steht nicht im SBLGNT.", None),
 ("TU-LUK-023-026-032", "LUK.23.26-LUK.23.32", "narrative", "Der Weg zur Kreuzigung", None,
  "Simon aus Kyrene muss das Kreuz hinter Jesus hertragen. Eine grosse Menge folgt, darunter Frauen, die um ihn klagen. Jesus sagt ihnen, sie sollten nicht über ihn, sondern über sich und ihre Kinder weinen, denn es kämen schwere Tage; wenn man das am grünen Holz tue, was werde dann am dürren geschehen? Mit ihm werden zwei Verbrecher zur Hinrichtung geführt.", None),
 ("TU-LUK-023-033-043", "LUK.23.33-LUK.23.43", "narrative", "Die Kreuzigung", None,
  "Am Ort, der «Schädel» heisst, wird Jesus zwischen zwei Verbrechern gekreuzigt. Er bittet: «Vater, vergib ihnen, denn sie wissen nicht, was sie tun!» (diese Worte fehlen in einem Teil der Überlieferung). Seine Kleider werden verlost; die führenden Männer, die Soldaten und einer der Verbrecher verspotten ihn, er solle sich selbst retten, wenn er der Christus, der König der Juden sei. Der andere Verbrecher weist diesen zurecht, nennt Jesus unschuldig und bittet ihn, an ihn zu denken; Jesus sagt ihm: «Heute wirst du mit mir im Paradies sein.»", None),
 ("TU-LUK-023-044-049", "LUK.23.44-LUK.23.49", "narrative", "Der Tod Jesu", None,
  "Von der sechsten bis zur neunten Stunde liegt Finsternis über dem Land, die Sonne verliert ihren Schein, der Vorhang des Tempels reisst. Jesus ruft: «Vater, in deine Hände übergebe ich meinen Geist!», und stirbt. Der Hauptmann preist Gott und nennt ihn gerecht; die Leute schlagen sich an die Brust, seine Bekannten und die Frauen aus Galiläa sehen von ferne zu.", None),
 ("TU-LUK-023-050-056", "LUK.23.50-LUK.23.56", "narrative", "Das Begräbnis", None,
  "Josef aus Arimatäa, ein Ratsmitglied, das dem Beschluss nicht zugestimmt hatte und auf das Reich Gottes wartete, bittet Pilatus um den Leib Jesu, wickelt ihn in ein Leinentuch und legt ihn in ein unbenutztes Felsengrab. Es ist Rüsttag, der Sabbat bricht an. Die Frauen aus Galiläa sehen das Grab, bereiten Duftstoffe und Salböle vor und ruhen am Sabbat nach dem Gebot.", None),
 ("TU-LUK-024-001-053", "LUK.24.1-LUK.24.53", "section", "Auferweckung, Erscheinungen und Abschied",
  ["TU-LUK-024-001-012", "TU-LUK-024-013-035", "TU-LUK-024-036-049", "TU-LUK-024-050-053"],
  "Am ersten Tag der Woche finden die Frauen das Grab leer; zwei Männer in strahlendem Gewand sagen ihnen, Jesus sei auferweckt worden. Die Apostel halten ihren Bericht für leeres Gerede; Petrus läuft zum Grab und sieht nur die Leinentücher. Zwei Jüngern auf dem Weg nach Emmaus schliesst sich Jesus unerkannt an, legt ihnen die Schriften aus und wird beim Brechen des Brotes erkannt. In Jerusalem tritt er unter die Jünger, zeigt ihnen Hände und Füsse und isst vor ihnen. Er öffnet ihnen das Verständnis der Schriften, nennt sie Zeugen und verheisst ihnen Kraft aus der Höhe. Bei Betanien segnet er sie und scheidet von ihnen; sie kehren voll Freude nach Jerusalem zurück und preisen Gott im Tempel. Einige Worte in [[LUK.24.6]], [[LUK.24.12]], [[LUK.24.40]], [[LUK.24.51]] und [[LUK.24.52]] fehlen in Codex Bezae (05).", SEG),
 ("TU-LUK-024-001-012", "LUK.24.1-LUK.24.12", "narrative", "Das leere Grab", None,
  "Am ersten Tag der Woche kommen die Frauen früh mit Duftstoffen zum Grab, finden den Stein weggewälzt und den Leib nicht. Zwei Männer in strahlendem Gewand fragen sie, warum sie den Lebenden bei den Toten suchen: Er sei auferweckt worden, wie er es in Galiläa angekündigt habe. Die Frauen, unter ihnen Maria aus Magdala, Johanna und Maria, die Mutter des Jakobus, berichten es den Aposteln, die ihnen nicht glauben. Petrus läuft zum Grab, sieht nur die Leinentücher und geht staunend nach Hause.", None),
 ("TU-LUK-024-013-035", "LUK.24.13-LUK.24.35", "narrative", "Die Jünger auf dem Weg nach Emmaus", None,
  "Zwei Jünger sind auf dem Weg nach Emmaus. Jesus geht mit ihnen, doch sie erkennen ihn nicht. Sie erzählen von Jesus von Nazaret, seiner Kreuzigung, ihrer enttäuschten Hoffnung und dem Bericht der Frauen. Jesus nennt sie träge im Glauben und legt ihnen aus, was in allen Schriften über ihn steht. Als er beim Mahl das Brot bricht, erkennen sie ihn, und er wird für sie unsichtbar. Sie kehren sofort nach Jerusalem zurück, hören dort, der Herr sei Simon erschienen, und erzählen, wie sie ihn beim Brechen des Brotes erkannt haben.", None),
 ("TU-LUK-024-036-049", "LUK.24.36-LUK.24.49", "narrative", "Der Auferstandene bei den Jüngern", None,
  "Jesus steht mitten unter den Jüngern; sie meinen, einen Geist zu sehen. Er zeigt ihnen Hände und Füsse, fordert sie auf, ihn anzufassen, und isst ein Stück gebratenen Fisch. Er öffnet ihnen das Verständnis der Schriften: Der Christus wird leiden und am dritten Tag auferstehen, und in seinem Namen wird allen Völkern Umkehr und Vergebung der Sünden verkündigt, angefangen in Jerusalem. Sie sind Zeugen dafür und sollen in der Stadt bleiben, bis sie mit Kraft aus der Höhe bekleidet werden.", None),
 ("TU-LUK-024-050-053", "LUK.24.50-LUK.24.53", "narrative", "Segen und Abschied", None,
  "Jesus führt die Jünger hinaus bis in die Nähe von Betanien, hebt die Hände und segnet sie. Während er sie segnet, scheidet er von ihnen und wird in den Himmel emporgehoben. Sie fallen vor ihm nieder, kehren mit grosser Freude nach Jerusalem zurück und preisen Gott die ganze Zeit im Tempel.", None),
]
UNITS_GSW = {
 "TU-LUK-022-001-071": ("Passamahl, Ölberg, Gfangenahm und Verhör", "D Hoheprieschter und d Schriftglehrte sueched en Wäg, zu Jesus us em Wäg z rume; de Judas, wo de Satan in en gfahre isch, bietet aa, en uszlifere. Bim Passamahl laat Jesus en Bächer under de Apostel teile, git ine s Brot als sin Liib und seit, dass dä, won en usliferet, mit ihm am Tisch isch. Er wiist de Striit, wär de Gröscht seig, zrugg, verspricht ine en Aateil a sim Riich und seit em Petrus d Verleugnig voruus. Am Ölbärg bättet er i Todesangscht; de Judas chunnt mit ere Mängi, Jesus wird feschtgnoo. Im Hof vom Hoheprieschter verleugnet en de Petrus drümal. Am Morge fröget en de Rat, öb er de Christus und de Sohn vo Gott seig; sini Antwort gilt ine als Züügnis. D Wort [[LUK.22.19]]–[[LUK.22.20]] (ab «für öi») und [[LUK.22.43]]–[[LUK.22.44]] fehled imene Teil vo de Überliferig."),
 "TU-LUK-022-001-006": ("De Plan gäge Jesus und s Aagebot vom Judas", "S Fäscht vo de ungsüürete Brot chunnt nöcher. D Hoheprieschter und d Schriftglehrte sueched, wie si Jesus chönnted us em Wäg rume, händ aber Angscht vor em Volk. De Satan fahrt i de Judas; dä macht mit de Hoheprieschter und de Hauptlüüt ab, Jesus gäge Gäld uszlifere, ohni dass d Mängi debii isch."),
 "TU-LUK-022-007-013": ("Vorbereitig vom Passamahl", "Am Tag, wo me s Passalamm mues schlachte, schickt Jesus de Petrus und de Johannes voruus. Si gönd eme Maa mit eme Wasserchrueg nach, finded de Ruum, wie s Jesus gseit hät, und mached s Passamahl parat."),
 "TU-LUK-022-014-023": ("S Passamahl", "Jesus seit de Apostel, er heb sich gsehnt, das Passamahl vor sim Liide mit ine z ässe; erscht im Riich vo Gott wärd s erfüllt. Er laat en Bächer under ine teile, git ine s Brot als sin Liib, wo für si gää wird, und nach em Ässe de Bächer als de nöi Bund i sim Bluet. Dänn seit er, dass dä, won en usliferet, mit ihm am Tisch isch; d Jünger fröged sich, wär s seig. D Wort vom Liib «für öi» bis zum Bächer nach em Ässe ([[LUK.22.19]]–[[LUK.22.20]]) fehled imene Teil vo de Überliferig."),
 "TU-LUK-022-024-030": ("De Striit, wär de Gröscht isch", "D Jünger strited, wär als de Gröscht gälti. Jesus stellt de Herrscher vo de Völker s Diene gägenüber: Er sälber isch under ine wie eine, wo dient. Wil si bi ihm usghalte händ, übergit er ine d Chönigsherrschaft: Si wärded a sim Tisch ässe und trinke und di zwölf Stämm vo Israel richte."),
 "TU-LUK-022-031-034": ("Aasag vo de Verleugnig", "Jesus seit em Simon, de Satan heb d Jünger verlangt, zum si sibe; er heb für ihn bättet, dass sin Glaube nöd ufhöri, und nach sinere Umkehr söll er d Brüeder stärche. De Petrus beteuret, er seig parat, mit ihm is Gfängnis und in Tod z gaa; Jesus seit em, dass er no hüt drümal wird abstriite, dass er en kännt."),
 "TU-LUK-022-035-038": ("Gäldseckel, Täsche und Schwärt", "Jesus erinneret dra, dass de Jünger, won er si ohni Gäldseckel und Täsche usgschickt hät, nüüt gfehlt hät. Jetzt aber söled si Seckel und Täsche mitnäh und es Schwärt chaufe, dänn a ihm mües sich s Schriftwort erfülle: «Er isch zu de Gsetzlose zellt worde.» Wo d Jünger zwei Schwärter zeiged, seit er: «Es isch gnueg.»"),
 "TU-LUK-022-039-046": ("S Gebätt am Ölberg", "Am Ölbärg mahnt Jesus d Jünger, z bätte, dass si nöd i Versuechig chömed. Absiits chnület er ab und bittet de Vatter, de Bächer wägznää, aber sin Wille söll gscheh. En Ängel stärcht en; i Todesangscht bättet er no inständiger, sin Schweiss wird wie Bluetstropfe ([[LUK.22.43]]–[[LUK.22.44]] fehled imene Teil vo de Überliferig). D Jünger findt er vor Chummer iigschlafe und forderet si nomal zum Bätte uuf."),
 "TU-LUK-022-047-053": ("D Gfangenahm", "De Judas chunnt mit ere Mängi und chunnt zu Jesus häre, zum en küsse; Jesus fröget en, öb er de Mänschesohn mit eme Kuss usliferi. Eine vo de Jünger haut em Chnächt vom Hoheprieschter s rächt Ohr ab; Jesus gebietet Halt und heilt en. De Hoheprieschter, Hauptlüüt und Ältischte seit er, jetzt seig iri Stund und d Macht vo de Dunkelheit."),
 "TU-LUK-022-054-062": ("De Petrus verleugnet Jesus", "Jesus wird is Huus vom Hoheprieschter bracht, de Petrus gaat vo wiitem nach. Im Hof wird er am Füür drümal als Begleiter vo Jesus erchännt und strittet s ab. No während er redt, chräht en Güggel; de Herr dräht sich um und luegt de Petrus aa. De Petrus erinneret sich a sis Wort, gaat use und briegget bitterli."),
 "TU-LUK-022-063-071": ("Verspottig und Verhör vor em Rat", "D Wächter verspotted und schlönd Jesus, verbinded em d Auge und forderet en uf z weissage. Am Morge füert de Ältischterat en vor de Hohe Rat und fröget, öb er de Christus seig. Jesus antwortet, si wärded em nöd glaube; vo jetzt aa wärd de Mänschesohn zur Rächte vo de Macht vo Gott sitze. Uf d Frag, öb er de Sohn vo Gott seig, seit er: «Ir säged, dass ich s bi.» Damit bruuched si keis wiiters Züügnis."),
 "TU-LUK-023-001-056": ("Verurteilig, Chrüüzigig und Begräbnis", "De Rat bringt Jesus zum Pilatus und chlagt en aa, er wiegli s Volk uuf und gäbi sich als Christus, als Chönig, uus. De Pilatus findt kei Schuld a ihm und schickt en zum Herodes, won en verspottet und zruggschickt. Drümal seit de Pilatus, er seig unschuldig, git aber em Gschrei nach: Er laat de Barabbas frei und liferet Jesus irem Wille uus. De Simon vo Kyrene treit s Chrüüz; Jesus redt mit de Fraue, wo chlaged. Zwüsche zwei Verbrächer gchrüüziget, bittet er um Vergäbig für die, won en plaged, wird verspottet und verspricht eim vo de Mitgchrüüzigte s Paradiis. I de Dunkelheit git er sin Geischt em Vatter und stirbt; de Hauptmaa nännt en grächt. De Josef vo Arimatäa leit en in es Felsegrab; d Fraue gsehnd s und halted d Sabbatrue. [[LUK.23.17]] staat nöd im SBLGNT; d Bitt um Vergäbig ([[LUK.23.34]]) fehlt imene Teil vo de Überliferig."),
 "TU-LUK-023-001-005": ("Vor em Pilatus", "Di ganz Versammlig füert Jesus vor de Pilatus und chlagt en aa: Er wiegli s Volk uuf, verbüüti, em Kaiser Stüüre z zahle, und säg, er seig Christus, en Chönig. Uf d Frag, öb er de Chönig vo de Jude seig, antwortet Jesus: «Du seisch es.» De Pilatus findt kei Schuld a ihm; d Ankläger bestönd druf, er wiegli mit sinere Lehr s Volk uuf, vo Galiläa bis da häre."),
 "TU-LUK-023-006-012": ("Vor em Herodes", "Wo de Pilatus erfahrt, dass Jesus us em Gebiet vom Herodes chunnt, schickt er en zu däm, wo grad z Jerusalem isch. De Herodes hofft uf es Zeiche und fröget en usfüerlich uus, aber Jesus antwortet nüüt, während d Hoheprieschter und d Schriftglehrte en heftig aachlaged. De Herodes verspottet en mit sine Soldate, leit em es prächtigs Gwand um und schickt en zrugg; a däm Tag wärded de Herodes und de Pilatus Fründ."),
 "TU-LUK-023-013-025": ("D Verurteilig", "De Pilatus seit vor de Hoheprieschter, de füerende Manne und em Volk, weder er no de Herodes heb a ihm e Schuld gfunde, wo de Tod verdient; er well en la züchtige und freilaa. Si aber schreied, er söll de Barabbas freigää, wo wäge Ufruer und Mord im Gfängnis isch, und verlanged, dass Jesus gchrüüziget wird. De Pilatus seit zum dritte Mal, er seig unschuldig, aber ires Gschrei setzt sich dure: Er laat de Barabbas frei und liferet Jesus irem Wille uus. [[LUK.23.17]] staat nöd im SBLGNT."),
 "TU-LUK-023-026-032": ("De Wäg zur Chrüüzigig", "De Simon vo Kyrene mues s Chrüüz hinder Jesus härträge. E grossi Mängi folgt, dedrunder Fraue, wo um ihn chlaged. Jesus seit ine, si söled nöd über ihn, sondern über sich und iri Chind briegge, dänn es chömid schweri Täg; wänn me das am grüene Holz machi, was gschehi dänn am dürre? Mit ihm wärded zwei Verbrächer zur Hiirichtig gfüert."),
 "TU-LUK-023-033-043": ("D Chrüüzigig", "Am Ort, wo «Schädel» heisst, wird Jesus zwüsche zwei Verbrächer gchrüüziget. Er bittet: «Vatter, vergib ine, dänn si wüssed nöd, was si mached!» (di Wort fehled imene Teil vo de Überliferig). Me verlost sini Chleider; di füerende Manne, d Soldate und eine vo de Verbrächer verspotted en, er söll sich sälber rette, wänn er de Christus, de Chönig vo de Jude seig. De ander Verbrächer wiist dä zrächt, nännt Jesus unschuldig und bittet en, a ihn z dänke; Jesus seit em: «Hüt bisch du mit mir im Paradiis.»"),
 "TU-LUK-023-044-049": ("De Tod vo Jesus", "Vo de sächste bis zur nüünte Stund liit Dunkelheit über em Land, d Sunne verlüürt ire Schii, de Vorhang vom Tempel verriisst. Jesus rüeft: «Vatter, i dini Händ gib ich min Geischt!», und stirbt. De Hauptmaa priist Gott und nännt en grächt; d Lüüt schlönd sich a d Bruscht, sini Bekannte und d Fraue us Galiläa lueged vo wiitem zue."),
 "TU-LUK-023-050-056": ("S Begräbnis", "De Josef vo Arimatäa, es Ratsmitglid, won em Beschluss nöd zuegstimmt und uf s Riich vo Gott gwartet hät, bittet de Pilatus um de Liib vo Jesus, wicklet en in es Liinetuech und leit en in es nöis Felsegrab. Es isch Rüschttag, de Sabbat bricht aa. D Fraue us Galiläa gsehnd s Grab, mached Duftstoff und Salböl parat und halted am Sabbat Rue nach em Gebot."),
 "TU-LUK-024-001-053": ("Uferweckig, Erschiinige und Abschiid", "Am erschte Tag vo de Wuche finded d Fraue s Grab leer; zwei Manne i schiinigem Gwand säged ine, Jesus seig uferweckt worde. D Apostel halted ire Bricht für leers Gschwätz; de Petrus rännt zum Grab und gseht nur d Liinetüecher. Jesus begleitet zwei Jünger underwägs uf Emmaus, ohni dass si en erchänned, leit ine d Schrifte uus und wird bim Brot-Bräche erchännt. Z Jerusalem staat er under de Jünger, zeigt ine Händ und Füess und isst vor ine. Er macht ine de Verstand für d Schrifte uuf, nännt si Züüge und verspricht ine Chraft us de Höchi. Bi Betanie sägnet er si und scheidet vo ine; si gönd voll Fröid uf Jerusalem zrugg und lobed Gott im Tempel. Es paar Wort i [[LUK.24.6]], [[LUK.24.12]], [[LUK.24.40]], [[LUK.24.51]] und [[LUK.24.52]] fehled im Codex Bezae (05)."),
 "TU-LUK-024-001-012": ("S leer Grab", "Am erschte Tag vo de Wuche chömed d Fraue früe mit Duftstoff zum Grab, finded de Stei wäggwälzt und de Liib nöd. Zwei Manne i schiinigem Gwand fröged si, wieso si dä, wo läbt, bi de Tote sueched: Er seig uferweckt worde, wien er s z Galiläa aagchündet heb. D Fraue, under ine d Maria vo Magdala, d Johanna und d Maria, d Mueter vom Jakobus, verzelled s de Apostel, und die glaubed ine nöd. De Petrus rännt zum Grab, gseht nur d Liinetüecher und gaat voll Stuune hei."),
 "TU-LUK-024-013-035": ("D Jünger uf em Wäg uf Emmaus", "Zwei Jünger sind uf em Wäg uf Emmaus. Jesus gaat mit ine, aber si erchänned en nöd. Si verzelled vo Jesus vo Nazaret, vo sinere Chrüüzigig, vo irere enttüüschte Hoffnig und vom Bricht vo de Fraue. Jesus nännt si langsam im Glaube und leit ine uus, was i allne Schrifte über ihn staat. Won er bim Ässe s Brot bricht, erchänned si en, und er wird unsichtbar. Si gönd sofort uf Jerusalem zrugg, ghöred deet, de Herr seig em Simon erschine, und verzelled, wie si en bim Brot-Bräche erchännt händ."),
 "TU-LUK-024-036-049": ("De Uferstande bi de Jünger", "Jesus staat zmitzt under de Jünger; si meined, si gsäched en Geischt. Er zeigt ine Händ und Füess, seit, si söled en aataste, und isst es Stuck brate Fisch. Er macht ine de Verstand für d Schrifte uuf: De Christus wird liide und am dritte Tag uferstaa, und i sim Name wird allne Völker Umkehr und Vergäbig vo de Sünde verchündet, aagfange z Jerusalem. Si sind Züüge defür und söled i de Stadt bliibe, bis si mit Chraft us de Höchi aagleit wärded."),
 "TU-LUK-024-050-053": ("Säge und Abschiid", "Jesus füert d Jünger use bis i d Nöchi vo Betanie, hebt d Händ uuf und sägnet si. Während er si sägnet, scheidet er vo ine und wird in Himmel ufetreit. Si chnüüled vor ihm ab, gönd mit grosser Fröid uf Jerusalem zrugg und lobed Gott di ganz Ziit im Tempel."),
}

NOTES_DE = [
 "KI-Entwurf ohne fachliche Prüfung.",
 ("Gegenlesung am 2026-10-26 durch eine getrennte KI-Instanz (Claude), die die Übersetzung nicht geschrieben hat: Vers für Vers gegen den SBLGNT (Treue, Sprache, Abschnittstitel und Zusammenfassungen), Wortzuordnung stichprobenweise, Handschriftenangaben gegen data/witness-readings und die CNTR-Transkriptionen. Das ist keine fachliche und keine muttersprachliche Prüfung."),
 ("Die Zuordnung von Handschriften zu Lesarten beruht auf maschineller Kollation (METHOD-AUTO-COLLATION-V1) bzw. auf den "
  "CNTR-Transkriptionen (Sekundärtranskription, nicht am Faksimile geprüft), nicht auf eigener Prüfung der Handschriften. "
  "Wo die maschinelle Zuordnung Zusätze nicht erkennt, stützen sich die Angaben auf die Transkriptionen und sagen das."),
 ("[[LUK.23.17]] steht nicht im SBLGNT und hat deshalb hier keinen Text. Laut SBLGNT-Apparat hat RP den Vers («Er musste ihnen "
  "aber zum Fest einen freilassen»); nach den CNTR-Transkriptionen steht er in 01, 05 und 032 und fehlt in 02, 03 und 𝔓75. "
  "Er ist als Alternative bei [[LUK.23.16]] aufgeführt."),
 ("Klammern im SBLGNT: Der SBLGNT setzt [[LUK.22.19]]–[[LUK.22.20]] (ab «der für euch gegeben wird»), [[LUK.24.40]] sowie in "
  "[[LUK.24.51]] «und wurde in den Himmel emporgehoben» und in [[LUK.24.52]] «fielen vor ihm nieder» in eckige Klammern [ ] und "
  "kennzeichnet sie damit als textkritisch unsicher. Westcott-Hort setzt diese Stellen in Doppelklammern ⟦ ⟧, ebenso "
  "[[LUK.22.43]]–[[LUK.22.44]], die Bitte um Vergebung in [[LUK.23.34]], «Er ist nicht hier, sondern er ist auferweckt worden» "
  "in [[LUK.24.6]] und [[LUK.24.12]]. Fast alle diese Worte fehlen in Codex Bezae (05); [[LUK.22.43]]–[[LUK.22.44]] und "
  "[[LUK.23.34]] fehlen in einer breiteren Gruppe früher Handschriften (siehe decisions und Alternativen). Die Übersetzung gibt "
  "den Token-Text des SBLGNT vollständig wieder; die Klammern stehen nicht im Übersetzungstext, weil die Auszeichnung eckige "
  "Klammern für die Wortzuordnung braucht. Die Apparateinträge zu [[LUK.22.19]]–[[LUK.22.20]], [[LUK.22.43]]–[[LUK.22.44]], "
  "[[LUK.24.40]], [[LUK.24.51]] und [[LUK.24.52]] hat der Import nicht ausgewertet (reports/sblgntapp-LUK-nicht-zugeordnet.json); "
  "sie sind deshalb nicht als Alternativen, sondern in decisions beschrieben."),
 ("In [[LUK.23.42]] und [[LUK.24.47]] folgt der Token-Text des SBLGNT Treg und RP gegen WH und NA28, in [[LUK.24.3]] und "
  "[[LUK.24.36]] WH allein gegen Treg, NA28 und RP; die anderen Wortlaute stehen als Alternativen."),
 ("παραδίδωμι ist durchgehend mit «ausliefern» wiedergegeben. ὅτι vor direkter Rede ist nicht eigens übersetzt, ebenso die "
  "Erzählformel ἐγένετο («es geschah») innerhalb von Abschnitten ([[LUK.24.4]], [[LUK.24.15]], [[LUK.24.30]], [[LUK.24.51]]). Lukas nennt Jesus im Erzähltext öfter «der Herr» ([[LUK.22.61]]); "
  "das ist beibehalten. Das historische Präsens in [[LUK.24.12]] ist beibehalten."),
]
NOTES_GSW = [
 "KI-Entwurf ohni fachlichi Prüefig.",
 ("Gägeläsig am 2026-10-26 dur e getrännti KI-Instanz (Claude), wo d Übersetzig nöd gschribe hät: Vers für Vers gäge de SBLGNT, Wortzueornig stichprobewiis. Das isch kei fachlichi und kei muettersprachlichi Prüefig."),
 ("D Mundart isch nonig vo ere muettersprachliche Person prüeft. Nöi übersetzt am 2026-11-21 us em Griechische nach "
  "de Regle i docs/ZUERITUEUETSCH.md (Gallmann, SRF-Merkblatt); di früener Fassig staat im revision_log."),
 ("Mundart nach docs/ZUERITUEUETSCH.md: Schriibig nöch am Hochtüütsche (nu ä, ö, ü; ei und Dehnigs-h wie im Hochtüütsche); "
  "Näme mit Artikel; Perfekt statt Präteritum; «wo» als Relativwort; kein Genitiv; «öis», «öi»; Künftigs meischtens im "
  "Präsens; Passiv nu, wo s de Urtext bruucht (göttlichs Passiv)."),
 ("D Zueornig vo Handschrifte zu Läsarte beruet uf maschineller Kollation (METHOD-AUTO-COLLATION-V1) oder uf de "
  "CNTR-Transkriptione, nöd uf eigener Prüefig vo de Handschrifte."),
 ("[[LUK.23.17]] staat nöd im SBLGNT und hät drum da kein Text; de Vers staat als Alternative bi [[LUK.23.16]]."),
 ("Klammere im SBLGNT: [[LUK.22.19]]–[[LUK.22.20]] (ab «wo für öi gää wird»), [[LUK.24.40]] und Teil vo [[LUK.24.51]] und "
  "[[LUK.24.52]] stönd im SBLGNT i eckige Klammere [ ]; Westcott-Hort setzt die und [[LUK.22.43]]–[[LUK.22.44]], [[LUK.23.34]], "
  "[[LUK.24.6]] und [[LUK.24.12]] i Doppelklammere ⟦ ⟧. D Übersetzig git de ganz Token-Text wider; d Klammere stönd nöd im "
  "Text, wil d Uszeichnig eckige Klammere für d Wortzueornig bruucht."),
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
        refs_c = [f"LUK.{c}.{v}" for v in range(1, last + 1) if f"LUK.{c}.{v}" in toks]  # 23,17 fehlt im SBLGNT
        missing = [f"LUK.{c}.{v}" for v in range(1, last + 1) if f"LUK.{c}.{v}" not in toks]
        if missing not in ([], ["LUK.23.17"]):
            raise SystemExit(f"LUK {c}: unerwartet ohne Tokens: {missing}")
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
            rec.update({"method_de": ("Wörtlich orientierte Arbeitsübersetzung aus dem SBLGNT: Satzbau und Wortwahl des Griechischen möglichst sichtbar, verständliches, zeitgemässes Deutsch; Zeitformen und Satzarten erhalten. Schweizer Rechtschreibung. Eigene Formulierung; nicht aus einer veröffentlichten deutschen Bibel übernommen und nicht aus den anderen Evangelien angeglichen."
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
                "target_convention_de": "« … » trennt nicht zusammenhängende Teile des Wortlauts. Text und Zuordnung sind aus derselben Auszeichnung erzeugt (scripts/authoring/lukas_text_22_24.py).",
                "authorship_de": AUTH if lang == "de" else AUTH_GSW, "knowledge": {"asserted_at": DATE, "supersedes": None},
                "alignments": aligns})
    print(f"PASS: Lukas 22–24 – Texteinheiten, Übersetzungen de/gsw, Wortzuordnung; {n} Dateien geschrieben")


if __name__ == "__main__":
    sys.exit("Stillgelegt am 2027-01-02: Der Text steht in scripts/authoring/texte_daten/LUK/, geschrieben wird mit buch_text.py LUK (docs/UEBERSETZEN.md, «Frühe Bücher überführen»)")
