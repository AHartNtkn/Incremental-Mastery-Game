// Numeric geometry for the workspace. Floor: the interface may compute where
// things are (paper and the tools do that by themselves); it never decides
// which crossing to mark or what follows from the figure.

export type XY = { x: number; y: number };
export const EPS = 1e-6;
export const dist = (p: XY, q: XY) => Math.hypot(p.x - q.x, p.y - q.y);
export const near = (p: XY, q: XY) => dist(p, q) < 1e-4;

/** A drawn object in coordinates: a circle, or a linear piece p + t·d for t in [t0, t1]. */
export type Shape = { kind: "circle"; c: XY; r: number } | { kind: "lin"; p: XY; d: XY; t0: number; t1: number };

/** Crossings in a deterministic order (stable under small moves of the givens, §7.9 item 9):
 *  circle–circle by the orientation sign relative to the centres, line–circle by the line parameter. */
export function crossings(a: Shape, b: Shape): XY[] {
  if (a.kind === "circle" && b.kind === "circle") return circCirc(a.c, a.r, b.c, b.r);
  if (a.kind === "lin" && b.kind === "lin") return linLin(a, b);
  const [l, c] = a.kind === "lin" ? [a, b as Extract<Shape, { kind: "circle" }>] : [b as Extract<Shape, { kind: "lin" }>, a];
  return linCirc(l, c.c, c.r);
}

function circCirc(c1: XY, r1: number, c2: XY, r2: number): XY[] {
  const d = dist(c1, c2);
  if (d < EPS || d > r1 + r2 + EPS || d < Math.abs(r1 - r2) - EPS) return [];
  const a = (r1 * r1 - r2 * r2 + d * d) / (2 * d);
  const h = Math.sqrt(Math.max(0, r1 * r1 - a * a));
  const mx = c1.x + (a * (c2.x - c1.x)) / d, my = c1.y + (a * (c2.y - c1.y)) / d;
  const ox = (h * (c2.y - c1.y)) / d, oy = (h * (c2.x - c1.x)) / d;
  if (h < EPS) return [{ x: mx, y: my }];
  // first: the crossing to the left of c1→c2 (negative cross product in screen coordinates)
  return [{ x: mx + ox, y: my - oy }, { x: mx - ox, y: my + oy }];
}

function linCirc(l: Extract<Shape, { kind: "lin" }>, c: XY, r: number): XY[] {
  const { p, d } = l;
  const fx = p.x - c.x, fy = p.y - c.y;
  const A = d.x * d.x + d.y * d.y, B = 2 * (fx * d.x + fy * d.y), C = fx * fx + fy * fy - r * r;
  const disc = B * B - 4 * A * C;
  if (disc < -EPS) return [];
  const sq = Math.sqrt(Math.max(0, disc));
  const ts = sq < EPS ? [-B / (2 * A)] : [(-B - sq) / (2 * A), (-B + sq) / (2 * A)];
  return ts.filter((t) => t >= l.t0 - 1e-9 && t <= l.t1 + 1e-9).map((t) => ({ x: p.x + t * d.x, y: p.y + t * d.y }));
}

function linLin(a: Extract<Shape, { kind: "lin" }>, b: Extract<Shape, { kind: "lin" }>): XY[] {
  const den = a.d.x * b.d.y - a.d.y * b.d.x;
  if (Math.abs(den) < EPS) return [];
  const rx = b.p.x - a.p.x, ry = b.p.y - a.p.y;
  const t = (rx * b.d.y - ry * b.d.x) / den, u = (rx * a.d.y - ry * a.d.x) / den;
  if (t < a.t0 - 1e-9 || t > a.t1 + 1e-9 || u < b.t0 - 1e-9 || u > b.t1 + 1e-9) return [];
  return [{ x: a.p.x + t * a.d.x, y: a.p.y + t * a.d.y }];
}

/** Seeded generator for fresh givens (mulberry32). */
export function rng(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
