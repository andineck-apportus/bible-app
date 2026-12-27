#!/usr/bin/env python3
"""Import der Vulgata Clementina (lateinisch, 73 Bücher) aus den Textdateien des Clementine Vulgate Project.

Aufruf:
    python3 scripts/import_vulgata.py --quelle ORDNER [--laden]
    ORDNER enthält die Dateien der Quelle (Gn.lat …); --laden holt fehlende des festgelegten Commits.

Quelle: Repository clementinetextproject/text, Commit COMMIT (22.10.2022, letzter Stand). Das ursprüngliche Verzeichnis bei
Bitbucket ist gelöscht (HTTP 410); geladen wird aus dem Archiv Software Heritage, das dieselben Git-Objekte aufbewahrt. FILES
nennt je Datei den Git-Hash (Bindung an den Commit) und die SHA-256; bei einer Abweichung bricht der Lauf ab. Das Archiv erlaubt
ohne Anmeldung rund 120 Abrufe je Stunde, ein voller Abruf braucht 73.
Rechte: «The text has been released into the public domain» (Website des Projekts, WEBSITE). Als Bitte ohne Lizenzzwang: Quelle
nennen, Tippfehler melden, Änderungen kenntlich machen.
Textgrundlage laut Projekt: Editio Typica 1598, abgeschrieben vor allem nach Colunga/Turrado (Madrid 1946), in Zweifelsfällen mit
Vercellone (Rom 1861) und Hetzenauer (1914) verglichen. Zeichensetzung, Absätze, Verszeilen, j und æ/œ sind Entscheide des
Projekts bzw. von Colunga/Turrado, nicht des Drucks von 1598.

Ausgabe: data/version-texts/VULCLEM-<BUCH>.json (witness_transcription, edition ED-VULCLEM), gemeinfrei.
- verses: Text je Vers in der Zählung der Quelle (Feld versification). Keine Umrechnung in die Navigationszählung (KJV). Fast
  alle Psalmen sowie Ester 10–16 und Daniel 3–4 und 13–14 weichen ab (note_de), dazu einzelne Kapitel in 26 weiteren Büchern.
- prefatory_text: Vorreden, die in der Quelle im ersten Vers stehen (Sirach, Klagelieder). Andere Vorreden, etwa die des
  Hieronymus, hat die Quelle nicht.
- headings: Beischriften in spitzen Klammern mit Stelle und Index des Wortes, vor dem sie stehen (hebräische Buchstaben in
  Psalm 118 und in den Klageliedern, Sprecher im Hohelied, Überschriften in Baruch 6 und Klagelieder 5).
- layout_marks: Gliederungszeichen der Quelle je Vers, als «Wortindex + Zeichen» (Index ab 0; das Zeichen steht vor diesem Wort,
  am Versende ist der Index gleich der Wortzahl): «\\» Absatz, «[» und «]» Anfang und Ende eines Abschnitts in Verszeilen,
  «/» Zeilenende, «<>» Beischrift (Wortlaut in headings).
Änderungen am Text: Zeichencode cp1252 nach UTF-8, Gliederungszeichen und Beischriften in eigene Felder verschoben, der Leerschlag
vor : ; ? ! entfernt. Das Werkzeug setzt jeden Vers aus den Feldern wieder zusammen und bricht ab, wenn ein Zeichen fehlt.
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refs  # noqa: E402

COMMIT = "edc85da058be630183d26e4deb6714ade80e600c"
URL = f"https://archive.softwareheritage.org/swh:1:rev:{COMMIT}"
RAW = "https://archive.softwareheritage.org/api/1/content/sha1_git:{}/raw/"
WEBSITE = "https://archive.softwareheritage.org/swh:1:cnt:988c256eff4e8d6569d0002c826499c3e8d420dd"
# Datei der Quelle -> (Buch, Verse, Git-Hash, SHA-256)
FILES = {
    "Gn": ("GEN", 1530, "146c1a605f8de9f534c735c366f978f330579683",
        "7fe95a4cb54a2402331225da03aa1489675545586687a8d6a7b878e2db8d8c04"),
    "Ex": ("EXO", 1211, "09414f10b10cc6a265a2ac2cf6914ddd8f0d18d0",
        "5c8e65234142fb7767c0ce22c325a8e860317bf17a0e5152e78472ec4bd8eb28"),
    "Lv": ("LEV", 858, "8eab3037a2ee2a32214b6361d1e45e67c63a9905",
        "99e74dc292f84d641a03a845fc96caf3a7aa08543c55ef6eac83e9437f19be76"),
    "Nm": ("NUM", 1288, "18ddc69dfab52bb164659cecdd9a009d3a5a1b00",
        "96c9010b14280263d5f0886612eca61502c98621ab9578a16ccc6721be6bf735"),
    "Dt": ("DEU", 959, "36ae6a3a6a6f55dd7e4bbd250390fa9429177dc2",
        "ecb7f7e755d784dd628e5c12d95a8ea268fc69189f5db4cf72943c3f4c687625"),
    "Jos": ("JOS", 658, "a0387e5fbdaa271092f16a7e8a6e4496e6760ccc",
        "3e7c5684835a41924027d680781450702f88188de1e87def4e6a9ac5caffed98"),
    "Jdc": ("JDG", 618, "559878b1e86b76801a2e0b977962cecf5cb731bb",
        "0258cc11bce23946ecfa91a5effc301850561b49b985f928e2bc48ce03bb0db0"),
    "Rt": ("RUT", 85, "fac04e62244f4c545a5f070adb5f73195d545de5",
        "b3f94ac6f0a1800aff7e0c5276fec683f792be6bcb5e8548dccaa083cdffdcfa"),
    "1Rg": ("1SA", 811, "def6f02011d8e352165dbc9b5ac70b2ec8d60af8",
        "06cd1587e571d19fb5c8f140eff7d71a661660d551a2caed1cb0b569a7afc618"),
    "2Rg": ("2SA", 695, "b85aa5dd29b2ca4a0b2ffafa21292d4399ea5cd2",
        "35364667e40c990b8b9c6718e3d59bbe0e57c59d15625783270e4f350b991ff6"),
    "3Rg": ("1KI", 817, "9ec0a86294b00a59376e16980e644eb73efe7d01",
        "55d6aed8ba5d2adcf871086a993f35309a6cbad26687e578cc844eedcc8840a8"),
    "4Rg": ("2KI", 719, "adf7bb63b280f5130a39951e02c8d64a03b0528f",
        "163b6d48cacf364a7743160cd90d9149376e2d8a98e0e27ac99f50a152f50960"),
    "1Par": ("1CH", 940, "0249d8a44796ac2860e9e5e429dda50b23448800",
        "05e00fa81ae9b048d45889af262731ed3e5c88b0c254f23a9c7cca63e51f65c8"),
    "2Par": ("2CH", 822, "158b96acf2dd37a2443b1f5b6e38a5755c382252",
        "e88d6a05b31f0ae793910e4cf4ef460e524bd77211a4f8f2c8be60fa84774f81"),
    "Esr": ("EZR", 280, "68677076431e5cb74b077cc582d4afb3f5a6a3ef",
        "b76155d09a9611afbba4ca381d1848cc06bed19aaadc401e66fdcd9bb712ac50"),
    "Neh": ("NEH", 404, "e94de01b179eccbb149bd266338e9f0616346f3e",
        "2556367f979e8037fa9c924ced20f2f521ddb3661e2617baab15b87ff7c80f75"),
    "Tob": ("TOB", 298, "cfaa34225c0f701e68884ac34d62d4e99e86a5fd",
        "7a5a3abc877d0812d117a2503b80299c4bde831d4605a04dd5d5362ea855aeaa"),
    "Jdt": ("JDT", 346, "1260512ff75ffe1f92904ee916e2a24ffcaa75b2",
        "f1c8274bfcab3a8d9319f5cd63110beecd4f4117d946f29f7e4ec512ddc45e70"),
    "Est": ("EST", 275, "4e13021f191f44d4865328dfb83821b7f882146f",
        "4f693b6665c5ac54157876713e59804705393789fdfff4bf83d925ddec8c7fb3"),
    "Job": ("JOB", 1070, "36af5d29cda1393f6bad536302ed9c0607aef844",
        "22d7bb94ff4a95c24c638d6cb035bf04dc3dab3c1c353a292fbafbdf9db6da1b"),
    "Ps": ("PSA", 2527, "52d5f75affc9257c90ecc5d55c35d6a3a91bb7c0",
        "13cc2b9a48c26cfd8c7ebfa72fc85e8b3da7a673e7c2856410a8ba8443727426"),
    "Pr": ("PRO", 915, "6e74cff4c8d79ea1496600cfdcafba41c362a7e4",
        "a8417cf6ac2cce3a2772621ae6fb95abbb4462a4f32882bd8306a201a2c0c21c"),
    "Ecl": ("ECC", 222, "47b57dc255b6b745593995a344a570e80cdc0e77",
        "b2a36368bd43b306b47dd2975936ae4cdfaea5d7f465c5af97597518078d0c41"),
    "Ct": ("SNG", 116, "2425eb21f86a485e77eeac3bb26f7364fb69cd83",
        "04e9015fdf0ea0e1e34479409b0d5a2db2f48f6f1b299fca01e1c6dfabf3ef37"),
    "Sap": ("WIS", 439, "0496f1fc8b3a0a7cb4db6b99241aec9f4f088d83",
        "3e43cb86eaffbb5601e121af0ab3f319df09c0228eed6cc0c6a36af7c36422a0"),
    "Sir": ("SIR", 1592, "72e7dbbe12be1851890a58119ca3d9fe9885e1e1",
        "9a0ae79ba216eb2cb660745fc3129aeacbbcaf7ba3e0ce61a27c6578007c3250"),
    "Is": ("ISA", 1292, "a77a34d443cf0c12337d8d4736c3cdcb6ff982f7",
        "8d99882860c7d441571a9977991cd934776019908e588debaf921a7ac69975e1"),
    "Jr": ("JER", 1363, "1ac2b40bf9b3946d187c074e7db3127de0f95a3c",
        "408701ee3ac5e9e75159e174adaa0050d9e0fbdce8d7cd89d5fc79f09317a52b"),
    "Lam": ("LAM", 154, "cee54e310be8eede9d458dc6f060b6f3769cdc00",
        "a43d533d5cf187d171686960cec0aaa9d0c8b3f5a6f15c8e12ed7d834179baa9"),
    "Bar": ("BAR", 213, "74d52391cdb6258a99a89031551ed01b11cdb584",
        "77d00f8308c5c576c8eaa02bf95c66708bd61d469df69d2e0c4e90e167dc4b40"),
    "Ez": ("EZK", 1272, "a56d084ab01f8bf742089481aeaf09137d1d515c",
        "a5a457f03c61cad9bde15960dabadccb2f30a6b83758bbebee7c913138b6d2e0"),
    "Dn": ("DAN", 531, "c955de534ee4066c3e467d0c116f34a09e026df6",
        "d9628b54fa88fd9f3ce247273f42d9ffbeb173e623b753c7c14d75b2f0611070"),
    "Os": ("HOS", 198, "275c3ab42914e0a960b372de26d30b54ad8e0620",
        "0f846f701502840696900c9b8f621a0988afa159ae51d5c7ba0f5b9ebb56a768"),
    "Joel": ("JOL", 73, "2efe9eb2229730993d5c97eee9f09bc3945a4e60",
        "ddacd2280a78953915f1b97c9542d57c7ec1456448c1826ce8e3506fd1e5397d"),
    "Am": ("AMO", 147, "6f87dc630a64a7abf83a851c0e288793bd8dd9a8",
        "0875c882deb0c53d43e74f20e39c67a3083a72fa25d67faf31b5273d48801f80"),
    "Abd": ("OBA", 21, "33d63da16fb170b21d78f530d8c44c6302e10ec9",
        "ebe67928cc8bde93974a22e65fd5766ff26973b552cea57708cf7c7940dec66a"),
    "Jon": ("JON", 48, "83b44ebc49e69d856ea42abd0c3ac63134fb6d77",
        "c52c530708265e84872147897cf793b5c97038daca42a5405f65b6fa7a2880d6"),
    "Mch": ("MIC", 104, "1299b9c96f2d223c786ac1a815b4000943c89868",
        "de2812c48a6a346b2e6b0cbe38cee08d0b9d44432696b8554725e8ba026fb00d"),
    "Nah": ("NAM", 47, "fb2f2d9ad75c1a21920a718a483fe5dd1eb1035a",
        "ead5ba9c2f7ea2a36a3a1979fce2686ed8d0f6e1f72073562cb2c8feac3d6d7f"),
    "Hab": ("HAB", 56, "55504d73d81ad4091efd87ffc36459471677f659",
        "ab71f391d1cd13c167a1375d5b5a938e739904e12f9957bc375442777f79177a"),
    "Soph": ("ZEP", 53, "1d34a3ad5a003a6402d0ab48fc5b84673781a63f",
        "691229aa9b5830cdbd7e6d8c5b5fcaa074e72410fa0c9c98d3de6203a0bb053a"),
    "Agg": ("HAG", 38, "dae71b57ce0fb64a912b3ccc4743e640f84ae54f",
        "9eaea60bcf76cf5c3879e3b31721e92810fa97c58da60e796619c673b20e6449"),
    "Zach": ("ZEC", 211, "2748ba0f3c41c678f283bb9fb69d23a12be3bd09",
        "7a8661a4a519d7e524f1ddc0f12bf42ce74c64e6bcdfd73c342f7a47134f7d14"),
    "Mal": ("MAL", 55, "6ddb8af6a6fd37de72b077813710921c79a88aaa",
        "9a0af6fea93376e70a3112951794f8cd06ddd866fb827497cf783b9849ef285b"),
    "1Mcc": ("1MA", 929, "78163b60793a19289135ad8fd56ffd3bb63190c9",
        "27c3d7650d621d4018b0d58ab73638f0e6e3f49d005d2c36bfe14c47ffe5b2dd"),
    "2Mcc": ("2MA", 558, "eeeb8931c14ad7320cf8b4a904ac86e005517c05",
        "dd570eada0bb4ce80bbff3a8e52dd71b204270b189a25240fee79fdfd6903e31"),
    "Mt": ("MAT", 1070, "cc8d370414a783d62517339a848d9f10cf6c1f3f",
        "be5c3b04a7288f09682b4ca640b6ef23dc9e238f7afdc55e8b5f3264aaab637e"),
    "Mc": ("MRK", 677, "f1bf5f468e8f9a4d8daa8baddcae602b2b537abf",
        "7c599723de2357d6e21a188b4e1785109d36cc76c7c60780c8a195736d05f2b5"),
    "Lc": ("LUK", 1151, "798bb62d018debf0e88c0e99553a4a093ac298c7",
        "4d65bec9ee663b3d8262c137d1e4aa1415d1a95862d07faf8167ca997f614639"),
    "Jo": ("JHN", 879, "af39f1b9bdc433f8ed7b76ebf62a2c865ead8745",
        "4025357156d1ad8407dd2e9fd0fb4d53f542bec415eed588a0f2a2fe77ac3168"),
    "Act": ("ACT", 1004, "e256ec413e961b7191723174ffe90814153e5cca",
        "692e7eda732d9a42ac2afc64a83e66afe3d9ceaff9cd3604051a94e0c1a3fe34"),
    "Rom": ("ROM", 433, "e92231ed654c6d216ecf97265bfa5517ff1a14ba",
        "125fb9e5f84592ae064f8fde2214359d38855617aae1577e7705d1b0586e96a1"),
    "1Cor": ("1CO", 437, "fc1da93b316d1ea7ce727137ef9b8a276a850378",
        "f02a73f7d8b6e20bb2cc8839543524127d304eed6f4fe866cd7c2ee76f8fe3b8"),
    "2Cor": ("2CO", 255, "a7958c0fbd3d4b0c30756dea0bf86174ac137617",
        "4f7106348fd3f2307cda794a84e81b077243523d10d9fc7ab76178d5f4a1a3e9"),
    "Gal": ("GAL", 149, "aac8adad3e69cb1704dd2caadae1b0d3cf80dd29",
        "dee88d90556e6e4828806bb7fa8690e2079f52370cf8d3c388879367a71800d3"),
    "Eph": ("EPH", 155, "9017f6dce4a35c77c9ec23cdd10ebdc2fcc14e03",
        "c37a5870a21bda5654bc50a1fd7249db1f15a675188f3b02d30f23ae1019c63c"),
    "Phlp": ("PHP", 104, "54681bd755deb10d4b6c3d1067e0414868d15d1b",
        "1bdb3ca0b2d1e8b8d8b34b5598efd252af0e3658a808d47cf9d9a6a19f081d11"),
    "Col": ("COL", 95, "369092a95dfb5e77d38238469e9619f378224cf8",
        "cc976240ab28b132fcfc1d845bd186b25f06af56bc4f46c35a21f728c1570434"),
    "1Thes": ("1TH", 89, "ff680eb7f24c702a8517ba78280a952638310de2",
        "b85056ed708bd9adadadd7469d88924e0cea2cf84115b280a1bb0fcd88c82a40"),
    "2Thes": ("2TH", 47, "fef6093e914326a5a238a373256d0476aac3f67a",
        "ef061182c413fa32d726b5ab286d63ce4002188977aded93e755869e9e3212ff"),
    "1Tim": ("1TI", 113, "4eebf09adc24fb98269628a85e78a7c9676e4133",
        "20bb72ccc678369aaddbf606391dc0f929eeb31300b551be15b423cbd328b13b"),
    "2Tim": ("2TI", 83, "4a35e4bf48a6ffb8dade4896560dedd93c6eca84",
        "ec9cfd559a6e6cd11accc5e2f533a70a7651420525cf16fd88a9d280402e7257"),
    "Tit": ("TIT", 46, "72fe2ec7f70e4f364211bae74fd5e7688ff8d600",
        "6de79cdc8153c4459bf98009c8543c7705faac4c53cbb8ea63bf66516f352bd9"),
    "Phlm": ("PHM", 25, "9bd03e9cd3aebf0505e03d7e6469f727dd7a6266",
        "57ec9e9fb072d9a0574fd3cf0a3c3153878e278fd8d95b642383e4b946d55b36"),
    "Hbr": ("HEB", 303, "43815929614c168b9e973fe2e162fe3e71b4b986",
        "f3a901c5f82042e0903a58dbdc2af9e283c22e91509aea07c787148d478d6535"),
    "Jac": ("JAS", 108, "22513852996e7bad72ca8de733658a7a09274f08",
        "c6bdbabaca6b718b667917bcc96f11858b9ce3453151b326f39f40e10a25f6e3"),
    "1Ptr": ("1PE", 105, "f411b809a773867c7ad7f1dfb1057d0db993767b",
        "7aa4323fc40548291e0c33343551137f5dd312b9b43c3a9336594ba586731a65"),
    "2Ptr": ("2PE", 61, "a50794dfb7bfa60a59b60ba799b700ac5d04a435",
        "d481eeb276af614b5e6f148283f75bab355b89264efe72789eddce02b4c13d80"),
    "1Jo": ("1JN", 105, "ad4ebb9a062b5ca8505f2f0567eb91ac05db0c85",
        "d1f030aef7e048cf4e22c0fd996be523d9a264ca66b288e8cde64b2a87cd3212"),
    "2Jo": ("2JN", 13, "6f240bb1dd961a0fc04d41ed21d0ffc30cbb22e5",
        "2ac3fc3549f330e7fdc400e8ca9cff91662609e3439ad35812bf06605ca20d59"),
    "3Jo": ("3JN", 14, "d84ffa981a3bf47e741d668567a546fc93c59c69",
        "6fdf31487d3f4de6fc2e80024d89673ea33d0a8e5b385b58528b6a639b09a137"),
    "Jud": ("JUD", 25, "e78bfc0009016279d3b0cbfcc3267daeeb1ac148",
        "0bdf0ba90f77e31f69a288c6e0bcf1612b16acbdc1d7b39c9c2bfcd2c16096a5"),
    "Apc": ("REV", 405, "137a46c6cd3f21d6f55e330e151421cfad8f8992",
        "6f84677ade5b2b1c770d5acab485c9a1508ab64f5f5c64564d9be8143b51111d"),
}
NOTES = {
    "1SA": "In der Vulgata 1. Buch der Könige (Regum I).",
    "2SA": "In der Vulgata 2. Buch der Könige (Regum II).",
    "1KI": "In der Vulgata 3. Buch der Könige (Regum III).",
    "2KI": "In der Vulgata 4. Buch der Könige (Regum IV).",
    "EZR": "In der Vulgata 1. Buch Esra.",
    "NEH": "In der Vulgata 2. Buch Esra (Nehemia).",
    "PSA": "Psalmenzählung der Vulgata, wie in der griechischen Fassung: ab Psalm 10 meist eine Nummer tiefer als im hebräischen "
           "Text (Ps 22 der Vulgata ist Ps 23 der hebräischen Zählung). Überschriften gehören zum gezählten Text.",
    "EST": "Kapitel 10,4 bis 16 enthalten die griechischen Zusätze, die Hieronymus ans Ende gestellt hat.",
    "DAN": "Mit den griechischen Teilen: 3,24–90 (Gebet Asarjas, Lobgesang der drei Männer), Kapitel 13 (Susanna) und 14 (Bel "
           "und der Drache).",
    "BAR": "Kapitel 6 ist der Brief Jeremias.",
}


def words(text):
    return len(text.split())


def clean(text):
    return re.sub(r"\s+([:;?!])", r"\1", re.sub(r"\s+", " ", text).strip())


def split_verse(raw):
    """Vers der Quelle -> (Vorrede oder None, Text, Gliederungszeichen [(Index, Zeichen)], Beischriften [(Index, Text)])"""
    preface = None
    if raw.startswith("<Prologus>"):
        preface, raw = raw[len("<Prologus>"):].split("[", 1)
        raw = "[" + raw
    text, marks, heads = "", [], []
    for part in re.split(r"(<[^<>]*>|[\\/\[\]])", raw):
        if re.fullmatch(r"[\\/\[\]]", part):
            marks.append((words(clean(text)), part))
        elif part.startswith("<"):
            marks.append((words(clean(text)), "<>"))
            heads.append((words(clean(text)), part[1:-1]))
        else:
            text += part
    return preface, clean(text), marks, heads


def rebuild(preface, text, marks, heads):
    """Gegenprobe: Zeichenfolge der Quelle ohne Leerräume, aus den vier Feldern zusammengesetzt."""
    out, ws = [f"<Prologus>{preface}"] if preface is not None else [], text.split()
    labels = iter(h for _, h in heads)
    for i in range(len(ws) + 1):
        out += [f"<{next(labels)}>" if m == "<>" else m for n, m in marks if n == i] + ws[i:i + 1]
    return re.sub(r"\s", "", "".join(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quelle", type=pathlib.Path, required=True)
    ap.add_argument("--laden", action="store_true")
    ap.add_argument("--ziel", type=pathlib.Path, default=ROOT / "data/version-texts")
    args = ap.parse_args()
    args.ziel.mkdir(parents=True, exist_ok=True)
    total = 0
    for stem, (book, expected, blob, sha) in FILES.items():
        f = args.quelle / f"{stem}.lat"
        if not f.exists():
            if not args.laden:
                sys.exit(f"ERROR: {f} fehlt (--laden)")
            f.write_bytes(urllib.request.urlopen(RAW.format(blob), timeout=60).read())
        raw = f.read_bytes()
        got = (hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest(), hashlib.sha256(raw).hexdigest())
        if got != (blob, sha):
            sys.exit(f"ERROR: {f.name} hat Git-Hash und SHA-256 {got}, erwartet {(blob, sha)}")
        verses, layout, headings, preface, prev = {}, {}, [], {}, (0, 0)
        for line in raw.decode("cp1252").split("\r\n"):
            if not line:
                continue
            m = re.fullmatch(r"(\d+):(\d+) (.+)", line)
            if not m:
                sys.exit(f"ERROR: {f.name}: unerwartete Zeile {line[:60]!r}")
            c, v = int(m[1]), int(m[2])
            if (c, v) not in ((prev[0], prev[1] + 1), (prev[0] + 1, 1)):
                sys.exit(f"ERROR: {f.name}: {c}:{v} folgt auf {prev}")
            prev, ref = (c, v), f"{book}.{c}.{v}"
            refs.parse(ref)
            parts = split_verse(m[3])
            if rebuild(*parts) != re.sub(r"\s", "", m[3]):
                sys.exit(f"ERROR: {ref}: Gegenprobe gescheitert")
            pre, verses[ref], marks, heads = parts
            if pre is not None:
                preface[ref] = clean(pre)
            if marks:
                layout[ref] = " ".join(f"{n}{x}" for n, x in marks)
            headings += [{"ref": ref, "before_word": n, "text": clean(h)} for n, h in heads]
        if len(verses) != expected:
            sys.exit(f"ERROR: {f.name}: {len(verses)} Verse, erwartet {expected}")
        out = args.ziel / f"VULCLEM-{book}.json"
        old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
        n_words = sum(words(t) for t in [*verses.values(), *preface.values()])
        rec = {"id": f"VULCLEM-{book}", "type": "witness_transcription", "status": "imported_unreviewed",
               "tags": ["TAG-TEXT-CRITICISM"], "edition": "ED-VULCLEM", "bibliographic_source": "SRC-VULGATA-CLEMENTINA",
               "language": "lat", "versification": "Vulgata (Clementina)",
               "encoding": "Ausgabentext mit Zeichensetzung, j und æ/œ wie in der Quelle",
               "verse_count": len(verses), "word_count": n_words,
               "source": {"url": URL, "path": f.name, "upstream_commit": COMMIT, "sha256": sha,
                          "license": "gemeinfrei (public domain)", "license_url": WEBSITE,
                          "attribution": "Clementine Vulgate Project (Clementine Text Project), Biblia Sacra Vulgatæ editionis, "
                                         "Sixti V Pontificis Maximi jussu recognita et edita (1598), nach Colunga/Turrado 1946",
                          "origin_de": "Repository clementinetextproject/text bei Bitbucket, dort gelöscht; hier aus dem Archiv "
                                       "Software Heritage.",
                          "changes_de": "Gliederungszeichen, Beischriften und Vorreden in eigene Felder verschoben, Leerschlag vor "
                                        ": ; ? ! entfernt, Zeichencode nach UTF-8.",
                          "imported_at": (old.get("source") or {}).get("imported_at") or datetime.date.today().isoformat()},
               "verification_de": "Vollständig gegen die Quelldatei zurückgerechnet; nicht an einer gedruckten Ausgabe geprüft."}
        if book in NOTES:
            rec["note_de"] = NOTES[book]
        if preface:
            rec["prefatory_text"] = preface
        if headings:
            rec["headings"] = headings
        if layout:
            rec["layout_marks"] = layout
        rec["verses"] = verses
        out.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        total += len(verses)
        print(f"{book:4}{prev[0]:4} Kapitel {len(verses):5} Verse {n_words:6} Wörter  Beischriften {len(headings):3}"
              f"  Vorrede {'ja' if preface else 'nein'}")
    print(f"PASS: {len(FILES)} Bücher, {total} Verse")


if __name__ == "__main__":
    main()
