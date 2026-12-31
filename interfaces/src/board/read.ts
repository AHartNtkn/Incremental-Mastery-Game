// Reading handwriting: strokes in, signs out. The board (board.ts) knows nothing of how it is done, so this file can be
// replaced by a better reader that exports the same things.
//
// Digits are read by a small network (read.net.json) trained by interfaces/sketches/board_digits_train.py on MNIST,
// UCI's recorded pen strokes and Quick, Draw! drawings. Its eleventh answer is "not a digit".
import WEIGHTS from "./read.net.json";

/** A point in board pixels, a stroke of the chalk, and a box [left, top, right, bottom]. */
export type Point = [number, number];
export type Stroke = Point[];
export type Box = [number, number, number, number];
/** One reading of a digit: the likeliest, its share, the share of "not a digit", and every digit's share among digits. */
export type Reading = { d: number; p: number; no: number; all: number[] };
/** Strokes that belong together. `c` is the sign they make, "" for something drawn; `maybe` how they read as a digit. */
export type Sign = { ss: Stroke[]; B: Box; c: string; maybe?: Reading; flat?: boolean; dot?: boolean };

// ---- boxes and strokes
export function box(ps: readonly (readonly number[])[]): Box {
  let a: Box = [1e9, 1e9, -1e9, -1e9];
  for (const [x, y] of ps) a = [Math.min(a[0], x), Math.min(a[1], y), Math.max(a[2], x), Math.max(a[3], y)];
  return a;
}
export const both = (bs: readonly Box[]): Box => box(bs.flatMap((B) => [[B[0], B[1]], [B[2], B[3]]]));
export const len = (s: Stroke) => s.reduce((a, p, i) => (i ? a + Math.hypot(p[0] - s[i - 1][0], p[1] - s[i - 1][1]) : 0), 0);
export const straight = (s: Stroke) => {
  const a = s[0], z = s[s.length - 1], d = Math.hypot(z[0] - a[0], z[1] - a[1]);
  return d > 8 && len(s) < d * 1.12;
};
export const bw = (B: Box) => Math.max(8, B[2] - B[0]);
export const bh = (B: Box) => Math.max(8, B[3] - B[1]);
export const cx = (B: Box) => (B[0] + B[2]) / 2;
export const cy = (B: Box) => (B[1] + B[3]) / 2;
const gapOf = (a: number, z: number) => Math.max(0, z - a);
const isDigit = (c: string) => c.length === 1 && c >= "0" && c <= "9";

// ---- digits
const NET = (WEIGHTS as [number, string][]).map(([s, d]) => Float32Array.from(Int8Array.from(atob(d), (c) => c.charCodeAt(0)), (x) => x * s));

/** The strokes as a 28 by 28 picture, sized and centred as MNIST's are. */
function raster(ss: Stroke[]): Float32Array {
  const [x0, y0, x1, y1] = box(ss.flat());
  const k = 20 / Math.max(x1 - x0, y1 - y0, 0.001), mx = (x0 + x1) / 2, my = (y0 + y1) / 2, o = new Float32Array(784).fill(9);
  for (let s of ss) {
    if (s.length > 26) { const all = s; s = Array.from({ length: 26 }, (_, i) => all[Math.round((i * (all.length - 1)) / 25)]); }
    if (s.length === 1) s = [s[0], s[0]];
    const p = s.map(([x, y]) => [(x - mx) * k + 13.5, (y - my) * k + 13.5]);
    for (let i = 1; i < p.length; i++) {
      const [ax, ay] = p[i - 1], vx = p[i][0] - ax, vy = p[i][1] - ay, L = vx * vx + vy * vy + 1e-6;
      for (let q = 0; q < 784; q++) {
        const gx = (q % 28) - ax, gy = Math.floor(q / 28) - ay, t = Math.max(0, Math.min(1, (gx * vx + gy * vy) / L));
        o[q] = Math.min(o[q], Math.hypot(gx - t * vx, gy - t * vy));
      }
    }
  }
  return o.map((d) => Math.max(0, Math.min(1, 1.9 - d)));
}

/** A layer of `co` filters `f` wide over `ci` pictures `n` wide, every other place, with what is below 0 cut off. */
function conv(x: Float32Array, ci: number, n: number, W: Float32Array, B: Float32Array, co: number, f: number): Float32Array {
  const m = Math.floor((n - f) / 2) + 1, o = new Float32Array(co * m * m);
  for (let c = 0; c < co; c++) for (let i = 0; i < m; i++) for (let j = 0; j < m; j++) {
    let a = B[c];
    for (let d = 0; d < ci; d++) for (let u = 0; u < f; u++) for (let v = 0; v < f; v++)
      a += W[((c * ci + d) * f + u) * f + v] * x[(d * n + i * 2 + u) * n + j * 2 + v];
    o[(c * m + i) * m + j] = Math.max(0, a);
  }
  return o;
}
const dense = (x: Float32Array, W: Float32Array, B: Float32Array, cut: boolean) => Float32Array.from(B, (a, i) => {
  for (let j = 0; j < x.length; j++) a += W[i * x.length + j] * x[j];
  return cut ? Math.max(0, a) : a;
});

export function digit(ss: Stroke[]): Reading {
  const o = dense(dense(conv(conv(raster(ss), 1, 28, NET[0], NET[1], 10, 5), 10, 12, NET[2], NET[3], 20, 3), NET[4], NET[5], true), NET[6], NET[7], false);
  const top = Math.max(...o), e = Array.from(o, (v) => Math.exp(v - top)), sum = e.reduce((a, v) => a + v, 0);
  const d = e.slice(0, 10), i = d.indexOf(Math.max(...d));
  return { d: i, p: d[i] / sum, no: e[10] / sum, all: d.map((v) => v / (sum - e[10])) };
}

// ---- signs
const finer = (s: Stroke): Stroke => s.flatMap((p, i): Stroke => {
  if (!i) return [p];
  const a = s[i - 1], n = Math.ceil(Math.hypot(p[0] - a[0], p[1] - a[1]) / 3) || 1;
  return Array.from({ length: n }, (_, k): Point => [a[0] + ((p[0] - a[0]) * (k + 1)) / n, a[1] + ((p[1] - a[1]) * (k + 1)) / n]);
});
/** The least distance between two groups of strokes. */
function nearest(A: Stroke[], C: Stroke[]): number {
  A = A.map(finer); C = C.map(finer);
  let m = 1e9;
  const go = (p: Point, s: Stroke) => {
    for (let i = 0; i < s.length; i++) {
      const a = s[Math.max(0, i - 1)], vx = s[i][0] - a[0], vy = s[i][1] - a[1];
      const t = Math.max(0, Math.min(1, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy + 1e-6)));
      m = Math.min(m, Math.hypot(p[0] - a[0] - t * vx, p[1] - a[1] - t * vy));
    }
  };
  for (const s of A) for (const q of C) { for (const p of s) go(p, q); for (const p of q) go(p, s); }
  return m;
}

/** Strokes that belong together, and what sign each group is. */
export function signs(ink: Stroke[]): Sign[] {
  const g: (Omit<Sign, "c"> & { c?: string })[] = ink.map((s) => {
    const B = box(s), w = B[2] - B[0], h = B[3] - B[1];
    return { ss: [s], B, flat: w > 12 && h < w * 0.33 && straight(s), dot: w < 9 && h < 9 };
  });
  const joined = (a: (typeof g)[number], c: (typeof g)[number]) => {
    if (a.dot || c.dot || (a.flat && c.flat)) return false;
    const ox = Math.min(a.B[2], c.B[2]) - Math.max(a.B[0], c.B[0]);
    const gy = Math.max(gapOf(a.B[3], c.B[1]), gapOf(c.B[3], a.B[1])), gx = Math.max(gapOf(a.B[2], c.B[0]), gapOf(c.B[2], a.B[0]));
    const big = Math.max(bh(a.B), bh(c.B)), f = a.flat ? a : c.flat ? c : undefined, o = f === a ? c : a;
    if (f) return gx < big * 0.16 && gy < bh(o.B) * 0.14
      && bw(f.B) < Math.max(bw(o.B), bh(o.B) * 0.55) * (nearest(a.ss, c.ss) < 2 && f.B[0] < cx(o.B) && f.B[2] > cx(o.B) ? 2.3 : 1.5);
    return gy < big * 0.12 && (ox > 0.45 * Math.min(bw(a.B), bw(c.B)) || (gx < big * 0.1 && nearest(a.ss, c.ss) < big * 0.09));
  };
  for (let again = true; again; ) {
    again = false;
    for (let i = 0; i < g.length && !again; i++) for (let j = i + 1; j < g.length; j++) if (joined(g[i], g[j])) {
      g[i] = { ss: [...g[i].ss, ...g[j].ss], B: both([g[i].B, g[j].B]) };
      g.splice(j, 1);
      again = true;
      break;
    }
  }
  // two level strokes are =, a level stroke between two dots is ÷
  for (const a of g.filter((q) => q.flat)) {
    if (!g.includes(a)) continue;
    const c = g.find((q) => q !== a && q.flat && Math.min(a.B[2], q.B[2]) - Math.max(a.B[0], q.B[0]) > 0.5 * Math.min(bw(a.B), bw(q.B))
      && Math.abs(cy(a.B) - cy(q.B)) < Math.max(bw(a.B), bw(q.B)) * 0.9 && bw(a.B) < bw(q.B) * 2 && bw(q.B) < bw(a.B) * 2);
    if (c) {
      g.splice(g.indexOf(c), 1);
      Object.assign(a, { ss: [...a.ss, ...c.ss], B: both([a.B, c.B]), flat: false, c: "=" });
      continue;
    }
    const d = g.filter((q) => q.dot && cx(q.B) > a.B[0] && cx(q.B) < a.B[2] && Math.abs(cy(q.B) - cy(a.B)) < bw(a.B));
    if (d.length === 2) {
      for (const q of d) g.splice(g.indexOf(q), 1);
      Object.assign(a, { ss: [a.ss[0], ...d.flatMap((q) => q.ss)], B: both([a.B, ...d.map((q) => q.B)]), flat: false, c: "÷" });
    }
  }
  const out = g.map((q): Sign => ({ ...q, ...(q.c === undefined ? name(q) : { c: q.c }) }));
  // in a row with other signs, and as tall as them, a doubtful mark is a digit
  for (const q of out) if (q.c === "" && q.maybe && out.some((z) => z !== q && isDigit(z.c) && Math.abs(cy(z.B) - cy(q.B)) < bh(z.B) * 0.4
    && bh(q.B) < bh(z.B) * 1.5 && bh(q.B) > bh(z.B) * 0.6 && gapOf(z.B[2], q.B[0]) + gapOf(q.B[2], z.B[0]) < bh(z.B) * 1.2)) q.c = String(q.maybe.d);
  // whatever lies on something drawn is part of the drawing
  for (const q of out) if (q.c === "" && !q.dot) for (const z of out)
    if (z !== q && cx(z.B) > q.B[0] && cx(z.B) < q.B[2] && cy(z.B) > q.B[1] && cy(z.B) < q.B[3]) z.c = "";
  return out;
}

function name(q: Omit<Sign, "c">): { c: string; maybe?: Reading } {
  if (q.dot) return { c: "" };
  if (q.flat) return { c: "−" };
  if (bh(q.B) > 120 || bw(q.B) > 120) return { c: "" };
  if (q.ss.length === 2 && q.ss.every(straight)) {
    const [u, v] = q.ss.map((s) => [(s[0][0] + s[s.length - 1][0]) / 2, (s[0][1] + s[s.length - 1][1]) / 2]);
    if (Math.hypot(u[0] - v[0], u[1] - v[1]) < Math.max(bw(q.B), bh(q.B)) * 0.24)
      return { c: q.ss.some((s) => { const B = box(s); return B[3] - B[1] < (B[2] - B[0]) * 0.4; }) ? "+" : "×" };
  }
  if (q.ss.length === 1 && straight(q.ss[0])) {
    const s = q.ss[0], a = s[0], z = s[s.length - 1], [t, l] = a[1] < z[1] ? [a, z] : [z, a];
    if ((t[0] - l[0]) / Math.max(1, l[1] - t[1]) > 0.5) return { c: "/" };
  }
  const d = digit(q.ss);
  return { c: d.no > 0.35 || d.p < 0.4 ? "" : String(d.d), maybe: d };
}
