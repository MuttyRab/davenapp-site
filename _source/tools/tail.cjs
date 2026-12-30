// the last part of the page as it is met: tail.cjs <port> <w> <h> <n> → q<w>.png, n stops from the beginning of Premium to the end
const {chromium}=require('playwright');const {execSync}=require('child_process');const [port,w,h,n,A='0',B='1']=process.argv.slice(2);const S='/tmp/claude-0/s/286183541315/scratchpad/v/tmp/';(async()=>{const b=await chromium.launch();const m=+w<700;const p=await(await b.newContext({viewport:{width:+w,height:+h},isMobile:m,hasTouch:m})).newPage();await p.goto(`http://localhost:${port}/`);await p.waitForTimeout(1500);const [y0,y1]=await p.evaluate(()=>[document.querySelector('#premium').getBoundingClientRect().top+scrollY,document.documentElement.scrollHeight-innerHeight]);console.log(y0,y1);const a=y0+(y1-y0)*A,z=y0+(y1-y0)*B;
for(let i=0;i<+n;i++){const y=a+(z-a)*i/(n-1);await p.evaluate(y=>scrollTo({top:y-160,behavior:'instant'}),y);await p.waitForTimeout(350);await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);await p.waitForTimeout(1500);console.log(i,Math.round(y));await p.screenshot({path:S+'tl'+w+'_'+i+'.png'})}await b.close();
execSync(`python3 -c "
from PIL import Image
L=[Image.open('${S}tl${w}_%d.png'%i) for i in range(${n})];k=${m?0.55:0.4};L=[i.resize((int(i.width*k),int(i.height*k))) for i in L];n=${m?8:4};w,h=L[0].size;s=Image.new('RGB',(n*(w+4),-(-len(L)//n)*(h+4)))
for i,a in enumerate(L):s.paste(a,(i%n*(w+4),i//n*(h+4)))
s.save('${S}q${w}.png')"`)})()
