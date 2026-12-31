import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";

// The tunnel echo behind the lower train of the Equal-So-Far station (buildings/decide.4, yellow-wall.py): somebody cups
// their hands and calls choo-choo into an arch, rings of sound going in small and smaller, puts an ear to it, hears
// nothing, shrugs, turns to us and dusts off their hands. Behind them, out of quite another arch, the call comes back,
// big and bigger, and the last throws their hair up. They leap, spin round, and go and wave very politely into that arch.
//
// The wagons in front of them are pixels of building.png, copied exactly: columns and rows are the layer's.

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

const LOOP = 288;
/** The two calls, the three echoes, and the leap. */
const CALLS = [30, 50], ECHOES = [164, 176, 188], LEAP = 206;

// Where they stand, from the seat: at the calling arch, ear to it, and out in the open.
const DX: Way = [[8, 0], [22, -.3], [72, -.3], [86, -1.6], [132, -1.6], [148, -.4], [228, -.4], [244, -2.7], [268, -2.7], [286, 0]];
const WALKS: [number, number][] = [[8, 22], [72, 86], [132, 148], [228, 244], [268, 286]];
const HOP: Way = [[LEAP, 0], [LEAP + 7, .85], [LEAP + 11, .85], [LEAP + 17, 0]];
const LEAN: Way = [[24, 0], [28, -.08], [33, -.12], [40, -.06], [48, -.08], [53, -.12], [62, -.06], [68, 0], [86, 0], [94, -.14], [110, -.14], [114, 0], [116, 0], [120, .07], [128, .07], [132, 0], [244, 0], [250, .1], [262, .1], [268, 0]];

function pose(_seat: number, k: number): Pose {
  const walk = WALKS.find(([a, b]) => within(k, a, b));
  let face: Face = k < 8 ? 2 : k < 86 ? 3 : k < LEAP ? 0 : k < 244 ? 3 : k < 268 ? 2 : k < 286 ? 1 : 2;
  if (within(k, LEAP + 3, LEAP + 15)) face = ([1, 2, 3, 0] as const)[Math.floor((k - LEAP - 3) / 3)];
  else if (within(k, LEAP + 15, LEAP + 19)) face = 3;
  let arms: Arm[] = [];
  // Hands round the mouth, the far one low so that it stays under the chin.
  if (within(k, 24, 68)) arms = [[1, -.08, .3, .22], [-1, -.2, .24, .16]];
  // A hand behind the ear.
  else if (within(k, 90, 114)) arms = [[-1, .24, 0, .34], [1, .08, 0, -.36]];
  // Well, nothing.
  else if (within(k, 117, 130)) arms = [[-1, .42, .05, .04], [1, .42, .05, .04]];
  // Dusting them off: one up, one down, past each other.
  else if (within(k, 150, 200)) {
    const s = [.1, 0, -.1, 0][Math.floor(k / 3) % 4];
    arms = [[-1, -.24, .3, -.1 + s], [1, -.24, .3, -.1 - s]];
  } else if (within(k, 200, LEAP)) arms = [[-1, .14, 0, -.3], [1, .14, 0, -.3]];
  else if (within(k, LEAP, LEAP + 17)) arms = [[-1, .32, 0, .32], [1, .32, 0, .32]];
  // A small wave, twice and a bit.
  else if (within(k, 247, 266)) arms = [[1, [.22, .32, .42, .32][Math.floor((k - 247) / 3) % 4], 0, .3]];
  const blink = [4, 5, 66, 100, 101, 122, 144, 145, 222, 223, 246].includes(k) || within(k, 152, 158) || within(k, 180, 184) || within(k, 256, 259);
  return {
    dx: on(DX, k), face, arms, blink,
    hop: on(HOP, k) || undefined,
    lean: on(LEAN, k) || undefined,
    step: walk ? Math.floor((k - walk[0]) / 3) % 4 : undefined,
    look: within(k, 92, 112) ? [-1, 0] : within(k, 196, LEAP) ? [-1, 1] : undefined,
    hold: (s, p, hands) => [...hair(s, p, k), ...specks(k, hands)],
  };
}

/** Their hair, thrown up by the last echo: three tufts standing on end, which settle again. */
function hair(s: Solids, p: Body, k: number): Dot[] {
  if (!within(k, 199, 224)) return [];
  const eye = p.eyeline ?? 1.2;
  const top = Math.max(eye + .2, ...s.list.filter((q) => q.lo[0] <= .15 && q.hi[0] >= -.15 && q.hi[2] > eye).map((q) => q.hi[2]));
  const tall = k < 201 ? 3 : k < 216 ? 5 : k < 220 ? 3 : 2, dots: Dot[] = [];
  for (const [x, spread, short] of [[-.25, -1, 1], [.05, 0, 0], [.35, 1, 1]]) {
    for (let i = 0; i < tall - short; i++) dots.push([x + (i > 1 ? spread * .1 : 0), -.3, top + .05 + i * .141, "#4e2c2f"]);
  }
  return dots;
}

/** A little dust off their palms. */
function specks(k: number, hands: [number, number, number][]): Dot[] {
  if (!within(k, 153, 198) || !hands.length) return [];
  const t = k % 6, [x, y, z] = hands[0], [X] = hands[1] ?? hands[0], mid = (x + X) / 2;
  if (t > 3) return [];
  return [-1, 1].flatMap((q): Dot[] => [[mid + q * (.45 + t * .08), y - .1, z - .05 + t * .07, "#faf3e0"], [mid + q * (.35 + t * .06), y - .1, z - .2, "#c8c1c8"]]);
}

// Pictures in the air are placed in pixels from where the seat's feet are: `x` right, `row` down. A stand standing `y`
// away has its own origin so many rows off.
const UP = 10 * Math.SQRT1_2, FLOOR = 2.4 + 3.06;
const origin = (y: number) => Math.round(-(FLOOR + y) * UP);
const dot = (y: number, x: number, row: number, colour: string): Dot => [(x + .5) / 10, 0, -(row + origin(0) - origin(y) + .5) / UP, colour];

const CREAM = "#faf3e0", RIM = "#5e448b", LILAC = "#b4abc2";
type Marks = Map<string, [number, number, string]>;
const mark = (m: Marks, x: number, row: number, colour: string) => m.set(`${x},${row}`, [x, row, colour]);

/** A ring of sound, `r` pixels round, with a dark edge under it so that it shows on the white wall. */
function ring(m: Marks, cx: number, cy: number, r: number) {
  const at: [number, number][] = [], wide = r * .85;
  for (let i = 0; i < 64; i++) {
    const a = (i / 64) * Math.PI * 2;
    at.push([Math.round(cx + Math.cos(a) * wide), Math.round(cy + Math.sin(a) * r)]);
  }
  for (const [x, y] of at) mark(m, x + 1, y + 1, RIM);
  for (const [x, y] of at) mark(m, x, y, CREAM);
}

/** A puff shaped like an engine's smoke, small to big. */
const PUFFS = [
  [".oo.", "o##o", ".oo."],
  [".oo...", "o##oo.", "o####o", ".oooo."],
  ["...ooo..", ".oo###o.", "o##o###o", "o######o", ".oooooo."],
];
function puff(m: Marks, cx: number, cy: number, size: number) {
  const shape = PUFFS[size];
  shape.forEach((line, j) => [...line].forEach((c, i) => {
    if (c !== ".") mark(m, Math.round(cx - line.length / 2) + i, Math.round(cy - shape.length / 2) + j, c === "o" ? RIM : j > shape.length / 2 ? LILAC : CREAM);
  }));
}

/** Their call: rings from the mouth into the arch, smaller as they go, and a puff of steam up from each. */
function calls(m: Marks, k: number) {
  for (const c of CALLS) {
    for (const n of [0, 1]) {
      const t = (k - c - n * 9) / 22;
      if (t < 0 || t >= 1) continue;
      ring(m, -12 - 15 * t, -9 - 2 * t, t > .85 ? 1.2 : 5 - 3.8 * t);
    }
    const t = (k - c) / 16;
    if (t >= 0 && t < 1) puff(m, -11 - 3 * t, -18 - 7 * t, t < .25 ? 1 : t < .65 ? 2 : t < .85 ? 1 : 0);
  }
}

/** The echo, out of the arch far to the left: [when, how big in the end, how far it gets]. */
const BACK: [number, number, number][] = [[ECHOES[0], 5, 9], [ECHOES[1], 7.5, 4], [ECHOES[2], 10.5, -4]];
function echo(m: Marks, k: number, n: number) {
  const [from, size, far] = BACK[n], t = (k - from) / 18;
  if (t < 0) return;
  // The first two go on behind them and are gone; the last stops round their head, and bursts.
  if (t < 1.25) {
    const x = -37 + (far + 37) * Math.min(1.25, t), y = -11 - 2 * Math.min(1, t);
    ring(m, x, y, 1.5 + (size - 1.5) * Math.min(1, t));
  }
}

function air(y: number, build: (m: Marks) => void): Dot[] {
  const m: Marks = new Map();
  build(m);
  return [...m.values()].map(([x, row, colour]) => dot(y, x, row, colour));
}

const BEHIND = .5, BEFORE = -.4;
/** While the last ring is round them. */
const ROUND = 201;

function behind(k: number): Dot[] {
  return air(BEHIND, (m) => {
    calls(m, k);
    for (const n of [0, 1, 2]) if (n < 2 || k < ROUND) echo(m, k, n);
    // A last puff of smoke out of the arch with the biggest.
    const t = (k - ECHOES[2]) / 16;
    if (t >= 0 && t < 1) puff(m, -36 + 3 * t, -18 - 7 * t, t < .2 ? 1 : t < .7 ? 2 : t < .85 ? 1 : 0);
  });
}

function before(k: number): Dot[] {
  return air(BEFORE, (m) => {
    if (k >= ROUND) echo(m, k, 2);
    // It bursts into little puffs on either side.
    const t = (k - ROUND - 8) / 12;
    if (t >= 0 && t < 1) for (const q of [-1, 1]) puff(m, -4 + q * (10 + 6 * t), -16 - 4 * t, t < .4 ? 1 : 0);
  });
}

/** The lower train's blocks that stand before whoever is here: the layer's column and row of each picture's corner. */
const WAGONS: [number, number, string[]][] = [
  [120, 65, [".bbbbbbbb.", ".bbbbbbbb.", "deeeeeeeed", "deeeeeeeed", "deeefffeed", "deeefffeed", "deeeeeeeed", "deeeeeeeed"]],
  [138, 70, ["gggggggg", "hhhhhhhg", "iiiiiiig"]],
  [152, 57, ["kkkkkkkkkk", "kllllllllk", "kmmmmmmmmk", "noooooooon", "noooooooon", "nooopppoon", "nooofffoon", "nooofffoon", "noooooooon", "qrrrrrrrrq", "sqqqqqqqqs", "noooooooon", "nooofffoon", "nooofffoon", "noooooooon", "noooooooon"]],
];
const INKS: Record<string, string> = {
  b: "#ffeea2", d: "#724f40", e: "#e3b347", f: "#c8c1c8", g: "#2f4f98", h: "#5596c4", i: "#7bb4e0", k: "#9e3443",
  l: "#e16052", m: "#f4964c", n: "#6f0f32", o: "#c34a48", p: "#faf3e0", q: "#10142b", r: "#4c3d48", s: "#0d021e",
};
const NEAR = -1.5;
// The layer's column 149 and row 69 are at the seat's feet.
const wagons: Dot[] = WAGONS.flatMap(([col, row, lines]) => lines.flatMap((line, j) =>
  [...line].flatMap((c, i): Dot[] => (c === "." ? [] : [dot(NEAR, col + i - 149, row + j - 69, INKS[c])]))));

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [
    { x: 0, y: BEHIND, draw: (_, k) => behind(k) },
    { x: 0, y: BEFORE, draw: (_, k) => before(k) },
    { x: 0, y: NEAR, draw: () => wagons },
  ],
} satisfies Act;
