// The coin schedule (note 85 Rules S and M; note 88 Rule B′, §4 Prop. 4, §§4a–4d). Each test is an
// independent oracle: a closed form worked by hand for a path simple enough to solve, or the defining
// equations and inequalities checked directly on the result.
import { describe, expect, it } from "vitest";
import { coinSchedule, innerBudget, leastSufficient, leaveOneOut, levelFactor, puzzleOpenings, referenceRun, ruleBPrime, spacing, type ReferencePath, type ReferenceRun } from "./coin-schedule";
import { COIN_BASE_PRODUCTION as u, COIN_GATE_LEAD_DAYS as h, COIN_RETURN_DAYS as dm } from "./constants.generated";

const K = 1.5; // a test input to the reference run, not a value of k
const LMAX = 12; // the authored count of levels the tests use
const days = 20;
const flat = (n: number) => Array.from({ length: n }, (_, j) => ({ mbar: 1, L: j * j }));
const one: ReferencePath = { returns: flat(days), buildings: [{ id: "a", at: 0 }], monuments: [], puzzles: [] };
const town: ReferencePath = { returns: flat(41), buildings: [{ id: "a", at: 0 }, { id: "b", at: 5 }, { id: "c", at: 12 }], monuments: [], puzzles: [{ id: "p", opens: 0 }] };
const up = (d: number) => d + d * Number.EPSILON * 2;
const down = (v: number) => v - v * Number.EPSILON;
// §4d bisects both steps to adjacent doubles, so a full schedule takes seconds: compute the town's once.
const once = <T,>(f: () => T) => { let v: { x: T } | undefined; return () => (v ??= { x: f() }).x; };
const townSchedule = once(() => coinSchedule({ path: town, levels: LMAX }));
const townFactor = once(() => levelFactor(town, LMAX));
const SLOW = 600_000;

describe("what is missing", () => {
  it("offers only the free, ungated opening and names every missing input", () => {
    const s = coinSchedule({});
    expect(s.levels).toEqual([{ price: 0, gate: 0 }]);
    expect(s.missing.join(" ")).toMatch(/reference path/);
    expect(s.missing.join(" ")).toMatch(/levels per building/);
  }, SLOW);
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
  }, SLOW);

  it("gates each level at L_ref(t_ℓ − δ₊)", () => {
    const s = townSchedule();
    const inner = innerBudget(town, s.k!, LMAX);
    s.levels.forEach((lv, i) => {
      const at = inner.run.times[i] - h;
      expect(lv.gate).toBe(at < 0 ? 0 : town.returns[Math.floor(at / dm)].L);
    });
  }, SLOW);

  it("prices on the puzzling reference: a puzzle open from the start scales every price by 1 + B̄", () => {
    const plain = referenceRun(one, K, {}, dm, LMAX), withP = referenceRun({ ...one, puzzles: [{ id: "p", opens: 0 }] }, K, { p: 0.5 }, dm, LMAX);
    expect(withP.prices.length).toBe(plain.prices.length);
    withP.prices.forEach((p, i) => expect(p).toBeCloseTo(plain.prices[i] * 1.5, 6));
  }, SLOW);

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
  }, SLOW);
});

describe("the spacing d (note 88 §4b)", () => {
  it("is the largest d at which every level is bought by t_c + δ₋", () => {
    const end = (town.returns.length - 1) * dm;
    const { d, run } = spacing(town, K, {}, LMAX);
    expect(run.finish).toBeLessThanOrEqual(end);
    expect(referenceRun(town, K, {}, up(d), LMAX).finish).toBeGreaterThan(end);
  }, SLOW);
});

describe("Rule M′ (note 88 §4c)", () => {
  const withMon: ReferencePath = { ...town, monuments: [{ id: "w", opens: 20 }], puzzles: [{ id: "p", opens: 0 }, { id: "q", monument: "w" }] };

  it("opens each monument free at the return its puzzle's units are learned, and its puzzle with it", () => {
    const run = referenceRun(withMon, K, {}, dm, LMAX);
    expect(run.monumentBought.w).toBe(20 * dm);
    expect(puzzleOpenings(withMon, run).q).toBe(20 * dm);
    // free: the coins are those of the same town with no monument
    const plain = referenceRun({ ...withMon, monuments: [], puzzles: [{ id: "p", opens: 0 }] }, K, {}, dm, LMAX);
    expect(run.returns.map((r) => r.coins)).toEqual(plain.returns.map((r) => r.coins));
  }, SLOW);

  it("refuses a monument that opens after completion", () => {
    expect(() => referenceRun({ ...town, monuments: [{ id: "w", opens: town.returns.length - 1 }] }, K, {}, dm, LMAX)).toThrow(/after completion/);
  }, SLOW);

  it("gives a schedule for a course whose monument opens early (game review 18 F1)", () => {
    const s = coinSchedule({ path: { ...withMon, monuments: [{ id: "w", opens: 3 }] }, levels: LMAX });
    expect(s.missing).toEqual([]);
    expect(s.levels).toHaveLength(LMAX);
  }, SLOW);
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
  }, SLOW);

  it("F* is the least F ≥ 1 with F ≥ Φ(F) on F's own path, and the steps B̄_p = c·a_p·F* sum to F* − 1", () => {
    const inner = innerBudget(town, K, LMAX);
    const phi = (run: ReferenceRun) => 1 / (1 - Object.values(leaveOneOut(town, run, puzzleOpenings(town, run))).reduce((x, y) => x + y, 0));
    expect(inner.F).toBeGreaterThan(1);
    expect(inner.F).toBeGreaterThanOrEqual(phi(inner.run));
    // one puzzle takes the whole step F − 1; just below F*, on that value's own path, the requirement fails
    const below = down(inner.F);
    expect(below).toBeLessThan(phi(spacing(town, K, { p: below - 1 }, LMAX).run));
    const s = townSchedule();
    expect(Object.values(s.bonuses).reduce((x, y) => x + y, 0)).toBeCloseTo(s.budget! - 1, 12);
  }, SLOW);

  it("refuses while the puzzles' shares reach 1, naming every puzzle latest-opening first", () => {
    const tc = town.returns.length - 2;
    const s = coinSchedule({ path: { ...town, puzzles: [{ id: "early", opens: 2 }, { id: "late", opens: tc }, { id: "later", opens: tc }] }, levels: LMAX });
    expect(s.levels).toHaveLength(1);
    expect(s.missing[0]).toMatch(/a = 0\.857142857142857\d*\); .*; early/);
  }, SLOW);
});

describe("the least sufficient value (note 88 §4d)", () => {
  // independent oracles: each T is worked by hand
  it("returns 1 when 1 already suffices", () => {
    expect(leastSufficient(() => 0.5, "t").v).toBe(1);
  }, SLOW);
  it("finds the fixed point of a rising contraction, T(v) = 1 + v/2, at 2", () => {
    const { v, jump } = leastSufficient((v) => 1 + v / 2, "t");
    expect(v).toBeGreaterThanOrEqual(1 + v / 2);
    expect(down(v)).toBeLessThan(1 + down(v) / 2);
    expect(v).toBeCloseTo(2, 14);
    expect(jump).toBe(false);
  }, SLOW);
  it("finds the least sufficient value of a falling T, T(v) = 4/v, at 2", () => {
    const { v } = leastSufficient((v) => 4 / v, "t");
    expect(v).toBeGreaterThanOrEqual(4 / v);
    expect(down(v)).toBeLessThan(4 / down(v));
  }, SLOW);
  it("reports a jump where T steps down across the answer", () => {
    const { v, jump } = leastSufficient((v) => (v < 3 ? 5 : 1), "t");
    expect(v).toBe(3);
    expect(jump).toBe(true);
  }, SLOW);
  it("refuses when the iterates neither meet the requirement nor rise", () => {
    // each iterate that fails lies below its image, so the iterates rise; T(v) = 2v rises without end
    expect(() => leastSufficient((v) => v + v, "t")).toThrow(/neither meet/);
  }, SLOW);
});

describe("the level factor (note 88 §4 (c), §4b)", () => {
  it("is the least k ≥ 1 with k ≥ F*(k)^(1/(ℓ_max − 1)), and the schedule meets Rule B′", () => {
    const { k, inner } = townFactor();
    expect(k).toBeGreaterThan(1);
    expect(k).toBeGreaterThanOrEqual(Math.pow(inner.F, 1 / (LMAX - 1)));
    expect(down(k)).toBeLessThan(Math.pow(innerBudget(town, down(k), LMAX).F, 1 / (LMAX - 1)));
    const s = townSchedule();
    expect(s.missing).toEqual([]);
    expect(s.levels).toHaveLength(LMAX);
    const floor = ruleBPrime(inner.run, inner.opens, k);
    for (const p of Object.keys(floor)) expect(s.bonuses[p]).toBeGreaterThanOrEqual(floor[p]);
  }, SLOW);

  it("is 1, reported, for a course without puzzles", () => {
    const s = coinSchedule({ path: { ...town, puzzles: [] }, levels: LMAX });
    expect(s.k).toBe(1);
    expect(s.notes.join(" ")).toMatch(/no puzzles/);
  }, SLOW);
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
  }, SLOW);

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
  }, SLOW);

  it("refuses k where no finite budget exists, c(t)·(P(t) − 1) ≥ 1", () => {
    expect(() => ruleBPrime(run([1]), { p: 0, q: 0, r: 0 }, 1.5)).toThrow(/no finite/);
  }, SLOW);
});
