#!/usr/bin/env node
// Prototyp «Ebenen-Zoom» (app/zoom/template.html) im echten Browser bedienen: breit (Laptop) und schmal (Smartphone mit Berührung).
// Geprüft wird die Bedienung, nicht der Inhalt: Eintauchen und Auftauchen (Klick, Tasten, Trackpad, zwei Finger), seitwärts
// (Pfeile, Wischen), Höhenmesser mit gemerkter Spur, Flug durch die Ebenen (Zufall, Verweise), Wort für Wort im Vers, Aufbau
// schmal (Weg nach unten zuerst, ab Abschnitt der Bibeltext zuerst), Leiste unten und Blatt «Wo du bist», kein seitliches
// Überlaufen, keine Skriptfehler, kein Hinweis auf KI oder Modelle in der Seite (AGENTS.md); dazu die Regeln der Darstellung aus
// docs/EBENEN-ZOOM.md (Titelgrösse nach Länge, kein leeres Band am Strukturbild, Themen und Pfad, Adressen, Kunst; schlicht:
// neutrale Flächen, kaum Linien, keine Spalte lässt sich seitlich um wenige Pixel schieben), das Lesen ohne Ablenkung auf jeder
// Ebene und das Vorlesen (mit nachgestellter Sprachausgabe: geprüft wird, was in welcher Reihenfolge gesprochen würde, nicht der Klang).
// Grenzen: Chromium mit nachgestellten Berührungen; echte Geräte (iOS Safari, Android) und Bildschirmleser sind damit nicht geprüft.
// Voraussetzung: python3 scripts/build_zoom.py (oder --schnell); Playwright (PLAYWRIGHT_MODULE=Pfad oder require('playwright')).
//   node scripts/test_zoom.cjs                          Fassung neben der App (build/bible/zoom.html)
//   ZOOM_FASSUNG=artefakt node scripts/test_zoom.cjs    eigenständige Fassung (build/zoom-artefakt/): Seite ohne Dokumentgerüst, hier in
//                                                       ein Gerüst wie beim Host gestellt; einfache Adressen (#MRK-3-20), Bilder gebündelt
const http = require('http'), fs = require('fs'), path = require('path');
let chromium, devices;
try { ({chromium, devices} = require(process.env.PLAYWRIGHT_MODULE || 'playwright')); } catch { console.log('SKIP: Playwright nicht verfügbar'); process.exit(0); }
const ART = process.env.ZOOM_FASSUNG === 'artefakt';
const ROOT = path.join(__dirname, '..', 'build', ART ? 'zoom-artefakt' : 'bible'), PAGE = ART ? 'index.html' : 'zoom.html';
if (!fs.existsSync(path.join(ROOT, PAGE))) { console.log(`FEHLER: ${path.relative(path.join(__dirname, '..'), path.join(ROOT, PAGE))} fehlt (python3 scripts/build_zoom.py)`); process.exit(1); }
const TYPES = {'.html': 'text/html; charset=utf-8', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.json': 'application/json', '.txt': 'text/plain; charset=utf-8'};
// Gerüst, in das der Host eine Seite ohne Dokumentgerüst stellt (Zeichensatz, Viewport, kleiner Grundstil)
const SKELETON = s => '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">' +
  '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui}img{max-width:100%}[hidden]{display:none!important}</style></head><body>' + s + '</body></html>';
const srv = http.createServer((q, r) => {const u = decodeURIComponent(q.url.split('?')[0]), f = path.join(ROOT, u === '/zoom.html' ? PAGE : u);
  fs.readFile(f, (e, d) => {if (e) {r.writeHead(404); r.end(); return;} r.writeHead(200, {'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream'});
    r.end(ART && u === '/zoom.html' ? SKELETON(d.toString('utf8')) : d);});});

const fails = [];
let passed = 0;
const ok = (name, cond, extra) => { if (cond) passed++; else fails.push(name + (extra ? '  ' + JSON.stringify(extra) : '')); };
// Adresse in der Schreibweise mit Schrägstrich, auch wenn die Fassung einfache Adressen schreibt (#MRK-3-20-4-1 → #/MRK/3/20/4.1)
const slash = h => { if (h.startsWith('#/') || h === '') return h || '#/'; const p = h.slice(1).split('-');
  return p[0] === 'bibel' ? '#/' : p[0] === 'g' ? '#/g/' + p.slice(1).join('-') : '#/' + p.slice(0, 4).join('/') + (p[4] ? '.' + p[4] : ''); };
const state = async p => { const s = await p.evaluate(() => ({hash: location.hash, lv: document.documentElement.dataset.lv})); s.hash = slash(s.hash); return s; };
const rest = (p, ms = 1300) => p.waitForTimeout(ms);
// Sprachausgabe nachstellen: merkt sich, was gesprochen würde, und meldet nach kurzer Zeit das Ende. Eine deutsche und eine
// griechische Stimme, keine hebräische (dann muss die Seite die Umschrift lesen lassen).
const SPEECH = () => { const said = []; window.__said = said; let cur = null;
  class U { constructor(t) { this.text = t; this.rate = 1; this.lang = ''; } }
  const synth = {speaking: false, getVoices: () => [{name: 'Anna', lang: 'de-DE'}, {name: 'Melina', lang: 'el-GR'}],
    speak(u) { if (!u.text) return; said.push({t: u.text, lang: u.lang}); synth.speaking = true; cur = u;
      setTimeout(() => { if (cur !== u) return; synth.speaking = false; cur = null; u.onend && u.onend({}); }, 250); },
    cancel() { cur = null; synth.speaking = false; }};
  Object.defineProperty(window, 'speechSynthesis', {value: synth, configurable: true}); window.SpeechSynthesisUtterance = U; };
const said = p => p.evaluate(() => window.__said.splice(0));
// Linien: sichtbare Elemente der Bühne und der Leiste mit einem Rand (Regel «kaum Linien»); gezählt wird, was im Fenster steht
const lines = p => p.evaluate(() => [...document.querySelectorAll('main *, .bar *, #reader *')].filter(e => { const r = e.getBoundingClientRect();
  if (!r.width || !r.height || r.bottom < 0 || r.top > innerHeight || e.closest('svg')) return false; const cs = getComputedStyle(e);
  return ['Top', 'Right', 'Bottom', 'Left'].some(k => parseFloat(cs['border' + k + 'Width']) > 0 && cs['border' + k + 'Style'] !== 'none' && !/, 0\)$|transparent/.test(cs['border' + k + 'Color'])); })
  .map(e => e.tagName.toLowerCase() + '.' + e.className));
// Seitlich schieben lässt sich nur, was dafür gemacht ist: die Stationen der Geschichte, der Pfad, und schmal die Themen, wenn sie
// deutlich nicht in die Zeile passen (mehr als 24 px). Alles andere wäre ein Wackeln um wenige Pixel.
const wobble = p => p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e), d = e.scrollWidth - e.clientWidth;
  if (!e.clientWidth || d <= 0 || !/auto|scroll/.test(cs.overflowX)) return false;
  return !(e.matches('.story, #path') || e.matches('.tabs') && d > 24); }).map(e => e.tagName.toLowerCase() + '.' + e.className + ' +' + (e.scrollWidth - e.clientWidth)));
// Nichts steht über den Fensterrand hinaus (es wäre abgeschnitten), ausser in Streifen, die sich schieben lassen; breit auch nicht
// über den Rand seiner Spalte (Beschreibung, Boxen, Höhenmesser, Streifen), sonst ragte es in die Nachbarspalte
const edge = p => p.evaluate(() => { const all = [...document.querySelectorAll('body *')], wide = matchMedia('(min-width:861px) and (min-height:520px)').matches, cw = document.documentElement.clientWidth;
  const rolls = all.filter(e => e.scrollWidth > e.clientWidth && /auto|scroll/.test(getComputedStyle(e).overflowX));
  return all.filter(e => { const r = e.getBoundingClientRect(); if (!r.width || !r.height) return false;
    const col = wide && e.closest('.info, .down, #rail, #alt'), cr = col && col !== e ? col.getBoundingClientRect() : null;
    if (!(r.right > cw + .5 || r.left < -.5 || (cr && (r.right > cr.right + .5 || r.left < cr.left - .5)))) return false;
    return !e.closest('svg') && !rolls.some(s => s !== e && s.contains(e)) && (r.right > cw + .5 || r.left < -.5 || getComputedStyle(e).position !== 'absolute'); })
    .slice(0, 6).map(e => e.tagName.toLowerCase() + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().left) + '…' + Math.round(e.getBoundingClientRect().right)); });
const watch = (page, errs) => {
  page.on('pageerror', e => errs.push(e.message));
  page.on('response', r => { if (r.status() >= 400 && r.url().includes('localhost') && !/favicon/.test(r.url())) errs.push(r.status() + ' ' + r.url()); });
};

(async () => {
  await new Promise(done => srv.listen(0, done));
  const URL = `http://localhost:${srv.address().port}/zoom.html`;
  const browser = await chromium.launch();

  // ---------------------------------------------------------------- breit
  {
    const ctx = await browser.newContext({viewport: {width: 1440, height: 900}}); await ctx.addInitScript(SPEECH);
    const page = await ctx.newPage(), errs = []; watch(page, errs);
    await page.goto(URL + '#/'); await page.waitForSelector('.box'); await rest(page, 1800);
    let s = await state(page);
    const home = await page.evaluate(() => ({boxes: document.querySelectorAll('.box').length, stops: document.querySelectorAll('#alt li').length,
      rows: document.querySelectorAll('.mm.rows .mr').length, cells: document.querySelectorAll('.mm.rows i').length, text: document.body.innerText,
      font: getComputedStyle(document.querySelector('h1')).fontFamily, s: getComputedStyle(document.documentElement).getPropertyValue('--s').trim()}));
    ok('Bibel: zwei Boxen, Höhenmesser mit sieben Ebenen', s.lv === '0' && home.boxes === 2 && home.stops === 7, home.boxes + '/' + home.stops);
    ok('Bibel: Vorschau zeigt zehn Gruppen mit 66 Büchern', home.rows === 10 && home.cells === 66, home.rows + '/' + home.cells);
    ok('Kein Hinweis auf KI oder Modelle in der Seite', !/\bKI\b|Claude|künstliche Intelligenz|OpenAI|GPT/.test(home.text));
    ok('Titel in der Systemschrift', !/Literata/.test(home.font) && /system-ui/.test(home.font), home.font);
    const look = await page.evaluate(() => { const rgb = c => (c.match(/[\d.]+/g) || []).map(Number), spread = c => { const [r, g, b] = rgb(c); return Math.max(r, g, b) - Math.min(r, g, b); };
      return {box: spread(getComputedStyle(document.querySelector('.box')).backgroundColor), page: spread(getComputedStyle(document.body).backgroundColor),
        head: getComputedStyle(document.querySelector('.head')).backgroundColor, lvn: document.querySelector('.lvn').textContent, prog: document.querySelector('.prog').textContent.trim(), say: !!document.querySelector('.head [data-say]')}; });
    ok('Schlicht: Flächen sind neutral, der Kopf hat keine eigene Fläche', look.box <= 6 && look.page <= 6 && /, 0\)$|transparent/.test(look.head), look);
    ok('Höhenmesser nennt die Ebene als Zahl, die Zählzeile den Stand «entdeckt»', look.lvn === '1/7' && look.prog === '0/2 entdeckt', look);
    let ln = await lines(page); ok('Kaum Linien (Bibel)', ln.length <= 1, ln);
    let wb = await wobble(page); ok('Keine Spalte lässt sich seitlich um wenige Pixel schieben (Bibel)', !wb.length, wb);
    let eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Bibel)', !eg.length, eg);
    await page.click('.box >> nth=1'); await rest(page);
    s = await state(page); ok('Klick auf Box taucht ein', s.hash === '#/t/NT', s);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Testament; längster Name im Höhenmesser)', !eg.length, eg);
    const s1 = await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--s').trim());
    ok('Jede Ebene hat ihre Farbe', s1 && s1 !== home.s, [home.s, s1]);
    const ring = await page.evaluate(() => ({up: document.querySelector('.riser span')?.textContent, pos: document.querySelector('.pos')?.textContent}));
    ok('Ring nennt die Ebene darüber und die Lage unter den Nachbarn', ring.up === 'Die Bibel' && ring.pos === '2 von 2', ring);
    await page.mouse.move(5, 300); await page.keyboard.press('+'); await rest(page);
    s = await state(page); ok('Taste + taucht in die erste Box mit Bibeltext', s.hash === '#/g/GROUP-06', s);
    await page.mouse.move(5, 300); await page.keyboard.press('ArrowRight'); await rest(page);
    s = await state(page); ok('Pfeil rechts: weiter auf derselben Ebene', s.hash === '#/g/GROUP-07', s);
    await page.keyboard.press('ArrowLeft'); await rest(page);
    await page.keyboard.press('-'); await rest(page);
    s = await state(page); ok('Taste − taucht auf', s.hash === '#/t/NT', s);
    ok('Hinweis zur Bedienung einmal gezeigt', await page.evaluate(() => localStorage.getItem('atmo.zoom.tip') === '1'));
    // Zufall: Flug bis zu einem Abschnitt, als besucht gemerkt
    await page.click('#dice'); await rest(page, 4800);
    s = await state(page); ok('Irgendwo eintauchen landet in einem Abschnitt', s.lv === '5', s);
    const target = s.hash;
    ok('Abschnitt als besucht gemerkt', await page.evaluate(() => JSON.parse(localStorage.getItem('atmo.zoom.seen') || '[]').length === 1));
    // Höhenmesser: auftauchen bis zum Buch, die Spur führt zurück
    await page.click('#alt li.up a >> nth=3', {position: {x: 20, y: 40}}); await rest(page, 2800);
    s = await state(page); ok('Höhenmesser: auftauchen bis zum Buch', s.lv === '3', s);
    ok('Höhenmesser merkt die Spur nach unten', await page.locator('#alt li.trail').count() === 2);
    ok('Besuchtes Kapitel trägt einen Punkt', await page.locator('.box.seen').count() >= 1);
    ok('Entdeckt: der Stand zählt das besuchte Kapitel', /^1\/\d+ entdeckt$/.test((await page.locator('.prog').textContent()).trim()));
    ln = await lines(page); ok('Kaum Linien (Buch)', ln.length <= 1, ln);
    wb = await wobble(page); ok('Keine Spalte lässt sich seitlich schieben (Buch)', !wb.length, wb);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Buch)', !eg.length, eg);
    await page.click('#alt li.trail a >> nth=1'); await rest(page, 2800);
    s = await state(page); ok('Spur: wieder eintauchen bis zum Abschnitt', s.hash === target, s);
    // Abschnitt: Vers antippen taucht ein
    await page.goto(URL + '#/MRK/3/20'); await page.reload(); await page.waitForSelector('.v'); await rest(page, 1500);
    ok('Bibeltext in Literata', /Literata/.test(await page.evaluate(() => getComputedStyle(document.querySelector('.read')).fontFamily)));
    ln = await lines(page); ok('Kaum Linien (Abschnitt)', ln.length <= 1, ln);
    wb = await wobble(page); ok('Keine Spalte lässt sich seitlich schieben (Abschnitt)', !wb.length, wb);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Abschnitt)', !eg.length, eg);
    // Vorlesen: Titel des Abschnitts, dann der Bibeltext; der Vers, der gelesen wird, ist markiert; Pause hält an
    await said(page); await page.click('.head [data-say]'); await rest(page, 2600);
    let sp = await said(page);
    const pl = await page.evaluate(() => ({open: !document.querySelector('#player').hidden, label: document.querySelector('.pl-l').textContent, mark: (document.querySelector('.v.say-on') || {dataset: {}}).dataset.key}));
    ok('Vorlesen im Abschnitt: Titel, dann der Bibeltext', sp.length >= 3 && sp[0].t === await page.evaluate(() => document.querySelector('#stage h1').textContent) && sp.slice(1).some(x => /^Und /.test(x.t)) && sp.every(x => x.lang === 'de-DE'), sp.map(x => x.t.slice(0, 40)));
    ok('Vorlesen: Spieler nennt die Stelle, der Vers ist markiert', pl.open && /^Markus 3,2\d$/.test(pl.label) && !!pl.mark, pl);
    await page.keyboard.press('v'); await rest(page, 400); await said(page); await rest(page, 700);
    sp = await said(page); ok('Vorlesen: Taste V hält an', !sp.length && await page.evaluate(() => document.querySelector('[data-pl=toggle]').getAttribute('aria-label') === 'Weiter vorlesen'), sp.length);
    await page.click('[data-pl=close]');
    ok('Vorlesen beenden: Spieler weg, nichts mehr markiert', await page.evaluate(() => document.querySelector('#player').hidden && !document.querySelector('.say-on') && !document.documentElement.hasAttribute('data-ra')));
    await page.click('.v >> nth=4'); await rest(page);
    s = await state(page); ok('Vers im Lesetext antippen taucht ein', s.hash === '#/MRK/3/20/24', s);
    // Vers: Wort antippen verbindet Übersetzung und Urtext
    await page.waitForSelector('.dw'); await page.click('.dw >> nth=2');
    const on = await page.evaluate(() => ({dw: [...document.querySelectorAll('.dw.on')].map(x => x.textContent), ow: [...document.querySelectorAll('.ow.on')].map(x => x.textContent),
      wd: document.querySelector('.wd').textContent, tr: [...document.querySelectorAll('.u .tr')].map(x => x.textContent.trim()).filter(Boolean).length}));
    ok('Wort im Vers antippen hebt den Urtext hervor', on.dw.join() === 'ein Reich' && on.ow.join() === 'βασιλεία' && /ein Reich/.test(on.wd), on);
    ok('Umschrift unter den griechischen Wörtern', on.tr >= 10, on.tr);
    await said(page); await page.click('.wd [data-speak]'); await rest(page, 200);
    sp = await said(page); ok('Anhören: das gewählte Wort auf Griechisch', sp.length === 1 && sp[0].lang === 'el-GR' && /βασιλ/.test(sp[0].t.normalize('NFC')), sp);
    await rest(page, 400); await page.click('.count [data-speak]'); await rest(page, 200);
    sp = await said(page); ok('Anhören: der ganze Vers im Urtext', sp.length === 1 && sp[0].lang === 'el-GR' && sp[0].t.split(' ').length >= 8, sp);
    await rest(page, 400);
    ln = await lines(page); ok('Kaum Linien (Vers)', ln.length <= 1, ln);
    wb = await wobble(page); ok('Keine Spalte lässt sich seitlich schieben (Vers)', !wb.length, wb);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Vers)', !eg.length, eg);
    // Verweis im Text führt ans Ziel
    await page.click('#sec-quer a >> nth=0'); await rest(page, 3500);
    s = await state(page); ok('Querverweis führt ans Ziel', s.hash.startsWith('#/1CO/1'), s);
    await page.fill('#q', 'Jona 2'); await page.keyboard.press('Enter'); await rest(page, 2500);
    s = await state(page); ok('Suche nach Buch und Kapitel', s.hash === '#/JON/2', s);
    await page.click('#aa');
    ok('Schriftgrösse wechselt', await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--fs').trim() === '1.12'));
    await page.click('#aa'); await page.click('#aa');
    // Lesen: auf jeder Ebene blendet der Schalter alles ausser dem Bibeltext aus; zurück steht man auf derselben Flughöhe
    const reader = () => page.evaluate(() => { const line = document.querySelector('.bar').getBoundingClientRect().bottom + 12, v = [...document.querySelectorAll('#reader .rv')].find(e => e.getBoundingClientRect().bottom > line);
      return {read: document.documentElement.hasAttribute('data-read'), main: getComputedStyle(document.querySelector('main')).display, verses: document.querySelectorAll('#reader .rv').length,
        boxes: [...document.querySelectorAll('.box,.tabs,#alt,#rail')].filter(e => e.offsetParent).length, where: document.querySelector('#where').textContent, first: v ? v.dataset.v : '', pressed: document.querySelector('.md[aria-pressed=true]').dataset.mode}; });
    await page.goto(URL + '#/MRK/4'); await rest(page, 1800);
    await page.click('.md[data-mode=read]'); await rest(page, 1600);
    let rd = await reader();
    ok('Lesen im Kapitel: nur der Bibeltext, an dieser Stelle', rd.read && rd.main === 'none' && rd.boxes === 0 && rd.verses > 600 && rd.where === 'Markus 4' && rd.first === '4.1' && rd.pressed === 'read', rd);
    ok('Lesen: der Text steht in einer Spalte in Literata, ohne Linien, nichts läuft seitlich über', await page.evaluate(() => { const p = document.querySelector('#reader p'), w = p.getBoundingClientRect().width;
      return /Literata/.test(getComputedStyle(p).fontFamily) && w > 400 && w < 760 && document.documentElement.scrollWidth <= document.documentElement.clientWidth; }) && !(await lines(page)).length);
    await said(page); await page.keyboard.press('v'); await rest(page, 3400);   // Kapitel, Pause, Zwischentitel, Pause, dann der Text
    sp = await said(page); ok('Vorlesen im Lesen: ab der Stelle oben im Bild (Kapitel, Zwischentitel, Text), fortlaufend', sp.length >= 3 && sp[0].t === 'Markus 4' && sp[1].t === await page.evaluate(() => document.querySelector('#rd-c4 ~ .rd-part').textContent) && /am See zu lehren/.test(sp.map(x => x.t).join(' ')), sp.map(x => x.t.slice(0, 30)));
    await page.click('[data-pl=close]');
    await page.keyboard.press('ArrowRight'); await rest(page, 900);
    rd = await reader(); ok('Lesen: Pfeil rechts geht ein Kapitel weiter', rd.where === 'Markus 5' && rd.first === '5.1', rd);
    await page.mouse.move(700, 500); await page.mouse.wheel(0, 900); await rest(page, 700);
    // Neuladen mitten im Lesen (Smartphones laden Tabs im Hintergrund neu): dieselbe Ansicht, derselbe Vers oben
    const before = await reader(); await page.reload(); await rest(page, 2600);
    rd = await reader(); ok('Lesen: nach dem Neuladen am selben Vers', rd.read && before.first !== '5.1' && rd.first === before.first && rd.where === 'Markus 5' && rd.verses > 600, [before.first, rd]);
    // Schrift grösser stellen im Lesen: der Umbruch des ganzen Buchs ändert sich, die Stelle bleibt (hier ohne die Hilfe des Browsers,
    // der die Stelle von sich aus hält; Safari tut das nicht)
    await page.addStyleTag({content: '*{overflow-anchor:none!important}'});
    await page.mouse.wheel(0, -40); await rest(page, 600);   // ein wenig zurück: die Leiste mit «Aa» kommt wieder
    const small = await reader();
    await page.click('#aa'); await rest(page, 700);
    const big = await reader(), fs = await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--fs').trim());
    ok('Lesen: Schrift grösser stellen behält die Stelle', fs === '1.12' && small.first !== '5.1' && big.first === small.first, [fs, small.first, big.first]);
    await page.click('#aa'); await page.click('#aa'); await rest(page, 500);
    await page.mouse.wheel(0, 300); await rest(page, 700);
    await page.keyboard.press('Escape'); await rest(page, 1500);
    s = await state(page);
    ok('Lesen verlassen: dieselbe Flughöhe an der gelesenen Stelle', s.hash === '#/MRK/5' && s.lv === '4' && await page.evaluate(() => !document.documentElement.hasAttribute('data-read') && document.querySelector('#stage h1').textContent === 'Markus 5'), s);
    // Mitten im Flug (vom Kapitel hinauf zur Bibel, Ebene um Ebene) ins Lesen wechseln: der Rest des Wegs entfällt, gelesen wird am
    // Ziel (über dem Buch: an der zuletzt gelesenen Stelle), und zurück steht man am Ziel, nicht auf einer Zwischenebene
    await page.goto(URL + '#/'); await rest(page, 500);
    const midLv = (await state(page)).lv;
    await page.keyboard.press('l'); await rest(page, 1700);
    rd = await reader(); await page.keyboard.press('l'); await rest(page, 1500); s = await state(page);
    ok('Lesen mitten im Flug: gelesen wird am Ziel, zurück steht man am Ziel', midLv !== '0' && rd.read && rd.where === 'Markus 5' && s.hash === '#/' && s.lv === '0' && await page.evaluate(() => document.querySelector('#stage h1').textContent === 'Die Bibel'), [midLv, rd, s]);
    for (const [h, name, lv] of [['#/', 'Bibel', '0'], ['#/MRK', 'Buch', '3'], ['#/MRK/3/20', 'Abschnitt', '5'], ['#/MRK/3/20/24', 'Vers', '6'], ['#/GEN/1', 'Kapitel ohne Bibeltext', '4']]) {
      await page.goto(URL + h); await page.waitForFunction(lv => document.documentElement.dataset.lv === lv && !document.documentElement.dataset.zoom, lv); await rest(page, 900);
      await page.keyboard.press('l'); await rest(page, 1500);
      rd = await reader(); const want = {Bibel: /^Markus 5$/, Buch: /^Markus( 1)?$/, Abschnitt: /^Markus 3$/, Vers: /^Markus 3$/, 'Kapitel ohne Bibeltext': /^1\. Mose$/}[name];
      const fine = rd.read && rd.main === 'none' && rd.boxes === 0 && want.test(rd.where) && (name === 'Kapitel ohne Bibeltext' ? rd.verses === 0 && await page.locator('#reader .empty a').count() >= 10 : rd.verses > 600);
      await page.keyboard.press('l'); await rest(page, 1300); s = await state(page);
      ok(`Lesen auf der Ebene ${name}, und zurück an dieselbe Stelle`, fine && s.hash === h, [rd, s]);
    }
    await page.keyboard.press('?'); await rest(page, 500);
    ok('Steuerung: Taste ? zeigt Tasten und Gesten', await page.evaluate(() => document.querySelector('#sheet').open && document.querySelectorAll('#sheet kbd').length >= 8));
    await page.keyboard.press('Escape'); await rest(page, 300);
    // Trackpad: zwei Finger spreizen kommt als Rad mit ctrl
    await page.goto(URL + '#/g/GROUP-06'); await page.reload(); await page.waitForSelector('.box'); await rest(page, 2200);
    const bb = await page.locator('.box >> nth=1').boundingBox();
    await page.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2);
    await page.keyboard.down('Control');
    for (let i = 0; i < 4; i++) { await page.mouse.wheel(0, -6); await page.waitForTimeout(30); }
    const mid = await page.evaluate(() => !!document.querySelector('.box.aim'));
    for (let i = 0; i < 4; i++) { await page.mouse.wheel(0, -6); await page.waitForTimeout(30); }
    await page.keyboard.up('Control'); await rest(page);
    s = await state(page); ok('Trackpad spreizen: Box wächst mit, dann eintauchen', mid && s.hash === '#/MRK', s);
    await page.keyboard.down('Control');
    for (let i = 0; i < 8; i++) { await page.mouse.wheel(0, 6); await page.waitForTimeout(30); }
    await page.keyboard.up('Control'); await rest(page);
    s = await state(page); ok('Trackpad zusammenziehen: auftauchen', s.hash === '#/g/GROUP-06', s);
    // Kapitel ohne Bibeltext nennt einen Ausweg
    await page.goto(URL + '#/GEN/1'); await rest(page, 1200);
    ok('Kapitel ohne Bibeltext nennt Bücher mit Text', await page.locator('.empty.more a').count() >= 10);
    // Regeln der Darstellung (docs/EBENEN-ZOOM.md)
    await page.goto(URL + '#/MRK/4/35'); await page.reload(); await page.waitForSelector('.ow'); await rest(page, 1200);
    s = await state(page); ok('Adresse ohne Abschnittsanfang führt zum Vers', s.lv === '6' && await page.evaluate(() => document.querySelector('h1').textContent === 'Markus 4,35'), s);
    await page.goto(URL + '#/MRK/4/99'); await rest(page, 1500);
    s = await state(page); ok('Adresse mit unbekanntem Vers führt zum Kapitel', s.lv === '4', s);
    const band = await page.evaluate(() => { const o = document.querySelector('.pic>svg'), t = o && o.querySelector('svg.ill-tile'), inner = t && t.querySelector('g>svg');
      return inner ? {n: o.querySelectorAll('text.pn-n').length, vb: +o.getAttribute('viewBox').split(' ')[3], h: +t.getAttribute('height'), inner: +inner.getAttribute('height')} : null; });
    ok('Strukturbild ohne leeres Band unter den Feldern', band && band.n === 0 && band.vb === band.h && Math.abs(band.h - band.inner) < 1, band);
    await page.goto(URL + '#/LUK/2'); await rest(page, 1800);
    const art = await page.evaluate(() => ({heads: [...document.querySelectorAll('#sec-kunst h3')].map(x => x.textContent), caps: [...document.querySelectorAll('#sec-kunst figcaption')].map(x => x.textContent).join(' ')}));
    ok('Kunst: eine Überschrift je Textteil, keine Platzhalter', art.heads.length >= 2 && new Set(art.heads).size === art.heads.length && !/unknown/i.test(art.caps), art.heads);
    await page.goto(URL + '#/MAT/5/1'); await rest(page, 2000);
    const long = await page.evaluate(() => { const h = document.querySelector('h1'), rows = {};
      document.querySelectorAll('.tab').forEach(t => { const y = Math.round(t.getBoundingClientRect().top); rows[y] = (rows[y] || 0) + 1; });
      return {cls: h.className, size: parseFloat(getComputedStyle(h).fontSize), rows: Object.values(rows)}; });
    await page.goto(URL + '#/MRK'); await rest(page, 1500);
    const short = await page.evaluate(() => parseFloat(getComputedStyle(document.querySelector('h1')).fontSize));
    ok('Lange Titel stehen kleiner', long.cls === 'h3' && long.size < short * .75, [long, short]);
    ok('Themen in zwei Zeilen: keine Zeile mit einem einzelnen Thema', long.rows.length <= 2 && (long.rows.length < 2 || Math.min(...long.rows) >= 2), long.rows);
    await page.goto(URL + '#/t/NT'); await rest(page, 1500);
    const mm = await page.evaluate(() => { const g = document.querySelector('.boxes'); return {mm: !!g.dataset.mm, lines: +g.dataset.lines}; });
    ok('Boxen: Vorschau der übernächsten Ebene nur, wo auch der Satz Platz hat', mm.lines >= 1, mm);
    await page.setViewportSize({width: 1024, height: 700}); await page.goto(URL + '#/MAT/5/1/3'); await rest(page, 1800);
    const cut = await page.evaluate(() => { const p = document.querySelector('#path'); return {cut: p.classList.contains('cut'), left: p.scrollLeft, over: p.scrollWidth > p.clientWidth}; });
    ok('Pfad bei wenig Platz: das Ende bleibt sichtbar, der Anfang läuft aus', cut.over && cut.left > 0 && cut.cut, cut);
    ok('Breit ohne Skriptfehler und ohne fehlende Dateien', !errs.length, [...new Set(errs)].slice(0, 4));
    await ctx.close();
  }

  // ---------------------------------------------------------------- schmal, mit Berührung
  {
    const ctx = await browser.newContext({viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true, userAgent: devices['iPhone 13'].userAgent}); await ctx.addInitScript(SPEECH);
    // in jedem Bild messen, ob die Seite breiter ist als das Fenster: auch für einen Augenblick (Box wächst unter den Fingern,
    // Rahmen weicht beim Wischen) darf sie sich nicht seitlich schieben lassen
    await ctx.addInitScript(() => { window.__wide = 0; const f = () => { const d = document.documentElement; if (d) window.__wide = Math.max(window.__wide, d.scrollWidth - d.clientWidth); requestAnimationFrame(f); }; requestAnimationFrame(f); });
    const page = await ctx.newPage(), errs = []; watch(page, errs);
    const cdp = await ctx.newCDPSession(page);
    const touch = (type, pts) => cdp.send('Input.dispatchTouchEvent', {type, touchPoints: pts.map((p, i) => ({x: p[0], y: p[1], id: i}))});
    const pinch = async (cx, cy, from, to) => {
      await touch('touchStart', [[cx - from, cy], [cx + from, cy]]);
      for (let i = 1; i <= 10; i++) { const d = from + (to - from) * i / 10; await touch('touchMove', [[cx - d, cy], [cx + d, cy]]); await page.waitForTimeout(16); }
      const mid = await page.evaluate(() => ({aim: !!document.querySelector('.aim'), go: !!document.querySelector('.go'), rise: document.documentElement.hasAttribute('data-rise')}));
      await touch('touchEnd', []);
      return mid;
    };
    const drag = async (x, y, dx, dy) => {
      await touch('touchStart', [[x, y]]);
      for (let i = 1; i <= 8; i++) { await touch('touchMove', [[x + dx * i / 8, y + dy * i / 8]]); await page.waitForTimeout(16); }
      await touch('touchEnd', []);
    };
    const centre = async sel => { await page.locator(sel).evaluate(e => e.scrollIntoView({block: 'center'})); await page.waitForTimeout(300); const b = await page.locator(sel).boundingBox(); return [b.x + b.width / 2, b.y + b.height / 2]; };
    // gemessen an der Breite des Dokuments, nicht an innerWidth: mit nachgestelltem Smartphone wächst innerWidth mit dem Inhalt mit,
    // und ein Überstand von wenigen Pixeln (die Seite liesse sich seitlich schieben) bliebe unbemerkt
    const fits = () => page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth);
    await page.goto(URL + '#/g/GROUP-06'); await page.waitForSelector('.box'); await rest(page, 2200);
    let order = await page.evaluate(() => [...document.querySelector('.panes').children].map(x => x.className));
    ok('Schmal: zuerst Bild und Zusammenfassung, dann die Boxen, dann die Themen', order.join() === 'top,down,info', order);
    ok('Schmal: Leiste unten mit vier Bedienelementen', await page.locator('#dock .dk').count() === 4);
    const small = await page.evaluate(() => Math.min(...[...document.querySelectorAll('#dock .dk')].map(e => Math.min(e.offsetWidth, e.offsetHeight))));
    ok('Schmal: Bedienelemente mindestens 44 px', small >= 44, small);
    ok('Schmal: nichts läuft seitlich über (Gruppe)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Gruppe)', !(await edge(page)).length, await edge(page));
    let wb = await wobble(page); ok('Schmal: nichts lässt sich seitlich um wenige Pixel schieben (Gruppe)', !wb.length, wb);
    let ln = await lines(page); ok('Schmal: kaum Linien (Gruppe)', ln.length <= 1, ln);
    let [x, y] = await centre('.box >> nth=1');
    let mid = await pinch(x, y, 30, 70); await rest(page);
    let s = await state(page); ok('Zwei Finger auseinander auf einer Box: eintauchen', mid.aim && mid.go && s.hash === '#/MRK', {mid, s});
    ok('Schmal: nichts läuft seitlich über (Buch)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Buch)', !(await edge(page)).length, await edge(page));
    mid = await pinch(195, 420, 90, 40); await rest(page);
    s = await state(page); ok('Zwei Finger zusammen: auftauchen', mid.rise && s.hash === '#/g/GROUP-06', {mid, s});
    await pinch(195, 420, 60, 66); await rest(page, 700);
    s = await state(page); const left = await page.evaluate(() => ({aim: document.querySelectorAll('.aim').length, tr: document.querySelector('.frame').style.transform}));
    ok('Kleine Geste bleibt ohne Wirkung und federt zurück', s.hash === '#/g/GROUP-06' && !left.aim && !left.tr, left);
    await drag(300, 330, -180, 8); await rest(page);
    s = await state(page); ok('Nach links wischen: weiter', s.hash === '#/g/GROUP-07', s);
    await drag(80, 330, 180, 8); await rest(page);
    s = await state(page); ok('Nach rechts wischen: zurück', s.hash === '#/g/GROUP-06', s);
    await drag(200, 600, 8, -240); await rest(page, 600);
    s = await state(page); ok('Senkrecht ziehen scrollt die Seite', s.hash === '#/g/GROUP-06' && await page.evaluate(() => scrollY > 50));
    await page.evaluate(() => scrollTo(0, 0));
    [x, y] = await centre('.box >> nth=1'); await page.touchscreen.tap(x, y); await rest(page);
    s = await state(page); ok('Tippen auf Box taucht ein', s.hash === '#/MRK', s);
    await page.tap('.dk-next'); await rest(page);
    s = await state(page); ok('Leiste: weiter', s.hash === '#/LUK', s);
    await page.tap('.dk-prev'); await rest(page);
    await page.tap('.dk-up'); await rest(page);
    s = await state(page); ok('Leiste: auftauchen', s.hash === '#/g/GROUP-06', s);
    await page.tap('.gauge'); await rest(page, 700);
    ok('Leiste: Höhenmesser öffnet das Blatt «Wo du bist»', await page.evaluate(() => document.querySelector('#sheet').open && document.querySelectorAll('#sheet .ladder li').length === 7));
    await page.tap('#sheet .ladder a >> nth=0'); await rest(page, 2600);
    s = await state(page); ok('Blatt: Ebene antippen taucht auf und schliesst das Blatt', s.hash === '#/' && await page.evaluate(() => !document.querySelector('#sheet').open), s);
    order = await page.evaluate(() => [...document.querySelector('.panes').children].map(x => x.className));
    ok('Schmal, Bibel: Frage und Einstiege, dann die Testamente, dann die Themen', order.join() === 'top,down,info' && await page.locator('.top .ask').count() === 1, order);
    ok('Schmal: nichts läuft seitlich über (Bibel)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Bibel)', !(await edge(page)).length, await edge(page));
    wb = await wobble(page); ok('Schmal: nichts lässt sich seitlich um wenige Pixel schieben (Bibel)', !wb.length, wb);
    await page.goto(URL + '#/MRK/3/20'); await page.reload(); await page.waitForSelector('.v'); await rest(page, 1500);
    order = await page.evaluate(() => [...document.querySelector('.panes').children].map(x => x.className));
    ok('Schmal, Abschnitt: der Bibeltext steht zuerst', order.join() === 'down,info', order);
    ok('Schmal: nichts läuft seitlich über (Abschnitt)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Abschnitt)', !(await edge(page)).length, await edge(page));
    wb = await wobble(page); ok('Schmal: nichts lässt sich seitlich um wenige Pixel schieben (Abschnitt)', !wb.length, wb);
    // Lesen schmal: ein Knopf oben nennt die andere Ansicht; im Lesen bleibt nur der Text, Antippen blendet die Leiste aus und ein
    await page.tap('.md[data-mode=read]'); await rest(page, 1600);
    const rdm = await page.evaluate(() => ({read: document.documentElement.hasAttribute('data-read'), dock: getComputedStyle(document.querySelector('#dock')).display, verses: document.querySelectorAll('#reader .rv').length,
      where: document.querySelector('#where').textContent, btn: [...document.querySelectorAll('.md')].filter(b => b.offsetParent).map(b => b.textContent).join(), over: document.documentElement.scrollWidth > document.documentElement.clientWidth}));
    ok('Schmal, Lesen: nur der Bibeltext, die Leiste unten ist weg, oben steht der Weg zurück', rdm.read && rdm.dock === 'none' && rdm.verses > 600 && rdm.where === 'Markus 3' && rdm.btn === 'Entdecken' && !rdm.over, rdm);
    await page.touchscreen.tap(195, 520); await rest(page, 400);
    const calm1 = await page.evaluate(() => document.documentElement.hasAttribute('data-calm'));
    await page.touchscreen.tap(195, 520); await rest(page, 400);
    const calm2 = await page.evaluate(() => document.documentElement.hasAttribute('data-calm'));
    ok('Schmal, Lesen: Antippen blendet die Leiste aus und wieder ein', calm1 && !calm2, [calm1, calm2]);
    await said(page); await page.tap('#rdsay'); await rest(page, 1200);
    const spm = await said(page);   // die Stelle beginnt mit einem Zwischentitel: der wird zuerst gelesen, dann der Text
    ok('Schmal, Lesen: Vorlesen startet oben in der Leiste an der Stelle, der Spieler steht unten', spm.length >= 2 && spm[0].t === await page.evaluate(() => document.querySelector('#reader .rv[data-v="3.20"]').parentElement.previousElementSibling.textContent) && /^Und er kommt in ein Haus/.test(spm[1].t) && await page.evaluate(() => !document.querySelector('#player').hidden), spm.map(x => x.t.slice(0, 30)));
    await page.tap('[data-pl=close]');
    await page.tap('.md[data-mode=zoom]'); await rest(page, 1600);
    s = await state(page); ok('Schmal: zurück zu «Entdecken» an derselben Stelle', s.hash === '#/MRK/3/20' && await page.evaluate(() => !document.documentElement.hasAttribute('data-read')), s);
    await page.locator('.v >> nth=4').evaluate(e => e.scrollIntoView({block: 'center'})); await page.waitForTimeout(300);
    const vb = await page.locator('.v >> nth=4').boundingBox();
    await pinch(vb.x + 120, vb.y + 12, 30, 80); await rest(page);
    s = await state(page); ok('Zwei Finger auseinander auf einem Vers: eintauchen', s.lv === '6', s);
    await page.waitForSelector('.ow'); await page.tap('.ow >> nth=2');
    const on = await page.evaluate(() => [document.querySelectorAll('.dw.on').length, document.querySelectorAll('.ow.on').length]);
    ok('Wort im Urtext antippen hebt die Übersetzung hervor', on[0] >= 1 && on[1] >= 1, on);
    ok('Schmal: nichts läuft seitlich über (Vers)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Vers)', !(await edge(page)).length, await edge(page));
    await page.tap('#q'); await page.keyboard.type('Rut'); await page.keyboard.press('Enter'); await rest(page, 2500);
    s = await state(page); ok('Schmal: Suche öffnet sich über die Leiste', s.hash === '#/RUT', s);
    const widest = await page.evaluate(() => window.__wide);
    ok('Schmal: die Seite war nie breiter als das Fenster, auch nicht während Gesten und Übergängen', widest <= 0, widest);
    ok('Schmal ohne Skriptfehler und ohne fehlende Dateien', !errs.length, [...new Set(errs)].slice(0, 4));
    await ctx.close();
  }

  await browser.close(); srv.close();
  if (fails.length) { console.log(fails.map(x => 'FEHLER: ' + x).join('\n')); process.exit(1); }
  console.log(`PASS: Ebenen-Zoom bedient (${passed} Prüfungen): Eintauchen und Auftauchen mit Klick, Tasten, Trackpad und zwei Fingern, seitwärts mit Pfeilen und Wischen, ` +
    'Höhenmesser mit Spur, Flug, Wort für Wort, Lesen ohne Ablenkung auf jeder Ebene, Vorlesen und Anhören (Sprachausgabe nachgestellt), Aufbau schmal, Leiste unten, Blatt, ' +
    'Regeln der Darstellung (schlicht, kaum Linien, nichts wackelt seitlich), kein Überlaufen, keine Skriptfehler. Nicht geprüft: echte Geräte, echte Stimmen, Bildschirmleser.');
})().catch(e => { console.log('FEHLER: Abbruch: ' + String(e.message).split('\n').slice(0, 3).join(' / ')); process.exit(1); });
