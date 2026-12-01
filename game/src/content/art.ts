// Reading a town's SVG files (game/TOWN.md), and the defaults every subject's town falls back on
// (game/content/town-defaults/).

import type { BuildingFile, Layout, Sprite } from "./schema";
import DEFAULT_LAYOUT from "../../content/town-defaults/layout.json";
import DEFAULT_BUILDING from "../../content/town-defaults/building.json";

/** One SVG file as a sprite: its inside, and its width and height. */
export function spriteOf(file: string): Sprite {
  const open = file.match(/<svg\b[^>]*>/);
  const close = file.lastIndexOf("</svg>");
  if (!open || close < 0) throw new Error("not an SVG file");
  const attr = (name: string) => { const m = open[0].match(new RegExp(`\\s${name}=["']([\\d.]+)["']`)); return m ? Number(m[1]) : undefined; };
  return { svg: file.slice(open.index! + open[0].length, close).trim(), width: attr("width"), height: attr("height") };
}

/** SVG files by path, as sprites keyed by their path under the town folder (".../town/" or
 *  ".../town-defaults/") without ".svg": buildings/add/building, scenery/hall. */
export function artOf(files: Record<string, string>): Record<string, Sprite> {
  return Object.fromEntries(Object.entries(files).map(([path, text]) => {
    const key = path.replace(/^.*\/town(-defaults)?\//, "").replace(/\.svg$/, "");
    try { return [key, spriteOf(text)]; } catch (e) { throw new Error(`${path}: ${(e as Error).message}`); }
  }));
}

export type TownDefaults = { layout: Layout; building: BuildingFile; art: Record<string, Sprite> };

export const TOWN_DEFAULTS: TownDefaults = {
  layout: DEFAULT_LAYOUT,
  building: DEFAULT_BUILDING,
  art: artOf(import.meta.glob("../../content/town-defaults/**/*.svg", { query: "?raw", import: "default", eager: true }) as Record<string, string>),
};
