// Coins (README choice 14). Each test is an independent oracle, not a copy of coins.ts:
// fine numerical integration of the model's recall for the closed-form production and for
// collected node-days, and note 82's closed forms for the wait ratio.
import { describe, expect, it } from "vitest";
import { recall, S0, TARGET, type Memory } from "./memory";
import {
  accrue, buyItem, collectKnowledge, income, investmentWaits, newCoins, price, priceIndex, startKnowledge, threshold, unlocked,
  type Coins,
} from "./coins";
import { COIN_GOAL_BASE, COIN_INVEST_BASE, COIN_LADDER_FACTOR, COIN_PRICE_EXPONENT, COIN_INCENTIVE_THETA } from "./constants.generated";
import { DAY_MS, finishLesson, finishReview, newGame, nowLattice, type GameState } from "./game";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub";

const one = [{ ...normalize(STUB)[0], prereqs: [] }].map((n) => ({ ...n, components: [n.unit] }));
const n = one[0];
const built = () => true;

/** Midpoint rule with many cells: the oracle for an integral over [a, b]. */
const fine = (f: (t: number) => number, a: number, b: number, cells = 200_000) => {
  let v = 0;
  for (let c = 0; c < cells; c++) v += f(a + ((c + 0.5) * (b - a)) / cells);
  return (v * (b - a)) / cells;
};

describe("coin production", () => {
  it("adds U · log(1 + S) · min(1, R/0.9) over time, through an overdue review", () => {
    const mem: Memory = { [n.unit]: { s: 4, last: 10 } };
    const c: Coins = { ...newCoins(9.5), open: [n.id] };
    const made = accrue(c, mem, one, 30).m;
    const oracle = fine((t) => income(c, mem, one, t), 9.5, 30);
    expect(made).toBeCloseTo(oracle, 4);
    // the review falls due at age S = 4: before it production is held, after it sags
    expect(income(c, mem, one, 13.9)).toBeCloseTo(income(c, mem, one, 10), 12);
    expect(income(c, mem, one, 20)).toBeLessThan(income(c, mem, one, 14));
    expect(income(c, mem, one, 20)).toBeCloseTo(priceIndex(c) * Math.log1p(4) * recall(4, 10) / TARGET, 9);
  });

  it("is zero until a workshop is opened, and the town's first opening is free", () => {
    const mem: Memory = { [n.unit]: { s: S0, last: 1 } };
    const c = newCoins(0);
    expect(accrue(c, mem, one, 5).m).toBe(0);
    expect(price({ kind: "open", node: n.id }, c)).toBe(0);
    expect(buyItem(c, { kind: "open", node: n.id }).open).toEqual([n.id]);
  });
});

describe("knowledge (collected node-days, note 76 §3)", () => {
  it("collects a node's recall integral from its lesson's stamp to each practice's stamp", () => {
    const mem: Memory = { [n.unit]: { s: S0, last: 1 } };
    let c = startKnowledge(newCoins(0), n.id, 1);
    // a practice on lattice day 6 stamps day 7
    c = collectKnowledge(c, mem, one, built, new Set([n.unit]), 7);
    expect(c.L).toBeCloseTo(fine((t) => recall(S0, t - 1), 1, 7), 4);
    // practice on another node's units collects nothing here
    expect(collectKnowledge(c, mem, one, built, new Set(["elsewhere"]), 9).L).toBe(c.L);
  });

  it("never falls, and a failed review still collects what accrued", () => {
    let g: GameState = newGame("one");
    g = finishLesson(g, n, { pass: true, units: { [n.unit]: true } }, true, one).g;
    const after = (days: number, ok: boolean) => {
      g = { ...g, offsetMs: g.offsetMs + days * DAY_MS };
      g = finishReview(g, n, { pass: ok, units: { [n.unit]: ok } }, one).g;
      return g.coins.L;
    };
    const l1 = after(3, false), l2 = after(5, true);
    expect(l1).toBeGreaterThan(0);
    expect(l2).toBeGreaterThan(l1);
    expect(nowLattice(g)).toBeGreaterThan(0);
  });
});

describe("prices and the incentive (note 82)", () => {
  it("prices every item at b · Î^β and gates each step on knowledge", () => {
    const c: Coins = { ...newCoins(0), open: [n.id], level: 3 };
    const I = priceIndex(c);
    expect(price({ kind: "workshop" }, c)).toBeCloseTo(COIN_INVEST_BASE * Math.pow(I, COIN_PRICE_EXPONENT), 9);
    expect(price({ kind: "flourish", node: n.id, level: 1 }, c)).toBeCloseTo(COIN_GOAL_BASE * Math.pow(I, COIN_PRICE_EXPONENT), 9);
    expect(threshold({ kind: "open", node: n.id }, c)).toBe(0);
    expect(unlocked({ kind: "flourish", node: n.id, level: 1 }, c)).toBe(false);
    expect(unlocked({ kind: "flourish", node: n.id, level: 1 }, { ...c, L: 1e9 })).toBe(true);
  });

  it("a workshop level bought at no coins cuts the wait to (b_c + k^(β−1) b_G) / b_G ≤ θ of it (R2)", () => {
    const mem: Memory = { [n.unit]: { s: S0, last: 5 } };
    const c: Coins = { ...newCoins(5), open: [n.id], L: 1e9 };
    const w = investmentWaits(c, mem, one, built, { kind: "workshop" }, 5)!;
    const ratio = (COIN_INVEST_BASE + Math.pow(COIN_LADDER_FACTOR, COIN_PRICE_EXPONENT - 1) * COIN_GOAL_BASE) / COIN_GOAL_BASE;
    expect(w.after / w.before).toBeCloseTo(ratio, 9);
    expect(w.after / w.before).toBeLessThanOrEqual(COIN_INCENTIVE_THETA);
  });

  it("a lesson changes no coin price: a new building adds to Î only once it is opened", () => {
    let g: GameState = newGame("one");
    const before = price({ kind: "flourish", node: n.id, level: 1 }, g.coins);
    g = finishLesson(g, n, { pass: true, units: { [n.unit]: true } }, true, one).g;
    expect(price({ kind: "flourish", node: n.id, level: 1 }, g.coins)).toBe(before);
  });
});

describe("openings (note 84 R6)", () => {
  const town = (n: number) => Array.from({ length: n }, (_, i) => ({ ...n0, id: `b${i}`, unit: `u${i}`, components: [`u${i}`] }));
  const n0 = one[0];
  const fullMem = (nodes: typeof one, t: number): Memory => Object.fromEntries(nodes.map((b) => [b.unit, { s: S0, last: t }]));

  it("an opening bought at no coins never lengthens the wait when memory is even (R6)", () => {
    for (let n = 1; n <= 30; n++) {
      const nodes = town(n + 1), mem = fullMem(nodes, 0);
      const c: Coins = { ...newCoins(0), open: nodes.slice(0, n).map((b) => b.id), L: 1e9 };
      const w = investmentWaits(c, mem, nodes, built, { kind: "open", node: nodes[n].id }, 0)!;
      expect(w.after / w.before).toBeLessThan(1);
    }
  });
});
