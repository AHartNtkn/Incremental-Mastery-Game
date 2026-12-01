import { describe, expect, it } from "vitest";
import { maximize } from "./lp";
import { mulberry32 } from "./planner";

describe("bounded simplex", () => {
  it("solves a textbook LP", () => {
    // max 3x + 2y, x + y <= 4, x + 3y <= 6, x <= 3
    const r = maximize([3, 2], [[1, 1], [1, 3]], [4, 6], [3, Infinity]);
    expect(r.value).toBeCloseTo(11, 9);
    expect(r.x[0]).toBeCloseTo(3, 9);
    expect(r.x[1]).toBeCloseTo(1, 9);
  });

  it("matches a fine grid on random three-variable LPs, and stays feasible", () => {
    const rng = mulberry32(7);
    for (let k = 0; k < 60; k++) {
      const c = [0, 1, 2].map(() => rng() * 2 - 0.5);
      const A = [0, 1, 2].map(() => [0, 1, 2].map(() => rng() * 2 - 0.6));
      const b = [0, 1, 2].map(() => rng() * 2);
      const ub = [1, 1, rng() < 0.5 ? 1 : 2];
      const r = maximize(c, A, b, ub);
      for (let i = 0; i < 3; i++) expect(A[i].reduce((a, x, j) => a + x * r.x[j], 0)).toBeLessThanOrEqual(b[i] + 1e-7);
      r.x.forEach((x, j) => { expect(x).toBeGreaterThanOrEqual(-1e-9); expect(x).toBeLessThanOrEqual(ub[j] + 1e-9); });
      let best = -Infinity;
      const N = 40;
      for (let i = 0; i <= N; i++) for (let j = 0; j <= N; j++) for (let l = 0; l <= N; l++) {
        const x = [i * ub[0] / N, j * ub[1] / N, l * ub[2] / N];
        if (A.every((row, q) => row.reduce((a, v, t) => a + v * x[t], 0) <= b[q])) best = Math.max(best, c.reduce((a, v, t) => a + v * x[t], 0));
      }
      expect(r.value).toBeGreaterThanOrEqual(best - 1e-9);
    }
  });
});
