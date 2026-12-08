// Note 166 §3: a steady player's inspiration income against design.md A4's floor player (theory/160), on
// grade 4's N = 285. Run from game/: npx tsx ../docs/theory/166-typical-income.ts
// A steady player passes L lessons a day and does every review on its due day; a review succeeds with FSRS-6's
// own recall at that age (rated Good) and lapses otherwise. f_L(n): the town's Σ ln(1 + I) when lesson n + 1 is
// bought, over the floor player's n·ln(1 + I₀). Averaged in logs over 20 seeds.
import { S0, sSuccess, sLapse, recall, nextInterval, D_LESSON, nextD } from "../../game/src/core/memory";

const N = 285, SEEDS = 20, paces = [1, 2, 3, 5, 10];
const rng = (seed: number) => () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
type U = { s: number; d: number; last: number; due: number };

function ratios(L: number, seed: number): number[] {
  const rand = rng(seed), us: U[] = [], out: number[] = [];
  for (let day = 0; us.length < N; day++) {
    for (const u of us) if (u.due <= day) {
      const r = recall(u.s, day - u.last);
      if (rand() < r) { u.s = sSuccess(u.s, u.d, r); u.d = nextD(u.d, 3); } else { u.s = sLapse(u.s, u.d, r); u.d = nextD(u.d, 1); }
      u.last = day; u.due = day + nextInterval(u.s);
    }
    for (let k = 0; k < L && us.length < N; k++) {
      const n = us.length;
      if (n > 0) out[n] = us.reduce((a, u) => a + Math.log1p(nextInterval(u.s)), 0) / (n * Math.log1p(nextInterval(S0)));
      us.push({ s: S0, d: D_LESSON, last: day, due: day + nextInterval(S0) });
    }
  }
  return out;
}

const lnf: Record<number, number[]> = {};
for (const L of paces) {
  const acc: number[] = [];
  for (let s = 1; s <= SEEDS; s++) ratios(L, s * 97).forEach((x, n) => (acc[n] = (acc[n] ?? 0) + Math.log(x) / SEEDS));
  lnf[L] = acc;
}

// Current prices (theory/160 §4, R = 24): ρ_floor(n) = (n/R)·e^{−a(n−R)}; a steady player's ρ is f_L(n) times that.
const R = 24, a = Math.log((N - 1) / R) / (N - 1 - R), r = 1.0519 * Math.exp(a);
const buys = (x: number) => Math.log(1 + x * (r - 1)) / Math.log(r);
for (const L of paces) {
  let lo = Infinity, hi = 0;
  for (let n = R; n <= N - 1; n++) { const x = Math.exp(lnf[L][n]) * (n / R) * Math.exp(-a * (n - R)); lo = Math.min(lo, x); hi = Math.max(hi, x); }
  console.log(`${L} lessons a day: income over floor at n = 50, 100, 284: ${[50, 100, 284].map((n) => Math.exp(lnf[L][n]).toFixed(2)).join(", ")}; a day buys ${lo.toFixed(2)}–${hi.toFixed(2)} next prices, at most ${buys(hi).toFixed(1)} skills`);
}

// The least spread any one price line P₁·r^n can leave across these paces (Chebyshev fit of ln ρ over n ≥ R and L).
for (const R0 of [1, 10, 24]) {
  let D = Infinity;
  for (let b = 0; b < 0.1; b += 0.0002) {
    let lo = Infinity, hi = -Infinity;
    for (const L of paces) for (let n = R0; n <= N - 1; n++) { const g = lnf[L][n] + Math.log(n) - b * n; lo = Math.min(lo, g); hi = Math.max(hi, g); }
    D = Math.min(D, (hi - lo) / 2);
  }
  console.log(`start ${R0}: best single price line leaves paces 1–10 a day between ×${Math.exp(-D).toFixed(2)} and ×${Math.exp(D).toFixed(2)} of one next price`);
}
