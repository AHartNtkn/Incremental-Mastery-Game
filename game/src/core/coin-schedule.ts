// The coin numbers, computed (note 85 Rules S and M, note 88 Rule B′; decision 2026-11-26 "Coin levels
// per building, priced on the reference path, and puzzle bonuses summed", as amended: one function per
// rule, taking the reference path as data; Anthony, 2026-11-26 23:08: a number that comes from a
// calculation is implemented as that calculation). Nothing here holds a coin value. Every price, gate,
// ℓ_max and puzzle-step floor comes out of these functions from their inputs, and where an input has no
// derivation yet they refuse and name it.
//
// Inputs, all data:
// - the reference path: the planner simulator's pointwise lower envelope over note 11's class, with the
//   fastest member's clock and L (note 85 §2), sampled at the reference's daily returns (every δ₋);
// - k, the level factor, D_j, each monument's size in days of reference income, and δ₊, the gate lead:
//   open in note 88 §2, so no value is typed for any of them.
//
// How the reference path is read (a reading of note 85, stated here so a reviewer can check it):
// - Return j is at time j·δ₋. `mbar` is the reference's mean amplifier m̄ over [j·δ₋, (j + 1)·δ₋)
//   ("on its path the amplifier is Ψ = m̄"), so a building's production there is u·k^(ℓ−1)·m̄ and its
//   share of base production is k^(ℓ−1) / Σ k^(ℓ'−1). `L` is L_ref at the return.
// - At each return the reference spends with F = 1. While a monument is open and unbought (in the order
//   they open) it saves: it buys only what costs nothing, and the monument when affordable (Rule M).
//   Otherwise it buys the cheapest next level of any building, lowest level first, then earliest built.
// - The frontier reaches level ℓ when the reference first buys a level ℓ. That level's price is fixed
//   then, p(ℓ) = δ₋·Y_ref, with Y_ref the income at that moment before the purchase; the reference buys
//   it at the first moment its coins reach that. So every opening is free (Y = 0 before any level 1
//   exists) and a later opening, once level 1 is priced, costs that same 0 (note 85 §3).
// - t_c is the last return of the path. ℓ_max is the frontier then.

import { COIN_BASE_PRODUCTION, COIN_RETURN_DAYS } from "./constants.generated";

/** One daily return of the reference path. */
export type ReferenceReturn = { mbar: number; L: number };

export type ReferencePath = {
  /** The reference's returns from the first lesson to completion t_c, δ₋ apart. */
  returns: ReferenceReturn[];
  /** Each building and the return at which the reference builds it. */
  buildings: { id: string; at: number }[];
  /** Each monument and the return at which its units are learned on the reference path (note 76 §4 item 6). */
  monuments: { id: string; opens: number }[];
  /** Each puzzle: the return at which its units are learned, or the monument it belongs to (open from that monument's purchase). */
  puzzles: ({ id: string; opens: number } | { id: string; monument: string })[];
};

/** What the schedule needs and the derivation that owns each input. */
export type CoinInputs = {
  /** The planner simulator's reference path over the content. */
  path?: ReferencePath;
  /** The level factor k (note 88 §2). */
  k?: number;
  /** Each monument's size D_j in days of reference income (note 88 §2). */
  sizes?: Record<string, number>;
  /** δ₊, how far ahead of the reference each level's knowledge gate opens, in days (note 88 §2 item 4). */
  gateLead?: number;
};

export type Level = { price: number; gate: number };

export type CoinSchedule = {
  /** Level ℓ is levels[ℓ − 1]; levels.length is ℓ_max. */
  levels: Level[];
  /** The level factor; undefined when only openings are offered. */
  k?: number;
  /** Rule M's price of each monument. */
  monuments: Record<string, number>;
  /** Rule B′'s floor on each puzzle's full-score step B̄_p: the least that keeps it the best upgrade.
   *  How far above it B̄_p sits is not determined (note 88 §1, decision as amended). */
  bonusFloor: Record<string, number>;
  /** The inputs that are missing, when the schedule is only the openings. */
  missing: string[];
};

/** Level 1 alone, which Rule S prices without any input: it is due before any building produces, so
 *  p(1) = δ₋ · 0, and at t₁ = 0, before any positive δ₊, so τ(1) = 0. This is what is offered while the schedule cannot run. */
export const openingsOnly = (missing: string[]): CoinSchedule => ({
  levels: [{ price: 0, gate: 0 }],
  monuments: {},
  bonusFloor: {},
  missing,
});

/** One return of the reference run, after its purchases. */
export type RunReturn = { t: number; income: number; coins: number; shareMax: number; levels: number[] };

export type ReferenceRun = {
  /** p(ℓ) and t_ℓ, by level. */
  prices: number[];
  times: number[];
  /** Each monument's price and the time the reference buys it. */
  monumentPrice: Record<string, number>;
  monumentBought: Record<string, number>;
  returns: RunReturn[];
};

const timeOf = (j: number) => j * COIN_RETURN_DAYS;

/** The reference town's purchases along the path at level factor k (Rules S and M). Refuses a monument
 *  the reference would buy after t_c, and a path that is not in order. */
export function referenceRun(path: ReferencePath, k: number, sizes: Record<string, number>): ReferenceRun {
  if (!(k > 1)) throw new Error(`k must exceed 1 (got ${k})`);
  if (path.returns.length === 0) throw new Error("the reference path has no returns");
  const order = [...path.buildings].sort((a, b) => a.at - b.at);
  const mons = [...path.monuments].sort((a, b) => a.opens - b.opens);
  for (const m of mons) if (!(sizes[m.id] > 0)) throw new Error(`monument ${m.id} has no size D_j`);
  const level = new Map<string, number>();
  const prices: number[] = [], times: number[] = [];
  const monumentPrice: Record<string, number> = {}, monumentBought: Record<string, number> = {};
  const returns: RunReturn[] = [];
  let coins = 0;
  const weights = () => order.filter((b) => (level.get(b.id) ?? 0) > 0).map((b) => Math.pow(k, (level.get(b.id) ?? 0) - 1));
  for (let j = 0; j < path.returns.length; j++) {
    const t = timeOf(j), mbar = path.returns[j].mbar;
    const income = () => COIN_BASE_PRODUCTION * mbar * weights().reduce((a, w) => a + w, 0);
    for (const m of mons) if (m.opens <= j && monumentPrice[m.id] === undefined) monumentPrice[m.id] = sizes[m.id] * income();
    for (;;) {
      const saving = mons.find((m) => m.opens <= j && monumentBought[m.id] === undefined);
      if (saving && coins >= monumentPrice[saving.id]) {
        coins -= monumentPrice[saving.id];
        monumentBought[saving.id] = t;
        continue;
      }
      const built = order.filter((b) => b.at <= j);
      let best: { id: string; l: number; p: number } | undefined;
      for (const b of built) {
        const l = (level.get(b.id) ?? 0) + 1;
        const p = l <= prices.length ? prices[l - 1] : COIN_RETURN_DAYS * income();
        if (!best || p < best.p || (p === best.p && l < best.l)) best = { id: b.id, l, p };
      }
      if (!best || coins < best.p || (saving && best.p > 0)) break;
      if (best.l > prices.length) { prices.push(best.p); times.push(t); }
      coins -= best.p;
      level.set(best.id, best.l);
    }
    const w = weights(), total = w.reduce((a, x) => a + x, 0);
    const y = income();
    returns.push({ t, income: y, coins, shareMax: total > 0 ? Math.max(...w) / total : 0, levels: order.map((b) => level.get(b.id) ?? 0) });
    coins += y * COIN_RETURN_DAYS;
  }
  for (const m of mons) if (monumentBought[m.id] === undefined) throw new Error(`the reference would buy monument ${m.id} after completion (Rule M refuses it)`);
  return { prices, times, monumentPrice, monumentBought, returns };
}

/** Rule S: p(ℓ) = δ₋·Y_ref(t_ℓ), τ(ℓ) = L_ref(t_ℓ − δ₊) (0 when t_ℓ < δ₊), ℓ_max = the frontier at t_c. */
export function ruleS(path: ReferencePath, run: ReferenceRun, gateLead: number): Level[] {
  if (!(gateLead > 0)) throw new Error(`the gate lead δ₊ must be positive (got ${gateLead})`);
  return run.prices.map((price, i) => {
    const at = run.times[i] - gateLead;
    if (at < 0) return { price, gate: 0 };
    let j = 0;
    while (j + 1 < path.returns.length && timeOf(j + 1) <= at) j++;
    return { price, gate: path.returns[j].L };
  });
}

/** When each puzzle opens on the reference run. */
export function puzzleOpenings(path: ReferencePath, run: ReferenceRun): Record<string, number> {
  const out: Record<string, number> = {};
  for (const p of path.puzzles) out[p.id] = "monument" in p ? run.monumentBought[p.monument] : timeOf(p.opens);
  return out;
}

/** Note 88 Rule B′, the floor on the puzzle steps: the least B̄ with B̄_p ≥ c(t)·(1 + Σ_{q≠p open at t} B̄_q) at every return t and every p
 *  open at t, c(t) = (k − 1)·s_max(t), by fixed-point iteration from 0. Refuses k when no finite B̄
 *  exists, which is when c(t)·(P(t) − 1) ≥ 1 at some t. */
export function ruleBPrime(run: ReferenceRun, opens: Record<string, number>, k: number): Record<string, number> {
  const ids = Object.keys(opens);
  const at = run.returns.map((r) => ({ c: (k - 1) * r.shareMax, open: ids.filter((p) => opens[p] <= r.t) }));
  for (const a of at) if (a.open.length > 1 && a.c * (a.open.length - 1) >= 1) throw new Error(`k = ${k} has no finite puzzle budget (Rule B′)`);
  let b: Record<string, number> = Object.fromEntries(ids.map((p) => [p, 0]));
  for (;;) {
    const next: Record<string, number> = Object.fromEntries(ids.map((p) => [p, 0]));
    // Each sum is taken over the others directly, so the map stays monotone in floating point and the
    // nondecreasing sequence from 0 reaches its fixed point exactly.
    for (const { c, open } of at) for (const p of open) next[p] = Math.max(next[p], c * (1 + open.reduce((s, q) => (q === p ? s : s + b[q]), 0)));
    if (ids.every((p) => next[p] === b[p])) return next;
    b = next;
  }
}

/** The schedule from its inputs, or the openings alone with the inputs that are missing. */
export function coinSchedule(inputs: CoinInputs): CoinSchedule {
  const missing: string[] = [];
  if (!inputs.path) missing.push("the reference path (the planner simulator's run of note 11's class over the content)");
  if (inputs.k === undefined) missing.push("the level factor k (note 88 §2)");
  if (inputs.gateLead === undefined) missing.push("the gate lead δ₊ (note 88 §2 item 4)");
  const mons = inputs.path?.monuments ?? [];
  const unsized = mons.filter((m) => inputs.sizes?.[m.id] === undefined).map((m) => m.id);
  if (unsized.length) missing.push(`the sizes D_j of monuments ${unsized.join(", ")} (note 88 §2)`);
  if (!inputs.path || inputs.k === undefined || inputs.gateLead === undefined || unsized.length) return openingsOnly(missing);
  const run = referenceRun(inputs.path, inputs.k, inputs.sizes ?? {});
  return {
    levels: ruleS(inputs.path, run, inputs.gateLead),
    k: inputs.k,
    monuments: run.monumentPrice,
    bonusFloor: ruleBPrime(run, puzzleOpenings(inputs.path, run), inputs.k),
    missing: [],
  };
}
