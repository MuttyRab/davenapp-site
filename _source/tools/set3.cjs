const F='2026-12-11T';const R=(m,f=1)=>({reader:{mode:m,fontScale:f,showNikud:true,keepAwake:false,lineFocus:false}});
module.exports=[
{name:'e-bi',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',premium:true,state:R('bilingual')},
{name:'e-tr',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',premium:true,state:R('transliteration')},
{name:'e-big',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',state:R('hebrew',1.5)},
{name:'e-bi-dark',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',premium:true,theme:'dark',state:R('bilingual')},
{name:'e-he-today',url:'/',at:F+'07:32:00-05:00',state:{appLanguage:'he'}},
{name:'e-he-zman',url:'/zmanim',at:F+'08:50:00-05:00',state:{appLanguage:'he'}},
{name:'e-zman-dark',url:'/zmanim',at:F+'16:02:00-05:00',theme:'dark',text:300},
{name:'e-today-late',url:'/',at:F+'16:02:00-05:00',theme:'dark',text:300},
];
