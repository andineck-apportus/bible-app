#!/usr/bin/env node
// Prototyp «Ebenen-Zoom» (app/zoom/template.html) im echten Browser bedienen: breit (Laptop) und schmal (Smartphone mit Berührung).
// Geprüft wird die Bedienung, nicht der Inhalt: Eintauchen und Auftauchen (Klick, Tasten, Trackpad, zwei Finger), seitwärts
// (Pfeile, Wischen), Höhenmesser mit gemerkter Spur, Flug durch die Ebenen (Zufall, Verweise), Wort für Wort im Vers, Aufbau
// schmal (Weg nach unten zuerst, ab Kapitel der Bibeltext zuerst), Leiste unten und Blatt «Wo du bist», kein seitliches
// Überlaufen, keine Skriptfehler, kein Hinweis auf KI oder Modelle in der Seite (AGENTS.md); dazu die Regeln der Darstellung aus
// docs/EBENEN-ZOOM.md (Titelgrösse nach Länge, Titel in der Farbe der Ebene, kein leeres Band am Strukturbild, Pfad, Adressen,
// Kunst; schlicht: neutrale Flächen, kaum Linien, keine Spalte lässt sich seitlich um wenige Pixel schieben; Steckbrief: die Ebene
// zeigt von sich aus ein Bild und einen Satz, alles Weitere steht unter «Vertiefen»), das Lesen ohne Ablenkung auf jeder Ebene
// (gemerkt über Neuladen und Tab hinaus) und das Vorlesen (mit nachgestellter Sprachausgabe: geprüft wird, was in welcher
// Reihenfolge gesprochen würde, nicht der Klang).
// Vierte Fassung: Kapitel als Leseebene mit allen Abschnitten und «Weiter», Merkbild des Abschnitts aus der Strukturanalyse,
// BibleProject (neben der App eingebettet, eigenständig verlinkt, immer mit Hinweis), Bildtafel der Buchgruppe, «Gross ansehen»,
// Vorlesen läuft in die nächste Ebene weiter.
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
// Adresse in der Schreibweise mit Schrägstrich, auch wenn die Fassung einfache Adressen schreibt (#MRK-3-20-4-1 → #/MRK/3/22/4.1)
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
// Linien: sichtbare Elemente der Bühne und der Leiste mit einem Rand (Regel «kaum Linien»); gezählt wird, was im Fenster steht.
// Bilder zählen nicht, auch das Merkbild nicht: dort sind Linien die Zeichnung (Rahmen, Ebenen, Gegenüber)
const lines = p => p.evaluate(() => [...document.querySelectorAll('main *, .bar *, #reader *')].filter(e => { const r = e.getBoundingClientRect();
  if (!r.width || !r.height || r.bottom < 0 || r.top > innerHeight || e.closest('svg, .merk')) return false; const cs = getComputedStyle(e);
  return ['Top', 'Right', 'Bottom', 'Left'].some(k => parseFloat(cs['border' + k + 'Width']) > 0 && cs['border' + k + 'Style'] !== 'none' && !/, 0\)$|transparent/.test(cs['border' + k + 'Color'])); })
  .map(e => e.tagName.toLowerCase() + '.' + e.className));
// Seitlich schieben lässt sich nur, was dafür gemacht ist: die Stationen der Geschichte und der Pfad. Alles andere wäre ein
// Wackeln um wenige Pixel.
const wobble = p => p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e), d = e.scrollWidth - e.clientWidth;
  if (!e.clientWidth || d <= 0 || !/auto|scroll/.test(cs.overflowX)) return false;
  return !e.matches('.story, #path'); }).map(e => e.tagName.toLowerCase() + '.' + e.className + ' +' + (e.scrollWidth - e.clientWidth)));
// Steckbrief: was die Ebene von sich aus über sich zeigt. Regel: höchstens ein Bild und ein Satz (ein ganzer, höchstens 240 Zeichen;
// er darf mit einem Zitat enden, das selbst kein Satzzeichen trägt: «… der Retter der Welt ist»);
// Reiter und Zeilen der Vertiefung sind zu, bis man «Vertiefen» antippt.
const brief = p => p.evaluate(() => { const i = document.querySelector('.info'), vis = e => !!(e && e.offsetParent && e.offsetHeight && getComputedStyle(e).visibility !== 'hidden'), lead = i.querySelector('.brief .lead'), t = lead ? lead.textContent.trim() : '', b = document.querySelector('.deepen');
  return {pics: [...i.querySelectorAll('.pic, .bp>.vid, .tafel, .merk')].filter(vis).length, painted: [...i.querySelectorAll('.brief .pic')].filter(vis).length, leads: [...i.querySelectorAll('.lead')].filter(vis).length, chars: t.length, whole: /[.!?…:][»"’”)\]]*$|»$/.test(t),
    tabs: [...i.querySelectorAll('.tab')].filter(vis).length, rows: [...i.querySelectorAll('details.row')].filter(vis).length, pill: b ? b.getAttribute('aria-expanded') : null}; });
const calmBrief = b => b.pics <= 1 && b.leads === 1 && b.chars > 0 && b.chars <= 240 && b.whole && !b.tabs && !b.rows && b.pill === 'false';
// Vertiefen: breit in der linken Spalte (#deep), schmal als Blatt
const deepState = p => p.evaluate(() => { const vis = e => !!(e && e.offsetParent && e.offsetHeight && getComputedStyle(e).visibility !== 'hidden'), sh = document.querySelector('#sheet[open] .sh-deep'), root = sh || document.querySelector('#deep'), b = document.querySelector('.deepen');
  const q = x => root ? [...root.querySelectorAll('.sec:not([hidden]) ' + x)] : [];
  return {deep: document.documentElement.hasAttribute('data-deep'), sheet: !!sh, pill: b ? b.getAttribute('aria-expanded') : null,
    tabs: root ? [...root.querySelectorAll('.tab')].map(t => t.textContent + (t.getAttribute('aria-selected') === 'true' ? '*' : '')).join('|') : '',
    rows: q('details.row').map(d => d.dataset.row), open: q('details.row[open]').map(d => d.dataset.row), ask: q('.ask').filter(vis).length,
    brief: vis(document.querySelector('.info .brief')), verse: vis(document.querySelector('.info .verse'))}; });
// Nichts steht über den Fensterrand hinaus (es wäre abgeschnitten), ausser in Streifen, die sich schieben lassen; breit auch nicht
// über den Rand seiner Spalte (Beschreibung, Boxen, Höhenmesser, Streifen), sonst ragte es in die Nachbarspalte
const edge = p => p.evaluate(() => { const all = [...document.querySelectorAll('body *')], wide = matchMedia('(min-width:861px) and (min-height:520px)').matches, cw = document.documentElement.clientWidth;
  const rolls = all.filter(e => e.scrollWidth > e.clientWidth && /auto|scroll/.test(getComputedStyle(e).overflowX));
  return all.filter(e => { const r = e.getBoundingClientRect(); if (!r.width || !r.height) return false;
    const col = wide && e.closest('.info, .down, #rail, #alt'), cr = col && col !== e ? col.getBoundingClientRect() : null;
    if (!(r.right > cw + .5 || r.left < -.5 || (cr && (r.right > cr.right + .5 || r.left < cr.left - .5)))) return false;
    return !e.closest('svg') && !rolls.some(s => s !== e && s.contains(e)) && (r.right > cw + .5 || r.left < -.5 || getComputedStyle(e).position !== 'absolute'); })
    .slice(0, 6).map(e => e.tagName.toLowerCase() + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().left) + '…' + Math.round(e.getBoundingClientRect().right)); });
// Bilder teilen sich Filter, Muster und Ausschnitte über Kennungen (url(#…)); gültig ist die erste Fassung im Dokument. Steht die in
// einem ausgeblendeten Teil (display:none, visibility:hidden), bleiben sichtbare Bilder ohne Flächen oder ganz leer.
const picRefs = p => p.evaluate(() => { const bad = new Set();
  for (const svg of document.querySelectorAll('.pic>svg')) { if (!svg.getClientRects().length) continue;
    for (const e of svg.querySelectorAll('[clip-path],[filter],[fill^="url"],[mask]')) for (const at of ['clip-path', 'filter', 'fill', 'mask']) { const m = /url\(#([^)]+)\)/.exec(e.getAttribute(at) || ''); if (!m) continue;
      const t = document.getElementById(m[1]); if (!t) { bad.add(m[1] + ' fehlt'); continue; }
      let x = t.ownerSVGElement; while (x && x.ownerSVGElement) x = x.ownerSVGElement;
      for (; x; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden') { bad.add(m[1] + ' in ausgeblendetem Teil'); break; } } } }
  return [...bad].slice(0, 6); });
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
        head: getComputedStyle(document.querySelector('.head')).backgroundColor, lvn: document.querySelector('.lvn').textContent, prog: (document.querySelector('.prog') || {textContent: ''}).textContent.trim(), say: !!document.querySelector('.head [data-say]')}; });
    ok('Schlicht: Flächen sind neutral, der Kopf hat keine eigene Fläche', look.box <= 6 && look.page <= 6 && /, 0\)$|transparent/.test(look.head), look);
    ok('Höhenmesser nennt die Ebene als Zahl; der Stand «besucht» steht erst da, wenn etwas besucht ist', look.lvn === '1/7' && look.prog === '', look);
    let bf = await brief(page); ok('Steckbrief (Bibel): ein Bild und ein Satz, sonst nichts', calmBrief(bf), bf);
    // Titel in der Farbe der Ebene (Textton --st), lesbar auf dem Grund der Seite
    const tone = () => page.evaluate(() => { const lum = c => { const [r, g, b] = c.match(/[\d.]+/g).map(Number).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
      const probe = document.createElement('i'); probe.style.color = 'var(--st)'; document.body.append(probe); const st = getComputedStyle(probe).color; probe.remove();
      const h = getComputedStyle(document.querySelector('#stage h1')).color, a = lum(h), b = lum(getComputedStyle(document.body).backgroundColor);
      return {h, st, ratio: Math.round((Math.max(a, b) + .05) / (Math.min(a, b) + .05) * 100) / 100}; });
    const t0 = await tone(); ok('Titel in der Farbe der Ebene, lesbar (mindestens 4,5:1)', t0.h === t0.st && t0.ratio >= 4.5, t0);
    let ln = await lines(page); ok('Kaum Linien (Bibel)', ln.length <= 1, ln);
    let wb = await wobble(page); ok('Keine Spalte lässt sich seitlich um wenige Pixel schieben (Bibel)', !wb.length, wb);
    let eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Bibel)', !eg.length, eg);
    await page.click('.box >> nth=1'); await rest(page);
    s = await state(page); ok('Klick auf Box taucht ein', s.hash === '#/t/NT', s);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Testament; längster Name im Höhenmesser)', !eg.length, eg);
    const s1 = await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--s').trim()), t1 = await tone();
    ok('Jede Ebene hat ihre Farbe, auch im Titel', s1 && s1 !== home.s && t1.h !== t0.h && t1.h === t1.st && t1.ratio >= 4.5, [home.s, s1, t0, t1]);
    bf = await brief(page); ok('Steckbrief (Testament): ein Bild und ein Satz, sonst nichts', calmBrief(bf), bf);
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
    ok('Besucht: der Stand zählt das besuchte Kapitel', /^1 von \d+ besucht$/.test((await page.locator('.prog').textContent()).trim()), await page.locator('.prog').textContent());
    bf = await brief(page); ok('Steckbrief (Buch): ein Bild und ein Satz, sonst nichts', calmBrief(bf), bf);
    ln = await lines(page); ok('Kaum Linien (Buch)', ln.length <= 1, ln);
    wb = await wobble(page); ok('Keine Spalte lässt sich seitlich schieben (Buch)', !wb.length, wb);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Buch)', !eg.length, eg);
    await page.click('#alt li.trail a >> nth=1'); await rest(page, 2800);
    s = await state(page); ok('Spur: wieder eintauchen bis zum Abschnitt', s.hash === target, s);
    // Abschnitt: Vers antippen taucht ein
    await page.goto(URL + '#/MRK/3/22'); await page.reload(); await page.waitForSelector('.v'); await rest(page, 1500);
    ok('Bibeltext in Literata', /Literata/.test(await page.evaluate(() => getComputedStyle(document.querySelector('.read')).fontFamily)));
    ln = await lines(page); ok('Kaum Linien (Abschnitt)', ln.length <= 1, ln);
    wb = await wobble(page); ok('Keine Spalte lässt sich seitlich schieben (Abschnitt)', !wb.length, wb);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Abschnitt)', !eg.length, eg);
    // Steckbrief und Vertiefen (breit): die Ebene zeigt ein Bild und einen Satz; «Vertiefen» am Titel öffnet die Vertiefung an ihrer Stelle
    bf = await brief(page); ok('Steckbrief (Abschnitt): ein Satz und das Merkbild, kein gemaltes Bild', calmBrief(bf) && bf.pics === 1 && bf.painted === 0, bf);
    // Merkbild: der Aufbau aus der Strukturanalyse als Form mit echtem Text, darunter die Kernworte; ein Glied zeigt seine Verse; gross ansehen
    const mk = await page.evaluate(() => { const m = document.querySelector('.brief .merk'), M = merkOf(cur), root = M && M.u[M.root];
      return m ? {nodes: m.querySelectorAll(':scope > .mk > .mk-n, :scope > .mk > .mk-ring .mk-n').length, want: root.e.length, form: m.querySelector('.mk').className, kw: m.querySelectorAll('.mk-kw li').length, kwWant: M.k.reduce((a, x) => a + x[1].length, 0),
        img: m.querySelectorAll('img, image').length, refs: m.querySelectorAll('.mk-ref').length, cap: m.querySelector('figcaption').textContent, sel: getComputedStyle(m.querySelector('.mk-l')).userSelect} : null; });
    ok('Merkbild: jedes Glied des Aufbaus mit seiner Stelle, die Kernworte darunter, echter Text ohne Bilddateien', mk && mk.nodes >= mk.want && mk.want >= 2 && mk.kw === mk.kwWant && mk.kw >= 1 && mk.img === 0 && mk.refs >= 2 && /^Merkbild/.test(mk.cap) && mk.sel !== 'none', mk);
    await page.hover('.brief .merk .mk-n >> nth=0'); await rest(page, 200);
    ok('Merkbild: ein Glied zeigt seine Verse im Text', await page.locator('.down .v.hl').count() >= 1);
    await page.click('.merk .big'); await rest(page, 400);
    const vwm = await page.evaluate(() => { const v = document.querySelector('#view'); return {open: v.open, merk: !!v.querySelector('.merk'), closed: v.querySelectorAll('details.mk-c:not([open])').length, w: v.getBoundingClientRect().width, cw: document.documentElement.clientWidth}; });
    ok('Merkbild gross ansehen: über das ganze Fenster, alle Teile aufgeklappt', vwm.open && vwm.merk && !vwm.closed && vwm.w >= vwm.cw - 1, vwm);
    await page.keyboard.press('Escape'); await rest(page, 300);
    ok('Gross ansehen schliesst mit Esc', await page.evaluate(() => !document.querySelector('#view').open));
    await page.click('.deepen'); await rest(page, 500);
    let dp = await deepState(page);
    ok('Vertiefen öffnet in der linken Spalte: Reiter «Verstehen» und «Weiterdenken», Zeilen statt Bild und Satz', dp.deep && dp.pill === 'true' && dp.tabs === 'Verstehen*|Weiterdenken' && dp.rows.length >= 4 && dp.open.length <= 1 && !dp.brief, dp);
    await page.click('details.row[data-row="umfeld"] > summary'); await rest(page, 300);
    await page.click('details.row[data-row="deut"] > summary'); await rest(page, 300);
    dp = await deepState(page); ok('Vertiefen: von den Zeilen ist immer nur eine offen', dp.open.join() === 'deut', dp.open);
    ok('Vertiefen: der Titel der geöffneten Zeile steht im Bild', await page.evaluate(() => { const i = document.querySelector('.info').getBoundingClientRect(), y = document.querySelector('details.row[data-row="deut"] > summary').getBoundingClientRect(); return y.top >= i.top && y.bottom <= i.bottom; }));
    ln = await lines(page); ok('Kaum Linien (Vertiefen offen)', ln.length <= 1, ln);
    wb = await wobble(page); ok('Keine Spalte lässt sich seitlich schieben (Vertiefen offen)', !wb.length, wb);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Vertiefen offen)', !eg.length, eg);
    await page.click('.tab[data-tab=w]'); await rest(page, 300);
    dp = await deepState(page); const q1 = await page.locator('#deep .ask .q').textContent();
    await page.click('#deep .ask .qn'); await rest(page, 200);
    ok('Vertiefen › Weiterdenken: eine Frage, «Andere Frage» blättert', dp.tabs === 'Verstehen|Weiterdenken*' && dp.ask === 1 && (await page.locator('#deep .ask .q').textContent()) !== q1, dp);
    await page.keyboard.press('Escape'); await rest(page, 300);
    dp = await deepState(page); ok('Esc schliesst die Vertiefung: wieder Bild und Satz', !dp.deep && dp.pill === 'false' && dp.brief, dp);
    // jede Ebene beginnt ruhig: Vertiefung zu, und beim Öffnen der erste Reiter
    await page.click('.deepen'); await rest(page, 300); await page.click('.tab[data-tab=w]'); await rest(page, 200);
    await page.mouse.move(5, 300); await page.keyboard.press('-'); await rest(page);
    dp = await deepState(page); bf = await brief(page);
    ok('Jede Ebene beginnt mit dem Steckbrief, die Vertiefung ist zu (Kapitel)', (await state(page)).hash === '#/MRK/3' && !dp.deep && calmBrief(bf), [dp, bf]);
    await page.click('.deepen'); await rest(page, 400);
    dp = await deepState(page); ok('Vertiefen beginnt auf jeder Ebene mit «Verstehen»', dp.deep && dp.tabs === 'Verstehen*|Weiterdenken', dp);
    ok('Kapitel mit Bibeltext: Text und Erklärung stehen nebeneinander, kein Vollbild', await page.evaluate(() => !document.querySelector('.grip') && !!document.querySelector('.down .read')));
    await page.click('.deepen'); await rest(page, 300);
    ok('Vertiefen ein zweites Mal antippen schliesst', await page.evaluate(() => !document.documentElement.hasAttribute('data-deep')));
    // Kapitel: alle Abschnitte aufgelistet, der ganze Text des Kapitels mit ihren Titeln, am Ende weiter ins nächste Kapitel
    const chp = await page.evaluate(() => ({nav: document.querySelectorAll('.secnav a').length, heads: document.querySelectorAll('.read .sech').length, want: secsOf('MRK', 3).length, verses: document.querySelectorAll('.read .v').length,
      count: document.querySelector('.down .count').textContent, next: document.querySelector('.down .next').textContent, pos: document.querySelector('.pos').textContent}));
    ok('Kapitel: alle Abschnitte aufgelistet und im Text mit Titel, der ganze Bibeltext des Kapitels', chp.want === 6 && chp.nav === 6 && chp.heads === 6 && chp.verses === 35 && /^6 Abschnitte/.test(chp.count), chp);
    await page.click('.down .next'); await rest(page);
    s = await state(page); ok('Kapitel: «Weiter» am Ende des Texts führt ins nächste Kapitel', /Weiter: Kapitel 4/.test(chp.next) && s.hash === '#/MRK/4' && await page.locator('.read .v').count() === 41, [chp.next, s]);
    await page.click('.read .sech a >> nth=1'); await rest(page);
    s = await state(page); ok('Kapitel: der Titel eines Abschnitts taucht in den Abschnitt ein', s.lv === '5' && s.hash === '#/MRK/4/10', s);
    // Vollbild der Vertiefung gibt es, wo rechts Boxen stehen (Buch)
    await page.goto(URL + '#/MRK'); await page.waitForFunction(() => document.documentElement.dataset.lv === '3' && !document.documentElement.dataset.zoom); await rest(page, 900);
    await page.click('.deepen'); await rest(page, 400);
    ok('Vollbild gibt es nur, solange die Vertiefung offen ist', await page.evaluate(() => !!document.querySelector('.grip').offsetParent));
    await page.click('.deepen'); await rest(page, 300);
    ok('Vertiefung zu: kein Vollbild', await page.evaluate(() => !document.documentElement.hasAttribute('data-deep') && !document.querySelector('.grip').offsetParent));
    // BibleProject in Testament und Buch: neben der App das Video gross an der Stelle des Bildes, Poster auf Wunsch gross; eigenständig
    // (Host lässt nichts Fremdes einbetten) nur Links. Immer mit Hinweis auf Urheber und Website direkt dabei.
    const bp = await page.evaluate(() => { const b = document.querySelector('.info .brief'), q = x => [...b.querySelectorAll(x)];
      return {vid: q('.bp>.vid .play').length, thumb: q('.bp>.vid img').map(i => new URL(i.src).host).join(), w: (b.querySelector('.bp>.vid') || b).getBoundingClientRect().width, col: b.getBoundingClientRect().width,
        acts: q('.bp-a').map(a => a.textContent), hosts: q('.bp-a[href]').map(a => new URL(a.href).host), note: (b.querySelector('.bp-n') || {textContent: ''}).textContent, noteLinks: q('.bp-n a').map(a => a.href),
        foreign: q('img, iframe').filter(e => /^https?:/.test(e.getAttribute('src') || '') && new URL(e.src).host !== location.host).length, own: q('.pic').length}; });
    ok('BibleProject: Hinweis auf Urheber und Website steht beim Inhalt', /BibleProject ist Urheber und Eigentümer/.test(bp.note) && bp.noteLinks.some(h => /bibleproject\.visiomedia\.org/.test(h)) && bp.noteLinks.some(h => /bibleproject\.com/.test(h)), bp);
    if (ART) ok('BibleProject (eigenständig): nichts Fremdes eingebettet, Video und Poster als Links, das eigene Bild bleibt', bp.foreign === 0 && bp.vid === 0 && bp.own === 1 && bp.hosts.includes('www.youtube.com') && bp.hosts.some(h => /cloudfront\.net$/.test(h)), bp);
    else {
      ok('BibleProject (neben der App): das Video steht gross an der Stelle des Bildes, das Poster lädt erst auf Wunsch', bp.vid === 1 && bp.thumb === 'i.ytimg.com' && bp.w >= bp.col * .9 && bp.own === 0 && bp.foreign === 1 && bp.acts.some(t => /^Poster \(englisch\)/.test(t)), bp);
      await page.click('.bp-a[data-view=poster]'); await rest(page, 400);
      const po = await page.evaluate(() => { const v = document.querySelector('#view'), i = v.querySelector('.vw-img img'); return {open: v.open, host: i ? new URL(i.src).host : '', cap: v.querySelector('figcaption').textContent, w: v.getBoundingClientRect().width, cw: document.documentElement.clientWidth}; });
      ok('Poster gross ansehen: über das ganze Fenster, vom Server von BibleProject, mit Hinweis', po.open && /cloudfront\.net$/.test(po.host) && /BibleProject ist Urheber und Eigentümer/.test(po.cap) && po.w >= po.cw - 1, po);
      await page.click('.vw-x'); await rest(page, 300);
      await page.click('.bp>.vid .play'); await rest(page, 300);
      ok('Video abspielen: eingebettet bei YouTube (ohne Cookies), Vollbild erlaubt', await page.evaluate(() => { const f = document.querySelector('.bp>.vid iframe'); return !!f && new URL(f.src).host === 'www.youtube-nocookie.com' && f.allowFullscreen; }));
      await page.click('.deepen'); await rest(page, 400);
      ok('Das eigene Bild des Buchs steht unter Vertiefen › Bilder', await page.locator('#deep details.row[data-row="bilder"] .pic').count() >= 1);
      await page.keyboard.press('Escape'); await rest(page, 300);
    }
    // Buchgruppe: Bildtafel aus den Bildern ihrer Bücher
    await page.goto(URL + '#/g/GROUP-06'); await page.waitForFunction(() => document.documentElement.dataset.lv === '2' && !document.documentElement.dataset.zoom); await rest(page, 1200);
    const tf = await page.evaluate(() => ({n: document.querySelectorAll('.brief .tafel .tf').length, img: document.querySelectorAll('.brief .tafel .tf img').length, names: [...document.querySelectorAll('.brief .tafel .tf span')].map(x => x.textContent).join()}));
    ok('Buchgruppe: Bildtafel mit einem gemalten Feld je Buch', tf.n === 4 && tf.img === 4 && tf.names === 'Matthäus,Markus,Lukas,Johannes', tf);
    // Bibel: das eigene Bild lässt sich gross ansehen
    await page.goto(URL + '#/'); await page.waitForFunction(() => document.documentElement.dataset.lv === '0' && !document.documentElement.dataset.zoom); await rest(page, 900);
    await page.click('.pic-w.own .big'); await rest(page, 400);
    const vwp = await page.evaluate(() => { const v = document.querySelector('#view'), p = v.querySelector('.pic svg'); return {open: v.open, w: p ? p.getBoundingClientRect().width : 0, brief: document.querySelector('.brief .pic svg').getBoundingClientRect().width}; });
    ok('Bild gross ansehen: grösser als im Steckbrief', vwp.open && vwp.w > vwp.brief * 1.5 && !(await picRefs(page)).length, vwp);
    await page.keyboard.press('Escape'); await rest(page, 300);
    // Vorlesen läuft weiter: nach dem Abschnitt der nächste Abschnitt, nach dem Kapitel das nächste Kapitel; die Seite geht mit
    await page.goto(URL + '#/MRK/3/20'); await page.waitForSelector('.v'); await rest(page, 1500);
    await said(page); await page.click('.head [data-say]');
    await page.waitForFunction(() => /MRK.3.22$/.test(location.hash), null, {timeout: 20000}).catch(() => {}); await rest(page, 2200);
    const spN = await said(page); s = await state(page);
    ok('Vorlesen läuft weiter in den nächsten Abschnitt: die Seite geht mit, der Spieler bleibt, gelesen wird der neue Titel', s.hash === '#/MRK/3/22' && await page.evaluate(() => !document.querySelector('#player').hidden) && spN.some(x => x.t === 'Beelzebul-Streitgespräch') && !!(await page.evaluate(() => document.querySelector('.v.say-on'))), [s, spN.map(x => x.t.slice(0, 30))]);
    await page.click('[data-pl=close]');
    await page.goto(URL + '#/JON/2'); await page.waitForSelector('.v'); await rest(page, 1500);
    await said(page); await page.click('.head [data-say]'); await rest(page, 2400);
    const spc = await said(page);
    await page.waitForFunction(() => /JON.3$/.test(location.hash), null, {timeout: 30000}).catch(() => {}); await rest(page, 1800);
    const spK = await said(page); s = await state(page);
    ok('Vorlesen im Kapitel: Kapitel, Titel des ersten Abschnitts, dann der Text; danach weiter ins nächste Kapitel', spc[0].t === 'Jona 2' && spc.length >= 2 && s.hash === '#/JON/3' && spK.some(x => x.t === 'Jona 3') && await page.evaluate(() => !document.querySelector('#player').hidden), [spc.map(x => x.t.slice(0, 30)), s]);
    await page.click('[data-pl=close]');
    await page.goto(URL + '#/MRK/3/22'); await page.waitForSelector('.v'); await rest(page, 1500);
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
    await page.click('.v >> nth=2'); await rest(page);
    s = await state(page); ok('Vers im Lesetext antippen taucht ein', s.hash === '#/MRK/3/22/24', s);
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
    ok('Vers: links der Vers, rechts der Urtext Wort für Wort', await page.evaluate(() => !!document.querySelector('.info .brief .verse') && !!document.querySelector('.down .ur') && !document.querySelector('.info .ur')));
    // Vertiefen im Vers: der Vers bleibt stehen; gibt es nur eine Zeile, steht sie gleich offen. Ein Verweis führt ans Ziel
    await page.click('.deepen'); await rest(page, 500);
    dp = await deepState(page); ok('Vertiefen im Vers: der Vers bleibt stehen, die einzige Zeile steht offen', dp.deep && dp.verse && dp.tabs === '' && dp.rows.join() === 'quer' && dp.open.join() === 'quer', dp);
    await page.click('details.row[data-row="quer"] a >> nth=0'); await rest(page, 3500);
    s = await state(page); ok('Querverweis führt ans Ziel', s.hash.startsWith('#/1CO/1'), s);
    await page.fill('#q', 'Jona 2'); await page.keyboard.press('Enter'); await rest(page, 2500);
    s = await state(page); ok('Suche nach Buch und Kapitel', s.hash === '#/JON/2', s);
    await page.click('#aa');
    ok('Schriftgrösse wechselt', await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--fs').trim() === '1.12'));
    await page.click('#aa'); await page.click('#aa');
    // Lesen: auf jeder Ebene blendet der Schalter alles ausser dem Bibeltext aus; zurück steht man auf derselben Flughöhe
    const readerOf = pg => pg.evaluate(() => { const line = document.querySelector('.bar').getBoundingClientRect().bottom + 12, v = [...document.querySelectorAll('#reader .rv')].find(e => e.getBoundingClientRect().bottom > line);
      return {read: document.documentElement.hasAttribute('data-read'), main: getComputedStyle(document.querySelector('main')).display, verses: document.querySelectorAll('#reader .rv').length,
        boxes: [...document.querySelectorAll('.box,.tabs,#alt,#rail')].filter(e => e.offsetParent).length, where: document.querySelector('#where').textContent, first: v ? v.dataset.v : '', pressed: document.querySelector('.md[aria-pressed=true]').dataset.mode}; });
    const reader = () => readerOf(page);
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
    // Die Ansicht und die Stelle merkt sich das Gerät, nicht der Tab: ein neuer Tab ohne Stelle in der Adresse beginnt im Lesen am selben Vers
    const tab2 = await ctx.newPage(); await tab2.goto(URL); await tab2.waitForTimeout(2800);
    const rd2 = await readerOf(tab2); await tab2.close();
    ok('Lesen bleibt über den Tab hinaus gemerkt: ein neuer Tab beginnt im Lesen am selben Vers', rd2.read && rd2.first === before.first && rd2.where === 'Markus 5' && rd2.verses > 600, [before.first, rd2]);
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
    const tab3 = await ctx.newPage(); await tab3.goto(URL); await tab3.waitForTimeout(1800);
    ok('«Entdecken» bleibt ebenso gemerkt: ein neuer Tab beginnt auf der Ebene Bibel', await tab3.evaluate(() => !document.documentElement.hasAttribute('data-read') && document.documentElement.dataset.lv === '0'));
    await tab3.close();
    // Mitten im Flug (vom Kapitel hinauf zur Bibel, Ebene um Ebene) ins Lesen wechseln: der Rest des Wegs entfällt, gelesen wird am
    // Ziel (über dem Buch: an der zuletzt gelesenen Stelle), und zurück steht man am Ziel, nicht auf einer Zwischenebene
    await page.goto(URL + '#/'); await rest(page, 500);
    const midLv = (await state(page)).lv;
    await page.keyboard.press('l'); await rest(page, 1700);
    rd = await reader(); await page.keyboard.press('l'); await rest(page, 1500); s = await state(page);
    ok('Lesen mitten im Flug: gelesen wird am Ziel, zurück steht man am Ziel', midLv !== '0' && rd.read && rd.where === 'Markus 5' && s.hash === '#/' && s.lv === '0' && await page.evaluate(() => document.querySelector('#stage h1').textContent === 'Die Bibel'), [midLv, rd, s]);
    for (const [h, name, lv] of [['#/', 'Bibel', '0'], ['#/MRK', 'Buch', '3'], ['#/MRK/3/22', 'Abschnitt', '5'], ['#/MRK/3/22/24', 'Vers', '6'], ['#/GEN/1', 'Kapitel ohne Bibeltext', '4']]) {
      await page.goto(URL + h); await page.waitForFunction(lv => document.documentElement.dataset.lv === lv && !document.documentElement.dataset.zoom, lv); await rest(page, 900);
      await page.keyboard.press('l'); await rest(page, 1500);
      rd = await reader(); const want = {Bibel: /^Markus 5$/, Buch: /^Markus( 1)?$/, Abschnitt: /^Markus 3$/, Vers: /^Markus 3$/, 'Kapitel ohne Bibeltext': /^1\. Mose$/}[name];
      const fine = rd.read && rd.main === 'none' && rd.boxes === 0 && want.test(rd.where) && (name === 'Kapitel ohne Bibeltext' ? rd.verses === 0 && await page.locator('#reader .empty a').count() >= 10 : rd.verses > 600);
      await page.keyboard.press('l'); await rest(page, 1300); s = await state(page);
      ok(`Lesen auf der Ebene ${name}, und zurück an dieselbe Stelle`, fine && s.hash === h, [rd, s]);
    }
    // Bibel: «Weiterlesen» im Steckbrief nennt den zuletzt besuchten Abschnitt und fliegt dorthin (der Würfel steht breit in der Leiste)
    await page.goto(URL + '#/'); await page.waitForFunction(() => document.documentElement.dataset.lv === '0' && !document.documentElement.dataset.zoom); await rest(page, 900);
    const chip = await page.evaluate(() => { const c = document.querySelector('.chips.has-last .chip[data-fly]'), d = document.querySelector('.chip.dice'); return c ? {t: c.textContent, vis: !!c.offsetParent, dice: !!(d && d.offsetParent)} : null; });
    ok('Bibel: «Weiterlesen» nennt die letzte Stelle', chip && /^Weiterlesen\S/.test(chip.t) && chip.vis && !chip.dice, chip);
    await page.click('.chips .chip[data-fly]'); await rest(page, 4800);
    s = await state(page); ok('«Weiterlesen» fliegt zum zuletzt besuchten Abschnitt', s.lv === '5', s);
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
    await page.goto(URL + '#/MRK/4/36'); await page.reload(); await page.waitForSelector('.ow'); await rest(page, 1200);
    s = await state(page); ok('Adresse ohne Abschnittsanfang führt zum Vers', s.lv === '6' && await page.evaluate(() => document.querySelector('h1').textContent === 'Markus 4,36'), s);
    await page.goto(URL + '#/MRK/4/99'); await rest(page, 1500);
    s = await state(page); ok('Adresse mit unbekanntem Vers führt zum Kapitel', s.lv === '4', s);
    const band = await page.evaluate(() => { const o = document.querySelector('.pic>svg'), t = o && o.querySelector('svg.ill-tile'), inner = t && t.querySelector('g>svg');
      return inner ? {n: o.querySelectorAll('text.pn-n').length, vb: +o.getAttribute('viewBox').split(' ')[3], h: +t.getAttribute('height'), inner: +inner.getAttribute('height')} : null; });
    ok('Strukturbild ohne leeres Band unter den Feldern', band && band.n === 0 && band.vb === band.h && Math.abs(band.h - band.inner) < 1, band);
    await page.goto(URL + '#/LUK/2'); await rest(page, 1800);
    await page.click('.deepen'); await rest(page, 400); await page.click('details.row[data-row="kunst"] > summary'); await rest(page, 400);
    const art = await page.evaluate(() => { const k = document.querySelector('details.row[data-row="kunst"]'); return {open: k.open, heads: [...k.querySelectorAll('h3')].map(x => x.textContent), caps: [...k.querySelectorAll('figcaption')].map(x => x.textContent).join(' ')}; });
    ok('Kunst (Vertiefen): eine Überschrift je Textteil, keine Platzhalter', art.open && art.heads.length >= 2 && new Set(art.heads).size === art.heads.length && !/unknown/i.test(art.caps), art.heads);
    eg = await edge(page); ok('Nichts steht über den Rand seiner Spalte (Kunst offen)', !eg.length, eg);
    // Steckbrief mit hohem Bild (1. Mose: sechs Bildfelder in drei Reihen): das Bild lässt dem Satz Platz, «Alle 6 Bilder» führt zu allen
    await page.goto(URL + '#/GEN'); await page.waitForFunction(() => document.documentElement.dataset.lv === '3' && !document.documentElement.dataset.zoom); await rest(page, 1200);
    const tall = await page.evaluate(() => { const i = document.querySelector('.info').getBoundingClientRect(), l = document.querySelector('.brief .lead').getBoundingClientRect(), w = document.querySelector('.brief .pic-w'), b = w.querySelector('.pic-all'), o = w.querySelector('.pic svg');
      return {lead: l.top >= i.top && l.bottom <= i.bottom, btn: b ? b.textContent : '', vb: o ? o.getAttribute('viewBox') : '', full: o ? o.dataset.vb : '', tiles: o ? o.querySelectorAll(':scope>svg.ill-tile').length : 0}; });
    if (ART) ok('Steckbrief mit hohem Bild: nur ganze Reihen, der Satz steht ohne Scrollen in der Spalte, «Alle n Bilder» nennt die Zahl', tall.lead && tall.tiles === 6 && tall.btn === 'Alle 6 Bilder' && tall.vb !== tall.full, tall);
    if (tall.btn) {   // ohne den Knopf (schon gemeldet) entfallen die Schritte, die ihn brauchen
      await page.addStyleTag({content: '.pic-w>.big{visibility:hidden}'});   // der Knopf «Gross ansehen» liegt über dem Bild: für den Vergleich ausblenden
      const picBox = await page.locator('.brief .pic').boundingBox(), shotA = await page.screenshot({clip: picBox});
      await page.click('.pic-all'); await rest(page, 800);
      const allPics = await page.evaluate(() => { const d = document.querySelector('#deep details.row[data-row="bilder"]'), i = document.querySelector('.info').getBoundingClientRect(), y = d.querySelector('summary').getBoundingClientRect(); return {open: d.open, tiles: d.querySelectorAll('.pic>svg>svg.ill-tile').length, inView: y.top >= i.top && y.bottom <= i.bottom}; });
      ok('«Alle n Bilder» öffnet Vertiefen › Bilder mit allen Bildfeldern', allPics.open && allPics.tiles === 6 && allPics.inView, allPics);
      // Dasselbe Bild steht jetzt zweimal im Dokument (Steckbrief, ausgeblendet; Zeile «Bilder»): es muss gezeichnet sein wie vorher
      const rowBox = await page.locator('#deep details.row[data-row="bilder"] .pic >> nth=0').boundingBox();
      const shotB = await page.screenshot({clip: {x: rowBox.x, y: rowBox.y, width: picBox.width, height: picBox.height}}), same = shotB.length / shotA.length;
      const pr = await picRefs(page);
      ok('Bilder in der Vertiefung sind gezeichnet wie im Steckbrief (gleicher Ausschnitt, Verweise gültig)', shotB.length > 4000 && same > .3 && !pr.length, [shotA.length, shotB.length, pr]);
      await page.keyboard.press('Escape'); await rest(page, 300);
      ok('Vertiefung zu: das Bild im Steckbrief steht wieder in ganzen Reihen', await page.evaluate(() => { const o = document.querySelector('.brief .pic-w svg'), b = document.querySelector('.brief .pic-all'); return o.getAttribute('viewBox') !== o.dataset.vb && !!(b && b.offsetParent); }));
    }
    await page.goto(URL + await page.evaluate(() => href(secRoute(SECS.find(x => x.title.length > 52))))); await rest(page, 2000);   // ein Abschnitt mit langem Titel
    const long = await page.evaluate(() => { const h = document.querySelector('h1'); return {cls: h.className, size: parseFloat(getComputedStyle(h).fontSize)}; });
    await page.goto(URL + '#/MRK'); await rest(page, 1500);
    const short = await page.evaluate(() => parseFloat(getComputedStyle(document.querySelector('h1')).fontSize));
    ok('Lange Titel stehen kleiner', long.cls === 'h3' && long.size < short * .75, [long, short]);
    await page.goto(URL + '#/t/NT'); await rest(page, 1500);
    const mm = await page.evaluate(() => { const g = document.querySelector('.boxes'); return {mm: !!g.dataset.mm, lines: +g.dataset.lines}; });
    ok('Boxen: Vorschau der übernächsten Ebene nur, wo auch der Satz Platz hat', mm.lines >= 1, mm);
    await page.setViewportSize({width: 1024, height: 700}); await page.goto(URL + '#/MAT/5/1/3'); await rest(page, 1800);
    const cut = await page.evaluate(() => { const p = document.querySelector('#path'); return {cut: p.classList.contains('cut'), left: p.scrollLeft, over: p.scrollWidth > p.clientWidth}; });
    ok('Pfad bei wenig Platz: das Ende bleibt sichtbar, der Anfang läuft aus', cut.over && cut.left > 0 && cut.cut, cut);
    // Regel «ein Satz» über alle Ebenen bis zum Abschnitt (alle Bücher mit Bibeltext geladen): es gibt ihn, er ist ein ganzer Satz und
    // höchstens 240 Zeichen lang. Gerechnet mit den Funktionen der Seite (keyLine), ohne jede Ebene anzufahren.
    const lead = await page.evaluate(async () => { const routes = [{lv: 0}];
      for (const t of Object.keys(TEST)) routes.push({lv: 1, t}); for (const g of NAV.groups) routes.push({lv: 2, g: g.id});
      const books = NAV.books.map(b => b.code).filter(b => hasText(b));
      for (const b of NAV.books) { routes.push({lv: 3, book: b.code}); if (hasText(b.code)) for (let c = 1; c <= BOOK[b.code].chapters; c++) routes.push({lv: 4, book: b.code, ch: c}); }
      for (const x of SECS) routes.push(secRoute(x));
      for (const b of books) need({lv: 3, book: b}).forEach(load);
      for (let i = 0; i < 150 && !books.every(b => PACK['b/' + b] && PACK['l/de/' + b]); i++) await new Promise(r => setTimeout(r, 200));
      const out = {n: routes.length, none: [], long: [], cut: []};
      for (const r of routes) { const h = href(r), t = plain(keyLine(parse(h)) || '').trim();
        if (!t) out.none.push(h); else if (t.length > 240) out.long.push(h + ' ' + t.length); else if (!/[.!?…:][»"’”)\]]*$|»$/.test(t)) out.cut.push(h); }
      return out; });
    ok('Steckbrief auf allen Ebenen bis zum Abschnitt: ein ganzer Satz, höchstens 240 Zeichen', lead.n > 250 && !lead.none.length && !lead.long.length && !lead.cut.length, {n: lead.n, none: lead.none.slice(0, 5), long: lead.long.slice(0, 5), cut: lead.cut.slice(0, 5)});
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
    let bf = await brief(page);
    ok('Schmal: zuerst der Steckbrief (ein Bild und ein Satz), dann die Boxen', order.join() === 'info,down' && calmBrief(bf), [order, bf]);
    ok('Schmal: Leiste unten mit vier Bedienelementen', await page.locator('#dock .dk').count() === 4);
    const small = await page.evaluate(() => Math.min(...[...document.querySelectorAll('#dock .dk')].map(e => Math.min(e.offsetWidth, e.offsetHeight))));
    ok('Schmal: Bedienelemente mindestens 44 px', small >= 44, small);
    ok('Schmal: nichts läuft seitlich über (Gruppe)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Gruppe)', !(await edge(page)).length, await edge(page));
    let wb = await wobble(page); ok('Schmal: nichts lässt sich seitlich um wenige Pixel schieben (Gruppe)', !wb.length, wb);
    let ln = await lines(page); ok('Schmal: kaum Linien (Gruppe)', ln.length <= 1, ln);
    // Vertiefen schmal: ein Blatt über der Seite; die Seite darunter bleibt, wie sie ist
    ok('Schmal: «Vertiefen» mit mindestens 44 px Tippfläche', await page.evaluate(() => { const b = document.querySelector('.deepen'); return b.offsetHeight - 2 * parseFloat(getComputedStyle(b, '::after').top) >= 44; }));
    await page.tap('.deepen'); await rest(page, 700);
    let dp = await deepState(page);
    ok('Schmal: «Vertiefen» öffnet ein Blatt mit den Reitern, der Steckbrief darunter bleibt', dp.sheet && !dp.deep && dp.pill === 'true' && dp.tabs === 'Verstehen*|Weiterdenken' && dp.rows.length >= 3 && dp.open.length <= 1 && dp.brief, dp);
    const rowK = dp.rows.find(k => !dp.open.includes(k)); await page.tap(`#sheet details.row[data-row="${rowK}"] > summary`); await rest(page, 400);
    dp = await deepState(page); ok('Schmal: eine Zeile antippen klappt sie auf, die andere zu', dp.open.join() === rowK, [rowK, dp.open]);
    ok('Schmal: das Blatt läuft nicht seitlich über', await page.evaluate(() => { const x = document.querySelector('#sheet'); return x.scrollWidth <= x.clientWidth; }) && await fits());
    await page.tap('#sheet .tab[data-tab=w]'); await rest(page, 300);
    dp = await deepState(page); ok('Schmal: Weiterdenken zeigt eine Frage', dp.tabs === 'Verstehen|Weiterdenken*' && dp.ask === 1, dp);
    await page.tap('#sheet .sh-x'); await rest(page, 500);
    dp = await deepState(page); ok('Schmal: Blatt schliessen; der Knopf steht wieder zu', !dp.sheet && dp.pill === 'false' && dp.brief, dp);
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
    bf = await brief(page);
    ok('Schmal, Bibel: Steckbrief mit «Irgendwo eintauchen», dann die Testamente', order.join() === 'info,down' && calmBrief(bf) && await page.evaluate(() => !!document.querySelector('.brief .chip.dice').offsetParent && !document.querySelector('main .ask')), [order, bf]);
    ok('Schmal: nichts läuft seitlich über (Bibel)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Bibel)', !(await edge(page)).length, await edge(page));
    wb = await wobble(page); ok('Schmal: nichts lässt sich seitlich um wenige Pixel schieben (Bibel)', !wb.length, wb);
    await page.tap('.brief .chip.dice'); await rest(page, 4800);
    s = await state(page); ok('Schmal: «Irgendwo eintauchen» im Steckbrief der Bibel landet in einem Abschnitt', s.lv === '5', s);
    // Steckbrief mit hohem Bild, schmal: Bild und Satz stehen im ersten Bildschirm über der Leiste; «Alle n Bilder» öffnet das Blatt
    await page.goto(URL + '#/GEN'); await page.waitForFunction(() => document.documentElement.dataset.lv === '3' && !document.documentElement.dataset.zoom); await rest(page, 1200);
    const tallM = await page.evaluate(() => { const l = document.querySelector('.brief .lead').getBoundingClientRect(), d = document.querySelector('#dock').getBoundingClientRect(), b = document.querySelector('.brief .pic-all');
      return {lead: l.bottom <= d.top, btn: b ? b.textContent : '', tap: b ? b.offsetHeight - 2 * parseFloat(getComputedStyle(b, '::after').top) : 0}; });
    if (ART) ok('Schmal, Steckbrief mit hohem Bild: Bild und Satz im ersten Bildschirm, «Alle n Bilder» mit 44 px Tippfläche', tallM.lead && tallM.btn === 'Alle 6 Bilder' && tallM.tap >= 44, tallM);
    else ok('Schmal, Buch: Video und Satz stehen im ersten Bildschirm, das Video so breit wie die Spalte', tallM.lead && await page.evaluate(() => { const v = document.querySelector('.bp>.vid .play').getBoundingClientRect(); return v.width >= document.documentElement.clientWidth - 40; }), tallM);
    if (tallM.btn) {
      await page.tap('.brief .pic-all'); await rest(page, 800);
      const allM = await page.evaluate(() => { const d = document.querySelector('#sheet[open] details.row[data-row="bilder"]'); return d ? {open: d.open, tiles: d.querySelectorAll('.pic>svg>svg.ill-tile').length} : null; });
      ok('Schmal: «Alle n Bilder» öffnet das Blatt bei «Bilder», alle Bildfelder gezeichnet', allM && allM.open && allM.tiles === 6 && !(await picRefs(page)).length && await fits(), [allM, await picRefs(page)]);
      await page.tap('#sheet .sh-x'); await rest(page, 400);
    }
    await page.goto(URL + '#/MRK/3/22'); await page.reload(); await page.waitForSelector('.v'); await rest(page, 1500);
    order = await page.evaluate(() => [...document.querySelector('.panes').children].map(x => x.className));
    bf = await brief(page);
    ok('Schmal, Abschnitt: der Bibeltext steht zuerst, danach Satz und Merkbild', order.join() === 'down,info' && calmBrief(bf) && bf.painted === 0, [order, bf]);
    await page.tap('.merk .big'); await rest(page, 400);
    ok('Schmal: Merkbild gross ansehen füllt das Fenster und läuft nicht seitlich über', await page.evaluate(() => { const v = document.querySelector('#view'); return v.open && v.scrollWidth <= v.clientWidth && v.getBoundingClientRect().height >= innerHeight - 1; }) && await fits());
    await page.tap('.vw-x'); await rest(page, 300);
    // Kapitel schmal: der Bibeltext zuerst (weiterlesen von Kapitel zu Kapitel), oben die Abschnitte
    await page.goto(URL + '#/MRK/3'); await page.waitForSelector('.v'); await rest(page, 1200);
    order = await page.evaluate(() => [...document.querySelector('.panes').children].map(x => x.className));
    ok('Schmal, Kapitel: die Abschnitte und der Bibeltext zuerst, der Steckbrief danach', order.join() === 'down,info' && await page.locator('.secnav a').count() === 6 && await fits(), order);
    ok('Schmal: nichts steht über den Fensterrand hinaus (Kapitel)', !(await edge(page)).length, await edge(page));
    await page.locator('.down .next').evaluate(e => e.scrollIntoView({block: 'center'})); await page.waitForTimeout(300); await page.tap('.down .next'); await rest(page);
    s = await state(page); ok('Schmal, Kapitel: «Weiter» führt ins nächste Kapitel, oben beginnt wieder der Text', s.hash === '#/MRK/4' && await page.evaluate(() => scrollY < 10 && document.querySelector('.secnav').getBoundingClientRect().top < innerHeight), s);
    await page.goto(URL + '#/MRK/3/22'); await page.waitForSelector('.v'); await rest(page, 1500);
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
    ok('Schmal, Lesen: Vorlesen startet oben in der Leiste an der Stelle, der Spieler steht unten', spm.length >= 2 && spm[0].t === await page.evaluate(() => document.querySelector('#reader .rv[data-v="3.22"]').parentElement.previousElementSibling.textContent) && spm[1].t.startsWith(await page.evaluate(() => document.querySelector('#reader .rv[data-v="3.22"]').textContent.replace(/^\d+/, '').trim().slice(0, 24))) && await page.evaluate(() => !document.querySelector('#player').hidden), spm.map(x => x.t.slice(0, 30)));
    await page.tap('[data-pl=close]');
    await page.tap('.md[data-mode=zoom]'); await rest(page, 1600);
    s = await state(page); ok('Schmal: zurück zu «Entdecken» an derselben Stelle', s.hash === '#/MRK/3/22' && await page.evaluate(() => !document.documentElement.hasAttribute('data-read')), s);
    await page.locator('.v >> nth=4').evaluate(e => e.scrollIntoView({block: 'center'})); await page.waitForTimeout(300);
    const vb = await page.locator('.v >> nth=4').boundingBox();
    await pinch(vb.x + 120, vb.y + 12, 30, 80); await rest(page);
    s = await state(page); ok('Zwei Finger auseinander auf einem Vers: eintauchen', s.lv === '6', s);
    await page.waitForSelector('.ow'); await page.tap('.ow >> nth=2');
    const on = await page.evaluate(() => [document.querySelectorAll('.dw.on').length, document.querySelectorAll('.ow.on').length]);
    ok('Wort im Urtext antippen hebt die Übersetzung hervor', on[0] >= 1 && on[1] >= 1, on);
    ok('Schmal, Vers: zuerst der Vers, dann der Urtext Wort für Wort', await page.evaluate(() => { const v = document.querySelector('.info .verse'), u = document.querySelector('.down .ur'); return !!v && !!u && v.getBoundingClientRect().top < u.getBoundingClientRect().top; }));
    ok('Schmal: nichts läuft seitlich über (Vers)', await fits());
    ok('Schmal: nichts steht über den Fensterrand hinaus (Vers)', !(await edge(page)).length, await edge(page));
    // Vertiefen im Vers, schmal: ein Verweis im Blatt schliesst das Blatt und führt ans Ziel
    await page.goto(URL + '#/MRK/3/22/24'); await page.waitForFunction(() => document.documentElement.dataset.lv === '6' && !document.documentElement.dataset.zoom); await rest(page, 900);
    await page.tap('.deepen'); await rest(page, 700);
    const dv = await deepState(page);
    await page.tap('#sheet details.row[data-row="quer"] a >> nth=0'); await rest(page, 4200);
    s = await state(page); ok('Schmal: Verweis im Blatt «Vertiefen» schliesst das Blatt und führt ans Ziel', dv.sheet && dv.open.join() === 'quer' && s.hash.startsWith('#/1CO/1') && await page.evaluate(() => !document.querySelector('#sheet').open), [dv, s]);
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
    'Höhenmesser mit Spur, Flug, Wort für Wort, Steckbrief (ein Bild, ein Satz) und Vertiefen (breit in der Spalte, schmal als Blatt), Kapitel als Leseebene, Merkbild, BibleProject mit Hinweis, Gross ansehen, Lesen ohne Ablenkung auf jeder Ebene ' +
    '(gemerkt über Neuladen und Tab hinaus), Vorlesen (läuft weiter) und Anhören (Sprachausgabe nachgestellt), Aufbau schmal, Leiste unten, Blätter, Regeln der Darstellung (schlicht, Titel in der ' +
    'Farbe der Ebene, kaum Linien, nichts wackelt seitlich), kein Überlaufen, keine Skriptfehler. Nicht geprüft: echte Geräte, echte Stimmen, Bildschirmleser.');
})().catch(e => {   // bricht ein Schritt ab (etwas lässt sich nicht bedienen), stehen die bis dahin gemeldeten Fehler trotzdem da
  if (fails.length) console.log(fails.map(x => 'FEHLER: ' + x).join('\n'));
  console.log(`FEHLER: Abbruch nach ${passed + fails.length} Prüfungen: ` + String(e.message).split('\n').slice(0, 3).join(' / ')); process.exit(1); });
