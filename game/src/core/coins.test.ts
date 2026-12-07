// Coins (note 85; README choice 14). Each test is an independent oracle, not a copy of coins.ts:
// fine numerical integration of the model's recall for the closed-form production and for
// collected node-days, and Rule S's and the line's closed forms.
import { beforeAll, describe, expect, it } from "vitest";
import { recall, S0, TARGET, type Memory } from "./memory";
import {
  accrue, buildingIncome, buyItem, canBuy, coinsShown, collectKnowledge, income, maxLevel, newCoins, price, setCoinSchedule, startKnowledge, threshold, unlocked, type Coins, currentSchedule,
} from "./coins";
import { coinSchedule, inflation, referenceRun, ruleS, type CoinSchedule, type ReferencePath } from "./coin-schedule";
import { COIN_BASE_PRODUCTION, COIN_RETURN_DAYS } from "./constants.generated";
import { DAY_MS, finishLesson, finishReview, newGame, type GameState } from "./game";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";

const one = [{ ...normalize(STUB)[0], prereqs: [] }].map((n) => ({ ...n, components: [n.unit] }));
const n = one[0];
const built = () => true;

// A schedule from Rule S on a synthetic reference path at a test level factor K (the game's k comes out of
// note 88 Prop. 4; these tests are about what a schedule does, whatever its k).
const K = 1.5;
const MAX_LEVEL = 8;
const path: ReferencePath = { returns: Array.from({ length: MAX_LEVEL }, (_, j) => ({ mbar: 1, L: j })), buildings: [{ id: n.id, at: 0 }], monuments: [], puzzles: [] };
const fixture = (): CoinSchedule => {
  const run = referenceRun(path, K, {}, COIN_RETURN_DAYS, MAX_LEVEL);
  return { levels: ruleS(path, run), inflation: inflation(path, run, K, {}, COIN_RETURN_DAYS, MAX_LEVEL), k: K, bonuses: {}, monuments: {}, notes: [], missing: [] };
};
beforeAll(() => setCoinSchedule(fixture()));

/** Midpoint rule with many cells: the oracle for an integral over [a, b]. */
const fine = (f: (t: number) => number, a: number, b: number, cells = 200_000) => {
  let v = 0;
  for (let c = 0; c < cells; c++) v += f(a + ((c + 0.5) * (b - a)) / cells);
  return (v * (b - a)) / cells;
};

describe("coin production", () => {
  it("adds u · k^(ℓ−1) · log(1 + S) · min(1, R/0.9) over time, through an overdue review", () => {
    const mem: Memory = { [n.unit]: { s: 4, last: 10, mastered: false } };
    const c: Coins = { ...newCoins(9.5), levels: { [n.id]: 3 } };
    expect(accrue(c, mem, one, 30).m).toBeCloseTo(fine((t) => income(c, mem, one, t), 9.5, 30), 4);
    // the review falls due at age S = 4: before it production is held, after it sags
    expect(income(c, mem, one, 13.9)).toBeCloseTo(income(c, mem, one, 10), 12);
    expect(income(c, mem, one, 20)).toBeCloseTo(COIN_BASE_PRODUCTION * K ** 2 * Math.log1p(4) * recall(4, 10) / TARGET, 9);
  });

  it("is zero until level 1 opens the workshop, and each level multiplies the building's production by k", () => {
    const mem: Memory = { [n.unit]: { s: S0, last: 1, mastered: false } };
    expect(accrue(newCoins(0), mem, one, 5).m).toBe(0);
    for (let l = 1; l < MAX_LEVEL; l++) {
      const a = buildingIncome({ ...newCoins(0), levels: { [n.id]: l } }, mem, n, 2);
      const b = buildingIncome({ ...newCoins(0), levels: { [n.id]: l + 1 } }, mem, n, 2);
      expect(b / a).toBeCloseTo(K, 12);
    }
  });

  it("produces at the schedule's top level for levels a town holds beyond it, e.g. after the schedule refuses (game review 18 F2)", () => {
    const mem: Memory = { [n.unit]: { s: S0, last: 1, mastered: false } };
    const c: Coins = { ...newCoins(0), levels: { [n.id]: 7 } };
    setCoinSchedule(coinSchedule({}));
    expect(buildingIncome(c, mem, n, 2)).toBe(buildingIncome({ ...c, levels: { [n.id]: 1 } }, mem, n, 2));
    setCoinSchedule(fixture());
  });
});

describe("levels (Rule S)", () => {
  it("offers only the free opening while the schedule's inputs are missing", () => {
    setCoinSchedule(coinSchedule({}));
    expect(maxLevel()).toBe(1);
    expect(coinsShown()).toBe(false);
    expect(canBuy({ ...newCoins(0), levels: {} }, n.id)).toBe(true);
    expect(canBuy({ ...newCoins(0), levels: { [n.id]: 1 } }, n.id)).toBe(false);
    setCoinSchedule(fixture());
    expect(maxLevel()).toBe(MAX_LEVEL);
    expect(coinsShown()).toBe(true);
  });

  it("opens every workshop free (p(1) = δ₋ · Y_ref(t₁) = 0) with no knowledge needed", () => {
    expect(price({ node: n.id, level: 1 }, newCoins(0))).toBe(0);
    expect(threshold({ node: n.id, level: 1 })).toBe(0);
    expect(buyItem(newCoins(0), { node: n.id, level: 1 }, built).levels[n.id]).toBe(1);
  });

  it("sells levels in order, only past their knowledge gate and only when paid for", () => {
    const c: Coins = { ...newCoins(0), levels: { [n.id]: 1 }, m: 1e12 };
    expect(() => buyItem({ ...c, L: 1e12 }, { node: n.id, level: 3, look: 1 }, built)).toThrow();
    const item = { node: n.id, level: 2, look: 1 };
    expect(buyItem({ ...c, L: 1e12 }, item, built).levels[n.id]).toBe(2);
    expect(unlocked(item, { ...c, L: threshold(item) })).toBe(true);
    if (threshold(item) > 0) expect(() => buyItem({ ...c, L: 0 }, item, built)).toThrow(/locked/);
    if (price(item, c) > 0) expect(() => buyItem({ ...c, L: 1e12, m: price(item, c) / 2 }, item, built)).toThrow(/afford/);
  });

  it("lets the player pick the flourishes in any order; only their count sets price and production", () => {
    const mem: Memory = { [n.unit]: { s: S0, last: 1, mastered: false } };
    const rich: Coins = { ...newCoins(0), levels: { [n.id]: 1 }, m: 1e15, L: 1e12 };
    const buyAll = (order: number[]) => order.reduce((c, look, i) => buyItem(c, { node: n.id, level: i + 2, look }, built), rich);
    const up = Array.from({ length: MAX_LEVEL - 1 }, (_, i) => i + 1);
    const a = buyAll(up), b = buyAll([...up].reverse());
    expect(a.looks[n.id]).toEqual(up);
    expect(b.looks[n.id]).toEqual([...up].reverse());
    expect(b.m).toBe(a.m);
    expect(buildingIncome(b, mem, n, 2)).toBe(buildingIncome(a, mem, n, 2));
    // a flourish is bought once, the opening has none, and the set is 1..ℓ_max − 1
    expect(() => buyItem(buyAll([3]), { node: n.id, level: 3, look: 3 }, built)).toThrow(/no such flourish/);
    expect(() => buyItem(rich, { node: n.id, level: 2, look: MAX_LEVEL }, built)).toThrow(/no such flourish/);
    expect(() => buyItem(newCoins(0), { node: n.id, level: 1, look: 1 }, built)).toThrow(/no such flourish/);
  });

  it("a lesson changes no coin price", () => {
    let g: GameState = newGame("one", [...one, ...one]);
    const before = Array.from({ length: MAX_LEVEL }, (_, k) => price({ node: n.id, level: k + 1 }, g.coins));
    g = finishLesson(g, n, { pass: true, units: { [n.unit]: true } }, one).g;
    expect(Array.from({ length: MAX_LEVEL }, (_, k) => price({ node: n.id, level: k + 1 }, g.coins))).toEqual(before);
  });

  it("each paid upgrade multiplies every later price by g, and none is above Rule S's (rule II.19)", () => {
    const q = currentSchedule().inflation;
    if (!q) return;
    const item = { node: n.id, level: 2, look: 1 };
    const c: Coins = { ...newCoins(0), levels: { [n.id]: 1 }, m: 1e15, L: 1e12 };
    const other = { ...c, levels: { [n.id]: 1, x: 3 } };
    expect(price(item, other) / price(item, c)).toBeCloseTo(q.g * q.g, 12);
    expect(price(item, c)).toBeLessThanOrEqual(currentSchedule().levels[1].price);
  });
});

describe("knowledge (collected node-days, note 76 §3)", () => {
  it("collects a node's recall integral from its lesson's stamp to each practice's stamp", () => {
    const mem: Memory = { [n.unit]: { s: S0, last: 1, mastered: false } };
    let c = startKnowledge(newCoins(0), n.id, 1);
    c = collectKnowledge(c, mem, one, built, new Set([n.unit]), 7);
    expect(c.L).toBeCloseTo(fine((t) => recall(S0, t - 1), 1, 7), 4);
    expect(collectKnowledge(c, mem, one, built, new Set(["elsewhere"]), 9).L).toBe(c.L);
  });

  it("never falls, and a failed review still collects what accrued", () => {
    let g: GameState = newGame("one", [...one, ...one]);
    g = finishLesson(g, n, { pass: true, units: { [n.unit]: true } }, one).g;
    const after = (days: number, ok: boolean) => {
      g = { ...g, offsetMs: g.offsetMs + days * DAY_MS };
      g = finishReview(g, n, { pass: ok, units: { [n.unit]: ok } }, one).g;
      return g.coins.L;
    };
    const l1 = after(3, false), l2 = after(5, true);
    expect(l1).toBeGreaterThan(0);
    expect(l2).toBeGreaterThan(l1);
  });
});
