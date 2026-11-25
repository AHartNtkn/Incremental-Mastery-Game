// Per-unit memory model: capped component FSRS-4.5 with fixed difficulty,
// ported unchanged from sim/mastery_sim.py (decisions.md 2026-11-24: the
// scheduler plans over this model). Time is in days.

export const W = [0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474, 0.1367, 1.0461, 2.1072, 0.0793, 0.3246, 1.587];
export const FACT = 19 / 81, DECAY = -0.5, DIFF = 5.0;
/** Initial stability after a passed lesson (FSRS "Good"). */
export const S0 = W[2];
export const S_MAX = 3650;
/** Lesson success ceiling: the planner's model of a ready learner. */
export const RHO = 0.9;
/** Recall target: R(S) = 0.9 exactly, so a unit's interval equals its stability. */
export const TARGET = 0.9;

export const recall = (s: number, age: number) => Math.pow(1 + (FACT * Math.max(age, 0)) / s, DECAY);

export const sSuccess = (s: number, r: number) =>
  Math.min(S_MAX, s * (1 + Math.exp(W[8]) * (11 - DIFF) * Math.pow(s, -W[9]) * (Math.exp(W[10] * (1 - r)) - 1)));

export const sLapse = (s: number, r: number) =>
  Math.min(s, W[11] * Math.pow(DIFF, -W[12]) * (Math.pow(s + 1, W[13]) - 1) * Math.exp(W[14] * (1 - r)));

export type UnitMem = { s: number; last: number };
/** Memory of every learned unit, keyed by unit id. Absent = not learned. */
export type Memory = Record<string, UnitMem>;

export const unitRecall = (m: Memory, u: string, t: number) => (m[u] ? recall(m[u].s, t - m[u].last) : 0);

/** Apply one observed outcome for a learned unit at time t. */
export function observe(m: Memory, u: string, ok: boolean, t: number): void {
  const cur = m[u];
  if (!cur) return;
  const r = recall(cur.s, t - cur.last);
  m[u] = { s: ok ? sSuccess(cur.s, r) : Math.min(cur.s, sLapse(cur.s, r)), last: t };
}
