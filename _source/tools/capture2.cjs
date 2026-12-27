// Renders the Daven 1.0.11 release source (web target) at iPhone size with a frozen clock.
// Every non-local request is blocked, so no analytics, sync or lookups leave this machine.
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const S=path.resolve(__dirname,'..');const root=path.join(S,'webapp');const out=path.join(S,'cap');fs.mkdirSync(out,{recursive:true});
const T={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.png':'image/png','.ttf':'font/ttf','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2','.ico':'image/x-icon'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);let f=path.join(root,p);const c=[f,f+'.html',path.join(f,'index.html')];
 if(p.startsWith('/prayer/'))c.push(path.join(root,'prayer/[id].html'));c.push(path.join(root,'+not-found.html'));
 f=c.find(x=>fs.existsSync(x)&&fs.statSync(x).isFile());r.setHeader('content-type',T[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(r)});
const shots=require(path.resolve(process.argv[2]));const only=process.argv[3];
srv.listen(0,async()=>{const base='http://127.0.0.1:'+srv.address().port;const b=await chromium.launch();const jobs=shots.filter(s=>!only||s.name.match(new RegExp(only)));
const work=async()=>{while(jobs.length){const s=jobs.shift();try{
 const c=await b.newContext({viewport:{width:s.w||402,height:s.h||874},deviceScaleFactor:s.dpr||3,isMobile:true,hasTouch:true,timezoneId:'America/New_York',locale:'en-US',colorScheme:s.theme||'light',reducedMotion:'reduce'});
 await c.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')||(process.env.SEFARIA&&/^https:\/\/(www|textimages)\.sefaria\.org\//.test(r.request().url()))?r.continue():r.abort());
 const g=await c.newPage();const logs=[];g.on('pageerror',e=>logs.push(e.message.slice(0,200)));
 await g.clock.install({time:new Date(s.at)});
 const state={hasSeenOnboarding:true,appLanguage:'en',themeMode:s.theme||'light',nusach:s.nusach||'Ashkenaz',cityId:s.city||'new-york',israelMode:false,shabbatGuard:true,isPremium:!!s.premium,analyticsEnabled:false,cloudSyncEnabled:false,dafBetaNoticeDismissed:true,...(s.state||{})};
 await g.addInitScript(v=>{try{if(!localStorage.getItem('daven-preferences-v1'))localStorage.setItem('daven-preferences-v1',v)}catch{}},JSON.stringify({state,version:11}));
 await g.goto(base+s.url,{waitUntil:'load'});await g.clock.runFor(1500);await g.waitForTimeout(700);await g.clock.runFor(1500);await g.waitForTimeout(400);
 if(s.act)await s.act(g);
 // The web build draws its own tab bar; the iPhone app uses Apple's. Hide it so it can't misrepresent iOS.
 await g.addStyleTag({content:'[role="tablist"],[data-daven-hide]{visibility:hidden!important} ::-webkit-scrollbar{display:none}'});
 if(!s.keepbar)await g.evaluate(()=>{for(const e of document.querySelectorAll('div,nav')){const st=getComputedStyle(e);if(st.position==='fixed'&&st.bottom==='14px'){e.setAttribute('data-daven-hide','')}}});
 await g.waitForTimeout(150);
 await g.screenshot({path:path.join(out,s.name+'.png')});if(s.text)console.log('---',s.name,'\n'+(await g.evaluate(()=>document.body.innerText)).slice(0,s.text));
 console.log(s.name,'ok',logs.join(' | '));await c.close()}catch(e){console.log(s.name,'FAIL',e.message.slice(0,300))}}};
await work();await b.close();srv.close()});
