import { draw, MATERIALS, rgbOf, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Pose } from "../../../../../src/life/figure";
import { line, px } from "../../../../../src/life/pixels";

// Somebody inside the flower shop (buildings/along.1, window.py) plays with the great round window: up from below, nose
// pressed flat, cheeks squashed out like a fish's, a breath on the glass, two dots and a smile drawn in the fog, and their
// own face fitted in behind it. Then they see us looking, and duck, and the smile stays a moment by itself.
//
// Whoever it is, all of them is put away and only their face is painted in the glass, pixel by pixel: their own body's
// colours, spread sideways as far as a face squashed on a pane would be. Columns and rows here are window.png's own (the
// layer's), its crossed bars (columns 118 and 119, row 84) drawn again in front.

/** The seat's pixel in the layer: the column right of it, and the row just above its foot line. */
const COL = 119, ROW = 88;
const at = (c: number, r: number, colour: string) => px(c - COL, ROW - r, colour);
/** The glass, row by row from row 80: its first and last column. */
const GLASS: [number, number][] = [[116, 121], [115, 122], [114, 123], [113, 124], [114, 123], [114, 123], [114, 123], [116, 121]];
const inGlass = (c: number, r: number) => r >= 80 && r < 88 && c >= GLASS[r - 80][0] && c <= GLASS[r - 80][1];
/** Lifted this far, the body's own picture is out of its own. */
const GONE = 100;
const INK = "#2b2140", SHUT = "#a5626a", WHITE = "#faf3e0", PINK = "#eeada4", LIPS = "#9e3443", MOUTH = "#4e0632", HAND = "#38343f", BAR = "#c8c1c8", PANE = "#5596c4";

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

/** Rows the face is below its place: 10 is out of sight. */
const LOW: Way = [[10, 10], [22, 5], [27, 5], [36, 0], [132, 0], [141, 10], [175, 10], [190, 0], [230, 0], [235, 10]];
/** How wide the face is in the glass: wider the harder it is pushed against it. */
const WIDE: Way = [[42, 10], [48, 12], [72, 12], [76, 10], [88, 15], [108, 15], [114, 10]];
/** Columns to the side: the nose squeaks across the pane and back; later they come up beside their drawing and shuffle in. */
const SIDE: Way = [[56, 0], [61, -1], [66, 1], [71, 0], [150, 0], [151, 3], [192, 3], [195, 2], [197, 2], [200, 0], [240, 0], [241, 0]];
/** How much of the breath is on the glass, and how much of it is still to be seen. */
const BREATH: Way = [[117, 0], [121, .55], [124, .5], [131, 1]];
const FADE: Way = [[254, 1], [276, 0]];

function mix(a: string, b: string, t: number) {
  const x = rgbOf(a), y = rgbOf(b);
  return "#" + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, "0")).join("");
}

type Marks = Map<string, string>;
const put = (m: Marks, c: number, r: number, colour: string) => { if (inGlass(c, r)) m.set(`${c},${r}`, colour); };

/** Their own body from the front as a face in the glass, its eyes at row 82. */
function skin(s: Solids, p: Body, wide: number, m: Marks, low: number, side: number) {
  const eye = p.eyeline ?? 1.3;
  // No legs: only what is body.
  const list = s.list.filter((q) => q.colour !== MATERIALS.black || q.lo[2] > eye - .2);
  const own = draw((o) => { o.list = list.slice(); }, 44, 48, 38);
  const solid = (i: number, j: number) => i >= 0 && i < 44 && j >= 0 && j < 48 && own.data[(j * 44 + i) * 4 + 3] === 255;
  const eyes = 37 - Math.floor(eye * 10 * Math.SQRT1_2);
  const span = (j: number) => Array.from({ length: 44 }, (_, i) => i).filter((i) => solid(i, j));
  const row = span(eyes), stretch = wide / Math.max(6, row.length);
  let bottom = eyes;
  while (solid(22, bottom + 1)) bottom++;
  for (let r = 80; r < 88; r++) for (let c = 112; c <= 125; c++) {
    const j = Math.min(bottom - 1, eyes + r - low - 82), i = Math.floor(22 + (c + .5 - side - COL) / stretch);
    if (!solid(i, j)) continue;
    const n = (j * 44 + i) * 4;
    put(m, c, r, "#" + [0, 1, 2].map((q) => own.data[n + q].toString(16).padStart(2, "0")).join(""));
  }
}

/** Eyes, nose, cheeks and mouth, on whatever face is there. */
function features(m: Marks, k: number, low: number, side: number) {
  const f = (c: number, r: number, colour: string) => put(m, c + side, r + low, colour);
  /** The same on both halves of the face. */
  const both = (c: number, r: number, colour: string) => { f(c, r, colour); f(237 - c, r, colour); };
  const nose = within(k, 44, 75), puffed = within(k, 80, 111);
  if (!within(k, 216, 231)) {
    const shut = [39, 40, 62, 63, 104, 105, 196, 197, 203, 204].includes(k) || within(k, 207, 213);
    for (const c of [115, 116]) both(c, 82, shut ? SHUT : INK);
    if (!shut) { for (const c of [115, 116]) both(c, 81, INK); f(115, 81, WHITE); f(121, 81, WHITE); }
  }
  if (nose) {
    // Squashed flat on the pane: a broad white round of it, two nostrils in the middle.
    if (within(k, 47, 72)) {
      for (let c = 115; c <= 118; c++) { both(c, 85, c === 115 ? PINK : WHITE); both(c, 86, c === 115 ? PINK : WHITE); }
      for (const c of [116, 117, 118]) { both(c, 83, c === 116 ? PINK : WHITE); both(c, 87, PINK); }
      both(117, 85, SHUT); both(117, 86, SHUT);
    } else for (const c of [117, 118]) { both(c, 83, PINK); both(c, 85, WHITE); both(c, 86, PINK); }
  } else if (puffed) {
    // Cheeks flat on the pane, pale in the middle, and a mouth like a fish's: round, open, shut.
    for (const [c, r] of [[115, 85], [116, 85], [115, 86], [116, 86]]) both(c, r, c === 116 && r === 85 ? WHITE : PINK);
    both(114, 85, PINK); both(114, 86, PINK);
    const gape = ["shut", "o", "open", "o"][Math.floor((k - 80) / 5) % 4];
    if (gape === "shut") { both(117, 86, LIPS); both(118, 86, LIPS); }
    else if (gape === "o") { both(117, 85, LIPS); both(117, 86, LIPS); both(118, 87, LIPS); }
    else { both(117, 85, MOUTH); both(117, 86, MOUTH); both(118, 87, MOUTH); both(117, 87, LIPS); both(116, 85, LIPS); both(116, 86, LIPS); both(118, 85, MOUTH); both(118, 86, MOUTH); }
  } else if (within(k, 114, 132)) {
    // "Haaa."
    for (const r of [85, 86]) { both(117, r, MOUTH); both(118, r, MOUTH); }
  } else if (within(k, 201, 216)) {
    // The same smile as the one on the glass.
    for (const [c, r] of [[114, 84], [115, 85], [116, 86], [117, 86], [118, 86]]) both(c, r, LIPS);
  } else if (within(k, 216, 231)) {
    both(118, 85, MOUTH); both(118, 86, MOUTH);
  } else for (const c of [117, 118]) both(c, 86, LIPS);
}

/** Seen! Eyes as round as they go, with the smallest of pupils, the glass round them suddenly clear. */
function stare(m: Marks, clear: Marks) {
  for (const [key, colour] of clear) if (Number(key.split(",")[1]) <= 83) m.set(key, colour);
  const both = (c: number, r: number, colour: string) => { put(m, c, r, colour); put(m, 237 - c, r, colour); };
  for (const c of [114, 115, 116]) for (const r of [80, 81, 82]) both(c, r, WHITE);
  both(115, 81, INK);
}

/** What the finger draws, in order, with the frame it gets to each. */
const DOTS = (c: number) => [[c, 81], [c + 1, 81], [c + 1, 82], [c, 82]] as const;
const SMILE: (readonly [number, number])[] = [[114, 84], [115, 85], [116, 86], [117, 86], [118, 86], [119, 86], [120, 86], [121, 86], [122, 85], [123, 84]];
const DRAWN: [number, number, number][] = [
  ...DOTS(115).map(([c, r], i): [number, number, number] => [146 + i, c, r]),
  ...DOTS(121).map(([c, r], i): [number, number, number] => [155 + i, c, r]),
  ...SMILE.map(([c, r], i): [number, number, number] => [163 + Math.round(i * 1.2), c, r]),
];

/** The breath on the glass, clear where the finger has been, and the finger. */
function fog(m: Marks, k: number) {
  const clear = new Map(m);
  const size = on(BREATH, k), seen = on(FADE, k);
  if (!size || !seen) return;
  for (let r = 80; r < 88; r++) for (let c = 113; c <= 124; c++) {
    if (!inGlass(c, r) || ((c + .5 - COL) / (5.4 * size)) ** 2 + ((r - 83.8) / (4.4 * size)) ** 2 > 1) continue;
    const behind = m.get(`${c},${r}`);
    put(m, c, r, behind ? mix(behind, WHITE, .62 * seen) : mix(PANE, "#e6e3e3", .95 * seen));
  }
  // Where the finger has been the glass is clear: dark indoors, or whoever is there, their eyes in its eyes.
  for (const [when, c, r] of DRAWN) if (k >= when) {
    const behind = clear.get(`${c},${r}`);
    put(m, c, r, behind === undefined ? mix(PANE, INK, seen) : [INK, WHITE, SHUT, LIPS].includes(behind) ? behind : mix(behind, INK, .6));
  }
  if (within(k, 143, 177)) {
    // A fingertip on the line, the arm coming up from below on its own side.
    const n = DRAWN.findIndex(([when]) => when > k), [, c, r] = DRAWN[n < 0 ? DRAWN.length - 1 : Math.max(0, n - 1)];
    const q = c < COL ? -1 : 1;
    for (const [x, y] of line([c + q, r + 1], [c + q * 3, 88])) { put(m, x, y, HAND); put(m, x + q, y, HAND); }
    put(m, c, r, HAND);
  }
}

function peeker(k: number): Pose {
  return {
    // Every kind is built differently, and known only once it is: then all of it goes, and the window's picture comes instead.
    hold(s, p): Dot[] {
      const m: Marks = new Map(), low = Math.round(on(LOW, k)), side = Math.round(on(SIDE, k));
      if (low < 10) {
        skin(s, p, on(WIDE, k), m, low, side);
        features(m, k, low, side);
      }
      const clear = new Map(m);
      fog(m, k);
      if (within(k, 216, 231)) stare(m, clear);
      s.list.length = 0;
      p.pose.hop = GONE;
      return [...m].map(([key, colour]) => {
        const [c, r] = key.split(",").map(Number), [x, y, z] = at(c, r, colour);
        return [x, y, z - GONE, colour];
      });
    },
  };
}

/** The window's crossed bars, as window.png has them, in front of whoever is behind. */
function bars(): Dot[] {
  const dots: Dot[] = [];
  for (let r = 80; r < 88; r++) for (const c of [118, 119]) dots.push(at(c, r, r === 80 ? "#e6e3e3" : BAR));
  for (let c = 113; c <= 124; c++) dots.push(at(c, 84, BAR));
  return dots;
}

export default {
  loop: 288,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose: (_, k) => peeker(k),
  stand: [{ x: 0, y: -.01, draw: bars }],
} satisfies Act;
