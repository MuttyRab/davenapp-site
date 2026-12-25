const {chromium}=require('playwright');const o=__dirname+'/../../out22/f33/';(async()=>{const b=await chromium.launch();
const L=[['z4',844,390,{}],['z9',720,450,{}],['z8',667,375,{}]];
await Promise.all([0,1,2].map(async k=>{for(let i=k;i<L.length;i+=3){const [n,w,h,x]=L[i];const c=await b.newContext({viewport:{width:w,height:h},reducedMotion:x.rm?'reduce':'no-preference',javaScriptEnabled:!x.nojs});const g=await c.newPage();g.on('pageerror',e=>console.log(n,'ERR',e.message));await g.goto('http://localhost:8792/');await g.waitForTimeout(900);
if(x.nojs){const e=await g.$('.shelf-run__free');await e.scrollIntoViewIfNeeded();await g.waitForTimeout(500);await g.screenshot({path:o+n+'0.png'});await c.close();continue}
if(x.zoom)await g.addStyleTag({content:'html{font-size:200%!important}'});await g.waitForTimeout(500);
const [t,hh]=await g.evaluate(()=>{const r=document.querySelector('.shelf-run').getBoundingClientRect();return[r.top+scrollY,r.height]});console.log(n,'screens',(hh/h).toFixed(2),'sideways',await g.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
let j=0;for(const f of [.95]){await g.evaluate(v=>scrollTo({top:v,behavior:'instant'}),t+(hh-h)*f);await g.waitForTimeout(1300);await g.screenshot({path:o+n+(j++)+'.png'})}await c.close()}}));await b.close()})()
