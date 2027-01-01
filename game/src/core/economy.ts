// The inspiration economy (design.md A3, A4 and the economy philosophy; derived in docs/theory/160 §§1–3 and 167):
// - Every built building adds s·q^b·ln(1 + I) a minute to the town's income while the game is being played, b the
//   buildings built and I its skill's review interval in days (FSRS-6's scheduled interval). Nothing comes in while
//   the game is closed. The income gathers at the town center, which is full after fillMinutes of play and stops
//   filling until it is collected.
// - The skill bought after n purchases costs P₁·r^n; the first is free.
// - s and q come from "The scale". r, P₁ and the start from a typical player who does every lesson and review open to
//   it: prices grow as its income does, and are the highest that never leave it short of the next skill; the start
//   is the skills it takes while the first harvest fills (theory/173). Nothing here is typed: skillEconomy computes
//   it from the course when it loads.
// - A flash card counts as a fraction of a skill everywhere (design.md "What a card is worth"): with c cards at
//   fraction w, "n purchases" and "b buildings" above include c·w, so a card's price is its share of the price line
//   and its income is w of a building's.

import type { Memory, SkillMem } from "./memory";
import { nextInterval, recall, sLapse, sSuccess, nextD } from "./memory";
import { D_LESSON, END_HARVEST, FIRST_LESSON_EARNS, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The skill economy of one course: the rate scale s and income factor q, the price factor r and first price P₁,
 *  the starting fund, and R, the skills the start buys (the free first among them). */
export type SkillEconomy = { s: number; q: number; r: number; P1: number; fund: number; R: number;
  /** What one flash card counts for, as a fraction of a skill; 0 without cards. */
  card: number };

type CourseNode = { id: string; prereqs: string[]; after: string[]; minutes?: { lesson: number; review: number } };

/** RUNS sets only the calculation's resolution: how many seeded players the typical one is the mean of. */
const RUNS = 20;

/** Lessons and reviews in standard minutes, for a skill with no problems to time: the mean of those that have them
 *  (nobody can take it, so it sets no price), or one minute each in a course with none. */
function timed(nodes: CourseNode[]): (CourseNode & { minutes: { lesson: number; review: number } })[] {
  const known = nodes.flatMap((n) => (n.minutes ? [n.minutes] : []));
  const mean = (f: (m: { lesson: number; review: number }) => number) => (known.length ? known.reduce((a, m) => a + f(m), 0) / known.length : 1);
  const rest = { lesson: mean((m) => m.lesson), review: mean((m) => m.review) };
  return nodes.map((n) => ({ ...n, minutes: n.minutes ?? rest }));
}

/** When a player who keeps up buys each skill: each day it does every review due, then every lesson open to it. A
 *  skill opens once every skill it builds on is mastered. A review succeeds with FSRS-6's own recall at that age,
 *  rated Good, and lapses otherwise. For purchase n (n skills bought before it): `minutes`, its play so far,
 *  `earned`, what the town made in them, and `perMinute`, what it makes then. Seeded, so the economy is the same
 *  every load. Skills that can never open are left out. */
export function typicalPlayer(course: CourseNode[], s: number, q: number, seed: number): { minutes: number; earned: number; perMinute: number }[] {
  let x = seed;
  const rand = () => ((x = (x * 1103515245 + 12345) % 2147483648) / 2147483648);
  const nodes = timed(course), out: { minutes: number; earned: number; perMinute: number }[] = [];
  const town = new Map<string, { s: number; d: number; last: number; due: number; review: number; mastered: boolean }>();
  let minutes = 0, earned = 0;
  const perMinute = () => s * Math.pow(q, town.size) * [...town.values()].reduce((a, u) => a + Math.log1p(nextInterval(u.s)), 0);
  const play = (m: number) => { earned += m * perMinute(); minutes += m; };
  for (let day = 0; town.size < nodes.length; day++) {
    for (const u of town.values()) if (u.due <= day) {
      play(u.review);
      const r = recall(u.s, day - u.last), ok = rand() < r;
      u.s = ok ? sSuccess(u.s, u.d, r) : sLapse(u.s, u.d, r); u.d = nextD(u.d, ok ? 3 : 1);
      u.mastered = ok; u.last = day; u.due = day + nextInterval(u.s);
    }
    const open = nodes.filter((n) => !town.has(n.id) && n.prereqs.every((p) => town.get(p)?.mastered) && n.after.every((p) => town.has(p)));
    if (!open.length && [...town.values()].every((u) => u.mastered)) break;
    for (const n of open) {
      out.push({ minutes, earned, perMinute: perMinute() });
      play(n.minutes.lesson);
      town.set(n.id, { s: S0, d: D_LESSON, last: day, due: day + nextInterval(S0), review: n.minutes.review, mastered: false });
    }
  }
  return out;
}

/** The price line ln π_n = ln P₁ + n·ln r closest, in the largest log-deviation, to ln Y over the points given
 *  (Chebyshev fit; its deviation is convex in ln r, so a ternary search finds it). Returns ln r. */
function fitSlope(pts: { n: number; lnY: number }[]): number {
  const spread = (b: number) => { const v = pts.map((p) => p.lnY - b * p.n); return Math.max(...v) - Math.min(...v); };
  let a = -1, c = 1;
  for (let i = 0; i < 200; i++) { const m1 = a + (c - a) / 3, m2 = c - (c - a) / 3; if (spread(m1) < spread(m2)) c = m2; else a = m1; }
  return (a + c) / 2;
}

/** The course's skill economy (theory/173), with its flash cards: how many, and what each counts for. The player the
 *  prices are fitted to takes no cards. */
export function skillEconomy(nodes: CourseNode[], cards: { count: number; worth: number } = { count: 0, worth: 0 }): SkillEconomy {
  const N = nodes.length + cards.count * cards.worth;
  if (nodes.length < 1 + 1) throw new Error("a skill economy needs at least two skills");
  const m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
  // The scale: a minute of one building, s·q·m₀ = FIRST_LESSON_EARNS; a harvest of all, s·q^N·N·m_M·fillMinutes = END_HARVEST.
  const q = Math.pow((END_HARVEST * m0) / (FIRST_LESSON_EARNS * TUNING.fillMinutes * N * mM), 1 / (N - 1));
  const s = FIRST_LESSON_EARNS / (q * m0);
  const runs = Array.from({ length: RUNS }, (_, k) => typicalPlayer(nodes, s, q, 97 * (k + 1)));
  const count = Math.min(...runs.map((h) => h.length)), mean = (f: (p: { minutes: number; earned: number; perMinute: number }) => number, n: number) => runs.reduce((a, h) => a + f(h[n]), 0) / RUNS;
  // The start: the skills taken by the time the first harvest is full.
  let R = 1;
  while (R < count && mean((p) => p.minutes, R) < TUNING.fillMinutes) R++;
  // Prices grow as the town's income does, and are the highest that never leave the typical player short: what it has
  // paid since the start, P₁·(r^R + … + r^n), is at most what it has earned.
  const pts = Array.from({ length: count }, (_, n) => n).filter((n) => n >= Math.min(R, count - 2) && n > 0).map((n) => ({ n, lnY: mean((p) => Math.log(p.perMinute), n) }));
  const r = pts.length > 1 ? Math.exp(fitSlope(pts)) : q;
  let P1 = Infinity, paid = 0;
  for (let n = R; n < count; n++) { paid += Math.pow(r, n); P1 = Math.min(P1, mean((p) => p.earned, n) / paid); }
  if (!Number.isFinite(P1)) P1 = FIRST_LESSON_EARNS * TUNING.fillMinutes;
  let fund = 0;
  for (let n = 1; n < R; n++) fund += P1 * Math.pow(r, n);
  return { s, q, r, P1, fund, R, card: cards.worth };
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

/** A building's inspiration a minute of play with `b` buildings built, its skill's unit at stability `stab`. */
export const buildingRate = (b: number, stab: number) => economy().s * Math.pow(economy().q, b) * Math.log1p(nextInterval(stab));

/** Each built building's rate a minute, by node id, and each learned card's, by card id. */
export function rates(nodes: { id: string; unit: string }[], sites: Record<string, unknown>, mem: Memory, cards: Cards = {}): Record<string, number> {
  const b = builtCount(sites) + cardsLearned(cards) * economy().card, out: Record<string, number> = {};
  for (const n of nodes) if (sites[n.id] === "built" && mem[n.unit]) out[n.id] = buildingRate(b, mem[n.unit].s);
  for (const [id, m] of Object.entries(cards)) if (m) out[id] = economy().card * buildingRate(b, m.s);
  return out;
}

/** The town's inspiration a minute of play: every building's rate. */
export const townRate = (r: Record<string, number>) => Object.values(r).reduce((a, x) => a + x, 0);

/** store: inspiration to spend. center: what has gathered at the town center, waiting to be collected. */
export type Purse = { store: number; center: number };

/** The most the town center holds: fillMinutes of income at today's rate. */
export const capOf = (perMinute: number) => perMinute * TUNING.fillMinutes;

/** Gather `minutes` of play at `perMinute` into the town center, which stops when it is full. A center over the cap
 *  (the rate fell) keeps what it holds. Exact while the rate holds. */
export function gather(p: Purse, perMinute: number, minutes: number): Purse {
  const cap = capOf(perMinute);
  return p.center >= cap ? p : { ...p, center: Math.min(cap, p.center + perMinute * Math.max(0, minutes)) };
}

/** Collect the town center into the store. */
export const collect = (p: Purse): Purse => ({ store: p.store + p.center, center: 0 });

/** Minutes of play until the town center holds `need`, at `perMinute`: 0 when it does, Infinity when it can't before it
 *  is full. */
export function minutesUntil(p: Purse, perMinute: number, need: number): number {
  if (p.center >= need) return 0;
  return need <= capOf(perMinute) && perMinute > 0 ? (need - p.center) / perMinute : Infinity;
}

/** Minutes of play until the town center is full and stops (0 when it is). */
export const minutesUntilFull = (p: Purse, perMinute: number) => (perMinute > 0 ? Math.max(0, (capOf(perMinute) - p.center) / perMinute) : Infinity);
