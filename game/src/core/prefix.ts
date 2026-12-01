// Rollout leaf values in regime H (B at least max(B_hold, B_lesson)): note 49's
// "Holding a capped prefix meets the factor-of-ten target"
// (docs/theory/archive/49-planner-certificates-and-quitting-resolution.md#prefix-hold),
// applied by decision 2026-11-26 "Problem 49 answered". The objective there is
// the expected total deficit, undiscounted; a leaf is scored by the midpoint of
// [L*, U_pref], whose error is at most (U_pref - L*)/2.
//
// - G_v: a node's daily ceiling, the most it earns in a day, at the cap C.
// - L*(x) = max{ Σ_v G_v d_v / ρ, G_min u(u+1) / (2 ρ b) }: d_v the longest chain of
//   unlearned nodes ending at v, u the unlearned count, b the most lessons a day holds.
// - U_pref = n A + Σ_i m_i (V̄ + e i M): A = 2u/ρ + 1 (n/ρ on a totally ordered course
//   starting empty), m_i how many closures contain label i, V̄ the initial potential
//   (at the lesson memory on a chain starting empty, else at the floor), e the
//   capped-frame cost and M the mean frames. Zero at the full fresh cap.
// - The continuation applies when the review costs of the greedy chain cover's ends
//   fit the budget, every learned unit has a whole-number age and stability at least
//   PREFIX_STABILITY_FLOOR. Otherwise note 49 says "use the general finite
//   continuation above": the leaf is scored by the midpoint of [L*, U_0], with U_0
//   bounded outward by 2^holdContinuationLossLog2 (hold-certificate.ts: N node-days a
//   day in place of H, dyadic stage bounds), as the note's Computation paragraph allows.
//   L* is a lower bound for every policy and player, so it serves both continuations.
// The certified numbers (e, M, the two potentials, the floor) come from the
// certificate transcript through the game-constants stage.

import { DECAY, FACT, RHO, S_MAX } from "./memory";
import { PREFIX_FRAME_COST, PREFIX_MEAN_FRAMES, PREFIX_STABILITY_FLOOR, PREFIX_V_FLOOR, PREFIX_V_LESSON } from "./constants.generated";
import { nodeLearned, type Model, type SimState } from "./planner";
import { holdContinuationLossLog2 } from "./hold-certificate";

/** G_k = ∫_0^1 R(C, t)^k dt in closed form for R(C, t) = (1 + t/a)^-b, a = C/FACT, b = -DECAY. */
export function ceiling(k: number): number {
  const a = S_MAX / FACT, e = 1 + DECAY * k; // e = 1 - b k
  return e === 0 ? a * Math.log1p(1 / a) : (a * (Math.pow(1 + 1 / a, e) - 1)) / e;
}

/** The course's fixed data for one budget: what the bounds read besides the state. */
export type PrefixCourse = {
  /** Whether the chain cover's ends fit the budget (the continuation's test). */
  fits: boolean;
  /** Node indices in topological order, ties by listing order. */
  order: number[];
  /** m_i for the unit of the i-th node in that order. */
  mult: number[];
  G: number[];
  Gmin: number;
  /** The most lessons one day's budget holds. */
  lessonsPerDay: number;
  /** One chain in the cover: the course is totally ordered. */
  chain: boolean;
};

const cache = new WeakMap<Model, Map<number, PrefixCourse>>();

export function prefixCourse(m: Model, budget: number): PrefixCourse {
  let byBudget = cache.get(m);
  if (!byBudget) cache.set(m, (byBudget = new Map()));
  const hit = byBudget.get(budget);
  if (hit) return hit;
  // Topological order, ties broken by listing order.
  const order: number[] = [], placed = new Set<number>();
  while (order.length < m.N) {
    const next = [...Array(m.N).keys()].find((i) => !placed.has(i) && m.PRE[i].every((p) => placed.has(p)))!;
    order.push(next);
    placed.add(next);
  }
  // Greedy chain cover: append each node to the first chain whose last node it contains.
  const chains: number[][] = [];
  for (const v of order) {
    const c = chains.find((ch) => m.K[v].includes(m.own[ch[ch.length - 1]]));
    if (c) c.push(v);
    else chains.push([v]);
  }
  const endCost = chains.reduce((a, ch) => a + m.reviewMin[ch[ch.length - 1]], 0);
  const mult = order.map((i) => m.K.filter((K) => K.includes(m.own[i])).length);
  const G = m.K.map((K) => ceiling(K.length));
  const costs = [...m.lessonMin].sort((a, b) => a - b);
  let lessonsPerDay = 0;
  for (let used = 0; lessonsPerDay < costs.length && used + costs[lessonsPerDay] <= budget; lessonsPerDay++) used += costs[lessonsPerDay];
  const course: PrefixCourse = { fits: endCost <= budget && lessonsPerDay > 0, order, mult, G, Gmin: Math.min(...G), lessonsPerDay, chain: chains.length === 1 };
  byBudget.set(budget, course);
  return course;
}

/** Whether the continuation's state hypotheses hold: whole-number ages and the stability floor. */
export function prefixState(m: Model, st: SimState): boolean {
  return m.own.every((u) => !st.learned[u] || (Number.isInteger(st.t - st.last[u]) && st.s[u] >= PREFIX_STABILITY_FLOOR));
}

/** L*(x): note 49's lower bound on the total deficit to go, for every policy and player. */
function lowerStar(m: Model, st: SimState, c: PrefixCourse): number {
  const learned = (i: number) => nodeLearned(m, st, i);
  const u = m.own.filter((x) => !st.learned[x]).length;
  const depth = new Array<number>(m.N).fill(0);
  for (const v of c.order) depth[v] = learned(v) ? 0 : 1 + Math.max(0, ...m.PRE[v].map((p) => depth[p]));
  const L = depth.reduce((a, d, v) => a + (c.G[v] * d) / RHO, 0);
  return Math.max(L, (c.Gmin * u * (u + 1)) / (2 * RHO * c.lessonsPerDay));
}

const freshCap = (m: Model, st: SimState) => m.own.every((x) => st.learned[x] && st.s[x] >= S_MAX && st.t === st.last[x]);

/** [L*, U_pref] for the total deficit to go from st, or undefined when the prefix continuation does not apply. */
export function deficitBounds(m: Model, st: SimState, budget: number): { lo: number; hi: number } | undefined {
  const c = prefixCourse(m, budget);
  if (!c.fits || !prefixState(m, st)) return undefined;
  if (freshCap(m, st)) return { lo: 0, hi: 0 };
  const n = m.N, u = m.own.filter((x) => !st.learned[x]).length;
  const fromEmptyChain = c.chain && u === n;
  const A = fromEmptyChain ? n / RHO : (2 * u) / RHO + 1;
  const V = fromEmptyChain ? PREFIX_V_LESSON : PREFIX_V_FLOOR;
  const hi = n * A + c.mult.reduce((a, mi, k) => a + mi * (V + PREFIX_FRAME_COST * (k + 1) * PREFIX_MEAN_FRAMES), 0);
  return { lo: lowerStar(m, st, c), hi };
}

/** [L*, U_0] of the general finite continuation (regime H), with U_0 bounded outward; undefined if no lesson fits or the bound overflows. */
export function generalBounds(m: Model, st: SimState, budget: number): { lo: number; hi: number } | undefined {
  const c = prefixCourse(m, budget);
  if (!c.lessonsPerDay) return undefined;
  if (freshCap(m, st)) return { lo: 0, hi: 0 };
  const hi = Math.exp(holdContinuationLossLog2(m, st) * Math.LN2);
  return Number.isFinite(hi) ? { lo: lowerStar(m, st, c), hi } : undefined;
}

/**
 * The leaf deficit to go in regime H, scored at the midpoint (note 49: error at most (U - L*)/2):
 * the prefix continuation's bounds where it applies, else the general continuation's.
 */
export function leafDeficit(m: Model, st: SimState, budget: number): { value: number; prefix: boolean } | undefined {
  const p = deficitBounds(m, st, budget);
  const b = p ?? generalBounds(m, st, budget);
  return b && { value: (b.lo + b.hi) / 2, prefix: !!p };
}
