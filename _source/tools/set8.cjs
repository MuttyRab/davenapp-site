const src=require('fs').readFileSync(__dirname+'/set7.cjs','utf8').replace(/module\.exports=[\s\S]*/,'');eval(src.replace(/const /g,'var '));
const o=[];for(const f of [1.75,2])for(const [k,n,sec] of [['a','Ashkenaz',/^The Amidah$/],['s','Sefard',/^Amidah$/]])o.push({name:`n8-${k}-${f}`,h:812,url:'/prayer/service-shacharit',at:P.day,nusach:n,state:{...M,...R('hebrew',f)},act:go(sec,'^קדוש קדוש קדוש',830)});
module.exports=o;
