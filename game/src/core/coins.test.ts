// Coins on lesson-tied income (design.md "Two currencies, two jobs", A8, A9; docs/theory/161 §7). Each test checks
// a property the rules state, computed independently of coins.ts where a number is compared.
import { beforeAll, describe, expect, it } from "vitest";
import { D_LESSON, nextInterval, recall, type Memory } from "./memory";
import {
  PAYMENT_DAYS, accrue, buyItem, buyMonument, canBuy, coinsShown, income, levelGain, maxLevel, memoryFactor, monumentPrice, newCoins, price,
  production, reachMastery, setCoinSchedule, startPayment, type Coins,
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

describe("a lesson's payment", () => {
  it("is the town's production with the new building, paid evenly over the next day", () => {
    const built = (id: string) => id === a.id;
    const mem = kept([a.unit], 10, 0);
    let c = startPayment(newCoins(0), mem, nodes, built, 0);
    expect(PAYMENT_DAYS).toBe(1);
    c = accrue(c, mem, 0.25);
    expect(c.m).toBeCloseTo(COIN_BASE_PRODUCTION / 4, 9);
    c = accrue(c, mem, 5);
    expect(c.m).toBeCloseTo(COIN_BASE_PRODUCTION, 9);
    expect(c.pay).toEqual([]);
  });

  it("totals the same after each lesson whatever the days between lessons, for a player keeping up", () => {
    const run = (gap: number) => {
      let c = newCoins(0);
      const learned = new Set<string>();
      const after: number[] = [];
      nodes.forEach((n, i) => {
        const t = i * gap;
        learned.add(n.id);
        const built = (id: string) => learned.has(id);
        const mem = kept(nodes.filter((x) => learned.has(x.id)).map((x) => x.unit), 50, t);
        c = startPayment(accrue(c, mem, t), mem, nodes, built, t);
        c = accrue(c, mem, t + PAYMENT_DAYS);
        after.push(c.m);
      });
      return after;
    };
    const fast = run(1), slow = run(9);
    fast.forEach((m, i) => expect(slow[i]).toBeCloseTo(m, 9));
    // the n-th lesson pays n buildings' production: 1 + 2 + … + n units
    expect(fast.at(-1)).toBeCloseTo(COIN_BASE_PRODUCTION * (nodes.length * (nodes.length + 1)) / 2, 9);
  });
});

describe("the memory factor", () => {
  it("is 1 while no review is overdue and falls with the overdue age", () => {
    const s = 7;
    const due = nextInterval(s);
    const at = (age: number) => memoryFactor({ u: { s, d: D_LESSON, last: 0, mastered: true } }, age);
    expect(at(0)).toBe(1);
    expect(at(due)).toBe(1);
    expect(at(due + 3)).toBeCloseTo(recall(s, due + 3) / recall(s, due), 12);
    expect(at(due + 10)).toBeLessThan(at(due + 3));
  });

  it("is the mean over learned units", () => {
    const mem: Memory = { x: { s: 7, d: D_LESSON, last: 0, mastered: true }, y: { s: 7, d: D_LESSON, last: 100, mastered: true } };
    expect(memoryFactor(mem, 30)).toBeCloseTo((recall(7, 30) / recall(7, nextInterval(7)) + 1) / 2, 12);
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
    for (let l = 1; l <= maxLevel(); l++) {
      const before = production(c, nodes, one);
      const gain = levelGain(c, a);
      c = buyItem(c, { node: a.id, level: l, look: l - 1 }, one, 5);
      expect(production(c, nodes, one)).toBeCloseTo(before * K[l - 1], 9);
      expect(production(c, nodes, one) - before).toBeCloseTo(gain, 9);
    }
    expect(() => buyItem({ ...c, levels: {} }, { node: a.id, level: 1, look: 0 }, one, 5)).toThrow(/no such upgrade/);
  });
});

describe("after mastery", () => {
  it("a slow tail makes a player missing any puzzle wait its wall: β_p · B / tail ≥ (1 + w_t) · M_p / minutes a day", () => {
    setCoinSchedule({ ...fixture(), bonuses: { p: 0.5, q: 2 }, wall: { minutes: { p: 120, q: 60 }, margin: 0.25 } });
    const mem = kept(nodes.map((n) => n.unit), 30, 40);
    const c = reachMastery({ ...newCoins(0), t: 40, base: 1000 }, 30, 40);
    const wall = (p: string, beta: number, minutes: number) => (beta * 1000) / c.after!.perDay - (1.25 * minutes) / 30;
    expect(Math.min(wall("p", 0.5, 120), wall("q", 2, 60))).toBeCloseTo(0, 9);
    expect(wall("q", 2, 60)).toBeGreaterThan(0);
    expect(accrue(c, mem, 45).m).toBeCloseTo(5 * c.after!.perDay, 9);
    expect(reachMastery(c, 1, 80)).toBe(c);
    setCoinSchedule(fixture());
  });

  it("has no tail while the course has no puzzles", () => {
    expect(reachMastery({ ...newCoins(0), base: 1000 }, 30, 40).after!.perDay).toBe(0);
  });
});

describe("in the game", () => {
  it("a passed lesson starts a payment of the town's production with its building; a failed one pays nothing", () => {
    let g: GameState = newGame("stub", nodes);
    g = finishLesson(g, a, { pass: false, units: { [a.unit]: false } }, nodes).g;
    expect(g.coins.pay).toEqual([]);
    g = finishLesson(g, a, { pass: true, units: { [a.unit]: true } }, nodes).g;
    expect(g.coins.pay).toHaveLength(1);
    expect(g.coins.pay[0].size).toBeCloseTo(COIN_BASE_PRODUCTION, 9);
    g = { ...g, offsetMs: g.offsetMs + DAY_MS }; // the first skill is due, not overdue: the memory factor is 1
    g = finishLesson(g, b, { pass: true, units: { [b.unit]: true } }, nodes).g;
    expect(g.coins.m).toBeCloseTo(COIN_BASE_PRODUCTION, 6);
    expect(g.coins.pay[0].size).toBeCloseTo(2 * COIN_BASE_PRODUCTION, 6);
  });

  it("shows no coin side while a course has no schedule", () => {
    setCoinSchedule(noSchedule());
    expect(coinsShown()).toBe(false);
    setCoinSchedule(fixture());
    expect(coinsShown()).toBe(true);
  });
});
