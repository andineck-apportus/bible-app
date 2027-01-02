'use strict';
// Menschen, Orte und Zeit: Kontext «Damals» und «Verweise», dazu die Zugänge #/menschen, #/orte und #/zeit.
// Daten: w/welt (für alle) aus scripts/lesefluss_welt.py; Menschen je Vers und Hintergrund zum Buch: k/<BUCH>.0. Hilfen ($, esc, rich …) stehen in seite.js.
const welt=()=>PACK['w/welt'];
// Menschen nach Zeiten: Daten, Skript und Gestaltung liegen zusammen in w/zeiten (zeiten.js, zeiten.css) und kommen erst, wenn man die Ansicht öffnet
const zeiten=()=>{const Z=PACK['w/zeiten'];if(!Z||!welt())return null;if(!Z.an){const s=document.createElement('style');s.textContent=Z.css;document.head.append(s);Z.an=new Function('Z',Z.js)(Z);}return Z.an;};
// Die übrigen Menschen mit Namen (namen.js): Daten und Skript liegen in w/namen und kommen erst, wenn jemand sie braucht
const nliste=()=>{const N=PACK['w/namen'];if(!N||!welt())return null;if(!N.an)N.an=new Function('N',N.js)(N);return N.an;};
const mensch=id=>welt().p[id]||(PACK['w/namen']||{p:{}}).p[id],epoche=id=>welt().z.find(e=>e.id===id);
const zeitName=id=>{const p=mensch(id);return p.e?epoche(p.e).kurz:welt().zo[p.z][0];};   // die Epoche oder der Grund, warum es keine gibt (epochen.json, ohne_zeit)
const jahr=j=>j<0?`${-j} v. Chr.`:`${j} n. Chr.`,jahre=e=>e.von==null?'ohne Jahreszahlen':`um ${e.von<0&&e.bis<0?-e.von:jahr(e.von)} bis ${jahr(e.bis)}`;
const epocheVon=b=>welt().z.find(e=>e.b.some(x=>x[0]===b));
const PFEIL={auf:'<path d="M12 19V5M6 11l6-6 6 6"/>',ab:'<path d="M12 5v14M6 13l6 6 6-6"/>'};

// ------------------------------------------------------------------ Kontext: Damals
const versKey=(b,k)=>`${b}.${k.c}.${k.v}`;
function menschenIn(b,ks){const P=(PACK[KB(b)]||{}).p||{},n=new Map();for(const k of ks)for(const id of P[versKey(b,k)]||[])n.set(id,(n.get(id)||0)+1);return [...n].sort((x,y)=>y[1]-x[1]).map(x=>x[0]);}
// Lange Namenslisten (1Chr 1–9, Esr 2, Neh 7) überfluten den Kontext nicht: Die übrigen Namen stehen zugeklappt darunter, beim Vers offen, wenn es wenige sind
function weitereNamen(b,ks,k){const Z=(PACK[KB(b)]||{}).n||{},L=ks.map(q=>versKey(b,q)).filter(r=>Z[r]),n=L.reduce((s,r)=>s+Z[r],0);
  return n?`<section class="teil"><details class="bl wn" data-wn="${L.join(' ')}"${k&&n<7?' open':''}><summary>${k?'Weitere Namen in diesem Vers':'Weitere Namen in diesem Abschnitt'}</summary><div class="wni"></div></details></section>`:'';}
function namenFuell(d){const i=$('.wni',d);if(!d.open||!i||i.dataset.da)return;if(!i.firstChild)i.innerHTML=ladeBuch('Die Namen');load('w/namen').then(()=>{if(d.isConnected){i.dataset.da=1;i.innerHTML=nliste().zeig(nliste().inVersen(d.dataset.wn.split(' ')));}}).catch(()=>{if(d.isConnected)i.innerHTML=fehlHtml('Die Namen');});}
document.addEventListener('toggle',e=>{if(e.target.dataset&&e.target.dataset.wn)namenFuell(e.target);},true);
// Orte: genannte (OpenBible.info) und Schauplätze, deren Name im Vers nicht fällt (sv); solche ohne bekannte Lage (Eden, die Wohnung in der Wüste) stehen nicht auf der Karte
function orteAlle(b,ks){const o=welt().o,s=new Set();for(const k of ks)for(const V of [o.verse,o.sv])for(const [v,i] of V[`${b}.${k.c}`]||[])if(v===k.v)s.add(i);return [...s];}
const orteIn=(b,ks)=>orteAlle(b,ks).filter(i=>i<welt().o.orte.length),orteOhne=(b,ks)=>orteAlle(b,ks).map(i=>welt().o.ol[i-welt().o.orte.length]).filter(Boolean);
const ortOhne=x=>`<details class="pe" name="oe"><summary><b>${esc(x.n)}</b><span>nicht auf der Karte</span></summary><div class="in"><p>${rich(x.t)}</p></div></details>`;
const hgHtml=(x,open,aus)=>det(x.topic,paras(x.text)+(x.uncertain?`<p class="leise">Unsicher: ${rich(x.uncertain)}</p>`:'')+(aus?`<p class="leise">Steht bei der Parallelstelle ${rich(`[[${aus}]]`)}.</p>`:'')+((x.sources||[]).length?`<p class="leise">Quellen: ${esc(plain(x.sources.map(q=>typeof q==='string'?q:q.title||'').filter(Boolean).join('; ')))}</p>`:''),open);
const teil=(h,x)=>x?`<section class="teil"><h2>${h}</h2>${x}</section>`:'';
const verwandt=p=>{const W=welt().p,q=[...p.v.map(v=>[v[0],W[v[0]].g==='w'?'Mutter':'Vater',v[1]]),...(p.m?[[p.m,'Mutter','']]:[]),...p.p.map(x=>[x,W[x].g==='w'?'Frau':'Mann',''])];
  return q.slice(0,5).map(([id,r,s])=>`<a href="#/menschen/${id}"><small>${r}${s==='Mt'?' (Matthäus)':s==='Lk'?' (Lukas)':''}</small>${esc(W[id].n)}</a>`).join('');};
function menschZeile(id){const p=mensch(id);return `<details class="pe" name="pe"><summary><b>${esc(p.n)}</b><span>${esc(zeitName(id))}</span></summary><div class="in"><p>${rich(p.t)}</p><div class="verw">${verwandt(p)}</div><p><a class="kn2" href="#/menschen/${id}">${IC.baum}${familie(id).some?'Im Stammbaum':p.a?'Mehr dazu':'Mehr zur Person'}</a></p></div></details>`;}
const einmal=L=>L.filter((x,i)=>L.findIndex(y=>y.id===x.id)===i);   // eine Worterklärung steht bei jedem Vers mit dem Wort, im Abschnitt nur einmal
function damalsHtml(s,k){
  if(!welt())return ladeBuch('Der Hintergrund');
  const b=s.book,B=KON(s),ks=versesOf(s),e=epocheVon(b),im=(x,c,v)=>x.chapter===`${b}.${c}`&&x.from<=v&&x.to>=v;
  const da=(B.bg||[]).filter(x=>ks.some(q=>im(x,q.c,q.v))),alle=einmal(da),hier=k?einmal(da.filter(x=>im(x,k.c,k.v)&&!x.wide)):[],rest=alle.filter(x=>!hier.some(y=>y.id===x.id)),fremd=(B.x||{})[s.id]||[];
  const kap=Array.from({length:BOOK[b].verses_per_chapter[s.c0-1]},(_,i)=>({c:s.c0,v:i+1}));   // nennt der Abschnitt niemanden beim Namen, hilft das Kapitel
  let ps=[...new Set([...menschenIn(b,ks),...((B.pa||{})[s.id]||[])])],os=orteIn(b,ks),oz=orteOhne(b,ks),pk=!ps.length,ok=!os.length&&!oz.length;if(pk)ps=menschenIn(b,kap);if(ok){os=orteIn(b,kap);oz=orteOhne(b,kap);}
  const pv=k?menschenIn(b,[k]):[],ov=k?orteIn(b,[k]):[],n=hier.length+rest.length+fremd.length;
  return `<div class="st">${e?`<a class="zz" href="#/zeit/${e.id}"><span class="zb">${welt().z.map(x=>`<i${x===e?' class="on"':''}></i>`).join('')}</span><b>${esc(e.kurz)}</b><span>${jahre(e)}</span></a>`:''}`+
    teil(k?'Zu diesem Vers':'Zu diesem Abschnitt',(k?hier:rest).map((x,i)=>hgHtml(x,!i)).join(''))+teil('Zum Abschnitt',k?rest.map((x,i)=>hgHtml(x,!i&&!hier.length)).join(''):'')+teil('Aus der Parallelstelle',fremd.map((x,i)=>hgHtml(x,!i&&!alle.length,x.aus)).join(''))+
    (L=>L.length?teil(L.length>1?'Pläne':'Plan',`<div class="bzl">${L.map(planZeile).join('')}</div>`):'')(bauZu(b,ks,k))+
    (L=>L.length?teil(L.length>1?'Sprachen an dieser Stelle':'Sprache an dieser Stelle',L.map(h=>`<p class="sph"><strong>${k?'':esc(refText(h.r))+' · '}${esc(h.n)}</strong> ${esc(h.t)} <small class="sps">${h.s.map(x=>sprachPunkt(x)).join('')}</small></p>`).join('')):'')(sprachBeiStelle(b,k?[k]:ks))+
    (e?teil('Was war das für eine Zeit?',zeitText(e,!n)):'')+
    teil(pv.length?'Wer in diesem Vers vorkommt':pk?`Wer in Kapitel ${s.c0} vorkommt`:'Wer in diesem Abschnitt vorkommt',(pv.length?pv:ps).slice(0,14).map(menschZeile).join(''))+
    (pv.length&&ps.length>pv.length?teil('Im selben Abschnitt',ps.filter(x=>!pv.includes(x)).slice(0,14).map(menschZeile).join('')):'')+(k&&weitereNamen(b,[k],k)||weitereNamen(b,ks))+
    teil(ok?`Orte in Kapitel ${s.c0}`:'Orte',(os.length?karteKlein(os,ov):'')+oz.map(ortOhne).join(''))+teil(`Zum Buch ${esc(BOOK[b].de)}`,((PACK[KB(b)]||{}).b||[]).map(x=>hgHtml(x)).join(''))+'</div>';
}
function zeitText(e,open){const z=(h,t)=>t?`<div><dt>${h}</dt><dd>${rich(t)}</dd></div>`:'';
  const sk=sprachKurz(e),T=z('Was geschah',e.welt)+z('Wie man lebte',e.alltag)+(sk?`<div><dt>Was man sprach</dt><dd>${sk}</dd></div>`:''),O=z('Was unsicher ist',e.offen);return `<dl class="zt">${T}</dl>${det('Was unsicher ist',e.offen?`<p>${rich(e.offen)}</p>`:'')}`;}

// ------------------------------------------------------------------ Kontext: Verweise (Parallelstellen, Zitate, Querverweise)
const ART={quotation:'Zitat',allusion:'Anspielung',same_event:'Gleiches Ereignis',background:'Hintergrund',thematic:'Gleiches Thema',motif:'Gleiches Motiv',canonical_context:'Zusammenhang'};
const art=k=>ART[k]||(k.startsWith('parallel')?'Parallelstelle':'Verwandt');
function verweiseVon(s,k,max=10){
  const B=KON(s),rel=(B.relations||[]).filter(x=>x.from===s.id||x.from===s.unit).map(x=>({r:x.to,a:art(x.kind),n:0})),seen=new Set(rel.map(x=>x.r)),X=new Map();
  for(const q of k?[k]:versesOf(s))for(const [r,n] of (B.xref||{})[versKey(s.book,q)]||[])if(!seen.has(r)&&(!X.has(r)||X.get(r).n<n))X.set(r,{r,a:k?'':`zu ${q.c},${q.v}`,n});
  const zahl=r=>{const [a,z]=r.split('-').map(pt);return [a.b,a.c*1000+(a.v||0),(z||a).c*1000+((z||a).v||999)];},belegt=[[s.book,s.c0*1000+s.v0,s.c2*1000+s.v2],...rel.map(x=>zahl(x.r))];   // die eigene Stelle und Überschneidungen weglassen
  const les=x=>{const p=pt(x.r.split('-')[0]);return BOOK[p.b]&&hasText(p.b)?1:0;},L=[];
  for(const x of [...X.values()].sort((a,b)=>(k?0:les(b)-les(a))||b.n-a.n)){const q=zahl(x.r);if(belegt.some(e=>e[0]===q[0]&&e[1]<=q[2]&&q[1]<=e[2]))continue;belegt.push(q);L.push(x);if(L.length>=(k?12:max))break;}
  return [rel,L];
}
function stelleText(r){const [a,z]=r.split('-'),p=pt(a),q=pt(z||a);if(!p.v||!PACK[SL+p.b])return '';let t='',c=p.c,v=p.v;
  for(let i=0;i<4&&(c<q.c||c===q.c&&v<=q.v);i++){t+=(t?' ':'')+text(p.b,c,v);if(++v>BOOK[p.b].verses_per_chapter[c-1]){c++;v=1;}}return t.length>210?t.slice(0,t.lastIndexOf(' ',200))+' …':t;}
function verweiseHtml(s,k){
  const [rel,xr]=verweiseVon(s,k),da=x=>{const p=pt(x.r.split('-')[0]);return BOOK[p.b]&&hasText(p.b,p.c||null);},schon=new Set([...rel,...xr].map(x=>x.r)),nah=k?verweiseVon(s,null,40)[1].filter(x=>da(x)&&!schon.has(x.r)).slice(0,6):[];
  const fehlt=new Set([...rel,...xr,...nah].filter(da).map(x=>x.r.slice(0,3)).filter(b=>!PACK[SL+b]&&!FEHL[SL+b]));   // zum Mitlesen nur die Bücher, die hier auch dastehen
  if(fehlt.size){const key=$('#ctx').dataset.soll;Promise.allSettled([...fehlt].map(b=>load(SL+b))).then(r=>{if(r.some(x=>x.status==='fulfilled')&&$('#ctx').dataset.k===key)drawCtx();});}
  const zeile=x=>`<a class="vw" href="${refHref(x.r)}"><b>${esc(refText(x.r))}</b>${x.a?`<small>${esc(x.a)}</small>`:''}<span>${esc(stelleText(x.r))}</span></a>`;
  const ohne=[...rel,...xr].filter(x=>!da(x));
  return `<div class="st">${teil('Parallelen und Zitate',rel.filter(da).map(zeile).join(''))}${teil('Querverweise',xr.filter(da).map(zeile).join(''))}`+
    teil('Zum ganzen Abschnitt',nah.map(zeile).join(''))+teil('Noch ohne Bibeltext in der App',ohne.length?`<p class="vo">${ohne.map(x=>`<span>${esc(refText(x.r))}${x.a&&!x.a.startsWith('zu ')?` <small>${esc(x.a)}</small>`:''}</span>`).join('')}</p>`:'')+
    `<p class="leise" style="margin-top:22px">Querverweise: <a href="https://www.openbible.info/labs/cross-references/" target="_blank" rel="noopener">OpenBible.info</a> (CC BY), zuerst die mit den meisten Stimmen.</p></div>`;
}

// ------------------------------------------------------------------ Karte: ein Ausschnitt der Grundkarte, Punkte darüber
const kx=i=>{const o=welt().o,p=o.orte[i];return [(p[1]-o.lon0)*o.kx,(o.la1-p[2])*o.s];};
const ortName=(i,b,c)=>((welt().o.namen||{})[`${b}.${c}`]||{})[i]||welt().o.orte[i][0];
const karteSvg=(x,y,w,h,mehr='')=>{const o=welt().o,alle=o.alle||(o.alle=o.land.map(l=>l[1]).join(''));   // Küste unter dem Land, darauf (nur auf der grossen Karte) jedes Land für sich
  return `<svg viewBox="${x} ${y} ${w} ${h}" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false"><path class="ku" d="${alle}"/>${mehr?`<g class="ls">${o.land.map((l,i)=>`<path data-l="${i}" d="${l[1]}"/>`).join('')}</g>`:`<path class="lf" d="${alle}"/>`}${mehr?`<clipPath id="kueste"><path d="${ringe([welt().g.k])}"/></clipPath><g class="gbs" clip-path="url(#kueste)"></g>`:''}<path class="fl" d="${o.fl}"/><path class="se" d="${o.see}"/>${mehr}</svg>`;};
function karteKlein(L,jetzt){   // Orte des Abschnitts; die des Verses sind gefüllt
  const o=welt().o,In=L.filter(i=>{const [x,y]=kx(i);return x>0&&y>0&&x<o.w&&y<o.h;}),Q=In.map(kx);if(!Q.length)return `<p>${L.map(i=>esc(o.orte[i][0])).join(', ')}</p>`;
  const X=Q.map(q=>q[0]),Y=Q.map(q=>q[1]),A=1.45,cx=(Math.min(...X)+Math.max(...X))/2,cy=(Math.min(...Y)+Math.max(...Y))/2;let w=Math.max((Math.max(...X)-Math.min(...X))*1.5,(Math.max(...Y)-Math.min(...Y))*1.5*A,130),h=w/A;
  const x0=Math.min(Math.max(0,cx-w/2),Math.max(0,o.w-w)),y0=Math.min(Math.max(0,cy-h/2),Math.max(0,o.h-h));
  const nah=[],stadt=(K.stadt||(K.stadt=o.orte.map((_,i)=>i).filter(i=>o.orte[i][4]===0).map(i=>[i,Object.values(ortStellen()[i]||{}).reduce((n,x)=>n+x.length,0)]).sort((a,b)=>b[1]-a[1]).slice(0,120).map(x=>x[0])));   // Namen zur Orientierung
  const pz=(x,y)=>[(x-x0)/w*400,(y-y0)/h*276],frei=Q.map(q=>{const [x,y]=pz(...q);return [x-14,y-14,x+14,y+14];});
  for(const i of stadt){if(nah.length>4)break;if(In.includes(i))continue;const [x,y]=pz(...kx(i)),b=[x-6,y-10,x+o.orte[i][0].length*7+12,y+10];if(b[0]<4||b[1]<4||b[2]>396||b[3]>272||frei.some(q=>b[0]<q[2]&&b[2]>q[0]&&b[1]<q[3]&&b[3]>q[1]))continue;frei.push(b);nah.push(`<span class="on2" style="left:${(x/4).toFixed(2)}%;top:${(y/2.76).toFixed(2)}%">${esc(o.orte[i][0])}</span>`);}
  return `<div class="karte klein">${karteSvg(x0,y0,w,h)}${nah.join('')}${In.map((i,n)=>`<a class="op${jetzt.includes(i)?' on':''}" href="#/orte/${i}" style="left:${((Q[n][0]-x0)/w*100).toFixed(2)}%;top:${((Q[n][1]-y0)/h*100).toFixed(2)}%" aria-label="${esc(o.orte[i][0])}">${n+1}</a>`).join('')}</div>`+
    `<div class="ol">${In.map((i,n)=>{const T=o.t[i],u=o.orte[i][3]?'Lage unsicher':'';return T?`<details class="pe" name="oe"><summary><i>${n+1}</i><b>${esc(o.orte[i][0])}</b><span>${esc(u||lage(i))}</span></summary><div class="in"><p>${rich(T.t)}</p><p><a class="kn2" href="#/orte/${i}">Mehr zum Ort</a></p></div></details>`:`<a href="#/orte/${i}"><i>${n+1}</i><b>${esc(o.orte[i][0])}</b> <span>${esc(u||lage(i))}</span></a>`;}).join('')}</div>`;
}

// ------------------------------------------------------------------ Zugang Menschen: Stammbaum, den man hinauf und hinunter geht
let KIND=null,LINIE=null;
const MEILE=['adam','noah','abraham','jakob','david','serubbabel','jesus'];
function kinderVon(id){if(!KIND){KIND={};for(const [k,p] of Object.entries(welt().p))for(const e of new Set([...p.v.map(v=>v[0]),p.m].filter(Boolean)))(KIND[e]||(KIND[e]=[])).push(k);}return KIND[id]||[];}
function linie(){if(!LINIE){LINIE=new Set();const go=id=>{if(LINIE.has(id))return;LINIE.add(id);mensch(id).v.forEach(v=>go(v[0]));};go('jesus');}return LINIE;}
function familie(id){const p=mensch(id),k=kinderVon(id),g=[...new Set([...p.v.map(v=>v[0]),p.m].filter(Boolean).flatMap(kinderVon).concat(p.s))].filter(x=>x!==id);return {k,g,some:!!(k.length||g.length||p.v.length||p.m||p.p.length)};}
const nachfahren=(id,s=new Set())=>{for(const k of kinderVon(id))if(!s.has(k)){s.add(k);nachfahren(k,s);}return s;};
let ENTDECKT=null;const entdeckt=()=>ENTDECKT||(ENTDECKT=new Set(mem.get('entdeckt',[])));
// Mann oder Frau: das übliche Zeichen, klein vor dem Namen. Gott, Heiliger Geist, Gabriel, Satan, Gruppen (a: g) und Wesen (a: w) haben keines, Gruppen von Frauen schon.
const mw=id=>{const g=mensch(id).g,w=g==='w';return !g?'':`<svg class="mw ${w?'w':'m'}" viewBox="0 0 16 16" role="img" aria-label="${w?mensch(id).a?'Frauen':'Frau':'Mann'}">${w?'<circle cx="8" cy="5.500" r="4"/><path d="M8 9.500v5.500M5.300 12.400h5.400"/>':'<circle cx="6.300" cy="9.700" r="4"/><path d="M9.200 6.800 14 2M10 2h4v4"/>'}</svg>`;};
const stern='<i class="ln" title="In der Linie zu Jesus"></i>';
function karteMensch(id,rolle,pfeil,extra=''){const p=mensch(id);return `<a class="mc${entdeckt().has(id)?' da':''}" href="#/menschen/${id}"${rolle==='kind'?' data-rt="tief"':rolle?' data-rt="hoch"':' data-rt="seit"'}>${extra?`<small>${extra}</small>`:''}<b>${linie().has(id)?stern:''}${mw(id)}${esc(p.n)}</b>${pfeil?`<span>${pfeil}</span>`:''}</a>`;}
// Die Reise: von Adam bis Jesus durchscrollen. Zwischen David und Josef nennen Matthäus und Lukas verschiedene Vorfahren; dort laufen zwei Spuren.
const FEHLT_MT=['ahasja','joasch','amazja','jojakim'],R={id:'',spur:'mt',fest:0,y:0,offen:false,fahrt:0,ziel:''};
function kette(von,bis,q){const L=[bis];while(L[L.length-1]!==von){const v=mensch(L[L.length-1]).v;L.push((v.find(x=>x[1]===q)||v[0])[0]);}return L.reverse();}
const strecke=(a,z,q)=>kette(a,z,q).slice(1,-1);
function gmChip(x,t=''){return `<a href="#/menschen/${x}" data-gm="${x}">${linie().has(x)?stern:''}${mw(x)}${esc(mensch(x).n)}${t}</a>`;}
// Eine Station ist eine Generation: der Mensch mit Frau oder Mann auf einer Karte, die Geschwister daneben auf gleicher Höhe, darüber, wessen Kinder es sind.
const und=L=>L.length>1?L.slice(0,-1).join(', ')+' und '+L[L.length-1]:L[0]||'';
function paar(id){const p=mensch(id),M=new Set(kinderVon(id).filter(x=>linie().has(x)).map(x=>mensch(x).m)),L=[...p.p].sort((a,b)=>M.has(b)-M.has(a));   // zuerst, wer in der Linie Mutter ist
  return L.length?`<p class="gm">mit ${L.map(x=>`<a href="#/menschen/${x}" data-gm="${x}"${M.has(x)?' class="mu"':''}>${mw(x)}${esc(mensch(x).n)}</a>`).join(' ')}</p>`:'';}
const neben=id=>familie(id).g.filter(x=>!linie().has(x));   // alle Geschwister, keines hinter einer Zahl versteckt
// Jede Linie heisst «Kind von»: Äste gehen vom Stamm aus, also von den Eltern. Ohne Karte in der Mitte läuft der Stamm weiter.
function aeste(S,m,karte=''){const W=welt().p,h=Math.ceil(S.length/2),chip=x=>gmChip(x,W[x].m&&W[x].m!==m?` <small>von ${esc(W[W[x].m].n)}</small>`:'');
  return `<div class="gr li${S.length>h?' re':''}${karte?'':' leer'}"><p class="gg li">${S.slice(0,h).map(chip).join('')}</p><div class="mi">${karte}</div><p class="gg re">${S.slice(h).map(chip).join('')}</p></div>`;}
function elternText(id,v,S){const p=mensch(id),W=welt().p;return `${id==='jesus'?'Familie':'Kinder'} von ${esc(und([W[v].n,...(p.m&&S.every(x=>W[x].m===p.m)?[W[p.m].n]:[])]))}`;}
function station(id,spur,erste){const p=mensch(id),W=welt().p,klein=/^(In der Linie|Nur (im|bei))/.test(p.t)&&!p.p.length,S=erste?[]:neben(id),f=spur==='mt'&&FEHLT_MT.includes(id),v=p.v.length?(p.v.find(x=>x[1]===(spur==='mt'?'Mt':'Lk'))||p.v[0])[0]:'',zwei=!spur&&p.v.length>1;
  const karte=`<div class="paar"><a class="gn" href="#/menschen/${id}" data-gm="${id}"><b>${mw(id)}${esc(p.n)}</b>${f?'<small>lässt Matthäus aus</small>':''}</a>${paar(id)}${erste?`<button class="gh" data-spur-w="${spur}">Linie bei ${spur==='mt'?'Matthäus':'Lukas'}</button>`:''}</div>`;
  const eltern=zwei?`<p class="gv">Nach Matthäus Sohn von ${esc(W[p.v.find(x=>x[1]==='Mt')[0]].n.replace(/ \(.*/,''))}, nach Lukas von ${esc(W[p.v.find(x=>x[1]==='Lk')[0]].n.replace(/ \(.*/,''))}</p>`:S.length&&v?`<p class="gv">${elternText(id,v,S)}${id==='jesus'?`<small>Maria hat Jesus geboren (${rich('[[MAT.1.16]]')}), Josef galt als sein Vater (${rich('[[LUK.3.23]]')}).</small>`:''}</p>`:'';
  return `<li class="gs${klein&&!erste?' klein':''}${f?' fehlt':''}" data-g="${id}"${spur?` data-spur="${spur}"`:''}>${eltern}${!S.length?karte:spur?aeste(S,p.m)+karte:aeste(S,p.m,karte)}</li>`;}
function strang(L){let e='';return `<ol class="gl">${L.map(id=>{const z=mensch(id).e,k=z&&z!==e?`<li class="ge" data-e="${z}"><a href="#/zeit/${z}">${esc(epoche(z).kurz)}</a></li>`:'';e=z||e;return k+station(id);}).join('')}</ol>`;}
const gabel=(a,z)=>`<svg class="gy" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true"><path class="mt" d="${a}"/><path class="lk" d="${z}"/></svg>`;
// Zwei Listen: Zuerst alle Kinder, dann je Liste das Kind, über das sie weitergeht. Die Evangelisten sind Beschriftung, nie eine Station.
function spuren(a,z,text){const L=['mt','lk'].map(s=>[s,strecke(a,z,s==='mt'?'Mt':'Lk')]),S=neben(L[0][1][0]),zahl=s=>L.find(x=>x[0]===s)[1].filter(x=>s==='lk'||!FEHLT_MT.includes(x)).length;
  const g2=f=>`<div class="g2">${L.map(([s,K2])=>`<section class="${s}"><ol class="gl">${f(K2,s)}</ol></section>`).join('')}</div>`;
  return `<div class="gl"><p class="gv">Kinder von ${esc(mensch(a).n)}</p>${S.length?aeste(S,''):''}</div>`+gabel('M50 0C50 24 25 14 25 40','M50 0C50 24 75 14 75 40')+g2((K2,s)=>station(K2[0],s,true))+`<div class="durch">${text(zahl('mt'),zahl('lk'))}</div>`+g2((K2,s)=>K2.slice(1).map(x=>station(x,s)).join(''))+gabel('M25 0C25 26 50 16 50 40','M75 0C75 26 50 16 50 40');}
const einzelne=()=>Object.keys(welt().p).filter(x=>!mensch(x).a);   // Menschen ohne Gruppen und Wesen
function reiseHtml(){const A=einzelne(),n=A.filter(x=>entdeckt().has(x)).length;
  return kopfMenschen('')+`<nav class="meilen fest" aria-label="Springen">${MEILE.map(m=>`<a href="#/menschen/${m}" data-lz="${m}"><i></i>${esc(mensch(m).n)}</a>`).join('')}</nav><div class="reise"><div class="bahn">`+
    strang([...kette('adam','david','')])+
    spuren('david','schealtiel',(m,l)=>`<div class="gt"><h2>Zwei Wege zu Jesus</h2><p>Matthäus führt über Salomo und die Könige zu Jesus ([[MAT.1.6-MAT.1.16]]), Lukas über Natan, einen anderen Sohn Davids ([[LUK.3.23-LUK.3.31]]). Bis Schealtiël nennt Matthäus ${m} Namen, Lukas ${l}. Gemeinsam sind bis Josef nur Schealtiël und Serubbabel.</p><details class="bl"><summary>Warum unterscheiden sich die beiden?</summary><div class="in"><p>Die Bibel erklärt es nicht. Vorgeschlagen werden vor allem drei Antworten:</p><p><b>Recht und Abstammung.</b> Die eine Liste zeige die Thronfolge, die andere die leiblichen Vorfahren. Julius Africanus dachte schon im 3. Jahrhundert an eine Schwagerehe ([[DEU.25.5-DEU.25.6]]): Dann hätte Josef einen leiblichen und einen rechtlichen Vater.</p><p><b>Die Linie Marias.</b> Lukas nenne Marias Vorfahren, und Eli sei ihr Vater. Dagegen spricht, dass der Text Josef nennt ([[LUK.3.23]]).</p><p><b>Zwei Aussagen.</b> Matthäus ordnet von Abraham an in dreimal vierzehn Generationen und lässt dafür Könige weg: Jesus ist der Sohn Davids ([[MAT.1.17]]). Lukas geht zurück bis Adam: Jesus gehört zu allen Menschen ([[LUK.3.38]]). Wer so liest, muss die Listen nicht ausgleichen.</p><p class="leise">Entwurf, fachlich noch nicht geprüft.</p></div></details></div>`.replace(/\[\[[^\]]+\]\]/g,x=>rich(x)))+strang(['schealtiel','serubbabel'])+spuren('serubbabel','josef2',(m,l)=>`<div class="gt schmal"><p>Nochmals zwei Wege: ${m} Namen bei Matthäus, ${l} bei Lukas.</p></div>`)+strang(['josef2','jesus'])+
    `</div><aside id="gp" aria-label="Wer ist das?"></aside></div><p class="leise reiseende">Entwurf, fachlich noch nicht geprüft. Die Namen der beiden Listen sind mit dem Bibeltext verglichen. ${n?`Du hast ${n} von ${A.length} Menschen entdeckt.`:''}</p>`;}
const kopfMenschen=wo=>`<div class="kopfz km"><div><h1>Menschen</h1><p class="satz">${{alle:`Alle Namen nach ihrer Zeit. ${stern} zeigt die Linie zu Jesus.`,zeiten:'Wer zur gleichen Zeit lebte: Könige, Propheten und alle anderen. Die goldene Linie führt zu Jesus.',frauen:'Prophetinnen, Königinnen, Mütter, Mutige: was von ihnen erzählt wird und zu wem sie gehören.'}[wo]||'Von oben nach unten folgt Generation auf Generation. Geschwister stehen nebeneinander.'}</p></div><nav class="ansicht" aria-label="Ansicht">${[['','Reise'],['zeiten','Zeiten'],['frauen','Frauen'],['alle','Alle Namen']].map(([k,n])=>`<a href="#/menschen${k&&'/'+k}"${k===(wo||'')?' aria-current="page"':''}>${n}</a>`).join('')}</nav></div>`;
// Frauen: eigene Ansicht, weil die Geschlechtsregister fast nur Männer nennen
const MTF=['tamar','rahab','rut','batseba','maria'];
const FZ={person:'<circle cx="12" cy="8" r="3.500"/><path d="M5.500 20c0-4 2.900-6.500 6.500-6.500s6.500 2.500 6.500 6.500"/>',stimme:'<path d="M4 10v4h3l7 4V6l-7 4zM17.500 9.500a4 4 0 0 1 0 5M8 14l1.500 5"/>',funke:'<path d="M13 3 6 13.500h5L10.500 21 18 10h-5z"/>',licht:'<circle cx="12" cy="12" r="4"/><path d="M12 3v2.500M12 18.500V21M3 12h2.500M18.500 12H21M5.600 5.600l1.800 1.800M16.600 16.600l1.800 1.800M18.400 5.600l-1.800 1.800M7.400 16.600l-1.800 1.800"/>',haus:'<path d="M4 11.500 12 5l8 6.500M6.500 10v9h11v-9M10.500 19v-4.500h3V19"/>',krone:'<path d="M4 8l4 4 4-6.500L16 12l4-4-1.500 10h-13z"/>',wiege:'<path d="M5 8l3.500 3L12 6l3.500 5L19 8l-1 6H6zM4.500 18c5 2.300 10 2.300 15 0"/>',baum:'<path d="M12 21v-9M12 15c-4 0-6.500-2-6.500-6C9.500 9 12 11 12 15zM12 12c0-4 2.500-7 6.500-7 0 4.500-2.500 7-6.500 7z"/>',tropfen:'<path d="M12 4c3.500 4.500 5.500 7.200 5.500 10a5.500 5.500 0 0 1-11 0C6.500 11.200 8.500 8.500 12 4z"/>'};
const fzeichen=k=>I(FZ[k]),themaVon=x=>welt().fr.find(f=>f.p.includes(x));let FTH='';
// Kein ganzer Stammbaum, aber die eigene Familie: oben Mann oder Eltern, unten die Kinder
function kleinBaum(x){const p=mensch(x),K2=kinderVon(x),el=[...p.v.map(v=>v[0]),p.m].filter(Boolean),z=(t,L)=>L.length?`<p><small>${t}</small>${L.map(y=>`<a href="#/menschen/${y}">${mw(y)}${esc(mensch(y).n)}</a>`).join('')}</p>`:'';
  return p.p.length||K2.length||el.length||p.s.length?`<div class="kb2">${z('Tochter von',el)}${z(el.length?'':'Schwester von',el.length?[]:p.s)}${z('Frau von',p.p)}${z('Mutter von',K2)}</div>`:'';}
const frauKarte=(x,i)=>{const p=mensch(x),f=themaVon(x);return `<article class="fk t-${f.id}" data-th="${welt().fr.filter(f=>f.p.includes(x)).map(f=>f.id).join(' ')}"><a class="fkk" href="#/menschen/${x}"><span class="fz">${fzeichen(f.i)}</span><b>${esc(p.n)}</b></a><p>${rich(p.t)}</p>${kleinBaum(x)}</article>`;};
function frauenHtml(){const W=welt().p,A=Object.keys(W).filter(x=>W[x].g==='w'),mt=new Set(kette('adam','jesus','Mt')),kind=x=>kinderVon(x).find(k=>mt.has(k));
  return kopfMenschen('frauen')+`<section class="gruppe fuenf"><h2>Fünf Frauen führen zu Jesus</h2><p class="satz">Matthäus zählt Väter und Söhne auf. Fünfmal nennt er auch eine Frau (${rich('[[MAT.1.3]]')}, ${rich('[[MAT.1.5]]')}, ${rich('[[MAT.1.6]]')}, ${rich('[[MAT.1.16]]')}).</p><ol class="f5">${MTF.map(x=>`<li><a href="#/menschen/${x}"><span class="fz t-${themaVon(x).id}">${fzeichen(themaVon(x).i)}</span><b>${esc(W[x].n)}</b><small>Mutter von ${esc(W[kind(x)].n)}</small></a></li>`).join('')}</ol></section>`+
    `<div class="fth" role="group" aria-label="Nach Thema">${[['','','Alle',A.length],...welt().fr.map(f=>[f.id,f.i,f.n,f.p.length])].map(([k,i,n,z])=>`<button data-fth="${k}" class="t-${k||'alle'}" aria-pressed="${FTH===k}">${i?fzeichen(i):''}${n} <small>${z}</small></button>`).join('')}</div><p class="satz fthp" aria-live="polite"></p>`+
    welt().z.map(e=>{const L=A.filter(x=>W[x].e===e.id);return L.length?`<section class="gruppe fg"><h2><a href="#/zeit/${e.id}">${esc(e.kurz)} ›</a></h2><div class="fks">${L.map(frauKarte).join('')}</div></section>`:'';}).join('')+`<p class="leise" style="margin-top:36px">${A.length} Frauen, eine Auswahl. Viele weitere bleiben in der Bibel ohne Namen. Die Zuordnung zu Themen ist unsere. Entwurf, fachlich noch nicht geprüft.</p>`;}
function frauenFilter(k){FTH=k;const f=welt().fr.find(x=>x.id===k);$$('[data-fth]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.fth===k));$('.fthp').textContent=f?f.t:'';$$('.fg').forEach(g=>{let n=0;$$('.fk',g).forEach(c=>{c.hidden=!!k&&!c.dataset.th.split(' ').includes(k);n+=!c.hidden;});g.hidden=!n;});}
// Die Tafel sagt alles über einen Menschen; eine eigene Seite daneben gibt es nicht. Kopf fest, darunter der Text zum Scrollen.
function gpHtml(id){const p=mensch(id),W=welt().p,F=familie(id),e=p.e&&epoche(p.e),q={Mt:' (Matthäus)',Lk:' (Lukas)'},kb=Object.values(p.k||{}),o=welt().o.orte[p.o],nN=nachfahren(id).size,rs=reisenVon(id),z=(h,L,c='')=>L.length?`<p class="neben ${c}"><small>${h}</small>${L.join('')}</p>`:'';
  return `<div class="gk"><button class="gkt" data-do="gpauf" aria-expanded="${R.offen}"><small>${esc(zeitName(id))}</small><b>${mw(id)}${esc(p.n)}${linie().has(id)?stern:''}</b><span>${esc(plain(p.t))}</span></button><button class="ib" data-do="fahrt" aria-label="${R.fahrt?'Fahrt anhalten':'Fahrt starten'}" ${tip(R.fahrt?'Anhalten':'Von selbst weiterfahren')}>${R.fahrt?IC.pause:IC.spiel}</button><button class="ib gpz" data-do="gpzu" aria-label="Zuklappen">${IC.zu}</button></div>`+
    `<div class="gi" tabindex="-1"><p class="satz">${rich(p.t)}</p>${z('Eltern',[...p.v.map(([v,s])=>gmChip(v,q[s]||(s?` (${esc(s)})`:''))),...(p.m?[gmChip(p.m)]:[])])}${z(p.g==='w'?(p.p.length>1?'Männer':'Mann'):(p.p.length>1?'Frauen':'Frau'),p.p.map(x=>gmChip(x)))}${z('Kinder',F.k.map(x=>{const n=kinderVon(x).length;return gmChip(x,n&&!linie().has(x)?` <i>+${n}</i>`:'');}),'kd')}${z('Geschwister',F.g.map(x=>gmChip(x)))}`+
      `${kb.length?z('Lesen',kb.map(([n,r])=>`<a href="${refHref(r[0])}">${esc(refText(r[0]))}${n>1?` <i>+${n-1}</i>`:''}</a>`)):p.r?z('Zuerst genannt',[rich(`[[${p.r}]]`)]):''}${z('Zeit und Ort',[...(e?[`<a href="#/zeit/${e.id}">${esc(e.kurz)}</a>`]:[]),...(o?[`<a href="#/orte/${p.o}">${esc(o[0])}</a>`]:[])])}${z('Auf der Karte',rs.map(r=>`<a href="#/orte/reise/${r.id}">${esc(r.n)}</a>`))}`+
      `${nN>F.k.length?`<p class="leise" style="margin-top:12px">${nN} Nachkommen in diesem Stammbaum.</p>`:''}${p.w?'<div class="gpn"></div>':''}${linie().has(id)?'':'<p class="gf"><button class="kn2" data-do="gpzu">Weiter der Linie nach</button></p>'}</div>`;}
function gpZeig(id,fest){if(!$('#gp'))return;if(fest){R.fest=1;if(!R.gleitet)R.y=scrollY;R.offen=true;if(!entdeckt().has(id)){entdeckt().add(id);mem.set('entdeckt',[...entdeckt()]);}}
  if(R.id!==id||fest||!$('#gp .gi')){R.id=id;$('#gp').innerHTML=gpHtml(id);}if(R.offen&&mensch(id).w)gpNamen(id);$('#gp').classList.toggle('mitkind',!!fest&&!linie().has(id)&&kinderVon(id).length>0);$('#gp').classList.toggle('offen',R.offen);
  kinderZeigen(fest?id:'');
  $$('.gs.jetzt').forEach(x=>x.classList.remove('jetzt'));$$(`.gs[data-g="${id}"]`).forEach(x=>x.classList.add('jetzt'));}
// Verwandte und Gleichnamige, die nur in der langen Liste stehen, kommen nach, sobald die Tafel offen ist
function gpNamen(id){const e=$('#gp .gpn');if(!e||e.firstChild)return;load('w/namen').then(()=>{const d=$('#gp .gpn');if(d&&R.id===id&&!d.firstChild)d.innerHTML=nliste().dazu(id);}).catch(()=>{});}
// Wer angetippt ist, dessen Kinder leuchten auf der Bahn auf; vor allem bei den Frauen sieht man so, wessen Mutter sie sind.
function kinderZeigen(id){const K2=id?kinderVon(id):[];$$('.bahn .kind,.bahn .an').forEach(e=>{e.classList.remove('kind','an');});if(!id)return;
  $$(`.bahn .gm [data-gm="${id}"],.bahn .gg [data-gm="${id}"]`).forEach(e=>e.classList.add('an'));
  for(const k of K2)$$(`.bahn .gs[data-g="${k}"] .paar,.bahn .gg [data-gm="${k}"]`).forEach(e=>e.classList.add('kind'));}
// Wo jemand auf der Bahn steht: als Station, daneben oder als Frau und Mann. Sonst führt der kürzeste Weg über Eltern, Kinder und Ehen dorthin.
const aufBahn=id=>$(`.bahn .gs[data-g="${id}"]`)||$(`.bahn :is(.gg,.gm) [data-gm="${id}"]`);
function wegZu(id){const W=welt().p,von=new Map([[id,null]]),Q=[id];while(Q.length){const x=Q.shift();if(x!==id&&$(`.bahn :is(.gs[data-g="${x}"],.gg [data-gm="${x}"],.gm [data-gm="${x}"]):not(.zweig *)`)){const L=[x];while(von.get(L[L.length-1])!==null)L.push(von.get(L[L.length-1]));return L;}
    for(const y of [...W[x].v.map(v=>v[0]),W[x].m,...W[x].p,...W[x].s,...kinderVon(x)])if(y&&!von.has(y)){von.set(y,x);Q.push(y);}}return null;}
// Wer in der Zeit der zwei Reiche ohne Familie auf der Bahn ist, steht beim König von Juda, zu dessen Zeit die Königsbücher zuerst von ihm erzählen.
// Ab welcher Stelle welcher König gilt, folgt den Angaben im Text: Joschafat 1Kön 22,41.51; 2Kön 3,1 (dazwischen erzählt der Text von Ahab und Ahasja) · Joram 2Kön 8,16 · Joasch 2Kön 11,4; 13,1.10
// · Amazja 2Kön 14,1.23 · Usija 2Kön 15,1–27 · Jotam 2Kön 15,30.32.37 · Ahas 2Kön 16,1; 17,1 · Hiskija 2Kön 18,1.9–11. Eine Ordnungshilfe, keine Zeitrechnung.
// Wen der Text schon vorher nennt (Jerobeam und Schischak in 1Kön 11), der steht beim ersten König dieser Zeit, Rehabeam: 1Kön 12,1–3; 14,25.
const KOENIGSZEIT=[['1KI.12.1','rehabeam'],['1KI.15.1','abija'],['1KI.15.9','asa'],['1KI.17.1','joschafat'],['2KI.4.1','joram'],['2KI.8.25','ahasja'],['2KI.11.1','joasch'],['2KI.14.1','amazja'],['2KI.15.1','usija'],['2KI.15.29','jotam'],['2KI.16.1','ahas'],['2KI.17.5','hiskija'],['2KI.21.1','manasse2'],['2KI.21.19','amon'],['2KI.22.1','joschija'],['2KI.23.31','joahas'],['2KI.23.34','jojakim'],['2KI.24.8','jojachin'],['2KI.24.17','zidkija']];
// Wen zuerst die 2. Chronik nennt: dort folgen sich nur die Könige von Juda, jeder ab dem Vers, mit dem sie von ihm zu erzählen beginnt (Atalja bei Joasch, wie oben).
const KOENIGSZEIT_CHR=[['2CH.10.1','rehabeam'],['2CH.13.1','abija'],['2CH.14.1','asa'],['2CH.17.1','joschafat'],['2CH.21.1','joram'],['2CH.22.1','ahasja'],['2CH.22.10','joasch'],['2CH.25.1','amazja'],['2CH.26.1','usija'],['2CH.27.1','jotam'],['2CH.28.1','ahas'],['2CH.29.1','hiskija'],['2CH.33.1','manasse2'],['2CH.33.21','amon'],['2CH.34.1','joschija'],['2CH.36.1','joahas'],['2CH.36.4','jojakim'],['2CH.36.9','jojachin'],['2CH.36.11','zidkija']];
// Ausnahmen: wer in den Königsbüchern erst später wirkt, und wen andere Bücher nennen: Elischa 2Kön 3–8 · Jona 2Kön 14,23–25 · Hosea Hos 1,1 · Amos Am 1,1 · Jesaja Jes 1,1 · Jeremia Jer 1,2 · Simeoniter bei Gedor 1Chr 4,41 · Micha Mi 1,1 · Zefanja Zef 1,1 · Männer Hiskijas Spr 25,1
const BEI={'maenner-hiskijas':'hiskija',elisa:'joram',jona:'amazja',seeleute:'amazja',hosea:'usija',amos:'usija','amazja-beth-el':'usija',gomer:'usija',jesreel:'usija',loruhama:'usija',loammi:'usija',jesaja:'usija',jeremia:'joschija',zefanja:'joschija','simeoniter-gedor':'hiskija','micha-moreschet':'jotam','eljakim-hilkija':'hiskija',schebna:'hiskija'};
// Wen zuerst ein Prophetenbuch nennt: beim König, den der Text für dieses Kapitel nennt (Jer 21,1; 25,1; 26,1; 27,3.12; 28,1; 29,3; 32,1; 33,1 mit 32,2; 34,2; 35,1; 36,1; 37,1; 38,5; 39,1; 51,59; 52,1). Nennt er keinen, steht er dort,
// wo der Prophet steht, aber mit «Lebte in dieser Zeit» statt mit dem Namen des Königs: Der Text sagt es nicht.
// Hesekiel selbst lebt schon in der Verbannung. Wer in seinem Buch noch in Jerusalem lebt, steht darum beim König nach Jojachins Verbannung (Hes 1,2; 8,1; 2Kön 24,15–17), ebenfalls mit «Lebte in dieser Zeit».
// Nahum und Habakuk nennen keinen König: Nahum steht zwischen dem Fall von No-Amon, auf den er zurückblickt (Nah 3,8; um 663 v. Chr.), und dem Fall Ninives (612), also bei Joschija; Habakuk beim Aufkommen der Chaldäer (Hab 1,6; um 605), also bei Jojakim. Beides ist erschlossen und umstritten.
const STATION={EZK:'zidkija',NAM:'joschija',HAB:'jojakim'};
const PROPHET={ISA:'jesaja',JER:'jeremia',EZK:'hesekiel',HOS:'hosea',AMO:'amos',MIC:'micha-moreschet',ZEP:'zefanja',JON:'jona'},KOENIG_KAP={ISA:{6:'usija',7:'ahas',36:'hiskija',37:'hiskija',38:'hiskija',39:'hiskija'},JER:{21:'zidkija',25:'jojakim',26:'jojakim',27:'zidkija',28:'zidkija',29:'zidkija',32:'zidkija',33:'zidkija',34:'zidkija',35:'jojakim',36:'jojakim',37:'zidkija',38:'zidkija',39:'zidkija',51:'zidkija',52:'zidkija'}};
function beiKoenig(id){const p=mensch(id),K=/^2CH\./.test(p.r)?KOENIGSZEIT_CHR:/^[12]KI\./.test(p.r)?KOENIGSZEIT:null,w=r=>{const [b,c,v]=r.split('-')[0].split('.');return (b==='2KI')*1e6+c*1e3+ +v;};
  const [b,c]=(p.r||'').split('.');return BEI[id]||(p.e==='zwei'&&(K?K.filter(([r])=>w(r)<=w(p.r)).map(x=>x[1]).pop()||K[0][1]:(KOENIG_KAP[b]||{})[c]))||'';}
// Wer keine Epoche hat, steht nie an einer Stelle der Bahn, sondern darunter, mit dem Grund (Regel 55).
function zweigHtml(id,L){const W=welt().p,o=!L&&!W[id].e&&welt().zo[W[id].z];if(o)return `<div class="zweig ohnezeit"><p class="gv">${esc(o[0])}<small>${esc(o[1])}</small></p><p class="zw">${gmChip(id)}</p></div>`;if(!L)return `<li class="zweig"><p class="gv">${beiKoenig(id)?`Zur Zeit von König ${esc(W[beiKoenig(id)].n)}`:'Lebte in dieser Zeit'}</p><p class="zw">${gmChip(id)}</p></li>`;
  return `<li class="zweig"><p class="gv">${W[L[1]].v.some(v=>v[0]===L[0])||W[L[1]].m===L[0]?`Nachkommen von ${esc(W[L[0]].n)}`:`Verwandt mit ${esc(W[L[0]].n)}`}</p><p class="zw">${L.map((x,i)=>{const v=L[i-1],k=v&&(W[x].v.some(y=>y[0]===v)||W[x].m===v),el=v&&(W[v].v.some(y=>y[0]===x)||W[v].m===x);return `${v?`<i>${k?'›':el?'‹ Kind von':W[v].p.includes(x)?'verheiratet mit':'Geschwister von'}</i>`:''}${gmChip(x)}`;}).join('')}</p></li>`;}
function zeitStelle(z,id){if(!z)return $('.bahn').lastElementChild;const b0=(mensch(id).r||'').split('.')[0],k=beiKoenig(id)||(z==='zwei'&&(STATION[b0]||BEI[PROPHET[b0]]));if(k)return aufBahn(k).closest('.gs');const E=welt().z.map(e=>e.id),i=E.indexOf(z),L=$$('.bahn .ge[data-e]').filter(g=>!g.closest('.g2'));let b=null;for(const g of L)if(E.indexOf(g.dataset.e)<=i)b=g;return z==='gemeinden'?$$('.bahn .gs').pop():b||L[0];}
function personHin(id,sofort){   // Mensch wählen: Tafel auf, Bahn an die Stelle; wer nicht darauf steht, bekommt dort einen Zweig
  fahrt(false);let e=$(`.bahn :is(.gs[data-g="${id}"],.gg [data-gm="${id}"],.gm [data-gm="${id}"]):not(.zweig *)`);const alt=$('.zweig');
  if(e||!alt||!alt.querySelector(`[data-gm="${id}"]`)){alt&&alt.remove();if(!e){const L=wegZu(id),x=L?aufBahn(L[0]):zeitStelle(mensch(id).e,id),a=!L&&!mensch(id).e?x:x.closest('.gs,.ge')||x.closest('.gl');a.insertAdjacentHTML(a.matches('.gl')?'beforeend':'afterend',zweigHtml(id,L));}}   // Davids Kinder stehen in einer Reihe ohne eigene Station: der Zweig kommt darunter
  if(!e)e=$(`.zweig [data-gm="${id}"]`);const s=e.closest('.gs');if(s&&s.dataset.spur)R.spur=s.dataset.spur;else if(e.closest('.g2 .mt'))R.spur='mt';gpZeig(id,true);
  const o=150,frei=()=>wide.matches?innerHeight-70:innerHeight-$('#gp').offsetHeight-90,r=e.getBoundingClientRect(),k=$$('.bahn .kind').map(x=>x.getBoundingClientRect()).filter(x=>x.bottom>r.top&&x.bottom-r.top<innerHeight*.5),u=Math.max(r.bottom,...k.map(x=>x.bottom));
  if(sofort||r.top<o||u>frei()){const ziel=Math.max(0,Math.min(document.documentElement.scrollHeight-innerHeight,scrollY+r.top-Math.max(o,Math.min(innerHeight*(wide.matches?.4:.3),frei()-(u-r.top)))));R.y=ziel;R.gleitet=!sofort&&Math.abs(ziel-scrollY)>2;scrollTo({top:ziel,behavior:sofort?'auto':'smooth'});}else{if(R.gleitet)scrollTo({top:scrollY,behavior:'auto'});R.y=scrollY;R.gleitet=false;}}
// Das Gleiten zur gewählten Person gilt nicht als Weiterscrollen, auch nicht auf langsamen Geräten; erst wer selbst scrollt, löst die Tafel
const gleitZu=()=>{if(R.gleitet){R.gleitet=false;R.y=scrollY;}};for(const e of ['wheel','touchmove','keydown'])addEventListener(e,gleitZu,{passive:true});
// Das Ende eines früheren Scrollens kann verspätet eintreffen: Das Gleiten endet erst am Ziel oder wenn die Seite wirklich stillsteht
addEventListener('scrollend',()=>{if(!R.gleitet)return;if(Math.abs(scrollY-R.y)<3)return gleitZu();const y=scrollY,z=R.y;setTimeout(()=>{if(R.gleitet&&R.y===z&&scrollY===y)gleitZu();},400);});
function personFrei(){if(cur.z==='menschen'&&cur.id){history.replaceState(null,'','#/menschen');cur={...cur,id:undefined};chrome();}}   // man scrollt weiter: die Bahn erzählt wieder selbst
function reiseFolgt(){   // beim Scrollen erzählt die Tafel von dem Menschen, an dem man gerade vorbeikommt
  if(!$('.reise'))return;const Y=innerHeight*(wide.matches?.42:.45),L=$$('.meilen.fest a');let i=-1;L.forEach((a,j)=>{if($(`.gs[data-g="${a.dataset.lz}"]`).getBoundingClientRect().top<=Y+30)i=j;});
  L.forEach((a,j)=>{a.classList.toggle('hinter',j<=i);j===i?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current');});if(i>=0&&i!==R.m){R.m=i;const n=$('.meilen.fest'),a=L[i];n.scrollTo({left:a.offsetLeft-n.clientWidth/2+a.offsetWidth/2,behavior:'smooth'});}
  if(R.fest){if(!wide.matches)return;if(R.gleitet){if(Math.abs(scrollY-R.y)<3)R.gleitet=false;return;}if(Math.abs(scrollY-R.y)<260)return;R.fest=0;personFrei();}
  let best=null,d=1e9;for(const s of $$('.gs')){const r=s.getBoundingClientRect(),x=Math.abs(r.top+22-Y)+(s.dataset.spur&&s.dataset.spur!==R.spur?600:0);if(x<d){d=x;best=s;}}
  if(best)gpZeig(best.dataset.g);}
function reiseHin(id,sofort){const s=$(`.gs[data-g="${id}"]`);if(!s)return;personFrei();R.fest=0;R.offen=wide.matches&&R.offen;if(s.dataset.spur)R.spur=s.dataset.spur;scrollTo({top:scrollY+s.getBoundingClientRect().top+22-innerHeight*(wide.matches?.42:.45),behavior:sofort?'auto':'smooth'});}
const FAHRT=.045;   // Bildpunkte je Millisekunde: rund vier Sekunden je Mensch, genug zum Lesen
function fahrt(an){if(an===!!R.fahrt)return;R.fahrt=an?(R.fahrt||0)+1:0;const my=R.fahrt;if(an){R.fest=0;R.offen=false;personFrei();let t0=0,y=scrollY;const go=t=>{if(!R.fahrt||my!==R.fahrt||!$('.reise'))return;if(t0){y+=Math.min(60,t-t0)*FAHRT;scrollTo(0,y);}t0=t;if(y>=document.documentElement.scrollHeight-innerHeight-2){fahrt(false);return;}requestAnimationFrame(go);};requestAnimationFrame(go);}
  if($('#gp')){const id=R.id||'adam';R.id='';gpZeig(id);}}
function reiseStart(zurueck){R.fest=0;R.offen=false;R.fahrt=0;R.m=-1;if(cur.id){R.id='';personHin(cur.id,true);reiseFolgt();return;}const id=R.ziel||(zurueck?R.id:'');R.ziel='';if(id&&$(`.gs[data-g="${id}"]`))reiseHin(id,true);R.id='';reiseFolgt();}

const EINSTIEG=['adam','abraham','mose','rut','david','maria','jesus','petrus','paulus'];
function menschenHtml(){const W=welt().p,A=einzelne(),mehr=(h,a)=>`<section class="gruppe" data-mg><h2>${h}</h2><div class="namen">${Object.keys(W).filter(x=>W[x].a===a).map(namenChip).join('')}</div></section>`,n=A.filter(x=>entdeckt().has(x)).length,ohne=A.filter(x=>!W[x].e);
  return kopfMenschen('alle')+`<input type="search" class="mf" data-mf placeholder="Name suchen" aria-label="Name suchen" autocomplete="off">`+nliste().zahlen()+
    `<div class="reihe links" style="margin-top:18px">${EINSTIEG.map(x=>karteMensch(x,'kind',esc(epoche(W[x].e).kurz))).join('')}</div>${n?`<p class="leise stand"><span style="--w:${(n/A.length*100).toFixed(1)}%"></span>${n} von ${A.length} Menschen entdeckt</p>`:''}`+
    welt().z.map(e=>{const L=A.filter(x=>W[x].e===e.id);return `<section class="gruppe" data-mg><h2><a href="#/zeit/${e.id}">${esc(e.kurz)} ›</a></h2><div class="namen">${L.map(namenChip).join('')}</div>${nliste().weitere(e.id)}</section>`;}).join('')+
    Object.entries(welt().zo).map(([k,[h,t]])=>{const L=ohne.filter(x=>W[x].z===k),w=nliste().weitere(k);return L.length||w?`<section class="gruppe" data-mg><h2>${esc(h)}</h2><p class="satz">${esc(t)}</p><div class="namen">${L.map(namenChip).join('')}</div>${w}</section>`:'';}).join('')+`${mehr('Gruppen und Völker','g')}${mehr('Engel, Tiere und Gestalten','w')}<p class="leise" style="margin-top:36px">Entwurf, fachlich noch nicht geprüft. Die Geschlechtsregister in ${rich('[[MAT.1.1-MAT.1.17]]')}, ${rich('[[LUK.3.23-LUK.3.38]]')} und ${rich('[[RUT.4.18-RUT.4.22]]')} sind Name für Name mit dem Text verglichen.</p>`;}
const namenChip=x=>`<a href="#/menschen/${x}"${entdeckt().has(x)?' class="da"':''}>${linie().has(x)?stern:''}${mw(x)}${esc(mensch(x).n)}</a>`;
function filterMenschen(q){const f=fold(q);$$('[data-mg]').forEach(g=>{let n=0;$$('.namen a',g).forEach(a=>{a.hidden=!!f&&!fold(a.dataset.n||a.textContent).includes(f);n+=!a.hidden;});const d=$('details.wn',g);if(d){const m=$$('a:not([hidden])',d).length;d.hidden=!m;d.open=!!f&&m>0;$('summary',d).textContent=`${m} weitere Namen`.replace(/^1 weitere Namen/,'1 weiterer Name');}g.hidden=!n;});}

// ------------------------------------------------------------------ Zugang Zeit: alle Epochen untereinander, oben als Leiste
function zeitHtml(){const W=welt().p;
  return `<h1>Zeit</h1><p class="satz">Von den Anfängen bis zu den ersten Gemeinden: was die Bibel erzählt und was sonst in der Welt geschah.</p><nav class="zl" aria-label="Epochen">${welt().z.map(e=>`<a href="#/zeit/${e.id}" data-ep="${e.id}">${esc(e.kurz)}</a>`).join('')}</nav>`+
    `<ol class="strahl">${welt().z.map(e=>{const M=einzelne().filter(x=>W[x].e===e.id),wichtig=M.sort((a,b)=>(entry(b)-entry(a))).slice(0,9);
      return `<li id="z-${e.id}"><p class="jahr">${jahre(e)}</p><h2>${esc(e.kurz)}</h2><dl class="zt"><div><dt>In der Bibel</dt><dd>${rich(e.bibel)}</dd></div>${e.welt?`<div><dt>In der Welt</dt><dd>${rich(e.welt)}</dd></div>`:''}${e.alltag?`<div><dt>Wie man lebte</dt><dd>${rich(e.alltag)}</dd></div>`:''}${sprachKurz(e)?`<div><dt>Was man sprach</dt><dd>${sprachKurz(e)}</dd></div>`:''}</dl>`+
        (e.ev.length?`<p class="evs">${e.ev.map(([j,t])=>`<span><b>${jahr(j)}</b> ${esc(t)}</span>`).join('')}</p>`:'')+
        (wichtig.length?`<p class="neben"><small>Menschen</small>${wichtig.map(x=>`<a href="#/menschen/${x}">${esc(W[x].n)}</a>`).join('')}</p>`:'')+
        (e.b.length?`<p class="neben"><small>Bücher</small>${e.b.map(([b,c])=>`<a href="#/${b}"${hasText(b)?'':' class="leer"'}>${esc(BOOK[b].de)}${c?' '+c:''}</a>`).join('')}</p>`:'')+((g=>g.length?`<p class="neben"><small>Auf der Karte</small>${g.map(x=>`<a href="#/orte/gebiet/${x.id}">${esc(x.n)}</a>`).join('')}</p>`:'')(welt().g.z.filter(x=>x.e===e.id)))+det('Was unsicher ist',e.offen?`<p>${rich(e.offen)}</p>`:'')+'</li>';}).join('')}</ol><p class="leise" style="margin-top:30px">Jahreszahlen sind gängige, ungefähre Schätzungen. Entwurf, fachlich noch nicht geprüft.</p>`;}
const entry=id=>{const p=mensch(id);return (linie().has(id)?1:0)+(EINSTIEG.includes(id)?9:0)+Math.min(8,kinderVon(id).length)+Math.min(8,Object.values(p.k||{}).reduce((n,x)=>n+x[0],0)/3)+(/STAMMB|Nur (bei|im)|In der Linie/.test(p.t)?-9:0);};

// ------------------------------------------------------------------ Zugang Orte: Karte zum Schieben und Vergrössern
const K={x:0,y:0,w:0,b:'',sel:-1,st:null,raf:0,heute:null},GEBIET={israel:[34.2,33.4,36.2,30.9],paulus:[11.5,42.8,37,30.8],alles:[-13.5,45.5,70,11.5]};
function ortStellen(){if(!K.st){K.st={};for(const [bc,L] of Object.entries(welt().o.verse)){const [b,c]=bc.split('.');for(const [v,i] of L)((K.st[i]||(K.st[i]={}))[b]||(K.st[i][b]=[])).push([+c,v]);}}return K.st;}
const gewicht=i=>{const s=ortStellen()[i]||{};return K.b?(s[K.b]||[]).length:Object.values(s).reduce((n,x)=>n+x.length,0);};
const rang=i=>gewicht(i)/(welt().o.orte[i][4]===1?8:1);   // Städte vor Gebieten, sonst verdeckt «Israel» Jerusalem
const reise=id=>welt().r.find(r=>r.id===id),reisenVon=id=>welt().r.filter(r=>r.p.includes(id));
const kwahl=()=>K.s?'s:'+K.s.z.id:K.r?'r:'+K.r.id:K.b?'b:'+K.b:K.g&&K.gw?'g:'+K.g.id:'';
const karteAuswahl=()=>wahlHtml('karte','Auf der Karte',[['',[['','Alle Orte der Bibel']]],['Gebiete im Lauf der Zeit',welt().g.z.map(g=>['g:'+g.id,g.n])],['Sprachen im Lauf der Zeit',welt().sp.z.map(z=>['s:'+z.id,z.n])],['Reisen',welt().r.map(r=>['r:'+r.id,r.n])],['Orte aus einem Buch',NAV.books.map(b=>['b:'+b.code,b.de])]],kwahl());
function orteHtml(){K.heute??=mem.get('heute',0);return `<div class="kopfz eng ok"><h1>Orte</h1><div id="kwahl">${karteAuswahl()}</div></div>`+
  `<div class="og"><div class="karte gross" id="karte" tabindex="0" role="group" aria-label="Karte. Ziehen verschiebt, Plus und Minus vergrössern."><div class="kb"></div><div class="kp"></div><div class="kz"><button data-kz="+" aria-label="Näher" ${tip('Näher','+')}>${I('<path d="M6 12h12M12 6v12"/>')}</button><button data-kz="-" aria-label="Weiter weg" ${tip('Weiter weg','−')}>${I('<path d="M6 12h12"/>')}</button></div><div class="ko"><button class="kh" data-do="heute" aria-pressed="${!!K.heute}" ${tip('Heutige Länder und Städte zeigen','H')}><i></i>Heute</button><button class="kgz" data-do="gebietweg" hidden></button></div><p class="kmass" aria-hidden="true"><span></span></p><p class="kl" aria-live="polite" hidden></p><div class="kg3"><button data-kg="alles">Alles</button><button data-kg="israel">Land Israel</button><button data-kg="paulus">Mittelmeer</button></div></div><div id="op"><div class="gk"><button class="gkt" data-do="opum" aria-expanded="false" aria-controls="ortkarte"></button><button class="ib gpz" data-do="opum" aria-label="Zuklappen">${IC.zu}</button></div><div id="ortkarte" aria-live="polite"></div></div></div>`+
  `<p class="leise kq" style="margin-top:22px">Lage der Orte: <a href="https://www.openbible.info/geo/" target="_blank" rel="noopener">OpenBible.info</a> (CC BY 4.0). Küsten, Flüsse, Länder und ihre Namen: Natural Earth, Stand heute; umstrittene Grenzen sind gestrichelt. Heutige Städte: ungefähre Lage. Gebiete: eigene, grobe Zeichnung nach den genannten Stellen.</p>`;}
// Schmal liegt das Wissen zur Karte als Tafel von unten darüber, wie bei den Menschen. K.zu: so viele Bildpunkte der Karte verdeckt sie.
function opMass(){const k=$('#karte'),e=$('#op');if(!k)return;if(wide.matches){K.zu=0;}else{W.style.setProperty('--kt',Math.round(k.getBoundingClientRect().top+scrollY)+'px');K.zu=Math.max(0,Math.round(k.getBoundingClientRect().bottom-e.getBoundingClientRect().top));}k.style.setProperty('--ku',(K.zu||0)+'px');}
function opAuf(an){const e=$('#op');if(!e)return;e.classList.toggle('offen',an);$('.gkt',e).setAttribute('aria-expanded',an);const z=$('.gpz',e);z.innerHTML=an?IC.zu:IC_AB;z.setAttribute('aria-label',an?'Zuklappen':'Aufklappen');opMass();}
const zeitMitte=()=>{const n=$('#ortkarte .gzt'),a=n&&$('[aria-current]',n);if(a)n.scrollLeft=a.offsetLeft-n.offsetLeft-(n.clientWidth-a.offsetWidth)/2;};   // die gewählte Zeit steht in der Leiste immer im Bild
function opKopf(n,u=''){$('#op .gkt').innerHTML=`<b>${n}</b><span>${u}</span>`;opMass();}
function opUm(){if(wide.matches)return;const an=!$('#op').classList.contains('offen');opAuf(an);if(K.r&&an)laufHin(K.st1,true);if(an&&K.sel>=0){const [x,y]=kx(K.sel);karteFlug(x,y,K.w);}else karteZeig();}
const seite=()=>{const e=$('#karte');return [e.clientWidth||600,e.clientHeight||400];};
function karteAuf(lonA,latO,lonZ,latU,sofort){   // das ganze Gebiet passt ins Fenster, egal ob breit oder hoch
  const o=welt().o,[W,H]=seite(),x=(lonA-o.lon0)*o.kx,y=(o.la1-latO)*o.s,w=(lonZ-lonA)*o.kx,h=(latO-latU)*o.s;const z=Math.max(w,h*W/Math.max(80,H-(K.zu||0)));karteFlug(x+w/2,y+h/2,z,sofort);}
const kmax=()=>{const [W,H]=seite(),o=welt().o;return Math.min(o.w,o.h*W/H);};   // die Karte füllt das Fenster immer ganz
const klemm=()=>{const o=welt().o,[W,H]=seite();K.w=Math.min(kmax(),Math.max(18,K.w));const h=K.w*H/W;K.x=Math.min(o.w-K.w,Math.max(0,K.x));K.y=Math.min(o.h-h+(K.zu||0)*K.w/W,Math.max(0,K.y));return h;};
function karteFlug(cx,cy,w,sofort){   // gleitet zum neuen Ausschnitt, damit man sieht, wo er liegt
  const [W,H]=seite(),von=K.w&&{x:K.x+K.w/2,y:K.y+K.w*H/W/2,w:K.w},my=K.flug=(K.flug||0)+1;const setz=(x,y,b)=>{K.w=b;K.x=x-b/2;K.y=y-b*H/W/2;klemm();karteZeig();};
  if(sofort||!von||matchMedia('(prefers-reduced-motion:reduce)').matches){w=Math.min(kmax(),Math.max(18,w));setz(cx,cy+(K.zu||0)/2*w/W,w);return;}
  w=Math.min(kmax(),Math.max(18,w));cy+=(K.zu||0)/2*w/W;const t0=performance.now(),D=650,go=t=>{if(my!==K.flug||!$('#karte'))return;const p=Math.min(1,Math.max(0,(t-t0)/D)),e=p<.5?4*p*p*p:1-(2-2*p)**3/2,b=von.w*(w/von.w)**e,f=Math.abs(w-von.w)<1?e:(b-von.w)/(w-von.w);setz(von.x+(cx-von.x)*f,von.y+(cy-von.y)*f,b);if(p<1)requestAnimationFrame(go);};requestAnimationFrame(go);}
function karteBuch(b){K.s=null;   // nur die Orte eines Buchs, und so weit weg, dass man sie sieht
  K.b=b;K.r=null;K.ord=null;gebietSetz(b?gebietBuch(b):null);const o=welt().o,L=o.orte.map((_,i)=>i).filter(i=>b&&gewicht(i)>0).map(i=>o.orte[i]);if(!L.length){karteZeig();return;}
  const X=L.map(p=>p[1]),Y=L.map(p=>p[2]),r=Math.max(.25,(Math.max(...X)-Math.min(...X))*.08);karteAuf(Math.min(...X)-r,Math.max(...Y)+r,Math.max(...X)+r+(Math.max(...X)-Math.min(...X))*.28,Math.min(...Y)-r);}
function karteZeig(){if(K.raf)return;K.raf=requestAnimationFrame(()=>{K.raf=0;const e=$('#karte');if(!e)return;const o=welt().o,[W,H0]=seite(),H=H0-(K.zu||0);e.classList.toggle('heute',!!K.heute);e.classList.toggle('hatsel',K.sel>=0);
  const h=klemm();const box=`${K.x} ${K.y} ${K.w} ${h}`,s=$('.kb svg',e);if(s)s.setAttribute('viewBox',box);else $('.kb',e).innerHTML=karteSvg(K.x,K.y,K.w,h,`<path class="gz" d="${o.heute.g[0]}"/><path class="gz um" d="${o.heute.g[1]}"/><path class="pk"/><path class="pk un"/><path class="rw"/><path class="rw da"/>`);
  gebietZeig(e);massZeig(e,W,h);
  const rk=K.r?K.r.id:K.b;const rk2=K.s?'s':rk;if(K.pk!==rk2||!$('.pk',e).getAttribute('d')){K.pk=rk2;for(const u of [0,1])$$('.pk',e)[u].setAttribute('d',K.r||K.s?'M0 0':o.orte.map((p,i)=>i).filter(i=>o.orte[i][4]===0&&!!o.orte[i][3]===!!u&&gewicht(i)>0).map(i=>{const [x,y]=kx(i);return `M${x.toFixed(1)} ${y.toFixed(1)}h0`;}).join('')||'M0 0');}   // jeder Ort ein Punkt, auch ohne Platz für den Namen
  {const L=K.r?K.r.s.map(s=>kx(s[0])):[],d=L=>L.length>1?'M'+L.map(q=>q.map(z=>z.toFixed(1)).join(' ')).join('L'):'M0 0';$$('.rw',e)[0].setAttribute('d',d(L));$$('.rw',e)[1].setAttribute('d',d(L.slice(0,K.st1)));}
  // Beschriftet wird, was Platz hat: zuerst der gewählte Ort, dann die am häufigsten genannten
  const f=W/K.w,frei=[...(K.zu&&$('#op').classList.contains('offen')?[]:[[0,H-60,Math.min(W,330),H]]),[W-64,0,W,120],[0,0,K.g?290:116,62],W<600?[W-100,H-96,W,H-54]:[W-160,H-44,W,H]],out=[];if(K.r)reisePunkte(f,W,H,frei,out);const DP=K.g&&!K.r?detailPunkte(f,W,H,frei):null;if(K.g)gebietNamen(f,W,H,frei,out);if(DP)detailNamen(DP,W,frei,out);if(K.s)sprachNamen(f,W,H,frei,out);const L=K.r||K.s?[]:(K.ord||(K.ord=o.orte.map((_,i)=>i).filter(i=>gewicht(i)>0).sort((a,b)=>rang(b)-rang(a))));
  // «Heute»: zuerst die drei wichtigsten Orte, dann die heutigen Länder, dann weitere Orte und die Städte
  let nB=0,HE=null,st=0;const namen=[],LN=K.heute?new Set(o.heute.l.map(x=>x[0])):null,he_=n=>{if(!HE)HE=heuteZeig(f,W,H,frei,out);if(n&&!st){st=1;HE(namen);}};for(const i of K.sel>=0?[K.sel,...L.filter(x=>x!==K.sel)]:L){if(LN){if(nB>=3&&!HE)he_();if(nB>=(W<600?7:16))he_(1);if(o.orte[i][4]===1&&LN.has(o.orte[i][0]))continue;}
    if(DP&&i!==K.sel&&DP.S.has(i)||K.g&&i!==K.sel&&!zurZeit(K.g).has(i))continue;if(K.g&&i!==K.sel&&(o.orte[i][4]===1||nB>=(W<600?7:18)))continue;
    const [mx,my]=kx(i),x=(mx-K.x)*f,y=(my-K.y)*f;if(x<4||y<4||x>W-4||y>H-4)continue;const n=o.orte[i][0],art=o.orte[i][4],hn=K.heute&&!art?heuteName(i):'',he=x+hn.length*6.3+14>W?'':hn,w=Math.max(n.length*7.2,he.length*6.3)+22,r=art?[x-w/2,y-12,x+w/2,y+12]:i===K.sel?[x-14,y-19,x+w*1.15+34,y+(he?30:19)]:[x-9,y-12,x+w,y+(he?27:12)];
    if(i!==K.sel&&frei.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]))continue;frei.push(r);nB++;if(he)namen.push(he);out.push(`<a class="kpt${art===1?' geb':art===2?' was':''}${i===K.sel?' on':''}${o.orte[i][3]?' un':''}" href="#/orte/${i}" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px">${esc(n)}${he?`<small>${esc(he)}</small>`:''}</a>`);if(out.length>70)break;}
  if(LN)he_(1);
  $('.kp',e).innerHTML=out.join('');});}
// Ansicht «Heute»: heutige Länder und Städte über der Karte; bei den Orten der Bibel steht dabei, wo sie heute liegen
const heuteName=i=>{const T=welt().o.t[i],h=T&&T.h||'';if(!h||/unbekannt|unsicher|umstritten$/.test(h))return '';const k=h.replace(/ \(.*\)/,'');return 'heute '+(k.length>26?k.split(',')[0]:k);};
function heuteZeig(f,W,H,frei,out){const o=welt().o,p=(a,b)=>[((a-o.lon0)*o.kx-K.x)*f,((o.la1-b)*o.s-K.y)*f],passt=r=>!frei.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]);
  for(const [n,P] of o.heute.l)for(const [a,b] of P){const [x,y]=p(a,b),w=n.length*(W<600?8.6:10.4)+8,r=[x-w/2,y-11,x+w/2,y+11];if(r[0]<2||r[2]>W-2||r[1]<2||r[3]>H-2||!passt(r))continue;frei.push(r);out.push(`<span class="hl" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px">${esc(n)}</span>`);break;}
  const hand=new Set(o.heute.l.map(x=>x[0]));for(const [n,,[a,b],br] of o.land){const [x,y]=p(a,b),w=n.length*(W<600?8.6:10.4)+8,r=[x-w/2,y-11,x+w/2,y+11];if(hand.has(n)||br*f<w*.9||r[0]<2||r[2]>W-2||r[1]<2||r[3]>H-2||!passt(r))continue;frei.push(r);out.push(`<span class="hl" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px">${esc(n)}</span>`);}
  return namen=>{let m=0;for(const [n,a,b] of o.heute.s){if(namen.some(h=>h.includes(n.split(' (')[0])))continue;   // die Städte kommen nach den wichtigsten Orten der Bibel
    const [x,y]=p(a,b),w=n.length*6.8+18,r=[x-7,y-11,x+w,y+11];if(x<4||y<8||r[2]>W-2||y>H-8||!passt(r))continue;frei.push(r);out.push(`<span class="hs" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px">${esc(n)}</span>`);if(++m>(W<600?8:18))break;}};}
function heuteUm(){K.heute=K.heute?0:1;mem.set('heute',K.heute);K.la=-2;landZeig(-1);const b=$('.kh');if(b)b.setAttribute('aria-pressed',!!K.heute);karteZeig();}
function karteZoom(k,cx,cy){const [W,H]=seite(),f=K.w/W;cx=cx??W/2;cy=cy??(H-(K.zu||0))/2;const mx=K.x+cx*f,my=K.y+cy*f,o=welt().o;K.flug=(K.flug||0)+1;K.w=Math.min(kmax(),Math.max(18,K.w/k));K.x=mx-cx*K.w/W;K.y=my-cy*K.w/W;karteZeig();}
// Reise: nummerierte Stationen; die gewählte ist gross, wer schon vorbei ist, liegt auf der kräftigen Linie
function reisePunkte(f,W,H,frei,out){const o=welt().o,S=K.r.s,an=K.st1-1,N=new Map();S.forEach((s,i)=>{const k=o.orte[s[0]].slice(1,3).join();N.has(k)?N.get(k).push(i):N.set(k,[i]);});
  const L=[...N.values()].sort((a,b)=>b.includes(an)-a.includes(an)||a[0]-b[0]).map(I=>{const [mx,my]=kx(S[I[0]][0]);return {I,x:(mx-K.x)*f,y:(my-K.y)*f};}).filter(p=>p.x>-9&&p.y>-9&&p.x<W+9&&p.y<H+9);
  for(const p of L)frei.push([p.x-12,p.y-12,p.x+12,p.y+12]);
  for(const {I,x,y} of L){const on=I.includes(an),n=o.orte[S[I[0]][0]][0],w=n.length*7.4+8,passt=r=>r[0]>2&&r[2]<W-2&&!frei.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]);
    const r=[[x+13,y-11,x+13+w,y+11,'re'],[x-13-w,y-11,x-13,y+11,'li'],[x-w/2,y+13,x+w/2,y+33,'un2'],[x-w/2,y-33,x+w/2,y-13,'ob']].find(r=>passt(r));if(r)frei.push(r);
    out.push(`<a class="rp${on?' on':''}${I[0]<K.st1?' da':''} ${r?r[4]:''}" href="#/orte/reise/${K.r.id}/${(on?an:I.find(i=>i>an)??I[0])+1}" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px" aria-label="${I[0]+1}. ${esc(n)}"><i>${(on?an:I[0])+1}</i>${r?`<b>${esc(n)}</b>`:''}</a>`);}}
// ------------------------------------------------------------------ Abspielen
// Reisen, Pläne und Gebiete laufen Schritt für Schritt von selbst. Jeder Schritt bleibt so lange, wie man zum Lesen braucht.
// Selbst blättern ist jederzeit möglich, es läuft von dort weiter. Am Schluss, beim Verlassen und im Hintergrund hält es an.
const SP={an:false,t:0,k:'',serie:'',tempo:1};
const serieVon=r=>r.zt?'z':r.bau?'b:'+r.bau:r.reise?'r:'+r.reise:r.geb?'g':'',spielbar=r=>!!serieVon(r)&&!!welt();
const spielKnopf=()=>`<button class="kn2 spk" data-do="spiel"></button>`;
function spielDauer(){const e=$('.btext .satz')||$('.rl .on small')||$('#ortkarte .satz');return Math.max(5000,2500+55*(e?e.textContent.length:0))*SP.tempo;}
function spielZeig(){for(const b of $$('[data-do=spiel]')){const t=SP.an?'Anhalten':'Abspielen';b.classList.toggle('laeuft',SP.an);b.innerHTML=(SP.an?IC.pause:IC.spiel)+(b.classList.contains('nb')?'':`<span>${t}</span>`);b.setAttribute('aria-label',t);b.dataset.tip=t;b.dataset.taste='Leertaste';}}
function spielTakt(){   // nach jedem Zeichnen: neuer Schritt, neue Zeit
  if(SP.an&&serieVon(cur)!==SP.serie)spielHalt();
  const k=serieVon(cur)+'/'+(cur.geb||cur.zt||'')+'/'+(cur.st||0);if(SP.an&&k!==SP.k){SP.k=k;clearTimeout(SP.t);if(!neighbours(cur)[1])spielHalt();else{const d=spielDauer();W.style.setProperty('--sd',d+'ms');SP.t=setTimeout(spielVor,d);}}
  spielZeig();}
function spielHalt(){SP.an=false;SP.k='';clearTimeout(SP.t);spielZeig();}
const spielZu=h=>{history.replaceState(null,'',h);show();};   // ohne Eintrag im Verlauf: «Zurück» führt vor das Abspielen
function spielVor(){if(!SP.an)return;if($('dialog[open]')){SP.t=setTimeout(spielVor,1000);return;}const z=neighbours(cur)[1];z?spielZu(z.h):spielHalt();}
const ersterSchritt=r=>r.zt?zeiten().erster:r.bau?`#/plaene/${r.bau}/1`:r.reise?`#/orte/reise/${r.reise}/1`:'#/orte/gebiet/'+welt().g.z[0].id;
const letzterSchritt=r=>r.zt?zeiten().letzter:r.bau?`#/plaene/${r.bau}/${bau(r.bau).s.length}`:r.reise?`#/orte/reise/${r.reise}/${reise(r.reise).s.length}`:'#/orte/gebiet/'+welt().g.z[welt().g.z.length-1].id;
function spielUm(){if(!spielbar(cur))return;if(SP.an){spielHalt();return;}SP.an=true;SP.k='';SP.serie=serieVon(cur);if(!neighbours(cur)[1]||cur.reise&&!cur.st)spielZu(ersterSchritt(cur));else spielTakt();}
document.addEventListener('visibilitychange',()=>{if(document.hidden&&SP.an)spielHalt();});
function karteReise(id,st,sofort){$('.og').classList.add('lauf');const R2=reise(id),neu=K.r!==R2;opKopf(esc(R2.n),st?`Station ${st} von ${R2.s.length}`:`${R2.s.length} Stationen`);if(neu||sofort)opAuf(true);K.r=R2;K.b='';K.sel=-1;K.st1=Math.min(R2.s.length,Math.max(0,st||0));const o=welt().o,P=R2.s.map(s=>o.orte[s[0]]);
  if(neu||!K.st1){const X=P.map(p=>p[1]),Y=P.map(p=>p[2]),a=Math.min(...X),b=Math.max(...X),c=Math.min(...Y),d=Math.max(...Y),r=Math.max(.2,(b-a)*.13,(d-c)*.1),q=r+(seite()[1]-(K.zu||0)<430?(d-c)*.25:0);karteAuf(a-r,d+q,b+r,c-q,sofort);}   // auf einer niedrigen Karte Platz für die Knöpfe oben und unten
  else{const [x,y]=kx(R2.s[K.st1-1][0]),[W,H0]=seite(),H=H0-(K.zu||0),h=K.w*H/W,rd=Math.max(.13,62/H);if(x<K.x+K.w*.12||x>K.x+K.w*.88||y<K.y+h*rd||y>K.y+h*(1-rd))karteFlug(x,y,K.w);else{K.flug=(K.flug||0)+1;karteZeig();}}   // ein noch laufender Flug zur vorigen Station hört auf, sonst trägt er diese aus dem Bild
  const e=$('#ortkarte'),n=K.st1,L=$('.rlauf',e),url=i=>`#/orte/reise/${id}${i?'/'+i:''}`;
  if(L&&L.dataset.r===id){laufHin(n,sofort);return;}
  // Die Liste wird einmal gezeichnet; beim Weitergehen gleitet sie, die aktuelle Station steht immer an derselben Stelle.
  e.innerHTML=`<div class="rkopf"><p><b>${esc(R2.n)}</b><small aria-live="polite"></small></p><p class="rk"></p></div><div class="rlauf" data-r="${id}" tabindex="-1"><p class="satz ot">${esc(R2.t)}</p>`+
    `<ol class="rl">${R2.s.map((s,i)=>`<li><a href="${url(i+1)}"><i>${i+1}</i><span><b>${esc(o.orte[s[0]][0])}</b><small>${esc(s[2])}</small></span></a><div class="mehr"><p><a class="kn2" href="${refHref(s[1])}">${esc(refText(s[1]))}</a><a class="kn2" href="#/orte/${s[0]}">Zum Ort</a></p></div></li>`).join('')}</ol>`+
    `<div class="rende"><p class="neben"><small>Menschen</small>${R2.p.map(x=>`<a href="#/menschen/${x}">${esc(mensch(x).n)}</a>`).join('')}</p><p class="neben"><small>Zeit</small><a href="#/zeit/${R2.e}">${esc(epoche(R2.e).kurz)}</a></p>`+
    `<p class="leise" style="margin-top:16px">${R2.u?esc(R2.u)+' ':''}Die Linie verbindet die Orte gerade; der wirkliche Weg ist meist nicht bekannt. Entwurf, fachlich noch nicht geprüft.</p></div><div class="rluft"></div></div>`;
  e.scrollTop=0;for(const k of ['wheel','touchstart','pointerdown'])$('.rlauf',e).addEventListener(k,()=>{LAUF++;},{passive:true});laufHin(n,true);}
let LAUF=0;const ANKER=56;   // so weit unter dem Kopf steht die aktuelle Station; darüber bleibt ein Rest der vorigen sichtbar
const schrittKnoepfe=(zurueck,vor,anfang)=>`${zurueck?`<a class="kn2 rund" href="${zurueck}" aria-label="Zurück" ${tip('Zurück','←')}>${IC.zurueck}</a>`:`<span class="kn2 rund aus" aria-hidden="true">${IC.zurueck}</span>`}${spielKnopf()}<a class="kn1" href="${vor||anfang}" ${tip(vor?'Weiter':'Von vorn',vor?'→':'')}>${vor?'Weiter ›':'Von vorn'}</a>`;
function laufHin(n,sofort){const e=$('#ortkarte'),R2=K.r,url=i=>`#/orte/reise/${R2.id}${i?'/'+i:''}`,L=$('.rlauf',e),A=$$('.rl>li',L),x=A[n-1],my=++LAUF,oben=y=>y.getBoundingClientRect().top-L.getBoundingClientRect().top,von=x?oben(x):0,s0=L.scrollTop;
  $('#op .gkt span').textContent=$('.rkopf small',e).textContent=n?`Station ${n} von ${A.length}`:`${A.length} Stationen`;$('.rk',e).innerHTML=schrittKnoepfe(n?url(n-1):'',n<A.length?url(n+1):'',url(0));
  A.forEach((y,i)=>{y.classList.toggle('on',i===n-1);y.classList.toggle('da',i<n-1);const a=$('a',y);i===n-1?a.setAttribute('aria-current','step'):a.removeAttribute('aria-current');$('.mehr',y).inert=i!==n-1;});
  $('.rluft',L).style.height=L.clientHeight+'px';   // Luft, damit auch die letzte Station den Platz erreicht; am Ende nur so viel wie nötig
  const ziel=x?ANKER:0,luft=()=>{const r=$('.rluft',L),q=x||A[0];r.style.height=Math.max(0,L.clientHeight-ANKER-(r.getBoundingClientRect().top-q.getBoundingClientRect().top))+'px';};
  L.classList.toggle('sofort',!!sofort);const setz=p=>{if(x)L.scrollTop+=oben(x)-(von+(ziel-von)*p);else L.scrollTop=s0*(1-p);};if(x)setz(0);
  if(sofort||matchMedia('(prefers-reduced-motion:reduce)').matches){L.classList.add('sofort');setz(1);luft();return;}
  const t0=performance.now(),D=520,go=t=>{if(my!==LAUF||!L.isConnected)return;const p=Math.min(1,Math.max(0,(t-t0)/D));setz(1-(1-p)**3);if(p<1)requestAnimationFrame(go);else luft();};requestAnimationFrame(go);}
// Gebiete: wer zu welcher Zeit wo lebte oder herrschte (gebiete.txt). Bei Reisen und Büchern erscheinen sie von selbst, wenn sie zur Zeit passen.
const ringe=R=>{const o=welt().o;return R.map(r=>'M'+r.map(([a,b])=>`${((a-o.lon0)*o.kx).toFixed(1)} ${((o.la1-b)*o.s).toFixed(1)}`).join('L')+'Z').join('');};
const gebiet=id=>welt().g.z.find(g=>g.id===id),gebietZeit=e=>K.gaus?null:welt().g.z.find(g=>g.e===e)||null,gebietBuch=b=>{const Z=welt().z.filter(e=>e.b.some(x=>x[0]===b));return Z.length===1?gebietZeit(Z[0].id):null;};
const jahreG=g=>({juda:'722 bis 586 v. Chr.',geteilt:'930 bis 722 v. Chr.'})[g.id]||(epoche(g.e).von?jahre(epoche(g.e)):epoche(g.e).kurz);
const imRing=(R,x,y)=>R.reduce((n,r)=>r.reduce((n,[a,b],i)=>{const [c,d]=r[(i+1)%r.length];return (b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a?!n:n;},n),false);
const gebieteVon=i=>{const p=welt().o.orte[i];return p[3]||p[4]?[]:welt().g.z.flatMap(g=>{const n=g.g.findIndex(x=>imRing(x.p,p[1],p[2]));return n<0?[]:[[g,n]];});};
function gebietSetz(g,n=-1,w=false){K.g=g||null;K.gn=n;K.gw=w;}
function gebietZeig(e){const k=K.g?K.g.id+K.gn:'',b=$('.kgz',e);if(K.gp===k)return;K.gp=k;b.hidden=!K.g;if(K.g){b.innerHTML=`${esc(K.g.k)}${IC.zu}`;b.setAttribute('aria-label',`Gebiete ausblenden: ${K.g.n}`);}e.classList.toggle('hatgb',!!K.g);
  $('.gbs',e).innerHTML=K.g?K.g.g.map((x,i)=>`<path data-gb="${i}" class="gf${x.c}${K.gn<0?'':i===K.gn?' an':' aus'}" d="${ringe(x.p)}"/>`).join(''):'';}
function gebietNamen(f,W,H,frei,out){const o=welt().o,sel=[];if(K.sel>=0){const [a,b]=kx(K.sel),x=(a-K.x)*f,y=(b-K.y)*f;sel.push([x-14,y-19,x+o.orte[K.sel][0].length*8.5+52,y+19]);}const A=K.g.g.map((x,i)=>[x,i]).sort((a,b)=>(b[1]===K.gn)-(a[1]===K.gn));
  for(const [x,i] of A){const X=((x.m[0]-o.lon0)*o.kx-K.x)*f,Y=((o.la1-x.m[1])*o.s-K.y)*f,n=x.n.replace(/ \(.*\)/,''),w=n.length*(W<600?7.4:8.6)+10,plaetze=[[0,0],[0,-12],[0,12],[0,-22],[0,22],[-26,0],[26,0],[-22,-16],[22,-16],[-22,16],[22,16],[0,-36],[0,36],[-45,0],[45,0]].map(([a,b])=>[[X+a-w/2,Y+b-12,X+a+w/2,Y+b+12],a,b]),frei2=ohne=>plaetze.find(([r,a,b])=>r[0]>=2&&r[2]<=W-2&&r[1]>=2&&r[3]<=H-2&&imRing(x.p,(K.x+(X+a)/f)/o.kx+o.lon0,o.la1-(K.y+(Y+b)/f)/o.s)&&![...sel,...frei].some(q=>!(ohne&&q.dp!==undefined)&&r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1])),[r,dx,dy]=frei2(false)||frei2(true)||[];if(!r)continue;for(const q of frei)if(q.dp!==undefined&&r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1])K.ohne.add(q.dp);frei.push(r);
    out.push(`<a class="gbn${i===K.gn?' an':''}" data-gn="${i}" href="#/orte/gebiet/${K.g.id}/${i+1}" style="left:${(X+dx).toFixed(1)}px;top:${(Y+dy).toFixed(1)}px">${esc(n)}</a>`);}}
// Wichtige Orte einer Zeit: Hauptstädte, Heiligtümer, Zufluchtsstädte … Das Zeichen steht immer da, der Name, wo Platz ist.
const DART={haupt:['Hauptstädte','<path d="M8 2.600l1.700 3.500 3.800.500-2.800 2.700.700 3.800L8 11.300l-3.400 1.800.7-3.800L2.500 6.600l3.800-.5z"/>'],heilig:['Heiligtümer','<path d="M3 13V8l5-4.500L13 8v5zM6.700 13V9.500h2.600V13"/>'],zuflucht:['Zufluchtsstädte','<path d="M8 2.500l5 1.800v3.500c0 3-2 5-5 6-3-1-5-3-5-6V4.300z"/>'],prophet:['Propheten','<path d="M3 3.500h10v7H7.500L4.500 13v-2.500H3z"/>'],kampf:['Umkämpft','<path d="M3 3l10 10M13 3 3 13"/>'],bau:['Hier wird gebaut','<path d="M2.500 12.500h11M4 12.500v-4h8v4M6 8.500v-4h4v4"/>'],jesus:['Orte im Leben Jesu','<path d="M8 2.500v11M4.500 6h7"/>']};
const dz=a=>`<svg viewBox="0 0 16 16" aria-hidden="true">${DART[a][1]}</svg>`;
function detailPunkte(f,W,H,frei){K.ohne=new Set();const S=new Set(),L=[];for(const [i,art] of K.g.o){S.add(i);if(i===K.sel)continue;const [mx,my]=kx(i),x=(mx-K.x)*f,y=(my-K.y)*f,m=[x-10,y-10,x+10,y+10];
    if(x<8||y<8||x>W-8||y>H-8||frei.some(q=>m[0]<q[2]&&m[2]>q[0]&&m[1]<q[3]&&m[3]>q[1]))continue;m.dp=i;frei.push(m);L.push([i,art,x,y]);}return {S,L};}
function detailNamen({L},W,frei,out){for(const [i,art,x,y] of L){if(K.ohne.has(i))continue;const n=welt().o.orte[i][0],w=n.length*7.2+6,r=[[x+11,y-10,x+11+w,y+10,'re'],[x-11-w,y-10,x-11,y+10,'li']].find(r=>r[0]>2&&r[2]<W-2&&!frei.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]));if(r)frei.push(r);
    out.push(`<a class="dp d-${art} ${r?r[4]:''}" href="#/orte/${i}" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px" aria-label="${esc(n)}, ${DART[art][0]}"><i>${dz(art)}</i>${r?`<b>${esc(n)}</b>`:''}</a>`);}}
// Neben den Gebieten einer Zeit stehen nur Orte, die in den Büchern dieser Zeit vorkommen: kein Kafarnaum bei Nehemia
const zurZeit=g=>{if(!g.zz){const e=epoche(g.e);g.zz=new Set(welt().o.orte.map((_,i)=>i).filter(i=>ortZeiten(i).has(e)));}return g.zz;};
function detailListe(g,x){const o=welt().o,L=g.o.filter(d=>!x||imRing(x.p,o.orte[d[0]][1],o.orte[d[0]][2])),A=[...new Set(L.map(d=>d[1]))];
  return A.map(a=>`<h3 class="dh"><i class="d-${a}">${dz(a)}</i>${DART[a][0]}</h3><div class="oe">${L.filter(d=>d[1]===a).map(d=>`<p><a href="#/orte/${d[0]}"><b>${esc(o.orte[d[0]][0])}</b></a> ${rich(d[3])} <span class="leise">${rich(`[[${d[2]}]]`)}</span></p>`).join('')}</div>`).join('');}
// Könige der Reihe nach, der Balken zeigt die Regierungsjahre aus den Königsbüchern; zwei Reiche stehen nebeneinander
function koenigeHtml(g,nur){const R3=[...new Set(g.kg.map(k=>k[0]))].filter(r=>!nur||r===nur),mx=Math.max(1,...g.kg.map(k=>k[6]));if(!R3.length)return '';
  return `<h3>${R3.length>1?'Die Könige nebeneinander':'Die Könige'}</h3><div class="kgs">${R3.map(r=>`<section>${R3.length>1?`<h4>${esc(r)}</h4>`:''}<ol>${g.kg.filter(k=>k[0]===r).map(([,n,p,ref,d,s,j])=>`<li><details name="kg"><summary><b>${esc(n)}</b>${d?`<small>${esc(d)}</small>`:''}<i style="--w:${(j/mx*100).toFixed(0)}%"></i></summary><p>${rich(s)} ${rich(`[[${ref}]]`)}${p?` · <a href="#/menschen/${p}">Zum Stammbaum</a>`:''}</p></details></li>`).join('')}</ol></section>`).join('')}</div><p class="leise">Die Dauer steht so in der Bibel. Zum Teil regierten Vater und Sohn gleichzeitig, darum lassen sich die Zahlen nicht einfach zusammenzählen.</p>`;}
function karteGebiet(id,n,sofort){const g=gebiet(id),neu=K.g!==g||K.r||K.b||K.sel>=0;K.r=null;K.b='';K.sel=-1;K.ord=null;K.gaus=false;gebietSetz(g,n?Math.min(n,g.g.length)-1:-1,true);opKopf(esc(K.gn>=0?g.g[K.gn].n:g.n),K.gn>=0?esc(g.n):jahreG(g));if(neu||sofort||n)opAuf(true);
  if(neu||sofort){const P=g.g.flatMap(x=>x.p.flat()).filter(p=>p[1]>30.2&&p[1]<33.75&&p[0]<36.5&&p[0]>33.9),X=P.map(p=>p[0]),Y=P.map(p=>p[1]);karteAuf(Math.min(...X)-.15,Math.max(...Y)+.1,Math.max(...X)+.15,Math.min(...Y)-.1,sofort);}else karteZeig();
  const e=$('#ortkarte'),x=g.g[K.gn],o=welt().o;e.scrollTop=0;
  const orte=x?o.orte.map((_,i)=>i).filter(i=>!o.orte[i][3]&&!o.orte[i][4]&&o.t[i]&&imRing(x.p,o.orte[i][1],o.orte[i][2])).sort((a,b)=>rang(b)-rang(a)).slice(0,8):[];
  e.innerHTML=`<nav class="gzt" aria-label="Zeit">${welt().g.z.map(y=>`<a href="#/orte/gebiet/${y.id}"${y===g?' aria-current="true"':''}>${esc(y.k)}</a>`).join('')}</nav>`+
    (x?`<div class="rs"><small>${esc(g.n)}</small><h3><i class="gf${x.c}"></i>${esc(x.n)}</h3><p>${rich(x.t)}</p><p><a class="kn2" href="${refHref(x.r)}">${esc(refText(x.r))}</a></p>${orte.length?`<p class="neben"><small>Orte darin</small>${orte.map(i=>`<a href="#/orte/${i}">${esc(o.orte[i][0])}</a>`).join('')}</p>`:''}</div>`:`<h2>${esc(g.n)}</h2><p class="leise">${jahreG(g)}</p><p class="satz ot">${rich(g.t)}</p><p class="rk"><a class="kn2" href="${refHref(g.r)}">${esc(refText(g.r))}</a>${spielKnopf()}</p>`)+
    (x?detailListe(g,x):'')+`<ul class="gbl">${g.g.map((y,i)=>`<li><a href="#/orte/gebiet/${id}/${i+1}"${i===K.gn?' aria-current="true"':''}><i class="gf${y.c}"></i><span><b>${esc(y.n)}</b>${i===K.gn?'':`<small>${plain(y.t)}</small>`}</span></a></li>`).join('')}</ul>`+
    (x?'':detailListe(g))+koenigeHtml(g,x?({'Israel (Nordreich)':'Israel','Juda (Südreich)':'Juda','Juda':'Juda','Israel':'Alle Stämme'})[x.n]||'-':'')+`<p class="neben"><small>Zeit</small><a href="#/zeit/${g.e}">${esc(epoche(g.e).kurz)}</a></p><p class="leise" style="margin-top:16px">${rich(g.u)} Die Grenzen sind darum grob gezeichnet. Entwurf, fachlich noch nicht geprüft.</p>`;zeitMitte();}
// ------------------------------------------------------------------ Sprachen: was man wann wo sprach (sprachen.txt). Weiche Flächen ohne Rand, weil niemand die Grenzen kennt.
const SPROLLE={Alltag:'im Alltag',Amt:'für Ämter und Briefe',Schrift:'zum Lesen und Schreiben'};
const sprachZeit=id=>welt().sp.z.find(z=>z.id===id),sprachEpoche=e=>welt().sp.z.find(z=>z.e.includes(e)),spr=k=>welt().sp.s[k];
const sprachHaupt=z=>[...new Set(z.r.flatMap(r=>r.s.filter(s=>s[1].includes('Alltag')&&s[0]!=='andere').map(s=>spr(s[0]).n)))].slice(0,3).join(', ');
const sprachPunkt=(k,n=1)=>`<span class="sp"><i style="--sp:var(--l-${spr(k).f})"></i>${n?esc(spr(k).n):''}</span>`;
const hoerZeile=(h,z)=>`<a class="vw" href="${refHref(h.r)}"><b>${esc(refText(h.r))}</b><span><strong>${esc(h.n)}</strong> ${esc(h.t)} <small class="sps">${h.s.map(k=>sprachPunkt(k)).join('')}</small></span></a>`;
function karteSprachen(id,n,sofort,war){const z=sprachZeit(id),neu=!war||war.z!==z;K.s={z,n:n?Math.min(n,z.r.length)-1:-1};const x=z.r[K.s.n],e=$('#ortkarte');
  opKopf(esc(x?x.n:z.n),esc(x?z.n:sprachHaupt(z)));if(neu||sofort||x)opAuf(true);
  // Gibt es mehrere kleine Räume im Land, füllen sie das Bild; ein fernes Reich erreicht man über die Liste
  const nahR=z.r.filter(r=>r.km<=100),R3=nahR.length>2?nahR:z.r,sicht=()=>{const [W,H]=seite(),o=welt().o,h=K.w*(H-(K.zu||0))/W,a=(x.m[0]-o.lon0)*o.kx,b=(o.la1-x.m[1])*o.s;return a>K.x&&a<K.x+K.w&&b>K.y&&b<K.y+h;};
  const fern=x&&(neu||sofort?!R3.includes(x):!sicht());
  if(neu||sofort||fern){const o=(fern?[x]:R3).map(r=>{const y=r.km/111,k=y/Math.cos(r.m[1]*Math.PI/180);return [r.m[0]-k*.8,r.m[1]+y*.8,r.m[0]+k*.8,r.m[1]-y*.8];});karteAuf(Math.min(...o.map(q=>q[0])),Math.max(...o.map(q=>q[1])),Math.max(...o.map(q=>q[2])),Math.min(...o.map(q=>q[3])),sofort);}
  else{K.flug=(K.flug||0)+1;karteZeig();}
  const zeile=r=>`<span class="sprs">${r.s.map(([k,R3])=>`<span>${sprachPunkt(k)} <small>${R3.map(y=>SPROLLE[y]).join(', ')}</small></span>`).join('')}</span>`,da=[...new Set([...z.r.flatMap(r=>r.s.map(s=>s[0])),...z.h.flatMap(h=>h.s)])];
  e.scrollTop=0;e.innerHTML=`<nav class="gzt" aria-label="Zeit">${welt().sp.z.map(y=>`<a href="#/orte/sprachen/${y.id}"${y===z?' aria-current="true"':''}>${esc(y.k)}</a>`).join('')}</nav>`+
    (x?`<div class="rs"><small>${esc(z.n)}</small><h3>${esc(x.n)}</h3>${zeile(x)}<p>${rich(x.t)}</p></div>`:`<h2>${esc(z.n)}</h2><p class="satz ot">${rich(z.t)}</p>`)+
    `<h3>Was man wo sprach</h3><ul class="gbl">${z.r.map((r,i)=>`<li><a href="#/orte/sprachen/${id}/${i+1}"${i===K.s.n?' aria-current="true"':''}><span><b>${esc(r.n)}</b>${i===K.s.n?'':zeile(r)}</span></a></li>`).join('')}</ul>`+
    (z.h.length?`<h3>In der Bibel zu hören</h3><div class="oe">${z.h.map(h=>hoerZeile(h,z)).join('')}</div>`:'')+
    `<h3>Die Sprachen</h3><dl class="sliste">${da.map(k=>`<div><dt>${sprachPunkt(k)}</dt><dd>${esc(spr(k).t)} <small>In der Bibel: ${esc(spr(k).b)}.</small></dd></div>`).join('')}</dl>`+
    `<p class="neben"><small>Zeit</small>${z.e.map(y=>`<a href="#/zeit/${y}">${esc(epoche(y).kurz)}</a>`).join('')}</p><p class="leise" style="margin-top:16px">${esc(z.u)} Die Farben auf der Karte zeigen ungefähre Räume, keine Grenzen. Entwurf, fachlich noch nicht geprüft.</p>`;zeitMitte();}
function sprachNamen(f,W,H,frei,out){const o=welt().o,z=K.s.z,P=(a,b)=>[((a-o.lon0)*o.kx-K.x)*f,((o.la1-b)*o.s-K.y)*f],L=z.r.map((r,i)=>[r,i]);
  for(const [r,i] of [...L].sort((a,b)=>b[0].km-a[0].km)){const [x,y]=P(...r.m),q=r.km/111*o.s*f,[a,b]=r.s.map(s=>`var(--l-${spr(s[0]).f})`);
    out.push(`<i class="sraum${K.s.n<0?'':i===K.s.n?' an':' aus'}" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${(2*q).toFixed(0)}px;height:${(2*q).toFixed(0)}px;--a:${a};--b:${b||a}"></i>`);}
  const passt=r=>r[0]>2&&r[2]<W-2&&r[1]>2&&r[3]<H-2&&!frei.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]),ver=[[0,0],[0,-26],[0,26],[0,-48],[0,48],[-50,0],[50,0],[-60,-30],[60,-30],[-60,30],[60,30],[0,-72],[0,72],[-90,0],[90,0]];
  for(const [r,i] of L.sort((a,b)=>(b[1]===K.s.n)-(a[1]===K.s.n))){const [x,y]=P(...r.m);if(x<-40||y<-40||x>W+40||y>H+40)continue;
    const stufen=[[2,r.s.slice(0,2).reduce((n,s)=>n+spr(s[0]).n.length*7+24,0)+(r.s.length>2?22:0)],[1,spr(r.s[0][0]).n.length*7+24+(r.s.length>1?22:0)],[0,r.s.length*16]];let da=null;
    for(const [n0,b] of stufen){const n=Math.min(n0,r.s.length);const w=Math.max(b,r.n.length*7.6)+22;for(const [dx,dy] of ver){const q=[x+dx-w/2,y+dy-23,x+dx+w/2,y+dy+23];if(passt(q)){da=[n,dx,dy,q];break;}}if(da)break;}
    if(!da)continue;const [n,dx,dy,q]=da,m=r.s.length-n;frei.push(q);
    out.push(`<a class="spn${i===K.s.n?' on':''}" href="#/orte/sprachen/${z.id}/${i+1}" style="left:${(x+dx).toFixed(1)}px;top:${(y+dy).toFixed(1)}px" aria-label="${esc(r.n)}: ${esc(r.s.map(s=>spr(s[0]).n).join(', '))}"><b>${esc(r.n)}</b><span>${n?r.s.slice(0,n).map(s=>sprachPunkt(s[0])).join('')+(m?`<em>+${m}</em>`:''):r.s.map(s=>sprachPunkt(s[0],0)).join('')}</span></a>`);}}
const sprachBeiStelle=(b,ks)=>welt().sp.z.flatMap(z=>z.h.filter(h=>{const p=pt(h.r);return p.b===b&&ks.some(q=>q.c===p.c&&q.v===p.v);}));
const sprachKurz=e=>{const z=e&&sprachEpoche(e.id);return z?`${rich(z.s)} <a class="spk2" href="#/orte/sprachen/${z.id}">Karte der Sprachen</a>`:'';};
function gebietWeg(){if(K.gw){location.hash='#/orte';return;}K.gaus=true;gebietSetz(null);karteZeig();}
// Massstab: ein runder Wert, der in den Balken passt; gerechnet für die Mitte der Karte, weil sie weiter nördlich gedehnter ist
function massZeig(e,W,h){const o=welt().o,b=o.la1-(K.y+h/2)/o.s,kmPx=K.w/W/o.kx*111.32*Math.cos(b*Math.PI/180),max=(W<600?72:130)*kmPx,z=10**Math.floor(Math.log10(max)),n=[5,2,1].find(x=>x*z<=max)*z,m=$('.kmass',e);K.mass=[n,n/kmPx];
  $('span',m).textContent=n>=1?n.toLocaleString('de-CH')+' km':n*1000+' m';m.style.setProperty('--b',(n/kmPx).toFixed(1)+'px');}
function karteStand(r,sofort){const von=kwahl(),warS=K.s;K.s=null;if(r.spr){K.r=null;K.b='';K.sel=-1;K.ord=null;gebietSetz(null);$('.og').classList.remove('lauf');karteSprachen(r.spr,r.st,sofort,warS);}else if(r.reise){gebietSetz(gebietZeit(reise(r.reise).e));karteReise(r.reise,r.st,sofort);}else if($('.og').classList.remove('lauf'),r.geb)karteGebiet(r.geb,r.st,sofort);else{const zurueck=r.id===undefined&&(warS||K.r||K.g&&!K.b);if(zurueck)gebietSetz(null);if(K.r||zurueck){K.r=null;K.ord=null;if(zurueck&&!sofort)karteAuf(...GEBIET.alles);}ortWahl(r.id===undefined?-1:r.id,sofort);}if(von!==kwahl()&&$('#kwahl'))$('#kwahl').innerHTML=karteAuswahl();}
// Unter der Maus: das ganze Gebiet, auch wenn sie auf seinem Namen steht
function gebietHin(i){$$('#karte .gbs path').forEach(p=>p.classList.toggle('hin',+p.dataset.gb===i));}
function landZeig(i){const e=$('#karte');if(!e||K.la===i)return;K.la=i;$$('.ls .an',e).forEach(x=>x.classList.remove('an'));const b=$('.kl',e),p=i>=0&&K.heute&&$(`.ls [data-l="${i}"]`,e);if(p)p.classList.add('an');b.hidden=!p;if(p)b.textContent='Heute: '+welt().o.land[i][0];}
const JER=[35.234,31.777],km=(a,b)=>{const r=Math.PI/180,x=(b[0]-a[0])*r*Math.cos((a[1]+b[1])/2*r),y=(b[1]-a[1])*r;return Math.hypot(x,y)*6371;};
const RI=['östlich','nordöstlich','nördlich','nordwestlich','westlich','südwestlich','südlich','südöstlich'];
function lage(i){const p=welt().o.orte[i];if(p[4]||p[3])return ['','Gebiet','Gewässer'][p[4]];const q=[p[1],p[2]],d=km(JER,q);if(d<2.5)return p[0]==='Jerusalem'?'':'in Jerusalem';   // Luftlinie, gerechnet aus den Koordinaten
  const w=Math.atan2(q[1]-JER[1],(q[0]-JER[0])*.85)*180/Math.PI,n=d<20?Math.round(d):d<200?Math.round(d/5)*5:Math.round(d/50)*50;return `${n} km ${RI[(Math.round(w/45)+8)%8]} von Jerusalem`;}
const nahe=i=>{const o=welt().o.orte,p=o[i],q=[p[1],p[2]],R=km(JER,q)>350?450:45,L=[],da=new Set([p[0]]);for(const [d,x] of o.map((y,j)=>[km(q,[y[1],y[2]]),j]).filter(y=>y[0]<R&&y[0]>.6).sort((a,b)=>a[0]-b[0])){const y=o[x];if(y[4]||y[3]||da.has(y[0])||!welt().o.t[x])continue;da.add(y[0]);L.push([x,d]);if(L.length>5)break;}return L;};
function ortZeiten(i){const N=new Map();for(const [b,L] of Object.entries(ortStellen()[i]||{}))for(const [c] of L){const e=welt().z.find(e=>e.b.some(([x,k])=>x===b&&(!k||k.split(',').some(t=>{const [a,z]=t.split('–').map(Number);return c>=a&&c<=(z||a);}))));if(e)N.set(e,(N.get(e)||0)+1);}return N;}
function ortWahl(i,sofort){K.sel=i;K.s=null;const e=$('#ortkarte'),o=welt().o.orte[i];if(i<0||!o){const n=welt().o.orte.length;opKopf(K.b?`Orte in ${esc(BOOK[K.b].de)}`:`${n} Orte der Bibel`,'Gebiete, Sprachen, Reisen und Pläne');opAuf(false);e.scrollTop=0;e.innerHTML=`<p class="satz">${n} Orte. Tippe einen Namen oder Punkt an, sieh dir die Gebiete einer Zeit an oder folge einer Reise.</p><h3>Wer lebte wo?</h3><div class="rw2">${welt().g.z.map(g=>`<a href="#/orte/gebiet/${g.id}"><b>${esc(g.n)}</b><small>${jahreG(g)}</small></a>`).join('')}</div><h3>Welche Sprache sprach man wo?</h3><div class="rw2">${welt().sp.z.map(z=>`<a href="#/orte/sprachen/${z.id}"><b>${esc(z.k)}</b><small>${esc(sprachHaupt(z))}</small></a>`).join('')}</div><h3>Reisen</h3><div class="rw2">${welt().r.map(r=>`<a href="#/orte/reise/${r.id}"><b>${esc(r.n)}</b><small>${esc(epoche(r.e).kurz)} · ${r.s.length} Stationen</small></a>`).join('')}</div><p style="margin-top:20px"><a class="kn2" href="#/plaene">Pläne von Städten und Bauwerken</a></p>`;karteZeig();return;}
  opKopf(esc(o[0]),[['Ort','Gebiet','Gewässer'][o[4]],o[3]?'Lage unsicher':'',o[4]||o[3]?'':lage(i)].filter(Boolean).join(' · '));opAuf(true);
  const [x,y]=kx(i),weit=o[1]<29||o[1]>40;karteFlug(x,y,weit?Math.min(700,Math.max(K.w,420)):K.w>300||K.w<40?(o[4]===1?260:150):K.w,sofort);
  const S=Object.entries(ortStellen()[i]||{}).sort((a,b)=>BOOK[a[0]].i-BOOK[b[0]].i),M=einzelne().filter(x=>mensch(x).o===i);
  const T=welt().o.t[i],Z=ortZeiten(i),nz=Math.max(1,...Z.values()),LA=o[4]||o[3]?'':lage(i),nb=nahe(i),hg=(welt().o.bg[i]||[]).map(t=>welt().o.hg[t]);
  const wann=[...Z].sort((a,b)=>welt().z.indexOf(a[0])-welt().z.indexOf(b[0]));
  e.scrollTop=0;e.innerHTML=`<h2>${esc(o[0])}</h2><p class="leise">${[['Ort','Gebiet','Gewässer'][o[4]],o[3]?'Lage unsicher':'',LA,T&&T.h?'heute: '+esc(T.h):''].filter(Boolean).join(' · ')}</p>`+
    (T?`<p class="satz ot">${rich(T.t)}</p>`:'')+
    ((B=>B.length?`<div class="bzl">${B.map(b=>`<a href="#/plaene/${b.id}">${bauKlein(b)}<span><b>${esc(bauTitel(b))}</b><small>${esc(bauKurz(b))}, mit Plan</small></span></a>`).join('')}</div>`:'')(welt().bz.filter(b=>b.o.includes(i))))+
    (T&&T.e.length?`<h3>Was hier geschieht</h3><div class="oe">${T.e.map(([r,t])=>`<a class="vw" href="${refHref(r)}"><b>${esc(refText(r))}</b><span>${rich(t)}</span></a>`).join('')}</div>`:'')+
    (L=>L.length?`<h3>Sprachen, die man hier hört</h3><div class="oe">${L.map(([z,h])=>hoerZeile(h,z)).join('')}</div>`:'')(welt().sp.z.flatMap(z=>z.h.filter(h=>h.o===i).map(h=>[z,h])))+
    (hg.length?`<h3>Hintergrund</h3>${hg.map(x=>hgHtml(x)).join('')}`:'')+
    (wann.length?`<h3>In welcher Zeit der Ort vorkommt</h3><div class="oz">${wann.map(([z,n])=>`<a href="#/zeit/${z.id}"><span>${esc(z.kurz)}</span><i style="--w:${Math.max(3,n/nz*100).toFixed(0)}%"></i><small>${n}</small></a>`).join('')}</div>`:'')+
    ((x=>x.length?`<h3>Zu wem der Ort gehörte</h3><div class="ogb">${x.map(([g,n])=>`<a href="#/orte/gebiet/${g.id}/${n+1}"><small>${esc(g.k)}</small><i class="gf${g.g[n].c}"></i><b>${esc(g.g[n].n)}</b></a>`).join('')}</div>`:'')(gebieteVon(i)))+
    ((x=>x.length?`<p class="neben"><small>Reisen</small>${x.map(r=>`<a href="#/orte/reise/${r.id}/${r.s.findIndex(s=>s[0]===i)+1}">${esc(r.n)}</a>`).join('')}</p>`:'')(welt().r.filter(r=>r.s.some(s=>s[0]===i))))+
    (M.length?`<p class="neben"><small>Menschen</small>${M.sort((a,b)=>entry(b)-entry(a)).slice(0,12).map(x=>`<a href="#/menschen/${x}">${esc(mensch(x).n)}</a>`).join('')}</p>`:'')+
    (nb.length?`<p class="neben"><small>In der Nähe</small>${nb.map(([x,d])=>`<a href="#/orte/${x}">${esc(welt().o.orte[x][0])} <i>${d<10?d.toFixed(0)||1:Math.round(d)} km</i></a>`).join('')}</p>`:'')+
    stellenHtml(S);}
// Alle Stellen eines Orts, nach Büchern, jede anklickbar.
function stellenHtml(S){const n=S.reduce((n,x)=>n+x[1].length,0),a=b=>([c,v])=>`<a href="${refHref(`${b}.${c}.${v}`)}">${c},${v}</a>`;
  const buch=([b,L])=>`<div><b>${esc(BOOK[b].de)}</b>${L.slice(0,8).map(a(b)).join('')}${L.length>8?`<details><summary>${L.length-8} weitere</summary>${L.slice(8).map(a(b)).join('')}</details>`:''}</div>`,k=S.length>7?5:S.length;
  return `<h3>${n===1?'Die Stelle in der Bibel':`Alle ${n} Stellen in der Bibel`}</h3><div class="ost">${S.slice(0,k).map(buch).join('')}</div>${S.length>k?`<details class="mehr"><summary>In ${S.length-k} weiteren Büchern</summary><div class="ost">${S.slice(k).map(buch).join('')}</div></details>`:''}`;}
function karteStart(r){K.ord=null;K.gp=null;K.gaus=false;if(!K.b)gebietSetz(null);K.la=-1;K.pk=null;if(!K.w)karteAuf(...GEBIET.alles,true);else klemm();karteStand(r,true);
  const e=$('#karte'),P=new Map();let weg=0;
  e.addEventListener('wheel',v=>{v.preventDefault();const r=e.getBoundingClientRect();karteZoom(Math.exp(-v.deltaY*(v.ctrlKey?.012:.003)),v.clientX-r.left,v.clientY-r.top);},{passive:false});
  e.addEventListener('pointerdown',v=>{if(v.target.closest('button')){weg=0;return;}P.set(v.pointerId,[v.clientX,v.clientY]);K.flug=(K.flug||0)+1;if(P.size===1)weg=0;});
  e.addEventListener('pointermove',v=>{const a=P.get(v.pointerId);if(!a)return;const r=e.getBoundingClientRect(),f=K.w/r.width,d=()=>{const [a,b]=[...P.values()];return Math.hypot(a[0]-b[0],a[1]-b[1]);};
    if(P.size===2){const d0=d();P.set(v.pointerId,[v.clientX,v.clientY]);const [a,b]=[...P.values()];weg=99;karteZoom(d()/Math.max(1,d0),(a[0]+b[0])/2-r.left,(a[1]+b[1])/2-r.top);return;}
    weg+=Math.hypot(v.clientX-a[0],v.clientY-a[1]);if(weg<6)return;e.setPointerCapture(v.pointerId);K.x-=(v.clientX-a[0])*f;K.y-=(v.clientY-a[1])*f;P.set(v.pointerId,[v.clientX,v.clientY]);karteZeig();});
  for(const n of ['pointerup','pointercancel'])e.addEventListener(n,v=>P.delete(v.pointerId));
  e.addEventListener('click',v=>{if(weg>=6){v.preventDefault();v.stopPropagation();weg=0;}},true);e.addEventListener('dragstart',v=>v.preventDefault());
  e.addEventListener('click',v=>{if(v.target.closest('a,button'))return;const r=e.getBoundingClientRect(),f=K.w/r.width,x=K.x+(v.clientX-r.left)*f,y=K.y+(v.clientY-r.top)*f,o=welt().o.orte;   // Punkt ohne Namen: allein → wählen, gedrängt → näher
    const L=(K.ord||[]).filter(i=>o[i][4]===0).map(i=>{const q=kx(i);return [Math.hypot(q[0]-x,q[1]-y)/f,i];}).filter(q=>q[0]<(K.g?9:22)).sort((a,b)=>a[0]-b[0]);if(!L.length){const gb=v.target.dataset&&v.target.dataset.gb;if(K.g&&gb!=null){location.hash=`#/orte/gebiet/${K.g.id}/${+gb+1}`;return;}if(K.heute)landZeig(+(v.target.dataset&&v.target.dataset.l||-1));return;}const eng=new Set(L.map(q=>o[q[1]][1]+','+o[q[1]][2])).size;
    if(eng>1&&K.w>40&&L[1][0]-L[0][0]<9){const [cx,cy]=kx(L[0][1]);karteFlug(cx,cy,K.w/3.2);}else location.hash='#/orte/'+L[0][1];});
  e.addEventListener('pointermove',v=>{if(v.pointerType==='mouse'&&K.heute&&!P.size)landZeig(+(v.target.dataset&&v.target.dataset.l||-1));});e.addEventListener('pointerleave',()=>{landZeig(-1);gebietHin(-1);});e.addEventListener('pointerover',v=>{if(v.pointerType!=='mouse')return;const d=v.target.closest?.('[data-gb],[data-gn]')?.dataset;gebietHin(d?+(d.gb??d.gn):-1);});
  e.addEventListener('keydown',v=>{const s=K.w*.15,m={ArrowLeft:[-s,0],ArrowRight:[s,0],ArrowUp:[0,-s],ArrowDown:[0,s]}[v.key];if((cur.reise||cur.geb||cur.spr)&&!v.shiftKey&&/Left|Right/.test(v.key))return;   // links und rechts blättern hier, mit Umschalt schieben sie die Karte
    if(m&&v.target===e){v.preventDefault();v.stopPropagation();K.x+=m[0];K.y+=m[1];karteZeig();}else if(v.key==='+'||v.key==='-')karteZoom(v.key==='+'?1.5:1/1.5);});}

// ------------------------------------------------------------------ Die vier Zugänge auf der obersten Ebene
const zugangHtml=()=>`<section class="gruppe"><h2>Anders eintauchen</h2><div class="zugang">`+
  `<a href="#/menschen"><svg viewBox="0 0 120 70" aria-hidden="true"><path d="M60 18v12M60 30H24v12M60 30h36v12M60 30v12M24 52v4M96 52v4"/><circle cx="60" cy="12" r="7"/><circle cx="24" cy="48" r="6"/><circle class="v" cx="60" cy="48" r="6"/><circle cx="96" cy="48" r="6"/></svg><span><b>Menschen</b><small>Reise von Adam bis Jesus</small></span></a>`+
  `<a href="#/orte"><svg viewBox="0 0 120 70" aria-hidden="true"><path d="M8 52c14-6 20 2 32-4s10-20 24-22 18 8 28 2 12-14 22-14"/><path d="M78 60c2-8-3-12 0-20"/><circle class="v" cx="72" cy="42" r="5"/><circle cx="92" cy="48" r="3.500"/><circle cx="58" cy="54" r="3.500"/></svg><span><b>Orte</b><small>Karte mit allen Orten und Reisen</small></span></a>`+
  `<a href="#/plaene"><svg viewBox="0 0 120 70" aria-hidden="true"><path d="M14 10h92v50H14z"/><path d="M26 21h44v28H26zM46 21v28M106 28v14"/><path class="v" d="M26 21h20v28H26z"/><circle cx="86" cy="35" r="5"/></svg><span><b>Pläne</b><small>Tempel, Stiftshütte, Jerusalem</small></span></a>`+
  `<a href="#/zeit"><svg viewBox="0 0 120 70" aria-hidden="true"><path d="M8 40h104"/><circle cx="20" cy="40" r="5"/><circle cx="44" cy="40" r="5"/><circle cx="68" cy="40" r="5"/><circle class="v" cx="94" cy="40" r="7"/><path d="M20 32V20M44 48v10M68 32V20M94 50v10"/></svg><span><b>Zeit</b><small>Was wann geschah</small></span></a></div></section>`;
// ------------------------------------------------------------------ Durch die Zeit: was an einem Ort wann stand (bauzeit.txt)
const bau=id=>welt().bz.find(b=>b.id===id);
const bxy=(b,[x,y])=>b.geo?[(x-b.box[0])*94600,(b.box[3]-y)*111200]:[x,y];   // Stadtpläne in Metern, Tempelpläne in Ellen
function bauBox(b,s){const q=s&&s.box||b.box;if(!b.geo)return [q[0],q[1],q[2]-q[0],q[3]-q[1]];const [x,y]=bxy(b,[q[0],q[3]]),[w,h]=bxy(b,[q[2],q[1]]);return [x,y,w-x,h-y];}
const bauPfad=(b,f)=>f[1]==='wasser'&&f[2].length>12?bauUfer(f[2].map(p=>bxy(b,p))):'M'+f[2].map(p=>bxy(b,p).map(v=>v.toFixed(2)).join(' ')).join('L')+(['tal','weg','fluss'].includes(f[1])?'':'Z');
// Ein Ufer mit vielen Punkten wird weich gezeichnet: Bogen von Mitte zu Mitte
const bauUfer=P=>{const z=v=>v.map(x=>x.toFixed(2)).join(' '),m=i=>{const a=P[i%P.length],b=P[(i+1)%P.length];return z([(a[0]+b[0])/2,(a[1]+b[1])/2]);};return `M${m(P.length-1)}`+P.map((p,i)=>`Q${z(p)} ${m(i)}`).join('')+'Z';};
// Pfeilspitze am Ende eines Wegs oder Flusses
function bauSpitze(b,f,w){const [p,q]=f[2].slice(-2).map(x=>bxy(b,x)),a=Math.atan2(q[1]-p[1],q[0]-p[0]),t=d=>`${(q[0]-w*Math.cos(a+d)).toFixed(2)} ${(q[1]-w*Math.sin(a+d)).toFixed(2)}`;return `M${t(.5)}L${q.map(v=>v.toFixed(2)).join(' ')}L${t(-.5)}`;}
function bauFormen(b,s){return s.f.map(([z,k])=>{const f=b.f[k],c=`bf b-${f[1]}${z.includes('x')?' zst':''}${z.includes('?')?' vage':''}${z.includes('+')?' neu':''}`;if(f[2].length===1||f[1]==='punkte')return f[2].map(p=>{const [x,y]=bxy(b,p),r=bauBox(b,s)[2]*(k==='smeer'?.038:.0075);return `<circle class="${c}" cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" r="${r.toFixed(2)}"/>`;}).join('');return `<path class="${c}" d="${bauPfad(b,f)}"/>`+(f[1]==='weg'||f[1]==='fluss'?`<path class="bf b-${f[1]} sp" d="${bauSpitze(b,f,bauBox(b,s)[2]*.018)}"/>`:'');}).join('');}
// Übersicht aller Pläne, nach Art geordnet. Ein Plan mit «neben» steht nur bei seinem Ort.
const BG=[['bau','Gebäude und Boote'],['stadt','Stadt und Wege'],['vision','Visionen']];
const plaeneHtml=()=>`<div class="kopfz"><div><h1>Pläne</h1><p class="satz">Wie etwas gebaut war und wer wo stand, Schritt für Schritt gezeichnet.</p></div></div>`+
  BG.map(([g,t])=>`<section class="gruppe"><h2>${t}</h2><div class="pgal">${welt().bz.filter(b=>b.gruppe===g&&!b.neben).map(b=>`<a href="#/plaene/${b.id}">${bauKlein(b,undefined,1)}<b>${esc(b.n)}</b><small>${esc(bauKurz(b))}</small></a>`).join('')}</div></section>`).join('')+
  `<p class="leise" style="margin-top:28px;max-width:46em">Eigene, schematische Zeichnungen nach dem Bibeltext und nach Funden. Entwurf, fachlich noch nicht geprüft.</p>`;
const bauTitel=b=>b.titel||`${b.n} durch die Zeit`,bauKurz=b=>b.kurz||`${b.s[0].j} bis ${b.s[b.s.length-1].j}`;
const bauKlein=(b,s=b.s[(b.bild||1)-1],ganz)=>{return `<svg class="bkl" viewBox="${bauBox(b,s).map(v=>v.toFixed(1)).join(' ')}" preserveAspectRatio="xMidYMid ${ganz?'meet':'slice'}" aria-hidden="true">${bauFormen(b,s)}</svg>`;};
function bauPlan(b,s){const B=bauBox(b,s),m=s.m0?0:b.mass??(b.geo?1:.5),ziel=(B[2]*m||1)*.24,z=10**Math.floor(Math.log10(ziel)),n=[5,2,1].find(x=>x*z<=ziel)*z,p=([x,y])=>`left:${((x-B[0])/B[2]*100).toFixed(2)}%;top:${((y-B[1])/B[3]*100).toFixed(2)}%`;
  return `<div class="bplan" style="--q:${(B[2]/B[3]).toFixed(3)};aspect-ratio:${B[2].toFixed(1)}/${B[3].toFixed(1)}"><svg viewBox="${B.map(v=>v.toFixed(1)).join(' ')}" aria-hidden="true">${bauFormen(b,s)}</svg>${s.f.filter(([z,k])=>b.f[k][0]&&!z.includes('-')).map(([z,k])=>`<span class="bn b-${b.f[k][1]}${z.includes('x')?' zst':''}${z.includes('+')?' neu':''}" style="${p(bxy(b,b.f[k][3]))}">${esc(b.f[k][0]).replace(/~/g,'<br>')}</span>`).join('')}${m?`<p class="bmass" style="width:${(n/m/B[2]*100).toFixed(2)}%">${n} m</p>`:''}${b.richtung!==undefined?'':b.geo?'<p class="bnord" aria-hidden="true">N<i></i></p>':'<p class="bnord" aria-hidden="true">Eingang im Osten →</p>'}</div>`;}
function bauHtml(r){const b=bau(r.bau),n=Math.min(b.s.length,Math.max(1,r.st||1)),s=b.s[n-1],u=i=>`#/plaene/${b.id}/${i}`,hat=x=>s.f.some(f=>f[0].includes(x));
  return `<div class="kopfz km"><div><a class="zur" href="#/plaene">‹ Alle Pläne</a><h1>${esc(bauTitel(b))}</h1><p class="satz">${rich(b.t)}</p></div></div>${(G=>G.length>1?`<nav class="ansicht bwahl" aria-label="Plan">${G.map(x=>`<a href="#/plaene/${x.id}"${x===b?' aria-current="page"':''}>${esc(x.n.replace('Der ',''))}</a>`).join('')}</nav>`:'')(welt().bz.filter(x=>x.gruppe===b.gruppe&&(!x.neben||x===b)))}`+
    `<nav class="bzeit" aria-label="Zeiten">${b.s.map((x,i)=>`<a href="${u(i+1)}" class="${i<n-1?'da':''}"${i===n-1?' aria-current="step"':''}${tip(x.n)}><i></i>${esc(x.j)}</a>`).join('')}</nav>`+
    `<div class="bau">${bauPlan(b,s)}<div class="btext"><p class="rk">${schrittKnoepfe(n>1?u(n-1):'',n<b.s.length?u(n+1):'',u(1))}</p><div aria-live="polite"><small>${esc(s.j)}</small><h2>${esc(s.n)}</h2><p class="satz">${rich(s.t)}</p>${s.r.length?`<p class="bref">${s.r.map(x=>`<a class="kn2" href="${refHref(x)}">${esc(refText(x))}</a>`).join('')}</p>`:''}</div>`+
    `<ul class="bleg">${hat('+')&&b.neu!==''?'<li class="neu"><i></i>neu in dieser Zeit</li>':''}${hat('x')?'<li class="zst"><i></i>zerstört</li>':''}${hat('?')?'<li class="vage"><i></i>Lage oder Mass ungewiss</li>':''}${s.f.some(([,k])=>b.f[k][1]==='weg')?'<li class="wegl"><i></i>Weg, ungefähr</li>':''}</ul></div></div>`+
    (b.id==='tempel'?tempelVergleich():'')+`<p class="leise" style="margin-top:24px;max-width:46em">${rich(b.u)} Eigene, schematische Zeichnung. Entwurf, fachlich noch nicht geprüft.</p><p class="neben"><small>Auf der Karte</small>${b.o.filter((i,n)=>b.o.findIndex(j=>welt().o.orte[j][0]===welt().o.orte[i][0])===n).map(i=>`<a href="#/orte/${i}">${esc(welt().o.orte[i][0])}</a>`).join('')}</p>`;}
function bauMitte(){for(const a of $$('.bzeit [aria-current],.bwahl [aria-current]'))a.parentNode.scrollLeft=a.offsetLeft-a.parentNode.offsetLeft-a.parentNode.clientWidth/2+a.offsetWidth/2;}
// Pläne zu einem Abschnitt: jeder Schritt, dessen Stelle darin liegt, je Plan der erste; der Schritt zum angetippten Vers geht vor
function bauZu(b,ks,k){const S=new Set(ks.map(q=>`${b}.${q.c}.${q.v}`)),v=k&&`${b}.${k.c}.${k.v}`,L=[];for(const x of welt().bz){const j=x.s.findIndex(s=>s.r.includes(v)),i=j>=0?j:x.s.findIndex(s=>s.r.some(r=>S.has(r)));if(i>=0)L.push([x,i,j>=0]);}return L.sort((a,z)=>z[2]-a[2]);}
const planZeile=([b,i])=>`<a href="#/plaene/${b.id}/${i+1}">${bauKlein(b,b.s[i])}<span><b>${esc(b.s[i].n)}</b><small>${esc(bauTitel(b))}</small></span></a>`;
const tempelVergleich=()=>{const L=[['Zelt',30,10],['Tempel Salomos',70,20],['Tempel des Herodes',100,100]];return `<section class="gruppe"><h2>Die Häuser im Vergleich</h2><p class="satz">Grundriss ohne Höfe, alle im gleichen Massstab.</p><div class="tvg">${L.map(([n,w,h])=>`<figure><span style="width:calc(${w}*var(--e));height:calc(${h}*var(--e))"></span><figcaption><b>${n}</b><small>${w/2} × ${h/2} m</small></figcaption></figure>`).join('')}</div></section>`;};
function drawZugang(r){const m=$('#main');
  m.innerHTML=`<div class="seite z-${r.z}">${r.z==='menschen'?(r.alle==='zeiten'?zeiten().seite(r):r.alle==='frauen'?frauenHtml():r.alle==='name'?nliste().seite(r.id):r.alle?menschenHtml():reiseHtml()):r.z==='zeit'?zeitHtml():r.z==='weg'?wegHtmlGanz(r):r.z==='wege'?wegeHtml(r):r.z==='arbeit'?arbeitHtml(r):r.z==='ueber'?ueberHtml():r.bau?bauHtml(r):r.z==='plaene'?plaeneHtml():orteHtml()}</div>`;
  if(r.z==='orte')karteStart(r);if(r.bau)bauMitte();if(r.zt)zeiten().start(r);if(r.alle==='frauen'&&FTH)frauenFilter(FTH);
  if(r.z==='zeit')$$('[data-ep]').forEach(a=>r.id===a.dataset.ep&&a.setAttribute('aria-current','true'));
}
