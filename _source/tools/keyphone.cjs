// key phone captures of the live site at chosen moments of each scene, 1170x2532. keyphone.cjs <base> <out>
const {chromium}=require('playwright');const fs=require('fs');const [,,B,O]=process.argv;fs.rmSync(O,{recursive:true,force:true});fs.mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,timezoneId:'America/New_York',locale:'en-US'});let n=0;
const move=async(g,z)=>{await g.evaluate(async z=>{const a=scrollY,k=Math.max(12,Math.round(Math.abs(z-a)/45));for(let i=1;i<=k;i++){scrollTo({top:a+(z-a)*i/k,behavior:'instant'});await new Promise(r=>setTimeout(r,33))}},z);await g.waitForTimeout(2800)};
const shot=async(g,name)=>{n++;await g.screenshot({path:`${O}/${String(n).padStart(2,'0')}-${name}.png`})};
const g=await c.newPage();await g.goto(B);await g.waitForTimeout(4500);
for(const [sel,name,at] of [['#friday','opening-shacharis',0],['#friday','opening-shabbos',.45],['#features','calendar-purim',.3],['#features','calendar-rosh-chodesh-chanukah',.62],['#kedusha,.act--gold','kedusha',.4],['#zmanim','zmanim-morning',.45],['#zmanim','zmanim-evening',.85],['#watch','watch',null],['#premium','premium',null],['#faq','questions',null],['#guides','guides',null],['#start','closing-dawn',.15],['#start','closing-modeh-ani',1]]){
 const z=await g.evaluate(([s,a])=>{let e=document.querySelector(s);if(!e)return null;e=e.closest('.run')||e;const r=e.getBoundingClientRect(),t=r.top+scrollY,H=document.documentElement.scrollHeight-innerHeight;return Math.min(H,Math.round(a===null?t-24:t+Math.max(0,r.height-innerHeight)*a))},[sel,at]);
 if(z===null){console.log('none',sel);continue}await move(g,z);await shot(g,name);console.log(name,z)}
await g.close();for(const [p,s,y] of [['siddur-for-iphone.html','guide-iphone',0],['siddur-for-apple-watch.html','guide-watch',0],['zmanim-guide.html','guide-zmanim',0],['chanukah-davening.html','guide-chanukah',720],['siddur-he.html','guide-hebrew',0]]){const q=await c.newPage();await q.goto(B+p);await q.waitForTimeout(2500);if(y)await move(q,y);await shot(q,s);await q.close()}
await b.close()})()
