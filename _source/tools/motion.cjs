// Real-time recording of the homepage. node motion.cjs <base> <out> <W> <H> <dsf> <cpu> <kbps|0> [font px]
// Saves the recorded screen (webm) and, for every scene, when each new picture really reached the screen.
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const [base,out,W,H,dsf,cpu,kbps,font]=process.argv.slice(2);fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({args:font?['--blink-settings=defaultFontSize='+font]:[]});
const c=await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:+dsf,isMobile:+W<700,hasTouch:+W<700});const p=await c.newPage();
await p.addInitScript(()=>{window.__d=[];const o=CanvasRenderingContext2D.prototype.drawImage;let lastT=-1;CanvasRenderingContext2D.prototype.drawImage=function(...a){const t=performance.now();const k=this.canvas.closest('section,[data-gold],[data-friday]')?.className||'';if(t-lastT>1||true)window.__d.push([t,k,'c']);lastT=t;return o.apply(this,a)};
window.__raf=[];const f=t=>{window.__raf.push(t);requestAnimationFrame(f)};requestAnimationFrame(f);
new PerformanceObserver(l=>l.getEntries().forEach(e=>(window.__long=window.__long||[]).push([e.startTime,e.duration]))).observe({type:'longtask',buffered:true});
document.addEventListener('DOMContentLoaded',()=>{const hook=v=>{if(v.__h)return;v.__h=1;const cb=(n,m)=>{window.__d.push([n,v.closest('section')?.className||'','v',m.presentedFrames,m.mediaTime]);v.requestVideoFrameCallback(cb)};v.requestVideoFrameCallback&&v.requestVideoFrameCallback(cb)};document.querySelectorAll('video').forEach(hook);new MutationObserver(()=>document.querySelectorAll('video').forEach(hook)).observe(document,{subtree:true,childList:true})})});
const s=await c.newCDPSession(p);await s.send('Network.enable');await s.send('Network.setCacheDisabled',{cacheDisabled:true});
if(+kbps)await s.send('Network.emulateNetworkConditions',{offline:false,latency:150,downloadThroughput:kbps*125,uploadThroughput:kbps*60});
if(+cpu>1)await s.send('Emulation.setCPUThrottlingRate',{rate:+cpu});
const shots=[];let n=0;s.on('Page.screencastFrame',e=>{fs.writeFileSync(`${out}/${String(n).padStart(5,'0')}.jpg`,Buffer.from(e.data,'base64'));shots.push(e.metadata.timestamp);n++;s.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{})});
await s.send('Page.startScreencast',{format:'jpeg',quality:80,maxWidth:+process.env.MAX||900,maxHeight:+process.env.MAX||900,everyNthFrame:1});
const t0=Date.now();const marks=[];const mark=m=>marks.push([m,(Date.now()-t0)/1000]);
await p.goto(base,{waitUntil:'commit'});await p.waitForTimeout(+process.env.HERO||20000);
const secs=await p.evaluate(()=>[...document.querySelectorAll('[data-days],[data-gold],[data-window],[data-watch],[data-shelf],[data-dawn]')].map(e=>{const r=e.getBoundingClientRect();return[Object.keys(e.dataset)[0],r.top+scrollY,r.height]}));
// a hand on a wheel or a thumb: eased, continuous, driven by the page's own frames
const glide=(y,ms)=>p.evaluate(([y,ms])=>new Promise(r=>{document.documentElement.style.scrollBehavior='auto';const a=scrollY,t=performance.now();const f=n=>{const u=Math.min(1,(n-t)/ms);scrollTo(0,a+(y-a)*(u*u*(3-2*u)));u<1?requestAnimationFrame(f):r()};requestAnimationFrame(f)}),[y,ms]);
for(const [k,top,h] of secs){mark(k);await glide(top,1500);if(h>+H*1.3){await glide(top+h-H,3500)}await p.waitForTimeout({days:23500,gold:14000,window:6000,dawn:9000}[k]||4500)}
mark('back');for(const [k,top] of secs.slice().reverse()){await glide(top,1200);await p.waitForTimeout(700)}mark('end');
const r=await p.evaluate(()=>({d:window.__d,raf:window.__raf,long:window.__long||[],v:document.querySelectorAll('video').length}));await s.send('Page.stopScreencast');
fs.writeFileSync(out+'/log.json',JSON.stringify({shots,marks,...r}));await b.close();
let list='';shots.forEach((t,i)=>{list+=`file '${String(i).padStart(5,'0')}.jpg'\nduration ${Math.max(.005,((shots[i+1]||t+.04)-t)).toFixed(4)}\n`});fs.writeFileSync(out+'/list.txt',list);
execSync(`ffmpeg -y -loglevel error -f concat -safe 0 -i ${out}/list.txt -vf "fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -crf 22 -pix_fmt yuv420p ${out}.mp4`);
// for each scene: how often a new picture arrives
const by={};for(const e of r.d){(by[e[1]]=by[e[1]]||[]).push(e[0])}
for(const k in by){const t=[...new Set(by[k].map(v=>Math.round(v)))].sort((a,b)=>a-b);const g=t.slice(1).map((v,i)=>v-t[i]).filter(v=>v>2);const run=g.filter(v=>v<1500);const s2=run.slice().sort((a,b)=>a-b);console.log(k.padEnd(26),'draws',t.length,'median gap',s2[s2.length>>1],'p95',s2[Math.floor(s2.length*.95)],'stalls>100ms',g.filter(v=>v>100&&v<1500).length)}
const rg=r.raf.slice(1).map((v,i)=>v-r.raf[i]);const rs=rg.slice().sort((a,b)=>a-b);console.log('page frames median',rs[rs.length>>1].toFixed(1),'p95',rs[Math.floor(rs.length*.95)].toFixed(1),'worst',rs.at(-1).toFixed(0),'| long tasks',r.long.length,'sum',Math.round(r.long.reduce((a,v)=>a+v[1],0)),'ms | videos',r.v,'| shots',shots.length)})()
