// the small phone at the hours and at Purim: smz.cjs <port> <w> <h>
const {chromium}=require('playwright');const {execSync}=require('child_process');const [port,w,h]=process.argv.slice(2);const S='/tmp/claude-0/s/286183541315/scratchpad/v/tmp/';(async()=>{const b=await chromium.launch();const p=await(await b.newContext({viewport:{width:+w,height:+h},deviceScaleFactor:2,isMobile:true,hasTouch:true})).newPage();await p.goto(`http://localhost:${port}/`);await p.waitForTimeout(1800);const T=await p.evaluate(()=>['[data-days]','[data-window]'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.top+scrollY,r.height]}));const Y=[.02,.12,.25,.4].map(k=>T[0][0]+T[0][1]*k).concat([.1,.3,.5,.7,.85].map(k=>T[1][0]+T[1][1]*k));let i=0;
for(const y of Y){await p.evaluate(y=>scrollTo({top:y-150,behavior:'instant'}),y);await p.waitForTimeout(500);await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await p.waitForTimeout(2200);await p.screenshot({path:S+'sz'+w+'_'+(i++)+'.png'})}await b.close();
execSync(`python3 -c "
from PIL import Image
L=[Image.open('${S}sz${w}_%d.png'%i) for i in range(${Y.length})];k=${360/w/2*0.72};L=[i.resize((int(i.width*k),int(i.height*k))) for i in L];w,h=L[0].size;s=Image.new('RGB',(9*(w+4),h))
for i,a in enumerate(L):s.paste(a,(i*(w+4),0))
s.save('${S}q${w}.png')"`)})()
