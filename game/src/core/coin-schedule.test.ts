// The coin schedule (note 85 Rules S and M; note 88 Rule B′, §4 Prop. 4, §§4a–4b). Each test is an
// independent oracle: a closed form worked by hand for a path simple enough to solve, or the defining
// equations and inequalities checked directly on the result.
import { describe, expect, it } from "vitest";
import { coinSchedule, innerBudget, leaveOneOut, levelFactor, puzzleOpenings, referenceRun, ruleBPrime, spacing, type ReferencePath, type ReferenceRun } from "./coin-schedule";
import { COIN_BASE_PRODUCTION as u, COIN_GATE_LEAD_DAYS as h, COIN_RETURN_DAYS as dm } from "./constants.generated";

const K = 1.5; // a test input to the reference run, not a value of k
const LMAX = 12; // the authored count of levels the tests use
const days = 20;
const flat = (n: number) => Array.from({ length: n }, (_, j) => ({ mbar: 1, L: j * j }));
const one: ReferencePath = { returns: flat(days), buildings: [{ id: "a", at: 0 }], monuments: [], puzzles: [] };
const town: ReferencePath = { returns: flat(41), buildings: [{ id: "a", at: 0 }, { id: "b", at: 5 }, { id: "c", at: 12 }], monuments: [], puzzles: [{ id: "p", opens: 0 }] };
const up = (d: number) => d + d * Number.EPSILON * 2;

describe("what is missing", () => {
  it("offers only the free, ungated opening and names every missing input", () => {
    const s = coinSchedule({});
    expect(s.levels).toEqual([{ price: 0, gate: 0 }]);
    expect(s.missing.join(" ")).toMatch(/reference path/);
    expect(s.missing.join(" ")).toMatch(/levels per building/);
  });
});

describe("Rule S", () => {
  // One building, m̄ = 1, spacing d = δ₋: the opening is free at t = 0; then each return's coins are exactly
  // one day of the income since the last level, which is the next level's price. So level ℓ ≥ 2 is bought at
  // return ℓ − 1 for δ₋ · u · k^(ℓ − 2), until ℓ_max.
  it("prices each level at d days of the reference's income when it is due", () => {
    const run = referenceRun(one, K, {}, dm, LMAX);
    expect(run.prices).toHaveLength(LMAX);
    run.prices.forEach((p, i) => expect(p).toBeCloseTo(i === 0 ? 0 : dm * u * K ** (i - 1), 9));
    expect(run.finish).toBe((LMAX - 1) * dm);
  });

  it("gates each level at L_ref(t_ℓ − δ₊)", () => {
    const s = coinSchedule({ path: town, levels: LMAX });
    const inner = innerBudget(town, s.k!, LMAX);
    s.levels.forEach((lv, i) => {
      const at = inner.run.times[i] - h;
      expect(lv.gate).toBe(at < 0 ? 0 : town.returns[Math.floor(at / dm)].L);
    });
  });

  it("prices on the puzzling reference: a puzzle open from the start scales every price by 1 + B̄", () => {
    const plain = referenceRun(one, K, {}, dm, LMAX), withP = referenceRun({ ...one, puzzles: [{ id: "p", opens: 0 }] }, K, { p: 0.5 }, dm, LMAX);
    expect(withP.prices.length).toBe(plain.prices.length);
    withP.prices.forEach((p, i) => expect(p).toBeCloseTo(plain.prices[i] * 1.5, 6));
  });

  it("opens every building free, and a late building catches up on the same prices, cheapest first", () => {
    const run = referenceRun({ ...one, buildings: [{ id: "a", at: 0 }, { id: "b", at: 6 }] }, K, {}, dm, LMAX);
    const at6 = run.returns[6];
    expect(at6.levels[1]).toBeGreaterThan(1);
    expect(at6.levels[1]).toBeLessThanOrEqual(at6.levels[0]);
    expect(run.prices[0]).toBe(0);
    for (let i = 1; i < run.prices.length; i++) expect(run.prices[i]).toBeGreaterThan(run.prices[i - 1]);
    const earned = run.returns.slice(0, -1).reduce((a, r) => a + r.income * dm, 0);
    const spent = run.returns.at(-1)!.levels.reduce((a, l) => a + run.prices.slice(0, l).reduce((x, y) => x + y, 0), 0);
    expect(spent + run.returns.at(-1)!.coins).toBeCloseTo(earned, 6);
  });
});

describe("the spacing d (note 88 §4b)", () => {
  it("is the largest d at which every level is bought by t_c + δ₋", () => {
    const end = (town.returns.length - 1) * dm;
    const { d, run } = spacing(town, K, {}, LMAX);
    expect(run.finish).toBeLessThanOrEqual(end);
    expect(referenceRun(town, K, {}, up(d), LMAX).finish).toBeGreaterThan(end);
  });
});

describe("Rule M (note 88 §4c)", () => {
  const withMon: ReferencePath = { ...town, monuments: [{ id: "w", opens: 20 }], puzzles: [{ id: "p", opens: 0 }, { id: "q", monument: "w" }] };

  it("opens each monument free at the return its puzzle's units are learned, and its puzzle with it", () => {
    const run = referenceRun(withMon, K, {}, dm, LMAX);
    expect(run.monumentBought.w).toBe(20 * dm);
    expect(puzzleOpenings(withMon, run).q).toBe(20 * dm);
    // free: the coins are those of the same town with no monument
    const plain = referenceRun({ ...withMon, monuments: [], puzzles: [{ id: "p", opens: 0 }] }, K, {}, dm, LMAX);
    expect(run.returns.map((r) => r.coins)).toEqual(plain.returns.map((r) => r.coins));
  });

  it("a priced monument is saved for, and opens its puzzle when bought", () => {
    const run = referenceRun(withMon, K, {}, dm, LMAX, { id: "w", price: "coins" });
    // priced at the coins on hand when it opens, it is bought at that return (coins ≥ price)
    expect(run.monumentBought.w).toBe(20 * dm);
    expect(run.returns[20].coins).toBeLessThanOrEqual(referenceRun(withMon, K, {}, dm, LMAX).returns[20].coins);
  });

  it("refuses a monument that opens after completion", () => {
    expect(() => referenceRun({ ...town, monuments: [{ id: "w", opens: town.returns.length - 1 }] }, K, {}, dm, LMAX)).toThrow(/after completion/);
  });

  it("refuses when pricing a monument would give a smaller budget than leaving it free", () => {
    const free = levelFactor(withMon, LMAX).inner.F;
    const smaller = (["level", "coins"] as const).filter((price) => levelFactor(withMon, LMAX, { id: "w", price }).inner.F < free);
    const s = coinSchedule({ path: withMon, levels: LMAX });
    if (smaller.length) expect(s.missing[0]).toMatch(/pricing monument w .* gives a smaller budget/);
    else expect(s.missing).toEqual([]);
  });
});

describe("the budget (note 88 §4a (b))", () => {
  it("a_p = (h − δ₋)/(I_p + h), I_p the base production from o_p to t_c over X_c, h = δ₊", () => {
    const run = referenceRun(town, K, {}, dm, LMAX);
    const tc = (town.returns.length - 2) * dm, Xc = run.returns.find((r) => r.t === tc)!.base;
    for (const o of [0, 7, 30, tc]) {
      let area = 0;
      for (const r of run.returns) if (r.t >= o && r.t < tc) area += r.base * dm;
      expect(leaveOneOut(town, run, { p: o }).p).toBeCloseTo((h - dm) / (area / Xc + h), 12);
    }
  });

  it("F* is a fixed point of Φ, and the steps B̄_p = a_p·F* sum to F* − 1", () => {
    const inner = innerBudget(town, K, LMAX);
    const a = leaveOneOut(town, inner.run, puzzleOpenings(town, inner.run));
    expect(1 / (1 - Object.values(a).reduce((x, y) => x + y, 0))).toBeCloseTo(inner.F, 9);
    const s = coinSchedule({ path: town, levels: LMAX });
    expect(Object.values(s.bonuses).reduce((x, y) => x + y, 0)).toBeCloseTo(s.budget! - 1, 9);
  });

  it("refuses while the puzzles' shares reach 1, naming every puzzle latest-opening first", () => {
    const tc = town.returns.length - 2;
    const s = coinSchedule({ path: { ...town, puzzles: [{ id: "early", opens: 2 }, { id: "late", opens: tc }, { id: "later", opens: tc }] }, levels: LMAX });
    expect(s.levels).toHaveLength(1);
    expect(s.missing[0]).toMatch(/a = 0\.857142857142857\d*\); .*; early/);
  });
});

describe("the level factor (note 88 §4 (c), §4b)", () => {
  it("is k = F*(k)^(1/(ℓ_max − 1)), and the schedule meets Rule B′", () => {
    const { k, inner } = levelFactor(town, LMAX);
    expect(k).toBeGreaterThan(1);
    expect(Math.pow(inner.F, 1 / (LMAX - 1))).toBe(k);
    const s = coinSchedule({ path: town, levels: LMAX });
    expect(s.missing).toEqual([]);
    expect(s.levels).toHaveLength(LMAX);
    const floor = ruleBPrime(inner.run, inner.opens, k);
    for (const p of Object.keys(floor)) expect(s.bonuses[p]).toBeGreaterThanOrEqual(floor[p]);
  });

  it("is 1, reported, for a course without puzzles", () => {
    const s = coinSchedule({ path: { ...town, puzzles: [] }, levels: LMAX });
    expect(s.k).toBe(1);
    expect(s.notes.join(" ")).toMatch(/no puzzles/);
  });
});

describe("Rule B′", () => {
  const run = (shares: number[]): ReferenceRun => ({
    prices: [], times: [], monumentBought: {}, finish: Infinity,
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
