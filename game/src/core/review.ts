// How many items a review poses: the value-of-information rule of
// docs/theory/archive/42-pass-rules-resolution.md Q3, on the engine's model.
//
// The review buys information for a scheduling decision. Here the decision
// is the reviewed node's next maintenance policy, chosen from the families
// whose values note 41 gives in closed form (equation (3)): rest; one more
// review on day j then rest; or a review on day j then daily reviews, for
// j = 1..FIRST_DATES. Utilities are those discounted node values net of λ
// per review minute, at the post-review memory state. λ is the minute price
// of note 41 §2, equation (6): the smallest price at which every learned
// node's best policy from the same families fits the daily budget.
//
// For each allowed tree π (fixed length k, or stop at the first unsound
// unit with cap k; k = 1..cap) we enumerate the item records, propagate the
// engine's memory updates item by item at the item's standard spacing, and
// compute I_π = E[max_d U_d] − max_d E[U_d] and C_π = expected item minutes.
// The review uses the tree with the largest I_π / C_π, ties to the fewest
// expected items, then the fixed-length tree. At least one item is posed.
//
// Declared limits (computational, recorded in game/README.md): first dates
// up to FIRST_DATES days; a tree is enumerated only while it has at most
// MAX_LEAVES records. The cap is the number of items the day's budget holds.

import { recall, sLapse, sSuccess } from "./memory";
import { BETA, DELTA, discInt } from "./value";
import { nodeLearned, type Model, type SimState } from "./planner";
import { FIRST_DATES, LAMBDA_BISECTIONS, MAX_LEAVES } from "./constants.generated";

export { FIRST_DATES, MAX_LEAVES };

type Mem = { s: number[]; age: number[] }; // the node's units: stability and age (days)

/** ∫_{t0}^{t1} e^{-δt} ∏ recall(s_u, age_u + t) dt */
function nodeIntegral(mem: Mem, t0: number, t1: number): number {
  return discInt((t) => {
    let p = 1;
    for (let k = 0; k < mem.s.length; k++) p *= recall(mem.s[k], mem.age[k] + t);
    return p;
  }, t0, t1);
}

/** E ∫_{0}^{len} e^{-δt} ∏ over units of the two-outcome mean recall after a review at age `at` (independent unit draws). */
function freshMean(mem: Mem, at: number, len: number): number {
  const outs = mem.s.map((s, k) => {
    const r = recall(s, mem.age[k] + at);
    return { r, sp: sSuccess(s, r), sm: Math.min(s, sLapse(s, r)) };
  });
  return discInt((t) => {
    let p = 1;
    for (const o of outs) p *= o.r * recall(o.sp, t) + (1 - o.r) * recall(o.sm, t);
    return p;
  }, 0, len);
}

/** Every maintenance policy in the family from a post-review state (note 41 eq. (3)):
 *  its gross discounted value and its discounted number of reviews. Utility = gross − λ·cost·reviews. */
export function policyParts(mem: Mem): { gross: number[]; reviews: number[] } {
  const gross: number[] = [nodeIntegral(mem, 0, Infinity)], reviews: number[] = [0]; // rest
  let before = 0;
  for (let j = 1; j <= FIRST_DATES; j++) {
    before += nodeIntegral(mem, j - 1, j);
    const bj = Math.pow(BETA, j), once = Math.pow(BETA, j - 1);
    gross.push(before + bj * freshMean(mem, j - 1, Infinity)); // review on day j, then rest
    reviews.push(once);
    gross.push(before + (bj / (1 - BETA)) * freshMean(mem, j - 1, 1)); // review on day j, then daily
    reviews.push(once + bj / (1 - BETA));
  }
  return { gross, reviews };
}

export function policyUtilities(mem: Mem, cost: number, lambda: number): number[] {
  const { gross, reviews } = policyParts(mem);
  return gross.map((g, d) => g - lambda * cost * reviews[d]);
}

function memOf(m: Model, st: SimState, i: number, t: number): Mem {
  return { s: m.K[i].map((u) => st.s[u]), age: m.K[i].map((u) => t - st.last[u]) };
}

/** λ of note 41 §2 eq. (6) over the policy families: bisect until the discounted spend fits B/(1−β). */
export function minutePrice(m: Model, st: SimState, budget: number): number {
  const learned = [...Array(m.N).keys()].filter((i) => nodeLearned(m, st, i));
  if (!learned.length) return 0;
  const CB = budget / (1 - BETA);
  const parts = learned.map((i) => ({ cost: m.reviewMin[i], ...policyParts(memOf(m, st, i, st.t)) }));
  const spend = (lambda: number) =>
    parts.reduce((a, p) => {
      let best = 0, bv = -Infinity;
      p.gross.forEach((g, d) => {
        const v = g - lambda * p.cost * p.reviews[d];
        if (v > bv) { bv = v; best = d; }
      });
      return a + p.cost * p.reviews[best];
    }, 0);
  if (spend(0) <= CB) return 0;
  let lo = 0, hi = learned.length / (DELTA * CB);
  for (let it = 0; it < LAMBDA_BISECTIONS; it++) {
    const mid = (lo + hi) / 2;
    if (spend(mid) > CB) lo = mid;
    else hi = mid;
  }
  return hi;
}

export type ReviewTree = { kind: "fixed" | "stopOnMiss"; cap: number; rate: number; meanItems: number };

type Leaf = { p: number; items: number; util: number[] };

/** Records of a tree, with probabilities and utilities at each leaf. */
function leaves(mem: Mem, spacing: number, cost: number, lambda: number, k: number, stopOnMiss: boolean): Leaf[] {
  const out: Leaf[] = [];
  const go = (cur: Mem, p: number, n: number, missed: boolean) => {
    if (n === k || (stopOnMiss && missed)) {
      out.push({ p, items: n, util: policyUtilities(cur, cost, lambda) });
      return;
    }
    const at = n === 0 ? 0 : spacing; // items follow each other at the item's standard spacing
    const K = cur.s.length;
    for (let mask = 0; mask < 1 << K; mask++) {
      let q = p;
      const s: number[] = [], age: number[] = [];
      let miss = false;
      for (let u = 0; u < K; u++) {
        const r = recall(cur.s[u], cur.age[u] + at);
        const ok = ((mask >> u) & 1) === 1;
        q *= ok ? r : 1 - r;
        s.push(ok ? sSuccess(cur.s[u], r) : Math.min(cur.s[u], sLapse(cur.s[u], r)));
        age.push(0);
        if (!ok) miss = true;
      }
      if (q > 0) go({ s, age }, q, n + 1, miss);
    }
  };
  go(mem, 1, 0, false);
  return out;
}

function valueOfTree(ls: Leaf[], itemMin: number): { I: number; C: number; mean: number } {
  const D = ls[0].util.length;
  let informed = 0, mean = 0;
  const blind = new Array<number>(D).fill(0);
  for (const l of ls) {
    informed += l.p * Math.max(...l.util);
    for (let d = 0; d < D; d++) blind[d] += l.p * l.util[d];
    mean += l.p * l.items;
  }
  return { I: Math.max(0, informed - Math.max(...blind)), C: mean * itemMin, mean };
}

/** The review's tree for node i now (42 Q3), with at most `cap` items. */
export function chooseReviewTree(m: Model, st: SimState, i: number, cap: number, lambda: number): ReviewTree {
  const itemMin = m.reviewMin[i];
  const mem = memOf(m, st, i, st.t);
  const K = m.K[i].length;
  let best: ReviewTree = { kind: "fixed", cap: 1, rate: 0, meanItems: 1 };
  for (let k = 1; k <= Math.max(1, cap); k++) {
    if (Math.pow(2, K * k) > MAX_LEAVES) break;
    for (const stopOnMiss of [false, true]) {
      if (stopOnMiss && k === 1) continue;
      const v = valueOfTree(leaves(mem, itemMin / 1440, itemMin, lambda, k, stopOnMiss), itemMin);
      const rate = v.I / v.C;
      if (rate > best.rate + 1e-12 || (Math.abs(rate - best.rate) <= 1e-12 && v.mean < best.meanItems - 1e-12))
        best = { kind: stopOnMiss ? "stopOnMiss" : "fixed", cap: k, rate, meanItems: v.mean };
    }
  }
  return best;
}

/** Continue the review after these per-item results (true = every unit sound)? */
export function reviewContinues(tree: ReviewTree, results: boolean[]): boolean {
  if (results.length >= tree.cap) return false;
  if (tree.kind === "stopOnMiss" && results.some((ok) => !ok)) return false;
  return true;
}
