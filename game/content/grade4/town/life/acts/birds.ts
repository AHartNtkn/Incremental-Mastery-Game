/** Feeding paper birds. A few crumbs from a paper bag, small origami birds hopping up to peck, and the bravest one all the
 *  way onto a hand held very still. A friend hardly dares breathe: a bird has chosen its head. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Face, Hold, Pose, Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, px, round, stamp } from "../../../../../src/life/pixels";

const LOOP = 96;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -1.6, y: 0, face: 1 }, { x: 2.5, y: .25, face: 0 }];
const SAT = .26;   // the height of the box sat on
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const within = (k: number, list: [number, number][]) => list.some(([a, b]) => a <= k && k < b);

// ---- the birds, folded from a square each, seen from the side and looking right:
// h the lit paper, w the folded wing, s the shaded underside, t the tail's point, e eye, k beak, f feet.
type Shape = "stand" | "peck" | "tilt" | "up" | "down";
const SHAPES: Record<Shape, string[]> = {
  stand: ["t...hh.",
          "tt..hek",
          ".thhhh.",
          ".swwhs.",
          "..sws..",
          "...f.f."],
  peck:  ["t......",
          "tt.....",
          ".thhh..",
          ".swwhh.",
          "..swheh",
          "...f.fk"],
  tilt:  ["t...h.k",
          "tt..hh.",
          ".thheh.",
          ".swwhs.",
          "..sws..",
          "...f.f."],
  up:    ["..w....",
          "..ww.hh",
          "t.wwhek",
          "tthwwh.",
          "..sss..",
          "......."],
  down:  ["....hh.",
          "tt..hek",
          ".thhhh.",
          "..wwws.",
          "..ww...",
          "..w...."],
};
type Paper = { h: string; w: string; s: string; t: string };
const WHITE: Paper = { h: "#fffaf0", w: "#c8c1c8", s: "#8b7cac", t: "#fffaf0" };
const BLUE: Paper = { h: "#c4e2f4", w: "#7bb4e0", s: "#3e609d", t: "#c4e2f4" };
const YELLOW: Paper = { h: "#ffeea2", w: "#f4b93c", s: "#b0682c", t: "#ffeea2" };
const PINK: Paper = { h: "#ffd0d4", w: "#e98a9c", s: "#9e3f68", t: "#ffd0d4" };

/** A bird with its feet at column c and row r of a picture, `lifted` by so much by whoever draws it. A little ball hidden
 *  inside it gives it its shadow. */
function bird(s: Solids, c: number, r: number, y: number, shape: Shape, right: boolean, paper: Paper, lifted = 0): Dot[] {
  const rows = right ? SHAPES[shape] : SHAPES[shape].map((row) => [...row].reverse().join(""));
  s.ball(paper.w, (c + .5) / 10, y, (r + 2.6) / 10 / C45 - y - lifted, .13);
  return stamp(rows, { ...paper, e: "#2b2140", k: "#e8782c", f: "#7c4d2e" }, c - 3, r + 5, y)
    .map(([a, b, z, colour]): Dot => [a, b, z - lifted, colour]);
}

// ---- where the birds on the ground go
type Hop = [at: number, x: number, y: number];
const HOP = 5;
/** Its place at frame k, how high it is, whether it goes right: short hops between pauses, round the loop. */
function path(hops: Hop[], k: number) {
  const last = hops[hops.length - 1];
  let x = last[1], y = last[2], up = 0, right = false;
  for (const [at, tx, ty] of hops) {
    if (k < at) break;
    const a = Math.min(1, (k - at) / HOP);
    right = tx > x;
    x += (tx - x) * a; y += (ty - y) * a;
    up = a < 1 ? Math.sin(Math.PI * a) : 0;
  }
  return { x, y, up, right };
}
type Ground = { paper: Paper; hops: Hop[]; pecks: [number, number][]; tilts: [number, number][]; faces: (k: number) => boolean };
const GROUND: Ground[] = [
  { paper: BLUE, hops: [[14, .55, -1.35], [21, .15, -1.35], [62, .6, -1.45], [69, 1.05, -1.35]],
    pecks: [[28, 32], [36, 40], [50, 54]], tilts: [[56, 62], [80, 92]], faces: (k) => k >= 62 && k < 88 },
  { paper: PINK, hops: [[24, .75, .75], [31, .35, .6], [72, .8, .8], [79, 1.15, .75]],
    pecks: [[40, 44], [46, 50], [66, 70]], tilts: [[6, 18], [54, 62], [86, 94]], faces: (k) => k >= 72 || k < 2 },
];
const onGround = (g: Ground) => ({
  x: (k: number) => path(g.hops, k).x,
  y: (k: number) => path(g.hops, k).y,
  draw: (s: Solids, k: number): Dot[] => {
    const at = path(g.hops, k), moving = at.up > 0;
    const shape: Shape = moving ? "stand" : within(k, g.pecks) ? "peck" : within(k, g.tilts) ? "tilt" : "stand";
    return bird(s, 0, round(2.5 * at.up), 0, shape, moving ? at.right : g.faces(k), g.paper);
  },
});

// ---- crumbs: [leaves the hand, x, y where it lands, when it is eaten]
const CRUMBS: [number, number, number, number][] = [[5, -.25, -1.35, 30], [6, -.45, -1.45, 38], [7, .0, .55, 42], [8, -.25, .45, 48],
  [9, -.45, -.35, 27], [7, -.7, -.55, 90], [6, .2, -.75, 90]];
const FLIGHT = 9;
function crumbs(k: number, hand: [number, number], seat: { x: number }): Dot[] {
  const m: Dot[] = [];
  for (const [at, x, y, eaten] of CRUMBS) {
    const a = (k - at) / FLIGHT;
    if (a < 0 || k >= eaten) continue;
    const c1 = round((x - seat.x) * 10), r1 = Math.floor(y * C45 * 10), t = Math.min(1, a);
    const c = round(hand[0] + (c1 - hand[0]) * t), r = round(hand[1] + (r1 - hand[1]) * t + 3 * Math.sin(Math.PI * t));
    const d = a < 1 ? -.6 : y;
    m.push(px(c, r, "#fff3cc", d), px(c + 1, r, "#a57c5f", d));
  }
  return m.map(([a, b, z, colour]): Dot => [a, b, z - SAT, colour]);
}

// ---- the brave one: comes up in three hops, flies onto the hand, stays, and flutters back
const HOME: [number, number] = [.55, -.2];
const BRAVE: Hop[] = [[20, .25, -.2], [27, -.05, -.2], [34, -.3, -.2]];
const UP = 42, ON = 52, OFF = 74, DOWN = 86;
const aloft = (k: number) => k >= UP && k < DOWN;
/** On the ground, its place at frame k. */
const walking = (k: number) => (k >= DOWN || k < BRAVE[0][0] ? { x: HOME[0], y: HOME[1], up: 0 } : path([[0, ...HOME], ...BRAVE], k));
const braveOnGround = {
  x: (k: number) => walking(k).x,
  y: (k: number) => walking(k).y,
  draw: (s: Solids, k: number): Dot[] => {
    if (aloft(k)) return [];
    const at = walking(k);
    const shape: Shape = at.up > 0 ? "stand" : within(k, [[12, 16], [88, 92]]) ? "peck" : within(k, [[39, 42], [2, 10]]) ? "tilt" : "stand";
    return bird(s, 0, round(2.5 * at.up), 0, shape, false, WHITE);
  },
};
function braveAloft(s: Solids, k: number, hand: [number, number], seat: { x: number; y: number }): Dot[] {
  if (!aloft(k)) return [];
  const column = (x: number) => round((x - seat.x) * 10), row = (y: number) => Math.floor((y - seat.y) * C45 * 10);
  const perch: [number, number] = [hand[0] + 2, hand[1] + 1];
  if (k >= ON && k < OFF) {
    const shape: Shape = within(k, [[56, 62], [68, 72]]) ? "tilt" : within(k, [[64, 67]]) ? "peck" : "stand";
    return bird(s, perch[0], perch[1], -.6, shape, false, WHITE, SAT);
  }
  const out = k >= OFF, a = smooth(out ? span(k, OFF, DOWN) : span(k, UP, ON));
  const last = BRAVE[BRAVE.length - 1];
  const from: [number, number] = out ? perch : [column(last[1]), row(last[2])], to: [number, number] = out ? [column(HOME[0]), row(HOME[1])] : perch;
  const c = round(from[0] + (to[0] - from[0]) * a), r = round(from[1] + (to[1] - from[1]) * a + 4 * Math.sin(Math.PI * a));
  return bird(s, c, r, -.5, Math.floor(k / 3) % 2 ? "up" : "down", out, WHITE, SAT);
}

// ---- the one feeding
/** How far the hand is: [forward, up]. It turns slowly out with the crumbs, is held out flat and still for the bird,
 *  and goes back to the bag for more. */
const REACH: [number, number, number][] = [[0, .22, .06], [10, .48, .18], [18, .45, .06], [32, .52, .18], [78, .52, .18], [88, .06, .04], [96, .22, .06]];
function reach(k: number): [number, number] {
  const i = REACH.findIndex(([at]) => at > k), [a, f0, u0] = REACH[i - 1], [b, f1, u1] = REACH[i], t = ease(k, a, b);
  return [f0 + (f1 - f0) * t, u0 + (u1 - u0) * t];
}

/** A paper bag with a crimped top and a red band, pixel by pixel: in front of the arm, so the hand can dip into it. */
const BAG = [".o..o.",
             "olooLo",
             "ollllo",
             "orrrRo",
             "obbbdo",
             "obbbdo",
             ".oooo."];
const KRAFT = { l: "#f4e3bd", L: "#e4bd83", b: "#d7ae76", d: "#a57c5f", r: "#e16052", R: "#9e3443", o: "#5e3b32" };

const feeding = (k: number, thing?: Thing): Hold => (s, p, hands) => {
  const [hx, hy, hz] = hands[0], x = hands[1][0] - p.at(0)[0] - .22;
  const m: Dot[] = [];
  s.ball("black", hx, hy, hz, .11); s.ball("black", hx + .1, hy, hz, .09);   // an open palm
  const hand: [number, number] = [Math.floor(hx * 10), Math.floor((hy + hz + SAT) * C45 * 10) + 1];
  // The far hand has it in the lap.
  if (thing) m.push(...(thing(s, x + .12, -.48, .2, k) ?? []));
  else m.push(...stamp(BAG, KRAFT, Math.floor(x * 10), 6, -.2).map(([a, b, z, colour]): Dot => [a, b, z - SAT, colour]));
  m.push(...crumbs(k, hand, SEATS[0]), ...braveAloft(s, k, hand, SEATS[0]));
  return m;
};

// ---- the friend
/** A bird on top of whoever this is: in the middle of whatever reaches highest. */
const perched = (k: number): Hold => (s) => {
  const body = s.list.filter((q) => q.hi[0] - q.lo[0] > .155);   // not the arms
  const top = Math.max(...body.map((q) => q.hi[2])), high = body.filter((q) => q.hi[2] > top - .2);
  const x = high.reduce((sum, q) => sum + (q.lo[0] + q.hi[0]) / 2, 0) / high.length;
  const y = high.reduce((sum, q) => sum + (q.lo[1] + q.hi[1]) / 2, 0) / high.length;
  const shuffle = within(k, [[48, 51], [80, 83]]) ? 1 : 0;   // it hops round to look the other way
  const shape: Shape = within(k, [[20, 28], [58, 66]]) ? "tilt" : within(k, [[88, 92]]) ? "peck" : "stand";
  return bird(s, round(x * 10), Math.floor((y + top) * C45 * 10) - 1 + shuffle, y - .2, shape, k >= 50 && k < 82, YELLOW);
};

function pose(i: number, k: number, thing?: Thing): Pose {
  k = mod(k, LOOP);
  if (i === 0) {
    const [forward, up] = reach(k);
    return { sit: true, hop: SAT, blink: [24, 25, 58, 59, 60, 92, 93].includes(k),
      arms: [[-1, 0, forward, up], [1, -.2, .05, -.14]], hold: feeding(k, thing) };
  }
  // Holds its breath, a hand stopped half way. Only its eyes move; the hand creeps up once, and thinks better of it.
  const creep = ease(k, 60, 70) - ease(k, 80, 84);
  return { arms: [[-1, .3, .02, .2 + .12 * creep]], hold: perched(k),
    blink: [22, 23, 52, 53, 56, 57, 84, 85].includes(k) };
}

/** A low wooden crate to sit on. */
function box(s: Solids) {
  s.box("wood", 0, -.42, 0, 1.3, .84, SAT);
  for (const q of [-.6, .6]) s.box("darkwood", q, -.45, 0, .14, .9, SAT + .02);
}

export default {
  loop: LOOP,
  when: ["morning", "lunch"],
  seats: SEATS,
  least: 1,
  pose,
  stand: [{ x: SEATS[0].x + .1, y: .03, draw: box }, braveOnGround, ...GROUND.map(onGround)],
} satisfies Act;
