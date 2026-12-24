const st={hasSeenOnboarding:false};const at='2026-12-24T09:10:00-05:00';
const tap=async(g,re)=>{const e=g.getByText(re).first();await e.click({timeout:4000});await g.clock.runFor(900);await g.waitForTimeout(250);await g.clock.runFor(900)};
const go=k=>async g=>{const log=[];const T=async()=>log.push((await g.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,260));await T();
 const steps=[async()=>tap(g,/^(Continue|Next|Get started|Begin)$/),async()=>{await tap(g,/^Ashkenaz$/);if(k>1)await tap(g,/^(Continue|Next)$/)},async()=>{await tap(g,/^New York/);if(k>2)await tap(g,/^(Continue|Next)$/)},async()=>tap(g,/^With a minyan$/)];
 for(let i=0;i<=k;i++){await steps[i]();await T()}console.log(k,log.join('\n   '))};
module.exports=[1,2,3].map(k=>({name:'on-'+k,url:'/onboarding',at,state:st,act:go(k)}));
