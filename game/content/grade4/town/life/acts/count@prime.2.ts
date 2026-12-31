/** A small moment at King Eleven's palace: tube 7 holds one group of seven, and four left over in red. Someone points up
 *  at the red, which lights part by part, one, two, three, four, and a red piece for each pops up over their head. They
 *  turn to us, take the four between their hands and push with all their might to squash them into a seven, red in the
 *  face and trembling. Boing: four again. They let them go, turn back to the tube, and bow to it twice. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";

const LOOP = 228;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));

/** The building's picture (building.png): the red on tube 7 is its columns 169 to 177 and rows 60 to 67, two rows to each
 *  of the four; the ground at the building's front is row 108 and its middle column 140. The seat is building.json's
 *  `at`, [3, -.8, 0]; the glow is drawn about a point at x = 3.4 on the front. */
const SEAT = { x: 3, y: -.8 }, TUBE = 3.4, MID = 140, GROUND = 108;

/** When each of the four is counted, from the bottom one up; when the glow goes out, and the light of each column of it,
 *  the upper row of a part and the lower. */
const COUNT = [26, 44, 62, 80], OUT = 196;
const UPPER = ["#e16052", "#ffeea2", "#ffeea2", "#ffeea2", "#f9cc69", "#f9cc69", "#f9cc69", "#f4964c", "#e16052"];
const LOWER = ["#c34a48", "#f9cc69", "#f9cc69", "#f9cc69", "#f4964c", "#f4964c", "#f4964c", "#e16052", "#c34a48"];
/** Half lit, while a glow swells or dies. */
const SOFT = ["#c34a48", "#e16052", "#e16052", "#e16052", "#d57c47", "#c34a48", "#c34a48", "#c34a48", "#9e3443"];

function glow(_s: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  const put = (px: number, py: number, c: string) => void dots.push([(px + .5 - MID - TUBE * 10) / 10, 0, (GROUND - py - .5) / (10 * Math.SQRT1_2), c]);
  COUNT.forEach((at, n) => {
    const since = k - at, left = OUT + n * 2 - k;
    if (since < 0 || left <= 0) return;
    const row = 66 - 2 * n, soft = since < 3 || left <= 6;
    for (let i = 0; i < 9; i++) {
      put(169 + i, row, soft ? SOFT[i] : UPPER[i]);
      put(169 + i, row + 1, soft ? SOFT[i] : LOWER[i]);
    }
    // A twinkle each side of the one just said.
    if (since >= 2 && since < 13) for (const [x, y] of [[167, 0], [166, 0], [179, 0], [180, 0], [167, -2], [179, -2], [167, 2], [179, 2]]) put(x, row + y, "#ffeea2");
  });
  return dots;
}

const DOWN: Arm[] = [[-1, .12, 0, -.32], [1, .12, 0, -.32]];

/** A red piece, `w` pixels wide and `h` tall inside its dark edge, its middle at column `x` and row `y` from the figure's
 *  own middle and ground. */
function piece(x: number, y: number, w: number, h: number): [number, number, string][] {
  const out: [number, number, string][] = [], left = Math.round(x - w / 2), top = Math.round(y - h / 2);
  for (let j = -1; j <= h; j++) for (let i = -1; i <= w; i++) {
    const edge = i < 0 || j < 0 || i === w || j === h;
    if (edge && (i < 0 || i === w) && (j < 0 || j === h)) continue;
    out.push([left + i, top + j, edge ? "#4e0632" : j === 0 || i === 0 ? "#e16052" : "#c34a48"]);
  }
  return out;
}

/** The seven they are after. */
const SEVEN = ["xxxxx", "xxxxx", "...xx", "..xx.", ".xx..", ".xx..", ".xx.."];

/** How hard they push, 0 to 1. */
const push = (k: number) => ease(k, 118, 138) * (1 - ease(k, 154, 157));

const held = (k: number) => (s: Solids, p: Body, hands: [number, number, number][]): Dot[] => {
  const dots: Dot[] = [], y = -.75;
  const put = (px: number, py: number, c: string, depth = y) => void dots.push([(px + .5) / 10, depth, (-py - .5) / (10 * Math.SQRT1_2) - depth, c]);
  const top = Math.max(...s.list.filter((q) => q.hi[0] - q.lo[0] > .155).map((q) => q.hi[2]));
  // How high the eyes and the hands are on the screen: a thing nearer us sits lower there.
  const front = -Math.min(...s.list.filter((q) => q.hi[0] - q.lo[0] > .155).map((q) => q.lo[1]));
  const eyes = (p.eyeline ?? top * .7) - front;
  const force = push(k);

  // The four: over the head as they are counted, down into the hands, and up and away.
  const down = ease(k, 96, 112) - ease(k, 176, 188);
  const chest = Math.max(0, Math.min(hands.length ? (hands[0][1] + hands[0][2] + hands[1][1] + hands[1][2]) / 2 : .6, eyes - .62));
  const reach = hands.length ? (Math.abs(hands[1][0] - hands[0][0]) * 10) / 2 : 6;
  const apart = Math.min(5, Math.max(3.6, (reach - 1) / 2));
  // Boing: thrown wide, and settling.
  const after = k - 154, boing = after >= 0 && after < 20 ? 3.5 * Math.exp(-after / 6) * Math.cos(after * .7) : 0;
  const gap = mix(apart, 2.1, force) + boing, shake = force > .8 ? mod(Math.floor(k / 2), 2) : 0;
  const w = force > .6 ? 2 : 3, h = 3 + Math.round(force);
  for (let n = 0; n < 4; n++) {
    const born = k - COUNT[n];
    if (born < 0 || k >= 188 + n * 2) continue;
    const over = -(top + .45) * 7.07 - (born < 4 ? 2 : 0), row = mix(over, -chest * 7.07 + force, down) + shake * (n % 2 ? 1 : 0);
    const x = (n - 1.5) * mix(5, gap, down);
    const small = born < 2 || k >= 185 + n * 2;
    for (const [i, j, c] of piece(x + shake * .6, row, small ? 1 : down > .5 ? w : 3, small ? 2 : down > .5 ? h : 4)) put(i, j, c);
  }

  // The seven they hope for flickers over their head, nearly there, then pops.
  if (k >= 124 && k < 156 && (k >= 138 || mod(Math.floor(k / 3), 2))) {
    const base = Math.round(-(top + .3) * 7.07) - SEVEN.length + (k < 130 ? 2 : 0);
    const cells = SEVEN.flatMap((row, j) => [...row].flatMap((c, i) => (c === "x" ? [[i - 2, base + j]] : [])));
    for (const [i, j] of cells) for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1], [1, 1], [-1, -1], [1, -1], [-1, 1]]) put(i + a, j + b, "#faf3e0", -.72);
    for (const [i, j] of cells) put(i, j, k >= 150 ? "#171976" : "#2f4f98", -.73);
  }
  if (k >= 156 && k < 161) {
    const base = Math.round(-(top + .3) * 7.07) - 4, far = 2 + (k - 156);
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1], [-1, 0], [1, 0]]) put(a * far, base + b * far, "#2f4f98");
  }
  // Red cheeks, puffed out, and drops flying off.
  if (p.face === 0 && force > .35) {
    const row = Math.round(-eyes * 7.07);
    for (const q of [-1, 1]) for (const [i, j, c] of [[1, 0, "#e16052"], [2, 0, "#e16052"], [1, 1, "#e16052"], [2, 1, "#e16052"]] as const) put(q < 0 ? -i - 1 : i, row + j, c, -.6);
    if (force > .8) for (const q of [-1, 1]) {
      const t = mod(k + (q < 0 ? 0 : 6), 12) / 12, x = q * (6 + 5 * t), h = Math.round(-(eyes + .25) * 7.07 - 3 * Math.sin(t * 2));
      for (const [i, j, c] of [[0, -1, "#b0d3db"], [0, 0, "#7bb4e0"], [q, 0, "#7bb4e0"], [0, 1, "#3d6db5"]] as const) put(Math.round(x) + i, h + j, c);
    }
  }

  return dots;
};

function pose(_seat: number, k: number): Pose {
  const p: Pose = { face: 2, arms: DOWN, blink: [4, 5, 90, 91, 170, 171, 178, 179, 220, 221].includes(k) };
  p.hold = held(k);
  if (k < 94) {
    // One, two, three, four: up and a jab for each.
    const up = ease(k, 12, 24) - ease(k, 86, 94);
    const n = COUNT.filter((at) => k >= at).length;
    const jab = COUNT.some((at) => k >= at && k < at + 5);
    p.arms = [[-1, mix(.12, .36 - .04 * n, up), 0, mix(-.32, .3 + .07 * n + (jab ? .07 : 0), up)], DOWN[1]];
    if (jab) p.hop = .09;
  } else if (k < 188) {
    p.face = 0;
    const ready = ease(k, 98, 112) - ease(k, 176, 187), force = push(k);
    const after = k - 154, flung = after >= 0 && after < 22 ? Math.sin(Math.PI * after / 22) : 0;
    const out = mix(.42, .1, force) + .1 * flung, up = mix(-.18, -.22, force) + .3 * flung;
    p.arms = [-1, 1].map((q): Arm => [q as -1 | 1, mix(.12, out, ready), 0, mix(-.32, up, ready)]);
    if (force > .8) p.lean = mod(Math.floor(k / 2), 2) ? .03 : -.03;
    if (force > .5) p.blink = true;
    p.hop = after >= 0 && after < 8 ? .25 * Math.sin(Math.PI * after / 8) : 0;
  } else if (k >= 198 && k < 222) {
    // Two bows to the tube: fair enough, four it is.
    const bow = (a: number) => ease(k, a, a + 4) - ease(k, a + 6, a + 10);
    const t = bow(198) + bow(211);
    p.sunk = .28 * t;
    p.arms = [-1, 1].map((q): Arm => [q as -1 | 1, mix(.12, .3, t), 0, mix(-.32, -.12, t)]);
  }
  return p;
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 2 }], least: 1,
  pose,
  stand: [{ x: TUBE - SEAT.x, y: -SEAT.y, draw: glow }],
} satisfies Act;
