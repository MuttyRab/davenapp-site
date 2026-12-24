// clear.cjs [pages…] : no overlap, no clipped text, no sideways scroll, no small targets, at small screens and very large text
const {chromium}=require('playwright');
const SIZES=[[240,320],[320,427],[320,568],[344,882],[360,640],[390,844],[430,932],[480,640],[673,841],[717,512],[844,390],[568,320],[768,1024],[1024,768],[1280,640],[1440,900],[1920,1080]];
const FONTS=(process.env.FONTS||'16,20,24,32').split(',').map(Number);
(async()=>{let bad=0,n=0;const pages=process.argv.slice(2).length?process.argv.slice(2):['index.html','zmanim-guide.html'];
for(const F of FONTS){const b=await chromium.launch({args:['--blink-settings=defaultFontSize='+F]});
for(const [w,h] of SIZES){if(F>24&&w>1100)continue;const c=await b.newContext({viewport:{width:w,height:h},reducedMotion:process.env.MOTION?'no-preference':'reduce'});const g=await c.newPage();
for(const p of pages){n++;if(process.env.V)console.log(p,w,h,F);await g.goto('http://localhost:8777/'+p,{waitUntil:'load'});await g.evaluate(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,25))}scrollTo(0,0)});await g.waitForTimeout(process.env.MOTION?1100:250);
const r=await g.evaluate(()=>{const out=[];const W=document.documentElement.clientWidth;if(document.documentElement.scrollWidth>W)out.push('sideways '+(document.documentElement.scrollWidth-W));
const vis=e=>{for(let x=e;x&&x!==document.documentElement;x=x.parentElement){const s=getComputedStyle(x);if(s.display==='none'||s.clipPath==='inset(50%)'||s.visibility==='hidden'||+s.opacity===0)return false;if(x.classList.contains('vh')||x.matches('.both'))return false}return true};
const T=[];const walk=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;while(t=walk.nextNode()){if(!t.data.trim()||/SCRIPT|STYLE|NOSCRIPT/.test(t.parentElement.tagName)||!vis(t.parentElement))continue;const r=document.createRange();r.selectNodeContents(t);if(t.parentElement.closest('.skip,[class*=skip],details:not([open]) > :not(summary),.hp,[aria-hidden=true]'))continue;const fs=parseFloat(getComputedStyle(t.parentElement).fontSize);for(const z of r.getClientRects())if(z.width>1&&z.height>1){const m=(z.top+z.bottom)/2,q={left:z.left,right:z.right,top:m-fs*.42,bottom:m+fs*.42,width:z.width,height:fs*.84};T.push({q,t:t.data.trim().slice(0,28),e:t.parentElement})}}
const Y=scrollY;const nav=document.querySelector('.nav');
for(const a of T){if(a.q.left<-1||a.q.right>W+1)out.push('cut "'+a.t+'" '+Math.round(a.q.left)+'–'+Math.round(a.q.right))
 for(let x=a.e;x&&x!==document.body;x=x.parentElement){const s=getComputedStyle(x);if(s.overflow!=='visible'||s.overflowX!=='visible'){const k=x.getBoundingClientRect();if(a.q.top<k.top-3||a.q.bottom>k.bottom+3||a.q.left<k.left-2||a.q.right>k.right+2){out.push('clipped "'+a.t+'" by .'+x.className);break}}}}
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],b=T[j];if(a.e===b.e||a.e.contains(b.e)&&0)continue;const ox=Math.min(a.q.right,b.q.right)-Math.max(a.q.left,b.q.left),k=2,oy=Math.min(a.q.bottom,b.q.bottom)-Math.max(a.q.top,b.q.top);if(ox>2&&oy>k)out.push('text on text "'+a.t+'" / "'+b.t+'" '+Math.round(oy))}
const tall=matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)').matches||(!document.querySelector('.reels')&&matchMedia('(max-width: 53.75em)').matches);
const slim=matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)').matches;if(tall)for(const s of document.querySelectorAll('.act__see,.cover__shot,.scene__shot')){if(s.matches('.act__see')&&!slim)continue;const k=s.getBoundingClientRect();for(const a of T)if(!s.contains(a.e)&&!(a.e.closest('.act__foot')&&s.closest('.is-pinned'))&&a.q.bottom>k.top+4+(s.matches('.act__see')?0:k.height*.03)&&a.q.top<k.bottom-4&&a.q.right>k.left&&a.q.left<k.right)out.push('text on picture "'+a.t+'"')}
const ctl=[...document.querySelectorAll('a,button,input,textarea,summary')].filter(vis).map(e=>({e,q:e.getBoundingClientRect()})).filter(x=>x.q.width);
for(const {e,q} of ctl)if((q.height<43.5||q.width<43.5)&&e.type!=='file'&&!e.closest('.hp')&&getComputedStyle(e).display!=='inline'&&!e.closest('.vh'))out.push('small '+Math.round(q.width)+'×'+Math.round(q.height)+' "'+(e.textContent.trim()||e.className).slice(0,24)+'"');
for(const b of document.querySelectorAll('.badge,.hush:not([hidden])')){if(!vis(b))continue;const k=b.getBoundingClientRect();if(!k.width)continue;for(const a of T)if(!b.contains(a.e)&&Math.min(a.q.right,k.right)-Math.max(a.q.left,k.left)>2&&Math.min(a.q.bottom,k.bottom)-Math.max(a.q.top,k.top)>2)out.push('text on '+b.className+' "'+a.t+'"')}
return [...new Set(out)]});
if(r.length){bad++;console.log(p,w+'×'+h,'font',F,'\n   '+r.slice(0,6).join('\n   '))}}
await c.close()}await b.close()}
console.log(n,'views,',bad,'with faults')})()
