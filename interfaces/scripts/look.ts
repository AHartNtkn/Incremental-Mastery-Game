// Play components on a table with the mouse, and take pictures.
//
//   node --import tsx scripts/look.ts <subject> '<parts json>' <out dir> '<moves json>' [--state]      (from interfaces/)
//
// <parts json>: [{"kind": "...", "givens": {...}}], the components on the table. The tools they need are on the rail.
// <moves json>: the whole play from the start, in order. Each move is [x1, y1, x2, y2] (press, carry, let go; pixels of
// the picture, its top-left being 0, 0), [x1, y1, x2, y2, 1] (the same, with a picture while still held), "undo", or "submit" (where a component plays something out
// once submitted; it is pictured partway, as <k>-held, and at its end).
// Writes <out>/<k>.png after move k, for the start (0) and the moves from --from <k> on (default: the last only), and
// <out>/<k>-held.png. With --state it also prints the state and the record after each pictured move.
import { mkdirSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";
import { createServer } from "vite";

const args = process.argv.slice(2);
const flag = (n: string) => { const i = args.indexOf(n); if (i < 0) return undefined; return args.splice(i, 2)[1]; };
const from = Number(flag("--from") ?? NaN);
const si = args.indexOf("--state"), say = si >= 0; if (say) args.splice(si, 1);
const [subject, parts, out, movesArg] = args;
if (!subject || !parts || !out) { console.error("usage: look.ts <subject> <parts json> <out dir> <moves json> [--from k] [--state]"); process.exit(2); }
type Move = "undo" | "submit" | [number, number, number, number, number?];
const moves = JSON.parse(movesArg ?? "[]") as Move[];
const first = Number.isNaN(from) ? moves.length : from;
const HERE = resolve(new URL("..", import.meta.url).pathname);
mkdirSync(out, { recursive: true });
const server = await createServer({ root: HERE, logLevel: "error", cacheDir: `/tmp/vite-look-${process.pid}`, server: { port: 0, strictPort: false, hmr: false, watch: null } });
let failed = false;
try {
  await server.listen();
  // eslint-disable-next-line @typescript-eslint/no-explicit-any -- the preinstalled Playwright, not a dependency
  const { chromium } = createRequire(join(process.cwd(), "x.js"))("playwright") as { chromium: { launch(): Promise<any> } };
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1100, height: 800 } });
  page.on("console", (m: { type(): string; text(): string }) => { if (m.type() === "error" && !m.text().includes("favicon") && !m.text().includes("404")) { failed = true; console.error("console error:", m.text()); } });
  page.on("pageerror", (e: Error) => { failed = true; console.error("page error:", e.message); });
  await page.goto(`${server.resolvedUrls!.local[0]}library.html?subject=${encodeURIComponent(subject)}&parts=${encodeURIComponent(parts)}`);
  await page.waitForSelector("#ready svg", { timeout: 20000 });
  const box = await (await page.$("#ready svg")).boundingBox();
  const shot = (name: string) => page.screenshot({ path: join(out, `${name}.png`), clip: box });
  const report = async (k: number) => {
    if (k !== 0 && k < first) return page.waitForTimeout(350);
    await page.waitForTimeout(600);
    await shot(String(k));
    console.log(join(out, `${k}.png`));
    if (say) console.log(JSON.stringify(await page.evaluate(() => { const t = (window as any).__TABLE__; return { parts: t.parts, open: t.open, last: t.log.at(-1) }; })));
  };
  await report(0);
  for (const [i, m] of moves.entries()) {
    if (m === "undo") await page.click("#undo");
    else if (m === "submit") {
      // a picture partway through what plays out, then wait for its end
      await page.click("#submit");
      await page.waitForTimeout(1600);
      await shot(`${i + 1}-held`); console.log(join(out, `${i + 1}-held.png`));
      await page.waitForSelector("#done", { state: "attached", timeout: 20000 });
    }
    else {
      const [x1, y1, x2, y2, held] = m;
      await page.mouse.move(box.x + x1, box.y + y1);
      await page.mouse.down();
      for (let j = 1; j <= 10; j++) await page.mouse.move(box.x + x1 + ((x2 - x1) * j) / 10, box.y + y1 + ((y2 - y1) * j) / 10);
      if (held) { await page.waitForTimeout(250); await shot(`${i + 1}-held`); console.log(join(out, `${i + 1}-held.png`)); }
      await page.mouse.up();
    }
    await report(i + 1);
  }
  await browser.close();
} finally { await server.close(); }
process.exit(failed ? 1 : 0);
