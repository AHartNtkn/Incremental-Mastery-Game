/** A small moment on the pencil tower's twirly slide (buildings/lowest.2): up a little way, sit, slide, and stop dead,
 *  wedged in the last bend. A wiggle, a harder wiggle, breathe in to be thin, go red... and pop! out like a cork and down
 *  on to the mat, boing. Then they lie back with their hands behind their head, a rest they had planned all along, and
 *  climb back to the bend. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 288;
const PIXEL = .1414;
const LIFT = .85;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** building.json's place, the middle of the ribbon two thirds of the way down (slide-right.py). */
const AT = [3.34, -.4, 1.9];
/** Places are [units across from there, pixels up the picture from there]. */
type At = [x: number, up: number];
/** The slide, f of the way down, as slide-right.py has it. */
function slide(f: number): At {
  const x = 3.74 - .4 * Math.cos(3 * Math.PI * f), y = 1.6 - 3 * f, z = .14 + 6.65 * (1 - f) ** 1.2;
  return [x - AT[0], (y + z - AT[1] - AT[2]) / PIXEL];
}
const STUCK: At = [0, 0], WEDGED: At = [.1, 0], FOOT = slide(1), MAT: At = [.41, -21], TOP = .52;

// The frames at which things happen.
const UP = 8, SIT = 20, GO = 28, STOP = 39, PUSH = 54, WIGGLE = 64, PAUSE = 86, HARDER = 92, SAG = 116, BREATHE = 124, POP = 156,
  LAND = 172, DOWN = 182, BACK = 204, PLANNED = 210, RISE = 250, WALK = 262, CLIMB = 268, HOME = 282;

/** The wiggle: -1 to 1, swaying to and fro. */
function wiggle(k: number): number {
  if (within(k, WIGGLE, PAUSE)) return Math.sin(2 * Math.PI * (k - WIGGLE) / 11) * Math.min(1, (k - WIGGLE) / 5);
  if (within(k, HARDER, SAG)) return Math.sin(2 * Math.PI * (k - HARDER) / 8);
  return 0;
}

function where(k: number): At {
  if (k < UP) return STUCK;
  if (k < GO) return slide(mix(2 / 3, TOP, ease(k, UP, SIT - 2)));
  if (k < STOP) { const t = span(k, GO, STOP) ** 2, [x, up] = slide(mix(TOP, 2 / 3, t)); return [x + WEDGED[0] * t, up]; }
  if (k < POP) {
    const w = wiggle(k), dx = Math.abs(w) > .6 ? .1 * Math.sign(w) : 0;
    // Thinner, they come up a little; and at the last they tremble.
    const rise = 2 * ease(k, BREATHE + 4, BREATHE + 14), shake = within(k, POP - 12, POP) && k % 4 < 2 ? .1 : 0;
    return [WEDGED[0] + dx + shake, rise + (k === STOP ? -1 : 0) + (within(k, HARDER, SAG) && Math.abs(w) > .9 ? 1 : 0)];
  }
  if (k < LAND) {
    const t = span(k, POP, LAND);
    return [mix(WEDGED[0], MAT[0], t * (1.6 - .6 * t)), mix(2, MAT[1], t) + 88 * t * (1 - t)];
  }
  if (k < WALK) return MAT;
  if (k < CLIMB) { const t = span(k, WALK, CLIMB); return [mix(MAT[0], FOOT[0], t), mix(MAT[1], FOOT[1], t)]; }
  if (k < HOME) return slide(mix(1, 2 / 3, span(k, CLIMB, HOME)));
  return STUCK;
}
const onMat = (k: number) => within(k, LAND, CLIMB);

const HANG: Arm[] = [[-1, .05, 0, -.32], [1, .05, 0, -.32]];
const flung: Arm[] = [[-1, .3, .06, .3], [1, .3, .06, .3]];
const rims: Arm[] = [[-1, .24, .1, -.12], [1, .24, .1, -.12]];
const lap: Arm[] = [[-1, .08, .16, -.22], [1, .08, .16, -.22]];

/** The eyes' own distance ahead of the middle is about a kind's depth: a hand straight forward tells it. */
const PROBE: Arm[] = [[1, 0, .001, 0]];
/** Blushing, a little, more, and very: a patch on each cheek, growing out past the sides as the cheeks puff. */
function red(level: number, then?: (p: Body, hands: V3[]) => void) {
  return (_s: Solids, p: Body, hands: V3[]): Dot[] => {
    then?.(p, hands);
    const z = (p.eyeline ?? 1) - .12, front = Math.abs(hands[0][p.face % 2 ? 0 : 1]), dots: Dot[] = [];
    const put = (x: number, up: number, c: string) => dots.push([x, -front, z + up * PIXEL, c]);
    for (const q of p.face === 1 ? [1] : [-1, 1]) {
      const x = p.face === 1 ? front - .12 : q * .27, out = p.face === 1 ? 1 : q;
      put(x, 0, "#e16052"); put(x - out * .1, 0, "#e16052"); put(x, -1, "#e16052"); put(x - out * .1, -1, "#e16052");
      if (level > 1) { put(x + out * .1, 0, "#c34a48"); put(x, -1, "#c34a48"); put(x + out * .1, -1, "#c34a48"); }
      if (level > 2) { put(x, 1, "#c34a48"); put(x + out * .1, 1, "#c34a48"); put(x + out * .1, -1, "#9e3443"); put(x + out * .2, 0, "#c34a48"); }
    }
    return dots;
  };
}
/** Hands behind the head, elbows out: drawn here, since an arm has no elbow of its own. */
function behind(s: Solids, p: Body, hands: V3[]) {
  const top = (p.eyeline ?? 1.2) + .16;
  for (const [i, [x, y, z]] of hands.entries()) {
    const q = i ? 1 : -1, elbow: V3 = [x + q * .34, y, z + .26], hand: V3 = [x - q * .06, y + .3, Math.max(top, z + .46)];
    for (const [a, b] of [[[x, y, z], elbow], [elbow, hand]] as [V3, V3][])
      for (let j = 0; j <= 6; j++) s.ball("black", mix(a[0], b[0], j / 6), mix(a[1], b[1], j / 6), mix(a[2], b[2], j / 6), .08);
  }
}
const NONE: Arm[] = [[-1, 0, 0, 0], [1, 0, 0, 0]];

function doing(k: number): Pose {
  const blink = [3, 4, 45, 46, 88, 89, 186, 187, 199, 200, 286].includes(k);
  if (k < UP) return { face: k < 4 ? 0 : 2, arms: HANG, blink };
  if (k < SIT - 2) return { face: 2, step: Math.floor((k - UP) / 3) % 4 };
  if (k < SIT) return { face: 0, arms: HANG };
  if (k < GO) return { face: 0, sit: true, arms: lap, blink: k === 25 };
  if (k < STOP) return { face: 0, sit: true, arms: flung };
  // Stopped. Lurches, then sits very still and looks at the sides.
  if (k < PUSH) return { face: 0, sit: true, blink: blink || k < STOP + 3, arms: k < STOP + 6 ? flung : lap, lean: k < STOP + 6 ? 0 : .07 * (ease(k, 47, 49) - ease(k, 52, 54)) };
  // A push with both hands. Nothing.
  if (k < WIGGLE) return { face: 0, sit: true, arms: rims, blink: within(k, 56, 62), hop: within(k, 57, 61) ? PIXEL : 0 };
  if (k < PAUSE) return { face: 0, sit: true, arms: rims, lean: .11 * wiggle(k) };
  if (k < HARDER) return { face: 0, sit: true, arms: lap, blink };
  if (k < SAG) {
    const w = wiggle(k);
    return { face: 0, sit: true, lean: .15 * w, blink: true, hold: red(1), arms: [[-1, .25, .1, -.1 + .2 * Math.max(0, w)], [1, .25, .1, -.1 + .2 * Math.max(0, -w)]] };
  }
  if (k < BREATHE) return { face: 0, sit: true, arms: HANG, blink: k >= SAG + 4, hold: red(1) };
  // Breathes in: side on, arms straight up, as thin as can be, and redder and redder.
  if (k < POP) {
    const level = k < BREATHE + 12 ? 1 : k < BREATHE + 22 ? 2 : 3;
    return { face: 1, blink: k >= BREATHE + 5, arms: [[-1, .04, .06, .52], [1, .04, .06, .52]], hold: red(level) };
  }
  // Out like a cork.
  if (k < LAND) return { face: 0, sit: k >= POP + 10, arms: k < POP + 4 ? [[-1, .02, 0, .5], [1, .02, 0, .5]] : flung };
  if (k < DOWN) return { face: 0, sit: true, arms: k < LAND + 6 ? flung : lap, blink: within(k, LAND, LAND + 3) };
  // Did anyone see that?
  if (k < BACK) return { face: k < 188 ? 0 : k < 195 ? 3 : k < 201 ? 1 : 0, sit: true, arms: lap, blink };
  // Lies back. Planned all along.
  if (k < RISE) {
    const t = ease(k, BACK, PLANNED), peek = within(k, 232, 240);
    return { face: 0, sit: true, lean: .12 * t, blink: k >= BACK + 2 && !peek, arms: t < .5 ? flung : NONE, hold: t < .5 ? undefined : behind };
  }
  if (k < RISE + 6) return { face: 0, sit: true, arms: lap };
  if (k < WALK) return { face: 0, arms: HANG };
  if (k < HOME) return { face: 2, step: Math.floor((k - WALK) / 4) % 4, arms: k < CLIMB ? HANG : [[-1, .12, .24, .06], [1, .12, .24, .06]] };
  return { face: 0, arms: HANG, blink };
}

function pose(_seat: number, k: number): Pose {
  const p = doing(k), [dx, up] = where(k);
  // The bounce on the mat: a big one and a small one.
  const bounce = within(k, LAND, LAND + 7) ? .55 * Math.sin(Math.PI * (k - LAND) / 7) : within(k, LAND + 7, DOWN - 1) ? .18 * Math.sin(Math.PI * (k - LAND - 7) / 4) : 0;
  const hop = (p.hop ?? 0) + Math.max(0, bounce), dy = up * PIXEL;
  if (onMat(k)) return { ...p, dx, dy, hop };
  // Up on the slide their shadow would hang in the air: held up and cut off a pixel below, it is gone. (Held well up, so
  // that legs stuck out in front are not cut off with it.)
  return { ...p, dx, dy: dy - LIFT + PIXEL, hop: hop + LIFT, sunk: PIXEL };
}

/** The trough's two rims from row 88 to 103 of slide-right.png (280 wide), each as [first column, its pixels]. */
const LEFT: [number, string][] = [[170, "bc"], [169, "bh"], [170, "bc"], [169, "b"], [168, "bh"], [168, "bb"], [168, "b"], [168, "b"], [168, "b"], [168, "b"], [168, "b"], [168, "b"], [168, "bh"], [168, "fh"], [169, "bh"], [169, "fh"]];
const RIGHT: [number, string][] = [[180, "dde"], [179, "ddde"], [179, "diej"], [179, "dk"], [178, "dddj"], [178, "dddj"], [178, "iiej"], [178, "dk"], [178, "dde"], [178, "ddij"], [178, "iij"], [178, "dde"], [178, "ddde"], [178, "idde"], [179, "iij"], [179, "dddej"]];
const INK: Record<string, string> = { a: "#8d7165", b: "#724f40", c: "#8b5846", d: "#e16052", e: "#6f0f32", f: "#5e3b32", h: "#c39d63", i: "#c34a48", j: "#4e0632", k: "#7c2938" };
/** The rims stand nearer us than whoever sits between them. The middle of the picture's foot is column 140, row 108. */
const NEAR = -4;
const dot = (col: number, row: number, c: string): Dot => [(col - 140 + .5) / 10 - AT[0], 0, (108 - row - .5) * PIXEL - AT[1] - AT[2] - NEAR, c];

/** How far in the rims press at each side, in pixels: they grip whoever has stopped here, give a little when pushed, and
 *  are left standing clear of them when they breathe in. */
function grip(k: number, right: boolean): number {
  if (k < STOP || k >= POP) return 0;
  if (k >= BREATHE + 8) return 0;
  const w = wiggle(k), pushed = within(k, PUSH + 3, WIGGLE - 3) || (Math.abs(w) > .55 && w > 0 === right);
  return pushed ? -1 : k >= BREATHE ? 0 : 1;
}
function trough(_s: Solids, k: number): Dot[] {
  // Not while they are flying over it, or out on the mat.
  if (k >= POP && (where(k)[1] < -5 || k < CLIMB)) return [];
  return [LEFT, RIGHT].flatMap((side, s) => side.flatMap(([col, pixels], j) => {
    // Only low down, under their eyes.
    const most = j < 6 || j > 12 ? 0 : grip(k, s === 1);
    const shift = s ? -most : most, row = [...pixels].map((c, i) => dot(col + i + shift, 88 + j, INK[c]));
    if (!shift) return row;
    // Where it has moved, its own wall fills in behind it.
    const edge = s ? col : col + pixels.length - 1, wall = INK[pixels[s ? 0 : pixels.length - 1]];
    for (let x = Math.min(edge, edge + shift); x <= Math.max(edge, edge + shift); x++) if (x !== edge + shift) row.push(dot(x, 88 + j, wall));
    return row;
  }));
}

const WHITE = "#faf3e0", PALE = "#b0d3db", INKY = "#2b2140";
/** Little marks in the air: the slide's squeaks, the pop, the bounce and a whistled tune. */
function marks(_s: Solids, k: number): Dot[] {
  const m: Dot[] = [];
  const mark = (x: number, up: number, c: string) => m.push(dot(Math.round(173 + x), Math.round(97 - up), c));
  // Squeak: a tick at each side as the wiggle reaches it.
  const w = wiggle(k);
  if (Math.abs(w) > .8) for (const [i, j] of [[8, 9], [9, 10], [8, 5], [9, 5]]) mark(Math.sign(w) * i + (w > 0 ? 1 : 0), j, WHITE);
  // Effort, over their head, while holding it in.
  if (within(k, BREATHE + 22, POP) && k % 8 < 5) for (const q of [-1, 1]) for (const i of [0, 1, 2]) mark(q * (7 + i), 22 + i, i ? WHITE : "#e16052");
  // POP! A ring of strokes from where they were.
  const t = span(k, POP, POP + 9);
  if (t >= 0 && t < 1) {
    const r = 7 + 5 * swing(t);
    for (const a of [0, 1, 2, 3, 4, 5, 6, 7]) for (const l of t < .6 ? [0, 1, 2, 3] : [2, 3]) {
      const q = a * Math.PI / 4;
      mark(Math.cos(q) * (r + l), 6 + Math.sin(q) * (r + l), l < 2 ? WHITE : "#ffd98a");
    }
  }
  // The bounce: a puff to each side of the mat.
  const b = span(k, LAND, LAND + 9);
  if (b >= 0 && b < 1) for (const q of [-1, 1]) {
    const x = 4 + q * (7 + 4 * swing(b)), h = -21 + Math.round(3 * b);
    mark(x, h, WHITE); mark(x + q, h + 1, PALE); mark(x, h + 2, WHITE); mark(x - q, h, PALE);
  }
  // Two notes, whistled as if nothing had happened.
  for (const from of [214, 232]) {
    const n = span(k, from, from + 18);
    if (n < 0 || n >= 1) continue;
    const x = 11 + Math.round(Math.sin(n * 6)) + Math.round(3 * n), h = -10 + Math.round(10 * n);
    for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1], [2, 1], [2, 2], [2, 3], [2, 4], [3, 4], [4, 3]]) mark(x + i, h + j, INKY);
  }
  return m;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [{ x: 0, y: NEAR, draw: trough }, { x: 0, y: NEAR - .01, draw: marks }],
} satisfies Act;
