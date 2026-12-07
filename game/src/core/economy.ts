// The outer-loop economy (decisions.md 2026-11-24 entries; decision 2026-12-02 "Skill prices grow by one
// multiplier, scaled from the first lesson to the end harvest"; design.md Part D item 2):
// - Study funds inspiration: each credited task (passed lesson, any review) adds its standard minutes × the
//   rate to the fields, and they come in over one town-wide window (~1 day).
// - After n skills bought, the next costs P₁·q^n and a credited minute earns s·q^n·h, h the mean over the
//   learned units of ln(1 + S) (what the player knows sets how fast it earns; failed reviews lower it).
// - q, s, P₁ and the starting fund are computed from the course by skillEconomy. No share of a price is
//   freed on a first attempt.
// - Waiting never brings in more inspiration than the study that funded it, and the store has no capacity.

import type { Memory } from "./memory";
import { END_HARVEST, FIRST_LESSON_EARNS, RAMP_SKILLS, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The skill economy of one course: the multiplier q, the rate scale s, the first price P₁ and the starting fund. */
export type SkillEconomy = { q: number; s: number; P1: number; fund: number };

/** The decision's rules on the course: N skills, the shortest lesson L₋, the review minutes r_i.
 *  m is the reward ln(1 + S) at the stability a passed lesson gives, m_M at the stability of a skill just mastered. */
export function skillEconomy(nodes: { lessonMin: number; reviewMin: number }[]): SkillEconomy {
  const N = nodes.length;
  if (N < 1 + 1) throw new Error("a skill economy needs at least two skills");
  const m = Math.log1p(S0);
  const L = Math.min(...nodes.map((n) => n.lessonMin));
  // The day after everything is mastered: every skill just mastered and nothing more, so every unit at
  // S_MASTERED (its taught lesson, then its first review rated Good; design.md "Philosophy: mastery learning",
  // approved 12-07 00:30) and each reviewed once per interval, which is its stability but at least a day, since
  // reviews are planned by the day. The 10-year cap is not mastery (the project lead 12-06 23:30).
  const mM = Math.log1p(S_MASTERED);
  const V = nodes.reduce((a, n) => a + n.reviewMin, 0) / Math.max(S_MASTERED, 1);
  // s·q·m·L₋ = FIRST_LESSON_EARNS and s·q^N·m_M·V = END_HARVEST.
  const q = Math.pow((END_HARVEST * L * m) / (FIRST_LESSON_EARNS * mM * V), 1 / (N - 1));
  const s = FIRST_LESSON_EARNS / (q * m * L);
  // Option B: one lesson per ripening window always funded, a = s·m·L₋/P₁ = q (121 answer eq. 8, J = 1, f = 0).
  const P1 = (s * m * L) / q;
  // The fund buys the first RAMP_SKILLS skills back to back, and never less than eq. 9's least fund (q + 1)·P₁.
  const ramp = (Math.pow(q, RAMP_SKILLS) - 1) / (q - 1);
  return { q, s, P1, fund: P1 * Math.max(ramp, q + 1) };
}

let current: SkillEconomy | undefined;

/** Put a course's economy in force (when its content loads or a town starts). */
export const setSkillEconomy = (e: SkillEconomy) => { current = e; };

export function economy(): SkillEconomy {
  if (!current) throw new Error("no skill economy: the content has not been loaded");
  return current;
}

/** The skills bought: every site laid out or built. */
export const bought = (sites: Record<string, unknown>) => Object.keys(sites).length;

/** The next skill's price after n bought. */
export const skillPrice = (n: number) => economy().P1 * Math.pow(economy().q, n);

/** h: the mean over learned units of ln(1 + S); ln(1 + S₀) before any is learned. */
export function reward(mem: Memory): number {
  const s = Object.values(mem);
  return s.length ? s.reduce((a, u) => a + Math.log1p(u.s), 0) / s.length : Math.log1p(S0);
}

/** Inspiration per credited minute after n skills bought, on memory `mem`. */
export const rateOf = (n: number, mem: Memory) => economy().s * Math.pow(economy().q, n) * reward(mem);

export type Batch = { total: number; left: number; start: number };
/** store: inspiration to spend. ripe: inspiration come in, waiting to be collected. fields: inspiration still coming in. */
export type Purse = { store: number; ripe: number; fields: Batch[] };


/** Ripen the fields from t0 to t1 (days) into the ripe pile: each field comes in at total / ripenDays until
 *  it is used up. Exact. */
export function ripen(p: Purse, t0: number, t1: number): Purse {
  let ripe = p.ripe;
  const fields = p.fields.map((b) => {
    const from = Math.max(t0, b.start);
    const got = t1 > from ? Math.min(b.left, (b.total / TUNING.ripenDays) * (t1 - from)) : 0;
    ripe += got;
    return { ...b, left: b.left - got };
  });
  return { store: p.store, ripe, fields: fields.filter((b) => b.left > 1e-9) };
}

/** Collect the inspiration that has come in. */
export const collect = (p: Purse): Purse => ({ ...p, store: p.store + p.ripe, ripe: 0 });

/** Inspiration coming in per day right now. */
export const ripeningPerDay = (p: Purse) => p.fields.reduce((a, b) => a + b.total / TUNING.ripenDays, 0);

export const unripe = (p: Purse) => p.fields.reduce((a, b) => a + b.left, 0);
