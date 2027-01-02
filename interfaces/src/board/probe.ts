// What a probe does (Probes.tsx shows them): a copy of a side, or a square corner, that is slid and turned over a
// drawing. It moves as a stiff thing does: sliding keeps its tilt, and turning keeps its length. Close to a corner of
// the drawing it settles on it, and close to a side that starts there it turns to lie along it, since a fingertip can't
// place it so exactly. It settles the same way whether or not it matches, so what that shows is the player's to see.

import type { Figure } from "./problem";

export type At = [number, number];
/** A side has two points and a square corner three. */
export type Probe = { id: number; points: At[] };
export type Side = [At, At];

const SETTLE = 13, LIE = 5;
/** How long a square corner's arms are. */
export const ARM = 62;

const gap = (a: At, b: At) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const way = (a: At, b: At) => Math.atan2(b[1] - a[1], b[0] - a[0]);
const turn = ([x, y]: At, [cx, cy]: At, by: number): At => [cx + (x - cx) * Math.cos(by) - (y - cy) * Math.sin(by), cy + (x - cx) * Math.sin(by) + (y - cy) * Math.cos(by)];

/** A drawing's sides: its thick lines. */
export const sidesOf = (f: Figure): Side[] => f.marks.flatMap((m) => ("path" in m && !m.thin && !m.dash
  ? [...m.path.slice(1).map((p, i): Side => [m.path[i], p]), ...(m.close ? [[m.path[m.path.length - 1], m.path[0]] as Side] : [])] : []));

export const squareCorner = ([x, y]: At): At[] => [[x, y - ARM], [x, y], [x + ARM, y]];

/** How far a place is from a probe or a side. */
export const farFrom = (points: At[], p: At) => Math.min(...points.slice(1).map((b, i) => {
  const a = points[i], l = gap(a, b) ** 2, t = Math.max(0, Math.min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / l));
  return gap(p, [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])]);
}));

/** The points it is turned by, and the one it turns about then. */
export const ends = (points: At[]) => [0, points.length - 1];
const pivotOf = (points: At[], end: number) => points[points.length === 3 ? 1 : 1 - end];

/** Slid by this much. Its corner settles on a corner of the drawing, or for a side, either end does. */
export function slid(points: At[], by: At, sides: Side[]): At[] {
  const to = points.map(([x, y]): At => [x + by[0], y + by[1]]);
  let least = SETTLE, more: At = [0, 0];
  for (const p of anchors(to)) for (const c of sides.flat()) if (gap(p, c) < least) { least = gap(p, c); more = [c[0] - p[0], c[1] - p[1]]; }
  return to.map(([x, y]): At => [x + more[0], y + more[1]]);
}

const anchors = (points: At[]) => (points.length === 3 ? [points[1]] : points);

/** Put down where the finger left it, or nothing when that is off the drawing and it lies on none of its corners. A
 *  square corner whose ends are out of reach there is turned by quarters until they aren't. */
export function putDown(points: At[], finger: At, f: Figure): At[] | undefined {
  const within = ([x, y]: At) => x >= 0 && x <= f.w && y >= 0 && y <= f.h, corners = sidesOf(f).flat();
  if (!within(finger) && !anchors(points).some((p) => corners.some((c) => gap(p, c) < 1))) return undefined;
  if (points.length !== 3) return points;
  const quarters = [0, 1, 2, 3].map((k) => points.map((p) => turn(p, points[1], (k * Math.PI) / 2)));
  return quarters.find((q) => q.every(within)) ?? points;
}

/** Turned so that this end points at a place. */
export function swung(points: At[], end: number, to: At, sides: Side[]): At[] {
  const pivot = pivotOf(points, end);
  if (gap(pivot, to) < 1) return points;
  const next = points.map((p) => turn(p, pivot, way(pivot, to) - way(pivot, points[end])));
  let least = (LIE * Math.PI) / 180, more = 0;
  for (const [a, b] of sides) for (const [from, on] of [[a, b], [b, a]]) if (gap(from, pivot) < 1) for (const p of next) if (gap(p, pivot) > 1) {
    const d = way(pivot, on) - way(pivot, p), off = Math.atan2(Math.sin(d), Math.cos(d));
    if (Math.abs(off) < least) { least = Math.abs(off); more = off; }
  }
  return next.map((p) => turn(p, pivot, more));
}
