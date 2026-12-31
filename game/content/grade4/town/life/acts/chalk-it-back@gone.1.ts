/** Chalk it back, upstairs at gone.1. The drawn Wish-Back Window crumbles to dust, and a friend on the ground counts: two
 *  windows in the whole house, one here, so one is gone. The chalker, very pleased, draws three. The friend counts four on
 *  their fingers, shakes their head and holds up one. Two are rubbed out with a sleeve, which comes away white, and the one
 *  left is the building's own window to the pixel, so the slate ends as it began. The chalk cat sleeps through most of it. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, type Spot } from "../../../../../src/life/pixels";
import { chalkCat } from "./a-chalk-cat@gone.1";

const LOOP = 384;
const CHALK = "#faf3e0", PALE = "#e6e3e3", SOFT = "#c8c1c8", DUSK = "#8b7cac";

// Pixels below are [column, row] of the building: right of the middle of its front, and up from the ground.

/** chalk-window.png's pixels, from its column 9 and its top row 39. */
const PICTURE = [
  "AAAAAAAAAAAAAA", "BCCCCCCCCCCCCB", "BCBBBBCCBBBBCB", "BB....BB....BB", "BB....BB....BB", "BCAAAACCAAAACB",
  "BCBBBBCCBBBBCB", "BB....BB....BB", "BB....BB....BB", "BCAAAACCAAAACB", "BCDDDDCCDDDDCB", "BBBBBBBBBBBBBB",
];
const INKS: Record<string, string> = { A: DUSK, B: "#745f99", C: PALE, D: CHALK };
/** What building.png has behind it: E unless it says. Rows from the window's eighth. */
const BEHIND = ["..........FEEG", ".......GGGGGGG", "......GGGGGGGG", ".....HGGGGGGGG", "...HGGGGGGGGGG"];
const BACK: Record<string, string> = { F: "#1e3841", G: "#2d514a", H: "#436156" };
const behind = (i: number, j: number) => BACK[BEHIND[j - 7]?.[i]] ?? "#132635";

/** A window's pixels in the order they are chalked: up the left, along the top, down the right, back along the bottom,
 *  then the two bars. */
type Pane = { at: Spot; colour: string }[];
function chalked(cells: { i: number; j: number; colour: string }[], w: number, h: number, left: number, top: number): Pane {
  const when = ({ i, j }: { i: number; j: number }) =>
    i < 2 ? (h - j) / h : j < 2 ? 1 + i / w : i >= w - 2 ? 2 + j / h : j >= h - 2 ? 3 + (w - i) / w : Math.abs(i - (w - 1) / 2) <= 1 ? 4 + j / h : 5 + i / w;
  return cells.sort((a, b) => when(a) - when(b)).map(({ i, j, colour }) => ({ at: [left + i, top - j], colour }));
}
const OWN = chalked(PICTURE.flatMap((row, j) => [...row].flatMap((q, i) => (q in INKS ? [{ i, j, colour: INKS[q] }] : []))), 14, 12, 9, 39);
/** One of the two too many: smaller, and not so straight. */
const extra = (left: number, top: number) => {
  const rows = ["###########", "#....#....#", "#....#....#", "#....#....#", "###########", "#....#....#", "#....#....#", "#....#....#", "###########"];
  return chalked(rows.flatMap((row, j) => [...row].flatMap((q, i) => (q === "#" ? [{ i, j, colour: mod(i * 7 + j * 3, 11) < 2 ? SOFT : CHALK }] : []))), 11, 9, left, top);
};
const UPPER = extra(4, 50), HIGH = extra(19, 57);

// The story, in frames.
const CRUMBLE = [20, 44] as const;
const DRAW = { own: [108, 142], upper: [156, 180], high: [196, 220] } as const;
const RUB = { upper: [280, 298], high: [310, 328] } as const;

/** How much of the window there is at k: the old one falls from the top down, the new one is chalked back and stays. */
function own(k: number): Pane {
  if (k < CRUMBLE[0] || k >= DRAW.own[1]) return OWN;
  if (k < CRUMBLE[1]) {
    const gone = span(k, ...CRUMBLE);
    return OWN.filter(({ at: [c, r] }) => ((39 - r) / 12) * .6 + mod(c * 5 + r * 7, 13) / 13 * .4 > gone);
  }
  return OWN.slice(0, Math.max(0, Math.round(OWN.length * span(k, ...DRAW.own))));
}
function other(k: number, pane: Pane, drawn: readonly [number, number], rubbed: readonly [number, number]): Pane {
  const some = pane.slice(0, Math.max(0, Math.round(pane.length * span(k, ...drawn))));
  if (k < rubbed[0]) return some;
  // The sleeve goes from left to right.
  const left = Math.min(...pane.map((p) => p.at[0])), edge = left + 12 * span(k, ...rubbed);
  return some.filter(({ at: [c, r] }) => c + mod(r, 3) - 1 > edge);
}

/** The row the windows' stand is at, so that it is sorted just behind the chalker. */
const ROW = 32;
const dot = (c: number, r: number, colour: string) => px(c, r - ROW, colour);

/** Chalk dust falling from about (c, r), t going 0 to 1. */
function dust(c: number, r: number, t: number, wide = 6): Dot[] {
  if (t <= 0 || t >= 1) return [];
  return Array.from({ length: 14 }, (_, n) => {
    const a = mod(n * 37, 17) / 17 - .5, b = mod(n * 23, 13) / 13 - .5;
    return dot(Math.round(c + a * wide * (1 + t)), Math.round(r + b * 6 - 9 * t * t + 2 * t), t > .65 ? DUSK : n % 3 ? CHALK : SOFT);
  });
}

function windows(_s: Solids, k: number): Dot[] {
  const a = own(k), dots: Dot[] = [];
  if (a !== OWN) {
    const there = new Set(a.map((p) => String(p.at)));
    for (const { at: [c, r] } of OWN) if (!there.has(`${c},${r}`)) dots.push(dot(c, r, behind(c - 9, 39 - r)));
  }
  const b = other(k, UPPER, DRAW.upper, RUB.upper), c = other(k, HIGH, DRAW.high, RUB.high);
  // The two too many are up in the open air: each line brings its own bit of slate with it.
  for (const { at: [x, y] } of [...b, ...c]) for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) dots.push(dot(x + i, y + j, "#2d514a"));
  for (const pane of [a === OWN ? [] : a, b, c]) for (const { at: [x, y], colour } of pane) dots.push(dot(x, y, colour));
  // Where the chalk is, a bright point.
  for (const [pane, [from, to]] of [[OWN, DRAW.own], [UPPER, DRAW.upper], [HIGH, DRAW.high]] as const) {
    if (k <= from || k >= to) continue;
    const [x, y] = pane[Math.min(pane.length - 1, Math.round(pane.length * span(k, from, to)))].at;
    for (const [i, j] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) dots.push(dot(x + i, y + j, i || j ? "#ffeea2" : CHALK));
  }
  return [
    ...dots,
    ...dust(15, 30, span(k, CRUMBLE[0] + 4, CRUMBLE[1] + 10), 11),
    ...[0, 8].flatMap((late) => [...dust(10, 45, span(k, RUB.upper[0] + late, RUB.upper[0] + late + 20)), ...dust(25, 52, span(k, RUB.high[0] + late, RUB.high[0] + late + 20))]),
  ];
}

/** The cat, asleep where it always is, opening an eye at all the drawing. Its bed is column 26, row 27: the lines it
 *  wipes out of the window round itself are not wiped where there is no window just now. */
function cat(s: Solids, k: number): Dot[] {
  const open = (k >= 130 && k < 146) || (k >= 212 && k < 232) || (k >= 290 && k < 298);
  const snore = k >= 40 && k < 160 && mod(k - 40, 60) < 36 ? (mod(k - 40, 60) + 1) / 36 : 0;
  const there = new Set(own(k).map((p) => String(p.at)));
  return chalkCat(s, { shape: "curl", breath: mod(k, 48) >= 24, open, snore }).filter(([x, y, z, colour]) =>
    colour !== "#132635" || there.has(`${Math.round(x * 10 - .5) + 26},${Math.round((y + z) * Math.SQRT1_2 * 10 - .5) + 27}`));
}

// The chalker.

/** Where they are, from their seat: frame, right, back, tiptoe. */
const WAY: [number, number, number, number][] = [
  [0, 0, 0, 0], [6, 0, 0, 0], [20, -.95, 0, 0], [142, -.95, 0, 0], [154, -.4, .1, .25], [180, -.4, .1, .25],
  [194, 1.05, .5, .3], [220, 1.05, .5, .3], [238, -.95, -.1, 0], [266, -.95, -.1, 0], [278, -.4, .1, .25], [298, -.4, .1, .25],
  [308, 1.05, .5, .3], [328, 1.05, .5, .3], [344, -.95, 0, 0], [368, -.95, 0, 0], [382, 0, 0, 0], [LOOP, 0, 0, 0],
];
/** A stick of chalk, out from the hand. */
const stick = (hands: V3[]): Dot[] => {
  const [x, y, z] = hands[0];
  return [[x, y - .05, z + .08, CHALK], [x, y - .05, z + .22, CHALK], [x + .1, y - .05, z + .22, CHALK]];
};
/** White from the hand to the elbow, `much` of it still there. */
const sleeve = (s: Solids, [x, y, z]: V3, [dx, dy, dz]: V3, much: number) => {
  for (let i = 0; i <= Math.round(5 * much); i++) s.ball("chalk", x - dx * i / 9, y - dy * i / 9 - .03, z - dz * i / 9, i ? .15 : .21);
};

function chalker(k: number): Pose {
  const n = WAY.findIndex(([at]) => at > k), [a, x0, y0, h0] = WAY[n - 1], [b, x1, y1, h1] = WAY[n], t = swing(span(k, a, b));
  const dx = x0 + (x1 - x0) * t, dy = y0 + (y1 - y0) * t, hop = h0 + (h1 - h0) * t;
  const walking = x0 !== x1, step = walking ? Math.floor((k - a) / 3) % 4 : undefined;
  const pose: Pose = { dx, dy, hop, step, face: walking ? (x1 > x0 ? 1 : 3) : 2, blink: [8, 9, 70, 71, 256, 257, 372, 373].includes(k) };
  const wave = (rate: number) => Math.sin((k / rate) * 2 * Math.PI);
  const drawing = (from: number, to: number) => k >= from && k < to;

  if (!walking && k >= 20 && k < 62) Object.assign(pose, { face: k < 46 ? 1 : 0, arms: k >= 48 ? [[-1, .28, .05, .12], [1, .28, .05, .12]] : [] });
  // A nod: they have it.
  else if (k >= 70 && k < 88) Object.assign(pose, { face: 0, arms: [[1, .25, .1, .35]], hop: k < 82 ? .12 * Math.abs(wave(12)) : 0, hold: (_s: Solids, _p: Body, h: V3[]) => stick(h) });
  else if (drawing(104, DRAW.own[1])) Object.assign(pose, { face: 1, arms: [[-1, 0, .42, .05 + .2 * wave(14)]], hold: (_s: Solids, _p: Body, h: V3[]) => stick(h) });
  else if (drawing(DRAW.upper[0] - 2, DRAW.upper[1]) || drawing(DRAW.high[0] - 2, DRAW.high[1]))
    Object.assign(pose, { arms: [[-1, .22 + .12 * wave(12), .1, .4 + .08 * wave(8)]], lean: .06 * wave(12), hold: (_s: Solids, _p: Body, h: V3[]) => stick(h) });
  // Stepping back to admire: hands on hips, rocking on their toes.
  else if (k >= 238 && k < 266) Object.assign(pose, { face: 0, arms: [[-1, .3, 0, -.18], [1, .3, 0, -.18]], hop: .1 * Math.max(0, wave(16)), blink: k >= 244 && k < 260 });
  // With the sleeve, round and round.
  else if (drawing(RUB.upper[0] - 2, RUB.upper[1] + 2) || drawing(RUB.high[0] - 2, RUB.high[1] + 2)) {
    const arm: Arm = [-1, .28 + .2 * wave(8), .1, .42];
    Object.assign(pose, { arms: [arm], lean: .1 * wave(8), hold: (s: Solids, _p: Body, h: V3[]) => sleeve(s, h[0], [.3 + .2 * wave(8), 0, .42], Math.min(1, (k - RUB.upper[0]) / 30)) });
  } else if (k >= RUB.upper[1] && k < 374) {
    // White to the elbow; then two pats, and it's gone.
    const look = k >= 344, much = 1 - span(k, 358, 370);
    const arms: Arm[] = much <= 0 ? [] : [[-1, look ? .45 : .3, look ? .1 : 0, look ? .25 : -.05], ...(look && k >= 356 ? [[1, -.12 + .14 * wave(8), .25, .02] as Arm] : [])];
    Object.assign(pose, { face: look ? 0 : pose.face, arms, hold: (s: Solids, p: Body, h: V3[]) => {
      if (much <= 0 || !h.length) return [];
      const [, out, , up] = arms[0];
      sleeve(s, h[0], [-p.rx * out, -p.ry * out, up], Math.min(1, much));
      const puff = span(k, 358, 374);
      return puff > 0 && puff < 1 ? Array.from({ length: 8 }, (_, i): Dot => [h[0][0] + Math.cos(i * 2.4) * (.15 + .4 * puff), h[0][1] - .1, h[0][2] + Math.sin(i * 2.4) * (.15 + .3 * puff) - .3 * puff, i % 2 ? CHALK : SOFT]) : [];
    } });
  }
  return pose;
}

// The friend, on the ground in front.

/** A gloved hand held up with n fingers, big enough to count: each a pale line with ink between. */
const fingers = (n: number) => (_s: Solids, _p: Body, hands: V3[]): Dot[] => {
  const [x, y, z] = hands[0], wide = Math.max(2 * n + 1, 5), tall = n === 1 ? 5 : 4, up = (i: number, j: number) => j < 0 ? i >= 0 && i < wide && j >= -3 : j < tall && (n === 1 ? i === 1 : i % 2 === 1 && i < 2 * n);
  const dots: Dot[] = [], near = y - .2, c0 = Math.floor(x * 10) - 2, r0 = Math.floor((y + z) * Math.SQRT1_2 * 10) + 2;
  for (let j = -4; j <= tall; j++) for (let i = -1; i <= wide; i++) {
    const colour = up(i, j) ? CHALK : up(i - 1, j) || up(i + 1, j) || up(i, j - 1) || up(i, j + 1) ? "#2b2140" : undefined;
    if (colour) dots.push([(c0 + i + .5) / 10, near, (r0 + j + .5) / (10 * Math.SQRT1_2) - near, colour]);
  }
  return dots;
};
/** From this frame: which way they face, and how many fingers (none: hand down). -1 points at the slate. */
const COUNT: [number, Face, number][] = [
  [0, 2, 0], [32, 3, 0], [44, 0, 1], [54, 0, 2], [64, 0, 1], [78, 3, -1], [90, 2, 0],
  [224, 3, -1], [230, 0, 1], [236, 0, 2], [242, 0, 3], [248, 0, 4], [258, 3, 0], [262, 1, 0], [266, 3, 0], [270, 1, 0], [274, 0, 1],
  [296, 2, 0], [330, 0, 0], [360, 2, 0],
];

function friend(k: number): Pose {
  const [, face, n] = [...COUNT].reverse().find(([at]) => at <= k)!;
  const pose: Pose = { face, blink: [18, 19, 140, 141, 190, 191, 340, 341].includes(k), lean: 0 };
  if (n > 0) Object.assign(pose, { arms: [[1, .36, .05, .22]], hold: fingers(n), lean: n === 1 && k >= 274 ? .04 : 0 });
  if (n < 0) pose.arms = [[1, .1, .3, .3]];
  // Watching them draw: the head on one side.
  if (k >= 150 && k < 224) pose.lean = .08 * swing(span(k, 150, 164)) * (1 - swing(span(k, 212, 224)));
  // And at the white arm, a good laugh.
  if (k >= 332 && k < 356) Object.assign(pose, { hop: .14 * Math.abs(Math.sin(((k - 332) / 10) * Math.PI)), blink: true, arms: [[-1, -.1, .25, -.1], [1, -.1, .25, -.1]] });
  return pose;
}

export default {
  loop: LOOP,
  when: ["morning", "clubs"],
  instead: "a-chalk-cat@gone.1",
  seats: [{ x: 0, y: 0, face: 2 }, { x: 2.75, y: -5.4, face: 2 }],
  least: 2,
  pose: (seat, k) => (seat ? friend(k) : chalker(k)),
  stand: [
    // The building's front middle at its ground is (-1.3, -3.88) from the seat.
    { x: -1.3, y: ROW / (10 * Math.SQRT1_2) - 3.88, draw: windows },
    { x: 1.3, y: -.1, draw: cat },
  ],
} satisfies Act;
