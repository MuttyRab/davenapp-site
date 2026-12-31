// passt.cjs <port> <w> <h> <kind> <prefix> [q,q,...] : one passage at given places (parts of its stretch), going down
const {chromium}=require('playwright');(async()=>{const [port,w,h,kind,pre,qs]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h},hasTouch:+w<700,isMobile:+w<700});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:'+port+'/');await p.waitForTimeout(700);await p.evaluate(()=>scrollTo(0,300));await p.waitForTimeout(500);
const at=()=>p.evaluate(k=>{const j=window.DAVEN.roll.joins.find(j=>j.kind===k);return j&&{top:j.two.top,long:j.long*.95,q:j.q,one:j.one.film.drawn,two:j.two.film.drawn}},kind);let j=await at();if(!j){console.log('no such passage here');return b.close()}
await p.evaluate(v=>scrollTo(0,v),j.top-h*.7);await p.waitForTimeout(3500);j=await at();
let y=j.top-h*.7;const go=async(t)=>{for(let i=1;i<=5;i++){await p.evaluate(v=>scrollTo(0,v),y+(t-y)*i/5);await p.waitForTimeout(40)}y=t};let n=0;
for(const g of (qs||'-.05,.04,.12,.2,.3,.45,.6,.75,.9,1.02').split(',').map(Number)){await go(j.top+g*j.long);for(let i=0;i<(process.env.SHOTS||1);i++){await p.waitForTimeout(process.env.SHOTS?120:900);const q=await at();await p.screenshot({path:`${pre}${String(n).padStart(2,'0')}.png`});console.log(n++,g,q.q.toFixed(3),(q.one??0).toFixed(1),(q.two??0).toFixed(1))}}
console.log('errors',errs);await b.close()})()
