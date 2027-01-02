#!/usr/bin/env python3
"""Prüft Züritüütsch-Texte gegen die Regeln in docs/ZUERITUEUETSCH.md.

Maschinell prüfbar sind Sonderzeichen der Dieth-Schreibung (è, ò, ù, ì; Umschriften wie ā oder ô bleiben erlaubt), die Wortliste (abgelöste Form -> gültige Form) und einige Muster (hochdeutsches
Präteritum, «um z», Apostroph, Genitiv). Wortwahl und Satzbau prüft eine getrennte Instanz gegen das Dokument.

  python3 scripts/mundart.py            Übersicht je Buch und Regel
  python3 scripts/mundart.py JHN        Einzelfunde eines Buchs (Bibeltext und Lokalisierungen)
  python3 scripts/mundart.py --text "…" einen Text prüfen
  python3 scripts/mundart.py --neufassung [BUCH …]   Formen, die nur in neu gefassten Kapiteln gelten: FEHLER (eindeutig) und «ansehen»

Als Modul: pruefe(text) -> Liste (gefunden, Regel, Vorschlag).
"""
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.environ.get("BIBLE_APP_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Abgelöste Form -> gültige Form, je mit Regel (Abschnitt in docs/ZUERITUEUETSCH.md). Kleinschreibung; Gross am
# Satzanfang wird mitgeprüft.
WORTLISTE = {
    "darfsch": ("dörfsch", "Entscheid 2027-01-01"),
    # 1.3 Dehnungs-h wie im Hochdeutschen
    "fäält": ("fehlt", "1.3"), "fääle": ("fehle", "1.3"), "jaar": ("jahr", "1.3"), "jaare": ("jahre", "1.3"),
    "oore": ("ohre", "1.3"), "oor": ("ohr", "1.3"), "loon": ("lohn", "1.3"), "söön": ("söhn", "1.3"),
    "soon": ("sohn", "1.3"), "ooni": ("ohni", "1.3"), "gsee": ("gseh", "1.3"), "gschee": ("gscheh", "1.3"),
    "leert": ("lehrt", "1.3"), "gleert": ("glehrt", "1.3"), "leerer": ("lehrer", "1.3"),
    "gläämt": ("glähmt", "1.3"), "gläämte": ("glähmte", "1.3"), "faare": ("fahre", "1.3"), "faart": ("fahrt", "1.3"),
    "gfaare": ("gfahre", "1.3"), "waar": ("wahr", "1.3"), "waarhäit": ("wahrheit", "1.3"), "zie": ("zieh", "1.3"),
    "ziend": ("ziehnd", "1.3"),
    # 1.4 ei statt äi
    "zwäi": ("zwei", "1.4"), "gäischt": ("geischt", "1.4"),
    "häilig": ("heilig", "1.4"), "häilige": ("heilige", "1.4"), "käi": ("kei", "1.4"), "äis": ("eis", "1.4"),
    # 1.5 ie nur Zwielaut
    "wieder": ("wider", "1.5"), "viel": ("vil", "1.5"), "vieli": ("vili", "1.5"), "spiele": ("spile", "1.5"),
    # 1.10 Partizip ohne gg-/gch-
    "ggää": ("gää", "1.10"), "ggange": ("gange", "1.10"), "ggässe": ("gässe", "1.10"), "gchauft": ("kauft", "1.10"),
    "praacht": ("bracht", "1.10"), "ggäh": ("gää", "1.10"),
    # Entscheid Mänsch
    "mäntsch": ("mänsch", "Entscheid"), "mäntsche": ("mänsche", "Entscheid"),
    # 2 Formen
    "üs": ("öis", "2"), "üse": ("öise", "2"), "üsi": ("öisi", "2"), "üses": ("öises", "2"), "üsere": ("öisere", "2"),
    "üsem": ("öisem", "2"), "sie": ("si", "2"), "ihr": ("ir / ire", "2"), "nüt": ("nüüt", "2"), "öpis": ("öppis", "2"),
    "gsi": ("gsii", "2"),
    "eu": ("öi", "2"), "euch": ("öi", "2"), "eue": ("öie", "2"), "eui": ("öii", "2"), "wer": ("wär", "2"),
    "demit": ("damit", "2"), "tämpel": ("tempel", "3"), "ärde": ("erde", "1.6"), "drüü": ("drü", "2"),
    "brocht": ("bracht", "1.10"), "gha": ("ghaa", "2"), "brüedere": ("brüeder", "3"),
    # 3 Wortwahl: falsche Vermundartlichung
    "gfüel": ("gfühl", "3"), "stuefe": ("stufe", "3"),
    # Präteritum (2 Verb)
    "war": ("isch … gsii", "2 Präteritum"), "waren": ("sind … gsii", "2 Präteritum"),
    "hatte": ("hät … ghaa", "2 Präteritum"), "hatten": ("händ … ghaa", "2 Präteritum"),
    "kam": ("isch … choo", "2 Präteritum"), "kamen": ("sind … choo", "2 Präteritum"),
    "sagte": ("hät … gseit", "2 Präteritum"), "sagten": ("händ … gseit", "2 Präteritum"),
    "ging": ("isch … gange", "2 Präteritum"), "gingen": ("sind … gange", "2 Präteritum"),
    "sprach": ("hät … gseit", "2 Präteritum"), "wurde": ("isch … worde", "2 Präteritum"),
    "wurden": ("sind … worde", "2 Präteritum"),
}


# Ergänzungen aus der Neuübersetzung 2026-11-21 (Abschnitt 2 «Weitere Festlegungen» und Regeln 1.3, 1.6, 1.8, 1.13)
_ERGAENZT = {
    "1.3": "broot taag aabig raat schlaaf schlaafe lüüg ee vee befeel befole loo oor zää zäät gwont seer "
           "nää schöön böös hööch nööch nooch ääre zäänte bewaare zale",
    "1.6": "härz härze ärnt ärnte gärn stärbe ewägg weg",
    "1.8": "könig könige knecht knächt",
    "2": "zwee zwo füüf ali mane irne öisne welle sölle werum sig sigi seg seigid heig heg häig heiged heigid "
         "wärdi wärdid wüssid übercho niemert chünige jumpfere gsehne frögt",
    "3": "himel schriftgleerte schriftgleert schriftgelehrte hüchler find spraach spraache schleeg uussag lieferet "
         "fischternis fischteri tämpelwiiig brüedere stedt diräkt tumm",
}
_ERGAENZT["Runde 3"] = ("läär lääre lääri lääres spaat spoot spööter schöön schööni schööner schöönscht chräit "
                       "gchräit dräit umdräit gsät chilche volch hääggli hääkli wortlut dem bliibid glaubid "
                       "dörfid seigid")
_ZIEL_R3 = {"läär": "leer", "lääre": "leere", "lääri": "leeri", "lääres": "leeres", "spaat": "spät", "spoot": "spät",
            "spööter": "spöter", "schöön": "schön", "schööni": "schöni", "schööner": "schöner",
            "schöönscht": "schönscht", "chräit": "chräht", "gchräit": "gchräht", "dräit": "dräht", "umdräit": "umdräht",
            "gsät": "gsäit", "chilche": "chile", "volch": "volk", "hääggli": "häggli", "hääkli": "häggli",
            "wortlut": "wortluut", "dem": "däm", "bliibid": "bliibed", "glaubid": "glaubed",
            "dörfid": "dörfed", "seigid": "seiged"}
_ERGAENZT["Runde 4"] = ("zügnis zügnisse ellei det gförchtet förchte förcht förchted verriisse umchert umchere umchered "
                       "umgchert chräie erniedriget erniedrige aagchündt stärn stärne eues voruusgseit voruussag "
                       "voruussetze voruusgsetzt chilelich chilchlich straaf düütsch düütschi düütsche züridüütsch")
_ZIEL_R4 = {"zügnis": "züügnis", "zügnisse": "züügnisse", "ellei": "elei", "det": "deet", "gförchtet": "gfürchtet",
            "förchte": "fürchte", "förcht": "fürcht", "förchted": "fürchted", "verriisse": "verrisse",
            "umchert": "umchehrt", "umchere": "umchehre", "umchered": "umchehred", "umgchert": "umgchehrt",
            "chräie": "chrähe", "erniedriget": "ernidriget", "erniedrige": "ernidrige", "aagchündt": "aagchündet",
            "stärn": "stern", "stärne": "sterne", "eues": "öies", "voruusgseit": "vorusgseit",
            "voruussag": "vorussag", "voruussetze": "vorussetze", "voruusgsetzt": "vorusgsetzt",
            "chilelich": "chirchlich", "chilchlich": "chirchlich", "straaf": "straf",
            "düütsch": "tüütsch", "düütschi": "tüütschi", "düütsche": "tüütsche", "züridüütsch": "züritüütsch"}
_ERGAENZT["2 (2026-12-28)"] = "böim abzele uusrächne zuekumft"   # aus der Prüfung von 3. Mose
# Abgleich über alle Bücher nach der ersten Übersetzungsrunde: Formen, die das Regelwerk schon entscheidet
_ERGAENZT["2 (2026-12-28, Abgleich)"] = ("brueder berg berge greber prophetegreber gescht reie reiefolg chünig ehner forcht schwer "
                                         "mazedonie stah will müesse naagjagt naajage "
                                         "näbe beziet erliichterig erliichterige zmitts naahuet philischter zeerscht versteckted iren fählt fähled verfählt wuchefescht")
_ZIEL_ABGLEICH = {"brueder": "brüeder", "berg": "bärg", "berge": "bärge", "greber": "gräber", "prophetegreber": "prophetegräber",
                  "gescht": "gäscht", "reie": "reihe", "reiefolg": "reihefolg", "chünig": "chönig", "ehner": "eher",
                  "forcht": "furcht", "schwer": "schwär", "mazedonie": "makedonie", "stah": "staa", "will": "wott / wil", "müesse": "müese",
                  "naagjagt": "nachegjagt", "naajage": "nachejage",
                  "näbe": "näbed", "beziet": "bezieht", "erliichterig": "erliechterig", "erliichterige": "erliechterige", "zmitts": "zmitzt", "naahuet": "nachhuet", "philischter": "philister", "zeerscht": "zerscht", "versteckted": "verstecked", "iren": "ire",
                  "fählt": "fehlt", "fähled": "fehled", "verfählt": "verfehlt", "wuchefescht": "wuchefäscht"}
# Vergleich mit echten Züritüütsch-Texten (2026-12-28, docs/ZUERITUEUETSCH.md «Festlegungen aus dem Vergleich»): eine Form je Wort.
# Ganze Wortfamilien stehen in STAEMME.
_ZIEL_VERGLEICH = {
    "nume": "nur", "numme": "nur", "leg": "legg", "tribt": "triibt", "ustribt": "ustriibt", "vertribt": "vertriibt", "betribt": "betriibt",
    "kenne": "känne", "kenned": "känned", "gmeldet": "gmäldet", "talent": "talänt", "schwert": "schwärt", "schwefel": "schwäfel", "tenn": "tänn",
    "weggange": "wäggange", "wäggnimmt": "wägnimmt", "bretter": "brätter", "indäm": "indem", "stärbed": "sterbed", "befäle": "befehle",
    "befähl": "befehl", "befelshaber": "befehlshaber", "befählshaber": "befehlshaber", "fälse": "felse", "äbeso": "ebeso", "vorhär": "vorher",
    "lengi": "längi", "lenger": "länger", "wem": "wäm", "zähnte": "zehnte", "stäle": "stähle", "narig": "nahrig", "blaase": "blase",
    "blaast": "blast", "ufblaase": "ufblase", "ufblaast": "ufblast", "schooss": "schoss", "rach": "raach", "plaant": "plant", "ruehm": "ruem",
    "rueh": "rue", "unrueh": "unrue", "unruehe": "unrue", "muetter": "mueter", "muetterliib": "mueterliib", "vilicht": "villicht",
    "befil": "befiehl", "bätet": "bättet", "versiglet": "versieglet", "nümme": "nüme", "devoo": "devo", "hüttige": "hütige",
    "hüttigi": "hütigi", "chömmende": "chömende", "chönted": "chönnted", "vorus": "voruus", "voruusgange": "vorusgange", "daastaa": "dastaa",
    "zruggää": "zrugggää", "allei": "elei", "denn": "dänn", "friede": "fride", "emene": "eme", "irer": "irere", "ärn": "ernte",
    "hüchelei": "hüüchelei", "glichnis": "gliichnis", "opfergaab": "opfergab", "muess": "mues", "chönne": "chöne", "usggange": "usgange",
    "schwigervatter": "schwiegervatter", "schwiegervater": "schwiegervatter", "schwiegermuetter": "schwiegermueter", "änet": "ännet", "toterich": "toteriich", "füfzä": "füfzäh", "verfälig": "verfehlig",
    "passamaal": "passamahl", "menschesohn": "mänschesohn", "chum": "chume", "gschieht": "gscheht", "gschiet": "gscheht", "gstärkt": "gstärcht",
    "dört": "deet", "dörthi": "deethii", "dörthii": "deethii", "moorn": "morn",
    "dethii": "deethii", "dethi": "deethii", "dethär": "deethär", "tänke": "dänke", "tänk": "dänk", "tänkt": "dänkt", "tänked": "dänked", "tänksch": "dänksch",
    "tüüte": "düüte", "tüütet": "düütet", "tüüted": "düüted", "tüütli": "düütli", "tüütlich": "düütlich", "tüütlichi": "düütlichi", "tüütlicher": "düütlicher"}
_ERGAENZT["Vergleich 2026-12-28"] = " ".join(_ZIEL_VERGLEICH)
# Angleichung nach der Mundartprüfung (2027-01-01, docs/ZUERITUEUETSCH.md «Angleichung vom 1.1.2027»): Formen mit klarer Mehrheit im Bestand
_ZIEL_2027 = {"mitten": "zmitzt", "mitts": "zmitzt", "lugner": "lügner", "gsündigt": "gsündiget", "jeder": "jedere", "grüeze": "grüesse", "grüezt": "grüesst",
              "reut": "röit", "greut": "gröit", "freut": "fröit", "gfreut": "gfröit", "unchruut": "uchruut"}
_ERGAENZT["Angleichung 2027-01-01"] = " ".join(_ZIEL_2027)
_ZIEL_LEV = {"böim": "bäum", "abzele": "abzelle", "uusrächne": "usrächne", "zuekumft": "zuekunft"}
_ZIEL = {
    "broot": "brot", "taag": "tag", "aabig": "abig", "raat": "rat", "schlaaf": "schlaf",
    "schlaafe": "schlafe", "lüüg": "lüg", "ee": "ehe", "vee": "veh", "befeel": "befehl", "befole": "befohle",
    "loo": "lohn", "oor": "ohr", "zää": "zäh", "zäät": "zäht", "gwont": "gwohnt", "seer": "sehr", "nää": "näh",
    "schöön": "schön", "böös": "bös", "hööch": "höch", "nööch": "nöch", "nooch": "nöch", "ääre": "ähre",
    "zäänte": "zehnte", "bewaare": "bewahre", "zale": "zahle", "härz": "herz", "härze": "herze", "ärnt": "ernte",
    "ärnte": "ernte", "gärn": "gern", "stärbe": "sterbe", "ewägg": "wäg", "weg": "wäg", "könig": "chönig",
    "könige": "chönige", "knecht": "chnächt", "knächt": "chnächt", "zwee": "zwei", "zwo": "zwei", "füüf": "föif",
    "ali": "alli", "mane": "manne", "irne": "ire", "öisne": "öise", "welle": "wele", "sölle": "söle",
    "liged": "ligged", "boued": "baued", "werum": "wieso", "sig": "seig", "sigi": "seig", "seg": "seig", "seigid": "seiged", "heig": "heb", "heg": "heb",
    "häig": "heb", "heiged": "hebed", "heigid": "hebed", "wärdi": "wärd", "wärdid": "wärded",
    "wüssid": "wüssed", "übercho": "überchoo", "niemert": "niemer", "chünige": "chönige", "jumpfere": "jungfraue",
    "gsehne": "gseh", "frögt": "fröget", "himel": "himmel", "schriftgleerte": "schriftglehrte",
    "schriftgleert": "schriftglehrt", "schriftgelehrte": "schriftglehrte", "hüchler": "hüüchler", "find": "fiind",
    "spraach": "sprach", "spraache": "sprache", "schleeg": "schläg", "uussag": "ussag", "lieferet": "liferet",
    "fischternis": "dunkelheit", "fischteri": "dunkelheit", "tämpelwiiig": "tempelweihi", "brüedere": "brüeder",
    "stedt": "städt", "diräkt": "direkt", "tumm": "dumm",
}
_ZIEL.update(_ZIEL_R3)
_ZIEL.update(_ZIEL_R4)
_ZIEL.update(_ZIEL_LEV)
_ZIEL.update(_ZIEL_ABGLEICH)
_ZIEL.update(_ZIEL_VERGLEICH)
_ZIEL.update(_ZIEL_2027)
for _regel, _woerter in _ERGAENZT.items():
    for _w in _woerter.split():
        WORTLISTE.setdefault(_w, (_ZIEL[_w], _regel))

# Formen, die automatisch ersetzt werden dürfen (eindeutig, nur in Mundart-Texten); alle übrigen nur melden.
NICHT_AUTOMATISCH = {"ihr", "war", "waren", "hatte", "hatten", "kam", "kamen", "sagte", "sagten", "ging", "gingen",
                     "sprach", "wurde", "wurden", "weg", "find", "ee", "ali", "zale", "sig", "heg", "seg", "gha", "loo", "dem"}

MUSTER = [
    # Entscheid Andi Neck 2026-11-24: «selig» wie gesprochen; Gott und Jesus ohne Artikel (de Heilig Geischt mit Artikel)
    (re.compile(r"\b[Ss]älig"), "sälig", "3 selig", "selig"),
    # «zum Gott d Ehr z gää» (Zweck: zum … z) bleibt; «em» ist oft Fürwort («seit em Jesus» = sagt ihm Jesus)
    # Gott mit Bestimmung ist Gattungswort und behält den Artikel (Entscheid Andi Neck 2026-11-24): «de Gott vom
    # Abraham», «de Gott vo Israel»; mit Adjektiv («de einzig wahr Gott») trifft das Muster ohnehin nicht. Ebenso mit
    # einschränkendem Bezugssatz: «De Gott, wo mini Vätter …» (1. Mose 48,15; docs/ZUERITUEUETSCH.md)
    (re.compile(r"\b(?:[Dd]e|[Vv]om|[Bb]im) (?:Jesus|Gott(?! (?:und Vatter )?vom?\b|, won?\b))\b|\b[Zz]um (?:Jesus|Gott(?! (?:und Vatter )?vom?\b|, won?\b))\b(?![^.,;:!?»]{0,40}\bz [a-zäöü])"), "Artikel vor Gott/Jesus", "2 Artikel", "Jesus, Gott; vo/zu/bi Jesus"),
    # Gegenrichtung: «Gott vo Israel», «Gott vom Fride» ohne Artikel → «de Gott vo …»; ausgenommen, wo «vo/vom» zum Verb
    # oder zu einem anderen Wort gehört («Gott vo ganzem Herze liebe», «laat Gott vom Böse ab», «was Gott vo sich seit»,
    # «underscheidet de Geischt vo Gott vom Geischt …», «hät Gott vo de Tote uferweckt»)
    # In der Anrede steht «du» statt des Artikels: «JHWH, du Gott vo de Heerschare» (Psalmen, 2026-12-31)
    (re.compile(r"(?<!\b[Dd]e )(?<!\b[Ee]n )(?<!\b[Ee]m )(?<!\b[Vv]om )(?<!\b[Zz]um )(?<!\b[Bb]im )(?<!\b[Ii]m )(?<!\bkei )(?<!\bkein )"
                r"(?<!\bsin )(?<!\bmin )(?<!\bdin )(?<!\böise )(?<!\b[Dd]u )\bGott vom? (?!ganzem\b|sich\b|Böse\b|Chliinere\b|Geischt\b|de Tote\b)"), "Gott vo … ohne Artikel", "2 Artikel", "de Gott vo …"),
    # nicht umschreiben mit «em Abraham sin Gott» (Entscheid Andi Neck 2026-11-24)
    (re.compile(r"\bem [A-ZÄÖÜ][a-zäöü]+ sin Gott\b"), "em … sin Gott", "2 Artikel", "de Gott vom …"),
    # vergää (vergeben: er vergit) ≠ vergaa (vergehen: es vergaat) – Sünde und Schuld werden vergää (Prüfung 2026-11-24)
    (re.compile(r"\bverg(?:aa?(?:t|nd|sch)?|ää(?:t|nd|sch))\b(?=[^.;:!?]{0,40}\b(?:Sünd|Schuld))|\b(?:Sünd|Schuld)[a-zäöü]*\b[^.;:!?]{0,20}\bverg(?:aa?t?|äät)\b"), "vergaa statt vergää", "2 Wortwahl", "er vergit, vergää"),
    (re.compile(r"[èòùì]"), "Sonderzeichen", "1.1", "nur ä, ö, ü"),
    (re.compile(r"\bum z\b", re.I), "um z", "2 Infinitiv", "zum / damit"),
    (re.compile(r"[A-Za-zäöü]['’][A-Za-zäöü]|(?<![A-Za-zäöü])['’]s\b|\b[sdz]['’]"), "Apostroph", "1.11", "ohne Apostroph"),
    (re.compile(r"\bdes\b"), "Genitiv «des»", "2 Genitiv", "vo + Dativ"),
    (re.compile(r"\b(?:[Ww]o|[Ww]ie|[Zz]ue|[Cc]ha) (?:er|es|em|en)\b"), "Gleit-n fehlt", "1.12", "won er, wien es, zuen em, chan er; auch vor dem Artikel: won en Maa, chan en Lahme"),
    (re.compile(r"\b(?:[Ww]on|[Ww]ien) (?:ich|si|me|mer|ir)\b"), "Gleit-n zu viel", "1.12", "wo ich, wie si"),
    (re.compile(r"\b(?!(?:Sprung|Ursprung|Absprung|Schwung|Zwung|[A-ZÄÖÜa-zäöü]*[Zz]unge)\b)[A-ZÄÖÜ][a-zäöü]+ung(?:e|en)?\b"), "Endung -ung", "1.13", "-ig"),
    (re.compile(r"\b(?:sinds|solls|isch's|hät's|gits)\b"), "Kleinwort angehängt", "1.11", "sind s, soll s"),
]

# Abgleich 2026-12-28 (docs/ZUERITUEUETSCH.md): eindeutige Wortgrenzen, Zusammenziehungen und das Partizip «blibe».
# (Muster, Ersatz, Regel, Vorschlag); gemeldet von pruefe() und angewendet von ersetze()
_PERFEKT = r"(?:isch|sind|seig|seiged|bisch|(?<=\bich )bi(?! (?:öi|öine|ihm|ine|dir|ire)\b)|wäred|wär)"   # «bi» allein ist meist das Verhältniswort
_INFINITIV = r"(?:söll\w*|söled|sölid|wird|wirsch|wärded|wott|wele|wänd|cha|chan|chasch|chönd|chöne|chönnt\w*|mues|muesch|müend|müese|la|laa|laat|lönd|z|möcht\w*|darf|dörf\w*|sött\w*|würd\w*|zum|am)"
# Wortfamilien: derselbe Stamm in allen Beugungen und Zusammensetzungen gleich (Muster, Ersatz, Vorschlag)
STAEMME = [
    (r"([Gg])ebätt|([Gg])ebet(?=s?\b|s[a-z])", lambda m: (m.group(1) or m.group(2)) + "ebät", "Gebät (Nomen), bätte (Verb)"),
    (r"(?<!\b[Bb]e)(?<!\b[Gg]e)(?<!ol)(?<!vi)(?<![Pp]f)(?<![a-zäöü]be)leg(?=e\b|ed\b)", "legg", "legge, legged"),
    (r"\bLeg(?=e\b|ed\b)", "Legg", "legge, legged"),
    (r"(?<!\b[Bb]e)(?<![Pp]f)(?<!gepf)legt\b", "leit", "leit, gleit"),
    (r"([Dd])rissg", r"\1riissg", "driissg"),
    (r"([Qq])uäll", r"\1uell", "Quelle"),
    (r"(?<![Ss]ch)([Ww])ärf(?=e|t\b)", r"\1erf", "werfe (vor r bleibt e)"),
    (r"([Ss])chmärz", r"\1chmerz", "Schmerz (vor r bleibt e)"),
    (r"([Ss])chnäll", r"\1chnell", "schnell"),
    (r"([Ff])undamänt", r"\1undament", "Fundament"),
    (r"([Bb])rech(?=[a-z])", r"\1räch", "bräche"),
    (r"(?<!\b[Ww]et)([Tt])renn(?=e|t|ig)", r"\1ränn", "tränne"),
    (r"([Ss])treng", r"\1träng", "sträng"),
    (r"\b([Ee])lend", r"\1länd", "eländ"),
    (r"([Vv])ollend", r"\1olländ", "volländet"),
    (r"([Bb])efleck", r"\1efläck", "befläckt"),
    (r"([Rr])echn(?=e|ig)", r"\1ächn", "rächne"),
    (r"([Ff])eind", r"\1iind", "Fiind"),
    (r"([Ww])onig", r"\1ohnig", "Wohnig"),
    (r"([Ss])chwüür", r"\1chwür", "Gschwür, Schwür"),
    (r"([Rr])u(?:hig|eig)", r"\1uehig", "ruehig, beruehige"),
    (r"([Tt])rett(?=ig|ne\b)", r"\1rätt", "überträttig"),
    (r"([Tt])räit\b", r"\1reit", "treit, überträit → übertreit"),
    (r"\b([Ss])chwiger(?=sohn|söhn|tocht|töcht|mueter|muetter|vat|elt)", r"\1chwieger", "Schwieger-"),
    (r"\bKlag", "Chlag", "Chlag, chlage"),
    (r"(?<![Bb]e)(?<!Zi)klag", "chlag", "Chlag, aachlage, Totechlag (aber: beklage)"),
    (r"(?<![Ss])([Cc])hlaag(?=t?\b)", r"\1hlag", "Chlag, chlagt"),
    (r"(\b|Öl|öl|Tempel|Wii)([Bb])erg(?=predig|land|e?\b)", r"\1\2ärg", "Bärg, Ölbärg"),
]
# Entscheid Andi Neck 2026-12-31 nach Vorlage mit Satzbeispielen (docs/ZUERITUEUETSCH.md «Entscheide vom 31.12.2026»)
STAEMME_ENTSCHEID = [
    (r"([Gg])uldig", r"\1oldig", "goldig"),
    (r"([Ff])indet\b", r"\1indt", "findt"),
    (r"(?<![Vv])([Ee])rklär", r"\1rchlär", "erchläre, Erchlärig (aber: verkläre)"),
    (r"\b([Ss])ettig", r"\1öttig", "söttig, söttigi, söttigs"),
    (r"\b([Ss])ibet(?=(?:e[nmr]?|i|s)?\b)", r"\1ibt", "am sibte Tag (aber: sibetuusig)"),
    (r"\b([Bb]ef|[Ee]mpf)ih?l(?=t?\b|sch\b)", r"\1iehl", "befiehlt, empfiehlt"),
    (r"([Gg])ibe\b", r"\1ib", "ich gib"),
    (r"([Aa])chtzg", r"\1chzg", "achzg"),
    (r"\b([Ee])igetli", r"\1igentli", "eigentli"),
    (r"\b([Ee])iget(?=(?:e|i|er|em)\b)", r"\1igen", "eigeni, eigene (aber: Eigetum)"),
    (r"\b([Ee])igets\b", r"\1iges", "es eiges Huus"),
]
# Angleichung vom 1.1.2027
STAEMME_2027 = [
    (r"\b(?:Fii|Fi)n?schter(?:i|nis)\b", "Dunkelheit", "Dunkelheit (Entscheid Andi Neck 2027-01-01; «Sunnefinschternis» bleibt)"),
    (r"\b([Ff])üüre(?=[a-zäöü])", r"\1üre", "fürechoo, fürenäh (aber: s Füüre = Feuern)"),
    (r"([Ff])aar(?=e|t|\b)", r"\1ahr", "überegfahre, Gfahr (Dehnungs-h)"),
    (r"\bhab\b", "häb", "häb kei Angscht"),
    (r"\bHab(?= kei)", "Häb", "häb kei Angscht"),
    (r"\bmitte\b", "zmitzt", "zmitzt"),
    (r"\breue\b", "röie", "röie (das Nomen Reue bleibt)"),
    (r"\bMitte(?= (?:im?|in|under|us|dur|drii)\b)", "Zmitzt", "zmitzt (das Nomen heisst d Mitti)"),
]
# Entscheid Andi Neck 2027-01-01, zweite Runde: «nonig», «Liib», «dunkel», «suscht» («in öis» und «säg ich» stehen bei den satzabhängigen Regeln)
_FI = r"(?:iischter|inschter|inster)"
STAEMME_SIEBEN = [
    (r"\b([Nn])o nöd\b", r"\1onig", "nonig (noch nicht)"),
    (r"\b([Uu]mes|[Ss])usch\b", r"\1uscht", "suscht"),
    (rf"\b([Vv])erf{_FI}t(?=er\b|e\b|i\b)", r"\1erdunklet", "verdunklet"),
    (rf"\b([Vv])erf{_FI}", r"\1erdunkl", "verdunklet, Verdunklig"),
    (rf"\bf{_FI}(?=(?:s?)\b)", "dunkel", "dunkel (bei Gesicht und Blick eine andere Wendung: truurig, bös)"),
    (rf"\bF{_FI}(?=(?:s?)\b)", "Dunkel", "dunkel"),
    (rf"\bf{_FI}(?=(?:e|i|er|em)\b)", "dunkl", "im Dunkle, dunkli Wolche"),
    (rf"\bF{_FI}(?=(?:e|er|em)\b)", "Dunkl", "im Dunkle, dunkli Wolche"),
    (r"\b([Ii])n? im\b", r"\1n ihm", "in ihm"),
]
ABGLEICH = [
    *((re.compile(rx), neu, "Entscheid 2027-01-01", hinweis) for rx, neu, hinweis in STAEMME_SIEBEN),
    *((re.compile(rx), neu, "Angleichung 2027-01-01", hinweis) for rx, neu, hinweis in STAEMME_2027),
    *((re.compile(rx), neu, "Vergleich 2026-12-28", hinweis) for rx, neu, hinweis in STAEMME),
    *((re.compile(rx), neu, "Entscheid 2026-12-31", hinweis) for rx, neu, hinweis in STAEMME_ENTSCHEID),
    (re.compile(r"\b([Bb])i(?= ich\b)"), r"\1in", "Vergleich 2026-12-28", "bin ich (sonst bi)"),
    (re.compile(r"\b([Ss]o) spricht(?= (?:JHWH|de)\b)"), r"\1 seit", "Leitbegriffe", "So seit JHWH (Botenformel)"),
    (re.compile(r"\b([Bb])in\b(?! ich\b)"), r"\1i", "Vergleich 2026-12-28", "bi (nur vor ich: bin ich)"),
    (re.compile(r"\b([Cc]h)a(?= ich\b)"), r"\1an", "Vergleich 2026-12-28", "chan ich"),
    (re.compile(r"\b(?<![Ii]m )([Nn])u\b"), r"\1ur", "Vergleich 2026-12-28", "nur («im Nu» bleibt)"),
    (re.compile(r"\b([Ii])nez(?=(?:gaa|choo|bringe|fahre|luege)\b)"), r"\1ne z ", "2 Richtungswörter", "ine z gaa"),
    (re.compile(r"\b([Ii])ne(?!nand|rlich|z(?:gaa|choo|bringe|fahre|luege)\b)(?=[a-zäöü]{3,})"), r"\1ne ", "2 Richtungswörter", "ine gaa, ine choo (getrennt)"),
    (re.compile(r"\b([Vv]o|[Zz]u|[Aa]|[Ii]) eme\b"), lambda m: {"vo": "vomene", "zu": "zumene", "a": "amene", "i": "imene"}[m.group(1).lower()] if m.group(1).islower()
        else {"vo": "Vomene", "zu": "Zumene", "a": "Amene", "i": "Imene"}[m.group(1).lower()], "2 Artikel", "vomene, zumene, amene, imene"),
    (re.compile(r"\bnere\b"), "ere", "2 Artikel", "vo ere, i ere, zu ere"),
    (re.compile(r"\b([Ii])n (?=\[\[)"), r"\1 ", "2 Artikel", "i [[Stelle]]"),
    (re.compile(r"\b([Ww])äg em\b"), r"\1äge em", "3 Wortschatz", "wäge em"),
    (re.compile(r"\b([Ss]) (hebräisch|griechisch|aramäisch)e (?=[A-ZÄÖÜ])"), r"\1 \2 ", "2 Adjektiv", "s hebräisch Wort"),
    (re.compile(r"\b([Ee])ntgäge choo\b"), r"\1ntgägechoo", "2 Richtungswörter", "entgägechoo"),
    (re.compile(r"\b([Ss]|[Aa]m|[Ii]m|[Zz]um|[Bb]im|[Vv]om|[Ee]s|[Dd]äm|[Dd]as) Fescht\b"), r"\1 Fäscht", "3 Wortschatz", "s Fäscht (Fest), fescht (fest)"),
    (re.compile(r"\bFescht(?=mahl|ässe|tag|tääg|täg|ziit|versammlig|opfer|chleid)"), "Fäscht", "3 Wortschatz", "Fäschtmahl, Fäschttag (Fest), fescht (fest)"),
    (re.compile(r"\b([Gg])ang ich\b"), r"\1aan ich", "2 Verb", "gaan ich"),
    (re.compile(r"\b([Ii])ch gang\b"), r"\1ch gaa", "2 Verb", "ich gaa"),
    (re.compile(r"\b([Ii])ch (gaa|staa|laa)ne\b"), r"\1ch \2", "2 Verb", "ich gaa, ich staa"),
    (re.compile(r"(?<!Sigmund )\bFreud\b"), "Fröid", "1 Laute", "Fröid"),
    (re.compile(r"\bz [Gg]rund(?= (?:gaa|gang\w*|gaat|gönd|gange|richt\w*)\b)|(?<=\bsich )z [Gg]rund\b"), "zgrund", "3 Wortschatz", "zgrund gaa, zgrund richte"),
    (re.compile(r"\bggulte\b"), "gulte", "2 Verb", "gulte (von gälte)"),
    (re.compile(r"\b([Ee]) ((?:gross[ie] |chli[ini]* )?«?)Chammere\b"), r"\1 \2Chammer", "3 Wortschatz", "e Chammer, Mehrzahl d Chammere"),
    (re.compile(r"\b(inner[e]?|chüele|obere) Chammere\b"), r"\1 Chammer", "3 Wortschatz", "di inner Chammer, Mehrzahl d Chammere"),
    (re.compile(r"\b([Ii])n ere (?=(?:[a-zäöü]+ )?[A-ZÄÖÜ])"), r"\1 ere ", "2 Artikel", "i ere"),
    (re.compile(r"\b([Aa]) s(?= [A-Za-zÄÖÜäöü«‹])"), r"\1s", "2 Artikel", "as (an das), is (in das)"),
    (re.compile(r"\b([Ii]) s(?= [A-ZÄÖÜ])"), r"\1s", "2 Artikel", "as (an das), is (in das)"),
    (re.compile(r"\b(zrugg|übrig|über)?bliibe(?= (?:z sii|" + _PERFEKT + r")\b)"), r"\1blibe", "2 Partizip", "blibe (geblieben), bliibe (bleiben)"),
    (re.compile(r"\b(" + _PERFEKT + r"\b(?:(?!\b" + _INFINITIV + r"\b)[^.,;:!?«»‹›–]){1,80}?\b(?:zrugg|übrig|über)?)bliibe\b"), r"\1blibe", "2 Partizip", "blibe (geblieben), bliibe (bleiben)"),
    (re.compile(r"\b((?:hät|händ|han|häsch|heb|hebed)\b(?:(?!\b" + _INFINITIV + r"\b)[^.,;:!?«»‹›–]){1,60}?\b)priise\b"), r"\1prise", "2 Partizip", "prise (gepriesen), priise (preisen)"),
    (re.compile(r"\bpriise(?= (?:händ|hät|worde|wärded|wird)\b)"), "prise", "2 Partizip", "prise (gepriesen), priise (preisen)"),
    (re.compile(r"\b((?:wird|wärded)\b[^.;:!?«»]{0,60}\b(?:selig|als Heil) )priise\b"), r"\1prise", "2 Partizip", "prise (gepriesen), priise (preisen)"),
    (re.compile(r"\b(" + _INFINITIV + r"\b[^.;:!?«»‹›]{1,60}?\b(?:häre|uf|füre|ii))trette\b"), r"\1trete", "2 Verb", "häretrete (Grundform), häreträtte (Mittelwort)"),
    (re.compile(r"\bz träte\b"), "z trete", "2 Verb", "trete (Grundform), träte (Mittelwort)"),
    (re.compile(r"\b(söll\b[^.;:!?«»]{1,60}?\b)träte\b"), r"\1trete", "2 Verb", "trete (Grundform), träte (Mittelwort)"),
    (re.compile(r"\b([Ii])n eme\b"), r"\1mene", "2 Artikel", "imene"),
    (re.compile(r"\b([Ii])n ?ere\b"), r"\1 ere", "2 Artikel", "i ere"),
    (re.compile(r"\b([Vv]o|[Bb]i|[Aa])nere\b"), r"\1 ere", "2 Artikel", "vo ere, bi ere, a ere"),
    (re.compile(r"\b(häre|uf|füre)trette(?=, zum\b)"), r"\1trete", "2 Verb", "häretrete (Grundform), häreträtte (Mittelwort)"),
    (re.compile(r"\b(häre|uf|füre|ii|ver)trette\b"), r"\1trätte", "2 Verb", "häretrete (Grundform), häreträtte (Mittelwort)"),
]

_GLEIT = re.compile(r"\b([Ww]o|[Ww]ie|[Zz]ue|[Cc]ha) (er|es|em|en)\b")
_GLEIT_ZUVIEL = re.compile(r"\b([Ww]o|[Ww]ie)n (ich|si|me|mer|ir|s|alli|irgend|iifrig|imene)\b")


# Formen, die vom Satz abhängen (Entscheid 2026-12-31). Die Muster lesen auch über Wortnummern hinweg («[zu]{4} ihm{5}»).
_MARKE = r"(?:\]?\{[\d,-]+\})?"
_EIGET = re.compile(rf"(?:\b(\w+)({_MARKE} \[?))?\b([Ee])iget\b")
_ZU_IHM = re.compile(rf"\bzu({_MARKE} \[?)ihm\b")
_BETONT_VOR = re.compile(r"\b(?:au|wänd mir|ghör\w*(?: (?:dä|die|das|er|si|es|mir|ir|nöd|alles|niemer|öpper)){0,2})$")   # nicht «händ das ghört und händ zu ihm gseit»
_BETONT_NACH = re.compile(r" (?:ghör|elei\b|sälber\b|(?:und|oder) zu[mr]?\b|usegaa, vor s Lager)")
_VORANGESTELLT = re.compile(r" (?:seit|säged|wird|redt)\b")   # «und zu ihm seit er: …»


def _eiget(m):
    """Unverändertes «eiget»: weiblich «eigeni», nach «es/keis» «eiges», sonst «eigene» («sini eigeni Stadt», «es eiges Grab», «sis eigene Huus»)."""
    w = (m.group(1) or "").lower()
    form = "eigeni" if w.endswith("i") or w == "e" else "eiges" if w in ("es", "keis") else "eigene"
    return (m.group(1) or "") + (m.group(2) or "") + m.group(3) + form[1:]


def betont(text, m):
    """«zu ihm» trägt den Ton und bleibt: am Satzanfang (gross geschrieben, kein Fund), vorangestellt, bei «ghöre», «au», «elei»,
    «sälber», neben einem zweiten «zu» und in «also wänd mir zu ihm usegaa» ([[HEB.13.13]])."""
    ohne = lambda s: re.sub(r"\]?\{[\d,-]+\}|\[(?!\[)", "", s)
    vor, nach = ohne(text[:m.start()]).rstrip()[-60:], ohne(text[m.end():])[:30]
    return bool(_BETONT_VOR.search(vor) or _BETONT_NACH.match(nach) or re.search(r"\bund$", vor) and _VORANGESTELLT.match(nach))


# «rüefe» mit Wenfall (Entscheid Andi Neck 2026-12-31): «hät de Mose grüeft», «du häsch mich grüeft». Der Wemfall bleibt bei zuerüefe, nacherüefe
# und nach einem Verhältniswort («hinder em Bueb häre grüeft», «zu dir rüefe»).
_G = rf"{_MARKE} \[?"
_N = r"[A-ZÄÖÜ][\w-]+"
_RUEFE = [re.compile(rf"(?<!\w)(?P<w>em|mim|dim|sim)(?P<g>{_G})(?P<n>{_N})(?=(?:{_G}(?:und{_G}em{_G})?{_N})?{_G}(?:la{_G})?(?:grüeft|rüeft|rüefe)\b)"),
          re.compile(rf"(?<=\brüeft)(?P<v>{_G}(?:(?:er|si|es|JHWH|Jesus|(?:de|d) {_N}){_G})?)(?P<w>em|mim|dim|sim)(?P<g>{_G})(?P<n>{_N})"),
          re.compile(rf"(?<=\brüef)(?P<v>{_G})(?P<w>em|mim|dim|sim)(?P<g>{_G})(?P<n>{_N})"),
          re.compile(rf"(?<!\w)(?P<w>mir|dir)(?P<g>)(?P<n>)(?={_G}(?:grüeft|rüeft)\b)")]
_VERHAELTNIS = re.compile(r"\b(?:zu|zuen|vo|vor|bi|mit|us|uf|i|in|hinder|nach|gäge|under|über|a|an|ab|für|näbed|won?)$", re.I)
_NACHGESTELLT = re.compile(r"^[^.!?:;«»‹›]*\b(?:zue|nache|naa)\b")
_WENFALL = {"em": "de", "mim": "min", "dim": "din", "sim": "sin", "mir": "mich", "dir": "dich"}
_SAECHLICH = {"Volk", "Chind", "Heer", "Land", "Meitli"}


def _rueefe(text):
    """Alle Stellen (Anfang, Ende, Wort, neu), an denen «rüefe» mit dem Wemfall steht."""
    ohne = lambda s: re.sub(r"\]?\{[\d,-]+\}|\[(?!\[)", "", s)
    for rx in _RUEFE:
        for m in rx.finditer(text):
            vor, nach = ohne(text[:m.start("w")]).rstrip(), ohne(text[m.end():])
            if _VERHAELTNIS.search(vor) or _NACHGESTELLT.match(nach):
                continue
            if m["w"] == "mir" and not re.search(r"\bhä(?:t|sch)$", vor):   # «mir» heisst auch «wir»
                continue
            yield m.start("w"), m.end("w"), m["w"], "s" if m["w"] == "em" and m["n"] in _SAECHLICH else _WENFALL[m["w"]]


def rueefe(text):
    for a, e, _, neu in sorted(set(_rueefe(text)), reverse=True):
        text = text[:a] + neu + text[e:]
    # zweites Glied: «rüeft de Mose und em Aaron»
    return re.sub(rf"(\brüeft{_G}(?:(?:er|si|es|JHWH|Jesus|(?:de|d) {_N}){_G})?de{_G}{_N}{_G}und{_G})em(?={_G}{_N})",
                  lambda m: m.group(0) if _NACHGESTELLT.match(text[m.end():]) else m.group(1) + "de", text)


# Weiblicher unbestimmter Artikel vor Vokal «en» (Entscheid Andi Neck 2026-12-31): «en einzigi Stund», «en Antwort», «won en Abgab»; sonst «e gueti Frau».
# «e» ist im Züritüütschen immer der weibliche Artikel (männlich «en», sächlich «es»). Liest über Wortnummern hinweg («[e]{3} einzigi{4}»).
_E_VOKAL = re.compile(rf"(?:(?<![\w-])([Ww]o|[Ww]ie|[Zz]ue|[Cc]ha)({_G}))?(?<![\w-])([Ee])({_G})(?=[aeiouäöüAEIOUÄÖÜ]\w)")


def en_vor_vokal(text):
    return _E_VOKAL.sub(lambda m: (f"{m[1]}n{m[2]}" if m[1] else "") + f"{m[3]}n{m[4]}", text)


# «kei» nach dem Geschlecht (Entscheid Andi Neck 2026-12-31): männlich «kein Maa», weiblich und Mehrzahl «kei Frau», «kei Götter», sächlich «keis Huus»;
# allein stehend «keine», «keini», «keis». Die Listen nennen Wörter, die mit «kei» nur in der Einzahl vorkommen; zusammengesetzte Wörter zählen nach ihrem
# letzten Teil («Lösegäld»). Lautet die Mehrzahl gleich («Stei», «Chind», «Zeiche», «Züüge»), entscheidet der Sinn, das Werkzeug meldet nichts.
_KEIN = """
    Aafang Aahaltspunkt Aalass Aaspruch Aastoss Aate Aateil Akzänt Apparat Artikel Augezüüg Balke Baum Befund Beleg Bestand Betrag Betrug Bewiis Bezug
    Blick Blinde Bode Brief Bruuch Bruutpriis Bund Chessel Chrieg Chönig Dank Deckel Dieb Dokter Durscht Dämon Eigename Einzige Entrunnene Entscheid
    Erfolg Ersatz Ertrag Faarplan Fahrplan Fall Fels Fluech Freibrief Freispruch Fride Gang Geischt Genitiv Glaube Gliichgsinnte Gott Groll Grund
    Grundbsitz Gröiel Grössere Gwünn Gägesatz Gäldbüütel Götz Hagel Halt Hauptsatz Herr Hiiwiis Hirt Hof Hoheprieschter Hund Hung Hunger Iidruck Jubel
    Jud Kadaver Kampf Kuss Lahme Lehrtext Lektoratsentscheid Levit Lohn Luftzug Luut Lärm Maa Makel Mantel Marsch Meineid Mänsch Münzname Naawuchs
    Name Narr Niid Notfall Nutze Nöibekehrte Ort Ortsname Pharao Plan Platz Prophet Punkt Rat Raubvogel Ruechlose Ruem Rueort Rueplatz Räge Saft Satz
    Schade Schatte Schiidsrichter Schlaf Schlag Schmied Schmuck Schnuuf Sinn Sklav Sohn Spatz Speer Spruch Sprössling Stamm Striit Sumpf Suurteig Säge
    Süffel Tau Teil Text Textzüüg Tisch Titel Tod Todesschatte Tribut Troscht Tuusch Ufruer Ufschlag Ufschub Uftrag Umgang Unbefuegte Unbeschnittene
    Underhalt Underschid Underschiid Usgang Usgstossne Usruef Usschluss Uswäg Vatter Vers Verstand Vorrang Vorrat Vorwand Vorwurf Wall Widerspruch
    Widerstand Wii Wiirauch Wiise Wille Wind Wortstamm Wurf Wurm Wächsel Wänn-Satz Wärt Zauber Ziitplan Ziitpunkt Zins Zorn Zuesatz Zuezogne Zwang
    Zwüschefall
""".split()
_KEIS = """
    Aadänke Aasehe Abbild Amen Amt Aramäisch Aug Bekänntnis Bestächigsgäld Betanie Bewusstsii Bild Bildwort Bluet Boot Brot Buech Bürgerrächt Chleid
    Chorn Chriegsgschrei Chriegsvolk Chupfergäld Chönigriich Chöpfli Dihei Ding Entrünne Erbarme Erbrächt Erbteil Ergäbnis Fett Fleisch Fragewort
    Fragmänt Fragwort Frauechleid Futur Fäld Füür Gebiet Gelübd Gfalle Gfühl Gold Gricht Grücht Gschirr Gschänk Gschöpf Gsetz Gsicht Gspröch
    Gspängscht Gspänscht Gstrüüch Gwicht Gwüsse Gägestück Gägeteil Gäld Gäldstuck Götterbild Haar Hauptverb Hauptwort Heer Herz Hindernis
    Hochziitgwand Holz Hosanna Huus Ideal Iise Iisetzigswort Joch Jota Ketiv Lamm Land Leid Läbe Lärmsignal Lösegäld Manna Mass Meitli Mischgwäb
    Misstroue Mitleid Mitliid Mundartwort Muschter Mänschechind Nei Objekt Ohr Partizip Passiv Programm Präteritum Rezept Rind Rohr Rächt Räucherwärch
    Salz Schwärt Schärmässer Silber Singe Sozialprogramm Sprungbei Stammesgebiet Steimal Strau Strichli Subjekt System Tagesliecht Todesurteil Tüechli
    Ufmerke Ungezifer Unglück Unheil Unrächt Urteil Veh Verb Verbot Verdienscht Verfahre Verhältniswort Volk Vorbild Vorhabe Wasser Werturteil
    Widerchäue Wirtschaftsprogramm Wohlgfalle Wort Wärchzüüg Wätter Wüsse Zitat Züügnis Änd Öl Übersetzigswort
""".split()
_KEI_WEIBLICH = re.compile(r"(?:ig|heit|keit|schaft|[Aa]ntwort|[Ff]lamm)$")
_KEI_MEHRZAHL = (("", " Brot mitgnoo"), ("markiert ", " Teil"))   # «keine Brote» ([[MAT.16.7]]), «keine Teile»
_KEI_KOPF = {**{w.lower(): "kein" for w in _KEIN}, **{w.lower(): "keis" for w in _KEIS}}
_KEI = re.compile(rf"(?<![\w-])([Kk]ei[ns]?)(?={_G}[\w«‹„])")
_KEI_FORT = re.compile(r"\s*[«‹„]?((?:(?:so|eso|ganz|grad|meh) )*)((?:[a-zäöü][\wäöü]* ){0,3}?)[«‹„]?([A-ZÄÖÜ][\w-]+)")


def _kei_form(nach):
    """Form vor dem folgenden Text (ohne Wortnummern) oder None, wenn die Regel allein nicht entscheidet."""
    if re.match(r"\s*(?:so |eso )?(?:andere|einzige)\b(?! [A-ZÄÖÜ]\w*er\b)", nach):
        return "kein"
    m = _KEI_FORT.match(nach)
    if not m:
        return None
    adj, nomen = m[2].split(), m[3]
    if adj and (adj[0] in ("und", "oder", "vo", "us", "i", "a", "wie", "im", "am") or len(adj[0]) < 4):
        return None
    if adj and adj[0].endswith("i"):
        return "kei"
    if _KEI_WEIBLICH.search(nomen) and nomen not in _KEIN + _KEIS:
        return "kei"
    n = nomen.lower()
    kopf = n if n in _KEI_KOPF else max((k for k in _KEI_KOPF if len(k) > 3 and n.endswith(k)), key=len, default=None)
    if kopf:
        return _KEI_KOPF[kopf]
    return "keis" if adj and adj[0].endswith("s") else None


def _kei(text):
    """Alle Stellen (Anfang, Ende, Wort, neu), an denen «kei», «kein» oder «keis» nicht zum Geschlecht passt."""
    ohne = lambda s: re.sub(r"\]?\{[\d,-]+\}|\[(?!\[)", "", s)
    for m in _KEI.finditer(text):
        nach = ohne(text[m.end():m.end() + 160])
        vor = ohne(text[max(0, m.start() - 40):m.start()])
        neu = None if any(vor.endswith(v) and nach.startswith(n) for v, n in _KEI_MEHRZAHL) else _kei_form(nach)
        if neu and neu != m[1].lower():
            yield m.start(1), m.end(1), m[1], m[1][0] + neu[1:]


def kei(text):
    for a, e, _, neu in reversed(list(_kei(text))):
        text = text[:a] + neu + text[e:]
    return text


# Angleichung vom 1.1.2027: Regeln, die den Satz brauchen. Jede liefert (Anfang, Ende, neu) und liest über Wortnummern hinweg.
# Richtungswörter vor dem Verb zusammen («usegange», «zruggzgaa»). Getrennt bleibt, was eine Klammer schliesst («vor ine häre gange», «da häre choo»,
# «uf em Wäg zrugg»), eine Aufzählung («vorwärts oder zrugg gaat») und ein Hauptsatz mit dem Richtungswort am Anfang («Abe fahrt iri Pracht»).
_VERB = (r"gaa|gange|choo|bracht|bringe|gfüert|füere|gschickt|schicke|gworfe|werfe|gstellt|stelle|legge|gleit|zoge|zieh|grännt|gloffe|gfahre|gstosse|drunge|gwiche|grüeft|rüefe|"
         r"gää|näh|gnoo|gholt|hole|überchoo|bstellt|begleitet|gmässe|gläge")
_VERB_ENDE = r"gaat|gönd|chunnt|chömed|bringt|bringed|git|gänd|luegt|flüüsst|flüügt|überchunnt|überchömed|bliibt"   # nur am Ende des Nebensatzes
_RICHTUNG = re.compile(rf"(?<![\w-])(?P<adv>[Uu]fe|[Uu]se|[Aa]be|[Hh]äre|[Zz]rugg)(?P<g>{_G})(?:z(?P<h>{_G}))?(?:(?:{_VERB})\b|(?:{_VERB_ENDE})\b(?={_MARKE}(?:[.,;:!?»›)\n]| [–(]| (?:und|oder|isch)\b|$)))"
                       rf"|(?<![\w-])(?P<adv2>[Uu]se)(?P<g2>{_G})gschosse\b")
_KLAMMER_VOR = {"vor", "hinder", "vo", "vom", "gäge"}
_KLAMMER_NEU = {"zu", "zuen", "zum", "zur", "i", "in", "im", "is", "a", "as", "am", "an", "uf", "us", "bi", "mit", "für", "nöch", "dur"}


def _ohne_marken(s):
    return re.sub(r"\]?\{[\d,-]+\}|\[(?!\[)", "", s)


def _richtung(text):
    for m in _RICHTUNG.finditer(text):
        adv = (m["adv"] or m["adv2"]).lower()
        vor = re.split(r"[.,;:!?«»‹›–(]", _ohne_marken(text[max(0, m.start() - 160):m.start()]))[-1].split()
        if vor and vor[-1] in ("oder", "druf", "da", "deet") or vor[-3:] == ["uf", "em", "Wäg"] or vor[-3:] == ["Uf", "em", "Wäg"]:
            continue
        if adv == "häre" and next((w.lower() in _KLAMMER_VOR for w in reversed(vor) if w.lower() in _KLAMMER_VOR | _KLAMMER_NEU), False):
            continue
        yield m.start(), m.end(), m[0].replace(" ", "")


# «darf» in der Aussage, «dörf» in der Möglichkeitsform: abhängig von Bitten, Fragen, Sagen, Meinen oder Bestimmen («bittet, dass er dörf bliibe»)
_DOERF_NACH = re.compile(r"\b(?:[Öö]b|(?:er|ge|ver)?bitt\w*|bätt\w*|[Ff]rag|g?fröge\w*|säge|säged|seit|gseit|glaub(?:e|ed|t|sch)?|meint|meined|g?schroue|schreit|bestimm\w*|entscheid\w*|feschtghalte|"
                         r"fescht|wider, en|hebed|heb|seig|seiged|wärd)\b")


def _doerf(text):
    for m in re.finditer(r"\b([Dd])örf\b", text):
        vor = re.split(r"[.!?«‹„]", _ohne_marken(text[:m.start()]))[-1]
        if not _DOERF_NACH.search(vor):
            yield m.start(), m.end(), m[1] + "arf"


_ADJEKTIV = "ganz|himmlisch|alt|ander|üsser|inner|prächtig|unrein|ziitlich|tröi|glüehend"
_SATZ_2027 = [
    (re.compile(rf"(?<=[\wäöü»…\]}}] )(\[?)uf(?={_MARKE}(?:[.,;:!?]| \(| –| und\b))"), lambda m: m[1] + "uuf", "uuf (allein stehend betont)"),
    (re.compile(rf"(?<=[\wäöü»…\]}}] )(\[?)us(?={_MARKE}(?:[.,;:!?]| \(| –| und\b|$))"), lambda m: m[1] + "uus", "uus (allein stehend betont)"),
    (re.compile(r"(\b[Vv]om? [^«»]*)\bus(?=»)"), lambda m: m[1] + "uus", "vo sich uus (nachgestellt betont)"),
    (re.compile(rf"\b([Cc]h)an\b(?!{_G}(?:ich|er|es|em|en|e)\b)"), lambda m: m[1] + "a", "cha wohne (Gleit-n nur vor er, es, em, en und ich)"),
    (re.compile(rf"\bDe({_G})da(?={_G}(?:isch|hät|wird|seit|gaat|chunnt)\b)"), lambda m: f"Dä{m[1]}da", "Dä da"),
    (re.compile(rf"\bde({_G})da(?={_G}(?:isch|hät|wird|seit|gaat|chunnt)\b)"), lambda m: f"dä{m[1]}da", "dä da"),
    (re.compile(rf"\b([Dd])({_G})Ältischte\b"), lambda m: f"{m[1]}i{m[2]}Ältischte", "di Ältischte"),
    (re.compile(rf"\b((?:[AaEeIi]m|[Vv]om|[Zz]um|[Bb]im){_G})eint\b"), lambda m: m[1] + "einte", "am einte"),
    (re.compile(rf"\b((?:[MmDdSs]in|[Kk]ein|[Öö]ise|[Öö]ie|[Ii]re){_G})({_ADJEKTIV})(?={_G}[A-ZÄÖÜ])"), lambda m: m[1] + m[2] + "e", "din ganze Liib (männlich nach Besitzwort mit -e)"),
]


# Entscheid Andi Neck 2027-01-01: «in» vor Fürwörtern mit Vokal (in öis, in ihm), vor en, e, es, vor Namen und vor Hauptwörtern ohne Artikel mit Vokal
# (in Israel, in Ewigkeit); «i» vor mir, dir, sich, vor Zahlen mit Mitlaut und vor Begleitern (i irem, i allem, i ere). «in» für «in den» bleibt (in Himmel).
# Die Namen mit Mitlaut, die Begleiter mit «in» und «in däm» sind Anwendung des Entscheids, nicht sein Wortlaut.
_ENDE = r"(?![\w-])"
_IN_NAMEN = ("Christus|Gott|JHWH|Jah|Jesus|Jakob|Juda|Judäa|Galiläa|Galatie|Kilikie|Kusch|Sefarad|Moab|Syrie|Makedonie|Ninive|Zion|Gilead|Basan|Benjamin|Seir|Kanaan|Babylonie|"
             "Samarie|Samaria|Haran|Mesopotamie|Midian|Naftali|Manasse|Sodom|Pamphylie|Phönizie|Lykaonie|Pisidie|Sebulon|Dütschland|Jordanie|Chliiasie")
_IN_ZAHL = "zwei|drü|vier|föif|sächs|sibe|nüün|zäh|zwölf|drizäh|vierzäh|füfzäh|zwänzg|driissg|vierzg|füfzg|sächzg|sibezg|nüünzg|hundert|tuusig"
_IN_BEGLEITER = (r"allem|alli|allere?|allne|all|de|[mds](?:in|im|is|ini|ine|inere)|öisem|öisere|öisi|öise|öises|öiem|öiere|öii|öie|öies|öine|irem|irere|iri|ires|eim|einere|eini|"
                 r"jedem|jedere|jede|jedes|däm|dere|dene")
_IRE_BEGLEITER = rf"ire{_G}(?:(?!wie\b)[a-zäöü]{{2,}}e{_G})?[A-ZÄÖÜ]"   # «i ire Auge», «i ire eigene Auge»; als Fürwort: «wo in ire gwohnt händ»
_IN = [
    (re.compile(rf"(?<![\w-])([Ii])(?={_G}(?:öis|öi|ihm|ihn|ine|em|en|es|e){_ENDE})"), r"\1n", "in öis, in ihm, in es Land"),
    (re.compile(rf"(?<![\w-])([Ii])(?={_G}ire{_ENDE})(?!{_G}{_IRE_BEGLEITER})"), r"\1n", "in ire (in ihr; als Begleiter: i ire Auge)"),
    (re.compile(rf"(?<![\w-])([Ii])(?={_G}[AEIOUÄÖÜ][a-zäöü])"), r"\1n", "in Israel, in Ewigkeit"),
    (re.compile(rf"(?<![\w-])([Ii])(?={_G}(?:{_IN_NAMEN}){_ENDE}(?! \d))"), r"\1n", "in Christus, in Juda"),
    (re.compile(rf"(?<![\w-])([Ii])n(?={_G}(?:mir|dir|sich|{_IN_ZAHL}|{_IN_BEGLEITER}){_ENDE})"), r"\1", "i mir, i drü Täg, i sim Huus"),
    (re.compile(rf"(?<![\w-])([Ii])n(?={_G}{_IRE_BEGLEITER})"), r"\1", "i ire Auge (in ihren Augen)"),
]
_SAEG = re.compile(rf"(?<![\w-])([Ss]äg)e(?={_G}ich\b)")
# «Liib» statt «Körper», auch in den Gesetzestexten; Zusammensetzungen (Körperteil) und «körperlich» bleiben. Lautet «Körper» gleich wie die Einzahl, zeigt das Wort davor die Mehrzahl.
_KOERPER = re.compile(rf"(?P<mz>(?<![\w-])(?:d|di|iri|öisi|öii|mini|dini|sini|alli){_G}(?:[a-zäöü]+e{_G})?)?(?<![\w-])Körper{_ENDE}")


def _sieben(text):
    """Die satzabhängigen unter den sieben Formen, die Andi Neck am 1.1.2027 entschieden hat: (Anfang, Ende, neu, Hinweis)."""
    for rx, neu, hinweis in _IN:
        yield from ((m.start(), m.end(), m.expand(neu), hinweis) for m in rx.finditer(text))
    yield from ((m.start(), m.end(), m[1], "säg ich (aber: ich säge)") for m in _SAEG.finditer(text))
    yield from ((m.end() - 6, m.end(), "Liiber" if m["mz"] else "Liib", "Liib (Körperteil und körperlich bleiben)") for m in _KOERPER.finditer(text))


def _angleichung(text):
    """Alle Fundstellen der satzabhängigen Regeln vom 1.1.2027: (Anfang, Ende, neu, Hinweis)."""
    yield from ((a, e, neu, "Richtungswort vor dem Verb zusammen: usegange, zruggzgaa") for a, e, neu in _richtung(text))
    yield from ((a, e, neu, "darf (Aussage); dörf nur abhängig: bittet, dass er dörf") for a, e, neu in _doerf(text))
    for rx, neu, hinweis in _SATZ_2027:
        yield from ((m.start(), m.end(), neu(m), hinweis) for m in rx.finditer(text))


def angleichung(text):
    for a, e, neu, _ in sorted([*_sieben(text), *_angleichung(text)], reverse=True):
        text = text[:a] + neu + text[e:]
    return text


def kontext(text):
    """Wendet die Regeln an, die den Satz brauchen; für ganze Texte, nicht für einzelne Wörter der Zuordnung."""
    text = angleichung(text)
    text = kei(en_vor_vokal(rueefe(_EIGET.sub(_eiget, text))))
    return _ZU_IHM.sub(lambda m: m.group(0) if betont(text, m) else f"zuen{m.group(1)}em", text)


def ersetze(text):
    """Wendet die eindeutigen Regeln an; Namen und fremdsprachige Titel aus FREMD bleiben, wie sie sind."""
    teile = re.split("(" + "|".join(map(re.escape, FREMD)) + ")", text)
    return "".join(t if i % 2 else _ersetze(t) for i, t in enumerate(teile))


def _ersetze(text):
    """Wendet die eindeutigen Regeln automatisch an (Wortliste ausser NICHT_AUTOMATISCH, Gleit-n). Gross-/Kleinschreibung
    am Wortanfang bleibt erhalten. Nur auf Mundart-Text anwenden."""
    def wort(m):
        w = m.group(0)
        k = w.lower()
        if k not in WORTLISTE or k in NICHT_AUTOMATISCH or WORTLISTE[k][1] == "2 Präteritum":
            return w
        neu = WORTLISTE[k][0]
        if "…" in neu or "/" in neu:
            return w
        return neu[:1].upper() + neu[1:] if w[:1].isupper() else neu
    text = _WORT.sub(wort, text)
    text = _GLEIT.sub(lambda m: m.group(1) + "n " + m.group(2), text)
    text = _GLEIT_ZUVIEL.sub(lambda m: m.group(1) + " " + m.group(2), text)
    for rx, neu, _, _ in ABGLEICH:
        text = rx.sub(neu, text)
    return text

_WORT = re.compile(r"[A-Za-zÄÖÜäöüÀ-ÿ]+")


# Werktitel, wörtliche fremdsprachige Zitate (Regel Runde 4) und biblische Namen, die wie ein Mundartwort aussehen: vor der Prüfung entfernt
FREMD = ["Matthew's Gospel", "Luke's Gospel", "Abba Isn't Daddy", "Das Evangelium des Johannes", "La date de la Cène",
         "Im Anfang war die Tat", "Giv'at ha-Mivtar", "Jaare-Oregim", "vo Jaar", "«Jaar»", "Nevi'im", "ta'am", "Die Mitte der Zeit", "La Légende des siècles", "Luke's", "ra'a"]


def pruefe(text):
    """Funde in einem Mundart-Text: Liste (gefunden, Regel, Vorschlag)."""
    funde = []
    for f in FREMD:
        text = (text or "").replace(f, " ")
    for w in _WORT.findall(text or ""):
        if len(w) > 1 and w.isupper():
            continue  # Datensatz-IDs wie FIND-LUK-0008
        k = w.lower()
        if k in WORTLISTE:
            neu, regel = WORTLISTE[k]
            if k == "find" and not w[0].isupper():
                continue  # «ich find» (finden) ist richtig; nur das Nomen «Find» → «Fiind»
            if regel == "2 Präteritum" and w[0].isupper():
                continue  # «Sprach», «War» als Nomen; Präteritum am Satzanfang fängt die getrennte Prüfung
            funde.append((w, regel, neu))
    for rx, was, regel, neu in MUSTER:
        for m in rx.finditer(text or ""):
            funde.append((m.group(0), regel, neu))
    for rx, _, regel, neu in ABGLEICH:
        for m in rx.finditer(text or ""):
            funde.append((m.group(0), regel, neu))
    for m in _EIGET.finditer(text or ""):
        funde.append((m.group(0), "Entscheid 2026-12-31", "eigeni, eigene, eiges"))
    for m in _E_VOKAL.finditer(text or ""):
        funde.append((text[m.start(3):m.end() + 14].strip(), "Entscheid 2026-12-31 (en vor Vokal)", "en …"))
    for a, e, w, neu in _kei(text or ""):
        funde.append((text[a:e + 20].strip(), "Entscheid 2026-12-31 (kein, kei, keis)", neu + " …"))
    for a, e, w, neu in _rueefe(text or ""):
        funde.append((text[a:e + 20].strip(), "Entscheid 2026-12-31 (rüefe)", neu + " … (rüefe mit Wenfall)"))
    for regel, suche in (("Entscheid 2027-01-01", _sieben), ("Angleichung 2027-01-01", _angleichung)):
        funde += ((text[a:e], regel, f"{neu} ({hinweis})") for a, e, neu, hinweis in suche(text or ""))
    for m in _ZU_IHM.finditer(text or ""):
        if text[:m.start()].strip() and not betont(text, m):   # «zu ihm» allein (Zitat eines Wortes) kann betont sein
            funde.append((m.group(0), "Entscheid 2026-12-31", "zuen em (betont: zu ihm)"))
    return funde


# Formen und Wendungen für die Neufassung (Entscheid Andi Neck 2027-01-01, dritte Runde; docs/ZUERITUEUETSCH.md). Sie gelten nur in Kapiteln mit
# `neu_gefasst`; die übrigen Bücher bekommen sie mit ihrer Neufassung. Hier steht nur, was ohne Zusammenhang eindeutig ist.
_HAA = r"(?:hät|händ|han|häsch|heb|hebed|hett|hetted|hettsch)"
NEUFASSUNG = [(re.compile(rx), neu) for rx, neu in (
    (r"\b(?:[Ww]ie|[Cc]ha|[Ww]o|[Zz]ue) e\b", "wien e, chan e, won e (vor dem Artikel e wie vor en)"),
    (r"\b[Ww]ämm(?:er|ir)\b", "wänd mer"),
    (r"\bStrau\b", "Stroh"),
    (r"\bTänn\b", "Dröschplatz"),
    (rf"\b{_HAA}\b(?:(?!\b(?:und|oder|aber)\b)[^.,;:!?«»–])*\b(?:dankt|dient|gsalbt)\b|\b(?:dankt|dient|gsalbt) (?:{_HAA}|worde)\b", "Mittelwort danket, dienet, gsalbet"),
    (r"\bvilne\b", "vile"),
    (r"\b(?:[Dd]e|[Ee]n|[Kk]ein) Züüg\b", "Züüge (der Zeuge)"),
    (r"\b[Dd]änn JHWH hät gredt\b", "dänn JHWH hät s gseit (vor einer Rede: hät gseit)"),
    (r"\bSchau vo[m ]", "Was de … gseh hät"),
    (r"\b[Nn]öch isch de Tag vo JHWH\b", "de Tag vo JHWH isch nöch"),
    (r"\b[Cc]hrummi und verdrähti\b", "verchehrti und verdrähti"),
    (r"\b(?:Sacktuech|Sacktüech\w*)\b", "Truurgwand"),
    (r"\b(?:Räuber\w*|Mund|Härkunft|Freiglaasseni|Lesarte?|Lesetext|Chranket|Büüti|mängmal|ungehorsam|zwüsched|ufs|ufem)\b",
     "Röiber, Muul, Herkunft, Freiglasseni, Läsart, Läsetext, Chrankheit, Büüt, mängisch, unghorsam, zwüsche, uf s, uf em"),
    (r"\b[Cc]hümmer(?:e|ed|t|sch|et)\b", "kümmere"),
    (r"\b[Ee]rkänn(?!tnis)\w*", "erchänn…"),
    (r"\b(?:[Zz]wei Mal|\w*gspürt|griiffe|abgmüeht|[Bb]ringe ich|bis in Tod|vo de Stern)\b", "zweimal, gspüürt, griife, abgmüet, bring ich, bis zum Tod, vo de Sterne"),
    (r"\bdas, was\b", "das, wo"),
    (r"\b[Ss]iit (?=(?:em|de|ere|eme|mine|sine|sinere|minere|alter|Jahr|Aafang|hüt|wänn)\b)", "sit"),
    (r"\b[Ii]mmer (?:no|nöd) nöd\b", "immer nonig"),
    (r"\b(?:[Aa]n (?:öis|öi|ihm|ire|ine)|[Ii]n (?:eis|eim|einere|alti|alte|anderi|andere))\b", "a öis, a ihm, i eis, i alti, i andere"),
    (r"\bs (?:\w+ )?go jäte\b", "go jäte ohne Objekt, oder: s go usriisse"),
    (r"\b(?:Schwiiger\w*|[Gg]rüezed|Gägend\w*|Some|Gspängscht\w*|useziehe|[Dd]änaa)\b", "Schwieger…, grüessed, Gäged, Same, Gspänscht, usezieh, dernach"),
    (r"\b(?:[Dd]|[Mm]ini|[Dd]ini|[Ss]ini|[Ii]ri|[Öö]isi|[Öö]ii|[Aa]lli|[Aa]llne|[Mm]ine|[Dd]ine|[Ss]ine|[Vv]ili|[Vv]ile|[Bb]eidi|[Bb]eide|[Zz]wee|[Dd]rü|(?:vo|bi|mit|zu|us) de) Fründ\b", "Mehrzahl: Fründe"),
)]
_SCHULD = r"[Ss]ünd|Schuld|[Ll]äschter|falsch"   # «vergää» mit einem dieser Wörter im Satz ist richtig
# Zum Ansehen, nicht eindeutig: «mir» kann «wir» oder «mir» heissen, `büüge` auch «biegen», `umesuscht` auch «vergeblich», «öise Fründ» Einzahl oder Mehrzahl. Nur über `--neufassung`.
NEUFASSUNG_ANSEHEN = [(re.compile(rx), neu) for rx, neu in (
    (r"\b(?:\w+ed|händ|sind|wänd|chönd|gönd|stönd|tüend|gänd|nänd|lönd|müend|gsehnd|[Dd]amit|[Dd]ass|[Ww]änn|[Ww]il|[Öö]b|[Bb]is|[Bb]evor|[Ww]ie|[Ww]o|[Ww]as) mir\b", "unbetontes «wir»: mer"),
    (r"\b(?:ver)?[Bb]üüg\w*", "für «beugen»: böige"),
    (r"\b[Uu]mesuscht\b", "wenn «gratis» gemeint ist: gschänkt"),
    (r"(?:^|(?<=[.!?:;»«‹] )|(?<=[«‹]))Dänn\b(?! (?:JHWH hät s gseit|de Tag vo JHWH isch nöch))", "begründendes «Dänn» am Satzanfang: weglassen oder nämli («dann» bleibt)"),
    (r"\b(?:[Ii]ch|[Dd]u|[Ee]r|[Ss]i|[Mm]ir|[Ii]r|[Dd]ie|[Dd]ä) aber\b", "Aber am Satzanfang («Aber ir …»)"),
    (r"\b(?:dritt|viert|sächst|sibt|nüünt|zäht|elft)[ei]? (?:Stund|Nachtwach)\b", "Tageszeit nach heutiger Uhr: öppe am nüüni, am Mittag, am drü; vierti Nachtwach: gäge Morge"),
    (r"\b(?:Stadie|Metrete|Klafter|Elle|Spanne)\b", "umrechnen (Elle = ½ Meter), Ausnahmen bei Nr. 24"),
    (r"\bFüli\b", "die Menge: Fülli; Füli nur für das junge Pferd"),
    (r"\b(?:Asse?|Quadrans|Lept(?:a|on))\b", "e chliini Münze ([[MRK.12.42]]: Quadrans bleibt)"),
    (rf"(?:^|(?<=[.!?:«‹]))(?:(?!{_SCHULD})[^.!?:])*?\b[Vv]erg(?:ää|änd|it|ib)\b(?![^.!?:]*(?:{_SCHULD}))", "vergää nur für Schuld und Sünden; «gewähren, zuteilen»: bestimme, gää (Nr. 30)"),
    (r"\bs Wort (?:[\wäöü]+ ){0,4}?(?:gseit|gredt|säg\w*|seit|redt?|rede)\b", "λαλεῖν τὸν λόγον: s Wort wiitergää (Nr. 31)"),
    (r"\b[Bb]ätt\w* und (?:[\wäöü]+ ){0,2}?bitt\w*|\b[Bb]itt\w* und (?:[\wäöü]+ ){0,2}?bätt\w*", "für eine Sache: im Gebät bitte um … (Nr. 32)"),
    (r"\bwo dur (?:ihn|si|dich|mich|öi|öis|das|dä|die)\b", "zuerst, wer oder was betroffen ist: wo … dur ihn … (Nr. 33)"),
    (r"(?<!\b[MmDdSs]in )(?<!\b[DdMmSs]im )(?<!\b[Ee]n )(?<!\b[Dd]e )(?<!\b[Vv]om )(?<!\b[Zz]um )(?<!\bme )(?<!\beim )\bFründ\b", "in der Mehrzahl: Fründe («öise Fründ» kann Einzahl sein)"),
)]


_ZITAT = re.compile(r"«([^«»]+)»")


def neu_gefasst(root=None):
    """({(Buch, Kapitel)}, {Buch, dessen Kapitel alle neu gefasst sind}) nach scripts/authoring/texte_daten/."""
    da, offen = set(), set()
    for f in glob.glob(os.path.join(root or ROOT, "scripts/authoring/texte_daten/*/[0-9][0-9][0-9].gsw.json")):
        buch, kap = os.path.basename(os.path.dirname(f)), int(os.path.basename(f)[:3])
        with open(f, encoding="utf-8") as h:
            (da if json.load(h).get("neu_gefasst") else offen).add((buch, kap))
    return da, {b for b, _ in da} - {b for b, _ in offen}


def neufassung(texte, da, ganz, regeln=NEUFASSUNG):
    """(Stelle, gefunden, Vorschlag, Umgebung) für alle Texte (wie korpus()) aus neu gefassten Kapiteln.

    Bibeltext zählt nach dem Kapitel, Erklärtext erst, wenn das ganze Buch neu gefasst ist. Ein wörtliches Zitat «…» aus einem Kapitel, das noch nicht
    neu gefasst ist, behält dessen Form, bis auch dieses Kapitel an die Reihe kommt."""
    texte, frueher = list(texte), None
    for buch, art, wo, text in texte:
        if not ((buch, int(wo.split(".")[1])) in da if art == "Bibeltext" else buch in ganz):
            continue
        for rx, neu in regeln:
            for m in rx.finditer(text or ""):
                zitat = next((z.group(1) for z in _ZITAT.finditer(text) if z.start() < m.start() and m.end() < z.end()), None) if art != "Bibeltext" else None
                if zitat:
                    if frueher is None:
                        frueher = [t for b, a, w, t in texte if a == "Bibeltext" and (b, int(w.split(".")[1])) not in da]
                    if any(zitat.strip(" .,;:!?…") in t for t in frueher):
                        continue
                yield wo, m.group(0), neu, text[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")


_OHNE = {"id", "type", "status", "tags", "reference", "language", "subject", "subjects", "revision_log", "knowledge",
         "authorship_de", "check", "localizes", "target", "field", "fields_source"}


def _strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in _OHNE:
                yield from _strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from _strings(v)


_BUECHER = set("GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK "
                "DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL "
                "1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV".split())


def _buch(name):
    for teil in re.split(r"[-_.]", name):
        if teil in _BUECHER:
            return teil
    return "übrige"


def korpus():
    """(Buch, Art, Stelle, Text) für alle Züritüütsch-Texte."""
    for f in sorted(glob.glob(os.path.join(ROOT, "data/translations/*GSW*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        for ref, t in d.get("text_by_reference", {}).items():
            yield ref.split(".")[0], "Bibeltext", ref, t
    for f in sorted(glob.glob(os.path.join(ROOT, "data/localizations/gsw-u-sd-chzh/*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        name = os.path.basename(f)[:-5]
        for t in _strings(d.get("fields", d)):
            yield _buch(name), "Lokalisierung", name, t


def main(argv):
    if len(argv) > 1 and argv[1] == "--text":
        for f in pruefe(" ".join(argv[2:])):
            print(*f, sep="\t")
        return
    if len(argv) > 1 and argv[1] == "--neufassung":
        texte, (da, ganz) = [x for x in korpus()], neu_gefasst()
        for was, regeln in (("FEHLER", NEUFASSUNG), ("ansehen", NEUFASSUNG_ANSEHEN)):
            for wo, gef, neu, umgebung in neufassung(texte, da, ganz, regeln):
                if not argv[2:] or _buch(wo) in argv[2:]:
                    print(f"{was}\t{wo}\t{gef}\t…{umgebung}…\t{neu}")
        return
    nur = argv[1] if len(argv) > 1 else None
    tab = defaultdict(Counter)
    for buch, art, wo, text in korpus():
        if nur and buch != nur:
            continue
        for gef, regel, neu in pruefe(text):
            tab[(buch, art)][regel] += 1
            if nur:
                print(f"{wo}\t{gef} -> {neu}\t[{regel}]")
    if not nur:
        regeln = sorted({r for c in tab.values() for r in c})
        print("Buch Art".ljust(24) + " ".join(r[:12].rjust(12) for r in regeln))
        for (buch, art), c in sorted(tab.items()):
            print(f"{buch} {art}".ljust(24) + " ".join(str(c[r]).rjust(12) for r in regeln))
        print("Summe".ljust(24) + " ".join(str(sum(c[r] for c in tab.values())).rjust(12) for r in regeln))


if __name__ == "__main__":
    main(sys.argv)
