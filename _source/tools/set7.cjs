const R=(m,f=1)=>({reader:{mode:m,fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});
// open the app's own list of sections, choose one, then scroll until the words asked for stand at a height
const go=(sec,re,off=120,list=false,nth=0)=>async g=>{
 const tick=async(n=600)=>{await g.clock.runFor(n);await g.waitForTimeout(220)};
 await g.getByText('Sections',{exact:true}).first().click();await tick(900);
 if(list){for(let i=0;i<4;i++)await tick();console.log(await g.evaluate(()=>{const t=document.body.innerText;const i=t.lastIndexOf('tap to jump');return t.slice(i,i+2600).replace(/\n+/g,' | ')}));}
 const all=g.getByText(sec);for(let i=0;i<12&&await all.count()<=nth;i++)await tick(500);const hit=all.nth(nth);await hit.scrollIntoViewIfNeeded().catch(()=>{});await hit.click({timeout:5000}).catch(()=>console.log('no section',String(sec)));await tick(1500);await tick(900);
 for(let i=0;i<(re.includes("NONE")?0:300);i++){const r=await g.evaluate(([re,off,mv])=>{const r=new RegExp(re);const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,hit;while(n=w.nextNode()){const t=n.parentElement.innerText||'';if(r.test(t.replace(/[\u0591-\u05c7]/g,''))&&n.parentElement.offsetHeight){hit=n.parentElement;break}}
  const sc=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+300&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0];if(!sc)return 'noscroll';
  if(hit){const d=hit.getBoundingClientRect().top-off;if(Math.abs(d)<2)return 'at '+hit.innerText.slice(0,70);sc.scrollTop+=d;return 'near'}const was=sc.scrollTop;sc.scrollTop+=mv;return 'on '+Math.round(was)+'/'+sc.scrollHeight+' '+(document.body.innerText.length)},[re,off,i<4?0:(re.includes("שבת")?-2300:-420)]);await tick(420);await g.waitForTimeout(160);if(r.startsWith('at')||r==='noscroll'){console.log('   ',r);break}if(i%30===29)console.log('  ',i,r);if(i===299)console.log('not found',re)}
 await tick(600)};
const P={purim:'2027-03-23T08:40:00-04:00',chan:'2026-12-11T08:10:00-05:00',av:'2026-07-23T08:10:00-04:00',av7:'2027-08-12T08:10:00-04:00',day:'2026-12-23T08:10:00-05:00'};
const M={davensWith:'minyan'};
const K='נקדש את|נקדישך|כתר יתנו|נעריצך';
module.exports=[
{name:'n-ka',h:812,url:'/prayer/service-shacharit',at:P.day,nusach:'Ashkenaz',state:{...M,...R('hebrew',1.5)},act:go(/^The Amidah$/,'^קדוש קדוש קדוש',550)},
{name:'n-ks',h:812,url:'/prayer/service-shacharit',at:P.day,nusach:'Sefard',state:{...M,...R('hebrew',1.5)},act:go(/^Amidah$/,'^קדוש קדוש קדוש',550)},
{name:'n-chan',h:812,url:'/prayer/service-shacharit',at:P.chan,state:R('hebrew',1.5),act:go(/^The Amidah$/,'על הנסים',140)},
{name:'n-purim',h:812,url:'/prayer/service-shacharit',at:P.purim,state:R('hebrew',1.5),act:go(/^The Amidah$/,'על הנסים',140)},
{name:'n-av0',h:812,url:'/prayer/service-shacharit',at:P.av7,state:R('hebrew',1.5),act:go(/^Kinot for/,'שבת סורו',150)},
];
