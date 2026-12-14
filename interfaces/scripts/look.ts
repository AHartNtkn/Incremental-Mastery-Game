// Look at one library component (note 169): screenshots of it on givens of your own, before and after drags
// you make with the mouse, and the records each drop left.
//
//   node --import tsx scripts/look.ts      (from interfaces/) <subject> '<skill id>' '<givens json>' <out dir> ['<drags json>']
//
// <drags json> is a list of [x1, y1, x2, y2] in the component's own coordinates (its top-left is 0, 0): each
// is pressed at (x1, y1), moved to (x2, y2) and released; a fifth entry of 1 also saves <out>/<k>-held.png, the
// screen while drag k is still held at (x2, y2), before release. Writes <out>/0.png (as started) and <out>/<k>.png
// after drag k, and prints the state and records after each. Fails on a console error or a missing component.
import { mkdirSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";
import { createServer } from "vite";

const [subject, skill, givens, out, dragsArg] = process.argv.slice(2);
if (!subject || !skill || !givens || !out) { console.error("usage: look.ts <subject> <skill id> <givens json> <out dir> [<drags json>]"); process.exit(2); }
const drags = JSON.parse(dragsArg ?? "[]") as [number, number, number, number, number?][];
const HERE = resolve(new URL("..", import.meta.url).pathname);
mkdirSync(out, { recursive: true });
const server = await createServer({ root: HERE, logLevel: "error", server: { port: 0, strictPort: false } });
let failed = false;
try {
  await server.listen();
  const base = server.resolvedUrls!.local[0];
  // eslint-disable-next-line @typescript-eslint/no-explicit-any -- the preinstalled Playwright, not a dependency
  const { chromium } = createRequire(join(process.cwd(), "x.js"))("playwright") as { chromium: { launch(): Promise<any> } };
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 1100 } });
  page.on("console", (m: { type(): string; text(): string }) => { if (m.type() === "error") { failed = true; console.error("console error:", m.text()); } });
  page.on("pageerror", (e: Error) => { failed = true; console.error("page error:", e.message); });
  const url = `${base}library.html?subject=${encodeURIComponent(subject)}&skill=${encodeURIComponent(skill)}&givens=${encodeURIComponent(givens)}`;
  await page.goto(url);
  if (await page.$("#missing")) { console.error(`no component for ${subject} / ${skill}`); failed = true; }
  else {
    await page.waitForSelector("#ready svg");
    const box = await (await page.$("#ready svg")).boundingBox();
    const report = async (k: number) => {
      await page.waitForTimeout(400);
      await page.screenshot({ path: join(out, `${k}.png`), clip: { x: box.x, y: box.y, width: box.width, height: box.height } });
      const st = await page.evaluate(() => ({ state: (window as any).__STATE__, records: (window as any).__RECORDS__ }));
      console.log(JSON.stringify({ after: k, ...st }));
    };
    await report(0);
    for (const [k, [x1, y1, x2, y2, held]] of drags.entries()) {
      await page.mouse.move(box.x + x1, box.y + y1);
      await page.mouse.down();
      for (let i = 1; i <= 10; i++) await page.mouse.move(box.x + x1 + ((x2 - x1) * i) / 10, box.y + y1 + ((y2 - y1) * i) / 10);
      if (held) { await page.waitForTimeout(300); await page.screenshot({ path: join(out, `${k + 1}-held.png`), clip: { x: box.x, y: box.y, width: box.width, height: box.height } }); }
      await page.mouse.up();
      await report(k + 1);
    }
  }
  await browser.close();
} finally {
  await server.close();
}
process.exit(failed ? 1 : 0);
