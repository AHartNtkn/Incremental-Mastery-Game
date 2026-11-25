// Batch 2 of the generated single-step gates: the angle kit. Each item gives exactly the premises
// of one rule and asks what follows (note 15 §7.15 item 10). Subject content: the learner does not read this.

import type { Item } from "../../engine/types";
import { hasStmt, type EState } from "../kit/state";
import { g, givens, jitter, mv, need, polar, step, strict } from "./items-kit";

const made = "The statement that follows has not been made.";

export const straightGate: Item<EState> = {
  id: "straight-gate", node: "gate:inf.straight", claim: "inf.straight", kind: "gate",
  prompt: "BD stands on the straight line AC. State what follows about the angles at B, with its reason.",
  palette: ["inf.straight"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(90, 15), y: j(300, 15) }, C = { x: j(520, 15), y: j(290, 15) }, t = j(0.45, 0.1);
    const B = { x: A.x + t * (C.x - A.x), y: A.y + t * (C.y - A.y) };
    return givens([{ id: "A", at: A }, { id: "B", at: B, on: ["o1"] }, { id: "C", at: C }, { id: "D", at: polar(B, j(170, 20), j(-60, 25)) }],
      [{ kind: "seg", a: "A", b: "C" }, { kind: "seg", a: "B", b: "D" }]);
  },
  grade: strict((s) => need(hasStmt(s, "sum2R", ["ABD", "CBD"]), made)),
  script: [step(mv("infer.straight", "A", "B", "C", "D", "ABD", "CBD"), true, g("Say what the two angles at B make together.", undefined,
    "BD stands on the straight line AC, so the angles on either side of it make two right angles."))],
};

export const subSumGate: Item<EState> = {
  id: "sub-sum-gate", node: "gate:inf.sub_sum", claim: "inf.sub_sum", kind: "gate",
  prompt: "Two statements about the angles at B are given. State what follows from them, with its reason.",
  palette: ["inf.sub_sum"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), B = { x: j(310, 20), y: j(230, 20) }, a1 = j(195, 10), a2 = j(120, 15);
    const A = polar(B, 200, a1), C = polar(B, 200, a1 + 180), D = polar(B, 180, a2), E = polar(B, 180, a2 + 180);
    return givens([{ id: "A", at: A }, { id: "B", at: B, on: ["o1", "o2"] }, { id: "C", at: C }, { id: "D", at: D }, { id: "E", at: E }],
      [{ kind: "seg", a: "A", b: "C" }, { kind: "seg", a: "D", b: "E" }],
      [{ kind: "sum2R", s: ["ABD", "CBD"] }, { kind: "sum2R", s: ["CBD", "CBE"] }]);
  },
  grade: strict((s) => need(hasStmt(s, "ang_eq", ["ABD", "CBE"]), made)),
  script: [step(mv("infer.sub_sum", "f1", "f2", "ABD", "CBE"), true, g("Combine the two sums.", undefined,
    "Both sums are two right angles and both contain the angle CBD, so what is left of each is equal."))],
};

export const sumAngGate: Item<EState> = {
  id: "sum-ang-gate", node: "gate:inf.sum_ang", claim: "inf.sum_ang", kind: "gate",
  prompt: "Three statements about the angles are given. State the sum that follows from them, with its reason.",
  palette: ["inf.sum_ang"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(310, 20), y: j(110, 15) }, B = { x: j(170, 20), y: j(360, 15) }, C = { x: j(470, 20), y: j(350, 15) };
    const d = { x: C.x - B.x, y: C.y - B.y }, L = Math.hypot(d.x, d.y);
    const D = { x: A.x - (200 * d.x) / L, y: A.y - (200 * d.y) / L }, E = { x: A.x + (200 * d.x) / L, y: A.y + (200 * d.y) / L };
    return givens([{ id: "A", at: A, on: ["o4"] }, { id: "B", at: B }, { id: "C", at: C }, { id: "D", at: D }, { id: "E", at: E }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "A", b: "C" }, { kind: "seg", a: "B", b: "C" }, { kind: "seg", a: "D", b: "E" }],
      [{ kind: "sum2R", s: ["BAD", "BAC", "CAE"] }, { kind: "ang_eq", s: ["BAD", "ABC"] }, { kind: "ang_eq", s: ["CAE", "ACB"] }]);
  },
  grade: strict((s) => need(hasStmt(s, "sum2R", ["ABC", "BAC", "ACB"]), made)),
  script: [step(mv("infer.sum_ang", "f2", "f3", "f1", "ABC", "ACB", "BAC"), true, g("Put the equal angles into the sum.", undefined,
    "Angle BAD equals ABC and CAE equals ACB, so replacing them leaves a sum that is still two right angles."))],
};

const corner = (B: { x: number; y: number }, r: number, deg: number) => [polar(B, r, deg), polar(B, r * 0.8, deg + 90)];

export const rightEqGate: Item<EState> = {
  id: "right-eq-gate", node: "gate:inf.right_eq", claim: "inf.right_eq", kind: "gate",
  prompt: "Two statements about the angles are given. State what follows from them, with its reason.",
  palette: ["inf.right_eq"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), B = { x: j(150, 15), y: j(320, 15) }, E = { x: j(430, 15), y: j(300, 15) };
    const [A, C] = corner(B, 120, j(-80, 20)), [D, F] = corner(E, 110, j(-10, 30));
    return givens([{ id: "A", at: A }, { id: "B", at: B }, { id: "C", at: C }, { id: "D", at: D }, { id: "E", at: E }, { id: "F", at: F }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "B", b: "C" }, { kind: "seg", a: "D", b: "E" }, { kind: "seg", a: "E", b: "F" }],
      [{ kind: "right", s: ["ABC"] }, { kind: "right", s: ["DEF"] }]);
  },
  grade: strict((s) => need(hasStmt(s, "ang_eq", ["ABC", "DEF"]), made)),
  script: [step(mv("infer.right_eq", "f1", "f2", "ABC", "DEF"), true, g("Compare the two right angles.", undefined, "All right angles are equal."))],
};

export const equalSuppRightGate: Item<EState> = {
  id: "equal-supp-right-gate", node: "gate:inf.equal_supp_right", claim: "inf.equal_supp_right", kind: "gate",
  prompt: "Two statements about the angles at B are given. State what follows about one of the angles, with its reason.",
  palette: ["inf.equal_supp_right"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(90, 15), y: j(320, 10) }, C = { x: j(520, 15), y: j(320, 10) }, t = j(0.5, 0.1);
    const B = { x: A.x + t * (C.x - A.x), y: A.y + t * (C.y - A.y) }, n = Math.atan2(C.y - A.y, C.x - A.x) * 180 / Math.PI - 90;
    return givens([{ id: "A", at: A }, { id: "B", at: B, on: ["o1"] }, { id: "C", at: C }, { id: "D", at: polar(B, j(180, 20), n) }],
      [{ kind: "seg", a: "A", b: "C" }, { kind: "seg", a: "B", b: "D" }],
      [{ kind: "ang_eq", s: ["ABD", "CBD"] }, { kind: "sum2R", s: ["ABD", "CBD"] }]);
  },
  grade: strict((s) => need(hasStmt(s, "right", ["ABD"]) || hasStmt(s, "right", ["CBD"]), made)),
  script: [step(mv("infer.equal_supp_right", "f1", "f2", "ABD"), true, g("Say what kind of angle ABD is.", undefined,
    "The two angles at B are equal and together make two right angles, so each is one right angle."))],
};

/** The pick of equals-from-equal-sums on the menu where it is posed (vertical angles): the straight-line
 *  card has bindings too, and it cannot give the equality asked for. */
export const chooseSubSumGate: Item<EState> = {
  ...subSumGate,
  id: "choose-sub-sum-gate", node: "gate:choose[inf.sub_sum]", claim: "choose[inf.sub_sum|inf.right_eq,inf.straight,inf.sub_sum]",
  // Two right angles elsewhere in the figure give the right-angle card a binding that also concludes an
  // equality of angles, so the pick cannot be made on the kind of statement alone (review of authored batch A).
  // The menu is larger than the caller's; a pick certified on it certifies the smaller one.
  givens: (seed) => {
    const s0 = subSumGate.givens(seed), j = jitter(seed + 101);
    const P = { x: j(90, 10), y: j(420, 10) }, Q = { x: j(520, 10), y: j(410, 10) };
    const [P1, P2] = corner(P, 60, j(-90, 20)), [Q1, Q2] = corner(Q, 55, j(-100, 20));
    const extra = givens([{ id: "P", at: P }, { id: "Q", at: P1 }, { id: "R", at: P2 }, { id: "S", at: Q }, { id: "T", at: Q1 }, { id: "U", at: Q2 }],
      [{ kind: "seg", a: "P", b: "Q" }, { kind: "seg", a: "P", b: "R" }, { kind: "seg", a: "S", b: "T" }, { kind: "seg", a: "S", b: "U" }],
      [{ kind: "right", s: ["QPR"] }, { kind: "right", s: ["TSU"] }]);
    const n = s0.objs.length, m = s0.facts.length;
    const objs = extra.objs.map((o) => ({ ...o, id: `o${Number(o.id.slice(1)) + n}` }));
    const pts = extra.pts.map((p) => ({ ...p, on: p.on.map((x) => `o${Number(x.slice(1)) + n}`) }));
    const facts = extra.facts.map((f) => ({ ...f, id: `f${Number(f.id.slice(1)) + m}` }));
    return { ...s0, pts: [...s0.pts, ...pts], objs: [...s0.objs, ...objs], facts: [...s0.facts, ...facts], nObj: n + objs.length, nFact: m + facts.length };
  },
  prompt: "Two statements about the angles at B are given. Show that the angles ABD and CBE are equal, with its reason.",
  goalNamed: "a choice gate: the goal is known and the question is which rule gives it (note 15 §7.15 item 5)",
  // base moves masked: with constructions the straight-line card's bindings grow without bound
  palette: ["inf.right_eq", "inf.straight", "inf.sub_sum", "-op.circle", "-op.join", "-op.extend", "-op.mark"],
  script: [step(mv("infer.sub_sum", "f1", "f2", "ABD", "CBE"), true, g("Pick the rule that gives the equality.", undefined,
    "The two sums share CBD, so taking it away leaves ABD equal to CBE. A straight line gives a sum, not an equality."))],
};

/** The pick of the equal-supplements card on the menu where it is posed (the isosceles median): the
 *  straight-line card has bindings too, and gives a sum, not the right angle asked for. */
export const chooseEqualSuppRightGate: Item<EState> = {
  ...equalSuppRightGate,
  id: "choose-equal-supp-right-gate", node: "gate:choose[inf.equal_supp_right]", claim: "choose[inf.equal_supp_right|inf.equal_supp_right,inf.straight]",
  prompt: "Two statements about the angles at B are given. Show that the angle ABD is a right angle, with its reason.",
  goalNamed: "a choice gate: the goal is known and the question is which rule gives it (note 15 §7.15 item 5)",
  palette: ["inf.equal_supp_right", "inf.straight", "-op.circle", "-op.join", "-op.extend", "-op.mark"],
  // a second segment BE below the line, so the straight-line card has a sound use that is still not the goal
  givens: (seed) => {
    const s0 = equalSuppRightGate.givens(seed), A = s0.pts.find((p) => p.id === "A")!, B = s0.pts.find((p) => p.id === "B")!, C = s0.pts.find((p) => p.id === "C")!;
    const n = (Math.atan2(C.y - A.y, C.x - A.x) * 180) / Math.PI + 90 + jitter(seed + 7)(35, 10), E = polar(B, 150, n), id = `o${s0.objs.length + 1}`;
    return { ...s0, pts: [...s0.pts.map((p) => (p.id === "B" ? { ...p, on: [...p.on, id] } : p)), { id: "E", x: E.x, y: E.y, on: [id] }], objs: [...s0.objs, { id, kind: "seg" as const, a: "B", b: "E" }], nObj: s0.objs.length + 1 };
  },
  grade: strict((s) => need(hasStmt(s, "right", ["ABD"]), "ABD is not yet shown to be a right angle.")),
  script: [step(mv("infer.equal_supp_right", "f1", "f2", "ABD"), true, g("Pick the rule that gives a right angle.", undefined,
    "The two angles at B are equal and together make two right angles, so each is right. A straight line gives only the sum."))],
};

export const ANGLE_GATES = [straightGate, subSumGate, sumAngGate, rightEqGate, equalSuppRightGate, chooseSubSumGate, chooseEqualSuppRightGate];
