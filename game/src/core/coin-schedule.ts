// The coin numbers, computed (note 85 Rules S and M; note 88 §1 Rule B′, §4 Prop. 4, §4a and §4b;
// decisions 2026-11-26 "Coin levels per building, priced on the reference path, and puzzle bonuses
// summed" and 2026-11-27 "Coin budget and level factor from the completion, leave-one-out and balance
// rules", as amended: one function per step, taking the reference path as data; the project lead, 2026-11-26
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
// - Each monument holds one puzzle (note 88 §4c). It opens at the first return after its puzzle's units are
//   learned (`opens`), and its price is fixed then (Rule M″): p_j = C_j, the integral of the reference's base
//   production X over the return after o_j. X is constant over a return on this path (m̄ is the return's
//   mean and levels change only at returns), so C_j = X(o_j)·δ₋. From its opening the reference saves for
//   it (Rule M): it buys nothing that costs coins until it holds p_j, then buys the monument, and the
//   puzzle opens then. A puzzle without a monument opens at its own return.
// - Otherwise at each return the reference buys the cheapest next level of any building, lowest level
//   first, then earliest built, up to ℓ_max.
// - The frontier reaches level ℓ when the reference first buys a level ℓ. That level's price is fixed
//   then, p(ℓ) = d·Y_ref, with Y_ref the income at that moment before the purchase; the reference buys it at
//   the first moment its coins reach that. So every opening is free (Y = 0 before any level 1 exists).
// - The finish is the return at which every building is at ℓ_max. d is the largest value at which the
//   finish is no later than t_c + δ₋ (see `spacing`).
// - The run at budget F splits F − 1 in fixed shares s_p, B̄_p = (F − 1)·s_p, the shares iterated to their
//   fixed point as note 88 §4d states (see `innerBudget`).
// - Prices in what has been bought (the 123–124 answer, Part II §10, rule II.19): a player who has paid for U
//   upgrades (levels 2 … ℓ_max, town-wide) pays θ·g^U·p(ℓ) for level ℓ, with p(ℓ) Rule S's price. θ = (1 + λ)/2,
//   g = 1 + (1 − θ)/(2J), J the reference's paid upgrades, and λ the largest stop ratio of §10.1–10.2 over the
//   traces whose actions must be kept: the reference's, and (rule (b), the specified-policy reading of §10.3)
//   the reference policy's with each puzzle's bonus omitted in turn. Those traces then replay exactly, and no
//   price is above Rule S's (θ·g^U < 1 for U < J, II.20). See `inflation`.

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

/** Rule II.19's factors: level ℓ costs theta·g^U·levels[ℓ − 1].price after U paid upgrades. */
export type Inflation = { theta: number; g: number; lambda: number; J: number };

export type CoinSchedule = {
  /** Level ℓ is levels[ℓ − 1]; levels.length is ℓ_max. Each price is Rule S's, the base b_ℓ of rule II.19. */
  levels: Level[];
  /** Rule II.19's factors; undefined while only the openings are offered (θ·g^U is then 1). */
  inflation?: Inflation;
  /** The level factor; undefined when only openings are offered. */
  k?: number;
  /** The puzzle budget F_max. */
  budget?: number;
  /** The price spacing d, in days of reference income. */
  spacing?: number;
  /** Each puzzle's full-score step B̄_p = a_p·F_max. */
  bonuses: Record<string, number>;
  /** Each monument's price p_j = C_j, fixed at its opening on the reference (note 88 §4c Rule M″). */
  monuments: Record<string, number>;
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
  monuments: {},
  notes: [],
  missing,
});

/** A refusal of the calculation, with its reason. */
export class Refusal extends Error {}

/** One return of the reference run, after its purchases. */
export type RunReturn = { t: number; income: number; base: number; puzzles: number; coins: number; shareMax: number; levels: number[] };

/** A return's end with an open coin item left unbought (the 123–124 answer, §10.1): the paid upgrades U so far,
 *  their Rule S cost S_U(1), the coins left, and what stopped the policy. `level` is the cheapest open level's
 *  Rule S price, when that was unaffordable; `monument` the price of the monument being saved for, when that
 *  was unaffordable. */
export type Stop = { U: number; spent: number; coins: number; level?: number; monument?: number };

/** One purchase of the run: a level ℓ ≥ 1 of building `building`, or a monument, at time t. */
export type Purchase = { t: number; building?: number; level?: number; monument?: string };

export type ReferenceRun = {
  /** p(ℓ) and t_ℓ, by level. */
  prices: number[];
  times: number[];
  /** Every purchase, in order, and every stop with an open item. */
  purchases: Purchase[];
  stops: Stop[];
  /** When the reference buys each monument (and its puzzle opens). */
  monumentBought: Record<string, number>;
  /** Each monument at its opening: its price C_j, the level due then d·Y_ref(o_j), and F_ref(o_j) = Y/X. */
  monumentAt: Record<string, { price: number; level: number; F: number }>;
  returns: RunReturn[];
  /** When every building reached ℓ_max, or Infinity if it did not by the path's end. */
  finish: number;
};

const timeOf = (j: number) => j * COIN_RETURN_DAYS;
/** t_c: the return before the tail's one. */
const completion = (path: ReferencePath) => timeOf(path.returns.length - 1 - 1);


/** The reference town's purchases along the path at level factor k, puzzle steps `bonus`, price spacing d
 *  and lmax levels per building (Rules S and M), each monument priced at its opening by Rule M″.
 *  Refuses a monument the reference would buy after t_c. */
export function referenceRun(path: ReferencePath, k: number, bonus: Record<string, number>, d: number, lmax: number, opts: { quote?: Inflation; lenient?: boolean; fixed?: { prices: number[]; monuments: Record<string, number> } } = {}): ReferenceRun {
  if (!(k >= 1)) throw new Refusal(`k must be at least 1 (got ${k})`);
  if (path.returns.length <= 1) throw new Refusal("the reference path needs its returns through t_c + δ₋");
  const order = [...path.buildings].sort((a, b) => a.at - b.at);
  const mons = [...path.monuments].sort((a, b) => a.opens - b.opens);
  const prices: number[] = [], times: number[] = [];
  const monumentBought: Record<string, number> = {};
  const monumentAt: Record<string, { price: number; level: number; F: number }> = {};
  const returns: RunReturn[] = [];
  const purchases: Purchase[] = [], stops: Stop[] = [];
  let coins = 0, finish = Infinity, U = 0, spent = 0;
  // Under a quote (rule II.19) the U-th paid upgrade costs θ·g^U times its Rule S price; the comparison between
  // open levels is unchanged, since the factor is common to all of them.
  const pay = (b: number) => (opts.quote && b > 0 ? opts.quote.theta * Math.pow(opts.quote.g, U) * b : b);
  // The town by level: waiting[l] holds the built buildings at level l in building order (the order the purchase
  // rule below breaks ties by), count[l] how many buildings are at level l. A purchase takes the first building
  // of a level, so each queue stays in building order. The production weight Σ k^(ℓ−1) is summed by level.
  const waiting: number[][] = Array.from({ length: lmax + 1 }, () => []);
  const levelOf = new Array<number>(order.length).fill(0);
  const head = new Array<number>(lmax + 1).fill(0);
  const count = new Array<number>(lmax + 1).fill(0);
  const weightOf = Array.from({ length: lmax + 1 }, (_, l) => (l > 0 ? Math.pow(k, l - 1) : 0));
  let next = 0, top = 0, W = 0;
  for (let j = 0; j < path.returns.length; j++) {
    const t = timeOf(j), mbar = path.returns[j].mbar;
    while (next < order.length && order[next].at <= j) { waiting[0].push(next++); count[0]++; }
    const open = () => path.puzzles.filter((p) => ("monument" in p ? monumentBought[p.monument] !== undefined : p.opens <= j));
    const base = () => COIN_BASE_PRODUCTION * mbar * W;
    const income = () => base() * open().reduce((f, p) => f + (bonus[p.id] ?? 0), 1);
    for (const m of mons) if (m.opens <= j && monumentAt[m.id] === undefined) {
      const x = base(), y = income();
      monumentAt[m.id] = { price: opts.fixed ? opts.fixed.monuments[m.id] : x * COIN_RETURN_DAYS, level: d * y, F: x > 0 ? y / x : 1 };
    }
    for (;;) {
      const saving = mons.find((m) => m.opens <= j && monumentBought[m.id] === undefined);
      if (saving && coins >= monumentAt[saving.id].price) {
        coins -= monumentAt[saving.id].price;
        monumentBought[saving.id] = t;
        purchases.push({ t, monument: saving.id });
        continue;
      }
      // The cheapest next level among built buildings below ℓ_max, the lower level on a tie, the earlier building
      // within a level. A new level's price d·Y before this purchase is the same for every building.
      let best: { l: number; p: number } | undefined;
      let due: number | undefined;
      for (let l = 1; l <= lmax; l++) {
        if (head[l - 1] >= waiting[l - 1].length) continue;
        const p = opts.fixed ? opts.fixed.prices[l - 1] : l <= prices.length ? prices[l - 1] : (due ??= d * income());
        if (!best || p < best.p) best = { l, p };
      }
      if (!best || coins < pay(best.p) || (saving && best.p > 0)) {
        if (saving && best?.p) stops.push({ U, spent, coins, monument: monumentAt[saving.id].price });
        else if (best) stops.push({ U, spent, coins, level: best.p });
        break;
      }
      if (best.l > prices.length && !opts.fixed) { prices.push(best.p); times.push(t); }
      coins -= pay(best.p);
      if (best.p > 0) { U++; spent += best.p; }
      const i = waiting[best.l - 1][head[best.l - 1]++];
      purchases.push({ t, building: i, level: best.l });
      waiting[best.l].push(i);
      levelOf[i] = best.l;
      count[best.l - 1]--; count[best.l]++;
      top = Math.max(top, best.l);
      W = 0;
      for (let l = 1; l <= lmax; l++) W += count[l] * weightOf[l];
    }
    if (finish === Infinity && count[lmax] === order.length) finish = t;
    const y = income();
    returns.push({ t, income: y, base: base(), puzzles: open().length, coins, shareMax: W > 0 ? weightOf[top] / W : 0, levels: levelOf.slice() });
    coins += y * COIN_RETURN_DAYS;
  }
  if (!opts.lenient) for (const m of mons) if (!(monumentBought[m.id] <= completion(path))) throw new Refusal(`the reference would buy monument ${m.id} after completion (Rule M refuses it)`);
  return { prices, times, purchases, stops, monumentBought, monumentAt, returns, finish };
}

/** Note 88 §4b: the spacing d, the largest at which the reference has bought every level by t_c + δ₋ ("buys
 *  everything by t_c + δ₋", §4a). Finish times move in whole returns, so a d at which the last level falls
 *  exactly on t_c + δ₋ need not exist; the largest d that finishes by then is the one that finishes as late
 *  as the tail allows. Found by bisection to adjacent doubles, in log d (midpoint √(lo·hi)) so that no
 *  literal is needed. Every evaluation's finish must be ordered as its d, or it refuses. Returns d and the
 *  run at d. */
export function spacing(path: ReferencePath, k: number, bonus: Record<string, number>, lmax: number): { d: number; run: ReferenceRun } {
  const end = timeOf(path.returns.length - 1);
  const seen: { d: number; finish: number }[] = [];
  const at = (d: number) => {
    const run = referenceRun(path, k, bonus, d, lmax);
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

/** Note 88 §4d: the least v ≥ 1 with v ≥ T(v). Iterate v₀ = 1, v_{j+1} = T(v_j) until v_j ≥ T(v_j), which brackets
 *  the answer; then bisect the bracket to adjacent doubles (in log v, midpoint √(lo·hi), so no literal) and
 *  return the upper end, the least evaluated v meeting the requirement. Refuses if the iterates neither meet
 *  it nor keep rising, or if the evaluations show more than one change of sign. `jump` is set when T falls
 *  across the final bracket (a step of the returns-based path), with the requirement then met with slack. */
export function leastSufficient(T: (v: number) => number, what: string): { v: number; jump: boolean } {
  const evals: { v: number; ok: boolean }[] = [];
  const meets = (v: number) => { const ok = v >= T(v); evals.push({ v, ok }); return ok; };
  let lo = 1;
  if (meets(lo)) return { v: lo, jump: false };
  let hi = T(lo);
  for (;;) {
    if (!(Number.isFinite(hi) && hi > lo)) throw new Refusal(`the ${what} iterates neither meet the requirement nor keep rising (${lo} then ${hi})`);
    if (meets(hi)) break;
    const next = T(hi);
    lo = hi; hi = next;
  }
  for (;;) {
    const mid = Math.sqrt(lo * hi);
    if (mid <= lo || mid >= hi) break;
    if (meets(mid)) hi = mid; else lo = mid;
  }
  const sorted = [...evals].sort((x, y) => x.v - y.v);
  let changes = 0;
  for (let i = 1; i < sorted.length; i++) if (sorted[i].ok !== sorted[i - 1].ok) changes++;
  if (changes > 1 || sorted.some((e, i) => e.ok && sorted.slice(i + 1).some((f) => !f.ok))) throw new Refusal(`the ${what} requirement changes sign more than once among the evaluated values, so the least sufficient value is not bracketed`);
  return { v: hi, jump: T(lo) > hi };
}

export type Inner = { F: number; a: Record<string, number>; shares: Record<string, number>; d: number; run: ReferenceRun; opens: Record<string, number>; jump: boolean };

const total = (x: Record<string, number>) => Object.values(x).reduce((u, v) => u + v, 0);
const sharesOf = (a: Record<string, number>) => { const t = total(a); return Object.fromEntries(Object.entries(a).map(([p, x]) => [p, x / t])); };

/** The run with puzzle steps `bonus` at its spacing d, and the leave-one-out a_p on it; refuses when Σ a_p reaches 1 (§4a). */
function aAt(path: ReferencePath, k: number, lmax: number, bonus: Record<string, number>) {
  const { d, run } = spacing(path, k, bonus, lmax);
  const opens = puzzleOpenings(path, run);
  const a = leaveOneOut(path, run, opens);
  if (total(a) >= 1) throw lateRefusal(a, opens);
  return { d, run, opens, a };
}

/** The run at budget F with the steps B̄_p = (F − 1)·s_p (note 88 §4d), and the inner map there,
 *  T(F) = max_p 1/(1 − a_p(F)/s_p) with a_p on F's own path (1 with no puzzles). Refuses when Σ a_p reaches 1
 *  (§4a) or when some a_p(F) reaches its share s_p (§4d). */
function runAt(path: ReferencePath, k: number, lmax: number, F: number, shares: Record<string, number>) {
  const { d, run, opens, a } = aAt(path, k, lmax, Object.fromEntries(Object.entries(shares).map(([p, x]) => [p, x * (F - 1)])));
  let phi = 1;
  for (const p of Object.keys(a)) {
    if (!(a[p] < shares[p])) throw new Refusal(`puzzle ${p}'s leave-one-out share a = ${a[p]} at F = ${F} reaches its split share s = ${shares[p]}, so no budget gives it (b) under that split`);
    phi = Math.max(phi, 1 / (1 - a[p] / shares[p]));
  }
  return { d, run, opens, a, phi };
}

/** Note 88 §4d, inner step: F*(k), the least F ≥ 1 with F ≥ T(F), with the shares iterated to their fixed
 *  point: s⁰ from the run with no bonus, then s^{i+1} = a(F_i)/Σ a(F_i) on F_i's path, until the shares
 *  are exactly unchanged. Refuses if a share vector recurs without settling (a cycle), naming each. */
export function innerBudget(path: ReferencePath, k: number, lmax: number): Inner {
  let shares = sharesOf(aAt(path, k, lmax, {}).a);
  const seen: { shares: Record<string, number>; F: number }[] = [];
  for (;;) {
    const s = shares;
    const { v: F, jump } = leastSufficient((F) => runAt(path, k, lmax, F, s).phi, `budget (k = ${k})`);
    const at = runAt(path, k, lmax, F, s);
    const next = sharesOf(at.a);
    if (Object.keys(s).every((p) => next[p] === s[p])) return { F, a: at.a, shares: s, d: at.d, run: at.run, opens: at.opens, jump };
    seen.push({ shares: s, F });
    if (seen.some((e) => Object.keys(next).every((p) => e.shares[p] === next[p]))) {
      throw new Refusal(`the puzzle shares cycle without settling at k = ${k}: ${seen.map((e) => `${JSON.stringify(e.shares)} (F = ${e.F})`).join("; ")}`);
    }
    shares = next;
  }
}

/** Note 88 §4c Rule M″ on the schedule's own run: each monument's price must exceed the level due at its
 *  opening, d·Y_ref(o_j) < C_j, and the reference must buy it by o_j + δ₋. Refuses otherwise, naming the
 *  monument (and d and F_ref(o_j) for the first). */
export function monumentRefusal(path: ReferencePath, run: ReferenceRun, d: number): void {
  for (const m of path.monuments) {
    const at = run.monumentAt[m.id];
    if (!(at.level < at.price)) throw new Refusal(`monument ${m.id}: the level due at its opening costs d·Y_ref = ${at.level}, at least its price C = ${at.price} (d = ${d}, F_ref = ${at.F}), so no price is both more than a level and one session's coins; more levels per building would lower d`);
    if (!(run.monumentBought[m.id] <= timeOf(m.opens) + COIN_RETURN_DAYS)) throw new Refusal(`monument ${m.id} opens at day ${timeOf(m.opens)} but the reference buys it at day ${run.monumentBought[m.id]}, after one return (Rule M″)`);
  }
}

/** Note 88 §4d, outer step: the least k ≥ 1 with k ≥ F*(k)^(1/(ℓ_max − 1)). Refuses at Rule B′'s ceiling and where
 *  the inner step refuses. A course with no puzzles gives k = 1. */
export function levelFactor(path: ReferencePath, lmax: number): { k: number; inner: Inner; jump: boolean } {
  if (!(Number.isInteger(lmax) && lmax > 1)) throw new Refusal(`ℓ_max must be a whole number above 1 (got ${lmax})`);
  const T = (k: number) => {
    const inner = innerBudget(path, k, lmax);
    if (k >= kCeiling(inner.run)) throw new Refusal(`k reached Rule B′'s ceiling ${kCeiling(inner.run)}`);
    return Math.pow(inner.F, 1 / (lmax - 1));
  };
  const { v: k, jump } = leastSufficient(T, "level-factor");
  return { k, inner: innerBudget(path, k, lmax), jump };
}

/** §10.2's stop ratio: the least θ above which the stop stays a stop when every paid level costs at least θ times
 *  its Rule S price. At an unaffordable level b: (coins + S)/(S + b) (II.14). At an unaffordable monument p_m, whose
 *  price rule II.19 does not touch: the levels' saving must stay below what would make it affordable, θ·S > coins + S − p_m. */
const stopRatio = (s: Stop) =>
  s.level !== undefined ? (s.coins + s.spent) / (s.spent + s.level) : s.spent > 0 ? Math.max(0, (s.coins + s.spent - s.monument!) / s.spent) : 0;

const sameActions = (a: ReferenceRun, b: ReferenceRun) =>
  a.purchases.length === b.purchases.length && a.purchases.every((p, i) => {
    const q = b.purchases[i];
    return p.t === q.t && p.building === q.building && p.level === q.level && p.monument === q.monument;
  });

/** Rule II.19 (the 123–124 answer, §10.4) on the schedule's run: θ = (1 + λ)/2 and g = 1 + (1 − θ)/(2J), with λ the
 *  largest stop ratio over the reference's trace and, for rule (b) read as the specified policy (§10.3), its traces
 *  with each puzzle's bonus omitted in turn, and J the reference's paid upgrades. Replays every one of those traces
 *  under the quote and refuses if any action or time differs (the theorem says none can). */
export function inflation(path: ReferencePath, run: ReferenceRun, k: number, bonus: Record<string, number>, d: number, lmax: number): Inflation {
  // The omitted-puzzle traces buy at the schedule's prices, fixed on the reference (Rule S, Rule M″), not at prices
  // recomputed from their own income.
  const fixed = { prices: run.prices, monuments: Object.fromEntries(Object.entries(run.monumentAt).map(([m, a]) => [m, a.price])) };
  const omitted = Object.keys(bonus).map((p) => ({ p, b: { ...bonus, [p]: 0 } }));
  const traces = [{ p: undefined as string | undefined, b: bonus, run }, ...omitted.map((o) => ({ ...o, run: referenceRun(path, k, o.b, d, lmax, { lenient: true, fixed }) }))];
  const lambda = traces.reduce((l, x) => x.run.stops.reduce((m, s) => Math.max(m, stopRatio(s)), l), 0);
  if (!(lambda < 1)) throw new Refusal(`a reference stop has ratio ${lambda} ≥ 1, so Rule S did not stop there (rule II.14)`);
  const J = run.purchases.filter((x) => x.level !== undefined && x.level > 1).length;
  const theta = (1 + lambda) / 2;
  const g = J > 0 ? 1 + (1 - theta) / (J + J) : 1;
  const quote = { theta, g, lambda, J };
  for (const x of traces) {
    const again = referenceRun(path, k, x.b, d, lmax, { quote, lenient: true, fixed });
    if (!sameActions(x.run, again)) throw new Refusal(`rule II.19 does not replay the reference${x.p ? ` with puzzle ${x.p} omitted` : ""} (θ = ${theta}, g = ${g})`);
  }
  return quote;
}

/** The schedule from its inputs, or the openings alone with what is missing or why the calculation refused. */
export function coinSchedule(inputs: CoinInputs): CoinSchedule {
  const missing: string[] = [];
  if (!inputs.path) missing.push("the reference path (the planner simulator's run of the fastest member over the content)");
  if (inputs.levels === undefined) missing.push("the number of levels per building (authored with the flourishes, note 88 §4b)");
  if (!inputs.path || inputs.levels === undefined) return openingsOnly(missing);
  try {
    const { k, inner, jump } = levelFactor(inputs.path, inputs.levels);
    monumentRefusal(inputs.path, inner.run, inner.d);
    // §4d: B̄_p = (F − 1)·s_p, the split at its fixed point; at a jump the slack is left where the split puts it.
    const bonuses = Object.fromEntries(Object.entries(inner.shares).map(([p, x]) => [p, (inner.F - 1) * x]));
    const floor = ruleBPrime(inner.run, inner.opens, k);
    const short = Object.keys(floor).filter((p) => bonuses[p] < floor[p]);
    if (short.length) throw new Refusal(`Rule B′ fails at k = ${k}: puzzles ${short.join(", ")} would not be the best upgrade`);
    const notes: string[] = [];
    if (inner.jump) notes.push(`the budget lands on a step of the path: F* = ${inner.F} meets rule (b) with slack, left where the split puts it`);
    if (jump) notes.push(`k lands on a step of the path: k = ${k} gives the levels a log share above the puzzles'`);
    if (!inputs.path.puzzles.length) notes.push("the course has no puzzles, so k = 1 and levels add no production");
    if (inner.d > COIN_RETURN_DAYS) notes.push(`levels cost d = ${inner.d} days of reference income, more than δ₋, so the reference waits more than a day for some (O1 fails for it; more levels per building would fix it)`);
    const monuments = Object.fromEntries(inputs.path.monuments.map((m) => [m.id, inner.run.monumentAt[m.id].price]));
    const quote = inflation(inputs.path, inner.run, k, bonuses, inner.d, inputs.levels);
    return { levels: ruleS(inputs.path, inner.run), inflation: quote, k, budget: inner.F, spacing: inner.d, bonuses, monuments, notes, missing: [] };
  } catch (e) {
    if (e instanceof Refusal) return openingsOnly([e.message]);
    throw e;
  }
}
