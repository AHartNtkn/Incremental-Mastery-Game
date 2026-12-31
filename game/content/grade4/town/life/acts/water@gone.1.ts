/** Watering the Pink Posy Boxes (flower-boxes.py): each low box in turn, while a friend holds up a finger for every box
 *  still dry, three, two, one. The last is under the upstairs window, so the friend gives a leg up: the waterer stands on
 *  their head, and the spill runs all the way down the one beneath, who squirms.
 *
 *  Neither can know how tall the other is. So the one beneath measures itself and brings the top of its head to an agreed
 *  height (short ones stretch their legs, tall ones bend them), and the one on top just stands at that height. */
import { MATERIALS, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, stamp } from "../../../../../src/life/pixels";

const LOOP = 408;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v += (points[i][1] - v) * ease(k, points[i - 1][0], points[i][0]);
  return v;
};
const within = (k: number, spans: [number, number][]) => spans.some(([a, b]) => k >= a && k < b);
/** Pixels on screen for a height or a depth. */
const rows = (v: number) => Math.round(v * C45 * 10);

/** Seat 0 on the building (building.json) and seat 1 from it. */
const AT = [1.95, -1.2] as const, FRIEND = [-1.9, -.4] as const;
/** Where the two stand for the leg up, on the building, and the waterer beside it before and after. */
const TOWER = [-.1, -.9] as const, BESIDE = 1.15;
/** The height of the lower one's head, crouched to be climbed on and then risen. */
const LOW = 1.8, HIGH = 2.45;
const height = (k: number) => LOW + (HIGH - LOW) * bump(k, 266, 284, 336, 350) + (k >= 284 && k < 336 ? .04 * Math.sin((k - 284) / 4) : 0);
/** The sway of the two, one above the other. */
const sway = (k: number) => .13 * Math.sin((k - 262) / 6.5) * bump(k, 262, 278, 340, 350);

// ---- The waterer ----

const upX = (k: number) => path(k, [[0, AT[0]], [26, 3.35], [86, 3.35], [128, -3.35], [198, -3.35], [232, BESIDE], [378, BESIDE], [404, AT[0]]]);
const upY = (k: number) => path(k, [[0, AT[1]], [26, -.8], [86, -.8], [100, -1.3], [116, -1.3], [128, -.8], [198, -.8], [212, -1.4], [232, -.95], [378, -.95], [404, AT[1]]]);
/** How far onto the other's head: the jump up, and the jump down. */
const climbed = (k: number) => ease(k, 248, 264) - ease(k, 352, 368);

/** A round red can, its spout and rose to the left: level, and tipped. The pixel at the spout's end. */
const RED = { o: "#4e2c2f", r: "#e4584a", l: "#ff9a7c", d: "#a8303f", w: "#faf3e0" };
const LEVEL: [string[], [number, number]] = [[
  "......ooo..",
  ".....o...o.",
  "ww..ooooo.o",
  "ow.ollrrrdo",
  "..orlrrrrdo",
  "...orrrrrdo",
  "....orrrdo.",
  ".....oooo.."], [0, 3]];
const TIPPED: [string[], [number, number]] = [[
  ".....oo....",
  "....o..oo..",
  "....ooo..o.",
  "...ollrro.o",
  "..orlrrrro.",
  ".orrrrrrdo.",
  "orr.orrddo.",
  "ww...oddo..",
  "w.....oo..."], [0, 8]];
/** When the can pours. */
const POURS: [number, number][] = [[40, 74], [138, 170], [290, 332]];
const pouring = (k: number) => within(k, POURS);

const drop = (c: number, r: number): Dot[] => [px(c, r, "#3d6db5"), px(c, r + 1, "#7bb4e0"), px(c, r + 2, "#d8f4ff")];

const can = (k: number, face: 1 | 3): Hold => (s: Solids, p: Body, hands) => {
  const up = p.pose.hop ?? 0;
  if (up > .05) s.floor = [0, 0, 0, 0];   // no shadow on the wall from up there
  const off = rows(up), high = climbed(k), m = face === 3 ? 1 : -1;
  const [art, [su, sv]] = pouring(k) ? TIPPED : LEVEL;
  // The spout's end, from this one's feet: over the low box, or lifted to the box under the window.
  const lift = bump(k, 272, 288, 332, 346);
  const low = 9 + 3 * (bump(k, 30, 40, 74, 84) + bump(k, 128, 138, 170, 180));
  const top = rows(3.95 - TOWER[1]), carried = Math.round(rows(1.25 - .65 * high) + off);
  // Further out up there, so that the arm and the can leave the face clear.
  const u = -m * Math.round(7 + 2 * Math.max(lift, bump(k, 30, 40, 74, 84), bump(k, 128, 138, 170, 180)) + 6 * high);
  const v = Math.round((low * (1 - high) + carried * high) * (1 - lift) + top * lift);
  const flip = m < 0 ? art.map((row) => [...row].reverse().join("")) : art;
  const c = m < 0 ? u - (flip[0].length - 1 - su) : u - su, r = v + sv - off;
  // The arm, from the shoulder to the handle.
  const [sx, sy, sz] = hands[0], hx = (u + m * 9 + .5) / 10, hz = (v - off - 1) / 10 / C45 - sy;
  for (let i = 0; i <= 9; i++) s.ball("black", sx + (hx - sx) * i / 9, sy, sz + (hz - sz) * i / 9, .075);
  const dots = stamp(flip, RED, c, r);
  for (const [a, b] of POURS) {
    const fall = a > 200 ? 8 : 7;
    for (let start = a; start < b - 4; start += 4) {
      const t = (k - start) / 9;
      if (t >= 0 && t < 1) for (const q of [0, 1]) dots.push(...drop(u - m * Math.round(3 * t) + q * 2 - 1, Math.round(v - off - 1 - fall * t * t - q)));
    }
    // A glint over the blooms that have drunk.
    if (k >= b - 2 && k < b + 12) for (const [du, dv] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push(px(u - m * (k < b + 5 ? 3 : 8) + du, v - off - (k < b + 5 ? 3 : 1) + dv, du || dv ? "#ffeea2" : "#ffffff"));
  }
  return dots;
};

function waterer(k: number): Pose {
  const t = climbed(k), x = upX(k) + (TOWER[0] - BESIDE) * t + sway(k) * t, y = upY(k) - .02 * t;
  const moving = within(k, [[2, 26], [86, 128], [200, 232], [380, 404]]);
  // The jump arcs over the other's head.
  const arc = within(k, [[248, 264], [352, 368]]) ? .45 * Math.sin(Math.PI * t) : 0;
  const hop = t * (height(k) + .02) + arc;
  const turned: 1 | 3 = (k >= 90 && k < 196) || (k >= 2 && k < 27) || (k >= 378 && k < 404) ? 1 : 3;
  // Up there they face us, the can held out to the box beside them, so that the arm doesn't cross their face.
  const up = k >= 258 && k < 356, face: 0 | 1 | 3 = up ? 0 : turned;
  return {
    face, dx: x - AT[0], dy: y - AT[1], hop, step: moving ? Math.floor(k / 4) % 4 : undefined,
    lean: .07 * Math.sin((k - 268) / 6.5 + .9) * bump(k, 266, 280, 334, 346),
    arms: [[face === 3 ? 1 : -1, 0, 0, 0]], hold: can(k, turned),
    blink: within(k, [[14, 16], [110, 112], [186, 189], [318, 321], [396, 398]]),
  };
}

// ---- The friend, who counts and then carries ----

const friendX = (k: number) => path(k, [[0, AT[0] + FRIEND[0]], [28, .35], [96, .35], [128, -.75], [202, -.75], [228, TOWER[0]], [378, TOWER[0]], [402, AT[0] + FRIEND[0]]]);
const friendY = (k: number) => path(k, [[0, AT[1] + FRIEND[1]], [28, -1.7], [202, -1.7], [228, TOWER[1]], [378, TOWER[1]], [402, AT[1] + FRIEND[1]]]);
/** How many fingers are up, and when. */
const COUNTS: [number, number, number][] = [[30, 76, 3], [78, 172, 2], [174, 202, 1]];

/** Legs from the ground to a body raised (or lowered, below nothing) by h: the kind's own made longer, or a pair of them. */
function legs(s: Solids, h: number) {
  let own = false;
  for (const q of s.list) {
    if (q.colour !== MATERIALS.black) continue;
    if (q.kind === "cone" && q.length > .2) {
      const length = Math.max(.02, q.length + h), by = length - q.length;
      q.length = length; q.c[2] -= by; q.lo[2] -= by; own = true;
    } else if (q.kind === "ball" && q.r > .1) { q.c[2] -= h; q.lo[2] -= h; q.hi[2] -= h; }
  }
  if (!own && h > 0) for (const q of [-1, 1]) { s.cyl("black", q * .17, 0, .08 - h, .07, h + .45); s.ball("black", q * .17, -.06, .08 - h, .13, .7); }
}

const carry = (k: number): Hold => (s, p, hands) => {
  // (Eyes right at the top, as a magnet's are, count as higher, so that no foot stands in them.)
  const top = Math.max((p.eyeline ?? 0) + .3, ...s.list.filter((q) => q.colour !== MATERIALS.black).map((q) => q.hi[2]));
  // Takes the agreed height while there is anything to do with it, and then its own again.
  const w = bump(k, 232, 246, 368, 378), h = (height(k) - top) * w;
  if (w > 0) { legs(s, h); p.pose.hop = h; s.floor = [-.8, .8, -.4, .4]; }
  const off = rows(h), dots: Dot[] = [];
  const count = COUNTS.find(([a, b]) => k >= a && k < b);
  if (count && hands.length) {
    // A pale glove, a finger for each box still dry, with a gap between the fingers.
    const n = count[2], [hx, hy, hz] = hands[hands.length - 1];
    const art = n === 3 ? ["..o...o...o.", ".owo.owo.owo", ".owo.owo.owo", ".owo.owo.owo", ".owooowooowo", "oowwwwwwwwwo", "owwwwwwwwwo.", ".oooooooooo."]
      : n === 2 ? ["..o...o.", ".owo.owo", ".owo.owo", ".owo.owo", ".owooowo", "oowwwwwo", "owwwwwo.", ".oooooo."]
      : ["..o...", ".owo..", ".owo..", ".owo..", ".owo..", "oowwwo", "owwwo.", ".oooo."];
    dots.push(...stamp(art, { o: "#4e2c2f", w: "#faf3e0" }, Math.floor(hx * 10) - (art[0].length >> 1), Math.floor((hy + hz) * C45 * 10) + 6));
  }
  // What misses the box falls from under it onto this head, and runs down, over the face, to the ground.
  const head = rows(height(k)), lip = rows(3.38 - .45 - TOWER[1]), x = -Math.round(sway(k) * 10);
  for (let start = 294, n = 0; start < 342; start += 3, n++) {
    const a = k - start, side = [-1, 1, -1, 1, -1][n % 5], column = [2, 4, 5, 3, 1][n % 5] * side;
    if (a >= 0 && a < 7) {
      const t = a / 7;
      dots.push(...drop(Math.round(x - 7 + (column + 7 - x) * t), Math.round(lip - (lip - head) * t * t) - off));
    } else if (a >= 7 && a < 9) for (const q of [-2, 2]) dots.push(px(column + q, head - off + 1, "#d8f4ff"));
    if (a >= 8 && a < 34) {
      const r = head - 1 - Math.floor((a - 8) * .55);
      if (r >= 1) dots.push(...drop(column, r - off), ...drop(column + side, r - off).slice(0, 2), px(column, r + 3 - off, "#d8f4ff"));
    }
  }
  if (k >= 312 && k < 376) for (let c = -6; c <= 6; c++) {
    const wide = Math.min(6, (k - 310) >> 2, (376 - k) >> 1);
    if (Math.abs(c) <= wide) dots.push(px(c, -1 - off, Math.abs(c) === wide ? "#3d6db5" : "#7bb4e0"));
  }
  // The shake afterwards.
  if (k >= 370 && k < 380) for (const q of [-1, 1]) for (const [du, dv] of [[7, 12], [9, 8], [8, 4]]) dots.push(...drop(q * (du + ((k - 370) >> 2)), dv - ((k - 370) >> 1) - off));
  return dots;
};

function friend(k: number): Pose {
  const x = friendX(k) + sway(k), y = friendY(k);
  const pose: Pose = { dx: x - AT[0] - FRIEND[0], dy: y - AT[1] - FRIEND[1], face: 0, hold: carry(k) };
  if (within(k, [[2, 28], [96, 128], [202, 228], [380, 402]])) {
    pose.step = Math.floor(k / 4) % 4;
    pose.face = k < 28 ? 1 : k < 128 ? 3 : k < 228 ? 1 : 3;
  }
  if (within(k, COUNTS.map(([a, b]) => [a, b] as [number, number]))) {
    // Each new count is thrust up with a little bounce.
    const [a] = COUNTS.find(([from, to]) => k >= from && k < to)!;
    pose.arms = [[1, .34, .05, .3 + .12 * bump(k, a, a + 5, a + 5, a + 12)]];
    if (k >= 174) { pose.arms = [[1, .25, .05, .42]]; pose.hop = .12 * bump(k, 184, 190, 190, 196); }
  }
  // Braced under the weight, hands up to the ankles.
  if (k >= 240 && k < 368) pose.arms = [[-1, .3, .08, .36], [1, .3, .08, .36]];
  // The drips: eyes screwed shut, shoulders wriggling, arms flapping.
  if (k >= 303 && k < 344) {
    const q = [1, 0, -1, 0][Math.floor((k - 303) / 3) % 4];
    pose.blink = k % 24 < 18;
    pose.lean = .09 * q;
    pose.arms = [[-1, .36, .05, .12 + .2 * q], [1, .36, .05, .12 - .2 * q]];
  }
  // A shake like a wet dog, once the load is off.
  if (k >= 368 && k < 380) {
    const q = [1, 0, -1, 0][Math.floor(k / 2) % 4];
    pose.blink = true; pose.lean = .14 * q; pose.arms = [[-1, .34, 0, .14 * q], [1, .34, 0, -.14 * q]];
  }
  if (within(k, [[56, 58], [150, 152], [258, 260], [404, 406]])) pose.blink = true;
  return pose;
}

export default {
  loop: LOOP,
  when: ["morning", "evening"],
  seats: [{ x: 0, y: 0, face: 3 }, { x: FRIEND[0], y: FRIEND[1], face: 0 }],
  least: 2,
  pose: (seat, k) => (seat === 0 ? waterer(k) : friend(k)),
} satisfies Act;
