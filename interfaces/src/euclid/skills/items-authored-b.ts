// Authored problems, batch B: recognition and choice. A rule is applied in a figure where its premises
// must be found among foils (the commit grades the registry recognition, note 15 §7.15 item 10), and the
// congruence tests are picked from one shelf of four cards (choose-*-test, note 15 §7.15 items 5 and 13).
// Subject content: the learner does not read this.

import type { Item, ScriptStep } from "../../engine/types";
import { rng, type XY } from "../kit/geom";
import { ang, hasStmt, seg, stmtForm, type EState, type FactKind } from "../kit/state";
import { figure, FOILS, type Pattern } from "./items-triangles";
import { g, givens, jitter, mv, need, step, strict } from "./items-kit";

/** The congruence shelf, the same on every problem that uses a congruence test (one union menu). */
export const CONG_SHELF = ["inf.asa_side", "inf.sas_ang", "inf.sas_side", "inf.sss_ang"];
const lerp = (a: XY, b: XY, t: number): XY => ({ x: a.x + t * (b.x - a.x), y: a.y + t * (b.y - a.y) });
const NOMASK = ["-op.circle", "-op.join", "-op.extend", "-op.mark"];
const factId = (s: EState, kind: FactKind, parts: string[]) => s.facts.find((f) => (f.kind ?? "seg_eq") === kind && stmtForm(kind, f.s) === stmtForm(kind, parts))!.id;

type Goal = { kind: FactKind; parts: string[]; rule: string; premises: string[]; text: string };
/** The congruence fact asked for on the pair at index k (in matched order T, U), with its rule and premises. */
function congGoal(s: EState, pattern: Pattern, T: string, U: string, side = false): Goal {
  const A = (i: number, j: number, k: number) => [ang(T[i], T[j], T[k]), ang(U[i], U[j], U[k])];
  const S = (i: number, j: number) => [seg(T[i], T[j]), seg(U[i], U[j])];
  if ((pattern === "sas" || pattern === "sas2") && side) {
    const parts = S(1, 2);
    return { kind: "seg_eq", parts, rule: "infer.sas_side", premises: [factId(s, "seg_eq", S(0, 1)), factId(s, "seg_eq", S(0, 2)), factId(s, "ang_eq", A(1, 0, 2))], text: `${parts[0]} = ${parts[1]}` };
  }
  if (pattern === "sas" || pattern === "sas2") {
    const parts = A(0, 1, 2);
    return { kind: "ang_eq", parts, rule: "infer.sas_ang", premises: [factId(s, "seg_eq", S(0, 1)), factId(s, "seg_eq", S(0, 2)), factId(s, "ang_eq", A(1, 0, 2))], text: `∠${parts[0]} = ∠${parts[1]}` };
  }
  if (pattern === "sss") {
    const parts = A(1, 0, 2);
    return { kind: "ang_eq", parts, rule: "infer.sss_ang", premises: [factId(s, "seg_eq", S(0, 1)), factId(s, "seg_eq", S(1, 2)), factId(s, "seg_eq", S(0, 2))], text: `∠${parts[0]} = ∠${parts[1]}` };
  }
  // asa: angles at 0 and 1, the side 01 between them; the remaining side 02
  const parts = S(0, 2);
  return { kind: "seg_eq", parts, rule: "infer.asa_side", premises: [factId(s, "ang_eq", A(1, 0, 2)), factId(s, "ang_eq", A(0, 1, 2)), factId(s, "seg_eq", S(0, 1))], text: `${parts[0]} = ${parts[1]}` };
}

/** A congruence problem: the pair with the right data first in `patterns`; its goal named in the prompt. */
function congItem(o: { id: string; node: string; claim: string; c: "sas" | "sas2" | "sss" | "asa"; side?: boolean; draw: (seed: number) => Pattern[]; why: string; goalNamed?: string }): Item<EState> {
  const fig = (seed: number) => figure(o.draw(seed), seed);
  const at = (seed: number) => {
    const f = fig(seed), k = o.draw(seed).indexOf(o.c), [T, U] = f.matched[k];
    return { s: f.state, goal: congGoal(f.state, o.c, T, U, o.side) };
  };
  const script = (seed: number): ScriptStep[] => {
    const { goal } = at(seed);
    return [step(mv(goal.rule, ...goal.premises, ...[...goal.parts].sort()), true, g(`Show that ${goal.text}.`, undefined, o.why))];
  };
  const prompt = (seed: number) => `Equal marks are listed as statements. Show that ${at(seed).goal.text}, with its reason.`;
  return {
    id: o.id, node: o.node, claim: o.claim, kind: "gate", goalNamed: o.goalNamed,
    prompt: prompt(0), promptFor: prompt,
    palette: [...CONG_SHELF, ...NOMASK], budget: 1, goalLeaves: 1,
    // the goal's letters move with the seed: it is drawn with the figure
    givens: (seed) => { const a = at(seed); return { ...a.s, target: { kind: a.goal.kind, parts: a.goal.parts } }; },
    grade: strict((s) => need(!!s.target && hasStmt(s, s.target.kind, s.target.parts), "The statement asked for has not been shown.")),
    script: script(0), scriptFor: script,
    answersOf: (seed) => { const { goal } = at(seed); return `${goal.rule}:${goal.parts.join("=")}`; },
  };
}

const drawWith = (c: "sas" | "sas2" | "sss" | "asa", foils: Pattern[][]) => (seed: number): Pattern[] => {
  if (seed === 0) return [c, ...foils[0]];
  const r = rng(seed * 61 + c.length * 7), f = foils[Math.floor(r() * foils.length)];
  return [c, ...f];
};

export const sasInClutter = congItem({
  id: "sas-in-clutter", node: "sas-in-clutter", claim: "sas-in-clutter", c: "sas2",
  // two foil pairs: the congruent-drawn one marked short of SAS, and one drawn per seed; the target pair
  // also carries a non-included angle, so its marks must be read, not just its letters
  draw: (seed) => { const F = FOILS.sas; if (seed === 0) return ["sas2", F.always, F.extra[0]]; const r = rng(seed * 37 + 1); return ["sas2", F.always, F.extra[Math.floor(r() * F.extra.length)]]; },
  why: "Of the three pairs, only this one has two sides and the angle between them marked equal; the angles opposite matching sides are then equal.",
});
const CG = "a choice gate: the goal is known and the question is which test gives it (note 15 §7.15 item 5)";
export const chooseSasTest = congItem({
  id: "choose-sas-test", node: "choose-sas-test", claim: `choose[inf.sas_ang|${CONG_SHELF.join(",")}]`, c: "sas2", goalNamed: CG,
  // every card has a binding, and the SSS card (which also concludes angles) a sound one; the target
  // pair carries a non-included angle as well
  draw: drawWith("sas2", [["sss", "aas"], ["sss", "aa_c"]]),
  why: "Two sides and the angle between them are marked equal, so SAS gives the remaining angles.",
});
export const chooseSasSideTest = congItem({
  id: "choose-sas-side-test", node: "choose-sas-side-test", claim: `choose[inf.sas_side|${CONG_SHELF.join(",")}]`, c: "sas", side: true, goalNamed: CG,
  // the ASA card also concludes a side, and the SSS pair is fully marked: neither gives this side.
  // The target pair has no extra non-included angle (as in choose-sas-test): any second angle in a pair
  // with two sides at one vertex makes ASA data that gives the same side, a tie (review of batch C, kept).
  draw: drawWith("sas", [["asa", "sss"], ["asa", "ss_c"]]),
  why: "Two sides and the angle between them are marked equal, so SAS gives the third sides.",
});
export const chooseSssTest = congItem({
  id: "choose-sss-test", node: "choose-sss-test", claim: `choose[inf.sss_ang|${CONG_SHELF.join(",")}]`, c: "sss", goalNamed: CG,
  draw: drawWith("sss", [["sas", "aas"], ["sas", "aa"]]),
  why: "All three sides are marked equal and no angle is, so SSS gives the angles.",
});
export const chooseAsaTest = congItem({
  id: "choose-asa-test", node: "choose-asa-test", claim: `choose[inf.asa_side|${CONG_SHELF.join(",")}]`, c: "asa", goalNamed: CG,
  draw: drawWith("asa", [["sas", "sss"], ["sas", "aa_c"]]),
  why: "Two angles and the side between them are marked equal, so ASA gives the remaining sides.",
});

/** Two parallels crossed by two transversals: GH at E and F, KL at M and N. */
function twoCrossings(seed: number, facts: Parameters<typeof givens>[2]) {
  const j = jitter(seed), A = { x: j(60, 8), y: j(130, 12) }, B = { x: j(580, 8), y: j(130, 12) }, C = { x: j(60, 8), y: j(340, 12) }, D = { x: j(580, 8), y: j(340, 12) };
  const at = (P: typeof A, Q: typeof A, t: number) => lerp(P, Q, t), E = at(A, B, j(0.3, 0.05)), F = at(C, D, j(0.45, 0.05)), M = at(A, B, j(0.72, 0.05)), N = at(C, D, j(0.62, 0.05));
  const out = (P: typeof A, Q: typeof A) => lerp(P, Q, -0.4);
  return givens([{ id: "A", at: A }, { id: "B", at: B }, { id: "C", at: C }, { id: "D", at: D },
    { id: "E", at: E, on: ["o1", "o3"] }, { id: "F", at: F, on: ["o2", "o3"] }, { id: "G", at: out(E, F) }, { id: "H", at: out(F, E) },
    { id: "M", at: M, on: ["o1", "o4"] }, { id: "N", at: N, on: ["o2", "o4"] }, { id: "K", at: out(M, N) }, { id: "L", at: out(N, M) }],
  [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "C", b: "D" }, { kind: "seg", a: "G", b: "H" }, { kind: "seg", a: "K", b: "L" }], facts);
}

export const alternateFromParallel: Item<EState> = {
  id: "alternate-angles-from-parallel", node: "alternate-angles-from-parallel", claim: "alternate-angles-from-parallel", kind: "gate",
  prompt: "AB is parallel to CD. GH crosses them at E and F, and KL at M and N. Show that ∠AEF equals an angle at the other crossing of GH, with its reason.",
  palette: ["inf.par_alt", ...NOMASK], budget: 1, goalLeaves: 1,
  givens: (seed) => twoCrossings(seed, [{ kind: "par", s: ["AB", "CD"] }]),
  grade: strict((s) => need(hasStmt(s, "ang_eq", ["AEF", "DFE"]), "∠AEF = ∠DFE has not been shown.")),
  script: [step(mv("infer.par_alt", "f1", "E", "F", "AEF", "DFE"), true, g("Find the crossings these angles sit at, then use the parallels.", undefined, "AEF and DFE are alternate angles on the transversal GH, between the parallels."))],
};

export const parallelFromAlternate: Item<EState> = {
  id: "parallel-from-alternate", node: "parallel-from-alternate", claim: "parallel-from-alternate", kind: "gate",
  prompt: "GH crosses AB and CD at E and F, and KL crosses them at M and N. Show that AB is parallel to CD, with its reason.",
  palette: ["inf.alt_par", ...NOMASK], budget: 1, goalLeaves: 1,
  // a second equality, of corresponding angles on GH, is a foil: it is not an alternate pair
  givens: (seed) => twoCrossings(seed, [{ kind: "ang_eq", s: ["BEG", "DFE"] }, { kind: "ang_eq", s: ["BMN", "CNM"] }]),
  grade: strict((s) => need(hasStmt(s, "par", ["AB", "CD"]), "AB ∥ CD has not been shown.")),
  script: [step(mv("infer.alt_par", "f2", "M", "N", "AB", "CD"), true, g("Find the crossings of the equal angles, then say what they show.", undefined, "BMN and CNM are alternate on KL, so the lines they lie between are parallel."))],
};

export const exteriorAngleUse: Item<EState> = {
  id: "exterior-angle-use", node: "exterior-angle-use", claim: "exterior-angle-use", kind: "gate",
  prompt: "In triangle ABC the side BC is produced to D, and AB is produced to E. Show that ∠ACD is greater than some angle of the triangle, with its reason.",
  palette: ["inf.ext_gt", ...NOMASK], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(230, 25), y: j(110, 20) }, B = { x: j(110, 15), y: j(350, 15) }, C = { x: j(370, 20), y: j(350, 15) };
    return givens([{ id: "A", at: A, on: ["o1"] }, { id: "B", at: B, on: ["o1"] }, { id: "C", at: C, on: ["o3"] }, { id: "D", at: lerp(B, C, j(1.55, 0.1)) }, { id: "E", at: lerp(A, B, 1.35) }],
      [{ kind: "seg", a: "A", b: "E" }, { kind: "seg", a: "A", b: "C" }, { kind: "seg", a: "B", b: "D" }]);
  },
  grade: strict((s) => need(hasStmt(s, "agt", ["ACD", "ABC"]) || hasStmt(s, "agt", ["ACD", "BAC"]), "∠ACD is not yet shown greater than an angle of the triangle.")),
  script: [step(mv("infer.ext_gt", "A", "B", "C", "D", "ACD", "ABC"), true, g("Find the triangle and the produced side the exterior angle belongs to.", undefined, "ACD is exterior at C, where BC is produced; ABC is inside the triangle at a corner away from C."))],
};

export const AUTHORED_B = [alternateFromParallel, parallelFromAlternate, exteriorAngleUse, sasInClutter, chooseSasTest, chooseSasSideTest, chooseSssTest, chooseAsaTest];
