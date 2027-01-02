// Reads what is written on the board. It is handed strokes and says which belong together and what sign each group is.
// It knows nothing of lines, problems or lessons.
import { MOTION, SHAPE } from "./net";

export type Point = [number, number];
export type Stroke = Point[];
/** Left, top, right, bottom. */
export type Box = [number, number, number, number];
/** d: the likeliest digit, and p its chance. no: the chance that it is no digit at all. all: each digit's chance, given
 *  that it is one. */
export interface Reading { d: number; p: number; no: number; all: number[] }
/** Strokes that belong together. c: their sign, or '' for something drawn. maybe: what the network made of them. */
export interface Sign { ss: Stroke[]; B: Box; flat: boolean; dot: boolean; c: string; maybe?: Reading }

// ---- measuring strokes ---------------------------------------------------------------------------------------------
export const box = (ps: readonly (readonly number[])[]): Box => ps.reduce<Box>((a, [x, y]) => [Math.min(a[0], x), Math.min(a[1], y), Math.max(a[2], x), Math.max(a[3], y)], [1e9, 1e9, -1e9, -1e9]);
export const both = (bs: readonly Box[]): Box => box(bs.flatMap((B): Point[] => [[B[0], B[1]], [B[2], B[3]]]));
export const len = (s: Stroke) => s.reduce((a, p, i) => i ? a + Math.hypot(p[0] - s[i - 1][0], p[1] - s[i - 1][1]) : 0, 0);
export const straight = (s: Stroke) => { const a = s[0], z = s[s.length - 1], d = Math.hypot(z[0] - a[0], z[1] - a[1]); return d > 8 && len(s) < d * 1.12; };
export const bw = (B: Box) => Math.max(8, B[2] - B[0]);
export const bh = (B: Box) => Math.max(8, B[3] - B[1]);
export const cx = (B: Box) => (B[0] + B[2]) / 2;
export const cy = (B: Box) => (B[1] + B[3]) / 2;
const gapOf = (a: number, z: number) => Math.max(0, z - a);
const gapX = (a: Box, c: Box) => Math.max(gapOf(a[2], c[0]), gapOf(c[2], a[0]));
const gapY = (a: Box, c: Box) => Math.max(gapOf(a[3], c[1]), gapOf(c[3], a[1]));

/** How near two sets of strokes come to each other. */
function nearest(A: Stroke[], C: Stroke[]) {
  const finer = (s: Stroke): Stroke => s.flatMap((p, i) => { if (!i) return [p]; const a = s[i - 1], n = Math.ceil(Math.hypot(p[0] - a[0], p[1] - a[1]) / 3) || 1; return Array.from({ length: n }, (_, k): Point => [a[0] + (p[0] - a[0]) * (k + 1) / n, a[1] + (p[1] - a[1]) * (k + 1) / n]); });
  const a = A.flatMap(finer), c = C.flatMap(finer);
  let m = 1e9;
  for (const p of a) for (const q of c) m = Math.min(m, Math.hypot(p[0] - q[0], p[1] - q[1]));
  return m;
}

// ---- one digit -----------------------------------------------------------------------------------------------------
// Two small networks, made by train.py beside this file, whose answers are averaged. One sees only the shape. The other
// sees how the hand moved too, which tells an open 9 from a closed 4 but misleads a little where a stroke order is rare.
// Each is three convolutions of 3 by 3, each halved, then one dense layer. Their input is the strokes drawn again at one
// size, so neither the pen nor the size of the writing matters.
const SIDE = 28;
const [byShape, byMotion] = [SHAPE, MOTION].map((net) => net.map(([k, s]) => Float32Array.from(atob(s), c => ((c.charCodeAt(0) << 24) >> 24) * k)));

/** A stroke as points evenly spaced along it. */
function even(s: Stroke, n = 40): Stroke {
  const L = len(s);
  if (s.length === 1 || L < 1e-6) return [s[0], s[0]];
  const o: Stroke = [];
  let i = 1, gone = 0;
  for (let k = 0; k < n; k++) {
    const t = L * k / (n - 1);
    let d = Math.hypot(s[i][0] - s[i - 1][0], s[i][1] - s[i - 1][1]);
    while (gone + d < t && i < s.length - 1) { gone += d; i++; d = Math.hypot(s[i][0] - s[i - 1][0], s[i][1] - s[i - 1][1]); }
    const f = d ? Math.min(1, (t - gone) / d) : 0;
    o.push([s[i - 1][0] + (s[i][0] - s[i - 1][0]) * f, s[i - 1][1] + (s[i][1] - s[i - 1][1]) * f]);
  }
  return o;
}
/** Seven pictures of the strokes: 0, their shape. 1 to 4, the parts drawn rightward, leftward, downward and upward. 5, how
 *  late each part was drawn. 6, the way of the lifted finger from one stroke to the next. Shape alone can't tell an open 9
 *  from a closed 4, but the hand moves differently in the two. train.py draws the same pictures. */
const MAPS = 7;
function pictures(ss: Stroke[]) {
  const even40 = ss.map((s) => even(s)), B = box(even40.flat()), k = 22 / Math.max(B[2] - B[0], B[3] - B[1], .001), N = SIDE * SIDE, o = new Float32Array(MAPS * N);
  const P = even40.map((s) => s.map(([x, y]): Point => [(x - cx(B)) * k + 13.5, (y - cy(B)) * k + 13.5])), total = P.reduce((a, p) => a + p.length, 0);
  // ink reaches no further than two dots from the finger
  const lay = ([ax, ay]: Point, [bx, by]: Point, on: [number, number][]) => {
    const vx = bx - ax, vy = by - ay, L = vx * vx + vy * vy + 1e-6;
    for (let y = Math.max(0, Math.ceil(Math.min(ay, by) - 2)); y <= Math.min(SIDE - 1, Math.max(ay, by) + 2); y++)
      for (let x = Math.max(0, Math.ceil(Math.min(ax, bx) - 2)); x <= Math.min(SIDE - 1, Math.max(ax, bx) + 2); x++) {
        const t = Math.max(0, Math.min(1, ((x - ax) * vx + (y - ay) * vy) / L)), h = Math.min(1, 1.9 - Math.hypot(x - ax - t * vx, y - ay - t * vy));
        if (h > 0) for (const [m, f] of on) { const q = m * N + y * SIDE + x; if (h * f > o[q]) o[q] = h * f; }
      }
  };
  let n = 0;
  P.forEach((p, i) => {
    if (i) { const l = P[i - 1]; lay(l[l.length - 1], p[0], [[6, 1]]); }
    for (let j = 1; j < p.length; j++) {
      const vx = p[j][0] - p[j - 1][0], vy = p[j][1] - p[j - 1][1], L = Math.hypot(vx, vy) + 1e-6;
      lay(p[j - 1], p[j], [[0, 1], vx > 0 ? [1, vx / L] : [2, -vx / L], vy > 0 ? [3, vy / L] : [4, -vy / L], [5, (n + j) / total]]);
    }
    n += p.length;
  });
  return o;
}
/** A 3 by 3 convolution with a border of nothing, cut off at zero, then the largest of every 2 by 2. */
function layer(x: Float32Array, n: number, W: Float32Array, bias: Float32Array) {
  const from = x.length / (n * n), to = bias.length, m = n >> 1, o = new Float32Array(to * m * m), a = new Float32Array(n * n);
  for (let c = 0; c < to; c++) {
    a.fill(bias[c]);
    for (let d = 0; d < from; d++) for (let u = 0; u < 3; u++) for (let v = 0; v < 3; v++) {
      const w = W[((c * from + d) * 3 + u) * 3 + v];
      for (let i = Math.max(0, 1 - u); i < Math.min(n, n + 1 - u); i++) for (let j = Math.max(0, 1 - v); j < Math.min(n, n + 1 - v); j++) a[i * n + j] += w * x[(d * n + i + u - 1) * n + j + v - 1];
    }
    for (let i = 0; i < m; i++) for (let j = 0; j < m; j++) { const q = 2 * i * n + 2 * j; o[(c * m + i) * m + j] = Math.max(0, a[q], a[q + 1], a[q + n], a[q + n + 1]); }
  }
  return o;
}
/** The chance of each digit, and last of no digit. */
function chances(x: Float32Array, weights: Float32Array[]) {
  let n = SIDE;
  for (let i = 0; i < 6; i += 2) { x = layer(x, n, weights[i], weights[i + 1]); n >>= 1; }
  const o = Array.from(weights[7], (a, i) => { for (let j = 0; j < x.length; j++) a += weights[6][i * x.length + j] * x[j]; return a; });
  const top = Math.max(...o), e = o.map(v => Math.exp(v - top)), u = e.reduce((a, v) => a + v);
  return e.map(v => v / u);
}
/** What digit some strokes make, taken together. They have to be in the order they were written. */
export function digit(ss: Stroke[]): Reading {
  const x = pictures(ss), m = chances(x, byMotion), q = chances(x.subarray(0, SIDE * SIDE), byShape).map((v, i) => (v + m[i]) / 2);
  const all = q.slice(0, 10), d = all.indexOf(Math.max(...all));
  return { d, p: all[d], no: q[10], all: all.map(v => v / Math.max(1e-9, 1 - q[10])) };
}

// ---- signs ---------------------------------------------------------------------------------------------------------
const isD = (c: string) => c.length === 1 && c >= "0" && c <= "9";
/** Writing no taller or wider than this can be a digit. A finger writes large, and a board is about half as wide again. */
const LARGEST = 240;
/** What is drawn on the board is kept as a drawing only when the network is this sure, because a digit that isn't read
 *  stops the player, and a drawing that is read can be undone. */
const DRAWN = .8;

/** Signs read only where they are asked for, since each could also be a slip of a digit: < > ✓ and a decimal point. */
export const ASKED = "<>✓.";
/** The sign two straight legs make: < and > point sideways, and ✓ points down. */
function corner(s: Stroke): string {
  const a = s[0], z = s[s.length - 1], X = z[0] - a[0], Y = z[1] - a[1], off = (p: Point) => Math.abs((p[0] - a[0]) * Y - (p[1] - a[1]) * X);
  let k = 0;
  s.forEach((p, i) => { if (off(p) > off(s[k])) k = i; });
  const legs = [s.slice(0, k + 1), s.slice(k)], dx = s[k][0] - (a[0] + z[0]) / 2, dy = s[k][1] - (a[1] + z[1]) / 2;
  if (!legs.every(l => { const u = l[0], v = l[l.length - 1], d = Math.hypot(v[0] - u[0], v[1] - u[1]); return d > 5 && len(l) < d * 1.25; }) || Math.hypot(dx, dy) < Math.hypot(X, Y) * .25) return "";
  return Math.abs(dy) < Math.abs(dx) * .7 ? (dx < 0 ? "<" : ">") : dy > Math.abs(dx) ? "✓" : "";
}

/** Strokes that belong together, and what sign each group is: c is the sign, or '' for something drawn. `asked` holds
 *  those of ASKED that can be meant. */
export function signs(ink: Stroke[], asked = ""): Sign[] {
  const g: Sign[] = ink.map(s => { const B = box(s), w = B[2] - B[0], h = B[3] - B[1]; return { ss: [s], B, flat: w > 12 && h < w * .33 && straight(s), dot: w < 9 && h < 9, c: "?" }; });
  const at = new Map(ink.map((s, i) => [s, i])), written = (ss: Stroke[]) => ss.sort((a, c) => at.get(a)! - at.get(c)!);
  const merge = (joins: (a: Sign, c: Sign) => boolean) => {
    for (let again = true; again;) {
      again = false;
      for (let i = 0; i < g.length && !again; i++) for (let j = i + 1; j < g.length; j++) if (joins(g[i], g[j])) {
        g[i] = { ss: written([...g[i].ss, ...g[j].ss]), B: both([g[i].B, g[j].B]), flat: false, dot: false, c: "?" }; g.splice(j, 1); again = true; break;
      }
    }
  };
  merge((a, c) => {
    if (a.dot || c.dot || (a.flat && c.flat)) return false;
    const ox = Math.min(a.B[2], c.B[2]) - Math.max(a.B[0], c.B[0]), gy = gapY(a.B, c.B), gx = gapX(a.B, c.B), big = Math.max(bh(a.B), bh(c.B)), f = a.flat ? a : c.flat ? c : null, o = f === a ? c : a;
    return f ? gx < big * .16 && gy < bh(o.B) * .14 && bw(f.B) < Math.max(bw(o.B), bh(o.B) * .55) * (nearest(a.ss, c.ss) < Math.max(2, bh(o.B) * .08) && f.B[0] < cx(o.B) && f.B[2] > cx(o.B) ? 2.3 : 1.5)
      : gy < big * .12 && (ox > .45 * Math.min(bw(a.B), bw(c.B)) || (gx < big * .1 && nearest(a.ss, c.ss) < big * .09));
  });
  // the bar of a 5 often floats clear of the rest: a short stroke level with its top, that makes a
  // 5 of it. With something written over the bar it is the line of a fraction
  merge((a, c) => {
    const [t, o] = bh(a.B) < bh(c.B) ? [a, c] : [c, a], h = bh(o.B);
    return t.ss.length === 1 && !t.dot && !o.flat && h > 16 && bh(t.B) < h * .45 && bw(t.B) < h * 1.1 && cy(t.B) < o.B[1] + h * .2 && gapX(t.B, o.B) < h * .3 && gapY(t.B, o.B) < h * .4 && cx(t.B) > o.B[0]
      && !g.some(q => q !== t && q !== o && cx(q.B) > t.B[0] && cx(q.B) < t.B[2] && cy(q.B) < t.B[1] && t.B[1] - q.B[3] < h * .8)
      && (q => q.d === 5 && q.p > .9)(digit(written([...o.ss, ...t.ss])));
  });
  // two level strokes are =, a level stroke between two dots is ÷
  for (const a of g.filter(q => q.flat)) {
    if (!g.includes(a)) continue;
    const c = g.find(q => q !== a && q.flat && Math.min(a.B[2], q.B[2]) - Math.max(a.B[0], q.B[0]) > .5 * Math.min(bw(a.B), bw(q.B)) && Math.abs(cy(a.B) - cy(q.B)) < Math.max(bw(a.B), bw(q.B)) * .9 && bw(a.B) < bw(q.B) * 2 && bw(q.B) < bw(a.B) * 2);
    if (c) { g.splice(g.indexOf(c), 1); Object.assign(a, { ss: [...a.ss, ...c.ss], B: both([a.B, c.B]), flat: false, c: "=" }); continue; }
    const d = g.filter(q => q.dot && cx(q.B) > a.B[0] && cx(q.B) < a.B[2] && Math.abs(cy(q.B) - cy(a.B)) < bw(a.B));
    if (d.length === 2) { for (const q of d) g.splice(g.indexOf(q), 1); Object.assign(a, { ss: [a.ss[0], ...d.flatMap(q => q.ss)], B: both([a.B, ...d.map(q => q.B)]), flat: false, c: "÷" }); }
  }
  // a touch of the finger on a digit, or just over or under it, is part of it
  for (const q of g.filter(q => q.dot)) {
    const o = g.find(z => !z.dot && !z.flat && z.c === "?" && cx(q.B) >= z.B[0] && cx(q.B) <= z.B[2] && gapY(q.B, z.B) < bh(z.B) * .2);
    if (o) { g.splice(g.indexOf(q), 1); o.ss = written([...o.ss, ...q.ss]); o.B = both([o.B, q.B]); }
  }
  for (const q of g) if (q.c === "?") {
    const c = !asked || q.ss.length > 1 ? "" : q.dot ? "." : q.flat ? "" : corner(q.ss[0]);
    q.c = c && asked.includes(c) ? c : name(q);
  }
  // in a row with other signs, and as tall as them, a doubtful mark is a digit
  for (const q of g) if (q.c === "" && q.maybe && g.some(z => z !== q && isD(z.c) && Math.abs(cy(z.B) - cy(q.B)) < bh(z.B) * .4 && bh(q.B) < bh(z.B) * 1.5 && bh(q.B) > bh(z.B) * .6 && gapX(z.B, q.B) < bh(z.B) * 1.2)) q.c = String(q.maybe.d);
  // whatever lies on something drawn is part of the drawing, and a loop around other writing is drawn
  const inside = (z: Sign, q: Sign) => z !== q && cx(z.B) > q.B[0] && cx(z.B) < q.B[2] && cy(z.B) > q.B[1] && cy(z.B) < q.B[3];
  for (const q of g) if (q.c === "0" && g.some(z => inside(z, q) && isD(z.c))) q.c = "";
  for (const q of g) if (q.c === "" && !q.dot) for (const z of g) if (inside(z, q)) z.c = "";
  return g;
}
function name(q: Sign) {
  if (q.dot) return "";
  if (q.flat) return "−";
  if (bh(q.B) > LARGEST || bw(q.B) > LARGEST) return "";
  if (q.ss.length === 2 && q.ss.every(straight)) {
    const [u, v] = q.ss.map(s => [(s[0][0] + s[s.length - 1][0]) / 2, (s[0][1] + s[s.length - 1][1]) / 2]);
    if (Math.hypot(u[0] - v[0], u[1] - v[1]) < Math.max(bw(q.B), bh(q.B)) * .24) return q.ss.some(s => { const B = box(s); return B[3] - B[1] < (B[2] - B[0]) * .4; }) ? "+" : "×";
  }
  if (q.ss.length === 1 && straight(q.ss[0])) { const s = q.ss[0], a = s[0], z = s[s.length - 1], [t, l] = a[1] < z[1] ? [a, z] : [z, a]; if ((t[0] - l[0]) / Math.max(1, l[1] - t[1]) > .5) return "/"; }
  const d = q.maybe = digit(q.ss);
  return d.no > DRAWN ? "" : String(d.d);
}
