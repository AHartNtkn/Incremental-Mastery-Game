// Compass-and-straightedge constructions, Euclid style.
//
// State is a set of points plus the segments and circles drawn so far.
// The two moves are Euclid's postulates 1 and 3: a segment joining two
// existing points, and a circle with an existing centre through an
// existing point. Intersections are added as new points automatically,
// which is what "let C be the point where the circles cut" means.

import type { Move, Verdict } from "../common";

export type Pt = { id: string; label: string; x: number; y: number };
export type Obj = { id: string; kind: "seg" | "circle"; a: string; b: string };
export type Tool = "seg" | "circle";

export type GeoState = {
  points: Pt[];
  objs: Obj[];
  tool: Tool;
  /** Present only in drag previews: the object a drop would create. */
  draft?: { kind: Tool; from: string; to: string };
  log: Move[];
};

const EPS = 1e-6;
const SAME_POINT = 0.5; // px: intersections closer than this to a point are that point

export function pt(s: GeoState, id: string): Pt {
  const p = s.points.find((q) => q.id === id);
  if (!p) throw new Error(`no point ${id}`);
  return p;
}

export const dist = (p: { x: number; y: number }, q: { x: number; y: number }) =>
  Math.hypot(p.x - q.x, p.y - q.y);

export function startState(givenSegment: boolean): GeoState {
  const points: Pt[] = [
    { id: "A", label: "A", x: 230, y: 250 },
    { id: "B", label: "B", x: 390, y: 250 },
  ];
  return {
    points,
    objs: givenSegment ? [{ id: "o0", kind: "seg", a: "A", b: "B" }] : [],
    tool: "circle",
    log: [],
  };
}

// # Intersections

type XY = { x: number; y: number };

function circleCircle(c1: XY, r1: number, c2: XY, r2: number): XY[] {
  const d = dist(c1, c2);
  if (d < EPS || d > r1 + r2 + EPS || d < Math.abs(r1 - r2) - EPS) return [];
  const a = (r1 * r1 - r2 * r2 + d * d) / (2 * d);
  const h = Math.sqrt(Math.max(0, r1 * r1 - a * a));
  const mx = c1.x + (a * (c2.x - c1.x)) / d;
  const my = c1.y + (a * (c2.y - c1.y)) / d;
  const ox = (h * (c2.y - c1.y)) / d;
  const oy = (h * (c2.x - c1.x)) / d;
  return h < EPS ? [{ x: mx, y: my }] : [{ x: mx + ox, y: my - oy }, { x: mx - ox, y: my + oy }];
}

function segCircle(p: XY, q: XY, c: XY, r: number): XY[] {
  const dx = q.x - p.x, dy = q.y - p.y;
  const fx = p.x - c.x, fy = p.y - c.y;
  const A = dx * dx + dy * dy;
  const B = 2 * (fx * dx + fy * dy);
  const C = fx * fx + fy * fy - r * r;
  const disc = B * B - 4 * A * C;
  if (disc < -EPS) return [];
  const sq = Math.sqrt(Math.max(0, disc));
  const ts = sq < EPS ? [-B / (2 * A)] : [(-B - sq) / (2 * A), (-B + sq) / (2 * A)];
  return ts.filter((t) => t >= -EPS && t <= 1 + EPS).map((t) => ({ x: p.x + t * dx, y: p.y + t * dy }));
}

function segSeg(p: XY, q: XY, r: XY, s: XY): XY[] {
  const d1x = q.x - p.x, d1y = q.y - p.y, d2x = s.x - r.x, d2y = s.y - r.y;
  const den = d1x * d2y - d1y * d2x;
  if (Math.abs(den) < EPS) return [];
  const t = ((r.x - p.x) * d2y - (r.y - p.y) * d2x) / den;
  const u = ((r.x - p.x) * d1y - (r.y - p.y) * d1x) / den;
  if (t < -EPS || t > 1 + EPS || u < -EPS || u > 1 + EPS) return [];
  return [{ x: p.x + t * d1x, y: p.y + t * d1y }];
}

export function intersect(s: GeoState, o1: Obj, o2: Obj): XY[] {
  const a1 = pt(s, o1.a), b1 = pt(s, o1.b), a2 = pt(s, o2.a), b2 = pt(s, o2.b);
  if (o1.kind === "circle" && o2.kind === "circle") return circleCircle(a1, dist(a1, b1), a2, dist(a2, b2));
  if (o1.kind === "seg" && o2.kind === "seg") return segSeg(a1, b1, a2, b2);
  const [seg, circ] = o1.kind === "seg" ? [o1, o2] : [o2, o1];
  const c = pt(s, circ.a);
  return segCircle(pt(s, seg.a), pt(s, seg.b), c, dist(c, pt(s, circ.b)));
}

/** Labels for new points: C, D, ..., Z, then P1, P2, ... */
function nextLabel(s: GeoState): string {
  const used = new Set(s.points.map((p) => p.label));
  for (const L of "CDEFGHIJKLMNOPQRSTUVWXYZ") if (!used.has(L)) return L;
  return `P${s.points.length}`;
}

/** New points where `obj` meets objects already drawn. */
export function newIntersections(s: GeoState, obj: Obj): Pt[] {
  const out: Pt[] = [];
  const all = [...s.points];
  for (const other of s.objs) {
    if (other.id === obj.id) continue;
    for (const xy of intersect(s, obj, other)) {
      if (all.some((p) => dist(p, xy) < SAME_POINT)) continue;
      const label = nextLabel({ ...s, points: all });
      const p = { id: label, label, x: xy.x, y: xy.y };
      all.push(p);
      out.push(p);
    }
  }
  return out;
}

// # Moves

export function sameObj(s: GeoState, a: Obj, b: Obj): boolean {
  if (a.kind !== b.kind) return false;
  if (a.kind === "seg") return (a.a === b.a && a.b === b.b) || (a.a === b.b && a.b === b.a);
  // Two circles are the same if same centre and same radius.
  return a.a === b.a && Math.abs(dist(pt(s, a.a), pt(s, a.b)) - dist(pt(s, b.a), pt(s, b.b))) < SAME_POINT;
}

/** Commit the draft object (if any) on drop. */
export function commit(s: GeoState): GeoState {
  if (!s.draft) return s;
  const { kind, from, to } = s.draft;
  const base: GeoState = { ...s, draft: undefined };
  const obj: Obj = { id: `o${s.objs.length}-${from}${to}${kind}`, kind, a: from, b: to };
  const detail = kind === "seg" ? `segment ${from}${to}` : `circle centre ${from} through ${to}`;
  if (s.objs.some((o) => sameObj(s, o, obj))) {
    return { ...base, log: [...s.log, { kind: "repeat", detail: `${detail} (already drawn)`, ok: false }] };
  }
  const withObj = { ...base, objs: [...s.objs, obj] };
  const pts = newIntersections(withObj, obj);
  const note = pts.length ? `; new points ${pts.map((p) => p.label).join(", ")}` : "";
  return {
    ...withObj,
    points: [...s.points, ...pts],
    log: [...s.log, { kind: kind === "seg" ? "postulate 1 (segment)" : "postulate 3 (circle)", detail: detail + note, ok: true }],
  };
}

/** The states a drag from point `from` can reach with the current tool. */
export function reachable(s: GeoState, from: string): GeoState[] {
  return s.points.filter((p) => p.id !== from).map((p) => ({ ...s, draft: { kind: s.tool, from, to: p.id } }));
}

// # Problems and graders

const hasSeg = (s: GeoState, a: string, b: string) =>
  s.objs.some((o) => o.kind === "seg" && ((o.a === a && o.b === b) || (o.a === b && o.b === a)));

/** Euclid I.1: on a given segment AB, construct an equilateral triangle. */
export function gradeEquilateral(s: GeoState): Verdict {
  const A = pt(s, "A"), B = pt(s, "B"), ab = dist(A, B);
  const tol = 1e-6 * ab + 1e-6;
  const apexes = s.points.filter(
    (p) => p.id !== "A" && p.id !== "B" && Math.abs(dist(p, A) - ab) < tol && Math.abs(dist(p, B) - ab) < tol,
  );
  if (apexes.length === 0) return { pass: false, message: "No point yet lies at distance AB from both A and B." };
  const done = apexes.find((C) => hasSeg(s, "A", C.id) && hasSeg(s, "B", C.id));
  if (done) return { pass: true, message: `Triangle AB${done.label} is equilateral.` };
  const C = apexes[0];
  return { pass: false, message: `${C.label} is the right apex, but sides A${C.label} and B${C.label} aren't both drawn.` };
}

/** Euclid I.10: bisect the given segment AB (construct its midpoint). */
export function gradeBisect(s: GeoState): Verdict {
  const A = pt(s, "A"), B = pt(s, "B"), ab = dist(A, B);
  const tol = 1e-6 * ab + 1e-6;
  const mid = s.points.find((p) => Math.abs(dist(p, A) - ab / 2) < tol && Math.abs(dist(p, B) - ab / 2) < tol);
  if (mid) return { pass: true, message: `${mid.label} is the midpoint of AB.` };
  return { pass: false, message: "No constructed point is the midpoint of AB yet." };
}

export const geoProblems = [
  {
    key: "I.1",
    title: "Equilateral triangle on AB (Euclid I.1)",
    prompt: "Construct an equilateral triangle on the segment AB.",
    start: () => startState(true),
    grade: gradeEquilateral,
    minimumMoves: 4,
  },
  {
    key: "I.10",
    title: "Bisect AB (Euclid I.10)",
    prompt: "Construct the midpoint of the segment AB.",
    start: () => startState(true),
    grade: gradeBisect,
    minimumMoves: 3,
  },
];
