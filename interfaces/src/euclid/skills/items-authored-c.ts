// Authored problems, batch C: riders that chain realized rules (a congruence test with what it
// needs and what follows from it). Sides shared by two triangles are given as "common".
// Subject content: the learner does not read this.

import type { Item } from "../../engine/types";
import type { XY } from "../kit/geom";
import { hasStmt, type EState } from "../kit/state";
import { g, givens, jitter, mv, need, polar, step, strict } from "./items-kit";

const NOMASK = ["-op.circle", "-op.join", "-op.extend", "-op.mark"];
const lerp = (a: XY, b: XY, t: number): XY => ({ x: a.x + t * (b.x - a.x), y: a.y + t * (b.y - a.y) });
const segs = (...xs: string[]) => xs.map((x) => ({ kind: "seg" as const, a: x[0], b: x[1] }));

export const perpBisectorEquidistant: Item<EState> = {
  id: "perp-bisector-equidistant", node: "perp-bisector-equidistant", claim: "perp-bisector-equidistant", kind: "gate",
  prompt: "M is the midpoint of AB, and MP is at right angles to AB. Q on MP has QA = QB. Show that PA = PB.",
  // Q gives a second pair of equal sides, so the SAS data must be found among bindings (review of batch C)
  // one congruence card: no other card on the shelf concludes a side here (ASA has no binding), so no
  // pick is graded and the other tests would be cards that do not precede this problem
  palette: ["inf.right_eq", "inf.sas_side", ...NOMASK], budget: 2, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(110, 15), y: j(340, 15) }, B = { x: j(510, 15), y: j(330, 15) }, M = lerp(A, B, 0.5);
    const n = (Math.atan2(B.y - A.y, B.x - A.x) * 180) / Math.PI - 90;
    const h = j(220, 30);
    return givens([{ id: "A", at: A }, { id: "B", at: B }, { id: "M", at: M, on: ["o1"] }, { id: "P", at: polar(M, h, n) }, { id: "Q", at: polar(M, h * j(0.45, 0.1), n), on: ["o2"] }],
      segs("AB", "MP", "AP", "BP", "AQ", "BQ"),
      [["AM", "BM"], { kind: "right", s: ["AMP"] }, { kind: "right", s: ["BMP"] }, { kind: "seg_eq", s: ["MP", "MP"], common: true }, ["AQ", "BQ"]]);
  },
  grade: strict((s) => need(hasStmt(s, "seg_eq", ["AP", "BP"]), "PA = PB has not been shown.")),
  script: [
    step(mv("infer.right_eq", "f2", "f3", "AMP", "BMP"), true, g("The two angles at M are both right: say what that gives.", undefined, "All right angles are equal.")),
    step(mv("infer.sas_side", "f1", "f4", "f6", "AP", "BP"), true, g("Compare the triangles AMP and BMP.", undefined, "AM = BM, MP is common, and the angles at M between them are equal, so the third sides PA and PB are equal.")),
  ],
};

export const isoscelesMedianPerpendicular: Item<EState> = {
  id: "isosceles-median-perpendicular", node: "isosceles-median-perpendicular", claim: "isosceles-median-perpendicular", kind: "gate",
  prompt: "In triangle ABC, AB = AC, and D is the midpoint of BC. Show that AD is at right angles to BC.",
  // one congruence card: with only side marks no other test has a binding, so no choice is posed here
  palette: ["inf.straight", "inf.equal_supp_right", "inf.sss_ang", ...NOMASK], budget: 3, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), D = { x: j(310, 15), y: j(350, 10) }, h = j(250, 30), w = j(150, 25), t = j(0, 0.15);
    const B = { x: D.x - w * Math.cos(t), y: D.y - w * Math.sin(t) }, C = { x: D.x + w * Math.cos(t), y: D.y + w * Math.sin(t) };
    return givens([{ id: "A", at: { x: D.x + h * Math.sin(t), y: D.y - h * Math.cos(t) } }, { id: "B", at: B }, { id: "C", at: C }, { id: "D", at: D, on: ["o2"] }],
      segs("AB", "BC", "AC", "AD"),
      [["AB", "AC"], ["BD", "CD"], { kind: "seg_eq", s: ["AD", "AD"], common: true }]);
  },
  grade: strict((s) => need(hasStmt(s, "right", ["ADB"]) || hasStmt(s, "right", ["ADC"]), "AD is not yet shown at right angles to BC.")),
  script: [
    step(mv("infer.sss_ang", "f1", "f2", "f3", "ADB", "ADC"), true, g("Compare the triangles ABD and ACD.", undefined, "All three sides match (AD is common), so the angles at D, opposite AB and AC, are equal.")),
    step(mv("infer.straight", "B", "D", "C", "A", "ADB", "ADC"), true, g("The two angles at D stand on the line BC.", undefined, "Angles on a straight line make two right angles.")),
    step(mv("infer.equal_supp_right", "f4", "f5", "ADB"), true, g("Equal, and together two right angles: say what each is.", undefined, "Each is a right angle.")),
  ],
};

export const parallelogramOppositeSides: Item<EState> = {
  id: "parallelogram-opposite-sides", node: "parallelogram-opposite-sides", claim: "parallelogram-opposite-sides", kind: "gate",
  prompt: "In ABCD, AB is parallel to DC and AD is parallel to BC, and the diagonal AC is drawn. Show that AB = DC.",
  // one congruence card: the other tests never have a binding in this figure
  palette: ["inf.par_alt", "inf.asa_side", ...NOMASK], budget: 3, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(120, 15), y: j(320, 15) }, B = { x: j(400, 20), y: j(320, 15) }, k = { x: j(110, 25), y: -j(190, 20) };
    return givens([{ id: "A", at: A }, { id: "B", at: B }, { id: "C", at: { x: B.x + k.x, y: B.y + k.y } }, { id: "D", at: { x: A.x + k.x, y: A.y + k.y } }],
      segs("AB", "BC", "CD", "AD", "AC"),
      [{ kind: "par", s: ["AB", "CD"] }, { kind: "par", s: ["AD", "BC"] }, { kind: "seg_eq", s: ["AC", "AC"], common: true }]);
  },
  grade: strict((s) => need(hasStmt(s, "seg_eq", ["AB", "CD"]), "AB = DC has not been shown.")),
  script: [
    step(mv("infer.par_alt", "f1", "A", "C", "ACD", "BAC"), true, g("AC falls on the parallels AB and DC.", undefined, "The alternate angles BAC and ACD are equal.")),
    step(mv("infer.par_alt", "f2", "A", "C", "ACB", "CAD"), true, g("AC also falls on the parallels AD and BC.", undefined, "The alternate angles DAC and ACB are equal.")),
    step(mv("infer.asa_side", "f4", "f5", "f3", "AB", "CD"), true, g("Compare the triangles ABC and CDA.", undefined, "Two angles and the side AC between them are equal, so the sides opposite matching angles, AB and CD, are equal.")),
  ],
};

export const AUTHORED_C = [perpBisectorEquidistant, isoscelesMedianPerpendicular, parallelogramOppositeSides];
