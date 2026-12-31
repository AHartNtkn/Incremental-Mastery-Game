/** A small moment on the ribbon shop's path: someone slips in at the door and comes out a model, in a ribbon hat and a long
 *  ribbon scarf, nose in the air, hips swinging, one foot exactly in front of the other. Hand on hip, a turn each way, a
 *  twirl with the scarf sailing round, a kiss blown to nobody. Then their eyes slide to us: somebody watched. A deep blush,
 *  the scarf up over the face, and quick little steps backward in at the door. Out they come as they were. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";

const LOOP = 312;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** The frames at which things happen. */
const OUT = 40, WALK = 48, STOP = 96, LEFT = 110, RIGHT = 126, TWIRL = 142, KISS = 176, SEEN = 200, BLUSH = 218, COVER = 230, FLEE = 244, GONE = 270, HOME = 282;
/** From the seat to the doorway, back. */
const DOOR = 1.6;

// ---- What they wear and show. ----

const INK = "#0d021e", CREAM = "#faf3e0", SILK = "#368e90", DEEP = "#0e4560", LIGHT = "#54a89f", ROSE = "#e16052", PINK = "#eeada4", LIGHT_HAT = "#ac98c4";
const PER = 10 * Math.SQRT1_2;

/** Where their head, eyes and neck are, whatever their kind. */
function fit(s: Solids, p: Body) {
  const body = s.list.filter((q) => q.hi[0] - q.lo[0] > .16);
  const top = Math.max(...body.map((q) => q.hi[2]));
  // The scissors draw their own eyes and give no eyeline.
  const eyes = p.eyeline ?? Math.min(1.45, top - .4);
  const neck = Math.max(.5, eyes - .46);
  const level = (z: number) => body.filter((q) => q.lo[2] <= z && q.hi[2] >= z);
  const half = (z: number, i: 0 | 1, hi: boolean) => Math.max(.2, ...level(z).map((q) => (hi ? q.hi[i] : -q.lo[i])));
  return { top, eyes, neck, wide: half(neck, 0, true), front: half(neck, 1, false), deep: half(neck, 1, true), face: half(eyes, 1, false), brow: half(eyes, 0, true) };
}

/** A shape in pixels, a letter a pixel, its middle column at x and its lower row at z. */
const stamp = (rows: string[], inks: Record<string, string>, x: number, y: number, z: number): Dot[] =>
  rows.flatMap((row, j) => [...row].flatMap((c, i): Dot[] => (c === "." ? [] : [[x + (i - (row.length - 1) / 2) / 10, y, z + (rows.length - 1 - j) / PER, inks[c]]])));

/** The end of the scarf: which way it lies round them, how far it flies out and up. */
function trail(k: number): [angle: number, out: number, lift: number] {
  const rad = Math.PI / 180;
  if (k < TWIRL) {
    // Over the shoulder, trailing to one side; swung round by a turn, and fluttering as they walk.
    const face = k < LEFT ? 0 : k < RIGHT ? -1 : 1;
    const t = face < 0 ? ease(k, LEFT, LEFT + 8) : face > 0 ? ease(k, RIGHT, RIGHT + 8) : 0;
    const angle = face < 0 ? mix(20, -5, t) : face > 0 ? mix(-5, 175, t) : 20;
    return [angle * rad, 1, .1 * Math.sin(k / 5)];
  }
  if (k < KISS + 6) {
    // Round in one slow circle, lagging behind them.
    const t = ease(k, TWIRL, KISS + 6), fly = Math.sin(Math.PI * t);
    return [mix(175, 380, t) * rad, 1 + .15 * fly, .35 * fly];
  }
  return [20 * rad, 1, within(k, FLEE, GONE) ? .12 * Math.sin(k / 2) : 0];
}

const outfit = (k: number): Hold => (s, p, hands) => {
  const { top, eyes, neck, wide, front, deep, face, brow } = fit(s, p), mid = p.at(eyes)[0], nx = p.at(neck)[0];
  const up = p.up, z = neck + up, dots: Dot[] = [];
  // The scarf: a soft roll about the neck, and one long end flung out behind.
  for (let i = 0; i < 28; i++) {
    const a = i / 28 * 2 * Math.PI, c = Math.cos(a), n = Math.sin(a);
    s.ball("teal", nx + c * wide, n * (n < 0 ? front : deep), z + .03 * c, .13);
  }
  const [angle, out, lift] = trail(k);
  for (let i = 0; i <= 18; i++) {
    const t = i / 18, a = angle - .5 * t, r = out * t, c = Math.cos(a), n = Math.sin(a);
    const wave = .07 * Math.sin(t * 7 - k / 4) * t;
    const x = nx + c * (wide + r), y = n * ((n < 0 ? front : deep) + r), h = Math.max(.14, z + .3 * Math.sin(Math.PI * t) + wave + lift * t - .05 * t);
    s.ball(i % 6 >= 3 ? "cream" : "teal", x, y, h, .17 - .01 * t);
  }
  // The hat, pixel by pixel so that it never comes down over the eyes: a low crown with a cream ribbon round it, a wide
  // brim, and a great bow on one side. It sits on the top of the head as we see it.
  const skull = Math.max(...s.list.filter((q) => q.hi[0] - q.lo[0] > .3).map((q) => q.hi[2] + (q.lo[1] + q.hi[1]) / 2));
  const brim = Math.max(skull - .22, eyes - face + 4 / PER), hy = -face - .04;
  dots.push(...stamp([
    "........kk..kk.",
    "...kkkkkbbkkbbk",
    "..kaLaaakbppbk.",
    "..kaaaaakbbkbbk",
    "..kcccccckk.kk.",
    "kkaaaaaaaaakk..",
    "kaLLaaaaaaaaak.",
    ".kkkkkkkkkkkk..",
  ], { k: "#4d2b73", a: "#745f99", L: LIGHT_HAT, c: CREAM, b: PINK, p: ROSE }, p.at(top)[0] + .1, hy, brim - hy - 1 / PER));
  // Somebody watched: two eyes, wide, that slide round to us. Drawn over their own.
  const seen = k >= SEEN + 6 && k < GONE && p.face === 0;
  if (seen) {
    const slide = k < SEEN + 14 ? -1 : 0, y = -face - .01;
    for (const q of [-1, 1]) {
      for (let c = 0; c < 3; c++) for (let row = -1; row < 3; row++) {
        const corner = (c === 0 || c === 2) && (row === -1 || row === 2);
        if (!corner) dots.push([mid + q * (.1 + .1 * c) + (q < 0 ? 0 : -.1), y, eyes + row / PER, CREAM]);
      }
      const at = mid + (q < 0 ? -.2 : .1) + slide / 10;
      dots.push([at, y - .001, eyes, INK], [at, y - .001, eyes + 1 / PER, INK]);
    }
  }
  // A deep blush, spreading.
  if (k >= BLUSH && k < GONE && p.face === 0) {
    const t = ease(k, BLUSH, COVER), y = -face - .02;
    for (const q of [-1, 1]) {
      const x = (i: number) => mid + (q < 0 ? -i / 10 : (i - 1) / 10);
      for (let i = 2; i <= (t > .5 ? 4 : 3); i++) dots.push([x(i), y, eyes - 2 / PER, ROSE]);
      if (t > .7) for (let i = 2; i <= 4; i++) dots.push([x(i), y, eyes - 3 / PER, ROSE], [x(i), y, eyes - 1 / PER, PINK]);
    }
  }
  // The scarf pulled up over all but the eyes.
  const veil = ease(k, COVER, COVER + 8);
  if (veil > 0 && k < GONE) {
    const y = -Math.max(face, front) - .1, half = Math.round(Math.min(.6, Math.max(wide, .35)) * 10);
    const low = Math.round((eyes - neck) * PER) + 1, high = Math.round(mix(low, 2, veil));
    for (let row = high; row <= low; row++) for (let c = -half; c < half; c++) {
      const side = c === -half || c === half - 1, colour = side || row === low ? DEEP : row === high ? LIGHT : (c + row + 60) % 5 >= 3 ? CREAM : SILK;
      dots.push([mid + (c + .5) / 10, y, eyes - row / PER, colour]);
    }
    for (const q of [-1, 1]) dots.push(...stamp(["kk", "kk"], { k: "#38343f" }, mid + q * (half - 1) / 10, y - .01, eyes - (high + 1) / PER));
  }
  // The kiss: a little heart from their hand, off to nobody.
  const t = span(k, KISS + 10, SEEN + 10);
  if (t > 0 && t < 1) {
    const x = mid + .7 + .75 * swing(t), h = eyes - .2 + 1.1 * t + .08 * Math.sin(t * 12);
    const shape = t < .12 ? [".a.a.", "aaaaa", ".aaa.", "..a.."] : [".kk.kk.", "kaakaak", "kacaaak", "kaaaaak", ".kaaak.", "..kak..", "...k..."];
    dots.push(...stamp(shape, { a: ROSE, c: CREAM, k: "#6f0f32" }, x, -face - .2, h));
  }
  // Their hands again, where the scarf would hide them.
  if (within(k, KISS, KISS + 9) && hands[1]) dots.push(...stamp(["kk", "kk"], { k: "#38343f" }, hands[1][0], -face - .25, hands[1][2] - .07));
  return dots;
};

// ---- What they do. ----

const HIP = (side: -1 | 1): Arm => [side, .28, .02, -.22];
const EASY = (side: -1 | 1, swung = 0): Arm => [side, .18 + swung, 0, -.3 + swung * .5];

/** The catwalk: a slow step every twelve frames, each foot put down on the line in front of the other. */
function strut(k: number): Pose {
  const phase = (k - WALK) / 12, s = Math.sin(phase * Math.PI), c = Math.cos(phase * Math.PI);
  const leg = (q: -1 | 1): [number, number, number] => [-.16, .2 * q * c, Math.max(0, -q * s) * .14];
  return { legs: [leg(-1), leg(1)], dx: .1 * s, lean: -.11 * s, arms: [EASY(-1, .07 + .07 * s), EASY(1, .07 - .07 * s)], hop: .06 };
}

function model(k: number): Pose {
  // Nose in the air: eyes shut.
  const proud: Pose = { face: 0, blink: true, hop: .06 };
  if (k < WALK) return { ...proud, dy: DOOR, arms: [HIP(-1), HIP(1)] };
  if (k < STOP) return { ...proud, ...strut(k), dy: DOOR * (1 - span(k, WALK, STOP)) };
  if (k < LEFT) return { ...proud, lean: -.1 * ease(k, STOP, STOP + 6), arms: k < STOP + 4 ? [EASY(-1), EASY(1)] : [EASY(-1), HIP(1)] };
  if (k < RIGHT) return { ...proud, face: 3, arms: [HIP(-1), HIP(1)], lean: .09 * ease(k, LEFT, LEFT + 6), blink: !within(k, LEFT + 7, LEFT + 13) };
  if (k < TWIRL) return { ...proud, face: 1, arms: [HIP(-1), HIP(1)], lean: -.09 * ease(k, RIGHT, RIGHT + 6), blink: !within(k, RIGHT + 7, RIGHT + 13) };
  if (k < KISS) {
    // Round they go: facing right, away, left and to us again, arms out.
    const turn = Math.floor((k - TWIRL) / 8), face = ([1, 2, 3, 0, 0] as Face[])[turn];
    return { ...proud, face, hop: turn < 4 ? .14 : .06, arms: [[-1, .4, 0, .02], [1, .4, 0, .02]] };
  }
  if (k < SEEN) {
    // Fingers to the lips, and away with it.
    const lips = ease(k, KISS, KISS + 6), away = ease(k, KISS + 9, KISS + 15);
    return { ...proud, lean: .08 * away, arms: [HIP(-1), [1, mix(mix(.18, -.22, lips), .5, away), mix(.22 * lips, .05, away), mix(mix(-.3, .2, lips), .25, away)]] };
  }
  // Somebody saw! Everything stops.
  const still: Pose = { face: 0, lean: .08 * (1 - ease(k, BLUSH, BLUSH + 8)), arms: [HIP(-1), [1, .5, .05, .25]], look: k < SEEN + 6 ? [1, 0] : undefined };
  if (k < BLUSH) return { ...still, blink: k < SEEN + 3 };
  const clutch: Arm[] = [[-1, 0, .28, .05], [1, 0, .28, .05]];
  if (k < COVER) return { face: 0, arms: [EASY(-1), EASY(1)], blink: within(k, BLUSH + 6, BLUSH + 8) };
  if (k < FLEE) return { face: 0, arms: clutch, blink: within(k, COVER + 10, COVER + 12) };
  // Backward, in quick little steps, never taking their eyes off us.
  const step = mod(Math.floor((k - FLEE) / 2), 4);
  return { face: 0, arms: clutch, step, lean: step % 2 ? 0 : step ? -.05 : .05, dy: DOOR * span(k, FLEE, GONE - 2) };
}

/** Through the doorway only so much of them shows, more as they come out from it. */
function through(p: Pose): Pose {
  const clear = DOOR - (p.dy ?? 0);
  if (clear < .6) p.within = [-.6 - clear * 2, .6 + clear * 2, -1, 1.75 + clear * 4];
  return p;
}
const AWAY: Pose = { dy: DOOR, within: [0, 0, 0, 0] };

function pose(_seat: number, k: number): Pose {
  // In at the door, as they are.
  if (k < 4) return { blink: k === 2 };
  if (k < 24) return through({ face: 2, step: Math.floor(k / 3) % 4, dy: DOOR * span(k, 4, 22) });
  if (k < OUT) return AWAY;
  if (k < GONE) return through({ ...model(k), hold: outfit(k) });
  if (k < HOME) return AWAY;
  // And out again, nothing to see here.
  if (k < HOME + 22) return through({ face: 0, step: Math.floor(k / 4) % 4, dy: DOOR * (1 - span(k, HOME, HOME + 22)), look: k < HOME + 14 ? [1, 0] : [-1, 0] });
  return { blink: k === LOOP - 3 };
}

// ---- The shop's door, drawn open over the one in its picture (building.png and red-door.png: columns 134 to 145, rows 96 to 107). ----

/** How far open it is: shut, ajar, open. */
const open = (k: number) => {
  let most = 0;
  for (const [from, to] of [[14, 30], [OUT - 6, WALK + 22], [FLEE + 10, GONE + 6], [HOME - 6, HOME + 18]]) {
    if (within(k, from, to)) most = Math.max(most, k < from + 4 || k >= to - 4 ? 1 : 2);
  }
  return most;
};
const px = (col: number, row: number, colour: string): Dot => [(col - 140 + .5) / 10, 0, (108 - row - .5) / PER, colour];
/** The doorway with its leaf swung in to the left: dark within, the leaf narrower the further it is open. */
const doorway = (leaf: string, edge: string, knob: string) => (_s: Solids, k: number): Dot[] => {
  const o = open(k), dots: Dot[] = [];
  if (!o) return dots;
  const wide = o === 1 ? 8 : 3;
  for (let col = 134; col < 146; col++) for (let row = 96; row < 108; row++) {
    const i = col - 134, inside = row === 96 || i >= 10 ? "#30151b" : INK;
    dots.push(px(col, row, i < wide - 1 ? leaf : i === wide - 1 ? edge : inside));
  }
  dots.push(px(134 + wide - 2, 103, knob));
  return dots;
};

/** A stand here has its picture's foot on row 108 of the building's. */
const SILL = DOOR + .1;

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: SILL, draw: doorway("#3a2532", "#724f40", "#c39d63") },
    { needs: "red-door", x: 0, y: SILL - .001, draw: doorway("#9e3443", "#c34a48", "#e3b347") },
  ],
} satisfies Act;
