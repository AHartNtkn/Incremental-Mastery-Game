/** Watering the Posy Window's flower box at the packing house: a tiny can, and a friend who points out each thirsty
 *  flower from nearer and nearer, until the friend's own head is the nearest thing to the spout. A pause, a puppy shake
 *  with drops flying, and then: "again!" The blooms perk up as they drink (copied from flower-window.png). */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 264;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v += (points[i][1] - v) * ease(k, points[i - 1][0], points[i][0]);
  return v;
};
const within = (k: number, spans: [number, number][]) => spans.some(([a, b]) => k >= a && k < b);

/** Where seat 0 is on the building (building.json), and the friend's seat from it. */
const AT = [3.0, -.9] as const, FRIEND = [-2.1, -.45] as const;
/** The end of the spout, on the building picture's pixels: columns right and rows up of its (0, 0, 0). */
const SPOUT = [27, 8] as const;

// The friend's way, in the building's units: far off, closer, right under the spout, and home again.
const friendX = (k: number) => path(k, [[56, .9], [74, 1.45], [100, 1.45], [118, 2.65], [240, 2.65], [260, .9]]);
const friendY = (k: number) => path(k, [[56, -1.35], [74, -1.55], [100, -1.55], [118, -1.7], [240, -1.7], [260, -1.35]]);
const walking = (k: number) => within(k, [[56, 74], [100, 118], [240, 260]]);

/** When the can tips, and where its water lands: a column of the flower box, or the friend's head. */
const POURS: [from: number, to: number, column: number | "head"][] = [[34, 52, 17], [80, 98, 21], [122, 146, "head"], [218, 236, "head"]];
const tip = (k: number) => POURS.reduce((v, [a, b]) => v + bump(k, a - 8, a, b, b + 8), 0);

// ---- The tiny can ----

/** A little yellow can, mostly light so that it shows against the teal wall and the red balls. */
const TIN = { o: "#d57c47", t: "#f9cc69", l: "#ffeea2", d: "#d57c47" };
/** Level, half tipped and pouring, the spout with its rose to the left: the art, and the pixel at the spout's end. */
const CANS: [string[], [number, number]][] = [
  [[".....ddd..",
    "....d...d.",
    "l..llllll.",
    "lo.tttttod",
    "d.ottttt.d",
    "...otttttd",
    "....ddddd."], [0, 3]],
  [["....dd....",
    "...d..d...",
    "...ll..d..",
    "..tttll.d.",
    "lootttttd.",
    "ld.tttttd.",
    "d...tddd.."], [0, 5]],
  [["....dd....",
    "...d.ld...",
    "....tll...",
    "...ttttl.d",
    "..otttttdd",
    "loo.ttttd.",
    "ld...tdd..",
    "d........."], [0, 6]]];

/** A falling drop, two pixels of blue with a glint. */
const drop = (c: number, r: number, y = 0): Dot[] => [px(c, r, "#7bb4e0", y), px(c + 1, r, "#3d6db5", y), px(c, r + 1, "#faf3e0", y)];
/** Drops on their way from the spout to (column, row), in the building's pixels. */
function stream(k: number, a: number, b: number, column: number, row: number): [number, number][] {
  const out: [number, number][] = [];
  for (let start = a; start < b - 2; start += 3) {
    const t = (k - start) / 8;
    if (t >= 0 && t < 1) out.push([Math.round(SPOUT[0] - 1 + (column - SPOUT[0] + 1) * t), Math.round(SPOUT[1] - (SPOUT[1] - row) * t ** 2)]);
  }
  return out;
}

const waterX = (k: number) => path(k, [[10, AT[0]], [26, 3.9], [242, 3.9], [258, AT[0]]]);
const waterY = (k: number) => path(k, [[10, AT[1]], [26, -.55], [242, -.55], [258, AT[1]]]);

const can = (k: number): Hold => (s, p, hands) => {
  const t = tip(k), [art, [su, sv]] = CANS[t < .3 ? 0 : t < .75 ? 1 : 2];
  // The hand here is the shoulder itself: the arm is drawn to the can's handle, wherever that is for this one.
  const x0 = Math.round(waterX(k) * 10), y0 = Math.round(waterY(k) * C45 * 10);
  const up = ease(k, 16, 30) - ease(k, 240, 254);
  const at: [number, number] = [SPOUT[0] + Math.round((1 - up) * (x0 - Math.round(AT[0] * 10) + 1)), SPOUT[1] - Math.round((1 - up) * 3)];
  const c = at[0] - su - x0, r = at[1] + sv - y0;
  const [sx, sy, sz] = hands[0], hx = (c + 9.5) / 10, hz = (r - 2.5) / 10 / C45 - sy;
  for (let i = 0; i <= 8; i++) s.ball("black", sx + (hx - sx) * i / 8, sy, sz + (hz - sz) * i / 8, .075);
  const dots = stamp(art, TIN, c, r, sy - .1);
  for (const [a, b, column] of POURS) if (column !== "head") for (const [u, v] of stream(k, a, b, column, 3)) dots.push(...drop(u - x0, v - y0, -1));
  return dots;
};

function waterer(k: number): Pose {
  const moving = within(k, [[10, 26], [242, 258]]);
  // A little chuckle while the friend shakes.
  const chuckle = within(k, [[172, 192]]) && Math.floor(k / 4) % 2 === 0;
  return {
    face: 3, dx: waterX(k) - AT[0], dy: waterY(k) - AT[1], step: moving ? Math.floor(k / 4) % 4 : undefined,
    lean: chuckle ? .05 : 0, hop: chuckle ? .08 : 0, arms: [[1, 0, 0, 0]], hold: can(k),
    blink: within(k, [[4, 6], [66, 68], [150, 153], [170, 194], [254, 256]]),
  };
}

// ---- The friend ----

/** Drops thrown off by the shake: each burst flies out both ways, up and then down. */
function spray(k: number, top: number): Dot[] {
  const out: Dot[] = [];
  for (const [n, start] of [158, 164, 170, 176, 182].entries()) {
    const t = (k - start) / 10;
    if (t < 0 || t >= 1) continue;
    for (const q of [-1, 1]) for (const [vx, vy] of [[11, 5], [8, 11], [13, -1]]) {
      const u = Math.round(q * (4 + (vx + (n % 2) * 2) * t)), v = Math.round(top * .65 + vy * t * 1.4 - 9 * t * t);
      out.push(...(t < .7 ? drop(u, v, -1) : [px(u, v, "#7bb4e0", -1)]));
    }
  }
  return out;
}
const BUBBLE = [".ooooooooo.",
                "owwwwwwwwwo",
                "owwbwwwrwwo",
                "owwbwwwrwwo",
                "owbbbwwrwwo",
                "obbbbbwwwwo",
                "owbbbwwrwwo",
                "owwwwwwwwwo",
                ".ooooooooo.",
                "...oo......",
                "...o......."];

const friendHolds = (k: number): Hold => (s: Solids, p, hands) => {
  const x0 = Math.round(friendX(k) * 10), y0 = Math.round(friendY(k) * C45 * 10);
  const top = Math.round((Math.max(...s.list.map((q) => q.hi[2])) + (p.pose.hop ?? 0)  ) * C45 * 10);
  const dots: Dot[] = [];
  for (const [a, b, column] of POURS) {
    if (column !== "head") continue;
    for (const [u, v] of stream(k, a, b, x0 + 1, y0 + top)) dots.push(...drop(u - x0, v - y0, -1));
    // It splashes off the top of the head, and then runs down.
    if (k >= a + 8 && k < b + 6) {
      const f = Math.floor(k / 3) % 2;
      for (const q of [-1, 1]) dots.push(px(q * (2 + f), top + 1 - f, "#faf3e0", -1), px(q * (4 + f), top - f, "#7bb4e0", -1));
    }
    if (k >= a + 14 && k < b + 14) for (const [u, at] of [[-2, 0], [3, 7]]) dots.push(...drop(u, top - 2 - ((k + at) >> 1) % 7, -1));
  }
  dots.push(...spray(k, top));
  // "Again!": a drop and a shout, over their head.
  if (k >= 197 && k < 218) dots.push(...stamp(BUBBLE, { o: "#4e2c2f", w: "#faf3e0", b: "#3d6db5", r: "#c34a48" }, -7, top + 13 + (k < 200 ? -1 : 0), -1));
  // The pointing finger, one pixel past the hand, and a little mark of "that one!" as it jabs.
  if (hands.length === 1 && within(k, [[20, 56], [76, 100], [118, 130]])) {
    const [hx, hy, hz] = hands[0];
    // A pale mitten with a finger out, so that the point shows against the wall and the tubs.
    for (const [u, v, colour] of [[0, 0, "#faf3e0"], [0, 1, "#faf3e0"], [1, 0, "#faf3e0"], [1, 1, "#faf3e0"], [2, 1, "#faf3e0"], [3, 1, "#faf3e0"], [0, -1, "#30151b"], [1, -1, "#30151b"], [2, 0, "#30151b"], [3, 0, "#30151b"]] as const) dots.push([hx + u / 10, hy - .5, hz + v / 10 / C45 + .5, colour]);
    if (within(k, [[26, 32], [38, 44], [78, 84], [90, 96]])) for (const [u, v] of [[4, 2], [4, -2], [5, 0]]) dots.push([hx + u / 10, hy - .5, hz + v / 10 / C45, "#ffeea2"]);
  }
  return dots;
};

function friend(k: number): Pose {
  const pose: Pose = { dx: friendX(k) - AT[0] - FRIEND[0], dy: friendY(k) - AT[1] - FRIEND[1], hold: friendHolds(k), face: 1 };
  if (walking(k)) pose.step = Math.floor(k / 4) % 4;
  // Pointing: two eager jabs each time.
  const jab = bump(k, 24, 28, 32, 36) + bump(k, 36, 40, 44, 48) + bump(k, 76, 80, 84, 88) + bump(k, 88, 92, 96, 100);
  if (within(k, [[20, 56], [76, 100], [118, 130]])) {
    pose.arms = [[-1, .08, .26 + .14 * jab, .42 + .08 * jab]];
    pose.lean = .04 + .06 * jab + (k >= 76 ? .03 : 0) + (k >= 118 ? .03 : 0);
  }
  // Soaked: stock still, eyes shut.
  if (k >= 134 && k < 158) { pose.blink = true; if (k >= 142) pose.arms = [[-1, .12, 0, -.38], [1, .12, 0, -.38]]; }
  // The puppy shake.
  if (k >= 158 && k < 190) {
    const q = [1, 0, -1, 0][Math.floor((k - 158) / 2) % 4];
    pose.face = 0; pose.blink = true; pose.lean = .15 * q;
    pose.arms = [[-1, .34, 0, -.08 + .14 * q], [1, .34, 0, -.08 - .14 * q]];
  }
  if (k >= 190 && k < 197) { pose.face = 0; pose.blink = k < 193; }
  // Again! Again! Two bounces, one finger up.
  if (k >= 197 && k < 218) {
    pose.hop = .22 * Math.abs(Math.sin(Math.PI * (k - 197) / 10));
    pose.arms = [[-1, .08, .25, .4]];
  }
  if (k >= 226 && k < 240) { pose.blink = true; pose.arms = [[-1, .3, 0, -.05], [1, .3, 0, -.05]]; pose.lean = .04 * Math.sin((k - 226) / 2); }
  if (within(k, [[8, 10], [66, 68], [262, 264]])) pose.blink = true;
  return pose;
}

// ---- The building's own blooms, perking up ----

/** The heads of the box's four blooms, the top two rows of each as flower-window.png has them, and their left columns. */
const BLOOM = { d: "#2a566a", g: "#8b5846", i: "#eeada4", b: "#4d2b73", j: "#e3b347", k: "#f9cc69", f: "#724f40", l: "#926e83", m: "#4c3d48", o: "#d89898", p: "#54924f", r: "#b47a8f", s: "#c39d63", t: "#132635" };
const HEADS = [["ii.", "ol."], [".jkk", ".jj."], ["iil", "roo"], ["kk.", "jj."]], LEFT = [11, 14, 19, 23];
/** Which bloom drinks when: the frames it stands tall, and then stays so for a while. */
const PERKS: [number, number, number][] = [[1, 42, 250], [2, 88, 254], [3, 130, 246], [0, 228, 258]];

function blooms(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  for (const [n, from, to] of PERKS) {
    if (k < from || k >= to) continue;
    // Up a pixel, with a glint as it lifts.
    dots.push(...stamp(HEADS[n], BLOOM, LEFT[n], 3));
    if (k < from + 10) dots.push(px(LEFT[n] + 1, 5, "#ffeea2"), px(LEFT[n] + 1, 6, "#faf3e0"), px(LEFT[n], 5, "#faf3e0"), px(LEFT[n] + 2, 5, "#faf3e0"));
  }
  return dots;
}

export default {
  loop: LOOP,
  when: ["morning", "evening"],
  seats: [{ x: 0, y: 0, face: 3 }, { x: FRIEND[0], y: FRIEND[1], face: 1 }],
  least: 2,
  pose: (seat, k) => (seat === 0 ? waterer(k) : friend(k)),
  stand: [{ x: -AT[0], y: -AT[1], draw: blooms }],
} satisfies Act;
