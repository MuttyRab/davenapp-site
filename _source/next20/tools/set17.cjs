// the pages inside the siddur that opens: what is free
const R=(m,f=1)=>({reader:{mode:m,fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});const day='2026-12-23T08:10:00-05:00';
module.exports=[
{h:1900,name:'s-shach',url:'/prayer/service-shacharit',at:day,state:R('hebrew',1.25)},
{h:1900,name:'s-min',url:'/prayer/service-mincha',at:'2026-12-23T15:10:00-05:00',state:R('hebrew',1.25)},
{name:'s-maa1',url:'/prayer/service-maariv',at:'2026-12-23T18:10:00-05:00',state:R('hebrew',1.25)},
{h:1900,name:'s-maa',url:'/prayer/service-maariv',at:'2026-12-23T18:10:00-05:00',state:R('hebrew',1.25)},
{h:1900,name:'s-teh',url:'/prayer/tehillim-1',at:day,state:R('hebrew',1.25)},
{h:1900,name:'s-est',url:process.env.EST||'/prayer/megillat-esther',at:'2027-03-22T19:10:00-04:00',state:R('hebrew',1.25)},
];
