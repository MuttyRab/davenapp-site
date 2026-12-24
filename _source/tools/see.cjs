// scroll stops of a page. node see.cjs <page> <w> <h> <out prefix> <y list: number | sel:css | friday:0.3> [scale]
const {chromium}=require('playwright');const [,,P,W,H,OUT,YS,SC]=process.argv;
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:+(SC||1),timezoneId:'America/New_York',isMobile:+W<700,hasTouch:+W<700});const g=await c.newPage();
g.on('pageerror',e=>console.log('ERR',e.message));g.on('console',m=>{if(m.type()=='error')console.log('CON',m.text())});g.on('response',r=>{if(r.status()>399)console.log(r.status(),r.url().split('/').slice(3).join('/'))});
await g.goto('http://localhost:8777/'+P);await g.waitForTimeout(1500);
for(const y of YS.split(',')){let t;
 if(y.startsWith('friday:'))t=await g.evaluate(p=>{const f=document.querySelector('.friday');return p*(f.offsetHeight-innerHeight)},+y.slice(7));
 else if(y.startsWith('sel:'))t=await g.evaluate(s=>{const [q,o]=s.split('+');return document.querySelector(q).getBoundingClientRect().top+scrollY+(+o||0)},y.slice(4));else t=+y;
 await g.evaluate(y=>scrollTo({top:y,behavior:'instant'}),t);await g.waitForTimeout(1600);await g.screenshot({path:OUT+'-'+y.replace(/[^\w.]/g,'_')+'.png'})}
console.log(await g.evaluate(()=>[document.documentElement.scrollHeight,document.documentElement.scrollWidth,innerWidth]));await b.close()})()
