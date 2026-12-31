const {chromium}=require('playwright');const o=__dirname+'/../../out22/f33/';(async()=>{const b=await chromium.launch();
const go=async(n,w,h,opt,fn)=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,...opt});const g=await c.newPage();await g.goto('http://localhost:8792/'+(opt.path||''),{waitUntil:'load'});if(opt.fs)await g.evaluate(f=>document.documentElement.style.fontSize=f,opt.fs);await g.waitForTimeout(1500);if(fn)await fn(g);await g.screenshot({path:o+n+'.png'});await c.close()};
const at=sel=>async g=>{await g.evaluate(s=>{const r=document.querySelector(s).getBoundingClientRect();scrollTo({top:r.top+scrollY-120,behavior:'instant'})},sel);await g.waitForTimeout(1500)};
await go('s1',1440,900,{fs:'200%'});await go('s2',320,480,{});await go('s3',320,568,{},at('.shelf-run__cost'));await go('s4',320,480,{fs:'200%'});await go('s5',1440,900,{reducedMotion:'reduce'},at('#zmanim'));await go('s6',390,844,{});await go('s7',360,640,{});
await b.close()})()
