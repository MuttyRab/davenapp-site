// separate 1170x2532 phone captures: phone3.cjs <base> <out>
const {chromium}=require('playwright');const fs=require('fs');const [,,B,O]=process.argv;fs.rmSync(O,{recursive:true,force:true});fs.mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true,timezoneId:'America/New_York',locale:'en-US'});let n=0;
const walk=async(p,name,max)=>{const g=await c.newPage();await g.goto(B+p);await g.waitForTimeout(p?1500:3200);const H=await g.evaluate(()=>document.documentElement.scrollHeight);let y=0,i=0;
 while(i<max){n++;i++;await g.screenshot({path:`${O}/${String(n).padStart(2,'0')}-${name}-${i}.png`});if(y>=H-844)break;const to=Math.min(H-844,y+720);await g.evaluate(async([a,z])=>{for(let k=1;k<=24;k++){scrollTo({top:a+(z-a)*k/24,behavior:'instant'});await new Promise(r=>setTimeout(r,35))}},[y,to]);y=to;await g.waitForTimeout(2600)}await g.close()};
await walk('','home',99);for(const [p,s,m] of [['siddur-for-iphone.html','iphone-guide',2],['siddur-for-apple-watch.html','watch-guide',2],['zmanim-guide.html','zmanim-guide',2],['daily-tehillim.html','tehillim',1],['chanukah-davening.html','chanukah',2],['siddur-he.html','hebrew',1],['faq.html','faq',1],['support.html','support',1],['share.html','share',1]])await walk(p,s,m);
console.log(n);await b.close()})()
