// The outer-loop economy (decisions.md 2026-11-24 entries):
// - Study funds a harvest: each credited task (passed lesson, any review)
//   adds standard minutes × the town's rate to the fields.
// - The rate is COINS × (1 + Σ over learned units of log(1 + I), I the full interval
//   (days) assigned at the unit's last practice). Under the model's 90% target
//   I equals the unit's stability. The 1 is the town hall, so a new town
//   earns something (prototype choice, see game/README.md).
// - The fields ripen into the storehouse over one town-wide window (~1 day).
// - The storehouse holds a little under two buildings' worth at the posted
//   price. While it is full, ripening pauses: nothing is lost, and waiting
//   never makes a harvest larger than the study that funded it.
// - Each building's price is posted at the start of the day.
// - Attempting a building's first lesson frees a small share of its price.
// The tunable numbers are below, all marked "tune in playtest" in
// prototype-blockers.md.

import type { Memory } from "./memory";

export const TUNING = {
  /** Ripening window for each harvest batch, days. */
  ripenDays: 1,
  /** Price = priceLessons × (mean standard lesson minutes) × rate at day start:
   *  one passed lesson's study funds about one building. */
  priceLessons: 1,
  /** The study time the planner assumes for a new player, minutes per day. */
  standardDayMin: 15,
  /** Storehouse capacity in buildings' worth at the posted price (just under two). */
  storeBuildings: 1.92,
  /** Share of the price freed when a construction's first lesson is attempted.
   *  2 − storeBuildings, so a full storehouse covers exactly a second building (theory/13). */
  freedShare: 0.08,
  /** A new town starts with a full storehouse, like any day after a full rest. */
  startBuildings: 1.92,
};

/** Coins per credited study minute at the town hall's base rate (display scale only). */
export const COINS = 10;
export const rateOf = (mem: Memory) => COINS * (1 + Object.values(mem).reduce((a, m) => a + Math.log1p(m.s), 0));

export type Batch = { total: number; left: number; start: number };
/** store: coins to spend. ripe: harvest ripened and waiting to be collected. fields: still ripening. */
export type Purse = { store: number; ripe?: number; fields: Batch[] };

export const priceAt = (rate: number, lessonMin: number) => TUNING.priceLessons * lessonMin * rate;
export const capacity = (price: number) => TUNING.storeBuildings * price;

/** Ripen the fields from t0 to t1 (days) into the ripe pile. The cap bounds store + ripe.
 *  Exact, event by event. */
export function ripen(p: Purse, t0: number, t1: number, cap: number): Purse {
  const fields = p.fields.map((b) => ({ ...b }));
  let held = p.store + (p.ripe ?? 0), t = t0;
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

/** Collect the ripe harvest into the storehouse. */
export const collect = (p: Purse): Purse => ({ ...p, store: p.store + (p.ripe ?? 0), ripe: 0 });

/** Coins ripening per day right now (zero while the storehouse is full). */
export const ripeningPerDay = (p: Purse, cap: number) => (p.store + (p.ripe ?? 0) >= cap - 1e-6 ? 0 : p.fields.reduce((a, b) => a + b.total / TUNING.ripenDays, 0));

export const unripe = (p: Purse) => p.fields.reduce((a, b) => a + b.left, 0);
