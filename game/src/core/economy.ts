// The inspiration economy (design.md A3, A4 and the economy philosophy; derived in docs/theory/160):
// - Every built building adds s·q^b·ln(1 + I) a day to the town's income, b the buildings built and I its skill's
//   review interval in days (FSRS-6's scheduled interval). The income gathers at the town center, which holds up
//   to one day's income and stops filling when full until it is collected.
// - The skill bought after n purchases costs P₁·r^n; the first is free.
// - s and q come from "The scale"; r and P₁ from A4 "Who prices are set for"; the start's size R from "The start"
//   (the smallest for which, from then on, one day's income never buys two skills). Nothing here is typed:
//   skillEconomy computes it from the course when it loads.

import type { Memory } from "./memory";
import { nextInterval } from "./memory";
import { END_HARVEST, FIRST_LESSON_EARNS, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The skill economy of one course (theory/160): the rate scale s and income factor q, the price factor r and
 *  first price P₁, the starting fund, and R, the skills the start buys (the free first among them). */
export type SkillEconomy = { s: number; q: number; r: number; P1: number; fund: number; R: number };

/** theory/160 §4 for a start of R skills on N: the price factor over the income factor, e^a, and the most a
 *  day's income buys in next prices at the worst stage after the start, ρ_max. */
function pricesFrom(N: number, R: number): { a: number; rhoMax: number } {
  if (R >= N - 1) return { a: 0, rhoMax: 1 };
  const a = Math.log((N - 1) / R) / (N - 1 - R), nStar = 1 / a;
  return { a, rhoMax: R < nStar && nStar < N - 1 ? (nStar / R) * Math.exp(a * R - 1) : 1 };
}

/** theory/160 §§3–5 on the course. */
export function skillEconomy(nodes: unknown[]): SkillEconomy {
  const N = nodes.length;
  if (N < 1 + 1) throw new Error("a skill economy needs at least two skills");
  const m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
  // The scale: s·q·m₀ = FIRST_LESSON_EARNS and s·q^N·N·m_M = END_HARVEST.
  const q = Math.pow((END_HARVEST * m0) / (FIRST_LESSON_EARNS * N * mM), 1 / (N - 1));
  const s = FIRST_LESSON_EARNS / (q * m0);
  // The start: the least R for which a day's income at worst stays below two next skills, ρ_max < 1 + r.
  let R = 1;
  while (R < N - 1 && pricesFrom(N, R).rhoMax >= 1 + q * Math.exp(pricesFrom(N, R).a)) R++;
  // Who prices are set for: ρ_n = s·q^n·n·m₀ / (P₁·r^n) is 1 at n = R and n = N − 1 and at least 1 between.
  const r = q * Math.exp(pricesFrom(N, R).a);
  const P1 = (s * m0 * R * Math.pow(q, R)) / Math.pow(r, R);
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
export const buildingRate = (b: number, stab: number) => economy().s * Math.pow(economy().q, b) * Math.log1p(nextInterval(stab));

/** Each built building's rate per day, by node id. */
export function rates(nodes: { id: string; unit: string }[], sites: Record<string, unknown>, mem: Memory): Record<string, number> {
  const b = builtCount(sites), out: Record<string, number> = {};
  for (const n of nodes) if (sites[n.id] === "built" && mem[n.unit]) out[n.id] = buildingRate(b, mem[n.unit].s);
  return out;
}

/** The town's inspiration per day: every building's rate. */
export const dailyRate = (r: Record<string, number>) => Object.values(r).reduce((a, x) => a + x, 0);

/** store: inspiration to spend. center: what has gathered at the town center, waiting to be collected. */
export type Purse = { store: number; center: number };

/** The most the town center holds: one day's income at today's rate (design.md A3). */
export const capOf = (perDay: number) => perDay * TUNING.centerDays;

/** Gather `dt` days of income at `perDay` into the town center, which stops when it holds a day's income. A center
 *  over the cap (the rate fell) keeps what it holds. Exact while the rate holds. */
export function gather(p: Purse, perDay: number, dt: number): Purse {
  const cap = capOf(perDay);
  return p.center >= cap ? p : { ...p, center: Math.min(cap, p.center + perDay * Math.max(0, dt)) };
}

/** Collect the town center into the store. */
export const collect = (p: Purse): Purse => ({ store: p.store + p.center, center: 0 });

/** Days until the town center holds `need`, at `perDay`: 0 when it does, Infinity when it can't before it is full. */
export function daysUntil(p: Purse, perDay: number, need: number): number {
  if (p.center >= need) return 0;
  return need <= capOf(perDay) && perDay > 0 ? (need - p.center) / perDay : Infinity;
}

/** Days until the town center is full and stops (0 when it is). */
export const daysUntilFull = (p: Purse, perDay: number) => (perDay > 0 ? Math.max(0, (capOf(perDay) - p.center) / perDay) : Infinity);
