// A true recording of the screen: a real browser window on a virtual display, filmed from outside the browser.
// node screen.cjs <base> <out.mp4> <W> <H> <dsf> <cpu> <display> [scene,scene]
const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [base,out,W,H,D,cpu,disp,only]=process.argv.slice(2);const w=Math.round(W*D),h=Math.round(H*D);
const x=spawn('Xvfb',[':'+disp,'-screen','0',`${w}x${h}x24`,'-nolisten','tcp'],{stdio:'ignore'});await new Promise(r=>setTimeout(r,900));
const b=await chromium.launch({headless:false,env:{...process.env,DISPLAY:':'+disp},args:['--kiosk','--window-position=0,0',`--window-size=${w},${h}`,`--force-device-scale-factor=${D}`,'--hide-scrollbars','--disable-infobars'],ignoreDefaultArgs:['--enable-automation']});
const p=await(await b.newContext({viewport:null})).newPage();if(+cpu>1){const c=await p.context().newCDPSession(p);await c.send('Emulation.setCPUThrottlingRate',{rate:+cpu})}
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','x11grab','-framerate','30','-draw_mouse','0','-video_size',`${w}x${h}`,'-i',':'+disp,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2',out],{stdio:['pipe','ignore','inherit']});
const t0=Date.now();await p.goto(base,{waitUntil:'commit'});const T=[];const mark=m=>T.push(m+' '+((Date.now()-t0)/1000).toFixed(1));
await p.waitForTimeout(only?2500:14000);console.log(await p.evaluate(()=>innerWidth+'x'+innerHeight+' @'+devicePixelRatio));
const glide=(y,ms)=>p.evaluate(([y,ms])=>new Promise(r=>{document.documentElement.style.scrollBehavior='auto';const a=scrollY,t=performance.now();const f=n=>{const u=Math.min(1,(n-t)/ms);scrollTo(0,a+(y-a)*(u*u*(3-2*u)));u<1?requestAnimationFrame(f):r()};requestAnimationFrame(f)}),[y,ms]);
let secs=await p.evaluate(()=>[...document.querySelectorAll('[data-days],[data-gold],[data-window],[data-watch],[data-shelf],[data-dawn]')].map(e=>{const r=e.getBoundingClientRect();return[Object.keys(e.dataset)[0],r.top+scrollY,r.height]}));if(only)secs=secs.filter(s=>only.split(',').includes(s[0]));
const ih=await p.evaluate(()=>innerHeight);for(const [k,top,hh] of secs){mark(k);await glide(top,1500);if(hh>ih*1.3)await glide(top+hh-ih,3500);await p.waitForTimeout({days:26000,gold:13000,window:12000,dawn:8000}[k]||4500)}
if(!only){mark('back');for(const [,top] of secs.slice().reverse()){await glide(top,1200);await p.waitForTimeout(600)}}
f.stdin.write('q');await new Promise(r=>f.on('close',r));console.log(T.join(', '));await b.close();x.kill()})()
