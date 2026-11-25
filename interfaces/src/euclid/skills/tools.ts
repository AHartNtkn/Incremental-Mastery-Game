// Construction tools as holes (brainstorm 07 §3). The compact form cites the
// construction on its input, and the player chooses among its results; that one commit
// is the tool's unit. The expanded form is the construction done again in
// place, inside a frame. Subject content: the learner does not read this.

import type { SkillModule } from "../../engine/types";
import { inferenceOracle, inferenceSpec, type InferenceDef } from "../kit/ledger";
import { crossings, dist, type XY } from "../kit/geom";
import { along, citedStatement, citeSpec, rotate, unit, type CiteDef } from "../kit/cite";
import { ang, angleDeg, pt, seg, type EState } from "../kit/state";

const apexXY = (P: XY, Q: XY, side: number) => crossings({ kind: "circle", c: P, r: dist(P, Q) }, { kind: "circle", c: Q, r: dist(P, Q) })[side];
/** Straight objects through both points (by the construction's record of incidence). */
const linesThrough = (s: EState, p: string, q: string) => s.objs.filter((o) => o.kind !== "circle" && pt(s, p).on.includes(o.id) && pt(s, q).on.includes(o.id)).map((o) => o.id);
const segsAmong = (ps: string[]) => [...new Set(ps.flatMap((a, i) => ps.slice(i + 1).filter((b) => b !== a).map((b) => seg(a, b))))];

// --- I.1: equilateral triangle on a segment ------------------------------------------------------

const EQUILATERAL: CiteDef = {
  unit: "tool.equilateral", kind: "cite.equilateral", caption: "equilateral triangle on a segment", inputs: ["seg"], variants: 2,
  reorder: (v, [sw]) => (sw ? 1 - v : v),
  place: (s, [[p, q]], side) => ({ pts: [apexXY(pt(s, p), pt(s, q), side)], segs: [[p, 0], [q, 0]] }),
  record: ([[p, q]], [r]) => [p, q, r],
};
const citeEquilateral = citeSpec(EQUILATERAL);

/** Stating what the cited construction gives: the player names two sides and cites the triangle. */
export const equilateralSidesDef: InferenceDef = {
  unit: "tool.equilateral", kind: "infer.equilateral", slots: ["pt", "pt", "pt"], caption: "sides of a constructed equilateral triangle",
  premiseError: (s, p) => (s.cited ?? []).some((c) => c.unit === "tool.equilateral" && p.every((x) => c.pts.includes(x))) ? null : "These three points are not a triangle built with the equilateral construction.",
  follows: (_s, [a, b, c]) => [[seg(a, b), seg(a, c)], [seg(a, b), seg(b, c)], [seg(a, c), seg(b, c)]],
  conclusionSegs: (_s, [a, b, c]) => [seg(a, b), seg(a, c), seg(b, c)],
  deps: (_s, [a, b, c]) => [`cite:${a}`, `cite:${b}`, `cite:${c}`], // only the apex's citation exists
};
const sidesSpec = inferenceSpec(equilateralSidesDef);

export const EQUILATERAL_TOOL: SkillModule<EState> = {
  unit: "tool.equilateral", role: "execute", node: "equilateral-on-segment", moves: [citeEquilateral, sidesSpec],
  annotations: {
    "cite construction": { goal: "Get a point as far from both ends of a segment as they are from each other.", direction: "Tap the triangle tool, tap {0}{1}, and choose result {2}.", why: "The construction is already proved, so it can be used as one step." },
    "state with reason": { goal: "Say what the construction gives you.", direction: "Tap the card for the constructed triangle, tap its three corners, then name {3} and {4}.", why: "All three sides of the constructed triangle are equal; that is what the construction proved." },
  },
  oracle: (s) => [...citeEquilateral.offers(s), ...inferenceOracle(equilateralSidesDef)(s)],
  menus: [{ site: "tools", options: ["tool.equilateral", "tool.copy", "tool.cut", "tool.copy_angle", "tool.parallel", "tool.bisect_angle"],
    foils: {
      "tool.equilateral": "using the triangle where a different construction is needed",
      "tool.copy": "placing a length where the construction needs it cut off along a given line",
      "tool.cut": "cutting off from the less, or from a segment the length does not have to lie on",
      "tool.copy_angle": "copying the angle on the wrong side of the line, so the angles are not alternate",
      "tool.parallel": "drawing a parallel where the problem needs a line through two given points",
      "tool.bisect_angle": "bisecting an angle whose halves the proof does not use",
    },
    responseModel: "Each tool gives its own kind of figure, so no tool choice is graded as a card pick (which tool to use is a plan); the inputs and the result chosen are the player's." }],
};

// --- the other cited constructions ---------------------------------------------------------------

/** A tool module: the citation and the statement of what it gives, with their annotations. */
function toolModule(def: CiteDef, stmt: InferenceDef, node: string, cite: { goal: string; direction: string }, state: { goal: string; direction: string; why: string }): SkillModule<EState> {
  const c = citeSpec(def), st = inferenceSpec(stmt);
  return {
    unit: def.unit, role: "execute", node, moves: [c, st],
    annotations: { "cite construction": { ...cite, why: "The construction is already proved, so it can be used as one step." }, "state with reason": state },
    oracle: (s) => [...c.offers(s), ...inferenceOracle(stmt)(s)],
    menus: [{ site: `cite:${def.unit}`, options: [def.unit], foils: { [def.unit]: "stating a part the construction did not make equal (the wrong segment or angle)" },
      responseModel: "One card on its own shelf: no pick is graded; the statement named is the player's." }],
  };
}

/** I.2: at a point, a segment equal to a given one. The result's direction follows the construction (the
 *  triangle on the join to either end of the given segment, on either side), so there are four results. */
export const COPY: CiteDef = {
  unit: "tool.copy", kind: "cite.copy", caption: "segment placed at a point", inputs: ["pt", "part"], variants: 4, roles: ["the point", "the length"],
  reorder: (v, [, sw]) => (sw ? v ^ 2 : v),
  valid: (_s, [[a], [b, c]]) => a !== b && a !== c,
  place: (s, [[a], [b, c]], v) => {
    const [q, r] = v >> 1 ? [c, b] : [b, c];
    const A = pt(s, a), D = apexXY(A, pt(s, q), v & 1);
    return { pts: [along(A, unit(D, A), dist(pt(s, q), pt(s, r)))], segs: [[a, 0]] };
  },
  record: ([[a], [b, c]], [l]) => [a, l, b, c],
};
const copyStmt = citedStatement({ unit: "tool.copy", kind: "infer.copy", caption: "a segment placed at a point equals the given one", concl: "seg_eq", at: [1],
  gives: ([a, l, b, c]) => [[seg(a, l), seg(b, c)]], parts: (r) => segsAmong(r) });
export const COPY_TOOL = toolModule(COPY, copyStmt, "copy-segment-to-point",
  { goal: "Put a length at a point.", direction: "Tap the tool, tap the point {0} and the segment {1}{2}, and choose result {3}." },
  { goal: "Say what the placed segment equals.", direction: "Tap the card, tap the point the tool made, then name {1} and {2}.", why: "The construction proved the placed segment equal to the given one." });

/** I.3: from the greater of two segments, cut off at either end a part equal to the less. Taken the
 *  wrong way round (from the less) the citation is still committable, and is scored as a misuse. */
const longer = (s: EState, [a, b]: string[], [c, d]: string[]) => dist(pt(s, c), pt(s, d)) < dist(pt(s, a), pt(s, b)) - 1e-6;
export const CUT: CiteDef = {
  unit: "tool.cut", kind: "cite.cut", caption: "part cut off from a segment", inputs: ["part", "part"], variants: 2, roles: ["the greater", "the less"],
  reorder: (v, [sw]) => (sw ? v ^ 1 : v),
  valid: (_s, [[a, b], [c, d]]) => `${a}${b}` !== `${c}${d}`,
  misuse: (s, [g, l]) => (longer(s, g, l) ? null : `${l.join("")} is not less than ${g.join("")}, so it cannot be cut off from it.`),
  place: (s, [[a, b], [c, d]], v) => {
    const [e, o] = v ? [b, a] : [a, b];
    const ok = longer(s, [a, b], [c, d]);
    // from the less, the length runs past the far end, off the segment: no incidence is recorded
    return { pts: [along(pt(s, e), unit(pt(s, e), pt(s, o)), dist(pt(s, c), pt(s, d)))], segs: [], on: [ok ? linesThrough(s, a, b) : []] };
  },
  // the end the cut was made at comes first
  record: ([[a, b], [c, d]], [x], v) => (v ? [b, x, a, c, d] : [a, x, b, c, d]),
};
const cutStmt = citedStatement({ unit: "tool.cut", kind: "infer.cut", caption: "the part cut off equals the less", concl: "seg_eq", at: [1],
  gives: ([e, x, , c, d]) => [[seg(e, x), seg(c, d)]], parts: (r) => segsAmong(r) });
const cutGives: InferenceDef = { ...cutStmt,
  premiseError: (s, p) => {
    const r = (s.cited ?? []).find((c) => c.unit === "tool.cut" && c.pts[1] === p[0]);
    return r && !longer(s, [r.pts[0], r.pts[2]], [r.pts[3], r.pts[4]]) ? "That cut was made from the less, so it gives nothing." : cutStmt.premiseError(s, p);
  } };
export const CUT_TOOL = toolModule(CUT, cutGives, "cut-off-from-greater",
  { goal: "Cut off from the greater segment a part equal to the less.", direction: "Tap the tool, tap {0}{1} and then {2}{3}, and choose result {4}." },
  { goal: "Say what the part cut off equals.", direction: "Tap the card, tap the point the tool made, then name {1} and {2}.", why: "The construction proved the part cut off equal to the less." });

/** I.23: at an end of a drawn segment, on either side of it, an angle equal to a given angle. */
export const COPY_ANGLE: CiteDef = {
  unit: "tool.copy_angle", kind: "cite.copy_angle", caption: "angle copied at a point", inputs: ["part", "angle"], variants: 4, roles: ["the line", "the angle"],
  reorder: (v, [sw]) => (sw ? v ^ 2 : v),
  place: (s, [[x, y], [a, v, b]], k) => {
    const [p, q] = k >> 1 ? [y, x] : [x, y];
    const P = pt(s, p), d = rotate(unit(P, pt(s, q)), (k & 1 ? 1 : -1) * angleDeg(s, ang(a, v, b)));
    return { pts: [along(P, d, dist(P, pt(s, q)))], segs: [[p, 0]] };
  },
  // the end the angle was made at comes first
  record: ([[x, y], [a, v, b]], [f], k) => (k >> 1 ? [y, f, x, a, v, b] : [x, f, y, a, v, b]),
};
const copyAngleStmt = citedStatement({ unit: "tool.copy_angle", kind: "infer.copy_angle", caption: "a copied angle equals the given one", concl: "ang_eq", at: [1],
  gives: ([x, f, y, a, v, b]) => [[ang(f, x, y), ang(a, v, b)]],
  parts: ([x, f, y, a, v, b]) => [ang(f, x, y), ang(f, y, x), ang(x, f, y), ang(a, v, b), ang(v, a, b), ang(v, b, a)] });
export const COPY_ANGLE_TOOL = toolModule(COPY_ANGLE, copyAngleStmt, "copy-angle",
  { goal: "Put a given angle at a point on a line.", direction: "Tap the tool, tap the segment {0}{1}, tap the angle {2}{3}{4}, and choose result {5}." },
  { goal: "Say what the copied angle equals.", direction: "Tap the card, tap the point the tool made, then name {1} and {2}.", why: "The construction proved the copied angle equal to the given one." });

/** I.31: through a point off a drawn segment, a line parallel to it (drawn both ways from the point). */
export const PARALLEL: CiteDef = {
  unit: "tool.parallel", kind: "cite.parallel", caption: "parallel through a point", inputs: ["pt", "part"], variants: 1, roles: ["the point", "the line"],
  valid: (s, [[a], [b, c]]) => {
    if (a === b || a === c) return false;
    const [A, B, C] = [pt(s, a), pt(s, b), pt(s, c)];
    return Math.abs((B.x - A.x) * (C.y - A.y) - (B.y - A.y) * (C.x - A.x)) > 1e-3 * dist(B, C) * Math.max(dist(A, B), dist(A, C));
  },
  place: (s, [[a], [b, c]]) => {
    const A = pt(s, a), u = unit(pt(s, b), pt(s, c)), L = 0.6 * dist(pt(s, b), pt(s, c));
    // the two ends in a fixed order (left to right on the canvas), so the result does not depend on how BC is named
    const ends = [along(A, u, -L), along(A, u, L)].sort((p, q) => p.x - q.x || p.y - q.y);
    return { pts: ends, segs: [[0, 1]], through: [[0, a]] };
  },
  record: ([[a], [b, c]], [e, f]) => [e, f, a, b, c],
};
const parallelStmt = citedStatement({ unit: "tool.parallel", kind: "infer.parallel", caption: "the line drawn is parallel", concl: "par", at: [0, 1],
  gives: ([e, f, a, b, c]) => [[seg(e, f), seg(b, c)], [seg(e, a), seg(b, c)], [seg(a, f), seg(b, c)]], parts: (r) => segsAmong(r) });
export const PARALLEL_TOOL = toolModule(PARALLEL, parallelStmt, "parallel-through-point",
  { goal: "Draw a line through a point parallel to a given line.", direction: "Tap the tool, tap the point {0} and the segment {1}{2}." },
  { goal: "Say what the drawn line is parallel to.", direction: "Tap the card, tap an end of the drawn line, then name {1} and {2}.", why: "The construction proved the line drawn parallel to the given one." });

/** I.9: the bisector of an angle, drawn to the segment joining its arms' ends where that is drawn. */
export const BISECT_ANGLE: CiteDef = {
  unit: "tool.bisect_angle", kind: "cite.bisect_angle", caption: "bisector of an angle", inputs: ["angle"], variants: 1,
  place: (s, [[a, v, b]]) => {
    const V = pt(s, v), A = pt(s, a), B = pt(s, b), ua = unit(V, A), ub = unit(V, B), d = unit({ x: 0, y: 0 }, { x: ua.x + ub.x, y: ua.y + ub.y });
    const base = linesThrough(s, a, b);
    if (!base.length) return { pts: [along(V, d, (dist(V, A) + dist(V, B)) / 2)], segs: [[v, 0]] };
    // where the bisector meets AB: V + t d = A + u (B - A)
    const ex = B.x - A.x, ey = B.y - A.y, den = d.x * ey - d.y * ex, t = ((A.x - V.x) * ey - (A.y - V.y) * ex) / den;
    return { pts: [along(V, d, t)], segs: [[v, 0]], on: [base] };
  },
  record: ([[a, v, b]], [f]) => [v, f, a, b],
};
const bisectStmt = citedStatement({ unit: "tool.bisect_angle", kind: "infer.bisect_angle", caption: "the bisector makes equal angles", concl: "ang_eq", at: [1],
  gives: ([v, f, a, b]) => [[ang(a, v, f), ang(f, v, b)]],
  parts: ([v, f, a, b]) => [ang(a, v, f), ang(f, v, b), ang(a, v, b), ang(v, f, a), ang(v, f, b), ang(v, a, f), ang(v, b, f)] });
export const BISECT_ANGLE_TOOL = toolModule(BISECT_ANGLE, bisectStmt, "bisect-angle",
  { goal: "Bisect a given angle.", direction: "Tap the tool, then tap the angle {0}{1}{2}." },
  { goal: "Say what the bisector gives.", direction: "Tap the card, tap the point the tool made, then name {1} and {2}.", why: "The construction proved the two halves equal." });

export const CITED_TOOLS = [COPY_TOOL, CUT_TOOL, COPY_ANGLE_TOOL, PARALLEL_TOOL, BISECT_ANGLE_TOOL];
