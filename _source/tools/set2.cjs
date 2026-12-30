const F='2026-12-11T',O='2026-12-18T';
const sec=async g=>{await g.getByLabel('Open the section list').first().click({force:true});await g.clock.runFor(800);await g.waitForTimeout(500)};
const eng={reader:{mode:'interlinear',fontScale:1,showNikud:true,keepAwake:false,lineFocus:false}};
module.exports=[
{name:'r-modeh',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',text:900},
{name:'r-modeh-dark',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',theme:'dark'},
{name:'r-sec-rc',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',act:sec,h:3800,dpr:1,text:5000},
{name:'r-sec-ord',url:'/prayer/service-shacharit',at:O+'07:32:00-05:00',act:sec,h:3800,dpr:1,text:5000},
{name:'r-sec-phone',url:'/prayer/service-shacharit',at:F+'07:32:00-05:00',act:sec},
{name:'t-today-ord',url:'/',at:'2026-12-15T07:32:00-05:00'},
{name:'t-compass',url:'/compass',at:F+'10:00:00-05:00',premium:true},
{name:'t-tehillim',url:'/tehillim',at:F+'10:00:00-05:00',premium:true},
{name:'t-tzman',url:'/zmanim-settings',at:F+'10:00:00-05:00',premium:true,text:1500},
{name:'t-onb',url:'/onboarding',at:F+'10:00:00-05:00',state:{hasSeenOnboarding:false},text:500},
];
