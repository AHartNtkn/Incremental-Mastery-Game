/** A small moment at the prize booth (buildings/over.1): along the long awning on slow, floating bounces, a stripe at a
 *  time, red, white, red, white, each dipping under them and springing back, each hop a little higher and dreamier, the
 *  third with a slow turn in the air. The last sets them down on their seat at the awning's edge, legs swinging. They
 *  pat the stripe beside them kindly, and it gives a little under the hand; then up, and back on tiptoe. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px } from "../../../../../src/life/pixels";

const LOOP = 300;
/** A row of pixels, in units up or away. */
const ROW = Math.SQRT2 / 10;
/** Rows are counted up from the building's foot, columns from the seat (stripe 3 of the awning, a white one). The seat
 *  is at the back of the awning, row 19; they land in the middle of a stripe and sit on its front edge. */
const BACK = 19, MID = 17, EDGE = 16;
/** How far down under the seat's own height in units (y + z) row 0 is. */
const SEAT = 2.7;

/** The hops: when, from which stripe (counted from the seat's) to which, and how many rows up and above. */
const HOPS = [
  { from: 18, to: 38, a: 0, b: 1, up: 6 },
  { from: 46, to: 72, a: 1, b: 2, up: 10 },
  { from: 80, to: 116, a: 2, b: 3, up: 15 },
  { from: 124, to: 164, a: 3, b: 4, up: 20 },
];
const SAT = HOPS[3].to, RISE = 232, TIPTOE = 240, HOME = 288;
/** The pats on the stripe beside them. */
const PATS = [198, 210, 222];

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
/** A stripe's middle, in columns from the seat. */
const column = (n: number) => Math.round(n * 44 / 7);

/** Where they are: column, the row of their lowest pixel, how high above the awning, and how far they have sat. */
function place(k: number): { c: number; row: number; air: number; sat: number } {
  let c = 0, row = BACK, air = 0, sat = 0;
  for (const [i, h] of HOPS.entries()) {
    if (k < h.from) break;
    const t = Math.min(1, span(k, h.from, h.to)), last = i === 3;
    // Across steadily, and up with a long hang at the top.
    c = column(h.a) + (column(h.b) - column(h.a)) * (.3 * t + .7 * swing(t));
    air = t < 1 ? h.up * Math.sin(Math.PI * t) ** .8 : 0;
    const start = i ? MID : BACK, end = last ? EDGE : MID;
    row = start + (end - start) * swing(t) + air;
    if (last) sat = swing(span(t, .65, 1));
  }
  if (k >= RISE) {
    sat = 1 - ease(k, RISE, TIPTOE);
    row = EDGE + (MID - EDGE) * ease(k, RISE, TIPTOE);
  }
  if (k >= TIPTOE) {
    const t = span(k, TIPTOE, HOME);
    c = column(4) * (1 - swing(t) * .5 - Math.min(1, t) * .5);
    row = MID + (BACK - MID) * ease(k, TIPTOE + 12, HOME);
  }
  return { c: Math.round(c), row: Math.round(row), air, sat };
}

/** How many rows a stripe's front is pushed down (or, below 0, has sprung up). */
function dip(n: number, k: number): number {
  const after = (born: number, rows: number[], each = 2) => (k < born ? 0 : rows[Math.floor((k - born) / each)] ?? 0);
  let d = 0;
  // Trying it first, with two small bends of the knees.
  if (n === 0) d += after(6, [1, 1, 0], 2) + after(13, [1, 2, 2]) + after(19, [-1, -1]);
  HOPS.forEach((h, i) => {
    if (n !== h.b) return;
    const deep = i < 2 ? [2, 3, 2, 1] : [2, 3, 3, 2, 1];
    d += after(h.to - 1, i === 3 ? [2, 4, 3, 2, 1, 0, -1, -1, 0, 1] : [...deep, -1, -1, 0]);
  });
  if (n === 5) for (const at of PATS) d += after(at + 2, [1, 2, 1], 2);
  // Under their toes on the way back.
  if (within(k, TIPTOE, HOME - 6) && n === Math.round(place(k).c * 7 / 44) && k % 12 < 6) d += 1;
  return d;
}

/** The blink of eyes: awake now and then, and shut for the dreamy part of the high hops and for the pats. */
const shut = (k: number) => [3, 4, 40, 41, 172, 173, 250, 251, 294, 295].includes(k) || within(k, 56, 66) || within(k, 87, 110) || within(k, 133, 168) || within(k, 207, 226);

const both = (out: number, forward: number, up: number): Arm[] => [[-1, out, forward, up], [1, out, forward, up]];

/** Takes their own shadow away (it would fall past the awning; theirs on the cloth is drawn below), and, as they sit
 *  down, lowers them until the underside of their body rests on the row they are at, their legs away: the swinging ones
 *  below are drawn with the awning. Every kind's legs are of another length. */
const aloft = (sat: number): Hold => (s, p) => {
  s.floor = [9, 9, 9, 9];
  if (!sat) return;
  const legs = s.list.filter((q) => q.lo[2] < .2), black = String(legs[0]?.colour);
  const under = Math.min(...s.list.filter((q) => !legs.includes(q) && String(q.colour) !== black).map((q) => q.lo[1] + q.lo[2]));
  if (sat > .5) s.list = s.list.filter((q) => !legs.includes(q));
  p.pose.hop = -sat * under;
};

function pose(_seat: number, k: number): Pose {
  const at = place(k), blink = shut(k);
  const d = dip(Math.round(at.c * 7 / 44), k);
  // Rows they stand lower with the cloth, when not in the air.
  const row = at.row - (at.air > 1 ? 0 : Math.max(-1, d));
  const where: Pose = { dx: at.c / 10, dy: row * ROW - SEAT, hold: aloft(at.sat), blink };
  if (k < HOPS[0].from) {
    const look = within(k, 4, 12);
    return { ...where, lean: look ? .07 * Math.sin(Math.PI * span(k, 4, 12)) : 0, arms: k >= 12 ? both(.2, -.15, -.25) : [] };
  }
  const hop = HOPS.findIndex((h) => within(k, h.from, h.to));
  if (hop >= 0) {
    const h = HOPS[hop], t = span(k, h.from, h.to), open = Math.sin(Math.PI * t);
    // The third goes round once, slowly, the long way.
    const face = hop === 2 && within(t, .18, .84) ? ((1 + Math.floor((t - .18) / .22)) % 4) as Face : 0;
    const lean = hop === 3 ? .1 * Math.sin(2 * Math.PI * t) * (1 - at.sat) : hop === 1 ? .05 * open : 0;
    // Arms drifting up and out, more each time.
    return { ...where, face, lean, arms: both(.22 + .2 * open, 0, -.22 + (.2 + .12 * hop) * open) };
  }
  if (k < SAT) return { ...where, arms: both(.3, 0, -.18) };
  if (k < RISE) {
    // Sat, pleased; a lean toward the next stripe, and three kind pats.
    const patting = within(k, 192, 228), down = PATS.some((p) => within(k, p + 2, p + 8));
    const arms: Arm[] = patting ? [[-1, .12, 0, -.32], [1, .42, .04, down ? -.3 : -.12]] : both(.2, 0, -.3);
    const lean = patting ? .09 * ease(k, 192, 198) * (1 - ease(k, 222, 228)) : .04 * Math.sin((k - SAT) / 7) * (1 - ease(k, 180, 192));
    return { ...where, lean, arms };
  }
  if (k < TIPTOE) return { ...where, arms: both(.3, 0, -.15) };
  if (k < HOME) {
    // On tiptoe: slow high steps, arms out to balance.
    const step = Math.floor((k - TIPTOE) / 6) % 4, sway = Math.sin((k - TIPTOE) / 6) * .05;
    return { ...where, face: 3, step, lean: sway, dy: where.dy! + (step % 2 ? ROW : 0), arms: both(.4, 0, -.08 + sway) };
  }
  return { dx: 0, dy: 0, hold: aloft(0), face: 0, blink };
}

// ---- The awning, over itself, with their shadow and their dangling legs. ----

/** The stand's origin: 22 columns left of the building's middle (the seat's), and this many rows up from its foot, well
 *  behind them so that they are drawn over it. */
const UP = 40;
const AT = UP * ROW - 2.7;
/** awning.png's columns for a stripe n from the seat's: red and white by turns, from 44 left of the building's middle. */
const edge = (n: number) => -44 + Math.round((n + 3) * 44 / 7) + 22;
/** A stripe's cloth (rows 19 to 13), its hem (row 12), the shadow of one on it, and the wall behind the hem. */
const RED = { cloth: "#e16052", hem: "#6f0f32", dark: "#b9465a" }, WHITE = { cloth: "#faf3e0", hem: "#8b7cac", dark: "#d5c8c4" };
const WALL = "#2f4f98", SHOE = "#2b2140";
const stripe = (n: number) => ((n + 3) % 2 ? WHITE : RED);
const dot = (c: number, r: number, colour: string) => px(c, r - UP, colour);

/** Which stripe, from the seat's, column c is in. */
function stripeAt(c: number) {
  let n = -3;
  while (n < 10 && c >= edge(n + 1)) n++;
  return n;
}
/** How far down column c of the awning is: a stripe's ends a row less than its middle. */
function sag(c: number, k: number): number {
  const n = stripeAt(c), d = dip(n, k), end = c === edge(n) || c === edge(n + 1) - 1;
  return d > 1 && end ? d - 1 : d;
}

function awning(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  for (let n = -1; n <= 6; n++) {
    if (!dip(n, k)) continue;
    for (let c = edge(n); c < edge(n + 1); c++) {
      const d = sag(c, k), ink = stripe(n);
      if (!d) continue;
      // The back is fast to the wall: the cloth stretches from there down to the hem.
      for (let r = 12 - d; r < 20; r++) dots.push(dot(c, r, r === 12 - d ? ink.hem : ink.cloth));
      for (let r = 12; r < 12 - d; r++) dots.push(dot(c, r, WALL));
      // A crease where it is deepest, at the sides of the hollow.
      if (d > 1 && (c === edge(n) || c === edge(n + 1) - 1)) for (let r = 13 - d; r < 16; r++) dots.push(dot(c, r, ink.dark));
    }
  }
  const at = place(k);
  // Their shadow on the cloth, smaller the higher they are.
  if (at.sat < .5) {
    const half = at.air > 12 ? 2 : at.air > 5 ? 3 : 4, foot = at.air > 1 ? Math.round(at.row - at.air) : at.row;
    for (let c = at.c - half + 1; c <= at.c + half; c++) {
      const here = stripeAt(c);
      const r = Math.min(BACK, foot - (at.air > 1 ? 0 : Math.max(-1, dip(here, k))));
      dots.push(dot(c, r, stripe(here).dark));
    }
  }
  return dots;
}

/** Legs over the edge, swinging one after the other: forward, toward us, is lower and a little out. */
function legs(_s: Solids, k: number): Dot[] {
  const at = place(k);
  if (at.sat < .5) return [];
  const top = at.row - Math.max(-1, dip(4, k)), grown = k < RISE ? at.sat : 0;
  const still = k < SAT + 8 || within(k, 184, 196) ? 0 : 1;
  return [-1, 1].flatMap((q) => {
    const swung = still * Math.sin((k - SAT - 8) / 5 + (q < 0 ? 0 : Math.PI));
    const long = Math.max(2, Math.round((grown < .8 && k >= RISE ? 2 : 4) + 1.4 * swung)), out = swung > .5 ? q : 0;
    const x = at.c + (q < 0 ? -3 : 1), dots: Dot[] = [];
    for (let i = 1; i <= long; i++) for (const w of [0, 1]) dots.push(dot(x + w + (i > long / 2 ? out : 0), top - i, SHOE));
    // The shoe, rounded, its toe turned out, with a shine on it.
    for (const i of [0, 1, q < 0 ? -1 : 2]) dots.push(dot(x + out + i, top - long - 1, SHOE), dot(x + out + i, top - long - 2, SHOE));
    dots.push(dot(x + out + (q < 0 ? 0 : 1), top - long - 1, "#8b7cac"));
    return dots;
  });
}

/** Little stars left hanging where the high hops went. */
function dreams(_s: Solids, k: number): Dot[] {
  return [[92, 9, 46], [100, 22, 38], [138, 14, 52], [146, 30, 47], [154, 17, 40]].flatMap(([born, c, r]) => {
    const age = k - born;
    if (age < 0 || age >= 24) return [];
    const row = r - Math.floor(age / 8), arms = age >= 6 && age < 18;
    return [dot(c, row, "#ffffff"), ...(arms ? [[-1, 0], [1, 0], [0, -1], [0, 1]].map(([i, j]) => dot(c + i, row + j, "#f9cc69")) : [])];
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 as Face }],
  least: 1,
  pose,
  stand: [{ x: 0, y: AT + .2, needs: "awning", draw: awning }, { x: 0, y: AT + .2, draw: dreams }, { x: 0, y: AT + .19, draw: legs }],
} satisfies Act;
