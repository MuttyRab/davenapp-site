// tries another beginning of the compass scene without changing a file: cst.cjs <w> <h> <starts> <parts of the passage>
const {chromium}=require('playwright');const {execSync}=require('child_process');const [w,h,st,qs]=process.argv.slice(2);const S='/tmp/claude-0/s/286183541315/scratchpad/v/tmp/';(async()=>{const b=await chromium.launch();const m=+w<700;let i=0;const Q=qs.split(',').map(Number);
for(const s of st.split(',')){const c=await b.newContext({viewport:{width:+w,height:+h},isMobile:m,hasTouch:m});await c.route(/film\.js/,async r=>{const f=await r.fetch();let t=await f.text();t=t.replace("pics: AT.compass, pace","pics: AT.compass, start: "+s+", pace");await r.fulfill({response:f,body:t})});await c.route(/scroll\.js/,async r=>{const f=await r.fetch();let t=await f.text();t=t.replace("(one.before.exact ? 0 : start)","(one.before.exact && one.before.kind !== 'lay' ? 0 : start)");await r.fulfill({response:f,body:t})});
const p=await c.newPage();await p.goto('http://localhost:8842/');await p.waitForTimeout(1800);const a=await p.evaluate(()=>{const j=DAVEN.roll.joins.find(j=>j.kind==='lay');return [j.two.top,j.long]});for(const q of Q){await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),a[0]+a[1]*q);await p.waitForTimeout(2300);await p.screenshot({path:S+'cs'+w+'_'+(i++)+'.png'})}await c.close()}
await b.close();execSync(`python3 -c "
from PIL import Image
L=[Image.open('${S}cs${w}_%d.png'%i) for i in range(${i})];k=${m?0.62:0.4};L=[i.resize((int(i.width*k),int(i.height*k))) for i in L];n=${Q.length};w,h=L[0].size;s=Image.new('RGB',(n*(w+4),-(-len(L)//n)*(h+4)))
for i,a in enumerate(L):s.paste(a,(i%n*(w+4),i//n*(h+4)))
s.save('${S}cs${w}.png')"`)})()
