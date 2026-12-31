// how bright the screen is where a visitor may stop: dark.cjs <base> <from> <to> <step> <out>
const {chromium}=require('playwright');const [,,B,a,z,s,O]=process.argv;require('fs').mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,isMobile:true,hasTouch:true});const g=await c.newPage();await g.goto(B);await g.waitForTimeout(3000);
for(let y=0;y<+a;y+=300){await g.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await g.waitForTimeout(120)}await g.waitForTimeout(3500);
for(let y=+a;y<=+z;y+=+s){await g.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await g.waitForTimeout(1500);await g.screenshot({path:`${O}/${String(y).padStart(5,'0')}.png`})}await b.close()})()
