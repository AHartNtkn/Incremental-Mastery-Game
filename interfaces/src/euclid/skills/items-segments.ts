// Batch 1 of the generated single-step gates: the segment kit (equals from equals, rejecting the
// radii rule, choosing between two rules). Subject content: the learner does not read this.

import type { Item } from "../../engine/types";
import { hasFact, type EState } from "../kit/state";
import { g, givens, jitter, mv, need, polar, step, strict } from "./items-kit";

export const subGate: Item<EState> = {
  id: "sub-gate", node: "gate:inf.sub_seg", claim: "inf.sub_seg", kind: "gate",
  prompt: "Two statements are given about this figure. State what follows from them, with its reason.",
  palette: ["inf.sub_seg"], budget: 1, goalLeaves: 1,
  // Exactly its premises: two wholes from one point, a part of each from that point (note 15 §7.15 item 10).
  givens: (seed) => {
    const j = jitter(seed), D = { x: j(120, 20), y: j(240, 20) };
    const r = j(320, 30), aL = j(-18, 6), aG = j(20, 6), t = j(0.45, 0.08);
    const L = polar(D, r, aL), G = polar(D, r, aG), A = polar(D, r * t, aL), B = polar(D, r * t, aG);
    return givens([{ id: "D", at: D }, { id: "L", at: L }, { id: "G", at: G }, { id: "A", at: A, on: ["o1"] }, { id: "B", at: B, on: ["o2"] }],
      [{ kind: "seg", a: "D", b: "L" }, { kind: "seg", a: "D", b: "G" }], [["DL", "DG"], ["AD", "BD"]]);
  },
  grade: strict((s) => need(hasFact(s, "AL", "BG"), "The statement that follows has not been made.")),
  script: [step(mv("infer.sub", "f1", "f2", "AL", "BG"), true, g("Combine the two statements.", undefined,
    "Equal parts taken from equal wholes, both from the same end, leave equal remainders."))],
};

export const judgeNotRadiiGate: Item<EState> = {
  id: "judge-not-radii-gate", node: "gate:judge-not[inf.radii]", claim: "judge-not[inf.radii]", kind: "gate",
  prompt: "Check each statement in the list. State the ones that are radii of the circle, with the reason; mark the others as not radii.",
  palette: ["inf.radii", "judge-not[inf.radii]"], budget: 3, goalLeaves: 3,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(290, 25), y: j(230, 20) }, r = j(120, 12);
    const s = givens([{ id: "A", at: A }, { id: "B", at: polar(A, r, j(5, 10)) }, { id: "E", at: polar(A, r, j(125, 20)), on: ["o1"] },
      { id: "F", at: polar(A, r * j(0.62, 0.06), j(245, 20)) }], [{ kind: "circle", a: "A", b: "B" }]);
    // F is not on the circle; BE is a chord. Order is fixed, so no position gives the answer away.
    return { ...s, cands: [{ id: "c1", s: ["AB", "AF"] }, { id: "c2", s: ["AB", "AE"] }, { id: "c3", s: ["AE", "BE"] }] };
  },
  grade: strict((s) => {
    const done = (s.cands ?? []).every((c) => hasFact(s, c.s[0], c.s[1]) || (s.rejected ?? []).some((r) => r.cand === c.id && r.sound));
    if ((s.rejected ?? []).some((r) => !r.sound)) return { ok: false, error: "A statement that is radii was marked as not radii." };
    return need(done, "Not every statement in the list has been decided.");
  }),
  script: [
    step(mv("reject.radii", "c1"), true, g("Decide the first statement.", undefined, "F is not marked on the circle, so AF is not a radius of it.")),
    step(mv("reject.radii", "c3"), true, g("Decide the third statement.", undefined, "BE does not start at the centre: it is a chord, not a radius.")),
    step(mv("infer.radii", "o1", "B", "E", "AB", "AE"), true, g("Decide the second statement.", undefined, "B and E are both on the circle with centre A.")),
  ],
};

export const chooseTransGate: Item<EState> = {
  id: "choose-trans-gate", node: "gate:choose[inf.trans_seg|inf.radii,inf.trans_seg]", claim: "choose[inf.trans_seg]", kind: "gate",
  prompt: "Show that AB = EF, with its reason.",
  goalNamed: "a choice gate: the goal is known and the question is which rule gives it (note 15 §7.15 item 5)",
  palette: ["inf.radii", "inf.trans_seg"], budget: 1, goalLeaves: 1,
  // Both cards have a binding: two given statements sharing a segment, and a circle with a point marked on it.
  givens: (seed) => {
    const j = jitter(seed), P = (x: number, y: number) => ({ x: j(x, 12), y: j(y, 12) }), O = P(440, 330), r = j(80, 8);
    return givens(
      [{ id: "A", at: P(80, 90) }, { id: "B", at: P(240, 80) }, { id: "C", at: P(310, 190) }, { id: "D", at: P(470, 170) },
       { id: "E", at: P(90, 300) }, { id: "F", at: P(250, 320) }, { id: "O", at: O }, { id: "Q", at: polar(O, r, j(0, 10)) },
       { id: "R", at: polar(O, r, j(140, 15)), on: ["o4"] }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "C", b: "D" }, { kind: "seg", a: "E", b: "F" }, { kind: "circle", a: "O", b: "Q" }],
      [["AB", "CD"], ["EF", "CD"]],
    );
  },
  grade: strict((s) => need(hasFact(s, "AB", "EF"), "AB = EF has not been shown.")),
  script: [step(mv("infer.trans", "f1", "f2", "AB", "EF"), true, g("Pick the rule that gives AB = EF.", undefined,
    "AB and EF are each equal to CD; the circle has nothing to do with them."))],
};

export const SEGMENT_GATES = [subGate, judgeNotRadiiGate, chooseTransGate];
