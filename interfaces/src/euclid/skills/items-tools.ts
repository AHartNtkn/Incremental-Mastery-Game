// Authored problems, batches D and E: constructions that cite proved constructions (compact tools), the
// common-side statement they need, and problems that use those tools. Subject content: the learner does not read this.

import type { Item } from "../../engine/types";
import { angPts, drawnThrough, hasFact, hasStmt, kindOf, pt, seg, type EState } from "../kit/state";
import { g, givens, jitter, mv, need, polar, step, strict } from "./items-kit";

const segs = (...xs: string[]) => xs.map((x) => ({ kind: "seg" as const, a: x[0], b: x[1] }));
/** A point other than the ends on the drawn object o (a cut or mark made on it). */
const pointsOn = (s: EState, o: string, not: string[]) => s.pts.filter((p) => p.on.includes(o) && !not.includes(p.id)).map((p) => p.id);

export const commonGate: Item<EState> = {
  id: "common-gate", node: "gate:inf.common", claim: "inf.common", kind: "gate",
  prompt: "B and C are corners of two drawn triangles that share a side. State the shared side as common to both, with its reason.",
  palette: ["inf.common", "-op.circle", "-op.join", "-op.extend", "-op.mark"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), B = { x: j(140, 15), y: j(370, 15) }, C = { x: j(500, 15), y: j(380, 15) }, t = j(0.55, 0.1);
    return givens([{ id: "A", at: { x: j(300, 30), y: j(110, 15) } }, { id: "B", at: B }, { id: "C", at: C }, { id: "D", at: { x: B.x + t * (C.x - B.x), y: B.y + t * (C.y - B.y) }, on: ["o3"] }],
      segs("AB", "AC", "BC", "AD"));
  },
  grade: strict((s) => need(hasStmt(s, "seg_eq", ["AD", "AD"]), "The side the two triangles share has not been stated.")),
  script: [step(mv("infer.common", "B", "C", "AD", "AD"), true, g("Find the side both triangles have.", undefined, "ABD and ACD both have the side AD, so AD = AD is one pair of equal sides."))],
};

export const cutOffFromGreater: Item<EState> = {
  id: "cut-off-from-greater", node: "cut-off-from-greater", claim: "tool.cut", kind: "gate",
  prompt: "AB is greater than CD. Cut off from AB, at A, a part equal to CD, and show that it is equal.",
  palette: ["tool.copy", "inf.radii", "inf.trans_seg", "-op.join", "-op.extend"], budget: 6, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed);
    return givens([{ id: "A", at: { x: j(250, 15), y: j(220, 15) } }, { id: "B", at: { x: j(590, 15), y: j(330, 15) } }, { id: "C", at: { x: j(90, 15), y: j(410, 10) } }, { id: "D", at: { x: j(250, 15), y: j(430, 10) } }],
      segs("AB", "CD"));
  },
  grade: strict((s) => need(pointsOn(s, "o1", ["A", "B"]).some((x) => hasFact(s, seg("A", x), "CD")), "No part of AB from A is yet shown equal to CD.")),
  script: [
    step(mv("cite.copy", "A", "C", "D", 0), true, g("Put the length CD at A.", "Tap the segment tool, tap A, tap C and D, and choose result 1.")),
    step(mv("infer.copy", "E", "AE", "CD"), true, g("Say what the placed segment equals.", undefined, "The construction proved AE equal to CD.")),
    step(mv("circle", "A", "E"), true, g("Carry the length AE around A, so it can land on AB.", "Drag the compass from A to E.")),
    step(mv("mark", "o1", "o4", 0), true, g("Mark where the circle meets AB.", "Tap where the circle crosses AB.")),
    step(mv("infer.radii", "o4", "E", "F", "AE", "AF"), true, g("Say what the circle gives.", undefined, "Both are radii of the circle about A.")),
    step(mv("infer.trans", "f1", "f2", "AF", "CD"), true, g("Link the part on AB to CD.", undefined, "AF and CD are both equal to AE.")),
  ],
};

/** A sound equality of the two angles a point F makes at A with the arms AB and AC. */
const bisected = (s: EState, A: string, ab: string, ac: string) => s.facts.some((f) => {
  if (!f.sound || kindOf(f) !== "ang_eq") return false;
  const [x, y] = f.s.map(angPts);
  if (x[1] !== A || y[1] !== A) return false;
  const shared = x.filter((p) => p !== A && y.includes(p));
  if (shared.length !== 1) return false;
  const [u, w] = [x.find((p) => p !== A && p !== shared[0])!, y.find((p) => p !== A && p !== shared[0])!];
  const on = (p: string, o: string) => pt(s, p).on.includes(o);
  return (on(u, ab) && on(w, ac)) || (on(u, ac) && on(w, ab));
});

export const bisectAngle: Item<EState> = {
  id: "bisect-angle", node: "bisect-angle", claim: "tool.bisect_angle", kind: "gate",
  prompt: "D is a point on AB. Bisect the angle BAC, and show that the two halves are equal.",
  // one congruence card: only side equalities arise here, so no other test has a binding
  palette: ["tool.cut", "tool.equilateral", "inf.common", "inf.sss_ang", "-op.circle", "-op.extend", "-op.mark"], budget: 8, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(130, 15), y: j(360, 15) }, B = { x: j(540, 15), y: j(330, 15) }, t = j(0.35, 0.05);
    return givens([{ id: "A", at: A }, { id: "B", at: B }, { id: "C", at: { x: j(450, 20), y: j(80, 15) } }, { id: "D", at: { x: A.x + t * (B.x - A.x), y: A.y + t * (B.y - A.y) }, on: ["o1"] }],
      segs("AB", "AC"));
  },
  grade: strict((s) => need(bisected(s, "A", "o1", "o2"), "The angle BAC is not yet shown cut into two equal angles.")),
  script: [
    step(mv("cite.cut", "A", "C", "A", "D", 0), true, g("Cut off from AC a part equal to AD.", "Tap the cut-off tool, tap A and C, then A and D, and choose result 1.")),
    step(mv("infer.cut", "E", "AD", "AE"), true, g("Say what the part cut off equals.", undefined, "The construction proved AE equal to AD.")),
    step(mv("join", "D", "E"), true, g("Join D and E.", "Drag the straightedge from D to E.")),
    step(mv("cite.equilateral", "D", "E", 1), true, g("Build an equilateral triangle on DE, on the side away from A.", "Tap the triangle tool, tap DE, and choose result 2.")),
    step(mv("infer.equilateral", "D", "E", "F", "DF", "EF"), true, g("Say what the triangle gives about its sides at F.")),
    step(mv("join", "A", "F"), true, g("Join A to the new corner F.", "Drag the straightedge from A to F.")),
    step(mv("infer.common", "D", "E", "AF", "AF"), true, g("Find the side the triangles at D and at E share.", undefined, "A shared side is common to both triangles.")),
    step(mv("infer.sss_ang", "f1", "f2", "f3", "DAF", "EAF"), true, g("Compare the triangles ADF and AEF.", undefined, "All three sides match, so the angles at A, opposite DF and EF, are equal.")),
  ],
};

export const bisectSegment: Item<EState> = {
  id: "bisect-segment", node: "bisect-segment", claim: "bisect-segment", kind: "gate",
  prompt: "Bisect the segment AB, and show that the two parts are equal.",
  palette: ["tool.equilateral", "tool.bisect_angle", "inf.common", "inf.sas_side", "-op.circle", "-op.join", "-op.extend", "-op.mark"], budget: 6, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed);
    return givens([{ id: "A", at: { x: j(150, 15), y: j(380, 15) } }, { id: "B", at: { x: j(490, 15), y: j(370, 15) } }], segs("AB"));
  },
  grade: strict((s) => need(pointsOn(s, "o1", ["A", "B"]).some((x) => hasFact(s, seg("A", x), seg("B", x))), "AB is not yet shown cut into two equal parts.")),
  script: [
    step(mv("cite.equilateral", "A", "B", 0), true, g("Build an equilateral triangle on AB.", "Tap the triangle tool, tap AB, and choose result 1.")),
    step(mv("infer.equilateral", "A", "B", "C", "AC", "BC"), true, g("Say what the triangle gives about its sides at C.")),
    step(mv("cite.bisect_angle", "A", "C", "B", 0), true, g("Bisect the angle at the new corner C; the bisector meets AB.", "Tap the bisector tool, then tap A, C and B.")),
    step(mv("infer.bisect_angle", "D", "ACD", "BCD"), true, g("Say what the bisector gives.", undefined, "The two halves of the angle ACB are equal.")),
    step(mv("infer.common", "A", "B", "CD", "CD"), true, g("Find the side the triangles at A and at B share.", undefined, "A shared side is common to both triangles.")),
    step(mv("infer.sas_side", "f1", "f3", "f2", "AD", "BD"), true, g("Compare the triangles ACD and BCD.", undefined, "AC = BC, CD is common, and the angles at C between them are equal, so the third sides AD and BD are equal.")),
  ],
};

/** A sound parallel between a line through the point and the given line (or a part of it). */
const parallelThrough = (s: EState, A: string, line: string) => s.facts.some((f) =>
  f.sound && kindOf(f) === "par" && f.s.some((x) => x.includes(A)) && f.s.some((x) => [...x].every((p) => pt(s, p).on.includes(line))));

export const parallelThroughPoint: Item<EState> = {
  id: "parallel-through-point", node: "parallel-through-point", claim: "tool.parallel", kind: "gate",
  prompt: "D is a point on BC. Through A, draw a straight line parallel to BC, and show that it is parallel.",
  palette: ["tool.copy_angle", "inf.alt_par", "-op.circle", "-op.extend", "-op.mark"], budget: 4, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), B = { x: j(110, 15), y: j(360, 15) }, C = { x: j(530, 15), y: j(350, 15) }, t = j(0.45, 0.08);
    return givens([{ id: "A", at: { x: j(360, 20), y: j(160, 15) } }, { id: "B", at: B }, { id: "C", at: C }, { id: "D", at: { x: B.x + t * (C.x - B.x), y: B.y + t * (C.y - B.y) }, on: ["o1"] }],
      segs("BC"));
  },
  grade: strict((s) => need(parallelThrough(s, "A", "o1"), "No line through A is yet shown parallel to BC.")),
  script: [
    step(mv("join", "A", "D"), true, g("Join A to D, so a line falls on BC.", "Drag the straightedge from A to D.")),
    step(mv("cite.copy_angle", "A", "D", "A", "D", "C", 1), true, g("At A, on the other side of AD from C, make an angle equal to ADC.", "Tap the angle tool, tap A and D, tap A, D and C, and choose result 2.")),
    step(mv("infer.copy_angle", "E", "ADC", "DAE"), true, g("Say what the copied angle equals.", undefined, "The construction proved the angle DAE equal to ADC.")),
    step(mv("infer.alt_par", "f1", "A", "D", "AE", "BC"), true, g("The angles at A and D are alternate on AD.", undefined, "Equal alternate angles make AE parallel to BC.")),
  ],
};

export const AUTHORED_D = [commonGate, cutOffFromGreater, bisectAngle, bisectSegment, parallelThroughPoint];

/** A sound equality of the given angle with an angle at A one of whose arms runs along AB. */
const copiedAt = (s: EState, A: string, line: string, given: string) => s.facts.some((f) =>
  f.sound && kindOf(f) === "ang_eq" && f.s.includes(given) && f.s.some((x) => { const [a, v, b] = angPts(x); return v === A && [a, b].some((p) => pt(s, p).on.includes(line)) && [a, b].every((p) => drawnThrough(s, A, p)); }));

export const copyAngle: Item<EState> = {
  id: "copy-angle", node: "copy-angle", claim: "tool.copy_angle", kind: "gate",
  prompt: "At A, on the line AB, make an angle equal to the angle DCE, and show that it is equal.",
  // the triangle DCE is rebuilt at A from its three sides: cut, two placed lengths, two circles
  palette: ["tool.cut", "tool.copy", "inf.radii", "inf.trans_seg", "inf.sss_ang", "-op.extend"], budget: 16,
  // two leaves: the equality, and the drawn arm AI that the grade asks for (no statement rests on it)
  goalLeaves: 2,
  givens: (seed) => {
    const j = jitter(seed), C = { x: j(100, 10), y: j(390, 10) };
    return givens([{ id: "A", at: { x: j(290, 15), y: j(330, 10) } }, { id: "B", at: { x: j(600, 10), y: j(345, 10) } }, { id: "C", at: C },
      { id: "D", at: polar(C, j(135, 10), j(-12, 5)) }, { id: "E", at: polar(C, j(115, 10), j(-62, 6)) }],
      segs("AB", "CD", "CE", "DE"));
  },
  grade: strict((s) => need(copiedAt(s, "A", "o1", "DCE"), "No drawn angle at A on AB is yet shown equal to the angle DCE.")),
  script: [
    step(mv("cite.cut", "A", "B", "C", "D", 0), true, g("Cut off from AB, at A, a part equal to CD.", "Tap the cut-off tool, tap A and B, then C and D, and choose result 1.")),
    step(mv("infer.cut", "F", "AF", "CD"), true, g("Say what the part cut off equals.", undefined, "The construction proved it equal to CD.")),
    step(mv("cite.copy", "A", "C", "E", 0), true, g("Put the length CE at A.", "Tap the segment tool, tap A, then C and E, and choose result 1.")),
    step(mv("infer.copy", "G", "AG", "CE"), true, g("Say what the placed segment equals.", undefined, "The construction proved it equal to CE.")),
    step(mv("cite.copy", "F", "D", "E", 0), true, g("Put the length DE at F.", "Tap the segment tool, tap F, then D and E, and choose result 1.")),
    step(mv("infer.copy", "H", "DE", "FH"), true, g("Say what the placed segment equals.", undefined, "The construction proved it equal to DE.")),
    step(mv("circle", "A", "G"), true, g("Carry the length AG around A.", "Drag the compass from A to G.")),
    step(mv("circle", "F", "H"), true, g("Carry the length FH around F.", "Drag the compass from F to H.")),
    step(mv("mark", "o7", "o8", 0), true, g("Mark where the two circles cross, above AB.", "Tap the crossing.")),
    step(mv("infer.radii", "o7", "G", "I", "AG", "AI"), true, g("Say what the circle about A gives.", undefined, "Radii of one circle are equal.")),
    step(mv("infer.radii", "o8", "H", "I", "FH", "FI"), true, g("Say what the circle about F gives.", undefined, "Radii of one circle are equal.")),
    step(mv("infer.trans", "f2", "f4", "AI", "CE"), true, g("Link AI to CE.", undefined, "Both equal AG.")),
    step(mv("infer.trans", "f3", "f5", "DE", "FI"), true, g("Link FI to DE.", undefined, "Both equal FH.")),
    step(mv("join", "A", "I"), true, g("Draw the angle's second arm.", "Drag the straightedge from A to I.")),
    step(mv("infer.sss_ang", "f1", "f6", "f7", "DCE", "FAI"), true, g("Compare the triangles AFI and CDE.", undefined, "All three sides match, so the angles at A and at C, opposite FI and DE, are equal.")),
  ],
};

export const triangleAngleSum: Item<EState> = {
  id: "triangle-angle-sum", node: "triangle-angle-sum", claim: "triangle-angle-sum", kind: "gate",
  prompt: "Show that the three angles of the triangle ABC together make two right angles.",
  palette: ["tool.parallel", "inf.par_alt", "inf.straight", "inf.sum_ang", "-op.circle", "-op.join", "-op.extend", "-op.mark"], budget: 6, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed);
    return givens([{ id: "A", at: { x: j(300, 20), y: j(150, 15) } }, { id: "B", at: { x: j(130, 15), y: j(390, 10) } }, { id: "C", at: { x: j(520, 15), y: j(380, 10) } }],
      segs("AB", "AC", "BC"));
  },
  grade: strict((s) => need(hasStmt(s, "sum2R", ["ABC", "ACB", "BAC"]), "The three angles of ABC are not yet shown to make two right angles.")),
  script: [
    step(mv("cite.parallel", "A", "B", "C", 0), true, g("Draw through A a line parallel to BC.", "Tap the parallel tool, tap A, then B and C.")),
    step(mv("infer.parallel", "D", "BC", "DE"), true, g("Say what the drawn line is parallel to.", undefined, "The construction proved it parallel to BC.")),
    step(mv("infer.par_alt", "f1", "A", "B", "ABC", "BAD"), true, g("AB falls on the two parallels.", undefined, "Alternate angles on AB are equal.")),
    step(mv("infer.par_alt", "f1", "A", "C", "ACB", "CAE"), true, g("AC falls on them too.", undefined, "Alternate angles on AC are equal.")),
    step(mv("infer.straight3", "D", "A", "E", "B", "C", "BAC", "BAD", "CAE"), true, g("The angles at A stand on the straight line DE.", "Tap the card 'three angles on a straight line', tap D, A and E, then B and C, then name the three angles at A.", "The three angles at A on one side of a straight line make two right angles.")),
    step(mv("infer.sum_ang", "f2", "f3", "f4", "ABC", "ACB", "BAC"), true, g("Put the triangle's angles into that sum.", undefined, "Each outer angle at A equals an angle of the triangle, so the triangle's three angles make two right angles.")),
  ],
};
// copy-angle is not in the bank yet: its 16-move witness has more than 5000 orders, past what the
// partial certificate replays. It waits for the trace conversion (note 15 §7.16), with the copy gate.
export const AUTHORED_E = [triangleAngleSum];
void copyAngle;
