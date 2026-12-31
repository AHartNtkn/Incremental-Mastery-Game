/** The one ball at the packing house that will not go round, on its own saucer. It only sits there, until somebody picks it
 *  up (one-too-many@bring.2.ts): `ball` is the ball by itself, `resting` the ball as it sits, with its shade. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { spot, stamp, type Spot } from "../../../../../src/life/pixels";

/** The ball's pixels, its top left one at `[c, r]`; its middle is 4 to the right of that and about 4 below. */
const BALL = ["...aa...", ".aabbac.", "abbbbddc", "abbbbddc", "abbbbddc", "abbbddec", ".ddddef.", "..eeef.."];
const REDS = { a: "#6f0f32", b: "#e16052", c: "#4e0632", d: "#c34a48", e: "#9e3443", f: "#7c2938" };
export const ball = ([c, r]: Spot, y = 0): Dot[] => stamp(BALL, REDS, c, r, y);

/** The shade it leaves on the saucer (building.py), from 5 columns left of its middle and 1 row below its top. */
const SHADE = [
  ".........a.",
  ".........a.",
  ".b......caa",
  "dbc....ccee",
  "db.ccccfbdz",
  ".d...bb.d..",
  "......g....",
];
const SHADES = { z: "#f9cc69", a: "#a57c5f", b: "#e9dabc", c: "#b4abc2", d: "#c39d63", e: "#8d7165", f: "#c8c1c8", g: "#e3b347" };

/** As it sits, its middle at height z of the picture that `s` is for. */
export function resting(s: Solids, z = 0): Dot[] {
  // The same ball as a solid, out of sight behind its pixels, for the shadow it throws on the ground: it is put .6 up,
  // as on the saucer, and as much nearer us as keeps it at the same place on screen.
  s.ball("red", 0, z - .6, .6, .37);
  const [c, r] = spot([0, 0, z]);
  return [...stamp(SHADE, SHADES, c - 5, r - 1), ...ball([c - 4, r + 3])];
}

export default {
  loop: 12,
  when: [],
  seats: [],
  least: 0,
  pose: () => ({}),
  stand: [{ x: 0, y: 0, draw: (s) => resting(s) }],
} satisfies Act;
