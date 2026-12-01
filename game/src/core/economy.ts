// The outer-loop economy (decisions.md 2026-11-24 entries):
// - Study funds inspiration: each credited task (passed lesson, any review)
//   adds standard minutes × the town's rate to the fields.
// - The rate is INSPIRATION_RATE_SCALE × (1 + Σ over learned units of log(1 + I), I the full interval
//   (days) assigned at the unit's last practice). Under the model's 90% target
//   I equals the unit's stability. The 1 is the town hall, so a new town
//   earns something (prototype choice, see game/README.md).
// - Credited inspiration comes in over one town-wide window (~1 day).
// - Waiting never brings in more inspiration than the study that funded it (the capped
//   harvest). The town's store has no capacity: a cap on it would stop a player who studies
//   more than it holds, and the student may take as many lessons as they want (decision
//   2026-12-01 "The storehouse has no capacity").
// - Each building's price is posted at the start of the day.
// - Attempting a building's first lesson frees a small share of its price.
// The tunable numbers are below, all marked "tune in playtest" in
// prototype-blockers.md.

import type { Memory } from "./memory";
import { INSPIRATION_RATE_SCALE, TUNING } from "./constants.generated";

// TUNING (ripening window, price, freed share, starting store, the assumed study minutes) and
// INSPIRATION_RATE_SCALE (display scale) are provisional and written by the game-constants stage.
export { INSPIRATION_RATE_SCALE, TUNING };
export const rateOf = (mem: Memory) => INSPIRATION_RATE_SCALE * (1 + Object.values(mem).reduce((a, m) => a + Math.log1p(m.s), 0));

export type Batch = { total: number; left: number; start: number };
/** store: inspiration to spend. ripe: inspiration come in, waiting to be collected. fields: inspiration still coming in. */
export type Purse = { store: number; ripe: number; fields: Batch[] };

export const priceAt = (rate: number, lessonMin: number) => TUNING.priceLessons * lessonMin * rate;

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
