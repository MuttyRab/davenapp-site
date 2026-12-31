// usage: node shots.cjs <root dir> <outdir> <pages,comma> [widthsxheights,comma] [full|fold]
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const [,,root,out,pagesArg,sizes='1440x900,390x844',mode='full',opt='']=process.argv;
const T={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'text/javascript','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2','.avif':'image/avif','.mp4':'video/mp4','.xml':'text/xml','.txt':'text/plain'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';let f=path.join(root,p);if(!fs.existsSync(f)){f=path.join(root,'404.html');r.statusCode=404}r.setHeader('content-type',T[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(r)});
srv.listen(0,async()=>{const base='http://127.0.0.1:'+srv.address().port;fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const jobs=[];
for(const s of sizes.split(','))for(const p of pagesArg.split(','))jobs.push([s,p]);
const work=async()=>{while(jobs.length){const [s,p]=jobs.shift();const[w,h]=s.split('x').map(Number);
const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1,isMobile:w<700,hasTouch:w<700,reducedMotion:opt.includes('motion')?'no-preference':'reduce'});const g=await c.newPage();
g.on('console',m=>m.type()==='error'&&console.log(p,s,'console',m.text()));g.on('pageerror',e=>console.log(p,s,'ERR',e.message));
await g.goto(base+'/'+p,{waitUntil:'load'});await g.evaluate(()=>document.fonts.ready);
await g.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0)});await g.waitForTimeout(250);
const o=await g.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);if(o>0)console.log(p,s,'OVERFLOW',o);
await g.screenshot({path:path.join(out,(p.replace('.html','')||'index')+'-'+w+'.png'),fullPage:mode==='full'});await c.close()}};
await Promise.all([work(),work(),work(),work()]);await b.close();srv.close()});
