/** A small moment on the red carpet of King Eleven's palace: someone slips up to the door, draws themselves up and comes
 *  down it like royalty, eyes closed, a white-gloved hand turning slowly, posing to the left, to the right and back over
 *  the shoulder for a crowd that isn't there. Then one pair of hands claps, off to the side. They freeze, look, turn pink,
 *  hide their face, peek once and scuttle back to the door. All that was slow, tall, wide and proud is then quick, small,
 *  closed and bashful. */
import type { Dot, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 300;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** A value that rests between moves: each [from, to, value] is eased to from the one before. */
const track = (k: number, moves: [from: number, to: number, value: number][]) => {
  let v = 0;
  for (const [a, b, to] of moves) if (k > a) v = mix(v, to, ease(k, a, b));
  return v;
};

/** The frames at which things happen. */
const LEFT = 68, RIGHT = 108, BACK = 144, BOW = 170, CLAP = 188, SEEN = 196, HIDE = 208, PEEK = 232, FLEE = 246, CALM = 270;
/** Up the carpet toward the door, and across it. The seat is near the front, building.json's `at`. */
const Y = (k: number) => track(k, [[6, 26, .7], [44, LEFT, .4], [92, RIGHT, .2], [132, BACK, 0], [FLEE, 264, .72], [278, 298, 0]]);
const X = (k: number) => track(k, [[44, LEFT, -.3], [92, RIGHT, .3], [132, BACK, 0]]);

const GLOVE = "#faf3e0", INK = "#0d021e", PINK = "#e16052", PALE = "#eeada4", GOLD = "#e3b347";

/** The left glove over a face, fingers up and in; mirrored for the right. */
const MITTEN = [
  "..oo.",
  ".owwo",
  "owwwo",
  "owwo.",
  ".oo..",
];

const REST: Arm[] = [[-1, .12, 0, -.32], [1, .12, 0, -.32]];
/** The royal wave: the hand high and wide, turning round as slowly as can be. */
const wave = (k: number, side: -1 | 1, up: number): Arm => {
  const a = k / 28 * 2 * Math.PI;
  return [side, mix(.12, .38 + .09 * Math.sin(a), up), 0, mix(-.32, .39 + .05 * Math.cos(a), up)];
};
/** The hand on the hip. */
const HIP = (side: -1 | 1): Arm => [side, .24, .02, -.24];

/** A four-pointed gleam, a pixel a letter, that opens and closes. */
const gleam = (x: number, z: number, t: number): Dot[] => {
  if (t <= 0 || t >= 1) return [];
  const r = t < .25 || t > .75 ? 1 : 2, dots: Dot[] = [[x, -.6, z, GLOVE]];
  for (let i = 1; i <= r; i++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push([x + a * i / 10, -.6, z + b * i * .1414, GOLD]);
  return dots;
};

/** How far the hands have come up over the face, and how far one of them has slipped down to peek. */
const hidden = (k: number) => ease(k, HIDE, HIDE + 7) - ease(k, CALM + 2, CALM + 10);
const peek = (k: number) => Math.max(ease(k, PEEK, PEEK + 4) - ease(k, PEEK + 9, PEEK + 13), ease(k, 265, 268) - ease(k, 273, 276));
const blush = (k: number) => ease(k, SEEN + 6, HIDE) - ease(k, 280, 296);

const held = (k: number): Hold => (s, p, hands) => {
  const dots: Dot[] = [], body = s.list.filter((q) => q.hi[0] - q.lo[0] > .16);
  const eyes = p.eyeline ?? Math.max(...body.map((q) => q.hi[2])) - .5;
  const level = body.filter((q) => q.lo[2] <= eyes + .1 && q.hi[2] >= eyes - .2);
  const front = Math.max(.12, ...level.map((q) => -q.lo[1])), wide = Math.max(.25, ...level.map((q) => q.hi[0]));
  const h = hidden(k);
  // White gloves, as royalty wears; over the face they are drawn with arms of their own.
  if (h <= 0 && k >= 30 && k < 286) for (const [x, y, z] of hands) s.ball(GLOVE, x, y - .03, z, .14);
  // Pink cheeks, spreading, just outside where the hands go.
  const b = blush(k);
  const cheeks: Dot[] = [];
  if (b > 0 && p.face === 0) for (const q of [-1, 1]) {
    const x = q * Math.min(.26, wide - .12), y = -front - .2, z = eyes - .2 - .2 * Math.min(1, h);
    cheeks.push([x, y, z, PINK]);
    if (b > .5) cheeks.push([x + q * .1, y, z, PINK], [x, y, z - .14, PALE], [x + q * .1, y, z - .14, PALE]);
  }
  if (h > 0) for (const [i, q] of ([-1, 1] as const).entries()) {
    const from: V3 = hands[i], drop = q === 1 ? peek(k) : 0;
    const to: V3 = [q * (.17 + .14 * drop), -front - .1, eyes + .15 - .36 * drop];
    const at = [0, 1, 2].map((n) => mix(n === 2 ? from[2] - .32 : n === 0 ? from[0] + q * .1 : from[1], to[n], h)) as V3;
    // The elbow stays out to the side and low.
    const elbow: V3 = [q * (wide + .06), (from[1] + at[1]) / 2 - .06, Math.min(from[2], at[2]) - .2];
    for (let n = 0; n <= 10; n++) {
      const t = n / 10;
      s.ball("black", ...([0, 1, 2].map((c) => mix(mix(from[c], elbow[c], t), mix(elbow[c], at[c], t), t)) as V3), .075);
    }
    // The glove is placed pixel by pixel, white to its edge, to show over any colour of face.
    MITTEN.forEach((row, j) => [...row].forEach((c, n) => {
      if (c !== ".") dots.push([at[0] - q * (n - 2) / 10, at[1] - .04, at[2] + (2 - j) * .1414, c === "w" ? GLOVE : "#83364f"]);
    }));
  }
  dots.push(...cheeks);
  // Over the shoulder: one eye peeps back round the side of them, with a lash; then a wink.
  if (p.face === 2 && k >= BACK && k < BOW) {
    const x = wide - .12, y = -front - .05, wink = k >= BACK + 12 && k < BACK + 18;
    if (wink) dots.push([x - .1, y, eyes, INK], [x, y, eyes, INK], [x + .1, y, eyes + .14, INK]);
    else dots.push([x - .1, y, eyes, GLOVE], [x - .1, y, eyes + .14, GLOVE], [x, y, eyes, INK], [x, y, eyes + .14, INK], [x + .1, y, eyes + .28, INK]);
    dots.push([x, y, eyes - .28, PINK], [x + .1, y, eyes - .28, PINK]);
  }
  // A little gleam of glory at each pose.
  dots.push(...gleam(-wide - .55, eyes + .75, span(k, LEFT + 4, LEFT + 20)), ...gleam(wide + .55, eyes + .75, span(k, RIGHT + 4, RIGHT + 20)),
    ...gleam(-wide - .3, eyes + .55, span(k, BACK + 8, BACK + 24)));
  return dots;
};

function pose(_seat: number, k: number): Pose {
  const p: Pose = { dx: X(k), dy: Y(k), arms: REST, hold: held(k), blink: k === 2 || k === 3 || k === 296 };
  const walk = (face: 0 | 2, every: number) => { p.face = face; p.step = Math.floor(k / every) % 4; };
  if (k >= 6 && k < 26) walk(2, 4);
  else if (k >= 30 && k < CLAP + 6) {
    // Up on their toes, chin high, eyes closed: royalty.
    p.hop = .1 * ease(k, 30, 40);
    p.blink = k >= 34;
    const up = ease(k, 32, 46);
    p.arms = [REST[0], wave(k, 1, up)];
    if (k >= 44 && k < LEFT || k >= 92 && k < RIGHT || k >= 132 && k < BACK) { p.step = Math.floor(k / 6) % 4; p.hop = .06; }
    else if (k >= LEFT && k < 92) {
      // To the left.
      const t = ease(k, LEFT, LEFT + 8) - ease(k, 86, 92);
      p.arms = [[-1, mix(.12, .5, t), 0, mix(-.32, .38, t)], t > .5 ? HIP(1) : wave(k, 1, 1 - t)];
      p.lean = -.12 * t;
    } else if (k >= RIGHT && k < 132) {
      // To the right.
      const t = ease(k, RIGHT, RIGHT + 8) - ease(k, 126, 132);
      p.arms = [t > .5 ? HIP(-1) : REST[0], [1, mix(.4, .5, t), 0, mix(.32, .42, t)]];
      p.lean = .12 * t;
    } else if (k >= BACK && k < BOW) {
      // And back over the shoulder.
      p.face = 2;
      p.arms = [HIP(-1), HIP(1)];
      p.lean = .1 * (ease(k, BACK, BACK + 8) - ease(k, BOW - 6, BOW));
    } else if (k >= BOW) {
      // The grandest wave of all, to everybody.
      const t = ease(k, BOW, BOW + 10);
      p.arms = [wave(k + 14, -1, t), wave(k, 1, 1)];
      // A clap! The hands stop where they are and the eyes fly open.
      if (k >= CLAP + 2) { p.arms = [wave(CLAP + 2 + 14, -1, 1), wave(CLAP + 2, 1, 1)]; p.blink = false; p.hop = .1 * (1 - ease(k, CLAP, CLAP + 6)); }
    }
  } else if (k >= CLAP + 6 && k < FLEE) {
    // Somebody saw? A look to the side, then back to us, and shrink.
    p.face = k >= SEEN && k < SEEN + 8 ? 1 : 0;
    const small = ease(k, HIDE - 2, HIDE + 5);
    p.sunk = .18 * small;
    // The waving hands come down, little by little.
    const down = ease(k, CLAP + 6, HIDE - 2);
    p.arms = hidden(k) > 0 ? [[-1, 0, 0, 0], [1, 0, 0, 0]] : ([-1, 1] as const).map((q, i): Arm => {
      const [, out, , up] = wave(CLAP + 2 + (i ? 0 : 14), q, 1);
      return [q, mix(out, REST[i][1], down), 0, mix(up, REST[i][3], down)];
    });
    p.lean = .1 * small + (k >= HIDE + 7 && k < PEEK ? .025 * Math.sin((k - HIDE) / 8 * 2 * Math.PI) : 0);
    p.blink = k >= HIDE + 6 && (k < PEEK + 3 || k >= PEEK + 10);
  } else if (k >= FLEE && k < CALM + 10) {
    // Scuttle, with tiny quick steps, and one more peek from the door.
    p.sunk = .18 * (1 - ease(k, CALM, CALM + 10));
    p.arms = hidden(k) > 0 ? [[-1, 0, 0, 0], [1, 0, 0, 0]] : REST;
    if (k < 264) { p.step = mod(Math.floor(k / 2), 4); p.lean = p.step % 2 ? 0 : p.step ? -.07 : .07; }
    else p.lean = .1 * (1 - ease(k, CALM, CALM + 10));
    p.blink = k < CALM + 4 && peek(k) < .5;
  } else if (k >= 278 && k < 298) walk(0, 5);
  return p;
}

/** One pair of hands, clapping somewhere off to the right: apart, then together with short strokes flying off. A letter
 *  a pixel: k ink, p palm. */
const APART = [
  "kk.......kk",
  "kpk.....kpk",
  "kppk...kppk",
  ".kppk.kppk.",
  "..kpk.kpk..",
  "...k...k...",
];
const CLAPPED = [
  ".....k.....",
  ".k...k...k.",
  "..k.....k..",
  "...kk.kk...",
  "k.kppkppk.k",
  "..kppkppk..",
  "...kpkpk...",
  "....kkk....",
];
function claps(_s: unknown, k: number): Dot[] {
  if (k < CLAP || k >= FLEE) return [];
  const rows = mod(k - CLAP, 9) < 4 ? APART : CLAPPED;
  return rows.flatMap((row, j) => [...row].flatMap((c, i): Dot[] => (c === "." ? [] : [[(i - 5) / 10, 0, .5 + (rows.length - 1 - j) * .1414, c === "p" ? PALE : INK]])));
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 0 }], least: 1,
  pose,
  stand: [{ x: 2.2, y: -.2, draw: claps }],
} satisfies Act;
