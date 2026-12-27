#!/usr/bin/env python3
"""Import der griechischen Johannes-Handschriften des IGNTP (International Greek New Testament Project, Birmingham).

Aufruf:
    python3 scripts/import_igntp.py --zip DATEI [--laden]
    DATEI ist IGNTP_greek_john_transcriptions.zip; --laden holt sie, wenn sie fehlt.

Quelle: iohannes.com (Institute for Textual Scholarship and Electronic Editing, University of Birmingham), Zip-Datei mit
254 TEI-Dateien, Stand 2020-08-07. Geladen wird die Sicherung im Internet Archive (SNAPSHOT), weil sie sich nicht mehr
ändert. Die Prüfsumme ZIP_SHA256 ist fest; bei einer Abweichung bricht der Lauf ab. Lizenz CC BY 4.0: Sie steht im Kopf
jeder einzelnen Datei und wird je Datei geprüft (LICENSE_START). Ältere Fassungen derselben Dateien im Repository
epapers.bham.ac.uk stehen dagegen unter CC BY-NC-SA und werden nicht verwendet.

Ausgabe:
    data/witness-texts-igntp/IGNTP-GA<Nr>-JHN.json   ein Datensatz je Datei (witness_transcription). Eigener Ordner, weil
                                                     collate_witnesses.py data/witness-texts rekursiv liest und die
                                                     Notation dort eine andere ist (MES des CNTR).
    data/witnesses/WIT-GA-<Nr>.json                  nur für neue Handschriften; vorhandene bleiben unverändert

Ersatzblätter (Zusatz S, S2) sind eigene Dateien, verweisen aber auf die Handschrift, zu der sie gehören (Feld part_de).

Notation (Feld encoding, ausführlich NOTATION unten):
    /  |  \\         neue Zeile, neue Spalte, neue Seite (vor dem Wort oder im getrennten Wort)
    [αβγ]           vom IGNTP ergänzte Buchstaben (verloren oder unlesbar)
    α̣               unsicherer Buchstabe (Punkt darunter, U+0323)
    =θς  $ιβ        Nomen sacrum, Zahlzeichen (nicht aufgelöst)
    κ(αι)           aufgelöste Abkürzung
    ανθρωπω¯        Strich für Ny am Wortende, wie in der Quelle
    {lacuna:char=3} Lücke ohne Ergänzung: Grund, Einheit, Umfang; {space:char=1} vom Schreiber gelassener Leerraum

Felder:
- verses: Text der ersten Hand je Vers, in der Reihenfolge der Quelle.
- repeats: weitere Vorkommen desselben Verses (Lektionare, Kommentarhandschriften, Wiederholungen) mit Schlüssel «JHN.1.1#2».
- corrections: Korrekturen und Nebenlesarten: at (Vers), token (Nummer des ersten betroffenen Worts, ab 1), n (Zahl der
  Wörter; 0 = eingefügt vor token), orig (erste Hand), readings (hand wie in der Quelle, text; leer = getilgt).
- omitted_verses: Verse, die in der Quelle ohne Text und ohne Lückenangabe stehen (Auslassung der ersten Hand).
- lac_or_om_verses: Verse mit dem Vermerk «lacorom» (Lücke oder Auslassung, in der Quelle nicht entschieden).
- not_covered: Verse, die in der Datei gar nicht vorkommen (nicht erhalten, nicht im Lektionar, nicht transkribiert).
- lections, pages, paratext, notes, highlights, gaps_between_verses, untranscribed, source_issues: siehe NOTATION.

Nur Standardbibliothek. Der Lauf ist wiederholbar und liefert dasselbe Ergebnis.
"""
import argparse
import collections
import datetime
import hashlib
import io
import json
import pathlib
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402

PAGE_URL = "https://itseeweb.cal.bham.ac.uk/iohannes/download.html"
ZIP_URL = "https://itseeweb.cal.bham.ac.uk/iohannes/downloads/IGNTP_greek_john_transcriptions.zip"
SNAPSHOT = "https://web.archive.org/web/20261209130946id_/" + ZIP_URL
ZIP_SHA256 = "203580a25f3f4afb1676712a7744a781c609c71967a1b208c9be56e81c1c7449"
FILE_COUNT = 254
LICENSE_START = "Licensed under a Creative Commons Attribution 4.0 International License (CC BY 4.0)"
SOURCE = "SRC-IGNTP"
TEI = "{http://www.tei-c.org/ns/1.0}"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
# Namentlich genannte Mitwirkende (Dateikopf, Änderungsliste); die Lizenz verlangt ihre Nennung. Der Lauf bricht ab, wenn
# in einer Änderungsnotiz («by Vorname Name») ein anderer Name steht.
PEOPLE = ["Rachel Kevern", "David Parker", "Catherine Smith", "Hugh Houghton", "Michael Clark", "Ulrich Schmid", "Alison Welsby"]
TYPOS = {"Cathering Smith": "Catherine Smith"}
LATIN = str.maketrans("ABEZHIKMNOPTYXovu", "ΑΒΕΖΗΙΚΜΝΟΡΤΥΧονυ")
BREAKS = {"lb": "/", "cb": "|", "pb": "\\"}
STRENGTH = {"": 0, "/": 1, "|": 2, "\\": 3}

NOTATION = (
    "Eigene Notation, maschinell aus TEI (IGNTP-Richtlinien 1.4) umgesetzt. Wörter durch Leerraum getrennt, ohne Akzente wie in "
    "der Quelle. / | \\ = neue Zeile, Spalte, Seite (mehrere Umbrüche ohne Text dazwischen: nur der stärkste). [αβ] = vom IGNTP "
    "ergänzt. Punkt unter dem Buchstaben (U+0323) = unsicher. = vor dem Wort: Nomen sacrum, $: Zahlzeichen, beide nicht "
    "aufgelöst. (αβ) = aufgelöste Abkürzung. ¯ = Strich für Ny. {lacuna:char=3} = Lücke ohne Ergänzung (Grund: Einheit=Umfang wie "
    "in der Quelle; rest = Rest der Einheit; witnessEnd = Ende des Zeugen), {space:char=1} = Leerraum des Schreibers. verses = erste "
    "Hand. repeats = weitere Vorkommen (JHN.1.1#2). corrections: at Vers, token erstes betroffenes Wort (ab 1), n Zahl der Wörter "
    "(0 = eingefügt davor), readings je Hand (Bezeichnung der Quelle; firsthand = Selbstkorrektur; text leer = getilgt; type alt = "
    "Nebenlesart). omitted_verses = Vers in der Quelle ohne Text und ohne Lückenangabe. pages: [Seite, Vers, Wort] des ersten Texts. "
    "paratext = Seitenzahlen, Seitentitel, Randzeichen, Abschnittszahlen. notes = Noten der Transkribierenden (Englisch). "
    "In notes und paratext: at/token = im Vers, after = nach diesem Vers. highlights = weitere Auszeichnungen der Quelle.")
CHANGES = (
    "Von TEI in eine kompakte Notation umgesetzt (Feld encoding). Nicht übernommen: Zeilen- und Spaltennummern, Seiten ohne Text, "
    "Gründe für Ergänzungen und unsichere Buchstaben, Überstriche und ihr Umfang, Ausrichtung der Zeilen, die Stellen des nicht "
    "transkribierten Kommentar- und Lektionartexts (nur Zahl der Vermerke, untranscribed), die Änderungsliste im Dateikopf. "
    "Zeichen nach NFC vereinheitlicht; lateinische Buchstaben in griechischen Wörtern durch gleich aussehende griechische ersetzt "
    "(Zahl in homoglyphs_fixed).")

CITY = {"Vienna": "Wien", "St Petersburg": "St. Petersburg", "Vatican City": "Vatikanstadt", "Florence": "Florenz",
        "Athens": "Athen", "Washington DC": "Washington", "Tbilisi": "Tiflis", "Venice": "Venedig", "Moscow": "Moskau",
        "Munich": "München", "Sankt Gallen": "St. Gallen", "Cologne": "Köln", "Strasbourg": "Strassburg", "Leuven": "Löwen",
        "Unknown, formerly Damascus": "Verbleib nach der Quelle unbekannt, früher Damaskus (Kubbet el Chazne)",
        "Unknown, formerly Lerma": "Verbleib nach der Quelle unbekannt, früher Lerma (A. Spinola)"}
REPO = {"Unknown, formerly Kubbet el Chazne": "", "Unknown, formerly A. Spinola": ""}


def tag(e):
    return e.tag.rsplit("}", 1)[-1] if isinstance(e.tag, str) else "#"


def squash(text):
    return re.sub(r"\s+", " ", text or "").strip()


def is_greek(ch):
    """Griechischer Buchstabe; der Hochpunkt U+0387 und andere Zeichen im griechischen Block zählen nicht."""
    return ("\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff") and unicodedata.category(ch)[0] == "L"


def letters(token):
    return "".join(ch for ch in re.sub(r"\{[^}]*\}", "", token) if is_greek(ch))


class Builder:
    """Baut eine Folge von Wörtern. Ein Wort ist eine Liste von (art, zeichen, ergänzt, unsicher, aufgelöst)."""

    def __init__(self, reader, key=None, main=False, host=None, para=False):
        """main: Text der ersten Hand; host: Vers, zu dem eine Lesart oder ein Randtext gehört; para: Titel, Seitenzahl."""
        self.r, self.key, self.main, self.para = reader, key, main, para
        self.host = self if main else host
        self.tokens, self.word, self.pending, self.barrier = [], None, "", 0

    def number(self):
        """Nummer des Worts, das gerade entsteht bzw. als nächstes kommt (ab 1)."""
        return len(self.tokens) + 1

    def _touch(self):
        if self.main and self.r.page is not None:
            self.r.pages.append([self.r.page, self.key, self.number()])
            self.r.page = None

    def begin(self):
        self.word = []
        lead = self.r.pending if self.main else self.pending
        if lead:
            self.word.append(("b", lead, 0, 0, 0))
        if self.main:
            self.r.pending = ""
        self.pending = ""

    def end(self):
        items, self.word = self.word, None
        if not any(k in "cr" for k, *_ in items):  # leeres Wort: Umbruch weiterreichen
            for k, ch, *_ in items:
                if k == "b":
                    self.brk(ch)
            return
        self.tokens.append(self.render(items))

    def render(self, items):
        plain = "".join(ch for k, ch, *_ in items if k == "c")
        if any(is_greek(c) for c in plain) and re.search(r"[A-Za-z]", plain):
            fixed = [(k, ch.translate(LATIN) if k == "c" else ch, *f) for k, ch, *f in items]
            self.r.homoglyphs += sum(a[1] != b[1] for a, b in zip(items, fixed))
            items = fixed
            plain = "".join(ch for k, ch, *_ in items if k == "c")
        if not self.para and re.search(r"[A-Za-z0-9\[\]()]", plain):
            self.r.issue(self, plain, "Ziffern, Klammern oder lateinische Buchstaben im Wort, wie in der Quelle")
        out, sup, ex = [], 0, 0
        for k, ch, s, u, x in items:
            if k == "b":
                out.append(ch)
                continue
            if ex and (not x or s != sup):
                out.append(")")
                ex = 0
            if sup and not s:
                out.append("]")
            if s and not sup:
                out.append("[")
            sup = s
            if x and not ex:
                out.append("(")
                ex = 1
            out.append(ch)
            if k == "c" and u and not unicodedata.combining(ch):
                out.append("\u0323")
        out.append((")" if ex else "") + ("]" if sup else ""))
        return unicodedata.normalize("NFC", "".join(out))

    def text(self, s, st):
        for ch in s:
            if not ch.isspace():
                self._touch()
                self.word.append(("c", ch, *st))

    def raw(self, s, st=(0, 0, 0), kind="r"):
        """Lücke, Leerraum oder Kennzeichen; ausserhalb eines Worts als eigenes Wort."""
        own = self.word is None
        if own:
            self.begin()
        self._touch()
        self.word.append((kind, s, st[0], 0, st[2]))
        if own:
            self.end()

    def punct(self, s):
        s = squash(s)
        if not s:
            return
        if self.word is not None:
            self.word.append(("c", s, 0, 0, 0))
        elif len(self.tokens) > self.barrier:
            self.tokens[-1] += s
        else:
            self.raw(s)

    def brk(self, sign):
        if self.word:
            if self.word[-1][0] == "b":
                if STRENGTH[sign] > STRENGTH[self.word[-1][1]]:
                    self.word[-1] = ("b", sign, 0, 0, 0)
            else:
                self.word.append(("b", sign, 0, 0, 0))
        elif self.main:
            self.r.pending = max(self.r.pending, sign, key=STRENGTH.get)
        else:
            self.pending = max(self.pending, sign, key=STRENGTH.get)

    def string(self):
        return " ".join(self.tokens)


class Reader:
    """Liest den Text einer TEI-Datei."""

    def __init__(self, body):
        self.page, self.pending, self.homoglyphs = None, "", 0
        self.pages, self.corrections, self.paratext, self.notes, self.highlights = [], [], [], [], []
        self.gaps, self.issues, self.lections, self.titles = [], [], [], {}
        self.verses, self.repeats, self.omitted, self.lac_or_om = {}, {}, [], []
        self.seen, self.untranscribed, self.supplied = collections.Counter(), collections.Counter(), collections.Counter()
        self.last, self.lection, self.order = None, None, []
        self.outside = Builder(self)
        self.structure(body)

    # ---- Ort einer Angabe
    def place(self, b):
        h = b.host if b is not None else None
        if h is not None:
            return {"at": h.key, "token": h.number() if h.word is not None else len(h.tokens)}
        return {**({"lection": self.lection["id"]} if self.lection else {}), "after": self.last}

    def issue(self, b, text, why):
        self.issues.append({**self.place(b), "text": text, "why_de": why})

    # ---- Gliederung ausserhalb der Verse
    def structure(self, e):
        for ch in e:
            t = tag(ch)
            if t == "ab":
                self.verse(ch, e)
            elif t == "div":
                if ch.get("type") == "lection":
                    self.lection = {"id": ch.get("n"), "title": "", "verses": []}
                    self.lections.append(self.lection)
                    self.structure(ch)
                    self.lection = None
                else:
                    self.structure(ch)
            elif t == "body":
                self.structure(ch)
            elif t in BREAKS:
                self.layout(ch, self.outside)
                self.pending, self.outside.pending = max(self.pending, self.outside.pending, key=STRENGTH.get), ""
            elif t == "note":
                self.note(ch, None)
            elif t in ("fw", "seg", "num"):
                self.para(ch, None)
            elif t == "gap":
                self.gaps.append({"after": self.last, "gap": self.gap_text(ch)})
            else:
                sys.exit(f"ERROR: unerwartetes Element {t} ausserhalb der Verse")
            if squash(ch.tail):
                self.issue(None, squash(ch.tail), "Text ausserhalb der Verse")

    def layout(self, e, b):
        t = tag(e)
        b.brk(BREAKS[t])
        if t == "pb":
            self.page = e.get("n")

    def verse(self, e, parent):
        n = e.get("n")
        if n is None:
            key = parent.get("type")
            if key not in ("incipit", "explicit"):
                sys.exit(f"ERROR: Block ohne Nummer in {parent.attrib}")
        else:
            m = re.fullmatch(r"B04K(\d+)V(\d+)", n)
            key = f"JHN.{int(m[1])}.{int(m[2])}"
            refs.parse(key)
        self.seen[key] += 1
        nr = self.seen[key]
        full = key if nr == 1 else f"{key}#{nr}"
        b = Builder(self, full, main=True)
        status = squash(e.text)
        if status and status not in ("om", "lacorom"):
            self.issue(b, status, "Text ausserhalb eines Worts")
        for ch in e:
            self.inner(ch, b, (0, 0, 0))
            if squash(ch.tail):
                self.issue(b, squash(ch.tail), "Text ausserhalb eines Worts")
        text = b.string()
        self.order.append(full)
        if self.lection is not None:
            self.lection["verses"].append(full)
        if status and text and status in ("om", "lacorom"):
            self.issue(b, status, "Vermerk der Quelle vor dem Text des Verses (om = Auslassung, lacorom = Lücke oder Auslassung)")
        elif status == "lacorom":
            self.lac_or_om.append(full)
        elif not text:
            self.omitted.append(full)
        if text:
            if n is None:
                self.titles[full] = text
            elif nr == 1:
                self.verses[full] = text
            else:
                self.repeats[full] = text
        self.last = full
        # Prüfung: Die Stellenangabe jeder Korrektur trifft den Text der ersten Hand
        for c in self.corrections:
            if c["at"] == full and not c.get("within_word"):
                got = " ".join(b.tokens[c["token"] - 1:c["token"] - 1 + c["n"]]).lstrip("/|\\")
                if not got.startswith(c["orig"]):
                    sys.exit(f"ERROR: Korrektur trifft nicht: {c} / {got!r}")

    # ---- Inhalt eines Verses, einer Lesart oder eines Seitentitels
    def inner(self, e, b, st):
        t = tag(e)
        if t == "w" and b.word is None:
            b.begin()
            self.content(e, b, st)
            b.end()
        elif t in ("w", "hi", "abbr", "supplied", "unclear", "ex"):
            if t == "supplied":
                self.supplied[e.get("source") or "ohne Angabe"] += 1
                st = (1, st[1], st[2])
            elif t == "unclear":
                st = (st[0], 1, st[2])
            elif t == "ex":
                st = (st[0], st[1], 1)
            elif t == "abbr":
                sign = {"nomsac": "=", "num": "$"}[e.get("type").lower()]
                if b.word is None:
                    sys.exit("ERROR: Abkürzung ausserhalb eines Worts")
                b.raw(sign, st, "m")
            elif t == "hi" and e.get("rend") != "overline" and b.main:
                if not (e.get("rend") == "ol" and getattr(self, "in_abbr", False)):
                    self.highlights.append({**self.place(b), "rend": e.get("rend"), "text": squash("".join(e.itertext()))})
            outer = getattr(self, "in_abbr", False)
            self.in_abbr = outer or t == "abbr"
            self.content(e, b, st)
            self.in_abbr = outer
        elif t in BREAKS:
            self.layout(e, b)
        elif t == "gap":
            b.raw(self.gap_text(e), st)
        elif t == "space":
            b.raw("{space:%s=%s}" % (e.get("unit"), e.get("extent")), st)
        elif t == "pc":
            b.punct("".join(e.itertext()))
        elif t == "note":
            self.note(e, b)
        elif t in ("fw", "seg", "num"):
            self.para(e, b)
        elif t == "app":
            self.app(e, b, st)
        else:
            sys.exit(f"ERROR: unerwartetes Element {t}")

    def content(self, e, b, st):
        """Text und Kinder eines Elements; Text ausserhalb eines Worts wird im Vers gemeldet, nicht übernommen."""
        for s, ch in [(e.text, None)] + [(c.tail, c) for c in e]:
            if ch is not None:
                self.inner(ch, b, st)
            if squash(s):
                if b.word is not None:
                    b.text(s, st)
                elif b.main:
                    self.issue(b, squash(s), "Text ausserhalb eines Worts")
                else:  # Seitenzahl oder Titel ohne Wortauszeichnung
                    b.begin()
                    b.text(s, st)
                    b.end()

    def app(self, e, b, st):
        rdgs = [c for c in e if tag(c) == "rdg"]
        if len(rdgs) != len(e) or rdgs[0].get("type") != "orig" or rdgs[0].get("hand") != "firsthand":
            sys.exit("ERROR: Lesartengruppe ohne erste Hand an erster Stelle")
        within, first = b.word is not None, b.number()
        entry = {"at": b.key, "token": first, "n": 1, "orig": "", "readings": []}
        if within:  # Korrektur einzelner Buchstaben in einem Wort
            start = len(b.word)
            if squash(rdgs[0].text) != "om":
                self.content(rdgs[0], b, st)
            entry["orig"], entry["within_word"] = b.render(b.word[start:]), True
        else:
            b.barrier = len(b.tokens)
            self.reading(rdgs[0], b, st)
            entry["n"] = len(b.tokens) - first + 1
            entry["orig"] = " ".join(b.tokens[first - 1:]).lstrip("/|\\")
        for r in rdgs[1:]:
            sub = Builder(self, host=b.host, para=b.para)
            if within:
                sub.word = []
                self.content(r, sub, st)
                text = sub.render(sub.word)
            else:
                self.reading(r, sub, st)
                text = sub.string()
            entry["readings"].append({"hand": r.get("hand"), "text": text, **({"type": "alt"} if r.get("type") == "alt" else {})})
        if b.main:
            self.corrections.append(entry)
        else:
            b.readings = getattr(b, "readings", []) + [{k: entry[k] for k in ("token", "n", "orig", "readings")}]

    def reading(self, r, b, st):
        """Eine Lesart; loser Text («om» = nichts) wird als Wort übernommen, wenn er griechisch ist."""
        for s, ch in [(r.text, None)] + [(c.tail, c) for c in r]:
            if ch is not None:
                self.inner(ch, b, st)
            if squash(s) and squash(s) != "om":
                b.begin()
                b.text(s, st)
                b.end()

    def gap_text(self, e):
        reason = e.get("reason") or "gap"
        return "{%s}" % (reason + (f":{e.get('unit')}={squash(e.get('extent')).replace(' ', '_')}" if e.get("extent") else ""))

    def note(self, e, b):
        text, kind = squash("".join(e.itertext())), e.get("type")
        if kind == "commentary":
            if text != "Untranscribed commentary text":
                sys.exit(f"ERROR: Kommentarvermerk mit Text: {text}")
            self.untranscribed["commentary"] += 1
        elif kind == "local" and text == "lect":
            self.untranscribed["lectionary"] += 1
        elif text:
            self.notes.append({**self.place(b), "type": kind or "note", "text": text})
        for ch in e.iter():
            if tag(ch) in BREAKS:
                self.layout(ch, b if b is not None else self.outside)

    def para(self, e, b, place=None):
        """Seitentitel, Seitenzahl, Abschnittszahl, Randzeichen; Überschriften von Lektionen gehen an die Lektion."""
        t = tag(e)
        if t == "seg":
            for ch in e:
                if tag(ch) in ("fw", "seg", "num"):
                    self.para(ch, b, e.get("subtype"))
                elif tag(ch) == "pc":
                    self.paratext.append({**self.place(b), "type": "sign", "place": e.get("subtype"), "text": squash("".join(ch.itertext()))})
                else:
                    sys.exit(f"ERROR: unerwarteter Randtext {tag(ch)}")
            return
        host = b.host if b is not None else None
        margin, flow = Builder(self, host=host, para=True), Builder(self, host=host, para=True)

        def walk(el, target):
            for s, ch in [(el.text, None)] + [(c.tail, c) for c in el]:
                if ch is not None:
                    if tag(ch) == "seg":
                        walk(ch, margin)
                    elif tag(ch) in ("fw", "num"):
                        self.para(ch, b, place)
                    else:
                        self.inner(ch, target, (0, 0, 0))
                if squash(s):
                    target.begin()
                    target.text(s, (0, 0, 0))
                    target.end()
        if t == "num":
            flow.begin()
            self.content(e, flow, (0, 0, 0))
            flow.end()
        else:
            walk(e, flow)
        extra = {}
        if margin.tokens:
            extra["margin"] = margin.string()
        found = getattr(flow, "readings", []) + [{**r, "in": "margin"} for r in getattr(margin, "readings", [])]
        if found:
            extra["corrections"] = found
        if e.get("type") == "lectTitle" and self.lection is not None and host is None:
            self.lection["title"] = (self.lection["title"] + " " + flow.string()).strip()
            self.lection.update(extra)
        elif flow.tokens or extra:
            self.paratext.append({**self.place(b), "type": e.get("type"), **({"place": place} if place else {}), "text": flow.string(), **extra})
        if place is None and flow.pending:  # der Text läuft auf der Zeile nach dem Titel weiter
            (b if b is not None else self.outside).brk(flow.pending)


def verse_list():
    nav = json.loads((ROOT / "data/navigation/NAV-PROT66-KJV.json").read_text(encoding="utf-8"))
    counts = next(b for b in nav["books"] if b["code"] == "JHN")["verses_per_chapter"]
    return [f"JHN.{c}.{v}" for c, n in enumerate(counts, 1) for v in range(1, n + 1)]


def ranges(keys, order):
    out, pos = [], {k: i for i, k in enumerate(order)}
    for k in sorted(keys, key=pos.get):
        if out and pos[k] == pos[out[-1][1]] + 1:
            out[-1][1] = k
        else:
            out.append([k, k])
    return [a if a == z else f"{a}-{z}" for a, z in out]


def dump(rec):
    """JSON mit einer Zeile je Vers bzw. Eintrag: kompakt und mit lesbaren Unterschieden."""
    def j(v):
        return json.dumps(v, ensure_ascii=False)
    lines = []
    for k, v in rec.items():
        if isinstance(v, dict) and v:
            body = "{\n" + ",\n".join(f"  {j(a)}: {j(b)}" for a, b in v.items()) + "\n }"
        elif isinstance(v, list) and v and isinstance(v[0], (dict, list)):
            body = "[\n" + ",\n".join("  " + j(x) for x in v) + "\n ]"
        else:
            body = j(v)
        lines.append(f" {j(k)}: {body}")
    return "{\n" + ",\n".join(lines) + "\n}\n"


def header(root, name):
    h = root.find(f"{TEI}teiHeader")
    lic = squash("".join(h.find(f".//{TEI}availability").itertext()))
    target = [p.get("target") for p in h.find(f".//{TEI}availability").iter(f"{TEI}ptr")]
    if not lic.startswith(LICENSE_START) or target != ["https://creativecommons.org/licenses/by/4.0/"]:
        sys.exit(f"ERROR: {name}: Lizenzvermerk weicht ab: {lic}")
    if re.search(r"(?i)nc-sa|non-?commercial|all rights", " ".join(h.itertext())):
        sys.exit(f"ERROR: {name}: weiterer Rechtevermerk im Dateikopf")
    blob = squash(" ".join(h.itertext()))
    for a, z in TYPOS.items():
        blob = blob.replace(a, z)
    for who in re.findall(r"\bby ((?:[A-Z][a-z]+ [A-Z][a-z]+))", blob):
        if who not in PEOPLE and who not in ("Creative Commons",):
            sys.exit(f"ERROR: {name}: unbekannte mitwirkende Person {who}")
    ids = collections.defaultdict(list)
    ms = h.find(f".//{TEI}msIdentifier")
    for a in ms.iter(f"{TEI}altIdentifier"):
        ids[a.get("type")].append(squash("".join(a.itertext())))
    info = {tag(c): squash("".join(c.itertext())) for c in ms if tag(c) != "altIdentifier"}
    ed = h.find(f".//{TEI}edition")
    return {"people": [p for p in PEOPLE if p in blob], "ids": ids, "info": info, "version": ed.get("n"),
            "date": squash("".join(ed.find(f"{TEI}date").itertext()))}


def witness(ga, head, count, today, old):
    """Knapper Zeugen-Datensatz nur aus Angaben der Quelle (Nummer, Listennummer, Standort, Name)."""
    ids, info = head["ids"], head["info"]
    kind, number = (("Papyrus", ga[1:]) if ga[0] == "P" else ("Lektionar", ga[1:]) if ga[0] == "L" else
                    ("Majuskel", ga) if ga[0] == "0" else ("Minuskel", ga))
    name = f"{kind} {number}" + (f" ({info['msName']})" if info.get("msName", "").startswith("Codex") else "")
    symbol = {"Papyrus": f"𝔓{number}", "Lektionar": f"ℓ{number}"}.get(kind) or (ids["Tischendorf"][0] if ids.get("Tischendorf") else ga)
    where = ", ".join(x for x in (REPO.get(info.get("repository"), info.get("repository")), CITY.get(info.get("settlement"), info.get("settlement"))) if x)
    if where and info.get("idno") and info["idno"] != "s.n.":
        where += f" ({info['idno']})"
    text = {"Papyrus": "Griechischer Papyrus", "Majuskel": "Griechische Majuskelhandschrift", "Minuskel": "Griechische Minuskelhandschrift",
            "Lektionar": "Griechisches Lektionar"}[kind]
    rec = {"id": f"WIT-GA-{ga}", "type": "witness", "status": "draft", "tags": ["TAG-TEXT-CRITICISM"], "gregory_aland": ga, "symbol": symbol,
           "name_de": name, "languages": ["grc"]}
    if kind == "Papyrus":
        rec["material_de"] = "Papyrus"
    rec["location_de"] = where or "In der Quelle nicht angegeben."
    if ids.get("partial"):
        rec["other_parts"] = ids["partial"]
    rec["about_de"] = f"{text}; die Transkription des IGNTP enthält Text aus {count} Versen des Johannesevangeliums."
    if ids.get("TM"):
        rec["trismegistos"] = ids["TM"][0]
    rec.update({"facsimile": [], "catalog_url": f"https://ntvmr.uni-muenster.de/manuscript-workspace?docID={ids['Liste'][0]}",
                "date_source_de": "Die Quelle nennt keine Datierung; siehe Katalogeintrag (catalog_url).", "bibliographic_source": SOURCE,
                "authorship_de": (old or {}).get("authorship_de") or
                f"Angaben aus dem Dateikopf der IGNTP-Transkription, maschinell übernommen {today}; nicht am Katalog geprüft."})
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--zip", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data")
    args = ap.parse_args()
    if not args.zip.exists():
        if not args.laden:
            sys.exit(f"ERROR: {args.zip} fehlt (--laden)")
        args.zip.write_bytes(urllib.request.urlopen(SNAPSHOT, timeout=300).read())
    blob = args.zip.read_bytes()
    if hashlib.sha256(blob).hexdigest() != ZIP_SHA256:
        sys.exit(f"ERROR: {args.zip.name} hat SHA-256 {hashlib.sha256(blob).hexdigest()}, erwartet {ZIP_SHA256}")
    archive = zipfile.ZipFile(io.BytesIO(blob))
    names = sorted(archive.namelist())
    if len(names) != FILE_COUNT:
        sys.exit(f"ERROR: {len(names)} Dateien statt {FILE_COUNT}")
    texts, wits = args.ziel / "witness-texts-igntp", args.ziel / "witnesses"
    texts.mkdir(parents=True, exist_ok=True)
    wits.mkdir(parents=True, exist_ok=True)
    today, order = datetime.date.today().isoformat(), verse_list()
    known = {n[3:-4] for n in names}
    total, new_wit, rows = 0, 0, []
    for name in names:
        ga = name[3:-4]
        raw = archive.read(name)
        root = ET.fromstring(raw)
        head = header(root, name)
        if root.get(XML_ID) != f"GA{ga}" or head["ids"]["GA"] != [ga]:
            sys.exit(f"ERROR: {name}: Kennung {root.get(XML_ID)}, {head['ids']['GA']}")
        m = re.fullmatch(r"([PL]?\d+)(S\d?)?", ga)
        base = m[1]
        if m[2] and base not in known:
            sys.exit(f"ERROR: {name}: Hauptteil {base} fehlt")
        r = Reader(root.find(f"{TEI}text"))
        tid = f"IGNTP-GA{ga}-JHN"
        out = texts / f"{tid}.json"
        old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        sha = hashlib.sha256(raw).hexdigest()
        if old and old["source"]["sha256"] != sha:
            sys.exit(f"ERROR: {name} hat SHA-256 {sha}, erwartet {old['source']['sha256']}")
        withtext = {k.split("#")[0] for k, t in [*r.verses.items(), *r.repeats.items()] if letters(t)}
        words = sum(1 for t in [*r.verses.values(), *r.repeats.values()] for w in t.split(" ") if letters(w))
        chapters = sorted({int(k.split(".")[1]) for k in withtext})
        rec = {"id": tid, "type": "witness_transcription", "status": "imported_unreviewed", "tags": ["TAG-TEXT-CRITICISM", "TAG-JOHN"],
               "witness": f"WIT-GA-{base}", "gregory_aland": ga}
        if m[2]:
            rec["part_de"] = f"Ersatzblätter der Handschrift {base} (Zusatz {m[2]} in der Quelle), zu einer anderen Zeit geschrieben als der übrige Teil."
        rec.update({
            "bibliographic_source": SOURCE, "language": "grc", "encoding": NOTATION,
            "imported_scope": [f"JHN.{chapters[0]}-JHN.{chapters[-1]}" if chapters[0] != chapters[-1] else f"JHN.{chapters[0]}"],
            "verse_count": len(withtext), "word_count": words, "correction_count": len(r.corrections),
            "source": {"url": PAGE_URL, "archive_url": ZIP_URL, "snapshot_url": SNAPSHOT, "path": name, "sha256": sha, "archive_sha256": ZIP_SHA256,
                       "file_version": f"{head['version']} ({head['date']})", "license": "CC BY 4.0",
                       "attribution": "International Greek New Testament Project (IGNTP), Institute for Textual Scholarship and Electronic Editing, "
                                      "University of Birmingham" + (f"; in der Datei genannt: {', '.join(head['people'])}" if head["people"] else ""),
                       "changes_de": CHANGES, "imported_at": (old.get("source") or {}).get("imported_at") or today},
            "verification_de": "Sekundärtranskription des IGNTP, maschinell umgesetzt; nicht am Faksimile geprüft."})
        for field, value in (("homoglyphs_fixed", r.homoglyphs), ("supplied_sources", dict(sorted(r.supplied.items()))),
                             ("untranscribed", dict(sorted(r.untranscribed.items()))), ("omitted_verses", r.omitted), ("lac_or_om_verses", r.lac_or_om),
                             ("not_covered", ranges(set(order) - {k.split("#")[0] for k in r.order}, order)), ("titles", r.titles),
                             ("lections", r.lections), ("notes", r.notes), ("source_issues", r.issues), ("gaps_between_verses", r.gaps),
                             ("highlights", r.highlights), ("paratext", r.paratext), ("pages", r.pages), ("corrections", r.corrections),
                             ("repeats", r.repeats)):
            if value:
                rec[field] = value
        rec["verses"] = r.verses
        out.write_text(dump(rec), encoding="utf-8")
        total += len(withtext)
        rows.append((ga, len(withtext), words, len(r.corrections), len(r.repeats), len(r.omitted), len(r.issues)))
        if not m[2]:
            wpath = wits / f"WIT-GA-{ga}.json"
            prev = json.loads(wpath.read_text(encoding="utf-8")) if wpath.exists() else None
            if prev is None or prev.get("bibliographic_source") == SOURCE:  # fremde Datensätze nie ändern
                wpath.write_text(json.dumps(witness(ga, head, len(withtext), today, prev), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                new_wit += 1
    for row in rows:
        print("{:7}{:5} Verse {:6} Wörter {:5} Korrekturen  Wiederholungen {:4}  ausgelassen {:3}  Auffälligkeiten {:3}".format(*row))
    print(f"PASS: {len(rows)} Transkriptionen, {total} Verse; {new_wit} Zeugen-Datensätze aus dieser Quelle")


if __name__ == "__main__":
    main()
