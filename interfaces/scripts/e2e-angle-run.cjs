// Guide-mode run (seed 0) of the straight-line gate: card, four points, two angles named by three taps each.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  p.on('pageerror', e => console.log('ERR', String(e)));
  await p.goto(process.env.URL || 'http://localhost:5179/'); await p.waitForTimeout(1000);
  await p.selectOption('select', { label: 'straight-gate' }); await p.waitForTimeout(200);
  await p.click('button:has-text("guide")'); // seed 0: lesson and test draw relabelled seeds await p.waitForTimeout(300);
  const center = async (sel) => { const el = await p.$(sel); const bb = await el.boundingBox(); return [bb.x + bb.width / 2, bb.y + bb.height / 2]; };
  const tapSel = async (sel) => { const [x, y] = await center(sel); await p.mouse.click(x, y); await p.waitForTimeout(120); };
  const status = async () => (await p.textContent('.muted')) + ' | ' + ((await p.$('.msg')) ? await p.textContent('.msg') : '');
  await p.click('button.card:has-text("straight line")');
  for (const id of ['A', 'B', 'C', 'D', 'A', 'B', 'D', 'D', 'B', 'C']) await tapSel(`#pt-${id} circle`);
  console.log('builder', await p.textContent('.slots'));
  await p.click('button:has-text("State it")'); await p.waitForTimeout(200);
  await p.click('button:has-text("Submit")'); await p.waitForTimeout(200);
  console.log('final', await status(), '|', await p.textContent('.ledger'));
  await p.screenshot({ path: (process.env.OUT || '.') + '/angle.png' });
  await b.close();
})();
