const st={hasSeenOnboarding:false};const at='2026-12-24T09:10:00-05:00';
const tap=async(g,re)=>{await g.getByText(re).last().click({timeout:4000});await g.clock.runFor(900);await g.waitForTimeout(250);await g.clock.runFor(900)};
const go=k=>async g=>{const S=[()=>tap(g,/^Continue$/),()=>tap(g,/^Set up my siddur$/),()=>tap(g,/^Ashkenaz$/),()=>tap(g,/^Continue$/),()=>tap(g,/^New York/),()=>tap(g,/^Continue$/)];
 for(let i=0;i<[3,5,6][k-1];i++)await S[i]();console.log(k,(await g.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,700))};
module.exports=[1,2,3].map(k=>({name:'on-'+k,url:'/onboarding',h:778,at,state:st,act:go(k)}));
