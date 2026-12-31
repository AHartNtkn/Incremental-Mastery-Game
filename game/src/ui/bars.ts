// Where a building's bar goes: under its front, or, when a building nearer to us stands there, beside that or up on its own
// front, so that no bar is ever drawn over another building and none is hidden.

import type { Point } from "../content/schema";

/** A building as far as this goes: where it stands, and how wide it is in tens of pixels. */
export type Block = Point & { width: number };
/** Where a building's roof and doorstep are from its place, and its bar with the countdown below, at a scale of 1. */
const ROOF = -46, FOOT = 46, WIDE = 40, HIGH = 19, UNDER = 50, STEP = 3;

/** The top middle of the bar of the building at `own`, from its place, for bars drawn at scale `k`. */
export function barAt(own: Block, others: Block[], k: number): Point {
  const wide = (WIDE * k) / 2, high = HIGH * k, before = others.filter((o) => o.y > own.y);
  const covered = (x: number, y: number) => before.some((o) =>
    Math.abs(own.x + x - o.x) < o.width * 5 + wide && own.y + y + high > o.y + ROOF && own.y + y < o.y + FOOT);
  const side = Math.max(0, own.width * 5 - wide / 2);
  let best = { x: 0, y: UNDER }, least = Infinity;
  for (let y = UNDER; y > ROOF; y -= STEP) for (let x = 0; x <= side; x += STEP) for (const s of x ? [1, -1] : [1]) {
    const cost = x + (UNDER - y) * 1.5;
    if (cost < least && !covered(s * x, y)) { least = cost; best = { x: s * x, y }; }
  }
  return best;
}
