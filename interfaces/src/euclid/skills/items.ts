// Gate items of the first slice, with their annotated solution scripts.
// Subject content: the learner does not read this (decision 2026-11-25).

import { AUTHORED_A } from "./items-authored-a";
import { AUTHORED_B } from "./items-authored-b";
import { AUTHORED_D, AUTHORED_E } from "./items-tools";
import { AUTHORED_C } from "./items-authored-c";
import type { Item, Verdict } from "../../engine/types";
import { g, givens, jitter, mv, need, polar, relabeled, step, strict } from "./items-kit";
import { SEGMENT_GATES } from "./items-segments";
import { ANGLE_GATES } from "./items-angles";
import { PARALLEL_GATES } from "./items-parallels";
import { TRIANGLE_GATES } from "./items-triangles";
import { INEQUALITY_GATES } from "./items-inequalities";
import { hasFact, seg, type EState } from "../kit/state";

// Caps (one rule, review P3): the cap is the shortest route's length. Undo is free, so the cap
// counts only the kept work, and a wrong statement fails the attempt anyway.

export const radiiGate: Item<EState> = {
  id: "radii-gate", node: "gate:inf.radii", claim: "inf.radii", kind: "gate",
  // The statement to make is not named (review P2): the player has to know what follows.
  prompt: "The circle has centre A and passes through B; E is marked on it. State what follows, with its reason.",
  palette: ["inf.radii"], budget: 1, goalLeaves: 1,
  // Exactly its premises, no foils: locating premises among foils is a recognition unit of its own
  // (note 15 §7.15 item 10). Wrong options remain in the binding and the conclusion.
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(300, 30), y: j(230, 20) }, r = j(120, 15);
    return givens([{ id: "A", at: A }, { id: "B", at: polar(A, r, j(10, 15)) }, { id: "E", at: polar(A, r, j(130, 25)), on: ["o1"] }],
      [{ kind: "circle", a: "A", b: "B" }]);
  },
  grade: strict((s) => need(hasFact(s, "AB", "AE"), "The statement that follows has not been made.")),
  script: [step(mv("infer.radii", "o1", "B", "E", "AB", "AE"), true, g("Find two segments this figure makes equal.", undefined,
    "A and B, and A and E, are centre and circle: every point marked on the circle is as far from the centre as B is."))],
};

export const transGate: Item<EState> = {
  id: "trans-gate", node: "gate:inf.trans_seg", claim: "inf.trans_seg", kind: "gate",
  prompt: "Two statements are given. State what follows from them, with its reason.",
  palette: ["inf.trans_seg"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), P = (x: number, y: number) => ({ x: j(x, 15), y: j(y, 15) });
    return givens(
      [{ id: "A", at: P(90, 110) }, { id: "B", at: P(250, 90) }, { id: "C", at: P(330, 230) }, { id: "D", at: P(490, 210) },
       { id: "E", at: P(110, 340) }, { id: "F", at: P(270, 370) }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "C", b: "D" }, { kind: "seg", a: "E", b: "F" }],
      [["AB", "CD"], ["EF", "CD"]],
    );
  },
  grade: strict((s) => need(hasFact(s, "AB", "EF"), "The statement that follows has not been made.")),
  script: [step(mv("infer.trans", "f1", "f2", "AB", "EF"), true, g("Combine the two statements.", undefined,
    "Both segments are equal to the same segment, CD, so they are equal to each other."))],
};

const equilateralDone = (s: EState, a: string, b: string): Verdict => {
  for (const r of s.pts) {
    if (r.id === a || r.id === b) continue;
    const drawn = (p: string) => s.objs.some((o) => o.kind === "seg" && seg(o.a, o.b) === seg(p, r.id));
    if (drawn(a) && drawn(b) && hasFact(s, seg(a, b), seg(a, r.id)) && hasFact(s, seg(a, b), seg(b, r.id)) && hasFact(s, seg(a, r.id), seg(b, r.id)))
      return { ok: true };
  }
  return { ok: false, error: `No triangle on ${a}${b} is drawn with all three sides shown equal.` };
};

export const equilateralGate: Item<EState> = {
  id: "equilateral-gate", node: "equilateral-on-segment", claim: "tool.equilateral", kind: "gate",
  prompt: "Construct an equilateral triangle on AB, and show its three sides are equal.",
  palette: ["inf.radii", "inf.trans_seg"], budget: 8, goalLeaves: 5,
  givens: (seed) => {
    const j = jitter(seed);
    return givens([{ id: "A", at: { x: j(250, 40), y: j(260, 30) } }, { id: "B", at: { x: j(390, 40), y: j(255, 30) } }], [{ kind: "seg", a: "A", b: "B" }]);
  },
  grade: strict((s) => equilateralDone(s, "A", "B")),
  script: [
    step(mv("circle", "A", "B"), true, g("The third corner must be as far from A as B is. Show every place that could be.", "Drag the compass from A to B.",
      "Every point of this circle is at distance AB from A.")),
    step(mv("circle", "B", "A"), true, g("It must also be as far from B as A is. Show every place that could be.", "Drag the compass from B to A.",
      "Every point of this circle is at distance AB from B.")),
    step(mv("mark", "o2", "o3", 0), true, g("Mark a point that satisfies both.", "Tap the upper crossing of the two circles.",
      "A crossing lies on both circles, so it is at distance AB from A and from B.")),
    step(mv("join", "A", "C"), true, g("Draw the triangle's sides from the new corner.", "Drag the straightedge from A to C.")),
    step(mv("join", "B", "C"), true, g("Draw the last side.", "Drag the straightedge from B to C.")),
    step(mv("infer.radii", "o2", "B", "C", "AB", "AC"), true, g("Show AC = AB.")),
    step(mv("infer.radii", "o3", "A", "C", "AB", "BC"), true, g("Show BC = AB.")),
    step(mv("infer.trans", "f1", "f2", "AC", "BC"), true, g("Show AC = BC.")),
  ],
};

export const copySegmentGate: Item<EState> = {
  id: "copy-segment-gate", node: "copy-segment-to-point", claim: "tool.copy", kind: "gate",
  prompt: "Place at A a segment equal to BC, and show it is equal.",
  palette: ["inf.radii", "inf.trans_seg", "inf.sub_seg", "tool.equilateral"], budget: 13, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed);
    return givens([{ id: "A", at: { x: j(250, 25), y: j(300, 25) } }, { id: "B", at: { x: j(330, 20), y: j(250, 20) } }, { id: "C", at: { x: j(420, 25), y: j(310, 25) } }],
      [{ kind: "seg", a: "B", b: "C" }]);
  },
  grade: strict((s) => need(s.pts.some((L) => L.id !== "A" && hasFact(s, seg("A", L.id), "BC")), "No segment at A is yet shown equal to BC.")),
  script: [
    step(mv("join", "A", "B"), true, g("Connect A to the segment, so a length can travel from B to A.", "Drag the straightedge from A to B.")),
    step(mv("cite.equilateral", "A", "B", 0), true, g("Build an equilateral triangle on AB.")),
    step(mv("infer.equilateral", "A", "B", "D", "AD", "BD"), true, g("Say what the triangle gives you: DA = DB.")),
    step(mv("extend", "D", "A"), true, g("Give the length room to land beyond A.", "Drag A outward along DA.")),
    step(mv("extend", "D", "B"), true, g("And beyond B.", "Drag B outward along DB.")),
    step(mv("circle", "B", "C"), true, g("Carry the length BC around B.", "Drag the compass from B to C.", "Every point of this circle is at distance BC from B.")),
    step(mv("mark", "o6", "o7", 0), true, g("Mark where that length lands on the line beyond B.", "Tap where the circle meets DB extended.")),
    step(mv("circle", "D", "E"), true, g("Carry the whole length DE around D.", "Drag the compass from D to E.", "Every point of this circle is at distance DE from D.")),
    step(mv("mark", "o5", "o8", 0), true, g("Mark where it lands on the line beyond A.", "Tap where the circle meets DA extended.")),
    step(mv("infer.radii", "o7", "C", "E", "BC", "BE"), true, g("Show BC = BE.")),
    step(mv("infer.radii", "o8", "E", "F", "DE", "DF"), true, g("Show DE = DF.")),
    step(mv("infer.sub", "f1", "f3", "AF", "BE"), true, g("Take the equal sides of the triangle from the equal wholes: show AF = BE.")),
    step(mv("infer.trans", "f2", "f4", "AF", "BC"), true, g("Show AF = BC.")),
  ],
};

// Single-step inference gates draw their letters per seed (relabeled): the skill is the rule, not the
// letters, so a move copied from the worked example must not pass a test.
const RELABEL = new Set(["radii-gate", "trans-gate", "sub-gate", "choose-trans-gate", "straight-gate", "sub-sum-gate", "sum-ang-gate", "right-eq-gate",
  "equal-supp-right-gate", "par-alt-gate", "alt-par-gate", "asa-side-gate", "ext-gt-gate", "whole-gt-gate", "eq-gt-gate", "contra-gate", "cong-area-gate", "sub-area-gate", "rec-ext-gate",
  "choose-sub-sum-gate", "sas-third-side", "sas-angle", "sss-angle", "greater-side-greater-angle", "greater-angle-greater-side", "vertical-angles",
  "alternate-angles-from-parallel", "parallel-from-alternate", "exterior-angle-use",
  "perp-bisector-equidistant", "isosceles-median-perpendicular", "parallelogram-opposite-sides", "common-gate", "bisect-segment", "triangle-angle-sum"]);
export const SLICE_ITEMS = [radiiGate, transGate, equilateralGate, copySegmentGate, ...SEGMENT_GATES, ...ANGLE_GATES, ...PARALLEL_GATES, ...TRIANGLE_GATES, ...INEQUALITY_GATES, ...AUTHORED_A, ...AUTHORED_B, ...AUTHORED_C, ...AUTHORED_D, ...AUTHORED_E]
  .map((it) => (RELABEL.has(it.id) ? relabeled(it) : it));
