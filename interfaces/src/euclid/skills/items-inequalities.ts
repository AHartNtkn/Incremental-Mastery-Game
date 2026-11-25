// Batch 5 of the generated single-step gates: inequalities, areas, contradiction.
// Subject content: the learner does not read this.

import type { Item, ScriptStep } from "../../engine/types";
import { rng, type XY } from "../kit/geom";
import { ang, kindOf, type EState, type FactKind } from "../kit/state";
import { recExtDef } from "./inequalities";
import { g, givens, jitter, mv, need, step, strict } from "./items-kit";

const made = "The statement that follows has not been made.";
const newStmt = (k: FactKind) => (s: EState) => s.facts.some((f) => kindOf(f) === k && !f.given);
const lerp = (a: XY, b: XY, t: number): XY => ({ x: a.x + t * (b.x - a.x), y: a.y + t * (b.y - a.y) });

export const extGtGate: Item<EState> = {
  id: "ext-gt-gate", node: "gate:inf.ext_gt", claim: "inf.ext_gt", kind: "gate",
  prompt: "In triangle ABC the side BC is produced to D. State what follows about the angle ACD, with its reason.",
  palette: ["inf.ext_gt"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(230, 25), y: j(110, 20) }, B = { x: j(110, 15), y: j(350, 15) }, C = { x: j(370, 20), y: j(350, 15) };
    return givens([{ id: "A", at: A }, { id: "B", at: B }, { id: "C", at: C, on: ["o3"] }, { id: "D", at: lerp(B, C, j(1.55, 0.1)) }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "A", b: "C" }, { kind: "seg", a: "B", b: "D" }]);
  },
  grade: strict((s) => need(newStmt("agt")(s), made)),
  script: [step(mv("infer.ext_gt", "A", "B", "C", "D", "ACD", "BAC"), true, g("Compare the exterior angle with an interior opposite angle.", undefined, "∠ACD is exterior to the triangle; ∠BAC is inside it, at a corner away from C."))],
};

/** Two triangles, each with one side produced; which corner the produced side leaves from is drawn per seed. */
function extGivens(seed: number): EState {
  const r = rng(seed * 389 + 2), pts: { id: string; at: XY; on?: string[] }[] = [], objs: { kind: "seg"; a: string; b: string }[] = [], tris: string[] = [], qs: string[] = [];
  [["A", "B", "C", "D", "I"], ["E", "F", "G", "H", "J"]].forEach((L, k) => {
    const o = { x: 60 + 300 * k, y: 0 }, P = [{ x: o.x + 120 + 30 * r(), y: 110 + 30 * r() }, { x: o.x + 20, y: 340 }, { x: o.x + 200, y: 340 + 20 * (r() - 0.5) }];
    // roles: corner a (apex of the exterior angle's arm), b, c (where the side is produced through), produced point d
    const roles = seed ? [[0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1]][Math.floor(r() * 4)] : [0, 1, 2];
    // the labels move, not the corners: which letter is the produced corner is drawn per seed
    const [a, b, c] = P, d = lerp(b, c, 1.45);
    // AB is produced past B as well, so a second exterior angle (at B) sits among the options (review of batch 5)
    const [A, B, C] = roles.map((i) => L[i]), D = L[3], X = L[4], x = lerp(a, b, 1.35);
    pts.push({ id: A, at: a }, { id: B, at: b, on: [`o${3 * k + 1}`] }, { id: C, at: c, on: [`o${3 * k + 3}`] }, { id: D, at: d }, { id: X, at: x });
    objs.push({ kind: "seg", a: A, b: X }, { kind: "seg", a: A, b: C }, { kind: "seg", a: B, b: D });
    tris.push([A, B, C].sort().join("")); qs.push(ang(A, C, D));
  });
  return { ...givens(pts, objs), tris, cands: qs.map((q, i) => ({ id: `q${i + 1}`, s: [q], ask: "rec.ext" })) };
}
const extScript = (seed: number): ScriptStep[] => {
  const s = extGivens(seed), r = rng(seed * 13 + 7);
  return (s.cands ?? []).map((c) => {
    const right = recExtDef.options(s, c.s).filter((o) => recExtDef.correct(s, c.s, o));
    const ans = right[seed ? Math.floor(r() * right.length) : 0];
    return step(mv("pick.ext", c.id, ans), true, g(`Find an interior angle opposite ∠${c.s[0]}.`, undefined, `∠${ans} is a corner of the triangle away from the exterior angle.`));
  });
};
export const recExtGate: Item<EState> = {
  id: "rec-ext-gate", node: "gate:rec.ext", claim: "rec.ext", kind: "gate",
  prompt: "Each triangle has a side produced. For each exterior angle in the list, pick an interior angle opposite to it.",
  palette: ["rec.ext", "-op.circle", "-op.join", "-op.extend", "-op.mark"], budget: 2, goalLeaves: 2,
  givens: extGivens,
  grade: strict((s) => {
    if ((s.answers ?? []).some((a) => !a.sound)) return { ok: false, error: "An angle picked is not an interior opposite angle." };
    return need((s.cands ?? []).every((c) => (s.answers ?? []).some((a) => a.cand === c.id)), "Not every exterior angle has an answer.");
  }),
  script: extScript(0), scriptFor: extScript,
  answersOf: (seed) => { const s = extGivens(seed); return (s.cands ?? []).map((c) => `${c.s[0]}→${recExtDef.options(s, c.s).filter((o) => recExtDef.correct(s, c.s, o)).join("/")}`).join(" "); },
};

export const wholeGtGate: Item<EState> = {
  id: "whole-gt-gate", node: "gate:inf.whole_gt", claim: "inf.whole_gt", kind: "gate",
  prompt: "B is marked on the segment AC. State an inequality that follows, with its reason.",
  palette: ["inf.whole_gt"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(100, 20), y: j(260, 30) }, C = { x: j(520, 20), y: j(220, 30) };
    return givens([{ id: "A", at: A }, { id: "B", at: lerp(A, C, j(0.4, 0.12)), on: ["o1"] }, { id: "C", at: C }], [{ kind: "seg", a: "A", b: "C" }]);
  },
  grade: strict((s) => need(newStmt("gt")(s), made)),
  script: [step(mv("infer.whole_gt", "A", "B", "C", "AC", "AB"), true, g("Compare the whole with a part.", undefined, "AB is part of AC."))],
};

/** On about half the seeds the shared segment is the lesser side (review of batch 5), so neither the
 *  order of the answer nor which segment is new gives it away. */
const eqFlip = (seed: number) => seed !== 0 && rng(seed * 211 + 5)() < 0.5;
const eqScript = (seed: number): ScriptStep[] => eqFlip(seed)
  ? [step(mv("infer.eq_gt", "f1", "f2", "EF", "CD"), true, g("Put CD in place of AB.", undefined, "CD equals AB, and EF is greater than AB, so EF is greater than CD."))]
  : [step(mv("infer.eq_gt", "f1", "f2", "CD", "EF"), true, g("Put CD in place of AB.", undefined, "CD equals AB, and AB is greater than EF, so CD is greater than EF."))];
export const eqGtGate: Item<EState> = {
  id: "eq-gt-gate", node: "gate:inf.eq_gt", claim: "inf.eq_gt", kind: "gate",
  prompt: "Two statements about the segments are given. State the inequality that follows from them, with its reason.",
  palette: ["inf.eq_gt"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), P = (x: number, y: number) => ({ x: j(x, 10), y: j(y, 10) }), flip = eqFlip(seed);
    const [ab, ef] = flip ? [150, 330] : [220, 140];
    return givens([{ id: "A", at: P(80, 100) }, { id: "B", at: P(80 + ab, 100) }, { id: "C", at: P(330, 230) }, { id: "D", at: P(330 + ab, 230) }, { id: "E", at: P(100, 360) }, { id: "F", at: P(100 + ef, 360) }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "C", b: "D" }, { kind: "seg", a: "E", b: "F" }],
      [["AB", "CD"], { kind: "gt", s: flip ? ["EF", "AB"] : ["AB", "EF"] }]);
  },
  grade: strict((s) => need(newStmt("gt")(s), made)),
  script: eqScript(0), scriptFor: eqScript,
};

export const contraGate: Item<EState> = {
  id: "contra-gate", node: "gate:inf.contra", claim: "inf.contra", kind: "gate",
  prompt: "D is marked on AB. One statement is assumed and two are given. Show what follows, with its reason.",
  palette: ["inf.contra"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(100, 20), y: j(240, 30) }, B = { x: j(520, 20), y: j(250, 30) };
    // the assumption is false by design: it is the hypothesis of an indirect proof
    return givens([{ id: "A", at: A }, { id: "B", at: B }, { id: "D", at: lerp(A, B, j(0.6, 0.1)), on: ["o1"] }], [{ kind: "seg", a: "A", b: "B" }],
      [{ kind: "seg_eq", s: ["AD", "AB"], assumed: true }, { kind: "gt", s: ["AB", "BD"] }, { kind: "gt", s: ["AB", "AD"] }]);
  },
  grade: strict((s) => need(newStmt("contra")(s), "No contradiction has been stated.")),
  script: [step(mv("infer.contra", "f1", "f3"), true, g("Show the two statements clash.", undefined, "AD cannot equal AB when AB is greater than AD."))],
};

/** Two copies of one triangle (the second turned), for the area rules. */
function twoTriangles(seed: number, names: [string, string], foot?: number) {
  const j = jitter(seed), base = [{ x: 0, y: -j(120, 15) }, { x: -j(80, 10), y: 70 }, { x: j(90, 10), y: 70 }];
  const th = j(0.5, 0.3), place = (p: XY, at: XY, t: number) => ({ x: at.x + p.x * Math.cos(t) - p.y * Math.sin(t), y: at.y + p.x * Math.sin(t) + p.y * Math.cos(t) });
  const T = base.map((p) => place(p, { x: 170, y: 240 }, 0)), U = base.map((p) => place(p, { x: 450, y: 240 }, th));
  const pts = [...names[0]].map((id, i) => ({ id, at: T[i] })).concat([...names[1]].map((id, i) => ({ id, at: U[i] })));
  return { pts, T, U, foot: foot ?? 0 };
}

export const congAreaGate: Item<EState> = {
  id: "cong-area-gate", node: "gate:inf.cong_area", claim: "inf.cong_area", kind: "gate",
  prompt: "Statements about the two triangles are given. State what follows about their areas, with its reason.",
  palette: ["inf.cong_area"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const { pts } = twoTriangles(seed, ["ABC", "DEF"]);
    return givens(pts, [["A", "B"], ["B", "C"], ["A", "C"], ["D", "E"], ["E", "F"], ["D", "F"]].map(([a, b]) => ({ kind: "seg" as const, a, b })),
      // a non-included angle as well, so the choice of premises is the skill (SAS needs the angle between)
      [["AB", "DE"], ["AC", "DF"], { kind: "ang_eq", s: ["BAC", "EDF"] }, { kind: "ang_eq", s: ["ABC", "DEF"] }]);
  },
  grade: strict((s) => need(newStmt("area")(s), made)),
  script: [step(mv("infer.cong_area", "f1", "f2", "f3", "ABC", "DEF"), true, g("Compare the two triangles' areas.", undefined, "AB = DE, AC = DF and the angles between them are equal."))],
};

export const subAreaGate: Item<EState> = {
  id: "sub-area-gate", node: "gate:inf.sub_area", claim: "inf.sub_area", kind: "gate",
  prompt: "D is on BC and H is on FG. Two statements about areas are given. State what follows, with its reason.",
  palette: ["inf.sub_area"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), { pts, T, U } = twoTriangles(seed, ["ABC", "EFG"]), t = j(0.4, 0.12);
    pts.push({ id: "D", at: lerp(T[1], T[2], t), on: ["o2"] } as never, { id: "H", at: lerp(U[1], U[2], t), on: ["o5"] } as never);
    return givens(pts, [["A", "B"], ["B", "C"], ["A", "C"], ["E", "F"], ["F", "G"], ["E", "G"], ["A", "D"], ["E", "H"]].map(([a, b]) => ({ kind: "seg" as const, a, b })),
      [{ kind: "area", s: ["ABC", "EFG"] }, { kind: "area", s: ["ABD", "EFH"] }]);
  },
  grade: strict((s) => need(newStmt("area")(s), made)),
  script: [step(mv("infer.sub_area", "f1", "f2", "ACD", "EGH"), true, g("Take the equal parts from the equal wholes.", undefined, "ABD is cut from ABC along BC, and EFH from EFG along FG; what is left is ACD and EGH."))],
};

export const INEQUALITY_GATES = [extGtGate, recExtGate, wholeGtGate, eqGtGate, contraGate, congAreaGate, subAreaGate];
