// Authored batch A: congruence conclusions (SAS third side, SAS angles, SSS angles) and the
// side/angle inequalities of one triangle. Subject content: the learner does not read this.

import type { SkillModule } from "../../engine/types";
import { inferenceOracle, inferenceSpec, type InferenceDef } from "../kit/ledger";
import { ang, angPts, drawnThrough, fact, kindOf, pt, seg, segPts, type EState } from "../kit/state";
import { sasMatch } from "./inequalities";

const drawn = drawnThrough;
/** Three points that make a proper triangle (not on one line). */
const proper = (s: EState, a: string, b: string, c: string) => { const A = pt(s, a), B = pt(s, b), C = pt(s, c); return Math.abs((B.x - A.x) * (C.y - A.y) - (B.y - A.y) * (C.x - A.x)) > 1e-6; };
const premisePts = (s: EState, p: string[]) => [...new Set(p.flatMap((f) => fact(s, f)!.s.flatMap((x) => [...x])))].sort();
/** Drawn segments joining two of these points. */
export const drawnAmong = (s: EState, pts: string[]) => segsAmong(pts).filter((x) => drawnThrough(s, x[0], x[1]));
const segsAmong = (pts: string[]) => pts.flatMap((a, i) => pts.slice(i + 1).map((b) => a + b));
const anglesAmong = (pts: string[]) => pts.flatMap((v) => pts.filter((a) => a !== v).flatMap((a) => pts.filter((b) => b !== v && b > a).map((b) => ang(a, v, b))));
/** Angles whose two arms are premise segments (offered when the premises match no triangles: few, and still
 *  the tempting ones, so a full shelf's offers stay small). */
const armAngles = (s: EState, p: string[]) => {
  const ss = [...new Set(p.flatMap((f) => fact(s, f)!.s).filter((x) => x.length === 2))];
  return [...new Set(ss.flatMap((x, i) => ss.slice(i + 1).flatMap((y) => { const v = [...x].find((c) => y.includes(c)); return v && x !== y ? [ang(x.replace(v, ""), v, y.replace(v, ""))] : []; })))];
};
/** The angles of the two triangles named by the premises (one name per corner). */
const cornerAngles = (tris: string[][]) => tris.flatMap(([a, b, c]) => [ang(b, a, c), ang(a, b, c), ang(a, c, b)]);

export const sasSideDef: InferenceDef = {
  menu: "congruence", recognizedBy: "rec.sas", unit: "inf.sas_side", kind: "infer.sas_side", slots: ["fact", "fact", "afact"], caption: "SAS: the third sides", maxDeps: 3,
  premiseError: (s, p) => (sasMatch(s, p) ? null : "These are not two sides and the angle between them, matched in two triangles."),
  follows: (s, p) => { const m = sasMatch(s, p); return m ? [[seg(m[0][1], m[0][2]), seg(m[1][1], m[1][2])]] : []; },
  // drawn segments among the premises' points: every side of the two triangles, and few enough that a full shelf stays small
  // matched: the sides of the two triangles; otherwise the segments the premises name (few, and the tempting ones)
  conclusionSegs: (s, p) => { const m = sasMatch(s, p); return m ? m.flatMap(([a, b, c]) => [seg(a, b), seg(b, c), seg(a, c)]) : [...new Set(p.flatMap((f) => fact(s, f)!.s).filter((x) => x.length === 2))]; },
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};

export const sasAngDef: InferenceDef = {
  menu: "congruence", recognizedBy: "rec.sas", unit: "inf.sas_ang", kind: "infer.sas_ang", slots: ["fact", "fact", "afact"], caption: "SAS: the remaining angles", concl: "ang_eq", maxDeps: 3,
  premiseError: sasSideDef.premiseError,
  follows: (s, p) => {
    const m = sasMatch(s, p);
    if (!m) return [];
    const [[P, x, z], [Q, y, w]] = m;
    return [[ang(P, x, z), ang(Q, y, w)], [ang(P, z, x), ang(Q, w, y)]];
  },
  conclusionSegs: (s, p) => { const m = sasMatch(s, p); return m ? cornerAngles(m) : armAngles(s, p); },
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};

/** Three side equalities that pair the sides of two triangles: the triangles in matched vertex order. */
export function sssMatch(s: EState, p: string[]): [string[], string[]] | null {
  const S = p.map((f) => fact(s, f)!.s);
  if (S.some((x) => x.length !== 2 || x[0].length !== 2)) return null;
  for (let mask = 0; mask < 8; mask++) {
    const T = S.map((x, i) => x[(mask >> i) & 1]), U = S.map((x, i) => x[1 - ((mask >> i) & 1)]);
    const tri = (G: string[]) => { const pts = [...new Set(G.join(""))]; return pts.length === 3 && new Set(G).size === 3 ? pts : null; };
    const tp = tri(T), up = tri(U);
    if (!tp || !up) continue;
    // the corner opposite side i of T matches the corner opposite side i of U
    const opp = (G: string[], pts: string[], i: number) => pts.find((x) => !segPts(G[i]).includes(x))!;
    const a = [0, 1, 2].map((i) => opp(T, tp, i)), b = [0, 1, 2].map((i) => opp(U, up, i));
    // triangles may share corners (Euclid I.8 often does); only the identical matching says nothing
    if (a.join("") === b.join("")) continue;
    return [a, b];
  }
  return null;
}
export const sssAngDef: InferenceDef = {
  menu: "congruence", recognizedBy: "rec.sss", unit: "inf.sss_ang", kind: "infer.sss_ang", slots: ["fact", "fact", "fact"], caption: "SSS: the angles", concl: "ang_eq", maxDeps: 3,
  premiseError: (s, p) => (sssMatch(s, p) ? null : "These are not the three sides of one triangle each equal to a side of another."),
  follows: (s, p) => {
    const m = sssMatch(s, p);
    if (!m) return [];
    const [T, U] = m;
    return [0, 1, 2].map((i) => { const [j, k] = [0, 1, 2].filter((x) => x !== i); return [ang(T[j], T[i], T[k]), ang(U[j], U[i], U[k])]; });
  },
  conclusionSegs: (s, p) => { const m = sssMatch(s, p); return m ? cornerAngles(m) : armAngles(s, p); },
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};

/** Two sides from one corner, a drawn triangle: the corner opposite each side. */
function triOf(s: EState, x: string, y: string): { A: string; B: string; C: string } | null {
  const [p, q] = segPts(x), [r, t] = segPts(y), A = [p, q].find((v) => v === r || v === t);
  if (!A || x === y) return null;
  const B = p === A ? q : p, C = r === A ? t : r; // x = AB, y = AC
  return drawn(s, A, B) && drawn(s, A, C) && drawn(s, B, C) && proper(s, A, B, C) ? { A, B, C } : null;
}
/** AC > AB in triangle ABC gives ∠ABC > ∠ACB: the greater side has the greater angle opposite it. */
export const sideAngGtDef: InferenceDef = {
  unit: "inf.side_ang_gt", kind: "infer.side_ang_gt", slots: ["gt"], caption: "the greater side has the greater angle", concl: "agt", maxDeps: 1,
  // the "gt" slot also holds angle inequalities: this rule reads sides only (review of authored batch A)
  premiseError: (s, [g]) => (kindOf(fact(s, g)!) === "gt" && triOf(s, fact(s, g)!.s[0], fact(s, g)!.s[1]) ? null : "The two sides are not sides of one drawn triangle from a shared corner."),
  follows: (s, [g]) => { const [x, y] = fact(s, g)!.s, t = triOf(s, x, y)!; return [[ang(t.A, t.C, t.B), ang(t.A, t.B, t.C)]]; },
  conclusionSegs: (s, [g]) => { const [x, y] = fact(s, g)!.s, t = triOf(s, x, y); return t ? cornerAngles([[t.A, t.B, t.C]]) : []; },
  deps: (_s, [g]) => [`fact:${g}`],
};

/** ∠ABC > ∠ACB in triangle ABC gives AC > AB: the greater angle has the greater side opposite it. */
function angTri(s: EState, u: string, v: string): { B: string; C: string; A: string } | null {
  const [a1, B, b1] = angPts(u), [a2, C, b2] = angPts(v);
  const pu = new Set([a1, B, b1]), pv = new Set([a2, C, b2]);
  if (B === C || [...pu].some((x) => !pv.has(x)) || pu.size !== 3) return null;
  const A = [...pu].find((x) => x !== B && x !== C)!;
  return drawn(s, A, B) && drawn(s, A, C) && drawn(s, B, C) && proper(s, A, B, C) ? { A, B, C } : null;
}
export const angSideGtDef: InferenceDef = {
  unit: "inf.ang_side_gt", kind: "infer.ang_side_gt", slots: ["agt"], caption: "the greater angle has the greater side", concl: "gt", maxDeps: 1,
  premiseError: (s, [g]) => (angTri(s, fact(s, g)!.s[0], fact(s, g)!.s[1]) ? null : "The two angles are not two corners of one drawn triangle."),
  follows: (s, [g]) => { const t = angTri(s, fact(s, g)!.s[0], fact(s, g)!.s[1])!; return [[seg(t.A, t.C), seg(t.A, t.B)]]; },
  conclusionSegs: (s, [g]) => { const t = angTri(s, fact(s, g)!.s[0], fact(s, g)!.s[1]); return t ? segsAmong([t.A, t.B, t.C].sort()) : []; },
  deps: (_s, [g]) => [`fact:${g}`],
};

const mod = (def: InferenceDef, node: string, ann: { goal: string; direction: string; why: string }, extra: string): SkillModule<EState> => ({
  unit: def.unit, role: "infer", node, moves: [inferenceSpec(def)], oracle: inferenceOracle(def),
  annotations: { "state with reason": { ...ann, direction: ann.direction.replace("{caption}", def.caption) } },
  explain: (_s, _m, v) => `${v.error ?? ""} ${extra}`.trim(),
});
export const SAS_SIDE = mod(sasSideDef, "sas-third-side", { goal: "Say what the matched triangles give about their third sides.", direction: "Tap the card '{caption}', tap the two side equalities and the angle equality, then name the two third sides.", why: "Two triangles with two sides and the angle between them equal have their third sides equal." }, "The equal angle must lie between the equal sides, and the third side joins the sides' other ends.");
export const SAS_ANG = mod(sasAngDef, "sas-angle", { goal: "Say what the matched triangles give about their other angles.", direction: "Tap the card '{caption}', tap the two side equalities and the angle equality, then name a pair of matching angles.", why: "Two triangles with two sides and the angle between them equal have their remaining angles equal, each opposite the matching side." }, "Matching angles sit opposite matching sides.");
export const SSS_ANG = mod(sssAngDef, "sss-angle", { goal: "Say what the three pairs of equal sides give about the angles.", direction: "Tap the card '{caption}', tap the three side equalities, then name a pair of matching angles.", why: "Two triangles with all three sides equal have their angles equal, each opposite the matching side." }, "Matching angles sit opposite matching sides.");
export const SIDE_ANG_GT = mod(sideAngGtDef, "greater-side-greater-angle", { goal: "Compare the angles opposite the two sides.", direction: "Tap the card '{caption}', tap the inequality, then name the two angles, greater first.", why: "In a triangle the greater side has the greater angle opposite it." }, "The greater angle is the one opposite the greater side, not at its end.");
export const ANG_SIDE_GT = mod(angSideGtDef, "greater-angle-greater-side", { goal: "Compare the sides opposite the two angles.", direction: "Tap the card '{caption}', tap the inequality, then name the two sides, greater first.", why: "In a triangle the greater angle has the greater side opposite it." }, "The greater side is the one opposite the greater angle, not one of its arms.");
/** A side shared by two triangles is equal to itself ("common"). The premises are the two triangles'
 *  corners off the shared side; the player finds the side they share. Naming a side of only one triangle
 *  is the wrong option the card detects. Its own shelf: no other card states it, so no pick is graded. */
const sharedSides = (s: EState, p: string, q: string) => {
  const ids = s.pts.map((x) => x.id).filter((x) => x !== p && x !== q).sort(), out: string[] = [];
  for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) {
    const [x, y] = [ids[i], ids[j]];
    if (drawn(s, x, y) && [p, q].every((c) => drawn(s, c, x) && drawn(s, c, y) && proper(s, x, y, c))) out.push(seg(x, y));
  }
  return out;
};
export const commonDef: InferenceDef = {
  unit: "inf.common", kind: "infer.common", slots: ["pt", "pt"], caption: "a side shared by two triangles is common to both", concl: "seg_eq", maxDeps: 6,
  reflexive: true, menu: "common",
  shape: (s, [p, q]) => sharedSides(s, p, q).length > 0,
  premiseError: (s, [p, q]) => (sharedSides(s, p, q).length ? null : `No two drawn triangles with corners ${p} and ${q} share a side.`),
  follows: (s, [p, q]) => sharedSides(s, p, q).map((x) => [x, x]),
  // the shared sides and every side of either triangle: a side of one triangle only is the wrong statement
  conclusionSegs: (s, [p, q]) => [...new Set(sharedSides(s, p, q).flatMap((x) => [x, ...[p, q].flatMap((c) => [seg(c, x[0]), seg(c, x[1])])]))],
  deps: (s, [p, q]) => [...new Set(sharedSides(s, p, q).flatMap((x) => [p, q].flatMap((c) => [[x[0], x[1]], [c, x[0]], [c, x[1]]])).flatMap(([u, w]) =>
    s.objs.filter((o) => o.kind !== "circle" && pt(s, u).on.includes(o.id) && pt(s, w).on.includes(o.id)).map((o) => `obj:${o.id}`)))],
};
const COMMON_MENU = { site: "common", options: ["inf.common"], foils: { "inf.common": "naming a side that only one of the triangles has" },
  responseModel: "One card on its own shelf: no pick is graded; the side named is the player's." };
const COMMON_BASE = mod(commonDef, "gate:inf.common", { goal: "Say which side the two triangles share.", direction: "Tap the card '{caption}', tap the corners {0} and {1} off the shared side, then name the shared side twice.", why: "A side shared by two triangles is equal to itself, so it is one pair of equal sides." }, "The common side is the one both triangles have.");
export const COMMON = { ...COMMON_BASE, menus: [COMMON_MENU] };

/** The congruence shelf (traces.py MENUS "congruence"): the tests and what they give, as one menu. */
export const CONGRUENCE_MENU = {
  site: "congruence",
  options: ["inf.asa_side", "inf.sas_ang", "inf.sas_side", "inf.sss_ang"],
  foils: {
    "inf.asa_side": "using two angles and a side that does not join them, or matching the triangles in the wrong order",
    "inf.sas_side": "using an angle that is not between the two equal sides",
    "inf.sas_ang": "using an angle that is not between the two equal sides, or pairing angles that are not opposite matching sides",
    "inf.sss_ang": "pairing angles that are not opposite matching sides, or using it with an angle marked instead of the third side",
  },
  responseModel: "A player who wants a test that is not on the shelf commits the closest card or no statement; both are scored as errors of the chosen card.",
};
export const CONGRUENCE_SKILLS = [{ ...SAS_SIDE, menus: [CONGRUENCE_MENU] }, SAS_ANG, SSS_ANG, SIDE_ANG_GT, ANG_SIDE_GT, COMMON];
