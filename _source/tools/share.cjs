const {chromium,devices}=require('playwright');const O='round5-screenshots/daven-round5-';const U='file:///home/user/davenapp-site/index.html';
(async()=>{const b=await chromium.launch();
const open=async o=>{const c=await b.newContext({timezoneId:'America/New_York',locale:'en-US',...o});const g=await c.newPage();const errs=[];g.on('pageerror',e=>errs.push(e.message));await g.goto(U);await g.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))});await g.waitForTimeout(600);console.log('errors',errs.length,'broken images',await g.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth&&i.offsetParent).length),'css',await g.evaluate(()=>document.querySelector('link[rel=stylesheet]').href.split('/').pop()));return g};
const d=await open({viewport:{width:1440,height:900},deviceScaleFactor:2});
await d.screenshot({path:O+'desktop-1-hero.png'});await d.screenshot({path:O+'desktop-2-full-page.png',fullPage:true});
for(const [s,n] of [['.fridays','desktop-3-two-fridays'],['#zmanim','desktop-4-zmanim']]){await d.locator(s).first().screenshot({path:O+n+'.png'})}
const m=await open({...devices['iPhone 13'],viewport:{width:390,height:844}});
await m.screenshot({path:O+'mobile-1-hero.png'});await m.screenshot({path:O+'mobile-2-full-page.png',fullPage:true});
await b.close()})()
