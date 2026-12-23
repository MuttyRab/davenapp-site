// contrast of text that sits on pictures: the text is made invisible, the pixels behind each line are measured
const {chromium}=require('playwright');const {execFileSync}=require('child_process');const fs=require('fs');const U='http://localhost:8777/';
const page=process.argv[2]||'index.html',sel=process.argv[3]||'.cover,.horizon,.stone,.wrist,.last,.turn,.luach';const sizes=(process.argv[4]||'1440x900,390x844').split(',');
(async()=>{const b=await chromium.launch();let low=[];for(const z of sizes){const [w,h]=z.split('x').map(Number);const g=await b.newPage({viewport:{width:w,height:h},reducedMotion:'reduce'});await g.clock.install({time:new Date('2026-12-22T12:00:00-05:00')});await g.goto(U+page);
const skies=page==='zmanim-guide.html'||sel.includes('horizon')?['dawn','netz','day','late','shkiah','dusk','night']:[''];
const n=await g.locator(sel).count();for(let k=0;k<n;k++){const L=g.locator(sel).nth(k);const isH=await L.evaluate(e=>e.classList.contains('horizon'));for(const sk of isH?skies:['']){await L.scrollIntoViewIfNeeded();if(sk){await g.clock.setSystemTime(new Date('2026-12-22T'+{night:'03:00',dawn:'06:30',netz:'07:30',day:'12:00',late:'15:30',shkiah:'16:28',dusk:'16:50'}[sk]+':00-05:00'));await g.waitForTimeout(1500)}
await g.waitForTimeout(sk?1600:900);
const bx=await L.boundingBox();if(!bx)continue;const items=await L.evaluate((e,sk)=>{const o=[];const R=e.getBoundingClientRect();const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentElement;if(!n.textContent.trim()||!p.checkVisibility({opacityProperty:true,visibilityProperty:true})||p.closest('.vh,script,noscript'))continue;const r=document.createRange();r.selectNodeContents(n);const s=getComputedStyle(p);let op=1;for(let x=p;x;x=x.parentElement)op*=+getComputedStyle(x).opacity;for(const q of r.getClientRects())if(q.width>2)o.push({x:q.x-R.x,y:q.y-R.y,w:q.width,h:q.height,c:s.color,op,z:parseFloat(s.fontSize),b:+s.fontWeight,t:n.textContent.trim().slice(0,34)})}return o},sk);
const st=await g.addStyleTag({content:'*{color:transparent!important;text-shadow:none!important;text-decoration-color:transparent!important;-webkit-text-fill-color:transparent!important}'});await g.waitForTimeout(150);await L.screenshot({path:'v/ink.png'});await st.evaluate(e=>e.remove());fs.writeFileSync('v/ink.json',JSON.stringify(items));
const out=execFileSync('bl/bin/python',['-c',`
import json,re,numpy as np
from PIL import Image
im=np.asarray(Image.open('v/ink.png').convert('RGB')).astype(float)/255
lin=lambda c:np.where(c<=.03928,c/12.92,((c+.055)/1.055)**2.4)
lum=lambda c:(lin(c)*[.2126,.7152,.0722]).sum(-1)
for i in json.load(open('v/ink.json')):
    x,y,w,h=[int(round(i[k])) for k in 'xywh'];p=im[max(0,y):y+h,max(0,x):x+w]
    if not p.size: continue
    m=[float(v) for v in re.findall(r'[\\d.]+',i['c'])];a=(m[3] if len(m)>3 else 1)*i['op'];c=np.array(m[:3])/255
    f=lum(c*a+p*(1-a));g=lum(p);r=(np.maximum(f,g)+.05)/(np.minimum(f,g)+.05);q=float(np.percentile(r,4))
    need=3 if i['z']>=24 or (i['z']>=18.66 and i['b']>=700) else 4.5
    if q<need: print(f"{q:.2f}<{need} {i['t']}")
`]).toString().trim();if(out)low.push(`${page} ${z} ${await L.evaluate(e=>e.className)} ${sk}\n${out}`)}}await g.close()}console.log(low.join('\n')||page+' ink ok');await b.close()})()
