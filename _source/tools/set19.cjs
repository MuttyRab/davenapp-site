// evening: the app's own calendar and cholim in its dark theme, with a made-up yahrzeit and made-up names
const st={personalDates:[{id:'a',title:'Zeide Avraham',type:'yahrzeit',hMonth:10,hDay:20}],cholim:[['אברהם','שרה','male'],['רבקה','לאה','female'],['יעקב','רחל','male']].map(([name,mother,gender],i)=>({id:'c'+i,name,mother,gender,addedAt:'2026-12-01T00:00:00.000Z'}))};
const down=n=>async g=>{await g.evaluate(n=>{const s=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+60&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0];if(s)s.scrollTop=n},n);await g.clock.runFor(300);await g.waitForTimeout(400)};
const at='2026-12-29T18:20:00-05:00';
module.exports=[
{name:'e-yahr',url:'/calendar',at,premium:true,theme:'dark',state:st,act:down(330)},
{name:'e-yahr0',url:'/calendar',at,premium:true,theme:'dark',state:st},
{name:'e-chol',url:'/cholim',at,premium:true,theme:'dark',state:st,act:down(420)},
{name:'e-chol0',url:'/cholim',at,premium:true,theme:'dark',state:st},
];
