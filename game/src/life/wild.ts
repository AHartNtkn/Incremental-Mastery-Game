// Wildlife: the small animals about the country, the river and the bay. Each kind is one file in
// content/<subject>/town/life/wild/, drawn with the residents' own solids (draw.ts) and pictured only when asked for.
// Where each one lives is listed in the subject's town folder (wildlife.json).

import { draw, type Dot, type Picture, type Solids } from "./draw";

/** What one is doing at a frame: the picture it shows, and how far it is from home, in whole pixels of the town
 *  (x right, y down the screen). */
export type Step = { key: string; x?: number; y?: number };
export type Animal = {
  /** The size of its pictures, and how far down the ground's point (0, 0) is; that point is in the middle across. */
  size: { w: number; h: number; foot: number };
  /** Frames in its loop, 12 a second. The last leads into the first without a jump. */
  loop: number;
  /** How far from home it may go, in pixels each way. The ground this covers is kept clear for it. */
  reach: { x: number; y: number };
  /** Frame k of one of them; n tells them apart (which way it starts, small differences). Undefined where it is out of sight. */
  step: (k: number, n: number) => Step | undefined;
  /** Draws the picture named by a key that step gives. */
  draw: (s: Solids, key: string) => Dot[] | void;
};

export const picture = (a: Animal, key: string): Picture => draw((s) => a.draw(s, key), a.size.w, a.size.h, a.size.foot);
