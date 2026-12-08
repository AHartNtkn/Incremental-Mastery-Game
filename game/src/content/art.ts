// Reading a town's PNG images (game/TOWN.md), and the defaults every subject's town falls back on
// (game/content/town-defaults/). Each PNG is imported with the query "?sprite" (vite-png-sprite.ts), which gives
// its URL and its size in pixels.
//
// How an image sits in the town: its centre is at its anchor (the plot, the hall, the monument), and it spans
// PX_PER_UNIT pixels per unit of the town's coordinates. Every image in one building's folder has the same size,
// so the building's image and each upgrade's image are layers of one canvas and line up by construction.

import type { BuildingFile, Layout, Sprite } from "./schema";
import DEFAULT_LAYOUT from "../../content/town-defaults/layout.json";
import DEFAULT_BUILDING from "../../content/town-defaults/building.json";

/** Pixels of art per unit of town coordinates. The town is framed at least 640 × 440 units on a landscape
 *  screen and 340 × 540 on a portrait one (src/ui/Town.tsx), so its closest framing shows about 1.3 CSS pixels
 *  per unit on a 430-pixel-wide phone (3 device pixels each: 3.8) and about 2 on a 1440 × 900 laptop (2 device
 *  pixels each: 4.1). At 4 pixels per unit the art meets the screen near one to one at the closest framing on
 *  the common screens, so it is neither blurred nor larger than it needs to be. */
export const PX_PER_UNIT = 4;

/** A PNG as imported with "?sprite": its URL and its size in pixels. */
export type PngFile = { src: string; width: number; height: number };

/** One image as a sprite, its size in town units. */
export const spriteOf = (png: PngFile): Sprite => ({ src: png.src, width: png.width / PX_PER_UNIT, height: png.height / PX_PER_UNIT });

/** PNG files by path, as sprites keyed by their path under the town folder (".../town/" or ".../town-defaults/")
 *  without ".png": buildings/add/building, scenery/hall. */
export function artOf(files: Record<string, PngFile>): Record<string, Sprite> {
  return Object.fromEntries(Object.entries(files).map(([path, png]) => [path.replace(/^.*\/town(-defaults)?\//, "").replace(/\.png$/, ""), spriteOf(png)]));
}

export type TownDefaults = { layout: Layout; building: BuildingFile; art: Record<string, Sprite> };

export const TOWN_DEFAULTS: TownDefaults = {
  layout: DEFAULT_LAYOUT,
  building: DEFAULT_BUILDING,
  art: artOf(import.meta.glob("../../content/town-defaults/**/*.png", { query: "?sprite", import: "default", eager: true }) as Record<string, PngFile>),
};
