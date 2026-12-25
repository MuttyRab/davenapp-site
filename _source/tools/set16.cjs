// Perek Shirah with the English under the Hebrew: the fifth volume on the shelf
const R=(m,f=1)=>({isPremium:true,reader:{mode:m,fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});
const go=d=>async g=>{await g.evaluate(d=>{const e=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+300&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0];if(e)e.scrollTop+=d},d);await g.clock.runFor(900);await g.waitForTimeout(400)};
module.exports=[0,520,1400,2600,4200].map((d,i)=>({name:'q-shirah'+i,h:812,url:'/prayer/perek-shirah-perek-shirah-6a40f42870',at:'2026-12-23T19:20:00-05:00',premium:true,state:R('bilingual'),act:go(d)}));
