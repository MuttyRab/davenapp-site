// scroll sequences for review: seq.cjs <base> <outdir>
const {chromium}=require('playwright');const fs=require('fs');const [,,B,O]=process.argv;fs.mkdirSync(O,{recursive:true});
const P=['index','siddur-for-iphone','siddur-for-apple-watch','zmanim-guide','daily-tehillim','chanukah-davening','siddur-he','faq','support','contact','share','404'];
(async()=>{const b=await chromium.launch();
for(const [tag,w,h,d,m] of [['desktop',1440,900,1,false],['phone',390,844,2,true]]){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:d,isMobile:m,hasTouch:m});
for(const p of P){const g=await c.newPage();await g.goto(B+p+'.html');await g.waitForTimeout(p==='index'?2500:900);const H=await g.evaluate(()=>document.documentElement.scrollHeight);const n=p==='index'?99:p==='404'||p==='faq'?1:m?3:4;let i=0;
for(let y=0;y<H-60&&i<n;y+=Math.round(h*.88)){await g.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await g.waitForTimeout(700);await g.screenshot({path:`${O}/${tag}-${p}-${String(++i).padStart(2,'0')}.png`})}
await g.close()}
const g=await c.newPage();await g.goto(B+'index.html');for(let i=1;i<=9;i++){await g.waitForTimeout(i===1?1500:2000);await g.screenshot({path:`${O}/${tag}-motion-hero-${i}.png`})}
await g.evaluate(()=>document.querySelector('.turn__shot').scrollIntoView({block:'center',behavior:'instant'}));await g.waitForTimeout(1200);await g.evaluate(()=>document.querySelector('[data-day=purim]').click());for(let i=1;i<=4;i++){await g.waitForTimeout(i===4?1600:230);await g.screenshot({path:`${O}/${tag}-motion-day-${i}.png`})}
for(const k of ['teshuva','av']){await g.evaluate(k=>document.querySelector(`[data-day=${k}]`).click(),k);await g.waitForTimeout(2200);await g.screenshot({path:`${O}/${tag}-day-${k}.png`})}
await g.evaluate(()=>document.querySelector('.horizon').scrollIntoView({behavior:'instant'}));await g.waitForTimeout(1500);for(const z of ['Netz','Shkiah','Tzeis']){await g.evaluate(z=>[...document.querySelectorAll('.horizon .times__list button')].find(e=>e.textContent.includes(z)).click(),z);await g.waitForTimeout(1500);await g.screenshot({path:`${O}/${tag}-sky-${z.toLowerCase()}.png`})}
await c.close()}await b.close()})()
