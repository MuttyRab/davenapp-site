// the app's own lettering, 16 pixels to a point, as two transparent sheets
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('http://localhost:8790/p.html');await p.evaluate(()=>Promise.all(['500 32px "Frank Ruhl"','600 11px Assistant','400 34px Assistant'].map(f=>document.fonts.load(f))));
let s=fs.readFileSync('/tmp/claude-0/s/286183541315/scratchpad/w20/compass.js','utf8').replace("(D.dial","(D.dial");s=s.replace("const page = (gold, k) =>","const page = window.PAGE = (gold, k) =>");
await p.evaluate(s=>{const e=document.createElement('script');e.textContent=s;document.head.append(e)},s);
for(const [n,g] of [['ink',false],['gold',true]]){const u=await p.evaluate(async([g])=>{if(!window.PAGE)DAVEN.dial(document.createElement('canvas'));const c=window.PAGE(g,8);const o=document.createElement('canvas');o.width=3144;o.height=6816;o.getContext('2d').drawImage(c,0,0,3144,6816);return o.toDataURL('image/png')},[g]);fs.writeFileSync('/tmp/claude-0/s/286183541315/scratchpad/cmp/'+n+'.png',Buffer.from(u.split(',')[1],'base64'))}
await b.close()})()
