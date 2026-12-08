// Town art tools (game/TOWN.md): each image is one piece, made by one maker, drawn in SVG in town units and
// rendered here to the PNG the game reads. Run from game/ with npx tsx tools/art/art.ts:
//   brief   <subject> <node> <piece>            what the piece is, its canvas and how to draw it
//   draw    <subject> <node> <piece> <drawing>  render the drawing (SVG elements in town units) to the piece's PNG
//   preview <subject> <node> <out.png>          the building alone, with each drawn upgrade, and with all of them
// <piece> is "building" or one of the building's upgrade ids (buildings/<node>/building.json). A drawing may <use>
// the symbols and classes of library.svg. Rendering needs Playwright with Chromium.
//
// What a piece's maker reads comes only from the skill's title in content/<subject>/dag.json and the building's
// building.json: the subject's problems never reach a brief.
//
// Makers run on Sonnet models, and production waits for the project lead's go-ahead (the decisions log (removed 2026-12-08; see git history) 2026-12-08).

import { readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { PX_PER_UNIT, buildingCanvas } from "../../src/content/canvas";

const HERE = dirname(fileURLToPath(import.meta.url));
const GAME = resolve(HERE, "../..");
const ROOT = resolve(GAME, "..");
const read = (p: string) => readFileSync(p, "utf8");
const json = (p: string) => JSON.parse(read(p));

type Upgrade = { id: string; icon: string; name: string };

function town(subject: string) {
  const dir = join(GAME, "content", subject, "town");
  if (!existsSync(dir)) throw new Error(`no town folder ${dir}`);
  const layout = { ...json(join(GAME, "content/town-defaults/layout.json")), ...json(join(dir, "layout.json")) };
  const seed = read(join(GAME, "tools/seed_layout.py")).match(/^DX, DY = ([\d.]+), ([\d.]+)/m);
  if (!seed) throw new Error("tools/seed_layout.py: no DX, DY");
  return { dir, layout, canvas: buildingCanvas({ dx: Number(seed[1]), dy: Number(seed[2]) }, layout.growth) };
}

function building(subject: string, node: string) {
  const t = town(subject);
  const nodes: { id: string; title?: string }[] = json(join(ROOT, "content", subject, "dag.json")).nodes;
  const skill = nodes.find((n) => n.id === node);
  if (!skill) throw new Error(`${node} is not a skill of ${subject}`);
  if (!t.layout.plots?.[node]) throw new Error(`${node} has no plot in ${subject}'s layout.json`);
  const dir = join(t.dir, "buildings", node);
  const upgrades: Upgrade[] | undefined = existsSync(join(dir, "building.json")) ? json(join(dir, "building.json")).upgrades : undefined;
  return { ...t, skill, dir, upgrades };
}

function piece(subject: string, node: string, id: string) {
  const b = building(subject, node);
  if (id === "building") return { ...b, upgrade: undefined };
  if (!b.upgrades) throw new Error(`buildings/${node}/ has no building.json, so no upgrades to draw yet`);
  const upgrade = b.upgrades.find((u) => u.id === id);
  if (!upgrade) throw new Error(`${id} is not an upgrade of ${node}: ${b.upgrades.map((u) => u.id).join(", ")}`);
  return { ...b, upgrade };
}

const inner = (svg: string) => {
  const open = svg.match(/<svg\b[^>]*>/);
  return open ? svg.slice(open.index! + open[0].length, svg.lastIndexOf("</svg>")) : svg;
};
const library = () => inner(read(join(HERE, "library.svg")));
const dataUrl = (png: string) => `data:image/png;base64,${readFileSync(png).toString("base64")}`;

async function shoot(svg: string, width: number, height: number, out: string) {
  const { chromium } = createRequire(import.meta.url)("playwright");
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    mkdirSync(dirname(out), { recursive: true });
    writeFileSync(out, await page.locator("svg").first().screenshot({ omitBackground: true }));
  } finally { await browser.close(); }
}

function brief(subject: string, node: string, id: string) {
  const p = piece(subject, node, id);
  const { width: w, height: h } = p.canvas;
  const what = p.upgrade ? `the upgrade "${p.upgrade.name}" (${p.upgrade.icon}, id ${p.upgrade.id}) of the building` : "the building";
  const others = p.upgrades?.filter((u) => u.id !== id).map((u) => `${u.icon} ${u.name}`).join("; ");
  const lib = [...read(join(HERE, "library.svg")).matchAll(/<!--((?:(?!<!--)[^])*?)-->\s*<symbol id="([^"]+)"/g)].map((m) => `- #${m[2]}: ${m[1].trim()}`).join("\n");
  return `# One piece of town art: ${what} for "${p.skill.title ?? node}"

Subject ${subject}, skill ${node}. The town has one building per skill; this building stands for the skill above.
${p.upgrade ? `An upgrade is something the player buys for this building with coins; its image is laid over the building's image.\nThe building's other upgrades are: ${others}.` : `Its upgrades, each a later image laid over this one, are: ${others ?? "(not listed yet)"}.`}

## The canvas
- Draw SVG elements in town units: x to the right, y downward. Origin (0, 0) is the plot, the centre of the canvas.
- The canvas spans x from ${-w / 2} to ${w / 2} and y from ${-h / 2} to ${h / 2}. Anything outside it is cut off.
- Under every building the game draws its foundation: a shadow ellipse centred at (0, 20), 72 wide and 18 tall.
  The building stands on it, no wider than the foundation, its base near y = 20.
- The image is rendered at ${PX_PER_UNIT} pixels per unit. The background stays transparent: draw no ground.
${p.upgrade ? "- Draw only the upgrade, never the building again. It must look right over the building whatever other upgrades\n  are bought, in any order, so keep it to its own place on or around the building." : "- Leave room around the building: its upgrades are drawn on the same canvas, on and around it."}

## The library (tools/art/library.svg)
Paint with its classes (wall, timber, roof-red, stone, glass, leaf, gold, outline, ...) and <use href="#id"/> its symbols:
${lib}
Add a symbol there if your piece needs a part another piece could use.

## Commands (from game/)
- npx tsx tools/art/art.ts draw ${subject} ${node} ${id} <your drawing file>
- npx tsx tools/art/art.ts preview ${subject} ${node} <out.png>, then look at the preview image.

## The last step
Look at the whole of the piece in the preview, over the building and beside the other upgrades already drawn.
If any part of it is something you aren't proud of, fix it before you hand it back.
`;
}

async function draw(subject: string, node: string, id: string, drawing: string) {
  const p = piece(subject, node, id);
  const { width: w, height: h } = p.canvas;
  const out = join(p.dir, `${id}.png`);
  await shoot(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-w / 2} ${-h / 2} ${w} ${h}" width="${w * PX_PER_UNIT}" height="${h * PX_PER_UNIT}">${library()}${inner(read(drawing))}</svg>`, w * PX_PER_UNIT, h * PX_PER_UNIT, out);
  console.log(`${out} (${w * PX_PER_UNIT}×${h * PX_PER_UNIT} pixels)`);
}

async function preview(subject: string, node: string, out: string) {
  const b = building(subject, node);
  const { width: w, height: h } = b.canvas;
  const layer = (png: string) => `<image href="${dataUrl(png)}" x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}"/>`;
  const has = (id: string) => existsSync(join(b.dir, `${id}.png`));
  const drawn = (b.upgrades ?? []).filter((u) => has(u.id));
  const base = has("building") ? [layer(join(b.dir, "building.png"))] : [];
  const panels: [string, string[]][] = [
    ["building", base],
    ...drawn.map((u): [string, string[]] => [u.name, [...base, layer(join(b.dir, `${u.id}.png`))]]),
    ...(drawn.length > 1 ? [["all upgrades drawn", [...base, ...drawn.map((u) => layer(join(b.dir, `${u.id}.png`)))]] as [string, string[]]] : []),
  ];
  const cols = Math.min(4, panels.length), rows = Math.ceil(panels.length / cols), lab = 12;
  const fnd = join(GAME, "content/town-defaults/scenery/foundation.png");
  const fsz = { w: 288 / PX_PER_UNIT, h: 232 / PX_PER_UNIT };
  const body = panels.map(([name, layers], k) => {
    const x = (k % cols) * w + w / 2, y = Math.floor(k / cols) * (h + lab) + lab + h / 2;
    return `<g transform="translate(${x},${y})"><text x="${-w / 2 + 2}" y="${-h / 2 - 3}" font-size="8" font-family="sans-serif" fill="#333">${name}</text>
      <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" fill="#cfe3b4" stroke="#7a8a6a" stroke-width="0.5" stroke-dasharray="2 2"/>
      <image href="${dataUrl(fnd)}" x="${-fsz.w / 2}" y="${-fsz.h / 2}" width="${fsz.w}" height="${fsz.h}"/>${layers.join("")}</g>`;
  }).join("");
  const W = cols * w, H = rows * (h + lab);
  await shoot(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W * PX_PER_UNIT}" height="${H * PX_PER_UNIT}" style="background:#fff">${body}</svg>`, W * PX_PER_UNIT, H * PX_PER_UNIT, resolve(out));
  console.log(`${resolve(out)}: ${panels.length} panel(s); upgrades not drawn yet: ${(b.upgrades ?? []).filter((u) => !has(u.id)).map((u) => u.id).join(", ") || "none"}`);
}

const [cmd, ...args] = process.argv.slice(2);
const run: Record<string, (...a: string[]) => unknown> = {
  brief: (s, n, id) => console.log(brief(s, n, id)),
  draw: (s, n, id, f) => draw(s, n, id, f),
  preview: (s, n, o) => preview(s, n, o),
};
if (!run[cmd] || args.length < (cmd === "draw" ? 4 : 3)) { console.error("usage: art.ts brief|draw|preview ... (see the head of this file)"); process.exit(2); }
Promise.resolve(run[cmd](...args)).catch((e) => { console.error((e as Error).message); process.exit(1); });
