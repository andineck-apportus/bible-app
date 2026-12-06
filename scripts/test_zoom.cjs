#!/usr/bin/env node
// Prototyp «Ebenen-Zoom» (app/zoom/template.html) im echten Browser bedienen: breit (Laptop) und schmal (Smartphone mit Berührung).
// Geprüft wird die Bedienung, nicht der Inhalt: Eintauchen und Auftauchen (Klick, Tasten, Trackpad, zwei Finger), seitwärts
// (Pfeile, Wischen), Höhenmesser mit gemerkter Spur, Flug durch die Ebenen (Zufall, Verweise), Wort für Wort im Vers, Aufbau
// schmal (Weg nach unten zuerst, ab Abschnitt der Bibeltext zuerst), Leiste unten und Blatt «Wo du bist», kein seitliches
// Überlaufen, keine Skriptfehler, kein Hinweis auf KI oder Modelle in der Seite (AGENTS.md); dazu die Regeln der Darstellung aus
// docs/EBENEN-ZOOM.md (Titelgrösse nach Länge, kein leeres Band am Strukturbild, Themen und Pfad, Adressen, Kunst).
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
    const ctx = await browser.newContext({viewport: {width: 1440, height: 900}});
    const page = await ctx.newPage(), errs = []; watch(page, errs);
    await page.goto(URL + '#/'); await page.waitForSelector('.box'); await rest(page, 1800);
    let s = await state(page);
    const home = await page.evaluate(() => ({boxes: document.querySelectorAll('.box').length, stops: document.querySelectorAll('#alt li').length,
      rows: document.querySelectorAll('.mm.rows .mr').length, cells: document.querySelectorAll('.mm.rows i').length, text: document.body.innerText,
      font: getComputedStyle(document.querySelector('h1')).fontFamily, s: getComputedStyle(document.documentElement).getPropertyValue('--s').trim()}));
    ok('Bibel: zwei Boxen, Höhenmesser mit sieben Ebenen', s.lv === '0' && home.boxes === 2 && home.stops === 7, home.boxes + '/' + home.stops);
    ok('Bibel: Vorschau zeigt zehn Gruppen mit 66 Büchern', home.rows === 10 && home.cells === 66, home.rows + '/' + home.cells);
    ok('Kein Hinweis auf KI oder Modelle in der Seite', !/\bKI\b|Claude|künstliche Intelligenz|OpenAI|GPT/.test(home.text));
    ok('Titel in Literata', /Literata/.test(home.font), home.font);
    await page.click('.box >> nth=1'); await rest(page);
    s = await state(page); ok('Klick auf Box taucht ein', s.hash === '#/t/NT', s);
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
    await page.click('#alt li.trail a >> nth=1'); await rest(page, 2800);
    s = await state(page); ok('Spur: wieder eintauchen bis zum Abschnitt', s.hash === target, s);
    // Abschnitt: Vers antippen taucht ein
    await page.goto(URL + '#/MRK/3/20'); await page.reload(); await page.waitForSelector('.v'); await rest(page, 1500);
    await page.click('.v >> nth=4'); await rest(page);
    s = await state(page); ok('Vers im Lesetext antippen taucht ein', s.hash === '#/MRK/3/20/24', s);
    // Vers: Wort antippen verbindet Übersetzung und Urtext
    await page.waitForSelector('.dw'); await page.click('.dw >> nth=2');
    const on = await page.evaluate(() => ({dw: [...document.querySelectorAll('.dw.on')].map(x => x.textContent), ow: [...document.querySelectorAll('.ow.on')].map(x => x.textContent),
      wd: document.querySelector('.wd').textContent, tr: [...document.querySelectorAll('.u .tr')].map(x => x.textContent.trim()).filter(Boolean).length}));
    ok('Wort im Vers antippen hebt den Urtext hervor', on.dw.join() === 'ein Reich' && on.ow.join() === 'βασιλεία' && /ein Reich/.test(on.wd), on);
    ok('Umschrift unter den griechischen Wörtern', on.tr >= 10, on.tr);
    // Verweis im Text führt ans Ziel
    await page.click('#sec-quer a >> nth=0'); await rest(page, 3500);
    s = await state(page); ok('Querverweis führt ans Ziel', s.hash.startsWith('#/1CO/1'), s);
    await page.fill('#q', 'Jona 2'); await page.keyboard.press('Enter'); await rest(page, 2500);
    s = await state(page); ok('Suche nach Buch und Kapitel', s.hash === '#/JON/2', s);
    await page.click('#aa');
    ok('Schriftgrösse wechselt', await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--fs').trim() === '1.12'));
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
    const ctx = await browser.newContext({viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true, userAgent: devices['iPhone 13'].userAgent});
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
    const fits = () => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1);
    await page.goto(URL + '#/g/GROUP-06'); await page.waitForSelector('.box'); await rest(page, 2200);
    let order = await page.evaluate(() => [...document.querySelector('.panes').children].map(x => x.className));
    ok('Schmal: zuerst Bild und Zusammenfassung, dann die Boxen, dann die Themen', order.join() === 'top,down,info', order);
    ok('Schmal: Leiste unten mit vier Bedienelementen', await page.locator('#dock .dk').count() === 4);
    const small = await page.evaluate(() => Math.min(...[...document.querySelectorAll('#dock .dk')].map(e => Math.min(e.offsetWidth, e.offsetHeight))));
    ok('Schmal: Bedienelemente mindestens 44 px', small >= 44, small);
    ok('Schmal: nichts läuft seitlich über (Gruppe)', await fits());
    let [x, y] = await centre('.box >> nth=1');
    let mid = await pinch(x, y, 30, 70); await rest(page);
    let s = await state(page); ok('Zwei Finger auseinander auf einer Box: eintauchen', mid.aim && mid.go && s.hash === '#/MRK', {mid, s});
    ok('Schmal: nichts läuft seitlich über (Buch)', await fits());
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
    await page.goto(URL + '#/MRK/3/20'); await page.reload(); await page.waitForSelector('.v'); await rest(page, 1500);
    order = await page.evaluate(() => [...document.querySelector('.panes').children].map(x => x.className));
    ok('Schmal, Abschnitt: der Bibeltext steht zuerst', order.join() === 'down,info', order);
    ok('Schmal: nichts läuft seitlich über (Abschnitt)', await fits());
    await page.locator('.v >> nth=4').evaluate(e => e.scrollIntoView({block: 'center'})); await page.waitForTimeout(300);
    const vb = await page.locator('.v >> nth=4').boundingBox();
    await pinch(vb.x + 120, vb.y + 12, 30, 80); await rest(page);
    s = await state(page); ok('Zwei Finger auseinander auf einem Vers: eintauchen', s.lv === '6', s);
    await page.waitForSelector('.ow'); await page.tap('.ow >> nth=2');
    const on = await page.evaluate(() => [document.querySelectorAll('.dw.on').length, document.querySelectorAll('.ow.on').length]);
    ok('Wort im Urtext antippen hebt die Übersetzung hervor', on[0] >= 1 && on[1] >= 1, on);
    ok('Schmal: nichts läuft seitlich über (Vers)', await fits());
    await page.tap('#q'); await page.keyboard.type('Rut'); await page.keyboard.press('Enter'); await rest(page, 2500);
    s = await state(page); ok('Schmal: Suche öffnet sich über die Leiste', s.hash === '#/RUT', s);
    ok('Schmal ohne Skriptfehler und ohne fehlende Dateien', !errs.length, [...new Set(errs)].slice(0, 4));
    await ctx.close();
  }

  await browser.close(); srv.close();
  if (fails.length) { console.log(fails.map(x => 'FEHLER: ' + x).join('\n')); process.exit(1); }
  console.log(`PASS: Ebenen-Zoom bedient (${passed} Prüfungen): Eintauchen und Auftauchen mit Klick, Tasten, Trackpad und zwei Fingern, seitwärts mit Pfeilen und Wischen, ` +
    'Höhenmesser mit Spur, Flug, Wort für Wort, Aufbau schmal, Leiste unten, Blatt, Regeln der Darstellung, kein Überlaufen, keine Skriptfehler. Nicht geprüft: echte Geräte, Bildschirmleser.');
})().catch(e => { console.log('FEHLER: Abbruch: ' + String(e.message).split('\n').slice(0, 3).join(' / ')); process.exit(1); });
