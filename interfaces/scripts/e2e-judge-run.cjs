// Guide-mode run (seed 0) of the judge-not gate: two rejections by button, one statement by card. No feedback until submit.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  p.on('pageerror', e => console.log('ERR', String(e)));
  await p.goto(process.env.URL || 'http://localhost:5179/'); await p.waitForTimeout(1000);
  await p.selectOption('select', { label: 'judge-not-radii-gate' }); await p.waitForTimeout(200);
  await p.click('button:has-text("guide")'); // seed 0: lesson and test draw relabelled seeds await p.waitForTimeout(300);
  const center = async (sel) => { const el = await p.$(sel); const bb = await el.boundingBox(); return [bb.x + bb.width / 2, bb.y + bb.height / 2]; };
  const tapSel = async (sel) => { const [x, y] = await center(sel); await p.mouse.click(x, y); await p.waitForTimeout(150); };
  const status = async () => (await p.textContent('.muted')) + ' | ' + ((await p.$('.msg')) ? await p.textContent('.msg') : '');
  await p.click(`li:has-text("AB = AN") button`); console.log("reject AN", await status());
  await p.click('li:has-text("AE = BE") button'); console.log('reject BE', await status());
  await p.click(`li:has-text("AB = HK") button`); console.log("reject HK", await status());
  await p.click('button.card:has-text("radii")');
  const c = await p.$('#obj-o1-hit'); const cb = await c.boundingBox(); await p.mouse.click(cb.x + 1.5, cb.y + cb.height / 2); await p.waitForTimeout(100);
  for (const id of ['B', 'E', 'A', 'B', 'A', 'E']) await tapSel(`#pt-${id} circle`);
  await p.click('button:has-text("State it")'); await p.waitForTimeout(200);
  await p.click('button:has-text("Submit")'); await p.waitForTimeout(200);
  console.log('final', await status());
  await p.screenshot({ path: (process.env.OUT || '.') + '/judge.png' });
  await b.close();
})();
