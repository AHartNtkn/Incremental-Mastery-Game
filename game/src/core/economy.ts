// The inspiration economy (design.md A3, A4 and the economy philosophy; derived in docs/theory/160 and 166):
// - Every built building adds s·q^b·ln(1 + I) a day to the town's income, b the buildings built and I its skill's
//   review interval in days (FSRS-6's scheduled interval). The income gathers at the town center, which holds up
//   to one day's income and stops filling when full until it is collected.
// - The skill bought after n purchases costs P₁·r^n; the first is free.
// - s and q come from "The scale". r and P₁ from A4 "Who prices are set for": the price line that keeps a typical
//   player who keeps up with reviews, at every pace from PACE_LEAST_MINUTES to PACE_MOST_MINUTES a day, as close
//   as possible to one next price per day's income (theory/166 §4). The start's size R from "The start": the
//   smallest for which, from then on, the typical (middle) pace's day of income stays below two next prices.
//   Nothing here is typed: skillEconomy computes it from the course when it loads.
// - A flash card counts as a fraction of a skill everywhere (design.md "What a card is worth"): with c cards at
//   fraction w, "n purchases" and "b buildings" above include c·w, so a card's price is its share of the price line
//   and its income is w of a building's.

import type { Memory, SkillMem } from "./memory";
import { nextInterval, recall, sLapse, sSuccess, nextD } from "./memory";
import { D_LESSON, END_HARVEST, FIRST_LESSON_EARNS, PACE_LEAST_MINUTES, PACE_MOST_MINUTES, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The skill economy of one course: the rate scale s and income factor q, the price factor r and first price P₁,
 *  the starting fund, R, the skills the start buys (the free first among them), and what the prices were set
 *  for: "steady" (theory/166 §4) or "floor" (theory/160 §4, only when the course gives no lesson minutes). */
export type SkillEconomy = { s: number; q: number; r: number; P1: number; fund: number; R: number; basis: "steady" | "floor";
  /** What one flash card counts for, as a fraction of a skill; 0 without cards. */
  card: number };

type CourseNode = { id: string; prereqs: string[]; after: string[]; minutes?: { lesson: number; review: number } };

/** Paces the price line is fitted across: geometric steps from the least to the most daily minutes; the middle one
 *  is the typical pace. PACES and RUNS set only the calculation's resolution. */
const PACES = 7, RUNS = 20;
export const paces = () => Array.from({ length: PACES }, (_, i) => PACE_LEAST_MINUTES * Math.pow(PACE_MOST_MINUTES / PACE_LEAST_MINUTES, i / (PACES - 1)));

/** A steady player at `minutesPerDay` (theory/166 §3): each day it does every review due, then takes frontier
 *  lessons while its minutes last (unused minutes carry over); a review succeeds with FSRS-6's own recall at
 *  that age, rated Good, and lapses otherwise. Returns, for n = 1 … N − 1, Σ ln(1 + I) over its buildings when it
 *  buys skill n + 1. Seeded, so the economy is the same every load. */
function steadyTown(nodes: CourseNode[], minutesPerDay: number, seed: number): number[] {
  let x = seed;
  const rand = () => ((x = (x * 1103515245 + 12345) % 2147483648) / 2147483648);
  const learned = new Set<string>(), units: { s: number; d: number; last: number; due: number; review: number }[] = [];
  const out: number[] = [];
  let bank = 0;
  for (let day = 0; learned.size < nodes.length; day++) {
    if (day > 1e5) throw new Error("a steady player never finishes this course: its reviews outgrow its minutes");
    bank += minutesPerDay;
    for (const u of units) if (u.due <= day) {
      const r = recall(u.s, day - u.last);
      if (rand() < r) { u.s = sSuccess(u.s, u.d, r); u.d = nextD(u.d, 3); } else { u.s = sLapse(u.s, u.d, r); u.d = nextD(u.d, 1); }
      u.last = day; u.due = day + nextInterval(u.s); bank -= u.review;
    }
    for (;;) {
      const next = nodes.find((n) => !learned.has(n.id) && [...n.prereqs, ...n.after].every((p) => learned.has(p)));
      if (!next || bank < next.minutes!.lesson) break;
      const n = learned.size;
      if (n > 0) out[n] = units.reduce((a, u) => a + Math.log1p(nextInterval(u.s)), 0);
      bank -= next.minutes!.lesson; learned.add(next.id);
      units.push({ s: S0, d: D_LESSON, last: day, due: day + nextInterval(S0), review: next.minutes!.review });
    }
  }
  return out;
}

/** The price line ln π_n = ln P₁ + n·ln r closest, in the largest log-deviation, to ln Y over the points given
 *  (Chebyshev fit; its deviation is convex in ln r, so a ternary search finds it). */
function fitLine(pts: { n: number; lnY: number }[]): { lnP1: number; lnr: number } {
  const spread = (b: number) => { let lo = Infinity, hi = -Infinity; for (const p of pts) { const v = p.lnY - b * p.n; lo = Math.min(lo, v); hi = Math.max(hi, v); } return { lo, hi }; };
  let a = -1, c = 1;
  for (let i = 0; i < 200; i++) { const m1 = a + (c - a) / 3, m2 = c - (c - a) / 3, s1 = spread(m1), s2 = spread(m2); if (s1.hi - s1.lo < s2.hi - s2.lo) c = m2; else a = m1; }
  const b = (a + c) / 2, { lo, hi } = spread(b);
  return { lnP1: (lo + hi) / 2, lnr: b };
}

/** theory/166 §4 on a course whose every skill has lesson and review minutes. */
/** E ln Y_M(n) for each pace M of `paces()`: a steady player's day of income when it buys skill n + 1, the mean of
 *  logs over the runs. The middle pace is index MID_PACE. */
export const MID_PACE = Math.floor(PACES / 2);
export function steadyLnIncome(nodes: CourseNode[], s: number, q: number): number[][] {
  return paces().map((M) => {
    const acc: number[] = [];
    for (let k = 1; k <= RUNS; k++) steadyTown(nodes, M, 97 * k).forEach((v, n) => (acc[n] = (acc[n] ?? 0) + Math.log(s * Math.pow(q, n) * v) / RUNS));
    return acc;
  });
}

function steadyPrices(nodes: CourseNode[], s: number, q: number): { r: number; P1: number; R: number } {
  const N = nodes.length, mid = MID_PACE, lnY = steadyLnIncome(nodes, s, q);
  for (let R = 1; R < N - 1; R++) {
    const pts = lnY.flatMap((ys) => ys.flatMap((y, n) => (n >= R ? [{ n, lnY: y }] : [])));
    const { lnP1, lnr } = fitLine(pts), r = Math.exp(lnr);
    const worst = Math.max(...lnY[mid].flatMap((y, n) => (n >= R ? [y - lnP1 - lnr * n] : [])));
    if (worst < Math.log(1 + r)) return { r, P1: Math.exp(lnP1), R };
  }
  const n = N - 1;
  return { r: q, P1: Math.exp(lnY[mid][n]) / Math.pow(q, n), R: N - 1 };
}

/** theory/160 §4 for a start of R skills on N, when the course gives no lesson minutes: the price factor over the
 *  income factor, e^a, and the most a day's income buys in next prices at the worst stage after the start. */
function floorPricesFrom(N: number, R: number): { a: number; rhoMax: number } {
  if (R >= N - 1) return { a: 0, rhoMax: 1 };
  const a = Math.log((N - 1) / R) / (N - 1 - R), nStar = 1 / a;
  return { a, rhoMax: R < nStar && nStar < N - 1 ? (nStar / R) * Math.exp(a * R - 1) : 1 };
}

function floorPrices(N: number, s: number, q: number, m0: number): { r: number; P1: number; R: number } {
  let R = 1;
  while (R < N - 1 && floorPricesFrom(N, R).rhoMax >= 1 + q * Math.exp(floorPricesFrom(N, R).a)) R++;
  const r = q * Math.exp(floorPricesFrom(N, R).a);
  return { r, P1: (s * m0 * R * Math.pow(q, R)) / Math.pow(r, R), R };
}

/** The course's skill economy (theory/160 §3 for s and q; theory/166 §4 for prices and the start), with its flash cards:
 *  how many, and what each counts for. The steady player the prices are fitted to takes no cards. */
export function skillEconomy(nodes: CourseNode[], cards: { count: number; worth: number } = { count: 0, worth: 0 }): SkillEconomy {
  const N = nodes.length + cards.count * cards.worth;
  if (nodes.length < 1 + 1) throw new Error("a skill economy needs at least two skills");
  const m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
  // The scale: s·q·m₀ = FIRST_LESSON_EARNS and s·q^N·N·m_M = END_HARVEST.
  const q = Math.pow((END_HARVEST * m0) / (FIRST_LESSON_EARNS * N * mM), 1 / (N - 1));
  const s = FIRST_LESSON_EARNS / (q * m0);
  const steady = nodes.every((n) => n.minutes);
  const { r, P1, R } = steady ? steadyPrices(nodes, s, q) : floorPrices(N, s, q, m0);
  let fund = 0;
  for (let n = 1; n < R; n++) fund += P1 * Math.pow(r, n);
  return { s, q, r, P1, fund, R, basis: steady ? "steady" : "floor", card: cards.worth };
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

/** The flash cards bought, by card id: each one's memory, or null until it is first recalled. */
export type Cards = Record<string, SkillMem | null>;
export const cardsLearned = (cards: Cards) => Object.values(cards).filter(Boolean).length;
/** How far along the price line the town is: the skills bought, and the cards at their fraction. */
export const position = (sites: Record<string, unknown>, cards: Cards) => bought(sites) + Object.keys(cards).length * economy().card;
/** The price of `k` cards from position x: their share of the price line. A whole skill's worth costs what a skill does. */
export const cardPrice = (x: number, k: number) => (economy().P1 * (Math.pow(economy().r, x + k * economy().card) - Math.pow(economy().r, x))) / (economy().r - 1);

/** The next skill's price after n bought; the first is free ("The start"). */
export const skillPrice = (n: number) => (n === 0 ? 0 : economy().P1 * Math.pow(economy().r, n));

/** A building's inspiration per day with `b` buildings built, its skill's unit at stability `stab`. */
export const buildingRate = (b: number, stab: number) => economy().s * Math.pow(economy().q, b) * Math.log1p(nextInterval(stab));

/** Each built building's rate per day, by node id, and each learned card's, by card id. */
export function rates(nodes: { id: string; unit: string }[], sites: Record<string, unknown>, mem: Memory, cards: Cards = {}): Record<string, number> {
  const b = builtCount(sites) + cardsLearned(cards) * economy().card, out: Record<string, number> = {};
  for (const n of nodes) if (sites[n.id] === "built" && mem[n.unit]) out[n.id] = buildingRate(b, mem[n.unit].s);
  for (const [id, m] of Object.entries(cards)) if (m) out[id] = economy().card * buildingRate(b, m.s);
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
