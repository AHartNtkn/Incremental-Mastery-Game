// Draws the residents and their things as they are needed: a few solids become a small picture in the town's look
// (game/tools/art/LOOK.md: the same camera, light, five steps of shade and palette as look.py, which draws the
// buildings). A hundred residents, each with a look of their own, at a hundred activities are far more pictures than could be
// made beforehand, and one takes about a millisecond.
//
// One unit is ten pixels. x runs right, y away from us, z up; the camera looks down at 45 degrees.

import { MATERIALS, PALETTE } from "./look";
export { MATERIALS };

export type V3 = [number, number, number];
/** A single pixel at a point in the space, drawn over the solids: eyes, and whatever must stay crisp. */
export type Dot = [x: number, y: number, z: number, colour: string];
/** RGBA, `w` by `h`, the ground's point (0, 0) being `left` pixels in and `foot` down. */
export type Picture = { w: number; h: number; left: number; foot: number; data: Uint8ClampedArray };

type Solid = { colour: string; lo: V3; hi: V3 } & (
  | { kind: "poly"; planes: [V3, number][] }
  | { kind: "ball"; c: V3; r: number; tall: number }
  | { kind: "cone"; c: V3; r0: number; r1: number; length: number; axis: 0 | 1 | 2 });

export class Solids {
  list: Solid[] = [];
  /** Where there is a floor for its shadow to fall on, [left, right, near, far]; without it, everywhere. */
  floor?: [number, number, number, number];
  private poly(mat: string, planes: [V3, number][], lo: V3, hi: V3) { this.list.push({ kind: "poly", colour: colourOf(mat), planes, lo, hi }); }
  /** x is its middle, y its front, z its foot. A material is a name from look.ts or a "#rrggbb". */
  box(mat: string, x: number, y: number, z: number, w: number, d: number, h: number) {
    this.poly(mat, [[[-1, 0, 0], w / 2 - x], [[1, 0, 0], x + w / 2], [[0, -1, 0], -y], [[0, 1, 0], y + d], [[0, 0, -1], -z], [[0, 0, 1], z + h]], [x - w / 2, y, z], [x + w / 2, y + d, z + h]);
  }
  /** A box about its middle (x, y), turned on the ground by `angle` radians. */
  turned(mat: string, x: number, y: number, z: number, w: number, d: number, h: number, angle: number) {
    const c = Math.cos(angle), s = Math.sin(angle), rx = Math.abs(c) * w / 2 + Math.abs(s) * d / 2, ry = Math.abs(s) * w / 2 + Math.abs(c) * d / 2;
    const u = c * x + s * y, v = c * y - s * x;
    this.poly(mat, [[[c, s, 0], u + w / 2], [[-c, -s, 0], w / 2 - u], [[-s, c, 0], v + d / 2], [[s, -c, 0], d / 2 - v], [[0, 0, -1], -z], [[0, 0, 1], z + h]], [x - rx, y - ry, z], [x + rx, y + ry, z + h]);
  }
  /** A pitched roof or a wedge. A ridge along y shows us its triangle, one along x its slope. */
  gable(mat: string, x: number, y: number, z: number, w: number, d: number, h: number, ridge: "x" | "y" = "y") {
    const half = (ridge === "y" ? w : d) / 2, l = Math.hypot(h, half), n = h / l, m = half / l;
    const planes: [V3, number][] = ridge === "y"
      ? [[[n, 0, m], n * (x + w / 2) + m * z], [[-n, 0, m], -n * (x - w / 2) + m * z], [[0, -1, 0], -y], [[0, 1, 0], y + d]]
      : [[[0, -n, m], -n * y + m * z], [[0, n, m], n * (y + d) + m * z], [[-1, 0, 0], w / 2 - x], [[1, 0, 0], x + w / 2]];
    this.poly(mat, [...planes, [[0, 0, -1], -z]], [x - w / 2, y, z], [x + w / 2, y + d, z + h]);
  }
  /** Upright about (x, y): radius r0 at its foot, r1 at its top. */
  cone(mat: string, x: number, y: number, z: number, r0: number, r1: number, h: number) {
    const r = Math.max(r0, r1);
    this.list.push({ kind: "cone", colour: colourOf(mat), c: [x, y, z], r0, r1, length: h, axis: 2, lo: [x - r, y - r, z], hi: [x + r, y + r, z + h] });
  }
  cyl(mat: string, x: number, y: number, z: number, r: number, h: number) { this.cone(mat, x, y, z, r, r, h); }
  /** A cylinder lying left to right, its middle at (x, y, z). */
  rod(mat: string, x: number, y: number, z: number, r: number, length: number) {
    this.list.push({ kind: "cone", colour: colourOf(mat), c: [x - length / 2, y, z], r0: r, r1: r, length, axis: 0, lo: [x - length / 2, y - r, z - r], hi: [x + length / 2, y + r, z + r] });
  }
  /** A cylinder lying away from us, its round face at y toward us. */
  disc(mat: string, x: number, y: number, z: number, r: number, length: number) {
    this.list.push({ kind: "cone", colour: colourOf(mat), c: [x, y, z], r0: r, r1: r, length, axis: 1, lo: [x - r, y, z - r], hi: [x + r, y + length, z + r] });
  }
  /** About its middle; `tall` stretches it upward. */
  ball(mat: string, x: number, y: number, z: number, r: number, tall = 1) {
    this.list.push({ kind: "ball", colour: colourOf(mat), c: [x, y, z], r, tall, lo: [x - r, y - r, z - r * tall], hi: [x + r, y + r, z + r * tall] });
  }
  /** Lifts everything so far off the ground. */
  lift(by: number) {
    for (const p of this.list) {
      p.lo[2] += by; p.hi[2] += by;
      if (p.kind === "poly") p.planes = p.planes.map(([n, d]) => [n, d + n[2] * by]); else p.c[2] += by;
    }
  }
}
const colourOf = (mat: string) => {
  if (mat[0] === "#") return mat;
  if (!MATERIALS[mat]) throw new Error(`there is no material ${mat} (src/life/look.ts)`);
  return MATERIALS[mat];
};

const FAR = 1e9, ROOT = Math.SQRT1_2, PER = 10;
const NORMAL: V3 = [0, 0, 0];
/** How far along v the ray from o enters the solid (FAR where it misses); its surface's normal goes to NORMAL. */
function meet(p: Solid, o: V3, v: V3): number {
  if (p.kind === "poly") {
    let t0 = -FAR, t1 = FAR, face: V3 | undefined;
    for (const [n, d] of p.planes) {
      const along = n[0] * v[0] + n[1] * v[1] + n[2] * v[2], gap = d - (n[0] * o[0] + n[1] * o[1] + n[2] * o[2]);
      if (Math.abs(along) < 1e-9) { if (gap < 0) return FAR; continue; }
      const t = gap / along;
      if (along < 0) { if (t > t0) { t0 = t; face = n; } } else if (t < t1) t1 = t;
      if (t0 > t1) return FAR;
    }
    if (face) { NORMAL[0] = face[0]; NORMAL[1] = face[1]; NORMAL[2] = face[2]; }
    return t0;
  }
  if (p.kind === "ball") {
    const s = 1 / p.tall, ox = o[0] - p.c[0], oy = o[1] - p.c[1], oz = (o[2] - p.c[2]) * s, wz = v[2] * s;
    const a = v[0] * v[0] + v[1] * v[1] + wz * wz, b = ox * v[0] + oy * v[1] + oz * wz, q = b * b - a * (ox * ox + oy * oy + oz * oz - p.r * p.r);
    if (q < 0) return FAR;
    const t = (-b - Math.sqrt(q)) / a, x = ox + t * v[0], y = oy + t * v[1], z = (oz + t * wz) * s, l = Math.hypot(x, y, z);
    NORMAL[0] = x / l; NORMAL[1] = y / l; NORMAL[2] = z / l;
    return t;
  }
  const A = p.axis, i = A === 0 ? 1 : 0, j = A === 2 ? 1 : 2;   // across the axis, and along it
  const x0 = o[i] - p.c[i], y0 = o[j] - p.c[j], z0 = o[A] - p.c[A], vx = v[i], vy = v[j], vz = v[A];
  const k = (p.r1 - p.r0) / p.length, r = p.r0 + k * z0;
  let a = vx * vx + vy * vy - (k * vz) ** 2, best = FAR;
  if (Math.abs(a) < 1e-9) a = 1e-9;
  const b = x0 * vx + y0 * vy - k * vz * r, q = b * b - a * (x0 * x0 + y0 * y0 - r * r);
  if (q >= 0) for (const side of [-1, 1]) {
    const t = (side * Math.sqrt(q) - b) / a, z = z0 + t * vz, rr = p.r0 + k * z;
    if (t >= best || z < 0 || z > p.length || rr < 0) continue;
    const x = x0 + t * vx, y = y0 + t * vy, n = -k * rr;
    if (x * vx + y * vy + n * vz >= 0) continue;
    const l = Math.hypot(x, y, n);
    best = t; NORMAL[i] = x / l; NORMAL[j] = y / l; NORMAL[A] = n / l;
  }
  if (Math.abs(vz) > 1e-9) {
    const top = vz < 0, t = ((top ? p.length : 0) - z0) / vz, x = x0 + t * vx, y = y0 + t * vy;
    if (t < best && x * x + y * y <= (top ? p.r1 : p.r0) ** 2) { best = t; NORMAL[i] = NORMAL[j] = 0; NORMAL[A] = top ? 1 : -1; }
  }
  return best;
}

type Lab = [number, number, number];
export const rgbOf = (h: string): V3 => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)) as V3;
function lab(h: string): Lab {
  const [r, g, b] = rgbOf(h).map((c) => (c /= 255) <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4);
  const l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b);
  return [.2104542553 * l + .793617785 * m - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, .0259040371 * l + .7827717662 * m - .808675766 * s];
}
const PALETTE_LAB = PALETTE.map((h) => ({ lab: lab(h), rgb: rgbOf(h) })), SHADE = lab("#5a4a9c"), GLOW = lab("#ffd98a"), SHADOW = rgbOf("#3a2a6e");
/** From this much light on: how much lighter, and how far toward SHADE (-) or GLOW (+). */
const STEPS = [[0, -.2, -.32], [.36, -.125, -.22], [.62, -.04, -.08], [.92, .02, .04], [1.12, .06, .1]];
const inks = new Map<string, V3>();
/** The palette's nearest colour to a material in one of the five lights, darkened where it is an edge away from the sun. */
function ink(colour: string, step: number, edge: boolean): V3 {
  const key = `${colour}${step}${edge}`, had = inks.get(key);
  if (had) return had;
  const c = [...lab(colour)] as Lab, [, lighter, lean] = STEPS[step], to = lean < 0 ? SHADE : GLOW, w = Math.abs(lean);
  c[0] += lighter;
  for (const i of [1, 2]) c[i] = c[i] * (1 - w) + to[i] * w;
  if (edge) { c[0] *= .72; for (const i of [1, 2]) c[i] = c[i] * .8 + SHADE[i] * .3; }
  let best = PALETTE_LAB[0], least = FAR;
  for (const p of PALETTE_LAB) { const d = (c[0] - p.lab[0]) ** 2 + 1.6 * (c[1] - p.lab[1]) ** 2 + 1.6 * (c[2] - p.lab[2]) ** 2; if (d < least) { least = d; best = p; } }
  inks.set(key, best.rgb);
  return best.rgb;
}

const SUN: V3 = (() => { const s: V3 = [-.62, -.5, .85], l = Math.hypot(...s); return [s[0] / l, s[1] / l, s[2] / l]; })();
const DOWN: V3 = [-SUN[0], -SUN[1], -SUN[2]], LOOK: V3 = [0, ROOT, -ROOT];
/** The solid's box as the camera or the sun sees it, to skip the rays that can't meet it. */
function bounds(p: Solid, r: V3, u: V3) {
  let a = FAR, b = -FAR, c = FAR, d = -FAR;
  for (let i = 0; i < 8; i++) {
    const x = i & 1 ? p.hi[0] : p.lo[0], y = i & 2 ? p.hi[1] : p.lo[1], z = i & 4 ? p.hi[2] : p.lo[2];
    const s = x * r[0] + y * r[1] + z * r[2], t = x * u[0] + y * u[1] + z * u[2];
    a = Math.min(a, s); b = Math.max(b, s); c = Math.min(c, t); d = Math.max(d, t);
  }
  return { p, a, b, c, d };
}
const RIGHT: V3 = [1, 0, 0], UP: V3 = [0, ROOT, ROOT];
const SUN_R: V3 = (() => { const l = Math.hypot(SUN[1], SUN[0]); return [-SUN[1] / l, SUN[0] / l, 0]; })();
const SUN_U: V3 = [SUN[1] * SUN_R[2] - SUN[2] * SUN_R[1], SUN[2] * SUN_R[0] - SUN[0] * SUN_R[2], SUN[0] * SUN_R[1] - SUN[1] * SUN_R[0]];

/** The solids that build() adds, and the dots it returns, as a picture with its shadow on the ground. */
export function draw(build: (s: Solids) => Dot[] | void, w: number, h: number, foot: number): Picture {
  const s = new Solids(), dots = build(s) ?? [], left = w / 2, data = new Uint8ClampedArray(w * h * 4);
  const seen = s.list.map((p) => bounds(p, RIGHT, UP)), lit = s.list.map((p) => bounds(p, SUN_R, SUN_U));
  const dark = (x: number, y: number, z: number) => {
    const o: V3 = [x + SUN[0] * 20, y + SUN[1] * 20, z + SUN[2] * 20], a = x * SUN_R[0] + y * SUN_R[1], b = x * SUN_U[0] + y * SUN_U[1] + z * SUN_U[2];
    for (const q of lit) if (a >= q.a && a <= q.b && b >= q.c && b <= q.d && meet(q.p, o, DOWN) < 20 - .02) return true;
    return false;
  };
  const what: (Solid | undefined)[] = new Array(w * h), step = new Uint8Array(w * h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const x = (i + .5 - left) / PER, up = (foot - j - .5) / PER, o: V3 = [x, up * ROOT, up * ROOT];
    let z = FAR, hit: Solid | undefined, n0 = 0, n1 = 0, n2 = 0;
    for (const q of seen) if (x >= q.a && x <= q.b && up >= q.c && up <= q.d) {
      const t = meet(q.p, o, LOOK);
      if (t < z - 1e-4) { z = t; hit = q.p; [n0, n1, n2] = NORMAL; }
    }
    const at = j * w + i;
    if (!hit) {
      const f = s.floor, y = up / ROOT;
      if ((!f || (x >= f[0] && x <= f[1] && y >= f[2] && y <= f[3])) && dark(x, y, 0)) { data.set(SHADOW, at * 4); data[at * 4 + 3] = 92; }
      continue;
    }
    what[at] = hit;
    const facing = n0 * SUN[0] + n1 * SUN[1] + n2 * SUN[2];
    const light = .589 + (facing > 0 && !dark(x + n0 * .1, o[1] + LOOK[1] * z + n1 * .1, o[2] + LOOK[2] * z + n2 * .1) ? .72 * facing : 0);
    while (step[at] < 4 && light >= STEPS[step[at] + 1][0]) step[at]++;
  }
  for (let at = 0; at < w * h; at++) {
    const p = what[at];
    if (!p) continue;
    // Only the side away from the sun is outlined, so that a small figure keeps its colour.
    const edge = at % w === w - 1 || !what[at + 1] || at + w >= w * h || !what[at + w];
    data.set(ink(p.colour, step[at], edge), at * 4);
    data[at * 4 + 3] = 255;
  }
  for (const [x, y, z, colour] of dots) {
    const i = Math.floor(x * PER + left + 1e-6), j = Math.floor(foot - (y + z) * ROOT * PER - 1e-6);
    if (i >= 0 && i < w && j >= 0 && j < h) { data.set(rgbOf(colour), (j * w + i) * 4); data[(j * w + i) * 4 + 3] = 255; }
  }
  return { w, h, left, foot, data };
}
