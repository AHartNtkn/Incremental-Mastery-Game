// The sizes a town's images are made at (game/TOWN.md), shared by the game and the art tools (game/tools/art/).

/** Pixels of art per unit of town coordinates. The town is framed at least 640 × 440 units on a landscape
 *  screen and 340 × 540 on a portrait one (src/ui/Town.tsx), so its closest framing shows about 1.3 CSS pixels
 *  per unit on a 430-pixel-wide phone (3 device pixels each: 3.8) and about 2 on a 1440 × 900 laptop (2 device
 *  pixels each: 4.1). At 4 pixels per unit the art meets the screen near one to one at the closest framing on
 *  the common screens, so it is neither blurred nor larger than it needs to be. */
export const PX_PER_UNIT = 4;

/** The most growth steps a building takes with its research: it is drawn at scale base + step × growth, growth at
 *  most this (src/ui/App.tsx). */
export const GROWTH_MAX = 4;

/** The canvas every image of one building is drawn on, in town units: a building and all its upgrades at full
 *  growth fill one cell of the plot grid (game/tools/seed_layout.py DX × DY), so they never reach a neighbour.
 *  Its centre is the plot. Rounded down to whole pixels, an even number of them, so the centre is a pixel edge. */
export function buildingCanvas(cell: { dx: number; dy: number }, growth: { base: number; step: number }) {
  const scale = growth.base + growth.step * GROWTH_MAX;
  const side = (units: number) => (2 * Math.floor((units / scale) * PX_PER_UNIT / 2)) / PX_PER_UNIT;
  return { width: side(cell.dx), height: side(cell.dy) };
}
