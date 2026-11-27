// The coin numbers, computed (note 85 Rules S and M; note 88 §1 Rule B′ and §4 Prop. 4; decisions
// 2026-11-26 "Coin levels per building, priced on the reference path, and puzzle bonuses summed" and
// 2026-11-27 "Coin budget and level factor from the completion, leave-one-out and balance rules": one
// function per step, taking the reference path as data; Anthony, 2026-11-26 23:08: a number that comes
// from a calculation is implemented as that calculation). Nothing here holds a coin value. Every price,
// gate, ℓ_max, puzzle step B̄_p, the budget F_max and the level factor k come out of these functions, and
// where an input has no derivation yet they refuse and name it.
//
// Inputs, all data:
// - the reference path: the planner simulator's run of the fastest member of note 11's class over the
//   content, sampled at its daily returns (every δ₋), with every open puzzle at the curated best;
// - D_j, each monument's size in days of reference income: open (note 88 §2), so nothing is typed for it.
// δ₋ and δ₊ (= h, the leave-one-out horizon) are the sourced constants COIN_RETURN_DAYS and
// COIN_GATE_LEAD_DAYS.
//
// How the reference path is read (a reading of notes 85 and 88, stated here so a reviewer can check it):
// - Return j is at time j·δ₋. `mbar` is the reference's mean amplifier m̄ over [j·δ₋, (j + 1)·δ₋)
//   ("on its path the amplifier is Ψ = m̄"), so a building's base production there is u·k^(ℓ−1)·m̄, its
//   share of base production is k^(ℓ−1) / Σ k^(ℓ'−1), and income is Y = X·F with X the town's base
//   production and F = 1 + Σ B̄_p over the puzzles open then. `L` is L_ref at the return.
// - A puzzle opens at its return, or for a monument's puzzle when the reference buys the monument.
// - At each return, while a monument is open and unbought (in the order they open) the reference saves:
//   it buys only what costs nothing, and the monument when affordable (Rule M). Otherwise it buys the
//   cheapest next level of any building, lowest level first, then earliest built.
// - The frontier reaches level ℓ when the reference first buys a level ℓ. That level's price is fixed
//   then, p(ℓ) = δ₋·Y_ref, with Y_ref the income at that moment before the purchase; the reference buys
//   it at the first moment its coins reach that. So every opening is free (Y = 0 before any level 1
//   exists) and a later opening, once level 1 is priced, costs that same 0 (note 85 §3).
// - t_c is the last return of the path. ℓ_max is the frontier then. X_c is X there.
// - Note 88's Φ(k, F) is read with the split of the iterate that gave F: the run at (k, F_j) has
//   B̄_p = a_p⁽ʲ⁾·F_j, with a⁽ʲ⁾ from the run before it (all 0 at F₀ = 1).

import { COIN_BASE_PRODUCTION, COIN_GATE_LEAD_DAYS, COIN_RETURN_DAYS } from "./constants.generated";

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
  /** Each monument's size D_j in days of reference income (note 88 §2). */
  sizes?: Record<string, number>;
};

export type Level = { price: number; gate: number };

export type CoinSchedule = {
  /** Level ℓ is levels[ℓ − 1]; levels.length is ℓ_max. */
  levels: Level[];
  /** The level factor; undefined when only openings are offered. */
  k?: number;
  /** The puzzle budget F_max. */
  budget?: number;
  /** Rule M's price of each monument. */
  monuments: Record<string, number>;
  /** Each puzzle's full-score step B̄_p = a_p·F_max. */
  bonuses: Record<string, number>;
  /** What the calculation reports beside its result: the log-share gap, k = 1 for a course without puzzles. */
  notes: string[];
  /** Why only the openings are offered: a missing input or a refusal. */
  missing: string[];
};

/** Level 1 alone, which Rule S prices without any input: it is due before any building produces, so
 *  p(1) = δ₋ · 0, and at t₁ = 0, before δ₊, so τ(1) = 0. This is what is offered while the schedule cannot run. */
export const openingsOnly = (missing: string[]): CoinSchedule => ({
  levels: [{ price: 0, gate: 0 }],
  monuments: {},
  bonuses: {},
  notes: [],
  missing,
});

/** A refusal of the calculation, with its reason. */
export class Refusal extends Error {}

/** One return of the reference run, after its purchases. */
export type RunReturn = { t: number; income: number; base: number; puzzles: number; coins: number; shareMax: number; levels: number[] };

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

/** The reference town's purchases along the path at level factor k with puzzle steps `bonus` (Rules S and
 *  M). Refuses a monument the reference would buy after t_c. */
export function referenceRun(path: ReferencePath, k: number, sizes: Record<string, number>, bonus: Record<string, number> = {}): ReferenceRun {
  if (!(k >= 1)) throw new Refusal(`k must be at least 1 (got ${k})`);
  if (path.returns.length === 0) throw new Refusal("the reference path has no returns");
  const order = [...path.buildings].sort((a, b) => a.at - b.at);
  const mons = [...path.monuments].sort((a, b) => a.opens - b.opens);
  for (const m of mons) if (!(sizes[m.id] > 0)) throw new Refusal(`monument ${m.id} has no size D_j`);
  const level = new Map<string, number>();
  const prices: number[] = [], times: number[] = [];
  const monumentPrice: Record<string, number> = {}, monumentBought: Record<string, number> = {};
  const returns: RunReturn[] = [];
  let coins = 0;
  const weights = () => order.filter((b) => (level.get(b.id) ?? 0) > 0).map((b) => Math.pow(k, (level.get(b.id) ?? 0) - 1));
  for (let j = 0; j < path.returns.length; j++) {
    const t = timeOf(j), mbar = path.returns[j].mbar;
    const open = () => path.puzzles.filter((p) => ("monument" in p ? monumentBought[p.monument] !== undefined : p.opens <= j));
    const base = () => COIN_BASE_PRODUCTION * mbar * weights().reduce((a, w) => a + w, 0);
    const income = () => base() * open().reduce((f, p) => f + (bonus[p.id] ?? 0), 1);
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
    returns.push({ t, income: y, base: base(), puzzles: open().length, coins, shareMax: total > 0 ? Math.max(...w) / total : 0, levels: order.map((b) => level.get(b.id) ?? 0) });
    coins += y * COIN_RETURN_DAYS;
  }
  for (const m of mons) if (monumentBought[m.id] === undefined) throw new Refusal(`the reference would buy monument ${m.id} after completion (Rule M refuses it)`);
  return { prices, times, monumentPrice, monumentBought, returns };
}

/** Rule S: p(ℓ) = δ₋·Y_ref(t_ℓ), τ(ℓ) = L_ref(t_ℓ − δ₊) (0 when t_ℓ < δ₊), ℓ_max = the frontier at t_c. */
export function ruleS(path: ReferencePath, run: ReferenceRun): Level[] {
  return run.prices.map((price, i) => {
    const at = run.times[i] - COIN_GATE_LEAD_DAYS;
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
  for (const a of at) if (a.open.length > 1 && a.c * (a.open.length - 1) >= 1) throw new Refusal(`k = ${k} has no finite puzzle budget (Rule B′)`);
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

/** Rule B′'s ceiling on k on a run: 1 + min over t of 1/(s_max(t)·(P(t) − 1)), Infinity where no two puzzles are ever open together. */
export function kCeiling(run: ReferenceRun): number {
  let c = Infinity;
  for (const r of run.returns) if (r.puzzles > 1 && r.shareMax > 0) c = Math.min(c, 1 + 1 / (r.shareMax * (r.puzzles - 1)));
  return c;
}

/** Note 88 §4 (b): a_p = h/(I_p + h), with I_p = ∫ from o_p to t_c of X dt / X_c on the run and h = δ₊. */
export function leaveOneOut(run: ReferenceRun, opens: Record<string, number>): Record<string, number> {
  const last = run.returns[run.returns.length - 1];
  const out: Record<string, number> = {};
  for (const [p, o] of Object.entries(opens)) {
    const area = run.returns.filter((r) => r.t >= o && r.t < last.t).reduce((a, r) => a + r.base * COIN_RETURN_DAYS, 0);
    const I = last.base > 0 ? area / last.base : 0;
    out[p] = COIN_GATE_LEAD_DAYS / (I + COIN_GATE_LEAD_DAYS);
  }
  return out;
}

/** The refusal while the puzzles' a_p sum to 1 or more: every puzzle, latest-opening first, with its a_p (note 88 §4, late puzzles). */
function lateRefusal(a: Record<string, number>, opens: Record<string, number>): Refusal {
  const list = Object.keys(a).sort((p, q) => opens[q] - opens[p]).map((p) => `${p} (opens day ${opens[p]}, a = ${a[p]})`);
  return new Refusal(`the puzzles' leave-one-out shares sum to 1 or more, so no budget meets rule (b); latest-opening first: ${list.join("; ")}`);
}

export type Inner = { F: number; a: Record<string, number>; run: ReferenceRun; opens: Record<string, number> };

/** Note 88 Prop. 4, inner step: F*(k) by F₀ = 1, F_{j+1} = Φ(k, F_j) = 1/(1 − Σ a_p) with a_p from the run at
 *  (k, F_j). Settled means F_{j+1} = F_j exactly: an increasing sequence of doubles stops changing or
 *  overflows in finitely many steps, so no tolerance is chosen. Refuses if an iterate falls or is not
 *  finite, or if Σ a_p reaches 1. The returned run is the one at F*. */
export function innerBudget(path: ReferencePath, k: number, sizes: Record<string, number>): Inner {
  let F = 1, bonus: Record<string, number> = {};
  for (;;) {
    const run = referenceRun(path, k, sizes, bonus);
    const opens = puzzleOpenings(path, run);
    const a = leaveOneOut(run, opens);
    const sum = Object.values(a).reduce((x, y) => x + y, 0);
    if (sum >= 1) throw lateRefusal(a, opens);
    const next = 1 / (1 - sum);
    if (!Number.isFinite(next) || next < F) throw new Refusal(`at k = ${k} the budget iterates do not rise and settle (${F} then ${next}), so F*(k) is not reached from below`);
    bonus = Object.fromEntries(Object.entries(a).map(([p, x]) => [p, x * next]));
    if (next === F) {
      const at = referenceRun(path, k, sizes, bonus);
      return { F: next, a, run: at, opens: puzzleOpenings(path, at) };
    }
    F = next;
  }
}

const lmax = (inner: Inner) => inner.run.prices.length;

export type Outer = { k: number; inner: Inner; gap: number };

/** Note 88 Prop. 4, outer step (as amended 2026-11-27, no grid): the least k with k ≥ g(k) = F*(k)^(1/(ℓ_max(k) − 1)).
 *  From k₀ = 1: at k_j, stop if g(k_j) ≤ k_j (reporting the gap log k_j − log g(k_j)); otherwise move to
 *  min(g(k_j), b), b the least k > k_j where ℓ_max rises, found by bisection to adjacent doubles. Refuses if
 *  F* or ℓ_max falls along the iterates, at Rule B′'s ceiling, or where the inner step refuses. Nothing in it
 *  is a chosen step size. */
export function levelFactor(path: ReferencePath, sizes: Record<string, number>): Outer {
  let k = 1, inner = innerBudget(path, k, sizes);
  for (;;) {
    const L = lmax(inner);
    if (L <= 1 && inner.F > 1) throw new Refusal(`at k = ${k} the reference never buys past level 1, so levels cannot balance the puzzles`);
    const g = L <= 1 ? 1 : Math.pow(inner.F, 1 / (L - 1));
    if (g <= k) return { k, inner, gap: Math.log(k) - Math.log(g) };
    if (k >= kCeiling(inner.run)) throw new Refusal(`k reached Rule B′'s ceiling ${kCeiling(inner.run)} with the levels' log share still below the puzzles'`);
    // min(g, b): if ℓ_max is still L at g, no breakpoint lies below g (ℓ_max is checked never to fall);
    // otherwise b is the least k in (k, g] where ℓ_max exceeds L, by bisection to adjacent doubles.
    let next = g, at = innerBudget(path, g, sizes);
    if (lmax(at) < L) throw new Refusal(`ℓ_max falls from ${L} to ${lmax(at)} between k = ${k} and ${g}`);
    if (lmax(at) > L) {
      let lo = k, hi = g, hiInner = at;
      for (;;) {
        const mid = Math.sqrt(lo * hi);
        if (mid <= lo || mid >= hi) break;
        const m = innerBudget(path, mid, sizes);
        if (lmax(m) < L) throw new Refusal(`ℓ_max falls from ${L} to ${lmax(m)} between k = ${k} and ${mid}`);
        if (lmax(m) > L) { hi = mid; hiInner = m; } else lo = mid;
      }
      next = hi; at = hiInner;
    }
    if (at.F < inner.F) throw new Refusal(`F* falls from ${inner.F} to ${at.F} between k = ${k} and ${next}`);
    k = next; inner = at;
  }
}

/** The schedule from its inputs, or the openings alone with what is missing or why the calculation refused. */
export function coinSchedule(inputs: CoinInputs): CoinSchedule {
  const missing: string[] = [];
  if (!inputs.path) missing.push("the reference path (the planner simulator's run of the fastest member over the content)");
  const mons = inputs.path?.monuments ?? [];
  const unsized = mons.filter((m) => inputs.sizes?.[m.id] === undefined).map((m) => m.id);
  if (unsized.length) missing.push(`the sizes D_j of monuments ${unsized.join(", ")} (note 88 §2)`);
  if (!inputs.path || unsized.length) return openingsOnly(missing);
  try {
    const { k, inner, gap } = levelFactor(inputs.path, inputs.sizes ?? {});
    const bonuses = Object.fromEntries(Object.entries(inner.a).map(([p, a]) => [p, a * inner.F]));
    const floor = ruleBPrime(inner.run, inner.opens, k);
    const short = Object.keys(floor).filter((p) => bonuses[p] < floor[p]);
    if (short.length) throw new Refusal(`Rule B′ fails at k = ${k}: puzzles ${short.join(", ")} would not be the best upgrade`);
    const notes: string[] = [];
    if (!inputs.path.puzzles.length) notes.push("the course has no puzzles, so k = 1 and levels add no production");
    if (gap > 0) notes.push(`ℓ_max's integer jump leaves the levels' log share above the puzzles' by ${gap}`);
    return { levels: ruleS(inputs.path, inner.run), k, budget: inner.F, monuments: inner.run.monumentPrice, bonuses, notes, missing: [] };
  } catch (e) {
    if (e instanceof Refusal) return openingsOnly([e.message]);
    throw e;
  }
}
