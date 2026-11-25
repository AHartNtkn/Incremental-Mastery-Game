// Batch 1 of the generated single-step gates: the segment kit (equals from equals, rejecting the
// radii rule, choosing between two rules). Subject content: the learner does not read this.

import type { Item, ScriptStep } from "../../engine/types";
import { rng } from "../kit/geom";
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

/** Statements to check, drawn per seed: one or two radii, and foils for the confusions the menu declares
 *  (a point inside, a point outside, a chord, radii of another
 *  circle, a statement true by another rule). Seed 0 is the canonical draw. */
function judgeDraw(seed: number) {
  const r = rng(seed * 104729 + 7);
  const shuffle = <T,>(xs: T[]) => { const a = [...xs]; for (let i = a.length - 1; i > 0; i--) { const k = Math.floor(r() * (i + 1)); [a[i], a[k]] = [a[k], a[i]]; } return a; };
  const trues = seed === 0 ? ["AE"] : shuffle(["AE", "AG"]).slice(0, r() < 0.5 ? 1 : 2);
  const foils = seed === 0 ? [["AB", "AN"], ["AE", "BE"], ["AB", "HK"]] : shuffle([["AB", "AF"], ["AB", "AN"], ["AE", "BE"], ["AB", "HK"], ["AE", "PQ"]]).slice(0, 4 - trues.length);
  const list = [...trues.map((x) => ({ s: ["AB", x], ok: true })), ...foils.map((x) => ({ s: x, ok: false }))];
  return (seed === 0 ? list : shuffle(list)).map((c, i) => ({ id: `c${i + 1}`, ...c }));
}
const judgeScript = (seed: number): ScriptStep[] => {
  const d = judgeDraw(seed);
  return [...d.filter((c) => !c.ok).map((c) => step(mv("reject.radii", c.id), true, g(`Decide ${c.s[0]} = ${c.s[1]}.`, undefined,
    "Radii of one circle start at its centre and end at points marked on that circle; this pair does not."))),
  ...d.filter((c) => c.ok).map((c) => step(mv("infer.radii", "o1", "B", c.s[1][1], "AB", c.s[1]), true, g(`Decide ${c.s[0]} = ${c.s[1]}.`, undefined,
    "Both ends are marked on the circle with centre A.")))];
};

export const judgeNotRadiiGate: Item<EState> = {
  id: "judge-not-radii-gate", node: "gate:judge-not[inf.radii]", claim: "judge-not[inf.radii]", kind: "gate",
  prompt: "Check each statement in the list. State the ones that are radii of one circle, with the reason; mark the others as not radii.",
  // Palette mask (theory/37 Q3): no drawing. The claim is a judgment about the figure as given; drawing
  // adds nothing it needs and makes the route set too large to certify. A pass earns credit for
  // judging a given figure only.
  palette: ["inf.radii", "judge-not[inf.radii]", "-op.circle", "-op.join", "-op.extend", "-op.mark"], budget: 4, goalLeaves: 4,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(260, 20), y: j(230, 20) }, rad = j(120, 10), H = { x: j(520, 15), y: j(120, 15) };
    const s = givens([{ id: "A", at: A }, { id: "B", at: polar(A, rad, j(5, 10)) }, { id: "E", at: polar(A, rad, j(125, 15)), on: ["o1"] },
      { id: "G", at: polar(A, rad, j(200, 15)), on: ["o1"] }, { id: "F", at: polar(A, rad * j(0.6, 0.06), j(260, 15)) },
      // N is outside the circle. (A point that only looks on the circle is not used: the view does not
      // show marks, so that foil would test eyesight, not the rule.)
      { id: "N", at: polar(A, rad * j(1.35, 0.05), j(300, 12)) },
      { id: "H", at: H }, { id: "K", at: polar(H, j(70, 8), j(150, 20)) }, { id: "P", at: { x: j(430, 10), y: j(390, 10) } }, { id: "Q", at: { x: j(560, 10), y: j(370, 10) } }],
      [{ kind: "circle", a: "A", b: "B" }, { kind: "circle", a: "H", b: "K" }, { kind: "seg", a: "P", b: "Q" }], [["AB", "PQ"]]);
    return { ...s, cands: judgeDraw(seed).map((c) => ({ id: c.id, s: c.s })) };
  },
  grade: strict((s) => {
    const done = (s.cands ?? []).every((c) => hasFact(s, c.s[0], c.s[1]) || (s.rejected ?? []).some((r) => r.cand === c.id && r.sound));
    if ((s.rejected ?? []).some((r) => !r.sound)) return { ok: false, error: "A statement that is radii was marked as not radii." };
    return need(done, "Not every statement in the list has been decided.");
  }),
  script: judgeScript(0),
  scriptFor: judgeScript,
  answersOf: (seed) => judgeDraw(seed).map((c) => `${c.s.join("=")}:${c.ok}`).sort().join(" "),
};

export const chooseTransGate: Item<EState> = {
  id: "choose-trans-gate", node: "gate:choose[inf.trans_seg|inf.radii,inf.trans_seg]", claim: "choose[inf.trans_seg|inf.radii,inf.sub_seg,inf.trans_seg,tool.equilateral]", kind: "gate",
  prompt: "Show that AB = EF, with its reason.",
  goalNamed: "a choice gate: the goal is known and the question is which rule gives it (note 15 §7.15 item 5)",
  // The menu is the union of the menus at which any caller makes this pick (note 15 §7.15 item 13):
  // every card on it has a binding. Under the declared monotonicity, a right pick here certifies the
  // same pick on any smaller menu.
  palette: ["inf.radii", "inf.trans_seg", "inf.sub_seg", "tool.equilateral"], budget: 1, goalLeaves: 1,
  // All four cards have a binding: two given statements sharing a segment, and a circle with a point marked on it.
  givens: (seed) => {
    const j = jitter(seed), P = (x: number, y: number) => ({ x: j(x, 12), y: j(y, 12) }), E = P(150, 320), F = P(300, 335);
    // The circle is centred at an end of EF and passes through F, so EF is a radius: the radii card is
    // tempting, and it still cannot give AB = EF.
    const g0 = givens(
      [{ id: "A", at: P(80, 90) }, { id: "B", at: P(240, 80) }, { id: "C", at: P(330, 190) }, { id: "D", at: P(490, 170) },
       { id: "E", at: E }, { id: "F", at: F }, { id: "R", at: polar(E, Math.hypot(F.x - E.x, F.y - E.y), j(240, 15)), on: ["o4"] },
       { id: "P", at: P(430, 300) }, { id: "Q", at: P(560, 300) }, { id: "S", at: { x: 0, y: 0 } }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "C", b: "D" }, { kind: "seg", a: "E", b: "F" }, { kind: "circle", a: "E", b: "F" },
       { kind: "seg", a: "P", b: "Q" }, { kind: "seg", a: "P", b: "S" }, { kind: "seg", a: "Q", b: "S" }],
      [["AB", "CD"], ["EF", "CD"]],
    );
    // PQS is an equilateral triangle built with the construction (cited), so its card has a binding too
    const p = g0.pts.find((x) => x.id === "P")!, q = g0.pts.find((x) => x.id === "Q")!, sp = g0.pts.find((x) => x.id === "S")!;
    sp.x = (p.x + q.x) / 2 + (Math.sqrt(3) / 2) * (p.y - q.y); sp.y = (p.y + q.y) / 2 - (Math.sqrt(3) / 2) * (q.x - p.x);
    return { ...g0, cited: [{ unit: "tool.equilateral", pts: ["P", "Q", "S"] }] };
  },
  grade: strict((s) => need(hasFact(s, "AB", "EF"), "AB = EF has not been shown.")),
  script: [step(mv("infer.trans", "f1", "f2", "AB", "EF"), true, g("Pick the rule that gives AB = EF.", undefined,
    "AB and EF are each equal to CD. The circle makes EF equal to ER, which says nothing about AB."))],
};

export const SEGMENT_GATES = [subGate, judgeNotRadiiGate, chooseTransGate];
