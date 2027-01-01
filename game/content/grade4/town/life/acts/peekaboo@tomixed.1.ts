import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import type { Act, Body, Pose } from "../../../../../src/life/figure";
import { px } from "../../../../../src/life/pixels";

// Peekaboo at the window of the Cosy Changing Loft (buildings/tomixed.1, loft-windows.py): the casements swing out, a towel
// turban rises and rises out of the dark, and only then the eyes under it. They wave, the turban has ideas of its own, and
// it wins. One end of the towel is left over the sill until somebody hauls it in.
//
// Nothing of whoever is inside is drawn as usual: their own body is drawn aside and the part the window shows is put back
// pixel by pixel (as peekaboo@bring.2.ts does it). Columns are counted from the window's middle, rows upward from the
// seat. The opening is loft-windows.png's, columns 119 to 128 and rows 59 to 65, on the sill in row 66.

/** The window's middle, from the seat. */
const ACROSS = -1.6;
/** The opening: its first and last column, its bottom and top row. */
const LEFT = -5, RIGHT = 4, LOW = 9, TOP = 15;
/** Lifted this far, the body's own picture is out of its own. */
const GONE = 100;

const DARK = "#3a2532", DEEP = "#230820", INK = "#0d021e", WHITE = "#faf3e0", SHADE = "#c8c1c8", TEAL = "#54a89f", DEEPTEAL = "#2d717f", EDGE = "#1e3841";
const GLASS = "#5596c4", GLINT = "#7bb4e0", HAND = "#eeada4", BLUSH = "#d89898", MOUTH = "#6f0f32", PLUM = "#4e0632";

/** Frame and value, eased from one to the next. */
type Way = [number, number][];
const ease = (t: number) => t * t * (3 - 2 * t);
function on(way: Way, k: number) {
  const n = way.findIndex(([at]) => at > k);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * ease((k - a) / (b - a));
}

/** How far the casements are out. */
const OPEN: Way = [[6, 0], [16, 1], [224, 1], [234, 0]];
/** The row the turban sits on (15 is all the way up): three heaves, each with a rest. */
const UP: Way = [[22, -15], [34, -5], [40, -5], [52, 4], [58, 4], [74, 15]];
/** How far its top bends over, in radians: right is positive. */
const BEND: Way = [
  [108, 0], [122, -.95], [130, -.85], [134, -.95], [148, .95], [155, .8], [160, 1], [166, .55], [180, 1.55],
];
/** Where their head is, from the middle: always the other way, until it wins. */
const HEAD: Way = [[112, 0], [124, 2], [134, 2], [150, -2], [161, -2], [166, -1], [180, 3]];
/** How far the turban has followed them back down, along its own bend. */
const SLIDE: Way = [[182, 0], [206, 36]];
/** Rows their head has keeled over and down before the turban drags the rest of them after it. */
const KEEL: Way = [[167, 0], [182, 3]];
/** The loose end over the sill: how many rows of it hang there, let out and then hauled in by the handful. */
const TAIL: Way = [[192, 0], [202, 10], [207, 10], [210, 7], [213, 7], [216, 3.5], [219, 3.5], [222, 0]];

/** Their own body from the front, its eyes' height at the given row. */
function body(s: Solids, p: Body) {
  const list = s.list.slice(), eye = p.eyeline ?? 1.3;
  const front = Math.max(0, ...list.filter((q) => q.lo[2] <= eye && q.hi[2] >= eye).map((q) => -q.lo[1]));
  const own = draw((o) => { o.list = list; }, 44, 48, 38), level = Math.floor((eye - front) * 10 * Math.SQRT1_2);
  return {
    tall: Math.max(...list.map((q) => q.hi[2])) * 10 * Math.SQRT1_2,
    at(c: number, r: number): string | undefined {
      const j = 37 - (r + level), i = (j * 44 + 22 + c) * 4;
      if (j < 0 || j >= 48 || c < -22 || c > 21 || own.data[i + 3] < 255) return;
      return "#" + [0, 1, 2].map((n) => own.data[i + n].toString(16).padStart(2, "0")).join("");
    },
  };
}

type Marks = Map<string, string>;
const put = (m: Marks, c: number, r: number, colour: string) => m.set(`${c},${r}`, colour);
/** Out of the open window, over the frame and the roof, anything shows; below its top only what is in the opening. */
const seen = (c: number, r: number) => r > TOP || (r >= LOW && c >= LEFT && c <= RIGHT);

/** Half the turban's width at u rows up it: turn upon turn of towel, each fat one smaller than the one below, and a knot. */
function half(u: number, high: number) {
  const t = u / high;
  const way: Way = [[0, 5.2], [.12, 6.4], [.27, 4], [.39, 5.6], [.54, 3.4], [.65, 4.6], [.78, 2.4], [.88, 3.2], [1, 1]];
  const n = way.findIndex(([at]) => at > t);
  if (n < 1) return way[n ? way.length - 1 : 0][1];
  const [a, from] = way[n - 1], [b, to] = way[n];
  return from + (to - from) * (t - a) / (b - a);
}

/** The turban, its foot at (x, y), bent by `bend`, and `slide` rows drawn back down the way it lies. */
function turban(m: Marks, x: number, y: number, high: number, bend: number, slide: number) {
  // Its middle line, every quarter of a row, from well inside the room to past its tip.
  const spine: { u: number; c: number; r: number; a: number }[] = [];
  let c = x, r = y;
  for (let v = 0; v <= high; v += .25) {
    const a = bend * Math.pow(v / high, .8);
    spine.push({ u: v + slide, c, r, a });
    c += Math.sin(a) * .25; r += Math.cos(a) * .25;
  }
  for (let v = -.25; v >= -40; v -= .25) spine.unshift({ u: v + slide, c: x, r: y + v, a: 0 });
  const cloth: Marks = new Map();
  for (let j = -2; j <= 40; j++) for (let i = -22; i <= 21; i++) {
    let best: { u: number; v: number; d: number } | undefined;
    for (const q of spine) {
      if (q.u < 0 || q.u > high) continue;
      const dx = i + .5 - (q.c + .5), dy = j + .5 - (q.r + .5), d = Math.hypot(dx, dy), w = half(q.u, high);
      // Slice by slice across the middle line, so that it is flat underneath and the face shows.
      if (Math.abs(dy * Math.cos(q.a) + dx * Math.sin(q.a)) > .75) continue;
      if (d <= w && (!best || d / w < best.d)) best = { u: q.u, v: dx * Math.cos(q.a) - dy * Math.sin(q.a), d: d / w };
    }
    if (!best) continue;
    // Wound on the slant: broad white and narrower teal, darker on the side away from the sun, and a crease where one
    // fat turn sits on the next.
    const wound = (((best.u - best.v * .4) % 5) + 5) % 5, shaded = best.v > half(best.u, high) * .45;
    const crease = [.27, .54, .78].some((t) => Math.abs(best.u - best.v * .2 - t * high) < .6);
    put(cloth, i, j, crease ? DEEPTEAL : wound < 2 ? (shaded ? DEEPTEAL : TEAL) : shaded ? SHADE : WHITE);
  }
  for (const key of cloth.keys()) {
    const [i, j] = key.split(",").map(Number);
    for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const n = `${i + di},${j + dj}`;
      if (!cloth.has(n) && seen(i + di, j + dj)) m.set(n, EDGE);
    }
  }
  for (const [key, colour] of cloth) if (seen(...(key.split(",").map(Number) as [number, number]))) m.set(key, colour);
}

/** A mitten and the arm it is on. */
function hand(m: Marks, fc: number, fr: number, c: number, r: number) {
  const n = Math.max(Math.abs(c - fc), Math.abs(r - fr), 1);
  for (let i = 0; i <= n; i++) {
    const x = Math.round(fc + ((c - fc) * i) / n), y = Math.round(fr + ((r - fr) * i) / n);
    put(m, x, y, INK);
  }
  for (const [i, j] of [[-1, 0], [-1, 1], [2, 0], [2, 1], [0, -1], [1, -1], [0, 2], [1, 2]]) put(m, c + i, r + j, PLUM);
  for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) put(m, c + i, r + j, HAND);
}

/** The two casements: across the window at first, edge on at the sides once they are out. */
function casements(m: Marks, open: number) {
  if (!open) return;
  const wide = Math.round(5 - 2 * open), out = Math.round(open * 3);
  for (const q of [-1, 1]) {
    // The hinge stays on the frame and the free edge swings out to it and past.
    const hinge = q < 0 ? LEFT : RIGHT;
    const from = open < .5 ? hinge : hinge + q * out, step = open < .5 ? -q : q;
    for (let i = 0; i < wide; i++) for (let r = LOW - (open > .6 ? 1 : 0); r <= TOP; r++) {
      const rim = i === wide - 1 || r === TOP || r <= LOW - (open > .6 ? 1 : 0);
      put(m, from + step * i, r, rim ? SHADE : i === 0 && r < LOW + 3 ? GLINT : GLASS);
    }
  }
}

function pane(s: Solids, p: Body, k: number): Dot[] {
  const open = on(OPEN, k);
  if (!open) return [];
  const m: Marks = new Map(), own = body(s, p);
  for (let c = LEFT; c <= RIGHT; c++) for (let r = LOW; r <= TOP; r++) put(m, c, r, r === TOP ? DEEP : DARK);
  casements(m, open);

  const high = Math.round(Math.min(22, Math.max(19, own.tall + 3))), bend = on(BEND, k), slide = on(SLIDE, k);
  const rise = on(UP, k), head = on(HEAD, k);
  // Following the turban down, the head goes where its foot was.
  const x = Math.round(head + Math.min(3, slide * .15)) , y = Math.round(rise - on(KEEL, k) - slide * .9);
  const eye = y - 4;
  if (y > -4) {
    for (let c = LEFT; c <= RIGHT; c++) for (let r = LOW; r <= TOP; r++) {
      const colour = r <= y + 1 ? own.at(c - x, r - eye) : undefined;
      if (colour) put(m, c, r, colour);
    }
    // Eyes that pop open, look up at what they are wearing, and go round when it gets away.
    const blink = [78, 79, 94, 95, 130, 131].includes(k), up = (k >= 84 && k < 92) || (k >= 112 && k < 122);
    const look = k >= 122 && k < 138 ? -1 : k >= 148 ? 1 : 0;
    // Toppling, one eye goes lower than the other.
    const tip = k >= 176 ? 2 : k >= 170 ? 1 : 0;
    for (const q of [-1, 1]) {
      const c = x + (q < 0 ? -3 : 1), base = eye - (q > 0 ? tip : 0);
      for (let i = -1; i <= 2; i++) for (let j = -1; j <= 1; j++) {
        if (i < 0 || i > 1 || !seen(c + i, base + j)) continue;
        if (blink) { if (j === 0) put(m, c + i, base, INK); else put(m, c + i, base + j, own.at(c + i - x, j) ?? DARK); continue; }
        put(m, c + i, base + j, WHITE);
      }
      if (!blink && seen(c, base)) put(m, c + (look < 0 ? 0 : look > 0 ? 1 : q < 0 ? 1 : 0), base + (up ? 1 : 0), INK);
    }
    const smile = k >= 84 && k < 112, lips = eye - 2;
    const mouth: [number, number][] = smile ? [[-2, 1], [-1, 0], [0, 0], [1, 1]] : k < 118 ? [] : k < 162 ? [[-1, 0], [0, 0]] : [[-1, 0], [0, 0], [-1, 1], [0, 1]];
    for (const [i, j] of mouth) if (seen(x + i, lips + j)) put(m, x + i, lips + j, MOUTH);
    if (smile) for (const i of [-4, 3]) if (seen(x + i, lips + 1)) put(m, x + i, lips + 1, BLUSH);
  }
  turban(m, x - .5, y, high, bend, slide);

  // A wave, out past the frame.
  const waving = on([[86, 0], [91, 1], [104, 1], [109, 0]], k);
  if (waving > .1) {
    const swing = Math.round(Math.sin(((k - 91) / 8) * 2 * Math.PI) * 1.5);
    hand(m, RIGHT, LOW + 1, Math.round(RIGHT + waving * 4) + swing, Math.round(LOW + waving * 6) - Math.abs(swing));
  }
  // Both hands up to hold it, the one on the side it is falling to braced low.
  if (k >= 116 && k < 178) {
    const way = Math.sign(bend);
    for (const q of [-1, 1]) {
      const under = q === way, c = x + (q < 0 ? -7 : 5) + (under ? Math.round(bend * 2) : 0), r = under ? 17 : 14;
      // In the last moment one hand loses it and flails.
      const flail = k >= 166 && q < 0 ? Math.floor((k - 166) / 3) % 2 * 2 : 0;
      hand(m, x + q * 3, LOW, c, r + flail);
    }
  }

  // The end of the towel, over the sill and down the wall, swinging once before it is missed.
  const long = Math.round(on(TAIL, k));
  if (long) {
    const sway = k >= 201 && k < 209 ? Math.sin(((k - 201) / 8) * 2 * Math.PI) * 1.6 : 0;
    const col = (j: number) => Math.round(sway * (j / 10));
    for (let j = 0; j <= long; j++) {
      const r = LOW - j, c = col(j), stripe = Math.floor((long - j) / 2) % 2;
      for (let i = 0; i < 4; i++) put(m, c + i, r, stripe ? (i === 3 ? DEEPTEAL : TEAL) : i === 3 ? SHADE : WHITE);
      put(m, c - 1, r, EDGE); put(m, c + 4, r, EDGE);
    }
    const c = col(long), r = LOW - long - 1;
    for (let i = 0; i < 4; i++) put(m, c + i, r, i % 2 ? EDGE : WHITE);
  }
  return [...m].map(([key, colour]) => { const [c, r] = key.split(",").map(Number); return px(c, r, colour); });
}

function peeker(k: number): Pose {
  return {
    dx: ACROSS,
    // Every kind is built differently, and known only once it is: then all of it goes, and the window's picture comes instead.
    hold(s, p) {
      const shown = pane(s, p, k);
      s.list.length = 0;
      p.pose.hop = GONE;
      return shown.map(([x, y, z, colour]): Dot => [x, y, z - GONE, colour]);
    },
  };
}

export default {
  loop: 240,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose: (_, k) => peeker(k),
} satisfies Act;
