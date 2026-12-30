// As near to Safari on an iPhone as this machine comes: Playwright's WebKit 26.6 (reads AVIF, WebGL), the windows Safari really gives a page, and svh / lvh / vh that stand still while the bar comes and goes (only innerHeight and the
// height of the layout viewport change, with a resize). It is NOT Safari on an iPhone: no iOS scroll physics, no iOS limits on memory, no Apple graphics chip.
process.env.PLAYWRIGHT_BROWSERS_PATH=process.env.ENGINE==='chromium'?'/opt/pw-browsers':'/tmp/claude-0/s/286183541315/scratchpad/pwk';
const pw=require('playwright');const eng=process.env.ENGINE||'webkit';
const PHONES={se:[375,553,631],i14:[390,664,750],i17:[402,714,800],max:[430,739,838]};
// This WebKit has no compositor: it paints every perspective as if it were flat (a plain perspective() rotateY() box comes out as a parallelogram). A page of the app laid on the film's phone would stand askew here and nowhere else. So the films'
// own screens are shown instead; what is laid over them is looked at with ENGINE=chromium, which runs the same iPhone page.
const FLAT='.pane,.pane *{visibility:hidden!important}';exports.PHONES=PHONES;exports.open=async(port,[w,s,l],{init,calm,query='',browser}={})=>{const b=browser||await pw[eng].launch({headless:!process.env.HEADED});const c=await b.newContext({viewport:{width:w,height:s},deviceScaleFactor:3,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1',reducedMotion:calm?'reduce':'no-preference'});const p=await c.newPage();if(init)await p.addInitScript(init);
const fix=(t)=>t.replace(/(-?\d*\.?\d+)(svh|lvh|vh)\b/g,(m,n,u)=>((+n)*(u==='svh'?s:l)/100).toFixed(3)+'px');
await c.route(/\.(css|js)(\?|$)|\/$|\.html/,async r=>{const a=await r.fetch();const t=await a.text();await r.fulfill({response:a,body:fix(t)+(eng==='webkit'&&!process.env.GLASS&&/film\.css/.test(r.request().url())?FLAT:'')})});
await p.goto(`${/^http/.test(port)?port:'http://localhost:'+port}/${query}`);await p.waitForTimeout(1800);
return {b,c,p,bar:(on)=>p.setViewportSize({width:w,height:on?s:l})}};
