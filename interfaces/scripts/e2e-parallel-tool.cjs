const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  p.on('pageerror', e => console.log('ERR', String(e)));
  await p.goto(process.env.URL || 'http://localhost:5179/'); await p.waitForTimeout(1000);
  await p.selectOption('select', { label: process.env.ITEM || 'parallel-through-point' }); await p.waitForTimeout(200);
  await p.click('button:has-text("guide")'); await p.waitForTimeout(300);
  const center = async (sel) => { const el = await p.$(sel); const bb = await el.boundingBox(); return [bb.x + bb.width / 2, bb.y + bb.height / 2]; };
  const drag = async (from, to) => {
    const [x1, y1] = await center(`#pen-${from}`); const [x2, y2] = await center(`#pt-${to} circle`);
    await p.mouse.move(x1, y1); await p.mouse.down();
    for (let i = 1; i <= 12; i++) { await p.mouse.move(x1 + (x2 - x1) * i / 12, y1 + (y2 - y1) * i / 12); await p.waitForTimeout(20); }
    await p.waitForTimeout(100); await p.mouse.up(); await p.waitForTimeout(250);
  };
  const tap = async (id) => { const [x, y] = await center(`#pt-${id} circle`); await p.mouse.click(x, y); await p.waitForTimeout(120); };
  const status = async () => (await p.textContent('.muted')) + ' | ' + ((await p.$('.msg')) ? await p.textContent('.msg') : '');
  const card = async (t) => p.click(`button.card:has-text("${t}")`);
  const shelf = async () => (await p.$$eval('button.card', (bs) => bs.map((x) => x.textContent))).join(' / ');
  await p.click('button:has-text("Straightedge")');
  await drag('A', 'D'); console.log('join', await status(), '| shelf:', await shelf());
  await card('angle copied'); for (const id of ['A', 'D', 'A', 'D', 'C']) await tap(id);
  console.log('hint', await p.textContent('.panel .slots'));
  await p.click('#side-1'); await p.waitForTimeout(200); console.log('cite', await status(), '| shelf:', await shelf());
  await card('copied angle equals'); await tap('E'); for (const id of ['A', 'D', 'C', 'D', 'A', 'E']) await tap(id);
  await p.click('button:has-text("State it")'); await p.waitForTimeout(200); console.log('stmt', await status());
  await card('equal alternate'); await p.click('.ledger li >> nth=0'); await tap('A'); await tap('D'); for (const id of ['A', 'E', 'B', 'C']) await tap(id);
  await p.click('button:has-text("State it")'); await p.waitForTimeout(200); console.log('par', await status());
  await p.click('button:has-text("Submit")'); await p.waitForTimeout(200);
  console.log('final', await status());
  await p.screenshot({ path: (process.env.OUT || '.') + '/par.png' });
  await b.close();
})();
