// the pages that are used: v115
const L=require('./set13.cjs');const g=n=>L.find(x=>x.name===n);
const to=(re,d)=>async p=>{await p.evaluate(([re,d])=>{const r=new RegExp(re);const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,h;while(n=w.nextNode())if(r.test(n.data.replace(/[\u0591-\u05c7]/g,''))){h=n.parentElement;break}if(!h)return;let e=h;while(e&&!(e.scrollHeight>e.clientHeight+300&&/auto|scroll/.test(getComputedStyle(e).overflowY)))e=e.parentElement;e.scrollTop+=h.getBoundingClientRect().top-d},[re,d]);await p.clock.runFor(900);await p.waitForTimeout(400)};
module.exports=[
{...g('l-kolh'),name:'m-kol',at:'2027-10-10T15:20:00-04:00',keepbar:false},
{...g('l-kolh'),name:'m-kol2',at:'2027-10-10T15:20:00-04:00',act:to('^כל נדרי',110)},
{...g('l-sel4'),name:'m-sel',act:to('^אשת נעורים',120)},
{...g('l-kin'),name:'m-kin',act:to('^אש תוקד',120)},
{...g('l-dafpage'),name:'m-daf',at:'2026-12-30T21:10:00-05:00'},
{...g('l-dafpage'),name:'m-daf2',at:'2026-12-31T21:10:00-05:00'},
];
