// The day planner: receding-horizon rollouts over the component memory model
// (decisions.md 2026-11-24), ported from sim/mastery_sim.py `policy_rollout`.
// Affordable courses follow the certified acquisition and review rules of
// theory/49. Other budgets use the simulator’s Math Academy-style continuation. Rollouts end with the terminal value of note 41
// (value.ts), and the lessons offered to the player are chosen by note 41 §5. The candidates are the
// simulator's, the LP rounding plan of theory/08 included (lp.ts; decision 2026-11-24 "The scheduler is
// derived": "LP rounding (08) stays in as one of its candidate plans").

import { RHO, S0, S_MAX, recall, sLapse, sSuccess } from "./memory";
import { LP_GROUPS, LP_TOLERANCE, MA_MIN_READINESS, MA_TARGET, MA_TARGET_HIGH, MA_TARGET_LOW, PLANNER_HORIZON_DAYS, PLANNER_ROLLOUTS } from "./constants.generated";
import type { Memory } from "./memory";
import type { Node } from "../content/schema";
import { BETA, lowerValue, offerLessons, rDay, rDayFlat, upperValue } from "./value";
import { leafDeficit } from "./prefix";
import { courseActions, courseSchedule, type RotateSchedule } from "./course-schedule";
import { maintenanceValue, relativeTable } from "./relative-value";
import { holdContinuationLossLog2 } from "./hold-certificate";
import { maximize } from "./lp";

export type Action = { kind: "review" | "lesson"; node: number };

export class Model {
  readonly N: number;
  readonly units: string[];
  readonly unitIdx = new Map<string, number>();
  readonly own: number[];
  readonly K: number[][];
  readonly OLD: number[][];
  readonly PRE: number[][];
  readonly lessonMin: number[];
  readonly reviewMin: number[];
  /** The model at standard minutes, where this one prices a day's scored groups (game.ts withGroups). */
  standard?: Model;
  /** The model on the day containing t: each task's minutes with the scored groups its problems' recall
   *  then needs (note 129 §3); absent when every task takes its standard minutes. */
  dayModel?: (t: number) => Model;
  constructor(readonly nodes: Node[]) {
    this.N = nodes.length;
    const units: string[] = [];
    const add = (u: string) => {
      if (!this.unitIdx.has(u)) {
        this.unitIdx.set(u, units.length);
        units.push(u);
      }
      return this.unitIdx.get(u)!;
    };
    nodes.forEach((n) => add(n.unit));
    nodes.forEach((n) => n.components.forEach(add));
    this.units = units;
    const idx = new Map(nodes.map((n, i) => [n.id, i]));
    this.own = nodes.map((n) => this.unitIdx.get(n.unit)!);
    this.K = nodes.map((n) => [...new Set([this.unitIdx.get(n.unit)!, ...n.components.map((c) => this.unitIdx.get(c)!)])]);
    this.OLD = this.K.map((k, i) => k.filter((u) => u !== this.own[i]));
    this.PRE = nodes.map((n) => n.prereqs.map((p) => idx.get(p)!));
    this.lessonMin = nodes.map((n) => n.lessonMin);
    this.reviewMin = nodes.map((n) => n.reviewMin);
  }
}

export class SimState {
  constructor(public learned: Uint8Array, public s: Float64Array, public last: Float64Array, public t: number) {}
  static from(model: Model, mem: Memory, t: number): SimState {
    const U = model.units.length;
    const st = new SimState(new Uint8Array(U), new Float64Array(U).fill(1), new Float64Array(U), t);
    model.units.forEach((u, k) => {
      const m = mem[u];
      if (m) {
        st.learned[k] = 1;
        st.s[k] = m.s;
        st.last[k] = m.last;
      }
    });
    return st;
  }
  copy(): SimState {
    return new SimState(this.learned.slice(), this.s.slice(), this.last.slice(), this.t);
  }
  R(t = this.t): Float64Array {
    const r = new Float64Array(this.s.length);
    for (let u = 0; u < r.length; u++) r[u] = this.learned[u] ? recall(this.s[u], t - this.last[u]) : 0;
    return r;
  }
}

export const nodeLearned = (m: Model, st: SimState, i: number) => st.learned[m.own[i]] === 1;

export function skillP(m: Model, st: SimState, t = st.t): Float64Array {
  const r = st.R(t);
  const P = new Float64Array(m.N);
  for (let i = 0; i < m.N; i++) {
    if (!nodeLearned(m, st, i)) continue;
    let p = 1;
    for (const u of m.K[i]) p *= r[u];
    P[i] = p;
  }
  return P;
}

const score = (m: Model, st: SimState) => skillP(m, st).reduce((a, b) => a + b, 0);

export function frontier(m: Model, st: SimState): number[] {
  const out: number[] = [];
  for (let i = 0; i < m.N; i++) if (!nodeLearned(m, st, i) && m.PRE[i].every((p) => nodeLearned(m, st, p))) out.push(i);
  return out;
}

export function readiness(m: Model, i: number, r: Float64Array): number {
  let p = RHO;
  for (const u of m.OLD[i]) p *= r[u];
  return p;
}

/** Simulate one day of actions under the model (sampled outcomes). */
export function applyDay(m: Model, st: SimState, actions: Action[], rng: () => number): void {
  const t = st.t;
  const r = st.R();
  const explicit = new Set<number>(), implicit = new Set<number>(), lessons: number[] = [];
  for (const a of actions) {
    if (a.kind === "review") {
      if (nodeLearned(m, st, a.node)) explicit.add(m.own[a.node]);
      for (const u of m.OLD[a.node]) if (st.learned[u]) implicit.add(u);
    } else {
      for (const u of m.OLD[a.node]) implicit.add(u);
      lessons.push(a.node);
    }
  }
  const lessonUnits = new Set(lessons.map((i) => m.own[i]));
  for (const i of lessons) {
    if (nodeLearned(m, st, i)) continue;
    if (rng() < readiness(m, i, r)) {
      const u = m.own[i];
      st.learned[u] = 1;
      st.s[u] = S0;
      st.last[u] = t + 1;
    }
  }
  for (const u of new Set([...explicit, ...implicit])) {
    if (lessonUnits.has(u) || !st.learned[u] || st.last[u] === t + 1) continue;
    if (rng() < r[u]) st.s[u] = sSuccess(st.s[u], r[u]);
    else st.s[u] = Math.min(st.s[u], sLapse(st.s[u], r[u]));
    st.last[u] = t + 1;
  }
  st.t = t + 1;
}

function addLessons(m: Model, st: SimState, r: Float64Array, budget: number, acts: Action[], minReady = MA_MIN_READINESS): number {
  const reviewed = new Set(acts.filter((a) => a.kind === "review").map((a) => a.node));
  const tried = new Set<number>();
  for (;;) {
    const fr = frontier(m, st).filter((i) => !tried.has(i));
    if (!fr.length) break;
    const i = fr.reduce((a, b) => (readiness(m, b, r) > readiness(m, a, r) ? b : a));
    tried.add(i);
    if (readiness(m, i, r) < minReady) {
      if (!m.PRE[i].length) continue;
      const P = skillP(m, st);
      const weak = m.PRE[i].reduce((a, b) => (P[b] < P[a] ? b : a));
      if (!reviewed.has(weak) && m.reviewMin[weak] <= budget) {
        acts.push({ kind: "review", node: weak });
        reviewed.add(weak);
        budget -= m.reviewMin[weak];
      }
      continue;
    }
    if (m.lessonMin[i] <= budget) {
      acts.push({ kind: "lesson", node: i });
      budget -= m.lessonMin[i];
    }
  }
  return budget;
}

function maReviews(m: Model, st: SimState, budget: number, target = MA_TARGET): [Action[], number] {
  const rTom = st.R(st.t + 1);
  const due = new Set<number>();
  for (let u = 0; u < rTom.length; u++) if (st.learned[u] && rTom[u] < target) due.add(u);
  const acts: Action[] = [];
  const chosen = new Set<number>();
  while (due.size) {
    let best = -1, bv = 0;
    for (let i = 0; i < m.N; i++) {
      if (!nodeLearned(m, st, i) || m.reviewMin[i] > budget || chosen.has(i)) continue;
      let cov = 0;
      for (const u of m.K[i]) if (due.has(u)) cov++;
      if (!cov) continue;
      const v = cov / m.reviewMin[i];
      if (v > bv) {
        best = i;
        bv = v;
      }
    }
    if (best < 0) break;
    acts.push({ kind: "review", node: best });
    chosen.add(best);
    budget -= m.reviewMin[best];
    for (const u of m.K[best]) due.delete(u);
  }
  return [acts, budget];
}

/** theory/08's band-limited LP (sim/mastery_sim.py lp_review_rates): stationary review rates y_a of the
 *  learned nodes that fit the budget, maximising Σ_u Σ_h c_{u,h} min(1, h Y_u) with Y_u = Σ_{a ∋ u} y_a, over
 *  the dyadic age groups h, c_{u,h} = (R_u(h − 1) − R_u(2h − 1)) × (learned nodes containing u), subject to
 *  Σ_a cost_a y_a ≤ budget and 0 ≤ y ≤ 1. Each unit's term is concave and piecewise linear in Y_u, with
 *  breakpoints at Y = 1/h, so it is carried by one bounded variable per piece, δ_{u,k} ≤ the piece's length,
 *  at the piece's slope, under one row Σ_k δ_{u,k} ≤ Y_u: the slopes fall from piece to piece, so the LP fills
 *  them in order and the unit's term is exactly f_u(Y_u). The optimum is the simulator's LP's, with one row
 *  per unit instead of one per unit and group. */
export function lpReviewRates(m: Model, st: SimState, budget: number): { tasks: number[]; y: Float64Array } {
  const tasks: number[] = [];
  for (let i = 0; i < m.N; i++) if (nodeLearned(m, st, i) && m.reviewMin[i] <= budget) tasks.push(i);
  const comps: number[] = [];
  for (let u = 0; u < st.learned.length; u++) if (st.learned[u]) comps.push(u);
  if (!tasks.length || budget <= 0 || !comps.length) return { tasks, y: new Float64Array(tasks.length) };
  const T = tasks.length, P = LP_GROUPS.length, n = T + comps.length * P;
  const c = new Array(n).fill(0), ub = new Array(n).fill(1);
  const A: number[][] = [[...tasks.map((i) => m.reviewMin[i]), ...new Array(n - T).fill(0)]];
  const b: number[] = [budget];
  comps.forEach((u, k) => {
    let v = 0;
    for (let i = 0; i < m.N; i++) if (nodeLearned(m, st, i) && m.K[i].includes(u)) v++;
    const coef = LP_GROUPS.map((h) => (recall(st.s[u], h - 1) - recall(st.s[u], 2 * h - 1)) * v);
    const row = new Array(n).fill(0);
    tasks.forEach((i, a) => { if (m.K[i].includes(u)) row[a] = -1; });
    // piece g lies on Y ∈ [1/(2h), 1/h] for h = LP_GROUPS[P − 1 − g] (the first from 0), where exactly the
    // groups h' ≤ h are still below their cap, so its slope is Σ_{h' ≤ h} c_{h'} h'
    for (let g = 0; g < P; g++) {
      const h = LP_GROUPS[P - 1 - g], j = T + k * P + g;
      c[j] = LP_GROUPS.reduce((a, x, q) => (x <= h ? a + coef[q] * x : a), 0);
      ub[j] = g === 0 ? 1 / h : 1 / h - 1 / (2 * h);
      row[j] = 1;
    }
    A.push(row);
    b.push(0);
  });
  return { tasks, y: maximize(c, A, b, ub).x.slice(0, T) };
}

/** theory/08's rounding (sim/mastery_sim.py round_rates): randomized pairwise rounding at constant cost, then the fair coin. */
export function roundRates(m: Model, tasks: number[], y0: Float64Array, rng: () => number): number[] {
  const y = Float64Array.from(y0), cost = tasks.map((i) => m.reviewMin[i]);
  const frac = () => [...y.keys()].filter((j) => y[j] > LP_TOLERANCE && y[j] < 1 - LP_TOLERANCE);
  for (;;) {
    const f = frac();
    if (f.length < 2) break;
    const [a, b] = f;
    const ca = cost[a], cb = cost[b];
    const up = Math.min((1 - y[a]) / cb, y[b] / ca), dn = Math.min(y[a] / cb, (1 - y[b]) / ca);
    if (rng() < dn / (up + dn)) { y[a] += up * cb; y[b] -= up * ca; }
    else { y[a] -= dn * cb; y[b] += dn * ca; }
    for (const j of [a, b]) y[j] = Math.min(1, Math.max(0, y[j]));
  }
  const integral = tasks.filter((_, j) => y[j] >= 1 - LP_TOLERANCE);
  const f = frac();
  if (rng() < 1 / 2) return integral;
  return f.length && rng() < y[f[0]] ? [tasks[f[0]]] : [];
}

/** The LP candidate (sim/mastery_sim.py policy_lp): reserve the cheapest ready lesson, review by the rounded
 *  LP rates, then add lessons as the Math Academy-style policy does. */
function policyLp(m: Model, st: SimState, budget: number, rng: () => number): Action[] {
  const r = st.R();
  const fr = frontier(m, st);
  const reserve = fr.length ? Math.min(...fr.map((i) => m.lessonMin[i])) : 0;
  const { tasks, y } = lpReviewRates(m, st, budget - reserve);
  const acts: Action[] = tasks.length ? roundRates(m, tasks, y, rng).map((node) => ({ kind: "review", node })) : [];
  const spent = acts.reduce((a, x) => a + m.reviewMin[x.node], 0);
  addLessons(m, st, r, budget - spent, acts);
  return acts;
}

function policyMa(m: Model, st: SimState, budget: number, opts: { target?: number; lessonsFirst?: boolean } = {}): Action[] {
  const r = st.R();
  if (opts.lessonsFirst) {
    const acts: Action[] = [];
    const left = addLessons(m, st, r, budget, acts);
    return [...acts, ...maReviews(m, st, left, opts.target ?? MA_TARGET)[0]];
  }
  const [acts, left] = maReviews(m, st, budget, opts.target ?? MA_TARGET);
  addLessons(m, st, r, left, acts);
  return acts;
}

export function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Rollout k's random stream: common random numbers across candidates. */
function rolloutRng(seed: number, k: number): () => number {
  return mulberry32(seed * 1000 + k);
}

/**
 * Regime H (decision 2026-11-26 "Problem 49 answered"): undiscounted daily rewards and the
 * leaf's deficit-to-go midpoint from note 49's prefix continuation, so the score is the
 * negated expected total deficit up to a constant. A leaf outside the prefix hypotheses
 * uses the general continuation's midpoint (prefix.ts leafDeficit). Undefined only if
 * some leaf's bound is not a finite number (then the day is planned with the discounted score).
 */
function evaluateFlat(m: Model, st: SimState, first: Action[], budget: number, H: number, rollouts: number, seed: number,
                      continueDay: (state: SimState) => Action[]): { value: number; prefix: boolean } | undefined {
  let tot = 0, prefix = true;
  for (let k = 0; k < rollouts; k++) {
    const rng = rolloutRng(seed, k);
    const sim = st.copy();
    let v = rDayFlat(m, sim);
    applyDay(m, sim, first, rng);
    for (let h = 1; h < H; h++) {
      v += rDayFlat(m, sim);
      applyDay(m, sim, continueDay(sim), rng);
    }
    const leaf = leafDeficit(m, sim, budget);
    if (leaf === undefined) return undefined;
    tot += v - leaf.value;
    prefix &&= leaf.prefix;
  }
  return { value: tot / rollouts, prefix };
}

/**
 * Regime L when every lesson fits (decision 2026-11-26 "The planner scores rollouts without a
 * discount below the hold budget (note 75)"): undiscounted daily rewards over H days under the
 * basket rule, plus the rule's relative value h at the leaf (relative-value.ts). An acquisition
 * leaf is extended under the rule to the end of acquisition, centred on g(π), then valued there.
 */
function evaluateRelative(m: Model, st: SimState, first: Action[], budget: number, H: number, rollouts: number, seed: number,
                          continueDay: (state: SimState) => Action[], schedule: RotateSchedule): number {
  const g = relativeTable(m, schedule, budget).g;
  const acquired = (x: SimState) => m.own.every((u) => x.learned[u]);
  let tot = 0;
  for (let k = 0; k < rollouts; k++) {
    const rng = rolloutRng(seed, k);
    const sim = st.copy();
    let v = rDayFlat(m, sim);
    applyDay(m, sim, first, rng);
    for (let h = 1; h < H; h++) {
      v += rDayFlat(m, sim);
      applyDay(m, sim, continueDay(sim), rng);
    }
    while (!acquired(sim)) {
      v += rDayFlat(m, sim) - g;
      applyDay(m, sim, continueDay(sim), rng);
    }
    tot += v + maintenanceValue(m, sim, schedule, budget);
  }
  return tot / rollouts;
}

/** Score a candidate first day: discounted daily integrals over H days, then the
 *  terminal value V = (L + U) / 2 of note 41 §3 (replacing the passive 30-day tail
 *  that assumed nothing more is done; note 10 round 3). */
function evaluate(m: Model, st: SimState, first: Action[], budget: number, H: number, rollouts: number, seed: number,
                  continueDay: (state: SimState) => Action[]): number {
  let tot = 0;
  for (let k = 0; k < rollouts; k++) {
    const rng = rolloutRng(seed, k);
    const sim = st.copy();
    let v = rDay(m, sim);
    applyDay(m, sim, first, rng);
    let disc = BETA;
    for (let h = 1; h < H; h++) {
      v += disc * rDay(m, sim);
      applyDay(m, sim, continueDay(sim), rng);
      disc *= BETA;
    }
    const basket = maReviews(m, sim, budget)[0].map((a) => a.node);
    v += disc * (lowerValue(m, sim, budget, basket) + upperValue(m, sim, budget)) / 2;
    tot += v;
  }
  return tot / rollouts;
}

export type Plan = {
  actions: Action[];
  candidate: string;
  candidates: Record<string, number>;
  /** Bounds for repeating the planner on its daily model at the given budget (note 48). */
  gainLossUpper: number;
  /** A finite bias-loss bound of 2^k node-days. Zero loss uses -Infinity. */
  biasLossLog2Upper?: number;
  /** How the rollout leaves were scored: in regime H undiscounted, every leaf by note 49's prefix midpoint ("prefix") or some by the
   *  general continuation's ("general"); in regime L undiscounted with the basket rule's relative value ("relative",
   *  note 75); else the discounted note 41 midpoint. */
  leaves?: "prefix" | "general" | "relative" | "discounted";
};

/** Note 48, singleton fallback. A run of successful reviews doubles stability
 *  up to the cap. A lapse preserves the floor min(1, starting stability). */
function planSingleUnit(m: Model, st: SimState, budget: number): Plan {
  const u = m.own[0];
  const learned = nodeLearned(m, st, 0);
  const s = learned ? st.s[u] : S0;
  const age = st.t - st.last[u];
  const actions: Action[] = [];
  if (!learned && m.lessonMin[0] <= budget) actions.push({ kind: "lesson", node: 0 });
  if (learned && m.reviewMin[0] <= budget) {
    const r = recall(s, age);
    if (sSuccess(s, r) >= Math.min(S_MAX, 2 * s) && sLapse(s, r) >= Math.min(s, 1))
      actions.push({ kind: "review", node: 0 });
  }
  const plan: Plan = { actions, candidate: "single_unit", candidates: {}, gainLossUpper: 0 };
  if ((!learned && !actions.length) || (learned && s === S_MAX && age === 0 && actions.length)) {
    plan.biasLossLog2Upper = -Infinity;
  } else if (m.reviewMin[0] <= budget) {
    // Bound the expected time to a fresh cap, including acquisition and
    // the first reset. Keep the exponent even for very small imported S.
    const j = Math.max(0, Math.ceil(-Math.log2(s)));
    const mReviews = Math.ceil(Math.log2(S_MAX)) + j;
    plan.biasLossLog2Upper = (2 + j) * mReviews + Math.ceil(Math.log2(mReviews + 1))
      + Math.ceil(Math.log2(Math.ceil(18 * S_MAX) + 1)) + 1 + Math.max(0, Math.ceil(-Math.log2(RHO)));
  }
  return plan;
}

/** Plan one day with `budget` minutes. `st.t` should be the start of the day. */
export function planDay(model: Model, st: SimState, budget: number, seed: number, H = PLANNER_HORIZON_DAYS, rollouts = PLANNER_ROLLOUTS): Plan {
  // today's tasks at today's minutes (their scored groups, note 129 §3); the course's regime and the leaves
  // at standard minutes; each later rollout day's continuation at that day's minutes (continuation)
  const m = model.dayModel?.(st.t) ?? model, std = model.standard ?? model;
  if (m.N === 1 && m.K[0].length === 1 && m.PRE[0].length === 0) return planSingleUnit(m, st, budget);
  const schedule = courseSchedule(std, budget);
  const continueDay = continuation(model, budget);
  const cands: Record<string, Action[]> = {
    ma: policyMa(m, st, budget),
    ma_lessons_first: policyMa(m, st, budget, { lessonsFirst: true }),
    ma_t80: policyMa(m, st, budget, { target: MA_TARGET_LOW }),
    ma_t95: policyMa(m, st, budget, { target: MA_TARGET_HIGH }),
    reviews_only: maReviews(m, st, budget)[0],
    lp: policyLp(m, st, budget, rolloutRng(seed, -1)),
  };
  const fr = frontier(m, st);
  if (fr.length) {
    const r = st.R();
    const i = fr.reduce((a, b) => (readiness(m, b, r) > readiness(m, a, r) ? b : a));
    const pre = m.PRE[i];
    if (pre.reduce((a, p) => a + m.reviewMin[p], 0) + m.lessonMin[i] <= budget)
      cands.prep_bundle = [...pre.map((p): Action => ({ kind: "review", node: p })), { kind: "lesson", node: i }];
  }
  if (schedule.regime !== "outside") {
    const required = continueDay(st);
    for (const [name, proposed] of Object.entries(cands)) {
      if (fr.length) {
        // All offered alternatives must fit, including an adversarial pick.
        cands[name] = [proposed.find(a => a.kind === "lesson") ?? required[0]];
      } else if (!required.length) {
        cands[name] = [];
      } else {
        const batch = [...required];
        const included = new Set(batch.map(a => a.node));
        let left = budget - batch.reduce((sum, a) => sum + m.reviewMin[a.node], 0);
        for (const a of proposed) {
          if (!included.has(a.node) && m.reviewMin[a.node] <= left) {
            batch.push(a);
            included.add(a.node);
            left -= m.reviewMin[a.node];
          }
        }
        cands[name] = batch;
      }
    }
    cands.maintenance = required;
  }
  // An idle empty day earns zero and returns to the identical state.
  // It strictly delays any positive discounted acquisition value (note 48).
  const canBegin = !st.learned.some(Boolean) && Object.values(cands).some(plan => plan.some(a => a.kind === "lesson"));
  const seen = new Set<string>();
  const distinct: [string, Action[]][] = [];
  const entries = Object.entries(cands);
  // Regime L: π's own day first, so that a candidate with the same actions keeps its name and π wins ties (note 75 §6).
  if (schedule.regime === "rotate") entries.sort(([a], [b]) => Number(b === "maintenance") - Number(a === "maintenance"));
  for (const [name, plan] of entries) {
    if (canBegin && !plan.length) continue;
    const key = plan.map((a) => `${a.kind}${a.node}`).sort().join(",");
    if (seen.has(key)) continue;
    seen.add(key);
    distinct.push([name, plan]);
  }
  // Regime H: every candidate undiscounted, leaves by note 49's midpoints (prefix continuation where
  // it applies, else the general one); if some bound is not finite, all are scored the discounted way.
  let values: Record<string, number> | undefined;
  let leaves: Plan["leaves"] = "discounted";
  if (schedule.regime === "rotate") {
    // Note 75 §6: the first day against the worst pick from today's lesson offer (lessonChoices:
    // one more plot than the day's lessons), π's own day first so that it wins ties.
    const scored = new Map<string, number>();
    const score = (plan: Action[]) => {
      const key = plan.map((a) => `${a.kind}${a.node}`).sort().join(",");
      if (!scored.has(key)) scored.set(key, evaluateRelative(std, st, plan, budget, H, rollouts, seed, continueDay, schedule));
      return scored.get(key)!;
    };
    values = {};
    for (const [name, plan] of distinct) {
      const lessons = plan.filter((a) => a.kind === "lesson"), reviews = plan.filter((a) => a.kind === "review");
      const offer = lessons.length ? offerNodes(m, st, budget, reviews.map((a) => a.node), lessons.length + 1) : [];
      values[name] = lessons.length === 1 && offer.length
        ? Math.min(...offer.map((node) => score([...reviews, { kind: "lesson", node }])))
        : score(plan);
    }
    leaves = "relative";
  } else if (schedule.regime === "hold") {
    values = {};
    let prefix = true;
    for (const [name, plan] of distinct) {
      const r = evaluateFlat(std, st, plan, budget, H, rollouts, seed, continueDay);
      if (r === undefined) { values = undefined; break; }
      values[name] = r.value;
      prefix &&= r.prefix;
    }
    if (values) leaves = prefix ? "prefix" : "general";
  }
  if (!values) values = Object.fromEntries(distinct.map(([name, plan]) => [name, evaluate(std, st, plan, budget, H, rollouts, seed, continueDay)]));
  let best = "ma", bv = -Infinity;
  for (const [name] of distinct) if (values[name] > bv) { best = name; bv = values[name]; }
  return { actions: cands[best], candidate: best, candidates: values, leaves,
    gainLossUpper: schedule.regime === "hold" ? 0 : schedule.regime === "rotate" ? schedule.gainLossUpper : m.N,
    biasLossLog2Upper: schedule.regime === "hold" ? holdContinuationLossLog2(std, st) : undefined };
}

/** The policy the planner's rollouts follow after their first day: theory/49's course rule
 *  for affordable courses, else the Math Academy-style continuation; the isolated unit
 *  follows note 48's rule. */
export function continuation(model: Model, budget: number): (st: SimState) => Action[] {
  // a day's actions at that day's minutes (Model.dayModel); the course's regime at standard minutes
  const std = model.standard ?? model, at = (state: SimState) => model.dayModel?.(state.t) ?? std;
  if (std.N === 1 && std.K[0].length === 1 && std.PRE[0].length === 0) return (state) => planSingleUnit(at(state), state, budget).actions;
  const schedule = courseSchedule(std, budget);
  return schedule.regime !== "outside" ? (state) => courseActions(at(state), state, schedule) : (state) => policyMa(at(state), state, budget);
}

/**
 * The day on which the planner's continuation next reviews each learned node,
 * counted in day starts from now (1 = the next day start), on the path where
 * every task succeeds: today's remaining actions are applied first, then the
 * continuation day by day, up to `horizon` days. Nodes not reviewed within the
 * horizon are absent. A read of the planner's own rollout policy; it decides nothing.
 */
export function nextReviewDays(m: Model, st: SimState, budget: number, today: Action[], horizon: number): Map<number, number> {
  const sim = st.copy(), out = new Map<number, number>(), next = continuation(m, budget);
  const pass = () => 0;
  applyDay(m, sim, today, pass);
  for (let d = 1; d <= horizon && out.size < m.N; d++) {
    const acts = next(sim);
    for (const a of acts) if (a.kind === "review" && nodeLearned(m, sim, a.node) && !out.has(a.node)) out.set(a.node, d);
    applyDay(m, sim, acts, pass);
  }
  return out;
}

/** The k frontier lessons to offer today, given the day's reviews: the k best
 *  lesson scores q_v of note 41 §5 (replacing the underived readiness cutoff of 0.45). */
export function offerNodes(m: Model, st: SimState, budget: number, reviews: number[], k: number): number[] {
  return offerLessons(m, st, budget, reviews, k).map((x) => x.node);
}

/**
 * Score first days under the planner's own objective at this budget (the declared scheduling loss): the
 * evaluator planDay uses in the current regime (note 75's relative rollouts in regime L, note 49's
 * undiscounted prefix midpoints in regime H, else the discounted note 41 score), on common random numbers.
 * Note 42 Q3 compares remediating a prerequisite with retrying a failed lesson by it (game.ts remediation).
 */
export function scoreFirstDays(model: Model, st: SimState, budget: number, seed: number, plans: Action[][], H = PLANNER_HORIZON_DAYS, rollouts = PLANNER_ROLLOUTS): number[] {
  const m = model.standard ?? model;
  const schedule = courseSchedule(m, budget);
  const continueDay = continuation(model, budget);
  if (schedule.regime === "rotate") return plans.map((p) => evaluateRelative(m, st, p, budget, H, rollouts, seed, continueDay, schedule));
  if (schedule.regime === "hold") {
    const flat = plans.map((p) => evaluateFlat(m, st, p, budget, H, rollouts, seed, continueDay));
    if (flat.every((x) => x !== undefined)) return flat.map((x) => x!.value);
  }
  return plans.map((p) => evaluate(m, st, p, budget, H, rollouts, seed, continueDay));
}
