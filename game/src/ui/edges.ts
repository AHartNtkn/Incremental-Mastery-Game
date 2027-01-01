// The arrows at the screen's edge toward what can be done out of view: at most one on each side, toward the nearest thing
// that way, and never under what lies over the town.

import type { Point } from "../content/schema";

export type Box = { left: number; top: number; right: number; bottom: number };
type Side = "left" | "right" | "top" | "bottom";
type Waiting = Point & { kind: "build" | "research" };
export type Arrow = Point & { side: Side; /** Which way it points, in radians. */ turn: number; to: Point; kind: Waiting["kind"]; /** How many wait that way. */ n: number };

/** How far in from the screen's edge an arrow's middle sits: half of what a finger needs, in CSS pixels. */
const IN = 22;

/** `waiting` is what is out of view, in town units, as is `from`, the view's middle; `over` is what lies over the town. */
export function arrowsTo(waiting: Waiting[], from: Point, screen: { w: number; h: number }, over: Box[]): Arrow[] {
  const out = new Map<Side, Arrow>(), w = screen.w / 2, h = screen.h / 2;
  const far = (p: Point) => Math.hypot(p.x - from.x, p.y - from.y);
  // what is due comes before what is new
  for (const o of [...waiting].sort((a, b) => Number(b.kind === "research") - Number(a.kind === "research") || far(a) - far(b))) {
    const dx = o.x - from.x, dy = o.y - from.y, across = Math.abs(dx) * h > Math.abs(dy) * w;
    const side: Side = across ? (dx < 0 ? "left" : "right") : dy < 0 ? "top" : "bottom";
    const had = out.get(side);
    if (had) { had.n++; continue; }
    const reach = across ? (w - IN) / Math.abs(dx) : (h - IN) / Math.abs(dy);
    const at = { x: Math.min(screen.w - IN, Math.max(IN, w + dx * reach)), y: Math.min(screen.h - IN, Math.max(IN, h + dy * reach)) };
    out.set(side, { ...clear(at, across, screen, over), side, turn: Math.atan2(dy, dx), to: { x: o.x, y: o.y }, kind: o.kind, n: 1 });
  }
  return [...out.values()];
}

const hits = (p: Point, b: Box) => p.x + IN > b.left && p.x - IN < b.right && p.y + IN > b.top && p.y - IN < b.bottom;

/** The nearest free place along the same edge, or, where the whole edge is covered, the nearest further in. */
function clear(at: Point, across: boolean, screen: { w: number; h: number }, over: Box[]): Point {
  const free = (p: Point) => p.x >= IN && p.x <= screen.w - IN && p.y >= IN && p.y <= screen.h - IN && !over.some((b) => hits(p, b));
  const along = across ? over.flatMap((b) => [{ x: at.x, y: b.top - IN }, { x: at.x, y: b.bottom + IN }]) : over.flatMap((b) => [{ x: b.left - IN, y: at.y }, { x: b.right + IN, y: at.y }]);
  const inward = over.map((b) => ({ x: at.x, y: b.bottom + IN }));
  const nearest = (all: Point[]) => all.filter(free).sort((a, b) => Math.hypot(a.x - at.x, a.y - at.y) - Math.hypot(b.x - at.x, b.y - at.y))[0];
  return free(at) ? at : nearest(along) ?? nearest(inward) ?? at;
}
