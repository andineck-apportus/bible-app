'use strict';
// Menschen, Orte und Zeit: Kontext «Damals» und «Verweise», dazu die Zugänge #/menschen, #/orte und #/zeit.
// Daten: w/welt (für alle), w/<BUCH> (Menschen je Vers, Hintergrund) aus scripts/lesefluss_welt.py. Hilfen ($, esc, rich …) stehen in seite.js.
const welt=()=>PACK['w/welt'];
const mensch=id=>welt().p[id],epoche=id=>welt().z.find(e=>e.id===id);
const jahr=j=>j<0?`${-j} v. Chr.`:`${j} n. Chr.`,jahre=e=>e.von==null?'ohne Jahreszahlen':`um ${e.von<0&&e.bis<0?-e.von:jahr(e.von)} bis ${jahr(e.bis)}`;
const epocheVon=b=>welt().z.find(e=>e.b.some(x=>x[0]===b));
const PFEIL={auf:'<path d="M12 19V5M6 11l6-6 6 6"/>',ab:'<path d="M12 5v14M6 13l6 6 6-6"/>'};

// ------------------------------------------------------------------ Kontext: Damals
const versKey=(b,k)=>`${b}.${k.c}.${k.v}`;
function menschenIn(b,ks){const P=(PACK['w/'+b]||{}).p||{},n=new Map();for(const k of ks)for(const id of P[versKey(b,k)]||[])n.set(id,(n.get(id)||0)+1);return [...n].sort((x,y)=>y[1]-x[1]).map(x=>x[0]);}
function orteIn(b,ks){const V=welt().o.verse,s=new Set();for(const k of ks)for(const [v,i] of V[`${b}.${k.c}`]||[])if(v===k.v)s.add(i);return [...s];}
const hgHtml=(x,open,aus)=>det(x.topic,paras(x.text)+(x.uncertain?`<p class="leise">Unsicher: ${rich(x.uncertain)}</p>`:'')+(aus?`<p class="leise">Steht bei der Parallelstelle ${rich(`[[${aus}]]`)}.</p>`:'')+((x.sources||[]).length?`<p class="leise">Quellen: ${esc(plain(x.sources.map(q=>typeof q==='string'?q:q.title||'').filter(Boolean).join('; ')))}</p>`:''),open);
const teil=(h,x)=>x?`<section class="teil"><h2>${h}</h2>${x}</section>`:'';
const verwandt=p=>{const W=welt().p,q=[...p.v.map(v=>[v[0],W[v[0]].g==='w'?'Mutter':'Vater',v[1]]),...(p.m?[[p.m,'Mutter','']]:[]),...p.p.map(x=>[x,W[x].g==='w'?'Frau':'Mann',''])];
  return q.slice(0,5).map(([id,r,s])=>`<a href="#/menschen/${id}"><small>${r}${s==='Mt'?' (Matthäus)':s==='Lk'?' (Lukas)':''}</small>${esc(W[id].n)}</a>`).join('');};
function menschZeile(id){const p=mensch(id);return `<details class="pe" name="pe"><summary><b>${esc(p.n)}</b><span>${esc((p.e&&epoche(p.e).kurz)||'')}</span></summary><div class="in"><p>${rich(p.t)}</p><div class="verw">${verwandt(p)}</div><p><a class="kn2" href="#/menschen/${id}">${IC.baum}${familie(id).some?'Im Stammbaum':'Mehr zur Person'}</a></p></div></details>`;}
function damalsHtml(s,k){
  if(!welt())return '<p class="kern">Der Hintergrund wird geladen …</p>';
  const b=s.book,B=PACK['b/'+b]||{},W=PACK['w/'+b]||{x:{},b:[]},ks=versesOf(s),e=epocheVon(b),im=(x,c,v)=>x.chapter===`${b}.${c}`&&x.from<=v&&x.to>=v;
  const alle=(B.bg||[]).filter(x=>ks.some(q=>im(x,q.c,q.v))),hier=k?alle.filter(x=>im(x,k.c,k.v)&&!x.wide):[],rest=alle.filter(x=>!hier.includes(x)),fremd=W.x[s.id]||[];
  const kap=Array.from({length:BOOK[b].verses_per_chapter[s.c0-1]},(_,i)=>({c:s.c0,v:i+1}));   // nennt der Abschnitt niemanden beim Namen, hilft das Kapitel
  let ps=menschenIn(b,ks),os=orteIn(b,ks),pk=!ps.length,ok=!os.length;if(pk)ps=menschenIn(b,kap);if(ok)os=orteIn(b,kap);
  const pv=k?menschenIn(b,[k]):[],ov=k?orteIn(b,[k]):[],n=hier.length+rest.length+fremd.length;
  return `<div class="st">${e?`<a class="zz" href="#/zeit/${e.id}"><span class="zb">${welt().z.map(x=>`<i${x===e?' class="on"':''}></i>`).join('')}</span><b>${esc(e.kurz)}</b><span>${jahre(e)}</span></a>`:''}`+
    teil(k?'Zu diesem Vers':'Zu diesem Abschnitt',(k?hier:rest).map((x,i)=>hgHtml(x,!i)).join(''))+teil('Zum Abschnitt',k?rest.map((x,i)=>hgHtml(x,!i&&!hier.length)).join(''):'')+teil('Aus der Parallelstelle',fremd.map((x,i)=>hgHtml(x,!i&&!alle.length,x.aus)).join(''))+
    (e?teil('Was war das für eine Zeit?',zeitText(e,!n)):'')+
    teil(pv.length?'Menschen in diesem Vers':pk?`Menschen in Kapitel ${s.c0}`:'Menschen in diesem Abschnitt',(pv.length?pv:ps).slice(0,14).map(menschZeile).join(''))+
    (pv.length&&ps.length>pv.length?teil('Im selben Abschnitt',ps.filter(x=>!pv.includes(x)).slice(0,14).map(menschZeile).join('')):'')+
    teil(ok?`Orte in Kapitel ${s.c0}`:'Orte',os.length?karteKlein(os,ov):'')+teil(`Zum Buch ${esc(BOOK[b].de)}`,W.b.map(x=>hgHtml(x)).join(''))+'</div>';
}
function zeitText(e,open){const z=(h,t)=>t?`<div><dt>${h}</dt><dd>${rich(t)}</dd></div>`:'';
  const T=z('Was geschah',e.welt)+z('Wie man lebte',e.alltag),O=z('Was unsicher ist',e.offen);return `<dl class="zt">${T}</dl>${det('Was unsicher ist',e.offen?`<p>${rich(e.offen)}</p>`:'')}`;}

// ------------------------------------------------------------------ Kontext: Verweise (Parallelstellen, Zitate, Querverweise)
const ART={quotation:'Zitat',allusion:'Anspielung',same_event:'Gleiches Ereignis',background:'Hintergrund',thematic:'Gleiches Thema',motif:'Gleiches Motiv',canonical_context:'Zusammenhang'};
const art=k=>ART[k]||(k.startsWith('parallel')?'Parallelstelle':'Verwandt');
function verweiseVon(s,k,max=10){
  const B=PACK['b/'+s.book]||{},rel=(B.relations||[]).filter(x=>x.from===s.id||x.from===s.unit).map(x=>({r:x.to,a:art(x.kind),n:0})),seen=new Set(rel.map(x=>x.r)),X=new Map();
  for(const q of k?[k]:versesOf(s))for(const [r,n] of (B.xref||{})[versKey(s.book,q)]||[])if(!seen.has(r)&&(!X.has(r)||X.get(r).n<n))X.set(r,{r,a:k?'':`zu ${q.c},${q.v}`,n});
  const zahl=r=>{const [a,z]=r.split('-').map(pt);return [a.b,a.c*1000+(a.v||0),(z||a).c*1000+((z||a).v||999)];},belegt=[[s.book,s.c0*1000+s.v0,s.c2*1000+s.v2],...rel.map(x=>zahl(x.r))];   // die eigene Stelle und Überschneidungen weglassen
  const les=x=>{const p=pt(x.r.split('-')[0]);return BOOK[p.b]&&hasText(p.b)?1:0;},L=[];
  for(const x of [...X.values()].sort((a,b)=>(k?0:les(b)-les(a))||b.n-a.n)){const q=zahl(x.r);if(belegt.some(e=>e[0]===q[0]&&e[1]<=q[2]&&q[1]<=e[2]))continue;belegt.push(q);L.push(x);if(L.length>=(k?12:max))break;}
  return [rel,L];
}
function stelleText(r){const [a,z]=r.split('-'),p=pt(a),q=pt(z||a);if(!p.v||!PACK['l/de/'+p.b])return '';let t='',c=p.c,v=p.v;
  for(let i=0;i<4&&(c<q.c||c===q.c&&v<=q.v);i++){t+=(t?' ':'')+text(p.b,c,v);if(++v>BOOK[p.b].verses_per_chapter[c-1]){c++;v=1;}}return t.length>210?t.slice(0,t.lastIndexOf(' ',200))+' …':t;}
function verweiseHtml(s,k){
  const [rel,xr]=verweiseVon(s,k),da=x=>{const p=pt(x.r.split('-')[0]);return BOOK[p.b]&&hasText(p.b,p.c||null);},fehlt=new Set([...rel,...xr,...(k?verweiseVon(s,null,40)[1]:[])].filter(da).map(x=>x.r.slice(0,3)).filter(b=>!PACK['l/de/'+b]));
  if(fehlt.size){const key=$('#ctx').dataset.soll;Promise.allSettled([...fehlt].map(b=>load('l/de/'+b))).then(r=>{if(r.some(x=>x.status==='fulfilled')&&$('#ctx').dataset.k===key)drawCtx();});}
  const zeile=x=>`<a class="vw" href="${refHref(x.r)}"><b>${esc(refText(x.r))}</b>${x.a?`<small>${esc(x.a)}</small>`:''}<span>${esc(stelleText(x.r))}</span></a>`;
  const ohne=[...rel,...xr].filter(x=>!da(x)),schon=new Set([...rel,...xr].map(x=>x.r)),nah=k?verweiseVon(s,null,40)[1].filter(x=>da(x)&&!schon.has(x.r)).slice(0,6):[];
  return `<div class="st">${teil('Parallelen und Zitate',rel.filter(da).map(zeile).join(''))}${teil('Querverweise',xr.filter(da).map(zeile).join(''))}`+
    teil('Zum ganzen Abschnitt',nah.map(zeile).join(''))+teil('Noch ohne Bibeltext in der App',ohne.length?`<p class="vo">${ohne.map(x=>`<span>${esc(refText(x.r))}${x.a&&!x.a.startsWith('zu ')?` <small>${esc(x.a)}</small>`:''}</span>`).join('')}</p>`:'')+
    `<p class="leise" style="margin-top:22px">Querverweise: <a href="https://www.openbible.info/labs/cross-references/" target="_blank" rel="noopener">OpenBible.info</a> (CC BY), zuerst die mit den meisten Stimmen.</p></div>`;
}

// ------------------------------------------------------------------ Karte: ein Ausschnitt der Grundkarte, Punkte darüber
const kx=i=>{const o=welt().o,p=o.orte[i];return [(p[1]-o.lon0)*o.kx,(o.la1-p[2])*o.s];};
const ortName=(i,b,c)=>((welt().o.namen||{})[`${b}.${c}`]||{})[i]||welt().o.orte[i][0];
const karteSvg=(x,y,w,h)=>welt().o.svg.replace(/viewBox="[^"]*" width="[^"]*" height="[^"]*"/,`viewBox="${x} ${y} ${w} ${h}"`);
function karteKlein(L,jetzt){   // Orte des Abschnitts; die des Verses sind gefüllt
  const o=welt().o,In=L.filter(i=>{const [x,y]=kx(i);return x>0&&y>0&&x<o.w&&y<o.h;}),Q=In.map(kx);if(!Q.length)return `<p>${L.map(i=>esc(o.orte[i][0])).join(', ')}</p>`;
  const X=Q.map(q=>q[0]),Y=Q.map(q=>q[1]),A=1.45,cx=(Math.min(...X)+Math.max(...X))/2,cy=(Math.min(...Y)+Math.max(...Y))/2;let w=Math.max((Math.max(...X)-Math.min(...X))*1.5,(Math.max(...Y)-Math.min(...Y))*1.5*A,130),h=w/A;
  const x0=Math.min(Math.max(0,cx-w/2),Math.max(0,o.w-w)),y0=Math.min(Math.max(0,cy-h/2),Math.max(0,o.h-h));
  const nah=[],stadt=(K.stadt||(K.stadt=o.orte.map((_,i)=>i).filter(i=>o.orte[i][4]===0).map(i=>[i,Object.values(ortStellen()[i]||{}).reduce((n,x)=>n+x.length,0)]).sort((a,b)=>b[1]-a[1]).slice(0,120).map(x=>x[0])));   // Namen zur Orientierung
  const pz=(x,y)=>[(x-x0)/w*400,(y-y0)/h*276],frei=Q.map(q=>{const [x,y]=pz(...q);return [x-14,y-14,x+14,y+14];});
  for(const i of stadt){if(nah.length>4)break;if(In.includes(i))continue;const [x,y]=pz(...kx(i)),b=[x-6,y-10,x+o.orte[i][0].length*7+12,y+10];if(b[0]<4||b[1]<4||b[2]>396||b[3]>272||frei.some(q=>b[0]<q[2]&&b[2]>q[0]&&b[1]<q[3]&&b[3]>q[1]))continue;frei.push(b);nah.push(`<span class="on2" style="left:${(x/4).toFixed(2)}%;top:${(y/2.76).toFixed(2)}%">${esc(o.orte[i][0])}</span>`);}
  return `<div class="karte klein">${karteSvg(x0,y0,w,h)}${nah.join('')}${In.map((i,n)=>`<a class="op${jetzt.includes(i)?' on':''}" href="#/orte/${i}" style="left:${((Q[n][0]-x0)/w*100).toFixed(2)}%;top:${((Q[n][1]-y0)/h*100).toFixed(2)}%" aria-label="${esc(o.orte[i][0])}">${n+1}</a>`).join('')}</div>`+
    `<ol class="ol">${In.map((i,n)=>`<li><a href="#/orte/${i}"><i>${n+1}</i>${esc(o.orte[i][0])}${o.orte[i][3]?' <small>Lage unsicher</small>':''}</a></li>`).join('')}</ol>`;
}

// ------------------------------------------------------------------ Zugang Menschen: Stammbaum, den man hinauf und hinunter geht
let KIND=null,LINIE=null;
const MEILE=['adam','noah','abraham','jakob','david','serubbabel','jesus'];
function kinderVon(id){if(!KIND){KIND={};for(const [k,p] of Object.entries(welt().p))for(const e of new Set([...p.v.map(v=>v[0]),p.m].filter(Boolean)))(KIND[e]||(KIND[e]=[])).push(k);}return KIND[id]||[];}
function linie(){if(!LINIE){LINIE=new Set();const go=id=>{if(LINIE.has(id))return;LINIE.add(id);mensch(id).v.forEach(v=>go(v[0]));};go('jesus');}return LINIE;}
function familie(id){const p=mensch(id),k=kinderVon(id),g=[...new Set([...p.v.map(v=>v[0]),p.m].filter(Boolean).flatMap(kinderVon).concat(p.s))].filter(x=>x!==id);return {k,g,some:!!(k.length||g.length||p.v.length||p.m||p.p.length)};}
const nachfahren=(id,s=new Set())=>{for(const k of kinderVon(id))if(!s.has(k)){s.add(k);nachfahren(k,s);}return s;};
let ENTDECKT=null;const entdeckt=()=>ENTDECKT||(ENTDECKT=new Set(mem.get('entdeckt',[])));
const stern='<i class="ln" title="In der Linie zu Jesus"></i>';
function karteMensch(id,rolle,pfeil,extra=''){const p=mensch(id);return `<a class="mc${entdeckt().has(id)?' da':''}" href="#/menschen/${id}"${rolle==='kind'?' data-rt="tief"':rolle?' data-rt="hoch"':' data-rt="seit"'}>${extra?`<small>${extra}</small>`:''}<b>${linie().has(id)?stern:''}${esc(p.n)}</b>${pfeil?`<span>${pfeil}</span>`:''}</a>`;}
function meilen(id){const auf=id&&linie().has(id);let vor=-1;if(auf){const N=nachfahren(id);vor=MEILE.findIndex(m=>m===id);if(vor<0)vor=MEILE.findIndex(m=>N.has(m))-.5;}
  return `<nav class="meilen" aria-label="Linie von Adam zu Jesus">${MEILE.map((m,i)=>`${i&&vor===i-.5?`<b class="du" aria-hidden="true"></b>`:''}<a href="#/menschen/${m}"${m===id?' aria-current="true"':''} class="${vor>=i?'hinter':''}"><i></i>${esc(mensch(m).n)}</a>`).join('')}</nav>`;}
function menschHtml(id){
  const p=mensch(id),W=welt().p,F=familie(id),e=p.e&&epoche(p.e);if(!entdeckt().has(id)){entdeckt().add(id);mem.set('entdeckt',[...entdeckt()]);}
  const davor=x=>{const v=W[x].v[0];return v?`und davor ${esc(W[v[0]].n)}`:'';},q={Mt:'Vater nach Matthäus',Lk:'Vater nach Lukas'};
  const eltern=[...p.v.map(([v,s])=>karteMensch(v,'eltern',davor(v),q[s]||(s?`Vater, ${esc(s)}`:'Vater'))),...(p.m?[karteMensch(p.m,'eltern',davor(p.m),'Mutter')]:[])];
  const unten=k=>{const n=kinderVon(k).length;return n?`${n} ${n>1?'Kinder':'Kind'}`:'';},gr=new Map();
  for(const k of F.k){const v=W[k],a=v.m&&v.m!==id?v.m:v.v.length&&v.v[0][0]!==id&&p.g==='w'?v.v[0][0]:'';gr.has(a)?gr.get(a).push(k):gr.set(a,[k]);}
  const o=welt().o.orte[p.o],kb=Object.entries(p.k||{}),nN=nachfahren(id).size;
  return `<div class="stamm">${meilen(id)}`+
    (eltern.length?`<div class="reihe">${eltern.join('')}</div><div class="ast" aria-hidden="true"></div>`:F.some?'<p class="rand">Eltern nicht genannt</p>':'')+
    `<article class="mitte"><p class="eb">${e?`<a href="#/zeit/${e.id}">${esc(e.kurz)}</a> · ${jahre(e)}`:''}${o?` · <a href="#/orte/${p.o}">${esc(o[0])}</a>`:''}</p><h1>${linie().has(id)?stern:''}${esc(p.n)}</h1><p class="satz">${rich(p.t)}</p>`+
      (p.p.length?`<p class="neben"><small>${p.g==='w'?(p.p.length>1?'Männer':'Mann'):(p.p.length>1?'Frauen':'Frau')}</small>${p.p.map(x=>`<a href="#/menschen/${x}" data-rt="seit">${esc(W[x].n)}</a>`).join('')}</p>`:'')+
      (F.g.length?`<p class="neben"><small>Geschwister</small>${F.g.map(x=>`<a href="#/menschen/${x}" data-rt="seit">${linie().has(x)?stern:''}${esc(W[x].n)}</a>`).join('')}</p>`:'')+
      (kb.length?`<p class="neben"><small>Lesen</small>${kb.map(([b,[n,r]])=>`<a href="${refHref(r[0])}">${esc(refText(r[0]))}${n>1?` <i>+${n-1}</i>`:''}</a>`).join('')}</p>`:p.r?`<p class="neben"><small>Zuerst genannt</small>${rich(`[[${p.r}]]`)}</p>`:'')+'</article>'+
    (F.k.length?`<div class="ast" aria-hidden="true"></div>${[...gr].map(([a,L])=>`<div class="kg2">${gr.size>1||a?`<p class="rand">${a?`mit ${esc(W[a].n)}`:gr.size>1?'Mutter nicht genannt':''}</p>`:''}<div class="reihe">${L.map(k=>karteMensch(k,'kind',unten(k))).join('')}</div></div>`).join('')}${nN>F.k.length?`<p class="rand">${nN} Nachkommen in diesem Stammbaum</p>`:''}`:F.some?'<p class="rand">Keine Kinder genannt</p>':'')+'</div>';
}
const EINSTIEG=['adam','abraham','mose','rut','david','maria','jesus','petrus','paulus'];
function menschenHtml(){const W=welt().p,A=Object.keys(W),n=A.filter(x=>entdeckt().has(x)).length,ohne=A.filter(x=>!W[x].e);
  return `<div class="kopfz"><div><h1>Menschen</h1><p class="satz">Geh im Stammbaum hinauf zu den Eltern und hinunter zu den Kindern. ${stern} zeigt die Linie zu Jesus.</p></div><input type="search" class="mf" data-mf placeholder="Name suchen" aria-label="Name suchen" autocomplete="off"></div>${meilen()}`+
    `<div class="reihe links">${EINSTIEG.map(x=>karteMensch(x,'kind',esc(epoche(W[x].e).kurz))).join('')}</div>${n?`<p class="leise stand"><span style="--w:${(n/A.length*100).toFixed(1)}%"></span>${n} von ${A.length} Menschen entdeckt</p>`:''}`+
    welt().z.map(e=>{const L=A.filter(x=>W[x].e===e.id);return `<section class="gruppe" data-mg><h2><a href="#/zeit/${e.id}">${esc(e.kurz)} ›</a></h2><div class="namen">${L.map(namenChip).join('')}</div></section>`;}).join('')+
    `<section class="gruppe" data-mg><h2>Nicht an eine Zeit gebunden</h2><div class="namen">${ohne.map(namenChip).join('')}</div></section><p class="leise" style="margin-top:36px">Entwurf, fachlich noch nicht geprüft. Die Geschlechtsregister in ${rich('[[MAT.1.1-MAT.1.17]]')}, ${rich('[[LUK.3.23-LUK.3.38]]')} und ${rich('[[RUT.4.18-RUT.4.22]]')} sind Name für Name mit dem Text verglichen.</p>`;}
const namenChip=x=>`<a href="#/menschen/${x}"${entdeckt().has(x)?' class="da"':''}>${linie().has(x)?stern:''}${esc(mensch(x).n)}</a>`;
function filterMenschen(q){const f=fold(q);$$('[data-mg]').forEach(g=>{let n=0;$$('.namen a',g).forEach(a=>{a.hidden=!!f&&!fold(a.textContent).includes(f);n+=!a.hidden;});g.hidden=!n;});}

// ------------------------------------------------------------------ Zugang Zeit: alle Epochen untereinander, oben als Leiste
function zeitHtml(){const W=welt().p;
  return `<h1>Zeit</h1><p class="satz">Von den Anfängen bis zu den ersten Gemeinden: was die Bibel erzählt und was sonst in der Welt geschah.</p><nav class="zl" aria-label="Epochen">${welt().z.map(e=>`<a href="#/zeit/${e.id}" data-ep="${e.id}">${esc(e.kurz)}</a>`).join('')}</nav>`+
    `<ol class="strahl">${welt().z.map(e=>{const M=Object.keys(W).filter(x=>W[x].e===e.id),wichtig=M.sort((a,b)=>(entry(b)-entry(a))).slice(0,9);
      return `<li id="z-${e.id}"><p class="jahr">${jahre(e)}</p><h2>${esc(e.kurz)}</h2><dl class="zt"><div><dt>In der Bibel</dt><dd>${rich(e.bibel)}</dd></div>${e.welt?`<div><dt>In der Welt</dt><dd>${rich(e.welt)}</dd></div>`:''}${e.alltag?`<div><dt>Wie man lebte</dt><dd>${rich(e.alltag)}</dd></div>`:''}</dl>`+
        (e.ev.length?`<p class="evs">${e.ev.map(([j,t])=>`<span><b>${jahr(j)}</b> ${esc(t)}</span>`).join('')}</p>`:'')+
        (wichtig.length?`<p class="neben"><small>Menschen</small>${wichtig.map(x=>`<a href="#/menschen/${x}">${esc(W[x].n)}</a>`).join('')}</p>`:'')+
        (e.b.length?`<p class="neben"><small>Bücher</small>${e.b.map(([b,c])=>`<a href="#/${b}"${hasText(b)?'':' class="leer"'}>${esc(BOOK[b].de)}${c?' '+c:''}</a>`).join('')}</p>`:'')+det('Was unsicher ist',e.offen?`<p>${rich(e.offen)}</p>`:'')+'</li>';}).join('')}</ol><p class="leise" style="margin-top:30px">Jahreszahlen sind gängige, ungefähre Schätzungen. Entwurf, fachlich noch nicht geprüft.</p>`;}
const entry=id=>{const p=mensch(id);return (linie().has(id)?1:0)+(EINSTIEG.includes(id)?9:0)+Math.min(8,kinderVon(id).length)+Math.min(8,Object.values(p.k||{}).reduce((n,x)=>n+x[0],0)/3)+(/STAMMB|Nur (bei|im)|In der Linie/.test(p.t)?-9:0);};

// ------------------------------------------------------------------ Zugang Orte: Karte zum Schieben und Vergrössern
const K={x:0,y:0,w:0,b:'',sel:-1,st:null,raf:0},GEBIET={israel:[34.2,33.4,36.2,30.9],paulus:[11.5,42.6,37,30.8],alles:[9,42.8,49.5,27]};
function ortStellen(){if(!K.st){K.st={};for(const [bc,L] of Object.entries(welt().o.verse)){const [b,c]=bc.split('.');for(const [v,i] of L)((K.st[i]||(K.st[i]={}))[b]||(K.st[i][b]=[])).push([+c,v]);}}return K.st;}
const gewicht=i=>{const s=ortStellen()[i]||{};return K.b?(s[K.b]||[]).length:Object.values(s).reduce((n,x)=>n+x.length,0);};
const rang=i=>gewicht(i)/(welt().o.orte[i][4]===1?8:1);   // Städte vor Gebieten, sonst verdeckt «Israel» Jerusalem
function orteHtml(){return `<div class="kopfz eng ok"><h1>Orte</h1><label class="wahl"><span>Orte aus</span><select data-kb><option value="">der ganzen Bibel</option>${NAV.books.map(b=>`<option value="${b.code}"${b.code===K.b?' selected':''}>${esc(b.de)}</option>`).join('')}</select></label></div>`+
  `<div class="karte gross" id="karte" tabindex="0" role="group" aria-label="Karte. Ziehen verschiebt, Plus und Minus vergrössern."><div class="kb"></div><div class="kp"></div><div class="kz"><button data-kz="+" aria-label="Näher">${I('<path d="M6 12h12M12 6v12"/>')}</button><button data-kz="-" aria-label="Weiter weg">${I('<path d="M6 12h12"/>')}</button></div><div class="kg3"><button data-kg="israel">Land Israel</button><button data-kg="paulus">Mittelmeer</button><button data-kg="alles">Alles</button></div></div><div id="ortkarte" aria-live="polite"></div>`+
  `<p class="leise" style="margin-top:22px">Lage der Orte: <a href="https://www.openbible.info/geo/" target="_blank" rel="noopener">OpenBible.info</a> (CC BY 4.0), Grundkarte: Natural Earth. Küsten und Flüsse sind heutige.</p>`;}
const seite=()=>{const e=$('#karte');return [e.clientWidth||600,e.clientHeight||400];};
function karteAuf(lonA,latO,lonZ,latU){   // das ganze Gebiet passt ins Fenster, egal ob breit oder hoch
  const o=welt().o,[W,H]=seite(),x=(lonA-o.lon0)*o.kx,y=(o.la1-latO)*o.s,w=(lonZ-lonA)*o.kx,h=(latO-latU)*o.s;K.w=Math.max(w,h*W/H);K.x=x+w/2-K.w/2;K.y=y+h/2-K.w*H/W/2;karteZeig();}
function karteBuch(b){   // nur die Orte eines Buchs, und so weit weg, dass man sie sieht
  K.b=b;K.ord=null;const o=welt().o,L=o.orte.map((_,i)=>i).filter(i=>b&&gewicht(i)>0).map(i=>o.orte[i]).filter(p=>p[1]>8&&p[1]<54&&p[2]>22&&p[2]<46);if(!L.length){karteZeig();return;}
  const X=L.map(p=>p[1]),Y=L.map(p=>p[2]),r=Math.max(.25,(Math.max(...X)-Math.min(...X))*.08);karteAuf(Math.min(...X)-r,Math.max(...Y)+r,Math.max(...X)+r,Math.min(...Y)-r);}
function karteZeig(){if(K.raf)return;K.raf=requestAnimationFrame(()=>{K.raf=0;const e=$('#karte');if(!e)return;const o=welt().o,[W,H]=seite();
  K.w=Math.min(Math.min(o.w,o.h*W/H),Math.max(18,K.w));const h=K.w*H/W;K.x=Math.min(o.w-K.w,Math.max(0,K.x));K.y=Math.min(o.h-h,Math.max(0,K.y));const box=`${K.x} ${K.y} ${K.w} ${h}`,s=$('.kb svg',e);if(s)s.setAttribute('viewBox',box);else $('.kb',e).innerHTML=karteSvg(K.x,K.y,K.w,h);
  // Beschriftet wird, was Platz hat: zuerst der gewählte Ort, dann die am häufigsten genannten
  const f=W/K.w,frei=[],out=[],L=(K.ord||(K.ord=o.orte.map((_,i)=>i).filter(i=>gewicht(i)>0).sort((a,b)=>rang(b)-rang(a))));
  for(const i of K.sel>=0?[K.sel,...L.filter(x=>x!==K.sel)]:L){const [mx,my]=kx(i),x=(mx-K.x)*f,y=(my-K.y)*f;if(x<4||y<4||x>W-4||y>H-4)continue;const n=o.orte[i][0],art=o.orte[i][4],w=n.length*7.2+22,r=art?[x-w/2,y-12,x+w/2,y+12]:[x-9,y-12,x+w,y+12];
    if(frei.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]))continue;frei.push(r);out.push(`<a class="kpt${art===1?' geb':art===2?' was':''}${i===K.sel?' on':''}${o.orte[i][3]?' un':''}" href="#/orte/${i}" style="left:${x.toFixed(1)}px;top:${y.toFixed(1)}px">${esc(n)}</a>`);if(out.length>70)break;}
  $('.kp',e).innerHTML=out.join('');});}
function karteZoom(k,cx,cy){const [W,H]=seite(),f=K.w/W;cx=cx??W/2;cy=cy??H/2;const mx=K.x+cx*f,my=K.y+cy*f,o=welt().o;K.w=Math.min(Math.min(o.w,o.h*W/H),Math.max(18,K.w/k));K.x=mx-cx*K.w/W;K.y=my-cy*K.w/W;karteZeig();}
function ortWahl(i){K.sel=i;const e=$('#ortkarte'),o=welt().o.orte[i];if(i<0||!o){e.innerHTML='<p class="satz">Tippe einen Ort an.</p>';karteZeig();return;}
  const [x,y]=kx(i),[W,H]=seite();if(K.w>300)K.w=o[4]===1?260:150;K.x=x-K.w/2;K.y=y-K.w*H/W/2;karteZeig();
  const S=Object.entries(ortStellen()[i]||{}).sort((a,b)=>BOOK[a[0]].i-BOOK[b[0]].i),les=S.filter(([b])=>hasText(b)),noch=S.filter(([b])=>!hasText(b)),M=Object.entries(welt().p).filter(([,p])=>p.o===i).map(x=>x[0]);
  e.innerHTML=`<h2>${esc(o[0])}</h2><p class="leise">${['Ort','Gebiet','Gewässer'][o[4]]}${o[3]?' · Lage unsicher':''} · in ${S.reduce((n,x)=>n+x[1].length,0)} Versen genannt</p>`+
    (M.length?`<p class="neben"><small>Menschen</small>${M.sort((a,b)=>entry(b)-entry(a)).slice(0,12).map(x=>`<a href="#/menschen/${x}">${esc(mensch(x).n)}</a>`).join('')}</p>`:'')+
    (les.length?`<div class="ost">${les.map(([b,L])=>`<div><b>${esc(BOOK[b].de)}</b>${L.slice(0,8).map(([c,v])=>`<a href="${url.v(b,c,v)}">${c},${v}</a>`).join('')}${L.length>8?`<small>und ${L.length-8} weitere</small>`:''}</div>`).join('')}</div>`:'')+
    (noch.length?`<p class="leise" style="margin-top:12px">Auch in: ${noch.map(([b,L])=>`${esc(BOOK[b].de)} ${L[0][0]},${L[0][1]}`).slice(0,14).join(' · ')}${noch.length>14?' …':''}</p>`:'');}
function karteStart(id){K.ord=null;if(!K.w){const g=GEBIET.israel;karteAuf(...g);}ortWahl(id===undefined?-1:id);
  const e=$('#karte'),P=new Map();let weg=0;
  e.addEventListener('wheel',v=>{v.preventDefault();const r=e.getBoundingClientRect();karteZoom(Math.exp(-v.deltaY*(v.ctrlKey?.012:.003)),v.clientX-r.left,v.clientY-r.top);},{passive:false});
  e.addEventListener('pointerdown',v=>{if(v.target.closest('button')){weg=0;return;}P.set(v.pointerId,[v.clientX,v.clientY]);if(P.size===1)weg=0;});
  e.addEventListener('pointermove',v=>{const a=P.get(v.pointerId);if(!a)return;const r=e.getBoundingClientRect(),f=K.w/r.width,d=()=>{const [a,b]=[...P.values()];return Math.hypot(a[0]-b[0],a[1]-b[1]);};
    if(P.size===2){const d0=d();P.set(v.pointerId,[v.clientX,v.clientY]);const [a,b]=[...P.values()];weg=99;karteZoom(d()/Math.max(1,d0),(a[0]+b[0])/2-r.left,(a[1]+b[1])/2-r.top);return;}
    weg+=Math.hypot(v.clientX-a[0],v.clientY-a[1]);if(weg<6)return;e.setPointerCapture(v.pointerId);K.x-=(v.clientX-a[0])*f;K.y-=(v.clientY-a[1])*f;P.set(v.pointerId,[v.clientX,v.clientY]);karteZeig();});
  for(const n of ['pointerup','pointercancel'])e.addEventListener(n,v=>P.delete(v.pointerId));
  e.addEventListener('click',v=>{if(weg>=6){v.preventDefault();v.stopPropagation();weg=0;}},true);e.addEventListener('dragstart',v=>v.preventDefault());
  e.addEventListener('keydown',v=>{const s=K.w*.15,m={ArrowLeft:[-s,0],ArrowRight:[s,0],ArrowUp:[0,-s],ArrowDown:[0,s]}[v.key];if(m&&v.target===e){v.preventDefault();v.stopPropagation();K.x+=m[0];K.y+=m[1];karteZeig();}else if(v.key==='+'||v.key==='-')karteZoom(v.key==='+'?1.5:1/1.5);});}

// ------------------------------------------------------------------ Die drei Zugänge auf der obersten Ebene
const zugangHtml=()=>`<section class="gruppe"><h2>Anders eintauchen</h2><div class="zugang">`+
  `<a href="#/menschen"><svg viewBox="0 0 120 70" aria-hidden="true"><path d="M60 18v12M60 30H24v12M60 30h36v12M60 30v12M24 52v4M96 52v4"/><circle cx="60" cy="12" r="7"/><circle cx="24" cy="48" r="6"/><circle class="v" cx="60" cy="48" r="6"/><circle cx="96" cy="48" r="6"/></svg><span><b>Menschen</b><small>Stammbaum von Adam bis Jesus</small></span></a>`+
  `<a href="#/orte"><svg viewBox="0 0 120 70" aria-hidden="true"><path d="M8 52c14-6 20 2 32-4s10-20 24-22 18 8 28 2 12-14 22-14"/><path d="M78 60c2-8-3-12 0-20"/><circle class="v" cx="72" cy="42" r="5"/><circle cx="92" cy="48" r="3.500"/><circle cx="58" cy="54" r="3.500"/></svg><span><b>Orte</b><small>Karte mit allen Orten der Bibel</small></span></a>`+
  `<a href="#/zeit"><svg viewBox="0 0 120 70" aria-hidden="true"><path d="M8 40h104"/><circle cx="20" cy="40" r="5"/><circle cx="44" cy="40" r="5"/><circle cx="68" cy="40" r="5"/><circle class="v" cx="94" cy="40" r="7"/><path d="M20 32V20M44 48v10M68 32V20M94 50v10"/></svg><span><b>Zeit</b><small>Was wann geschah</small></span></a></div></section>`;
function drawZugang(r){const m=$('#main');
  m.innerHTML=`<div class="seite z-${r.z}">${r.z==='menschen'?(r.id?menschHtml(r.id):menschenHtml()):r.z==='zeit'?zeitHtml():orteHtml()}</div>`;
  if(r.z==='orte')karteStart(r.id);
  if(r.z==='zeit')$$('[data-ep]').forEach(a=>r.id===a.dataset.ep&&a.setAttribute('aria-current','true'));
  if(r.z==='menschen'&&r.id)$('.meilen [aria-current],.meilen .du')?.scrollIntoView({inline:'center',block:'nearest'});}
