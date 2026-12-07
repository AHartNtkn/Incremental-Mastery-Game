// Screenshots of packaged items, drawn by the game's renderer, for looking at a family before its
// pipeline runs (decision "A family's items can be previewed without a pipeline run"; pipeline.py
// preview runs this in a scratch copy of the tree).
//
//   node --import tsx interfaces/scripts/preview.ts <items.json> <out dir>
//
// <items.json> is a skill-items file (schema skill-items/1, as package_items.ts writes it, for any
// subset of a subject's skills). For each item it writes <out>/<item>-start.png (as posed) and
// <out>/<item>-end.png (after its worked example is committed through the session). It writes the
// items into interfaces/src/__preview__ for the page to load and removes that folder when done. It
// fails if a page shows a console error, or if the worked example is refused anywhere.
import { copyFileSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";
import { createServer } from "vite";
import { indexSource } from "./index_source";

// `--seed <k>`: the skill's problem k alone (0 the worked example), for looking at one problem as it is made
const [file, out, ...rest] = process.argv.slice(2);
const SEED = rest[0] === "--seed" ? rest[1] : undefined;
if (!file || !out || (rest.length && SEED === undefined)) { console.error("usage: preview.ts <items.json> <out dir> [--seed <k>]"); process.exit(2); }
const HERE = resolve(new URL("..", import.meta.url).pathname);
const data = JSON.parse(readFileSync(file, "utf8")) as { schema?: string; subject?: string; items?: Record<string, unknown> };
if (data.schema !== "skill-items/1" || !data.subject || !data.items) { console.error(`preview: ${file} is not a skill-items/1 file`); process.exit(1); }
const DIR = join(HERE, "src", "__preview__");
mkdirSync(DIR, { recursive: true });
copyFileSync(file, join(DIR, "items.json"));
writeFileSync(join(DIR, "index.ts"), indexSource(data.subject));
mkdirSync(out, { recursive: true });

// one React even when node_modules is a link (pipeline.py preview links it into a scratch copy)
const server = await createServer({ root: HERE, logLevel: "error", server: { port: 0, strictPort: false }, resolve: { dedupe: ["react", "react-dom"] } });
const failures: string[] = [];
try {
  await server.listen();
  const url = server.resolvedUrls!.local[0];
  // the preinstalled Playwright (resolved from the working directory, not this package)
  // eslint-disable-next-line @typescript-eslint/no-explicit-any -- not a dependency of this package, so untyped here
  const { chromium } = createRequire(join(process.cwd(), "x.js"))("playwright") as { chromium: { launch(): Promise<any> } };
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
  const errors: string[] = [];
  page.on("console", (m: { type(): string; text(): string }) => { if (m.type() === "error") errors.push(m.text()); });
  page.on("pageerror", (e: Error) => errors.push(String(e)));
  const ready = async (where: string) => {
    try { await page.waitForSelector("#ready", { timeout: 60_000 }); } catch { throw new Error(`preview: ${where} did not render: ${errors.join("; ") || "no console error"}`); }
  };
  await page.goto(`${url}preview.html`);
  await ready("the item list");
  const ids = await page.evaluate(() => (window as unknown as { __ITEMS__: string[] }).__ITEMS__);
  for (const id of ids) for (const at of ["start", "end"]) {
    errors.length = 0;
    await page.goto(`${url}preview.html?item=${encodeURIComponent(id)}&at=${at}${SEED === undefined ? "" : `&seed=${SEED}`}`);
    await ready(`${id} (${at})`);
    const refused = Number(await page.getAttribute("#ready", "data-refused"));
    await page.screenshot({ path: join(out, `${id.replace(/[^\w.-]/g, "_")}${SEED === undefined ? "" : `-${SEED}`}-${at}.png`), fullPage: true });
    if (refused) failures.push(`${id}: the session refused ${refused} moves of the worked example`);
    for (const e of errors) failures.push(`${id} (${at}): ${e}`);
  }
  await browser.close();
  console.log(`preview: ${ids.length} items, ${ids.length * 2} screenshots in ${out}`);
} finally {
  await server.close();
  rmSync(DIR, { recursive: true, force: true });
}
if (failures.length) { console.error(`preview: ${failures.length} problems:\n  - ${failures.join("\n  - ")}`); process.exit(1); }
