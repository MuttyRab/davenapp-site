// passh <w> <h> <out> <kind> <q...>: a passage at given parts of its way, reached by small steps as a hand would
const {chromium}=require('playwright');const [w,h,out,kind,...qs]=process.argv.slice(2);const W=+w,H=+h;
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:W,height:H},hasTouch:W<700,isMobile:W<700,deviceScaleFactor:1});const p=await c.newPage();
await p.goto((process.env.BASE||'http://localhost:8792/')+'?c='+Date.now());await p.waitForTimeout(2500);
const find=()=>p.evaluate(k=>{const j=DAVEN.roll.joins.find(j=>j.kind===k);return [j.two.top,j.long]},kind);
let [top]=await find();for(let y=0;y<top-H*.6;y+=H*.45){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(160)}
let long;[top,long]=await find();await p.evaluate(y=>scrollTo(0,y),top-40);await p.waitForTimeout(2500);
let y=top-40;for(const q of qs){const to=top+q*long*.95;while(y<to-1){y=Math.min(to,y+H*.05);await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(60)}await p.waitForTimeout(1100);console.log(q,Math.round(y),await p.evaluate(k=>DAVEN.roll.joins.find(j=>j.kind===k).q,kind));await p.screenshot({path:out+'-'+String(Math.round(q*1000)).padStart(4,'0')+'.png'})}
await b.close()})();
