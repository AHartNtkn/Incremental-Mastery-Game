// The shape probe. Any drawing with `probe` set has it (problem.ts), on the board beside the answer panel (board.ts) or by
// itself (Drawing.tsx). The player lifts a copy of a side or a corner off the drawing, or takes a square corner, and slides
// and turns it over the drawing, to see whether two sides are equally long or run the same way, and whether a corner is
// equal to another or square. The probe never says what that shows.
//
// A piece moves as a stiff thing does: sliding keeps its tilt, and turning keeps its length. Close to a corner of the
// drawing it settles on it, and close to a side that starts there it turns to lie along it, since a fingertip can't place
// it so exactly. It settles the same way whether or not it matches, so what that shows is the player's to see.

import type { Figure } from "./problem";

export type At = [number, number];
/** A side has two points and a corner three. `square` is the square corner, which is no copy. */
export type Piece = { id: number; points: At[]; square?: boolean };
export type Side = [At, At];

/** In degrees. */
const LIE = 5;
/** The room around a drawing, and the strip beside it where the square corner lies. */
const EDGE = 26, TRAY = 66;
/** How long a corner's arms are at most; how near a finger has to be to an end, to a line, and to a corner of the drawing;
 *  and how near a piece settles. With EDGE and the 18 that a drawing leaves free by itself (content/grade4/methods/
 *  figures.py PAD), an arm laid on any of its corners keeps its end in reach. */
type Measure = { arm: number; end: number; line: number; corner: number; settle: number };
const BESIDE: Measure = { arm: 44, end: 20, line: 16, corner: 24, settle: 13 };
/** Smaller, for several small shapes in one drawing, which has the square corner in its own bottom left corner. */
const WITHIN: Measure = { arm: 28, end: 16, line: 13, corner: 13, settle: 10 };

const gap = (a: At, b: At) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const way = (a: At, b: At) => Math.atan2(b[1] - a[1], b[0] - a[0]);
const turn = ([x, y]: At, [cx, cy]: At, by: number): At => [cx + (x - cx) * Math.cos(by) - (y - cy) * Math.sin(by), cy + (x - cx) * Math.sin(by) + (y - cy) * Math.cos(by)];

/** A drawing's sides: its thick lines that aren't signs. */
export const sidesOf = (f: Figure): Side[] => f.marks.flatMap((m) => ("path" in m && !m.thin && !m.dash && !m.sign
  ? [...m.path.slice(1).map((p, i): Side => [m.path[i], p]), ...(m.close ? [[m.path[m.path.length - 1], m.path[0]] as Side] : [])] : []));

/** A drawing's corners, where two sides meet: the corner between two points on them, no farther along than the sides go. */
export const cornersOf = (f: Figure, most = BESIDE.arm): At[][] => {
  const sides = sidesOf(f);
  return sides.flatMap(([a, b], i) => sides.slice(i + 1).flatMap((other) => [a, b].flatMap((v) => other.flatMap((w, k) => {
    if (gap(v, w) >= 1) return [];
    const arm = ([x, y]: At): At => { const r = Math.min(1, most / gap(v, [x, y])); return [v[0] + (x - v[0]) * r, v[1] + (y - v[1]) * r]; };
    return [[arm(v === a ? b : a), v, arm(other[1 - k])]];
  }))));
};

export const squareCorner = ([x, y]: At, arm = BESIDE.arm): At[] => [[x, y - arm], [x, y], [x + arm, y]];

/** How wide a corner opens, and whether a place lies between its arms. */
const opening = ([a, v, b]: At[]) => { const d = Math.abs(way(v, a) - way(v, b)); return Math.min(d, 2 * Math.PI - d); };
const between = ([a, v, b]: At[], p: At) => Math.abs(opening([a, v, p]) + opening([p, v, b]) - opening([a, v, b])) < 1e-6;

/** How far a place is from a piece or a side. */
export const farFrom = (points: At[], p: At) => Math.min(...points.slice(1).map((b, i) => {
  const a = points[i], l = gap(a, b) ** 2, t = Math.max(0, Math.min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / l));
  return gap(p, [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])]);
}));

/** The points it is turned by, and the one it turns about then. */
export const ends = (points: At[]) => [0, points.length - 1];
const pivotOf = (points: At[], end: number) => points[points.length === 3 ? 1 : 1 - end];

/** Slid by this much. Its corner settles on a corner of the drawing, or for a side, either end does. */
export function slid(points: At[], by: At, sides: Side[], settle = BESIDE.settle): At[] {
  const to = points.map(([x, y]): At => [x + by[0], y + by[1]]);
  let least = settle, more: At = [0, 0];
  for (const p of anchors(to)) for (const c of sides.flat()) if (gap(p, c) < least) { least = gap(p, c); more = [c[0] - p[0], c[1] - p[1]]; }
  return to.map(([x, y]): At => [x + more[0], y + more[1]]);
}

const anchors = (points: At[]) => (points.length === 3 ? [points[1]] : points);

/** Whether a piece stays where the finger left it. Off the drawing it is put away, unless it lies on one of its corners. */
export function stays(points: At[], [x, y]: At, f: Figure): boolean {
  const room = ShapeProbe.room(f);
  return (x >= 0 && x <= room.x + room.w && y >= room.y && y <= room.y + room.h) || anchors(points).some((p) => sidesOf(f).flat().some((c) => gap(p, c) < 1));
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

/** What a finger holds: a piece as it was when it was taken, and by which end. */
export type Held = { piece: Piece; from: At; end?: number; fresh: boolean };

/** What is kept is the pieces that lie on the drawing; whoever shows the probe keeps them. Places are the drawing's own. */
export class ShapeProbe {
  private readonly sides: Side[];
  private readonly corners: At[][];
  private readonly tray: At[];
  private readonly by: Measure;
  constructor(private readonly figure: Figure) {
    this.sides = sidesOf(figure);
    const within = figure.probe === "within";
    this.by = within ? WITHIN : BESIDE;
    this.corners = cornersOf(figure, this.by.arm);
    this.tray = squareCorner(within ? [5, figure.h - 6] : [-TRAY + 12, figure.h + EDGE - 14], this.by.arm);
  }

  /** The room it takes: the drawing's own, and what is around it. */
  static room = (f: Figure) => (f.probe === "beside" ? { x: -TRAY, y: -EDGE, w: TRAY + f.w + EDGE, h: f.h + 2 * EDGE } : { x: 0, y: 0, w: f.w, h: f.h });

  /** What a finger put down here takes hold of, if anything. */
  grab(pieces: Piece[], from: At): Held | undefined {
    const nearest = <T,>(all: T[], far: (t: T) => number, within: number) => all.map((t) => ({ t, d: far(t) })).filter((n) => n.d < within).sort((a, b) => a.d - b.d)[0]?.t;
    const top = [...pieces].reverse(), end = nearest(top.flatMap((piece) => ends(piece.points).map((end) => ({ piece, end }))), (n) => gap(n.piece.points[n.end], from), this.by.end);
    if (end) return { ...end, from, fresh: false };
    const lying = top.find((p) => farFrom(p.points, from) < this.by.line);
    if (lying) return { piece: lying, from, fresh: false };
    const [up, , right] = this.tray, square = from[0] < right[0] + 6 && from[1] > up[1] - 8;
    // where several corners share their point, the one the finger is in, and of those the narrowest. Short sides
    // have smaller corners, so that their middles can still be lifted
    const near = this.corners.filter((c) => gap(c[1], from) < this.by.corner * Math.min(gap(c[0], c[1]), gap(c[1], c[2])) / this.by.arm), inside = near.filter((c) => between(c, from));
    const corner = nearest(inside.length ? inside : near, (c) => gap(c[1], from) + opening(c), Infinity);
    const points = square ? this.tray : corner ?? nearest(this.sides, (s) => farFrom(s, from), this.by.line);
    return points && { piece: { id: 1 + Math.max(0, ...pieces.map((p) => p.id)), points, square }, from, fresh: true };
  }
  /** The pieces once what is held has been dragged here. A tap lifts nothing. */
  drag(pieces: Piece[], h: Held, to: At): Piece[] {
    if (h.fresh && gap(h.from, to) < 5) return pieces;
    h.fresh = false;
    const { piece } = h, points = h.end === undefined ? slid(piece.points, [to[0] - h.from[0], to[1] - h.from[1]], this.sides, this.by.settle) : swung(piece.points, h.end, to, this.sides);
    return [...pieces.filter((p) => p.id !== piece.id), { ...piece, points }];
  }
  /** And once it is let go here. */
  drop = (pieces: Piece[], h: Held, at: At) => pieces.filter((p) => p.id !== h.piece.id || h.end !== undefined || stays(p.points, at, this.figure));
  /** Without the pieces that are here. */
  without = (pieces: Piece[], at: At) => pieces.filter((p) => farFrom(p.points, at) >= this.by.line);

  draw(pieces: Piece[]): string {
    const { y, h } = ShapeProbe.room(this.figure);
    return (this.figure.probe === "beside" ? `<path class="probe-edge" d="M0 ${y}v${h}"/>` : "") + drawn({ points: this.tray, square: true }, false, this.by.arm / BESIDE.arm) + pieces.map((p) => drawn(p, true, this.by.arm / BESIDE.arm)).join("");
  }
}

const line = (points: At[]) => `M${points.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join("L")}`;
function drawn({ points, square }: Omit<Piece, "id">, dots: boolean, size: number): string {
  const [a, v, b] = points, out = (p: At, far: number): At => { const k = far / gap(p, v); return [v[0] + (p[0] - v[0]) * k, v[1] + (p[1] - v[1]) * k]; };
  let mark = "";
  if (b && square) { const p = out(a, 13 * size), q = out(b, 13 * size); mark = line([p, [p[0] + q[0] - v[0], p[1] + q[1] - v[1]], q]); }
  else if (b) mark = `${line([out(a, 18 * size)])}A${18 * size} ${18 * size} 0 0 ${(a[0] - v[0]) * (b[1] - v[1]) - (a[1] - v[1]) * (b[0] - v[0]) > 0 ? 1 : 0} ${out(b, 18 * size).join(" ")}`;
  return `<g class="probe-piece" style="--size: ${size}"><path d="${line(points)}"/>${mark && `<path class="probe-mark" d="${mark}"/>`}${dots ? ends(points).map((i) => `<circle cx="${points[i][0]}" cy="${points[i][1]}" r="${6 * size}"/>`).join("") : ""}</g>`;
}
