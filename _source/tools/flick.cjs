// flick.cjs <port> <w> <h> <kind> <up|down> <prefix> : a hard flick over one passage, a picture as often as possible
const {chromium}=require('playwright');(async()=>{const [port,w,h,kind,dir,pre]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h},hasTouch:+w<700,isMobile:+w<700});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:'+port+'/');await p.waitForTimeout(700);const at=()=>p.evaluate(k=>{const j=window.DAVEN.roll.joins.find(j=>j.kind===k);return j&&{top:j.two.top,long:j.long,q:j.q,one:j.one.film.drawn,two:j.two.film.drawn,op:j.one.act.style.opacity}},kind);let j;for(let i=0;i<30&&!(j=await at());i++)await p.waitForTimeout(200);
const up=dir==='up';const a=j.top+(up?h*2.2:-h*1.2);await p.evaluate(v=>scrollTo(0,v),a);await p.waitForTimeout(3500);j=await at();
const z=j.top+(up?-h*1.5:h*1.6);const s=j.top+(up?h*2.2:-h*1.2);
await p.evaluate(([s,z])=>{let t0=performance.now();const f=()=>{const t=Math.min(1,(performance.now()-t0)/1100);scrollTo(0,s+(z-s)*(1-(1-t)**3));if(t<1)requestAnimationFrame(f)};f()},[s,z]);
for(let n=0;n<16;n++){const q=await at();await p.screenshot({path:`${pre}${String(n).padStart(2,'0')}.png`});console.log(n,q.q.toFixed(2),q.one.toFixed(1),q.two.toFixed(1),q.op)}
console.log('errors',errs);await b.close()})()
