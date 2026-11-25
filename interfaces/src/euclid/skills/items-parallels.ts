// Batch 3 of the generated single-step gates: parallels. Subject content: the learner does not read this.

import type { Item, ScriptStep } from "../../engine/types";
import { rng } from "../kit/geom";
import { recAltDef } from "./parallels";
import { type EState } from "../kit/state";
import { g, givens, jitter, mv, need, step, strict } from "./items-kit";

type F = ([string, string] | { kind: "ang_eq" | "par"; s: string[] })[];
/** Two lines AB and CD crossed by GH at E and F (order G, E, F, H along the transversal). */
function crossed(seed: number, facts: F, relabel = false): EState {
  const j = jitter(seed), A = { x: j(70, 10), y: j(120, 15) }, B = { x: j(560, 10), y: j(135, 15) }, C = { x: j(70, 10), y: j(330, 15) }, D = { x: j(560, 10), y: j(350, 15) };
  const t1 = j(0.42, 0.06), t2 = j(0.6, 0.06);
  const E = { x: A.x + t1 * (B.x - A.x), y: A.y + t1 * (B.y - A.y) }, Fp = { x: C.x + t2 * (D.x - C.x), y: C.y + t2 * (D.y - C.y) };
  const G = { x: E.x + 0.45 * (E.x - Fp.x), y: E.y + 0.45 * (E.y - Fp.y) }, H = { x: Fp.x + 0.45 * (Fp.x - E.x), y: Fp.y + 0.45 * (Fp.y - E.y) };
  // Per seed, which end of each line carries which letter is drawn, so a letter pattern learned from the
  // worked example (seed 0) does not give the answer (review of batch 3).
  const r = rng(seed * 2081 + 5), flip = () => relabel && seed > 0 && r() < 0.5, [a, b] = flip() ? ["B", "A"] : ["A", "B"], [c, d] = flip() ? ["D", "C"] : ["C", "D"], [gg, hh] = flip() ? ["H", "G"] : ["G", "H"];
  return givens([{ id: a, at: A }, { id: b, at: B }, { id: c, at: C }, { id: d, at: D }, { id: gg, at: G }, { id: hh, at: H },
    { id: "E", at: E, on: ["o1", "o3"] }, { id: "F", at: Fp, on: ["o2", "o3"] }],
    [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "C", b: "D" }, { kind: "seg", a: "G", b: "H" }], facts);
}
const newStmt = (kind: string) => (s: EState) => s.facts.some((f) => f.kind === kind && !f.given);

export const parAltGate: Item<EState> = {
  id: "par-alt-gate", node: "gate:inf.par_alt", claim: "inf.par_alt", kind: "gate",
  prompt: "AB is parallel to CD, and GH crosses them at E and F. State what follows about angles at E and F, with its reason.",
  palette: ["inf.par_alt"], budget: 1, goalLeaves: 1,
  givens: (seed) => crossed(seed, [{ kind: "par", s: ["AB", "CD"] }]),
  grade: strict((s) => need(newStmt("ang_eq")(s), "The statement that follows has not been made.")),
  script: [step(mv("infer.par_alt", "f1", "E", "F", "AEF", "DFE"), true, g("Say which angles the parallels make equal.", undefined,
    "AEF and DFE are alternate: between the parallels, on opposite sides of GH."))],
};

export const altParGate: Item<EState> = {
  id: "alt-par-gate", node: "gate:inf.alt_par", claim: "inf.alt_par", kind: "gate",
  prompt: "GH crosses AB at E and CD at F. One statement about the angles is given. State what follows about the lines, with its reason.",
  palette: ["inf.alt_par"], budget: 1, goalLeaves: 1,
  givens: (seed) => crossed(seed, [{ kind: "ang_eq", s: ["AEF", "DFE"] }]),
  grade: strict((s) => need(newStmt("par")(s), "The statement that follows has not been made.")),
  script: [step(mv("infer.alt_par", "f1", "E", "F", "AB", "CD"), true, g("Say what the equal alternate angles show.", undefined,
    "The equal angles are alternate, so the lines they lie between are parallel."))],
};

const INTERIOR = ["AEF", "BEF", "CFE", "DFE"];
function altQuestions(seed: number): string[] {
  if (seed === 0) return ["AEF", "CFE"];
  const r = rng(seed * 7907 + 3), a = [...INTERIOR];
  for (let i = a.length - 1; i > 0; i--) { const k = Math.floor(r() * (i + 1)); [a[i], a[k]] = [a[k], a[i]]; }
  return a.slice(0, 2);
}
const recGivens = (seed: number): EState => ({ ...crossed(seed, [], true), cands: altQuestions(seed).map((q, i) => ({ id: `q${i + 1}`, s: [q], ask: "rec.alt" })) });
const recScript = (seed: number): ScriptStep[] => {
  const s = recGivens(seed);
  return (s.cands ?? []).map((c) => {
    const ans = recAltDef.options(s, c.s).find((o) => recAltDef.correct(s, c.s, o))!;
    return step(mv("pick.alt", c.id, ans), true, g(`Find the angle alternate to ∠${c.s[0]}.`, undefined, `∠${ans} is at the other crossing, between the lines, on the other side of GH.`));
  });
};

export const recAltGate: Item<EState> = {
  id: "rec-alt-gate", node: "gate:rec.alt", claim: "rec.alt", kind: "gate",
  prompt: "GH crosses AB at E and CD at F. For each angle in the list, pick the angle alternate to it.",
  // Palette mask (theory/37 Q3): finding angles in a given figure; drawing adds nothing the claim needs.
  palette: ["rec.alt", "-op.circle", "-op.join", "-op.extend", "-op.mark"], budget: 2, goalLeaves: 2,
  givens: recGivens,
  grade: strict((s) => {
    if ((s.answers ?? []).some((a) => !a.sound)) return { ok: false, error: "An angle picked is not the alternate one." };
    return need((s.cands ?? []).every((c) => (s.answers ?? []).some((a) => a.cand === c.id)), "Not every angle in the list has an answer.");
  }),
  script: recScript(0),
  scriptFor: recScript,
  answersOf: (seed) => { const s = recGivens(seed); return (s.cands ?? []).map((c) => `${c.s[0]}→${recAltDef.options(s, c.s).find((o) => recAltDef.correct(s, c.s, o))}`).sort().join(" "); },
};

export const PARALLEL_GATES = [parAltGate, altParGate, recAltGate];
