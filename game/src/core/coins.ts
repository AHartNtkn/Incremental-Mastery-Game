// Coins: the second currency (notes 76 and 85; decision 2026-11-26 "Coin levels per building,
// priced on the reference path, and puzzle bonuses summed"; game/README.md choice 14).
//
// - Real time: coins come in continuously from production, with no collection step.
// - Each building has its own line of levels ℓ = 1..ℓ_max. Level 1 opens its workshop; every level
//   is that building's next flourish and multiplies its base production by k:
//   x_i = u · k^(ℓ_i − 1) · m_i, m_i = log(1 + S) · min(1, R / 0.9) of its own unit (note 76 Prop. 7).
//   Nothing opened, nothing produced; reviews pay no coins by themselves.
// - Income is Y = X · F, F = 1 + Σ_p B_p over the puzzles of the monuments bought (rule B), B_p computed from
//   the player's solutions by puzzles.ts. No price depends on F.
// - A monument is bought once, for its price p_j fixed on the reference at its opening (note 88 §4c Rule M″,
//   from the coin schedule), once its puzzle's units are learned (content/monuments.ts says when). Buying it
//   opens its one puzzle.
// - Level ℓ costs θ·g^U·p(ℓ), with p(ℓ) Rule S's price and U the upgrades (levels 2 … ℓ_max) this town has paid
//   for (rule II.19 of the 123–124 answer), and needs the town's knowledge L ≥ τ(ℓ), the same on every building.
//   Only buying a level changes a price: lessons, reviews, openings and monuments leave U alone. p, τ, θ, g, ℓ_max
//   and k are computed by coin-schedule.ts from the content's coin inputs; none is typed. Until those inputs
//   exist only level 1 is offered, which the rule itself makes free and ungated.
// - L (note 76 §3): node-days of each built node's recall, by the planner's own daily node integral
//   (value.ts nodeDayFlat), collected at the day stamp of any practice of one of its units.
// - Nothing here touches inspiration, prices of buildings, memory or the planner (D1).

import { COIN_BASE_PRODUCTION } from "./constants.generated";
import { coinSchedule, type CoinSchedule } from "./coin-schedule";
import { TARGET, recall, recallIntegral, type Memory } from "./memory";
import { nodeDayFlat } from "./value";
import { addSolution, gap, puzzleBonus, type MetricBounds } from "./puzzles";
import type { Node } from "../content/schema";

export type Coins = {
  /** Coins held. */
  m: number;
  /** Lattice time up to which production has been added. */
  t: number;
  /** Each building's level, by node id (absent = 0, workshop not open). */
  levels: Record<string, number>;
  /** Each building's flourishes in the order the player chose them, as indices 1..ℓ_max − 1 into its set
   *  (the project lead, 2026-11-27: the player picks the order; only the count matters, so this is look alone). */
  looks: Record<string, number[]>;
  /** The town's knowledge L: collected node-days. */
  L: number;
  /** For each built node, the lattice day from which its node-days are not yet collected. */
  from: Record<string, number>;
  /** The monuments bought, by id. */
  monuments: string[];
  /** Each opened puzzle's non-dominated solutions, as score vectors (puzzles.ts addSolution). */
  fronts: Record<string, number[][]>;
};

export const newCoins = (t: number): Coins => ({ m: 0, t, levels: {}, looks: {}, L: 0, from: {}, monuments: [], fronts: {} });

/** What the coins need of a puzzle: its monument, its metrics' worst and ideal values, the gap of its curated
 *  solutions g_best and its ε (interfaces/src/engine/puzzle.ts). */
export type PuzzleTerms = { monument: string; bounds: MetricBounds; gBest: number; epsilon: number };

let puzzles: Record<string, PuzzleTerms> = {};

/** Put the content's puzzles in force (once, when a content package loads). */
export const setPuzzles = (p: Record<string, PuzzleTerms>) => { puzzles = p; };

/** Building `node`'s level `level`; past the opening, `look` is the flourish the player picked for it. */
export type CoinItem = { node: string; level: number; look?: number };

/** The schedule in force: computed from the content package's coin inputs when it loads. */
let schedule: CoinSchedule = coinSchedule({});

/** Put the content's computed schedule in force (once, when a content package loads). */
export const setCoinSchedule = (s: CoinSchedule) => { schedule = s; };

export const currentSchedule = () => schedule;

/** ℓ_max: the levels of every building's line. */
export const maxLevel = () => schedule.levels.length;

/** Whether coins have any use yet: a level past the opening exists to buy. Until then the game shows no
 *  coin side at all (game-ui review 12, principle 13: a currency with nothing to spend it on is noise). */
export const coinsShown = () => maxLevel() > 1;

export const levelOf = (c: Coins, id: string) => c.levels[id] ?? 0;

/** Puzzle p's bonus B_p now (note 85 §1), 0 until its monument is bought or while the schedule gives it no step. */
export function puzzleGain(c: Coins, p: string): number {
  const terms = puzzles[p];
  const step = schedule.bonuses[p];
  if (!terms || step === undefined || !c.monuments.includes(terms.monument)) return 0;
  return puzzleBonus(step, gap(c.fronts[p] ?? [], terms.bounds), terms.gBest, terms.epsilon);
}

/** The puzzle factor F = 1 + Σ_p B_p (rule B). */
export const puzzleFactor = (c: Coins) => Object.keys(puzzles).reduce((f, p) => f + puzzleGain(c, p), 1);

/** A monument's price, or undefined while the schedule prices none (it refused, or has no reference path). */
export const monumentPrice = (id: string): number | undefined => schedule.monuments[id];

/** Whether monument `id` can be bought now: open (its puzzle's units learned), priced, not yet bought, affordable. */
export function canBuyMonument(c: Coins, id: string, open: boolean): boolean {
  const p = monumentPrice(id);
  return open && p !== undefined && !c.monuments.includes(id) && c.m >= p;
}

/** Buy a monument, which opens its puzzle. Production must have been accrued to now first. */
export function buyMonument(c: Coins, id: string, open: boolean): Coins {
  if (!open) throw new Error("not open");
  if (c.monuments.includes(id)) throw new Error("already bought");
  const p = monumentPrice(id);
  if (p === undefined) throw new Error("not priced");
  if (c.m < p) throw new Error("cannot afford");
  return { ...c, m: c.m - p, monuments: [...c.monuments, id] };
}

/** Record a solution's scores on puzzle p, whose monument must be bought. Production must have been accrued
 *  to now first, since the puzzle factor changes from here. */
export function recordSolution(c: Coins, p: string, scores: number[]): Coins {
  const terms = puzzles[p];
  if (!terms) throw new Error(`no puzzle ${p}`);
  if (!c.monuments.includes(terms.monument)) throw new Error("its monument is not bought");
  return { ...c, fronts: { ...c.fronts, [p]: addSolution(c.fronts[p] ?? [], scores, terms.bounds) } };
}

/** A building's bought base production u · k^(ℓ − 1), 0 before level 1. Levels a town holds beyond the
 *  schedule in force (content grew and the schedule now refuses or has fewer levels, rule 15 keeps the town)
 *  produce as the schedule's top level: the content decides what a level is worth, and a refused schedule
 *  has only the opening, so no k is used that the calculation did not give (game review 18 F2). */
const base = (c: Coins, id: string) => {
  const l = Math.min(levelOf(c, id), maxLevel());
  if (l === 0) return 0;
  if (l === 1) return COIN_BASE_PRODUCTION;
  if (schedule.k === undefined) throw new Error("no level factor k");
  return COIN_BASE_PRODUCTION * Math.pow(schedule.k, l - 1);
};

/** The memory amplifier m of a building's unit at lattice time t (note 76 Prop. 7). */
export function amplifier(mem: Memory, unit: string, t: number): number {
  const u = mem[unit];
  if (!u) return 0;
  return Math.log1p(u.s) * Math.min(1, recall(u.s, t - u.last) / TARGET);
}

/** ∫ m dt from t0 to t1 for one unit, exactly: 1 while the review is not overdue (age ≤ S, so R ≥ TARGET), R / TARGET after. */
export function amplifierDays(mem: Memory, unit: string, t0: number, t1: number): number {
  const u = mem[unit];
  if (!u) return 0;
  const a = t0 - u.last, b = t1 - u.last;
  const held = Math.max(0, Math.min(b, u.s) - a);
  const after = b > u.s ? recallIntegral(u.s, Math.max(a, u.s), b) / TARGET : 0;
  return Math.log1p(u.s) * (held + after);
}

/** One building's coins a day right now: u · k^(ℓ − 1) · m, times the puzzle factor F (0 before level 1). */
export const buildingIncome = (c: Coins, mem: Memory, n: Node, t: number) => puzzleFactor(c) * base(c, n.id) * amplifier(mem, n.unit, t);

/** Coins a day right now: Y = X · F (note 85 rule B). */
export const income = (c: Coins, mem: Memory, nodes: Node[], t: number) => nodes.reduce((a, n) => a + buildingIncome(c, mem, n, t), 0);

/** Add the production from c.t to t. Memory must be the memory over that whole span. */
export function accrue(c: Coins, mem: Memory, nodes: Node[], t: number): Coins {
  if (t <= c.t) return c;
  const made = nodes.reduce((a, n) => a + puzzleFactor(c) * base(c, n.id) * amplifierDays(mem, n.unit, c.t, t), 0);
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

/** U: the upgrades past the opening this town has paid for, read from its levels. */
export const upgradesBought = (c: Coins) => Object.values(c.levels).reduce((u, l) => u + Math.max(0, Math.min(l, maxLevel()) - 1), 0);

/** Price of a level now: θ·g^U·p(ℓ) (rule II.19), p(ℓ) Rule S's. */
export function price(item: CoinItem, c: Coins): number {
  const b = schedule.levels[item.level - 1].price;
  const q = schedule.inflation;
  return q && b > 0 ? q.theta * Math.pow(q.g, upgradesBought(c)) * b : b;
}

/** Knowledge τ(ℓ) a level needs (Rule S). */
export const threshold = (item: CoinItem) => schedule.levels[item.level - 1].gate;

export const unlocked = (item: CoinItem, c: Coins) => c.L >= threshold(item);

/** A built building's next level, or undefined at ℓ_max. */
export function nextLevel(c: Coins, id: string): CoinItem | undefined {
  const level = levelOf(c, id) + 1;
  return level <= maxLevel() ? { node: id, level } : undefined;
}

/** Whether building `id`'s next level is open and affordable now. */
export function canBuy(c: Coins, id: string): boolean {
  const item = nextLevel(c, id);
  return !!item && unlocked(item, c) && c.m >= price(item, c);
}

/** Buy a level. Production must have been accrued to now first. */
export function buyItem(c: Coins, item: CoinItem, built: (id: string) => boolean): Coins {
  if (!built(item.node) || item.level !== levelOf(c, item.node) + 1 || item.level > maxLevel()) throw new Error("not open");
  if (!unlocked(item, c)) throw new Error("locked");
  const p = price(item, c);
  if (c.m < p) throw new Error("cannot afford");
  const had = c.looks[item.node] ?? [];
  if (item.level === 1 ? item.look !== undefined : !(Number.isInteger(item.look) && item.look! >= 1 && item.look! < maxLevel() && !had.includes(item.look!))) throw new Error("no such flourish");
  const looks = item.level === 1 ? c.looks : { ...c.looks, [item.node]: [...had, item.look!] };
  return { ...c, m: c.m - p, levels: { ...c.levels, [item.node]: item.level }, looks };
}

/** What a level adds to income a day at today's memory: (k − 1) · x_i, or the whole first level's x_i. */
export function levelGain(c: Coins, mem: Memory, n: Node, t: number): number {
  const after = { ...c, levels: { ...c.levels, [n.id]: levelOf(c, n.id) + 1 } };
  return buildingIncome(after, mem, n, t) - buildingIncome(c, mem, n, t);
}
