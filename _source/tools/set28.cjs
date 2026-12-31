// the list of sections the app itself gives for the davening of a day: what the day adds, by name and without any page
const R={reader:{mode:'hebrew',fontScale:1,showNikud:true,keepAwake:false,lineFocus:false}};
const sec=async g=>{await g.evaluate(()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())if(/^Sections$/.test(n.data.trim())){let e=n.parentElement;while(e&&e.getAttribute('role')!=='button'&&e.tabIndex<0)e=e.parentElement;(e||n.parentElement).click();return}});await g.clock.runFor(2500);await g.waitForTimeout(900);await g.clock.runFor(1500);await g.waitForTimeout(500);
 console.log(await g.evaluate(()=>[...document.querySelectorAll('div,span')].filter(e=>e.children.length===0&&e.textContent.trim()&&e.getBoundingClientRect().height).map(e=>Math.round(e.getBoundingClientRect().top)+':'+e.textContent.trim().slice(0,40)).slice(-90).join(' | ')))};
module.exports=[
{name:'sec-chan',url:'/prayer/service-shacharit',at:'2026-12-10T07:40:00-05:00',state:R,act:sec},
{name:'sec-av',url:'/prayer/service-shacharit',at:'2027-08-12T08:20:00-04:00',state:R,act:sec},
{name:'sec-avm',url:'/prayer/service-mincha',at:'2027-08-12T14:20:00-04:00',state:R,act:sec},
];
