/** The little station where two block trains are checked wagon by wagon from the engines rightwards. Someone walks along
 *  the front and holds their hands out at each pair: the wagon above and the wagon below light up together. Yellow and
 *  yellow, hands level: a nod and a green "=". Blue and blue the same. Then red: one hand drops, the other shoots up, the
 *  two blocks the lower stack has more blaze, and they jump for joy. They shout for a friend, who bustles off to check the
 *  last wagons and is waved back: no need, the first place that differs has decided. Both point at the winning train. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";

const LOOP = 372;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));

/** The building's picture (building.png): its middle is column 140 and the ground at its front row 108. A stack is its
 *  columns from left to right and its rows from top to bottom, outline and all: the upper train's and the lower's, at each
 *  of the first three wagons. The red stack below has one block at rows 74 to 78 and two more over it. */
const MID = 140, GROUND = 108, PER_UP = 10 * Math.SQRT1_2;
type Box = [left: number, top: number, right: number, bottom: number];
const YELLOW: [Box, Box] = [[120, 27, 129, 42], [120, 65, 129, 78]];
const BLUE: [Box, Box] = [[136, 33, 145, 42], [136, 70, 145, 78]];
const RED: [Box, Box] = [[152, 33, 161, 42], [152, 57, 161, 78]];
const EXTRA: Box = [152, 57, 161, 72];
/** The seat is building.json's `at`; the lights are drawn about a point on the front, a whole number of pixels up. */
const SEAT = { x: -1.5, y: -1.2 }, LIGHT = { x: .4, y: 25 / PER_UP };

/** The wagons are 1.6 apart. */
const APART = 1.6;

// ---- The lights on the trains ----

/** When each pair lights up, when it goes out, when its "=" appears, and when everything is put away. */
const LIT = { yellow: [20, 54], blue: [76, 106], red: [128, 330] }, EQUAL = [34, 88], BIG = 142, DONE = 324;

function lights(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  const put = (col: number, row: number, c: string) => void dots.push([(col + .5 - MID) / 10 - LIGHT.x, 0, (GROUND - row - .5) / PER_UP - LIGHT.y, c]);
  /** A ring of light round a box, `far` pixels out from it, its corners cut. */
  const ring = ([l, t, r, b]: Box, far: number, c: string) => {
    const L = l - far, T = t - far, R = r + far, B = b + far;
    for (let x = L + 1; x < R; x++) { put(x, T, c); put(x, B, c); }
    for (let y = T + 1; y < B; y++) { put(L, y, c); put(R, y, c); }
  };
  const twinkle = (col: number, row: number, big: boolean) => {
    put(col, row, "#faf3e0");
    for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) { put(col + a, row + b, "#ffeea2"); if (big) put(col + 2 * a, row + 2 * b, "#f9cc69"); }
  };
  const soft = (pair: [Box, Box], [from, to]: number[]) => {
    if (k < from || k >= to) return;
    const faint = k < from + 4 || k >= to - 5;
    for (const box of pair) {
      ring(box, 1, faint ? "#f9cc69" : "#faf3e0");
      if (!faint) { ring(box, 2, "#ffeea2"); ring(box, 3, "#f9cc69"); }
    }
  };
  soft(YELLOW, LIT.yellow);
  soft(BLUE, LIT.blue);

  // Red: the two together, then the blocks the lower one has over, ablaze.
  if (k < BIG) soft(RED, LIT.red);
  else if (k < LIT.red[1]) {
    ring(RED[0], 1, "#faf3e0");
    ring(RED[0], 2, "#f9cc69");
    const beat = k < DONE && mod(Math.floor((k - BIG) / 7), 2) === 0;
    ring(EXTRA, 1, "#faf3e0");
    ring(EXTRA, 2, "#ffeea2");
    ring(EXTRA, 3, "#f9cc69");
    if (beat) ring(EXTRA, 4, "#f4964c");
    if (k < BIG + 34 || (k >= 244 && k < 262) || (k >= 280 && k < DONE - 6)) {
      const t = mod(Math.floor(k / 6), 2);
      twinkle(EXTRA[0] - 7, 58 + 3 * t, !t);
      twinkle(EXTRA[2] + 7, 55 + 4 * (1 - t), !!t);
      twinkle(EXTRA[2] + 6, 70 - 2 * t, false);
    }
  }

  // The winner: a gold star over the lower engine.
  if (k >= 282 && k < DONE) {
    const big = k >= 286 && k < DONE - 4, x = 111, y = 55;
    const STAR = ["....x....", "...xxx...", "xxxxxxxxx", ".xxxxxxx.", "..xxxxx..", "..xx.xx..", ".x.....x."];
    const cells = big ? STAR.flatMap((row, j) => [...row].flatMap((c, i) => (c === "x" ? [[x + i - 4, y + j - 3]] : []))) : [[x, y], [x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]];
    for (const [i, j] of cells) for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) put(i + a, j + b, "#5e3b32");
    for (const [i, j] of cells) put(i, j, j < y ? "#ffeea2" : "#f9cc69");
  }

  // "=" between a pair that matches, and it stays while the next is looked at.
  EQUAL.forEach((at, n) => {
    if (k < at || k >= DONE + 3 * n) return;
    const [l, , r] = (n ? BLUE : YELLOW)[0], mid = (l + r + 1) / 2, drop = k < at + 3 ? -2 : 0;
    for (const row of [50 + drop, 55 + drop]) {
      for (let x = mid - 5; x < mid + 5; x++) for (let y = row - 1; y <= row + 2; y++) put(x, y, "#10142b");
      for (let x = mid - 4; x < mid + 4; x++) { put(x, row, "#a5da74"); put(x, row + 1, "#72a759"); }
    }
  });
  return dots;
}

// ---- The two on the ground ----

const arm = (side: -1 | 1, out: number, up: number, forward = 0): Arm => [side, out, forward, up];
const DOWN: Arm[] = [arm(-1, .12, -.32), arm(1, .12, -.32)];
/** A nod seen from behind or anywhere: the whole of them dips. */
const dip = (k: number, at: number) => .2 * Math.sin(Math.PI * Math.min(1, Math.max(0, span(k, at, at + 7))));
const jump = (k: number, at: number, len: number, h: number) => (k >= at && k < at + len ? h * Math.sin(Math.PI * (k - at) / len) : 0);
const walk = (k: number) => mod(Math.floor(k / 3), 4);

/** Short strokes flying from the mouth toward `dir`: a shout. */
const shout = (k: number, dir: number) => (_s: Solids, p: Body): Dot[] => {
  if (mod(k, 9) >= 6) return [];
  const eyes = (p.eyeline ?? 1.4) + .35, far = mod(k, 9) < 3 ? 0 : 1;
  return [[-1, -1], [0, -2], [1, -1]].flatMap(([slope]) => [0, 1, 2].map((i): Dot => [dir * (.62 + .1 * (far + i)), -.35, eyes + (slope * (far + i + 2)) * .1 + .05, "#faf3e0"]));
};

/** The walker: hands level for a match; one low and one high for the one that isn't. */
function looker(k: number): Pose {
  const x = APART * (ease(k, 50, 70) + ease(k, 104, 122)) - 2 * APART * ease(k, 326, 362);
  const p: Pose = { face: 2, dx: x, arms: DOWN, blink: [6, 7, 44, 45, 98, 99, 212, 213, 270, 271, 366, 367].includes(k) };
  const level = (a: number, b: number) => {
    const t = ease(k, a, a + 8) - ease(k, b - 6, b);
    p.arms = [-1, 1].map((q) => arm(q as -1 | 1, mix(.12, .46, t), mix(-.32, .06, t)));
  };
  if ((k >= 50 && k < 70) || (k >= 104 && k < 122)) Object.assign(p, { face: 1, step: walk(k) });
  else if (k >= 10 && k < 50) { level(10, 50); p.hop = 0; p.sunk = dip(k, 35) + dip(k, 42); }
  else if (k >= 70 && k < 104) { level(70, 104); p.sunk = dip(k, 89) + dip(k, 96); }
  else if (k >= 122 && k < 138) level(122, 144);
  else if (k >= 138 && k < 152) {
    // One stays down (side 1 is screen left, seen from behind); the other shoots up.
    const t = ease(k, 138, 146);
    p.arms = [arm(-1, mix(.46, .36, t), mix(.06, .42, t)), arm(1, mix(.46, .42, t), mix(.06, -.24, t))];
    p.lean = .08 * t;
  } else if (k >= 152 && k < 182) {
    p.face = 0;
    p.hop = jump(k, 153, 12, .6) + jump(k, 167, 12, .6);
    const up = p.hop > .12;
    p.arms = [-1, 1].map((q) => arm(q as -1 | 1, up ? .44 : .48, up ? .32 : .1));
  } else if (k >= 182 && k < 208) {
    // "Come and see!"
    p.face = 3;
    p.arms = [arm(1, .14, .34 + .14 * Math.sin((k - 182) * .8), .12), arm(-1, .12, -.32)];
    p.hop = jump(k, 184, 8, .2);
    p.hold = shout(k, -1);
  } else if (k >= 208 && k < 222) p.face = 1;
  else if (k >= 222 && k < 246) {
    // "No, no, no need!"
    p.face = 0;
    const s = Math.sin((k - 222) * Math.PI / 4);
    p.arms = [arm(1, .44 + .06 * s, .16 + .22 * s), arm(-1, .12, -.32)];
    p.lean = -.07 * s;
    p.look = [1, 0];
    if (k < 236) p.hold = shout(k, 1);
  } else if (k >= 246 && k < 326) {
    // There: it is decided already. And then both, at the winner.
    const t = ease(k, 246, 253) - ease(k, 318, 326);
    p.arms = [arm(-1, mix(.12, .38, t), mix(-.32, .4, t)), arm(1, .12, -.32)];
    p.sunk = dip(k, 262) + dip(k, 269);
    p.hop = jump(k, 290, 10, .3) + jump(k, 304, 10, .3);
  } else if (k >= 326 && k < 362) Object.assign(p, { face: 3, step: walk(k) });
  return p;
}

/** The friend: waits behind at the engines, bustles past to the last wagons, is waved back, and agrees. */
function friend(k: number): Pose {
  // From the seat, -1.6: how far to the right, and how far back to pass behind the other.
  const x = 6.6 * ease(k, 194, 232) - 3.4 * ease(k, 252, 278) - 3.2 * ease(k, 326, 362);
  const back = .8 * (ease(k, 194, 204) - ease(k, 270, 280));
  const p: Pose = { face: 1, dx: x, dy: back, arms: DOWN, blink: [28, 29, 82, 83, 160, 161, 244, 245, 296, 297, 344, 345].includes(k) };
  if (k >= 89 && k < 110) p.sunk = dip(k, 91) + dip(k, 98);
  else if (k >= 146 && k < 182) p.hop = jump(k, 158, 9, .2);
  else if (k >= 186 && k < 194) p.hop = jump(k, 186, 8, .35);
  else if (k >= 194 && k < 232) {
    p.step = walk(k);
    p.arms = [-1, 1].map((q) => arm(q as -1 | 1, .2, -.24, .2 * q * (mod(Math.floor(k / 3), 2) ? 1 : -1)));
  } else if (k >= 232 && k < 252) {
    // Stopped short: eh?
    p.face = 3;
    p.lean = -.08 * (ease(k, 232, 238) - ease(k, 247, 252));
  } else if (k >= 252 && k < 280) Object.assign(p, { face: 3, step: walk(k) });
  else if (k >= 280 && k < 326) {
    p.face = 2;
    const t = ease(k, 280, 288) - ease(k, 318, 326);
    p.arms = [arm(-1, mix(.12, .4, t), mix(-.32, .34, t)), arm(1, .12, -.32)];
    p.hop = jump(k, 292, 10, .3) + jump(k, 306, 10, .3);
  } else if (k >= 326 && k < 362) Object.assign(p, { face: 3, step: walk(k) });
  return p;
}

export default {
  loop: LOOP, when: ["morning", "clubs"],
  seats: [{ x: 0, y: 0, face: 2 }, { x: -APART, y: 0, face: 1 }], least: 2,
  pose: (seat, k) => (seat ? friend(k) : looker(k)),
  stand: [{ x: LIGHT.x - SEAT.x, y: LIGHT.y - SEAT.y, draw: lights }],
} satisfies Act;
