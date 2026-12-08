// Per-unit memory model: capped component FSRS-6 with fixed difficulty (decision 2026-12-06 "The memory
// model is FSRS-6"), as in archive/sim/mastery_sim.py (the decisions log (removed 2026-12-08; see git history) 2026-11-24: the scheduler plans over this
// model). Time is in days.

// The model's constants are written by the game-constants stage (constants.generated.ts):
// W, DECAY, DIFF, RHO, DESIRED_RETENTION and MAX_INTERVAL are sourced; FACT and TARGET (R(S, S) = 0.9, so a unit's interval equals
// its stability) follow from DECAY, and S0, the stability a new skill's passed lesson leaves (note 146), from W.
import { DECAY, DESIRED_RETENTION, DIFF, FACT, MAX_INTERVAL, RHO, S0, S0_EASY, S0_GOOD, S0_HARD, STABILITY_MIN, TARGET, W } from "./constants.generated";
export { DECAY, DESIRED_RETENTION, DIFF, FACT, MAX_INTERVAL, RHO, S0, STABILITY_MIN, TARGET, W };

/** The grade of an observed success, from its time against the item's par (src/core/pace.ts; decision
 *  2026-12-01 "Lessons and reviews are graded by time against par"). FSRS's Hard, Good and Easy. */
export type Grade = "hard" | "good" | "easy";
const GRADE_NUMBER: Record<Grade, number> = { hard: 2, good: 3, easy: 4 };
// FSRS-6: the increment is multiplied by w15 on a Hard success and w16 on an Easy one.
const GRADE_FACTOR: Record<Grade, number> = { hard: W[15], good: 1, easy: W[16] };
/** FSRS-6's stability after a first rating recalled at each grade: w[1], w[2], w[3] (Again is w[0]). */
export const firstStability: Record<Grade, number> = { hard: S0_HARD, good: S0_GOOD, easy: S0_EASY };

// Take the powers before dividing. Even at tiny positive stability
// the success branch of a finite-age review has positive probability.
export const recall = (s: number, age: number) => Math.pow(s, -DECAY) / Math.pow(s + FACT * Math.max(age, 0), -DECAY);

// The planner simulates every future success as Good.
export const sSuccess = (s: number, r: number, grade: Grade = "good") =>
  s * (1 + Math.exp(W[8]) * (11 - DIFF) * Math.pow(s, -W[9]) * (Math.exp(W[10] * (1 - r)) - 1) * GRADE_FACTOR[grade]);

/** FSRS-6's next interval in whole days (fsrs 6.3.4 Scheduler._next_interval): the age at which recall falls
 *  to the desired retention, rounded, at least one day and at most MAX_INTERVAL. */
export const nextInterval = (s: number) =>
  Math.min(MAX_INTERVAL, Math.max(1, Math.round((s / FACT) * (Math.pow(DESIRED_RETENTION, 1 / DECAY) - 1))));

export function sLapse(s: number, r: number): number {
  const scale = W[11] * Math.pow(DIFF, -W[12]) * Math.exp(W[14] * (1 - r));
  // Below machine epsilon the power increment is q*S to relative machine
  // precision. Multiply S last so an intermediate cannot round it to zero.
  const lapse = s < Number.EPSILON ? s * (W[13] * scale)
    : Math.expm1(W[13] * Math.log1p(s)) * scale;
  // FSRS-6 also caps a lapse at S / e^(w17 w18), and clamps every stability to at least STABILITY_MIN.
  return Math.max(STABILITY_MIN, Math.min(s / Math.exp(W[17] * W[18]), lapse));
}

/** FSRS-6's same-day review (note 146): S e^(w17 (G - 3 + w18)) S^(-w19), never lowered by a success.
 *  A lesson's scored items after its first presentation are same-day reviews. */
export const sSameDay = (s: number, grade: Grade) =>
  s * Math.max(1, Math.exp(W[17] * (GRADE_NUMBER[grade] - 3 + W[18])) * Math.pow(s, -W[19]));

export type UnitMem = { s: number; last: number };
/** A learned skill's unit: its memory, and whether the skill is mastered (design.md "Philosophy: mastery
 *  learning"): solved correctly, unaided and rated medium (Good) or easy on a later day than it was taught,
 *  or at a lesson whose teaching was skipped, and not failed since. */
export type SkillMem = UnitMem & { mastered: boolean };
/** Memory of every learned unit, keyed by unit id. Absent = not learned. */
export type Memory = Record<string, SkillMem>;

export const unitRecall = (m: Memory, u: string, t: number) => (m[u] ? recall(m[u].s, t - m[u].last) : 0);

/** Apply one observed outcome for a learned unit at time t, on a later day than it was last practised; a
 *  success at its grade. A success rated Good or Easy masters the skill; a failure takes mastery away. */
export function observe(m: Memory, u: string, ok: boolean, t: number, grade: Grade = "good"): void {
  const cur = m[u];
  if (!cur) return;
  const r = recall(cur.s, t - cur.last);
  m[u] = ok ? { s: sSuccess(cur.s, r, grade), last: t, mastered: cur.mastered || grade !== "hard" }
    : { s: Math.min(cur.s, sLapse(cur.s, r)), last: t, mastered: false };
}

/** ∫_a^b recall(s, age) d(age): the forgetting curve's antiderivative (recall is 1 at ages ≤ 0). */
export function recallIntegral(s: number, a: number, b: number): number {
  const F = (x: number) => (s / (FACT * (DECAY + 1))) * Math.pow(1 + (FACT * x) / s, DECAY + 1);
  const lo = Math.max(a, 0), hi = Math.max(b, 0);
  return Math.max(0, Math.min(b, 0) - a) + (hi > lo ? F(hi) - F(lo) : 0);
}

/** How a problem was met on one posing (note 129 §3): solved, at the grade of its time against par, or
 *  "again" when its solution was shown to the player (worked example, correction) or the attempt failed. */
export type Exposure = Grade | "again";

/** The memory of one problem after it is met at time t (note 129 §3): the game's model applied to the
 *  problem as an item of its own. A first meeting starts at FSRS-6's first-rating stability (w₀ for
 *  Again); a later one is a review of it, a success when solved and a lapse when the solution was shown. */
export function expose(m: UnitMem | undefined, how: Exposure, t: number): UnitMem {
  if (!m) return { s: how === "again" ? W[0] : firstStability[how], last: t };
  const r = recall(m.s, t - m.last);
  return { s: how === "again" ? Math.min(m.s, sLapse(m.s, r)) : sSuccess(m.s, r, how), last: t };
}
