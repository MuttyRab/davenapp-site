// node tools/pg.cjs outdir width height page[,page] : full-page capture after scrolling through
const {chromium}=require('playwright');const [,,o,w,h,p]=process.argv;const fs=require('fs');fs.mkdirSync(o,{recursive:true});
(async()=>{const b=await chromium.launch();for(const n of p.split(',')){const g=await b.newPage({viewport:{width:+w,height:+h},reducedMotion:'reduce'});await g.goto('http://localhost:8777/'+n+'.html',{waitUntil:'load'});
const H=await g.evaluate(()=>document.documentElement.scrollHeight);for(let y=0;y<H;y+=h*.7){await g.evaluate(y=>scrollTo(0,y),y);await g.waitForTimeout(90)}await g.evaluate(()=>scrollTo(0,0));await g.waitForTimeout(500);await g.screenshot({path:`${o}/${n}-${w}.png`,fullPage:true});console.log(n,H);await g.close()}await b.close()})()
