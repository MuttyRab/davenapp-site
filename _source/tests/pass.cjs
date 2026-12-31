// every passage at rest, stopped at shares of its way while going down (or up): node pass.cjs <port> <w> <h> <out> [up] [kind]
const {chromium}=require('playwright');(async()=>{const [port,W,H,out,dir,only]=process.argv.slice(2);const m=+W<700;const b=await chromium.launch();const p=await(await b.newContext({viewport:{width:+W,height:+H},isMobile:m,hasTouch:m})).newPage();p.on('pageerror',e=>console.log('ERROR',e.message));await p.goto('http://localhost:'+port+'/');await p.waitForTimeout(3000);
const J=await p.evaluate(()=>DAVEN.roll.joins.map(j=>({k:j.kind,t:j.two.top,l:j.long})));let n=0;const T=[];
for(const j of J){if(only&&only!==j.k)continue;const S=[.03,.09,.2,.45,.7,.85];if(dir==='up')S.reverse();let y=j.t+(dir==='up'?1.15:-.15)*j.l;await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),y);await p.waitForTimeout(4500);
for(const s of S){const to=j.t+s*j.l*.95;const st=(to-y)/8;for(let k=0;k<8;k++){y+=st;await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),y);await p.waitForTimeout(30)}await p.waitForTimeout(1900);const q=await p.evaluate(k=>DAVEN.roll.joins.find(j=>j.kind===k).q,j.k);T.push(j.k+' '+s+' q='+q.toFixed(2));await p.screenshot({path:out+'-'+String(n++).padStart(2,'0')+'.png'})}}
console.log(T.join('; '));await b.close();
require('child_process').execFileSync('/tmp/claude-0/s/286183541315/scratchpad/bl/bin/python',['-c',`
import glob
from PIL import Image,ImageDraw
L=sorted(glob.glob('${out}-[0-9][0-9].png'));T='''${T.join('|')}'''.split('|');w=${m?190:380};h=round(w*${H}/${W});C=${m?12:6}
o=Image.new('RGB',(w*C,h*-(-len(L)//C)))
for i,f in enumerate(L):
    m=Image.open(f).convert('RGB').resize((w,h));ImageDraw.Draw(m).text((6,4),T[i],fill=(120,255,120));o.paste(m,(i%C*w,i//C*h))
o.save('${out}.png')
import os
[os.remove(f) for f in L]`])})()
