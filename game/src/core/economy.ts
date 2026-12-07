// The inspiration economy (design.md A3, A4 and the economy philosophy; derived in docs/theory/160):
// - Every built building fills its own harvest bar over one day at its rate, s·q^b·ln(1 + I), b the buildings
//   built and I its skill's review interval in days (FSRS-6's scheduled interval). A full bar waits to be
//   collected, and the next harvest starts filling when it is, so a building holds at most one harvest.
// - The skill bought after n purchases costs P₁·r^n; the first is free.
// - s and q come from "The scale" (the first lesson earns 1, the end point a day's harvest with everything
//   just mastered); r and P₁ from A4 (the worst player who keeps up affords the next skill from each day's
//   harvest, as tightly as possible); the starting fund from "The start" (every skill open before the first
//   harvest). Nothing here is typed: skillEconomy computes it from the course when it loads.

import type { Memory } from "./memory";
import { nextInterval } from "./memory";
import { END_HARVEST, FIRST_LESSON_EARNS, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The skill economy of one course (theory/160): the rate scale s and income factor q, the price factor r and
 *  first price P₁, the starting fund, and R, the skills open before the first harvest. */
export type SkillEconomy = { s: number; q: number; r: number; P1: number; fund: number; R: number };

/** The skills open before any harvest has come in, the free first among them (theory/160 §5): from nothing
 *  learned, every skill with no prerequisites whose problems' own prerequisites are met by skills learned so far. */
export function openBeforeHarvest(nodes: { id: string; prereqs: string[]; opens?: string[][] }[]): number {
  const learned = new Set<string>();
  for (let grew = true; grew;) {
    grew = false;
    for (const n of nodes) {
      if (learned.has(n.id) || n.prereqs.length) continue;
      if (!n.opens?.length || n.opens.some((set) => set.every((p) => learned.has(p)))) { learned.add(n.id); grew = true; }
    }
  }
  return learned.size;
}

/** theory/160 §§3–5 on the course. */
export function skillEconomy(nodes: { id: string; prereqs: string[]; opens?: string[][] }[]): SkillEconomy {
  const N = nodes.length;
  if (N < 1 + 1) throw new Error("a skill economy needs at least two skills");
  const m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
  // The scale: s·q·m₀ = FIRST_LESSON_EARNS and s·q^N·N·m_M = END_HARVEST.
  const q = Math.pow((END_HARVEST * m0) / (FIRST_LESSON_EARNS * N * mM), 1 / (N - 1));
  const s = FIRST_LESSON_EARNS / (q * m0);
  // A4: ρ_n = s·q^n·n·m₀ / (P₁·r^n) equal to 1 at n = R and n = N − 1, the ends of the stages the fund does not
  // cover; between them it is at most (n*/R)·e^(aR − 1), n* = 1/a.
  const R = Math.max(1, Math.min(openBeforeHarvest(nodes), N - 1));
  const r = R < N - 1 ? q * Math.pow((N - 1) / R, 1 / (N - 1 - R)) : q;
  const P1 = (s * m0 * R * Math.pow(q, R)) / Math.pow(r, R);
  // The start: the fund buys every other skill open before the first harvest.
  let fund = 0;
  for (let n = 1; n < R; n++) fund += P1 * Math.pow(r, n);
  return { s, q, r, P1, fund, R };
}

let current: SkillEconomy | undefined;

/** Put a course's economy in force (when its content loads or a town starts). */
export const setSkillEconomy = (e: SkillEconomy) => { current = e; };

export function economy(): SkillEconomy {
  if (!current) throw new Error("no skill economy: the content has not been loaded");
  return current;
}

/** The skills bought: every site laid out or built. */
export const bought = (sites: Record<string, unknown>) => Object.keys(sites).length;
/** The buildings built: every lesson passed. */
export const builtCount = (sites: Record<string, unknown>) => Object.values(sites).filter((s) => s === "built").length;

/** The next skill's price after n bought; the first is free ("The start"). */
export const skillPrice = (n: number) => (n === 0 ? 0 : economy().P1 * Math.pow(economy().r, n));

/** A building's inspiration per day with `b` buildings built, its skill's unit at stability `stab`. */
export const harvestRate = (b: number, stab: number) => economy().s * Math.pow(economy().q, b) * Math.log1p(nextInterval(stab));

/** Each built building's rate per day, by node id. */
export function rates(nodes: { id: string; unit: string }[], sites: Record<string, unknown>, mem: Memory): Record<string, number> {
  const b = builtCount(sites), out: Record<string, number> = {};
  for (const n of nodes) if (sites[n.id] === "built" && mem[n.unit]) out[n.id] = harvestRate(b, mem[n.unit].s);
  return out;
}

/** The town's inspiration per day: every building's rate. */
export const dailyRate = (r: Record<string, number>) => Object.values(r).reduce((a, x) => a + x, 0);

/** One building's harvest: what it holds, and how much of its day it has filled (0 to ripenDays). */
export type Harvest = { amount: number; filled: number };
/** store: inspiration to spend. harvests: each built building's harvest, by node id. */
export type Purse = { store: number; harvests: Record<string, Harvest> };

export const isRipe = (h: Harvest) => h.filled >= TUNING.ripenDays;

/** Fill every building's harvest for `dt` days at its rate: a building fills until its day is full and then
 *  waits. A building not yet in the purse starts empty. Exact while the rates hold. */
export function ripen(p: Purse, r: Record<string, number>, dt: number): Purse {
  const harvests: Record<string, Harvest> = { ...p.harvests };
  for (const [id, rate] of Object.entries(r)) {
    const h = harvests[id] ?? { amount: 0, filled: 0 };
    const add = Math.max(0, Math.min(dt, TUNING.ripenDays - h.filled));
    harvests[id] = { amount: h.amount + rate * add, filled: h.filled + add };
  }
  return { ...p, harvests };
}

/** Inspiration in full bars, waiting to be collected. */
export const ripe = (p: Purse) => Object.values(p.harvests).reduce((a, h) => a + (isRipe(h) ? h.amount : 0), 0);

/** Collect every full bar (or only building `id`'s): its harvest goes to the store and its next one starts. */
export function collect(p: Purse, id?: string): Purse {
  let store = p.store;
  const harvests: Record<string, Harvest> = { ...p.harvests };
  for (const [k, h] of Object.entries(p.harvests)) {
    if ((id !== undefined && k !== id) || !isRipe(h)) continue;
    store += h.amount;
    harvests[k] = { amount: 0, filled: 0 };
  }
  return { store, harvests };
}

/** Days until the full bars, collected as they fill, cover `need` more than the store holds: 0 when they already
 *  do, Infinity when every bar together won't. At today's rates. */
export function daysUntil(p: Purse, r: Record<string, number>, need: number): number {
  let have = ripe(p);
  if (have >= need) return 0;
  const coming = Object.entries(r).map(([id, rate]) => {
    const h = p.harvests[id] ?? { amount: 0, filled: 0 };
    return isRipe(h) ? undefined : { at: TUNING.ripenDays - h.filled, amount: h.amount + rate * (TUNING.ripenDays - h.filled) };
  }).filter((x): x is { at: number; amount: number } => !!x).sort((a, b) => a.at - b.at);
  for (const c of coming) {
    have += c.amount;
    if (have >= need) return c.at;
  }
  return Infinity;
}

/** The next bar to fill: days until it does (Infinity if none is filling). */
export const nextRipe = (p: Purse, r: Record<string, number>) =>
  Object.keys(r).reduce((a, id) => {
    const h = p.harvests[id];
    return h && isRipe(h) ? a : Math.min(a, TUNING.ripenDays - (h?.filled ?? 0));
  }, Infinity);
