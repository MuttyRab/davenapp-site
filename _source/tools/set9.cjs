const R=(m,f=1)=>({reader:{mode:m,fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});
const st={premium:true};
const go=(re)=>async g=>{await g.evaluate(re=>{const r=new RegExp(re);const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,hit;while(n=w.nextNode())if(r.test(n.data.replace(/[\u0591-\u05c7]/g,''))){hit=n.parentElement;break}
 let e=hit;while(e&&!(e.scrollHeight>e.clientHeight+50&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;(e||document.scrollingElement).scrollTop+=hit.getBoundingClientRect().top-88},re);await g.clock.runFor(800);await g.waitForTimeout(300)};
const roll=(re,off)=>async g=>{await g.evaluate(([re,off])=>{const r=new RegExp(re);const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,hit;while(n=w.nextNode())if(r.test(n.data.replace(/[\u0591-\u05c7]/g,''))){hit=n.parentElement;break}
 let e=hit;while(e&&!(e.scrollHeight>e.clientHeight+50&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;(e||document.scrollingElement).scrollTop+=hit.getBoundingClientRect().top-off},[re,off]);await g.clock.runFor(800);await g.waitForTimeout(300)};
const X={h:812,url:'/prayer/service-shacharit',at:'2027-01-17T06:58:00-05:00'};
module.exports=[{name:'n-modeh15',...X,state:{reader:{mode:'hebrew',fontScale:1.5,showNikud:true,keepAwake:false,lineFocus:false}},act:roll('^מודה אני לפניך',140)},
{name:'n-modeh1',...X,state:{reader:{mode:'hebrew',fontScale:1.5,showNikud:true,keepAwake:false,lineFocus:false}}}];
