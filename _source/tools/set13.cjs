// pages of the Premium library for the phone on the shelf (v115)
const st={premium:true,h:812};const R=f=>({isPremium:true,reader:{mode:'bilingual',fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});const H=f=>({isPremium:true,reader:{mode:'hebrew',fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});
const tap=(re)=>async g=>{await g.evaluate(re=>{const r=new RegExp(re);const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())if(r.test(n.data)){let e=n.parentElement;while(e&&e.getAttribute('role')!=='button'&&!e.onclick&&e.tabIndex<0)e=e.parentElement;(e||n.parentElement).click();return}},re);await g.clock.runFor(3000);await g.waitForTimeout(3500);await g.clock.runFor(3000);await g.waitForTimeout(800)};
module.exports=[
{name:'l-kol',url:'/prayer/machzor-yk-kol-nidrei-39bb01bc72',at:'2027-10-10T18:12:00-04:00',...st,state:R(1.2)},
{name:'l-kolh',url:'/prayer/machzor-yk-kol-nidrei-39bb01bc72',at:'2027-10-10T18:12:00-04:00',...st,state:H(1.2)},
{name:'l-sel',url:'/prayer/selichot-first-day-a5dd6805fa',at:'2027-09-26T00:50:00-04:00',...st,state:H(1.2)},
{name:'l-sel4',url:'/prayer/selichot-fourth-day-of-the-ten-days-of-penitence-d50525e30d',at:'2027-10-06T05:40:00-04:00',...st,state:H(1.2)},
{name:'l-kin',url:'/prayer/kinnot-kinot-for-tisha-b-av-day-94d6f83f09',at:'2027-08-12T09:10:00-04:00',...st,state:H(1.2)},
{name:'l-kinn',url:'/prayer/kinnot-kinot-for-tisha-b-av-night-0fff61c715',at:'2027-08-11T21:20:00-04:00',...st,state:H(1.2)},
{name:'l-daf',url:'/daf',at:'2026-12-23T21:10:00-05:00',...st,state:R(1),act:async g=>{await g.waitForTimeout(4000);await g.clock.runFor(4000);await g.waitForTimeout(1500)}},
{name:'l-dafpage',url:'/daf',at:'2026-12-23T21:10:00-05:00',...st,state:R(1),act:async g=>{await g.waitForTimeout(4000);await g.clock.runFor(3000);await tap('^Daf page')(g)}},
{name:'l-daftext',url:'/daf',at:'2026-12-23T21:10:00-05:00',...st,state:R(1),act:async g=>{await g.waitForTimeout(4000);await g.clock.runFor(3000);await tap('^Text view')(g)}},
];
