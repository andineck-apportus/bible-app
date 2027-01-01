// Die übrigen Menschen mit Namen: meist ein einziges Mal genannt, oft in einer Liste. Lädt mit den Daten zusammen als Paket w/namen (scripts/lesefluss_welt.py, namen()),
// erst wenn man «Alle Namen», einen dieser Menschen, «Weitere Namen» beim Vers oder die Suche danach öffnet. Stammbaum, Tabelle und Karte zeigen sie nicht.
// N: {p: Menschen, z: Zahlen}. Ein Mensch: n Name, u Zusatz («Sohn von Berechja»), g Geschlecht, t Text, r Stellen, e Epoche oder z Grund, v Vater, m Mutter, p Ehe, k Kinder mit
// eigener Seite im Stammbaum, s Geschwister, a2 Gruppen. Verwandte: [Kennung, '?' wenn nicht gesichert].
const A=N.p,W0=welt().p,kurz=n=>n.split(/,| in | aus | \(/)[0],kind={},vers={},gleich={};
const merk=(o,k,x)=>{const L=o[k]||(o[k]=[]);if(!L.includes(x))L.push(x);};
for(const [id,p] of Object.entries(A)){for(const v of [p.v,p.m])if(v)merk(kind,v[0],id);for(const r of p.r)merk(vers,r,id);merk(gleich,fold(p.n),id);for(const o of p.o||[])merk(gleich,fold(o),id);}
for(const [id,p] of Object.entries(W0))if(!p.a)merk(gleich,fold(kurz(p.n)),id);
const ort1=p=>refText(Array.isArray(p.r)?p.r[0]:(p.r||'').split('-')[0]),zusatz=id=>{const p=mensch(id);return A[id]?p.u||ort1(p):p.n.length>kurz(p.n).length?p.n.slice(kurz(p.n).length).replace(/^, /,''):p.r?ort1(p):'';};
const auch=id=>A[id]&&A[id].o?` data-n="${esc([A[id].n,...A[id].o].join(' '))}"`:` data-n="${esc(kurz(mensch(id).n))}"`;
const chip=(id,q)=>`<a href="#/menschen/${id}">${mw(id)}${esc(mensch(id).n)}${q?' <small>wahrscheinlich</small>':''}</a>`,genau=id=>`<a href="#/menschen/${id}"${auch(id)}>${mw(id)}${esc(kurz(mensch(id).n))} <small>${esc(zusatz(id))}</small></a>`;
const zeile=id=>`<details class="pe" name="pe"><summary><b>${esc(A[id].n)}</b><span>${esc(zusatz(id))}</span></summary><div class="in"><p>${rich(A[id].t)}</p><p><a class="kn2" href="#/menschen/${id}">${IC.baum}Mehr dazu</a></p></div></details>`;
const kinder=id=>[...new Set([...(A[id]?(A[id].k||[]).map(x=>x[0]):kinderVon(id)),...(kind[id]||[])])],unsicher=(k,id)=>[A[k]&&A[k].v,A[k]&&A[k].m].some(v=>v&&v[0]===id&&v[1]);
const namensvettern=id=>[...new Set([A[id]?A[id].n:kurz(W0[id].n),...((A[id]||{}).o||[])].flatMap(n=>gleich[fold(n)]||[]))].filter(x=>x!==id);
const reihe2=(h,L)=>L.length?`<p><small>${h}</small>${L.join('')}</p>`:'';
function seite(id){const p=A[id],K2=kinder(id),el=[p.v,p.m].filter(Boolean),gs=[...new Set([...el.filter(x=>!x[1]).flatMap(x=>kinder(x[0]).filter(y=>!unsicher(y,x[0]))),...(p.s||[]).map(x=>x[0])])].filter(x=>x!==id),e=p.e&&epoche(p.e),V=namensvettern(id),S=r=>`<a href="${refHref(r)}">${esc(refText(r))}</a>`;
  const baum=reihe2(p.g==='w'?'Tochter von':p.g?'Sohn von':'Kind von',el.map(x=>chip(...x)))+reihe2(p.g==='w'?'Frau von':'Mann von',(p.p||[]).map(x=>chip(...x)))+reihe2(p.g==='w'?'Mutter von':p.g?'Vater von':'Vater oder Mutter von',K2.map(x=>chip(x,unsicher(x,id))))+reihe2('Geschwister',gs.map(x=>chip(x)));
  return `<div class="nmk"><h1>${mw(id)}${esc(p.n)}</h1>${p.u&&!p.t.startsWith(p.u)?`<p class="leise">${esc(p.u)}</p>`:''}<p class="satz">${rich(p.t)}</p>${baum?`<section class="gruppe"><h2>Familie</h2><div class="kb2">${baum}</div></section>`:''}`+
    `<section class="gruppe"><h2>${p.r.length>1?`${p.r.length} Stellen`:'Die Stelle'}</h2><div class="namen">${p.r.slice(0,12).map(S).join('')}</div>${p.r.length>12?`<details class="bl"><summary>Alle ${p.r.length} Stellen</summary><div class="namen">${p.r.slice(12).map(S).join('')}</div></details>`:''}</section>`+
    `<section class="gruppe"><h2>Zeit</h2><p class="satz">${e?`<a href="#/zeit/${e.id}">${esc(e.kurz)}</a>`:`${esc(welt().zo[p.z][0])}. ${esc(welt().zo[p.z][1])}`}</p></section>`+
    ((p.a2||[]).length?`<section class="gruppe"><h2>Mehr dazu</h2><div class="namen">${p.a2.map(x=>`<a href="#/menschen/${x}">${esc(W0[x].n)}</a>`).join('')}</div></section>`:'')+
    (V.length?`<section class="gruppe"><h2>Nicht zu verwechseln mit</h2><p class="satz">Diese Menschen heissen gleich. Ob zwei davon derselbe Mensch sind, sagt der Text oft nicht.</p><div class="namen">${V.map(genau).join('')}</div></section>`:'')+
    `<p class="leise" style="margin-top:36px">Der Eintrag ist nach festen Regeln aus dem Bibeltext und dem Namensverzeichnis von <a href="https://www.stepbible.org" target="_blank" rel="noopener">STEPBible</a> (CC BY) erzeugt. Entwurf, fachlich noch nicht geprüft.</p></div>`;}
// «Alle Namen»: je Zeit eine zugeklappte Liste unter den bekannteren Menschen
const JE={};for(const [id,p] of Object.entries(A))merk(JE,p.e||p.z,id);for(const L of Object.values(JE))L.sort((a,b)=>A[a].n.localeCompare(A[b].n,'de'));
const weitere=k=>JE[k]?`<details class="bl wn"><summary>${JE[k].length} weitere Namen</summary><div class="namen">${JE[k].map(genau).join('')}</div></details>`:'';
const zahlen=()=>{const z=N.z;return `<p class="satz nzahl"><b>${z.m+z.w+z.x} Menschen</b> nennt die Bibel nach unserer Zählung mit Namen: ${z.m} Männer und ${z.w} Frauen; bei ${z.x} ist das Geschlecht offen. Dazu kommen ${z.o} ohne Namen, von denen sie etwas erzählt, und ${z.g} Gruppen und Völker.</p><p class="leise">Andere Zählungen kommen auf andere Zahlen: Oft bleibt offen, ob zwei gleiche Namen denselben Menschen meinen und ob ein Name für einen Menschen, eine Sippe oder einen Ort steht.</p>`;};
// Beim Vers und beim Abschnitt: wenige als Zeilen mit Text, viele als Liste
const inVersen=L=>[...new Set(L.flatMap(r=>vers[r]||[]))],zeig=L=>L.length>6?`<div class="namen">${L.map(genau).join('')}</div>`:L.map(zeile).join('');
// Auf der Tafel eines Menschen im Stammbaum: Verwandte und Gleichnamige, die nur hier stehen
function dazu(id){const K2=(kind[id]||[]),P2=Object.keys(A).filter(x=>(A[x].p||[]).some(y=>y[0]===id)),E2=Object.keys(A).filter(x=>(A[x].k||[]).some(y=>y[0]===id)),V=namensvettern(id).filter(x=>A[x]),z=(h,L)=>L.length?`<p class="neben"><small>${h}</small>${L.join('')}</p>`:'';
  return z('Eltern',E2.map(x=>chip(x)))+z('Ehe',P2.map(x=>chip(x)))+z('Kinder',K2.map(x=>chip(x,unsicher(x,id))))+z('Gleicher Name',V.slice(0,8).map(genau))+(V.length>8?`<p class="leise">Dazu ${V.length-8} weitere mit diesem Namen unter <a href="#/menschen/alle">Alle Namen</a>.</p>`:'');}
const suche2=f=>Object.keys(A).filter(x=>[A[x].n,...(A[x].o||[])].some(n=>fold(n).startsWith(f))).sort((a,b)=>A[a].n.length-A[b].n.length||A[b].r.length-A[a].r.length);
return {hat:id=>!!A[id],seite,weitere,zahlen,inVersen,zeig,dazu,suche:suche2,zusatz,p:A};
