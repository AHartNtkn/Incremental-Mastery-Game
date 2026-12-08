// Coins as real-time building production (design.md "Two currencies, two jobs", A8, A9). Each test checks a
// property the rules state, computed independently of coins.ts where a number is compared.
import { beforeAll, describe, expect, it } from "vitest";
import { D_LESSON, TARGET, recall, type Memory } from "./memory";
import {
  accrue, amplifier, buildingIncome, pace, buyItem, buyMonument, canBuy, coinsShown, income, levelGain, maxLevel, monumentPrice, newCoins, price,
  setCoinSchedule, type Coins,
} from "./coins";
import { noSchedule, type CoinSchedule } from "./coin-schedule";
import { COIN_BASE_PRODUCTION } from "./constants.generated";
import { DAY_MS, finishLesson, newGame, type GameState } from "./game";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB).map((n) => ({ ...n, prereqs: [], components: [n.unit] }));
const [a, b] = nodes;

// A test schedule: these tests are about what a schedule does, whatever its numbers (no course's are calculated
// yet, docs/theory/161 §7).
const K = [1.5, 1.4, 1.3];
const G = 1.1;
const fixture = (): CoinSchedule => ({ k: K, b: [10, 20, 40], gates: [0, 1, 2], g: G, bonuses: {}, monuments: { m: 100 }, missing: [] });
beforeAll(() => setCoinSchedule(fixture()));

/** Memory where every unit was practised at `last` with stability `s`. */
const kept = (ids: string[], s: number, last: number): Memory => Object.fromEntries(ids.map((u) => [u, { s, d: D_LESSON, last, mastered: true }]));

describe("production", () => {
  it("runs in real time from built buildings only, times the learning pace: skills learned over days so far", () => {
    const built = (id: string) => id === a.id;
    const mem = kept([a.unit, b.unit], 10, 0);
    // day 3 is the town's fourth day, with one skill learned: φ = 1/4
    expect(pace(newCoins(0), nodes, built, 3.5)).toBe(1 / 4);
    expect(income(newCoins(0), mem, nodes, built, 3.5)).toBeCloseTo((COIN_BASE_PRODUCTION * Math.log1p(10)) / 4, 9);
    const c = accrue(newCoins(0), mem, nodes, built, 4);
    expect(c.m).toBeCloseTo(COIN_BASE_PRODUCTION * Math.log1p(10) * (1 + 1 / 2 + 1 / 3 + 1 / 4), 9);
    // two skills learned double the pace as well as adding a building
    const both = () => true;
    expect(income(newCoins(0), mem, nodes.slice(0, 2), both, 3.5)).toBeCloseTo((2 * 2 * COIN_BASE_PRODUCTION * Math.log1p(10)) / 4, 9);
  });

  it("falls with recall once the skill is overdue, and is integrated exactly", () => {
    const s = 5;
    const mem = kept([a.unit], s, 0);
    expect(amplifier(mem, a.unit, s + 7)).toBeCloseTo((Math.log1p(s) * recall(s, s + 7)) / TARGET, 12);
    // a fine midpoint sum from day 2 (the town's first) to day 20, the pace 1 / (days so far)
    let sum = 0;
    const n = 36000;
    for (let k = 0; k < n; k++) {
      const t = 2 + (18 * (k + 0.5)) / n;
      sum += (amplifier(mem, a.unit, t) / (Math.floor(t) - 2 + 1)) * (18 / n);
    }
    const c = accrue(newCoins(2), mem, nodes, (id) => id === a.id, 20);
    expect(c.m / COIN_BASE_PRODUCTION).toBeCloseTo(sum, 6);
  });
});

describe("prices (A8 'What coins buy', 'Waiting is never the best strategy')", () => {
  const built = () => true;
  it("costs g^J · b(ℓ), and every purchase, a monument too, multiplies every later price by g", () => {
    let c: Coins = { ...newCoins(0), m: 1e6 };
    const item = { node: a.id, level: 1, look: 0 };
    expect(price(item, c)).toBe(10);
    c = buyItem(c, item, built, 5);
    expect(price({ node: b.id, level: 1 }, c)).toBeCloseTo(10 * G, 12);
    expect(price({ node: a.id, level: 2 }, c)).toBeCloseTo(20 * G, 12);
    c = buyMonument(c, "m", true);
    expect(price({ node: b.id, level: 1 }, c)).toBeCloseTo(10 * G * G, 12);
    expect(monumentPrice(c, "m")).toBeCloseTo(100 * G ** 2, 9);
  });

  it("gates upgrade ℓ on skills learned", () => {
    const c: Coins = { ...newCoins(0), m: 1e6, levels: { [a.id]: 2 } };
    expect(canBuy(c, a.id, 1)).toBe(false);
    expect(canBuy(c, a.id, 2)).toBe(true);
    expect(() => buyItem(c, { node: a.id, level: 3, look: 2 }, built, 1)).toThrow(/locked/);
  });

  it("each upgrade is picked once, and multiplies its building's production by its k", () => {
    let c: Coins = { ...newCoins(0), m: 1e6 };
    const one = (id: string) => id === a.id;
    const mem = kept([a.unit], 10, 0);
    for (let l = 1; l <= maxLevel(); l++) {
      const before = buildingIncome(c, mem, nodes, a, one, 1);
      const gain = levelGain(c, mem, nodes, a, one, 1);
      c = buyItem(c, { node: a.id, level: l, look: l - 1 }, one, 5);
      expect(buildingIncome(c, mem, nodes, a, one, 1)).toBeCloseTo(before * K[l - 1], 9);
      expect(buildingIncome(c, mem, nodes, a, one, 1) - before).toBeCloseTo(gain, 9);
    }
    expect(() => buyItem({ ...c, levels: {} }, { node: a.id, level: 1, look: 0 }, one, 5)).toThrow(/no such upgrade/);
  });
});

describe("in the game", () => {
  it("finishing a lesson or review pays no coins; a passed lesson's building produces from then on", () => {
    let g: GameState = newGame("stub", nodes);
    g = finishLesson(g, a, { pass: false, units: { [a.unit]: false } }, nodes).g;
    g = finishLesson(g, a, { pass: true, units: { [a.unit]: true } }, nodes).g;
    expect(g.coins.m).toBe(0);
    const t0 = g.coins.t, m = g.mem[a.unit];
    g = { ...g, offsetMs: g.offsetMs + DAY_MS };
    g = finishLesson(g, b, { pass: true, units: { [b.unit]: true } }, nodes).g;
    const amp = (t: number) => amplifier({ [a.unit]: m }, a.unit, t);
    expect(g.coins.m).toBeGreaterThan(0);
    expect(g.coins.m).toBeLessThanOrEqual(COIN_BASE_PRODUCTION * amp(t0) * (g.coins.t - t0) + 1e-9);
  });

  it("shows no coin side while a course has no schedule", () => {
    setCoinSchedule(noSchedule());
    expect(coinsShown()).toBe(false);
    setCoinSchedule(fixture());
    expect(coinsShown()).toBe(true);
  });
});
