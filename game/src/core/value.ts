// Terminal values and lesson scores from the resolution of problem 41
// (docs/theory/archive/41-learned-unit-value-resolution.md), on the planner's daily
// clock (§1: a day's batch exercises each covered unit once and its updates
// are fresh the next morning).
//
// - U(x), equation (7): an upper bound on the optimal value from state x.
// - L(x), equation (8) and perpetual rest: lower bounds from feasible
//   policies (repeat a review basket daily, attempt one target until it
//   passes, then review it daily).
// - The rollout scores its prefix with discounted daily integrals and ends
//   with V = (L + U) / 2. Equation (9) is for full discounted search;
//   §4 gives the additional terms for restricted, sampled rollouts.
// - Lesson offers (§5): each frontier lesson gets an interval [l_v, u_v] for
//   its score q_v; the k offers are the k best by interval midpoint.
//
// DELTA is PROVISIONAL: chosen, not derived, so that its mean horizon 1/δ
// equals the 180-day evaluation length of note 10. Note 46 makes the
// objective gain, then bias (Blackwell), so δ is only a computational device;
// note 48's resolution rules out an all-state safe discount. The day log
// records the course guarantees of note 49. In regime H the rollout instead
// sums undiscounted days (rDayFlat) and scores its leaf with note 49's prefix
// midpoint (prefix.ts), whose ratios meet the factor-of-ten target (decision
// 2026-11-26 "Problem 49 answered"). In regime L (every lesson fits, below the
// hold budget) the rollout sums undiscounted days and scores its leaf with the
// basket rule's relative value (relative-value.ts, note 75). The discount stays
// only below B_lesson.

import { RHO, S0, S_MAX, recall, sLapse, sSuccess } from "./memory";
import { frontier, nodeLearned, readiness, type Model, type SimState } from "./planner";
import { CELLS, DELTA } from "./constants.generated";

export { DELTA };
export const BETA = Math.exp(-DELTA);
const B_DAY = (1 - BETA) / DELTA; // discount mass of one day
const Z = (BETA * RHO) / (1 - BETA * (1 - RHO));

/** The midpoint of cell c, in cell widths from the start (the midpoint rule). */
export const cellMid = (c: number) => c + 0.5;

/** ∫_{t0}^{t1} e^{-δt} f(t) dt by equal discount-mass cells (midpoint rule); t1 may be Infinity. */
export function discInt(f: (t: number) => number, t0: number, t1: number, cells = CELLS): number {
  const w0 = Math.exp(-DELTA * t0), w1 = t1 === Infinity ? 0 : Math.exp(-DELTA * t1);
  const dw = (w0 - w1) / cells;
  let s = 0;
  for (let c = 0; c < cells; c++) s += f(-Math.log(w0 - cellMid(c) * dw) / DELTA);
  return (s * dw) / DELTA;
}

const H_CACHE = new Map<number, number>();
/** H_k = h_k / (1 - β): the most a node with k units can earn from a fresh state, even with free daily resets at the cap (§1). */
export function Hk(k: number): number {
  if (!H_CACHE.has(k)) H_CACHE.set(k, discInt((s) => Math.pow(recall(S_MAX, s), k), 0, 1) / (1 - BETA));
  return H_CACHE.get(k)!;
}

/** ∫_0^j e^{-δt} ∏_{u∈K(i)} r_u(age + t) dt for a learned node. */
function nodeInt(m: Model, st: SimState, i: number, j: number): number {
  const K = m.K[i];
  return discInt((t) => {
    let p = 1;
    for (const u of K) p *= recall(st.s[u], st.t - st.last[u] + t);
    return p;
  }, 0, j);
}

/** r_day(x): the coming day's reward, Σ over learned nodes of I_m(1). */
export function rDay(m: Model, st: SimState): number {
  let v = 0;
  for (let i = 0; i < m.N; i++) if (nodeLearned(m, st, i)) v += nodeInt(m, st, i, 1);
  return v;
}

/** One node's node-days over one day, undiscounted: ∫_0^1 ∏_{u∈K} r_u(age_u + t) dt by the midpoint
 *  rule with CELLS cells, for its units' stabilities `s` and ages `age` at the day's start. The one
 *  implementation of the daily node integral: the planner's rDayFlat and the town's collected
 *  node-days (coins.ts, note 76 §3) both call it. */
export function nodeDayFlat(s: number[], age: number[], cells = CELLS): number {
  let v = 0;
  for (let c = 0; c < cells; c++) {
    let p = 1;
    for (let k = 0; k < s.length; k++) p *= recall(s[k], age[k] + cellMid(c) / cells);
    v += p / cells;
  }
  return v;
}

/** The coming day's reward without discount: Σ over learned nodes of ∫_0^1 ∏_{u∈K} r_u(age + t) dt (nodeDayFlat). */
export function rDayFlat(m: Model, st: SimState, cells = CELLS): number {
  let v = 0;
  for (let i = 0; i < m.N; i++) {
    if (!nodeLearned(m, st, i)) continue;
    v += nodeDayFlat(m.K[i].map((u) => st.s[u]), m.K[i].map((u) => st.t - st.last[u]), cells);
  }
  return v;
}

/** Longest chain of unfinished nodes ending at each node (∞ if it or an unfinished predecessor cannot be afforded). */
function chainDepth(m: Model, st: SimState, budget: number): number[] {
  const d = new Array<number>(m.N).fill(0);
  const done = new Array<boolean>(m.N).fill(false);
  const visit = (i: number): number => {
    if (done[i]) return d[i];
    let best = 0;
    for (const p of m.PRE[i]) if (!nodeLearned(m, st, p)) best = Math.max(best, visit(p));
    d[i] = m.lessonMin[i] > budget ? Infinity : best + 1;
    done[i] = true;
    return d[i];
  };
  for (let i = 0; i < m.N; i++) if (!nodeLearned(m, st, i)) visit(i);
  return d;
}

/** Equation (7). */
export function upperValue(m: Model, st: SimState, budget: number): number {
  const d = chainDepth(m, st, budget);
  let v = rDay(m, st);
  for (let i = 0; i < m.N; i++) {
    if (nodeLearned(m, st, i)) v += BETA * Hk(m.K[i].length);
    else if (d[i] !== Infinity) v += Math.pow(Z, d[i]) * Hk(m.K[i].length);
  }
  return v;
}

/** Perpetual rest: Σ over learned nodes of I_m(∞). */
export function restValue(m: Model, st: SimState): number {
  let v = 0;
  for (let i = 0; i < m.N; i++) if (nodeLearned(m, st, i)) v += nodeInt(m, st, i, Infinity);
  return v;
}

/** Equation (8): repeat review basket `basket` daily and attempt `target` (or none) daily until it passes, then review it daily. */
export function basketValue(m: Model, st: SimState, basket: number[], target: number | null): number {
  const E = new Map<number, number>(); // unit -> s_u = min(S+, S-) at today's recall
  const addUnit = (u: number) => {
    if (!st.learned[u] || E.has(u)) return;
    const r = recall(st.s[u], st.t - st.last[u]);
    E.set(u, Math.min(sSuccess(st.s[u], r), Math.min(st.s[u], sLapse(st.s[u], r))));
  };
  for (const i of basket) for (const u of m.K[i]) addUnit(u);
  if (target !== null) for (const u of m.OLD[target]) addUnit(u);
  let v = rDay(m, st);
  for (let i = 0; i < m.N; i++) {
    if (!nodeLearned(m, st, i)) continue;
    let fresh = 1;
    const rest: number[] = [];
    for (const u of m.K[i]) {
      const s = E.get(u);
      if (s !== undefined) fresh *= recall(s, 1);
      else rest.push(u);
    }
    v += discInt((t) => {
      let p = fresh;
      for (const u of rest) p *= recall(st.s[u], st.t - st.last[u] + t);
      return p;
    }, 1, Infinity);
  }
  if (target !== null) {
    let h = recall(S0, 1);
    for (const u of m.OLD[target]) h *= recall(E.get(u)!, 1);
    const p = readiness(m, target, st.R());
    v += B_DAY * h * (BETA / (1 - BETA) - (BETA * (1 - p)) / (1 - BETA * (1 - RHO)));
  }
  return v;
}

/** L(x): the best of rest and a few basket policies (reviews that fit, with and without the best affordable target). */
export function lowerValue(m: Model, st: SimState, budget: number, basket: number[]): number {
  let best = restValue(m, st);
  const used = basket.reduce((a, i) => a + m.reviewMin[i], 0);
  if (used <= budget) {
    best = Math.max(best, basketValue(m, st, basket, null));
    const r = st.R();
    const fits = frontier(m, st).filter((i) => m.lessonMin[i] + used <= budget);
    if (fits.length) {
      const v = fits.reduce((a, b) => (readiness(m, b, r) > readiness(m, a, r) ? b : a));
      best = Math.max(best, basketValue(m, st, basket, v));
    }
  }
  return best;
}

export type Interval = { node: number; lo: number; hi: number };

/** §5: an interval for each frontier lesson's score q_v given today's fixed reviews, then the k best by midpoint. */
export function lessonScores(m: Model, st: SimState, budget: number, reviews: number[]): Interval[] {
  const used = reviews.reduce((a, i) => a + m.reviewMin[i], 0);
  const r = st.R();
  const fr = frontier(m, st).filter((i) => m.lessonMin[i] + used <= budget);
  const today = rDay(m, st);
  let learnedTerm = 0;
  for (let i = 0; i < m.N; i++) if (nodeLearned(m, st, i)) learnedTerm += BETA * Hk(m.K[i].length);
  const frSet = new Set(frontier(m, st));
  return fr.map((v) => {
    // upper: acquisition weights in topological order (§5, "A fast per-node test")
    const w = new Map<number, number>();
    const weight = (i: number): number => {
      if (w.has(i)) return w.get(i)!;
      let x: number;
      if (m.lessonMin[i] > budget) x = 0;
      else if (frSet.has(i)) {
        const p = readiness(m, i, r);
        x = i === v ? BETA * (p + (1 - p) * Z) : BETA * Z;
      } else {
        let mn = Infinity;
        for (const p of m.PRE[i]) if (!nodeLearned(m, st, p)) mn = Math.min(mn, weight(p));
        x = mn === Infinity ? 0 : Z * mn;
      }
      w.set(i, x);
      return x;
    };
    let hi = today + learnedTerm;
    for (let i = 0; i < m.N; i++) if (!nodeLearned(m, st, i)) hi += weight(i) * Hk(m.K[i].length);
    const lo = basketValue(m, st, reviews, v);
    return { node: v, lo, hi };
  });
}

/** The k lessons to offer: the k best by interval midpoint (§5: a best k-subset has zero loss; the interval gives its certificate). */
export function offerLessons(m: Model, st: SimState, budget: number, reviews: number[], k: number): Interval[] {
  return lessonScores(m, st, budget, reviews)
    .sort((a, b) => b.lo + b.hi - (a.lo + a.hi) || a.node - b.node)
    .slice(0, k);
}

/** Certified one-decision loss bound of an offer against direct choice (§5): max_w u_w - min_{v in menu} l_v. */
export function offerLossBound(all: Interval[], menu: Interval[]): number {
  if (!menu.length) return 0;
  return Math.max(...all.map((x) => x.hi)) - Math.min(...menu.map((x) => x.lo));
}
