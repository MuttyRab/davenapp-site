// the calendar with the day of the yahrzeit chosen: the app names it itself. The name is made up
const old=require('./set19.cjs').find(s=>s.name==='e-yahr0');
module.exports=[{...old,name:'e-yahr20',text:900,act:async g=>{const t=g.getByText('30',{exact:true}).last();await t.click({force:true});await g.clock.runFor(800);await g.waitForTimeout(400)}}];
