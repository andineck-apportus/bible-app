# Züritüütsch: Schreibung, Formen, Wortwahl

Verbindliche Regeln für alle Züritüütsch-Texte der App: Bibeltext (Übersetzungsschicht `gsw-u-sd-chzh`), Titel,
Zusammenfassungen, Studieninhalte, Bildworte. Festgelegt am 2026-11-21 (KI-Entwurf, Claude, nach Entscheiden von
Andi Neck). Nicht von Mundart-Fachleuten geprüft.

Geprüft wird mit `scripts/mundart.py` (Regeln und Wortliste unten als Daten); `python3 scripts/mundart.py` zeigt die
Abweichungen je Buch.

## Grundlagen

- **Heinz Gallmann: Zürichdeutsches Wörterbuch**, 3., überarbeitete Auflage, Verlag NZZ. Einleitung Kap. 5
  (Lautsystem, Schreibung) und Kap. 6 (Abriss Grammatik) sowie Wörterbuchteil. Massgeblich für **Wortformen,
  Lautung, Grammatik und Wortschatz**.
- **Daniela Zimmermann: Empfehlungen für die zürichdeutsche Schreibung** (Merkblatt Radio SRF). Massgeblich für die
  **Buchstaben**: Schreibung nahe am Hochdeutschen, wie man heute Mundart schreibt.
- Zum Vergleich (nicht als Vorlage, nichts übernommen): Emil Weber, «s Nöi Teschtamänt Züritüütsch»; Josua Boesch,
  «s Johannes-Evangeelium Züritüütsch»; Viktor Schobinger, Zürichdeutsche Kurzgrammatik.

Die Bücher liegen als Fotos bei Andi (nicht im Repository, urheberrechtlich geschützt). Hier stehen nur die
abgeleiteten Regeln in eigenen Worten.

**Entscheide (Andi, 2026-11-21):** Schreiben, wie man heute Mundart schreibt, einfach und gut lesbar: keine
Sonderzeichen ausser ä, ö, ü; `ei` und Dehnungs-h wie im Hochdeutschen (nicht Gallmanns `äi`, `Jaar`); «Mänsch»
(nicht «Mäntsch»). Gallmanns lautnahe Dieth-Schreibung bestimmt also nicht die Buchstaben, wohl aber, welches Wort und
welche Form gilt.

**Im Zweifel** (Andi, 2026-11-21): so, wie man heute schreibt, nach der SRF-Regel nahe am Hochdeutschen (z. B.
`damit`, `Tempel`, `Erde`, `wieso`). Gallmanns Formen gelten für die häufigen Grundwörter (`hät`, `gää`, `gaat`,
`Dänn`, `öis`), nicht für jede seltene Lautung.

## 1 Schreibung

1. **Buchstaben:** nur a–z, ä, ö, ü. Kein è, é, ò, ù, ì, keine Unterstreichung. Gross- und Kleinschreibung wie im
   Hochdeutschen (Nomen gross). Die Anrede Gottes «du» klein.
2. **Lange Vokale doppelt, wo das Hochdeutsche keine Hilfe gibt:** wo hochdeutsch `au`, `ei`, `eu` steht, die
   Mundart aber einen langen Einzellaut hat: `Huus`, `Muur`, `Ziit`, `schriibe`, `Lüüt`, `tüür`, `Chrüüz`. Ebenso
   bei mundarteigenen Längen, die das Hochdeutsche nicht hat: `gaa`, `staa`, `choo`, `überchoo`, `gsii`, `haa`, `laa`,
   `nüüt`, `Aafang`, `Fiind`, `Füür`.
3. **Sonst wie im Hochdeutschen:** Dehnungs-h und Doppelvokale nach hochdeutschem Vorbild, auch wenn kurz gesprochen:
   `ihm`, `ihn`, `ohni`, `Jahr`, `mehr`/`meh`, `gseh`, `Lehrer`, `wahr`, `Wahrheit`, `fehlt`, `Sohn`, `Söhn`. Bei
   einsilbigen Verben mit langem Vokal ebenfalls h: `gseh`, `gscheh`, `zieh`, `näh`. Hat das Hochdeutsche denselben
   langen Vokal ohne Zeichen, einfach schreiben: `Brot`, `Tür`, `Rat`, `Tag`, `Abig`, `Schlaf`, `Lüge`, `Ehe`, `Veh`,
   `Thron`, `Chlag`, `chlage`, `schön`, `bös`, `höch`, `nöch` (nicht «Broot», «Tüür», «Raat», «Taag», «Aabig», «schöön», «nööch»).
4. **`ei`, `au`, `öi`:** Der Zürcher ei-Laut wird `ei` geschrieben (`zwei`, `gseit`, `Geischt`, `heilig`, `kei`).
   `au` bleibt (`Frau`, `Baum`, `glaube`), `öi` bleibt (`nöi`, `Fröid`, `Höi`).
5. **`ie`, `ue`, `üe` nur für Zwielaute:** `lieb`, `Liecht`, `Chrieg`, `guet`, `Bluet`, `Brüeder`, `früe`. Nie `ie`
   für ein langes i: `wider` (nicht «wieder»), `vil` (nicht «viel»), `spile`.
6. **e oder ä:** `ä`, wo ä gesprochen wird und das Hochdeutsche e oder ä hat (`Mänsch`, `Wält`, `Läbe`, `läse`,
   `schlächt`, `Bärg`, `wäg`). Gallmanns offenes `è`: `e`, wo das Hochdeutsche e hat (`Herr`, `Herz`, `Erde`, `Ernte`,
   `gern`, `sterbe`, `fertig`, `merke`); `ä` nur in den häufigen Grundwörtern, wo das heute allgemein so geschrieben
   wird: `dä`, `däm`, `wär`, `wäm`, `gää`, `wärde`, `här`. Das unbetonte e (Schwa) immer `e` (`säge`, `luege`).
7. **sp, st:** am Wort- und Stammanfang wie im Hochdeutschen (`Stei`, `Stimm`, `spile`, `verstaa`); im Wortinnern und
   am Ende `scht`, `schp` (`Geischt`, `Prieschter`, `fescht`, `Fänschter`).
8. **k und ch:** `ch`, wo ch gesprochen wird (`Chind`, `chunnt`, `Chrüüz`, `Chile`); `k`/`ck` wie im Hochdeutschen,
   wo kch gesprochen wird; `gg`, wo ein weiches k gesprochen wird (`Schnägg`, `Schoggi`). Also `Chönig`, `Chnächt`,
   `Chrankheit` (nicht «König», «Knecht»).
9. **Mitlaute** (b, p, d, t, m, n, l, r): wie im Hochdeutschen, auch wenn anders gesprochen. Doppelmitlaut im
   Wortinnern nach Hochdeutsch (`Sunne`, `Himmel`, `alli`), nie am Wortanfang.
10. **Partizip:** kein `gg-` oder `gch-` für die Vorsilbe ge-: `gange`, `gää`, `gässe`, `kauft`, `bracht`, `treit`
    (nicht «ggange», «ggää», «ggässe», «gchauft», «praacht»). Verben, die in der Mundart mit ch anfangen, behalten es
    nach g-: `gchrüüziget`, `umgchehrt`, `gchochet`, `aagchündet`; einzige Ausnahme ist `kauft`
    (Merkblatt-Beispiel, allgemein üblich). `verchauft` behält sein ch wie `verchaufe`, weil keine Vorsilbe ge-
    dazukommt (so der ganze Bestand; festgehalten 2026-12-27, muttersprachlich nicht geprüft).
11. **Wortgrenzen und Apostroph:** Wörter getrennt schreiben, auch Einbuchstabenwörter: `s Wort`, `d Frau`, `i de
    Wält`, `hät s gseh`, `z Jerusalem`. Kein Apostroph (`s Huus`, nicht «'s Huus»). Zusammen nur, was nicht mehr zu
    trennen ist: `gömmer`, `wämmer`, `hämmer`, `simmer`; sonst getrennt: `sind s`, `soll s`, `isch s` (nicht «sinds»).
12. **Gleit-n:** nach `wo`, `wie`, `zue`, `cha` vor `er`, `es`, `em`, `en` (Fürwort oder Artikel) ans Wort davor:
    `won er`, `won en Maa`, `wien es Chind`, `zuen em`, `chan er`. Nicht vor anderen Wörtern (`wie si`, `wie alli`, `wie imene`, `wie s`); vor `ich` nur `chan ich` (und `bin ich`).
13. **Endung -ung** wird `-ig`: `Wohnig`, `Beerdigig`, `Chrüüzigig`, `Ussag`, `Überliferig` (nicht «-ung»).

## 2 Formen (nach Gallmann, Kap. 6)

**Artikel:** `de Maa`, `d Frau`, `s Chind`; Dativ `em Maa`, `de Frau`, `em Chind`; Plural `d Manne`, Dativ `de
Manne`. Unbestimmt `en Maa`, `e Frau` (vor Vokal `en`: `en alti Frau`, `en Antwort`), `es Chind`; Dativ `eme Maa`, `ere Frau`, `eme Chind`. Zusammengezogen: `vom`,
`im`, `am`, `ufem`, `bim`, `zum`, `zur`; `amene`, `imene`, `vomene`, `zumene`.
Nach `mit`, `uf`, `us`, `bi` bleibt der unbestimmte Artikel getrennt (`mit eme Maa`, `uf eme Bärg`), vor weiblichen
Nomen immer (`vo ere Frau`, `i ere Stadt`; so überwiegend im Bestand, festgehalten 2026-12-28 aus 3. Mose, muttersprachlich
nicht geprüft).

**Adjektiv:** nach bestimmtem Artikel schwach (`de guet Maa`, `di schön Frau`, `s lieb Chind`, Dativ `em guete
Maa`), nach unbestimmtem stark (`en guete Maa`, `e gueti Frau`, `es chliises Chind`). Steigerung `schöner`,
`am schönschte`; `guet – besser – bescht`, `vil – meh – am meischte`.

**Persönliche Fürwörter** (betont / unbetont):

| | Nominativ | Dativ | Akkusativ |
|---|---|---|---|
| ich | ich / i | mir / mer | mich / mi |
| du | du / de | dir / der | dich / di |
| er | er | ihm / em | ihn / en |
| sie (Einzahl) | si | ire / ere | si |
| es | es / s | ihm / em | es / s |
| wir | mir / mer | öis | öis |
| ihr | ir / er | öi | öi |
| sie (Mehrzahl) | si | ine / ene | si |

- `öis`, `öise`, `öisi` (nicht «üs», «üse»; `üüs` ist nur nördliches Weinland).
- Besitz: `min`, `din`, `sin`, `mini`, `dini`, `sini`; `öise`,
  `öisi`, `öises`; `öie`, `öii`; `ire`, `iri`, `ires`. Dativ `minere`, `sinere`.
- Höflichkeitsform `Si` (3. Person Mehrzahl), nicht «Ir».
- Hinweisend: `dä`, `die`, `das` (betont `dää`, `daas` nur zur Betonung).
- Fragend: `wär`, `wäm`, `was`, `wele`, `weli`, `weles`.
- **Bezugswort immer `wo`:** `de Maa, wo chunnt`; `d Frau, wo mer gseh händ`; mit Fall: `de Maa, won em s Huus
  ghört` bzw. `de Maa, wo s Huus vo ihm isch`. Nie «der», «die», «welcher» als Relativpronomen.
- **Bezugssatz nur, wenn klar ist, wer handelt** (2026-12-28, aus 2. Thessalonicher): `wo` zeigt keinen Fall an. Kann der Satz
  auf zwei Arten verstanden werden («de Gsetzlos, wo de Herr Jesus töte wird»: Wer tötet wen?), steht ein Hauptsatz:
  `de Herr Jesus wird en töte`.
- **Wer fragt, steht vor der Frage** (2026-12-28, aus Hebräer): `De Verfasser fröget: Zu welem vo de Ängel hät Gott je
  gseit …?`, nicht mitten in der Frage («Zu welem, fröget de Verfasser, hät Gott …?»).
- Unbestimmt: `öpper` (jemand), `öppis` (etwas), `niemer` (niemand), `nüüt` (nichts), `mänge`, `jede`, `alli`,
  `es paar`, `me` (man), `kein Maa`, `kei Frau`, `keis Huus` (siehe Entscheide vom 31.12.2026).

**Zahlen:** `eis`, `zwei`, `drü`, `vier`, `föif`; vor Nomen unveränderlich `zwei Manne`, `zwei Fraue`, `zwei Chind`.
Ordnungszahl `erscht`, `zweit`, `dritt`. Nach Zahl Einzahl bei Massen: `zwei Glas Wii`, `drü Jahr`.

**Verb:**
- **Kein Präteritum.** Vergangenes im Perfekt: `er isch choo`, `si händ gseit`. Formen wie «war», «hatte», «kam»,
  «sagte», «ging» kommen im Mundarttext nicht vor. Vorvergangenheit (Doppelperfekt) sparsam: `won er choo gsii
  isch`.
- Perfekt mit `sii` auch bei `staa`, `sitze`, `ligge`: `er isch gstande`, `si isch gsässe`, `es isch gläge`.
- Mehrzahl Gegenwart auf `-ed` (alle drei Personen gleich): `mir mached`, `ir mached`, `si mached`; Kurzverben `händ`,
  `sind`, `gönd`, `stönd`, `chömed`, `gänd`, `nämed`, `lönd`, `tüend`, `wänd`, `chönd`, `müend`, `söled`, `dörfed`,
  `wüssed`.
- Häufige Verben: `gaa` (gaat, gönd, gange), `staa` (staat, stönd, gstande), `choo` (chunnt, chömed, choo), `haa` (hät,
  händ, ghaa), `sii` (isch, sind, gsii), `tue` (tuet, tüend, taa), `gää` (git, gänd, gää), `näh` (nimmt, nämed, gnoo),
  `laa` (laat, lönd, glaa), `säge` (seit, säged, gseit), `gseh` (gseht, gsehnd, gseh), `wärde` (wird, wärded, worde),
  `chöne` (cha, chönd), `wele` (wott, wänd), `müese` (mues, müend; nicht «müesse»), `söle` (söll, söled), `dörfe` (darf, dörfed),
  `wüsse` (weiss, wüssed, gwüsst).
- `trete`, `uftrete`, `füretrete`: Grundform und Gegenwart mit `e` (`si treted uuf`, `si lönd Züüge la uftrete`), nur das
  Mittelwort mit `ä` (`er isch ufträtte`). Nach `la` und `z` steht die Grundform.
- **Zukunft** meist im Präsens mit Zeitangabe (`er chunnt bald`, `dänn gsehnd er`); `wärde` + Infinitiv nur für
  Vermutung oder wo der Urtext das Künftige betont und es sonst unklar bliebe.
- **Passiv** sparsam; die Mundart zieht das Aktiv vor (`me hät en …`). Beim göttlichen Passiv des Urtexts (Gott als
  verschwiegener Täter) bleibt das Passiv (`si wärded tröschtet`), damit nichts hineingedeutet wird.
- **Konjunktiv:** indirekte Rede `er seig`, `si hebed`, `es gäb`; Unwirkliches `wär`, `hett`, `chäm`, `gieng`, sonst
  `würd` + Infinitiv.
- **Infinitiv:** `go` und `cho` bei Bewegung (`er gaat go bätte`, `si chömed cho luege`); `z` statt «zu» (`er hät
  aagfange z rede`); kein «um zu», sondern `zum` oder `damit`.
- Fusionen schreiben wie gesprochen und üblich: `hät s`, `isch es`, `gömmer`, `wämmer`.

**Kein Genitiv** (ausser in festen Wendungen): `s Huus vo mim Vatter` oder `em Vatter sis Huus`, `s Riich vo Gott`,
nicht «des Vaters», «Gottes Riich». In Namen von Personen und festen Begriffen ist `Gottes` zulässig, wo es ein
Eigenname ist (z. B. Buchtitel); im Bibeltext nicht.

**Weitere Festlegungen (Neuübersetzung 2026-11-21, aus allen Büchern zusammengeführt):**
- Fürwörter: `öi`, `öie`, `öii` (nicht «eu», «eui»); Dativ der Besitzwörter `minere`, `irere`, `öiere`, `öiem`;
  Mehrzahl `ire`, `öise` (nicht «irne», «öisne»); bei `öie` Dativ Mehrzahl `öine` (`vo öine Füess`; so im ganzen Bibeltext, festgehalten am 2026-12-27, muttersprachlich nicht geprüft); Fragewort und verallgemeinerndes `wär`; `me` für «man», `mer` nur für
  «wir»/«mir»; `niemer`, Dativ `niemerem`; `alli` (nicht «ali»).
- Zahlen: `zwei` für alle Geschlechter (nicht «zwee», «zwo»), `drü`, `drümal`, `drühundert`, `föif`, `zäh`, `vierzäh`,
  `füfzäh`, `zähtuusig`; Zahlen im Dativ unverändert (`zwei vo ine`).
- Nomen: `Manne` (Mehrzahl von Maa), `Brüeder` (Ein- und Mehrzahl), `Schriftglehrte` (mit Artikel) / `Schriftglehrti`,
  `Hüüchler`, `Fiind`, `Chönig`, `Tempel`, `Erde`, `Ernte`, `Herz`, `Brot`, `Lohn`, `Himmel`, `Himmelriich`.
- Verben: `damit` (nicht «demit»); `bracht`, `ghaa`, `überchoo`; `han` (ich habe) und `haa` (haben); `wele`, `söle`
  (nicht «welle», «sölle»); `chönnt`, `chönnted`; Mehrzahl auf `-ed` auch im Konjunktiv (`seiged`, `wüssed`); indirekte
  Rede `er seig`, `si seiged`, `er heb`, `si hebed`, `er wärd`; `wieso` (nicht «werum»); `zum` + Infinitiv ohne `z`
  (`zum s Gsetz ufhebe`); nach Bewegung Absicht mit `go` (`isch ine gange, go öppis hole`).
- Zukunft mit `wärde` bleibt, wo eine Lesart sich nur in der Zeitform unterscheidet oder der Urtext das Künftige
  betont; sonst Präsens. Passiv bleibt beim göttlichen Passiv und wo eine Lesart sonst nicht unterscheidbar wäre; sonst
  Aktiv mit `me`.
- Matthäus: βασιλεία τῶν οὐρανῶν `s Himmelriich`; Erfüllungsformel `damit sich erfüllt, was (vom Herr) dur de Prophet …
  gseit worde isch`.

**Festlegungen Runde 3 (2026-11-21, aus den Rückmeldungen aller Bereiche):**
- Länge: Hat die Mundart einen anderen Vokal als das Hochdeutsche, die Länge aber dieselbe, einfach schreiben:
  `spät`, `spöter`, `fröge`, `höch`, `nöch`, `schön`. Langes i, das hochdeutsch `ie` geschrieben wird, als `ii`
  (`Ziil`, `Spiil` als Nomen), kurzes als `i` (`spile`, `wider`, `vil`). `leer` (nicht «läär»), `Häggli`, `eher`.
- Dehnungs-h auch bei Verben auf -h: `dräht`, `umdräht`, `chräht`, `gchräht` (nicht «dräit», «chräit»); `chehrt`.
- Vorsilben `us-`, `uf-` kurz (`usliefere` nicht, sondern `uslifere`; `Ufstand`, `Ussag`); allein stehende betonte
  Partikel `uus`, `uuf`, `voruus` (`er schlüüsst si uus`).
- `säie`, Partizip `gsäit` (gesät; nicht «gsät»), `gseit` (gesagt).
- `öi` in Mundartwörtern (`nöi`, `nöii`, `tröi`, `Fröid`, `fröie`); in gelehrten Wörtern bleibt `eu` (`verleugne`,
  `Betreuig`).
- 1. Person Einzahl auf -e (`ich säge`, `ich mache`; aber `ich gaa`, `ich chume`, `ich han`); `ich wird`. Konjunktiv I
  ausser `seig`/`heb`/`wärd` mit -i erlaubt (`er chömi`, `er wüssi`); Mehrzahl immer -ed, nie -id.
- Dativ vor Personennamen `em` (`em Titus`), nicht «am»; `däm` (nicht «dem») als hinweisendes Wort;
  weibliches `kei` auch vor Vokal (`kei Antwort`).
- `cho` nur vor Infinitiv (`cho luege`), sonst `choo`.
- Wortschatz: `Chile` (nicht «Chilche»), `Volk`, `Ängel`, `Frömd`, `Chnü`, `chnüle`, `Stern`, `Fäscht` (Fest) /
  `fescht` (fest), `Zahn`/`Zäh` (Zähne), `zäh` (zehn), `Wortluut`, `ränned`, `Umkehr`.

**Festlegungen Runde 4 (2026-11-21, Angleichung zwischen den Büchern):**
- `vorus-` in Zusammensetzungen kurz wie jede Vorsilbe (`vorussetze`, `Vorussag`, `vorusgseit`); allein `voruus`.
- Hochdeutsches `ie` in Lehn- und Fachwörtern bleibt (`Sieg`, `Siegel`, `Gier`, `Trieb`, `Papier`, `-iere`); gelehrte
  `eu`-Wörter bleiben (`ungeheuer`, `beteuere`). Vor `ich` stehen `bin` und `chan` (`bin ich`, `chan ich`).
- Einheitlich: `Züügnis`, `züüge` (eu → üü, Regel 1.2), `elei`, `deet`, `fürchte`, `gfürchtet`, `verrisse`,
  `umchehre`, `umgchehrt`, `chrähe`, `ernidrige`, `aagchündet`, `Stern`.
- Werktitel und wörtliche fremdsprachige Zitate bleiben in ihrer Sprache und Schreibung.
- `am` bleibt, wo es `a` + `em` ist (`Brief am Titus`, `am Jona handle`); reiner Dativ vor Namen `em`. Nomen auf -kehr mit
  k wie `Umkehr` (`Heimkehr`, `Rückkehr`); Adjektiv zu Chile `chirchlich`. Nachgestellte betonte Partikel lang (`vo deet
  uus`). Kein Gleit-n nach Verben ausser `cha` vor er/es/em/en.

**Festlegungen aus 2. Mose (2026-12-28, nach dem überwiegenden Gebrauch im Bestand; muttersprachlich nicht geprüft):**
- **Richtungswörter vor dem Verb:** `ine` (hinein) getrennt (`ine gaa`, `ine stelle`, `ine schütte`); `use-`, `ufe-`, `abe-`, `häre-`,
  `zrugg-` zusammen (`usegaa`, `ufestiige`, `häretrete`, `zruggchoo`).
  Gilt für jedes Verb (`ine choo`, `ine gange`, `ine z gaa`), nicht für `inenand` (Abgleich 2026-12-28).
- **Sächliches Adjektiv nach `s` ohne -e:** `s heilig Salböl`, `s bitter Wasser`, `s ganz Volk`, `s gosse Chalb` (nicht «s heilige
  Salböl»).
- **`wo s` und `won es`:** `wo s` beim Fürwort (`wo s gseh hät`), `won es` nur vor dem unbestimmten Artikel (`won es Chind`).
- Einheitlich: `schwär`, `stärcher`/`Sterchi`, `Fehler`, `Befehl`, `Biispil`, `Läsart`, `rächne`, `Wiirauch`, `Bärg`.
- צִוָּה mit Infinitiv: `wo JHWH befohle hät z mache` (nicht «zum Mache befohle hät»).

**Abgleich über alle Bücher (2026-12-28, aus den Regeln oben abgeleitet; muttersprachlich nicht geprüft):**
- **`bliibe` und `blibe`:** Grundform mit langem i (`er wott bliibe`), Partizip mit kurzem (`er isch blibe`), wie `schriibe` und `gschribe`.
- **Zusammengezogen auch** `as` (an das) und `is` (in das): `as Land`, `is Huus` (nicht «a s», «i s»).
- **`will`** gibt es nicht: Verb `wott` (`er wott`), Bindewort `wil` (weil). **`bi`** ohne n (`ich bi`, `wär ich bi`), nur vor `ich` mit (`bin ich`).
- **Mehrzahl mit ä wie im Hochdeutschen:** `Gäscht`, `Gräber`. `Brüeder` für Ein- und Mehrzahl.
- Weitere Einzelformen: `Reihe`, `Reihefolg`, `Chönig`, `eher`, `Furcht`, `Makedonie`, `staa`, `si ligged`, `si baued`, Mehrzahl `Chönige`.

Diese Formen meldet und ersetzt `scripts/mundart.py`; `scripts/authoring/mundart_angleichen.py` wendet sie auf den ganzen Bestand samt
Wortzuordnung und Quellen an. Ohne Angabe ist das ein Probelauf, der nichts schreibt (`--zeige` listet jeden geänderten Vers vorher und nachher). Geschrieben wird
nur so, und erst, wenn jede Fundstelle im Satz angesehen ist:

```
BIBLE_REVISION_DATE=JJJJ-MM-TT BIBLE_REVISION_REASON="…" python3 scripts/authoring/mundart_angleichen.py --schreibe
```

### Festlegungen aus dem Vergleich mit echten Texten (2026-12-28)

Massstab für Wörter, zu denen die Regeln oben nichts sagen oder die im Bestand verschieden geschrieben waren (Anregung Andi Neck: «echt geschriebene Blogs, Kolumnen»):
Zuerst zählt, was Leute aus dem Raum Zürich heute schreiben, danach die einheitliche Form in unseren Büchern. Gezählt wird, **in wie vielen Texten** eine Form
steht, nicht wie oft. Aus den Texten wird nichts übernommen. Muttersprachlich geprüft ist die Liste nicht.

- **Verglichen:** 327 Artikel «uf Züritüütsch» der [Alemannischen Wikipedia](https://als.wikipedia.org/wiki/Kategorie:Artikel_uf_Züritüütsch) (rund 250 000 Wörter),
  zwei Reiseblogs, die [Predigt zum Bibelsonntag 2017 in Rorbas](https://www.die-bibel.ch/wp-content/uploads/2018/07/Dialektpredigt_Bibelsonntag_2017.pdf), die
  [Leseprobe von Josua Boeschs Johannesevangelium](https://www.tvz-verlag.ch/_files_media/leseproben/9783290184803.pdf), Texte von
  [Walter Hegetschweiler](https://mundartforum.ch/hegetschweiler/) und das [Slängikon von zuri.net](https://zuri.net/de/zurich/sl%C3%A4ngikon-smalltalk.htm).
- **Grenzen:** Aktuelle Blogs und Kolumnen aus Zürich fanden sich kaum; bei den Reiseblogs ist die Herkunft nicht belegt, die Wikipedia schreibt eher traditionell.

| Wort | Form | Begründung |
|---|---|---|
| nur | `nur` (`nöd nur mini Füess`) | Andi Neck 2026-12-28; so auch die Blogs und Hegetschweiler. `nume` ist ebenfalls richtig, `nu` in echten Texten häufig (auch `nöd nu`); eine Regel nach dem folgenden Laut zeigt sich nicht. Damit der Text einheitlich ist, steht überall `nur`. Das Nomen bleibt: `im Nu`. |
| Gebet, beten | `s Gebät`, `bätte` | Andi Neck 2026-12-28. Boesch schreibt `Gebätt`; mehr Belege fanden sich nicht. |
| dort | `deet` (`deet ane`, `deethii`) | Andi Neck 2026-12-28. Wikipedia: `deet` in 128 Artikeln, `det` in 15, `dört` in einem; ein Reiseblog immer `det`. |
| bin ich, kann ich | `bin ich`, `chan ich` | `bin ich`: Andi Neck 2026-12-28; wenige Belege, aber alle mit n. `chan ich` ebenso, damit beides gleich geht. Sonst ohne n: `ich bi` (die Blogs schreiben auch `ich bin`), `ich cha`. |
| morgen (Tag) | `morn` | Andi Neck 2026-12-28; Reiseblog und Slängikon, `moorn` nirgends |
| klagen | `chlage`, `aachlage`, `verchlage`, `Chlag`, `Aachlag`, `Totechlag` | fast überall im Bestand so (29.12.2026); `beklage` bleibt |
| zugrunde | `zgrund gaa`, `zgrund richte` | ein Wort, wie `zgrund` an 51 von 55 Stellen |
| legen | `legge`, `er leit`, `gleit` | einheitlich in den Vergleichstexten (`ablegge`, `feschtlegge` ebenso); `belege`, `pflege` bleiben |
| dreissig | `driissg` | langes i, wie `drii` |
| nicht mehr | `nüme` | häufiger als `nümme` |
| denken, deuten, deutlich | `dänke`, `düüte`, `düütlich` | mit d, so schon neun von zehn Stellen im Bestand |
| Kammer | `d Chammer`, Mehrzahl `d Chammere`; `Schatzchammer`, `Vorratschammere` | Einzahl ohne -e, auch in Zusammensetzungen |
| Fest | `s Fäscht`, `Wuchefäscht`, `Fäschtmahl`, `Fäschttag` | mit ä, auch in Zusammensetzungen; `fescht` ist nur das Eigenschaftswort (fest, hart) |
| fehlen | `es fehlt`, `verfehlt` | mit h wie im Hochdeutschen; `gfalle` und `fallt` gehören zu «fallen» |
| tragen | `er treit`, `treit` (getragen) | nicht `träit`; ebenso `ertreit` |
| Schwieger- | `Schwiegervatter`, `Schwiegermueter`, `Schwiegersohn` | mit ie, die Grundwörter wie sonst (`Vatter`, `Mueter`) |
| mitten, neben, zuerst | `zmitzt`, `näbed`, `zerscht` | eine Form im ganzen Bestand; `zeerscht` steht in der Wikipedia häufiger, die Blogs schreiben `zerscht` |
| jagen, hüten nach | `nachejage`, `nachegjagt`, `nachhuet` | mit ch wie `nachane` |
| gehen, 1. Person | `ich gaa`, `gaan ich` | wie `ich staa`; nicht `ich gang` |
| entgegenkommen | `entgägechoo` | ein Wort, wie `zruggchoo` |
| Philister | `Philister` | Name ohne sch, anders als `Prieschter` |

**Vokal e oder ä** (aus der Mehrheit im Bestand und den Vergleichstexten): ä in `bräche`, `tränne`, `känne`, `rächne`, `sträng`, `eländ`, `volländet`, `befläckt`, `Schwärt`, `Talänt`;
e in `werfe`, `Schmerz`, `schnell`, `Quelle`, `Felse`, `sterbe`, `Befehl`, `Fundament`.

**Grundform und Mittelwort auseinanderhalten:** `trete` / `träte`, `häretrete` / `häreträtte`, `priise` / `prise`, `bliibe` / `blibe` (auch `zruggblibe`, `überblibe`).

**Weitere Formen:** `chume ich`, `imene` (nicht «in eme»), `i ere`, `vo ere`, `Ernte`, `Fiind`, `Fride`, `Rue`, `ruehig`, `Ruem`, `Mueter`, `Wohnig`, `Gschwür`, `voruus`, `eme` (nicht «emene»), `irere`, `mues`, `chöne`, `elei`, `dänn`.

**Name (Andi, 2026-11-21):** `Züritüütsch`, `tüütsch`, `Hochtüütsch` mit t (Gallmann; so heissen auch die Zürcher
Bibelausgaben von Weber und Boesch und Schobingers Grammatik). Fester Name, geht der Regel 1.9 vor.

**Verneinung:** `nöd` (betont `nööd`), doppelte Verneinung ist Mundart und erlaubt (`er hät nie nüüt gseit`).

**Aus Micha und Sacharja (2027-01-01):**
- `hört mit … uuf` heisst «hört auf zu …» (`si hört mit Rede uuf`). Für «endet mit» steht `am Schluss staat …`; `hört s Buech uuf` geht, wo klar vom Ende des Buchs die Rede ist.
- Ein Wunsch («er weise dich zurecht») steht mit `söll`: `JHWH söll dich zrächtwiise` ([[ZEC.3.2]]).
- Nach `mich` und `dich` als Objekt heisst der Relativsatz `dä, wo …` (`uf mich luege, dä, wo si durbohrt händ`, [[ZEC.12.10]]), damit er nicht am falschen Wort hängt.

### Entscheide vom 31.12.2026 (Andi Neck)

Zehn Formen standen im Bestand verschieden. Vorgelegt mit Satzbeispielen und einer Auszählung echter Texte (rund 300 000 Wörter, vor allem Alemannische
Wikipedia, dazu Blogs und eine Mundartausgabe des Blick; dieselben Texte wie oben, hier Wörter statt Texte gezählt):

| Form | nicht | Beispiel | echte Texte |
|---|---|---|---|
| `goldig` | guldig | de goldig Altar ([[EXO.40.26]]) | 13 : 0 |
| `findt` | findet | Und wänn er chunnt, findt er s gwüscht ([[LUK.11.25]]) | 45 : 24 |
| `erchläre`, `Erchlärig` | erkläre | s isch schwär z erchläre ([[HEB.5.11]]); aber `verkläre`, `Verklärig` | 24 : 9 |
| `eigeni`, `eigene`, `eigener` | eiget- | sini eigeni Lascht ([[GAL.6.5]]) | 37 : 6 |
| `söttig`, `söttigi`, `söttigs` | settig | es söttigs Chind ([[MAT.18.5]]) | 29 : 15 |
| `zuen em` | zu ihm | Si säged zuen em ([[MAT.20.33]]) | 3 : 0 |
| `gscheht` | gschiet | was gscheht dänn am dürre? ([[LUK.23.31]]) | kaum Belege |
| `sibte` | sibete | am sibte Tag ([[EXO.16.30]]); aber `sibetuusig` | kaum Belege |
| `befiehlt`, `befiehl!`, `empfiehlt` | befihlt, befilt | was JHWH öi befiehlt ([[NUM.9.8]]) | keine Belege |
| `ich gib`, `ich vergib` | ich gibe | Lueg, ich gib ihm min Bund ([[NUM.25.12]]) | 1 : 1 |

- **`eigen` gebeugt:** männlich `sin eigene Lohn`, weiblich `sini eigeni Stadt`, sächlich `sis eigene Huus`, aber nach `es` und `keis` `es eiges Grab`;
  Mehrzahl `di eigene Lüüt`. Das Nomen bleibt `Eigetum`; `eigentli` (nicht «eigetli»).
- **Betontes `zu ihm` bleibt:** am Satzanfang (`Zu ihm chömed ir`), vorangestellt (`und zu ihm seit er`), bei `ghöre` (`ghört dä nöd zu ihm`), nach `au`, vor
  `elei`, `sälber` und neben einem zweiten `zu` (`zu ihm und zu de Manne`), dazu `Also wänd mir zu ihm usegaa` ([[HEB.13.13]]).
- **Anrede an Gott:** `JHWH, du Gott vo Israel`, nicht «JHWH, de Gott vo Israel». Wo über Gott gesprochen wird, bleibt der Artikel.
- Ebenso, ohne eigene Vorlage: `achzg` auch in Zusammensetzungen (`achzgtuusig`).
- **Weiblicher Artikel vor Vokal `en`:** `en einzigi Stund` ([[MAT.26.40]]), `en Antwort`, `en Abgab`, `als en Ornig`, auch nach `wo`, `wie`, `cha` mit Gleit-n
  (`won en Abgab`, `wien en Überschrift`). Vor Konsonant bleibt `e gueti Frau`. Echte Texte: vor einem Adjektiv mit Vokal 48-mal `en`, 27-mal `e`. Im Bestand stand
  meist `e`; frühere Notizen in den Buchdateien, die «e» auch vor Vokal verlangen, gelten nicht mehr.
- **`kein`, `kei`, `keis` nach dem Geschlecht** (Andi Neck: «wichtig: kein Maa, nicht kei Maa»):

  | | Form | Beispiel |
  |---|---|---|
  | männlich Einzahl | `kein` | `kein Sohn` ([[2KI.4.14]]), `kein Chönig` ([[JDG.17.6]]) |
  | weiblich Einzahl, Mehrzahl | `kei` | `kei Pflanze` ([[GEN.2.5]]), `kei Götze` ([[LEV.26.1]]) |
  | sächlich Einzahl | `keis` | `keis Brot`, `keis Wasser` ([[1KI.13.9]]) |
  | allein stehend | `keine`, `keini`, `keis` | `händ si keis bi sich` ([[MRK.8.14]]) |
  | Wemfall | `keim`, `keinere`, Mehrzahl `keine` | `keim Mänsch`, `i keinere Handschrift` |

  Ein zitiertes Wort ist sächlich (`da staat keis «und»`). Lauten Einzahl und Mehrzahl gleich (`Stei`, `Chind`, `Zeiche`, `Züüge`, `Nachkomme`), entscheidet der
  Sinn nach dem Urtext: `kein Nachkomme hät er` ([[JOB.18.19]]), aber `kei Chind` für «keine Kinder» ([[JDG.13.2]]). Diese Wörter meldet das Prüfwerkzeug nicht; sie
  sind von Hand zu prüfen. Echte Texte: männlich rund 20-mal `kein` und 5-mal `kei`, sächlich 17-mal `keis` und 2-mal `kei`.
- **`rüefe` mit Wenfall:** `Gott hät de Mänsch grüeft` ([[GEN.3.9]]), `hät de Mose grüeft` ([[LEV.1.1]]), `du häsch mich grüeft` ([[1SA.3.5]]), nicht «hät em Mose grüeft».
  Im Bestand stand der Wenfall schon häufiger. Der Wemfall bleibt bei `zuerüefe` und `nacherüefe` (`rüeft em Volk zue`), nach einem Verhältniswort
  (`hinder em Bueb häre grüeft`) und bei `rüefe zu` (`ich rüefe zu dir`).

### Angleichung vom 1.1.2027

**Entscheid Andi Neck 2027-01-01: `Dunkelheit`, nicht «Fiischteri».** Das sagt heute niemand mehr. Gilt auch statt «Finschternis», in Lesetext, Wortzuordnung, Entscheiden, Zitaten,
Zusammenfassungen und Erklärtexten. «Sunnefinschternis» bleibt. Das Eigenschafts- und das Tätigkeitswort folgen seit v1.77: `dunkel`, `verdunklet` (unten).

Stehen im Urtext zwei Wörter für Dunkel nebeneinander, bleiben sie unterscheidbar, und gleiche Fügungen lauten gleich (Entscheid beim Vers):

| Urtext | Mundart | Beispiel |
|---|---|---|
| חֹשֶׁךְ, חֲשֵׁכָה, σκότος, σκοτία, ζόφος | `Dunkelheit` | `i Dunkelheit` ([[JOL.2.31]]), `s Liecht schiint i de Dunkelheit` ([[JHN.1.5]]) |
| אֹפֶל, אֲפֵלָה | `Dunkel`; unmittelbar neben חֹשֶׁךְ `tüüfs Dunkel` | `im Dunkel` ([[JOB.28.3]]), `vo de Dunkelheit und vom tüüfe Dunkel` ([[JOL.2.2]], [[ZEP.1.15]]) |
| עֲרָפֶל; γνόφος in [[HEB.12.18]], wo es um den Sinai geht | `dunkli Wolche` | `Wolche und dunkli Wolche` ([[PSA.97.2]]), [[DEU.4.11]] |

**Aus der [Mundartprüfung](MUNDARTPRUEFUNG-2027-01.md):** Formen, die einer geltenden Regel widersprachen oder im Bestand klar in der Minderheit waren. Über alle 66 Bücher angewendet,
geprüft mit `scripts/mundart.py`:

- **`zmitzt`** für «mitten», «mitts», «mitte»: `zmitzt under ine` ([[EZK.37.28]]). Das Nomen bleibt `Mitti`.
- **Richtungswörter vor dem Verb zusammen:** `ufegange`, `zruggchoo`, `usezgaa`, `fürechoo` (nicht «füürechoo»). Getrennt bleibt `ine gaa` (2. Mose, oben), nach einem Verhältniswort
  (`vor ine häre gange`, offen) und wo das Richtungswort den Satz eröffnet.
- **`uuf` und `uus` lang, wo sie allein stehen,** also am Satzende oder vor einem Satzzeichen: `Stand uuf!` ([[PSA.7.6]]), `vo deet uus` ([[DEU.4.29]]). Vor dem Verb im gleichen Wort kurz: `ufgstande`, `usgange`.
- **`darf` in der Aussage,** `dörf` nur in der abhängigen Möglichkeitsform: `me darf si nöd ässe` ([[LEV.19.23]]), aber `ich han de Chönig gfröget, öb ich dörf gaa` ([[NEH.13.6]]).
- **Männliches Adjektiv nach Besitzwort oder `kein` mit -e:** `din ganze Liib` ([[MAT.5.29]]), `öie himmlische Vatter` ([[MAT.6.26]]).
- **`Dä da`** als hinweisendes Fürwort: `Dä da isch au mit ihm gsii` ([[LUK.22.56]], nicht «De da»). **`am einte`**, nicht «am eint».
- **Kein Gleit-n bei `cha` vor Mitlaut:** `cha wohne` ([[1SA.27.5]]). Nur vor `ich`, `er`, `es`, `em`, `en`: `chan er`.
- **Dehnungs-h bei `fahre`:** `überegfahre`, `Gfahr`.
- **Mehrheitsformen:** `häb kei Angscht`, `gsündiget`, `Lügner`, `vo jedere Sünd`, `di Ältischte`, `grüesse`, `es röit mich`, `gfröit`, `Uchruut`.

### Sieben Formen (Entscheid Andi Neck 2027-01-01, v1.77)

Über alle 66 Bücher angewendet, in Lesetext, Wortzuordnung, Entscheiden, Lesarten, Zitaten, Zusammenfassungen und Erklärtexten; geprüft mit `scripts/mundart.py`.

| Form | nicht | Regel |
|---|---|---|
| `in öis`, `i mir` | i öis, in mir | nächste Tabelle |
| `nonig` | no nöd | für «noch nicht»: `Mini Ziit isch nonig da` ([[JHN.7.6]]) |
| `Liib` | Körper | auch in den Gesetzestexten: `de Huut vo sim Liib` ([[LEV.13.2]]); Mehrzahl `Liiber` ([[NEH.9.37]]). Zusammensetzungen (`Körperteil`) und `körperlich` in Erklärtexten bleiben |
| `dunkel`, `verdunklet`, `Verdunklig` | fiischter, finschter, verfiischteret | `isch … dunkel worde` ([[MRK.15.33]]), `im Dunkle` ([[LUK.12.3]]) |
| `säg ich` | säge ich | nur dieses Verb und nur in dieser Stellung: `Drum säg ich öi` ([[MAT.6.25]]), aber `ich säge` |
| `suscht` | susch | auch `umesuscht` |
| `du dörfsch` | du darfsch | `Du dörfsch si nöd haa` ([[MAT.14.4]]), aber `er darf` |

**`in` oder `i`:**

| `in` | `i` |
|---|---|
| vor persönlichen Fürwörtern mit Vokal: `in öis`, `in öi`, `in ihm`, `in ihn`, `in ine`, `in ire` (in ihr, [[PSA.87.5]]) | vor `mir`, `dir`, `sich`: `Bliibed i mir` ([[JHN.15.4]]) |
| vor dem unbestimmten Artikel `en`, `e`, `es`: `in es Buech` ([[REV.1.11]]) | vor Zahlen mit Konsonant: `i drü Täg` ([[MAT.26.61]]) |
| vor Namen und Hauptwörtern ohne Artikel, die mit Vokal anfangen: `in Israel`, `in Ägypte`, `in Ewigkeit` | vor Begleitern: `i irem`, `i ire Auge`, `i irere`, `i öisem`, `i öiem`, `i allem`, `i alli`, `i aller`, `i ere`, `i eim`, `i einere` |
| vor Namen mit Konsonant, wo es schon so stand: `in Juda`, `in Christus` | |
| für «in den»: `in Himmel`, `in Tempel` | |

**Anwendung des Entscheids** (Festlegung der leitenden Sitzung vom 1.1.2027, nicht im Wortlaut des Entscheids):
- Begleiter, die vereinzelt mit `in` standen, haben `i`: `i sim Name` ([[JHN.20.31]]), `i däm` ([[1JN.2.5]]), ebenso `i de Hof` ([[JHN.18.15]], «in de» 14-mal gegen rund 7800-mal «i de»).
- Alle Orts-, Volks- und Personennamen haben `in`, auch die vereinzelten mit `i`: `in Galatie` ([[GAL.1.2]]), `in Jakob` ([[NUM.23.21]]); ebenso `in Gott`, `in JHWH`, `in Jesus`.
- Unverändert: ein Name als neuer Name (`sin Name i Jojakim gänderet`, [[2KI.23.34]]) und Buchnamen mit Kapitel (`i Jesaja 40–55`), weil es auch `i [[ISA.40.1]]` heisst.
- **Gesicht und Blick:** «dunkel» passt dort nicht. Es heisst, was man heute sagt, mit dem Wortlaut des Urtexts im Entscheid beim Vers: `mis truurig Gsicht ablegge` ([[JOB.9.27]]), `Ich lueg öi nöd bös aa` ([[JER.3.12]]), `ganz bedrückt worde` ([[MRK.10.22]], wie [[GEN.40.7]]).
- **Zwei Dunkel-Wörter im Vers** bleiben unterscheidbar: `dunkel wird s für öi … de Tag verdunklet sich` ([[MIC.3.6]], חשׁך und קדר).
- **Eine andere Möglichkeit** beim Vers, die sonst gleich lauten würde wie der Lesetext, behält ihren Wortlaut: `De Liib`, andere Möglichkeit `De Körper` ([[1CO.6.13]]).

### Formen und Wendungen für die Neufassung (Entscheid Andi Neck 2027-01-01, dritte Runde)

Andi Neck hat 17 Vorschläge mit Satzbeispielen entschieden: «ja alle ausser 4 und 11. bei 4 ist tänn an sich nicht üblich. 11 [Übermuet] ist klarer». Dazu gehört, dass in den übrigen kleinen Schreibfragen die häufigere Form gilt.

**Wo das gilt** (Festlegung der leitenden Sitzung): in jedem Kapitel, das nach «Lesefluss zuerst» neu gefasst wird, samt Zitaten und Erklärtexten. Die übrigen Bücher werden nicht eigens vorher umgestellt; sie bekommen die Formen mit ihrer Neufassung. So wird kein Buch zweimal angefasst.

| Nr. | Form | nicht | Regel |
|---|---|---|---|
| 1 | `wien e Blueme`, `chan e Frau` | wie e, cha e | vor dem Artikel `e` wie vor `en` und `es` |
| 2 | `Was söled mer mache?` | Was söled mir mache? | unbetontes «wir» nach dem Verb und nach Bindewörtern (`damit mer`, `wänn mer`); betont und am Satzanfang `Mir`. «mir» für den Wemfall («gib mir») bleibt. Ebenso `wänd mer`, nicht `wämmer` |
| 3 | `Stroh` | Strau | |
| 4 | `Dröschplatz` | Tänn | nahe am Urtext, mit Erklärung im Kontext; siehe unten |
| 5 | `danket`, `dienet`, `gsalbet` | dankt, dient, gsalbt | Mittelwort: `hät ihm danket`. Das Nomen bleibt: `de Gsalbti`, `mini Gsalbte` |
| 6 | `wäge vile Sache` | vilne | Wemfall Mehrzahl |
| 7 | `gschänkt` | umesuscht | wenn «gratis» gemeint ist: `Gschänkt händ ir s überchoo, gschänkt gänd s wiiter!` ([[MAT.10.8]], [[ROM.3.24]]); `umesuscht` nur für «vergeblich» |
| 8 | `de Züüge` | de Züüg | Einzahl; «Züüg» ist das Zeug |
| 9 | `böige`, `sich böige` | büüge | für «beugen» ([[GEN.16.9]], [[PHP.2.10]]); `büüge` nur für «biegen» |
| 10 | `Bis mir gnädig!` | | Befehlsform von `sii`, bleibt ([[PSA.30.10]], [[LUK.18.13]]) |
| 11 | `de Übermuet vo dim Herz` | Hochmuet | זָדוֹן in [[OBA.1.3]] und [[JER.49.16]]; bleibt. An anderen Stellen bleibt `Hochmuet`, wo es schon steht |
| 12 | `dini Fründe` | d Manne, wo du mit ine im Fride gläbt häsch | [[OBA.1.7]], [[JER.38.22]], mit Entscheid beim Vers |
| 13 | `dänn JHWH hät s gseit` | hät gredt | Schlussformel ([[OBA.1.18]], [[ISA.22.25]], [[ISA.25.8]], [[JOL.3.8]]). Folgt die Rede erst: `dänn JHWH hät gseit: …` ([[ISA.1.2]]; Festlegung der leitenden Sitzung). Wo «reden» selbst das Thema ist, bleibt es ([[AMO.3.8]]) |
| 14 | `Was de Obadja gseh hät` | D Schau vom Obadja | Überschriften mit חָזוֹן: [[OBA.1.1]], [[ISA.1.1]], [[NAM.1.1]], [[2CH.32.32]], dem Satz angepasst |
| 15 | `de Tag vo JHWH isch nöch` | nöch isch de Tag vo JHWH | [[OBA.1.15]], [[JOL.1.15]], [[JOL.3.14]], [[ISA.13.6]], [[ZEP.1.7]] |
| 16 | `e verchehrti und verdrähti Generation` | chrummi | [[PHP.2.15]], [[DEU.32.5]]; mit Dehnungs-h wie `dräht` |
| 17 | `Truurgwand` | Sacktuech | das raue Gewand zum Trauern (שַׂק, σάκκος): `es Truurgwand aalegge`. «Sacktuech» hört man als Taschentuch. Wo ein Sack für Getreide gemeint ist, bleibt `Sack` |
| 18 | `d Fründe`, `mini Fründe`, `vo sine Fründe` | d Fründ | Mehrzahl mit -e; Einzahl `de Fründ`, `min Fründ`, `öise Fründ` |
| 19 | `Gott söll mich schwär strafe, wänn …` | So söll Gott mit mir mache, und no meh | Schwurformel, nach dem Sinn wie in [[RUT.1.17]]; siehe unten |
| 20 | `Jede, wo bittet, überchunnt nämli öppis.` | Dänn jede, wo bittet, … | begründendes «Dänn» am Satzanfang; siehe unten |
| 21 | `Aber ir söled …` | Ir aber söled … | «Aber» steht am Satzanfang, nicht nach dem Fürwort |
| 22 | `e chliini Münze` | en As, en Quadrans, es Lepton | nur die kleinsten Münzen; siehe unten |
| 23 | `öppe am nüüni`, `öppe am Mittag`, `öppe am drü` | um di dritt, sächst, nüünt Stund | Tageszeiten nach heutiger Uhr; siehe unten |
| 24 | `öppe föif Kilometer wiit`, `hundert Meter` | föifezwänzg oder driissg Stadie, zweihundert Elle | Längen und sicher bekannte Masse umgerechnet; siehe unten |
| 25 | `d Fülli`, `Hülle und Fülli` | d Füli | die Menge mit zwei L; `es Füli` nur für das junge Pferd |
| 26 | `s Gsicht vo de Elände` | vo de Eländ | Wemfall Mehrzahl ([[ISA.3.15]]); Einzahl im Wenfall bleibt `de Eländ` ([[PSA.10.9]]) |
| 27 | `laa mich dini Stimm la ghöre` | laa mich dini Stimm ghöre | beides ist richtig; in neuen Texten mit `la` |
| 28 | `mir gönd go jäte`, `mir gönd s go usriisse` | mir gönd s go jäte | `jäte` hat kein Objekt; `go` steht nach dem gebeugten Verb ([[MAT.13.28]]) |
| 29 | `Matrose` oder `Seelüüt` | | beides ist richtig; im selben Buch eines |
| 30 | `das cha nöd ich bestimme` | das chan ich nöd vergää | `vergää` nur für Schuld und Sünden; heisst δίδωμι «gewähren, zuteilen», der heutige Ausdruck ([[MRK.10.40]], [[MAT.20.23]]) |
| 31 | `s Wort wiitergää` | s Wort säge | λαλεῖν τὸν λόγον, «das Wort reden»: `Und er hät ine s Wort wiitergää` ([[MRK.2.2]], [[MRK.4.33]], [[PHP.1.14]]); «verkünden» und «lehren» behalten ihr eigenes Wort. Nur, wo «s Wort» die Botschaft ist, nicht in [[MRK.8.32]] |
| 32 | `um was ir im Gebät bitted` | um was ir bätted und bitted | «beten und bitten» für eine Sache ([[MRK.11.24]], [[MAT.21.22]]); ohne Sache bleiben beide Verben ([[PHP.4.6]]) |
| 33 | `wo de Mänschesohn dur ihn usgliferet wird` | wo dur ihn de Mänschesohn usgliferet wird | im Nebensatz steht, wer oder was betroffen ist, vor `dur ihn` ([[MRK.14.21]], [[MAT.26.24]], [[MAT.18.7]]) |
| 34 | `sich wundere` oder `stuune` | | θαυμάζω: bei Befremden `er hät sich gwunderet, dass d Lüüt nöd glaubt händ` ([[MRK.6.6]]), bei Bewunderung `alli händ gstuunt` ([[MRK.5.20]]); die Wahl folgt dem Zusammenhang |

**Geprüft** wird, was ohne Zusammenhang eindeutig ist, und nur in neu gefassten Kapiteln (Merkmal `neu_gefasst`); Erklärtexte zählen, sobald das ganze Buch neu gefasst ist. `buch_text.py` und der Validator melden es als Fehler. Ein wörtliches Zitat aus einem Kapitel, das noch nicht neu gefasst ist, behält dessen Form. `python3 scripts/mundart.py --neufassung <BUCH>` nennt dazu unter «ansehen» die Stellen, die ein Mensch oder eine Instanz beurteilen muss, vor allem «mir» für «wir» (Nr. 2, 7 und 9).

**Zu Nr. 18 und 19** (Entscheid Andi Neck 2027-01-01, nach der ersten Etappe): «Bei Freund oder Freunde. Ich finde Freunde gut mit E am Ende, also so wie es bisher war. Und bei Schwur, da folge ich deinem Rat, also deinem Vorschlag.» Die Schwurformel steht auch in [[1SA.3.17]], [[1SA.14.44]], [[1SA.20.13]], [[1SA.25.22]], [[2SA.3.9]], [[2SA.3.35]], [[2SA.19.13]], [[1KI.2.23]], [[1KI.19.2]], [[1KI.20.10]] und [[2KI.6.31]]; diese Verse bekommen sie mit ihrer Neufassung. Wen die Strafe treffen soll und wer angerufen wird (Gott, JHWH, `d Götter`), bleibt wie im Urtext. Beteuert der Schwur, dass etwas geschieht (oft mit כִּי), heisst es `wänn … nöd`. Das Hochdeutsche bleibt wörtlich; die wörtliche Form steht im Entscheid beim Vers.

**Zu Nr. 20 bis 22** (Entscheid Andi Neck 2027-01-01, nach dem Blindvergleich zu Matthäus 23): «ja zu den vorschlägen.»

- **«Dänn» (Nr. 20):** Am Satzanfang hört man zuerst «dann». Ist der Grund auch ohne Bindewort klar, fällt es weg (`Wo zwei oder drü i mim Name zämechömed, da bin ich zmitzt under ine.`, [[MAT.18.20]]); sonst steht `nämli` ([[MAT.7.8]]) oder ein Nebensatz mit `wil`. Jede Stelle einzeln hören, nicht mechanisch ersetzen: Der Gedankengang bleibt erkennbar, besonders in den Briefen, wo das Argument am «denn» hängt. `Dänn` für «dann» bleibt, ebenso die Wendungen aus Nr. 13 und 15 (`Dänn JHWH hät s gseit`, `Dänn de Tag vo JHWH isch nöch`).
- **«nämli»** nicht in zwei Sätzen hintereinander; dann fällt eines weg.
- **«Aber» (Nr. 21):** rückt an den Satzanfang, wenn es sonst vor dem gebeugten Verb stände (`Aber ich säge öi`, `Aber wär bis zum Schluss durehebt`). Nach dem Verb bleibt es (`Er hät aber gwüsst …`). Führt das griechische δέ nur weiter, steht `Da …` oder `Und …`. (Dieser und der vorige Punkt sind eine Festlegung der leitenden Sitzung aus der Arbeit an Matthäus.)
- **Kleinste Münzen (Nr. 22):** As, Quadrans und Lepton heissen `e chliini Münze`: `zwei Spatze für e chliini Münze` ([[MAT.10.29]]), `bis du di letscht Münze zahlt häsch` ([[MAT.5.26]], [[LUK.12.59]]), `föif Spatze für zwei chliini Münze` ([[LUK.12.6]]), `zwei chliini Münze` ([[LUK.21.2]]). In [[MRK.12.42]] bleibt der Quadrans, weil der Vers damit den Wert der zwei kleinen Münzen erklärt. Denar, Drachme, Doppeldrachme, Stater, Talent und Mine bleiben im Text. Der genaue Name steht im Entscheid und in der Erklärung beim Vers und weiterhin im Hochdeutschen; insoweit ist der Entscheid vom 26.10.2026 (Münznamen im Text, [WEITERDENKEN.md](WEITERDENKEN.md)) für die Mundart eingeschränkt.

**Zu Nr. 23 bis 29** (Entscheid Andi Neck 2027-01-02):

- **Tageszeiten (Nr. 23):** Der Urtext zählt die Stunden ab Sonnenaufgang: dritte Stunde `am nüüni`, sechste `am Mittag`, siebte `am eis`, neunte `am drü`, zehnte `am vieri`, elfte `am föifi`; dazu `öppe`, wo der Urtext «um» oder «etwa» sagt oder es nur ungefähr stimmt. Vierte Nachtwache: `gäge Morge` ([[MAT.14.25]], [[MRK.6.48]]). Andere Nachtwachen bleiben gezählt, wo nicht sicher ist, ob drei oder vier gemeint sind ([[JDG.7.19]]). In [[LUK.12.38]] steht der Sinn, weil er bei beiden Zählungen stimmt: `zmitzt i de Nacht oder no spöter`; die Zählung steht im Entscheid. Bei Johannes zählen einige ab Mitternacht; das steht im Entscheid, der Lesetext zählt wie überall. `Stund` ohne Zahl bleibt (`d Stund isch nöch`).
- **Masse (Nr. 24):** «Dort, wo etwas einfach alte Masse sind … aber zu 100 % klar ist, was heute gemeint ist, … umrechnen». Gerundet wird so, wie man es sagen würde:

| Mass | gerechnet mit | Beispiel |
|---|---|---|
| Elle | ein halber Meter | `zweihundert Elle` → `hundert Meter` ([[JHN.21.8]]); anderthalb Ellen: `75 Santimeter` |
| Spanne | 20 Zentimeter; `Handbreiti` bleibt | |
| Stadion | knapp 200 Meter | 15 Stadien: `öppe drü Kilometer` ([[JHN.11.18]]); 60: `öppe elf Kilometer` ([[LUK.24.13]]) |
| Klafter | knapp 2 Meter | 20 Klafter: `öppe vierzg Meter`, 15: `öppe driissg Meter` ([[ACT.27.28]]) |
| Metretes | 40 Liter | `öppe hundert Liter` ([[JHN.2.6]]) |

- **Nicht umgerechnet** (Festlegung der leitenden Sitzung nach demselben Grundsatz): Zahlen mit eigener Bedeutung ([[REV.14.20]], [[REV.21.16]], [[REV.21.17]]); Stellen, an denen der Text das Mass selbst erklärt ([[DEU.3.11]], [[2CH.3.3]], [[EZK.40.5]] und damit der ganze Plan in Ezechiel 40–48); die Hohlmasse des Alten Testaments (Efa, Hin, Bat, Gomer, Kor, Log), weil ihre Grösse nicht sicher ist; Geld und gewogenes Silber und Gold; Masse als Bild ([[MAT.6.27]]); `Meile` und `Tagreis`, die man versteht. Das alte Mass steht immer im Entscheid beim Vers, das Hochdeutsche bleibt wörtlich.

**Zu Nr. 30 bis 34** (Entscheid Andi Neck 2027-01-02, nach der Neufassung von Markus): «ja das sind ganz klare verbesserungen». Die wörtliche Form steht im Entscheid beim Vers, wo der Text vom Griechischen abweicht; das Hochdeutsche bleibt. Nr. 30 bis 33 nennt `--neufassung` unter «ansehen», Nr. 34 findet nur, wer den Zusammenhang liest.

**Zu Nr. 4:** «Tänn» ist nicht üblich (Andi Neck). `Dröschplatz` sagt, was das hebräische und das griechische Wort meinen: den Platz, wo man drischt. Weil viele die Arbeit nicht mehr kennen, steht die Erklärung im Kontext (Entscheid Andi Neck 2027-01-02: «nahe am Urtext … und im Kontext beschreibt»; `BG-WORT-0001`). Beispiel: `So isch si uf de Dröschplatz abegange` ([[RUT.3.6]]). Betroffen sind 38 Verse, meist in Rut 3, 2. Samuel 24 und 1. Chronik 21.

**Kleine Schreibfragen: die häufigere Form gilt.**

- **Wörter:** `Röiber`, `zerstreut`, `bereue` und `Reue` (aber `es röit mich`), `kümmere`, `Herkunft`, `Muul`, `lingg`, `liechter`, `Freiglasseni`, `Läsart`, `Läsetext`, `Chrankheit`, `mängisch`, `Büüt`, `erchänne` (das Nomen `Erkänntnis` bleibt), `Lüge`, `unghorsam`, `widerspänschtig`, `zweimal`.
- **Formen:** `graate`, `ratet`, `abgwändt`, `bsiegt`, `gspüürt`, `griife`, `abgmüet`, `sündiget`, `zwänzgscht` (`-zgscht-`), `vo de Sterne`, `tuusig Maa`, `bring ich`, aber `ich säge`, `fangt … aa`.
- **Kleine Wörter:** `uf em`, `uf s Spiil`, `im Dunkle`, `bis zum Tod`, `das, wo`, `sit`, `zwüsche`, `wiit wäg vo`, `immer nonig`, `im Adam` ([[1CO.15.22]]); `häregange` in einem Wort, auch nach `vor`, `hinder`, `gäge`; am Satzanfang `Aber`.
- **`i` und `a` vor Vokal,** wo die Regel zu `in` oben nichts anderes sagt: `i alti Schlüüch`, `i andere Sprache`, `i eis`, `i irgend ere`; `a öis`, `a ihm`.

### Noch nicht entschieden (Stand 2027-01-02)

Bis zum Entscheid von Andi Neck gilt für neue Texte die Form in der ersten Spalte. Entschiedenes wandert als Regel nach oben.

| Vorläufig | Andere Form | Frage |
|---|---|---|
| | | zurzeit nichts offen; die letzten vier Fragen sind als Nr. 25 bis 28 entschieden |

### Gott, Jesus und der Heilige Geist (Entscheid Andi Neck 2026-11-24)

- **Gott und Jesus ohne Artikel**, wie man in der Schweiz von ihnen spricht: «Jesus hät gseit», «Gott hät d Wält gmacht», «vo Jesus», «zu Gott», «bi Jesus» (nicht «de Jesus», «em Jesus», «vom Jesus»). Die übrigen Personennamen behalten den Artikel (de Petrus, d Maria).
- **Gott als Gattungswort mit Artikel** (Entscheid Andi Neck 2026-11-24, an Mk 12,26: «das zweite ist verständlicher»): Ohne Artikel steht «Gott» nur als Name. Hat «Gott» eine Bestimmung dabei (eine Zugehörigkeit oder Eigenschaft: «vo …», «vom …», ein Adjektiv), ist es ein Gattungswort und behält den Artikel wie jedes andere: «de Gott vom Abraham», «de Gott vo Israel», «de Gott vom Fride», «de einzig wahr Gott», «er isch nöd en Gott vo Tote», «de Gott und Vatter vo öisem Herr». In der Anrede steht «du» statt des Artikels: «JHWH, du Gott vo de Heerschare» (Psalmen, 2026-12-31). Ebenso mit einem Bezugssatz, der erst sagt, welcher Gott gemeint ist («De Gott, wo sich dir zeigt hät»; festgehalten 2026-12-28 aus 1. Mose 28–50); ein blosser Zusatz bleibt ohne Artikel («Gott, wo öisi Herze prüeft»). Nicht umschreiben mit «em Abraham sin Gott». Den Artikel nach dem Urtext zuordnen, wo er dort steht (ὁ θεός), sonst als Ergänzung der Mundart. Prüfung: `scripts/mundart.py` meldet «Gott vo …» ohne Artikel und «em … sin Gott».
- **Heilig Geischt wie im Urtext** (Entscheid Andi Neck 2026-11-24: «wenn es einigermassen leserlich ist, wie im urtext»): Hat das Griechische den Artikel (τὸ πνεῦμα τὸ ἅγιον), heisst es «de Heilig Geischt» («gäge de Heilig Geischt», «im Heilige Geischt», «vom Heilige Geischt»). Ohne Artikel (πνεῦμα ἅγιον) steht er auch in der Mundart ohne Artikel: «mit Heiligem Geischt taufe», «mit Heiligem Geischt erfüllt», «voll Heiligem Geischt», «vo Heiligem Geischt», «Nämed Heilige Geischt!». Als Subjekt bleibt der Artikel, weil der Satz sonst nicht leserlich ist («De Heilig Geischt chunnt über dich», [[LUK.1.35]]; [[LUK.2.25]]). Bestätigt von Andi Neck 2026-11-24 («passt ja»). «Heilig/Heilige» immer gross.
- **Zitate gehen mit** (Entscheid Andi Neck 2026-11-24): Wird ein Vers umformuliert, werden wörtliche Zitate daraus in den Lokalisierungen (Weiterdenken, Kernaussagen, Zusammenfassungen, Bildaufträge, Studien) mitgeändert, in der Quelle des Autorenwerkzeugs, damit ein erneuter Lauf sie nicht zurücksetzt.

### Satzbau: zusammenhängend erzählen (Entscheid Andi Neck 2026-11-24)

Eine zu genaue Übernahme der Satzstellung ist in Mundart schwer verständlich. Sätze werden so umgeformt, dass sie zusammenhängend und mit wenigen Kommas fliessen, wie man es erzählen würde; die Bedeutung bleibt (Treue zum Urtext in `decisions`).
Beispiel: «Ir aber, wär, säged ir, seig ich?» → «Was säged ir, wer ich bin?»
Prüfung: Sätze mit vorangestelltem, durch Kommas abgetrenntem Satzglied oder mehr als drei Kommas werden gemeldet (`scripts/mundart.py`, Regel «Satzbau») und von einer weiteren Instanz umformuliert.

## 3 Wortwahl

- Mundartwörter vor hochdeutschen Wörtern mit Mundart-Endung: `luege` (schauen), `lose` (zuhören), `ghöre` (hören),
  `poschte`, `öppe`, `glii` (bald), `geschter`, `morn`, `hüt`, `jetzt`, `nachane`, `zerscht`, `äntli`, `gäge`,
  `wäge`, `dur` (durch), `ohni`, `zwüsche`, `ane`, `abe`, `ufe`, `use`, `ine`, `ume`, `füre`.
- Keine **falschen Vermundartlichungen** (Gallmann 5.6): hochdeutsches langes `ü`/`u` wird nicht zu `üe`/`ue`, wo
  die Mundart keinen Zwielaut hat: `Gfühl` (nicht «Gfüel»), `Stufe` (nicht «Stuefe»). Umgekehrt nicht `ii`/`uu`, wo
  die Mundart einen Zwielaut hat (`Liecht`, `guet`).
- Biblische Begriffe einheitlich: `Riich vo Gott` / `Himmelriich`, `Mänschesohn`, `Heilig Geischt`, `Herr`, `Sünd`,
  `Gnad`, `Erbarme`, `Gsetz`, `Prophet`, `Tempel`, `Synagoge`, `Jünger`, `Apostel`, `Hoheprieschter`, `Schriftglehrti`,
  `Pharisäer`, `Zöllner`, `Sabbat`, `Passa`, `selig` → `selig`, `Amen`.
- **Namen** in der hochdeutschen Form (`Jesus`, `Christus`, `Johannes`, `Mose`), mit Mundart-Artikel (`de Petrus`, `d
  Maria`, `em Petrus`); Gott und Jesus ohne Artikel (Abschnitt 2).
- Zeitgemäss, nicht altertümlich: Gallmanns ältere oder archaische Formen (z. B. `Fäischter`, `Waret`, Dativ Plural
  `de Chinde`) nur, wo sie heute noch üblich sind.

## 4 Übersetzen

### Lesefluss zuerst (Entscheid Andi Neck 2027-01-01, `PROC-MUNDART@3.0`)

**Im Züritüütsch geht der Lesefluss vor der Wörtlichkeit.** Das Hochdeutsche bleibt nahe am Wortlaut; die Mundart sagt dasselbe so, wie man es
hier sagt. Was man beim ersten Hören nicht versteht, ist nicht fertig übersetzt. Dass die Mundart dadurch weiter vom Wortlaut weg ist, ist
gewollt: Wer ihn sucht, findet ihn im Hochdeutschen und in der Wortzuordnung.

1. Den ganzen Abschnitt im Urtext verstehen, nicht Vers für Vers übertragen.
2. Überlegen, wie man es jemandem mündlich sagen würde, und das aufschreiben.
3. Erst danach mit dem Urtext vergleichen: Ist alles da, ist nichts dazugekommen?

| Frei | Fest |
|---|---|
| Satzbau und Reihenfolge im Vers, Sätze teilen oder verbinden | wer handelt, wer zu wem spricht, Zeitstufe, Satzart |
| Bindewörter («aber», «und», «dänn»): nur, wo man sie auch sagen würde | der Gedankengang: Grund, Folge und Gegensatz bleiben erkennbar |
| Hauptwort wird Verb («sini Bewährig» → «wien er sich bewährt hät») | nichts Wesentliches weglassen, nichts dazudeuten |
| Redewendungen des Urtexts, die hier niemand braucht («i sine Auge») | Bilder, die man versteht, und die Leitwörter eines Buchs |
| | Offenes bleibt offen |

Versteht man ein Bild oder einen Begriff in der Mundart nicht, **und ist der Sinn sicher**, steht der Sinn im Text und der Wortlaut im Entscheid beim Vers.

**Klar oder gedeutet** (Entscheid Andi Neck 2027-01-02, `PROC-MUNDART@3.1`): Was sicher ist, sagen wir so, wie man heute spricht. Wird es eine Deutung, bleiben wir nahe am Urtext. Im Zweifel gilt der Urtext.

| Fall | Im Lesetext | Beispiel |
|---|---|---|
| Der Sinn ist sicher, nur der Ausdruck ist alt oder fremd. | der heutige Ausdruck; der Wortlaut steht im Entscheid | Tageszeiten, Masse, kleinste Münzen (Nr. 22 bis 24) |
| Es gibt mehrere begründbare Deutungen, oder der Ausdruck würde mehr sagen als der Urtext. | der Wortlaut; die Deutungen stehen im Entscheid und im Kontext | `di Arme im Geischt`, nicht «die, wo vor Gott arm sind» ([[MAT.5.3]]); `Gib Gott d Ehr!`, ohne «und säg d Wahrheit» ([[JHN.9.24]]) |
| Die Sache selbst kennt man kaum mehr (Landwirtschaft, Handwerk, Tempel). | das Wort, das dem Urtext am nächsten ist; was es ist, erklärt der Kontext | `Dröschplatz` ([[MAT.3.12]], `BG-WORT-0001`) |

- **Probe:** Sagt die Mundart etwas, das im Hochdeutschen offen ist? Dann zurück zum Wortlaut. So gefunden und zurückgestellt: [[MAT.5.3]], [[MAT.12.33]], [[MAT.17.20]], [[PHP.1.27]].
- **Ergänzen darf man,** was die Grammatik verlangt (ein fehlendes Verb, den Namen statt «er»), nicht, was deutet. Ein freier Zusatz steht nie im Lesetext, auch nicht mit Entscheid.
- **Die Erklärung gehört trotzdem dazu:** Wer den Wortlaut nicht versteht, findet beim Vers, was gemeint sein kann.

| Stelle | vorher | nach dieser Regel |
|---|---|---|
| [[PHP.2.22]] | Ir känned aber sini Bewährig: dass er wien es Chind em Vatter mit mir für s Evangelium dient hät. | Ir wüssed aber, wien er sich bewährt hät: Er hät mit mir zäme für s Evangelium dienet, wien es Chind sim Vatter. |
| [[LUK.18.9]] | Er hät aber au es paar das Gliichnis verzellt, wo vo sich überzüügt gsii sind, … | Es hät es paar Lüüt ghaa, wo vo sich sälber überzüügt gsii sind, … Dene hät er au das Gliichnis verzellt: |

**Arbeitsregeln dazu** (aus der Probe mit Philipper und Obadja; Festlegung der leitenden Sitzung vom 2027-01-01, bis Andi Neck anders entscheidet):

| Fall | Regel | Beispiel |
|---|---|---|
| Der hebräische Text wechselt mitten in der Anrede von «du» zu «er» | Die Mundart bleibt beim «du»; ein Entscheid nennt die hebräische Person. | [[OBA.1.3]], [[OBA.1.7]] |
| Zweck und Bedingung | Ein Zwecksatz («damit», ἵνα) wird nicht als geschehene Tat erzählt, ein Bedingungssatz nicht in Fragen aufgelöst. | [[PHP.2.30]], [[PHP.2.1]] |
| Ein Genitiv, der im Urtext offen ist | Er bleibt offen («Frucht vo de Grächtigkeit»). Aufgelöst wird er nur, wo man ihn so nicht versteht und der Sinn sicher ist, mit Entscheid. | [[PHP.1.11]], [[PHP.1.27]] |
| Ein δέ, das nur überleitet | Es darf am Anfang eines Abschnitts wegfallen, mit Vermerk in der Wortzuordnung (`~n(leitet nur über)`). | |
| «Spruch vo JHWH» mitten im Satz | Es darf an eine Satzteilgrenze rücken. | [[OBA.1.8]] |

Grundlage: Blindvergleich von 22 Abschnitten ([MUNDARTPRUEFUNG-2027-01.md](MUNDARTPRUEFUNG-2027-01.md)) und das Urteil von Andi über zehn
Stellen daraus. Die bisherigen Texte gelten weiter, bis ein Buch nach dieser Regel neu gefasst ist.

### Weitere Regeln

- Immer aus dem Urtext (AGENTS.md); die hochdeutsche Fassung ist nur Kontrolle. Mundart-Satzbau statt
  hochdeutschem Satzbau: Perfekt statt Präteritum, `wo` statt Relativpronomen, Nebensätze nicht verschachteln,
  lieber zwei Sätze.
- Gleich bleibt: Bedeutung, Personen, Zeitstufe (Vergangenheit bleibt Vergangenheit), Satzart. Jedes Wort des Urtexts bleibt zugeordnet,
  auch wenn es in der Mundart in einer Wendung aufgeht.
- Erzählt wird im Perfekt. Das erzählende Präsens des Griechischen («er seit zu ine») bleibt in der Regel Präsens; Perfekt, wo das
  Präsens den Lesefluss stört. Direkte Rede wie gesprochen.

## 5 Prüfung

`scripts/mundart.py` prüft maschinell, was sich maschinell prüfen lässt: Sonderzeichen, Wortliste (abgelöste Form →
gültige Form), hochdeutsche Präteritumformen, «um z», Apostroph, Genitiv-Endungen in häufigen Wörtern. Alles Übrige
(Wortwahl, Satzbau, Idiomatik) prüft eine getrennte Instanz gegen dieses Dokument. Wortliste ergänzen, wo eine Prüfung
eine neue Form festlegt (mit Quelle: Gallmann-Seite oder Merkblatt-Regel).

Ersetzt die Mehrheitsentscheide in `scripts/authoring/lukas_einheitlich.py` (Stand 2026-10-26); wo diese einer Regel
hier widersprechen (z. B. «fäält», «Söön»), gilt dieses Dokument.
