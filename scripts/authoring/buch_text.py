#!/usr/bin/env python3
"""Autorenwerkzeug für alle neu übersetzten Bücher: Abschnitte, Übersetzungen (Hochdeutsch, Züritüütsch), Entscheide,
Lesarten und Wortzuordnung aus Datendateien. Ersetzt die eigenen Werkzeuge je Buch (docs/UEBERSETZEN.md).

    python3 scripts/authoring/buch_text.py ACT --pruefen        # nur prüfen, nichts schreiben (alle vorhandenen Kapitel)
    python3 scripts/authoring/buch_text.py ACT 1 2 --pruefen    # nur Kapitel 1 und 2
    python3 scripts/authoring/buch_text.py ACT 1 2              # prüfen und schreiben
    python3 scripts/authoring/buch_text.py PHP 2 --lesetext gsw # nur den Lesetext einer Sprache zeigen, mit Titeln und Verszahlen
    python3 scripts/authoring/buch_text.py ACT --begriffe       # wo die Begriffe aus buch.json anders wiedergegeben sind (in data/; mit
                                                                # --ohne-mundart nur Hochdeutsch, für «Mundart neu fassen»)

Eingabe: scripts/authoring/texte_daten/<BUCH>/, je Kapitel und Sprache eine Datei, damit mehrere gleichzeitig arbeiten können:

buch.json       {"datum": "2026-12-28", "grundsaetze_de": ["…"], "grundsaetze_gsw": ["…"],
                 "begriffe": [{"wort": "ἐκκλησία", "de": "Gemeinde", "gsw": "Gmeind", "regel_de": "…"}]}
                Grundentscheide des Buchs; die Grundsätze stehen als Hinweis bei jedem Kapitel.
001.json        {"titel_de": "…", "titel_gsw": "…", "art": "section", "gliederung_de": "… (optional)",
                 "abschnitte": [{"von": 1, "bis": 5, "art": "narrative", "titel_de": "…", "titel_gsw": "…"}]}
                art: narrative (Erzählung), narrative_with_saying (Erzählung mit Ausspruch), dialogue (Gespräch), discourse (Rede), argumentative_discourse
                (Beweisführung), parable (Gleichnis), prayer (Gebet), genealogy (Stammbaum), greeting (Gruss), household_code (Haustafel), section (sonst)
  gruppen       nur Mt 6, Mk 3: veröffentlichte Abschnitte, die mehrere Abschnitte umfassen: [{"von": 5, "bis": 15, "art": "section", "titel_de": "…", "titel_gsw": "…",
                "zusammenfassung_de": "…", "zusammenfassung_gsw": "…"}]; die Zusammenfassung steht hier, weil Gruppen keine Kernanalyse haben;
                «ohne_ganzes»: true, wenn es für das ganze Kapitel keine eigene Einheit gibt (Mk 3)
  datensaetze   nur Mt 6, Mk 3, Lk 11: Diese Kapitel sind in mehreren Datensätzen veröffentlicht; die Aufteilung hält ihre IDs fest.
                {"de": [{"von": 5, "bis": 15, "zuordnungen": [{"id": "ALIGN-…", "von": 9, "bis": 13}], "felder": {"tags": ["…"]}}], "gsw": [ … ]}
                Ohne «zuordnungen» gilt eine für den ganzen Teil; «felder» sind Angaben, die vom Üblichen abweichen. Übersetzt wird trotzdem das
                ganze Kapitel in einer Datei. Verse ohne Wortzuordnung gibt es nur in unverändert überführten Texten
001.de.json     {"verse": {"1": "Auszeichnung"}, "entscheide": [ … ], "strittig_ohne_wirkung": ["HOTTP-GEN:00015"],
001.gsw.json     "lesarten": [ … ], "hinweise": ["…"], "quellen": ["SRC-…"], "gegengelesen": {"inhalt": "2026-12-28", "sprache": "2026-12-28", "aenderungen": ["V. 4: … → …, weil …"]}}
  verse         Auszeichnung je Vers wie in scripts/authoring/_lib.py: «Wort{3} [mehrere Wörter]{4,5} ~6(Hinweis)»; die Zahlen
                sind die Nummern im Arbeitsblatt (scripts/arbeitsblatt.py). Das hebräische Objektzeichen אֵת und das einleitende
                לֵאמֹר dürfen fehlen, sie werden mit festem Hinweis ergänzt.
  entscheide    {"v": 1, "target": "Wortlaut im Vers", "kind": "literal|adapted|interpretive|traditional", "grc"|"heb": "…",
                 "more_literal": "…", "other_options": ["…"], "note": "Begründung", "disputed": ["HOTTP-…"]}
                grc bzw. heb: nur Wörter des Verses in seiner Schreibung, ohne «…»; was dazwischen steht, weglassen.
                Mit disputed (strittige Stelle, Altes Testament) sind other_options Pflicht, und note nennt die Bewertung des UBS-Berichts und die
                wichtigsten Zeugen. Beispiel: {"v": 8, "target": "…", "kind": "literal", "heb": "אֶל־הֶבֶל", "other_options": ["Lass uns aufs Feld gehen"],
                "note": "Der hebräische Text sagt nicht, was Kain sagte. UBS-Bericht: B für den hebräischen Text. Septuaginta und Vulgata ergänzen …", "disputed": ["HOTTP-GEN:00015"]}
  lesarten      {"v": 1, "reading": "VAR-…:R2", "from_text": "…", "to_text": "…", "effect": "…", "note": "…",
                 "readings": {"R1": [{"grc": "…", "text": "…"}], "R2": [ … ]}, "origin": ["…"]}
  gegengelesen  trägt nur die prüfende Instanz ein: Tag je Durchgang und was sie geändert hat
  quellen       zusätzlich beigezogene Quellen (IDs aus data/sources/); Grundtext, Grammatik, Apparat bzw. UBS-Bericht setzt das Werkzeug
  neu_gefasst   nur Mundart: Tag, an dem ein schon veröffentlichtes Kapitel nach «Lesefluss zuerst» neu übersetzt wurde (docs/UEBERSETZEN.md, «Mundart
                neu fassen»); beim Schreiben BIBLE_PROCESS und BIBLE_REVISION_REASON setzen; hat das Hochdeutsche einen
                eigenen Grund, dazu BIBLE_REVISION_REASON_DE
  hinweise_je_teil  Hinweise, die nur in einem Datensatz des Kapitels stehen: {"5": ["…"]}, Schlüssel ist sein erster Vers
  wortnotizen   Notiz zu einem wiedergegebenen Wort: {"v": 11, "woerter": [4, 5], "note": "…"}; «woerter» wie in der Auszeichnung. «source» nur, wenn
                der Urtext im veröffentlichten Datensatz anders geschrieben ist («οἱ … καταβάντες»)
  ueberfuehrt   Tag, an dem ueberfuehren.py den Text unverändert aus dem Bestand übernommen hat; «gegengelesen» fehlt dann zu Recht;
                Entscheide ohne note bleiben, wie sie veröffentlicht sind (nichts nachträglich begründen)

Geprüft wird alles auf einmal, die Fehler kommen gesammelt: jedes Wort des Grundtexts genau einmal zugeordnet, Abschnitte
lückenlos, Entscheide und Lesarten wörtlich im Vers, strittige Stellen beurteilt, Bestand der Verse (docs/VERSBESTAND.md),
Schweizer Schreibung, Anführungszeichen, Mundart nach docs/ZUERITUEUETSCH.md. Geschrieben wird nur, wenn nichts mehr offen ist.
Regelstand und Quellen kommen von selbst zur Fassung (docs/VERSIONIERUNG.md).
"""
import collections
import functools
import json
import os
import pathlib
import re
import subprocess
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _lib import D, ROOT, alignment_entries, load_summary_overrides, load_tokens, localize, parse, write  # noqa: E402
import aufgenommen  # noqa: E402
import lukas_einheitlich  # noqa: E402
import nt_books  # noqa: E402
import ot_books  # noqa: E402
import versbestand  # noqa: E402
from validate import heb_cons, strip_marks  # noqa: E402

SRC = pathlib.Path(os.environ.get("BIBLE_TEXT_SRC") or ROOT / "scripts/authoring/texte_daten")
LANG = {"de": ("de-CH", "DE"), "gsw": ("gsw-u-sd-chzh", "GSW-ZH")}
KIND = {"literal", "adapted", "interpretive", "traditional"}
ENTSCHEID = {"v", "target", "kind", "grc", "heb", "more_literal", "other_options", "note", "disputed"}
LESART = {"v", "reading", "from_text", "to_text", "effect", "note", "readings", "origin"}   # dazu möglich: related_variants
DATEI = {"verse", "entscheide", "strittig_ohne_wirkung", "lesarten", "hinweise", "quellen", "gegengelesen", "neu_gefasst", "ueberfuehrt", "hinweise_je_teil", "wortnotizen"}
# Angaben zur Arbeitsweise gehören zu der Fassung, bei der sie entstanden sind: Ändert sich nur ihre Vorlage in diesem Werkzeug, entsteht keine neue Fassung
VORLAGE = {"method_de", "orthography_de", "register_de", "review_de", "authorship_de", "summary_authorship_de", "core_basis", "decisions_note_de", "alternatives_note_de",
           "alternatives_origin_note", "coverage_de", "target_convention_de", "knowledge", "version", "revision_log"}
REGISTER = {"wortlaut": "Nah am Wortlaut des Urtexts, aber so, wie man es heute in Zürich erzählt: Mundart-Satzbau, Perfekt statt Präteritum, «wo» als Relativpartikel, kein Genitiv, Zukunft meist im Präsens, Aktiv statt Passiv ausser beim göttlichen Passiv. Abweichungen vom Wörtlichen stehen in decisions.",
            "lesefluss": "Lesefluss zuerst (docs/ZUERITUEUETSCH.md, Abschnitt 4): so, wie man es heute in Zürich jemandem mündlich sagt, danach gegen den Urtext geprüft. Satzbau, Reihenfolge und Bindewörter sind frei, Hauptwörter werden oft zu Verben, lange Sätze sind geteilt. Fest bleiben Bedeutung, Handelnde, Zeitstufe, Satzart, Gedankengang, Leitwörter und verständliche Bilder. Der Wortlaut steht im Hochdeutschen und in der Wortzuordnung, grössere Abweichungen in decisions."}
ARTEN = {"narrative", "narrative_with_saying", "dialogue", "discourse", "argumentative_discourse", "parable", "prayer", "genealogy", "greeting", "household_code", "section"}
SEG = "Gliederungsvorschlag; die Abgrenzung der Abschnitte ist eine redaktionelle Entscheidung."
OBJ = {"de": "Objektzeichen אֵת, im Deutschen nicht wiedergegeben", "gsw": "Objektzeiche אֵת, nöd übersetzbar"}
LEMOR = {"de": "לֵאמֹר «um zu sagen» leitet die Rede ein; im Deutschen durch den Doppelpunkt wiedergegeben",
         "gsw": "לֵאמֹר «zum säge» leitet d Red ii; im Tüütsche dur de Doppelpunkt usdruckt"}
GELESEN = {"de": "Gegengelesen von einer weiteren Instanz, die die Übersetzung nicht geschrieben hat: Inhalt gegen den Urtext am {}, Sprache am {}. Keine fachliche Prüfung.",
           "gsw": "Gägegläse vo ere wiitere Instanz, wo d Übersetzig nöd gschribe hät: Inhalt gäge de Urtext am {}, Sprach am {}. Kei fachlichi und kei muettersprachlichi Prüefig."}
datum_de = lambda d: ".".join(str(int(x)) for x in reversed(d.split("-")))
lies = lambda p: json.loads(p.read_text(encoding="utf-8"))


@functools.lru_cache(maxsize=None)
def buch(code):
    """-> Angaben zum Buch: Testament, Tag, Dateianfang der Wörter, Verse je Kapitel."""
    b = next((x for x in lies(D / "navigation/NAV-PROT66-KJV.json")["books"] if x["code"] == code), None)
    if not b:
        raise SystemExit(f"Buch {code} unbekannt")
    at = code in ot_books.TAGS
    return {"at": at, "tag": (ot_books.TAGS if at else nt_books.TAGS)[code], "vor": "WLC" if at else "SBLGNT",
            "ausgabe": "ED-WLC" if at else "ED-SBLGNT", "name": b.get("de") or b.get("name") or code, "verse": b["verses_per_chapter"]}


@functools.lru_cache(maxsize=None)
def strittig(code):
    """{Kennung: [Verse]} aus dem textkritischen Bericht der UBS."""
    p = D / f"textual-decisions/HOTTP-{code}.json"
    return {f"HOTTP-{code}:{k}": e.get("nav") or e["refs"] for k, e in lies(p)["entries"].items()} if p.exists() else {}


@functools.lru_cache(maxsize=None)
def lesarten(code):
    return {v["id"]: v for v in map(lies, (D / "variants" / f"sblgntapp-{code.lower()}").glob("*.json"))}


def datensaetze(code, kap, k, lang):
    """Veröffentlichte Datensätze eines Kapitels: fast immer einer, in Mt 6, Mk 3 und Lk 11 mehrere (<KKK>.json, datensaetze)."""
    out = []
    for t in (k.get("datensaetze") or {}).get(lang) or [{"von": 1, "bis": buch(code)["verse"][kap - 1]}]:
        ort = f"{code}-{kap:03d}-{t['von']:03d}-{t['bis']:03d}-{LANG[lang][1]}"
        out.append({"felder": {}, "zuordnungen": [{"id": f"ALIGN-{ort}-001", "von": t["von"], "bis": t["bis"]}], **t, "id": f"TRANS-{ort}-WORKING"})
    return out


def unveraendert(d):
    """Unverändert aus dem Bestand überführt: Was dort fehlt (Begründung, Wortzuordnung), wird nicht verlangt und nicht erfunden."""
    return bool(d.get("ueberfuehrt")) and not d.get("neu_gefasst")


def ohne_zuordnung(code, kap, k, lang, d, fehler):
    """Prüft die Aufteilung in Datensätze. -> {Verse, die in keiner Wortzuordnung stehen}"""
    wo, weiter, offen = f"{code} {kap} {lang} datensaetze", 1, set()
    for t in datensaetze(code, kap, k, lang):
        if t["von"] != weiter or t["bis"] < t["von"]:
            fehler.append(f"{wo}: Teil {t['von']}–{t['bis']} schliesst nicht an Vers {weiter - 1} an")
        weiter, da = t["bis"] + 1, [v for z in t["zuordnungen"] for v in range(z["von"], z["bis"] + 1)]
        if len(da) != len(set(da)) or not set(da) <= set(range(t["von"], t["bis"] + 1)):
            fehler.append(f"{wo}: Zuordnungen überschneiden sich oder reichen über den Teil {t['von']}–{t['bis']} hinaus")
        offen |= set(range(t["von"], t["bis"] + 1)) - set(da)
    if weiter != buch(code)["verse"][kap - 1] + 1:
        fehler.append(f"{wo}: Teile enden bei Vers {weiter - 1}, das Kapitel hat {buch(code)['verse'][kap - 1]}")
    if offen and not unveraendert(d):
        fehler.append(f"{wo}: Verse ohne Wortzuordnung ({', '.join(map(str, sorted(offen)))}); in {kap:03d}.json unter «zuordnungen» ergänzen")
    return offen


def urtext(code, kap):
    """-> (ID der Wortliste, {Vers: {Nummer: Wort}}, {Vers: {Nummer: fester Hinweis je Sprache}})"""
    B = buch(code)
    tid, toks = load_tokens(D / "tokens" / f"{B['vor']}-{code}-{kap:03d}.json")
    for t, _ in [] if B["at"] else aufgenommen.woerter(code, kap):   # Verse, die der SBLGNT nicht hat (docs/VERSBESTAND.md)
        for k in t["tokens"]:
            toks.setdefault(k["reference"], {})[int(k["id"].rsplit("-", 1)[1])] = k
    frei = {}
    if B["at"]:
        A = lies(D / "annotations" / f"MACULA-WLC-{code}-{kap:03d}.json")["entries"]
        for r, w in toks.items():
            folge = sorted(w.items(), key=lambda x: x[1]["position"])
            for i, (n, t) in enumerate(folge):
                a = A.get(t["id"], {})
                if a.get("morph") == "To":
                    frei.setdefault(r, {})[n] = OBJ
                if i and a.get("lemma", "").startswith("אָמַר") and a.get("type", "").startswith("infinitive") \
                        and folge[i - 1][1].get("word_no") == t.get("word_no"):
                    frei.setdefault(r, {}).update({n: LEMOR, folge[i - 1][0]: LEMOR})
    return tid, toks, frei


def verse_zuordnen(code, kap, lang, d, fehler, ohne=()):
    B, (tid, toks, frei) = buch(code), urtext(code, kap)
    texte, zuordnung = {}, []
    auf = {r for r, f in versbestand.bestand(code).items() if f == "aufgenommen"}
    soll = {r.split(".")[2] for r in toks} | {r.split(".")[2] for r in auf if r.split(".")[1] == str(kap)}
    for v in sorted(soll ^ set(d["verse"]), key=int):
        fehler.append(f"{code}.{kap}.{v}: {'Vers fehlt' if v in soll else 'Vers steht nicht im Grundtext (docs/VERSBESTAND.md)'}")
    for v in sorted(soll & set(d["verse"]), key=int):
        r, m = f"{code}.{kap}.{v}", d["verse"][v]
        if r not in toks:
            fehler.append(f"{r}: aufgenommener Vers ohne Wörter des Urtexts; zuerst anlegen: python3 scripts/aufgenommen.py {code}")
            continue
        if int(v) in ohne and unveraendert(d):   # im Bestand ohne Wortzuordnung: nur der Text
            texte[r] = m
            continue
        try:
            _, links, skips = parse(m)
            da = {p for pos, _, _ in links for p in pos} | set(skips)
            m += "".join(f" ~{n}({h[lang]})" for n, h in sorted(frei.get(r, {}).items()) if n not in da)
            t, a = alignment_entries(r, m, {n: x["word"] for n, x in toks[r].items()}, lambda n, r=r: toks[r][n]["id"])
        except SystemExit as e:
            fehler.append(str(e))
            continue
        except ValueError as e:
            fehler.append(f"{r}: Auszeichnung nicht lesbar ({e})")
            continue
        if re.search(r"[{}\[\]~]", t):
            fehler.append(f"{r}: Auszeichnung nicht aufgelöst: {t[:80]}")
        if "ß" in t:
            fehler.append(f"{r}: «ß» (Schweizer Schreibung verlangt ss)")
        texte[r], zuordnung = t, zuordnung + a
    for i, w in enumerate(d.get("wortnotizen", [])):
        nr = lambda e: [int(x.rsplit("-", 1)[1]) for x in e["source_tokens"]]
        ziel = [e for e in zuordnung if set(w) <= {"v", "woerter", "note", "source"} and e["reference"] == f"{code}.{kap}.{w.get('v')}" and nr(e) == w.get("woerter")]
        if not ziel or ziel[0]["target"] is None or not w.get("note"):
            fehler.append(f"{code}.{kap}.{w.get('v')} {lang} wortnotizen[{i}]: v, woerter und note nötig; die Wörter müssen zusammen eine Zuordnung sein (nicht ~n)")
            continue
        ziel[0].update({k: w[k] for k in ("source", "note") if k in w})
    auf_, zu = ("".join(texte.values()).count(x) for x in "«»")
    if auf_ != zu:
        print(f"HINWEIS {code} {kap} {lang}: {auf_} «, {zu} » – Rede über die Kapitelgrenze oder Zeichen vergessen?")
    return tid, texte, zuordnung


def nicht_im_vers(e, w):
    """Wörter aus grc bzw. heb, die der Vers nicht hat; gleicher Vergleich wie im Validator."""
    ganz = collections.defaultdict(str)
    for _, t in sorted(w.items()):
        ganz[t.get("word_no")] += heb_cons(t["word"])
    heb = {heb_cons(t["word"]) for t in w.values()} | set(ganz.values())
    return [x for x in (e.get("grc") or "").split() if strip_marks(x) not in {strip_marks(t["word"]) for t in w.values()}] \
        + [x for x in re.split(r"[\s־]+", e.get("heb") or "") if x and heb_cons(x) not in heb]   # Maqqef («אֶל־הֶבֶל») verbindet Wörter


def entscheide(code, kap, lang, d, texte, fehler):
    B, out, wo = buch(code), [], lambda i, r: f"{r} {lang} entscheide[{i}]"
    toks = urtext(code, kap)[1]
    for i, e in enumerate(d.get("entscheide", [])):
        r = f"{code}.{kap}.{e.get('v')}"
        if set(e) - ENTSCHEID or e.get("kind") not in KIND or not e.get("target") or not (e.get("note") or unveraendert(d)):
            fehler.append(f"{wo(i, r)}: v, target, kind {sorted(KIND)} und note nötig; unbekannt: {sorted(set(e) - ENTSCHEID)}")
            continue
        if e["target"] not in texte.get(r, ""):
            fehler.append(f"{wo(i, r)}: «{e['target']}» steht nicht im Vers")
        fremd = nicht_im_vers(e, toks.get(r, {}))
        if fremd:
            fehler.append(f"{wo(i, r)}: {' '.join(fremd)} steht so nicht im Urtext des Verses (grc bzw. heb: nur Wörter des Verses in seiner Schreibung, ohne «…»)")
        if e.get("disputed") and not e.get("other_options"):
            fehler.append(f"{wo(i, r)}: strittige Stelle ohne andere Möglichkeit (other_options)")
        for x in e.get("disputed", []):
            if r not in strittig(code).get(x, []):
                fehler.append(f"{wo(i, r)}: {x} gehört nicht zu diesem Vers")
        out.append({"reference": r, **{k: e[k] for k in ("target", "kind", "grc", "heb", "more_literal", "other_options", "note", "disputed") if e.get(k)}})
    ohne = d.get("strittig_ohne_wirkung", [])
    if B["at"]:
        beurteilt = [x for e in out for x in e.get("disputed", [])] + ohne
        offen = [x for x, rs in strittig(code).items() if rs[0] in texte and x not in beurteilt]
        fehler += [f"{x} ({strittig(code)[x][0]}) {lang}: strittige Stelle nicht beurteilt (entscheide[].disputed oder strittig_ohne_wirkung)" for x in offen]
    return out, ohne


def andere_lesarten(code, kap, lang, d, texte, fehler):
    out = []
    for i, a in enumerate(d.get("lesarten", [])):
        r, wo = f"{code}.{kap}.{a.get('v')}", f"{code} {kap} {lang} lesarten[{i}]"
        if set(a) - {"related_variants"} != LESART:
            fehler.append(f"{wo}: Felder {sorted(LESART ^ set(a))} fehlen oder sind unbekannt")
            continue
        vid, _, rid = a["reading"].partition(":")
        var = lesarten(code).get(vid) or next(map(lies, (D / "variants").glob(f"*/{vid}.json")), None) or next(map(lies, (D / "variants").glob(f"{vid}.json")), None)
        if not var or rid not in {x["reading_id"] for x in var["readings"]}:
            fehler.append(f"{wo}: Lesart {a['reading']} gibt es nicht")
        if a["from_text"] not in texte.get(r, ""):
            fehler.append(f"{wo}: «{a['from_text']}» steht nicht in {r}")
        out.append({"reading": a["reading"], "reference": r, **{k: a[k] for k in ("from_text", "to_text", "effect", "note", "readings", "origin", "related_variants") if k in a}})
    return out


def abschnitte(code, kap, k, fehler):
    """-> [(ID, von, bis, Art, Titel de, Titel gsw)]; lückenlos über das ganze Kapitel."""
    n, out, weiter = buch(code)["verse"][kap - 1], [], 1
    luecke = {int(r.split(".")[2]) for r, f in versbestand.bestand(code).items() if f == "luecke" and r.startswith(f"{code}.{kap}.")}
    for a in k.get("abschnitte", []):
        while weiter in luecke and a["von"] > weiter:   # Vers steht nicht im Lesetext (Mk 11,26): Er darf zwischen zwei Abschnitten liegen
            weiter += 1
        if a["von"] != weiter or a["bis"] < a["von"]:
            fehler.append(f"{code} {kap}: Abschnitt {a['von']}–{a['bis']} schliesst nicht an Vers {weiter - 1} an")
        if a.get("art") not in ARTEN:
            fehler.append(f"{code} {kap}: Abschnitt {a['von']}–{a['bis']}: art {a.get('art')!r} unbekannt, möglich: {', '.join(sorted(ARTEN))}")
        weiter = a["bis"] + 1
        out.append((f"TU-{code}-{kap:03d}-{a['von']:03d}-{a['bis']:03d}", a["von"], a["bis"], a["art"], a["titel_de"], a["titel_gsw"]))
    if weiter != n + 1:
        fehler.append(f"{code} {kap}: Abschnitte enden bei Vers {weiter - 1}, das Kapitel hat {n}")
    return out


def einheiten(code, kap, k, teile, fehler=None):
    """Texteinheiten eines Kapitels, die grösste zuerst. -> [(ID, von, bis, Art, Titel de, Titel gsw, [IDs der Teile], Angaben)]"""
    n_v, uid = buch(code)["verse"][kap - 1], lambda a: f"TU-{code}-{kap:03d}-{a['von']:03d}-{a['bis']:03d}"
    ganz, angaben, gruppen = uid({"von": 1, "bis": n_v}), {uid(a): a for a in k.get("abschnitte", [])}, []
    for g in k.get("gruppen", []):
        innen = [x[0] for x in teile if g["von"] <= x[1] and x[2] <= g["bis"]]
        if fehler is not None and (len(innen) < 2 or not {g["von"], g["bis"]} <= {v for x in teile if x[0] in innen for v in x[1:3]} or g.get("art") not in ARTEN):
            fehler.append(f"{code} {kap}: Gruppe {g['von']}–{g['bis']} deckt sich nicht mit mehreren Abschnitten, oder ihre art ist unbekannt")
        gruppen.append((uid(g), g["von"], g["bis"], g["art"], g["titel_de"], g["titel_gsw"], innen, g))
    einzeln = [(*x, [], angaben.get(x[0], {})) for x in teile if x[0] != ganz]
    oben = sorted([*gruppen, *(x for x in einzeln if not any(x[0] in g[6] for g in gruppen))], key=lambda x: x[1])
    kopf = [] if k.get("ohne_ganzes") else [(ganz, 1, n_v, k.get("art") or (teile[0][3] if not einzeln else "section"), k["titel_de"], k["titel_gsw"], [x[0] for x in oben], k)]
    return [*kopf, *gruppen, *einzeln]


def _texte(o):
    if isinstance(o, str):
        return [o]
    return [x for e in (o.values() if isinstance(o, dict) else o or []) for x in _texte(e)]


def mundart(code, kap, k, d, texte, fehler):
    frei = lambda o: [re.sub(r"\[\[[^\]]*\]\]", "", x) for x in _texte(o)]
    teile = {"Text": list(texte.values()), "Titel": [k["titel_gsw"], *(a["titel_gsw"] for a in [*k.get("gruppen", []), *k.get("abschnitte", [])])], "Hinweise": frei([d.get("hinweise"), d.get("hinweise_je_teil")]),
             "Entscheide": frei([[e.get("target"), e.get("more_literal"), e.get("other_options"), e.get("note")] for e in d.get("entscheide", [])]),
             "Lesarten": frei([[a.get("to_text"), a.get("effect"), a.get("note"), a.get("origin"),
                                [[y.get("text"), y.get("note")] for x in a.get("readings", {}).values() for y in x]] for a in d.get("lesarten", [])])}
    for was, t in teile.items():
        try:
            lukas_einheitlich.pruefe_mundart([x for x in t if x], f"{code} {kap} {was}")
        except SystemExit as e:
            fehler.append(str(e))
    if d.get("neu_gefasst"):   # Formen, die erst mit der Neufassung gelten; Entscheide dürfen die frühere Form als andere Möglichkeit nennen
        fehler += [f"{code} {kap} {was}: «{m.group(0)}» → «{neu}» (Formen der Neufassung, docs/ZUERITUEUETSCH.md)"
                   for was in ("Text", "Titel", "Hinweise") for t in teile[was] if t for rx, neu in lukas_einheitlich.mundart.NEUFASSUNG for m in rx.finditer(t)]


def mundart_im_hochdeutschen(wo, d):
    """Eine hochdeutsche Anmerkung nennt keinen Mundartwortlaut: Die Mundart hat eigene Entscheide, und mit ihrer Neufassung wäre er falsch."""
    return [f"{wo}: Anmerkung nennt einen Mundartwortlaut («{m.group(0)}»); er gehört in die Entscheide der Mundart"
            for t in re.findall(r'"((?:[^"\\]|\\.)*)"', json.dumps([d.get(x) for x in ("entscheide", "lesarten", "hinweise", "hinweise_je_teil", "wortnotizen")], ensure_ascii=False))
            for m in re.finditer(r"(?:Mundart|Züritüütsch)[^«».;()]{0,25}«[^»]*»", t)]


def regelstand(lang, at):
    p = ["PROC-UEBERSETZUNG", *(["PROC-MUNDART"] if lang == "gsw" else []), *([] if at else ["PROC-LESARTEN"])]
    return [f"{x}@{lies(D / 'processes' / f'{x}.json')['current']}" for x in p]


def grammatik(code, kap):
    """{Wort-ID: Angaben} aus MACULA, im Neuen Testament samt den aufgenommenen Versen."""
    out = dict(lies(D / "annotations" / f"MACULA-{buch(code)['vor']}-{code}-{kap:03d}.json")["entries"])
    for _, a in [] if buch(code)["at"] else aufgenommen.woerter(code, kap):
        out.update(a["entries"])
    return out


ZUSATZ = {"de": "{} fehlen im SBLGNT, stehen aber in den ältesten Handschriften und deshalb auch hier (docs/VERSBESTAND.md). Die griechischen Wörter dieser Verse folgen der Ausgabe von Westcott und Hort (1881) nach STEPBible TAGNT.",
          "gsw": "{} fehled im SBLGNT, stönd aber i de ältischte Handschrifte und drum au da (docs/VERSBESTAND.md). Di griechische Wörter vo dene Vers folged de Usgab vo Westcott und Hort (1881) nach STEPBible TAGNT."}


def verwaiste(code, kap, gilt):
    """Abschnittsgrenzen geändert: Einheiten des Kapitels, die es nicht mehr gibt, samt Mundart und Kernanalyse entfernen, soweit nie auf main."""
    n = 0
    for p in sorted((D / "text-units").glob(f"TU-{code}-{kap:03d}-*.json")):
        if p.stem in gilt:
            continue
        if subprocess.run(["git", "cat-file", "-e", f"origin/main:{p.relative_to(ROOT).as_posix()}"], cwd=ROOT, capture_output=True).returncode == 0:
            raise SystemExit(f"{p.stem} ist veröffentlicht, fehlt aber in den Abschnitten: stabile IDs erhalten (AGENTS.md), an die leitende Sitzung melden")
        kern = p.stem.replace("TU-", "CORE-", 1)
        for q in (p, D / f"localizations/{LANG['gsw'][0]}/{p.name}", D / f"core-analyses/{kern}.json", *(D / "localizations").rglob(f"*{kern}.json")):
            if q.exists():
                q.unlink()
                n += 1
        print(f"HINWEIS: {p.stem} entfernt (Abschnitt gibt es nicht mehr); Einträge in kernanalysen_daten und zusammenfassungen_daten anpassen")
    return n


def bereich(code, kap, von, bis):
    """Stelle eines Datensatzes; ein einzelner Vers hat keinen Bereich (LUK.11.1, nicht LUK.11.1-LUK.11.1)."""
    return f"{code}.{kap}.{von}" + (f"-{code}.{kap}.{bis}" if bis != von else "")


def sichere(pfad, rec):
    """Schreibt nur, wenn sich am Inhalt etwas geändert hat, nicht allein wegen einer geänderten Vorlage einer anderen Reihenfolge der befolgten Lesarten oder eines leeren Felds."""
    inhalt = lambda r: {"segmentation_note_de": SEG, **{k: sorted(v) if k == "follows_readings" else v for k, v in r.items() if k not in VORLAGE and v not in (None, [])}}
    return False if pfad.exists() and inhalt(lies(pfad)) == inhalt(rec) else write(pfad, rec)


def schreibe(code, kap, B, G, k, je):
    at, n_v, datum = B["at"], B["verse"][kap - 1], G["datum"]
    auth = f"KI-Entwurf (Claude) vom {datum} auf Wunsch von Andi Neck; keine fachliche Prüfung erfolgt."
    urt = "hebräischen Text (Westminster Leningrad Codex, Morpheme nach MACULA Hebrew)" if at else "SBLGNT"
    auth_g = (f"KI-Entwurf (Claude) vom {datum} auf Wunsch von Andi Neck, aus dem {'hebräischen' if at else 'griechischen'} Text nach docs/ZUERITUEUETSCH.md. "
              "Prüfung der Mundart durch eine muttersprachliche Person (vorgesehen: Andi Neck) noch nicht erfolgt.")
    n, ganz, alle = 0, f"TU-{code}-{kap:03d}-001-{n_v:03d}", einheiten(code, kap, k, je["abschnitte"])
    if not (D / f"works/WORK-{code}.json").exists():
        n += write(D / f"works/WORK-{code}.json", {"id": f"WORK-{code}", "type": "work", "status": "draft", "tags": [B["tag"]], "name": B["name"],
                                                  "original_language": "he" if at else "grc"})
    n += verwaiste(code, kap, {x[0] for x in alle})
    zus = load_summary_overrides()
    for uid, a, b, art, t_de, t_gsw, teile, angaben in alle:
        zusatz = angaben.get("gliederung_de")   # «gliederung_ganz_de» ersetzt den üblichen Satz
        rec = {"id": uid, "type": "text_unit", "status": "draft", "tags": angaben.get("tags") or [B["tag"]], "work": f"WORK-{code}", "range": f"{code}.{kap}.{a}" + (f"-{code}.{kap}.{b}" if b != a else ""),
               "kind": art, "title": t_de, **({"parts": teile} if teile else {}),
               "segmentation_note_de": angaben.get("gliederung_ganz_de") or SEG + (f" {zusatz}" if zusatz else ""),
               "knowledge": {"asserted_at": datum, "supersedes": None}}
        # Gruppen haben keine Kernanalyse; ihre Zusammenfassung steht in <KKK>.json
        eigene = zus.get(uid) or ({"de": angaben["zusammenfassung_de"], "gsw": angaben["zusammenfassung_gsw"]} if angaben.get("zusammenfassung_de") else None)
        au_l = f"KI-Entwurf (Claude) vom {datum}; Titel und Zusammenfassung in Züritüütsch; Mundart noch nicht muttersprachlich geprüft."
        if eigene:
            rec.update(summary_de=eigene["de"], summary_authorship_de=auth)
            if uid not in zus and (pl := D / f"localizations/{LANG['gsw'][0]}/{uid}.json").exists():
                au_l = lies(pl)["authorship_de"]
        n += sichere(D / "text-units" / f"{uid}.json", rec)
        n += localize(uid, rec, {"title": t_gsw, **({"summary_de": eigene["gsw"]} if eigene else {})}, LANG["gsw"][0], "GSW-ZH", "CTX-CH-ZH-GSW-2026", au_l, datum)
    sid = f"SUM-CH-{code}-{kap:03d}"
    if sid in zus and not (D / f"summaries/{sid}.json").exists():
        n += write(D / f"summaries/{sid}.json", {"id": sid, "type": "summary", "status": "draft", "tags": [B["tag"]], "scope": "chapter", "language": "de",
                                                 "text_de": zus[sid]["de"], "authorship_de": auth, "knowledge": {"asserted_at": datum, "supersedes": None}})
    refs = [r for r in je["de"][1]] if "de" in je else []
    neue = [] if at else [t for t, _ in aufgenommen.woerter(code, kap)]   # Wortlisten der aufgenommenen Verse
    aussen = {x: os.environ.get(x) for x in ("BIBLE_PROCESS", "BIBLE_SOURCES", "BIBLE_REVISION_REASON")}   # gilt für alle Kapitel und beide Sprachen des Laufs
    for lang, t in [(x, t) for x in ("de", "gsw") if x in je for t in datensaetze(code, kap, k, x)]:
        d, (tid, texte, zuordnung), dec, ohne, alts = je["daten"][lang], je[lang], *je["entscheide"][lang], je["lesarten"][lang]
        im = lambda r, a=t: a["von"] <= int(r.split("-")[0].split(".")[2]) <= a["bis"]   # Vers des Datensatzes bzw. der Wortzuordnung
        texte, dec, alts, dazu = {r: x for r, x in texte.items() if im(r)}, [e for e in dec if im(e["reference"])], [e for e in alts if im(e["reference"])], [x for x in neue if im(x["reference"])]
        stellen = ", ".join("–".join(f"[[{r}]]" for r in x["reference"].split("-")) for x in dazu)
        sprache = LANG[lang][0]
        rid, au = t["id"], auth if lang == "de" else auth_g
        alt, neu = D / "translations" / f"{rid}.json", d.get("neu_gefasst")
        vorher = (lies(alt).get("version") or {}) if alt.exists() else {}
        frisch = neu or not alt.exists()   # nach «Lesefluss zuerst» entstanden
        if neu:
            au = au.replace(" auf Wunsch von Andi Neck, aus dem", f" auf Wunsch von Andi Neck; am {neu} neu gefasst (KI-Entwurf, Claude), Lesefluss zuerst, aus dem")
        rec = {"id": rid, "type": "translation", "status": "draft", "tags": [B["tag"]], "reference": bereich(code, kap, t["von"], t["bis"]),
               "language": sprache, "translation_kind": "literal_original_working"}
        if lang == "gsw":
            rec.update(language_label_de="Züritüütsch", language_name_de="Zürichdeutsch", target_context="CTX-CH-ZH-GSW-2026",
                       orthography_de="Nach docs/ZUERITUEUETSCH.md: Schreibung nahe am Hochdeutschen nach dem SRF-Merkblatt; Wortformen nach Gallmann, Zürichdeutsches Wörterbuch.",
                       register_de=REGISTER["lesefluss" if frisch else "wortlaut"],
                       control_translation=rid.replace("-GSW-ZH-", "-DE-"),
                       review_de="Mundart noch nicht geprüft. Vorgesehen: Prüfung durch Andi Neck (Muttersprachler), mit Datum einzutragen.")
        gg = d.get("gegengelesen") or {}
        rec.update(method_de=(f"Wörtlich orientierte Arbeitsübersetzung aus dem {urt}: Satzbau und Wortwahl des Urtexts möglichst sichtbar, verständliches, zeitgemässes Deutsch; Zeitformen und Satzarten erhalten. Schweizer Rechtschreibung. Eigene Formulierung; nicht aus einer veröffentlichten deutschen Bibel übernommen."
                              if lang == "de" else f"Direkt aus dem {urt} übersetzt, mit Wortzuordnung; die hochdeutsche Arbeitsübersetzung dient nur als Kontrolle. Nicht aus einer veröffentlichten Mundart-Bibel übernommen."),
                   based_on_edition=B["ausgabe"], based_on_tokens=tid, **({"supplementary_tokens": [x["id"] for x in dazu]} if dazu else {}))
        if not at:
            rec["follows_readings"] = sorted(f"{vid}:R1" for vid, v in lesarten(code).items() if v["reference"].split("-")[0] in {r for r in refs or texte if im(r)})   # eine Lesart kann über zwei Verse gehen (Mt 1,7–8)
        gelesen = [GELESEN[lang].format(*(datum_de(gg[x]) for x in ("inhalt", "sprache")))] if gg.get("inhalt") and gg.get("sprache") else []
        rec.update(text_by_reference=texte, authorship_de=au, translation_notes=[*gelesen, *G.get(f"grundsaetze_{lang}", []), *([ZUSATZ[lang].format(stellen)] if dazu else []), *d.get("hinweise", []), *(d.get("hinweise_je_teil") or {}).get(str(t["von"]), [])],
                   knowledge={"asserted_at": datum, "supersedes": None}, decisions=dec,
                   decisions_note_de="Übersetzungsentscheidungen: wörtlich (literal), sprachlich angepasst (adapted), Deutungsentscheidung (interpretive) oder der vertrauten Wiedergabe folgend (traditional). " + au)
        if ohne:
            rec["disputed_unchanged"] = ohne
        if alts:
            rec.update(alternatives=alts, alternatives_note_de="Wiedergabe abweichender Lesarten, soweit sie die Übersetzung verändern. " + au,
                       alternatives_origin_note=("Mögliche Erklärungen, wie die Unterschiede entstanden sein könnten. Sie stehen nebeneinander; keine ist als richtig entschieden."
                                                 if lang == "de" else "Möglichi Erchlärige, wie d Underschiid entstande sii chönnted. Si stönd näbenand; keini isch als richtig entschide."))
        pro = [x for x in (aussen["BIBLE_PROCESS"] or "").split(",") if x and (lang == "gsw" or not x.startswith("PROC-MUNDART"))]
        if not vorher.get("date") and not (vorher and neu):   # erste Fassung: Regelstand von heute
            pro = pro or regelstand(lang, at)
        if lang == "de" and vorher and (je["daten"].get("gsw") or {}).get("neu_gefasst") and lies(alt).get("text_by_reference") == texte:
            pro = []   # Lauf für die neue Mundart: Ein unveränderter Lesetext bekommt keinen neuen Regelstand
            os.environ.pop("BIBLE_PROCESS", None)
        if neu and not any(x.startswith("PROC-MUNDART@") for x in pro or vorher.get("process") or []):
            raise SystemExit(f"{rid}: neu gefasst, aber ohne Regelstand: BIBLE_PROCESS={','.join(regelstand(lang, at))} setzen")
        if pro:
            os.environ["BIBLE_PROCESS"] = ",".join(pro)
        if lang == "de" and os.environ.get("BIBLE_REVISION_REASON_DE"):
            os.environ["BIBLE_REVISION_REASON"] = os.environ["BIBLE_REVISION_REASON_DE"]
        quellen = {*(("SRC-WLC", "SRC-MACULA-HEBREW", "SRC-UBS-HOTTP") if at else ("SRC-SBLGNT-2010", "SRC-MACULA-GREEK", "SRC-SBLGNT-APPARATUS")), *(x["bibliographic_source"] for x in dazu), *d.get("quellen", [])}
        os.environ["BIBLE_SOURCES"] = ",".join(sorted(quellen))
        n += sichere(alt, {**rec, **t["felder"]})
        for z in t["zuordnungen"]:
            eintraege, extra = [e for e in zuordnung if im(e["reference"], z)], [x for x in dazu if im(x["reference"], z)]
            stellen = ", ".join("–".join(f"[[{r}]]" for r in x["reference"].split("-")) for x in extra)
            n += sichere(D / "alignments" / f"{z['id']}.json", {
                "id": z["id"], "type": "alignment", "status": "draft", "tags": [B["tag"]], "reference": bereich(code, kap, z["von"], z["bis"]), "source_language": "he" if at else "grc",
                "target_language": sprache, "source_basis": B["ausgabe"], "source_tokens_set": tid, **({"supplementary_tokens": [x["id"] for x in extra]} if extra else {}), "target_translation": rid, "coverage": "complete",
                "coverage_de": f"Jedes der {sum(len(e['source_tokens']) for e in eintraege)} {'Morphem' if at else 'SBLGNT'}-Tokens ist genau einer Zuordnung zugewiesen."
                               + (f" Davon stammen {sum(len(x['tokens']) for x in extra)} Wörter ({stellen}) aus der Wortliste {', '.join(x['id'] for x in extra)}, weil der SBLGNT diese Verse nicht hat." if extra else ""),
                "target_convention_de": "« … » trennt nicht zusammenhängende Teile des Wortlauts. Text und Zuordnung sind aus derselben Auszeichnung erzeugt (scripts/authoring/buch_text.py).",
                "authorship_de": au, "knowledge": {"asserted_at": datum, "supersedes": None}, "alignments": eintraege, **z.get("felder", {})})
        for x, w in aussen.items():
            os.environ.pop(x, None)
            if w:
                os.environ[x] = w
    return n


def begriffe(code, G, ohne_mundart=False):
    """Für jeden Begriff aus buch.json: Stellen, deren Wiedergabe den festgelegten Wortlaut nicht enthält (von Hand beurteilen)."""
    B, nfc = buch(code), lambda w: unicodedata.normalize("NFC", w or "")   # Punkte und Vokalzeichen stehen je nach Quelle in anderer Reihenfolge
    dateien = {p: lies(p) for p in sorted((D / "alignments").glob(f"ALIGN-{code}-*.json"))}
    aufgegangen = {x.get("incorporates") for x in dateien.values()}   # früherer Einzelvers (Mk 3,29) steht auch im grösseren Abschnitt: nicht doppelt zählen
    for g in G.get("begriffe", []):
        for lang, (sprache, _) in LANG.items():
            if ohne_mundart and lang == "gsw":
                continue
            soll, ab, n = [x.strip().lower() for x in g[lang].split("/")], collections.defaultdict(list), 0
            for p, d in dateien.items():
                if d.get("target_language") != sprache or d["id"] in aufgegangen:
                    continue
                A = grammatik(code, int(p.name.split("-")[2]))
                for z in d["alignments"]:
                    if any(nfc(A.get(t, {}).get("lemma")) == nfc(g["wort"]) for t in z["source_tokens"]):
                        n += 1
                        if not any(x[:max(4, len(x) - 2)] in (z["target"] or "").lower() for x in soll):
                            ab[z["target"] or "(nicht wiedergegeben)"].append(z["reference"].split(".", 1)[1])
            print(f"{g['wort']} {lang} «{g[lang]}»: {n}×" + ("" if n else " – Grundform kommt nicht vor?") + "".join(f"\n    {w}: {', '.join(r)}" for w, r in ab.items()))


def lesetext(code, kapitel, lang):
    """Nur der Lesetext, wie ihn die App zeigt: zum Lesen und Hören ohne Urtext und ohne die andere Sprache."""
    for kap in kapitel:
        k, d = lies(SRC / code / f"{kap:03d}.json"), lies(SRC / code / f"{kap:03d}.{lang}.json")
        print(f"\n# {code} {kap}: {k['titel_' + lang]}")
        anfang = {a["von"]: a["titel_" + lang] for a in k["abschnitte"]}
        for v, t in d["verse"].items():
            if int(v) in anfang:
                print(f"\n## {anfang[int(v)]}")
            print(f"{v} {parse(t)[0]}")


def main(args):
    pruefen = "--pruefen" in args
    zeige, ohne_mundart = "--begriffe" in args, "--ohne-mundart" in args
    sprache = args[args.index("--lesetext") + 1:][:1] if "--lesetext" in args else None
    if sprache is not None:
        if sprache not in (["de"], ["gsw"]):
            raise SystemExit("--lesetext de oder --lesetext gsw")
        del args[args.index("--lesetext") + 1]
    args = [a for a in args if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    code, B = args[0].upper(), buch(args[0].upper())
    ordner = SRC / code
    if not (ordner / "buch.json").exists():
        raise SystemExit(f"{ordner / 'buch.json'} fehlt (Grundentscheide des Buchs)")
    G = lies(ordner / "buch.json")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", G.get("datum", "")):
        raise SystemExit("buch.json: datum (JJJJ-MM-TT) fehlt")
    if zeige:
        return begriffe(code, G, ohne_mundart)
    kapitel = [int(a) for a in args[1:]] or sorted(int(p.stem) for p in ordner.glob("[0-9][0-9][0-9].json"))
    if sprache:
        return lesetext(code, kapitel, sprache[0])
    fehler, fertig = [], []
    for kap in kapitel:
        try:
            k = lies(ordner / f"{kap:03d}.json")
            daten = {l: lies(ordner / f"{kap:03d}.{l}.json") for l in LANG if (ordner / f"{kap:03d}.{l}.json").exists()}
        except (FileNotFoundError, json.JSONDecodeError) as e:
            fehler.append(f"{code} {kap}: {e}")
            continue
        je = {"daten": daten, "entscheide": {}, "lesarten": {}, "abschnitte": abschnitte(code, kap, k, fehler)}
        einheiten(code, kap, k, je["abschnitte"], fehler)
        for lang, d in daten.items():
            gg = d.get("gegengelesen") or {}
            if set(d) - DATEI or set(gg) - {"inhalt", "sprache", "aenderungen"} or any(not re.fullmatch(r"\d{4}-\d\d-\d\d", x) for x in (*(gg[x] for x in ("inhalt", "sprache") if x in gg), *(d[x] for x in ("neu_gefasst", "ueberfuehrt") if x in d))):
                fehler.append(f"{code} {kap} {lang}: unbekannte Felder {sorted(set(d) - DATEI)} oder gegengelesen, neu_gefasst, ueberfuehrt nicht als Tag (JJJJ-MM-TT)")
            je[lang] = verse_zuordnen(code, kap, lang, d, fehler, ohne_zuordnung(code, kap, k, lang, d, fehler))
            je["entscheide"][lang] = entscheide(code, kap, lang, d, je[lang][1], fehler)
            je["lesarten"][lang] = andere_lesarten(code, kap, lang, d, je[lang][1], fehler)
            fehler += [f"{x} ({lang})" for x in versbestand.pruefe(code, je[lang][1])]
        if "gsw" in daten:
            mundart(code, kap, k, daten["gsw"], je["gsw"][1], fehler)
            if daten["gsw"].get("neu_gefasst"):
                fehler += mundart_im_hochdeutschen(f"{code} {kap} de", daten.get("de") or {})
        fertig.append((kap, k, je))
    if fehler:
        print("\n".join("FEHLER: " + f for f in fehler))
        raise SystemExit(1)
    if not pruefen and any(len(je["daten"]) < 2 for _, _, je in fertig):
        raise SystemExit("Geschrieben wird erst, wenn beide Sprachen des Kapitels da sind")
    n = 0 if pruefen else sum(schreibe(code, kap, B, G, k, je) for kap, k, je in fertig)
    print(f"PASS: {code} {', '.join(str(x[0]) for x in fertig)} – {sum(len(je['daten']) for _, _, je in fertig)} Texte geprüft"
          + (" (nur Prüfung)" if pruefen else f"; {n} Dateien geschrieben"))


if __name__ == "__main__":
    main(sys.argv[1:])
