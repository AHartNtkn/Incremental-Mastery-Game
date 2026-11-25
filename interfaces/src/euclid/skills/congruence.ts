// Authored batch A: congruence conclusions (SAS third side, SAS angles, SSS angles) and the
// side/angle inequalities of one triangle. Subject content: the learner does not read this.

import type { SkillModule } from "../../engine/types";
import { inferenceOracle, inferenceSpec, type InferenceDef } from "../kit/ledger";
import { ang, angPts, fact, seg, segPts, type EState } from "../kit/state";
import { sasMatch } from "./inequalities";

const drawn = (s: EState, p: string, q: string) => s.objs.some((o) => o.kind === "seg" && seg(o.a, o.b) === seg(p, q));
const premisePts = (s: EState, p: string[]) => [...new Set(p.flatMap((f) => fact(s, f)!.s.flatMap((x) => [...x])))].sort();
const segsAmong = (pts: string[]) => pts.flatMap((a, i) => pts.slice(i + 1).map((b) => a + b));
const anglesAmong = (pts: string[]) => pts.flatMap((v) => pts.filter((a) => a !== v).flatMap((a) => pts.filter((b) => b !== v && b > a).map((b) => ang(a, v, b))));
/** The angles of the two triangles named by the premises (one name per corner). */
const cornerAngles = (tris: string[][]) => tris.flatMap(([a, b, c]) => [ang(b, a, c), ang(a, b, c), ang(a, c, b)]);

export const sasSideDef: InferenceDef = {
  unit: "inf.sas_side", kind: "infer.sas_side", slots: ["fact", "fact", "afact"], caption: "SAS: the third sides", maxDeps: 3,
  premiseError: (s, p) => (sasMatch(s, p) ? null : "These are not two sides and the angle between them, matched in two triangles."),
  follows: (s, p) => { const m = sasMatch(s, p); return m ? [[seg(m[0][1], m[0][2]), seg(m[1][1], m[1][2])]] : []; },
  conclusionSegs: (s, p) => segsAmong(premisePts(s, p)),
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};

export const sasAngDef: InferenceDef = {
  unit: "inf.sas_ang", kind: "infer.sas_ang", slots: ["fact", "fact", "afact"], caption: "SAS: the remaining angles", concl: "ang_eq", maxDeps: 3,
  premiseError: sasSideDef.premiseError,
  follows: (s, p) => {
    const m = sasMatch(s, p);
    if (!m) return [];
    const [[P, x, z], [Q, y, w]] = m;
    return [[ang(P, x, z), ang(Q, y, w)], [ang(P, z, x), ang(Q, w, y)]];
  },
  conclusionSegs: (s, p) => { const m = sasMatch(s, p); return m ? cornerAngles(m) : anglesAmong(premisePts(s, p)); },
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
    if (!tp || !up || tp.some((x) => up.includes(x))) continue;
    // the corner opposite side i of T matches the corner opposite side i of U
    const opp = (G: string[], pts: string[], i: number) => pts.find((x) => !segPts(G[i]).includes(x))!;
    return [[0, 1, 2].map((i) => opp(T, tp, i)), [0, 1, 2].map((i) => opp(U, up, i))];
  }
  return null;
}
export const sssAngDef: InferenceDef = {
  unit: "inf.sss_ang", kind: "infer.sss_ang", slots: ["fact", "fact", "fact"], caption: "SSS: the angles", concl: "ang_eq", maxDeps: 3,
  premiseError: (s, p) => (sssMatch(s, p) ? null : "These are not the three sides of one triangle each equal to a side of another."),
  follows: (s, p) => {
    const m = sssMatch(s, p);
    if (!m) return [];
    const [T, U] = m;
    return [0, 1, 2].map((i) => { const [j, k] = [0, 1, 2].filter((x) => x !== i); return [ang(T[j], T[i], T[k]), ang(U[j], U[i], U[k])]; });
  },
  conclusionSegs: (s, p) => { const m = sssMatch(s, p); return m ? cornerAngles(m) : anglesAmong(premisePts(s, p)); },
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};

/** Two sides from one corner, a drawn triangle: the corner opposite each side. */
function triOf(s: EState, x: string, y: string): { A: string; B: string; C: string } | null {
  const [p, q] = segPts(x), [r, t] = segPts(y), A = [p, q].find((v) => v === r || v === t);
  if (!A || x === y) return null;
  const B = p === A ? q : p, C = r === A ? t : r; // x = AB, y = AC
  return drawn(s, A, B) && drawn(s, A, C) && drawn(s, B, C) ? { A, B, C } : null;
}
/** AC > AB in triangle ABC gives ∠ABC > ∠ACB: the greater side has the greater angle opposite it. */
export const sideAngGtDef: InferenceDef = {
  unit: "inf.side_ang_gt", kind: "infer.side_ang_gt", slots: ["gt"], caption: "the greater side has the greater angle", concl: "agt", maxDeps: 1,
  premiseError: (s, [g]) => (triOf(s, fact(s, g)!.s[0], fact(s, g)!.s[1]) ? null : "The two sides are not sides of one drawn triangle from a shared corner."),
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
  return drawn(s, A, B) && drawn(s, A, C) && drawn(s, B, C) ? { A, B, C } : null;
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
export const CONGRUENCE_SKILLS = [SAS_SIDE, SAS_ANG, SSS_ANG, SIDE_ANG_GT, ANG_SIDE_GT];
