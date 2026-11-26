import { describe, expect, it } from "vitest";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub";
import { DAY_MS, dayStartMs, latticeDay, migrate, newGame } from "./game";
import { S0 } from "./memory";
import { Model, planDay, SimState } from "./planner";
import { deficitBounds, generalBounds, leafDeficit } from "./prefix";

const stub = normalize(STUB);
const model = new Model(stub);
const BUDGET = 15; // the stub's hold regime (course-schedule.test.ts)
const first = stub[0].unit!;

describe("regime-H leaves (note 49)", () => {
  it("score by the prefix midpoint when the prefix continuation applies", () => {
    const st = SimState.from(model, { [first]: { s: S0, last: 100 } }, 101);
    const p = deficitBounds(model, st, BUDGET)!;
    expect(p.lo).toBeLessThanOrEqual(p.hi);
    expect(leafDeficit(model, st, BUDGET)).toEqual({ value: (p.lo + p.hi) / 2, prefix: true });
    expect(planDay(model, st, BUDGET, 1).leaves).toBe("prefix");
  });

  it("score by the general continuation's midpoint when a learned age is fractional (review game-4 F1)", () => {
    const st = SimState.from(model, { [first]: { s: S0, last: 100.5 } }, 101);
    expect(deficitBounds(model, st, BUDGET)).toBeUndefined();
    const g = generalBounds(model, st, BUDGET)!;
    expect(Number.isFinite(g.hi)).toBe(true);
    expect(g.lo).toBeLessThanOrEqual(g.hi);
    expect(leafDeficit(model, st, BUDGET)).toEqual({ value: (g.lo + g.hi) / 2, prefix: false });
    expect(planDay(model, st, BUDGET, 1).leaves).not.toBe("discounted");
  });
});

describe("saved towns move onto the day lattice (review game-4 F2)", () => {
  it("snaps old stamps to whole days and leaves lattice stamps alone", () => {
    const noon = dayStartMs(Date.UTC(2026, 10, 20, 12)) + DAY_MS / 2;
    const midnight = dayStartMs(Date.UTC(2026, 10, 22, 12));
    const g = newGame("stub");
    g.mem = { a: { s: 1, last: noon / DAY_MS }, b: { s: 1, last: midnight / DAY_MS }, c: { s: 1, last: 20_000 } };
    migrate(g);
    expect(g.mem.a.last).toBe(latticeDay(noon) + 1);
    expect(g.mem.b.last).toBe(latticeDay(midnight));
    expect(g.mem.c.last).toBe(20_000);
    const again = JSON.parse(JSON.stringify(g.mem));
    migrate(g);
    expect(g.mem).toEqual(again);
  });
});
