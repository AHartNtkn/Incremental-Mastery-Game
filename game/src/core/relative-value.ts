// The basket rule's relative value h below the hold budget (regime L): note 75
// (docs/theory/75-planner-objective-below-hold.md §5), applied by
// decision 2026-11-26 "The planner scores rollouts without a discount below
// the hold budget (note 75)".
//
// After acquisition the basket rule π is open-loop in the calendar phase
// φ = t mod P, so each unit is an independent one-dimensional chain on its
// stability. Each chain is tabulated once per course and budget on a log grid
// of stability from the protected floor to the cap C. A review maps each grid
// point to its success and lapse successors, and each successor's mass is split
// between its two neighbouring grid points (linear in log stability):
//
// - μ_φ: each unit's periodic stationary law, by an exact linear solve of the
//   one-cycle chain started at phase 0, then carried through the cycle.
// - μ_φ(r) = Σ_v ∫₀¹ ∏_{u∈K(v)} E_{μ_φ}[R_u(s)] ds, the product inside the day
//   integral (midpoint rule, CELLS cells, as rDayFlat).
// - g(π) = (1/P) Σ_φ μ_φ(r) and c_φ = −Σ_{k<φ} (μ_k(r) − g(π)), so μ_0(h) = 0.
// - A maintenance leaf x at phase φ: h(x) = c_φ + Σ_{t<T} [E_x r_t − μ_{φ+t}(r)],
//   T = LEAF_CYCLES·P days. A unit keeps its exact state until its first basket
//   date; that review is one exact transition (start ages beyond P included)
//   whose two successors go onto the grid.
//
// The grid, the truncation T and the samples are the numerical error ε of
// note 75 §4; none has a certified bound yet (§5), so the day log reports none.

import { CELLS, LEAF_CYCLES, LEAF_GRID_PER_DOUBLING, ROTATE_STABILITY_FLOOR } from "./constants.generated";
import { recall, sLapse, sSuccess, S_MAX } from "./memory";
import { basketAt, phaseOf, rotationPeriod, type RotateSchedule } from "./course-schedule";
import type { Model, SimState } from "./planner";
import { cellMid as cellStart } from "./value";

const cellMid = (c: number) => cellStart(c) / CELLS;

type Table = {
  P: number;
  grid: Float64Array;
  /** Per unit, whether it is reviewed on each phase. */
  reviewed: boolean[][];
  /** Recall of each grid point at day-start age a plus each cell: rc[a][c * G + k]. Ages 0..P. */
  rc: Float64Array[];
  /** Per review age a in 0..P + 1: for each grid point, the lapse-successor and success-successor splits. */
  moves: Move[][];
  /** μ_φ(r) and the offsets c_φ. */
  muR: Float64Array;
  c: Float64Array;
  g: number;
};
type Move = { r: number; lo: number; wLo: number; hi: number; wHi: number; lo2: number; wLo2: number; hi2: number; wHi2: number };

const tables = new WeakMap<Model, Map<number, Table>>();

/** Where s falls on the grid: the two neighbouring indices and the weight of the upper one. */
function locate(grid: Float64Array, s: number): [number, number, number] {
  const G = grid.length;
  if (s <= grid[0]) return [0, 0, 0];
  if (s >= grid[G - 1]) return [G - 1, G - 1, 0];
  const x = (Math.log(s / grid[0]) / Math.log(grid[G - 1] / grid[0])) * (G - 1);
  const i = Math.floor(x);
  return i >= G - 1 ? [G - 1, G - 1, 0] : [i, i + 1, x - i];
}

/** The review transition of state s at age a, as grid splits of its lapse and success successors. */
function move(grid: Float64Array, s: number, a: number): Move {
  const r = recall(s, a);
  const [lo, hi, w] = locate(grid, Math.min(s, sLapse(s, r)));
  const [lo2, hi2, w2] = locate(grid, sSuccess(s, r));
  return { r, lo, wLo: 1 - w, hi, wHi: w, lo2, wLo2: 1 - w2, hi2, wHi2: w2 };
}

function push(p: Float64Array, q: Float64Array, k: number, mv: Move): void {
  const m = p[k];
  if (!m) return;
  const fail = m * (1 - mv.r), ok = m * mv.r;
  q[mv.lo] += fail * mv.wLo;
  q[mv.hi] += fail * mv.wHi;
  q[mv.lo2] += ok * mv.wLo2;
  q[mv.hi2] += ok * mv.wHi2;
}

/** One unit's distribution through one day at day-start age a: reviewed at the day's end (age a + 1), or not.
 *  Returns the next day-start age. */
function stepDist(t: Table, p: Float64Array, reviewed: boolean, a: number): [Float64Array, number] {
  if (!reviewed) return [p, a + 1];
  const q = new Float64Array(p.length), mv = t.moves[a + 1];
  for (let k = 0; k < p.length; k++) push(p, q, k, mv[k]);
  return [q, 0];
}

/** Mean recall at each cell of a day at day-start age a. */
function meanCells(t: Table, p: Float64Array, a: number, out: Float64Array): void {
  const G = p.length, row = t.rc[a];
  for (let c = 0; c < CELLS; c++) {
    let v = 0;
    for (let k = 0; k < G; k++) v += p[k] * row[c * G + k];
    out[c] = v;
  }
}

/** Σ_v ∫ ∏_{u∈K(v)} means[u](s) ds by the midpoint rule. */
function dayReward(m: Model, means: Float64Array[]): number {
  let v = 0;
  for (let i = 0; i < m.N; i++) {
    for (let c = 0; c < CELLS; c++) {
      let p = 1;
      for (const u of m.K[i]) p *= means[u][c];
      v += p / CELLS;
    }
  }
  return v;
}

/** The stationary vector of a row-stochastic matrix (dense, row-major), by Gaussian elimination on π(M − I) = 0, Σπ = 1. */
function stationary(M: Float64Array, G: number): Float64Array {
  // Solve A x = b with A = (M − I)ᵀ, its last row replaced by ones.
  const A = new Float64Array(G * G), b = new Float64Array(G);
  for (let i = 0; i < G; i++) for (let j = 0; j < G; j++) A[i * G + j] = M[j * G + i] - (i === j ? 1 : 0);
  for (let j = 0; j < G; j++) A[(G - 1) * G + j] = 1;
  b[G - 1] = 1;
  for (let col = 0; col < G; col++) {
    let piv = col;
    for (let i = col + 1; i < G; i++) if (Math.abs(A[i * G + col]) > Math.abs(A[piv * G + col])) piv = i;
    if (piv !== col) {
      for (let j = 0; j < G; j++) [A[col * G + j], A[piv * G + j]] = [A[piv * G + j], A[col * G + j]];
      [b[col], b[piv]] = [b[piv], b[col]];
    }
    const d = A[col * G + col];
    if (!d) continue;
    for (let i = 0; i < G; i++) {
      if (i === col) continue;
      const f = A[i * G + col] / d;
      if (!f) continue;
      for (let j = col; j < G; j++) A[i * G + j] -= f * A[col * G + j];
      b[i] -= f * b[col];
    }
  }
  const x = new Float64Array(G);
  for (let i = 0; i < G; i++) x[i] = A[i * G + i] ? Math.max(0, b[i] / A[i * G + i]) : 0;
  const total = x.reduce((a, v) => a + v, 0);
  return x.map((v) => v / total);
}

export function relativeTable(m: Model, schedule: RotateSchedule, budget: number): Table {
  let byBudget = tables.get(m);
  if (!byBudget) tables.set(m, (byBudget = new Map()));
  const hit = byBudget.get(budget);
  if (hit) return hit;
  const P = rotationPeriod(schedule), U = m.units.length;
  const G = Math.ceil(Math.log2(S_MAX / ROTATE_STABILITY_FLOOR) * LEAF_GRID_PER_DOUBLING) + 1;
  const grid = Float64Array.from({ length: G }, (_, k) => ROTATE_STABILITY_FLOOR * Math.pow(S_MAX / ROTATE_STABILITY_FLOOR, k / (G - 1)));
  grid[G - 1] = S_MAX;
  const reviewed = Array.from({ length: U }, () => new Array<boolean>(P).fill(false));
  for (let phase = 0; phase < P; phase++)
    for (const i of basketAt(schedule, phase)) for (const u of m.K[i]) reviewed[u][phase] = true;
  const rc = Array.from({ length: P + 1 }, (_, a) => {
    const row = new Float64Array(CELLS * G);
    for (let c = 0; c < CELLS; c++) for (let k = 0; k < G; k++) row[c * G + k] = recall(grid[k], a + cellMid(c));
    return row;
  });
  // ages 0..P + 1: a review is judged at the end of its day, one day after the day-start age
  const moves = Array.from({ length: rc.length + 1 }, (_, a) => Array.from(grid, (s) => move(grid, s, a)));
  const t: Table = { P, grid, reviewed, rc, moves, muR: new Float64Array(P), c: new Float64Array(P), g: 0 };
  // Each unit's day-start age at phase 0 in the cycle: days since the day after its last review.
  const means = Array.from({ length: U }, () => Array.from({ length: P }, () => new Float64Array(CELLS)));
  for (let u = 0; u < U; u++) {
    const last = Math.max(...reviewed[u].map((on, phase) => (on ? phase : -1)));
    const age0 = P - 1 - last;
    // The one-cycle matrix from phase 0, row by row.
    const M = new Float64Array(G * G);
    for (let k = 0; k < G; k++) {
      let p: Float64Array = new Float64Array(G), a = age0;
      p[k] = 1;
      for (let phase = 0; phase < P; phase++) [p, a] = stepDist(t, p, reviewed[u][phase], a);
      M.set(p, k * G);
    }
    let p: Float64Array = stationary(M, G), a = age0;
    for (let phase = 0; phase < P; phase++) {
      meanCells(t, p, a, means[u][phase]);
      [p, a] = stepDist(t, p, reviewed[u][phase], a);
    }
  }
  for (let phase = 0; phase < P; phase++) t.muR[phase] = dayReward(m, means.map((x) => x[phase]));
  t.g = t.muR.reduce((a, v) => a + v, 0) / P;
  for (let phase = 1; phase < P; phase++) t.c[phase] = t.c[phase - 1] - (t.muR[phase - 1] - t.g);
  byBudget.set(budget, t);
  return t;
}

/** h(x) at a maintenance leaf (every unit learned): c_φ + Σ_{t<T} [E_x r_t − μ_{φ+t}(r)]; `days` overrides T (tests). */
export function maintenanceValue(m: Model, st: SimState, schedule: RotateSchedule, budget: number, days?: number): number {
  const t = relativeTable(m, schedule, budget), U = m.units.length, G = t.grid.length;
  const phase0 = phaseOf(schedule, st.t);
  // Each unit: exact (s, age) until its first review, then a grid distribution and its age.
  const exact = Array.from({ length: U }, () => true);
  const dist: Float64Array[] = Array.from({ length: U }, () => new Float64Array(G));
  const age = Array.from({ length: U }, (_, u) => st.t - st.last[u]);
  const means = Array.from({ length: U }, () => new Float64Array(CELLS));
  let h = t.c[phase0];
  const T = days ?? LEAF_CYCLES * t.P;
  for (let d = 0; d < T; d++) {
    const phase = (phase0 + d) % t.P;
    for (let u = 0; u < U; u++) {
      if (exact[u]) for (let c = 0; c < CELLS; c++) means[u][c] = recall(st.s[u], age[u] + cellMid(c));
      else meanCells(t, dist[u], age[u], means[u]);
    }
    h += dayReward(m, means) - t.muR[phase];
    for (let u = 0; u < U; u++) {
      if (!t.reviewed[u][phase]) { age[u]++; continue; }
      if (exact[u]) {
        const q = new Float64Array(G);
        push(Float64Array.of(1), q, 0, move(t.grid, st.s[u], age[u] + 1));
        dist[u] = q;
        exact[u] = false;
        age[u] = 0;
      } else [dist[u], age[u]] = stepDist(t, dist[u], true, age[u]);
    }
  }
  return h;
}
