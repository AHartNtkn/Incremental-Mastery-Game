const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  p.on('pageerror', e => console.log('ERR', String(e)));
  await p.goto(process.env.URL || 'http://localhost:5179/'); await p.waitForTimeout(1000);
  await p.selectOption('select', { label: 'equilateral-gate' }); await p.waitForTimeout(200);
  await p.click('button:has-text("guide")'); await p.waitForTimeout(300);
  const center = async (sel) => { const el = await p.$(sel); const bb = await el.boundingBox(); return [bb.x + bb.width / 2, bb.y + bb.height / 2]; };
  const drag = async (from, to) => {
    const [x1, y1] = await center(`#pen-${from}`); const [x2, y2] = await center(`#pt-${to} circle`);
    await p.mouse.move(x1, y1); await p.mouse.down();
    for (let i = 1; i <= 12; i++) { await p.mouse.move(x1 + (x2 - x1) * i / 12, y1 + (y2 - y1) * i / 12); await p.waitForTimeout(20); }
    await p.waitForTimeout(100); await p.mouse.up(); await p.waitForTimeout(250);
  };
  const tapSel = async (sel) => { const [x, y] = await center(sel); await p.mouse.click(x, y); await p.waitForTimeout(150); };
  const status = async () => (await p.textContent('.muted')) + ' | ' + ((await p.$('.msg')) ? await p.textContent('.msg') : '');
  await p.screenshot({ path: (process.env.OUT || '.') + '/g0.png' });
  await drag('A', 'B'); console.log('c1', await status());
  await p.waitForTimeout(4200); await p.screenshot({ path: (process.env.OUT || '.') + '/g1.png' });
  await drag('B', 'A'); console.log('c2', await status());
  await tapSel('[id^="x-o2-o3-0"]'); console.log('mark', await status());
  await p.click('button:has-text("Straightedge")');
  await drag('A', 'C'); await drag('B', 'C'); console.log('joins', await status());
  const card = async (t) => p.click(`button.card:has-text("${t}")`);
  const circ = async (id) => { const c = await p.$(`#obj-${id}-hit`); const cb = await c.boundingBox(); await p.mouse.click(cb.x + 1.5, cb.y + cb.height / 2); await p.waitForTimeout(100); };
  await card('radii'); await circ('o2'); for (const id of ['B', 'C', 'A', 'B', 'A', 'C']) await tapSel(`#pt-${id} circle`);
  await p.click('button:has-text("State it")'); await p.waitForTimeout(200);
  await card('radii'); await circ('o3'); for (const id of ['A', 'C', 'A', 'B', 'B', 'C']) await tapSel(`#pt-${id} circle`);
  await p.click('button:has-text("State it")'); await p.waitForTimeout(200);
  console.log('radii', await status());
  await card('equal to the same'); await p.click('.ledger li >> nth=0'); await p.click('.ledger li >> nth=1');
  for (const id of ['A', 'C', 'B', 'C']) await tapSel(`#pt-${id} circle`);
  await p.click('button:has-text("State it")'); await p.waitForTimeout(200);
  await p.click('button:has-text("Submit")'); await p.waitForTimeout(200);
  console.log('final', await status());
  await p.screenshot({ path: (process.env.OUT || '.') + '/g2.png' });
  await b.close();
})();
