// The outer-loop economy (decisions.md 2026-11-24 entries):
// - Study funds inspiration: each credited task (passed lesson, any review)
//   adds standard minutes × the town's rate to the fields.
// - The rate is INSPIRATION_RATE_SCALE × (1 + Σ over learned units of log(1 + I), I the full interval
//   (days) assigned at the unit's last practice). Under the model's 90% target
//   I equals the unit's stability. The 1 is the town hall, so a new town
//   earns something (prototype choice, see game/README.md).
// - Credited inspiration comes in over one town-wide window (~1 day).
// - The town holds a little under two buildings' worth at the posted
//   price. While it is full, ripening pauses: nothing is lost, and waiting
//   never brings in more inspiration than the study that funded it.
// - Each building's price is posted at the start of the day.
// - Attempting a building's first lesson frees a small share of its price.
// The tunable numbers are below, all marked "tune in playtest" in
// prototype-blockers.md.

import type { Memory } from "./memory";
import { INSPIRATION_RATE_SCALE, TUNING } from "./constants.generated";

// TUNING (ripening window, price, cap, freed share, starting store, the assumed
// study minutes) and INSPIRATION_RATE_SCALE (display scale) are provisional and written by the
// game-constants stage; freedShare = 2 - storeBuildings is derived there.
export { INSPIRATION_RATE_SCALE, TUNING };
export const rateOf = (mem: Memory) => INSPIRATION_RATE_SCALE * (1 + Object.values(mem).reduce((a, m) => a + Math.log1p(m.s), 0));

export type Batch = { total: number; left: number; start: number };
/** store: inspiration to spend. ripe: inspiration come in, waiting to be collected. fields: inspiration still coming in. */
export type Purse = { store: number; ripe: number; fields: Batch[] };

export const priceAt = (rate: number, lessonMin: number) => TUNING.priceLessons * lessonMin * rate;
export const capacity = (price: number) => TUNING.storeBuildings * price;

/** Ripen the fields from t0 to t1 (days) into the ripe pile. The cap bounds store + ripe.
 *  Exact, event by event. */
export function ripen(p: Purse, t0: number, t1: number, cap: number): Purse {
  const fields = p.fields.map((b) => ({ ...b }));
  let held = p.store + p.ripe, t = t0;
  const rate = (b: Batch) => b.total / TUNING.ripenDays;
  while (t < t1 - 1e-12) {
    const active = fields.filter((b) => b.left > 1e-9 && b.start <= t + 1e-12);
    const nextStart = Math.min(t1, ...fields.filter((b) => b.start > t + 1e-12).map((b) => b.start));
    if (!active.length) {
      t = nextStart;
      continue;
    }
    const room = cap - held;
    if (room <= 1e-9) break; // full: ripening waits
    const flow = active.reduce((a, b) => a + rate(b), 0);
    const step = Math.min(nextStart - t, room / flow, ...active.map((b) => b.left / rate(b)));
    for (const b of active) b.left -= rate(b) * step;
    held += flow * step;
    t += step;
  }
  return { store: p.store, ripe: held - p.store, fields: fields.filter((b) => b.left > 1e-9) };
}

/** Collect the inspiration that has come in. */
export const collect = (p: Purse): Purse => ({ ...p, store: p.store + p.ripe, ripe: 0 });

/** Inspiration coming in per day right now (zero while the town holds all it can). */
export const ripeningPerDay = (p: Purse, cap: number) => (p.store + p.ripe >= cap - 1e-6 ? 0 : p.fields.reduce((a, b) => a + b.total / TUNING.ripenDays, 0));

export const unripe = (p: Purse) => p.fields.reduce((a, b) => a + b.left, 0);
