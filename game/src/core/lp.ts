// A bounded-variable primal simplex for small dense LPs: maximize c·x subject to A x ≤ b with b ≥ 0 and
// 0 ≤ x ≤ ub (ub may be Infinity). The origin is feasible, so the slack basis starts phase two at once.
// A variable at its upper bound is carried as its complement ub − x, so every nonbasic variable sits at
// zero. Pivots take the largest reduced cost, and Bland's rule after a run of degenerate pivots, which
// rules out cycling. Used by the planner's LP candidate (planner.ts, theory/08; decision 2026-11-24
// "The scheduler is derived": "LP rounding (08) stays in as one of its candidate plans").

const EPS = 1e-9;
const DEGENERATE_RUN = 50;

export type LpResult = { x: Float64Array; value: number };

export function maximize(c: number[], A: number[][], b: number[], ub: number[]): LpResult {
  const nx = c.length, m = A.length, n = nx + m;
  const T = A.map((row, r) => {
    const t = new Float64Array(n + 1);
    for (let j = 0; j < nx; j++) t[j] = row[j];
    t[nx + r] = 1;
    t[n] = b[r];
    return t;
  });
  const d = new Float64Array(n);
  for (let j = 0; j < nx; j++) d[j] = c[j];
  const up = new Float64Array(n).fill(Infinity);
  for (let j = 0; j < nx; j++) up[j] = ub[j];
  const flipped = new Uint8Array(n);
  const basis = Array.from({ length: m }, (_, r) => nx + r);
  const isBasic = new Uint8Array(n);
  for (const j of basis) isBasic[j] = 1;
  let value = 0, degenerate = 0;
  const flipColumn = (j: number) => {
    for (let r = 0; r < m; r++) {
      T[r][n] -= up[j] * T[r][j];
      T[r][j] = -T[r][j];
    }
    value += up[j] * d[j];
    d[j] = -d[j];
    flipped[j] ^= 1;
  };
  for (;;) {
    let j = -1;
    if (degenerate < DEGENERATE_RUN) {
      let best = EPS;
      for (let k = 0; k < n; k++) if (!isBasic[k] && d[k] > best) { best = d[k]; j = k; }
    } else {
      for (let k = 0; k < n; k++) if (!isBasic[k] && d[k] > EPS) { j = k; break; }
    }
    if (j < 0) break;
    let theta = up[j], row = -1, toUpper = false;
    for (let r = 0; r < m; r++) {
      const a = T[r][j];
      if (a > EPS) {
        const t = T[r][n] / a;
        if (t < theta - EPS || (t < theta + EPS && row >= 0 && basis[r] < basis[row])) { theta = t; row = r; toUpper = false; }
      } else if (a < -EPS && up[basis[r]] < Infinity) {
        const t = (up[basis[r]] - T[r][n]) / -a;
        if (t < theta - EPS || (t < theta + EPS && row >= 0 && basis[r] < basis[row])) { theta = t; row = r; toUpper = true; }
      }
    }
    if (row < 0 && theta === Infinity) throw new Error("lp: unbounded");
    degenerate = theta < EPS ? degenerate + 1 : 0;
    if (row < 0) {
      flipColumn(j);
      continue;
    }
    const leave = basis[row];
    if (toUpper) {
      // the leaving variable reaches its upper bound: carry its complement, which then leaves at zero
      const t = T[row];
      for (let k = 0; k <= n; k++) t[k] = -t[k];
      t[n] += up[leave];
      t[leave] = 1;
      flipped[leave] ^= 1;
    }
    const p = T[row], piv = p[j];
    for (let k = 0; k <= n; k++) p[k] /= piv;
    for (let r = 0; r < m; r++) {
      if (r === row) continue;
      const f = T[r][j];
      if (f === 0) continue;
      const t = T[r];
      for (let k = 0; k <= n; k++) t[k] -= f * p[k];
    }
    const f = d[j];
    for (let k = 0; k < n; k++) d[k] -= f * p[k];
    value += f * p[n];
    basis[row] = j;
    isBasic[j] = 1;
    isBasic[leave] = 0;
  }
  const x = new Float64Array(nx);
  for (let r = 0; r < m; r++) if (basis[r] < nx) x[basis[r]] = T[r][n];
  for (let j = 0; j < nx; j++) if (flipped[j]) x[j] = up[j] - x[j];
  let v = 0;
  for (let j = 0; j < nx; j++) v += c[j] * x[j];
  return { x, value: v };
}
