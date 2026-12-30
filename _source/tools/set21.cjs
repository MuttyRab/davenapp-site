// Shalom Aleichem again, the same page with the Hebrew alone (and once more with English, to be sure both come from one build)
const R=(m,f=1)=>({reader:{mode:m,fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});
const st={premium:true};
const go=(re)=>async g=>{await g.evaluate(re=>{const r=new RegExp(re);const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,hit;while(n=w.nextNode())if(r.test(n.data.replace(/[\u0591-\u05c7]/g,''))){hit=n.parentElement;break}
 let e=hit;while(e&&!(e.scrollHeight>e.clientHeight+50&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;(e||document.scrollingElement).scrollTop+=hit.getBoundingClientRect().top-88},re);await g.clock.runFor(800);await g.waitForTimeout(300)};
module.exports=[
{name:'p-shalom-he',h:812,url:'/prayer/shabbat-home',at:'2026-12-18T15:40:00-05:00',...st,state:R('hebrew'),act:go('^שלום עליכם')},
{name:'p-shalom-bi',h:812,url:'/prayer/shabbat-home',at:'2026-12-18T15:40:00-05:00',...st,state:R('bilingual'),act:go('^שלום עליכם')},
];
