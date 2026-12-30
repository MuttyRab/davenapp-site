// the same passages as in the siddur on the table (set20.cjs), as the app shows them at the height of an iPhone: Shema, Tehillim 119, the Haggadah. The first line stands where no line above it is cut by the header, and none of these screens shows the Name
const old=require('./set20.cjs');const by=n=>old.find(s=>s.name===n);
const at=(from,top)=>async g=>{const strip="const strip=t=>t.replace(/[\\u0591-\\u05C7]/g,'').replace(/\\u05BE/g,' ').replace(/\\s+/g,' ').trim();";
 for(let i=0;i<90;i++){const y=await g.evaluate(`(()=>{${strip}const e=[...document.querySelectorAll('div,span')].filter(e=>e.children.length===0&&strip(e.textContent).startsWith(${JSON.stringify(from)}));return e.length?e[e.length-1].getBoundingClientRect().top:null})()`);
  const roll=d=>g.evaluate(d=>{const s=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+200&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0];if(s)s.scrollTop+=d},d);
  if(y===null){await roll(700);await g.clock.runFor(300);await g.waitForTimeout(120);continue}
  if(Math.abs(y-top)<2)break;await roll(y-top);await g.clock.runFor(400);await g.waitForTimeout(300)}
 console.log(from,await g.evaluate(`(()=>{${strip}return [...document.querySelectorAll('div,span')].filter(e=>e.children.length===0&&e.textContent.trim()&&e.getBoundingClientRect().bottom>90&&e.getBoundingClientRect().top<innerHeight).filter(e=>/יהוה|אלהי|אלהים|אדני|שדי/.test(strip(e.textContent))).map(e=>Math.round(e.getBoundingClientRect().top)+' '+strip(e.textContent).slice(0,30)).join(' | ')||'no Name on this screen'})()`))};
module.exports=[
 {...by('t-shach'),name:'q-shema',h:874,act:at('והיו הדברים',150)},
 {...by('t-teh'),name:'q-teh',h:874,act:at('גמל על',150)},
 {...by('t-hag'),name:'q-hag',h:874,act:at('הא לחמא עניא',150)}];
