// the pages of the siddur that lies open on the table: passages of the app without the Name in them, so that no leaf ever goes over it
const path=require('path');const S=path.resolve(__dirname,'..');
const R=f=>({reader:{mode:'hebrew',fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});
const strip=`const strip=t=>t.replace(/[\\u0591-\\u05C7]/g,'').replace(/\\u05BE/g,' ').replace(/\\s+/g,' ').trim();`;
const go=(from,n)=>async g=>{
  for(let i=0;i<90;i++){ const y=await g.evaluate(`(()=>{${strip}const w=${JSON.stringify(from)};const e=[...document.querySelectorAll('div,span')].filter(e=>e.children.length===0&&strip(e.textContent).startsWith(w));if(!e.length)return null;const r=e[e.length-1].getBoundingClientRect();return r.top})()`);
    if(y===null){await g.evaluate(()=>{const s=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+200&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0];if(s)s.scrollTop+=1400});await g.clock.runFor(300);await g.waitForTimeout(120);continue}
    await g.evaluate(y=>{const s=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+200&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0];s.scrollTop+=y-230},y);await g.clock.runFor(400);await g.waitForTimeout(400);break}
  const t=await g.evaluate(`(()=>{${strip}return [...document.querySelectorAll('div,span')].filter(e=>e.children.length===0&&e.textContent.trim()&&e.getBoundingClientRect().top>150&&e.getBoundingClientRect().top<innerHeight).map(e=>[Math.round(e.getBoundingClientRect().top),Math.round(e.getBoundingClientRect().height),strip(e.textContent).slice(0,60),/יהוה|יי|אלהי|אלהים|אדני|שדי/.test(strip(e.textContent))])})()`);
  console.log(n);t.forEach(l=>console.log('  ',l.join(' | ')));};
const day='2026-12-23T08:10:00-05:00';const f=Number(process.env.F||1.25);
module.exports=[
{h:2400,name:'t-shach',url:'/prayer/service-shacharit',at:day,state:R(f),act:go('איזהו מקומן של זבחים','shach')},
{h:2400,name:'t-maa',url:'/prayer/service-maariv',at:'2026-12-23T18:10:00-05:00',state:R(f),act:go('יתגדל','maa')},
{h:2400,name:'t-teh',url:'/prayer/tehillim-119',at:day,state:R(f),act:go('גמל על','teh')},
{h:2400,name:'t-hag',url:'/prayer/'+(process.env.HAG||'haggadah-pesach')+'',at:day,state:R(f),act:go('הא לחמא עניא די','hag')},
{h:2400,name:'t-est',url:'/prayer/megillat-esther',at:'2027-03-22T19:10:00-04:00',state:R(f),act:go('איש יהודי','est')},
];
