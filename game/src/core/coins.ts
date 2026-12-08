// Coins: the second currency (design.md "Two currencies, two jobs", A8, A9; docs/theory/161 §6–§7, on the
// answer to ask 126).
//
// - Income follows lessons (161 §7). Each passed lesson starts a payment of m · c · Σ_i A_i base coins, paid
//   evenly over the new skill's first interval (FSRS-6: one day). So a player who keeps up its reviews has the
//   same coins after its n-th lesson whatever it studies a day.
// - The puzzle factor F applies to every base coin, paid before or after (161 §8): income is F · B, B the base
//   coins paid so far, and when F rises by ΔF the town is paid ΔF · B more over the next day. So when a puzzle
//   is played makes no difference to what it brings, and it never pays to put off an available lesson for one.
// - After every skill is mastered, a slow tail keeps income finite for a player missing a puzzle, at the rate
//   that makes its wait the leave-one-out wall (161 §11, note 148 §6).
// - c is the coin unit; A_i = Π_{ℓ ≤ upgrades of i} k_ℓ is building i's upgrade factor (A8 "Upgrades weigh as much
//   as puzzles": Π k_ℓ over a building's upgrades is F_max); F = 1 + Σ_p B_p over the puzzles of the monuments
//   bought (A9 "How puzzles pay"); m ∈ [0, 1] is how well the skills are remembered: the mean over learned units
//   of min(1, R / R at its due age), 1 while no review is overdue (ask 126 answer (6), without a floor).
// - An upgrade costs g^J · b(ℓ), J every purchase so far, monuments included, ℓ the upgrades its building
//   has (A8 "What coins buy"); a monument costs g^J times its base (A9). Upgrade ℓ needs gate(ℓ) skills learned
//   (design.md: "some coin upgrades can't be bought until the player has learned ... more").
// - Every number of the schedule is calculated from the course (coin-schedule.ts); until it is, a course has
//   no upgrades and the game shows no coin side.
// - Nothing here touches inspiration, prices of buildings, memory or the planner.

import { COIN_BASE_PRODUCTION } from "./constants.generated";
import { noSchedule, type CoinSchedule } from "./coin-schedule";
import { S0, nextInterval, recall, type Memory } from "./memory";
import { addSolution, gap, puzzleBonus, type MetricBounds } from "./puzzles";
import type { Node } from "../content/schema";

/** A payment: `size` paid evenly from `from` over PAYMENT_DAYS (base coins for a lesson, coins for a catch-up). */
export type Payment = { from: number; size: number };

/** How long a lesson's payment lasts: the new skill's first FSRS-6 interval (ask 126 answer §2.2 needs it at
 *  most the gap between a lesson and the earliest mastery, a later day). */
export const PAYMENT_DAYS = nextInterval(S0);

export type Coins = {
  /** Coins held. */
  m: number;
  /** Lattice time up to which income has been added. */
  t: number;
  /** Lattice time the town was founded: T is counted from here. */
  start: number;
  /** Each building's upgrades bought, by node id (absent = 0). */
  levels: Record<string, number>;
  /** Each building's upgrades in the order the player chose them, as indices into its set (only the count
   *  matters for income and price; the order is the player's look). */
  looks: Record<string, number[]>;
  /** J: every purchase so far, monuments included. */
  bought: number;
  /** B: base coins paid so far, before the puzzle factor. */
  base: number;
  /** Lesson payments not yet fully paid, in base coins. */
  pay: Payment[];
  /** Puzzle catch-up payments not yet fully paid, in coins. */
  catchUp: Payment[];
  /** Once every skill is mastered: from when, and the tail's coins a day (before the memory factor). */
  after?: { from: number; perDay: number };
  /** The monuments bought, by id. */
  monuments: string[];
  /** Each opened puzzle's non-dominated solutions, as score vectors (puzzles.ts addSolution). */
  fronts: Record<string, number[][]>;
};

export const newCoins = (t: number): Coins => ({ m: 0, t, start: t, levels: {}, looks: {}, bought: 0, base: 0, pay: [], catchUp: [], monuments: [], fronts: {} });

/** What the coins need of a puzzle: its monument, its metrics' worst and ideal values, the gap of its curated
 *  solutions g_best and its ε (interfaces/src/engine/puzzle.ts). */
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

/** How well the skills are remembered at t: the mean over learned units of min(1, R / R at the unit's due age). */
export function memoryFactor(mem: Memory, t: number): number {
  const us = Object.values(mem);
  if (!us.length) return 1;
  return us.reduce((a, u) => a + Math.min(1, recall(u.s, t - u.last) / recall(u.s, nextInterval(u.s))), 0) / us.length;
}

/** The town's production: what one lesson pays in base coins, before the memory factor: c · Σ_i A_i. */
export const production = (c: Coins, nodes: Node[], built: (id: string) => boolean) =>
  COIN_BASE_PRODUCTION * nodes.reduce((a, n) => a + (built(n.id) ? upgradeFactor(c, n.id) : 0), 0);

const rateOf = (ps: Payment[], t: number) => ps.reduce((a, p) => a + (t >= p.from && t < p.from + PAYMENT_DAYS ? p.size / PAYMENT_DAYS : 0), 0);
const paidIn = (ps: Payment[], t0: number, t1: number) =>
  ps.reduce((a, p) => a + (p.size / PAYMENT_DAYS) * Math.max(0, Math.min(t1, p.from + PAYMENT_DAYS) - Math.max(t0, p.from)), 0);

/** Coins a day arriving at t: lesson payments times F, catch-up payments, and after mastery the tail. */
export function income(c: Coins, mem: Memory, t: number): number {
  const after = c.after && t >= c.after.from ? c.after.perDay * memoryFactor(mem, t) : 0;
  return puzzleFactor(c) * rateOf(c.pay, t) + rateOf(c.catchUp, t) + after;
}

/** Add the income from c.t to t. The memory factor of the tail is taken at c.t, the start of the span. */
export function accrue(c: Coins, mem: Memory, t: number): Coins {
  if (t <= c.t) return c;
  const base = paidIn(c.pay, c.t, t);
  let made = puzzleFactor(c) * base + paidIn(c.catchUp, c.t, t);
  if (c.after) made += c.after.perDay * memoryFactor(mem, c.t) * Math.max(0, t - Math.max(c.t, c.after.from));
  const live = (p: Payment) => p.from + PAYMENT_DAYS > t;
  return { ...c, m: c.m + made, base: c.base + base, t, pay: c.pay.filter(live), catchUp: c.catchUp.filter(live) };
}

/** A passed lesson starts its payment: the town's production with its new building, times the memory factor.
 *  Income must have been accrued to t first. */
export function startPayment(c: Coins, mem: Memory, nodes: Node[], built: (id: string) => boolean, t: number): Coins {
  return { ...c, pay: [...c.pay, { from: t, size: memoryFactor(mem, t) * production(c, nodes, built) }] };
}

/** What a lesson would pay now, in coins, with `built` counting its new building. */
export const lessonPays = (c: Coins, mem: Memory, nodes: Node[], built: (id: string) => boolean, t: number) =>
  puzzleFactor(c) * memoryFactor(mem, t) * production(c, nodes, built);

/** The tail's coins a day for a player who studied `minutesPerDay` on average: the least β_p · B / W_p over the
 *  puzzles, W_p = (1 + w_t) · M_p / minutesPerDay (note 148 §6), so a player missing any one puzzle waits at
 *  least its wall. 0 while the schedule has no puzzles or their minutes. */
export function tailRate(c: Coins, minutesPerDay: number): number {
  const w = schedule.wall;
  const ps = Object.keys(schedule.bonuses);
  if (!w || !ps.length || !(minutesPerDay > 0)) return 0;
  return Math.min(...ps.map((p) => (schedule.bonuses[p] * c.base * minutesPerDay) / ((1 + w.margin) * w.minutes[p])));
}

/** Every skill is mastered at t for the first time: the tail starts. */
export function reachMastery(c: Coins, minutesPerDay: number, t: number): Coins {
  if (c.after) return c;
  return { ...c, after: { from: t, perDay: tailRate(c, minutesPerDay) } };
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

/** Buy a monument, which opens its puzzle. Income must have been accrued to now first. */
export function buyMonument(c: Coins, id: string, open: boolean): Coins {
  if (!open) throw new Error("not open");
  if (c.monuments.includes(id)) throw new Error("already bought");
  const p = monumentPrice(c, id);
  if (p === undefined) throw new Error("not priced");
  if (c.m < p) throw new Error("cannot afford");
  return { ...c, m: c.m - p, bought: c.bought + 1, monuments: [...c.monuments, id] };
}

/** Record a solution's scores on puzzle p, whose monument must be bought. Income must have been accrued to now
 *  first. If the puzzle factor rises by ΔF, the base coins already paid are paid ΔF more, over the next day. */
export function recordSolution(c: Coins, p: string, scores: number[]): Coins {
  const terms = puzzles[p];
  if (!terms) throw new Error(`no puzzle ${p}`);
  if (!c.monuments.includes(terms.monument)) throw new Error("its monument is not bought");
  const next = { ...c, fronts: { ...c.fronts, [p]: addSolution(c.fronts[p] ?? [], scores, terms.bounds) } };
  const dF = puzzleFactor(next) - puzzleFactor(c);
  return dF > 0 && c.base > 0 ? { ...next, catchUp: [...c.catchUp, { from: c.t, size: dF * c.base }] } : next;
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

/** Buy an upgrade, `look` one of the building's upgrades not yet picked. Income must have been accrued first. */
export function buyItem(c: Coins, item: CoinItem, built: (id: string) => boolean, learned: number): Coins {
  if (!built(item.node) || item.level !== levelOf(c, item.node) + 1 || item.level > maxLevel()) throw new Error("not open");
  if (!unlocked(item, learned)) throw new Error("locked");
  const p = price(item, c);
  if (c.m < p) throw new Error("cannot afford");
  const had = c.looks[item.node] ?? [];
  if (!(Number.isInteger(item.look) && item.look! >= 0 && item.look! < maxLevel() && !had.includes(item.look!))) throw new Error("no such upgrade");
  return { ...c, m: c.m - p, bought: c.bought + 1, levels: { ...c.levels, [item.node]: item.level }, looks: { ...c.looks, [item.node]: [...had, item.look!] } };
}

/** What an upgrade adds to what each later lesson pays: (k_ℓ − 1) · A_i · F · c. */
export function levelGain(c: Coins, n: Node): number {
  const item = nextLevel(c, n.id);
  if (!item) return 0;
  return (schedule.k[item.level - 1] - 1) * upgradeFactor(c, n.id) * puzzleFactor(c) * COIN_BASE_PRODUCTION;
}
