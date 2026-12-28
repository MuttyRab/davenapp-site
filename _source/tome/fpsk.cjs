// frames of the same finger over the whole page, three versions, same machine, one after another. fps.cjs <w> <h> <cpu> <rounds> [from part]
const {chromium}=require('playwright');const [,,w,h,cpu,N]=process.argv.map(Number);(async()=>{const b=await chromium.launch();const R={};
for(let r=0;r<N;r++)for(const [n,B] of [['v118',8118],['v119',8792]]){const c=await b.newContext({viewport:{width:w,height:h},isMobile:true,hasTouch:true,deviceScaleFactor:w<350?1.5:2});const p=await c.newPage();await p.goto(`http://localhost:${B}/`);await p.waitForTimeout(3000);
 const s=await c.newCDPSession(p);const H=await p.evaluate(()=>document.documentElement.scrollHeight);for(let y=0;y<H;y+=h*1.5){await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await p.waitForTimeout(250)}await p.waitForTimeout(1500);await p.evaluate(()=>scrollTo({top:document.querySelector('.shelf-run__hold').getBoundingClientRect().top+scrollY-innerHeight*.6,behavior:'instant'}));await p.waitForTimeout(3000);await s.send('Emulation.setCPUThrottlingRate',{rate:cpu});
 await p.evaluate(()=>{window.F=[];let l=performance.now();const t=n=>{F.push(n-l);l=n;requestAnimationFrame(t)};requestAnimationFrame(t)});
 const go=(d,v)=>s.send('Input.synthesizeScrollGesture',{x:w/2,y:Math.round(d>0?h*.85:h*.15),yDistance:-Math.round(d),speed:v,preventFling:true});
 const T=Date.now();const st=[];for(let i=0;i<6;i++)await go(h*.5,500);for(let i=0;i<3;i++)await go(-h*.7,2200);
 const F=await p.evaluate(()=>F);(R[n]??=[]).push(...F);await c.close()}
for(const [n,F] of Object.entries(R)){F.sort((a,b)=>a-b);const q=x=>F[Math.floor(F.length*x)].toFixed(0);const sum=F.reduce((a,b)=>a+b,0);console.log(`${w}x${h} cpu/${cpu} ${n} frames ${F.length} per second ${(F.length*1000/sum).toFixed(1)} median ${q(.5)} p95 ${q(.95)} worst ${F.at(-1).toFixed(0)} ms; over 100ms ${(F.filter(x=>x>100).length*100/F.length).toFixed(1)}%`)}
await b.close()})()
