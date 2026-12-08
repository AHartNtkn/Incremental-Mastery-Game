// Per-unit memory model: FSRS-6 with its published default weights, each unit with its own stability and
// difficulty (design.md "When a review is due"; theory/162). Time is in days.

// The model's constants are written by the game-constants stage (constants.generated.ts):
// W, DECAY, DESIRED_RETENTION and MAX_INTERVAL are sourced; FACT and TARGET (R(S, S) = 0.9, so a unit's interval equals
// its stability) follow from DECAY, and S0, the stability a new skill's passed lesson leaves (note 146), from W.
import { D_LESSON, DECAY, DESIRED_RETENTION, FACT, MAX_INTERVAL, S0, S0_EASY, S0_GOOD, S0_HARD, STABILITY_MIN, TARGET, W } from "./constants.generated";
export { D_LESSON, DECAY, DESIRED_RETENTION, FACT, MAX_INTERVAL, S0, STABILITY_MIN, TARGET, W };

/** The grade of an observed success, from its time against the item's par (src/core/pace.ts; design.md
 *  "How speed is rated"). FSRS's Hard, Good and Easy. */
export type Grade = "hard" | "good" | "easy";
const GRADE_NUMBER: Record<Grade, number> = { hard: 2, good: 3, easy: 4 };
// FSRS-6: the increment is multiplied by w15 on a Hard success and w16 on an Easy one.
const GRADE_FACTOR: Record<Grade, number> = { hard: W[15], good: 1, easy: W[16] };
/** FSRS-6's stability after a first rating recalled at each grade: w[1], w[2], w[3] (Again is w[0]). */
export const firstStability: Record<Grade, number> = { hard: S0_HARD, good: S0_GOOD, easy: S0_EASY };

// FSRS-6's difficulty (fsrs 6.3.4 Scheduler): a first rating G sets D0(G) = w4 - e^(w5 (G - 1)) + 1; each later
// rating moves D by -w6 (G - 3) (10 - D) / 9, then w7 of the way back to D0(Easy) unclamped; D stays in [1, 10].
// Ratings: Again 1, Hard 2, Good 3, Easy 4.
const clampD = (d: number) => Math.min(10, Math.max(1, d));
const rawD0 = (g: number) => W[4] - Math.exp(W[5] * (g - 1)) + 1;
export const d0 = (g: number) => clampD(rawD0(g));
export const nextD = (d: number, g: number) => clampD(W[7] * rawD0(4) + (1 - W[7]) * (d + (-W[6] * (g - 3) * (10 - d)) / 9));
export const ratingOf = (how: Grade | "again") => (how === "again" ? 1 : GRADE_NUMBER[how]);

// Take the powers before dividing. Even at tiny positive stability
// the success branch of a finite-age review has positive probability.
export const recall = (s: number, age: number) => Math.pow(s, -DECAY) / Math.pow(s + FACT * Math.max(age, 0), -DECAY);

// The planner simulates every future success as Good.
export const sSuccess = (s: number, d: number, r: number, grade: Grade = "good") =>
  s * (1 + Math.exp(W[8]) * (11 - d) * Math.pow(s, -W[9]) * (Math.exp(W[10] * (1 - r)) - 1) * GRADE_FACTOR[grade]);

/** FSRS-6's next interval in whole days (fsrs 6.3.4 Scheduler._next_interval): the age at which recall falls
 *  to the desired retention, rounded, at least one day and at most MAX_INTERVAL. */
export const nextInterval = (s: number) =>
  Math.min(MAX_INTERVAL, Math.max(1, Math.round((s / FACT) * (Math.pow(DESIRED_RETENTION, 1 / DECAY) - 1))));

export function sLapse(s: number, d: number, r: number): number {
  const scale = W[11] * Math.pow(d, -W[12]) * Math.exp(W[14] * (1 - r));
  // Below machine epsilon the power increment is q*S to relative machine
  // precision. Multiply S last so an intermediate cannot round it to zero.
  const lapse = s < Number.EPSILON ? s * (W[13] * scale)
    : Math.expm1(W[13] * Math.log1p(s)) * scale;
  // FSRS-6 also caps a lapse at S / e^(w17 w18), and clamps every stability to at least STABILITY_MIN.
  return Math.max(STABILITY_MIN, Math.min(s / Math.exp(W[17] * W[18]), lapse));
}

/** FSRS-6's same-day review (fsrs 6.3.4 Scheduler._short_term_stability): S e^(w17 (G - 3 + w18)) S^(-w19),
 *  never lowered by a success (Hard, Good or Easy), and at least STABILITY_MIN. */
const sShortTerm = (s: number, g: number) => {
  const inc = Math.exp(W[17] * (g - 3 + W[18])) * Math.pow(s, -W[19]);
  return Math.max(STABILITY_MIN, s * (g > 1 ? Math.max(1, inc) : inc));
};
/** A success's same-day review; a lesson's scored items after its first presentation are same-day reviews (note 146). */
export const sSameDay = (s: number, grade: Grade) => sShortTerm(s, GRADE_NUMBER[grade]);

export type UnitMem = { s: number; d: number; last: number };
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
  const d = nextD(cur.d, ok ? GRADE_NUMBER[grade] : 1);
  m[u] = ok ? { s: sSuccess(cur.s, cur.d, r, grade), d, last: t, mastered: cur.mastered || grade !== "hard" }
    : { s: Math.min(cur.s, sLapse(cur.s, cur.d, r)), d, last: t, mastered: false };
}

/** Apply one observed outcome for a learned unit already practised today: FSRS-6's same-day review, which
 *  updates stability by sShortTerm and difficulty as any rating does (fsrs 6.3.4 Scheduler.review_card, under a
 *  day since the last review). The unit keeps its day stamp. */
export function observeSameDay(m: Memory, u: string, ok: boolean, grade: Grade = "good"): void {
  const cur = m[u];
  if (!cur) return;
  const g = ok ? GRADE_NUMBER[grade] : 1;
  m[u] = { s: sShortTerm(cur.s, g), d: nextD(cur.d, g), last: cur.last, mastered: ok ? cur.mastered || grade !== "hard" : false };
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
  if (!m) return { s: how === "again" ? W[0] : firstStability[how], d: d0(ratingOf(how)), last: t };
  const r = recall(m.s, t - m.last);
  return { s: how === "again" ? Math.min(m.s, sLapse(m.s, m.d, r)) : sSuccess(m.s, m.d, r, how), d: nextD(m.d, ratingOf(how)), last: t };
}
