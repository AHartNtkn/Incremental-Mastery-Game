// Angle inference modules (batch 2): angles on a straight line, equals from equal sums, substituting
// equal angles into a sum, right angles are equal, equal adjacent angles on a line are right.
// Subject content: the learner does not read this (decision 2026-11-25).

import type { SkillModule } from "../../engine/types";
import { inferenceOracle, inferenceSpec, type InferenceDef } from "../kit/ledger";
import { ang, angleDeg as angleDegOf, between, drawnThrough, fact, onObj, oppositeSides, pt, seg, type EState } from "../kit/state";

/** D on the line AC as drawn (read off the figure; a marked point on the extension counts too). */
const collinear = (s: EState, a: string, c: string, d: string) => {
  const [A, C, D] = [a, c, d].map((x) => pt(s, x));
  return Math.abs((C.x - A.x) * (D.y - A.y) - (C.y - A.y) * (D.x - A.x)) < 1e-6 * Math.hypot(C.x - A.x, C.y - A.y) ** 2;
};
const drawn = drawnThrough;
/** Angles with a vertex among the points and both ends among the others (the conclusion's offered parts). */
const anglesAmong = (pts: string[]) => {
  const u = [...new Set(pts)];
  return [...new Set(u.flatMap((v) => u.filter((a) => a !== v).flatMap((a) => u.filter((b) => b !== v && b > a).map((b) => ang(a, v, b)))))];
};
const ptsOf = (s: EState, ids: string[]) => ids.flatMap((f) => fact(s, f)!.s.flatMap((x) => [...x]));
/** Incidences of these points on drawn lines: what reading a straight line or a drawn ray rests on. */
const lineDeps = (s: EState, pts: string[]) =>
  s.objs.filter((o) => o.kind !== "circle").flatMap((o) => pts.filter((p) => onObj(s, p, o.id)).map((p) => `on:${p}:${o.id}`));

export const straightDef: InferenceDef = {
  unit: "inf.straight", kind: "infer.straight", slots: ["pt", "pt", "pt", "pt"], caption: "angles on a straight line", concl: "sum2R", ordered: true, maxDeps: 10,
  // three points on one drawn line, and a drawn segment from the second to the fourth
  // (a produced side counts: between() reads an extension, so the shape must too; review of authored batch B)
  shape: (s, [a, b, c, d]) => (s.objs.some((o) => o.kind !== "circle" && [a, b, c].every((x) => onObj(s, x, o.id))) || between(s, a, b, c) || between(s, b, a, c) || between(s, a, c, b)) && drawn(s, b, d),
  premiseError: (s, [a, b, c, d]) => {
    if (!between(s, a, b, c)) return `${b} is not on the straight line ${a}${c} between ${a} and ${c}.`;
    if (!drawn(s, b, d)) return `${b}${d} is not drawn.`;
    if (between(s, a, d, c) || between(s, a, b, d) || between(s, c, b, d) || collinear(s, a, c, d)) return `${d} is on the line itself.`;
    return null;
  },
  follows: (_s, [a, b, c, d]) => [[ang(a, b, d), ang(d, b, c)]],
  // the angles at the point on the line: the statement is about them (angles elsewhere are no plausible slip,
  // and offering them multiplied the search by hundreds; review of batch E)
  conclusionSegs: (_s, p) => anglesAmong(p).filter((x) => x[1] === p[1]),
  deps: (s, p) => lineDeps(s, p),
};

/** Two segments from one point of a straight line, on one side of it: the three angles make two right
 *  angles (the same rule read across two segments; I.13 twice). The middle angle is between the segments. */
export const straight3Def: InferenceDef = {
  unit: "inf.straight", kind: "infer.straight3", slots: ["pt", "pt", "pt", "pt", "pt"], caption: "three angles on a straight line", concl: "sum2R", ordered: true, maxDeps: 12,
  // the two segments in either order are one binding (same key)
  canon: ([a, b, c, d, e]) => [...(a < c ? [a, b, c] : [c, b, a]), ...(d < e ? [d, e] : [e, d])],
  roles: ["line end", "point on the line", "line end", "segment end", "segment end"],
  shape: (s, [a, b, c, d, e]) => (s.objs.some((o) => o.kind !== "circle" && [a, b, c].every((x) => onObj(s, x, o.id))) || between(s, a, b, c)) && drawn(s, b, d) && drawn(s, b, e),
  premiseError: (s, [a, b, c, d, e]) => {
    if (!between(s, a, b, c)) return `${b} is not on the straight line ${a}${c} between ${a} and ${c}.`;
    if (!drawn(s, b, d) || !drawn(s, b, e)) return `The segments from ${b} are not drawn.`;
    for (const x of [d, e]) if (collinear(s, a, c, x)) return `${x} is on the line itself.`;
    // both segments stand on the same side of the line, along different lines (read off the figure, as the straight-line rule does)
    if (oppositeSides(s, d, e, a, c)) return `${d} and ${e} are on opposite sides of the line.`;
    if (collinear(s, b, d, e)) return `${b}${d} and ${b}${e} lie along one line.`;
    return null;
  },
  follows: (s, [a, b, c, d, e]) => {
    const [n, f] = angleDegOf(s, ang(a, b, d)) < angleDegOf(s, ang(a, b, e)) ? [d, e] : [e, d];
    return [[ang(a, b, n), ang(n, b, f), ang(f, b, c)]];
  },
  // the angles at the point only: three of them make the statement
  conclusionSegs: (_s, [a, b, c, d, e]) => anglesAmong([a, c, d, e, b]).filter((x) => x[1] === b),
  deps: (s, p) => lineDeps(s, p),
};

/** x + y = 2R and y + z = 2R give x = z. */
export const subSumDef: InferenceDef = {
  unit: "inf.sub_sum", kind: "infer.sub_sum", slots: ["sum", "sum"], caption: "equals from equal sums", concl: "ang_eq",
  premiseError: (s, [f1, f2]) => {
    const a = fact(s, f1)!.s, b = fact(s, f2)!.s;
    if (a.length !== 2 || b.length !== 2) return "Each sum must have two angles.";
    return a.some((x) => b.includes(x)) ? null : "The two sums share no angle.";
  },
  follows: (s, [f1, f2]) => {
    const a = fact(s, f1)!.s, b = fact(s, f2)!.s;
    return a.filter((y) => b.includes(y)).map((y) => [a.find((x) => x !== y)!, b.find((x) => x !== y)!]).filter(([x, z]) => x !== z);
  },
  // every angle at the premises' vertices between points of the figure (the other vertical pair included)
  conclusionSegs: (s, p) => {
    const vs = new Set(p.flatMap((f) => fact(s, f)!.s.map((x) => x[1])));
    return anglesAmong(s.pts.map((q) => q.id)).filter((x) => vs.has(x[1]));
  },
  deps: (_s, [f1, f2]) => [`fact:${f1}`, `fact:${f2}`],
};

/** Replace angles of a sum by angles equal to them (each equality used once). */
export const sumAngDef: InferenceDef = {
  unit: "inf.sum_ang", kind: "infer.sum_ang", slots: ["afact", "afact", "sum"], caption: "equals put into a sum", concl: "sum2R",
  premiseError: (s, [e1, e2, t]) => {
    const T = fact(s, t)!.s;
    for (const e of [e1, e2]) if (!fact(s, e)!.s.some((x) => T.includes(x))) return `Neither angle of ${e} is in the sum.`;
    return null;
  },
  follows: (s, [e1, e2, t]) => {
    const out: string[][] = [];
    const sub = (T: string[], e: string) => { const [x, y] = fact(s, e)!.s; return [...(T.includes(x) ? [T.map((z) => (z === x ? y : z))] : []), ...(T.includes(y) ? [T.map((z) => (z === y ? x : z))] : [])]; };
    for (const T1 of sub(fact(s, t)!.s, e1)) for (const T2 of sub(T1, e2)) if (new Set(T2).size === T2.length) out.push(T2);
    return out;
  },
  conclusionSegs: (s, p) => [...new Set(p.flatMap((f) => fact(s, f)!.s))],
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};

export const rightEqDef: InferenceDef = {
  unit: "inf.right_eq", kind: "infer.right_eq", slots: ["right", "right"], caption: "right angles are equal", concl: "ang_eq",
  premiseError: () => null,
  follows: (s, [r1, r2]) => [[fact(s, r1)!.s[0], fact(s, r2)!.s[0]]],
  conclusionSegs: (s, p) => anglesAmong(ptsOf(s, p)),
  deps: (_s, [r1, r2]) => [`fact:${r1}`, `fact:${r2}`],
};

/** Two equal angles that together make two right angles are each right. */
export const equalSuppRightDef: InferenceDef = {
  unit: "inf.equal_supp_right", kind: "infer.equal_supp_right", slots: ["afact", "sum"], caption: "equal angles making two right angles are right", concl: "right",
  premiseError: (s, [e, t]) => {
    const E = [...fact(s, e)!.s].sort().join(), T = [...fact(s, t)!.s].sort().join();
    return E === T ? null : "The equal angles are not the two angles of the sum.";
  },
  follows: (s, [e]) => fact(s, e)!.s.map((x) => [x]),
  conclusionSegs: (s, p) => anglesAmong(ptsOf(s, p)),
  deps: (_s, [e, t]) => [`fact:${e}`, `fact:${t}`],
};

const angleModule = (def: InferenceDef, ann: { goal: string; direction: string; why: string }, explainExtra: string): SkillModule<EState> => ({
  unit: def.unit, role: "infer", node: `gate:${def.unit}`, moves: [inferenceSpec(def)], oracle: inferenceOracle(def),
  annotations: { "state with reason": { ...ann, direction: ann.direction.replace("{caption}", def.caption) } },
  explain: (_s, m, v) => `${v.error ?? ""} ${m.kind === def.kind ? explainExtra : ""}`.trim(),
});

const STRAIGHT2 = angleModule(straightDef, {
  goal: "Say what the two angles beside the line make together.",
  direction: "Tap the card '{caption}', tap the line's two ends, the point between them, and the end of the drawn segment, then name the two angles.",
  why: "A segment standing on a straight line makes two angles that together are two right angles.",
}, "The point in the middle must lie on the line between its two ends, and the other segment must be drawn from it.");
// one unit, two cards: the straight line read across one segment or across two
export const STRAIGHT: SkillModule<EState> = { ...STRAIGHT2, moves: [...STRAIGHT2.moves, inferenceSpec(straight3Def)], oracle: (s) => [...STRAIGHT2.oracle!(s), ...inferenceOracle(straight3Def)(s)] };
export const SUB_SUM = angleModule(subSumDef, {
  goal: "Combine the two sums.",
  direction: "Tap the card '{caption}', tap the two sums, then name the two angles that are equal.",
  why: "Both sums are two right angles and share an angle; take it away and what is left is equal.",
}, "The two sums must share an angle; the two angles left over are equal.");
export const SUM_ANG = angleModule(sumAngDef, {
  goal: "Put the equal angles into the sum.",
  direction: "Tap the card '{caption}', tap the two equalities and the sum, then name the angles of the new sum.",
  why: "An angle in a sum can be replaced by an angle equal to it; the total stays two right angles.",
}, "Each equality must replace one angle of the sum by its equal.");
export const RIGHT_EQ = angleModule(rightEqDef, {
  goal: "Compare the two right angles.",
  direction: "Tap the card '{caption}', tap the two statements, then name the two angles.",
  why: "Every right angle equals every other right angle.",
}, "Both premises must say an angle is right.");
export const EQUAL_SUPP_RIGHT = angleModule(equalSuppRightDef, {
  goal: "Say what kind of angle each of the two equal angles is.",
  direction: "Tap the card '{caption}', tap the equality and the sum, then name an angle.",
  why: "Two equal angles that together make two right angles are one right angle each.",
}, "The two equal angles must be exactly the two angles of the sum.");

export const ANGLE_SKILLS = [STRAIGHT, SUB_SUM, SUM_ANG, RIGHT_EQ, EQUAL_SUPP_RIGHT];
