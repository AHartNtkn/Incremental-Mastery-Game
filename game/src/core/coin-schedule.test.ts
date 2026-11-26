// The coin schedule (note 85 Rules S and M, note 88 Rule B′). Each test is an independent oracle: a closed
// form worked by hand for a path simple enough to solve, or the defining inequalities checked directly.
import { describe, expect, it } from "vitest";
import { coinSchedule, referenceRun, ruleBPrime, ruleS, type ReferencePath, type ReferenceRun } from "./coin-schedule";
import { COIN_BASE_PRODUCTION as u, COIN_RETURN_DAYS } from "./constants.generated";

const K = 1.5; // test inputs, not values of k or δ₊: both are open (note 88 §2)
const LEAD = 7;
const days = 20;
const flat = (n: number) => Array.from({ length: n }, (_, j) => ({ mbar: 1, L: j * j }));
const one: ReferencePath = { returns: flat(days), buildings: [{ id: "a", at: 0 }], monuments: [], puzzles: [] };

describe("what is missing", () => {
  it("offers only the free, ungated opening and names every missing input", () => {
    const s = coinSchedule({});
    expect(s.levels).toEqual([{ price: 0, gate: 0 }]);
    expect(s.missing.join(" ")).toMatch(/reference path/);
    expect(s.missing.join(" ")).toMatch(/level factor k/);
    expect(s.missing.join(" ")).toMatch(/gate lead/);
    expect(coinSchedule({ path: one, k: K }).levels).toHaveLength(1);
    const m = coinSchedule({ path: { ...one, monuments: [{ id: "w", opens: 3 }] }, k: K, gateLead: LEAD });
    expect(m.levels).toHaveLength(1);
    expect(m.missing.join(" ")).toMatch(/D_j of monuments w/);
  });
});

describe("Rule S", () => {
  // One building, m̄ = 1: the opening is free at t = 0; then each return's coins are exactly one day of the
  // income since the last level, which is the next level's price. So level ℓ ≥ 2 is bought at return ℓ − 1
  // for δ₋ · u · k^(ℓ − 2), ℓ_max is the number of returns, and τ(ℓ) = L at t_ℓ − δ₊.
  it("prices each level at one day of the reference's income when it is due, gated a week earlier", () => {
    const s = coinSchedule({ path: one, k: K, gateLead: LEAD });
    expect(s.levels).toHaveLength(days);
    s.levels.forEach((lv, i) => {
      const l = i + 1;
      expect(lv.price).toBeCloseTo(l === 1 ? 0 : COIN_RETURN_DAYS * u * K ** (l - 2), 9);
      const t = (l - 1) * COIN_RETURN_DAYS, at = t - LEAD;
      expect(lv.gate).toBe(at < 0 ? 0 : (at / COIN_RETURN_DAYS) ** 2);
    });
  });

  it("opens every building free, and a late building catches up on the same prices, cheapest first", () => {
    const path: ReferencePath = { ...one, buildings: [{ id: "a", at: 0 }, { id: "b", at: 6 }] };
    const run = referenceRun(path, K, {});
    // b is opened free on its first return and then buys a's old levels, each at its first price.
    const at6 = run.returns[6];
    expect(at6.levels[1]).toBeGreaterThan(1);
    expect(at6.levels[1]).toBeLessThanOrEqual(at6.levels[0]);
    expect(run.prices[0]).toBe(0);
    for (let i = 1; i < run.prices.length; i++) expect(run.prices[i]).toBeGreaterThan(run.prices[i - 1]);
    // levels and coins: what was spent is what was earned less what is held
    const earned = run.returns.slice(0, -1).reduce((a, r) => a + r.income * COIN_RETURN_DAYS, 0);
    const spent = run.returns.at(-1)!.levels.reduce((a, l) => a + run.prices.slice(0, l).reduce((x, y) => x + y, 0), 0);
    expect(spent + run.returns.at(-1)!.coins).toBeCloseTo(earned, 6);
  });
});

describe("Rule M", () => {
  it("prices a monument at D_j days of income when it opens and saves for it", () => {
    const run = referenceRun({ ...one, monuments: [{ id: "w", opens: 5 }] }, K, { w: 3 });
    const y5 = u * K ** 4; // level 5 bought at return 4, so income at return 5 is u·k^4
    expect(run.monumentPrice.w).toBeCloseTo(3 * y5, 9);
    // it holds y5 at return 5 (one day of that income since level 5) and saves: 3·y5 at return 7, no level between
    expect(run.monumentBought.w).toBe(7 * COIN_RETURN_DAYS);
    expect(run.returns[7].levels[0]).toBe(5);
    expect(run.returns[8].levels[0]).toBe(6);
  });

  it("refuses a monument the reference would buy after completion", () => {
    expect(() => referenceRun({ ...one, monuments: [{ id: "w", opens: days - 2 }] }, K, { w: 5 })).toThrow(/after completion/);
  });
});

describe("Rule B′", () => {
  const run = (shares: number[]): ReferenceRun => ({
    prices: [], times: [], monumentPrice: {}, monumentBought: {},
    returns: shares.map((s, j) => ({ t: j, income: 1, coins: 0, shareMax: s, levels: [] })),
  });

  it("is c / (1 − c(P − 1)) for P puzzles open together at constant c", () => {
    const c = (K - 1) * 0.3;
    const b = ruleBPrime(run([0.3, 0.3]), { p: 0, q: 0, r: 0 }, K);
    for (const p of ["p", "q", "r"]) expect(b[p]).toBeCloseTo(c / (1 - c * 2), 12);
  });

  it("is the least vector meeting every inequality: each is met, and each positive step is tight somewhere", () => {
    const shares = [1, 0.6, 0.5, 0.3, 0.25, 0.2];
    const opens = { p: 0, q: 2, r: 3, s: 3 };
    const b = ruleBPrime(run(shares), opens, K);
    for (const p of Object.keys(opens)) {
      let tight = false;
      shares.forEach((s, t) => {
        const open = Object.keys(opens).filter((q) => opens[q as keyof typeof opens] <= t);
        if (!open.includes(p)) return;
        const need = (K - 1) * s * (1 + open.filter((q) => q !== p).reduce((a, q) => a + b[q], 0));
        expect(b[p]).toBeGreaterThanOrEqual(need - 1e-12);
        if (Math.abs(b[p] - need) < 1e-12) tight = true;
      });
      expect(tight).toBe(true);
    }
  });

  it("refuses k where no finite budget exists, c(t)·(P(t) − 1) ≥ 1", () => {
    expect(() => ruleBPrime(run([1]), { p: 0, q: 0, r: 0 }, 1.5)).toThrow(/no finite/);
  });
});
