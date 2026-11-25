// Test-mode run of the alternate-angle recognition gate: pick an answer per question, then submit.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
  p.on('pageerror', e => console.log('ERR', String(e)));
  await p.goto(process.env.URL || 'http://localhost:5179/'); await p.waitForTimeout(1000);
  await p.selectOption('select', { label: 'rec-alt-gate' }); await p.waitForTimeout(200);
  await p.click('button:has-text("test")'); await p.waitForTimeout(300);
  await p.click('li:has-text("∠AEF") button:has-text("∠DFE")'); await p.waitForTimeout(150);
  await p.click('li:has-text("∠CFE") button:has-text("∠BEF")'); await p.waitForTimeout(150);
  await p.click('button:has-text("Submit")'); await p.waitForTimeout(200);
  console.log('final', await p.textContent('.msg'), '|', await p.textContent('.panel'));
  await p.screenshot({ path: (process.env.OUT || '.') + '/rec.png' });
  await b.close();
})();
