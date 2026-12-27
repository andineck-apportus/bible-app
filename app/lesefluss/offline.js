// ------------------------------------------------------------------ Offline lesen (docs/PAKETE.md)
// Besuchtes behält der Browser von selbst (sw.js). Ganze Sprachen lädt man in den Einstellungen auf Wunsch: Lesetext, dazu Kontext, dazu Urtext.
// Was gewünscht ist, steht in «offline» (mem); ob es da ist, sagt immer der Speicher selbst, denn der Browser darf ihn räumen.
const STUFE=[['text','Lesetext','Alle Bücher, die es in dieser Sprache gibt'],['kontext','Kontext','Aufbau, Damals, Verweise, Verstehen, Karten'],['urtext','Urtext','Wort für Wort, Lesarten, Handschriften']];
const OFF={liste:null,lauf:null,neu:false,fehler:''};
const kannOffline=()=>'serviceWorker' in navigator&&'caches' in window;
const adr=n=>new URL(n+(n.startsWith('fonts/')?'':'.json.gz')+'?v='+fassung(n),document.baseURI).href;
const speicher=n=>caches.open(DATEN.speicher+n);
const paketName=u=>{const p=new URL(u),b=new URL('./',document.baseURI).pathname;return p.pathname.slice(b.length).replace(/\.json\.gz$/,'');};
const wunsch=()=>mem.get('offline',{});
const menge=n=>n<1e6?`${Math.max(1,Math.round(n/1e3))}\u00a0kB`:`${(n/1e6).toFixed(1).replace('.',',')}\u00a0MB`;
function gruppen(l,st){   // welche Pakete zu einer Stufe gehören; eine neue Sprache braucht hier nichts
  const V=Object.keys(VERSION),p=`l/${l}/`,B=V.filter(n=>n.startsWith(p)&&n.split('/').length===3).map(n=>n.slice(p.length)).filter(b=>b!=='common'),schrift=gr=>V.filter(n=>n.startsWith('fonts/')&&/greek/.test(n)===gr),je=a=>[`${a}/`,`${p}${a}/`].flatMap(x=>B.map(b=>x+b)).filter(n=>VERSION[n]);
  return st==='text'?[p+'common',...B.map(b=>p+b),...schrift(false)]:st==='kontext'?[...je('k'),...V.filter(n=>n.startsWith('w/'))]:[...je('u'),...B.map(b=>'n/'+b).filter(n=>VERSION[n]),...schrift(true)];}
const inhalt=(l,st)=>gruppen(l,st).flatMap(g=>{const x=OFF.liste[g];return typeof x==='number'?[[g,x]]:Object.entries(x||{}).map(([c,n])=>[`${g}.${c}`,n]);});
const gewuenscht=()=>Object.entries(wunsch()).flatMap(([l,S])=>S.flatMap(st=>gruppen(l,st)));
const stand=()=>{let h=0;for(const c of gewuenscht().sort().map(g=>g+VERSION[g]).join())h=h*31+c.codePointAt(0)|0;return h;};   // ändert sich, sobald eines der gewünschten Pakete eine neue Fassung hat
async function lager(){const out={da:new Set(),name:new Set()};for(const n of ['offline','gelesen','nc'])for(const q of await (await speicher(n)).keys()){out.da.add(q.url);out.name.add(paketName(q.url));}return out;}
// Aufräumen: Ist die neue Fassung da, geht die frühere; was es nicht mehr gibt, geht auch. Ohne neue Fassung bleibt die frühere als Reserve ohne Netz.
async function raeumen(){const L=[];for(const n of ['offline','gelesen','nc']){const c=await speicher(n);for(const q of await c.keys())L.push({c,q,p:paketName(q.url)});}
  const da=new Set();for(const x of L)if(!da.has(x.p)&&fassung(x.p)&&x.q.url===adr(x.p)){da.add(x.p);x.bleibt=true;}
  for(const x of L)if(!x.bleibt&&(da.has(x.p)||!fassung(x.p)))await x.c.delete(x.q);}
async function offListe(){if(!OFF.liste)OFF.liste=await load('o/pakete');return OFF.liste;}

function offlineHtml(){return kannOffline()?`<p class="leise">Was du gelesen hast, bleibt auf diesem Gerät und geht auch ohne Internet. Hier lädst du ganze Sprachen im Voraus. Von selbst lädt nichts. Bilder und Filme von BibleProject brauchen immer Internet.</p><div id="offl" aria-live="polite"></div>`:'<p class="leise">Dieser Browser kann nicht offline lesen.</p>';}
let offT=0;
async function offZeig(){const e=$('#offl');if(!e)return;const t=++offT;let h='';
  try{await offListe();const H=await lager(),W=wunsch(),zahl=L=>L.reduce((n,x)=>n+x[1],0);
    for(const {id:l,name} of SPRACHEN){h+=`<h3>${esc(name)}</h3>`;
      for(const [st,n,was] of STUFE){const L=inhalt(l,st),fehlt=L.filter(x=>!H.da.has(adr(x[0]))),will=(W[l]||[]).includes(st),lauf=OFF.lauf&&will&&fehlt.length,alt=fehlt.some(x=>H.name.has(x[0])),mehr=st==='text'&&(W[l]||[]).length>1;
        const u=lauf?'Wird geladen …':!will?`${was} · ${menge(zahl(L))}`:!fehlt.length?`Auf diesem Gerät · ${menge(zahl(L))}`:alt?`Neue Fassung bereit · ${menge(zahl(fehlt))}`:`Noch nicht vollständig · ${menge(zahl(fehlt))} fehlen`;
        const k=(a,t)=>`<button class="kn2" data-off="${a}:${l}:${st}" aria-label="${n} ${esc(name)}: ${t}"${OFF.lauf?' disabled':''}>${t}</button>`;
        h+=`<div class="z off${will&&fehlt.length&&!lauf?' neu':''}"><span>${n}<small>${u}</small></span><span class="offk">${will?(fehlt.length&&!lauf?k('mehr',alt?'Erneuern':'Fertig laden'):'')+k('weg',mehr?'Alles entfernen':'Entfernen'):k('mehr','Laden')}</span></div>`;}}
    const g=(await (await speicher('gelesen')).keys()).length;
    h+=`<div class="z off"><span>Zuletzt Gelesenes<small>${g?'Bleibt von selbst auf diesem Gerät':'Noch nichts gespeichert'}</small></span><span class="offk"><button class="kn2" data-off="leeren"${g&&!OFF.lauf?'':' disabled'}>Leeren</button></span></div>`;
  }catch(x){h='<p class="leise">Die Liste lässt sich gerade nicht laden. Was schon auf diesem Gerät ist, kannst du trotzdem lesen.</p>';}
  if(t!==offT||!e.isConnected)return;
  e.innerHTML=(OFF.lauf?'<div class="offl"><progress max="1" value="0" aria-label="Fortschritt"></progress><p class="leise"></p><button class="kn2" data-off="halt">Anhalten</button></div>':OFF.fehler?`<p class="offf">${OFF.fehler}</p>`:'')+h;offTakt();}
function offTakt(){const e=$('#offl .offl'),l=OFF.lauf;if(!e||!l)return;$('progress',e).value=l.soll?l.da/l.soll:0;const t=`${menge(l.da)} von ${menge(l.soll)}`,p=$('p',e);if(p.textContent!==t)p.textContent=t;}
async function offLaden(l,st){const W=wunsch(),S=new Set([...(W[l]||[]),'text',st]);W[l]=STUFE.map(x=>x[0]).filter(x=>S.has(x));mem.set('offline',W);await offHolen();}
// Holt alles Gewünschte, was fehlt. Bricht es ab, bleibt das Geladene; «Fertig laden» holt nur den Rest.
async function offHolen(){if(OFF.lauf)return;OFF.fehler='';const ab=new AbortController();OFF.lauf={da:0,soll:0,ab};
  try{await offListe();const H=await lager(),L=[...new Map(Object.entries(wunsch()).flatMap(([l,S])=>S.flatMap(st=>inhalt(l,st)))).entries()],fehlt=L.filter(x=>!H.da.has(adr(x[0])));
    OFF.lauf.soll=fehlt.reduce((n,x)=>n+x[1],0);offZeig();
    const platz=navigator.storage&&navigator.storage.estimate?await navigator.storage.estimate():{};if(platz.quota&&platz.quota-platz.usage<OFF.lauf.soll*1.2)throw new DOMException('','QuotaExceededError');
    if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{});   // bittet den Browser, den Speicher nicht von selbst zu räumen
    const O=await speicher('offline'),N=await speicher('nc'),G=await speicher('gelesen');
    for(const [n] of L)if(H.da.has(adr(n))&&!n.startsWith('n/')){const r=await G.match(adr(n));if(r){await O.put(adr(n),r);await G.delete(adr(n));}}   // schon gelesen: nur umlegen
    await seiteSichern();
    const eine=async()=>{for(let x;x=fehlt.shift();){const u=adr(x[0]),r=await fetch(u,{signal:ab.signal,headers:{'x-offline':'1'}});if(!r.ok)throw new Error(u+' '+r.status);await (x[0].startsWith('n/')?N:O).put(u,r);OFF.lauf.da+=x[1];offTakt();}};
    await Promise.all(Array.from({length:6},eine));await raeumen();mem.set('offlinestand',stand());toast('Jetzt auch ohne Internet lesbar');
  }catch(x){if(!ab.signal.aborted)OFF.fehler=x.name==='QuotaExceededError'?'Auf diesem Gerät ist zu wenig Platz frei. Was schon geladen ist, bleibt.':'Das Laden ist abgebrochen. Was schon geladen ist, bleibt; den Rest kannst du später holen.';ab.abort();}
  OFF.lauf=null;offPruefen();offZeig();}
async function offWeg(l,st){const W=wunsch();W[l]=st==='text'?[]:(W[l]||[]).filter(x=>x!==st);if(!W[l].length)delete W[l];mem.set('offline',W);mem.set('offlinestand',stand());
  const G=new Set(gewuenscht());for(const n of ['offline','nc']){const c=await speicher(n);for(const q of await c.keys())if(!G.has(paketName(q.url).replace(/\.\d+$/,'')))await c.delete(q);}
  offPruefen();offZeig();toast('Von diesem Gerät entfernt');}
async function offTipp(a){const [w,l,st]=a.split(':');if(w==='halt'){OFF.lauf&&OFF.lauf.ab.abort();return;}if(OFF.lauf)return;
  if(w==='mehr')await offLaden(l,st);else if(w==='weg')await offWeg(l,st);else if(w==='leeren'){const c=await speicher('gelesen');for(const q of await c.keys())if(!paketName(q.url).startsWith('fonts/'))await c.delete(q);offZeig();toast('Zuletzt Gelesenes entfernt');}}
function offPruefen(){const alt=OFF.neu;OFF.neu=kannOffline()&&Object.keys(wunsch()).length>0&&mem.get('offlinestand',null)!==stand();if(OFF.neu!==alt&&$('#bar').innerHTML)chrome();}   // Punkt am Zahnrad: für Geladenes liegt eine neue Fassung bereit
// Beim ersten Besuch hat die Seite schon geladen, bevor der Dienst da war: Er übernimmt sie und ihre Pakete, ohne sie nochmals aus dem Netz zu holen (Zwischenspeicher des Browsers)
async function seiteSichern(){const c=await speicher('seite'),b=new URL('./',document.baseURI).href;const r=await fetch(b,{headers:{'x-offline':'1'}});if(r.ok)await c.put(b,r);}
async function besuchtSichern(){const H=await lager(),b=new URL('./',document.baseURI).href;await seiteSichern();
  for(const u of new Set(performance.getEntriesByType('resource').map(x=>x.name)))if(u.startsWith(b)&&/\?v=\w+$/.test(u)&&!H.da.has(u)){const r=await fetch(u,{headers:{'x-offline':'1'}});if(r.ok)await (await speicher(paketName(u).startsWith('n/')?'nc':'gelesen')).put(u,r);}}
function offStart(){if(!kannOffline())return;const S=navigator.serviceWorker;offPruefen();
  if(!S.controller)S.addEventListener('controllerchange',()=>besuchtSichern().catch(()=>{}),{once:true});
  S.register('sw.js').then(()=>raeumen()).catch(()=>{});}
