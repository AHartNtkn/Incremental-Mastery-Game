import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";

// Times three in the great watering can of the Times-Three Nursery (buildings/along.1). A diver comes up out of the water,
// mask pushed up and dripping, leans down and calls one heart into it, and listens: three come back. Delighted, they call
// two: six, in two threes. A deep breath, and three: nine pour up round them in three threes, and the wind of it pulls
// their mask down over their eyes. A polite bow to the can, and they sink with one last bubble.
//
// (0, 0) is the middle of the water. Nothing of theirs comes down as far as the front rim: they are cut off at the
// waterline, a little before the middle, and all that lies on the water is kept inside it (WATER, read off the pixels of
// building.png and gold.png).

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}
const within = (k: number, a: number, b: number) => k >= a && k < b;

const LOOP = 384;
/** How far toward us of the middle they come up. */
const DY = -.3;
/** All under; and how much further down than usual they are, as they call, breathe and bow. */
const UNDER = 1, DIP: Way = [
  [44, 0], [50, .22], [62, .22], [68, 0],
  [124, 0], [130, .22], [148, .22], [154, 0],
  [214, 0], [226, -.22], [230, -.22], [236, .25], [256, .25], [262, 0],
  [332, 0], [340, .65], [350, .65], [357, 0],
];
/** How much of them is still under: 1 all, 0 none. */
const DEEP: Way = [[10, UNDER], [32, 0], [358, 0], [372, UNDER]];
const HOPS: Way = [[114, 0], [118, .25], [122, 0], [126, .2], [130, 0]];

function pose(_seat: number, k: number): Pose {
  let arms: Arm[] = [];
  // A hand behind the ear.
  if (within(k, 66, 82) || within(k, 154, 168) || within(k, 262, 270)) arms = [[-1, .3, .05, .32]];
  // Delighted.
  else if (within(k, 114, 130) || within(k, 206, 214)) arms = [[-1, .3, .05, .34], [1, .3, .05, .34]];
  // Calling, a hand each side of the mouth.
  else if (within(k, 46, 64) || within(k, 128, 150) || within(k, 234, 258)) arms = [[-1, -.04, .3, .2], [1, -.04, .3, .2]];
  // Filling up.
  else if (within(k, 218, 234)) arms = [[-1, .46, 0, .06], [1, .46, 0, .06]];
  // The bow: one arm across.
  else if (within(k, 334, 356)) arms = [[1, -.3, .32, .04], [-1, .34, 0, .04]];
  const blink = within(k, 36, 38) || within(k, 98, 100) || within(k, 190, 192) || within(k, 219, 233) || within(k, 338, 352);
  const look: [number, number] | undefined = within(k, 46, 66) || within(k, 128, 154) || within(k, 234, 260) ? [0, -1]
    : within(k, 66, 82) || within(k, 154, 168) ? [1, 0] : within(k, 82, 114) || within(k, 170, 206) || within(k, 270, 300) ? [0, 1] : undefined;
  return {
    dy: DY, arms, blink, look,
    sunk: SUNK,
    lean: on([[64, 0], [70, -.09], [82, -.09], [88, 0], [152, 0], [158, -.09], [170, -.09], [176, 0]], k) || undefined,
    hold: (s, p) => {
      const top = Math.max(...s.list.filter((q) => q.colour !== BLACK).map((q) => q.hi[2]));
      const eye = p.eyeline ?? top - .28;
      // Chest up, the eyes always well clear (even bowing), and further out for one who is only a stalk down there.
      let usual = Math.min(Math.max(.42, eye - .9), eye - .45);
      const wide = (z: number) => { const at = s.list.filter((q) => q.colour !== BLACK && q.lo[2] <= z && q.hi[2] >= z); return at.length ? Math.max(...at.map((q) => q.hi[0])) - Math.min(...at.map((q) => q.lo[0])) : 0; };
      while (usual < eye - .55 && wide(usual + .1) < .5) usual += .05;
      const depth = Math.min(usual + on(DIP, k), Math.max(usual, eye - .3)), under = on(DEEP, k);
      p.pose.hop = SUNK - (depth + (SUNK - .2 - depth) * under) + on(HOPS, k);
      return [...gear(s, p, k, eye), ...drips(k, eye)];
    },
  };
}

const SUNK = 3.4, BLACK = "#2b2140";
const UP = 10 * Math.SQRT1_2;
const FRAME = "#e16052", GLASS = "#aee0f0", GLINT = "#faf3e0", TUBE = "#fbcd68", INK = "#2b2140";

/** Their mask, pushed up on the forehead, and the snorkel beside it. The nine pull it down, askew. */
function gear(s: Solids, p: Body, k: number, eye: number): Dot[] {
  const front = Math.max(.1, ...s.list.filter((q) => q.colour !== BLACK && q.lo[2] <= eye && q.hi[2] >= eye && q.lo[0] <= .2 && q.hi[0] >= -.2).map((q) => -q.lo[1])) + .03;
  const x = p.at(eye)[0], down = on([[302, 0], [305, -.08], [312, 1]], k), dots: Dot[] = [];
  /** A pixel so many right of their middle and above their eyes. */
  const at = (i: number, j: number, c: string) => dots.push([x + (i + .5) / 10, -front, eye + j / UP, c]);
  const low = Math.round(4 - down * 5);
  const shape = [".ffffffff.", "fgwggfgggf", "fggggfgggf", ".ffff.fff."];
  shape.forEach((line, j) => [...line].forEach((c, i) => {
    if (c === ".") return;
    // Askew once it has come down: its right side a pixel lower.
    const tilt = down > .9 && i >= 5 ? -1 : 0;
    at(i - 5, low + 2 - j + tilt, c === "f" ? FRAME : c === "w" ? GLINT : GLASS);
  }));
  // The strap, to each side.
  for (const i of [-7, -6, 5]) at(i, low + 1 - (down > .9 && i > 0 ? 1 : 0), INK);
  // The eyes, seen through the glass: wide.
  if (down > .9) for (const i of [-3, 2]) { at(i, 0, INK); if (i < 0) at(i, 1, INK); else at(i, -1, INK); }
  // The snorkel.
  for (let j = -1; j < 8; j++) at(6, j + low - 3, TUBE);
  at(6, low + 5, FRAME); at(6, low + 6, FRAME); at(7, low + 6, FRAME);
  return dots;
}

/** Water off them as they come up, and after. */
function drips(k: number, eye: number): Dot[] {
  if (!within(k, 22, 66)) return [];
  const dots: Dot[] = [];
  for (const [side, from, high] of [[-6, 24, .25], [5, 29, .1], [-4, 36, -.1], [6, 41, .4], [-7, 46, .15], [4, 52, -.2]]) {
    const t = k - from;
    if (t < 0 || t > 12) continue;
    const z = eye + high - (t * t) / 130;
    dots.push([side / 10, -.6, z, "#aee0f0"], [side / 10, -.6, z + .14, "#faf3e0"]);
  }
  return dots;
}

// ------------------------------------------------------------------------------------------------ the air and the water

/** Where the pieces are sorted, and the whole height they are at (the water and its place), for the rounding to match. */
const FLOOR = 2.0 + 7.9;
const origin = (y: number) => Math.round(-(FLOOR + y) * UP);
type Marks = Map<string, [number, number, string]>;
/** A pixel so many right of the water's middle and below it. */
const mark = (m: Marks, x: number, row: number, colour: string) => m.set(`${x},${row}`, [x, row, colour]);
function air(y: number, build: (m: Marks) => void): Dot[] {
  const m: Marks = new Map();
  build(m);
  return [...m.values()].map(([x, row, colour]): Dot => [(x + .5) / 10, 0, -(row + origin(0) - origin(y) + .5) / UP, colour]);
}

/** The water's left and right end in each row, from 8 above its middle. */
const WATER: [number, number][] = [[-4, 3], [-7, 6], [-8, 7], [-9, 8], [-10, 9], [-11, 10], [-11, 10], [-11, 10], [-11, 10], [-11, 10], [-10, 9], [-10, 9], [-9, 8], [-7, 6], [-5, 4]];
function onWater(m: Marks, x: number, row: number, colour: string) {
  const w = WATER[row + 8];
  if (w && x >= w[0] && x <= w[1]) mark(m, x, row, colour);
}
const LINE = Math.round(-DY * UP);
const FOAM = "#aee0f0", SWELL = "#7bb4e0";
/** A flat ring on the water; `half`: only what is behind (-1) or before (1) its middle. */
function ripple(m: Marks, cx: number, cy: number, rx: number, ry: number, colour: string, half: -1 | 0 | 1 = 0) {
  for (let i = 0; i < 80; i++) {
    const a = (i / 80) * Math.PI * 2, y = Math.sin(a) * ry;
    if (half && y * half < 0) continue;
    onWater(m, Math.round(cx + Math.cos(a) * rx - .5), Math.round(cy + y), colour);
  }
}

/** A heart, with a dark edge: small as they call it, big as it comes back. */
const HEARTS = [
  [".#.#.", "#####", ".###.", "..#.."],
  [".##.##.", "#o#####", "#######", ".#####.", "..###..", "...#..."],
];
function heart(m: Marks, cx: number, cy: number, big: 0 | 1) {
  const shape = HEARTS[big], w = shape[0].length, left = Math.round(cx - w / 2), top = Math.round(cy - shape.length / 2);
  const inside = shape.flatMap((line, j) => [...line].flatMap((c, i): [number, number, string][] => (c === "." ? [] : [[left + i, top + j, c]])));
  for (const [x, y] of inside) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) mark(m, x + dx, y + dy, "#6f0f32");
  for (const [x, y, c] of inside) mark(m, x, y, c === "o" ? "#faf3e0" : "#ea6f8d");
}

/** The calls: when each leaves their mouth, and where on the water it goes in. */
const FALL = 12;
const CALLS: [number, number][] = [[50, 0], [132, -6], [140, 6], [238, -7], [244, 0], [250, 7]];
/** The answers: a three, round where it hangs. */
const THREE: [number, number][] = [[0, -5], [-5, 3], [5, 3]];
/** When the hearts of each echo start to rise, how long they take, where their threes hang, and when they burst. */
const ECHOES: { from: number; apart: number; rise: number; at: [number, number][]; gone: number }[] = [
  { from: 76, apart: 7, rise: 16, at: [[0, -25]], gone: 114 },
  { from: 164, apart: 5, rise: 16, at: [[-19, -15], [19, -15]], gone: 208 },
  { from: 262, apart: 4, rise: 22, at: [[-22, -12], [0, -32], [22, -12]], gone: 328 },
];

function echoes(m: Marks, k: number) {
  for (const e of ECHOES) {
    if (k < e.from || k >= e.gone + 9) continue;
    e.at.forEach(([X, Y], g) => THREE.forEach(([dx, dy], i) => {
      const t = (k - e.from - (g * 3 + i) * e.apart) / e.rise, x = X + dx, y = Y + dy;
      if (t < 0) return;
      if (k >= e.gone) {
        // All at once into sparks.
        const r = 1 + Math.floor((k - e.gone) / 2);
        for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) mark(m, Math.round(x + a * r), Math.round(y + b * r), r < 3 ? "#ffeea2" : "#f7ead2");
        return;
      }
      // Up out of the water beside them, up first and then over to its place, like a fountain's drops.
      const u = Math.min(1, t), bob = t >= 1 ? Math.round(Math.sin((k + i * 7 + g * 11) / 6) * .6) : 0;
      const sx = x < 0 || (x === 0 && g % 2 === 0) ? -9 : 8;
      heart(m, sx + (x - sx) * u * u, 3 + (y - 3) * Math.sin((u * Math.PI) / 2) + bob, u < .3 ? 0 : 1);
      // Where it left the water.
      if (t < .5) ripple(m, sx, 3, 2 + t * 7, 1 + t * 2, FOAM);
    }));
  }
}

/** Their calls going down into the water, and the rings from them. */
function calls(m: Marks, k: number) {
  for (const [c, x] of CALLS) {
    const t = (k - c) / FALL;
    if (within(t, 0, 1)) heart(m, x * ease(t), 4 * t * t, 0);
    const r = (k - c - FALL) / 14;
    if (within(r, 0, 1)) {
      ripple(m, x, 4, 2 + r * 8, 1 + r * 3, r < .6 ? "#faf3e0" : SWELL);
      if (r > .3) ripple(m, x, 4, r * 7, r * 2.5, FOAM);
    }
  }
}

/** A bubble, rising off the water and gone with a pop. */
function bubble(m: Marks, k: number, from: number, x: number, row: number, high: number, long: number) {
  const t = (k - from) / long;
  if (!within(t, 0, 1)) return;
  const y = Math.round(row - high * t), X = x + Math.round(Math.sin(t * 7));
  if (t > .86) { for (const [a, b] of [[2, 0], [-2, 0], [0, 2], [0, -2]]) mark(m, X + a, y + b, FOAM); return; }
  [".oo.", "ow.o", "o..o", ".oo."].forEach((line, j) => [...line].forEach((c, i) => {
    if (c !== ".") mark(m, X - 2 + i, y - 2 + j, c === "w" ? "#faf3e0" : FOAM);
  }));
}

/** The waterline round them: how wide, by how far they are up. */
const broad = (k: number) => (1 - on(DEEP, k)) * 8.5;
function surface(k: number, half: -1 | 1): Dot[] {
  return air(half < 0 ? .1 : -.5, (m) => {
    const w = broad(k), sway = Math.sin(k / 7) * .4;
    if (w > 2) {
      ripple(m, 0, LINE, w + sway, 2.4, half > 0 ? FOAM : SWELL, half);
      if (half > 0) ripple(m, 0, LINE - 1, w - 2, 1.2, SWELL, 1);
    }
    if (half < 0) return;
    // The splash of coming up and of going under.
    for (const c of [16, 24, 362]) {
      const t = (k - c) / 16;
      if (within(t, 0, 1)) ripple(m, 0, LINE, 4 + t * 8, 1.5 + t * 3, t < .5 ? "#faf3e0" : FOAM);
    }
    calls(m, k);
  });
}

function sky(k: number): Dot[] {
  return air(-.7, (m) => {
    echoes(m, k);
    // Before they come up, and one last one after.
    bubble(m, k, 0, -3, 2, 7, 12);
    bubble(m, k, 6, 3, 3, 9, 12);
    bubble(m, k, 368, 0, 1, 12, 16);
  });
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: .1, draw: (_, k) => surface(k, -1) },
    { x: 0, y: -.5, draw: (_, k) => surface(k, 1) },
    { x: 0, y: -.7, draw: (_, k) => sky(k) },
  ],
} satisfies Act;
