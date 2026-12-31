// Pixel art placed by hand, on whole pixels of a picture: a column counted right and a row counted up from the
// picture's point (0, 0, 0).

import type { Dot, V3 } from "./draw";

/** A unit of height or of depth is this much of a unit on screen. */
export const C45 = Math.SQRT1_2;
export type Spot = [column: number, row: number];

/** The dot filling the pixel at column c and row r, standing y deep. */
export const px = (c: number, r: number, colour: string, y = 0): Dot => [(c + .5) / 10, y, (r + .5) / 10 / C45 - y, colour];
/** The pixel a point is seen in. */
export const spot = ([x, y, z]: V3): Spot => [Math.floor(x * 10), Math.floor((y + z) * C45 * 10)];
/** Rows of letters, top to bottom, the top left one at (c, r). A letter without a colour is left clear. */
export const stamp = (rows: string[], colours: Record<string, string>, c: number, r: number, y = 0): Dot[] =>
  rows.flatMap((row, j) => [...row].flatMap((q, i) => (q in colours ? [px(c + i, r - j, colours[q], y)] : [])));
/** A whole number, a half going to the even one: the drawings were made with this rounding. */
export const round = (v: number) => { const r = Math.round(v); return r - v === .5 && r % 2 ? r - 1 : r; };
/** The pixels of a one pixel line, so that thin things stay crisp. */
export function line([x0, y0]: Spot, [x1, y1]: Spot): Spot[] {
  const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1);
  return Array.from({ length: n + 1 }, (_, i): Spot => [x0 + round((x1 - x0) * i / n), y0 + round((y1 - y0) * i / n)]);
}
