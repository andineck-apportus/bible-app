"""Buchtabelle für NT-Quellen: USFM-Code -> (Name in Faithlife/SBLGNT, MACULA-Buchnummer)."""
BOOKS = {
    "MAT": ("Matt", 40), "MRK": ("Mark", 41), "LUK": ("Luke", 42), "JHN": ("John", 43), "ACT": ("Acts", 44),
    "ROM": ("Rom", 45), "1CO": ("1Cor", 46), "2CO": ("2Cor", 47), "GAL": ("Gal", 48), "EPH": ("Eph", 49),
    "PHP": ("Phil", 50), "COL": ("Col", 51), "1TH": ("1Thess", 52), "2TH": ("2Thess", 53), "1TI": ("1Tim", 54),
    "2TI": ("2Tim", 55), "TIT": ("Titus", 56), "PHM": ("Phlm", 57), "HEB": ("Heb", 58), "JAS": ("Jas", 59),
    "1PE": ("1Pet", 60), "2PE": ("2Pet", 61), "1JN": ("1John", 62), "2JN": ("2John", 63), "3JN": ("3John", 64),
    "JUD": ("Jude", 65), "REV": ("Rev", 66),
}
# Buch-Tag je Buchcode (data/tags/); die drei Johannesbriefe teilen sich einen Tag
TAGS = {"MAT": "TAG-MATTHEW", "MRK": "TAG-MARK", "LUK": "TAG-LUKE", "JHN": "TAG-JOHN", "ACT": "TAG-ACTS", "ROM": "TAG-ROMANS",
        "1CO": "TAG-1-CORINTHIANS", "2CO": "TAG-2-CORINTHIANS", "GAL": "TAG-GALATIANS", "EPH": "TAG-EPHESIANS",
        "PHP": "TAG-PHILIPPIANS", "COL": "TAG-COLOSSIANS", "1TH": "TAG-1-THESSALONIANS", "2TH": "TAG-2-THESSALONIANS",
        "1TI": "TAG-1-TIMOTHY", "2TI": "TAG-2-TIMOTHY", "TIT": "TAG-TITUS", "PHM": "TAG-PHILEMON", "HEB": "TAG-HEBREWS",
        "JAS": "TAG-JAMES", "1PE": "TAG-1-PETER", "2PE": "TAG-2-PETER", "1JN": "TAG-JOHANNINE", "2JN": "TAG-JOHANNINE",
        "3JN": "TAG-JOHANNINE", "JUD": "TAG-JUDE", "REV": "TAG-REVELATION"}
