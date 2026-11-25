// Authored problems, batch A: problems whose routes hold one rule each, or a short chain of
// realized rules (vertical angles). Each item's node is the authored problem's id, so its
// enumerated routes replace the hand-written ones. Subject content: the learner does not read this.

import type { Item } from "../../engine/types";
import { rng, type XY } from "../kit/geom";
import { hasFact, hasStmt, kindOf, type EState, type FactKind } from "../kit/state";
import { g, givens, jitter, mv, need, polar, step, strict } from "./items-kit";

const made = "The statement that follows has not been made.";
const newStmt = (k: FactKind) => (s: EState) => s.facts.some((f) => kindOf(f) === k && !f.given && f.sound);
const sides = (t: string) => [[t[0], t[1]], [t[1], t[2]], [t[0], t[2]]].map(([a, b]) => ({ kind: "seg" as const, a, b }));

/** Two copies of one triangle, the second turned (and on some seeds mirrored). */
function pair(seed: number) {
  const j = jitter(seed), r = rng(seed * 577 + 3);
  const base = [{ x: j(-10, 15), y: -j(115, 15) }, { x: -j(85, 12), y: 65 }, { x: j(95, 12), y: 65 }];
  const th = seed ? r() * 6.28 : 0.5, flip = seed ? r() < 0.5 : false;
  const place = (p: XY, at: XY, t: number, f: boolean) => { const q = f ? { x: -p.x, y: p.y } : p; return { x: at.x + q.x * Math.cos(t) - q.y * Math.sin(t), y: at.y + q.x * Math.sin(t) + q.y * Math.cos(t) }; };
  return { T: base.map((p) => place(p, { x: 170, y: 240 }, 0, false)), U: base.map((p) => place(p, { x: 450, y: 240 }, th, flip)) };
}
const twoTris = (seed: number, facts: Parameters<typeof givens>[2]) => {
  const { T, U } = pair(seed);
  return givens([..."ABC"].map((id, i) => ({ id, at: T[i] })).concat([..."DEF"].map((id, i) => ({ id, at: U[i] }))), [...sides("ABC"), ...sides("DEF")], facts);
};

export const sasThirdSide: Item<EState> = {
  id: "sas-third-side", node: "sas-third-side", claim: "inf.sas_side", kind: "gate",
  prompt: "Statements about the two triangles are given. State what follows about their third sides, with its reason.",
  palette: ["inf.sas_side"], budget: 1, goalLeaves: 1,
  givens: (seed) => twoTris(seed, [["AB", "DE"], ["AC", "DF"], { kind: "ang_eq", s: ["BAC", "EDF"] }]),
  grade: strict((s) => need(hasFact(s, "BC", "EF"), made)),
  script: [step(mv("infer.sas_side", "f1", "f2", "f3", "BC", "EF"), true, g("Say what the two triangles give.", undefined, "AB = DE, AC = DF and the angles at A and D between them are equal, so the third sides BC and EF are equal."))],
};

export const sasAngle: Item<EState> = {
  id: "sas-angle", node: "sas-angle", claim: "inf.sas_ang", kind: "gate",
  prompt: "Statements about the two triangles are given. State an equality of angles that follows, with its reason.",
  palette: ["inf.sas_ang"], budget: 1, goalLeaves: 1,
  givens: (seed) => twoTris(seed, [["AB", "DE"], ["AC", "DF"], { kind: "ang_eq", s: ["BAC", "EDF"] }]),
  grade: strict((s) => need(hasStmt(s, "ang_eq", ["ABC", "DEF"]) || hasStmt(s, "ang_eq", ["ACB", "DFE"]), made)),
  script: [step(mv("infer.sas_ang", "f1", "f2", "f3", "ABC", "DEF"), true, g("Say what the two triangles give about the angles at B and E.", undefined, "The triangles have two sides and the angle between them equal, so the angles opposite the matching sides AC and DF are equal."))],
};

export const sssAngle: Item<EState> = {
  id: "sss-angle", node: "sss-angle", claim: "inf.sss_ang", kind: "gate",
  prompt: "Statements about the two triangles are given. State an equality of angles that follows, with its reason.",
  palette: ["inf.sss_ang"], budget: 1, goalLeaves: 1,
  givens: (seed) => twoTris(seed, [["AB", "DE"], ["BC", "EF"], ["AC", "DF"]]),
  grade: strict((s) => need(newStmt("ang_eq")(s), made)),
  script: [step(mv("infer.sss_ang", "f1", "f2", "f3", "BAC", "EDF"), true, g("Say what the three pairs of sides give about the angles at A and D.", undefined, "All three sides match, so the angles opposite the matching sides BC and EF are equal."))],
};

/** One triangle with AC drawn longer than AB. */
const oneTri = (seed: number, facts: Parameters<typeof givens>[2]) => {
  const j = jitter(seed), A = { x: j(200, 20), y: j(120, 20) };
  // AC only a little longer than AB (about 12%), so the figure's proportions do not give the answer away
  return givens([{ id: "A", at: A }, { id: "B", at: polar(A, j(240, 8), j(120, 8)) }, { id: "C", at: polar(A, j(270, 8), j(40, 8)) }], sides("ABC"), facts);
};

export const greaterSideGreaterAngle: Item<EState> = {
  id: "greater-side-greater-angle", node: "greater-side-greater-angle", claim: "inf.side_ang_gt", kind: "gate",
  prompt: "In the triangle, one side is given greater than another. State what follows about two of its angles, with its reason.",
  palette: ["inf.side_ang_gt"], budget: 1, goalLeaves: 1,
  givens: (seed) => oneTri(seed, [{ kind: "gt", s: ["AC", "AB"] }]),
  grade: strict((s) => need(hasStmt(s, "agt", ["ABC", "ACB"]), made)),
  script: [step(mv("infer.side_ang_gt", "f1", "ABC", "ACB"), true, g("Compare the angles opposite AC and AB.", undefined, "AC is greater than AB, so the angle opposite AC, at B, is greater than the angle opposite AB, at C."))],
};

export const greaterAngleGreaterSide: Item<EState> = {
  id: "greater-angle-greater-side", node: "greater-angle-greater-side", claim: "inf.ang_side_gt", kind: "gate",
  prompt: "In the triangle, one angle is given greater than another. State what follows about two of its sides, with its reason.",
  palette: ["inf.ang_side_gt"], budget: 1, goalLeaves: 1,
  givens: (seed) => oneTri(seed, [{ kind: "agt", s: ["ABC", "ACB"] }]),
  grade: strict((s) => need(hasStmt(s, "gt", ["AC", "AB"]), made)),
  script: [step(mv("infer.ang_side_gt", "f1", "AC", "AB"), true, g("Compare the sides opposite the angles at B and C.", undefined, "The angle at B is greater than the angle at C, so the side opposite B, AC, is greater than the side opposite C, AB."))],
};

export const verticalAngles: Item<EState> = {
  id: "vertical-angles", node: "vertical-angles", claim: "vertical-angles", kind: "gate",
  prompt: "The straight lines AC and DE cross at B. Show that the angles ABD and CBE are equal.",
  palette: ["inf.straight", "inf.sub_sum", "-op.circle", "-op.join", "-op.extend", "-op.mark"], budget: 3, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), B = { x: j(310, 20), y: j(230, 20) }, a1 = j(195, 10), a2 = j(120, 15);
    return givens([{ id: "A", at: polar(B, 200, a1) }, { id: "B", at: B, on: ["o1", "o2"] }, { id: "C", at: polar(B, 200, a1 + 180) }, { id: "D", at: polar(B, 180, a2) }, { id: "E", at: polar(B, 180, a2 + 180) }],
      [{ kind: "seg", a: "A", b: "C" }, { kind: "seg", a: "D", b: "E" }]);
  },
  grade: strict((s) => need(hasStmt(s, "ang_eq", ["ABD", "CBE"]), "The angles ABD and CBE are not yet shown equal.")),
  script: [
    step(mv("infer.straight", "A", "B", "C", "D", "ABD", "CBD"), true, g("Use the line AC: DB stands on it.", undefined, "The angles ABD and CBD lie on the straight line AC, so together they make two right angles.")),
    step(mv("infer.straight", "D", "B", "E", "C", "CBD", "CBE"), true, g("Use the line DE: CB stands on it.", undefined, "The angles CBD and CBE lie on the straight line DE, so together they make two right angles.")),
    step(mv("infer.sub_sum", "f1", "f2", "ABD", "CBE"), true, g("Take the shared angle from both sums.", undefined, "Both sums are two right angles and both contain CBD, so ABD and CBE are equal.")),
  ],
};

export const AUTHORED_A = [sasThirdSide, sasAngle, sssAngle, greaterSideGreaterAngle, greaterAngleGreaterSide, verticalAngles];
