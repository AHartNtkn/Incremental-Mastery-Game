// The coin schedule (note 85 Rules S and M, note 88 Rule B′ and §4 Prop. 4). Each test is an independent
// oracle: a closed form worked by hand for a path simple enough to solve, or the defining equations and
// inequalities checked directly on the result.
import { describe, expect, it } from "vitest";
import { coinSchedule, innerBudget, leaveOneOut, levelFactor, puzzleOpenings, referenceRun, ruleBPrime, type ReferencePath, type ReferenceRun } from "./coin-schedule";
import { COIN_BASE_PRODUCTION as u, COIN_GATE_LEAD_DAYS, COIN_RETURN_DAYS } from "./constants.generated";

const K = 1.5; // a test input to the reference run, not a value of k
const days = 20;
const flat = (n: number) => Array.from({ length: n }, (_, j) => ({ mbar: 1, L: j * j }));
const one: ReferencePath = { returns: flat(days), buildings: [{ id: "a", at: 0 }], monuments: [], puzzles: [] };
const town: ReferencePath = { returns: flat(40), buildings: [{ id: "a", at: 0 }, { id: "b", at: 5 }, { id: "c", at: 12 }], monuments: [], puzzles: [{ id: "p", opens: 0 }] };

describe("what is missing", () => {
  it("offers only the free, ungated opening and names every missing input", () => {
    const s = coinSchedule({});
    expect(s.levels).toEqual([{ price: 0, gate: 0 }]);
    expect(s.missing.join(" ")).toMatch(/reference path/);
    const m = coinSchedule({ path: { ...one, monuments: [{ id: "w", opens: 3 }] } });
    expect(m.levels).toHaveLength(1);
    expect(m.missing.join(" ")).toMatch(/D_j of monuments w/);
  });
});

describe("Rule S", () => {
  // One building, m̄ = 1: the opening is free at t = 0; then each return's coins are exactly one day of the
  // income since the last level, which is the next level's price. So level ℓ ≥ 2 is bought at return ℓ − 1
  // for δ₋ · u · k^(ℓ − 2), ℓ_max is the number of returns, and τ(ℓ) = L at t_ℓ − δ₊.
  const gateOf = (l: number) => { const at = (l - 1) * COIN_RETURN_DAYS - COIN_GATE_LEAD_DAYS; return at < 0 ? 0 : (at / COIN_RETURN_DAYS) ** 2; };

  it("prices each level at one day of the reference's income when it is due, gated δ₊ earlier", () => {
    const run = referenceRun(one, K, {});
    expect(run.prices).toHaveLength(days);
    run.prices.forEach((p, i) => expect(p).toBeCloseTo(i === 0 ? 0 : COIN_RETURN_DAYS * u * K ** (i - 1), 9));
    // a course with no puzzles: k = 1, reported, and every level past the opening costs δ₋·u
    const s = coinSchedule({ path: one });
    expect(s.k).toBe(1);
    expect(s.notes.join(" ")).toMatch(/no puzzles/);
    s.levels.forEach((lv, i) => {
      expect(lv.price).toBeCloseTo(i === 0 ? 0 : COIN_RETURN_DAYS * u, 9);
      expect(lv.gate).toBe(gateOf(i + 1));
    });
  });

  it("prices on the puzzling reference: a puzzle open from the start scales every price by 1 + B̄", () => {
    const plain = referenceRun(one, K, {}), withP = referenceRun({ ...one, puzzles: [{ id: "p", opens: 0 }] }, K, {}, { p: 0.5 });
    expect(withP.prices.length).toBe(plain.prices.length);
    withP.prices.forEach((p, i) => expect(p).toBeCloseTo(plain.prices[i] * 1.5, 6));
  });

  it("opens every building free, and a late building catches up on the same prices, cheapest first", () => {
    const run = referenceRun({ ...one, buildings: [{ id: "a", at: 0 }, { id: "b", at: 6 }] }, K, {});
    const at6 = run.returns[6];
    expect(at6.levels[1]).toBeGreaterThan(1);
    expect(at6.levels[1]).toBeLessThanOrEqual(at6.levels[0]);
    expect(run.prices[0]).toBe(0);
    for (let i = 1; i < run.prices.length; i++) expect(run.prices[i]).toBeGreaterThan(run.prices[i - 1]);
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

describe("the budget (note 88 §4 (b))", () => {
  it("a_p = h/(I_p + h), I_p the base production from o_p to t_c over X_c, h = δ₊", () => {
    const run = referenceRun(town, K, {});
    const last = run.returns.at(-1)!;
    for (const o of [0, 7, 30]) {
      let area = 0;
      for (const r of run.returns) if (r.t >= o && r.t < last.t) area += r.base * COIN_RETURN_DAYS;
      const I = area / last.base;
      expect(leaveOneOut(run, { p: o }).p).toBeCloseTo(COIN_GATE_LEAD_DAYS / (I + COIN_GATE_LEAD_DAYS), 12);
    }
  });

  it("F* is a fixed point of Φ, and B̄_p = a_p·F*", () => {
    const inner = innerBudget(town, K, {});
    const a = leaveOneOut(inner.run, puzzleOpenings(town, inner.run));
    expect(1 / (1 - Object.values(a).reduce((x, y) => x + y, 0))).toBeCloseTo(inner.F, 9);
    // with Σ a_p = 1 − 1/F, the steps B̄_p = a_p·F sum to F − 1: the full set at the curated best is F_max
    const s = coinSchedule({ path: town });
    expect(Object.values(s.bonuses).reduce((x, y) => x + y, 0)).toBeCloseTo(s.budget! - 1, 9);
  });

  it("refuses while the puzzles' shares reach 1, naming every puzzle latest-opening first", () => {
    const s = coinSchedule({ path: { ...town, puzzles: [{ id: "early", opens: 2 }, { id: "late", opens: 39 }] } });
    expect(s.levels).toHaveLength(1);
    expect(s.missing[0]).toMatch(/late \(opens day 39, a = 1\); early/);
  });
});

describe("the level factor (note 88 §4 (c), Prop. 4)", () => {
  it("is the least k with k^(ℓ_max − 1) ≥ F*(k), with the gap reported", () => {
    const { k, inner, gap } = levelFactor(town, {});
    const L = inner.run.prices.length;
    expect(k).toBeGreaterThan(1);
    expect((L - 1) * Math.log(k) - Math.log(inner.F)).toBeGreaterThanOrEqual(-1e-12);
    expect(gap).toBeCloseTo(Math.log(k) - Math.log(inner.F) / (L - 1), 12);
    // just below k the condition fails
    const below = k * (1 - 1e-6), at = innerBudget(town, below, {});
    expect((at.run.prices.length - 1) * Math.log(below)).toBeLessThan(Math.log(at.F));
  });

  it("returns a schedule whose steps meet Rule B′", () => {
    const s = coinSchedule({ path: town });
    expect(s.missing).toEqual([]);
    const inner = innerBudget(town, s.k!, {});
    const floor = ruleBPrime(inner.run, inner.opens, s.k!);
    for (const p of Object.keys(floor)) expect(s.bonuses[p]).toBeGreaterThanOrEqual(floor[p]);
  });
});

describe("Rule B′", () => {
  const run = (shares: number[]): ReferenceRun => ({
    prices: [], times: [], monumentPrice: {}, monumentBought: {},
    returns: shares.map((s, j) => ({ t: j, income: 1, base: 1, puzzles: 0, coins: 0, shareMax: s, levels: [] })),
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
