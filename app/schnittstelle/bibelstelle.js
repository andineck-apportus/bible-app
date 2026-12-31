/* Bibelstellen aus Level Bible (https://levelbible.pages.dev), Version 1. Anleitung: https://levelbible.pages.dev/api/v1/  Lizenz: CC0
   Jeder Link <a href="…" data-b="MRK.4.35-MRK.4.41"> öffnet die Stelle in einem Fenster auf der Seite. Ohne Skript, mit Ctrl- oder Cmd-Klick
   und in alten Browsern bleibt es ein gewöhnlicher Link. Keine Cookies, keine Zählung, keine weiteren Dateien ausser den Bibeltexten. */
(() => {
'use strict';
const TEXTE = {
  close: 'Schliessen', loading: 'Wird geladen …', more: 'Weiterlesen', chapter: 'Ganzes Kapitel', chapters: 'Ganze Kapitel', passage: 'Nur diese Stelle',
  link: 'In Level Bible lesen', source: 'Level Bible, nah am Urtext übersetzt.', version: 'Fassung vom {date}.',
  lord: 'Wo «der HERR» steht, nennt der Urtext Gottes Namen: JHWH.',
  missing: 'Diese Stelle ist in Level Bible noch nicht übersetzt.', elsewhere: 'Anderswo lesen',
  failed: 'Der Bibeltext konnte nicht geladen werden.', retry: 'Nochmals versuchen',
  background: 'Hintergrund', uncertain: 'Was unsicher ist:', noBackground: 'Zu dieser Stelle gibt es noch keinen Hintergrund.',
  original: 'Urtext Wort für Wort', noOriginal: 'Zu dieser Stelle gibt es keinen Urtext.', originalSource: 'Urtext: {source}.'
};
const SKRIPT = document.currentScript, D = SKRIPT ? SKRIPT.dataset : {};
const an = x => x !== undefined && x !== 'off' && x !== 'false';
const S = {
  base: new URL(D.base || '.', D.base ? document.baseURI : SKRIPT ? SKRIPT.src : 'https://levelbible.pages.dev/api/v1/').href,
  lang: D.lang || 'de',              // de Hochdeutsch, gsw Züritüütsch
  name: D.name || 'JHWH',            // Gottesname im Alten Testament: JHWH oder HERR
  study: an(D.study),                // Hintergrund und Urtext, für Erwachsene
  link: D.link !== 'off',            // Link zu Level Bible
  missing: D.missing || 'message',   // Buch fehlt: message (Hinweis im Fenster) oder follow (dem Link folgen)
  theme: D.theme || 'page',          // page (wie die Seite), light, dark, auto (wie das Gerät)
  texts: TEXTE
};
const STUECK = 40, REST = 10;        // so viele Verse auf einmal; bleiben höchstens zehn, kommen sie gleich mit

const CSS = `
:host{--g:var(--lb-ground,#fff);--i:var(--lb-ink,#1d2321);--w:var(--lb-ink-soft,#56605c);--z:var(--lb-soft,#eef2f0);--l:var(--lb-line,#d5dcd9);--a:var(--lb-accent,#1d2321);--ag:var(--lb-on-accent,#fff);--m:var(--lb-mark,#dcefe6);--f:var(--lb-focus,#0b6bcb);
 --tf:var(--lb-text-font,Literata,Georgia,"Times New Roman",serif);--uf:var(--lb-ui-font,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif);--r:var(--lb-radius,20px)}
@supports(color:light-dark(#000,#fff)){:host{--g:var(--lb-ground,light-dark(#fff,#1c1f1e));--i:var(--lb-ink,light-dark(#1d2321,#eceeed));--w:var(--lb-ink-soft,light-dark(#56605c,#aeb6b3));--z:var(--lb-soft,light-dark(#eef2f0,#2b302e));--l:var(--lb-line,light-dark(#d5dcd9,#424946));--a:var(--lb-accent,light-dark(#1d2321,#eceeed));--ag:var(--lb-on-accent,light-dark(#fff,#1c1f1e));--m:var(--lb-mark,light-dark(#dcefe6,#2c4239));--f:var(--lb-focus,light-dark(#0b6bcb,#8cc4ff))}}
*{box-sizing:border-box;margin:0}
dialog{width:min(40rem,calc(100vw - 40px));max-width:none;max-height:min(82vh,46rem);max-height:min(82dvh,46rem);margin:auto;padding:0;border:0;border-radius:var(--r);overflow:auto;overscroll-behavior:contain;background:var(--g);color:var(--i);font:400 17px/1.55 var(--uf);text-align:start;letter-spacing:normal;box-shadow:0 20px 70px #0005;-webkit-text-size-adjust:100%}
dialog::backdrop{background:#0009}
dialog>*{margin-inline:clamp(20px,4vw,34px)}dialog>:last-child{margin-bottom:clamp(20px,4vw,30px)}
.kopf{position:sticky;top:0;z-index:1;display:flex;align-items:center;justify-content:space-between;gap:14px;margin-inline:0;padding:14px 12px 10px clamp(20px,4vw,34px);background:var(--g)}
h2{font:700 20px/1.3 var(--uf);outline:0;overflow-wrap:anywhere}
h3{margin:22px 0 6px;font:650 17px/1.4 var(--uf)}.text>h3:first-child{margin-top:0}
button,summary{font:inherit;color:inherit;cursor:pointer}
.zu{flex:none;display:grid;place-items:center;width:48px;height:48px;border:0;border-radius:50%;background:none;font:400 30px/1 var(--uf);color:var(--w)}.zu:hover{background:var(--z);color:var(--i)}
:focus-visible{outline:3px solid var(--f);outline-offset:2px}h2:focus-visible{outline:0}
.text p{font:var(--lb-text-size,21px)/1.62 var(--tf);text-wrap:pretty;overflow-wrap:break-word}.text p+p{margin-top:.7em}
sup{margin-inline-end:3px;font:600 12px/1 var(--uf);color:var(--w);vertical-align:5px}
.da{background:var(--m);border-radius:4px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.spaeter{color:var(--w)}
p.fein{margin-top:14px;font:400 15.5px/1.5 var(--uf);color:var(--w)}
.fuss{display:flex;flex-wrap:wrap;align-items:center;gap:10px 22px;margin-top:22px}
.kn{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;border:0;border-radius:23px;background:var(--z);font-weight:600;color:var(--i);text-decoration:none}.kn:hover{text-decoration:underline;text-underline-offset:4px}
.kn.voll{background:var(--a);color:var(--ag)}.kn:disabled{opacity:.6}
.fuss a:not(.kn){display:inline-flex;align-items:center;min-height:44px;font-size:15.5px;color:var(--w);text-underline-offset:4px}.fuss a:not(.kn):hover{color:var(--i)}
details{border-top:1px solid var(--l)}.fuss+details{margin-top:22px}details:last-of-type{border-bottom:1px solid var(--l)}
summary{min-height:48px;padding:11px 0;font-weight:600}details>div{padding-bottom:20px}details>div>h3:first-child{margin-top:4px}details p+p{margin-top:8px}
.urtext{display:flex;flex-wrap:wrap;gap:12px 20px;margin-top:8px}.urtext+h3{margin-top:22px}
.urtext span{display:grid;justify-items:start;max-width:100%}.urtext b{font:400 23px/1.45 "SBL BibLit","SBL Hebrew","SBL Greek","Ezra SIL","Times New Roman",serif}.urtext i{font-size:14.5px;color:var(--w)}.urtext small{font-size:15.5px;overflow-wrap:anywhere}.urtext i,.urtext small{direction:ltr}
@media(max-width:640px){dialog{width:100%;max-height:86vh;max-height:86dvh;margin:auto 0 0;border-radius:var(--r) var(--r) 0 0;padding-bottom:env(safe-area-inset-bottom)}.text p{font-size:var(--lb-text-size,20px)}}
@media(prefers-reduced-motion:no-preference){dialog[open]{animation:auf .18s ease-out}@keyframes auf{from{opacity:0;transform:translateY(14px)}}}
@media(forced-colors:active){dialog{border:1px solid}.da{background:Mark;color:MarkText}}`;

const el = (n, p = {}, ...k) => {
  const e = document.createElement(n);
  for (const [x, w] of Object.entries(p)) x in e ? e[x] = w : e.setAttribute(x, w);
  e.append(...k);
  return e;
};
const setz = (t, w) => t.replace(/\{(\w+)\}/g, (_, k) => w[k]);

/* ---------- Laden ---------- */
const lager = new Map();
class Fehlt extends Error {}
function hole(pfad) {
  const u = new URL(pfad, S.base).href;
  if (!lager.has(u)) lager.set(u, fetch(u, {credentials: 'omit'}).then(async r => {
    if (r.status === 404) throw new Fehlt(u);
    if (!r.ok) throw new Error(r.status);
    try { return JSON.parse(await r.text()); } catch { throw new Fehlt(u); }   // manche Server antworten mit ihrer Startseite statt mit 404
  }).catch(e => { lager.delete(u); throw e; }));
  return lager.get(u);
}
const kapitel = (b, c) => hole(`${S.lang}/${b}.${c}.json`);

/* ---------- Stellen: «MRK.4.35-MRK.4.41», kurz «MRK.4.35-41», «GEN.1», mehrere mit Leerzeichen; Zählung wie in den Dateien (King James) ---------- */
function stellen(t) {
  return t.trim().split(/\s+/).map(x => {
    const [a, z] = x.split('-'), [b, c, v] = a.split('.'), Z = z ? z.split('.') : [b, c, v];
    if (/^[1-3]?[A-Z]+$/.test(Z[0])) Z.shift(); else if (Z.length === 1 && v) Z.unshift(c);
    const L = {b, von: [+c, +(v || 1)], bis: [+Z[0], +(Z[1] || 999)]};
    if (!/^[1-3]?[A-Z]{2,3}$/.test(b) || !L.von.concat(L.bis).every(n => n > 0)) throw new Fehlt(x);
    return L;
  });
}
const vor = (a, b) => a[0] - b[0] || a[1] - b[1];
const letzter = K => K.verses[K.verses.length - 1].v;
const shown = (K, v) => (K.verses.find(x => x.v === v) || {}).shown || [K.chapter, v];
/* Das Kapitel, wie es deutsche Bibeln zählen: Jona 2 beginnt hier bei JON.1.17 */
const deutsch = (K, o) => { const G = K.shown_chapters || [{chapter: K.chapter, from: [K.chapter, 1], to: [K.chapter, letzter(K)]}]; return G.find(g => vor(g.from, o) <= 0 && vor(o, g.to) <= 0) || G[0]; };
/* Enden genau bestimmen («MRK.4» endet bei Vers 41) und dazu das deutsche Kapitel am Anfang und am Ende */
const ordne = R => Promise.all(R.map(async ({b, von, bis}) => {
  const [A, Z] = await Promise.all([kapitel(b, von[0]), kapitel(b, bis[0])]);
  bis = [bis[0], Math.min(bis[1], letzter(Z))];
  if (vor(von, bis) > 0) throw new Fehlt(b);
  return {b, von, bis, name: A.name, a: shown(A, von[1]), z: shown(Z, bis[1]), g1: deutsch(A, von), g2: deutsch(Z, bis)};
}));
const voll = r => !vor(r.g1.from, r.von) && !vor(r.g2.to, r.bis);   // die Stelle umfasst genau ganze Kapitel
function ganz(R) {
  const out = [];
  for (const {b, g1, g2} of R) {
    const l = out[out.length - 1], x = {b, von: g1.from, bis: g2.to};
    if (l && l.b === b && vor(x.von, l.bis) <= 0) { if (vor(x.bis, l.bis) > 0) l.bis = x.bis; } else out.push(x);
  }
  return out;
}
/* Titel in der Zählung deutscher Bibeln: «Jona 2,1», «Markus 4,35–5,2», «1. Mose 1» */
const titel = R => R.map((r, i) => {
  const {a, z} = r, ende = a[0] === z[0] ? z[1] : z.join(',');
  return (i && R[i - 1].b === r.b ? '' : r.name + ' ') + (voll(r) ? a[0] === z[0] ? a[0] : `${a[0]}–${z[0]}` : vor(a, z) ? `${a.join(',')}–${ende}` : a.join(','));
}).join('; ');

/* Verse der Stellen in Leserichtung, etwa «grenze» viele. L: [{r Nummer der Stelle, b, c, K Kapiteldatei, v Vers}], W: die Teile, aus denen sie kommen */
async function verse(R, grenze) {
  const L = [], W = [];
  for (const [r, {b, von, bis}] of R.entries()) for (let c = von[0]; c <= bis[0]; c++) {
    if (L.length >= grenze) return {L, W, mehr: true};
    const K = await kapitel(b, c), a = c === von[0] ? von[1] : 1, z = c === bis[0] ? bis[1] : letzter(K);
    const V = K.verses.filter(({v}) => v >= a && v <= z), n = V.length > grenze - L.length + REST ? grenze - L.length : V.length;
    L.push(...V.slice(0, n).map(v => ({r, b, c, K, v})));
    W.push({r, b, c, K, a, z: n < V.length ? V[n - 1].v : z});
    if (n < V.length) return {L, W, mehr: true};
  }
  return {L, W, mehr: false};
}

/* ---------- Text ---------- */
/* Ein Ausschnitt beginnt oder endet oft mitten in einer Rede: fehlende Anführungszeichen am Rand ergänzen */
const ZU = {'«': '»', '‹': '›', '„': '“'}, AUF = {'»': '«', '›': '‹', '“': '„'}, TIEFE = '«‹„';
function rede(L) {
  let vorn = '', offen = [];
  for (const z of L.join('')) {
    if (ZU[z]) {
      if (!offen.length) for (const x of TIEFE.slice(0, TIEFE.indexOf(z))) { vorn = x + vorn; offen.push(x); }
      if (TIEFE.indexOf(z) !== offen.length) return L;
      offen.push(z);
    } else if (AUF[z]) {
      if (offen[offen.length - 1] === AUF[z]) offen.pop(); else if (!offen.length) vorn = AUF[z] + vorn; else return L;
    }
  }
  vorn = [...vorn].sort((a, b) => TIEFE.indexOf(a) - TIEFE.indexOf(b)).join('');
  if (/(.)\1/.test(vorn)) return L;
  const M = [...L];
  M[0] = vorn + M[0];
  M[M.length - 1] += offen.reverse().map(z => ZU[z]).join('');
  return M;
}
const herr = v => S.name === 'HERR' && v.lord || v.text;
function fliesstext({L, W}, R, gewaehlt) {
  const F = document.createDocumentFragment(), buecher = new Set(R.map(x => x.b)).size > 1, allein = L.length === 1 && !gewaehlt;
  R.forEach((_, r) => {
    const X = L.filter(x => x.r === r), T = rede(X.map(x => herr(x.v))), teile = W.filter(w => w.r === r);
    if (buecher && teile.length && (!r || R[r - 1].b !== R[r].b)) F.append(el('h3', {}, teile[0].K.name));
    let p, kap = 0;
    X.forEach(({c, v}, i) => {
      const [d, n] = v.shown || [c, v.v], s = el('span', gewaehlt && gewaehlt(X[i]) ? {className: 'da'} : {});
      if (d !== kap) F.append(p = el('p'));
      if (!allein) s.append(el('sup', {}, d !== kap ? `${d},${n}` : `${n}`));
      if (v.later_from === undefined) s.append(T[i]);
      else {   // was den ältesten Handschriften fehlt, steht leiser; der Hinweis darunter sagt es
        const ab = v.later_from && v.later_from + T[i].indexOf(herr(v));
        s.append(T[i].slice(0, ab), el('span', {className: 'spaeter'}, T[i].slice(ab)));
      }
      p.append(s, ' ');
      kap = d;
    });
    for (const {K, a, z} of teile) for (const h of K.notes || []) if (h.from <= z && h.to >= a) F.append(el('p', {className: 'fein'}, h.text));
  });
  return F;
}
function fassung(W) {
  const d = W.flatMap(({K, a, z}) => K.versions.filter(f => f.from <= z && f.to >= a).map(f => f.date)).sort().pop();
  return d ? ' ' + setz(S.texts.version, {date: d.split('-').reverse().join('.')}) : '';
}

/* ---------- Für Erwachsene: Hintergrund und Urtext, erst beim Aufklappen geladen ---------- */
function klappe(name, fuelle) {
  const k = el('div'), d = el('details', {}, el('summary', {}, name), k);
  let da = false;
  d.addEventListener('toggle', async () => {
    if (!d.open || da) return;
    da = true;
    k.replaceChildren(el('p', {role: 'status'}, S.texts.loading));
    try { k.replaceChildren(...await fuelle()); } catch { da = false; k.replaceChildren(el('p', {}, S.texts.failed)); }
  });
  return d;
}
function studium(W) {
  const lade = () => Promise.all(W.map(async w => ({...w, T: await hole(`${S.lang}/study/${w.b}.${w.c}.json`)})));
  return [
    klappe(S.texts.background, async () => {
      const B = new Set((await lade()).flatMap(({T, a, z}) => T.background.filter(h => h.from <= z && h.to >= a)));
      return B.size ? [...B].flatMap(h => [el('h3', {}, h.topic), el('p', {}, h.text), ...(h.uncertain ? [el('p', {className: 'fein'}, el('b', {}, S.texts.uncertain), ' ' + h.uncertain)] : [])]) : [el('p', {}, S.texts.noBackground)];
    }),
    klappe(S.texts.original, async () => {
      const out = [], quellen = new Set();
      for (const {T, K, a, z} of await lade()) for (let v = a; v <= z; v++) if (T.words[v]) {
        quellen.add(T.original.source);
        out.push(el('h3', {}, shown(K, v).join(',')), el('div', {className: 'urtext', dir: T.original.dir}, ...T.words[v].map(w =>
          el('span', {}, el('b', {lang: T.original.language}, w.word), el('i', {}, w.tr), el('small', {}, w.same ? '″' : w.as || '–')))));
      }
      return out.length ? [...out, ...[...quellen].map(source => el('p', {className: 'fein'}, setz(S.texts.originalSource, {source})))] : [el('p', {}, S.texts.noOriginal)];
    })
  ];
}

/* ---------- Fenster ---------- */
let wirt, blatt, dran = 0, seite;
function fenster() {
  if (!blatt) {
    wirt = el('level-bible-fenster');
    const w = wirt.attachShadow({mode: 'open'});
    try { const s = new CSSStyleSheet(); s.replaceSync(CSS); w.adoptedStyleSheets = [s]; } catch { w.append(el('style', {}, CSS)); }
    blatt = el('dialog', {'aria-labelledby': 'titel', lang: 'de'});
    blatt.addEventListener('click', e => { if (e.target === blatt) blatt.close(); });
    blatt.addEventListener('close', () => { dran++; Object.assign(document.documentElement.style, seite); });
    w.append(blatt);
  }
  if (!wirt.isConnected) document.body.append(wirt);
  wirt.style.colorScheme = {light: 'light', dark: 'dark', auto: 'light dark'}[S.theme] || '';
  return blatt;
}
function zeige(name, ...k) {
  const d = fenster(), neu = !d.open;
  d.replaceChildren(el('div', {className: 'kopf'}, el('h2', {id: 'titel', tabIndex: -1, autofocus: true}, name), el('button', {type: 'button', className: 'zu', 'aria-label': S.texts.close, onclick: () => d.close()}, '×')), ...k);
  if (neu) {
    const st = document.documentElement.style;
    seite = {overflow: st.overflow, scrollbarGutter: st.scrollbarGutter};
    Object.assign(st, {overflow: 'hidden', scrollbarGutter: innerWidth > document.documentElement.clientWidth ? 'stable' : st.scrollbarGutter});
    d.showModal();
  }
  d.scrollTop = 0;
}
const hinaus = (u, t, k = '') => el('a', {href: u, className: k}, t + '\u00a0', el('span', {'aria-hidden': 'true'}, '↗\ufe0e'));
const APP = 'https://levelbible.pages.dev/';
function zuLevelBible([{b, von, bis}, ...weitere], kapitelGanz) {
  return `${APP}#/${b}/${von[0]}` + (kapitelGanz ? '' : !weitere.length && !vor(von, bis) ? `/${von[1]}` : von[1] > 1 ? `,${von[1]}` : '');
}

async function oeffne(ref, o = {}) {
  const ich = ++dran, a = o.element, T = S.texts, name = o.title || a && a.dataset.t, vorerst = name || a && a.textContent.trim() || ref, href = a && a.href || o.href;
  const warten = setTimeout(() => { if (ich === dran) zeige(vorerst, el('p', {role: 'status'}, T.loading)); }, 300);
  let R, X;
  try {
    R = await ordne(stellen(ref));
    X = await verse(R, STUECK);
  } catch (e) {
    clearTimeout(warten);
    if (ich !== dran) return;
    const fehlt = e instanceof Fehlt;
    if (fehlt) {
      if (!(a || document).dispatchEvent(new CustomEvent('levelbible:missing', {bubbles: true, cancelable: true, composed: true, detail: {ref, href, lang: S.lang}}))) return zu();
      if (S.missing === 'follow' && href) { location.href = href; return; }
    }
    return zeige(vorerst, el('p', {}, fehlt ? T.missing : T.failed), el('p', {className: 'fuss'},
      ...(fehlt ? [] : [el('button', {type: 'button', className: 'kn voll', onclick: () => oeffne(ref, o)}, T.retry)]),
      ...(href && !(fehlt && href.startsWith(APP)) ? [hinaus(href, href.startsWith(APP) ? T.link : T.elsewhere, fehlt ? 'kn voll' : '')] : [])));
  }
  clearTimeout(warten);
  if (ich !== dran) return;
  const kopf = name || titel(R), G = ganz(R), drin = x => R.some(({b, von, bis}) => b === x.b && vor([x.c, x.v.v], von) >= 0 && vor([x.c, x.v.v], bis) <= 0);
  let grenze = STUECK, alles = false;
  const knopf = (t, k, hol, danach) => el('button', {type: 'button', className: 'kn ' + k, onclick: async e => {
    e.target.disabled = true;
    try { const N = await hol(); if (ich === dran) danach(N); } catch { e.target.disabled = false; }
  }}, t);
  const male = () => {
    const W = X.W, fuss = el('p', {className: 'fuss'});
    if (X.mehr) fuss.append(knopf(T.more, 'voll', () => verse(R, grenze + STUECK), N => {
      const y = blatt.scrollTop, n = X.L.length;
      X = N; grenze += STUECK; male();
      const s = blatt.querySelectorAll('.text p>span')[n];   // weiter beim ersten neuen Vers, auch für Bildschirmleser
      s.tabIndex = -1; s.focus({preventScroll: true}); blatt.scrollTop = y;
    }));
    else if (alles) fuss.append(knopf(T.passage, '', () => verse(R, grenze), N => { X = N; alles = false; male(); }));
    else if (!R.every(voll)) fuss.append(knopf(G.length > 1 || G.some(g => deutscheZahl(g, R) > 1) ? T.chapters : T.chapter, '', () => verse(G, Infinity), N => {
      X = N; alles = true; male();
      const da = blatt.querySelector('.da');
      if (da) da.scrollIntoView({block: 'center'});
    }));
    if (S.link) fuss.append(hinaus(zuLevelBible(R, alles), T.link));
    zeige(kopf, el('div', {className: 'text', lang: S.lang}, fliesstext(X, alles ? G : R, alles && drin)), ...(fuss.childNodes.length ? [fuss] : []), ...(S.study ? studium(alles ? teileVon(R, X.W) : W) : []),
      el('p', {className: 'fein'}, T.source + fassung(W) + (S.name === 'HERR' && X.L.some(x => x.v.lord) ? ' ' + T.lord : '')));
    blatt.querySelector('h2').focus({preventScroll: true});
  };
  male();
}
const deutscheZahl = (g, R) => new Set(R.filter(r => r.b === g.b).flatMap(r => [r.g1.chapter, r.g2.chapter])).size;
/* Im ganzen Kapitel gelten Hintergrund und Urtext weiter für die gewählte Stelle */
const teileVon = (R, W) => R.flatMap(({b, von, bis}) => W.filter(w => w.b === b && w.c >= von[0] && w.c <= bis[0]).map(w => ({...w, a: w.c === von[0] ? von[1] : 1, z: w.c === bis[0] ? bis[1] : letzter(w.K)})));
const zu = () => { if (blatt && blatt.open) blatt.close(); };

document.addEventListener('click', e => {
  const a = e.target.closest && e.target.closest('a[data-b],button[data-b]');
  if (!a || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || !window.HTMLDialogElement) return;
  e.preventDefault();
  oeffne(a.dataset.b, {element: a});
});
window.LevelBible = {
  open: (ref, o) => oeffne(ref, o),
  close: zu,
  set: ({texts, base, ...x}) => { Object.assign(S, x); if (texts) S.texts = {...S.texts, ...texts}; if (base) S.base = new URL(base, document.baseURI).href; }
};
})();
