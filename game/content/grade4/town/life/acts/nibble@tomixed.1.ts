/** A small moment in the giant mug: a marshmallow raft of one's own bobs up, they climb aboard, look round and take a
 *  little bite. Another. Another, sitting lower each time, until one crumb is left, and then none: a surprised look at
 *  us, and down they go until only the eyes are left, blinking. A bubble. Then they lick their lips. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 276;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v = mix(points[i - 1][1], points[i][1], ease(k, points[i - 1][0], points[i][0]));
  return v;
};

// Pictures of mine are placed on tomixed.1's own pixels: both stands have their origin at column 98, row 108 of
// ladder-mug.png (building x -4.2, seat 0 being at -4.25, -.3, 1.73), so `c` is that column less 98 and `r` is 107
// less that row.
const STAND_X = .05, FRONT = -1.43, BACK_Y = FRONT + 20 * .1 / C45;
/** The raft's middle column, and the row of the cocoa it floats in (rows of ladder-mug.png). */
const RAFT = 102, WATER = 96;

/** The frames at which things happen: the raft comes up, they board, three bites, the last crumb, down they go. */
const RISE = 6, BOARD = 20, ABOARD = 34, BITES = [54, 78, 102], CRUMB = 122, GONE = 137, SINK = 160, UNDER = 188, BUBBLE = 204, LICK = 230, HOME = 250;

/** How tall the raft stands out of the cocoa, in pixels. */
const tall = (k: number) => path(k, [[RISE, 0], [RISE + 12, 6], [ABOARD - 2, 6], [ABOARD + 4, 5.4], [BITES[0] + 10, 5.4], [BITES[0] + 18, 4.5], [BITES[1] + 10, 4.5], [BITES[1] + 18, 3.4], [BITES[2] + 10, 3.4], [BITES[2] + 18, 1]]) + (k > ABOARD && k < CRUMB && mod(k, 26) < 13 ? .35 : 0);
/** The row of their waterline, as `dy`: the line they are cut off at is just under picture row `row`. */
const at = (row: number) => (108 - row - 1) * .1 / C45 - 1.43;
const onRaft = (k: number): [number, number] => [(RAFT - 98) / 10, at(WATER - Math.round(tall(Math.min(k, CRUMB))))];
const place = (k: number): [number, number] => {
  const [x, y] = onRaft(k);
  if (k < BOARD) return [0, 0];
  if (k < ABOARD) { const t = ease(k, BOARD, ABOARD); return [x * t, y * t]; }
  if (k < SINK) return [x, y];
  if (k < HOME) { const t = ease(k, SINK, UNDER); return [x, mix(y, at(WATER), t)]; }
  const t = ease(k, HOME, LOOP - 8);
  return [x * (1 - t), mix(at(WATER), 0, t)];
};

// ---- Them. ----

/** Sunk by this much always, and raised again by `hop`, which knows their height (the line is asked for before). */
const S = 1.6;
type Where = "waist" | "sit" | "eyes" | "lips";
/** How far below the line their feet are, for each way of being there. Sitting, the legs are tucked out of sight, but
 *  those whose eyes are low are held up a little, so that there is room for a mouth under them. */
const depth = (where: Where, bottom: number, eyes: number, front: number) => {
  const sit = Math.min(bottom + .04, eyes - front - .46);
  return where === "sit" ? sit : where === "waist" ? sit + Math.max(0, Math.min(.4, (eyes - front - .2 - sit) * .6)) : Math.max(sit, eyes - front - (where === "eyes" ? .12 : .52));
};

const person = (k: number): Hold => (s, p, hands) => {
  const body = s.list.filter((q) => q.colour !== "#38343f");
  const bottom = Math.min(...body.map((q) => q.lo[2])), top = Math.max(...body.map((q) => q.hi[2]));
  const front = -Math.min(...body.map((q) => q.lo[1])), eyes = p.eyeline ?? top - .5;
  const d = (w: Where) => depth(w, bottom, eyes, front);
  let deep: number;
  if (k < BOARD) deep = d("waist");
  else if (k < ABOARD) deep = mix(d("waist"), d("sit"), ease(k, BOARD, ABOARD)) - .5 * Math.sin(Math.PI * span(k, BOARD, ABOARD));
  else if (k < SINK) deep = d("sit");
  else if (k < LICK - 6) deep = mix(d("sit"), d("eyes"), ease(k, SINK, UNDER)) + .05 * Math.sin((k - UNDER) / 6) * span(k, UNDER, UNDER + 8);
  else if (k < HOME) deep = mix(d("eyes"), d("lips"), ease(k, LICK - 6, LICK + 2));
  else deep = mix(d("lips"), d("waist"), ease(k, HOME, LOOP - 8));
  p.pose.hop = S - deep;

  const dots: Dot[] = [], y = -front - .06;
  /** Pixels about a point of their own, in pictures' columns and rows from it. */
  const bits = (x: number, z: number, list: [number, number, string][]) => { for (const [c, r, colour] of list) dots.push([x + c * .1, y, z + r * .1 / C45, colour]); };
  const mouth = eyes - .3, mx = p.face === 0 ? 0 : p.fx * front * .6;
  // The piece in their hand, on its way to their mouth.
  const held = BITES.some((b) => k >= b + 3 && k < b + 13) || (k >= CRUMB + 3 && k < CRUMB + 12);
  if (held) {
    const h = hands[BITES[1] <= k && k < BITES[1] + 16 ? 0 : hands.length - 1];
    if (h) for (let c = -2; c <= 2; c++) for (let r = -1; r <= 2; r++) {
      const corner = Math.abs(c) === 2 && (r === -1 || r === 2), rim = Math.abs(c) === 2 || r === -1 || r === 2;
      if (!corner) dots.push([h[0] + c * .1, y - .1, h[2] + r * .1 / C45, rim ? "#8b7cac" : "#faf3e0"]);
    }
  }
  // Chewing: a little mouth, open and shut.
  if (p.face !== 2 && (BITES.some((b) => k >= b + 13 && k < b + 23) || (k >= CRUMB + 12 && k < GONE)) && mod(k, 4) < 2) bits(mx, mouth, [[-1, 0, "#4e2c2f"], [0, 0, "#4e2c2f"]]);
  // Oh! A round mouth, and three startled strokes over their head.
  if (k >= GONE + 4 && k < SINK + 8) {
    bits(0, mouth, [[-1, 0, "#2b2140"], [0, 0, "#2b2140"], [-1, -1, "#7c2938"], [0, -1, "#7c2938"]]);
    if (k < SINK - 4) for (const [c, r] of [[-5, 1], [-6, 2], [0, 2], [0, 3], [4, 1], [5, 2]]) dots.push([c * .1, y, top + .1 + r * .1 / C45, "#4e2c2f"]);
  }
  // Licking their lips, one side to the other and back.
  if (k >= LICK && k < HOME - 2) {
    const c = Math.round(2 * Math.sin((k - LICK) / 2.6));
    bits(0, mouth, [[-2, 0, "#4e2c2f"], [-1, 0, "#4e2c2f"], [0, 0, "#4e2c2f"], [1, 0, "#4e2c2f"], [c - 1, -1, "#eeada4"], [c, -1, "#e16052"], [c, 0, "#eeada4"]]);
  }
  return dots;
};

function pose(_i: number, k: number): Pose {
  const [dx, dy] = place(k), p: Pose = { dx, dy, sunk: S, hold: person(k) };
  const down: Arm[] = [], both = (out: number, up: number, f = .1): Arm[] => [[-1, out, f, up], [1, out, f, up]];
  p.blink = [12, 13, 44, 45, 150, 151, 195, 196, 197, 214, 215, 222, 223].includes(k);
  if (k < BOARD) return { ...p, face: (k < 10 ? 0 : 1) as Face };
  if (k < ABOARD) return { ...p, face: 1, arms: both(.38, .25) };
  // A look one way and the other: nobody about?
  if (k < BITES[0]) return { ...p, face: k >= 38 && k < 45 ? 3 : k >= 45 && k < 52 ? 1 : 0, arms: down };
  for (const [n, b] of BITES.entries()) if (k >= b && k < b + 24) {
    const q = n === 1 ? -1 : 1;
    const arm: Arm = k < b + 3 ? [q, .34, .1, -.34] : k < b + 8 ? [q, .34, .12, -.2] : [q, -.12, .26, .02];
    return { ...p, face: 0, arms: k < b + 14 ? [arm] : down, blink: k >= b + 14 && k < b + 22, lean: k >= b + 13 ? .04 * Math.sin((k - b) / 1.6) : 0 };
  }
  if (k < CRUMB) return { ...p, face: 0, lean: .02 * Math.sin(k / 7) };
  // The last crumb, considered, and popped in.
  if (k < CRUMB + 3) return { ...p, face: 0, arms: [[1, .34, .1, -.3]] };
  if (k < CRUMB + 12) return { ...p, face: 0, arms: [k < CRUMB + 8 ? [1, .18, .25, .08] : [1, -.12, .26, .02]] };
  if (k < GONE + 4) return { ...p, face: 0, blink: true };
  if (k < SINK) return { ...p, face: 0, arms: k > GONE + 10 ? both(.3, .08) : down };
  if (k < UNDER) return { ...p, face: 0, arms: both(.36, mix(.1, .42, ease(k, SINK, SINK + 12))) };
  if (k < HOME) return { ...p, face: 0 };
  return { ...p, face: (k < LOOP - 8 ? 3 : 0) as Face };
}

// ---- The raft. ----

const INK = "#8b7cac", TOOTH = "#5e448b", TOP = "#faf3e0", SIDE = "#c8c1c8", SHADE = "#b4abc2", CUT = "#e9dabc";
/** A bite: round mouthfuls taken out, each [column from the middle, row from the top's middle, radius]. */
type Bite = [number, number, number][];
const RIGHT: Bite = [[10.5, 0, 4.6], [7.6, 3.6, 1.9], [7.6, -3.8, 1.9]], LEFT: Bite = [[-10.5, -1, 4.6], [-7.6, 2.8, 1.9], [-7.6, -4.6, 1.9]], AGAIN: Bite = [[8, -5, 4], [6.4, 2, 2.6]];

function raft(_s: Solids, k: number): Dot[] | void {
  if (k < RISE || k >= CRUMB + 3) return;
  const h = Math.max(1, Math.round(tall(k))), taken = BITES.filter((b) => k >= b + 3).length;
  const grown = ease(k, RISE, RISE + 8), R = [9.3, 9.3, 9, 4][taken] * (.5 + .5 * grown), deepR = [4.4, 4.4, 4.2, 2.4][taken] * (.5 + .5 * grown);
  const bites = [RIGHT, LEFT, AGAIN].slice(0, Math.min(taken, 2)).flat();
  if (taken === 3) bites.push([4, 0, 2], [-4.5, -1, 2]);
  const oval = (c: number, r: number) => (c / R) ** 2 + (r / deepR) ** 2 <= 1.04;
  /** Column and row from the middle of its top. */
  const bitten = (c: number, r: number) => bites.some(([x, y, q]) => (c - x) ** 2 + (r - y) ** 2 < q * q);
  const solid = (c: number, r: number) => r >= -h - deepR - 1 && !bitten(c, r) && (oval(c, r) || Array.from({ length: h }, (_, i) => oval(c, r + i + 1)).some(Boolean));
  const dots: Dot[] = [], base = 107 - WATER + h - 20;   // (this stand's origin is 20 rows higher up)
  for (let r = Math.ceil(deepR); r >= -h - Math.ceil(deepR); r--) for (let c = -10; c <= 10; c++) {
    if (!solid(c, r)) continue;
    const edge = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => !solid(c + a, r + b));
    const raw = [[2, 0], [-2, 0], [0, 2], [0, -2], [1, 1], [-1, 1], [1, -1], [-1, -1]].some(([a, b]) => bitten(c + a, r + b));
    const colour = edge ? (raw ? TOOTH : INK) : raw ? CUT : oval(c, r) ? (oval(c, r - 1) ? TOP : SHADE) : c > R * .45 ? SHADE : SIDE;
    dots.push(px(RAFT - 98 + c, base + r, colour));
  }
  return dots;
}

// ---- The cocoa about them, the crumbs, the bubble; and the mug's near side in front. ----

// Copied pixel for pixel from ladder-mug.png, columns 99 to 113, rows 98 to 109: the ladder's two rails, and the near rim.
const NEAR = [
  "..AA......AA...",
  "..BA......AA...",
  "..AA......AA...",
  "..AA......AA...",
  "..CC......CC...",
  "..DD......DD...",
  "EEDDEFFFGGDDHHH",
  "IFJJKLLLGGJDHHH",
  "GGJJJJJJJJJDHHM",
  "LLJJJJJJJDJDHMN",
  "LLJJHOOOHHJDMMM",
  "LLJJPJBBPBJDMMH",
];
const COLOURS = { A: "#6f0f32", B: "#e16052", C: "#7c2938", D: "#4e0632", E: "#a57c5f", F: "#5e3b32", G: "#faf3e0", H: "#b4abc2", I: "#724f40", J: "#9e3443", K: "#3a2532", L: "#e6e3e3", M: "#1e3986", N: "#130063", O: "#c8c1c8", P: "#83364f" };

const FOAM = "#c39d63", PALE = "#b09078";
function front(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [], c0 = RAFT - 98, row = 107 - WATER;
  /** A dot of the cocoa's surface, column and row from a middle, only where there is cocoa. */
  const wet = (c: number, r: number, mc: number, colour: string) => { const x = 98 + mc + c, y = 107 - (row + r); if (((x - 101.3) / 11) ** 2 + ((y - 97.5) / 8) ** 2 < 1) dots.push(px(mc + c, row + r, colour)); };
  const ring = (mc: number, r: number, t: number) => {
    if (t <= 0 || t >= 1) return;
    const w = 5 + 6 * t;
    for (let i = 0; i < 22; i++) if (t < .6 || i % 2) { const a = (i / 22) * 2 * Math.PI, sn = Math.sin(a); if (sn < .3) wet(Math.round(w * Math.cos(a)), r + Math.round(w * .45 * sn), mc, t < .5 ? FOAM : PALE); }
  };
  // Where the raft comes up, where they climb on, and where they go under.
  ring(c0, -2, span(k, RISE, RISE + 18));
  ring(c0, -3, span(k, ABOARD - 2, ABOARD + 18));
  for (const from of [SINK + 14, SINK + 28, BUBBLE + 14]) ring(c0, 0, span(k, from, from + 22));
  // A line of foam where they are cut off.
  if (k >= UNDER - 6 && k < HOME) for (let c = -5; c <= 5; c++) if ((c + Math.floor(k / 8)) % 4) wet(c, -1, c0, Math.abs(c) > 3 ? PALE : FOAM);
  // Crumbs falling from each bite.
  for (const [n, b] of BITES.entries()) { const t = span(k, b + 3, b + 12); if (t > 0 && t < 1) for (const [i, d] of [0, 2, 3].entries()) dots.push(px(c0 + (n === 1 ? -1 : 1) * (8 + d), row + 3 - Math.round(7 * t * t) + i, i ? TOP : SIDE)); }
  // One bubble, up beside them, and pop.
  if (k >= BUBBLE && k < BUBBLE + 18) {
    const up = row + 1 + Math.round(5 * ease(k, BUBBLE, BUBBLE + 14));
    dots.push(...(k < BUBBLE + 5 ? stamp([".oo.", "owbo", ".oo."], { o: "#e9dabc", w: "#faf3e0", b: "#a57c5f" }, c0 + 5, up)
      : k < BUBBLE + 14 ? stamp([".ooo.", "owbbo", "obbbo", "obbbo", ".ooo."], { o: "#e9dabc", w: "#faf3e0", b: "#a57c5f" }, c0 + 5, up + 1)
      : stamp(["o.o.o", ".....", "o...o", ".....", "o.o.o"], { o: "#faf3e0" }, c0 + 5, up + 1)));
  }
  dots.push(...stamp(NEAR, COLOURS, 1, 9));
  return dots;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [
    { x: STAND_X, y: BACK_Y, draw: raft },
    { x: STAND_X, y: FRONT, draw: front },
  ],
} satisfies Act;
