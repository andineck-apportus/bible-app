# Bibelstellen für andere Programme: Textschnittstelle und Baustein

**Stand 2026-12-31: umgesetzt** (Entscheide Andi Neck 2026-12-31, siehe [ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md)). Beispiel zum Ausprobieren: https://levelbible.pages.dev/api/v1/

Andere Programme (CLS-Website, Zakkai, weitere) zeigen Bibelstellen aus Level Bible, ohne den Text zu kopieren. Es gibt zwei Teile, einzeln brauchbar:

| Teil | Was es ist | Für wen |
|---|---|---|
| **Baustein** | ein Skript, das Links zu Bibelstellen als Fenster auf der Seite öffnet | Websites |
| **Textschnittstelle** | JSON-Dateien unter `/api/v1/` | Programme mit eigener Darstellung, Prüfungen |

```mermaid
flowchart LR
  D["data/<br>Übersetzung, Hintergrund, Urtext"] --> B["scripts/build_app.py<br>scripts/schnittstelle.py"]
  B --> A["/api/v1/*.json"]
  A --> S["bibelstelle.js<br>Fenster auf der fremden Seite"]
  A --> P["Programm mit<br>eigener Darstellung"]
```

## Baustein einbinden

```html
<script defer src="https://levelbible.pages.dev/api/v1/bibelstelle.js"></script>

<a href="https://levelbible.pages.dev/#/MRK/4,35" data-b="MRK.4.35-MRK.4.41">Markus 4,35–41</a>
```

- Kinder und Eltern sehen nur den Vers. «Ganzes Kapitel» zeigt den Zusammenhang, lange Stellen gehen mit «Weiterlesen» weiter.
- Ohne Skript, mit Ctrl- oder Cmd-Klick und in alten Browsern bleibt es ein gewöhnlicher Link. `href` ist darum immer eine brauchbare Adresse.
- Kein iFrame, keine Cookies, keine Zählung. Geladen werden nur Dateien unter `/api/v1/`.
- Stile der Seite kommen nicht ins Fenster und umgekehrt (Shadow DOM, ein abgeschirmter Teilbaum der Seite).

**`data-b`** nennt die Stelle in der Schreibweise dieses Projekts ([BIBELSTELLEN.md](BIBELSTELLEN.md)): `GEN.1.31`, `MRK.4.35-MRK.4.41` (kurz `MRK.4.35-41`), `MRK.4`, mehrere mit Leerzeichen. **`data-t`** gibt dem Fenster einen eigenen Titel; sonst entsteht er aus der Stelle.

| Am Skript | Wirkung | Ohne Angabe |
|---|---|---|
| `data-lang="gsw"` | Züritüütsch | `de`, Hochdeutsch |
| `data-name="HERR"` | im Alten Testament «der HERR» | `JHWH` |
| `data-study` | für Erwachsene: Hintergrund mit dem, was unsicher ist, und Urtext Wort für Wort, zum Aufklappen | aus |
| `data-link="off"` | kein Link zu Level Bible | Link ist da |
| `data-theme="light"`, `"dark"`, `"auto"` | hell, dunkel, wie das Gerät | wie die Seite (`color-scheme`) |
| `data-missing="follow"` | nicht übersetzte Stelle: gleich dem Link folgen | Hinweis im Fenster mit dem Link |
| `data-base="/bibel/"` | Texte aus einer eigenen Kopie | Ordner des Skripts |

**Farben und Schriften** als CSS-Variablen auf der Seite: `--lb-ground` (Fenster), `--lb-ink`, `--lb-ink-soft` (Schrift, leise Schrift), `--lb-soft` (Knöpfe), `--lb-accent`, `--lb-on-accent` (Hauptknopf), `--lb-mark` (gewählte Verse), `--lb-line`, `--lb-focus`, `--lb-text-font`, `--lb-ui-font`, `--lb-text-size`, `--lb-radius`. Wer Farben setzt, setzt sie für hell und dunkel, zum Beispiel mit `light-dark(…)`.

**Aus dem Programm:** `LevelBible.open('MRK.4.35-41', {title, href, element})`, `LevelBible.close()`, `LevelBible.set({lang, name, study, link, missing, theme, base, texts})`. `texts` ersetzt einzelne Beschriftungen des Fensters.

**Stelle fehlt** (Buch noch nicht übersetzt): Vor dem Hinweis kommt das Ereignis `levelbible:missing`. Mit `preventDefault()` entscheidet das Programm selbst:

```js
document.addEventListener('levelbible:missing', e => {
  e.preventDefault();
  zeigeLutherbibel(e.detail.ref, e.detail.href);   // detail: ref, href, lang
});
```

## Textschnittstelle

| Datei unter `/api/v1/` | Inhalt |
|---|---|
| `index.json` | Sprachen, übersetzte Bücher mit dem Datum der Fassung je Kapitel, alle 66 Bücher mit Verszahlen, Lizenz, Muster der Links |
| `<Sprache>/<BUCH>.<Kapitel>.json` | ein Kapitel, z. B. `de/JON.1.json` |
| `<Sprache>/<BUCH>.json` | ein ganzes Buch, dieselben Kapitel unter `chapters`; für Programme, die beim Bauen laden |
| `<Sprache>/study/<BUCH>.<Kapitel>.json` | Hintergrund und Urtext des Kapitels |
| `numbering.json` | Verszählung: hier und in deutschen Bibeln |

Ein Kapitel:

```json
{"language": "de", "book": "JON", "name": "Jona", "short": "Jona", "license": "CC0-1.0", "chapter": 1,
 "versions": [{"from": 1, "to": 17, "date": "2026-10-14"}],
 "verses": [{"v": 17, "text": "Und JHWH bestimmte einen grossen Fisch, …", "lord": "Und der HERR bestimmte einen grossen Fisch, …", "shown": [2, 1]}],
 "shown_chapters": [{"chapter": 1, "from": [1, 1], "to": [1, 16]}, {"chapter": 2, "from": [1, 17], "to": [2, 10]}]}
```

| Feld | Bedeutung |
|---|---|
| `versions` | Datum der Fassung je Versbereich. Umfasst eine Stelle mehrere, gilt für die Quellenangabe das jüngste. |
| `verses[].text` | Wortlaut wie in Level Bible, mit JHWH |
| `verses[].lord` | derselbe Vers mit «der HERR»; nur Hochdeutsch, nur wo JHWH steht |
| `verses[].shown` | `[Kapitel, Vers]` in deutschen Bibeln, nur wo es abweicht |
| `verses[].later_from` | ab diesem Zeichen von `text` fehlt der Text in den ältesten Handschriften; `0`: der ganze Vers (im Datenbestand ⟦ ⟧, [VERSBESTAND.md](VERSBESTAND.md)) |
| `notes[]` | fertige Hinweissätze zu Versen: `not_in_oldest` (fehlt in den ältesten Handschriften), `added` (steht nicht im Grundtext, aber in den ältesten Handschriften), `absent` (steht nicht im Text) |
| `shown_chapters` | welche Verse das Kapitel in deutschen Bibeln umfasst, nur wo es abweicht |
| `background[]` (study) | `topic`, `text`, `uncertain` (was unsicher ist), `from`, `to` |
| `words` (study) | je Vers die Wörter: `word`, `tr` (Umschrift), `lemma` (Grundform), `as` (so übersetzt; leer: nicht wiedergegeben), `same` (gehört zur Wiedergabe eines Worts davor) |

**Verszählung.** Programme benutzen die Zählung dieses Projekts (King James), Menschen sehen die deutscher Bibeln. Der Baustein macht das selbst: `data-b="JON.1.17"` zeigt «Jona 2,1». Grundlage ist TVTMS (STEPBible), Werkzeug `scripts/zaehlung_de.py`. Die App selbst zeigt weiterhin die Zählung des Projekts («Jona 1,17»).

**Gottesname.** `text` schreibt JHWH, `lord` «der HERR». Den Fall (der, des, dem, den HERRN) entscheidet jemand je Vers am Satz; er steht in `data/divine-names/`, mit der Prüfsumme des Verses. Ändert sich der Vers, fällt `lord` für ihn weg, bis der Fall neu eingetragen ist; der Baustein zeigt solange JHWH, und `index.json` nennt die Kapitel unter `lord_missing`. `python3 scripts/gottesname.py offen` zeigt, was fehlt. Züritüütsch gibt es nur mit JHWH.

**Welche Bücher.** Wie in der App: ein Buch erscheint, wenn alle Kapitel übersetzt sind. Fehlende Dateien antworten mit 404.

**Kopfzeilen.** Jede Website darf die Dateien laden (`Access-Control-Allow-Origin: *`). Browser behalten sie höchstens eine Stunde; danach fragen sie nach, ob es eine neue Fassung gibt.

**Lizenz.** Übersetzung, Hinweise und Hintergrund CC0, der Baustein ebenso. Urtext mit Grundformen CC BY 4.0, Quellen im Feld `original.source`; die Verszählung nach TVTMS CC BY 4.0. Aus `data-nc/` kommt nichts. Bitte trotzdem die Quelle nennen, wie im Fenster: «Level Bible, nah am Urtext übersetzt. Fassung vom 28.12.2026.»

## Was stabil bleibt

- Der Vertrag steht in [schema/api-v1.json](../schema/api-v1.json). Neue Felder und Dateien dürfen dazukommen, Programme übergehen Unbekanntes.
- Nichts fällt weg, ändert seine Bedeutung oder wird freiwillig. Braucht es das, entsteht `/api/v2/` daneben, und `/api/v1/` bleibt, bis niemand es mehr benutzt.
- `python3 scripts/test_schnittstelle.py` prüft jede Datei gegen den Vertrag, vergleicht ihn mit dem vorigen Stand und jeden Vers mit `data/translations/`. `node scripts/test_bibelstelle.cjs` prüft den Baustein im Browser. Beides läuft vor jedem Veröffentlichen.
- Der Text selbst ändert sich mit jeder neuen Fassung. Wer einen festen Wortlaut braucht, behält eine eigene Kopie und vergleicht.

## CLS: eigene Kopie ablösen

Eigene Aufgabe im Repo `cls`, noch nicht gemacht. Heute holt `werkzeug/bibeltext.py` den Text nach `inhalte/bibeltext.json`, und `website/bibelstelle.js` zeigt ihn.

| Heute bei CLS | Danach |
|---|---|
| `website/bibelstelle.js`, Stile `.bs-*` für das Fenster | `<script defer src="https://levelbible.pages.dev/api/v1/bibelstelle.js" data-name="HERR">` und die CSS-Variablen mit den Farben der Website. Die Links mit `data-b` und `data-t` bleiben. |
| Dateien `bibel/<BUCH>.<Kapitel>.json` | fallen weg; das Fenster lädt direkt |
| `inhalte/bibeltext.json` für Text, der auf der Seite selbst steht (Leseplan) | beim Bauen `/api/v1/de/<BUCH>.json` laden, Feld `lord`, sonst `text` |
| `werkzeug/gottesname.py`, `gottesname.json` | fallen weg; gepflegt wird `data/divine-names/` |
| Tabelle der Verszählung in `werkzeug/stellen.py` | `numbering.json` (enthält auch Neh 7,69–73, Apg 19,41 und 2. Kor 13,13–14, die in der Tabelle fehlen) |
| `REDEN` und `HANDSCHRIFT` in `werkzeug/bibeltext.py` | fallen weg: Anführungszeichen am Rand ergänzt der Baustein, Hinweise stehen in `notes` |

Reihenfolge: zuerst das Skript umstellen und auf einer Seite vergleichen, dann das Bauen, zuletzt die alten Werkzeuge löschen. Für Bücher, die noch fehlen, zeigt das Fenster einen Hinweis und den Link der Seite (Lutherbibel); sobald ein Buch dazukommt, erscheint es ohne neuen Bau der Website.

## Zakkai: Texte beim Testen vergleichen

Eigene Aufgabe im Repo `zakkai`, noch nicht gemacht. Zakkai behält seine Texte in der App, weil sie ohne Netz funktionieren muss. `design/check.mjs` vergleicht sie heute mit einem Ordner neben dem Projekt. Stattdessen lädt die Prüfung je Kapitel `/api/v1/de/…` und `/api/v1/gsw/…` und vergleicht `text`. Der Wortlaut ist derselbe wie in `data/translations/`, ohne ⟦ ⟧ und ohne Leerzeichen am Rand.

## Eigene Kopie

Wer unabhängig vom Netz sein will, legt die gewünschten Dateien und `bibelstelle.js` auf den eigenen Server, mit derselben Ordnung (`de/JON.1.json`). `data-base` ist nur nötig, wenn das Skript woanders liegt.

## Grenzen

- Geprüft in Chromium, nicht auf echten Geräten und nicht mit Bildschirmlesern.
- Hintergrund gibt es erst für einen Teil der Kapitel; sonst sagt es das Fenster.
- Die Beschriftung des Fensters ist hochdeutsch, auch bei Züritüütsch.
- Die Übersetzung ist ein Entwurf: nicht fachlich und nicht muttersprachlich geprüft.
