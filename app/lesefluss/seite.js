'use strict';
const {nav:NAV,videos:VIDEOS,bp:BP,v:VERSION,sprachen:SPRACHEN}=DATEN;
// ------------------------------------------------------------------ Gerüst (Ebenen und Abschnitte)
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],W=document.documentElement;
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const BOOK=Object.fromEntries(NAV.books.map((b,i)=>[b.code,{...b,i,n:b.verses_per_chapter.length,abbr:(b.alias||[])[0]||b.abbr}]));
const GROUP=Object.fromEntries(NAV.groups.map(g=>[g.id,g])),TEST=Object.fromEntries(NAV.testaments.map(t=>[t.id,t]));
const groupOf=b=>NAV.groups.find(g=>g.books.includes(b));
const pt=s=>{const [b,c,v]=s.split('.');return {b,c:+c,v:+v};};
const rg=x=>{const [a,z]=x.range.split('-'),p=pt(a),q=pt(z||a);return {book:p.b,c0:p.c,v0:p.v,c1:q.c,v1:q.v};};
// Abschnitte, obere Zusammenfassungen und lesbare Bücher der gewählten Sprache; verzeichnis() füllt sie, bevor die erste Seite erscheint
const SECS=[],SUMS={},LESBAR=[],JE={};   // JE: Abschnitte je Buch
const secsOf=(b,c)=>(JE[b]||[]).filter(s=>c==null||s.c0===c);
const secAt=(b,c,v)=>(JE[b]||[]).find(s=>(c>s.c0||c===s.c0&&v>=s.v0)&&(c<s.c2||c===s.c2&&v<=s.v2));
const hasText=(b,c)=>c==null?!!JE[b]:(JE[b]||[]).some(s=>c>=s.c0&&c<=s.c1);
const versesOf=s=>{const out=[],n=BOOK[s.book].verses_per_chapter;for(let c=s.c0;c<=s.c2;c++)for(let v=c===s.c0?s.v0:1;v<=(c===s.c2?s.v2:n[c-1]);v++)out.push({c,v});return out;};
const span=(c0,v0,c1,v1)=>c0===c1?(v0===v1?`${c0},${v0}`:`${c0},${v0}–${v1}`):`${c0},${v0}–${c1},${v1}`;
const secSpan=s=>span(s.c0,s.v0,s.c1,s.v1);
const chTitle=(b,c)=>(SUMS[`SUM-CH-${b}-${String(c).padStart(3,'0')}`]||{}).title||'';
const chInhalt=(b,c)=>chTitle(b,c)||secsOf(b,c).slice(0,2).map(s=>plain(s.title)).join(' · ')||'Kapitel '+c;
const I=(d,x='')=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true"${x}>${d}</svg>`;
// Warten: eine Bibel, die blättert. Der Text daneben ist nur für Bildschirmleser.
const ladeBuch=was=>`<span class="warte" role="status"><span class="wb" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><u></u></span><span class="nurohr">${was} wird geladen …</span></span>`;
const IC={hoch:I('<path d="M12 19V5M6 11l6-6 6 6"/>'),zurueck:I('<path d="m15 5-7 7 7 7"/>'),vor:I('<path d="m9 5 7 7-7 7"/>'),spiel:I('<path d="M8 5.5v13l10.5-6.5z"/>'),pause:I('<path d="M9 6v12M15 6v12"/>'),
  ctx:I('<rect x="3.5" y="5" width="17" height="14" rx="3"/><path d="M14 5v14"/>'),notiz:I('<path d="M14.5 5.5 18.5 9.5 9 19l-4.5.5L5 15z"/>'),rad:I('<path d="M10.2 5.6L10.5 3.1L13.5 3.1L13.8 5.6L15.3 6.3L17.2 4.7L19.3 6.8L17.7 8.7L18.4 10.2L20.9 10.5L20.9 13.5L18.4 13.8L17.7 15.3L19.3 17.2L17.2 19.3L15.3 17.7L13.8 18.4L13.5 20.9L10.5 20.9L10.2 18.4L8.7 17.7L6.8 19.3L4.7 17.2L6.3 15.3L5.6 13.8L3.1 13.5L3.1 10.5L5.6 10.2L6.3 8.7L4.7 6.8L6.8 4.7L8.7 6.3Z"/><circle cx="12" cy="12" r="2.800"/>'),zu:I('<path d="M6 6l12 12M18 6 6 18"/>'),
  such:I('<circle cx="11" cy="11" r="6"/><path d="m16 16 4 4"/>'),gross:I('<path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/>'),tief:I('<circle cx="11" cy="11" r="6"/><path d="m16 16 4 4M11 8.500v5M8.500 11h5"/>'),bild:I('<rect x="3.500" y="5" width="17" height="14" rx="2"/><path d="m4 16 5-5 4 4 2-2 5 4"/>'),baum:I('<circle cx="12" cy="5" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/><path d="M12 7v5M6 16v-4h12v4"/>'),haken:I('<path d="m5 12.500 4.500 4.500L19 7.500"/>'),wege:I('<path d="M12 21v-7M12 14c0-4-6-3-6-8M12 14c0-4 6-3 6-8M3.500 8.500 6 6l2.500 2.500M15.500 8.500 18 6l2.500 2.500"/>'),stopp:I('<rect x="7" y="7" width="10" height="10" rx="1.5" fill="currentColor"/>'),ton:I('<path d="M5 10v4h3l4 3.500v-11L8 10zM15.500 9.500a4 4 0 0 1 0 5M18 7a8 8 0 0 1 0 10"/>')};

// ------------------------------------------------------------------ Gemerktes, nur auf diesem Gerät
const mem={get(k,d){try{const v=localStorage.getItem('atmo.lesen.'+k);return v==null?d:JSON.parse(v);}catch(e){return d;}},set(k,v){try{localStorage.setItem('atmo.lesen.'+k,JSON.stringify(v));return true;}catch(e){return false;}}};
const wide=matchMedia('(min-width:820px)');
const SET={fs:1,z:true,t:true,m:true,eb:true,zeilen:false,theme:'',spr:'de',apps:false,stimme:{},tempo:1,utempo:.8,aus:'modern',gott:'Jahwe',sa:'serif',mk:'linie',...mem.get('ansicht',{})};
if(SET.mk!=='flaeche')SET.mk='linie';   // «Rahmen» gab es kurz (v1.9); wer ihn gewählt hatte, bekommt die Linie
const SPR=SPRACHEN.find(s=>s.id===SET.spr)||SPRACHEN[0],SL=`l/${SPR.id}/`;SET.spr=SPR.id;   // Sprache des Lesetexts: jede ist eine eigene Übersetzung aus dem Urtext (app/lesefluss/sprachen.json)
// Der Kontext ist von Anfang an da (Entscheid Andi Neck 2026-12-27); wer ihn schliesst, findet ihn auf dieser Ebene geschlossen wieder.
// lesen, tief: breit, neben Text bzw. Vers; schmalL, schmalT: Stufe des Blatts auf schmalen Bildschirmen (beim Lesen nur der Kopf, beim Vers halb offen)
const CTX={lesen:true,tief:true,schmalL:'klein',schmalT:'halb',tab:'aufbau',...mem.get('kontext2',{})};if(CTX.tab==='notizen'&&!wide.matches)CTX.tab='aufbau';
// Zuerst die Schrift, dann der Text: Sonst bricht er nach dem Zeichnen neu um. Kommt sie in 1,5 Sekunden nicht, geht es ohne sie weiter
const schriftDa=()=>SET.sa==='sans'?0:Promise.race([document.fonts.load(`18px ${SET.sa==='modern'?'Figtree':'Literata'}`),new Promise(f=>setTimeout(f,1500))]).catch(()=>{});
function applySet(){W.style.setProperty('--fs',SET.fs);W.dataset.sa=SET.sa;W.dataset.mk=SET.mk;W.classList.toggle('ohnez',!SET.z);W.classList.toggle('ohnet',!SET.t);W.classList.toggle('ohnem',!SET.m);W.classList.toggle('zeilen',SET.zeilen);W.classList.toggle('ohneeb',!SET.eb);
  if(SET.theme)W.dataset.theme=SET.theme;else delete W.dataset.theme;}
applySet();if(/^#\/\w{3}\/\d/.test(location.hash))schriftDa();
let toastT;const toast=t=>{const e=$('#toast');e.textContent=t;e.classList.add('an');clearTimeout(toastT);toastT=setTimeout(()=>e.classList.remove('an'),2600);};

// ------------------------------------------------------------------ Adressen
// #/menschen · #/menschen/david · #/orte · #/orte/505 · #/plaene · #/plaene/tempel/2 (früher #/orte/bau/tempel/2, gilt weiter) · #/zeit · #/zeit/jesus (Zugänge auf der obersten Ebene, welt.js)
// #/ · #/t/NT · #/g/… · #/MRK (Buch) · #/MRK/4 oder #/MRK/4,35 (Lesen) · #/MRK/4/35 (Vers). Früher gab es dazwischen den Abschnitt (#/MRK/4/35-): führt jetzt zum Lesen.
function parse(h){
  const p=decodeURIComponent(h.replace(/^#\/?/,'')).split('/').filter(Boolean);
  if(p[0]==='orte'&&p[1]==='reise'&&p[2])return {lv:0,z:'orte',reise:p[2],st:parseInt(p[3],10)||0};
  if(p[0]==='orte'&&p[1]==='gebiet'&&p[2])return {lv:0,z:'orte',geb:p[2],st:parseInt(p[3],10)||0};
  if(p[0]==='orte'&&p[1]==='sprachen')return {lv:0,z:'orte',spr:p[2]||'jesus',st:parseInt(p[3],10)||0};
  if(p[0]==='orte'&&p[1]==='bau')p.splice(0,2,'plaene');if(p[0]==='plaene')return {lv:0,z:'plaene',bau:p[1],st:parseInt(p[2],10)||0};
  if(p[0]==='wege')return {lv:0,z:'wege',id:p[1],pf:p[2]};if(p[0]==='weg')return {lv:0,z:'weg',art:p[1],ref:p[2]};
  if(p[0]==='arbeit')return {lv:0,z:'arbeit',id:p[1],fa:p[2]};if(p[0]==='ueber')return {lv:0,z:'ueber'};
  if(p[0]==='menschen'&&p[1]==='zeiten')return {lv:0,z:'menschen',alle:'zeiten',zt:p[2]};
  if(['menschen','orte','zeit'].includes(p[0]))return {lv:0,z:p[0],id:p[0]==='orte'?(/^\d+$/.test(p[1]||'')?+p[1]:undefined):p[1]};
  if(p[0]==='t'&&TEST[p[1]])return {lv:1,t:p[1]};if(p[0]==='g'&&GROUP[p[1]])return {lv:2,g:p[1]};
  const b=BOOK[p[0]];if(!b)return {lv:0};if(!p[1]||!hasText(b.code))return {lv:3,b:b.code};
  const [c,v]=p[1].split(',').map(Number);if(!(c>=1&&c<=b.n))return {lv:3,b:b.code};
  if(!p[2])return {lv:4,b:b.code,c,v:v||0};
  const n=parseInt(p[2],10),s=secAt(b.code,c,n);if(!s||n>b.verses_per_chapter[c-1])return {lv:4,b:b.code,c,v:0};
  return p[2].endsWith('-')?{lv:4,b:b.code,c:s.c0,v:s.v0}:{lv:6,b:b.code,c,v:n,s};
}
const url={v:(b,c,v)=>`#/${b}/${c}/${v}`,les:(b,c,v)=>`#/${b}/${c}${v>1?','+v:''}`};
let cur={lv:0},pos=mem.get('stelle',null),selSec=null;   // pos: {b,c,v}, die Stelle oben im Lesetext
// Bibelstellen führen immer zum eigenen Text (docs/LESEFLUSS.md, Regel 19)
const refText=ref=>{const [a,z]=ref.split('-'),p=pt(a),q=z&&pt(z),n=(BOOK[p.b]||{}).abbr||p.b;return p.v?`${n} ${q?span(p.c,p.v,q.c,q.v):p.c+','+p.v}`:p.c?`${n} ${p.c}`:(BOOK[p.b]||{}).de||p.b;};
const refHref=ref=>{const p=pt(ref.split('-')[0]);if(!BOOK[p.b])return '#/';if(!p.c)return '#/'+p.b;return p.v?url.v(p.b,p.c,p.v):url.les(p.b,p.c);};
// Verweise auf interne Kennungen (BG-…, QUESTION-…) gehören nicht in den Lesetext: Klammerzusatz bzw. Satz «Zu … siehe BG-…» weglassen
const KENN='(?:BG|QUESTION|INT|FINDING|FIND|VAR|TOPIC|CTX|REF|REC|DEC|PRIN|APP)-[A-Z0-9]+(?:-[A-Z0-9]+)*',KRE=new RegExp(KENN),KL=KENN+'(?:(?:, | und | sowie )'+KENN+')*';
const ohneKennung=t=>!t||!KRE.test(t)?t:t
  .replace(/\(([^()]*)\)/g,(m,x)=>{if(!KRE.test(x))return m;const r=x.split(/;\s*/).filter(y=>!KRE.test(y)).join('; ');return r?`(${r})`:'';})
  .replace(new RegExp('(^|[.!?]\\s+)[^.!?]*?\\b(?:[Ss]iehe|[Vv]gl\\.|in|unter|bei|von|zu)(?: auch)? '+KL+'[^.!?]*[.!?]?','g'),'$1')
  .replace(new RegExp('[,;]? ?'+KL,'g'),'').replace(/ +([.,;:)])/g,'$1').replace(/ {2,}/g,' ').trim();
const rich=s=>esc(ohneKennung(String(s||''))).replace(/\[\[([0-9A-Z]{3}(?:\.[0-9A-Z.\-]+)?)\]\]/g,(m,r)=>`<a href="${refHref(r)}">${esc(refText(r))}</a>`);
const plain=s=>ohneKennung(String(s||'')).replace(/\[\[([^\]]+)\]\]/g,(m,r)=>refText(r));
// Absätze; Zeilen mit «– » werden eine Liste, darin Pfeile und Gegensätze Spalten
const paras=s=>String(s||'').split(/\n{2,}/).filter(Boolean).map(p=>p.split(/\n(?=– )|(?<=(?:^|\n)– [^\n]*)\n(?!– )/).map(z=>z.startsWith('– ')?`<li>${gliedHtml(z.slice(2))}</li>`:`<p>${rich(z)}</p>`).join('').replace(/(?:<li>.*?<\/li>)+/gs,'<ul class="sz-l">$&</ul>')).join('');
const satz=s=>{const t=plain(s),re=/[^\s.]{2}[.!?][»"”’)]*(?=\s+[«"A-ZÄÖÜ]|\s*$|\s*\n)/g;let m;   // erster ganzer Satz, auch vor einer Liste; nie mitten in einem Zitat
  while(m=re.exec(t)){const x=t.slice(0,m.index+m[0].length);if(x.split('«').length===x.split('»').length)return x;}return t;};

// ------------------------------------------------------------------ Pakete der App (docs/PAKETE.md)
// Zuerst nur der Lesetext des Buchs (l/<Sprache>/<BUCH>). Dann je Kapitel, was man anschaut: Kontext (k/) und Urtext (u/), je mit ihrem Sprachteil.
const PACK={},WAIT={},FEHL={};   // FEHL: liess sich nicht laden; gilt, bis man es nochmals versucht oder weitergeht
const fassung=n=>VERSION[n.replace(/\.\d+$/,'')];   // alle Kapitel eines Buchs teilen eine Fassung
async function fetchPack(n){const v=fassung(n),res=await fetch(n+'.json.gz'+(v?'?v='+v:''));if(!res.ok)throw new Error(n+' '+res.status);const buf=new Uint8Array(await res.arrayBuffer());
  return JSON.parse(buf[0]===0x1f&&buf[1]===0x8b?await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).text():new TextDecoder().decode(buf));}
// Kapitelpaket: Grundteil und Sprachteil zusammen. Übersetzte Erklärungen ersetzen das Hochdeutsche; was fehlt, bleibt hochdeutsch.
async function kapitel(n){const nc=n[0]==='u'&&VERSION['n'+n.slice(1).replace(/\.\d+$/,'')],[d,l,x]=await Promise.all([fetchPack(n),n.endsWith('.0')?{}:fetchPack(SL+n),nc?fetchPack('n'+n.slice(1)).catch(()=>({fehlt:true})):null]);
  const {i18n={},...rest}=l;for(const e of Object.values(d))for(const y of Array.isArray(e)?e:e===d.core?Object.values(e):[])if(i18n[y.id])Object.assign(y,i18n[y.id]);
  return Object.assign(d,rest,{nc:x});}
const load=n=>PACK[n]?Promise.resolve(PACK[n]):WAIT[n]||(WAIT[n]=(/^[ku]\//.test(n)?kapitel(n):fetchPack(n)).then(d=>{PACK[n]=d;delete FEHL[n];if(d.var){d.var=new Set(d.var);zusaetze(n.slice(-3));}return d;},e=>{FEHL[n]=true;throw e;}).finally(()=>{delete WAIT[n];setTimeout(()=>nachgeladen(n));}));
// k/<BUCH>.<Kapitel> enthält alles zu den Abschnitten, die in diesem Kapitel beginnen, auch über sein Ende hinaus; .0 gilt für das ganze Buch
const KN=s=>`k/${s.book}.${s.c0}`,KB=b=>`k/${b}.0`,UN=(b,c)=>`u/${b}.${c}`,KON=s=>PACK[KN(s)]||{},UR=(b,c)=>PACK[UN(b,c)]||{};
const zusf=s=>(KON(s).sum||{})[s.id]||'';   // Zusammenfassung des Abschnitts
async function verzeichnis(){const C=await load(SL+'common');
  SECS.push(...C.s.map(([id,unit,range,title])=>({id,unit:unit||id,range,title,...rg({range})})));
  // Verse, die in der Grundausgabe fehlen (z. B. Mk 11,26), liegen zwischen zwei Abschnitten: sie gehören zum Abschnitt davor (c2, v2). Gleich in build_app.py, teilen().
  SECS.forEach((s,i)=>{const n=SECS[i+1],V=BOOK[s.book].verses_per_chapter;Object.assign(s,{c2:s.c1,v2:s.v1});if(n&&n.book===s.book&&n.c0>=s.c1){if(n.c0===s.c1)s.v2=Math.max(s.v1,n.v0-1);else if(n.v0===1&&n.c0===s.c1+1)s.v2=V[s.c1-1];}else if((!n||n.book!==s.book)&&s.c1===V.length)s.v2=V[s.c1-1];(JE[s.book]||(JE[s.book]=[])).push(s);});
  Object.assign(SUMS,Object.fromEntries(Object.entries(C.sums).map(([k,text])=>[k,{text}])));LESBAR.push(...NAV.books.map(b=>b.code).filter(b=>hasText(b)));
  const da=new Set(SECS.map(s=>s.range));for(const P of DATEN.pfade)P.s=P.s.filter(x=>da.has(x.r));DATEN.pfade=DATEN.pfade.filter(P=>P.s.length);}   // eine Sprache, die erst einzelne Bücher hat, zeigt nur Pfade dorthin
const ANFANG=()=>hasText('MRK')?'MRK':LESBAR[0];
// Was fehlt und warum. «nochmal» versucht es dort nochmals, wo es fehlt.
const fehlHtml=(was,kl='')=>`<p class="fehl ${kl}">${navigator.onLine?`${was} lässt sich gerade nicht laden.`:`${was} ist noch nicht auf diesem Gerät, und du bist offline.`} <button class="kn2" data-do="nochmal">Nochmals versuchen</button></p>`;
const luecke=()=>Object.keys(PACK).filter(n=>PACK[n].nc&&PACK[n].nc.fehlt);   // Urtext ist da, nur die nicht kommerzielle Schicht fehlt
function nochmal(){for(const n in FEHL)delete FEHL[n];for(const n of luecke())delete PACK[n];if(!$('#main .fehl:not(.teilf)')){if(cur.lv===6)versDazu();drawCtx();}else show();}
addEventListener('online',()=>{if(Object.keys(FEHL).length||luecke().length)nochmal();});
// Nachladen für das, was gerade zu sehen ist. Beim schnellen Scrollen wartet es, bis man irgendwo stehen bleibt.
let ladT=0,rollT=-1e3;
function nachladen(L){clearTimeout(ladT);const los=()=>L.forEach(n=>PACK[n]||FEHL[n]||load(n).catch(()=>{}));if(cur.lv===4&&performance.now()-rollT<150)ladT=setTimeout(los,200);else los();}
function nachgeladen(n){   // ein Paket ist da (oder nicht zu haben): zeichnen, was darauf gewartet hat
  if(cur.lv===6&&n===UN(cur.b,cur.c)){wortgruppen();drawVers();}
  const c=$('#ctx');if(!(c.dataset.fehlt||'').split(' ').includes(n))return;
  if(CTX.tab==='notizen'&&c.contains(document.activeElement)){const t=$('[data-tab=verweise]',c),s=cur.lv>4?cur.s:selSec,vw=s&&PACK[n]&&verweiseVon(s,cur.lv===6?{c:cur.c,v:cur.v}:null);if(t&&vw)t.disabled=!(vw[0].length+vw[1].length);return;}   // wer schreibt, wird nicht unterbrochen
  drawCtx();}
const versDazu=()=>{const n=UN(cur.b,cur.c);if(!PACK[n])load(n).catch(()=>{});};
// ⟦ ⟧ in den Daten umschliessen, was in den ältesten Handschriften fehlt (docs/VERSBESTAND.md). Gezeigt wird es mit Strich und Beschriftung; ZU: Vers → Stelle, an der es beginnt,
// ZA: Verse, mit denen eine solche Stelle anfängt (nur dort steht die Beschriftung; Mt 16,3 führt weiter, was in 16,2 beginnt).
// Im Alten Testament sind es Verse, die nach dem UBS-Bericht in fast allen hebräischen Handschriften fehlen (Jos 21,36–37): eigene Beschriftung (.at).
// Ein öffnendes « direkt davor rückt mit hinein, damit es nicht allein am Zeilenende steht.
const ZU={},ZA=new Set();
function zusaetze(b){const T=(PACK[SL+b]||{}).text;if(!T||ZU[b])return;ZU[b]=1;let an=false;for(const k in T){const t=T[k],i=t.indexOf('⟦');if(an)ZU[k]=0;if(i>=0){ZU[k]=i-(t[i-1]==='«');if(!i)ZA.add(k);an=true;}if(t.includes('⟧'))an=false;if(/[⟦⟧]/.test(t))T[k]=t.replace(/[⟦⟧]/g,'');}}
const text=(b,c,v)=>((PACK[SL+b]||{}).text||{})[`${b}.${c}.${v}`]||'';
// Zitat nach docs/VERSIONIERUNG.md: Stelle, Kurzname der Übersetzung, Datum der Fassung. Noch nicht veröffentlicht: ohne Datum (meint die neueste).
function zitat(b,c,v){let d='';for(const [k,w,x] of (PACK[SL+b]||{}).f||[]){if(k>c||k===c&&w>v)break;d=x;}return `${refText(`${b}.${c}.${v}`)} (${SPR.kurz}${d?', '+d.split('-').reverse().join('.'):''})`;}
const altsOf=(b,c,v)=>(UR(b,c).alternatives||{})[`${b}.${c}.${v}`]||[];

// ------------------------------------------------------------------ Eigene Stifte, Markierungen und Notizen
// Eine Markierung: {id, p:[{r:'MRK.4.35',a,b,q}], f: Stift oder '', n: Notiz, z: Zeit}. a und b sind Zeichen im Verstext, q der Wortlaut:
// ändert sich die Übersetzung, wird die Stelle über den Wortlaut wieder gefunden, sonst gilt der ganze Vers.
const STIFTE0=[['Wichtig',1],['Verheissung',1],['Wer Gott ist',1],['Berührt mich',1],['Auftrag',1],['Frage',0],['Gebet',0],['Später',0]];
let STIFTE=mem.get('stifte',null)||STIFTE0.map(([n,an])=>({n,an:!!an})),MARKS=mem.get('marken',[]).filter(k=>k.f!==''||k.n);
// Farbe eines Stifts: Nummer in der Palette (.c), sonst seine eigene Nummer. Platz 8 ist «Notiz»: Stellen mit Notiz, aber ohne Stift.
const PAL=[['Gelb','gelb','#FFF27A'],['Grün','gruen','#CFF8BF'],['Blau','blau','#C8E9FF'],['Rosa','pink','#FFD3E6'],['Orange','orange','#FFE0B0'],['Violett','violett','#E8DAFF'],['Türkis','mint','#BFF7E6'],['Grau','grau','#E6E9F0'],['Königsblau','indigo','#D6DEFF'],['Cyan','cyan','#C2F3FB'],['Rot','rot','#FFD2D5'],['Limette','lime','#E6F7A0']];
let NOTIZF=mem.get('notizfarbe',9);
const PLAETZE=[0,1,2,3,4,5,6,7,8],farbe=i=>i===8?NOTIZF:STIFTE[i].c??i,fn=i=>PAL[farbe(i)][0],stiftArt=i=>i===8?'Notiz':STIFTE[i].n;
const farbenSetzen=()=>PLAETZE.forEach(i=>{const [,l,h]=PAL[farbe(i)];W.style.setProperty('--p'+i,`var(--l-${l})`);W.style.setProperty('--f'+i,h);});
const farbeMerken=(i,c)=>{if(i===8){NOTIZF=c;mem.set('notizfarbe',c);}else STIFTE[i].c=c;};
function farbeWahl(i,c){const j=PLAETZE.find(j=>j!==i&&farbe(j)===c),alt=farbe(i);farbeMerken(i,c);if(j!==undefined){farbeMerken(j,alt);toast(`Getauscht: «${stiftArt(j)}» ist jetzt ${fn(j)}`);}mem.set('stifte',STIFTE);farbenSetzen();}   // nie zwei gleiche: eine vergebene Farbe wird getauscht
// Die drei Zeichen aus dem Weg «Verstehen» malen mit einem Stift. Er wird über seinen Namen gefunden, sonst über seinen Platz.
const stift=(n,i)=>{const j=STIFTE.findIndex(s=>s.n===n);return j<0?i:j;},zeichenStift=z=>({'?':()=>stift('Frage',5),'!':()=>stift('Wichtig',0),'→':()=>stift('Auftrag',4)}[z])();
farbenSetzen();
const saveMarks=()=>{if(!mem.set('marken',MARKS))toast('Speichern auf diesem Gerät nicht möglich');};
const byVerse=()=>{const m={};for(const k of MARKS)for(const p of k.p)(m[p.r]||(m[p.r]=[])).push([k,p]);return m;};
let MV=byVerse();
function place(p,t){if(t.slice(p.a,p.b)===p.q)return [p.a,p.b];const i=p.q?t.indexOf(p.q):-1;return i<0?[0,t.length]:[i,i+p.q.length];}
// Stücke [Markierungsklasse, HTML]: gleiche Nachbarn werden ein Stück, damit eine Fläche über Wörter und Leerzeichen durchläuft
const markJoin=S=>{let h='',i=0;while(i<S.length){const c=S[i][0];let q='';for(;i<S.length&&S[i][0]===c;i++)q+=S[i][1];h+=c===null?q:`<mark class="m ${c}">${q}</mark>`;}return h;};
function verseInner(ref,t){
  const z=ZU[ref]||0,ms=(MV[ref]||[]).filter(([k])=>k.f!==''||k.n);if(!ms.length&&!z)return esc(t);
  const cuts=new Set([0,z,t.length]),R=ms.map(([k,p])=>{const [a,b]=place(p,t);cuts.add(a);cuts.add(b);return {k,a,b};}),xs=[...cuts].sort((a,b)=>a-b);let h='',S=[];
  for(let i=0;i<xs.length-1;i++){if(z&&xs[i]===z){h+=markJoin(S)+'<span class="zus">';S=[];}const [a,b]=[xs[i],xs[i+1]],on=R.filter(x=>x.a<=a&&x.b>=b),f=on.filter(x=>x.k.f!=='').pop();
    S.push([on.length?f?'h'+f.k.f:'h8':null,esc(t.slice(a,b))]);}
  h+=markJoin(S);if(z)h+='</span>';
  const nk=ms.filter(([k])=>k.n&&k.p[k.p.length-1].r===ref);
  return h+nk.map(([k])=>`<button class="nz h${k.f===''?8:k.f}" data-notiz="${k.id}" aria-label="Notiz öffnen">${IC.notiz}</button>`).join('');
}
function redraw(R){const refs=[...R];MV=byVerse();for(const r of refs){const e=$(`.v[data-r="${r}"] .t`);if(e){const p=pt(r);e.innerHTML=verseInner(r,text(p.b,p.c,p.v));}}
  if(cur.lv===6&&refs.some(r=>r===`${cur.b}.${cur.c}.${cur.v}`))drawVers();if(CTX.tab==='notizen')drawCtx();}
let SEL=null;   // Auswahl: {p:[…], ganz:Set der angetippten Verse | null}
const order=r=>{const p=pt(r);return p.c*1000+p.v;};
function toggleVerse(ref){
  const g=SEL&&SEL.ganz?SEL.ganz:new Set();g.has(ref)?g.delete(ref):g.add(ref);
  SEL=g.size?{ganz:g,p:[...g].sort((a,b)=>order(a)-order(b)).map(r=>{const p=pt(r),t=text(p.b,p.c,p.v);return {r,a:0,b:t.length,q:t};})}:null;drawStifte();
}
function readSelection(){
  const s=getSelection();if(!s||s.isCollapsed||!s.rangeCount)return;const R=s.getRangeAt(0);if(!$('#main').contains(R.commonAncestorContainer))return;
  const p=[];for(const v of $$('.v')){const t=$('.t',v);if(!R.intersectsNode(t))continue;
    const x=document.createRange();x.selectNodeContents(t);let a=0;const full=x.toString();
    if(t.contains(R.startContainer)){x.setEnd(R.startContainer,R.startOffset);a=x.toString().length;}
    x.selectNodeContents(t);let b=full.length;if(t.contains(R.endContainer)){x.setEnd(R.endContainer,R.endOffset);b=x.toString().length;}
    while(a<b&&/\s/.test(full[a]))a++;while(b>a&&/\s/.test(full[b-1]))b--;if(b>a)p.push({r:v.dataset.r,a,b,q:full.slice(a,b)});}
  if(p.length){SEL={p,ganz:null};drawStifte();}
}
const same=(x,y)=>x.length===y.length&&x.every((p,i)=>p.r===y[i].r&&p.a===y[i].a&&p.b===y[i].b);
const hits=p=>MARKS.filter(k=>k.p.some(x=>p.some(y=>y.r===x.r&&x.a<y.b&&y.a<x.b)));
const selLabel=p=>{const a=pt(p[0].r),z=pt(p[p.length-1].r);return `${BOOK[a.b].de} ${span(a.c,a.v,z.c,z.v)}`;};
function clearSel(){if(!SEL)return;SEL=null;const s=getSelection();if(s&&!s.isCollapsed)s.removeAllRanges();drawStifte();}
const stiftKnopf=(i,an)=>`<button class="st-p h${i}${an?' an':''}" data-stift="${i}" aria-pressed="${!!an}" title="${esc(STIFTE[i].n)}"><i></i><span>${esc(STIFTE[i].n)}</span></button>`;
function drawStifte(){
  $$('.v.sel').forEach(e=>e.classList.remove('sel'));const e=$('#stifte');if(!SEL){e.hidden=true;return;}
  if(SEL.ganz)for(const r of SEL.ganz)$(`.v[data-r="${r}"]`)?.classList.add('sel');
  const h=hits(SEL.p),f=h.filter(k=>k.f!=='').map(k=>k.f),one=pt(SEL.p[0].r);
  e.innerHTML=`<div class="z1"><b>${esc(selLabel(SEL.p))}</b><button class="ib" data-do="selweg" aria-label="Schliessen">${IC.zu}</button></div><div class="z2">${STIFTE.map((s,i)=>s.an?stiftKnopf(i,f.includes(i)):'').join('')}</div>`+
    `<div class="z2"><button class="st-t" data-do="notiz">${IC.notiz}Notiz</button>${cur.lv!==6?`<a class="st-t tf" href="${url.v(one.b,one.c,one.v)}">${IC.tief}In ${one.c},${one.v} eintauchen</a>`:''}</div>`;e.hidden=false;placeStifte();
}
function placeStifte(){   // breit: direkt unter der gewählten Stelle, ohne Platz darunter darüber; schmal: unten beim Daumen (stil.css)
  const e=$('#stifte');if(e.hidden)return;if(!wide.matches){e.style.left=e.style.top='';return;}
  const R=[];for(const p of SEL?SEL.p:[]){const t=$(`.v[data-r="${p.r}"] .t`);if(t)R.push(...t.getClientRects());}
  const s=getSelection();if(SEL&&!SEL.ganz&&s&&!s.isCollapsed)R.splice(0,R.length,...s.getRangeAt(0).getClientRects());
  const Q=R.filter(r=>r.width>1);if(!Q.length)return;const a=Q[0],z=Q[Q.length-1],m=$('#main').getBoundingClientRect(),w=e.offsetWidth,h=e.offsetHeight;
  const unten=Math.max(...Q.map(r=>r.bottom))+10,oben=Math.min(...Q.map(r=>r.top))-h-10,y=unten+h<innerHeight-8?unten:oben>64?oben:innerHeight-h-16;
  const x=Math.min(Math.max((Q.length>1&&SEL.ganz?Math.min(...Q.map(r=>r.left)):z.left),m.left+12),m.right-w-12);
  e.style.left=Math.max(12,x)+scrollX+'px';e.style.top=y+scrollY+'px';
}
function mark(f){   // Stift ansetzen; derselbe Stift nochmals nimmt die Farbe wieder weg
  if(!SEL)return;const p=SEL.p,h=hits(p),weg=h.some(k=>k.f===f),refs=new Set(p.map(x=>x.r));h.forEach(k=>k.p.forEach(x=>refs.add(x.r)));
  for(const k of h){if(k.f==='')continue;
    if(k.n){if(same(k.p,p)||weg)k.f=weg?'':f;continue;}
    // Farbe nur dort wegnehmen, wo neu gemalt wird; was darüber hinausgeht, bleibt
    k.p=k.p.flatMap(x=>{const y=p.find(y=>y.r===x.r&&x.a<y.b&&y.a<x.b);if(!y)return [x];const o=[];if(x.a<y.a)o.push({...x,b:y.a,q:x.q.slice(0,y.a-x.a)});if(x.b>y.b)o.push({...x,a:y.b,q:x.q.slice(y.b-x.a)});return o;});}
  MARKS=MARKS.filter(k=>k.p.length&&(k.f!==''||k.n));
  if(!weg&&!MARKS.some(k=>same(k.p,p)&&k.f===f))MARKS.push({id:Date.now().toString(36)+Math.random().toString(36).slice(2,6),p,f,n:'',z:Date.now()});
  saveMarks();redraw(refs);clearSel();
}
function openNote(id){
  if(!id){if(!SEL)return;let k=MARKS.find(k=>same(k.p,SEL.p));if(!k){k={id:Date.now().toString(36)+'n',p:SEL.p,f:'',n:'',z:Date.now()};MARKS.push(k);}id=k.id;clearSel();}
  noteAll=false;noteF='';setCtx(true,'notizen');if(!wide.matches)setBlatt('voll');   // voll: die Notiz steht über der Tastatur
  const t=$(`[data-nk="${id}"] textarea`);if(!t)return;t.focus({preventScroll:true});if(wide.matches)t.scrollIntoView({block:'center'});else $('#ctx').scrollTop+=t.closest('.nk').getBoundingClientRect().top-$('#ctx').getBoundingClientRect().top-90;
}
let noteAll=false,noteF='';
const hier=()=>cur.lv===6?[{c:cur.c,v:cur.v}]:selSec?versesOf(selSec):[];
function notizenHtml(){
  const here=new Set(hier().map(k=>`${cur.b}.${k.c}.${k.v}`)),L=MARKS.filter(k=>(noteAll||k.p.some(p=>here.has(p.r)))&&(noteF===''||k.f===noteF)).sort((x,y)=>BOOK[pt(x.p[0].r).b].i-BOOK[pt(y.p[0].r).b].i||order(x.p[0].r)-order(y.p[0].r));
  const F=[...new Set(MARKS.map(k=>k.f).filter(f=>f!==''))].sort();
  return `<div class="filter"><button data-alle="0" aria-pressed="${!noteAll}">Hier</button><button data-alle="1" aria-pressed="${noteAll}">Alle (${MARKS.length})</button>${noteAll?F.map(i=>`<button class="h${i}" data-filter="${i}" aria-pressed="${noteF===i}"><i></i>${esc(STIFTE[i].n)}</button>`).join(''):''}</div>`+
    (L.map(k=>`<div class="nk" data-nk="${k.id}"><button class="q" data-zu="${k.p[0].r}"><small>${esc(selLabel(k.p))}</small><mark class="m h${k.f===''?8:k.f}">${esc((t=>t.length>150?t.slice(0,150)+' …':t)(k.p.map(p=>p.q).join(' ')))}</mark></button>`+
      `<textarea rows="1" aria-label="Notiz zu ${esc(selLabel(k.p))}" placeholder="Notiz schreiben …">${esc(k.n)}</textarea><div class="un">${STIFTE.map((s,i)=>s.an||k.f===i?`<button class="f h${i}${k.f===i?' an':''}" data-nkf="${i}" title="${esc(s.n)}" aria-label="${esc(s.n)}"><i></i></button>`:'').join('')}<button class="weg" data-nkweg>Entfernen</button></div></div>`).join('')||
      `<p class="kern">${noteAll?'Noch nichts markiert.':'Hier hast du noch nichts markiert.'} Solange die Notizen offen sind, markierst du einen Vers mit einem Tipp. Sonst tippst du auf die Verszahl oder ziehst über ein paar Worte.</p>`)+
    `<details class="farben" style="margin-top:22px"${farbenOffen?' open':''}><summary>Meine Stifte</summary><p class="leise">${STHILFE}</p><ul data-stl>${stifteListe()}</ul></details>`+
    `<details><summary>Sichern</summary><div class="in"><p>Markierungen und Notizen liegen nur in diesem Browser. Mit einer Datei nimmst du sie auf ein anderes Gerät mit.</p><p class="akt" style="margin-top:12px"><button class="kn2" data-do="sichern">Datei speichern</button><button class="kn2" data-do="einlesen">Datei einlesen</button></p></div></details>`;
}
let farbenOffen=false;
// Eine Farbe hat zu jeder Zeit genau eine Bedeutung. Wer sie ändert, obwohl schon Stellen damit markiert sind, entscheidet, was mit ihnen geschieht.
const mitFarbe=i=>MARKS.filter(k=>k.f===i).length,stellen=n=>n===1?'1 Stelle':n+' Stellen';let SN=null,PA=null;   // SN {i,n}: neue Bedeutung, noch nicht entschieden; PA: Stift, dessen Palette offen ist
const freieFarbe=i=>STIFTE.map((s,j)=>j).filter(j=>j!==i&&!mitFarbe(j)).sort((a,b)=>STIFTE[a].an-STIFTE[b].an)[0];
function farbPunkt(i){const z=i===8?IC.notiz:['?','!','→'].filter(z=>zeichenStift(z)===i).join('');return `<button class="stfb" data-fk="${i}" aria-expanded="${PA===i}" aria-label="Farbe von «${esc(stiftArt(i))}» ändern, jetzt ${fn(i)}"><i class="pkt">${z}</i></button>`;}
const palette=i=>PA!==i?'':`<li class="stpal" role="group" aria-label="Farbe für «${esc(stiftArt(i))}»">${PAL.map(([n,l],c)=>`<button data-pal="${c}" aria-pressed="${farbe(i)===c}" aria-label="${n}" title="${n}"><i style="background:var(--l-${l})"></i></button>`).join('')}</li>`;
const STHILFE='Tippe auf einen Punkt, um die Farbe zu ändern. Den Namen kannst du überschreiben. ?, ! und → setzt du im Weg «Verstehen».';
function stifteListe(){return STIFTE.map((s,i)=>{const n=mitFarbe(i),q=SN&&SN.i===i,j=q?freieFarbe(i):0;
  return `<li class="h${i}${s.an?'':' aus'}">${farbPunkt(i)}<input type="text" maxlength="24" value="${esc(q?SN.n:s.n)}" data-sn="${i}" aria-label="Bedeutung von ${fn(i)}"><small>${n?stellen(n):''}</small><input type="checkbox" class="schalter" data-san="${i}"${s.an?' checked':''} aria-label="${esc(s.n)} verwenden"></li>`+palette(i)+
    (q?`<li class="sf" role="group" aria-label="Was geschieht mit den bisherigen Stellen?"><p><b>${fn(i)} bedeutet bisher «${esc(s.n)}».</b> ${n===1?'Eine Stelle ist':n+' Stellen sind'} schon so markiert. Was soll mit ${n===1?'ihr':'ihnen'} geschehen?</p>`+
      (j!==undefined?`<button data-sf="neu"><b>Neu beginnen</b><small>Bisherige Stellen bleiben «${esc(s.n)}» und wechseln zu ${fn(j)}. ${fn(i)} ist ab jetzt «${esc(SN.n)}».</small><span class="sfb"><i class="h${j}"></i>${esc(s.n)}<i class="h${i}"></i>${esc(SN.n)}</span></button>`:`<p class="leise">Alle acht Farben sind schon in Gebrauch. Um neu zu beginnen, entferne zuerst die Markierungen einer Farbe.</p>`)+
      `<button data-sf="alle"><b>Nur umbenennen</b><small>Auch die bisherigen Stellen bedeuten ab jetzt «${esc(SN.n)}».</small></button><button data-sf="zu"><b>Abbrechen</b></button></li>`:'');}).join('')+`<li class="h8">${farbPunkt(8)}<span class="stfest">Notiz ohne Stift</span></li>`+palette(8);}
function stifteZeig(){$$('[data-stl]').forEach(e=>e.innerHTML=stifteListe());}
function stiftName(i,n){const alt=STIFTE[i].n,d=STIFTE.findIndex((s,j)=>j!==i&&fold(s.n)===fold(n));SN=null;
  if(n&&n!==alt){if(d>=0)toast(`«${STIFTE[d].n}» gibt es schon: ${fn(d)}`);else if(mitFarbe(i))SN={i,n};else{STIFTE[i].n=n;mem.set('stifte',STIFTE);}}
  stifteZeig();if(SN)($('dialog[open] .sf')||$('.sf')).scrollIntoView({block:'nearest'});}
function stiftFrage(w){const {i,n}=SN,s=STIFTE[i],j=freieFarbe(i);SN=null;if(w!=='zu'){let R=[];if(w==='neu'){STIFTE[j]={...STIFTE[j],n:s.n,an:true};const L=MARKS.filter(k=>k.f===i);L.forEach(k=>k.f=j);R=L.flatMap(k=>k.p.map(p=>p.r));}
    STIFTE[i]={...s,n,an:true};mem.set('stifte',STIFTE);if(w==='neu'){saveMarks();redraw([...new Set(R)]);toast(`${fn(i)} ist jetzt «${n}», «${s.n}» ist ${fn(j)}`);}else{if(CTX.tab==='notizen'&&ctxOn())drawCtx();toast(`${fn(i)} ist jetzt «${n}»`);}}
  stifteZeig();}
function sichern(){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({art:'atmo-bible-notizen',fassung:1,stifte:STIFTE,marken:MARKS,wege:WEG()},null,1)],{type:'application/json'}));a.download='level-bible-notizen.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);}
function einlesen(){const i=document.createElement('input');i.type='file';i.accept='.json,application/json';i.onchange=async()=>{try{
  const d=JSON.parse(await i.files[0].text()),ok=d.art==='atmo-bible-notizen'&&Array.isArray(d.marken)&&d.marken.every(k=>typeof k.id==='string'&&/^\w+$/.test(k.id)&&(k.f===''||Number.isInteger(k.f)&&k.f>=0&&k.f<8)&&typeof k.n==='string'&&Array.isArray(k.p)&&k.p.length&&k.p.every(p=>/^[0-9A-Z]{3}\.\d+\.\d+$/.test(p.r)&&BOOK[p.r.slice(0,3)]&&Number.isInteger(p.a)&&Number.isInteger(p.b)&&typeof p.q==='string'));
  if(!ok)throw 0;const ids=new Set(d.marken.map(k=>k.id)),st=Array.isArray(d.stifte)&&d.stifte.length===8&&d.stifte.every(s=>typeof s.n==='string')?d.stifte.map((s,i)=>({n:s.n.slice(0,24),an:!!s.an,c:s.c??i})):null;if(st&&(new Set(st.map(s=>s.c)).size<8||st.some(s=>!PAL[s.c])))st.forEach((s,i)=>s.c=i);
  if(st){MARKS=MARKS.filter(k=>!ids.has(k.id));if(!MARKS.some(k=>k.f!=='')){STIFTE=st;if(st.some(s=>s.c===NOTIZF))farbeMerken(8,PAL.findIndex((_,c)=>!st.some(s=>s.c===c)));farbenSetzen();}else{   // schon eigene Markierungen: jede Farbe aus der Datei sucht ihre Bedeutung, damit nichts vermischt wird
    const nach={},voll=new Set(STIFTE.map((s,j)=>j).filter(mitFarbe));for(const j of [...new Set(d.marken.map(k=>k.f))].filter(f=>f!=='')){let z=STIFTE.findIndex(s=>fold(s.n)===fold(st[j].n));if(z<0){z=!voll.has(j)?j:STIFTE.map((s,i)=>i).find(i=>!voll.has(i));if(z===undefined){toast('Zu viele Bedeutungen: Es gibt nur acht Farben');return;}STIFTE[z]={...STIFTE[z],n:st[j].n,an:true};}voll.add(z);nach[j]=z;}
    d.marken.forEach(k=>{if(k.f!=='')k.f=nach[k.f];});}mem.set('stifte',STIFTE);}
  MARKS=[...MARKS.filter(k=>!ids.has(k.id)),...d.marken.map(({id,p,f,n,z})=>({id,f,n,z:+z||0,p:p.map(({r,a,b,q})=>({r,a,b,q}))}))];
  saveMarks();redraw([...new Set(MARKS.flatMap(k=>k.p.map(p=>p.r)))]);wegeLesen(d.wege);toast(`${d.marken.length} Markierungen eingelesen`);}catch(e){toast('Diese Datei passt nicht');}};i.click();}

// ------------------------------------------------------------------ Strukturzeichen im Text: «→» (daraus folgt) und «↔» (dagegen) werden Spalten, nicht Fliesstext
// Zeichen in Klammern und Anführungen gehören zum Wortlaut und trennen nicht.
function teile(t,trenn){const out=[];let tief=0,a=0;for(let i=0;i<t.length;i++){const c=t[i];if('«‹(['.includes(c))tief++;else if('»›)]'.includes(c))tief=Math.max(0,tief-1);else if(!tief&&t.startsWith(trenn,i)){out.push(t.slice(a,i).trim());a=i+trenn.length;i=a-1;}}out.push(t.slice(a).trim());return out;}
const GZ=/ (→|↔) /;
function glied(t){   // → {kopf, zeilen:[{z,s:[…]}]} oder null, wenn nichts zu gliedern ist
  t=String(t||'').trim();const hat=x=>teile(x,' → ').length>1||teile(x,' ↔ ').length>1;if(!GZ.test(t)||!hat(t))return null;
  let kopf='';const v=teile(t.slice(0,t.search(GZ)),': ');if(v.length>1&&v[0].length<=44&&!/^«/.test(t.slice(v[0].length+2))&&!hat(v[0])){kopf=v[0];t=t.slice(kopf.length+2).trim();}
  const zeile=x=>{const g=teile(x,' ↔ ');if(g.length>1)return g.every(y=>teile(y,' → ').length===2)?g.map(y=>({z:'→',s:teile(y,' → ')})):[{z:'↔',s:g}];return [{z:'→',s:teile(x,' → ')}];};
  for(const tr of ['; ',', ']){const S=teile(t,tr);if(S.length>1&&S.every(hat))return {kopf,zeilen:S.flatMap(zeile)};}   // mehrere Paare: je eine Zeile
  return {kopf,zeilen:zeile(t)};}
const GI={'→':'daraus folgt','↔':'dagegen'},gzeichen=z=>`<i class="sz-i" role="img" aria-label="${GI[z]}">${I(z==='→'?'<path d="M5 12h13M13 7l5 5-5 5"/>':'<path d="M5 12h14M9 8l-4 4 4 4M15 8l4 4-4 4"/>')}</i>`;
const gzeile=({z,s})=>s.length===2?`<span class="sz-p ${z==='→'?'':'sz-gg'}"><span>${rich(s[0])}</span>${gzeichen(z)}<span>${rich(s[1])}</span></span>`:`<span class="sz-k">${s.map((x,i)=>`<span>${i?gzeichen(z):''}<span>${rich(x)}</span></span>`).join('')}</span>`;
const gliedHtml=(t,g=glied(t))=>/^→ /.test(t)&&!g?`<span class="sz"><span class="sz-k ab"><span>${gzeichen('→')}<span>${rich(t.slice(2))}</span></span></span></span>`:g?`<span class="sz">${g.kopf?`<span class="sz-v">${rich(g.kopf)}</span>`:''}${g.zeilen.map(gzeile).join('')}</span>`:rich(t);
// Überschrift über den Spalten: «A: wer → Verheissung (Rahmen)» steht als wer | Verheissung über den Teilen, der Rest davor
function rolleHtml(role,label){const m=/^(.*?)(?: \(([^()]*)\))?$/.exec(role),r=glied(m[1]),l=glied(label);if(!r||!l||r.zeilen.length>1||l.zeilen.some(x=>x.s.length!==2||x.z!==r.zeilen[0].z)||r.zeilen[0].s.length!==2)return '';
  const vor=[r.kopf==='Paar'?'':r.kopf,m[2]].filter(Boolean).join(' · '),s=r.zeilen[0].s;return `${vor?`<b class="mk-r">${esc(vor)}</b>`:''}<span class="sz-p sz-h${r.zeilen[0].z==='→'?'':' sz-gg'}"><b>${esc(s[0])}</b><i></i><b>${esc(s[1])}</b></span>`;}

// ------------------------------------------------------------------ Merkbild: Aufbau des Abschnitts (Kernanalyse), Formen wie in «Eintauchen»
const MK_FORM={scenes:'seq',map:'seq',circle:'seq',timeline:'time',arrows:'flow',columns:'cols',balance:'cols',switch:'cols',mirror:'cols',levels:'bands',stairs:'stairs',grid:'grid',tree:'chain',dialogue:'talk',outline:'frame',rings:'frame',lanes:'lanes'};
const MK_KEY=/^(Wende|Pointe|Spitze|Mitte|Zentrum|Tiefpunkt|Scharnier)\b/,mkPrime=x=>/^[A-Z]'/.test(x[0]||''),mkBase=x=>(/^([A-Z])'?(?:\s|$|\()/.exec(x[0]||'')||[])[1]||'';
function mkRef(ref){if(!ref)return null;const [a,z]=ref.split('-'),p=pt(a),q=pt(z||a);return p.v&&q.v?{label:span(p.c,p.v,q.c,q.v),ref:a}:null;}
function mkUnit(M,id,depth){
  const u=M.u[id];if(!u)return '';const E=u.e,n=E.length;let form=MK_FORM[u.v]||'seq';if(form==='cols'&&n>4)form=u.v==='mirror'?'seq':'grid';
  const lanes=form==='lanes'?[...new Set(E.map(e=>e[0]).filter(x=>/^Strang\b/.test(x)))]:[];if(form==='lanes'&&(lanes.length<2||lanes.length>3))form='seq';
  const roles=new Set(Object.values(M.u).flatMap(x=>x.e.map(e=>e[0]))),who=form==='talk'?E.map(e=>{const w=(/^([^:«»]{2,28}):\s+(?=«)/.exec(e[1])||[])[1]||'';return /\d/.test(w)||roles.has(w)||roles.has(w.split(' ')[0])?'':w;}):[],voices=[...new Set(who.filter(Boolean))];
  const node=(i,cls='',style='')=>{const [role,label,ref,child]=E[i],sp=mkRef(ref),kid=child&&M.u[child]&&depth<3?M.u[child]:null,rep=i>0&&E[i-1][0]===role&&['grid','chain','lanes'].includes(form);
    return `<div class="mk-n${cls}${MK_KEY.test(role)?' key':''}"${style?` style="${style}"`:''}>`+(role&&!rep&&!label.startsWith(role+':')?rolleHtml(role,label)||`<b class="mk-r${/^\d+$/.test(role)?' num':''}">${rich(role)}</b>`:'')+`<span class="mk-l">${gliedHtml(label)}</span>`+
      (sp?`<a class="mk-ref" href="${refHref(sp.ref)}" data-zeig="${sp.ref}">${esc(sp.label)}</a>`:'')+(kid?`<details class="mk-c"><summary>${kid.e.length} Teile</summary>${mkUnit(M,child,depth+1)}</details>`:'')+'</div>';};
  let body;
  if(form==='frame'){const ring=(lo,hi)=>{let out='';for(let i=lo;i<=hi;i++){const x=mkBase(E[i]);let j=-1;if(x&&!mkPrime(E[i]))for(let k=hi;k>i;k--)if(mkBase(E[k])===x&&mkPrime(E[k])){j=k;break;}
      if(j>0){out+=`<div class="mk-ring">${node(i)}<div class="mk-in">${ring(i+1,j-1)}</div>${node(j)}</div>`;i=j;}else out+=node(i);}return out;};body=ring(0,n-1);}
  else if(form==='talk')body=E.map((e,i)=>node(i,who[i]?(voices.indexOf(who[i])%2?' b':' a'):' m')).join('');
  else if(form==='lanes')body=E.map((e,i)=>{const k=lanes.indexOf(e[0]);return node(i,k<0?' wide':'',k<0?'':`grid-column:${k+1}`);}).join('');
  else if(form==='stairs')body=E.map((e,i)=>node(i,'',`--i:${i}`)).join('');
  else body=E.map((e,i)=>node(i,form==='cols'&&n===3&&i===2?' wide':'')).join('');
  return `<div class="mk mk-${form}"${form==='lanes'?` style="--n:${lanes.length}"`:form==='grid'?` style="--w:${(L=>L>70?'100%':L>34?'14em':'9.5em')(Math.max(...E.map(e=>e[1].length)))}"`:''}>${body}</div>`;
}
const coreOf=s=>(KON(s).core||{})[s.range]||null;
function aufbauHtml(s){
  const M=(KON(s).z||{})[s.range],g=(coreOf(s)||{}).gist||satz(zusf(s));let h=`<p class="kern">${rich(g)}</p>`;
  if(M&&M.u[M.root]){const t=M.u[M.root].t,kw=(M.k||[]).flatMap(([ref,ws])=>ws.map(w=>`<li><a href="${refHref(ref)}" data-zeig="${ref.split('-')[0]}">${/[«»]/.test(w)?esc(w):`«${esc(w)}»`}</a></li>`));
    h+=`<figure class="merk">${t?`<figcaption>${rich(t)}</figcaption>`:''}${mkUnit(M,M.root,0)}${kw.length?`<div class="mk-kw"><ul>${kw.join('')}</ul></div>`:''}</figure>`;}
  return h+wegHtml((coreOf(s)||{}).proc||'VERDICHTUNG','So entsteht der Aufbau');
}
const det=(h,b,open)=>b?`<details${open?' open':''}><summary>${esc(h)}</summary><div class="in">${b}</div></details>`:'';
const TRAD={jewish:'Jüdisch',church_fathers:'Alte Kirche',reformation:'Reformation',modern:'Neuzeit'};
const BRUECKE={narrative:'Was die Erzählung zeigt',parable:'Was das Gleichnis zeigt',law:'Wie Traditionen damit umgehen',prayer:'Mitbeten',psalm:'Mitbeten',prophecy:'Wie es gelesen wurde',apocalyptic:'Wie es gelesen wurde'};   // Brücke je Textart (PROC-DAMALS-HEUTE 2.0)
// Verweis auf die Arbeitsweise, genau auf die Fassung, nach der der Inhalt entstanden ist
// Unter jedem eigenen Text: was er ist, wie weit er geprüft ist, und die Regeln, nach denen er entstanden ist
const eigenHtml=b=>`<p class="leise eigen">Eigene Übersetzung aus dem ${groupOf(b).testament==='OT'?'Hebräischen':'Griechischen'}, noch ein Entwurf. <a href="#/arbeit/${SPR.arbeit}">So übersetzen wir</a></p>`;
const wegHtml=(ref,t)=>{const [id,v]=ref.replace('PROC-','').split('@');return `<p class="ak"><a href="#/arbeit/${id}${v?'/'+v:''}">${esc(t)}${v?` (Fassung ${esc(v)})`:''}</a></p>`;};
function verstehenHtml(s,k){   // Worum es geht, Übersetzung, Deutungen, wie andere die Stelle gelesen haben, Fragen
  const B=KON(s),mine=x=>[s.id,s.unit].includes(x.subject)||(x.subjects||[]).includes(s.id),core=coreOf(s);
  const qs=(B.reflections||[]).filter(mine),ints=(B.interpretations||[]).filter(mine),rc=(B.receptions||[]).filter(mine);
  const D=B.decisions||{},ref=k&&`${s.book}.${k.c}.${k.v}`,dec=k?[...(D[ref]||[])]:[];
  // Fehlt eine Stelle über mehrere Verse (Jos 21,36–37), steht die Begründung beim ersten; die folgenden zeigen sie auch.
  if(k&&BOOK[s.book].i<39&&ref in ZU&&!ZA.has(ref)){let v=k.v;while(v>1&&!ZA.has(`${s.book}.${k.c}.${v}`))v--;dec.push(...(D[`${s.book}.${k.c}.${v}`]||[]));}
  return `<div class="st">${det('Worum es geht',paras(core&&core.core||zusf(s)),true)}`+
    det('Zur Übersetzung',dec.map(d=>`<p><b>${esc(d.target)}</b>${d.other_options&&d.other_options.length?` · auch möglich: ${esc(d.other_options.join(', '))}`:''}<br>${rich(d.note||'')}</p>`).join(''),dec.length<3)+
    det('Wie man es verstehen kann',ints.map(x=>`<p>${rich(x.claim)}</p>${x.caveat?`<p class="leise">${rich(x.caveat)}</p>`:''}`).join(''),!k)+
    det('Wie andere es gelesen haben',rc.map(x=>`<p><b>${esc([TRAD[x.tradition],x.period].filter(Boolean).join(', '))}</b><br>${rich(x.text)}</p>`).join(''))+
    det(BRUECKE[(core||{}).mode]||'Grundsatz',(core&&['list','genealogy'].includes(core.mode)?[]:(B.principles||[]).filter(mine)).map(x=>`<p>${rich(x.text)}</p>`).join(''))+
    (SET.apps?det('Ideen für heute',(B.applications||[]).filter(mine).map(x=>`<p>${x.ctx_label?`<b>${esc(x.ctx_label)}</b><br>`:''}${rich(x.text)}</p>${x.limits?`<p class="leise">Grenze: ${rich(x.limits)}</p>`:''}`).join('')):'')+
    det('Fragen zum Weiterdenken',qs.map(x=>`<p>${rich(x.q)}</p>`).join(''))+'</div>'+wegHtml((ints[0]||{}).proc||'STUDIE','So entstehen Deutungen')+(qs.length?wegHtml(qs[0].proc||'WEITERDENKEN','So entstehen die Fragen'):'');
}

// ------------------------------------------------------------------ Kontext rechts: Aufbau (im Vers: Urtext), Verstehen, Notizen
// Breit eine Spalte rechts (gemerkt für Lesen und für Vers). Schmal ein Blatt von unten: zu, klein (nur die Reiter), halb oder voll.
let blatt='',blattT=0;
const ctxOn=()=>cur.lv>3&&(wide.matches?(cur.lv===4?CTX.lesen:CTX.tief):!!blatt);
const BH={'':'0px',klein:'84px',halb:'52dvh',voll:'100dvh'},STUFEN=['','klein','halb','voll'];   // voll wird in stil.css auf den Platz zwischen Leiste und Werkzeugen begrenzt
function blattMass(){W.style.setProperty('--bh',BH[blatt]);W.classList.toggle('blattvoll',blatt==='voll');W.classList.toggle('blattklein',blatt==='klein');}
function blattStart(old){   // beim Wechsel der Ebene gilt die Stufe, die man dort zuletzt hatte; von Vers zu Vers bleibt sie
  clearTimeout(blattT);if(wide.matches)blatt='';else if(!old||old.lv!==cur.lv)blatt=cur.lv===4?CTX.schmalL:cur.lv>4?CTX.schmalT:'';blattMass();W.classList.toggle('hatctx',ctxOn());}
function setBlatt(z){
  if(cur.lv<4)return;   // nur Text und Vers haben einen Kontext; anderswo bliebe das Blatt leer
  if(cur.lv===4)CTX.schmalL=z&&'klein';else CTX.schmalT=z==='voll'?'halb':z;mem.set('kontext2',CTX);
  const war=blatt;blatt=z;clearTimeout(blattT);W.classList.remove('zieht','ruhig');
  if(z){if(!W.classList.contains('hatctx')){W.style.setProperty('--bh','0px');W.classList.add('hatctx');}if(!war)drawCtx();void $('#ctx').offsetHeight;}
  else blattT=setTimeout(()=>{if(!blatt&&!wide.matches){W.classList.remove('hatctx');drawCtx();}},260);
  blattMass();if(z==='klein')$('#ctx').scrollTop=0;$('.griff')?.setAttribute('aria-label',z==='voll'?'Blatt verkleinern':'Blatt vergrössern');chrome();
}
function setCtx(on,tab){if(cur.lv<4)return;
  if(tab)CTX.tab=tab;if(!wide.matches){mem.set('kontext2',CTX);if(on&&blatt)drawCtx();setBlatt(on?(blatt==='voll'?blatt:'halb'):'');return;}
  const a=anchor();if(cur.lv===4)CTX.lesen=on;else CTX.tief=on;mem.set('kontext2',CTX);
  W.classList.toggle('hatctx',ctxOn());drawCtx();chrome();a&&a();placeStifte();
}
const anchor=()=>cur.lv===4&&ruecke;   // die Stelle im Text bleibt stehen, wenn sich Breite oder Schriftgrösse ändern
const bedarf=(tab,s,k)=>tab==='notizen'?[]:tab==='urtext'?[UN(s.book,k.c)]:tab==='damals'?[KN(s),KB(s.book),'w/welt']:[KN(s)];   // was ein Reiter braucht
function drawCtx(){
  const c=$('#ctx'),s=cur.lv>4?cur.s:selSec;if(!ctxOn()||!s){c.innerHTML='';c.dataset.k=c.dataset.fehlt='';urStop();return;}
  const k=cur.lv===6?{c:cur.c,v:cur.v}:null,da=PACK[KN(s)],vw=verweiseVon(s,k),T=[[k?'urtext':'aufbau',k?'Urtext':'Aufbau',1],['damals','Damals',1],['verweise','Verweise',!da||vw[0].length+vw[1].length],['verstehen','Verstehen',1],['notizen','Notizen',1]];   // [Kennung, Name, hat Inhalt]
  const tab=(T.find(t=>t[0]===CTX.tab&&t[2])||T.find(t=>t[2]))[0],key=s.id+tab+(k?k.c+'.'+k.v:''),gleich=c.dataset.k===key,y=gleich?c.scrollTop:0,fehlt=bedarf(tab,s,k).filter(n=>!PACK[n]);c.dataset.soll=key;c.dataset.fehlt=[...new Set([...fehlt,...da?[]:[KN(s)]])].join(' ');
  const auf=gleich?$$('details[open]>summary',c).map(e=>e.textContent):null;   // beim Nachladen bleibt offen, was offen war
  c.innerHTML=`<div class="kopf"><button class="griff" data-do="griff" aria-label="Blatt vergrössern"></button><button class="ib zu" data-do="kontext" aria-label="Kontext ausblenden">${IC.zu}</button><div class="tabs${tab==='notizen'?' nt':''}" role="tablist">${T.map(([i,n,da])=>`<button role="tab" data-tab="${i}" aria-selected="${i===tab}"${da?'':` disabled title="Hier noch ohne Inhalt"`}>${n}</button>`).join('')}</div></div>`+
    (cur.lv===4&&tab!=='notizen'?`<p class="wo"><b>${esc(plain(s.title))}</b>${esc(BOOK[s.book].de)} ${secSpan(s)}</p>`:'')+
    (fehlt.length?fehlt.some(n=>FEHL[n])?fehlHtml(tab==='urtext'?'Der Urtext':'Der Kontext'):ladeBuch(tab==='urtext'?'Der Urtext':'Der Kontext'):tab==='urtext'?urtextHtml():tab==='aufbau'?aufbauHtml(s):tab==='damals'?damalsHtml(s,k):tab==='verweise'?verweiseHtml(s,k):tab==='verstehen'?verstehenHtml(s,k):notizenHtml());
  if(auf&&tab==='verweise')$$('details>summary',c).forEach(e=>{if(auf.includes(e.textContent))e.parentNode.open=true;});
  $$('details.wn[open]',c).forEach(namenFuell);zeilenRO.disconnect();if($('.ur',c)){zeilen72();zeilenRO.observe($('.ur',c));}c.dataset.k=key;c.scrollTop=y;if(c.dataset.fehlt)nachladen(c.dataset.fehlt.split(' '));if(UT){if(tab==='urtext'&&UT.wo===location.hash)urKnopf();else urStop();}
}

// ------------------------------------------------------------------ Lesen: das ganze Buch als ein Strom
const vEl=(c,v)=>$(`.v[data-r="${cur.b}.${c}.${v}"]`);
const verseHtml=(b,c,v)=>{const r=`${b}.${c}.${v}`,big=PACK[SL+b].var.has(r);if(!text(b,c,v))return `<a class="v fehlt var" data-r="${r}" href="${url.v(b,c,v)}" title="Dieser Vers fehlt in der Grundausgabe. Antippen zeigt, wer ihn hat."><sup>${v}</sup><span class="t"></span>[–]</a> `;
  return `<span class="v${big?' var':''}" data-r="${r}"><sup>${v}</sup><span class="t">${verseInner(r,text(b,c,v))}</span></span> `;};
let FLOW='';
function drawFlow(r){
  const B=BOOK[r.b];let h='',ch=0,zu=false;
  for(const s of secsOf(r.b)){const vs=versesOf(s);let open=false;
    const zuBei=k=>ZU[`${r.b}.${k.c}.${k.v}`]===0,abs=k=>{const z=zuBei(k);h+=`${open?'</p>':''}<p${z?` class="zus${ZA.has(`${r.b}.${k.c}.${k.v}`)?' erst':''}${BOOK[r.b].i<39?' at':''}"`:''}>`;zu=z;open=true;};
    const kap=c=>{h+=`${open?'</p>':''}${ch?'</section>':''}<section class="kap" data-c="${c}"><h2 class="kn"${B.n===1?' hidden':''}><b>${c}</b><span>${esc(chTitle(r.b,c))}</span></h2>`;ch=c;open=false;};
    if(vs[0].c!==ch)kap(vs[0].c);h+=`<h3><button data-auf="${esc(s.id)}" title="Aufbau und Kontext zeigen">${esc(plain(s.title))}</button></h3>`;
    for(const k of vs){if(k.c!==ch)kap(k.c);if(!open||zuBei(k)!==zu)abs(k);h+=verseHtml(r.b,k.c,k.v);}h+='</p>';}
  const nb=LESBAR[LESBAR.indexOf(r.b)+1];
  $('#main').innerHTML=`<article class="flow">${h}</section></article><div class="weiter"><a href="#/${r.b}"><b>${esc(B.de)}</b><span>Zur Übersicht des Buchs</span></a>${nb?`<a class="vor" href="${url.les(nb,1)}"><b>${esc(BOOK[nb].de)}</b><span>Weiterlesen</span></a>`:''}</div>`;FLOW=r.b;
}
// Eine geöffnete Stelle (Link, Adresse, Blättern) gilt, bis ein Mensch scrollt. Verschiebt sich die Seite von selbst (Schrift, Umbruch, Browser), rückt sie wieder an ihren Platz, und die Adresse bleibt.
// Mensch heisst: Rad, Finger, Scroll-Taste, Rollbalken. Bildschirmleser und die Suche des Browsers geben kein solches Zeichen: Scrollt es, ohne dass sich der Text geändert hat, gilt das nach zwei Sekunden auch.
// Danach gilt der Vers, bei dem man gerade liest (lese): Bricht der Text neu um, bleibt er auf derselben Höhe. Das Nachrücken der Browser ist dafür aus (overflow-anchor in stil.css), sonst rückte es doppelt.
let lastY=0,lastH=0,ziel=null,lese=null,hand=-1e4;
const frei=()=>{ziel=lese=null;},oben=()=>$('#bar').offsetHeight+8;   // oben: ein Mass für alles, unabhängig vom Bildschirm. Hier beginnt eine geöffnete Stelle, und wer weiterliest, ist beim Vers, der hier steht
for(const n of ['wheel','touchmove','keydown','mousedown'])addEventListener(n,e=>{const t=e.target,balken=n==='mousedown'&&t===W&&e.clientX>=W.clientWidth;
  if(n==='keydown'?!['ArrowUp','ArrowDown','PageUp','PageDown','Home','End',' ','Tab'].includes(e.key):n==='mousedown'&&!balken)return;if(t.closest&&t.closest('#ctx,dialog'))return;hand=performance.now()+(balken?1e4:0);},{passive:true,capture:true});
function kopf(e){   // wo ein Vers beginnt: mit dem Kapitel oder Zwischentitel, der über ihm steht
  const t=!e.previousElementSibling&&e.parentElement.previousElementSibling;if(!t||!t.matches('h2,h3'))return e;return t.matches('h2')||t.previousElementSibling&&t.previousElementSibling.matches('h2')?t.closest('.kap'):t;}
function zielY(){const e=ziel.v>1?vEl(ziel.c,ziel.v):$(`.kap[data-c="${ziel.c}"]`);return ziel.c===1&&ziel.v<2?0:Math.max(0,Math.min(kopfTop(e)+scrollY-oben(),W.scrollHeight-innerHeight));}
const kopfTop=e=>(e.matches('.v')?kopf(e):e).getBoundingClientRect().top;
function hin(){ziel.y=zielY();if(Math.abs(scrollY-ziel.y)>.5)scrollTo(0,ziel.y);ziel.ist=lastY=scrollY;}
function jump(c,v){if(!$(`.kap[data-c="${c}"]`))return;ziel={b:cur.b,c,v:v>1&&vEl(c,v)?v:1,seit:performance.now()};hin();track(true);}
function halten(){   // gilt die geöffnete Stelle noch? Wenn ja, steht sie danach an ihrem Platz
  if(!ziel)return false;if(cur.lv!==4||FLOW!==cur.b||ziel.b!==cur.b||!trackV[0].isConnected){frei();return false;}   // isConnected: Während eine andere Seite lädt, ist der Text schon weg
  const t=performance.now(),weg=Math.abs(scrollY-ziel.ist)>4,neu=Math.abs(zielY()-ziel.y)>1;
  if(weg&&(t-hand<600||!neu&&t-ziel.seit>2000)){frei();return false;}
  if(neu)ziel.seit=t;if(neu||weg)hin();return true;}
function merke(e){lese={e,o:e.getBoundingClientRect().top,y:scrollY};}
function ruecke(){if(halten()||cur.lv!==4||!lese||!lese.e.isConnected)return;const d=lese.e.getBoundingClientRect().top-lese.o+scrollY-lese.y;if(Math.abs(d)>1){scrollBy(0,d);lastY=scrollY;}merke(lese.e);}
new ResizeObserver(ruecke).observe($('#main'));
let hashT,ADR='';   // ADR: die Adresse, die gerade gezeigt wird. Steht schon eine andere da, hat jemand getippt und show() folgt gleich: Die Lesestelle darf sie nicht überschreiben, sonst geht der Tipp verloren
function track(force){   // wo man liest: Ort, Fortschritt, Abschnitt im Kontext, Adresse
  if(cur.lv!==4||FLOW!==cur.b||!trackV[0].isConnected)return;let p=halten()&&{b:ziel.b,c:ziel.c,v:ziel.v};
  if(!p){const L=trackV,y=oben()+14;let lo=0,hi=L.length-1;while(lo<hi){const m=lo+hi+1>>1;kopfTop(L[m])<=y?lo=m:hi=m-1;}p=pt(L[lo].dataset.r);merke(L[lo]);}
  const moved=!pos||pos.c!==p.c||pos.v!==p.v||pos.b!==p.b;W.style.setProperty('--p',scrollY/Math.max(1,document.body.scrollHeight-innerHeight));
  if(!moved&&!force)return;const oc=cur.c;pos=p;cur.c=p.c;cur.v=p.v;const s=secAt(p.b,p.c,p.v);if(s!==selSec){selSec=s;if(!$('#ctx').contains(document.activeElement))drawCtx();}
  if(oc!==p.c||force)chrome();else stufenNeu();clearTimeout(hashT);hashT=setTimeout(()=>{if(cur.lv!==4||location.hash!==ADR)return;mem.set('stelle',pos);history.replaceState(null,'',url.les(p.b,p.c,p.v));ADR=location.hash;},350);
}
let trackV=[];

function aufbauAuf(id){   // Zwischentitel: Aufbau und Kontext des Abschnitts daneben öffnen, nochmals tippen schliesst
  const s=SECS.find(s=>s.id===id);if(ctxOn()&&selSec===s&&CTX.tab==='aufbau'&&blatt!=='klein'){setCtx(false);return;}
  setCtx(true,'aufbau');jump(s.c0,s.v0);if(selSec!==s){selSec=s;drawCtx();}}
// ------------------------------------------------------------------ Vers
function footNav(a,z){return `<nav class="weiter" aria-label="Weiter">${a?`<a href="${a.h}"><b>‹ ${esc(a.t)}</b><span>${esc(a.s)}</span></a>`:'<a style="visibility:hidden"></a>'}${z?`<a class="vor" href="${z.h}"><b>${esc(z.t)} ›</b><span>${esc(z.s)}</span></a>`:'<a style="visibility:hidden"></a>'}</nav>`;}
// Am Rand eines Buchs geht es im nächsten weiter, das schon Text hat. Was dabei übersprungen wird, sagt eine kurze Meldung.
const nachbarBuch=b=>{const i=LESBAR.indexOf(b);return [LESBAR[i-1],LESBAR[i+1]];};
function sprungText(old,h){if(!old||!(old.lv>3)||old.z)return '';const x=neighbours(old).find(x=>x&&x.b&&x.h===h);if(!x)return '';const n=Math.abs(BOOK[x.b].i-BOOK[old.b].i)-1;return n?`${BOOK[x.b].de}. ${n===1?'Ein Buch':n+' Bücher'} dazwischen ${n===1?'hat':'haben'} noch keinen Text.`:BOOK[x.b].de;}
function neighbours(r){
  if(r.zt&&zeiten())return zeiten().nachbarn(r);
  if(r.bau&&welt()&&bau(r.bau)){const B=bau(r.bau),n=r.st||1,g=i=>B.s[i-1]?{h:`#/plaene/${B.id}/${i}`,t:B.s[i-1].j}:null;return [g(n-1),g(n+1)];}
  if(r.spr&&welt()&&sprachZeit(r.spr)){const Z=welt().sp.z,i=Z.indexOf(sprachZeit(r.spr)),g=x=>x&&{h:'#/orte/sprachen/'+x.id,t:x.n};return [g(Z[i-1]),g(Z[i+1])];}
  if(r.geb&&welt()&&gebiet(r.geb)){const Z=welt().g.z,i=Z.indexOf(gebiet(r.geb)),g=x=>x&&{h:'#/orte/gebiet/'+x.id,t:x.n};return [g(Z[i-1]),g(Z[i+1])];}
  if(r.reise&&welt()&&reise(r.reise)){const S=reise(r.reise).s,g=i=>i>=0&&i<=S.length?{h:`#/orte/reise/${r.reise}${i?'/'+i:''}`,t:i?welt().o.orte[S[i-1][0]][0]:'Übersicht'}:null,n=r.st||0;return [g(n-1),g(n+1)];}if(r.z){if(r.z!=='menschen'||!r.id||r.alle||!welt())return [null,null];const p=mensch(r.id),e=p.v[0]?p.v[0][0]:p.m,L=e?kinderVon(e):[],i=L.indexOf(r.id),g=x=>x&&{h:'#/menschen/'+x,t:mensch(x).n};return [g(L[i-1]),g(L[i+1])];}
  if(r.lv===6){const L=secsOf(r.b).flatMap(versesOf),i=L.findIndex(k=>k.c===r.c&&k.v===r.v),f=k=>k&&{h:url.v(r.b,k.c,k.v),t:`${k.c},${k.v}`,s:text(r.b,k.c,k.v)||'fehlt in der Grundausgabe'},[a,z]=nachbarBuch(r.b),
    g=(b,k)=>({h:url.v(b,k[0],k[1]),t:`${BOOK[b].de} ${k[0]},${k[1]}`,s:text(b,...k)||(b===a?'Voriges Buch':'Nächstes Buch'),b});return [f(L[i-1])||(a?g(a,[BOOK[a].n,BOOK[a].verses_per_chapter[BOOK[a].n-1]]):null),f(L[i+1])||(z?g(z,[1,1]):null)];}
  if(r.lv===4){const f=c=>c>=1&&c<=BOOK[r.b].n&&hasText(r.b,c)?{h:url.les(r.b,c),t:'Kapitel '+c}:null,[a,z]=nachbarBuch(r.b),g=(b,c)=>b?{h:url.les(b,c),t:BOOK[b].de+' '+c,b}:null;return [f(r.c-1)||g(a,a&&BOOK[a].n),f(r.c+1)||g(z,1)];}
  const f=(L,k,h,t)=>{const i=L.indexOf(k),g=x=>x&&{h:h(x),t:t(x)};return [g(L[i-1]),g(L[i+1])];};
  if(r.lv===3)return f(NAV.books.map(b=>b.code),r.b,b=>'#/'+b,b=>BOOK[b].de);if(r.lv===2)return f(NAV.groups.map(g=>g.id),r.g,g=>'#/g/'+g,g=>GROUP[g].de);
  return r.lv===1?f(NAV.testaments.map(t=>t.id),r.t,t=>'#/t/'+t,t=>TEST[t].de):[null,null];
}
const EDN={'ED-SBLGNT':'SBLGNT 2010','ED-WH':'Westcott-Hort 1881','ED-TREG':'Tregelles 1857–1879','ED-NA28':'Nestle-Aland 28','ED-RP':'Robinson-Pierpont 2005 (byzantinischer Text)'};
const RANG={erheblich:0,bedeutsam:1,mittel:2,gering:3};
function lesartHtml(a){   // zwei Fassungen untereinander: was dasteht und was andere Ausgaben haben; das Abweichende ist hervorgehoben
  let i=0,j=0;const f=a.from,t=a.to;while(i<f.length&&i<t.length&&f[i]===t[i])i++;while(j<f.length-i&&j<t.length-i&&f[f.length-1-j]===t[t.length-1-j])j++;
  while(i>0&&letter(f[i-1])&&(letter(f[i])||letter(t[i])))i--;while(j>0&&letter(f[f.length-j])&&(letter(f[f.length-j-1])||letter(t[t.length-j-1])))j--;   // nie mitten im Wort trennen
  const hl=x=>{const m=x.slice(i,x.length-j);return `${esc(x.slice(0,i))}${m.trim()?`<ins>${esc(m)}</ins>`:esc(m)}${esc(x.slice(x.length-j))}`||'<small>ohne diese Worte</small>';};
  const z=(n,of)=>of?`<div class="zahl"><span class="pk" aria-hidden="true">${Array.from({length:of},(_,x)=>`<i${x<n?' class="on"':''}></i>`).join('')}</span>${n} von ${of}</div>`:'<div class="zahl">Hand&shy;schriften</div>';
  const U=UR(cur.b,cur.c),x=(U.alts||{})[a.variant]||{},V=(U.variants||{})[a.variant]||{},As=Object.fromEntries((V.assessment||[]).map(q=>[q.reading,q.editions||[]]));
  const wer=(V.readings||[]).map(q=>{const w=((x.words||{})[q.id]||[]).map(w=>w.text).join(' '),e=(As[q.id]||q.editions||[]).map(e=>EDN[e]||e).concat(q.witnesses||[]);return e.length?`<p><b>${esc(w||q.text)}</b><br>${esc(e.join(' · '))}</p>`:'';}).join('');
  return `<div class="les"><div class="fass">${z(a.base_support,a.of)}<div class="w">${hl(f)}<small>so in dieser Übersetzung</small></div></div><div class="fass">${z(a.support,a.of)}<div class="w">${hl(t)}</div></div>${a.note?`<p class="an">${rich(a.note)}</p>`:''}`+
    det('Wer liest wie?',wer+(a.of?`<p class="leise">Verglichen sind ${a.of} gedruckte Ausgaben des griechischen Texts. Das ist keine Zählung von Handschriften.</p>`:''))+det('Woher kommt der Unterschied?',(x.origin||[]).map(o=>`<p>${rich(o)}</p>`).join(''))+'</div>';
}
const EDX={Treg:'Tregelles',TR:'Textus Receptus',Byz:'Byzantinischer Text',NA28:'Nestle-Aland 28',NA27:'Nestle-Aland 27',WH:'Westcott-Hort',Tyn:'Tyndale House',SBL:'SBLGNT'};
function fehltHtml(ref){   // der ganze Vers fehlt in der Grundausgabe (SBLGNT, im Alten Testament WLC): sagen, was ihn hat; der griechische Wortlaut steht oft beim Vers davor oder hier
  if(BOOK[cur.b].i<39)return `<p class="satz" style="margin-top:14px;font-size:18px">Dieser Vers steht nicht im hebräischen Text, aus dem hier übersetzt wird (Westminster Leningrad Codex).</p><p class="leise zuh"><a href="${url.v(cur.b,cur.c,cur.v-1)}">Was dazu bekannt ist, steht bei Vers ${cur.v-1}</a></p>`;
  const z=zeugenVon(ref),alt=z?z.nein.filter(x=>/^Codex (Sinaiticus|Vaticanus)$/.test(x[1])).length:0,U=UR(cur.b,cur.c),x=(U.ed_extra||{})[ref]||[],t=(U.e||{})[ref];
  return `<p class="satz" style="margin-top:14px;font-size:18px">Dieser Vers steht nicht in der griechischen Ausgabe, aus der hier übersetzt wird (SBLGNT)${alt>1?', und er fehlt in den ältesten erhaltenen Handschriften':alt?'. Die ältesten erhaltenen Handschriften sind sich nicht einig':''}.</p>${t?`<div class="zusatz"><p class="vers">${esc(t)}</p><p class="leise">So lautet er in: ${esc([...new Set(x.flatMap(e=>e.eds))].map(n=>EDX[n]||n).join(', '))}. Eigene Übersetzung, noch nicht geprüft.</p></div>`:''}<p class="leise zuh">${fehltIn(ref)} <button class="txl" data-tab="urtext">Alle Handschriften</button></p>`;}
const letter=c=>!!c&&/\p{L}/u.test(c);
function placeGroups(t,G){const used=[],out=[],last={},free=(a,b)=>!used.some(([x,y])=>a<y&&x<b);
  const find=(p,from)=>{for(let i=t.indexOf(p,from);i>=0;i=t.indexOf(p,i+1)){const j=i+p.length;if(!(letter(t[i-1])&&letter(p[0]))&&!(letter(t[j])&&letter(p[p.length-1]))&&free(i,j))return i;}return -1;};
  for(const gi of G.map((g,i)=>i).filter(i=>G[i].t).sort((a,b)=>G[b].t.length-G[a].t.length||a-b)){const parts=G[gi].t.split(/\s*…\s*/).filter(Boolean);
    const go=from=>{const sp=[];for(const p of parts){const i=find(p,from);if(i<0)return null;sp.push([i,i+p.length]);from=i+p.length;}return sp;},sp=go(last[G[gi].t]||0)||go(0);
    if(!sp)continue;last[G[gi].t]=sp[0][0]+1;for(const [a,b] of sp){used.push([a,b]);out.push({a,b,g:gi});}}return out.sort((x,y)=>x.a-y.a);}
const GRK={'α':'a','β':'b','γ':'g','δ':'d','ε':'e','ζ':'z','η':'ē','θ':'th','ι':'i','κ':'k','λ':'l','μ':'m','ν':'n','ξ':'x','ο':'o','π':'p','ρ':'r','σ':'s','ς':'s','ϲ':'s','τ':'t','υ':'y','φ':'ph','χ':'ch','ψ':'ps','ω':'ō'};
function trWord(w){const L=[];for(const ch of w.normalize('NFD')){if(/[\u0300-\u036f]/.test(ch)){if(L.length)L[L.length-1].m+=ch;}else L.push({b:ch.toLowerCase(),m:'',up:ch!==ch.toLowerCase()});}
  let out='',rough=false,first=true,st=false;
  for(let i=0;i<L.length;i++){const c=L[i],n=L[i+1];if(!(c.b in GRK)){if(/[ʼ’]/.test(c.b))out+='’';continue;}let t,m=c.m;
    if('αεηου'.includes(c.b)&&n&&((n.b==='υ'&&c.b!=='υ')||(c.b==='υ'&&n.b==='ι'))&&!n.m.includes('\u0308')){t=c.b==='ο'?'ou':(c.b==='υ'?'u':GRK[c.b])+(n.b==='υ'?'u':'i');m+=n.m;i++;}
    else if(c.b==='ρ'&&m.includes('\u0314'))t='rh';else if(c.b==='γ'&&n&&'γκξχ'.includes(n.b))t='n';else t=GRK[c.b];
    if(m.includes('\u0314')&&c.b!=='ρ')rough=true;if(!st&&/[\u0301\u0342]/.test(m)){t=t.replace(/([aeiouyēō])(?!.*[aeiouyēō])/,'$1\u0301');st=true;}if(m.includes('\u0345'))t+='i';
    if(first&&rough)t='h'+t;if(first&&(c.up||L[0].up))t=t[0].toUpperCase()+t.slice(1);first=false;rough=false;out+=t;}return out.normalize('NFC');}
// WG: Gruppen von Wörtern mit einem gemeinsamen Ausdruck (t). WU: geschriebene Wörter mit ihren Gruppen (g), im Hebräischen oft mehrere («im» und «Anfang»).
// Ohne eigenes Wort in der Übersetzung: h = [Art, Wiedergabe sonst, weitere …], dort = [andere Sprache, Wortlaut] (docs/LESEFLUSS.md, Regel 72). pick: Nummern der gewählten Gruppen.
let WG=[],WU=[],pick=[];
function wortgruppen(){
  const ref=`${cur.b}.${cur.c}.${cur.v}`,he=BOOK[cur.b].i<39,U=UR(cur.b,cur.c),al=(U.align||{})[ref]||{},N={};WG=[];WU=[];pick=[];
  for(const [n,wort,grund,um,nr] of (U.w||{})[ref]||[]){const [t='',kopf,note,h,dort]=al[n]||[],tr=he?um:trWord(um||wort);let gi=N[kopf||n],u=WU[WU.length-1];
    if(gi==null){gi=N[kopf||n]=WG.length;WG.push({t,ws:[],u:[],noten:[],da:!!al[n],h:h!=null?U.heisst[h]:null,dort});}
    if(he&&u&&u.no===nr)u.o+=wort;else WU.push(u={no:he?nr:null,o:wort,g:[],tr});
    const g=WG[gi],i=WU.length-1;if(!u.g.includes(gi))u.g.push(gi);if(g.u[g.u.length-1]!==i)g.u.push(i);
    g.ws.push({o:wort,l:grund,i});if(note&&!g.noten.includes(note))g.noten.push(note);}
}
// Angabe unter dem Wort. Zeichen ohne eigene Bedeutung haben keine Wiedergabe, sondern eine feste Kennung (app/lesefluss/wortarten.json).
const sonst=g=>g.h[1]||DATEN.arten[g.h[0]][2]||'–';
function unterWort(gi,i){const g=WG[gi],k=g.u.indexOf(i),neu=!k||g.u[k-1]!==i-1;   // neu: hier beginnt der Ausdruck, oder er geht nach fremden Wörtern weiter
  if(g.h)return k?'':`<em${g.h[1]?'':' class="ux-zei"'}><span class="nurohr">ohne eigenes Wort, ${g.h[1]?'sonst meistens':DATEN.arten[g.h[0]][0]} </span>(${esc(sonst(g))})</em>`;
  return !g.t?'':!k?esc(g.t):`<span class="${neu?'ux-wd':'ux-wd ux-um'}"><span class="nurohr">gehört zu </span>… ${esc(g.t)}</span>`;}
// Mehrere Angaben unter einem hebräischen Wort stehen in der Folge der Übersetzung: «deinen Sohn», nicht «Sohn deinen»
function folge72(u,ort){let p=-1;const k=u.g.map(g=>p=ort[g]??p);return u.g.map((g,i)=>[g,k[i],i]).sort((a,b)=>a[1]-b[1]||a[2]-b[2]).map(x=>x[0]);}
// Linie über den Wörtern eines gemeinsamen Ausdrucks: offen, wo sie weitergeht, mit Ende, wo er anfängt und aufhört. Zuerst, was vom Wort davor kommt, zuletzt, was zum nächsten führt.
const linie72=u=>u.g.map(gi=>{const i=WU.indexOf(u),U=WG[gi].u,k=U.indexOf(i),m=U.length-1,v=k&&U[k-1]===i-1,n=k<m&&U[k+1]===i+1;
  return [v&&!n?0:n&&!v?2:1,`<s${m?` class="ux-li${v?' ux-v':k?'':' ux-a'}${n?' ux-n':k<m?'':' ux-e'}"`:''}></s>`];}).sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join('');
// Am Anfang einer neuen Zeile steht der gemeinsame Ausdruck nochmals da, damit die Linie nicht ins Leere zeigt
function zeilen72(){const B=$$('#ctx .ur>.u');B.forEach(b=>b.classList.remove('ux-za'));B.forEach((b,i)=>{if(i&&b.offsetTop>B[i-1].offsetTop+4)b.classList.add('ux-za');});}
const zeilenRO=new ResizeObserver(zeilen72);
function drawVers(){
  const {b,c,v,s}=cur,ref=`${b}.${c}.${v}`,t=text(b,c,v);selSec=s;
  const al=[...altsOf(b,c,v)].sort((x,y)=>RANG[x.effect]-RANG[y.effect]),big=al.filter(a=>a.effect!=='gering'),small=al.filter(a=>a.effect==='gering'),cmp=(UR(b,c).compare||{})[ref]||[],da=PACK[UN(b,c)];
  // Wörter und eigene Markierungen liegen übereinander: an jeder Grenze ein neues Stück
  const G=placeGroups(t,WG),M=(MV[ref]||[]).filter(([k])=>k.f!==''||k.n).map(([k,p])=>{const [a,z]=place(p,t);return {k,a,b:z};}),cuts=[...new Set([0,t.length,...G.flatMap(g=>[g.a,g.b]),...M.flatMap(m=>[m.a,m.b]),ZU[ref]||0])].sort((x,y)=>x-y);let h='',S=[];
  for(let i=0;i<cuts.length-1;i++){if(ZU[ref]&&cuts[i]===ZU[ref]){h+=markJoin(S)+'<span class="zus">';S=[];}const [x,y]=[cuts[i],cuts[i+1]],g=G.find(g=>g.a<=x&&g.b>=y),ma=M.filter(m=>m.a<=x&&m.b>=y),m=ma.filter(m=>m.k.f!=='').pop()||ma[0];let q=esc(t.slice(x,y));if(g)q=`<span class="dw${pick.includes(g.g)?' on':''}" data-g="${g.g}">${q}</span>`;S.push([m?'h'+(m.k.f===''?8:m.k.f):null,q]);}
  h+=markJoin(S);
  if(ZU[ref])h+='</span>';
  h+=(MV[ref]||[]).filter(([k])=>k.n).map(([k])=>`<button class="nz h${k.f===''?8:k.f}" data-notiz="${k.id}" aria-label="Notiz öffnen">${IC.notiz}</button>`).join('');
  $('#main').innerHTML=`<div class="tief"><p class="eb"><a href="${url.les(b,s.c0,s.v0)}">${esc(plain(s.title))}</a></p><h1>${esc(BOOK[b].de)} ${c},${v}</h1>${t?`<p class="vers v" data-r="${ref}"><span class="t">${h}</span></p>${ref in ZU?BOOK[b].i<39?`<p class="leise zuh">Dieser Vers fehlt in fast allen hebräischen Handschriften der masoretischen Überlieferung. <button class="txl" data-tab="verstehen">Warum er hier steht</button></p>`:`<p class="leise zuh">${ZU[ref]?'Der abgesetzte Teil':'Dieser Vers'} fehlt in den ältesten erhaltenen Handschriften. ${ZU[ref]?'':fehltIn(ref)} <button class="txl" data-tab="urtext">Alle Handschriften</button></p>`:''}${(UR(b,c).auf||[]).includes(ref)?`<p class="leise zuh">Dieser Vers steht nicht in der griechischen Ausgabe, aus der hier übersetzt wird (SBLGNT), aber in den ältesten erhaltenen Handschriften. ${fehltIn(ref)} <button class="txl" data-tab="urtext">Alle Handschriften</button></p>`:''}<p class="akt" style="margin-top:14px"><button class="kn2" data-do="versmarke">${IC.notiz}Markieren</button></p>${eigenHtml(b)}<p class="leise zit">Zitieren als <span>${esc(zitat(b,c,v))}</span> <button class="txl" data-do="zitat">Vers kopieren</button></p>`:da?fehltHtml(ref):''}`+(da?'':FEHL[UN(b,c)]?fehlHtml('Urtext und Lesarten','teilf'):ladeBuch('Urtext und Lesarten'))+
    (al.length?`<section class="block" id="lesarten"><h2>${big.length?'Hier gehen die Ausgaben auseinander':'Verschiedene Lesarten'}</h2>${big.map(lesartHtml).join('')}${small.length?`<details><summary>${small.length===1?'Ein kleiner Unterschied':small.length+' kleine Unterschiede'}</summary>${small.map(lesartHtml).join('')}</details>`:''}</section>`:'')+
    (cmp.length?`<section class="block"><h2>Zum Vergleich</h2><div class="ub">${cmp.map(x=>`<p>${esc(x.text)}<small>${esc(x.title)}</small></p>`).join('')}</div></section>`:'')+footNav(...neighbours(cur))+'</div>';
}
// Woher der Text kommt: Grundausgabe, Handschriften und Ausgaben, die den Vers haben oder nicht. Handschriften: Paket u/ (CNTR), Qumran: n/.
const EDS={'ED-SR':'Statistical Restoration 2022','ED-WH':'Westcott-Hort 1881','ED-RP':'Robinson-Pierpont 2005 (byzantinisch)','ED-ST':'Textus Receptus 1550','ED-KJTR':'Textus Receptus der King-James-Bibel'};
function zeugenVon(ref){const q=UR(cur.b,cur.c).q,s=q&&q.v[ref];if(!s)return null;const f=(x,e)=>q.z.filter((z,i)=>s[i]===x&&z[4]===e);return {ja:f('1',0),nein:f('0',0),edja:f('1',1),ednein:f('0',1),weg:f('-',0)};}
const zeugKurz=z=>`${z[1]}${z[2]?` (${z[2].split(/[;,]/)[0].replace('Jahrhundert','Jh.')})`:''}`;
const reihe=L=>L.length<2?L.join(''):L.slice(0,-1).join(', ')+' und '+L[L.length-1];
function fehltIn(ref){const z=zeugenVon(ref);if(!z||!z.nein.length)return '';return `<b>Fehlt in:</b> ${esc(reihe(z.nein.map(zeugKurz)))}.${z.ja.length?` <b>Steht in:</b> ${esc(reihe(z.ja.map(zeugKurz)))}${z.edja.length?' sowie in vielen späteren':''}.`:z.edja.length?' <b>Steht in</b> späteren Handschriften.':''}`;}
function herkunftHtml(ref){const he=BOOK[cur.b].i<39,z=zeugenVon(ref),li=(L,c)=>L.map(x=>`<li class="${c}"><b>${x[0]?`<i>${esc(x[0])}</i> `:''}${esc(x[4]?EDS[x[1]]||x[1]:x[1])}</b><small>${esc(x[4]?x[2]:[x[2],x[3]].filter(Boolean).join(' · '))}</small>${x[5]?`<a href="${esc(x[5])}" target="_blank" rel="noopener">Im Bild ansehen</a>`:''}</li>`).join('');
  if(he){const N=UR(cur.b,cur.c).nc||{},D=(N.dss||{})[ref]||[];return `<section class="her"><h3>Woher dieser Text kommt</h3><p>Grundtext: <b>Westminster Leningrad Codex</b>. Er gibt den Codex Leningradensis von 1008/1009 wieder, die älteste vollständig erhaltene Handschrift der hebräischen Bibel.</p>${D.length?`<p>Über tausend Jahre älter, aber nur in Stücken erhalten:</p><ul class="zg">${D.map(x=>`<li class="ja"><b>${esc(x.name)}</b><small>${esc(x.place)}</small></li>`).join('')}</ul><p class="leise">Rollen vom Toten Meer: ${esc(N.attribution)}, ${esc(N.license.split(' (')[0])}. Nicht am Bild geprüft.</p>`:`<p class="leise">${N.fehlt?'Was in den Rollen vom Toten Meer steht, lässt sich gerade nicht laden.':'Aus den Rollen vom Toten Meer ist hier zu diesem Vers nichts erfasst.'}</p>`}${wegHtml('UEBERSETZUNG','So übersetzen wir')}</section>`;}
  const fehlt=!text(cur.b,cur.c,cur.v),auf=(UR(cur.b,cur.c).auf||[]).includes(ref);
  return `<section class="her"><h3>Woher dieser Text kommt</h3><p>Grundtext: <b>SBL Greek New Testament</b> (2010), eine Ausgabe, die aus vielen Handschriften erarbeitet ist.${fehlt?' Sie lässt diesen Vers weg.':auf?' Sie hat diesen Vers nicht. Seine griechischen Wörter folgen der Ausgabe von Westcott und Hort (1881).':''}</p>`+
    (z?`${z.nein.length?`<h4>Hier fehlt der Vers</h4><ul class="zg">${li(z.nein,'nein')}</ul>`:''}${z.ja.length?`<h4>${z.nein.length?'Hier steht er':'Handschriften mit diesem Vers'}</h4><ul class="zg">${li(z.ja,'ja')}</ul>`:'<p>Unter den frühen Handschriften, die hier verglichen sind, hat ihn keine erhalten.</p>'}`+
      det('Gedruckte Ausgaben',`${z.edja.length?`<h4>Mit dem Vers</h4><ul class="zg">${li(z.edja,'ja')}</ul>`:''}${z.ednein.length?`<h4>Ohne den Vers</h4><ul class="zg">${li(z.ednein,'nein')}</ul>`:''}`)+
      `<p class="leise">Verglichen sind Papyri, grosse Codices und kleinere Einzeltexte bis etwa zum 9. Jahrhundert. Tausende spätere Handschriften zählt die Liste nicht. «Steht hier» heisst, dass mindestens ein Teil des Verses erhalten ist. Abschriften: <a href="https://greekcntr.org/" target="_blank" rel="noopener">CNTR</a>, CC BY-SA 4.0, von uns nicht am Bild geprüft.</p>`:'')+wegHtml('LESARTEN','So gehen wir mit Lesarten um')+'</section>';}
function urtextHtml(){const he=BOOK[cur.b].i<39,lg=he?'he':'el';const ref=`${cur.b}.${cur.c}.${cur.v}`;if(!WU.length){const x=(UR(cur.b,cur.c).ed_extra||{})[ref]||[];return x.map(e=>`<div class="les" style="margin-top:10px"><div class="w" lang="el">${esc(e.grc.replace('¶',''))}</div><p class="an">So in: ${esc(e.eds.map(n=>EDX[n]||n).join(', '))}</p></div>`).join('')+herkunftHtml(ref);}
  const fehlt=WG.some(g=>g.h),linie=WG.some(g=>g.u.length>1),hell=s=>s.replace(/[⸀-⸅⟦⟧]/g,''),ort={};for(const x of placeGroups(text(cur.b,cur.c,cur.v),WG))ort[x.g]??=x.a;
  return `<div class="kopfz" style="align-items:center;margin-top:4px"><p class="leise" style="flex:1">${he?'Hebräisch':'Griechisch'}, Wort für Wort. Tippe ein Wort an.${WG.some(g=>g.da)?'':' Für diesen Vers ist nicht erfasst, welches Wort zu welchem gehört.'}</p>${canSay?`<button class="ib" data-do="urton" aria-label="Urtext anhören">${IC.ton}</button>`:''}</div>`+
    `<div class="ur" dir="${he?'rtl':'ltr'}">${WU.map(u=>`<button class="u${u.g.some(g=>pick.includes(g))?' on':''}" data-g="${u.g.join(' ')}"><b lang="${lg}">${esc(hell(u.o))}</b><i dir="ltr">${esc(u.tr)||'&nbsp;'}</i><u>${linie?linie72(u):''}</u><span dir="ltr">${folge72(u,ort).map(g=>unterWort(g,WU.indexOf(u))).filter(Boolean).join(' ')||'&nbsp;'}</span></button>`).join('')}</div>`+
    (fehlt||linie?`<p class="leise ux-h">${[fehlt&&'(In Klammern) steht, was in der Übersetzung kein eigenes Wort hat.',linie&&'Eine Linie verbindet Wörter, die zusammen übersetzt sind.'].filter(Boolean).join(' ')}</p>`:'')+
    (pick.length?`<div class="wort" aria-live="polite">${pick.map(i=>wortHtml(WG[i],lg,hell)).join('')}</div>`:'')+herkunftHtml(ref);}
function wortHtml(g,lg,hell){const o=g.ws.map((w,i)=>(i&&w.i!==g.ws[i-1].i?' ':'')+w.o).join(''),[art,...wie]=g.h||[],A=art&&DATEN.arten[art],zit=L=>L.map(x=>`«${esc(x)}»`);
  return `<div><b lang="${lg}">${esc(hell(o))}</b><p>${g.t?`Hier übersetzt mit «${esc(g.t)}».`:g.da?'In der Übersetzung ohne eigenes Wort.':'Die Wiedergabe ist für dieses Wort nicht erfasst.'}</p>`+
    (A?`<p><strong>${esc(A[0])}:</strong> ${esc(A[1])}.</p>${wie.length?`<p>So geben wir es sonst meistens wieder: ${zit(wie.slice(0,1))}${wie.length>1?', auch '+zit(wie.slice(1)).join(' und '):''}.</p>`:''}${g.dort?`<p>Auf ${esc(SPRACHEN.find(s=>s.id===g.dort[0]).name)} hier: ${zit([g.dort[1]])}.</p>`:''}`:'')+
    `${g.noten.map(n=>`<p class="leise">${g.h?'Hier: ':''}${rich(n)}</p>`).join('')}<p class="leise">Grundform: <span lang="${lg}">${esc([...new Set(g.ws.map(w=>w.l).filter(Boolean))].join(', '))}</span></p></div>`;}

// Die Startseite sagt, was das hier ist: ein eigenes, freies Werk. BibleProject ist Gast.
const werkHtml=()=>`<section class="gruppe werkb" id="werk"><h2>Ein eigenes, freies Werk</h2><div class="wk"><div><b>Eigene Übersetzung</b><p>Wir übersetzen selbst aus den Ursprachen, in verschiedene Sprachen und Dialekte. Den Anfang machen ${und(SPRACHEN.map(s=>s.name))}, weitere sollen folgen. ${LESBAR.length<66?`Bisher sind ${LESBAR.length} von 66 Büchern als Entwurf da.`:'Alle 66 Bücher sind als Entwurf da.'}</p><a href="#/arbeit">So arbeiten wir</a></div><div><b>Frei für alle</b><p>Was wir selbst schreiben und programmieren, gehört allen (CC0). Du darfst es kopieren, verändern und in eigene Apps, Bücher und Projekte einbauen, auch kommerziell und ohne zu fragen. Für Übernommenes gilt die Lizenz der Quelle.</p><p class="wkl"><a href="${GH}" target="_blank" rel="noopener">Daten und Code auf GitHub ↗</a><a href="#/arbeit/quellen">Quellen und Rechte</a></p></div><div><b>Zu Gast: BibleProject</b><p>Übersichtsbilder und Filme stammen von BibleProject und gehören BibleProject. Alles andere machen wir selbst oder nennen die Quelle.</p><a href="${BP.link_de}" target="_blank" rel="noopener">BibleProject – Deutsch ↗</a></div></div></section>`;
// ------------------------------------------------------------------ Bibel, Testament, Gruppe, Buch: BibleProject als Übersicht
// Bilder und Filme liegen nicht in der App (LIZENZEN.md): Poster vom Server von BibleProject, Filme von YouTube, unverändert, mit Hinweis.
const vthumb=(id,q='mqdefault')=>`https://i.ytimg.com/vi/${encodeURIComponent(id)}/${q}.jpg`;
const filmName=(n,i,N)=>N===1?'Film ansehen':`Film ${i+1}${(m=>m?': '+m[1]:'')(n.match(/•\s*(.+)$/))}`;
// Übersichtsbilder in der nächstliegenden Sprache (sprachen.json, «bilder»). Lässt sich eines nicht laden, folgt das nächste.
const BPS={de:BP.posters_de,en:BP.posters};
const poster=k=>SPR.bilder.map(l=>[l,BPS[l]&&(BPS[l].books[k]||BPS[l][k])]).filter(x=>x[1]);
const bildVon=l=>l==='de'?`Bild und Film von <a href="${BP.link_de}" target="_blank" rel="noopener">BibleProject – Deutsch</a>.`:`Bild (englisch) von <a href="${BP.link_en}" target="_blank" rel="noopener">BibleProject</a>, Film von <a href="${BP.link_de}" target="_blank" rel="noopener">BibleProject – Deutsch</a>.`;
// Die Bilder sind gross (6000 Punkte breit). Damit das Eintauchen nicht stockt, laden sie im Hintergrund und kommen erst nach dem Übergang auf die Seite.
const BILD=new Map();let UEBER=Promise.resolve();
function bildDa(u){if(!BILD.has(u)){const i=new Image();i.referrerPolicy='no-referrer';i.decoding='async';i.alt='Übersichtsbild von BibleProject';const p=new Promise((ja,nein)=>{i.onload=()=>ja(i);i.onerror=nein;});i.src=u;p.catch(()=>BILD.delete(u));BILD.set(u,p);if(BILD.size>3)BILD.delete(BILD.keys().next().value);}return BILD.get(u);}
async function bildLaden(){const f=$('#bp');if(!f||f.dataset.film)return;const W=JSON.parse(f.dataset.wahl),da=()=>f.isConnected&&!f.dataset.film;
  for(const [l,u] of W){const p=bildDa(u);p.catch(()=>{});await UEBER;try{const i=await p;await UEBER;if(!da())return;f.dataset.poster=u;const g=$('[data-do=gross]',f);if(g)g.hidden=l==='film';$('.wer',f).innerHTML=bildVon(l);if(l!=='film')i.dataset.do='gross';else delete i.dataset.do;i.classList.remove('neu');void i.offsetWidth;i.classList.add('neu');$('.bild',f).replaceChildren(i);return;}catch(e){if(!da())return;}}
  $('.bild',f).innerHTML='<span class="lade"></span>';$('.lade',f).textContent='Das Bild lässt sich gerade nicht laden. Den Film kannst du trotzdem starten.';}
function bpHtml(vids,poster){
  if(!poster.length&&!(vids||[]).length)return '';const wahl=[...poster,...((vids||[]).length?[['film',vthumb(vids[0][0],'maxresdefault')]]:[])];
  return `<figure class="bp" id="bp" data-poster="" data-wahl="${esc(JSON.stringify(wahl))}"><div class="bild">${ladeBuch('Übersicht')}</div><figcaption class="fuss">${(vids||[]).map(([id,n],i)=>`<button class="kn1" data-film="${esc(id)}" data-name="${esc(n)}">${IC.spiel}${esc(filmName(n,i,vids.length))}</button>`).join('')}`+
    `${poster.length?`<button class="kn2" data-do="gross">${IC.gross}Vergrössern</button>`:''}<p><span class="wer">${bildVon(poster.length?poster[0][0]:'de')}</span> Urheber und Eigentümer ist BibleProject.</p></figcaption></figure>`;
}
function film(b){const f=$('#bp'),B=$('.bild',f);
  if(b.dataset.film==='zu'){drawSeite();bildLaden();return;}
  raStop();f.dataset.film='1';B.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(b.dataset.film)}?autoplay=1&rel=0&cc_lang_pref=de" title="${esc(b.dataset.name)}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>`;B.classList.add('spielt');
  const z=$('[data-do=gross]',$('.fuss',f));if(z)z.outerHTML=`<button class="kn2" data-film="zu">${IC.bild}Zurück zum Bild</button>`;f.scrollIntoView({block:'nearest'});}
const satzVon=id=>esc(satz((SUMS[id]||{}).text||''));
const kachel=b=>{const v=(VIDEOS.books[b]||[])[0];return `<a class="kachel" href="#/${b}"><span class="b">${v?`<img src="${vthumb(v[0])}" alt="" loading="lazy" referrerpolicy="no-referrer">`:''}</span><b>${esc(BOOK[b].de)}</b><small>${hasText(b)?'Lesen und eintauchen':BOOK[b].n+' Kapitel'}</small></a>`;};
const weiterKnopf=(b)=>{const p=pos&&(!b||pos.b===b)?pos:null;return p?`<a class="kn1" href="${url.les(p.b,p.c,p.v)}">Weiterlesen: ${b?'':esc(BOOK[p.b].de)+' '}${p.c},${p.v}</a>`:b&&hasText(b)?`<a class="kn1" href="${url.les(b,1)}">Lesen</a>`:'';};
function buchHtml(b){const B=PACK['w/buecher'],L=B&&B[b];if(!B)load('w/buecher').then(()=>{const e=$('#buchhg');if(e&&cur.lv===3&&cur.b===b)e.outerHTML=buchHtml(b);}).catch(()=>{});
  return `<div id="buchhg">${L?`<section class="gruppe hg"><h2>Damals</h2>${L.map((x,i)=>hgHtml(x,!i)).join('')}</section>`:''}</div>`;}
// Alte Adresse: Markierungen und Notizen hängen im Browser an der Adresse; darum ein Hinweis mit Datei statt einer Umleitung
const FRUEHER={'atmo-bible.pages.dev':'Atmo Bible heisst jetzt Level Bible.','levelbible.pages.dev':'Level Bible hat eine eigene Adresse.'};
const umzug=(h=location.hostname)=>!FRUEHER[h]?'':`<div class="umzug"><p><b>${FRUEHER[h]}</b> Du findest die App jetzt auf levelbible.app. Deine Markierungen und Notizen kommen nicht von selbst mit: Speichere sie hier als Datei und lies sie dort unter «Notizen», «Sichern» wieder ein.</p><p class="akt"><a class="kn2" href="https://levelbible.app/${location.hash}">Zur neuen Adresse</a><button class="kn2" data-do="sichern">Datei speichern</button></p></div>`;
function drawSeite(){const r=cur;let h;if(r.z){drawZugang(r);return;}
  if(r.lv===0)h=`<div class="kopfz"><div><h1>Die Bibel</h1><p class="satz werk">Neu aus dem Urtext übersetzt, frei für alle. <a href="#/ueber">Wer steht dahinter?</a></p></div><div class="akt">${(weiterKnopf()||`<a class="kn1" href="${url.les(ANFANG(),1)}">Mit ${esc(BOOK[ANFANG()].de)} beginnen</a>`).replace('kn1','kn2')}</div></div>${wegeStart()}<div class="kacheln gross">${NAV.testaments.map(t=>`<a class="kachel" href="#/t/${t.id}"><span class="b"><img src="${vthumb(VIDEOS.testaments[t.id][0][0],'maxresdefault')}" alt="" referrerpolicy="no-referrer"></span><b>${esc(t.de)}</b><small>${NAV.groups.filter(g=>g.testament===t.id).reduce((n,g)=>n+g.books.length,0)} Bücher</small></a>`).join('')}</div>${zugangHtml()}${werkHtml()}`+
    `<section class="gruppe"><h2>Schon zum Lesen da</h2><div class="kacheln">${LESBAR.map(kachel).join('')}</div></section><p class="leise" style="margin-top:36px">Bilder aus den Filmen von <a href="${BP.link_de}" target="_blank" rel="noopener">BibleProject – Deutsch</a>. Urheber und Eigentümer ist BibleProject.</p>`;
  if(r.lv===1)h=`<h1>${esc(TEST[r.t].de)}</h1>${bpHtml(VIDEOS.testaments[r.t],poster(r.t))}<p class="satz">${satzVon('SUM-'+r.t)}</p>${NAV.groups.filter(g=>g.testament===r.t).map(g=>`<section class="gruppe"><h2><a href="#/g/${g.id}">${esc(g.de)} ›</a></h2><div class="kacheln">${g.books.map(kachel).join('')}</div></section>`).join('')}`;
  if(r.lv===2)h=`<h1>${esc(GROUP[r.g].de)}</h1><p class="satz">${rich((SUMS['SUM-'+r.g]||{}).text||'')}</p><div class="kacheln gross">${GROUP[r.g].books.map(kachel).join('')}</div><p class="leise" style="margin-top:36px">Bilder aus den Filmen von <a href="${BP.link_de}" target="_blank" rel="noopener">BibleProject – Deutsch</a>. Urheber und Eigentümer ist BibleProject.</p>`;
  if(r.lv===3){const B=BOOK[r.b],T=hasText(r.b);h=`<div class="kopfz eng"><h1>${esc(B.de)}</h1><div class="akt">${weiterKnopf(r.b)}</div></div>${bpHtml(VIDEOS.books[r.b],poster(r.b))}<p class="satz">${satzVon('SUM-BOOK-'+r.b)}</p>`+
    `<section class="gruppe"><h2>Kapitel</h2>${T?`<p class="akt" style="margin-top:12px"><a class="kn2" href="#/wege/pfad/${r.b}">${IC.wege}Als Pfad gehen</a></p><div class="kaps">${B.verses_per_chapter.map((_,i)=>`<a href="${url.les(r.b,i+1)}"${pos&&pos.b===r.b&&pos.c===i+1?' class="hier"':''}><i>${i+1}</i><b>${esc(chInhalt(r.b,i+1))}</b></a>`).join('')}</div>`:'<p class="satz">Der Bibeltext zu diesem Buch ist noch nicht eingebunden.</p>'}</section>${buchHtml(r.b)}`;}
  $('#main').innerHTML=`<div class="seite">${umzug()}${h}</div>`;
}
// Bild gross: mit zwei Fingern, Rad, Doppeltipp oder Knöpfen vergrössern, mit einem Finger schieben
const Z={k:1,x:0,y:0,p:new Map()};
function zoomTo(k,cx=innerWidth/2,cy=innerHeight/2){k=Math.min(8,Math.max(1,k));Z.x=cx-(cx-Z.x)*k/Z.k;Z.y=cy-(cy-Z.y)*k/Z.k;Z.k=k;zoomSet();}
function zoomSet(){Z.x=Math.min(0,Math.max(innerWidth*(1-Z.k),Z.x));Z.y=Math.min(0,Math.max(innerHeight*(1-Z.k),Z.y));const i=$('#gross img');if(i)i.style.transform=`translate(${Z.x}px,${Z.y}px) scale(${Z.k})`;}
function openGross(){const g=$('#gross'),src=$('#bp').dataset.poster;if(!src)return;g.innerHTML=`<img src="${esc(src)}" alt="Übersichtsbild von BibleProject" referrerpolicy="no-referrer" draggable="false"><div class="gz"><button data-z="-" aria-label="Kleiner">${I('<path d="M6 12h12"/>')}</button><button data-z="+" aria-label="Grösser">${I('<path d="M6 12h12M12 6v12"/>')}</button><button data-z="x" aria-label="Schliessen">${IC.zu}</button></div>`;Z.p.clear();g.showModal();
  Object.assign(Z,{k:1,x:0,y:0});if(innerHeight>innerWidth){zoomTo(1.9);}zoomSet();}
{const g=$('#gross');let tap=0;
  g.addEventListener('click',e=>{const b=e.target.closest('[data-z]');if(b)b.dataset.z==='x'?g.close():zoomTo(Z.k*(b.dataset.z==='+'?1.6:1/1.6));});
  g.addEventListener('wheel',e=>{e.preventDefault();e.ctrlKey||!e.deltaX&&Math.abs(e.deltaY)>40?zoomTo(Z.k*Math.exp(-e.deltaY*.004),e.clientX,e.clientY):(Z.x-=e.deltaX,Z.y-=e.deltaY,zoomSet());},{passive:false});
  g.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;g.setPointerCapture(e.pointerId);Z.p.set(e.pointerId,[e.clientX,e.clientY]);if(Z.p.size===1){if(e.timeStamp-tap<300)zoomTo(Z.k>1.2?1:3,e.clientX,e.clientY);tap=e.timeStamp;}});
  g.addEventListener('pointermove',e=>{const o=Z.p.get(e.pointerId);if(!o)return;const P=[...Z.p.values()],d=()=>{const [a,b]=[...Z.p.values()];return Math.hypot(a[0]-b[0],a[1]-b[1]);};
    if(P.length===2){const d0=d();Z.p.set(e.pointerId,[e.clientX,e.clientY]);const [a,b]=[...Z.p.values()];zoomTo(Z.k*d()/Math.max(1,d0),(a[0]+b[0])/2,(a[1]+b[1])/2);}else{Z.x+=e.clientX-o[0];Z.y+=e.clientY-o[1];Z.p.set(e.pointerId,[e.clientX,e.clientY]);zoomSet();if(Math.hypot(e.movementX,e.movementY)>4)tap=0;}});
  for(const n of ['pointerup','pointercancel'])g.addEventListener(n,e=>Z.p.delete(e.pointerId));}

// ------------------------------------------------------------------ Leisten: oben der Ort (immer sichtbar), unten schmal die Werkzeuge
const up=r=>r.alle==='name'?'#/menschen/alle':r.zt?'#/menschen/zeiten':r.z==='weg'?'#/wege':r.bau?'#/plaene':r.spr?(r.st?'#/orte/sprachen/'+r.spr:'#/orte'):r.geb?(r.st?'#/orte/gebiet/'+r.geb:'#/orte'):r.reise?(r.st?'#/orte/reise/'+r.reise:'#/orte'):r.z?(r.id!==undefined&&r.z!=='zeit'?'#/'+r.z:'#/'):r.lv===6?url.les(r.b,r.c,r.v):r.lv===4?'#/'+r.b:r.lv===3?'#/g/'+groupOf(r.b).id:r.lv===2?'#/t/'+GROUP[r.g].testament:r.lv===1?'#/':'';
const ZN={menschen:'Menschen',orte:'Orte',plaene:'Pläne',zeit:'Zeit',wege:'Wege',weg:'Wege',arbeit:'So arbeiten wir',ueber:'Wer steht dahinter?'};
const PAKET={arbeit:'w/arbeit'};
function ort(r){return r.zt&&zeiten()?zeiten().name(r.zt):r.z==='weg'?wegName(r):r.z==='wege'&&r.id==='pfad'&&pfad(r.pf)?pfad(r.pf).n:r.z==='wege'&&r.id==='start'?'Dein Einstieg':r.z==='arbeit'&&r.id?r.id==='quellen'?'Quellen und Rechte':((PACK['w/arbeit']||{p:{}}).p[r.id]||{n:ZN.arbeit}).n:r.z?(r.z==='menschen'&&r.id&&welt()?mensch(r.id).n:r.reise&&welt()?reise(r.reise).n:r.bau&&welt()?bau(r.bau).n:r.spr&&welt()?'Sprachen':r.geb&&welt()?gebiet(r.geb).n:r.z==='orte'&&r.id!==undefined&&welt()?welt().o.orte[r.id][0]:ZN[r.z]):r.lv===0?'Die Bibel':r.lv===1?TEST[r.t].de:r.lv===2?GROUP[r.g].de:r.lv===3?BOOK[r.b].de:`${BOOK[r.b].de} ${r.lv===4?r.c:r.c+','+r.v}`;}
// Ziel jeder Ebene: hinauf das, was über dir liegt; hinunter dorthin, wo du zuletzt gelesen hast, sonst an den Anfang
const EN=['Bibel','Testament','Buchgruppe','Buch','Kapitel','','Vers'];   // 5 war der Abschnitt; er gehört jetzt zum Lesen (Aufbau im Kontext)
function stufen(r){
  const in_=b=>r.lv>2?b===r.b:r.lv===2?GROUP[r.g].books.includes(b):r.lv===1?groupOf(b).testament===r.t:true,erste=L=>L.find(b=>hasText(b))||L[0];
  let q=r.lv>3?{b:r.b,c:r.c,v:r.v||1}:pos&&BOOK[pos.b]&&in_(pos.b)?{...pos,v:pos.v||1}:null;
  if(!q){const b=r.lv===3?r.b:r.lv===0?ANFANG():erste(NAV.books.map(x=>x.code).filter(in_)),s=hasText(b)?secsOf(b)[0]:null;q={b,c:s?s.c0:1,v:s?s.v0:1};}
  const g=groupOf(q.b),T=hasText(q.b,q.c),s=T?r.s||secAt(q.b,q.c,q.v):null,n=BOOK[q.b].de;
  return [['#/','Die Bibel'],['#/t/'+g.testament,TEST[g.testament].de],['#/g/'+g.id,g.de],['#/'+q.b,n],T?[url.les(q.b,q.c,q.v),n+' '+q.c]:['','Noch ohne Bibeltext'],null,s?[url.v(q.b,q.c,q.v),`${n} ${q.c},${q.v}`]:['','Noch ohne Bibeltext']];}
function stufenNeu(){const e=$('.ebenen');if(e)stufen(cur).forEach((x,i)=>{if(!x)return;const [h,t]=x,a=$(`[data-lv="${i}"]`,e);if(a.href&&h){a.setAttribute('href',h);a.dataset.n=t;a.setAttribute('aria-label',EN[i]+': '+t);}});}   // beim Lesen wandert das Ziel mit
// Tiefe auf einen Blick: sechs Stücke von der Bibel bis zum Vers. Voll ist, was über dir liegt; das eigene Stück zeigt, wie weit du darin bist.
function ebenen(r){const f=(i,n)=>(i+1)/Math.max(1,n);let p=1;
  if(r.lv===1)p=f(NAV.testaments.findIndex(t=>t.id===r.t),2);if(r.lv===2)p=f(NAV.groups.findIndex(g=>g.id===r.g),NAV.groups.length);if(r.lv===3)p=f(BOOK[r.b].i,NAV.books.length);
  if(r.lv===6){const L=versesOf(r.s);p=f(L.findIndex(k=>k.c===r.c&&k.v===r.v),L.length);}
  const N=stufen(r);
  return `<nav class="ebenen" aria-label="Ebenen">${N.map((x,i)=>{if(!x)return '';const [h,t]=x,k=i<r.lv?'voll':i===r.lv?'hier':'',st=k==='hier'?` style="--f:${r.lv===4?'var(--p,0)':p.toFixed(3)}"`:'';
    return h&&(k!=='hier'||r.z)?`<a href="${h}" data-lv="${i}" class="${k}"${st} aria-label="${EN[i]}: ${esc(t)}" data-n="${esc(t)}"><i></i></a>`:`<span data-lv="${i}" class="${k||'aus'}"${st}${k?` role="img" aria-label="Du bist hier: ${esc(t)}"`:' aria-hidden="true"'} data-n="${esc(t)}"><i></i></span>`;}).join('')}</nav>`;}
const CMD=/Mac|iPhone|iPad/.test(navigator.platform)?'⌘':'Ctrl+',tip=(t,k='')=>`data-tip="${esc(t)}"${k?` data-taste="${esc(k)}"`:''}`;
function chrome(){
  const A=document.activeElement,fok=A&&A.matches('[data-do=spiel]')&&(A.closest('#bar')?'#bar':A.closest('#dock')?'#dock':'');
  const r=cur,P=[];if(r.lv>0||r.z)P.push(['#/','Bibel']);if(r.z&&(r.id!==undefined&&r.z!=='zeit'||r.bau||r.reise||r.geb||r.spr))P.push(['#/'+r.z,ZN[r.z]]);const g=r.lv===2?GROUP[r.g]:r.lv>2?groupOf(r.b):null;if(g){P.push(['#/t/'+g.testament,TEST[g.testament].de]);if(r.lv>2)P.push(['#/g/'+g.id,g.de]);}
  if(r.lv>3)P.push(['#/'+r.b,BOOK[r.b].de]);if(r.lv>4)P.push([url.les(r.b,r.c,r.v),'Kapitel '+r.c]);
  const [a,z]=neighbours(r),on=ctxOn(),L=r.lv>3,P2=P.slice(-(innerWidth>1180?6:innerWidth>1000?3:2));
  const nx=(x,i,w,c='')=>`<${x?`a href="${x.h}"`:'button disabled'} class="ib ${c}" aria-label="${w}${x?': '+esc(x.t):''}" ${tip(x?x.t:w,w==='Weiter'?'→':'←')}>${i}${c?'':`<span>${w}</span>`}</${x?'a':'button'}>`;
  $('#bar').innerHTML=`${r.lv||r.z?`<a class="ib" href="${up(r)}" aria-label="Eine Ebene höher" ${tip('Eine Ebene höher','Esc')}>${IC.hoch}</a>`:''}<nav class="path" aria-label="Ort">${P2.map(([h,t])=>`<a href="${h}">${esc(t)}</a>`).join('')}<button class="ort" data-do="nav" aria-haspopup="dialog" ${tip('Stelle wählen',CMD+'K')}><span>${esc(ort(r))}</span></button></nav>`+
    `${nx(a,IC.zurueck,'Zurück','nb')}${nx(z,IC.vor,'Weiter','nb')}${L?`<button class="ib nb" data-do="vor" aria-label="Vorlesen" ${tip(RA.an&&!RA.ruht?'Vorlesen anhalten':'Vorlesen','V')}>${RA.an&&!RA.ruht?IC.pause:IC.spiel}</button><button class="ib nb" data-wg="blatt" aria-haspopup="dialog" ${tip('Wege in diesen Abschnitt','W')}>${IC.wege}Wege</button><button class="ib nb" data-do="kontext" aria-pressed="${on}" ${tip(on?'Kontext ausblenden':'Kontext einblenden','K')}>${IC.ctx}Kontext</button>`:''}${spielbar(r)?'<button class="ib nb" data-do="spiel"></button>':''}<button class="ib nb" data-do="nav" aria-label="Suchen" ${tip('Suchen',CMD+'K')}>${IC.such}</button><button class="ib" data-do="aa" aria-label="Einstellungen${OFF.neu?', neue Fassung für offline':''}"${OFF.neu?' data-neu':''} ${tip('Einstellungen','E')}>${IC.rad}</button>${ebenen(r)}`;
  $('#dock').innerHTML=nx(a,IC.zurueck,'Zurück')+(L?`<button class="ib" data-do="vor">${RA.an&&!RA.ruht?IC.pause:IC.spiel}<span>Vorlesen</span></button>`+`<button class="ib" data-wg="blatt" aria-haspopup="dialog">${IC.wege}<span>Wege</span></button>`+`<button class="ib" data-dtab="kontext" aria-pressed="${on&&blatt!=='klein'&&CTX.tab!=='notizen'}">${IC.ctx}<span>Kontext</span></button>`+`<button class="ib" data-dtab="notizen" aria-pressed="${on&&blatt!=='klein'&&CTX.tab==='notizen'}">${IC.notiz}<span>Notizen</span></button>`:`${spielbar(r)?'<button class="ib" data-do="spiel"></button>':''}<button class="ib" data-do="nav">${IC.such}<span>Suchen</span></button>`)+nx(z,IC.vor,'Weiter');
  spielTakt();if(fok)$(fok+' [data-do=spiel]')?.focus();
}

// ------------------------------------------------------------------ Navigator: Buch, Kapitel, Abschnitt oder Suche
let nb='MRK';
function openNav(){const d=$('#nav');nb=cur.b||(pos&&pos.b)||ANFANG();d.dataset.stufe=cur.lv<3&&!cur.b?'buch':'kapitel';d.innerHTML=`<form><input type="search" placeholder="Stelle, Wort, Mensch oder Ort" aria-label="Stelle, Wort, Mensch oder Ort" autocomplete="off" enterkeyhint="go"><button type="button" class="ib" data-do="navzu" aria-label="Schliessen">${IC.zu}</button></form><div class="zwei" tabindex="-1" autofocus></div>`;drawNav();d.showModal();if(wide.matches)$('input',d).focus();$('.liste a[aria-current]',d)?.scrollIntoView({block:'nearest'});}
function drawNav(){const B=BOOK[nb],c=cur.b===nb&&cur.lv>3?cur.c:pos&&pos.b===nb?pos.c:1,here=cur.b===nb?(cur.lv>4?cur.s:cur.lv===4?selSec:null):null;
  $('#nav .zwei').innerHTML=`<div class="links">${NAV.testaments.map(t=>NAV.groups.filter(g=>g.testament===t.id).map(g=>`<h3>${esc(g.de)}</h3><div class="bl">${g.books.map(b=>`<button data-nb="${b}" class="${hasText(b)?'':'leer'}"${b===nb?' aria-current="true"':''}>${esc(BOOK[b].de)}</button>`).join('')}</div>`).join('')).join('')}</div>`+
    `<div class="rechts"><button class="st-t nm" data-do="buecher" style="margin-left:-12px">${IC.zurueck}Alle Bücher</button><h2>${esc(B.de)}<a class="kn2" href="#/${nb}">Übersicht</a></h2>${B.n>1?`<div class="kg">${B.verses_per_chapter.map((_,i)=>`<a href="${hasText(nb,i+1)?url.les(nb,i+1):'#/'+nb}" class="${hasText(nb,i+1)?'':'leer'}"${hasText(nb)&&i+1===c?' aria-current="true"':''}>${i+1}</a>`).join('')}</div>`:''}`+
    (hasText(nb)?`<h3>${B.n>1?'Abschnitte in Kapitel '+c:'Abschnitte'}</h3><div class="liste">${SECS.filter(s=>s.book===nb&&s.c0<=c&&s.c1>=c).map(s=>`<a href="${url.les(nb,s.c0,s.v0)}"${s===here?' aria-current="true"':''}><small>${secSpan(s)}</small>${esc(plain(s.title))}</a>`).join('')}</div>`:'<p class="kern leise">Noch ohne Bibeltext.</p>')+'</div>';}
const fold=s=>s.toLowerCase().replace(/ä/g,'ae').replace(/ö/g,'oe').replace(/ü/g,'ue').replace(/ß/g,'ss').replace(/[.\s]/g,'');
function parseRef(q){const m=q.trim().match(/^((?:[1-5]\.?\s*)?\p{L}+\.?(?:\s+\p{L}+)?)\s*(\d+)?(?:\s*[,:.]\s*(\d+))?/u);if(!m)return null;const f=fold(m[1]),b=NAV.books.find(b=>[b.de,b.abbr,b.code,...(b.alias||[])].some(x=>x&&fold(x)===f))||(f.length>2&&NAV.books.find(b=>fold(b.de).startsWith(f)));
  return b?{b:b.code,c:+m[2]||0,v:+m[3]||0}:null;}
const nochSuchen=q=>{const i=$('#nav input');if(!$('#nav').open||i.value!==q)return;const a=document.activeElement,h=a.matches('#nav .tr a')&&a.getAttribute('href');suche(q);if(h){const L=$$('#nav .tr a');(L.find(x=>x.getAttribute('href')===h)||L[0]||i).focus();}};
function suche(q){const z=$('#nav .zwei');if(!q.trim()){drawNav();return;}const r=parseRef(q),hit=[],B=r&&BOOK[r.b];
  // Ein Kapitel, das es nicht gibt, öffnet das Buch; bei Büchern mit nur einem Kapitel ist die Zahl der Vers («Jud 5»)
  if(r&&r.c>B.n)[r.c,r.v]=B.n===1&&!r.v&&r.c<=B.verses_per_chapter[0]?[1,r.c]:[0,0];
  if(r)hit.push(`<a href="${refHref(r.b+(r.c?'.'+r.c+(r.v?'.'+r.v:''):''))}"><small>Öffnen</small>${esc(BOOK[r.b].de)}${r.c?' '+r.c:''}${r.v?','+r.v:''}</a>`);
  const w=q.trim().toLowerCase();if(w.length>1&&!welt()&&!FEHL['w/welt'])load('w/welt').then(()=>nochSuchen(q)).catch(()=>{});   // Menschen, Orte und Pläne kommen dazu, sobald sie da sind; wer schon in den Treffern ist, bleibt beim selben
  if(w.length>1&&welt()){const f=fold(q);for(const b of welt().bz){const i=b.s.findIndex(s=>[s.j,...s.n.split(/\s+/)].some(x=>x.length>3&&fold(x).startsWith(f))),da=`${b.n} ${bauTitel(b)}`.split(/\s+/).some(x=>fold(x).startsWith(f));if(da||w.length>3&&i>=0)hit.push(`<a href="#/plaene/${b.id}${da?'':'/'+(i+1)}"><small>Plan</small><span>${esc(da?bauTitel(b):b.s[i].n)}</span></a>`);}for(const [id,p] of Object.entries(welt().p))if(hit.length<7&&fold(p.n).startsWith(f)&&(p.k||p.t.length>60))hit.push(`<a href="#/menschen/${id}"><small>Mensch</small><span>${esc(p.n)}</span></a>`);
    if(w.length>2&&!/\d/.test(w)){if(!nliste()){if(!FEHL['w/namen'])load('w/namen').then(()=>nochSuchen(q)).catch(()=>{});}   // wer nur in einer Liste steht, kommt nach den bekannteren Menschen
      else{const L=nliste().suche(f);for(const id of L.slice(0,6))hit.push(`<a href="#/menschen/${id}"><small>Mensch</small><span>${esc(mensch(id).n)} · ${esc(nliste().zusatz(id))}</span></a>`);if(L.length>6)hit.push(`<a href="#/menschen/alle"><small>Menschen</small><span>Alle Namen, ${L.length-6} weitere mit «${esc(q.trim())}»</span></a>`);}}
    let n=0;welt().o.orte.forEach((o,i)=>{if(n<4&&fold(o[0]).startsWith(f)&&gewicht(i)){n++;hit.push(`<a href="#/orte/${i}"><small>Ort</small><span>${esc(o[0])}</span></a>`);}});}
  if(w.length>2){for(const s of SECS)if(hit.length<20&&plain(s.title).toLowerCase().includes(w))hit.push(`<a href="${url.les(s.book,s.c0,s.v0)}"><small>${esc(BOOK[s.book].abbr)} ${secSpan(s)}</small>${esc(plain(s.title))}</a>`);
    for(const b of LESBAR){const T=(PACK[SL+b]||{}).text;if(!T)continue;for(const k in T){if(hit.length>60)break;const t=T[k],i=t.toLowerCase().indexOf(w);if(i<0)continue;const a=Math.max(0,i-50),p=pt(k);hit.push(`<a href="${url.les(b,p.c,p.v)}"><small>${esc(refText(k))}</small><span>${a?'… ':''}${esc(t.slice(a,i))}<mark>${esc(t.slice(i,i+w.length))}</mark>${esc(t.slice(i+w.length,i+w.length+70))}</span></a>`);}}}
  z.innerHTML=`<div class="liste tr" style="grid-column:1/-1">${hit.join('')||'<p class="kern">Nichts gefunden.</p>'}</div>`;}
let EINST=new Set();   // aufgeklappte Teile der Einstellungen
function drawAa(){const s=(k,l,u='')=>`<label><span>${l}${u?`<small>${u}</small>`:''}</span><input type="checkbox" class="schalter" data-set="${k}"${SET[k]?' checked':''}></label>`,seg=(n,v,l)=>`<button data-${n}="${v}" aria-pressed="${String(SET[n])===String(v)}">${l}</button>`,
    ein=(k,L)=>`<span class="seg">${L.map(([v,l])=>`<button data-ein="${k}:${v}" aria-pressed="${String(SET[k])===String(v)}">${l}</button>`).join('')}</span>`,z=(t,b,u='')=>`<div class="z"><span>${t}${u?`<small>${u}</small>`:''}</span>${b}</div>`,
    wahl=(l,n)=>{const V=stimmen(l);return V.length?`<div class="z">${n}<button class="ib" data-probe="${l}" aria-label="Probe hören: ${n}">${IC.ton}</button></div>${wahlHtml('st-'+l,n,[['',[['','Automatisch'],...V.map(v=>[v.name,v.name.replace(/\s*\(.*\)$/,'')])]]],SET.stimme[l]||'')}`:`<p class="leise">${n}: Auf diesem Gerät ist keine passende Stimme installiert.</p>`;},
    auf=(id,t,b)=>`<details class="bl" data-e="${id}"${EINST.has(id)?' open':''}><summary>${t}</summary>${b}</details>`;
  $('#aa').innerHTML=`<div class="tkopf"><h2 tabindex="-1" autofocus>Einstellungen</h2><button class="ib" data-do="aazu" aria-label="Schliessen">${IC.zu}</button></div>`+
    z('Lesetext',ein('spr',SPRACHEN.map(s=>[s.id,s.name])))+(SPR.hinweis?`<p class="leise">${esc(SPR.hinweis)} <a href="#/arbeit/${SPR.arbeit}">${esc(SPR.arbeit_text)}</a></p>`:'')+
    z('Hell oder dunkel',`<span class="seg">${seg('theme','','Auto')}${seg('theme','light','Hell')}${seg('theme','dark','Dunkel')}</span>`)+
    z('Schriftgrösse',`<span class="seg">${[[.88,'klein'],[1,'normal'],[1.15,'gross'],[1.35,'riesig']].map(([v,l],i)=>`<button data-fs="${v}" aria-pressed="${SET.fs===v}" aria-label="Schrift ${l}" style="font-size:${13+i*3}px">A</button>`).join('')}</span>`)+
    z('Schriftart',`<span class="sas">${ein('sa',[['serif','Mit Serifen'],['sans','Ohne Serifen'],['modern','Modern']])}</span>`)+
    z('Markierungen',`<span class="mks">${ein('mk',[['linie','Linie'],['flaeche','Fläche']])}</span>`)+auf('stifte','Meine Stifte',`<p class="leise">${STHILFE}</p><ul class="farben" data-stl></ul>`)+
    auf('lesen','Beim Lesen',s('z','Verszahlen')+s('t','Zwischentitel')+s('zeilen','Jeder Vers auf eigener Zeile')+s('m','Meine Markierungen')+s('eb','Ebenen-Anzeige oben')+s('apps','Ideen für heute','Mögliche Anwendungen unter «Verstehen». Sie sind nicht Teil des Bibeltexts.'))+
    auf('vor','Vorlesen',canSay?wahl(SPR.stimme,'Stimme')+z('Tempo',ein('tempo',[[.9,'Ruhig'],[1,'Normal'],[1.1,'Zügig']]))+z('Gottesname',ein('gott',[['Jahwe','Jahwe'],['Adonai','Adonai']]),'Im Text steht JHWH'):'<p class="leise">Dieser Browser kann nicht vorlesen.</p>')+
    auf('ur','Urtext anhören',canSay?z('Aussprache',ein('aus',[['modern','Heutig'],['schul','Schule']]),SET.aus==='schul'?'Umschrift mit deutscher Stimme':'Griechische und hebräische Stimme')+(SET.aus==='schul'?'':wahl('el','Griechische Stimme')+wahl('he','Hebräische Stimme'))+z('Tempo',ein('utempo',[[.65,'Langsam'],[.8,'Normal']])):'<p class="leise">Dieser Browser kann nicht vorlesen.</p>')+
    auf('offline','Offline lesen',offlineHtml())+
    z('Dein Einstieg',`<a class="kn2" href="#/wege/start">${WEG().p?'Ändern':'Finden'}</a>`,'Was dir die Startseite vorschlägt')+
    auf('zei','Zeichen im Text','<p class="zei"><span><b>«Er sagt: ‹Komm!›»</b> Einfache Zeichen ‹ › stehen für ein Zitat in der Rede eines anderen, „ “ für ein Zitat darin. Eine lange Rede hat nur am Anfang und am Ende Zeichen, auch über Kapitel hinweg.</span><span><b>Strich am Rand</b> Fehlt in den ältesten Handschriften, im Alten Testament in fast allen hebräischen.</span><span><b>[–]</b> Dieser Vers fehlt in der Grundausgabe. Antippen zeigt, wer ihn hat.</span></p>')+
    `<div class="akt" style="margin-top:14px"><a class="kn2" href="#/ueber">Wer steht dahinter?</a><a class="kn2" href="#/arbeit">So arbeiten wir</a><a class="kn2" href="#/arbeit/quellen">Quellen und Rechte</a><button class="kn2 tk" data-do="tasten">Tastenkürzel</button></div>`;stifteZeig();if(EINST.has('offline'))offZeig();}

// ------------------------------------------------------------------ Wer steht dahinter: Träger und Werte (#/ueber). Steht ganz in der App, ohne eigenes Paket.
const CLS='https://clslife.org/',aussen=(u,t,k='')=>`<a${k} href="${u}" target="_blank" rel="noopener">${t} ↗</a>`;
const ueberHtml=()=>`<h1>Wer steht dahinter?</h1><p class="satz">Level Bible wird getragen von der Christlichen Lebensschulung CLS, einem gemeinnützigen Verein mit Sitz in Zürich. Wir möchten, dass alle die Bibel selbst entdecken können: nah am Urtext, in der Sprache von heute und kostenlos.</p>`+
  `<section class="gruppe"><h2>Was uns wichtig ist</h2><div class="wk"><div><b>Nah am Urtext</b><p>Wir übersetzen neu aus dem Hebräischen, Aramäischen und Griechischen, nicht aus einer anderen Übersetzung. Alle 66 Bücher sind da.</p></div>`+
  `<div><b>Regeln statt Vorlieben</b><p>Übersetzt wird nach festen Regeln, nicht nach persönlicher Meinung. Die Regeln liegen offen, und bei vielen Versen steht, warum wir so übersetzt haben. Du kannst alles selbst nachprüfen. KI hilft uns als Werkzeug, massgebend sind die Regeln.</p><a href="#/arbeit">So arbeiten wir</a></div>`+
  `<div><b>In der Sprache von heute</b><p>Auf ${und(SPRACHEN.map(s=>s.name))}, so, wie man heute redet. Weitere Sprachen sollen folgen.</p></div>`+
  `<div><b>Frei für alle</b><p>Ohne Anmeldung und ohne Kosten. Was wir selbst schreiben, gehört allen: Du darfst es weitergeben und in eigene Projekte einbauen.</p><a href="#/arbeit/quellen">Quellen und Rechte</a></div></div></section>`+
  `<section class="gruppe"><h2>Die Christliche Lebensschulung CLS</h2><p class="satz">Seit den 1990er-Jahren überlegen Menschen im Verein, wie man die Bibel so weitergibt, dass Kinder und Jugendliche sie verstehen und Freude daran haben. Das Angebot ist für Familien, Gruppen und alle, die neugierig sind, mit oder ohne Kirche.</p>`+
  `<div class="akt" style="margin-top:14px">${aussen(CLS+'ueber/','Mehr über CLS',' class="kn1"')}${aussen(CLS,'Geschichten für jedes Alter',' class="kn2"')}${aussen('https://zakkai.app/','Zakkai: die Bibel spielen',' class="kn2"')}</div></section>`+
  `<p class="hinw"><b>Stand: Entwurf.</b> Wir verbessern die Übersetzung laufend. Fachleute und Muttersprachige haben sie noch nicht geprüft. Fällt dir etwas auf? ${aussen(CLS+'ueber/','Schreib uns')}</p>`;

// ------------------------------------------------------------------ So arbeiten wir: Vorgehen, versionierte Prozesse, Quellen (Paket w/arbeit aus data/processes/ und dem Quellenkatalog)
const ROLLE={bearbeitung:'Bearbeitende Instanz',pruefung:'Weitere Instanz prüft',werkzeug:'Werkzeug, feste Prüfung',modell:'Bildmodell',herausgabe:'Herausgeber'},GH='https://github.com/andineck-apportus/bible-app';
const PG=[['text','Text und Übersetzung'],['inhalt','Verstehen und Weiterdenken'],['freigabe','Prüfen und veröffentlichen'],['bild','Bilder (Archiv)']],datum=d=>d.split('-').reverse().map(Number).join('.');
function arbeitHtml(r){const A=PACK['w/arbeit'];if(!A)return '<p>Die Seite konnte nicht geladen werden.</p>';if(r.id==='quellen')return quellenHtml();if(r.id&&A.p[r.id])return prozessHtml(r.id,A.p[r.id],r.fa);
  const weg=[['QUELLEN','Quellen prüfen','Nur freie Quellen werden übernommen, geschützte nur genannt.'],['UEBERSETZUNG','Aus dem Urtext übersetzen','Eigene Übersetzung aus dem Hebräischen und Griechischen, Wort für Wort zugeordnet. Wo sie glättet oder deutet, steht es beim Vers.'],['LESARTEN','Lesarten zeigen','Wo alte Handschriften abweichen, stehen die Möglichkeiten nebeneinander. Wir entscheiden nicht, was richtig ist.'],['STUDIE','Beobachten, dann deuten','Was dasteht, bleibt getrennt von dem, wie man es verstehen kann. Mehrere Sichtweisen bleiben stehen.'],['VERDICHTUNG','Auf den Kern bringen','Je Abschnitt eine Kernaussage und die tragenden Momente.'],['WEITERDENKEN','Weiterdenken','Fragen und Anwendungen stehen neben dem Bibeltext, nie darin.']].filter(x=>A.p[x[0]]);
  return `<h1>So arbeiten wir</h1><p class="satz">Der Bibeltext hier ist eine eigene Übersetzung aus dem Urtext. Jeder Schritt folgt einem festgehaltenen Ablauf, und du kannst ihn nachlesen, auch in früheren Fassungen.</p>`+
    `<p class="hinw"><b>Stand: Entwurf.</b> Weitere Instanzen und feste Prüfungen kontrollieren jeden Schritt. Fachleute und Muttersprachige haben den Text noch nicht geprüft.</p>`+
    `<section class="gruppe"><h2>Der Weg zu einer Stelle</h2><ol class="pw">${weg.map(([id,t,x])=>`<li><a href="#/arbeit/${id}"><b>${t}</b><span>${x}</span></a></li>`).join('')}</ol></section>`+
    PG.map(([g,n])=>{const L=Object.entries(A.p).filter(([,p])=>p.g===g);return L.length?`<section class="gruppe"><h2>${n}</h2>${g==='bild'?'<p class="satz">Eigene Bilder verwenden wir nicht mehr. Die Abläufe bleiben zum Nachlesen.</p>':''}<div class="frs">${L.map(([id,p])=>`<a class="vw" href="#/arbeit/${id}"><b>${esc(p.n)}</b><span>Fassung ${esc(p.c)}, seit ${datum(p.v.find(v=>v.version===p.c).valid_from)}${p.v.length>1?` · ${p.v.length-1} frühere`:''}</span></a>`).join('')}</div></section>`:'';}).join('')+
    `<section class="gruppe"><h2>Quellen und Daten</h2><div class="frs"><a class="vw" href="#/arbeit/quellen"><b>Quellen und Rechte</b><span>${A.q.length} Quellen: was wir verwenden, was nicht und warum</span></a><a class="vw" href="${GH}" target="_blank" rel="noopener"><b>Alles offen auf GitHub ↗</b><span>Daten, Regeln und Prüfprotokolle</span></a></div></section>`;}
function prozessHtml(id,p,fa){const v=p.v.find(x=>x.version===fa)||p.v.find(x=>x.version===p.c),i=p.v.indexOf(v),alt=v.version!==p.c,nr=k=>v.steps.findIndex(s=>s.id===k)+1,dok=f=>{const [a,b]=f.split('@');return `<a href="${GH}/blob/main/${esc(a)}" target="_blank" rel="noopener">${esc(a.split('/').pop())} ↗</a>${b?` (Stand ${esc(b)})`:''}`;};
  return `<h1>${esc(p.n)}</h1><p class="satz">${esc(p.z)}</p>${p.v.length>1?`<nav class="fas" aria-label="Fassungen">${p.v.map(x=>`<a href="#/arbeit/${id}/${esc(x.version)}"${x===v?' aria-current="true"':''}>${esc(x.version)}${x.version===p.c?' aktuell':''}</a>`).join('')}</nav>`:''}`+
    `<p class="${alt?'hinw':'leise'}">${alt?`<b>Frühere Fassung</b>, gültig ab ${datum(v.valid_from)}${p.v[i+1]?` bis ${datum(p.v[i+1].valid_from)}`:''}. Was damals entstanden ist, verweist hierher.`:`Fassung ${esc(v.version)}, gültig seit ${datum(v.valid_from)}.`} ${esc(v.change_de)}</p>`+
    `<ol class="pw ps">${v.steps.map(s=>`<li><div><b>${esc(s.title_de)}</b><small>${esc(ROLLE[s.role]||s.role)}</small><span>${esc(s.do_de)}</span>${s.checks_de?`<span class="pp">Geprüft wird: ${esc(s.checks_de.join(', '))}</span>`:''}${s.back?`<span class="pp">Zurück zu Schritt ${nr(s.back.to)}, wenn: ${esc(s.back.when_de)}</span>`:''}</div></li>`).join('')}</ol>`+
    `<p class="satz"><b>Fertig, wenn:</b> ${esc(v.gate_de)}</p>${v.limits_de?`<p class="leise" style="margin-top:14px">${esc(v.limits_de)}</p>`:''}${[...(v.rules||[]),...(v.docs||[])].length?`<p class="leise" style="margin-top:14px">Ausführliche Regeln: ${[...(v.rules||[]),...(v.docs||[])].map(dok).join(', ')}</p>`:''}`;}
// Quellen: vier Fächer zum Umschalten (was wir verwenden, was frei wäre, was eine Erlaubnis braucht, was geschützt ist), dazu Art der Quelle
const QF={k:'used',l:''},QK=[['used','Verwenden wir','Daraus entstehen Text, Lesarten, Urtext und Karte.'],['frei','Könnten wir verwenden','Frei oder für nicht kommerzielle Projekte offen, aber noch nicht eingebaut. Dafür braucht es keine Anfrage.'],['ask','Nur mit Erlaubnis','Dafür müssen wir zuerst anfragen. Die Liste beginnt mit dem, was am meisten bringt.'],['prot','Geschützt','Das übernehmen wir nicht. Wir nennen es nur mit Fundstelle.']];
const quelleIn=x=>x.use==='used'?'used':x.rights==='ask'||x.license==='Erklärung'?'ask':x.rights==='prot'?'prot':'frei';
const QL=[['urtext','Urtext-Ausgaben',['editions']],['hs','Handschriften',['manuscripts']],['wort','Wörter und Grammatik',['lexica','language_data']],['uebers','Übersetzungen',['translations']],['mehr','Hintergrund und Karte',['context','aux']]],artVon=x=>QL.find(l=>l[2].includes(x.layer))[0];
const QA={at:'Altes Testament',nt:'Neues Testament',lxx:'Griechisches Altes Testament',versions:'Alte Übersetzungen',all:'Ganze Bibel'};
const LZ={PD:['gemeinfrei','Gehört allen, ohne Bedingung.'],CC0:['CC0','Gehört allen, ohne Bedingung.'],BY:['CC BY','Frei für alle, mit Namensnennung.'],'BY-SA':['CC BY-SA','Frei für alle, mit Namensnennung. Bearbeitungen bleiben unter derselben Lizenz.'],'BY-NC':['CC BY-NC','Frei, aber nur nicht kommerziell und mit Namensnennung.'],'BY-NC-SA':['CC BY-NC-SA','Frei, aber nur nicht kommerziell, mit Namensnennung und unter derselben Lizenz.'],'PD/BY':['gemeinfrei / CC BY','Frei, zum Teil mit Namensnennung.'],'BY-SA/PD':['CC BY-SA / gemeinfrei','Frei, zum Teil mit Bedingungen.'],'PD?':['wohl gemeinfrei','Muss vor einer Nutzung noch geprüft werden.'],'BY?':['wohl CC BY','Muss noch genau geprüft werden.'],'BY-SA?':['wohl CC BY-SA','Muss vor einer Nutzung noch geprüft werden.'],Anfrage:['auf Anfrage','Nicht offen lizenziert. Es braucht eine schriftliche Erlaubnis.'],'nur lesen':['nur lesen','Online lesbar, aber nicht zur Übernahme freigegeben.'],'Erklärung':['mit Erklärung','Es genügt eine unterschriebene Nutzungserklärung.'],'©':['geschützt','Urheberrechtlich geschützt.'],Abo:['geschützt, Abo','Nur mit bezahltem Zugang.'],unklar:['unklar','Die Rechte sind nicht geklärt.'],gemischt:['gemischt','Die Lizenz ist je Fassung verschieden.']};
function quelleHtml(x){const l=LZ[x.license]||[x.license,''];return `<details class="qe"><summary><span><b>${esc(x.title)}</b><small>${QA[x.area]||''}</small></span><em class="r-${x.rights}">${esc(l[0])}</em></summary><div class="in"><p>${esc(x.why||'')}</p>${l[1]?`<p class="leise">${esc(l[1])}</p>`:''}${x.url?`<p><a class="kn2" href="${esc(x.url)}" target="_blank" rel="noopener">Zur Quelle ↗</a></p>`:''}</div></details>`;}
function anfrageHtml(a,i,Q){return `<details class="qe af"><summary><i>${i+1}</i><span><b>${esc(a.n)}</b><small>${esc(a.z)}</small></span><em class="r-${a.g?'free':'ask'}">${a.g?'gesendet':'Entwurf bereit'}</em></summary><div class="in"><p><b>Worum es geht:</b> ${esc(a.w)}</p>${a.q.length?`<p class="leise">Betrifft: ${a.q.map(id=>esc(Q.find(x=>x.id===id).title)).join(' · ')}</p>`:''}<pre>${esc(a.e)}</pre><p class="akt"><button class="kn1" data-kopie="${i}">Text kopieren</button><a class="kn2" href="${GH}/blob/main/docs/ANFRAGEN.md" target="_blank" rel="noopener">Kontakt und Protokoll ↗</a></p></div></details>`;}
function quellenHtml(){return `<h1>Quellen und Rechte</h1><p class="satz">Was wir selbst schreiben, gehört allen (CC0): Du darfst es kopieren, verändern und weitergeben. Fremdes übernehmen wir nur, wenn seine Lizenz es erlaubt.</p><div id="quellen">${quellenInhalt()}</div>`;}
function quellenInhalt(){const {q:Q,a:A}=PACK['w/arbeit'],in_=k=>Q.filter(x=>quelleIn(x)===k),F=in_(QF.k),L=F.filter(x=>!QF.l||artVon(x)===QF.l),art=QL.filter(l=>F.some(x=>artVon(x)===l[0])),an=QF.k==='ask'?A.map((a,i)=>[a,i]).filter(([a])=>!QF.l||a.q.some(id=>artVon(Q.find(x=>x.id===id))===QF.l)):[],in2=new Set(A.flatMap(a=>a.q)),rest=L.filter(x=>QF.k!=='ask'||!in2.has(x.id));
  return `<div class="qk" role="group" aria-label="Quellen nach Nutzung">${QK.map(([k,n])=>`<button data-kq="${k}" class="k-${k}" aria-pressed="${QF.k===k}" style="--n:${in_(k).length}"><b>${in_(k).length}</b><span>${n}</span></button>`).join('')}</div><p class="satz">${QK.find(x=>x[0]===QF.k)[2]}</p>`+
    `<div class="filter">${art.map(([l,n])=>`<button data-lq="${l}" aria-pressed="${QF.l===l}">${n} <small>${F.filter(x=>artVon(x)===l).length}</small></button>`).join('')}</div>`+
    (an.length?`<section class="gruppe"><h2>Als Nächstes anfragen</h2><p class="leise">Die Texte sind Entwürfe. Vor dem Senden die eckigen Klammern ausfüllen und die Angaben zum Projekt prüfen.</p>${an.map(([a,i])=>anfrageHtml(a,i,Q)).join('')}</section>`:'')+
    (rest.length?`<section class="gruppe">${an.length?'<h2>Weitere, ohne Entwurf</h2>':''}${rest.map(quelleHtml).join('')}</section>`:'');}
function quellenZeig(){const e=$('#quellen'),f=document.activeElement&&document.activeElement.dataset,s=f&&(f.kq?`[data-kq="${f.kq}"]`:f.lq?`[data-lq="${f.lq}"]`:'');e.innerHTML=quellenInhalt();if(s&&$(s,e))$(s,e).focus({preventScroll:true});}
document.addEventListener('toggle',e=>{const d=e.target;if(d.dataset&&d.dataset.e&&d.isConnected)d.open?EINST.add(d.dataset.e):EINST.delete(d.dataset.e);},true);

// ------------------------------------------------------------------ Vorlesen (Stimme des Geräts): läuft Abschnitt um Abschnitt weiter
const synth=window.speechSynthesis,canSay=!!(synth&&window.SpeechSynthesisUtterance),RA={an:false,ruht:false,L:[],i:0,tok:0};
const stimmen=l=>canSay?synth.getVoices().filter(v=>v.lang.toLowerCase().startsWith(l)):[];
const stimme=l=>{const eig=stimmen(l).find(v=>v.name===SET.stimme[l]);if(eig)return eig;const g=v=>(/premium|natural|neural/i.test(v.name)?6:0)+(/enhanced|erweitert/i.test(v.name)?4:0)+(/google/i.test(v.name)?3:0)-(/compact|espeak|^(Eddy|Flo|Oma|Opa|Grand|Reed|Rocko|Sandy|Shelley)/i.test(v.name)?6:0);return synth.getVoices().filter(v=>v.lang.toLowerCase().startsWith(l)).sort((a,b)=>g(b)-g(a))[0];};
function raStart(){if(!canSay){toast('Dieser Browser kann nicht vorlesen');return;}const s=cur.lv>4?cur.s:selSec,b=cur.b,L=[];if(!s)return;const from=cur.lv===4?pos:{c:cur.c,v:cur.v};
  for(const x of secsOf(b).slice(secsOf(b).indexOf(s)))for(const k of versesOf(x)){if(x===s&&(k.c<from.c||k.c===from.c&&k.v<from.v))continue;if(!text(b,k.c,k.v))continue;L.push({...k,s:x,h:k.c===x.c0&&k.v===x.v0?plain(x.title):''});}
  Object.assign(RA,{an:true,ruht:false,L,i:0,b});raNext();raDraw();}
function raNext(){const tok=++RA.tok,x=RA.L[RA.i];urStop();synth.cancel();if(!x){raStop();return;}
  if(cur.lv===6&&(cur.c!==x.c||cur.v!==x.v))location.hash=url.v(RA.b,x.c,x.v);else raShow(x);
  const t=text(RA.b,x.c,x.v).replace(/JHWH/g,SET.gott),say=(x.h&&cur.lv!==6?[x.h]:[]).concat(t.match(/.{1,240}(?:[.!?;:,]»?(?=\s|$)|$)/gs)||[t]);let j=0;
  const go=()=>{if(tok!==RA.tok||RA.ruht)return;if(j>=say.length){RA.i++;raNext();return;}const u=new SpeechSynthesisUtterance(say[j]),v=stimme(SPR.stimme);if(v)u.voice=v;u.lang=v?v.lang:SPR.stimme;u.rate=SET.tempo;u.onend=u.onerror=()=>{if(tok!==RA.tok)return;j++;go();};synth.speak(u);};go();raDraw();}
function raShow(x){$$('.v.say').forEach(e=>e.classList.remove('say'));if(!x||!RA.an)return;const e=$(`.v[data-r="${RA.b}.${x.c}.${x.v}"]`);if(!e)return;if(cur.lv!==6)e.classList.add('say');const q=e.getBoundingClientRect();if(q.top<70||q.bottom>innerHeight-130){frei();scrollTo({top:scrollY+q.top-innerHeight*.3,behavior:'smooth'});}}
function raPause(){if(!RA.an){raStart();return;}RA.ruht=!RA.ruht;RA.tok++;synth.cancel();if(!RA.ruht)raNext();raDraw();}
function raStop(){RA.an=false;RA.ruht=false;RA.tok++;if(canSay)synth.cancel();raShow();raDraw();}
function raDraw(){const e=$('#spieler');e.hidden=!RA.an;const x=RA.L[RA.i];if(RA.an&&x)e.innerHTML=`<b>${x.c},${x.v}</b><button class="ib" data-do="vor" aria-label="${RA.ruht?'Weiter vorlesen':'Anhalten'}">${RA.ruht?IC.spiel:IC.pause}</button><button class="ib" data-do="vorzu" aria-label="Vorlesen beenden">${IC.zu}</button>`;if($('#bar').innerHTML)chrome();}
// Urtext: derselbe Knopf startet und hält an; ist er nicht mehr zu sehen (anderer Vers, anderer Reiter, Kontext zu), hört auch der Ton auf
let UT=null;
function urStop(){if(!UT)return;UT=null;synth.cancel();urKnopf();}
function urKnopf(){const e=$('[data-do=urton]');if(!e)return;e.classList.toggle('an',!!UT);e.setAttribute('aria-pressed',!!UT);e.setAttribute('aria-label',UT?'Anhalten':'Urtext anhören');e.innerHTML=UT?IC.stopp:IC.ton;}
function urton(){if(UT){urStop();return;}const he=BOOK[cur.b].i<39,schul=SET.aus==='schul',v=stimme(schul?'de':he?'he':'el');if(!v){toast(`Auf diesem Gerät fehlt eine ${he?'hebräische':'griechische'} Stimme`);return;}if(RA.an)raStop();synth.cancel();let t=WU.map(u=>u.o.replace(/[⸀-⸅⟦⟧]/g,'')).join(' ').normalize('NFD');t=schul?WU.map(u=>u.tr).join(' ').normalize('NFD').replace(/[\u0300-\u036f]/g,''):he?t.replace(/[\u0591-\u05c7]/g,''):t.replace(/[\u0313\u0314\u0345]/g,'').replace(/[\u0300\u0342]/g,'\u0301').normalize('NFC');
  const u=UT=new SpeechSynthesisUtterance(t);u.wo=location.hash;u.voice=v;u.lang=v.lang;u.rate=SET.utempo;u.onend=u.onerror=()=>{if(UT===u){UT=null;urKnopf();}};synth.speak(u);urKnopf();}
addEventListener('pagehide',()=>{if(canSay)synth.cancel();});

// ------------------------------------------------------------------ Seite zeigen
let zug=0,RT='';   // RT: im Stammbaum hinauf, hinunter oder zur Seite
const zeitHin=(id,sofort)=>{const e=$('#z-'+id);if(e)scrollTo({top:e.getBoundingClientRect().top+scrollY-120,behavior:sofort?'auto':'smooth'});};
async function show(first){
  const my=++zug,r=parse(ADR=location.hash),old=cur,uebers=sprungText(old,location.hash);for(const n in FEHL)delete FEHL[n];if($('#nav').open)$('#nav').close();clearTimeout(hashT);
  if(r.lv>3&&!PACK[SL+r.b]){if(old.b!==r.b||first)$('#main').innerHTML=ladeBuch('Text'),FLOW='';try{await load(SL+r.b);}catch(e){if(my===zug)$('#main').innerHTML=fehlHtml('Der Text','tief');return;}if(my!==zug)return;}
  if(r.z==='menschen'&&['alle','frauen'].includes(r.id)){r.alle=r.id;r.id=undefined;}
  const mehr=r.z==='arbeit'?'w/arbeit':r.alle==='zeiten'?'w/zeiten':r.alle==='alle'?'w/namen':'';   // eigenes Paket, das erst diese Seite braucht
  if(r.z&&r.z!=='ueber'){if(!welt()||mehr&&!PACK[mehr]){if(old===cur)$('#main').innerHTML=ladeBuch('Seite');try{await Promise.all([load('w/welt'),mehr&&load(mehr)]);}catch(e){if(my===zug)$('#main').innerHTML=fehlHtml('Diese Seite','tief');return;}if(my!==zug)return;}
    if(r.z==='weg'){const s=r.art==='ueberblick'?r.ref&&secsOf(...r.ref.split('.').map((x,i)=>i?+x:x))[0]:WA[r.art]||r.art==='erinnern'?secVon(r.ref):null;if(!s){location.replace('#/wege');return;}const L=[SL+s.book,KN(s),KB(s.book)];if(!L.every(n=>PACK[n])){if(old===cur)$('#main').innerHTML=ladeBuch('Weg');try{await Promise.all(L.map(load));}catch(e){if(my===zug)$('#main').innerHTML=fehlHtml('Der Weg','tief');return;}if(my!==zug)return;}WVON=first?'':WVON0;wegAuf(r);}
    if(r.z==='menschen'&&r.id&&!r.alle&&!welt().p[r.id]){if(!PACK['w/namen']){if(old===cur)$('#main').innerHTML=ladeBuch('Seite');try{await load('w/namen');}catch(e){if(my===zug)$('#main').innerHTML=fehlHtml('Diese Seite','tief');return;}if(my!==zug)return;}if(nliste().hat(r.id))r.alle='name';}
    if(r.z==='menschen'&&r.alle!=='name'&&!welt().p[r.id]||r.z==='orte'&&r.id!==undefined&&!welt().o.orte[r.id]||r.z==='zeit'&&!epoche(r.id))r.id=undefined;if(r.reise&&!reise(r.reise))r.reise=undefined;if(r.geb&&!gebiet(r.geb))r.geb=undefined;if(r.spr&&!sprachZeit(r.spr))r.spr=undefined;if(r.bau&&!bau(r.bau))r.bau=undefined;
    if(r.zt&&!zeiten().gibt(r.zt))r.zt=undefined;if(!first&&r.zt&&old.zt&&$('.zt-r')){cur=r;zeiten().stand(r);chrome();document.title=`${ort(r)} · Level Bible`;return;}
    if(!first&&old.z===r.z&&r.bau&&old.bau){const y=scrollY;cur=r;drawSeite();chrome();scrollTo(0,r.bau===old.bau?y:0);document.title=`${ort(r)} · Level Bible`;return;}
    if(!first&&old.z===r.z&&r.z==='orte'&&$('#karte')){cur=r;karteStand(r);chrome();document.title=`${ort(r)} · Level Bible`;return;}
    if(!first&&old.z===r.z&&r.z==='menschen'&&!r.alle&&$('.reise')){cur=r;if(r.id)personHin(r.id);else TU.gpzu();chrome();document.title=`${ort(r)} · Level Bible`;return;}
    if(!first&&old.z===r.z&&r.z==='zeit'){cur=r;$$('[data-ep]').forEach(a=>a.dataset.ep===r.id?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));zeitHin(r.id);return;}}
  if(old.lv===4&&r.lv===4&&FLOW===r.b){clearSel();cur={...r};jump(r.c,r.v);if(RA.an&&RA.b!==r.b)raStop();return;}
  const paint=()=>{urStop();wegStill();clearSel();cur=r;W.dataset.lv=r.lv;W.dataset.z=r.z||'';W.classList.remove('ruhig');FLOW='';if(RA.an&&(r.lv<4||r.b!==RA.b))raStop();
    if(r.lv<4){blattStart(old);drawSeite();$('#ctx').innerHTML='';chrome();scrollTo(0,0);if(r.z==='zeit'&&r.id)zeitHin(r.id,true);if(r.z==='weg')wegZeig(!first);if($('.reise'))reiseStart(old.z==='menschen'||old.lv>3||old.z);}
    else if(r.lv===4){selSec=null;drawFlow(r);trackV=$$('.flow .v');blattStart(old);pos=null;jump(r.c,r.v);}
    else{pos={b:r.b,c:r.c,v:r.v};mem.set('stelle',pos);blattStart(old);wortgruppen();drawVers();drawCtx();versDazu();chrome();scrollTo(0,0);}
    document.title=`${ort(r)} · Level Bible`;if(RA.an)raShow(RA.L[RA.i]);};
  if(r.lv>3&&!(old.lv>3)){await schriftDa();if(my!==zug)return;}
  W.dataset.richtung=RT||(r.lv>old.lv||r.z&&!old.z?'tief':r.lv<old.lv||old.z&&!r.z?'hoch':'');RT='';
  if(!first&&(r.lv!==old.lv||r.z!==old.z||r.z==='menschen')&&r.z!=='weg'&&document.startViewTransition&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const t=document.startViewTransition(paint);UEBER=t.finished.catch(()=>{});await t.updateCallbackDone.catch(()=>{});}else paint();
  if(my===zug)bildLaden();
  if(uebers)toast(uebers);
}
let WVON0='';addEventListener('hashchange',e=>{WVON0=(e.oldURL||'').replace(/^[^#]*/,'')||'#/';show();});history.scrollRestoration='manual';
let tick=false;
addEventListener('scroll',()=>{if(tick)return;tick=true;requestAnimationFrame(()=>{tick=false;rollT=performance.now();const d=scrollY-lastY,H=document.body.scrollHeight,gewachsen=H!==lastH;lastH=H;if(Math.abs(d)>6){if(!halten()&&!gewachsen)W.classList.toggle('ruhig',cur.lv===4&&d>0&&scrollY>80&&!SEL&&(!ctxOn()||blatt==='klein'));lastY=scrollY;}track();reiseFolgt();});},{passive:true});
let rw=innerWidth,warBreit=wide.matches;addEventListener('resize',()=>{if(innerWidth===rw)return;rw=innerWidth;const p=pos&&{...pos};if(warBreit!==wide.matches){warBreit=wide.matches;blattStart();}W.classList.toggle('hatctx',ctxOn());drawCtx();chrome();if(cur.lv===4&&p)jump(p.c,p.v);placeStifte();if($('#op')){opMass();karteZeig();}});

// ------------------------------------------------------------------ Auswahlfeld mit Tippsuche, überall dasselbe. Auf Geräten mit Finger das Rad des Systems: grösser und vertraut.
const stimmWahl=l=>v=>{SET.stimme={...SET.stimme,[l]:v};mem.set('ansicht',SET);};
const WAHL={['st-'+SPR.stimme]:stimmWahl(SPR.stimme),'st-el':stimmWahl('el'),'st-he':stimmWahl('he'),karte:v=>{if(v.startsWith('r:'))location.hash='#/orte/reise/'+v.slice(2);else if(v.startsWith('g:'))location.hash='#/orte/gebiet/'+v.slice(2);else if(v.startsWith('s:'))location.hash='#/orte/sprachen/'+v.slice(2);else{const b=v.slice(2);if(cur.reise||cur.geb||cur.spr||cur.id!==undefined){history.pushState(null,'','#/orte');cur={lv:0,z:'orte'};K.r=null;ortWahl(-1,true);chrome();}karteBuch(b);if(!b)karteAuf(...GEBIET.alles);$('#kwahl').innerHTML=karteAuswahl();}}};
const FINGER=matchMedia('(pointer:coarse)');
const KURZ=8;   // so viele Einträge überblickt man; erst darüber gibt es ein Suchfeld
function wahlHtml(id,name,gruppen,wert){const kurz=gruppen.reduce((n,g)=>n+g[1].length,0)<=KURZ,an=gruppen.flatMap(g=>g[1]).find(o=>String(o[0])===String(wert))||gruppen[0][1][0],o=x=>`<option value="${esc(x[0])}"${x===an?' selected':''}>${esc(x[1])}</option>`;
  if(FINGER.matches)return `<label class="wf" data-wf="${id}"><span class="weg">${esc(name)}</span><select>${gruppen.map(([g,L])=>g?`<optgroup label="${esc(g)}">${L.map(o).join('')}</optgroup>`:L.map(o).join('')).join('')}</select>${IC_AB}</label>`;
  return `<div class="wf${kurz?' kurz':''}" data-wf="${id}"><button type="button" class="wfk" aria-haspopup="listbox" aria-expanded="false" aria-label="${esc(name)}: ${esc(an[1])}"><span>${esc(an[1])}</span>${IC_AB}</button><div class="wfp" hidden><input type="text" role="combobox" aria-expanded="true" aria-controls="wfl-${id}" ${kurz?`readonly aria-label="${esc(name)}"`:`aria-autocomplete="list" aria-label="${esc(name)}, tippen zum Suchen" placeholder="Tippen zum Suchen"`} autocomplete="off" spellcheck="false"><div class="wfl" role="listbox" id="wfl-${id}" aria-label="${esc(name)}">${gruppen.map(([g,L],j)=>`<div role="group"${g?` aria-label="${esc(g)}"`:''}>${g?`<small>${esc(g)}</small>`:''}${L.map((x,i)=>`<div role="option" id="wfo-${id}-${j}-${i}" data-v="${esc(x[0])}" aria-selected="${x===an}">${esc(x[1])}</div>`).join('')}</div>`).join('')}<p class="leise" hidden>Nichts gefunden</p></div></div></div>`;}
const IC_AB='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10l5 5 5-5"/></svg>';
function wfZu(fokus){$$('.wfp:not([hidden])').forEach(p=>{p.hidden=true;const k=p.previousElementSibling;k.setAttribute('aria-expanded','false');if(fokus)k.focus();});}
function wfAuf(w,z=''){const p=$('.wfp',w),war=p.hidden;wfZu();if(!war)return;p.hidden=false;$('.wfk',w).setAttribute('aria-expanded','true');const i=$('input',p);const kurz=w.classList.contains('kurz');i.value=kurz?'':z;wfFilter(i);if(!z||kurz)wfAn(p,$('[aria-selected=true]',p));if(z&&kurz)wfSprung(p,z);i.focus({preventScroll:true});}
const wfSprung=(p,z)=>{const L=wfOff(p),i=L.findIndex(o=>o.classList.contains('an')),t=o=>fold(o.textContent).startsWith(fold(z)),o=L.slice(i+1).find(t)||L.find(t);if(o)wfAn(p,o);};   // kurze Liste: Buchstabe springt zum Eintrag
const wfOff=p=>$$('[role=option]',p).filter(o=>!o.hidden);
function wfAn(p,o){$$('.an',p).forEach(x=>x.classList.remove('an'));const i=$('input',p);if(!o){i.removeAttribute('aria-activedescendant');return;}o.classList.add('an');i.setAttribute('aria-activedescendant',o.id);const l=$('.wfl',p),r=o.offsetTop;if(r<l.scrollTop+34||r+o.offsetHeight>l.scrollTop+l.clientHeight)l.scrollTop=r-l.clientHeight/2;}
function wfFilter(i){const p=i.closest('.wfp'),f=fold(i.value.trim());$$('[role=group]',p).forEach(g=>{let n=0;$$('[role=option]',g).forEach(o=>{const t=fold(o.textContent);o.hidden=!!f&&!t.includes(f);n+=!o.hidden;});g.hidden=!n;});const L=wfOff(p);$('.wfl>p',p).hidden=!!L.length;wfAn(p,L.find(o=>fold(o.textContent).startsWith(f))||L[0]);}
function wfNimm(o){const w=o.closest('.wf');$$('[aria-selected=true]',w).forEach(x=>x.setAttribute('aria-selected','false'));o.setAttribute('aria-selected','true');$('.wfk span',w).textContent=o.textContent;$('.wfk',w).setAttribute('aria-label',$('.wfl',w).getAttribute('aria-label')+': '+o.textContent);const id=w.dataset.wf;wfZu(true);WAHL[id](o.dataset.v);}
function wfTaste(e){const w=e.target.closest('.wf'),p=$('.wfp',w),k=e.key;if(!p||e.metaKey||e.ctrlKey||e.altKey)return false;
  if(p.hidden){if(k==='ArrowDown'||k==='ArrowUp'){e.preventDefault();wfAuf(w);return true;}if(k.length===1&&/[\p{L}\d]/u.test(k)){e.preventDefault();wfAuf(w,k);return true;}return false;}
  if(k==='Escape'){e.preventDefault();e.stopPropagation();wfZu(true);return true;}if(k==='Tab'){wfZu();return true;}
  const L=wfOff(p),i=L.findIndex(o=>o.classList.contains('an')),n={ArrowDown:i+1,ArrowUp:i-1,PageDown:i+8,PageUp:i-8}[k];if(n!==undefined){e.preventDefault();wfAn(p,L[Math.max(0,Math.min(L.length-1,n))]);return true;}
  if(k==='Enter'||k===' '&&w.classList.contains('kurz')){e.preventDefault();if(L[i])wfNimm(L[i]);}else if(k.length===1&&w.classList.contains('kurz')){e.preventDefault();wfSprung(p,k);}return true;}

// ------------------------------------------------------------------ Bedienung
const VONHAND=' Markiere den Text von Hand.',TU={nochmal,zitat:()=>kopiere(`«${text(cur.b,cur.c,cur.v).replace(/[«»‹›]/g,z=>'‹›«»'['«»‹›'.indexOf(z)])}» ${zitat(cur.b,cur.c,cur.v)}`,'Vers mit Zitat kopiert',VONHAND),fahrt:()=>fahrt(!R.fahrt),spiel:spielUm,heute:heuteUm,gebietweg:gebietWeg,opum:opUm,gpauf:()=>{if(wide.matches)return;R.offen?TU.gpzu():location.hash='#/menschen/'+R.id;},gpzu:()=>{R.offen=false;R.fest=0;personFrei();$('#gp').classList.remove('offen');$('.zweig')?.remove();reiseFolgt();},tasten:drawTasten,tastenzu:()=>$('#tasten').close(),nav:openNav,navzu:()=>$('#nav').close(),buecher:()=>{$('#nav').dataset.stufe='buch';},aazu:()=>$('#aa').close(),aa:()=>{SN=null;drawAa();$('#aa').showModal();},kontext:()=>setCtx(!ctxOn()),griff:()=>setBlatt(blatt==='halb'?'voll':'halb'),vor:raPause,vorzu:raStop,selweg:clearSel,notiz:()=>openNote(),gross:openGross,urton,sichern,einlesen,versmarke:()=>toggleVerse(`${cur.b}.${cur.c}.${cur.v}`)};
let langT=0;
document.addEventListener('pointerdown',e=>{if(e.target.closest('.stifte'))e.preventDefault();});   // die Textauswahl bleibt, wenn man zum Stift greift
document.addEventListener('mousedown',e=>{if(e.target.closest('.stifte'))e.preventDefault();});
document.addEventListener('click',e=>{const t=e.target,q=s=>t.closest(s);let x;
  if(t.tagName==='DIALOG'&&t.id!=='gross'){t.close();return;}
  if(x=q('[data-do]')){TU[x.dataset.do]();return;}
  if(x=q('[data-fth]')){frauenFilter(x.dataset.fth);return;}
  if(x=q('[data-fk]')){const i=+x.dataset.fk,w=x.closest('[data-stl]');PA=PA===i?null:i;stifteZeig();$(`[data-fk="${i}"]`,w)?.focus();return;}
  if(x=q('[data-pal]')){const i=PA,w=x.closest('[data-stl]');PA=null;farbeWahl(i,+x.dataset.pal);stifteZeig();$(`[data-fk="${i}"]`,w)?.focus();return;}
  if(x=q('[data-off]')){offTipp(x.dataset.off);return;}
  if(x=q('[data-sf]')){stiftFrage(x.dataset.sf);return;}
  if(x=q('[data-kq]')){QF.k=x.dataset.kq;QF.l='';quellenZeig();return;}if(x=q('[data-lq]')){QF.l=QF.l===x.dataset.lq?'':x.dataset.lq;quellenZeig();return;}
  if(x=q('[data-kopie]')){const t=PACK['w/arbeit'].a[x.dataset.kopie].e;kopiere(t,'Text kopiert',VONHAND);return;}
  if(x=q('[data-stift]')){mark(+x.dataset.stift);return;}
  if(x=q('[data-auf]')){const s=getSelection();if(!s||s.isCollapsed)aufbauAuf(x.dataset.auf);return;}
  if(x=q('[data-notiz]')){openNote(x.dataset.notiz);return;}
  if(x=q('[data-film]')){film(x);return;}
  if(x=q('[data-tab]')){CTX.tab=x.dataset.tab;mem.set('kontext2',CTX);if(!ctxOn()||!q('#ctx')){setCtx(true,CTX.tab);return;}$('#ctx').dataset.k='';drawCtx();if(!wide.matches&&blatt==='klein')setBlatt('halb');chrome();return;}
  if(x=q('[data-kz],[data-kg]')){x.dataset.kz?karteZoom(x.dataset.kz==='+'?1.7:1/1.7):karteAuf(...GEBIET[x.dataset.kg]);return;}
  if(!q('.wf'))wfZu();
  if(x=q('.wfk')){wfAuf(x.closest('.wf'));return;}if(x=q('.wfl [role=option]')){wfNimm(x);return;}
  if((x=q('[data-gm]'))&&$('.reise')&&x.dataset.gm===cur.id&&!e.metaKey&&!e.ctrlKey){e.preventDefault();personHin(cur.id);return;}
  if((x=q('[data-lz]'))&&!e.metaKey&&!e.ctrlKey){if($('.reise')){e.preventDefault();fahrt(false);reiseHin(x.dataset.lz);}else R.ziel=x.dataset.lz;return;}
  if(x=q('[data-spur-w]')){R.spur=x.dataset.spurW;R.fest=0;reiseFolgt();return;}
  if(x=q('[data-rt]'))RT=x.dataset.rt;
  if(x=q('[data-dtab]')){const n=x.dataset.dtab;const nz=CTX.tab==='notizen';setCtx(!(ctxOn()&&blatt!=='klein'&&nz===(n==='notizen')),n==='notizen'?n:nz?'aufbau':'');return;}
  if(cur.lv===6&&(x=q('[data-g]'))){const s=getSelection();if(s&&!s.isCollapsed)return;const g=x.dataset.g.split(' ').map(Number);pick=pick.join(' ')===x.dataset.g?[]:g;$$('.dw').forEach(d=>d.classList.toggle('on',pick.includes(+d.dataset.g)));CTX.tab='urtext';if(!ctxOn())setCtx(true);else drawCtx();if(pick.length)$('.wort')?.scrollIntoView({block:'nearest',behavior:'smooth'});return;}
  if(x=q('[data-zeig]')){const p=pt(x.dataset.zeig),v=$(`.v[data-r="${x.dataset.zeig}"]`);if(v&&cur.lv<6&&!e.metaKey&&!e.ctrlKey){e.preventDefault();frei();if(wide.matches)v.scrollIntoView({block:'center',behavior:'smooth'});else{if(blatt==='voll')setBlatt('halb');scrollTo({top:scrollY+v.getBoundingClientRect().top-innerHeight*.18,behavior:'smooth'});}v.classList.add('say');setTimeout(()=>v.classList.remove('say'),1800);}return;}
  if(x=q('[data-nb]')){nb=x.dataset.nb;$('#nav').dataset.stufe='kapitel';drawNav();$('#nav .rechts').scrollTop=0;return;}
  if(x=q('[data-alle]')){noteAll=x.dataset.alle==='1';noteF='';drawCtx();return;}
  if(x=q('[data-filter]')){noteF=noteF===+x.dataset.filter?'':+x.dataset.filter;drawCtx();return;}
  if(x=q('[data-zu]')){const p=pt(x.dataset.zu);if(!wide.matches&&cur.lv===4&&blatt)setBlatt('klein');location.hash=url.les(p.b,p.c,p.v);if(cur.lv===4&&cur.b===p.b)jump(p.c,p.v);return;}
  if(x=q('[data-nkf],[data-nkweg]')){const id=q('.nk').dataset.nk,k=MARKS.find(k=>k.id===id);if(x.dataset.nkf!=null)k.f=k.f===+x.dataset.nkf?'':+x.dataset.nkf;else{if(k.n&&!confirm('Markierung und Notiz entfernen?'))return;MARKS=MARKS.filter(y=>y!==k);}saveMarks();redraw(k.p.map(p=>p.r));return;}
  if(x=q('[data-ein]')){const [k,v]=x.dataset.ein.split(':');SET[k]=isNaN(v)?v:+v;mem.set('ansicht',SET);if(k==='spr'){location.reload();return;}if(k==='mk')applySet();if(k==='sa'){const a=anchor();applySet();a&&a();}drawAa();$(`#aa [data-ein="${x.dataset.ein}"]`).focus();return;}if(x=q('[data-probe]')){const l=x.dataset.probe,v=stimme(l);if(!v){toast('Auf diesem Gerät fehlt die Stimme');return;}raStop();const u=new SpeechSynthesisUtterance(l==='de'?`Am Anfang schuf Gott Himmel und Erde. ${SET.gott} ist mein Hirte.`:l==='el'?'Πάτερ ημών ο εν τοις ουρανοίς':'בראשית ברא אלהים');u.voice=v;u.lang=v.lang;u.rate=l==='de'?SET.tempo:SET.utempo;synth.speak(u);return;}
  if(x=q('[data-fs],[data-theme]')){if(x.closest('#aa')){const a=anchor();if(x.dataset.fs)SET.fs=+x.dataset.fs;else SET.theme=x.dataset.theme;mem.set('ansicht',SET);applySet();drawAa();a&&a();return;}}
  if(q('#aa a')){$('#aa').close();return;}
  if(q('a')&&q('#nav')){const h=q('a').getAttribute('href');$('#nav').close();if(h===location.hash)show();return;}
  if((x=q('.v'))&&cur.lv<6&&!q('a')){const s=getSelection();if(s&&!s.isCollapsed)return;if(SEL&&!SEL.ganz){clearSel();return;}
    // ein Tipp taucht in den Vers ein; markiert wird über die Verszahl, bei offenen Notizen oder wenn schon Verse gewählt sind
    if(q('sup')||SEL||ctxOn()&&CTX.tab==='notizen'){W.classList.remove('ruhig');toggleVerse(x.dataset.r);}else{const p=pt(x.dataset.r);location.hash=url.v(p.b,p.c,p.v);}}
  else if(q('main')&&!q('a,button')&&SEL&&(getSelection()||{isCollapsed:true}).isCollapsed)clearSel();
});
document.addEventListener('selectionchange',()=>{clearTimeout(langT);langT=setTimeout(readSelection,280);});
document.addEventListener('input',e=>{const t=e.target;
  if(t.closest('.nk')){const k=MARKS.find(k=>k.id===t.closest('.nk').dataset.nk);if(!k)return;const war=!!k.n;k.n=t.value;k.z=Date.now();saveMarks();if(war!==!!k.n){MV=byVerse();for(const p of k.p){const v=$(`.v[data-r="${p.r}"] .t`),q=pt(p.r);if(v&&cur.lv<6)v.innerHTML=verseInner(p.r,text(q.b,q.c,q.v));else if(v)drawVers();}}}
  else if(t.dataset.sn);else if(t.dataset.san){STIFTE[t.dataset.san].an=t.checked;mem.set('stifte',STIFTE);t.closest('li').classList.toggle('aus',!t.checked);}
  else if(t.dataset.set){const a=anchor();SET[t.dataset.set]=t.checked;mem.set('ansicht',SET);applySet();if(t.dataset.set==='apps')drawCtx();a&&a();}else if(t.closest('.wfp'))wfFilter(t);else if(t.dataset.mf!=null)filterMenschen(t.value);else if(t.closest('#nav'))suche(t.value);});
document.addEventListener('change',e=>{if(e.target.dataset.sn){stiftName(+e.target.dataset.sn,e.target.value.trim());return;}const f=e.target.closest('select')&&e.target.closest('.wf');if(f)WAHL[f.dataset.wf](e.target.value);});
document.addEventListener('toggle',e=>{const k=e.target.dataset&&e.target.dataset.e;if(k&&e.target.closest('#aa')){e.target.open?EINST.add(k):EINST.delete(k);if(k==='offline'&&e.target.open&&!$('#offl').firstChild)offZeig();}if(e.target.classList&&e.target.classList.contains('farben'))farbenOffen=e.target.open;},true);
document.addEventListener('submit',e=>{if(!e.target.closest('#nav'))return;e.preventDefault();const a=$('#nav .tr a');if(a)a.click();});
// Tasten: übliche Kürzel zuerst. Cmd/Ctrl+F bleibt die Suche des Browsers im Text, Cmd/Ctrl+K sucht in der ganzen Bibel.
const TASTEN=()=>[['Überall',[[[CMD+'K','/'],'Suchen: Stelle, Wort, Mensch oder Ort'],[[CMD+'F'],'Auf dieser Seite suchen (Browser)'],[['←','→'],'Zurück und weiter, auch ins nächste Buch'],[['Esc','⌥↑'.replace('⌥',CMD==='⌘'?'⌥':'Alt+')],'Eine Ebene höher oder schliessen'],[[CMD==='⌘'?'⌥↓':'Alt+↓'],'Eine Ebene tiefer'],[['E'],'Einstellungen'],[['?'],'Diese Übersicht']]],['Beim Lesen und beim Vers',[[['W'],'Wege in diesen Abschnitt'],[['K'],'Kontext ein- und ausblenden'],[['N'],'Notizen'],[['V'],'Vorlesen und anhalten']]],['Reisen, Pläne und Gebiete',[[['Leertaste'],'Abspielen und anhalten'],[['←','→'],'Ein Schritt zurück oder weiter'],[['Home','End'],'Zum Anfang, zum Schluss']]],['In einem Weg',[[['1','2','3'],'Antwort wählen'],[['Enter','→'],'Weiter'],[['←'],'Zurück'],[['Esc'],'Weg verlassen']]],['Stammbaum und Karte',[[['Leertaste'],'Stammbaum: Fahrt starten und anhalten'],[['↑','↓'],'Bei einem Menschen: zu den Eltern, zu den Kindern'],[['+','−'],'Karte näher und weiter weg'],[['Umschalt+←','Umschalt+→'],'Karte verschieben, wenn sie angewählt ist'],[['H'],'Karte: heutige Länder und Städte']]]];
function drawTasten(){$('#aa').close();const d=$('#tasten');d.innerHTML=`<div class="tkopf"><h2 tabindex="-1" autofocus>Tastenkürzel</h2><button class="ib" data-do="tastenzu" aria-label="Schliessen">${IC.zu}</button></div>${TASTEN().map(([h,L])=>`<h3>${h}</h3><dl>${L.map(([k,t])=>`<div><dt>${t}</dt><dd>${k.map(x=>`<kbd>${esc(x)}</kbd>`).join(' ')}</dd></div>`).join('')}</dl>`).join('')}`;if(!d.open)d.showModal();}
function tiefer(){const N=stufen(cur),i=N.findIndex((x,i)=>x&&x[0]&&(cur.z?i>0:i>cur.lv));if(i>0)location.hash=N[i][0];}
document.addEventListener('keydown',e=>{const k=e.key.length===1?e.key.toLowerCase():e.key;
  if(e.target.closest&&e.target.closest('.wf')&&wfTaste(e))return;
  if((e.metaKey||e.ctrlKey)&&!e.altKey&&!e.shiftKey&&k==='k'){e.preventDefault();const o=$('dialog[open]');if(o)o.close();if(!o||o.id!=='nav'){openNav();$('#nav input').focus();}return;}
  if($('#nav').open&&(k==='ArrowDown'||k==='ArrowUp')){const L=$$('#nav .tr a');if(!L.length)return;e.preventDefault();const i=L.indexOf(document.activeElement)+(k==='ArrowDown'?1:-1);i<0?$('#nav input').focus():L[Math.min(i,L.length-1)].focus();return;}
  if(e.target.matches('input,textarea,select')||$('dialog[open]')||e.metaKey||e.ctrlKey)return;
  if(e.altKey){if(k==='ArrowUp'&&(cur.lv||cur.z)){e.preventDefault();location.hash=up(cur);}else if(k==='ArrowDown'){e.preventDefault();tiefer();}return;}
  const [a,z]=neighbours(cur);
  if(cur.z==='menschen'&&cur.id&&!cur.alle&&(k==='ArrowUp'||k==='ArrowDown')){const p=mensch(cur.id),K2=kinderVon(cur.id),n=k==='ArrowUp'?(p.v[0]||[p.m])[0]:K2.find(x=>linie().has(x))||K2[0];if(n){e.preventDefault();RT=k==='ArrowUp'?'hoch':'tief';location.hash='#/menschen/'+n;}return;}
  if(k===' '&&!e.target.closest('button,summary')&&(spielbar(cur)||$('.reise'))){e.preventDefault();if(!e.repeat)spielbar(cur)?spielUm():fahrt(!R.fahrt);return;}
  if((k==='Home'||k==='End')&&spielbar(cur)){e.preventDefault();location.hash=(k==='Home'?ersterSchritt:letzterSchritt)(cur);return;}
  if(k==='ArrowLeft'&&a)location.hash=a.h;else if(k==='ArrowRight'&&z)location.hash=z.h;else if(k==='Escape')SEL?clearSel():blatt&&!wide.matches?setCtx(false):(cur.lv||cur.z)&&(location.hash=up(cur));
  else if(k==='/'){e.preventDefault();openNav();$('#nav input').focus();}else if(k==='?')drawTasten();else if(k==='e'||k==='a')TU.aa();else if(k==='h'&&cur.z==='orte')TU.heute();
  else if(cur.lv>3&&k==='w')wegeBlatt();else if(cur.lv>3&&k==='k')setCtx(!ctxOn());else if(cur.lv>3&&k==='v')raPause();else if(cur.lv>3&&k==='n'){if(ctxOn()&&CTX.tab==='notizen')setCtx(false);else{CTX.tab='notizen';setCtx(true);}}});
// Hinweise: Name und Taste, sobald die Maus kurz stehen bleibt oder die Tastatur darauf steht. Mit dem Finger erscheinen sie nicht.
{const T=$('#tip');let t=0,an=null;
  const zu=()=>{clearTimeout(t);an=null;T.classList.remove('an');};
  const auf=(x,w)=>{if(an===x)return;const offen=T.classList.contains('an');zu();an=x;t=setTimeout(()=>{if(!x.isConnected)return zu();T.innerHTML=`${esc(x.dataset.tip)}${x.dataset.taste?`<kbd>${esc(x.dataset.taste)}</kbd>`:''}`;const r=x.getBoundingClientRect(),b=T.offsetWidth,h=T.offsetHeight,u=r.bottom+8+h<innerHeight-4;T.style.left=Math.max(8,Math.min(innerWidth-b-8,r.left+r.width/2-b/2))+'px';T.style.top=(u?r.bottom+8:r.top-h-8)+'px';T.classList.add('an');},offen?0:w);};
  document.addEventListener('pointerover',e=>{if(e.pointerType!=='mouse')return;const x=e.target.closest('[data-tip]');x?auf(x,350):zu();});
  document.addEventListener('focusin',e=>{const x=e.target.closest('[data-tip]');x&&x.matches(':focus-visible')?auf(x,0):zu();});
  for(const n of ['pointerdown','keydown','scroll'])addEventListener(n,zu,{capture:true,passive:true});}
// Blatt ziehen: am Kopf mit Finger oder Maus; im Inhalt mit dem Finger, sobald er ganz oben steht. Losgelassen rastet es ein: zu, klein, halb, voll.
{const c=$('#ctx');let Y=null,H=0,zug=false,L=[],ziel=false;
  const an=(y,t)=>{Y=y;H=c.offsetHeight;zug=false;L=[[t,y]];};   // t: wann der Finger dort war (timeStamp), nicht wann wir dazu kommen; sonst ist auf einem ausgelasteten Gerät jeder Schwung zu langsam
  const mit=(y,t)=>{if(!zug){zug=true;W.classList.add('zieht');}W.style.setProperty('--bh',Math.max(0,H-(y-Y))+'px');L.push([t,y]);L=L.filter(l=>t-l[0]<120);};
  const los=e=>{if(Y==null)return;Y=null;if(!zug)return;zug=false;ziel=true;setTimeout(()=>ziel=false,60);
    const t=e.timeStamp;L=L.filter(l=>t-l[0]<120);if(!L.length)L=[[t,0]];   // Schwung zählt nur, wenn der Finger beim Loslassen noch in Bewegung war
    const h=c.offsetHeight,H4=[0,84,innerHeight*.52,innerHeight-116],a=L[0],z=L[L.length-1],v=z[0]>a[0]?(z[1]-a[1])/(z[0]-a[0]):0;   // Höhe je Stufe
    const nah=H4.map(x=>Math.abs(x-h)).reduce((m,x,i,A)=>x<A[m]?i:m,0),i=v>.35?H4.reduce((m,x,i)=>x<h-20?i:m,0):v<-.35?Math.max(1,H4.findIndex(x=>x>h+20)):nah;
    setBlatt(STUFEN[i<0||i>3?3:i===0&&v<=.35&&h>42?1:i]);};
  c.addEventListener('pointerdown',e=>{if(!wide.matches&&e.isPrimary&&e.button===0&&e.target.closest('.kopf'))an(e.clientY,e.timeStamp);});
  c.addEventListener('pointermove',e=>{if(Y==null||e.pointerType==='touch'&&!e.target.closest('.kopf')&&!c.hasPointerCapture(e.pointerId))return;if(!zug&&Math.abs(e.clientY-Y)<6)return;if(!zug)c.setPointerCapture(e.pointerId);mit(e.clientY,e.timeStamp);});
  c.addEventListener('pointerup',los);c.addEventListener('pointercancel',e=>{if(e.target.closest('.kopf')||zug&&c.hasPointerCapture(e.pointerId))los(e);});
  c.addEventListener('click',e=>{if(ziel){e.stopPropagation();e.preventDefault();}},true);
  let S=null;   // Auch am Kopf die Bewegung abfangen: Sonst hält Chrome einen schnellen Wisch für einen auslaufenden Schwung und verschluckt den nächsten Tipp
  c.addEventListener('touchstart',e=>{S=!wide.matches&&e.touches.length===1&&!e.target.closest('.kopf,textarea,input')&&c.scrollTop<=0?[e.touches[0].clientX,e.touches[0].clientY]:null;},{passive:true});
  c.addEventListener('touchmove',e=>{if(!S){if(zug&&e.cancelable)e.preventDefault();return;}const x=e.touches[0].clientX-S[0],y=e.touches[0].clientY-S[1];if(Y==null){if(y<=0||Math.abs(x)>y){S=null;return;}an(S[1],e.timeStamp);}e.preventDefault();mit(e.touches[0].clientY,e.timeStamp);},{passive:false});
  for(const n of ['touchend','touchcancel'])c.addEventListener(n,e=>{if(S){S=null;los(e);}});
  let D=0;$('#dock').addEventListener('touchstart',e=>{D=e.touches[0].clientY;},{passive:true});   // von den Werkzeugen nach oben wischen öffnet das Blatt
  $('#dock').addEventListener('touchend',e=>{if(cur.lv>3&&!blatt&&D-e.changedTouches[0].clientY>30){e.preventDefault();setCtx(true);}});}
for(const n of ['wheel','touchstart','keydown'])addEventListener(n,e=>{if(R.fahrt&&e.key!==' '&&(n==='wheel'||!(e.target.closest&&e.target.closest('#gp'))))fahrt(false);},{passive:true});   // wer selbst scrollt, übernimmt
// Tafel unten bei Menschen und Orten: am Kopf nach oben oder unten wischen klappt sie auf und zu
{let y0=null;document.addEventListener('touchstart',e=>{const k=e.target.closest('#gp .gk,#op .gk');y0=k&&!wide.matches?e.touches[0].clientY:null;},{passive:true});
  document.addEventListener('touchend',e=>{if(y0==null)return;const d=e.changedTouches[0].clientY-y0,g=e.target.closest('#gp,#op');y0=null;if(!g||Math.abs(d)<30||(d<0)===g.classList.contains('offen'))return;e.preventDefault();TU[g.id==='gp'?d>0?'gpzu':'gpauf':'opum']();},{passive:false});}
let T0=null;   // Vers: seitwärts wischen blättert
document.addEventListener('touchstart',e=>{T0=e.touches.length===1&&(cur.lv>4||cur.z==='menschen'&&cur.id&&!e.target.closest('.meilen'))&&!SEL&&e.target.closest('main')?[e.touches[0].clientX,e.touches[0].clientY]:null;},{passive:true});
document.addEventListener('touchend',e=>{if(!T0)return;const x=e.changedTouches[0].clientX-T0[0],y=e.changedTouches[0].clientY-T0[1];T0=null;if(Math.abs(x)<70||Math.abs(x)<2*Math.abs(y)||!(getSelection()||{isCollapsed:true}).isCollapsed)return;const n=neighbours(cur)[x<0?1:0];if(n)location.hash=n.h;},{passive:true});
$('#main').innerHTML=ladeBuch('Seite');
{const m=location.hash.match(/^#\/([1-3A-Z][A-Z]{2})\/\d/),n=m&&SL+m[1];if(n&&fassung(n))load(n).catch(()=>{});}   // wer an einer Stelle einsteigt, wartet nicht zuerst auf das Verzeichnis
verzeichnis().then(()=>show(true),()=>{$('#main').innerHTML=`<p class="fehl tief">Level Bible lässt sich gerade nicht laden. <button class="kn2" onclick="location.reload()">Nochmals versuchen</button></p>`;}).then(offStart);
