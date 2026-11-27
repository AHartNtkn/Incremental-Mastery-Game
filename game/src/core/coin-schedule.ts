// The coin numbers, computed (note 85 Rules S and M; note 88 §1 Rule B′, §4 Prop. 4, §4a and §4b;
// decisions 2026-11-26 "Coin levels per building, priced on the reference path, and puzzle bonuses
// summed" and 2026-11-27 "Coin budget and level factor from the completion, leave-one-out and balance
// rules", as amended: one function per step, taking the reference path as data; Anthony, 2026-11-26
// 23:08: a number that comes from a calculation is implemented as that calculation). Nothing here holds a
// coin value. Every price, gate, the price spacing d, each puzzle's step B̄_p, the budget F_max and the
// level factor k come out of these functions, and where an input has no derivation yet they refuse and
// name it.
//
// Inputs, all data:
// - the reference path: the planner simulator's run of the fastest member of note 11's class over the
//   content with every open puzzle at the curated best, sampled at its daily returns (every δ₋), through
//   one return past completion (t_c + δ₋, note 88 §4a's tail);
// - ℓ_max, the levels per building: a content input (note 88 §4b), like the puzzles;
// δ₋ and δ₊ (= h, the leave-one-out horizon) are the sourced constants COIN_RETURN_DAYS and
// COIN_GATE_LEAD_DAYS.
//
// How the reference path is read (a reading of notes 85 and 88, stated here so a reviewer can check it):
// - Return j is at time j·δ₋. The last return is t_c + δ₋, so t_c is the one before it. `mbar` is the
//   reference's mean amplifier m̄ over [j·δ₋, (j + 1)·δ₋) ("on its path the amplifier is Ψ = m̄"), so a
//   building's base production there is u·k^(ℓ−1)·m̄, its share of base production is k^(ℓ−1) / Σ k^(ℓ'−1),
//   and income is Y = X·F with X the town's base production and F = 1 + Σ B̄_p over the puzzles open then.
//   `L` is L_ref at the return.
// - Each monument holds one puzzle and costs nothing (note 88 §4c, Rule M as amended): it opens, and is
//   bought, at the first return after its puzzle's units are learned (`opens`), and its puzzle opens then.
//   A puzzle without a monument opens at its own return. Only `monumentCheck` prices a monument, to test
//   that pricing it would not lower the budget; the reference then saves for it from its opening (buying
//   only what costs nothing) and opens its puzzle when it buys it.
// - Otherwise at each return the reference buys the cheapest next level of any building, lowest level
//   first, then earliest built, up to ℓ_max.
// - The frontier reaches level ℓ when the reference first buys a level ℓ. That level's price is fixed
//   then, p(ℓ) = d·Y_ref, with Y_ref the income at that moment before the purchase; the reference buys it at
//   the first moment its coins reach that. So every opening is free (Y = 0 before any level 1 exists).
// - The finish is the return at which every building is at ℓ_max. d is the largest value at which the
//   finish is no later than t_c + δ₋ (see `spacing`).
// - Note 88's Φ(k, F) is read with the split of the iterate that gave F: the run at (k, F_j) has
//   B̄_p = a_p⁽ʲ⁾·F_j, with a⁽ʲ⁾ from the run before it (all 0 at F₀ = 1).

import { COIN_BASE_PRODUCTION, COIN_GATE_LEAD_DAYS, COIN_RETURN_DAYS } from "./constants.generated";

/** One daily return of the reference path. */
export type ReferenceReturn = { mbar: number; L: number };

export type ReferencePath = {
  /** The reference's returns from the first lesson to t_c + δ₋, δ₋ apart. */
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
  /** ℓ_max, the levels each building has: authored with the flourishes (note 88 §4b). */
  levels?: number;
};

export type Level = { price: number; gate: number };

export type CoinSchedule = {
  /** Level ℓ is levels[ℓ − 1]; levels.length is ℓ_max. */
  levels: Level[];
  /** The level factor; undefined when only openings are offered. */
  k?: number;
  /** The puzzle budget F_max. */
  budget?: number;
  /** The price spacing d, in days of reference income. */
  spacing?: number;
  /** Each puzzle's full-score step B̄_p = a_p·F_max. */
  bonuses: Record<string, number>;
  /** What the calculation reports beside its result: d above δ₋, k = 1 for a course without puzzles. */
  notes: string[];
  /** Why only the openings are offered: a missing input or a refusal. */
  missing: string[];
};

/** Level 1 alone, which Rule S prices without any input: it is due before any building produces, so
 *  p(1) = d · 0, and at t₁ = 0, before δ₊, so τ(1) = 0. This is what is offered while the schedule cannot run. */
export const openingsOnly = (missing: string[]): CoinSchedule => ({
  levels: [{ price: 0, gate: 0 }],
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
  /** When the reference buys each monument (and its puzzle opens). */
  monumentBought: Record<string, number>;
  returns: RunReturn[];
  /** When every building reached ℓ_max, or Infinity if it did not by the path's end. */
  finish: number;
};

const timeOf = (j: number) => j * COIN_RETURN_DAYS;
/** t_c: the return before the tail's one. */
const completion = (path: ReferencePath) => timeOf(path.returns.length - 1 - 1);

/** A monument priced for `monumentCheck`: at one level's price due at its opening, or at the reference's coins then. */
export type MonumentProbe = { id: string; price: "level" | "coins" };

/** The reference town's purchases along the path at level factor k, puzzle steps `bonus`, price spacing d
 *  and lmax levels per building (Rules S and M), with every monument free unless `probe` prices one.
 *  Refuses a monument the reference would buy after t_c. */
export function referenceRun(path: ReferencePath, k: number, bonus: Record<string, number>, d: number, lmax: number, probe?: MonumentProbe): ReferenceRun {
  if (!(k >= 1)) throw new Refusal(`k must be at least 1 (got ${k})`);
  if (path.returns.length <= 1) throw new Refusal("the reference path needs its returns through t_c + δ₋");
  const order = [...path.buildings].sort((a, b) => a.at - b.at);
  const mons = [...path.monuments].sort((a, b) => a.opens - b.opens);
  const level = new Map<string, number>();
  const prices: number[] = [], times: number[] = [];
  const monumentPrice: Record<string, number> = {}, monumentBought: Record<string, number> = {};
  const returns: RunReturn[] = [];
  let coins = 0, finish = Infinity;
  const weights = () => order.filter((b) => (level.get(b.id) ?? 0) > 0).map((b) => Math.pow(k, (level.get(b.id) ?? 0) - 1));
  for (let j = 0; j < path.returns.length; j++) {
    const t = timeOf(j), mbar = path.returns[j].mbar;
    const open = () => path.puzzles.filter((p) => ("monument" in p ? monumentBought[p.monument] !== undefined : p.opens <= j));
    const base = () => COIN_BASE_PRODUCTION * mbar * weights().reduce((a, w) => a + w, 0);
    const income = () => base() * open().reduce((f, p) => f + (bonus[p.id] ?? 0), 1);
    for (const m of mons) if (m.opens <= j && monumentPrice[m.id] === undefined) monumentPrice[m.id] = m.id !== probe?.id ? 0 : probe.price === "level" ? d * income() : coins;
    for (;;) {
      const saving = mons.find((m) => m.opens <= j && monumentBought[m.id] === undefined);
      if (saving && coins >= monumentPrice[saving.id]) {
        coins -= monumentPrice[saving.id];
        monumentBought[saving.id] = t;
        continue;
      }
      const built = order.filter((b) => b.at <= j && (level.get(b.id) ?? 0) < lmax);
      let best: { id: string; l: number; p: number } | undefined;
      for (const b of built) {
        const l = (level.get(b.id) ?? 0) + 1;
        const p = l <= prices.length ? prices[l - 1] : d * income();
        if (!best || p < best.p || (p === best.p && l < best.l)) best = { id: b.id, l, p };
      }
      if (!best || coins < best.p || (saving && best.p > 0)) break;
      if (best.l > prices.length) { prices.push(best.p); times.push(t); }
      coins -= best.p;
      level.set(best.id, best.l);
    }
    if (finish === Infinity && order.every((b) => b.at <= j && level.get(b.id) === lmax)) finish = t;
    const w = weights(), total = w.reduce((a, x) => a + x, 0);
    const y = income();
    returns.push({ t, income: y, base: base(), puzzles: open().length, coins, shareMax: total > 0 ? Math.max(...w) / total : 0, levels: order.map((b) => level.get(b.id) ?? 0) });
    coins += y * COIN_RETURN_DAYS;
  }
  for (const m of mons) if (!(monumentBought[m.id] <= completion(path))) throw new Refusal(`the reference would buy monument ${m.id} after completion (Rule M refuses it)`);
  return { prices, times, monumentBought, returns, finish };
}

/** Note 88 §4b: the spacing d, the largest at which the reference has bought every level by t_c + δ₋ ("buys
 *  everything by t_c + δ₋", §4a). Finish times move in whole returns, so a d at which the last level falls
 *  exactly on t_c + δ₋ need not exist; the largest d that finishes by then is the one that finishes as late
 *  as the tail allows. Found by bisection to adjacent doubles, in log d (midpoint √(lo·hi)) so that no
 *  literal is needed. Every evaluation's finish must be ordered as its d, or it refuses. Returns d and the
 *  run at d. */
export function spacing(path: ReferencePath, k: number, bonus: Record<string, number>, lmax: number, probe?: MonumentProbe): { d: number; run: ReferenceRun } {
  const end = timeOf(path.returns.length - 1);
  const seen: { d: number; finish: number }[] = [];
  const at = (d: number) => {
    const run = referenceRun(path, k, bonus, d, lmax, probe);
    for (const s of seen) if ((s.d < d && s.finish > run.finish) || (s.d > d && s.finish < run.finish)) throw new Refusal(`the reference's finish is not ordered as d (d = ${s.d} finishes at ${s.finish}, d = ${d} at ${run.finish})`);
    seen.push({ d, finish: run.finish });
    return run;
  };
  const free = at(0);
  if (free.finish > end) throw new Refusal(`even with every level free the reference has not bought every level by t_c + δ₋ = ${end}`);
  let lo = COIN_RETURN_DAYS, loRun = at(lo), hi: number;
  if (loRun.finish <= end) {
    hi = lo + lo;
    while (at(hi).finish <= end) { lo = hi; hi += hi; }
    loRun = at(lo);
  } else {
    hi = lo;
    lo = Number.MIN_VALUE;
    loRun = at(lo);
    if (loRun.finish > end) return { d: 0, run: free };
  }
  for (;;) {
    const mid = Math.sqrt(lo * hi);
    if (mid <= lo || mid >= hi) break;
    const run = at(mid);
    if (run.finish <= end) { lo = mid; loRun = run; } else hi = mid;
  }
  return { d: lo, run: loRun };
}

/** Rule S: p(ℓ) = d·Y_ref(t_ℓ) (fixed in the run), τ(ℓ) = L_ref(t_ℓ − δ₊) (0 when t_ℓ < δ₊). */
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

/** Note 88 §4a (b) with the tail: a_p = (h − δ₋)/(I_p + h), with I_p = ∫ from o_p to t_c of X dt / X_c on the run
 *  and h = δ₊. */
export function leaveOneOut(path: ReferencePath, run: ReferenceRun, opens: Record<string, number>): Record<string, number> {
  const tc = completion(path);
  const Xc = run.returns.find((r) => r.t === tc)!.base;
  const out: Record<string, number> = {};
  for (const [p, o] of Object.entries(opens)) {
    const area = run.returns.filter((r) => r.t >= o && r.t < tc).reduce((a, r) => a + r.base * COIN_RETURN_DAYS, 0);
    const I = Xc > 0 ? area / Xc : 0;
    out[p] = (COIN_GATE_LEAD_DAYS - COIN_RETURN_DAYS) / (I + COIN_GATE_LEAD_DAYS);
  }
  return out;
}

/** The refusal while the puzzles' a_p sum to 1 or more: every puzzle, latest-opening first, with its a_p (note 88 §4a). */
function lateRefusal(a: Record<string, number>, opens: Record<string, number>): Refusal {
  const list = Object.keys(a).sort((p, q) => opens[q] - opens[p]).map((p) => `${p} (opens day ${opens[p]}, a = ${a[p]})`);
  return new Refusal(`the puzzles' leave-one-out shares sum to 1 or more, so no budget meets rule (b); latest-opening first: ${list.join("; ")}`);
}

export type Inner = { F: number; a: Record<string, number>; d: number; run: ReferenceRun; opens: Record<string, number> };

/** Note 88 Prop. 4, inner step: F*(k) by F₀ = 1, F_{j+1} = Φ(k, F_j) = 1/(1 − Σ a_p) with a_p from the run at
 *  (k, F_j), each run at its own spacing d. Settled means F_{j+1} = F_j exactly: an increasing sequence of
 *  doubles stops changing or overflows in finitely many steps, so no tolerance is chosen. Refuses if an
 *  iterate falls or is not finite, or if Σ a_p reaches 1. The returned run is the one at F*. */
export function innerBudget(path: ReferencePath, k: number, lmax: number, probe?: MonumentProbe): Inner {
  let F = 1, bonus: Record<string, number> = {};
  for (;;) {
    const { run } = spacing(path, k, bonus, lmax, probe);
    const opens = puzzleOpenings(path, run);
    const a = leaveOneOut(path, run, opens);
    const sum = Object.values(a).reduce((x, y) => x + y, 0);
    if (sum >= 1) throw lateRefusal(a, opens);
    const next = 1 / (1 - sum);
    if (!Number.isFinite(next) || next < F) throw new Refusal(`at k = ${k} the budget iterates do not rise and settle (${F} then ${next}), so F*(k) is not reached from below`);
    bonus = Object.fromEntries(Object.entries(a).map(([p, x]) => [p, x * next]));
    if (next === F) {
      const at = spacing(path, k, bonus, lmax, probe);
      return { F: next, a, d: at.d, run: at.run, opens: puzzleOpenings(path, at.run) };
    }
    F = next;
  }
}

/** Note 88 §4b, k: k₀ = 1, k_{j+1} = F*(k_j)^(1/(ℓ_max − 1)), until it stops changing. Refuses if the iterates do not
 *  rise, at Rule B′'s ceiling, or where the inner step refuses. A course with no puzzles gives k = 1. */
export function levelFactor(path: ReferencePath, lmax: number, probe?: MonumentProbe): { k: number; inner: Inner } {
  if (!(Number.isInteger(lmax) && lmax > 1)) throw new Refusal(`ℓ_max must be a whole number above 1 (got ${lmax})`);
  let k = 1, inner = innerBudget(path, k, lmax, probe);
  for (;;) {
    const next = Math.pow(inner.F, 1 / (lmax - 1));
    if (!Number.isFinite(next) || next < k) throw new Refusal(`the level-factor iterates do not rise (${k} then ${next})`);
    if (next === k) return { k, inner };
    if (next >= kCeiling(inner.run)) throw new Refusal(`k reached Rule B′'s ceiling ${kCeiling(inner.run)}`);
    k = next;
    inner = innerBudget(path, k, lmax, probe);
  }
}

/** Note 88 §4c's check on free monuments: for each monument, the budget with that monument priced at one
 *  level's price due at its opening, and again at the reference's coins on hand then, must not come out
 *  smaller than the budget F with every monument free. Refuses if either does. */
export function monumentCheck(path: ReferencePath, lmax: number, F: number): void {
  for (const m of path.monuments) for (const price of ["level", "coins"] as const) {
    const priced = levelFactor(path, lmax, { id: m.id, price }).inner.F;
    if (priced < F) throw new Refusal(`pricing monument ${m.id} at ${price === "level" ? "one level's price" : "the reference's coins on hand"} gives a smaller budget (${priced} against ${F} free), so free monuments are not the conservative choice`);
  }
}

/** The schedule from its inputs, or the openings alone with what is missing or why the calculation refused. */
export function coinSchedule(inputs: CoinInputs): CoinSchedule {
  const missing: string[] = [];
  if (!inputs.path) missing.push("the reference path (the planner simulator's run of the fastest member over the content)");
  if (inputs.levels === undefined) missing.push("the number of levels per building (authored with the flourishes, note 88 §4b)");
  if (!inputs.path || inputs.levels === undefined) return openingsOnly(missing);
  try {
    const { k, inner } = levelFactor(inputs.path, inputs.levels);
    const bonuses = Object.fromEntries(Object.entries(inner.a).map(([p, a]) => [p, a * inner.F]));
    const floor = ruleBPrime(inner.run, inner.opens, k);
    const short = Object.keys(floor).filter((p) => bonuses[p] < floor[p]);
    if (short.length) throw new Refusal(`Rule B′ fails at k = ${k}: puzzles ${short.join(", ")} would not be the best upgrade`);
    monumentCheck(inputs.path, inputs.levels, inner.F);
    const notes: string[] = [];
    if (!inputs.path.puzzles.length) notes.push("the course has no puzzles, so k = 1 and levels add no production");
    if (inner.d > COIN_RETURN_DAYS) notes.push(`levels cost d = ${inner.d} days of reference income, more than δ₋, so the reference waits more than a day for some (O1 fails for it; more levels per building would fix it)`);
    return { levels: ruleS(inputs.path, inner.run), k, budget: inner.F, spacing: inner.d, bonuses, notes, missing: [] };
  } catch (e) {
    if (e instanceof Refusal) return openingsOnly([e.message]);
    throw e;
  }
}
