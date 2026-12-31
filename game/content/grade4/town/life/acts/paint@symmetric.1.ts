/** Mirror painting on the butterfly house: one puts a big dab on the left wing, the friend puts the same one on the right
 *  wing, as far from the fold. The third comes out too high: a dotted line from dab to dab slants across the house, a
 *  shake of the head, wiped off, put right, and the line is level. Pleased, they meet at the door and dab each other's
 *  noses, and all the paint fades as it dries.
 *  Places are the building's own units (seat 0 is at its building.json's `at`). */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, line, px, spot, type Spot } from "../../../../../src/life/pixels";

const SEATS: { x: number; y: number; face: Face }[] = [{ x: -2.9, y: -.45, face: 1 }, { x: 2.9, y: -.45, face: 3 }];
const LOOP = 504;

// The dabs, as pixels of the building's picture (column from the fold, row up from its front at the ground), on the
// lower wings; the right wing's are at the same columns the other side of the fold.
const ONE: Spot = [20, 30], TWO: Spot = [20, 20], THREE: Spot = [30, 21], HIGH: Spot = [30, 32];
const left = ([c, r]: Spot): Spot => [-c - 1, r];
/** When each dab goes on, where, and by whom. */
const DABS: { at: Spot; on: number; off?: number }[] = [
  { at: left(ONE), on: 42 }, { at: ONE, on: 78 },
  { at: left(TWO), on: 112 }, { at: TWO, on: 146 },
  { at: left(THREE), on: 180 }, { at: HIGH, on: 214, off: 276 }, { at: THREE, on: 312 },
];
const DRY = 440;   // from here the paint dries away, over 34 frames

// The dab: a fat splat of wet paint with a drop or two flung off it.
const SPLAT = [".r..ee....",
               "...errec..",
               "..ewwrre..",
               ".ewrrrrree",
               "eerrrrrrre",
               "errrrrrre.",
               ".eerrrre..",
               "..ere.ee.r",
               "...e......"];
const PAINT: Record<string, string> = { e: "#7c2938", r: "#e16052", l: "#eeada4", w: "#faf3e0", d: "#c34a48", c: "#e16052" };
/** A fixed scatter of 0 to 1 over the pixels, for drying and wiping away. */
const grain = (c: number, r: number) => mod(c * 37 + r * 61 + c * r * 13, 101) / 101;

const AWAY = 4 / C45;   // the paint's picture stands far back, so that everyone is drawn over it; 4 rows of 10 pixels
const UP = 40;
function paint(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [], put = (c: number, r: number, colour: string) => dots.push(px(c, r - UP, colour));
  const dried = span(k, DRY, DRY + 34);
  // The dotted line from dab to dab: first slanting, then level.
  const dotted = (a: Spot, b: Spot, grown: number) => {
    const all = line(a, b), n = Math.round(all.length * Math.min(1, Math.max(0, grown)));
    all.slice(0, n).forEach(([c, r], i) => {
      if (mod(i, 6) > 2 || Math.abs(c - a[0]) < 5 || Math.abs(c - b[0]) < 5) return;
      put(c, r, "#461c7a"); put(c, r - 1, "#461c7a"); put(c, r + 1, "#faf3e0"); put(c, r - 2, "#faf3e0");
    });
  };
  if (k >= 224 && k < 276) dotted(left(THREE), HIGH, span(k, 224, 242));
  if (k >= 320 && k < 372) dotted(left(THREE), THREE, span(k, 320, 336));
  // The dabs, over the line.
  for (const d of DABS) {
    if (k < d.on) continue;
    const gone = Math.max(dried, d.off === undefined ? 0 : span(k, d.off, d.off + 18));
    if (gone >= 1) continue;
    const size = k - d.on;   // it spreads as it goes on
    SPLAT.forEach((row, j) => [...row].forEach((q, i) => {
      if (q === "." || (size < 4 && Math.hypot(i - 4, j - 4) > 1.5 + size) || grain(d.at[0] + i, d.at[1] - j) < gone) return;
      put(d.at[0] - 4 + i, d.at[1] + 4 - j, PAINT[q]);
    }));
  }
  return dots;
}

/** 0 to 1 and back: up from a to b, held, down from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => smooth(span(k, a, b)) - smooth(span(k, c, d));

type Stroke = { from: number; on: number; to: number; at: Spot };
const STROKES: Stroke[][] = [
  [{ from: 24, on: 42, to: 60, at: left(ONE) }, { from: 94, on: 112, to: 128, at: left(TWO) }, { from: 162, on: 180, to: 194, at: left(THREE) }],
  [{ from: 60, on: 78, to: 94, at: ONE }, { from: 128, on: 146, to: 162, at: TWO }, { from: 196, on: 214, to: 228, at: HIGH },
   { from: 262, on: 276, to: 296, at: HIGH }, { from: 296, on: 312, to: 326, at: THREE }],
];

/** Where each is, from their seat: out under their wing, a step back to look, in to the door, and home. */
function place(i: number, k: number): [dx: number, dy: number] {
  const out = i ? 1 : -1;   // the way away from the fold
  const go = smooth(span(k, 4, 22)), back = smooth(span(k, 338, 354)), meet = smooth(span(k, 372, 398)), home = smooth(span(k, 470, 496));
  const paintX = out * 3.85, paintY = .9, doorX = out * .85, doorY = -1.5;
  let x = SEATS[i].x + (paintX - SEATS[i].x) * go, y = SEATS[i].y + (paintY - SEATS[i].y) * go;
  y -= .7 * back;
  x += (doorX - x) * meet; y += (doorY - y) * meet;
  x += (SEATS[i].x - x) * home; y += (SEATS[i].y - y) * home;
  return [x - SEATS[i].x, y - SEATS[i].y];
}
const walking = (k: number) => (k >= 4 && k < 22) || (k >= 338 && k < 354) || (k >= 372 && k < 398) || (k >= 470 && k < 496);

/** A long brush from the hand to the pixel `tip` (of the resident's own picture). */
function brush(from: Spot, tip: Spot): Dot[] {
  const dots: Dot[] = [], all = line(from, tip), steep = Math.abs(tip[1] - from[1]) > Math.abs(tip[0] - from[0]);
  all.forEach(([c, r], n) => {
    const metal = n >= all.length - 4;
    dots.push(px(c + (steep ? 1 : 0), r - (steep ? 0 : 1), metal ? "#745f99" : "#5e3b32"), px(c, r, metal ? "#c8c1c8" : "#d8ab6e"));
  });
  const [c, r] = tip;
  for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) if (Math.abs(i) + Math.abs(j) < 4)
    dots.push(px(c + i, r + j, Math.abs(i) + Math.abs(j) === 3 || Math.abs(i) === 2 || Math.abs(j) === 2 ? "#7c2938" : "#e16052"));
  return dots;
}

/** The dab on one's own nose, turned `face`. */
function nose(eyes: number, face: Face, gone: number): Dot[] {
  const fx = face === 1 ? 1 : face === 3 ? -1 : 0;
  const c = Math.floor(fx * 3.6) - (fx ? 1 : 2), r = Math.floor((eyes - .34) * C45 * 10) - 1;   // just under the eyes
  return [".ee.", "elre", "erre", ".ee."].flatMap((row, j) =>
    [...row].flatMap((q, i) => (q === "." || grain(i + 3, j + 5) < gone ? [] : [px(c + i, r - j, PAINT[q], -.4)])));
}

function pose(i: number, k: number): Pose {
  const [dx, dy] = place(i, k), out = i ? 1 : -1, near = (i ? 1 : -1) as -1 | 1;
  const q: Pose = { dx, dy, blink: [[14, 15], [70, 71], [156, 157], [258, 259], [366, 367], [452, 453]][(i * 2 + Math.floor(k / 90)) % 6].includes(k) };
  if (walking(k)) {
    q.step = Math.floor(k / 3) % 4;
    // Each walks the way they are going; backing away from the wing, they keep their eyes on it.
    const [ax, ay] = place(i, k + 1), [bx, by] = place(i, k - 1), vx = ax - bx, vy = ay - by;
    q.face = k >= 338 && k < 354 ? 2 : Math.abs(vx) > Math.abs(vy) ? (vx > 0 ? 1 : 3) : vy > 0 ? 2 : 0;
  }
  // Stood back, looking up at the two wings; then turned to us, pleased.
  if (k >= 354 && k < 358) q.face = 2;
  if (k >= 358 && k < 372) { q.face = 0; q.hop = .3 * Math.sin(Math.PI * span(k, 358, 372) * 2) ** 2; }
  const pleased = bump(k, 356, 361, 368, 372);

  // The third dab: both turn to us to see the line; the first shakes their head, the other shrinks.
  if (k >= 232 && k < 262) {
    q.face = 0;
    if (i === 0) {
      const no = Math.sin(2 * Math.PI * (k - 238) / 10) * bump(k, 238, 242, 254, 258);
      q.lean = .15 * no; q.dx = dx + .2 * no;
    }
    else { q.sunk = .25 * bump(k, 244, 250, 256, 262); q.blink = k >= 248 && k < 256; }
  }

  // At the door: one dab each on the other's nose, then round to us to show them.
  const [mine, theirs] = i ? [424, 404] : [404, 424];
  if (k >= 398 && k < 470) q.face = k >= 438 ? 0 : SEATS[i].face;
  if (k >= 442 && k < 462) q.hop = .22 * Math.sin(Math.PI * span(k, 442, 462) * 3) ** 2;
  if (k >= 462 && k < 470) q.face = 0;
  const touch = bump(k, mine - 10, mine, mine + 3, mine + 12);

  const stroke = STROKES[i].find((s) => k >= s.from && k < s.to);
  const reach = stroke ? bump(k, stroke.from, stroke.on - 3, stroke.to - 9, stroke.to) : 0;
  const wiping = i === 1 && k >= 276 && k < 296;
  const holding = k >= 22 && k < 438 && !(k >= 232 && k < 262) && !(k >= 338 && k < 398);
  if (holding) q.arms = [[near, 0, .3 + .08 * Math.max(reach, touch), -.22 + .5 * reach + .25 * touch]];
  if (pleased > 0) q.arms = [[-1, .3 * pleased, .05, -.2 + .5 * pleased], [1, .3 * pleased, .05, -.2 + .5 * pleased]];
  if (k >= 442 && k < 462) q.arms = [[-1, .25, 0, .1], [1, .25, 0, .1]];

  const taken = k >= theirs, gone = span(k, DRY, DRY + 34), face = q.face ?? SEATS[i].face;
  const hold: Hold = (_s, p, hands) => {
    const dots: Dot[] = [], eyes = p.eyeline ?? 1.1;   // some kinds draw their own eyes and give none
    // The nose: dabbed by the friend, and drying away.
    if (taken && gone < 1 && face !== 2) dots.push(...nose(eyes, face, gone));
    if (!holding || !hands.length) return dots;
    const from = spot(hands[0]), lift = Math.round((q.hop ?? 0) * C45 * 10);
    const rest: Spot = [from[0] - out * 3, from[1] + 9];
    let tip = rest;
    if (stroke) {
      // Two soft pats as it goes on, or a scrub to and fro to wipe it off.
      const pat = k >= stroke.on - 3 && k < stroke.on + 4 && !wiping ? Math.round(1.2 * Math.abs(Math.sin(Math.PI * (k - stroke.on) / 4))) : 0;
      const scrub = wiping ? Math.round(3 * Math.sin(2 * Math.PI * (k - 276) / 8)) : 0;
      const on = [stroke.at[0] - Math.round((SEATS[i].x + dx) * 10) + out * pat + scrub, stroke.at[1] - Math.round((SEATS[i].y + dy) * C45 * 10) - lift - pat];
      tip = [Math.round(rest[0] + (on[0] - rest[0]) * reach), Math.round(rest[1] + (on[1] - rest[1]) * reach)];
    } else if (touch > 0) {
      const on = [-out * 11, Math.round((eyes - .2) * C45 * 10) - 2];
      tip = [Math.round(rest[0] + (on[0] - rest[0]) * touch), Math.round(rest[1] + (on[1] - rest[1]) * touch)];
    }
    dots.push(...brush(from, tip));
    return dots;
  };
  q.hold = hold;
  return q;
}

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [{ x: 0, y: UP / 10 / C45, draw: paint }],
} satisfies Act;
