// Coins as real-time building production (design.md "Two currencies, two jobs", A8, A9). Each test checks a
// property the rules state, computed independently of coins.ts where a number is compared.
import { beforeAll, describe, expect, it } from "vitest";
import { D_LESSON, TARGET, recall, type Memory } from "./memory";
import {
  amplifier, buildingIncome, produce, buyItem, buyMonument, canBuy, coinsShown, income, levelGain, maxLevel, monumentPrice, newCoins, price,
  setCoinSchedule, type Coins,
} from "./coins";
import { noSchedule, type CoinSchedule } from "./coin-schedule";
import { COIN_BASE_PRODUCTION } from "./constants.generated";
import { DAY_MS, finishLesson, newGame, nowLattice, settle, type GameState } from "./game";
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
  it("comes from built buildings only, by the hour of play", () => {
    const built = (id: string) => id === a.id, mem = kept([a.unit, b.unit], 10, 0), one = COIN_BASE_PRODUCTION * Math.log1p(10);
    expect(income(newCoins(), mem, nodes, built, 3.5)).toBeCloseTo(one, 9);
    expect(income(newCoins(), mem, nodes.slice(0, 2), () => true, 3.5)).toBeCloseTo(2 * one, 9);
    expect(produce(newCoins(), mem, nodes, built, 3.5, 2).m).toBeCloseTo(2 * one, 9);
  });

  it("falls with recall once the skill is overdue", () => {
    const s = 5, mem = kept([a.unit], s, 0);
    expect(amplifier(mem, a.unit, s + 7)).toBeCloseTo((Math.log1p(s) * recall(s, s + 7)) / TARGET, 12);
  });
});

describe("prices (A8 'What coins buy', 'Waiting is never the best strategy')", () => {
  const built = () => true;
  it("costs g^J · b(ℓ), and every purchase, a monument too, multiplies every later price by g", () => {
    let c: Coins = { ...newCoins(), m: 1e6 };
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
    const c: Coins = { ...newCoins(), m: 1e6, levels: { [a.id]: 2 } };
    expect(canBuy(c, a.id, 1)).toBe(false);
    expect(canBuy(c, a.id, 2)).toBe(true);
    expect(() => buyItem(c, { node: a.id, level: 3, look: 2 }, built, 1)).toThrow(/locked/);
  });

  it("each upgrade is picked once, and multiplies its building's production by its k", () => {
    let c: Coins = { ...newCoins(), m: 1e6 };
    const one = (id: string) => id === a.id;
    const mem = kept([a.unit], 10, 0);
    for (let l = 1; l <= maxLevel(); l++) {
      const before = buildingIncome(c, mem, a, one, 1);
      const gain = levelGain(c, mem, a, one, 1);
      c = buyItem(c, { node: a.id, level: l, look: l - 1 }, one, 5);
      expect(buildingIncome(c, mem, a, one, 1)).toBeCloseTo(before * K[l - 1], 9);
      expect(buildingIncome(c, mem, a, one, 1) - before).toBeCloseTo(gain, 9);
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
    // none while the game is closed
    g = settle({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes);
    expect(g.coins.m).toBe(0);
    const rate = income(g.coins, g.mem, nodes, (id) => id === a.id, nowLattice(g));
    for (let s = 0; s < 60; s++) g = settle({ ...g, offsetMs: g.offsetMs + 1000 }, nodes);
    expect(g.coins.m / (rate / 60)).toBeCloseTo(1, 1);
  });

  it("shows no coin side while a course has no schedule", () => {
    setCoinSchedule(noSchedule());
    expect(coinsShown()).toBe(false);
    setCoinSchedule(fixture());
    expect(coinsShown()).toBe(true);
  });
});
