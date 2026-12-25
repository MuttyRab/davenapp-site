// how soon after a stop is the picture as sharp as it gets: rest.cjs <base> <dpr>
const {chromium}=require('playwright');const [,,B,D]=process.argv;const fs=require('fs');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+D||2,isMobile:true,hasTouch:true});const g=await c.newPage();await g.goto(B);await g.waitForTimeout(1500);
 for(let y=0;y<3500;y+=120){await g.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await g.waitForTimeout(40)}
 for(const y of [3560,3780]){for(let k=3400;k<=y;k+=20){await g.evaluate(y=>scrollTo({top:y,behavior:'instant'}),k);await g.waitForTimeout(16)}
  const t=Date.now();for(const w of [150,500,1000,2000,4000]){await g.waitForTimeout(Math.max(0,w-(Date.now()-t)));const s=Date.now()-t;await g.screenshot({path:`out19/rest-${y}-${String(w).padStart(4,'0')}.png`,clip:{x:40,y:410,width:200,height:330}});console.log(y,w,'taken at',s)}}
 console.log(await g.evaluate(()=>[...document.querySelectorAll('canvas')].map(c=>c.className+' '+c.width+'x'+c.height).join(', ')));await b.close()})()
