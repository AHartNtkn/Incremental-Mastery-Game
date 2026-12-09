// Coins: the second currency (design.md "Two currencies, two jobs", A8, A9).
//
// - Real time: every built building produces coins all the time, whether or not the player plays. Finishing a
//   lesson or review never pays coins ("Two currencies, two jobs"). A lesson matters to coins only by adding a
//   building, and a review only through the memory amplifier.
// - Building i produces F · φ · c · A_i · m_i(t) coins a day: c the coin unit, A_i = Π_{ℓ ≤ upgrades of i} k_ℓ its
//   upgrade factor, m_i(t) the memory amplifier of its skill (note 76 Prop. 7: "how well the player remembers
//   their skills multiplies what coin upgrades produce"), F = 1 + Σ_p B_p over the puzzles of the monuments
//   bought (A9 "How puzzles pay"), and φ = n / d how fast the player is learning: n skills learned over d, the
//   days since the town was founded, counting the current one ("Their rate grows with how fast the player is
//   learning"; docs/theory/161 §5).
// - An upgrade costs g^J · b(ℓ), J every purchase so far, monuments included, ℓ the upgrades its building
//   has (A8 "What coins buy"); a monument costs g^J times its base (A9). Upgrade ℓ needs gate(ℓ) skills learned
//   (design.md: "some coin upgrades can't be bought until the player has learned ... more").
// - Every number of the schedule is calculated from the course (coin-schedule.ts); until it is, a course has
//   no upgrades and the game shows no coin side.
// - Nothing here touches inspiration, prices of buildings, memory or the planner.

import { COIN_BASE_PRODUCTION } from "./constants.generated";
import { noSchedule, type CoinSchedule } from "./coin-schedule";
import { TARGET, recall, recallIntegral, type Memory } from "./memory";
import { addSolution, gap, puzzleBonus, type MetricBounds } from "./puzzles";
import type { Node } from "../content/schema";

export type Coins = {
  /** Coins held. */
  m: number;
  /** Lattice time up to which production has been added. */
  t: number;
  /** Lattice day the town was founded: the days of the learning pace φ are counted from here. */
  start: number;
  /** Each building's upgrades bought, by node id (absent = 0). */
  levels: Record<string, number>;
  /** Each building's upgrades in the order the player chose them, as indices into its set (only the count
   *  matters for income and price; the order is the player's look). */
  looks: Record<string, number[]>;
  /** J: every purchase so far, monuments included. */
  bought: number;
  /** The monuments bought, by id. */
  monuments: string[];
  /** Each opened puzzle's non-dominated solutions, as score vectors (puzzles.ts addSolution). */
  fronts: Record<string, number[][]>;
};

export const newCoins = (t: number): Coins => ({ m: 0, t, start: Math.floor(t), levels: {}, looks: {}, bought: 0, monuments: [], fronts: {} });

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

/** The upgrades each building has. */
export const maxLevel = () => schedule.k.length;

/** Whether coins have any use: the course has upgrades to buy. Until then the game shows no coin side. */
export const coinsShown = () => maxLevel() > 0;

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

/** Building i's upgrade factor A_i: the product of its bought upgrades' factors. */
export function upgradeFactor(c: Coins, id: string): number {
  let a = 1;
  for (let l = 0; l < Math.min(levelOf(c, id), maxLevel()); l++) a *= schedule.k[l];
  return a;
}

/** The memory amplifier of a unit at lattice time t (note 76 Prop. 7): ln(1 + S), times recall over the target
 *  once the unit is overdue. 0 for a unit not learned. */
export function amplifier(mem: Memory, unit: string, t: number): number {
  const u = mem[unit];
  if (!u) return 0;
  return Math.log1p(u.s) * Math.min(1, recall(u.s, t - u.last) / TARGET);
}

/** ∫ amplifier dt from t0 to t1, on the memory in force over that whole span. */
export function amplifierDays(mem: Memory, unit: string, t0: number, t1: number): number {
  const u = mem[unit];
  if (!u) return 0;
  const a = t0 - u.last, b = t1 - u.last;
  const held = Math.max(0, Math.min(b, u.s) - a);
  const after = b > u.s ? recallIntegral(u.s, Math.max(a, u.s), b) / TARGET : 0;
  return Math.log1p(u.s) * (held + after);
}

/** The days counted by the learning pace at t: the days since the town was founded, the current one included. */
const daysIn = (c: Coins, t: number) => Math.floor(t) - c.start + 1;

/** How fast the player is learning at t, φ = n / d: skills learned over days so far. */
export function pace(c: Coins, nodes: Node[], built: (id: string) => boolean, t: number): number {
  return nodes.filter((n) => built(n.id)).length / daysIn(c, t);
}

/** Building n's coins a day before the learning pace, at t: F · c · A_i · m_i(t), 0 unless built. */
const own = (c: Coins, mem: Memory, n: Node, built: (id: string) => boolean, t: number) =>
  built(n.id) ? puzzleFactor(c) * COIN_BASE_PRODUCTION * upgradeFactor(c, n.id) * amplifier(mem, n.unit, t) : 0;

/** Building n's coins a day at t: φ · F · c · A_i · m_i(t). */
export const buildingIncome = (c: Coins, mem: Memory, nodes: Node[], n: Node, built: (id: string) => boolean, t: number) =>
  pace(c, nodes, built, t) * own(c, mem, n, built, t);

/** The town's coins a day at t. */
export const income = (c: Coins, mem: Memory, nodes: Node[], built: (id: string) => boolean, t: number) =>
  pace(c, nodes, built, t) * nodes.reduce((a, n) => a + own(c, mem, n, built, t), 0);

/** Add the production from c.t to t, day by day since φ changes at each new day. Memory and the buildings built
 *  must be those in force over the whole span. */
export function accrue(c: Coins, mem: Memory, nodes: Node[], built: (id: string) => boolean, t: number): Coins {
  if (t <= c.t) return c;
  const F = puzzleFactor(c);
  const learned = nodes.filter((n) => built(n.id));
  let made = 0;
  for (let a = c.t; a < t; ) {
    const b = Math.min(t, Math.floor(a) + 1);
    const phi = learned.length / daysIn(c, a);
    made += phi * learned.reduce((s, n) => s + F * COIN_BASE_PRODUCTION * upgradeFactor(c, n.id) * amplifierDays(mem, n.unit, a, b), 0);
    a = b;
  }
  return { ...c, m: c.m + made, t };
}

/** A monument's base price, or undefined while the schedule prices none. */
export const monumentBase = (id: string): number | undefined => schedule.monuments[id];

/** A monument's price now: g^J times its base. */
export function monumentPrice(c: Coins, id: string): number | undefined {
  const b = monumentBase(id);
  return b === undefined ? undefined : Math.pow(schedule.g, c.bought) * b;
}

/** Whether monument `id` can be bought now: open (its puzzle's skills learned), priced, not yet bought, affordable. */
export function canBuyMonument(c: Coins, id: string, open: boolean): boolean {
  const p = monumentPrice(c, id);
  return open && p !== undefined && !c.monuments.includes(id) && c.m >= p;
}

/** Buy a monument, which opens its puzzle. Production must have been accrued to now first. */
export function buyMonument(c: Coins, id: string, open: boolean): Coins {
  if (!open) throw new Error("not open");
  if (c.monuments.includes(id)) throw new Error("already bought");
  const p = monumentPrice(c, id);
  if (p === undefined) throw new Error("not priced");
  if (c.m < p) throw new Error("cannot afford");
  return { ...c, m: c.m - p, bought: c.bought + 1, monuments: [...c.monuments, id] };
}

/** Record a solution's scores on puzzle p, whose monument must be bought. Production must have been accrued
 *  to now first: the new factor applies from now on. */
export function recordSolution(c: Coins, p: string, scores: number[]): Coins {
  const terms = puzzles[p];
  if (!terms) throw new Error(`no puzzle ${p}`);
  if (!c.monuments.includes(terms.monument)) throw new Error("its monument is not bought");
  return { ...c, fronts: { ...c.fronts, [p]: addSolution(c.fronts[p] ?? [], scores, terms.bounds) } };
}

/** Price of an upgrade now: g^J · b(ℓ), ℓ the upgrades its building already has. */
export const price = (item: CoinItem, c: Coins) => Math.pow(schedule.g, c.bought) * schedule.b[item.level - 1];

/** Skills learned that upgrade `level` of any building needs. */
export const threshold = (item: CoinItem) => schedule.gates[item.level - 1];

export const unlocked = (item: CoinItem, learned: number) => learned >= threshold(item);

/** A built building's next upgrade, or undefined once it has all of them. */
export function nextLevel(c: Coins, id: string): CoinItem | undefined {
  const level = levelOf(c, id) + 1;
  return level <= maxLevel() ? { node: id, level } : undefined;
}

/** Whether building `id`'s next upgrade is open and affordable now, with `learned` skills learned. */
export function canBuy(c: Coins, id: string, learned: number): boolean {
  const item = nextLevel(c, id);
  return !!item && unlocked(item, learned) && c.m >= price(item, c);
}

/** Buy an upgrade, `look` one of the building's upgrades not yet picked. Production must have been accrued first. */
export function buyItem(c: Coins, item: CoinItem, built: (id: string) => boolean, learned: number): Coins {
  if (!built(item.node) || item.level !== levelOf(c, item.node) + 1 || item.level > maxLevel()) throw new Error("not open");
  if (!unlocked(item, learned)) throw new Error("locked");
  const p = price(item, c);
  if (c.m < p) throw new Error("cannot afford");
  const had = c.looks[item.node] ?? [];
  if (!(Number.isInteger(item.look) && item.look! >= 0 && item.look! < maxLevel() && !had.includes(item.look!))) throw new Error("no such upgrade");
  return { ...c, m: c.m - p, bought: c.bought + 1, levels: { ...c.levels, [item.node]: item.level }, looks: { ...c.looks, [item.node]: [...had, item.look!] } };
}

/** What building n's next upgrade adds to its coins a day now: (k_ℓ − 1) times its current production. */
export function levelGain(c: Coins, mem: Memory, nodes: Node[], n: Node, built: (id: string) => boolean, t: number): number {
  const item = nextLevel(c, n.id);
  if (!item) return 0;
  return (schedule.k[item.level - 1] - 1) * buildingIncome(c, mem, nodes, n, built, t);
}
