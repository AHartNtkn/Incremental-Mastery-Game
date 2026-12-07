import { describe, expect, it } from "vitest";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";
import { basketAt, courseActions, courseSchedule, phaseOf, type RotateSchedule } from "./course-schedule";
import { recall, S0, sLapse, sSuccess } from "./memory";
import { Model, mulberry32, planDay, SimState } from "./planner";
import { maintenanceValue, relativeTable } from "./relative-value";
import { rDayFlat } from "./value";

const model = new Model(normalize(STUB));
const BUDGET = 10; // the stub's rotate regime (course-schedule.test.ts)
const schedule = courseSchedule(model, BUDGET) as RotateSchedule;

/** A maintenance state at day t with the given stabilities, every unit last stamped `ago` days before t. */
function state(t: number, s: number[], ago: number): SimState {
  const mem = Object.fromEntries(model.units.map((u, k) => [u, { s: s[k % s.length], last: t - ago, mastered: true }]));
  return SimState.from(model, mem, t);
}

/**
 * The Poisson equation h(x) = r(x) − g(π) + E[h(X₁) | x, π] (note 75 §3), with E taken by
 * enumerating every outcome of the day's reviews exactly. Both sides share μ_φ(r) and c_φ, so this
 * checks the grid and the leaf's recursion, not the stationary law; the gain test above checks that.
 * Truncated at T days on the left and T − 1 on the right, the identity is exact but for the grid.
 */
function poissonRight(x: SimState, days: number): number {
  const g = relativeTable(model, schedule, BUDGET).g;
  const units = [...new Set(basketAt(schedule, phaseOf(schedule, x.t)).flatMap((i) => model.K[i]))];
  let e = 0;
  for (let mask = 0; mask < 1 << units.length; mask++) {
    const y = x.copy();
    let p = 1;
    units.forEach((u, j) => {
      const r = recall(x.s[u], x.t + 1 - x.last[u]);
      const ok = (mask >> j) & 1;
      p *= ok ? r : 1 - r;
      y.s[u] = ok ? sSuccess(x.s[u], r) : Math.min(x.s[u], sLapse(x.s[u], r));
      y.last[u] = x.t + 1;
    });
    y.t = x.t + 1;
    e += p * maintenanceValue(model, y, schedule, BUDGET, days - 1);
  }
  return rDayFlat(model, x) - g + e;
}

describe("the basket rule's relative value (note 75 §5)", () => {
  it("has phase offsets that close around the cycle and a gain within the course's ceiling", () => {
    const t = relativeTable(model, schedule, BUDGET);
    expect(t.c[0]).toBe(0);
    const around = Array.from(t.muR).reduce((a, mu) => a + (mu - t.g), 0);
    expect(Math.abs(around)).toBeLessThan(1e-9);
    expect(t.g).toBeGreaterThan(0);
    expect(t.g).toBeLessThanOrEqual(model.N);
  });

  it("has the gain of a long simulation of the basket rule (an oracle for μ_φ and g that shares neither)", () => {
    // The basket rule's days by the model's rules, written out here: judge and stamp at the day's end (the next day start).
    const rng = mulberry32(11), x = state(0, [S0], 1);
    const burn = 2000, days = 40000;
    let total = 0;
    for (let d = 0; d < burn + days; d++) {
      if (d >= burn) total += rDayFlat(model, x);
      const units = new Set(courseActions(model, x, schedule).flatMap((a) => model.K[a.node]));
      for (const u of units) {
        const r = recall(x.s[u], x.t + 1 - x.last[u]);
        x.s[u] = rng() < r ? sSuccess(x.s[u], r) : Math.min(x.s[u], sLapse(x.s[u], r));
        x.last[u] = x.t + 1;
      }
      x.t++;
    }
    expect(Math.abs(total / days - relativeTable(model, schedule, BUDGET).g)).toBeLessThan(1e-3);
  });

  for (const [name, s, ago] of [["fresh lessons", [S0], 1], ["mixed stabilities", [S0, 30, 400, 3650], 3], ["long unreviewed", [2, 9], 12]] as const) {
    it(`satisfies the Poisson equation on basket and rest days: ${name}`, () => {
      for (const t of [100, 101, 102, 103]) {
        const x = state(t, [...s], ago);
        const T = 4 * relativeTable(model, schedule, BUDGET).P;
        const lhs = maintenanceValue(model, x, schedule, BUDGET, T), rhs = poissonRight(x, T);
        expect(Math.abs(lhs - rhs)).toBeLessThan(1e-3 * Math.max(1, Math.abs(lhs)));
      }
    });
  }

  it("scores regime-L days undiscounted with the relative value, π's own day winning ties", () => {
    const empty = planDay(model, SimState.from(model, {}, 100), BUDGET, 1);
    expect(empty.leaves).toBe("relative");
    const held = planDay(model, state(100, [S0, 30], 1), BUDGET, 1);
    expect(held.leaves).toBe("relative");
    expect(Object.keys(held.candidates)).toContain(held.candidate);
  });
});
