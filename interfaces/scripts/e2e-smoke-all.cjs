// Smoke run: every item in guide, lesson and test mode renders with no page error, and no answer button shows an angle sign on a non-angle answer.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto(process.env.URL || 'http://localhost:5179/'); await p.waitForTimeout(1000);
  const items = await p.$$eval('select option', (os) => os.map((o) => o.textContent));
  let bad = 0;
  for (const it of items) for (const mode of ['guide', 'lesson', 'test']) {
    await p.selectOption('select', { label: it }); await p.waitForTimeout(80);
    await p.click(`button:has-text("${mode}")`); await p.waitForTimeout(120);
    const labels = await p.$$eval('li button', (bs) => bs.map((x) => x.textContent));
    const odd = labels.filter((l) => /^∠(?![A-Z]{3}$)/.test(l));
    if (errs.length || odd.length) { bad++; console.log('BAD', it, mode, errs.splice(0), odd); }
  }
  console.log(`${items.length} items x 3 modes, ${bad} bad`);
  await b.close();
})();
