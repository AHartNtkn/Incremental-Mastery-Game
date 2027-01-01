// Coins, the one currency (docs/design.md, economy philosophy, A8, A9; prices and rates in economy.ts).
//
// - Every built building makes coins while the game is open, with nothing to collect, and none while it is closed.
//   Building i makes F · A_i · s·q^b·ln(1 + I) a minute: A_i = 1 + its upgrades, F = 1 + Σ_p B_p over the puzzles of the
//   monuments bought (A9 "How puzzles pay"). One whose review is due makes nothing until the review is done.
// - Coins buy skills and flash cards (game.ts, cards.ts), upgrades, and monuments. Upgrades and monuments never change
//   the price of a skill, and a skill never changes the price of an upgrade.

import { noSchedule, type CoinSchedule } from "./coin-schedule";
import { UPGRADES, buildingRate, builtCount, cardsLearned, economy, isDue, upgradePrice, type Cards } from "./economy";
import type { Memory } from "./memory";
import { addSolution, gap, puzzleBonus, type MetricBounds } from "./puzzles";

export type Coins = {
  /** Coins held. */
  m: number;
  /** Each building's upgrades bought, by node id (absent = 0). */
  levels: Record<string, number>;
  /** Each building's upgrades in the order the player chose them, as indices into its set (only the count
   *  matters for income and price; the order is the player's look). */
  looks: Record<string, number[]>;
  /** J: every upgrade and monument bought so far. */
  bought: number;
  /** The monuments bought, by id. */
  monuments: string[];
  /** Each opened puzzle's non-dominated solutions, as score vectors (puzzles.ts addSolution). */
  fronts: Record<string, number[][]>;
};

export const newCoins = (): Coins => ({ m: 0, levels: {}, looks: {}, bought: 0, monuments: [], fronts: {} });

/** What the coins need of a puzzle: its monument, its metrics' worst and ideal values, the gap of its curated
 *  solutions g_best and its ε (interfaces/src/library/puzzle.ts). */
export type PuzzleTerms = { monument: string; bounds: MetricBounds; gBest: number; epsilon: number };

let puzzles: Record<string, PuzzleTerms> = {};

/** Put the content's puzzles in force (once, when a content package loads). */
export const setPuzzles = (p: Record<string, PuzzleTerms>) => { puzzles = p; };

/** Building `node`'s next upgrade, `level` = its upgrades after buying; `look` is the one the player picked. */
export type CoinItem = { node: string; level: number; look?: number };

let schedule: CoinSchedule = noSchedule();

/** Put the course's calculated schedule in force (once, when a content package loads). */
export const setCoinSchedule = (s: CoinSchedule) => { schedule = s; };

export const currentSchedule = () => schedule;

export const levelOf = (c: Coins, id: string) => c.levels[id] ?? 0;

/** Puzzle p's bonus B_p now, 0 until its monument is bought or while the schedule gives it no step. */
export function puzzleGain(c: Coins, p: string): number {
  const terms = puzzles[p];
  const step = schedule.bonuses[p];
  if (!terms || step === undefined || !c.monuments.includes(terms.monument)) return 0;
  return puzzleBonus(step, gap(c.fronts[p] ?? [], terms.bounds), terms.gBest, terms.epsilon);
}

/** The puzzle factor F = 1 + Σ_p B_p. */
export const puzzleFactor = (c: Coins) => Object.keys(puzzles).reduce((f, p) => f + puzzleGain(c, p), 1);

/** Building i's upgrade factor A_i: each upgrade adds as much as the building makes by itself. */
export const upgradeFactor = (c: Coins, id: string) => 1 + levelOf(c, id);

/** What the town's income depends on. */
export type Town = { coins: Coins; sites: Record<string, unknown>; mem: Memory; cards: Cards };

/** Each built building's coins a minute of play on day `today`, by node id, and each learned card's, by card id. */
export function rates(t: Town, nodes: { id: string; unit: string }[], today: number): Record<string, number> {
  const w = economy().card, b = builtCount(t.sites) + cardsLearned(t.cards) * w, f = puzzleFactor(t.coins), out: Record<string, number> = {};
  for (const n of nodes) {
    const m = t.mem[n.unit];
    if (t.sites[n.id] === "built" && m) out[n.id] = isDue(m, today) ? 0 : f * upgradeFactor(t.coins, n.id) * buildingRate(b, m.s);
  }
  for (const [id, m] of Object.entries(t.cards)) if (m) out[id] = isDue(m, today) ? 0 : f * w * buildingRate(b, m.s);
  return out;
}

/** The town's coins a minute of play. */
export const income = (r: Record<string, number>) => Object.values(r).reduce((a, x) => a + x, 0);

/** Pay `price` from the coins held. */
export function pay(c: Coins, price: number): Coins {
  if (!affords(c, price)) throw new Error("cannot afford");
  return { ...c, m: Math.max(0, c.m - price) };
}
export const affords = (c: Coins, price: number) => c.m >= price * (1 - 1e-9);

/** A monument's base price, or undefined while the schedule prices none. */
export const monumentBase = (id: string): number | undefined => schedule.monuments[id];

/** A monument's price now: g^J times its base. */
export function monumentPrice(c: Coins, id: string): number | undefined {
  const b = monumentBase(id);
  return b === undefined ? undefined : Math.pow(economy().g, c.bought) * b;
}

/** Whether monument `id` can be bought now: open (its puzzle's skills learned), priced, not yet bought, affordable. */
export function canBuyMonument(c: Coins, id: string, open: boolean): boolean {
  const p = monumentPrice(c, id);
  return open && p !== undefined && !c.monuments.includes(id) && affords(c, p);
}

/** Buy a monument, which opens its puzzle. Income must have been added up to now first. */
export function buyMonument(c: Coins, id: string, open: boolean): Coins {
  if (!open) throw new Error("not open");
  if (c.monuments.includes(id)) throw new Error("already bought");
  const p = monumentPrice(c, id);
  if (p === undefined) throw new Error("not priced");
  return { ...pay(c, p), bought: c.bought + 1, monuments: [...c.monuments, id] };
}

/** Record a solution's scores on puzzle p, whose monument must be bought. Income must have been added
 *  up to now first: the new factor applies from now on. */
export function recordSolution(c: Coins, p: string, scores: number[]): Coins {
  const terms = puzzles[p];
  if (!terms) throw new Error(`no puzzle ${p}`);
  if (!c.monuments.includes(terms.monument)) throw new Error("its monument is not bought");
  return { ...c, fronts: { ...c.fronts, [p]: addSolution(c.fronts[p] ?? [], scores, terms.bounds) } };
}

/** Price of an upgrade now: U·g^J·h^ℓ, ℓ the upgrades its building already has. */
export const price = (item: CoinItem, c: Coins) => upgradePrice(c.bought, item.level - 1);

/** A built building's next upgrade, or undefined once it has all of them. */
export function nextLevel(c: Coins, id: string): CoinItem | undefined {
  const level = levelOf(c, id) + 1;
  return level <= UPGRADES ? { node: id, level } : undefined;
}

/** Whether building `id`'s next upgrade is affordable now. */
export function canBuy(c: Coins, id: string): boolean {
  const item = nextLevel(c, id);
  return !!item && affords(c, price(item, c));
}

/** Buy an upgrade, `look` one of the building's upgrades not yet picked. Income must have been added up to now first. */
export function buyItem(c: Coins, item: CoinItem, built: (id: string) => boolean): Coins {
  if (!built(item.node) || item.level !== levelOf(c, item.node) + 1 || item.level > UPGRADES) throw new Error("not open");
  const had = c.looks[item.node] ?? [];
  if (!(Number.isInteger(item.look) && item.look! >= 0 && item.look! < UPGRADES && !had.includes(item.look!))) throw new Error("no such upgrade");
  return { ...pay(c, price(item, c)), bought: c.bought + 1, levels: { ...c.levels, [item.node]: item.level }, looks: { ...c.looks, [item.node]: [...had, item.look!] } };
}
