// Coins: the second currency (note 76; note 82; game/README.md choice 14).
//
// - Real time: coins come in continuously from production, with no collection step.
// - Production of an opened building is U · m (note 76 Prop. 7): U is what coins bought
//   (COIN_BASE_PRODUCTION · k^(ℓ − 1), ℓ the town's workshop level), m = log(1 + S) ·
//   min(1, R / 0.9) of the building's own unit, its interval held while its review is not
//   overdue. Nothing opened, nothing produced; reviews pay no coins by themselves.
// - Prices are b · Î^β (note 82 R1), Î the base production of the opened buildings: it
//   never falls and leaves memory out (Prop. 3).
// - The workshop is a multiplicative ladder with factor k (R2); flourishes are the goals,
//   the same levels on every built building, a geometric ladder of bases (R4).
// - Every item has a threshold on the town's knowledge L (note 76 §3): node-days of each
//   built node's recall, by the planner's own daily node integral (value.ts nodeDayFlat),
//   collected at the day stamp of any practice of one of its units. L never falls.
// - Nothing here touches inspiration, prices of buildings, memory or the planner (D1).

import {
  COIN_BASE_PRODUCTION, COIN_FLOURISH_LEVELS, COIN_GOAL_BASE, COIN_GOAL_LADDER_RATIO, COIN_INVEST_BASE,
  COIN_LADDER_FACTOR, COIN_PRICE_EXPONENT, COIN_THRESHOLD_FIRST, COIN_THRESHOLD_RATIO,
} from "./constants.generated";
import { TARGET, recall, recallIntegral, type Memory } from "./memory";
import { nodeDayFlat } from "./value";
import type { Node } from "../content/schema";

export type Coins = {
  /** Coins held. */
  m: number;
  /** Lattice time up to which production has been added. */
  t: number;
  /** The town's workshop level ℓ (1 before any level is bought). */
  level: number;
  /** Buildings whose workshop is open, by node id. */
  open: string[];
  /** Flourish levels bought on each building, by node id. */
  flourish: Record<string, number>;
  /** The town's knowledge L: collected node-days. */
  L: number;
  /** For each built node, the lattice day from which its node-days are not yet collected. */
  from: Record<string, number>;
};

export const newCoins = (t: number): Coins => ({ m: 0, t, level: 1, open: [], flourish: {}, L: 0, from: {} });

export type CoinItem = { kind: "open"; node: string } | { kind: "workshop" } | { kind: "flourish"; node: string; level: number };

/** Base production of one opened building at the town's workshop level. */
export const unitProduction = (c: Coins) => COIN_BASE_PRODUCTION * Math.pow(COIN_LADDER_FACTOR, c.level - 1);

/** Î: the base production bought (note 82 R1). Every opened building has the same U, and neither ever falls. */
export const priceIndex = (c: Coins) => c.open.length * unitProduction(c);

/** The memory amplifier m of a building's unit at lattice time t (note 76 Prop. 7). */
export function amplifier(mem: Memory, unit: string, t: number): number {
  const u = mem[unit];
  if (!u) return 0;
  return Math.log1p(u.s) * Math.min(1, recall(u.s, t - u.last) / TARGET);
}

/** ∫ m dt from t0 to t1 for one unit, exactly: 1 while the review is not overdue (age ≤ S, so R ≥ TARGET), R / TARGET after. */
function amplifierDays(mem: Memory, unit: string, t0: number, t1: number): number {
  const u = mem[unit];
  if (!u) return 0;
  const a = t0 - u.last, b = t1 - u.last;
  const held = Math.max(0, Math.min(b, u.s) - a);
  const after = b > u.s ? recallIntegral(u.s, Math.max(a, u.s), b) / TARGET : 0;
  return Math.log1p(u.s) * (held + after);
}

const opened = (c: Coins, nodes: Node[]) => nodes.filter((n) => c.open.includes(n.id));

/** Coins a day right now. */
export const income = (c: Coins, mem: Memory, nodes: Node[], t: number) =>
  opened(c, nodes).reduce((a, n) => a + unitProduction(c) * amplifier(mem, n.unit, t), 0);

/** One building's coins a day right now (0 if its workshop is not open). */
export const buildingIncome = (c: Coins, mem: Memory, n: Node, t: number) =>
  c.open.includes(n.id) ? unitProduction(c) * amplifier(mem, n.unit, t) : 0;

/** Add the production from c.t to t. Memory must be the memory over that whole span. */
export function accrue(c: Coins, mem: Memory, nodes: Node[], t: number): Coins {
  if (t <= c.t) return c;
  const made = opened(c, nodes).reduce((a, n) => a + unitProduction(c) * amplifierDays(mem, n.unit, c.t, t), 0);
  return { ...c, m: c.m + made, t };
}

/** Node-days of a built node from its `from` day to the lattice day `stamp`, on memory that held over that span. */
function nodeDays(mem: Memory, n: Node, from: number, stamp: number): number {
  if (n.components.some((u) => !mem[u])) return 0;
  const s = n.components.map((u) => mem[u].s);
  let v = 0;
  for (let d = from; d < stamp; d++) v += nodeDayFlat(s, n.components.map((u) => d - mem[u].last));
  return v;
}

/** Collect the node-days of every built node one of whose units is practised now (note 76 §3).
 *  `mem` is the memory before the practice; `stamp` is the practice's day stamp. */
export function collectKnowledge(c: Coins, mem: Memory, nodes: Node[], built: (id: string) => boolean, practised: Set<string>, stamp: number): Coins {
  let L = c.L;
  const from = { ...c.from };
  for (const n of nodes) {
    if (!built(n.id) || from[n.id] === undefined || !n.components.some((u) => practised.has(u))) continue;
    L += nodeDays(mem, n, from[n.id], stamp);
    from[n.id] = Math.max(from[n.id], stamp);
  }
  return { ...c, L, from };
}

/** A node just built starts accruing node-days at its lesson's day stamp. */
export const startKnowledge = (c: Coins, id: string, stamp: number): Coins => ({ ...c, from: { ...c.from, [id]: stamp } });

/** Each item's step: opening 0, workshop level ℓ is ℓ − 1, flourish level ℓ is ℓ (README choice 14). */
const step = (item: CoinItem, c: Coins) => (item.kind === "open" ? 0 : item.kind === "workshop" ? c.level : item.level);

/** Knowledge L an item needs. */
export const threshold = (item: CoinItem, c: Coins) => {
  const j = step(item, c);
  return j === 0 ? 0 : COIN_THRESHOLD_FIRST * Math.pow(COIN_THRESHOLD_RATIO, j - 1);
};

/** An investment's base: COIN_INVEST_BASE · ln f / ln k for the factor f it multiplies Î by (note 84 R6).
 *  A workshop level multiplies by k; an opening by (n + 1)/n with n open, and the town's first is free (Î = 0, R1). */
function investBase(item: CoinItem, c: Coins): number {
  if (item.kind === "workshop") return COIN_INVEST_BASE;
  const n = c.open.length;
  return n === 0 ? 0 : (COIN_INVEST_BASE * Math.log1p(1 / n)) / Math.log(COIN_LADDER_FACTOR);
}

/** An item's price now: its base times Î^β (note 82 R1). */
export function price(item: CoinItem, c: Coins): number {
  const base = item.kind === "flourish" ? COIN_GOAL_BASE * Math.pow(COIN_GOAL_LADDER_RATIO, item.level - 1) : investBase(item, c);
  return base * Math.pow(priceIndex(c), COIN_PRICE_EXPONENT);
}

export const isGoal = (item: CoinItem) => item.kind === "flourish";

/** What can be bought next, locked or not: an opening and the next flourish on each built building,
 *  and the next workshop level once a workshop is open (it multiplies what is open). */
export function nextItems(c: Coins, nodes: Node[], built: (id: string) => boolean): CoinItem[] {
  const out: CoinItem[] = [];
  if (c.open.length) out.push({ kind: "workshop" });
  for (const n of nodes) {
    if (!built(n.id)) continue;
    if (!c.open.includes(n.id)) out.push({ kind: "open", node: n.id });
    const level = (c.flourish[n.id] ?? 0) + 1;
    if (level <= COIN_FLOURISH_LEVELS) out.push({ kind: "flourish", node: n.id, level });
  }
  return out;
}

export const unlocked = (item: CoinItem, c: Coins) => c.L >= threshold(item, c);

/** Buy an item. Production must have been accrued to now first. */
export function buyItem(c: Coins, item: CoinItem): Coins {
  if (!unlocked(item, c)) throw new Error("locked");
  const p = price(item, c);
  if (c.m < p) throw new Error("cannot afford");
  const m = c.m - p;
  if (item.kind === "open") return { ...c, m, open: [...c.open, item.node] };
  if (item.kind === "workshop") return { ...c, m, level: c.level + 1 };
  return { ...c, m, flourish: { ...c.flourish, [item.node]: item.level } };
}

/** The cheapest open goal: the unlocked flourish with the lowest price (note 82 §1, G). */
export function cheapestGoal(c: Coins, nodes: Node[], built: (id: string) => boolean): CoinItem | undefined {
  let best: CoinItem | undefined;
  for (const item of nextItems(c, nodes, built)) {
    if (!isGoal(item) || !unlocked(item, c)) continue;
    if (!best || price(item, c) < price(best, c)) best = item;
  }
  return best;
}

/** Days to save up `cost` from `m` at `perDay` (0 if already there, Infinity with no income). */
const waitFor = (cost: number, m: number, perDay: number) => (m >= cost ? 0 : perDay > 0 ? (cost - m) / perDay : Infinity);

/**
 * What an investment does to the wait for the cheapest open goal, both at the current income
 * (note 82 §5a): W before, and W' after buying it. If it is not affordable yet, W' counts
 * earning the rest of its price at today's income first (note 82 Prop. 2).
 */
export function investmentWaits(c: Coins, mem: Memory, nodes: Node[], built: (id: string) => boolean, item: CoinItem, t: number): { goal: CoinItem; before: number; after: number } | undefined {
  const goal = cheapestGoal(c, nodes, built);
  if (!goal || isGoal(item)) return undefined;
  const y = income(c, mem, nodes, t);
  const before = waitFor(price(goal, c), c.m, y);
  const cost = price(item, c);
  const next = item.kind === "open" ? { ...c, open: [...c.open, item.node] } : { ...c, level: c.level + 1 };
  const y2 = income(next, mem, nodes, t);
  const after = c.m >= cost ? waitFor(price(goal, next), c.m - cost, y2) : waitFor(cost, c.m, y) + waitFor(price(goal, next), 0, y2);
  return { goal, before, after };
}
