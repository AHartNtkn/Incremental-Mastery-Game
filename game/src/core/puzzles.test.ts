import { describe, expect, it } from "vitest";
import { addSolution, chartArea, gap, puzzleBonus, scaled } from "./puzzles";
import { Session } from "../../../interfaces/src/engine/session";
import { puzzleItem, scoresOf } from "../../../interfaces/src/engine/puzzle";
import { puzzleUnits } from "../content/monuments";
import { CATALOG, PUZZLES } from "../content/stub";
import { buyMonument, canBuyMonument, newCoins, puzzleFactor, puzzleGain, recordSolution, setCoinSchedule, setPuzzles, currentSchedule } from "./coins";

const B = [{ worst: 30, ideal: 24 }, { worst: 4, ideal: 1 }, { worst: 12, ideal: 6 }];

describe("a puzzle pays on the area its solutions cover on its radial chart (design.md A9)", () => {
  it("scales a score into its metric's unit interval, either direction, clipped at the reference point", () => {
    expect(scaled(27, 30, 24)).toBe(0.5);
    expect(scaled(40, 30, 24)).toBe(0);
    expect(scaled(8, 0, 10)).toBe(0.8);
  });
  it("measures the share of the chart the polygons cover together, exactly", () => {
    expect(chartArea([[1, 1, 1]])).toBe(1);
    expect(chartArea([[0.5, 0.5, 0.5]])).toBeCloseTo(0.25, 12);
    // a triangle with one vertex at the centre covers one of the three sectors
    expect(chartArea([[1, 1, 0]])).toBeCloseTo(1 / 3, 12);
    // two such triangles: two sectors
    expect(chartArea([[1, 1, 0], [0, 1, 1]])).toBeCloseTo(2 / 3, 12);
    // a polygon inside another adds nothing
    expect(chartArea([[1, 1, 1], [0.5, 0.2, 0.9]])).toBeCloseTo(1, 12);
    // crossing edges: in each sector the union is bounded by the outer of the two edges
    const square = chartArea([[1, 0.5, 0.5, 0.5]]), other = chartArea([[0.5, 1, 0.5, 0.5]]), both = chartArea([[1, 0.5, 0.5, 0.5], [0.5, 1, 0.5, 0.5]]);
    expect(both).toBeGreaterThan(Math.max(square, other));
    expect(both).toBeLessThan(square + other);
    expect(() => chartArea([[1, 1]])).toThrow(/three spokes/);
  });
  it("is 1 with no solution, 0 at the ideal point", () => {
    expect(gap([], B)).toBe(1);
    expect(gap([[24, 1, 6]], B)).toBeCloseTo(0, 12);
  });
  it("rises for every non-dominated solution and never falls (monotone and strict)", () => {
    let front: number[][] = [];
    let g = gap(front, B);
    for (const s of [[28, 1, 8], [24, 3, 6], [26, 2, 9], [29, 4, 12], [25, 1, 8]]) {
      const next = addSolution(front, s, B);
      const g2 = gap(next, B);
      const dominated = front.some((f) => f[0] <= s[0] && f[1] <= s[1] && f[2] <= s[2]);
      if (dominated) expect(g2).toBe(g); else expect(g2).toBeLessThan(g);
      front = next; g = g2;
    }
    // [28, 1, 8] is dominated by [25, 1, 8] and is dropped from what is kept
    expect(front).toContainEqual([25, 1, 8]);
    expect(front).not.toContainEqual([28, 1, 8]);
  });
  it("pays nothing at the reference point, the full step at the curated best, and more beyond it (note 85 §1)", () => {
    expect(puzzleBonus(0.2, 1, 0.3, 0.1)).toBeCloseTo(0, 12);
    expect(puzzleBonus(0.2, 0.3, 0.3, 0.1)).toBeCloseTo(0.2, 12);
    expect(puzzleBonus(0.2, 0, 0.3, 0.1)).toBeGreaterThan(0.2);
    expect(() => puzzleBonus(0.2, 0.5, 0.3, 0.4)).toThrow(/ε/);
    expect(() => puzzleBonus(0.2, 0.5, 0.3, 0)).toThrow(/ε/);
  });
});

describe("the puzzle slot runs the puzzle's moves only, in play mode (note 76 Prop. 8 conditions 1, 2)", () => {
  const p = PUZZLES.field;
  it("offers exactly the puzzle's move kinds and keeps every move, graded or not", () => {
    const item = puzzleItem(p, puzzleUnits(p, CATALOG));
    const s = new Session(CATALOG, item, "play");
    expect(new Set(s.offers().map((m) => m.kind))).toEqual(new Set(p.moves));
    expect(s.commit({ kind: "resize.area", args: [2, 3] }).accepted).toBe(true);
    expect(s.submit().ok).toBe(false);
    expect(s.commit({ kind: "resize.area", args: [4, 9] }).accepted).toBe(true);
    expect(s.submit().ok).toBe(true);
    expect(scoresOf(p, s.state, s.moves)).toEqual([26, 2, 9]);
  });
});

describe("monuments are bought with coins and open their puzzle (note 88 §4c Rule M″)", () => {
  const saved = currentSchedule();
  const terms = { field: { monument: "m", bounds: PUZZLES.field.metrics.map((x) => ({ worst: x.worst, ideal: x.ideal })), gBest: gap(PUZZLES.field.curated, B), epsilon: PUZZLES.field.epsilon } };
  it("buys at the schedule's price once open, then pays the puzzle's bonus into F, backdated to every base coin paid", () => {
    setCoinSchedule({ ...saved, bonuses: { field: 0.5 }, monuments: { m: 100 } });
    setPuzzles(terms);
    let c = { ...newCoins(0), m: 150, base: 1000 };
    expect(canBuyMonument(c, "m", false)).toBe(false);
    expect(() => buyMonument(c, "m", false)).toThrow(/not open/);
    expect(canBuyMonument(c, "m", true)).toBe(true);
    expect(() => recordSolution(c, "field", [26, 1, 9])).toThrow(/not bought/);
    c = buyMonument(c, "m", true);
    expect(c.m).toBe(50);
    expect(() => buyMonument(c, "m", true)).toThrow(/already/);
    expect(puzzleFactor(c)).toBe(1);
    c = recordSolution(c, "field", [24, 1, 6]);
    // the curated best is the ideal point here, so the full step is paid there
    expect(puzzleGain(c, "field")).toBeCloseTo(0.5, 12);
    expect(puzzleFactor(c)).toBeCloseTo(1.5, 12);
    // the 1000 base coins already paid are paid 0.5 more, over the next day (theory/161 §8)
    expect(c.catchUp).toEqual([{ from: 0, size: 500 }]);
    expect(recordSolution(c, "field", [24, 1, 6]).catchUp).toHaveLength(1);
    setCoinSchedule(saved);
    setPuzzles({});
  });
  it("is not for sale while the schedule prices no monument", () => {
    setCoinSchedule({ ...saved, monuments: {} });
    expect(canBuyMonument({ ...newCoins(0), m: 1e9 }, "m", true)).toBe(false);
    expect(() => buyMonument({ ...newCoins(0), m: 1e9 }, "m", true)).toThrow(/not priced/);
    setCoinSchedule(saved);
  });
});
