const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const at=async(p,s,o)=>{for(let i=0;i<3;i++){await p.evaluate(([s,o,i])=>{const r=document.querySelector(s).getBoundingClientRect();scrollTo({top:r.top+scrollY+o-(2-i)*30,behavior:'instant'})},[s,o,i]);await p.waitForTimeout(500)}await p.waitForTimeout(900)};
let p=await b.newPage({viewport:{width:1280,height:800}});await p.goto('http://localhost:8824/');await p.waitForTimeout(900);let k=0;
for(const o of [-560,-420,-300,-180,-60,80]){await at(p,'#names',o);await p.screenshot({path:`v/tmp/f4-a${k++}.png`})}k=0;
for(const o of [500,1100,1500]){await at(p,'#start',o);await p.screenshot({path:`v/tmp/f4-b${k++}.png`})}k=0;
const z=await p.evaluate(()=>document.querySelector('#zmanim').offsetHeight);console.log('zmanim',z);for(const q of [.45,.62,.8]){await at(p,'#zmanim',Math.round(z*q));await p.screenshot({path:`v/tmp/f4-c${k++}.png`})}await p.close();
p=await b.newPage({viewport:{width:320,height:427},isMobile:true,hasTouch:true});await p.goto('http://localhost:8824/');await p.waitForTimeout(900);k=0;for(const y of [0,8,20,40,60,90]){await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await p.waitForTimeout(260);await p.screenshot({path:`v/tmp/f4-d${k++}.png`})}
await b.close()})()
