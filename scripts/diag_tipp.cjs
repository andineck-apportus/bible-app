// Diagnose (nur Branch diag-blatt): Wann geht nach einem Wisch am Kontext-Blatt der nächste Tipp verloren?
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');const ROOT=path.join(__dirname,'../build/bible'),N=+process.argv[2]||5,NUR=process.argv[3];
const ART={html:'text/html; charset=utf-8',js:'text/javascript',svg:'image/svg+xml'};
const srv=http.createServer((q,r)=>{const f=decodeURIComponent(q.url.split('?')[0]).slice(1)||'index.html';fs.readFile(path.join(ROOT,f),(e,d)=>{r.writeHead(e?404:200,{'Content-Type':ART[f.split('.').pop()]||'application/octet-stream'});r.end(e?'':d);});});
const V=[];   // [Name, Schrittabstand ms (null: auf die Seite warten), Pause bis zum Tipp, Weg in px, touchmove am Kopf abfangen]
for(const s of [null,0,5,10,20])V.push([`Schritt ${s===null?'wartet':s+' ms'}, Pause 450`,s,450,50,false]);
for(const w of [1000,2000,4000])V.push([`Schritt 5 ms, Pause ${w}`,5,w,50,false]);
V.push(['Schritt 5 ms, Pause 450, touchmove am Kopf abgefangen',5,450,50,true]);V.push(['Schritt 0 ms, Pause 450, touchmove am Kopf abgefangen',0,450,50,true]);
srv.listen(0,'127.0.0.1',async()=>{const U=`http://127.0.0.1:${srv.address().port}/index.html`,b=await chromium.launch();
 const eine=async([name,schritt,pause,weg,fang])=>{const c=await b.newContext({serviceWorkers:'block',viewport:{width:375,height:740},hasTouch:true,isMobile:true,deviceScaleFactor:2}),p=await c.newPage();await c.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
  await p.goto(U+'#/MRK/4,35');await p.waitForFunction(()=>document.querySelector('main').children.length&&!document.querySelector('main .warte, #ctx .warte'));await p.waitForTimeout(450);
  if(fang)await p.evaluate(()=>document.querySelector('#ctx').addEventListener('touchmove',e=>{if(e.target.closest('.kopf'))e.preventDefault();},{passive:false}));
  await p.evaluate(()=>{window.LOG=[];for(const n of ['touchstart','touchend','touchcancel','pointerdown','pointerup','pointercancel','click','scroll','scrollend'])addEventListener(n,e=>LOG.push([Math.round(performance.now()),n,Math.round(scrollY)]),true);});
  const cdp=await c.newCDPSession(p),box=()=>p.evaluate(()=>{const c=document.querySelector('#ctx'),r=c.getBoundingClientRect();return{h:getComputedStyle(c).display==='none'?0:Math.round(r.height),top:r.top,y:Math.round(scrollY)};});
  const zieh=async(y0,y1)=>{const A=[],t=async(type,y)=>{A.push(cdp.send('Input.dispatchTouchEvent',{type,touchPoints:y==null?[]:[{x:180,y}]}));await(schritt===null?A[A.length-1]:new Promise(r=>setTimeout(r,schritt)));};await t('touchStart',y0);for(let i=1;i<=8;i++)await t('touchMove',y0+(y1-y0)*i/8);await t('touchEnd');await Promise.all(A);};
  const klick=()=>p.evaluate(()=>LOG.some(l=>l[1]==='click'));let zu=0,auf=0,zweiter=0,verl=0,bsp='';
  for(let i=0;i<N;i++){await p.evaluate(()=>setBlatt('klein'));await p.waitForTimeout(450);const a=await box();await p.evaluate(()=>LOG.length=0);await zieh(a.top+12,a.top+12+weg);await p.waitForTimeout(pause);const e=await box();if(e.h===0)zu++;
   const W=await p.evaluate(()=>LOG.splice(0));await p.tap('[data-dtab=kontext]');await p.waitForTimeout(450);
   if(await klick())auf++;else{verl++;const T=await p.evaluate(()=>LOG.splice(0));await p.tap('[data-dtab=kontext]');await p.waitForTimeout(450);if(await klick())zweiter++;if(!bsp)bsp=JSON.stringify({vorher:a.y,nachher:e.y,wisch:W.map(l=>l.join(' ')),tipp:T.map(l=>l.join(' '))});}
   await p.evaluate(()=>setBlatt(''));await p.waitForTimeout(400);}
  console.log(`TIPP ${name}: Blatt zu ${zu}/${N}, Tipp klickt ${auf}/${N}, verloren ${verl}, zweiter Tipp klickt ${zweiter}/${verl}`);if(bsp)console.log('  BSP '+bsp.slice(0,900));await c.close();};
 const F=V.filter(v=>!NUR||v[0].includes(NUR));await Promise.all([0,1,2].map(async()=>{while(F.length)await eine(F.shift());}));
 await b.close();srv.close();});
