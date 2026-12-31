// The same place of the page, come to from above and from below: where do the two pictures differ? node tools/updown.cjs <port> <w> <h> <step> [from] [to]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [port, w, h, step, from = 0, to = 1e9] = process.argv.slice(2).map(Number); const dir = `v/tmp/ud-${port}-${w}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: w, height: h }, isMobile: w < 700, hasTouch: w < 700 })).newPage();
  await p.goto('http://127.0.0.1:' + port + '/'); await p.waitForTimeout(1500); const end = Math.min(to, await p.evaluate(() => document.documentElement.scrollHeight - innerHeight));
  const ys = []; for (let y = from; y < end; y += step) ys.push(y);
  const go = async (list, name, back) => { for (const y of list) { for (const part of [0.5, 0]) { await p.evaluate((v) => scrollTo({ top: v, behavior: 'instant' }), y + part * step * (back ? 1 : -1)); await p.waitForTimeout(part ? 120 : 1250); } await p.screenshot({ path: `${dir}/${name}-${String(y).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 60 }); } };
  await go(ys, 'd', false); await go([...ys].reverse(), 'u', true); await b.close(); console.log('walked', ys.length);
})();
