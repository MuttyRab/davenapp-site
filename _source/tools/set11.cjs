const src=require('fs').readFileSync(__dirname+'/set7.cjs','utf8').replace(/module\.exports\s*=/,'const L=');
const L=new Function('require','module',src+';return L')(require,{});const pick=n=>L.find(x=>x.name===n);const out=[];
for(const f of [1.2,1.5])for(const k of ['a','s'])out.push({...pick('n-k'+k),name:'b-k'+k+f*10,premium:true,state:{...pick('n-k'+k).state,isPremium:true,reader:{mode:'bilingual',fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}}});
const M={h:812,url:'/prayer/service-shacharit',at:'2027-01-17T06:58:00-05:00',premium:true};
for(const f of [1.2,1.5])out.push({...M,name:'b-m'+f*10,state:{isPremium:true,reader:{mode:'bilingual',fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}}});
module.exports=out;
