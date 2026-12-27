"""Bücher des Alten Testaments: Dateinamen in MACULA Hebrew und Tag je Buch."""
# Dateipräfixe von MACULA Hebrew (WLC/lowfat/<NN>-<Buch>-<KKK>-lowfat.xml) je Buchcode
FILES = {code: f"{i:02d}-{name}" for i, (code, name) in enumerate([
    ("GEN", "Gen"), ("EXO", "Exo"), ("LEV", "Lev"), ("NUM", "Num"), ("DEU", "Deu"), ("JOS", "Jos"), ("JDG", "Jdg"),
    ("RUT", "Rut"), ("1SA", "1Sa"), ("2SA", "2Sa"), ("1KI", "1Ki"), ("2KI", "2Ki"), ("1CH", "1Ch"), ("2CH", "2Ch"),
    ("EZR", "Ezr"), ("NEH", "Neh"), ("EST", "Est"), ("JOB", "Job"), ("PSA", "Psa"), ("PRO", "Pro"), ("ECC", "Ecc"),
    ("SNG", "Sng"), ("ISA", "Isa"), ("JER", "Jer"), ("LAM", "Lam"), ("EZK", "Ezk"), ("DAN", "Dan"), ("HOS", "HOS"),
    ("JOL", "Jol"), ("AMO", "Amo"), ("OBA", "Oba"), ("JON", "Jon"), ("MIC", "Mic"), ("NAM", "Nam"), ("HAB", "Hab"),
    ("ZEP", "Zep"), ("HAG", "Hag"), ("ZEC", "Zec"), ("MAL", "Mal")], start=1)}
# Buch-Tag je Buchcode (data/tags/)
TAGS = {"GEN": "TAG-GENESIS", "EXO": "TAG-EXODUS", "LEV": "TAG-LEVITICUS", "NUM": "TAG-NUMBERS", "DEU": "TAG-DEUTERONOMY",
        "JOS": "TAG-JOSHUA", "JDG": "TAG-JUDGES", "RUT": "TAG-RUTH", "1SA": "TAG-1-SAMUEL", "2SA": "TAG-2-SAMUEL",
        "1KI": "TAG-1-KINGS", "2KI": "TAG-2-KINGS", "1CH": "TAG-1-CHRONICLES", "2CH": "TAG-2-CHRONICLES", "EZR": "TAG-EZRA",
        "NEH": "TAG-NEHEMIAH", "EST": "TAG-ESTHER", "JOB": "TAG-JOB", "PSA": "TAG-PSALMS", "PRO": "TAG-PROVERBS",
        "ECC": "TAG-ECCLESIASTES", "SNG": "TAG-SONG-OF-SONGS", "ISA": "TAG-ISAIAH", "JER": "TAG-JEREMIAH",
        "LAM": "TAG-LAMENTATIONS", "EZK": "TAG-EZEKIEL", "DAN": "TAG-DANIEL", "HOS": "TAG-HOSEA", "JOL": "TAG-JOEL",
        "AMO": "TAG-AMOS", "OBA": "TAG-OBADIAH", "JON": "TAG-JONAH", "MIC": "TAG-MICAH", "NAM": "TAG-NAHUM",
        "HAB": "TAG-HABAKKUK", "ZEP": "TAG-ZEPHANIAH", "HAG": "TAG-HAGGAI", "ZEC": "TAG-ZECHARIAH", "MAL": "TAG-MALACHI"}
