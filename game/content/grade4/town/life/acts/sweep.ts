/** Sweeping up eraser crumbs: three long strokes push them into a growing pink heap, a contented lean on the broom,
 *  one crumb rolls out again and is nudged back, and a last push sends the lot off, to where a friend has been waiting
 *  hopefully with a dustpan. The crumbs go by themselves without the friend, who draws whatever lands in the pan. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span, swing } from "../../../../../src/life/motion";
import { C45, line, px, round, spot, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 96;
const SEATS: { x: number; y: number; face: Face }[] = [{ x: -1.8, y: 0, face: 1 }, { x: 2.7, y: -.1, face: 3 }];
const HY = -.1;      // the line the broom and the heap keep to
const AHEAD = .45;   // the heap's middle, ahead of the broom that pushes it
const END = 1.5;     // where the heap's middle ends up, at the pan's mouth, and dwindles away

const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
/** Eased from one key [frame, value] to the next. */
function keys(t: [number, number][], k: number): number {
  let i = 0;
  while (i + 2 < t.length && k > t[i + 1][0]) i++;
  const [a, u] = t[i], [b, v] = t[i + 1];
  return u + (v - u) * swing(span(k, a, b));
}

// ---- the sweeper's way: where they stand, and where the broom's head is (across, toward us, off the ground)
const STEPS: [number, number][] = [[0, 0], [9, 0], [13, .4], [22, .4], [26, .8], [74, .8], [84, 1.3], [96, 0]];
const HEAD_X: [number, number][] = [[0, -1.1], [2, -1.1], [9, -.5], [10, -.5], [13, -.7], [15, -.7], [22, -.1], [23, -.1], [26, -.3], [28, -.3], [35, .3],
  [39, .3], [43, -.1], [62, -.1], [66, -.3], [72, .15], [74, .15], [76, .1], [84, 1.3], [86, 1.3], [96, -1.1]];
const HEAD_Y: [number, number][] = [[0, HY], [62, HY], [66, -.55], [68, -.55], [72, HY], [96, HY]];
const stand = (k: number) => round(keys(STEPS, k) * 10) / 10;
const air = (k: number) => {
  for (const [a, b, h] of [[9, 13, .16], [22, 26, .16], [62, 66, .1], [85, 96, .2]]) if (a < k && k < b) return h * Math.sin(Math.PI * span(k, a, b));
  return 0;
};

// ---- the crumbs
/** Each one's place in the heap (pixels across, pixels up), the stroke that fetches it, and where it lies till then. */
const CRUMBS: [slot: [number, number], stroke: number, x: number, y: number][] = [
  [[-4, 0], 0, -.75, -.25], [[-2, 0], 0, -.45, .15], [[0, 0], 0, -.25, -.4],
  [[2, 0], 1, -.02, .12], [[-3, 2], 1, .08, -.35], [[-1, 2], 1, .24, .05],
  [[1, 2], 2, .44, -.12], [[-2, 4], 2, .52, .25], [[0, 4], 2, .62, -.45], [[-1, 6], 2, .72, .02]];
const PUSH = [[2, 9], [15, 22], [28, 35], [76, 84]];   // the frames in which the broom drives the heap on
/** The heap's middle: as far as the broom has yet brought it. */
function heapAt(k: number): number {
  let x = -9;
  for (const [a, b] of PUSH) if (k >= a) x = Math.max(x, Math.min(END, keys(HEAD_X, Math.min(k, b)) + AHEAD));
  return x;
}
const PINK = ["#f7bcc0", "#e9828f", "#a94a68"];   // lit, body, under
/** One crumb, two pixels square; `small` is the last bit of it. */
function crumb(x: number, y: number, z: number, small = false): Dot[] {
  const [c, r] = spot([x, y, z]);
  if (small) return [px(c, r, PINK[1], y)];
  return [px(c, r + 1, PINK[0], y), px(c + 1, r + 1, PINK[1], y), px(c, r, PINK[1], y), px(c + 1, r, PINK[2], y)];
}
function crumbs(_s: Solids, k: number): Dot[] {
  const m: [number, Dot[]][] = [];
  CRUMBS.forEach(([[u, v], stroke, x0, y0], i) => {
    // Fetched as the broom comes up to it: it joins its place in the heap once that is no way back, hopping up.
    const [from, to] = PUSH[stroke];
    let reached = from;
    while (reached < to - 4 && keys(HEAD_X, reached) + .3 < x0) reached++;
    const got = ease(k, reached, reached + 4);
    let x = x0, y = y0, z = 0;
    if (got > 0) {
      const slot = heapAt(k) + (u + .5) / 10, on = Math.max(slot, x0);
      x = x0 + (on - x0) * got; y = y0 + (HY - y0) * got; z = v / 10 / C45 * got * Math.max(0, Math.min(1, 1 + (slot - x0) * 5));
    }
    if (i === 9) {   // the one that gets away: down the side, two little bounces, and swept back
      const out = span(k, 50, 60), back = ease(k, 68, 73);
      if (k >= 50 && back < 1) {
        const t = Math.min(1, out), ax = x, az = z, bx = .1, by = -.6;
        const roll = smooth(t);
        x = ax + (bx - ax) * roll; y = HY + (by - HY) * roll;
        z = az * Math.max(0, 1 - t * 2.2) + (t > .45 && t < 1 ? .14 * Math.abs(Math.sin(Math.PI * (t - .45) / .275)) : 0);
        if (back > 0) { x += (ax - x) * back; y += (HY - y) * back; z = az * back + .2 * Math.sin(Math.PI * back); }
      }
    }
    // After the last push the heap goes a crumb at a time, from the top; a fresh scattering turns up on the way back.
    if (k >= 88 + round(i * .7)) { x = x0; y = y0; z = 0; }
    else if (k >= 87 - i) return;
    m.push([y * 10 - z, crumb(x, y, z, k === 86 - i)]);
  });
  return m.sort((a, b) => b[0] - a[0]).flatMap((e) => e[1]);   // the farther and lower ones first
}

// ---- the broom
const HEAD = ["..ww..",
              ".rrrr.",
              ".wwww.",
              "yyyyyd",
              "yyyyyd",
              "y.y.yd"];
const STRAW = { w: "#7c4d2e", r: "#3f78c9", y: "#f2c14a", d: "#b9772c" };
const thick = (a: Spot, b: Spot, light: string, dark: string, y: number): Dot[] =>
  line(a, b).flatMap(([c, r]) => [px(c, r, light, y), px(c + 1, r, dark, y)]);

const broom = (k: number): Hold => (s, p, hands) => {
  const seat = SEATS[0], x0 = seat.x + pose(0, k).dx!, y = keys(HEAD_Y, k) - seat.y;
  const [c, r] = spot([keys(HEAD_X, k) - x0, y, air(k)]);
  const grip = spot(hands[0]), neck: Spot = [c, r + 6];
  // The handle runs from the head, through the hand, and a little past it.
  const top: Spot = [grip[0] + round((grip[0] - neck[0]) * .2), grip[1] + (k >= 40 && k < 62 ? 1 : Math.max(1, Math.min(3, round((grip[1] - neck[1]) * .3))))];
  const m = [...thick(neck, grip, "#b9824f", "#6b4330", y), ...thick(grip, top, "#b9824f", "#6b4330", y), ...stamp(HEAD, STRAW, c - 3, r + 5, y)];
  for (const h of hands) s.ball("black", h[0], h[1], h[2], .1);
  const front = hands.reduce((a, q) => (q[1] < a[1] ? q : a)), [gx, gy] = spot(front);
  m.push(px(gx, gy, "#38343f", front[1]), px(gx + 1, gy, "#38343f", front[1]), px(gx, gy - 1, "#38343f", front[1]));
  return m;
};

// ---- the dustpan, pixel by pixel: its lip toward the sweeper, its far end and handle lifting as it is tilted hopefully
const PAN = [".....ooo",
             ".wwwwwTo",
             ".wiiiiTo",
             "wiiiiiTo",
             "llllllTo",
             "oooooooo"];
const TIN = { o: "#1f5a66", w: "#3fa3a6", i: "#2d717f", T: "#54a89f", l: "#b0d3db" };
const LIP = 12;   // its lip's column, pixels right of the middle
const hope = (k: number) => [[14, 24], [38, 56], [64, 70]].reduce((t, [a, b]) => t + ease(k, a, a + 5) - ease(k, b - 5, b), 0);
const pan = (k: number): Hold => (s, _p, hands) => {
  const seat = SEATS[1], x0 = round(seat.x * 10), y = HY - seat.y, base = spot([0, y, 0])[1] - 1;
  // Tipped up hopefully while it waits; set down flat for the delivery, and raised once it has it.
  const up = 1.8 * hope(k) + 1.6 * (ease(k, 86, 90) - ease(k, 93, 96));
  const lift = (c: number) => round(up * c / (PAN[0].length - 1));
  const m: Dot[] = PAN.flatMap((row, j) => [...row].flatMap((q, c) => (q === "." ? [] : [px(LIP + c - x0, base + PAN.length - 1 - j + lift(c), TIN[q as keyof typeof TIN], y)])));
  const from: Spot = [LIP + PAN[0].length - x0, base + 3 + lift(PAN[0].length)], grip = spot(hands[0]);
  m.push(...thick(from, grip, "#3fa3a6", "#1f5a66", y));
  // What it has caught, settling out of sight again early in the next round.
  const t = mod(k - 78, LOOP);
  ([[1, 1], [3, 2], [2, 2], [4, 1], [3, 1]] as const).forEach(([c, v], i) => {
    if (t >= 2 + 2 * i && t < 24 + 4 * i) {
      const [a, b] = [LIP + c - x0, base + v + lift(c)];
      if (t > 20 + 4 * i) m.push(px(a, b, PINK[1], y));
      else m.push(px(a, b + 1, PINK[0], y), px(a + 1, b + 1, PINK[1], y), px(a, b, PINK[1], y), px(a + 1, b, PINK[2], y));
    }
  });
  for (const h of hands) s.ball("black", h[0], h[1], h[2], .1);
  return m;
};

function pose(i: number, k: number): Pose {
  if (i === 1) {
    const t = hope(k), glad = ease(k, 86, 90) - ease(k, 93, 96);
    const arm = -.4 + .1 * t + .1 * glad;
    return {
      arms: [[-1, -.05, .4, arm]], hold: pan(k), lean: -.05 * t + .03 * Math.sin(2 * Math.PI * k / 48),
      hop: .1 * Math.sin(Math.PI * span(Math.min(48, Math.max(40, k)), 40, 48)),
      blink: [8, 9, 33, 34, 70, 71].includes(k) || (88 <= k && k < 94),
    };
  }
  const walking = (9 < k && k < 13) || (22 < k && k < 26) || (76 <= k && k < 83) || k >= 85;
  const step = walking ? ((k >= 85 ? 3 - Math.floor(k / 3) % 4 : Math.floor(k / 2) % 4) as 0 | 1 | 2 | 3) : undefined;
  const rest = ease(k, 36, 42) - ease(k, 61, 64);   // the broom stood up to lean on
  const looking = 54 <= k && k < 61;
  // The hands go forward with the stroke, and come up together on the end of the handle to rest.
  const reach = Math.max(0, Math.min(1, (keys(HEAD_X, k) - SEATS[0].x - stand(k) - .7) / .9));
  const fwd = .2 + .2 * reach + .08 * rest, z = -.24 + .22 * rest;
  const arms: Arm[] = looking ? [[1, .32, .2, z]] : [[1, .02, fwd + .04, z + .06], [-1, -.04, fwd, z]];
  return {
    dx: stand(k) + round(1.5 * (ease(k, 40, 46) - ease(k, 50, 54))) / 10, step, arms, hold: broom(k), face: looking ? 0 : undefined,
    hop: -.07 * (ease(k, 39, 45) - ease(k, 49, 53)),
    blink: (41 <= k && k < 50) || [20, 57, 75].includes(k) || (73 <= k && k < 74),
  };
}

export default {
  loop: LOOP,
  when: ["morning"],
  seats: SEATS,
  least: 1,
  pose,
  flat: [crumbs],
} satisfies Act;
