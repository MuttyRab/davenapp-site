// A true recording of the screen: a real browser window on a virtual display, filmed from outside the browser.
// The page is scrolled by hand all through: slowly down to the foot, fast up, fast down half way, slowly up.
// node ride.cjs <base> <out.mp4> <W> <H> <dsf> <cpu> <display>
const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [base,out,W,H,D,cpu,disp,only]=process.argv.slice(2);const w=Math.round(W*D),h=Math.round(H*D);const B=Math.round(87*D),SW=Math.max(w,Math.round(520*D)),SH=h+B+Math.round(12*D);const m=+W<700;
const x=spawn('Xvfb',[':'+disp,'-screen','0',`${SW}x${SH}x24`,'-nolisten','tcp'],{stdio:'ignore'});await new Promise(r=>setTimeout(r,900));
const b=await chromium.launch({headless:false,env:{...process.env,DISPLAY:':'+disp},args:['--window-position=0,0',`--window-size=${Math.round(SW/D)},${Math.round(SH/D)}`,`--force-device-scale-factor=${D}`,'--hide-scrollbars','--disable-infobars'],ignoreDefaultArgs:['--enable-automation']});
const p=await(await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:+D,isMobile:m,hasTouch:m})).newPage();const slow=+W<=320;/* the smallest phone is also a slow one, on a slow line */if(+cpu>1||slow){const c=await p.context().newCDPSession(p);await c.send('Emulation.setCPUThrottlingRate',{rate:slow?4:+cpu});if(slow){await c.send('Network.enable');await c.send('Network.emulateNetworkConditions',{offline:false,latency:150,downloadThroughput:375000,uploadThroughput:180000})}}
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','x11grab','-framerate','30','-draw_mouse','0','-video_size',process.env.FULL?`${SW}x${SH}`:`${w}x${h}`,'-i',process.env.FULL?':'+disp:`:${disp}+${process.env.OX||0},${process.env.OY||B}`,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2',out],{stdio:['pipe','ignore','inherit']});
const t0=Date.now();await p.goto(base,{waitUntil:'commit'});const T=[];const mark=m=>T.push(m+' '+((Date.now()-t0)/1000).toFixed(1));
await p.waitForTimeout(+(process.env.WAIT||4000));console.log(await p.evaluate(()=>innerWidth+'x'+innerHeight+' @'+devicePixelRatio));
const cdp=await p.context().newCDPSession(p);const room=()=>p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);
// a finger or a wheel, at a speed in points a second; the browser's own scrolling, nothing set by script
const go=async(dist,speed)=>{if(m)await cdp.send('Input.synthesizeScrollGesture',{x:Math.round(W/2),y:Math.round(H/2),yDistance:-Math.round(dist),speed:Math.round(speed),preventFling:false});else{const t=Date.now();for(let d=0;d<Math.abs(dist);d+=60){await p.mouse.wheel(0,Math.sign(dist)*60);const w=t+(d+60)/speed*1000-Date.now();if(w>0)await p.waitForTimeout(w)}}};
await p.mouse.move(W/2,H/2);const V=+(process.env.SPEED||H*.85),end=await room();mark('slow down');
for(let y=0;y<end;){const d=Math.min(H*2.4,end-y);await go(d,V);y+=d;await p.waitForTimeout(500)}mark('foot');await p.waitForTimeout(900);
mark('fast up');await go(-end-200,H*4.2);await p.waitForTimeout(900);mark('fast down');await go(end*.5,H*4.2);await p.waitForTimeout(900);mark('slow up');await go(-H*3,V);await p.waitForTimeout(900);
f.stdin.write('q');await new Promise(r=>f.on('close',r));console.log(T.join(', '));await b.close();x.kill()})()
