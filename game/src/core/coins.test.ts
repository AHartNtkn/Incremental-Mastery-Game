// Coins (design.md, economy philosophy, A8, A9). Each test checks a property the rules state.
import { describe, expect, it } from "vitest";
import { D_LESSON, type Memory } from "./memory";
import { buyItem, buyMonument, canBuy, income, monumentPrice, newCoins, price, rates, setCoinSchedule, type Coins } from "./coins";
import { noSchedule } from "./coin-schedule";
import { UPGRADES, economy, setSkillEconomy, skillEconomy } from "./economy";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB), [a, b] = nodes;
setSkillEconomy(skillEconomy(nodes));
const { U, g, h, s, q } = economy();

/** Two buildings, last practised on day 0 with an interval of 10 days. */
const mem: Memory = Object.fromEntries([a, b].map((n) => [n.unit, { s: 10, d: D_LESSON, last: 0, mastered: true }]));
const made = (coins: Coins, today: number, sites: Record<string, string> = { [a.id]: "built", [b.id]: "built" }) => rates({ coins, sites, mem, cards: {} }, nodes, today);

describe("income", () => {
  it("comes from built buildings, grows with the interval and the town, and stops while a review is due", () => {
    expect(made(newCoins(), 3)[a.id]).toBeCloseTo(s * q ** 2 * Math.log(11), 9);
    expect(income(made(newCoins(), 3, { [a.id]: "built", [b.id]: "laid" }))).toBeCloseTo(s * q * Math.log(11), 9);
    expect(income(made(newCoins(), 9))).toBeGreaterThan(0);
    expect(income(made(newCoins(), 10))).toBe(0);
  });
});

describe("upgrades", () => {
  const built = () => true;
  it("cost U·g^J·h^ℓ, a monument counting as a purchase", () => {
    setCoinSchedule({ ...noSchedule(), monuments: { m: 100 } });
    let c: Coins = { ...newCoins(), m: 1e6 };
    const item = { node: a.id, level: 1, look: 0 };
    expect(price(item, c)).toBe(U);
    c = buyItem(c, item, built);
    expect(c.m).toBeCloseTo(1e6 - U, 6);
    expect(price({ node: b.id, level: 1 }, c)).toBeCloseTo(U * g, 9);
    expect(price({ node: a.id, level: 2 }, c)).toBeCloseTo(U * g * h, 9);
    c = buyMonument(c, "m", true);
    expect(price({ node: b.id, level: 1 }, c)).toBeCloseTo(U * g ** 2, 9);
    expect(monumentPrice(c, "m")).toBeCloseTo(100 * g ** 2, 9);
    setCoinSchedule(noSchedule());
  });
  it("are each picked once, and each add what the building makes by itself", () => {
    let c: Coins = { ...newCoins(), m: 1e9 };
    const alone = made(c, 1)[a.id];
    for (let l = 1; l <= UPGRADES; l++) {
      expect(canBuy(c, a.id)).toBe(true);
      c = buyItem(c, { node: a.id, level: l, look: l - 1 }, built);
      expect(made(c, 1)[a.id]).toBeCloseTo(alone * (l + 1), 9);
      expect(made(c, 1)[b.id]).toBeCloseTo(alone, 9);
    }
    expect(canBuy(c, a.id)).toBe(false);
    expect(() => buyItem({ ...c, levels: {} }, { node: a.id, level: 1, look: 0 }, built)).toThrow(/no such upgrade/);
    expect(() => buyItem(newCoins(), { node: a.id, level: 1, look: 0 }, built)).toThrow(/afford/);
  });
});
