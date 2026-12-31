import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Pose } from "../../../../../src/life/figure";
import { px, stamp } from "../../../../../src/life/pixels";

// Peekaboo at the round window of the Lefty Loft (buildings/bring.2, left-attic.py): somebody comes up behind the glass,
// presses their nose flat against it, breathes it white and draws a smile in the fog; ducks; pops up pulling a face; and a
// bluebird that lands on the roof waves a wing at them, which is too much.
//
// Whoever is inside is only ever seen in the glass, so nothing of theirs is drawn as usual (as peekaboo@round.1.ts does it):
// their own body is drawn aside, and the part the window shows is put back pixel by pixel. The glass is left-attic.png's,
// columns 93 to 100 and rows 69 to 73, its corners cream. Its crossed bars are in front of them while they stand back, and
// gone once they are right up against it. Columns and rows here count from where the seat is drawn, rows upward.

/** The glass: its first column, and its bottom row. */
const LEFT = -4, LOW = 1, WIDE = 8, HIGH = 5;
/** Lifted this far, the body's own picture is out of its own. */
const GONE = 100;
const DARK = "#3a2532", INK = "#0d021e", WHITE = "#faf3e0", CREAM = "#c8c1c8", PINK = "#eeada4", TONGUE = "#e16052", MOUTH = "#6f0f32";
const FOG = "#faf3e0", MIST = "#b0d3db", LINE = "#2d717f";

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}

/** Rows short of all the way up: 6 is out of sight. */
const RISE: Way = [
  [10, 6], [18, 3], [23, 3], [28, 0], [130, 0], [137, 6],
  // up again with a bounce, and gone faster than that
  [152, 6], [157, -1], [160, 0], [194, 0], [198, 6],
];
/** How far the breath has spread over the pane. */
const BREATH: Way = [[52, 0], [57, 1.8], [62, 1], [68, 3.2], [72, 2.6], [80, 8], [134, 8], [150, 0]];
/** The frame their nose meets the glass: until then they stand back, behind its bars. */
const PRESS = 38;

/** The smile as the finger draws it, pixel after pixel: the eyes first, then the mouth from left to right. */
const SMILE: [number, number, number][] = [
  [88, 2, 4], [89, 2, 3], [94, 5, 4], [95, 5, 3],
  [100, 1, 2], [103, 2, 1], [106, 3, 1], [109, 4, 1], [112, 5, 1], [115, 6, 2],
];

/** A face in the glass, as pixels: "column,row" from its lower left. */
type Marks = Map<string, string>;
const put = (m: Marks, c: number, r: number, colour: string) => m.set(`${c},${r}`, colour);
const block = (m: Marks, c: number, r: number, w: number, h: number, colour: string) => {
  for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) put(m, c + i, r + j, colour);
};

function face(k: number): Marks {
  const m: Marks = new Map();
  if (k < PRESS) {
    // Standing back: two eyes that look one way and then the other.
    const look = k >= 30 && k < 33 ? -1 : k >= 33 && k < 36 ? 1 : 0;
    for (const c of [1, 5]) { block(m, c, 3, 2, 2, WHITE); put(m, c + (look < 0 ? 0 : look > 0 ? 1 : c < 4 ? 1 : 0), 3, INK); }
  } else if (k < 140) {
    // Squashed flat: a nose as wide as a saucer, its nostrils, and the eyes pushed to the top corners.
    const shut = k === 46 || k === 47;
    for (const c of [0, 6]) if (shut) block(m, c, 3, 2, 1, INK); else { block(m, c, 3, 2, 2, WHITE); put(m, c ? 6 : 1, 3, INK); }
    block(m, 2, 0, 4, 3, PINK); block(m, 1, 1, 6, 1, PINK); block(m, 3, 3, 2, 1, PINK);
    put(m, 3, 2, WHITE);
    put(m, 2, 1, MOUTH); put(m, 5, 1, MOUTH);
  } else if (k < 186) {
    // Crossed eyes and a tongue that swings from one side to the other.
    const side = Math.floor((k - 160) / 7) % 2 ? 1 : 0;
    for (const c of [0, 5]) { block(m, c, 2, 3, 3, WHITE); block(m, c ? 5 : 2, 2, 1, 2, INK); }
    block(m, 2, 1, 4, 1, MOUTH);
    block(m, side ? 4 : 2, 0, 2, 2, TONGUE);
    put(m, side ? 6 : 1, 1, TONGUE);
  } else if (k < 190) {
    // What is that? Both eyes down to the bird.
    for (const c of [1, 5]) { block(m, c, 2, 2, 3, WHITE); put(m, c + 1, 2, INK); }
    block(m, 3, 0, 2, 1, INK);
  } else {
    for (const c of [1, 5]) { block(m, c, 1, 2, 4, WHITE); put(m, c + 1, 2, INK); }
    block(m, 3, 0, 2, 1, MOUTH);
  }
  return m;
}

/** Their own body from the front as the window frames it, its eyes' height near the top of the glass. */
function body(s: Solids, p: Body): (c: number, r: number) => string | undefined {
  const list = s.list.slice(), eye = p.eyeline ?? 1.3;
  const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const own = draw((o) => { o.list = list; }, 44, 48, 38), shift = 3 - Math.floor((eye - front) * 10 * Math.SQRT1_2);
  return (c, r) => {
    const j = 37 - (r - shift), at = (j * 44 + 22 + c + LEFT) * 4;
    if (j < 0 || j >= 48 || own.data[at + 3] < 255) return;
    return "#" + [0, 1, 2].map((i) => own.data[at + i].toString(16).padStart(2, "0")).join("");
  };
}

/** The pane while anyone, or anyone's breath, is at it. */
function pane(s: Solids, p: Body, k: number): Dot[] {
  const low = Math.round(on(RISE, k)), breath = on(BREATH, k), there = low < HIGH + 1, near = there && k >= PRESS;
  if (!there && !breath) return [];
  const at = body(s, p), marks = face(k), dots: Dot[] = [];
  const drawn = new Set(SMILE.filter(([from]) => k >= from).map(([, c, r]) => `${c},${r}`));
  const tip = k >= 86 && k < 119 ? SMILE.filter(([from]) => k >= from - 2).pop() : undefined;
  for (let c = 0; c < WIDE; c++) for (let r = 0; r < HIGH; r++) {
    if ((c === 0 || c === WIDE - 1) && (r === 0 || r === HIGH - 1)) continue;
    const bar = !near && (c === 3 || c === 4 || r === 2), far = Math.hypot((c - 3.5) * .8, r);
    // With nobody there the glass is the building's own, but for what is left of the fog.
    if (!there && far >= breath) continue;
    let colour = bar ? CREAM : marks.get(`${c},${r + low}`) ?? at(c, r + low) ?? DARK;
    if (r + low < 0) colour = bar ? CREAM : DARK;
    // The breath spreads from under the nose, thin at its edge.
    if (far < breath) colour = far < breath - 1 ? FOG : MIST;
    if (far < breath && drawn.has(`${c},${r}`)) colour = LINE;
    dots.push(px(LEFT + c, LOW + r, colour));
  }
  // The finger that draws, and the hand it is on, from below.
  if (tip) {
    const [, c, r] = tip;
    dots.push(px(LEFT + c, LOW + r - 1, PINK), px(LEFT + c, LOW + r - 2, PINK), px(LEFT + c + 1, LOW + r - 2, PINK));
  }
  return dots;
}

function peeker(k: number): Pose {
  return {
    // Every kind is built differently, and known only once it is: then all of it goes, and the window's picture comes instead.
    hold(s, p) {
      const seen = pane(s, p, k);
      s.list.length = 0;
      p.pose.hop = GONE;
      return seen.map(([x, y, z, colour]): Dot => [x, y, z - GONE, colour]);
    },
  };
}

// The bluebird, looking left at the window: folded, with its wing up, and with its wings down in flight.
const BIRD = { b: "#5596c4", l: "#7bb4e0", d: "#2b2140", w: WHITE, o: "#f0a030", i: INK };
const SIT = ["..bbb...", ".bibbb..", "oobbbbb.", "..wbddbb", "..wwwbb.", "...d.d.."];
const WAVE_HIGH = ["......ll", "..bbbll.", ".bibll..", "oobbbbbb", "..wbbbbb", "..wwwbb.", "...d.d.."];
const WAVE_LOW = ["..bbb...", ".bibbb..", "oobbbbll", "..wbbbll", "..wwwbb.", "...d.d.."];
const FLY_DOWN = ["..bbb...", ".bibbb..", "oobbbbbb", "..wllbbb", "..wwll..", "....ll.."];

/** Where its feet are: it flies in from the right, sits, and leaves the way it came. */
const BIRD_C: Way = [[160, 40], [176, 7], [208, 7], [228, 42]];
const BIRD_R: Way = [[160, 9], [176, -8], [208, -8], [228, 12]];

function bird(k: number): Dot[] {
  if (k < 160 || k >= 228) return [];
  const flying = k < 175 || k >= 210;
  const waving = k >= 180 && k < 204;
  const rows = flying ? (Math.floor(k / 3) % 2 ? FLY_DOWN : WAVE_HIGH) : waving ? (Math.floor((k - 180) / 4) % 2 ? WAVE_LOW : WAVE_HIGH) : SIT;
  const c = Math.round(on(BIRD_C, k)), r = Math.round(on(BIRD_R, k));
  // Leaving, it has turned round.
  const art = k >= 208 ? rows.map((row) => [...row].reverse().join("")) : rows;
  const shadow: Dot[] = flying ? [] : [2, 3, 4, 5, 6].map((i) => px(c + i, r - 1, "#a57855"));
  return [...shadow, ...stamp(art, BIRD, c, r + art.length - 1)];
}

export default {
  loop: 240,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose: (_, k) => peeker(k),
  stand: [{ x: 0, y: 0, draw: (_, k) => bird(k) }],
} satisfies Act;
