// Inequalities, areas and contradiction (batch 5): the exterior angle exceeds each interior opposite
// angle (and finding them), the whole is greater than the part, equals substituted into an inequality,
// a part cannot equal the whole, SAS triangles are equal in area, equals taken from equal areas.
// Subject content: the learner does not read this.

import type { SkillModule } from "../../engine/types";
import { answerOracle, answerSpec, inferenceOracle, inferenceSpec, type InferenceDef, type RecognitionDef } from "../kit/ledger";
import { drawnThrough, ang, angKey, angPts, between, fact, kindOf, onObj, seg, segPts, type EState } from "../kit/state";

const drawn = drawnThrough;
const tri = (a: string, b: string, c: string) => [a, b, c].sort().join("");
const lineDeps = (s: EState, pts: string[]) =>
  s.objs.filter((o) => o.kind !== "circle").flatMap((o) => pts.filter((p) => onObj(s, p, o.id)).map((p) => `on:${p}:${o.id}`));
const anglesAt = (vs: string[], pts: string[]) => [...new Set(vs.flatMap((v) => pts.filter((a) => a !== v).flatMap((a) => pts.filter((b) => b !== v && b > a).map((b) => ang(a, v, b)))))];

/** Triangle ABC with BC produced to D: the exterior angle ACD exceeds BAC and ABC. Premises (A, B, C, D). */
export const extGtDef: InferenceDef = {
  // a binding is a drawn triangle a b c with d on the line bc (beyond either end, or between: wrong ones stay)
  shape: (s, [a, b, c, d]) => drawn(s, a, b) && drawn(s, a, c) && (between(s, b, c, d) || between(s, c, b, d) || between(s, b, d, c)),
  recognizedBy: "rec.ext", unit: "inf.ext_gt", kind: "infer.ext_gt", slots: ["pt", "pt", "pt", "pt"], caption: "the exterior angle is greater", concl: "agt", ordered: true, maxDeps: 12,
  premiseError: (s, [a, b, c, d]) => {
    if (!drawn(s, a, b) || !drawn(s, a, c) || !(drawn(s, b, c) || between(s, b, c, d))) return `${a}${b}${c} is not a drawn triangle.`;
    if (!between(s, b, c, d)) return `${d} is not on ${b}${c} produced beyond ${c}.`;
    return null;
  },
  follows: (_s, [a, b, c, d]) => [[ang(a, c, d), ang(b, a, c)], [ang(a, c, d), ang(a, b, c)]],
  // one name per angle: at b, D lies on the ray BC, so ∠ABD is ∠ABC and ∠CBD is no angle; ∠BCD is straight
  conclusionSegs: (_s, [a, b, c, d]) => anglesAt([a, b, c], [a, b, c, d]).filter((x) => !(angPts(x)[1] === b && x.includes(d)) && x !== ang(b, c, d)),
  deps: (s, p) => lineDeps(s, p),
};

/** B between A and C: AC is greater than AB and than BC. Premises (A, B, C). */
export const wholeGtDef: InferenceDef = {
  unit: "inf.whole_gt", kind: "infer.whole_gt", slots: ["pt", "pt", "pt"], caption: "the whole is greater than the part", concl: "gt", ordered: true,
  canon: ([a, b, c]) => (a < c ? [a, b, c] : [c, b, a]),
  premiseError: (s, [a, b, c]) => (between(s, a, b, c) ? null : `${b} is not on ${a}${c} between ${a} and ${c}.`),
  follows: (_s, [a, b, c]) => [[seg(a, c), seg(a, b)], [seg(a, c), seg(b, c)]],
  conclusionSegs: (_s, [a, b, c]) => [seg(a, b), seg(b, c), seg(a, c)],
  deps: (s, p) => lineDeps(s, p),
};

/** x = y and x > z (or z > x) give y > z (or z > y). */
export const eqGtDef: InferenceDef = {
  unit: "inf.eq_gt", kind: "infer.eq_gt", slots: ["fact", "gt"], caption: "equals put into an inequality", concl: "gt",
  premiseError: (s, [e, g]) => (kindOf(fact(s, g)!) === "gt" && fact(s, e)!.s.some((x) => fact(s, g)!.s.includes(x)) ? null : "The equality and the inequality share no segment."),
  follows: (s, [e, g]) => {
    const [x, y] = fact(s, e)!.s, G = fact(s, g)!.s, out: string[][] = [];
    for (const [u, v] of [[x, y], [y, x]]) { if (G[0] === u && G[1] !== v) out.push([v, G[1]]); if (G[1] === u && G[0] !== v) out.push([G[0], v]); }
    return out;
  },
  conclusionSegs: (s, p) => [...new Set(p.flatMap((f) => fact(s, f)!.s))],
  deps: (_s, [e, g]) => [`fact:${e}`, `fact:${g}`],
};

/** An equality and an inequality between the same two parts cannot both hold. */
export const contraDef: InferenceDef = {
  unit: "inf.contra", kind: "infer.contra", slots: ["eqany", "gt"], caption: "a part cannot equal the whole", concl: "contra",
  premiseError: (s, [e, g]) => {
    const E = [...fact(s, e)!.s].sort().join(), G = [...fact(s, g)!.s].sort().join();
    const pair = `${kindOf(fact(s, e)!)}/${kindOf(fact(s, g)!)}`, same = pair === "seg_eq/gt" || pair === "ang_eq/agt";
    return E === G && same ? null : "The equality and the inequality are not about the same two parts.";
  },
  follows: () => [[]],
  conclusionSegs: () => [],
  deps: (_s, [e, g]) => [`fact:${e}`, `fact:${g}`],
};

/** SAS: two sides and the angle between them equal ⇒ the triangles are equal in area. */
export const congAreaDef: InferenceDef = {
  unit: "inf.cong_area", kind: "infer.cong_area", slots: ["fact", "fact", "afact"], caption: "SAS: equal in area", concl: "area",
  premiseError: (s, p) => (sasMatch(s, p) ? null : "These are not two sides and the angle between them, matched in two triangles."),
  follows: (s, p) => { const m = sasMatch(s, p); return m ? [[tri(...(m[0] as [string, string, string])), tri(...(m[1] as [string, string, string]))]] : []; },
  conclusionSegs: (s, p) => {
    const pts = [...new Set(p.flatMap((f) => fact(s, f)!.s.flatMap((x) => [...x])))].sort();
    return pts.flatMap((a, i) => pts.slice(i + 1).flatMap((b, j) => pts.slice(i + j + 2).map((c) => a + b + c)));
  },
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};
export function sasMatch(s: EState, [s1, s2, a]: string[]): [string[], string[]] | null {
  const A = fact(s, a)!.s, S1 = fact(s, s1)!.s, S2 = fact(s, s2)!.s;
  for (const [u, v] of [[A[0], A[1]], [A[1], A[0]]]) {
    const [x, P, z] = angPts(u), [y, Q, w] = angPts(v);
    for (const [y2, w2] of [[y, w], [w, y]]) {
      const ok = (S: string[], m: string, n: string) => (S[0] === m && S[1] === n) || (S[0] === n && S[1] === m);
      if ((ok(S1, seg(P, x), seg(Q, y2)) && ok(S2, seg(P, z), seg(Q, w2))) || (ok(S2, seg(P, x), seg(Q, y2)) && ok(S1, seg(P, z), seg(Q, w2)))) return [[P, x, z], [Q, y2, w2]];
    }
  }
  return null;
}

/** Equal wholes, equal parts cut off from the same vertex along a side: the remainders are equal.
 *  Whole triangle A B C with D on BC; part A B D; remainder A D C. */
export const subAreaDef: InferenceDef = {
  unit: "inf.sub_area", kind: "infer.sub_area", slots: ["area", "area"], caption: "equals from equal areas", concl: "area",
  premiseError: (s, p) => (subAreaFollows(s, p).length ? null : "One statement must be about two wholes and the other about a part of each, cut off along a side."),
  follows: (s, p) => subAreaFollows(s, p),
  conclusionSegs: (s, p) => {
    const pts = [...new Set(p.flatMap((f) => fact(s, f)!.s.flatMap((x) => [...x])))].sort();
    return pts.flatMap((a, i) => pts.slice(i + 1).flatMap((b, j) => pts.slice(i + j + 2).map((c) => a + b + c)));
  },
  deps: (s, p) => [...p.map((f) => `fact:${f}`), ...lineDeps(s, [...new Set(p.flatMap((f) => fact(s, f)!.s.flatMap((x) => [...x])))])],
};
/** If part P lies in whole W (W = A B C, P = A B D with D strictly between B and C), its remainder. */
function remainder(s: EState, W: string, P: string): string | null {
  const w = [...W], p = [...P], shared = w.filter((x) => p.includes(x));
  if (shared.length !== 2) return null;
  const D = p.find((x) => !w.includes(x))!, C = w.find((x) => !p.includes(x))!;
  for (const B of shared) { const A = shared.find((x) => x !== B)!; if (between(s, B, D, C)) return tri(A, D, C); }
  return null;
}
function subAreaFollows(s: EState, [f1, f2]: string[]): string[][] {
  const out: string[][] = [];
  for (const [wf, pf] of [[f1, f2], [f2, f1]]) {
    const [W1, W2] = fact(s, wf)!.s, [P1, P2] = fact(s, pf)!.s;
    for (const [a, b] of [[P1, P2], [P2, P1]]) { const r1 = remainder(s, W1, a), r2 = remainder(s, W2, b); if (r1 && r2) out.push([r1, r2]); }
  }
  return out;
}

/** Find an interior angle opposite to a given exterior angle (a triangle with one side produced). */
export const recExtDef: RecognitionDef = {
  unit: "rec.ext", kind: "pick.ext", caption: "interior opposite angle",
  question: ([q]) => `An interior angle opposite to the exterior angle ∠${q}:`,
  // the three interior angles, and the angles at the far corner that reach the produced side (foils)
  options: (s, [q]) => {
    const { A, B, C, D } = extParts(s, q);
    // the exterior angle at B, where AB is produced, if drawn: a foil at the corner the question does not name
    const X = s.pts.find((p) => !(s.tris ?? []).some((t) => t.includes(p.id)) && p.id !== D && between(s, A, B, p.id))?.id;
    return [ang(B, A, C), ang(A, B, C), ang(A, C, B), ang(C, A, D), ang(B, A, D), ...(X ? [ang(C, B, X)] : [])];
  },
  correct: (s, [q], ans) => { const { A, B, C } = extParts(s, q); return ans === ang(B, A, C) || ans === ang(A, B, C); },
  keyOf: (s, ans) => angKey(s, ans),
};
/** The exterior angle q = ∠(A C D) of triangle A B C with B C produced to D: A is the corner on the angle's other arm. */
function extParts(s: EState, q: string) {
  const [x, C, y] = angPts(q), t = (s.tris ?? []).find((n) => n.includes(C))!;
  const D = [x, y].find((p) => !t.includes(p))!, A = [x, y].find((p) => p !== D)!, B = [...t].find((p) => p !== A && p !== C)!;
  return { A, B, C, D };
}
void segPts;

const mod = (def: InferenceDef, ann: { goal: string; direction: string; why: string }, extra: string): SkillModule<EState> => ({
  unit: def.unit, role: "infer", node: `gate:${def.unit}`, moves: [inferenceSpec(def)], oracle: inferenceOracle(def),
  annotations: { "state with reason": { ...ann, direction: ann.direction.replace("{caption}", def.caption) } },
  explain: (_s, _m, v) => `${v.error ?? ""} ${extra}`.trim(),
});
export const EXT_GT = mod(extGtDef, { goal: "Compare the exterior angle with an angle inside the triangle.", direction: "Tap the card '{caption}', tap the triangle's corners (the produced side's far end last but one) and the point on the produced side, then name the two angles, greater first.", why: "An exterior angle of a triangle is greater than either interior angle opposite it." }, "The angle compared must be inside the triangle, at one of the two corners away from the exterior angle.");
export const WHOLE_GT = mod(wholeGtDef, { goal: "Compare a whole segment with a part of it.", direction: "Tap the card '{caption}', tap the ends and the point between, then name the whole and the part, greater first.", why: "The whole is greater than the part." }, "The greater one must be the whole.");
export const EQ_GT = mod(eqGtDef, { goal: "Put the equal segment into the inequality.", direction: "Tap the card '{caption}', tap the equality and the inequality, then name the new inequality, greater first.", why: "A segment equal to one side of an inequality can take its place." }, "Replace a segment of the inequality by one equal to it, keeping which side is greater.");
export const CONTRA = mod(contraDef, { goal: "Show the statements cannot all hold.", direction: "Tap the card '{caption}', tap the equality and the inequality about the same two parts, then state it.", why: "Two things cannot be both equal and one greater than the other." }, "The equality and the inequality must be about the same two parts.");
export const CONG_AREA = mod(congAreaDef, { goal: "Compare the areas of the two triangles.", direction: "Tap the card '{caption}', tap the two side equalities and the angle equality, then name the two triangles.", why: "Triangles with two sides and the angle between them equal are equal in area." }, "The equal angle must lie between the equal sides, matched in the same order.");
export const SUB_AREA = mod(subAreaDef, { goal: "Take the equal parts from the equal wholes.", direction: "Tap the card '{caption}', tap the statement about the wholes and the one about the parts, then name the two remainders.", why: "Equal parts taken from equal wholes leave equal remainders." }, "Each part must be cut from its whole along a side, from a shared corner.");
const pickExt = answerSpec(recExtDef);
export const REC_EXT: SkillModule<EState> = {
  unit: "rec.ext", role: "recognize", node: "gate:rec.ext", moves: [pickExt], oracle: answerOracle(pickExt),
  annotations: { "pick answer": { goal: "Find an angle inside the triangle opposite the exterior angle.", direction: "Tap an angle of the triangle at a corner away from the exterior angle.", why: "The interior opposite angles are the two corners of the triangle not next to the exterior angle." } },
  explain: (_s, _m, v) => `${v.error ?? ""} The interior opposite angles are at the two corners away from the exterior angle.`.trim(),
};
export const INEQUALITY_SKILLS = [EXT_GT, WHOLE_GT, EQ_GT, CONTRA, CONG_AREA, SUB_AREA, REC_EXT];
