// The economy: one currency, coins (docs/design.md, economy philosophy, A3, A4 and A8; derived in docs/theory/175).
// - Every built building makes A·s·q^b·ln(1 + I) coins a minute while the game is being played: b the buildings built, I
//   its skill's review interval in days (FSRS-6's scheduled interval), A = 1 + the upgrades it has, each adding as much
//   as the building makes by itself. A building whose review is due makes nothing until the review is done.
// - Prices are set for a player who buys everything as soon as it can, the cheapest first, so that its share of the
//   skills and its share of the upgrades stay the same all through the course. How long learning takes sets the pace:
//   what the town earns in the play between one skill and the next pays for the next skill, half of it, and for twelve
//   more upgrades, the other half. Nothing here is typed: skillEconomy computes it from the course when it loads.
// - A flash card counts as a fraction of a skill everywhere (design.md "What a card is worth"): with c cards at
//   fraction w, "n purchases" and "b buildings" above include c·w, so a card's price is its share of the price line
//   and its income is w of a building's.

import type { SkillMem } from "./memory";
import { nextInterval, recall, sLapse, sSuccess, nextD } from "./memory";
import { D_LESSON, END_PLAY_EARNS, FIRST_LESSON_EARNS, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The upgrades a building has (design.md "Twelve upgrades per building"). */
export const UPGRADES = TUNING.upgrades;

/** The economy of one course: the rate scale s and income factor q; `skills`, the price of the skill bought after n; the
 *  starting coins and R, the skills they buy (the free first among them); `upgrades`, the price of a building's first
 *  upgrade after J purchases, and h, its factor for every upgrade the building has. */
export type SkillEconomy = { s: number; q: number; skills: number[]; fund: number; R: number; upgrades: number[]; h: number;
  /** What one flash card counts for, as a fraction of a skill; 0 without cards. */
  card: number };

type CourseNode = { id: string; prereqs: string[]; after: string[]; minutes?: { lesson: number; review: number } };

/** RUNS sets only the calculation's resolution: how many seeded players prices are held to. */
const RUNS = 3;

/** Lessons and reviews in standard minutes, for a skill with no problems to time: the mean of those that have them
 *  (nobody can take it, so it sets no price), or one minute each in a course with none. */
function timed(nodes: CourseNode[]): (CourseNode & { minutes: { lesson: number; review: number } })[] {
  const known = nodes.flatMap((n) => (n.minutes ? [n.minutes] : []));
  const mean = (f: (m: { lesson: number; review: number }) => number) => (known.length ? known.reduce((a, m) => a + f(m), 0) / known.length : 1);
  const rest = { lesson: mean((m) => m.lesson), review: mean((m) => m.review) };
  return nodes.map((n) => ({ ...n, minutes: n.minutes ?? rest }));
}

/** How a simulated player differs from the typical one. */
export type Habits = { /** times the standard minutes */ pace?: number; reviews?: boolean; /** the most it buys for a building */ upgrades?: number };
/** One skill bought: what the town earned before it, waits left out; the minutes waited since the last one; the play so
 *  far; the upgrades bought; and the skills open, with how many of them the coins held would buy. */
export type Step = { day: number; earned: number; waited: number; minutes: number; upgrades: number; open: number; affords: number };

/** A player who buys everything as soon as it can, the cheapest first. Each day it does every review due, then every
 *  lesson open to it, a skill opening once every skill it builds on is mastered. When it can't pay for a skill it waits
 *  until it can. A review succeeds with FSRS-6's own recall at that age, rated Good, and lapses otherwise. Seeded, so the
 *  economy is the same every load. Skills that can never open are left out. */
export function simulate(course: CourseNode[], e: Omit<SkillEconomy, "card">, seed: number, habits: Habits = {}): Step[] & { earned: number } {
  let x = seed;
  const rand = () => ((x = (x * 1103515245 + 12345) % 2147483648) / 2147483648);
  const { pace = 1, reviews = true, upgrades = UPGRADES } = habits;
  type Built = { s: number; d: number; last: number; due: number; makes: number; review: number; mastered: boolean; level: number };
  const nodes = timed(course), steps: Step[] = [], town = new Map<string, Built>();
  const ladder = Array.from({ length: UPGRADES }, (_, l) => Math.pow(e.h, l)), makes = (stab: number) => Math.log1p(nextInterval(stab));
  let coins = e.fund, earned = 0, minutes = 0, waited = 0, day = 0, bought = 0, perMinute = 0, factor = e.s;
  const count = () => { perMinute = 0; for (const u of town.values()) if (u.due > day) perMinute += factor * (1 + u.level) * u.makes; };
  const play = (m: number) => { coins += m * perMinute; earned += m * perMinute; minutes += m; };
  const upgrade = (): { of: Built; price: number } | undefined => {
    let of: Built | undefined;
    for (const u of town.values()) if (u.level < upgrades && u.due > day && (!of || u.level < of.level || (u.level === of.level && u.makes > of.makes))) of = u;
    return of && { of, price: Math.max(1, (e.upgrades[bought] ?? e.upgrades.at(-1)!) * ladder[of.level]) };
  };
  const take = (u: { of: Built; price: number }) => { coins -= u.price; u.of.level++; bought++; perMinute += factor * u.of.makes; };
  /** Buy every upgrade that is affordable and no dearer than the next skill. */
  const spend = (skill: number) => { for (let u = upgrade(); u && u.price <= coins && u.price <= skill; u = upgrade()) take(u); };
  for (; town.size < nodes.length; day++) {
    count();
    if (reviews) for (const u of town.values()) if (u.due <= day) {
      play(pace * u.review);
      const r = recall(u.s, day - u.last), ok = rand() < r;
      u.s = ok ? sSuccess(u.s, u.d, r) : sLapse(u.s, u.d, r); u.d = nextD(u.d, ok ? 3 : 1);
      u.mastered = ok; u.last = day; u.due = day + nextInterval(u.s); u.makes = makes(u.s);
      count(); spend(e.skills[town.size]);
    }
    const open = nodes.filter((n) => !town.has(n.id) && n.prereqs.every((p) => town.get(p)?.mastered) && n.after.every((p) => town.has(p)));
    if (!open.length && (!reviews || [...town.values()].every((u) => u.mastered))) break;
    for (const [i, n] of open.entries()) {
      const price = e.skills[town.size];
      for (spend(price); coins < price; spend(price)) {
        if (perMinute <= 0) return Object.assign(steps, { earned });
        const u = upgrade(), next = u && u.price <= price ? u.price : price, t = (next - coins) / perMinute;
        coins = next; minutes += t; waited += t;
        if (next === price) break;
      }
      let affords = 0;
      for (let left = coins; affords < open.length - i && (left -= e.skills[town.size + affords]) >= 0;) affords++;
      steps.push({ day, earned, waited, minutes, upgrades: bought, open: open.length - i, affords });
      waited = 0; coins -= price;
      play(pace * n.minutes.lesson);
      town.set(n.id, { s: S0, d: D_LESSON, last: day, due: day + nextInterval(S0), makes: makes(S0), review: n.minutes.review, mastered: false, level: 0 });
      factor = e.s * Math.pow(e.q, town.size);
      count();
    }
    spend(Infinity);
  }
  return Object.assign(steps, { earned });
}

/** The slopes of the greatest convex curve under the points given: the highest prices that never fall and never come to
 *  more, added up to any point, than what was earned by then. */
function steadySlopes(y: number[]): number[] {
  const at = [0], slope = (a: number, b: number) => (y[b] - y[a]) / (b - a), out: number[] = [];
  for (let i = 1; i < y.length; i++) {
    while (at.length > 1 && slope(at.at(-2)!, at.at(-1)!) >= slope(at.at(-2)!, i)) at.pop();
    at.push(i);
  }
  for (let k = 1; k < at.length; k++) for (let i = at[k - 1]; i < at[k]; i++) out.push(slope(at[k - 1], at[k]));
  return out;
}

/** The course's economy (theory/175), with its flash cards: how many, and what each counts for. The player the prices
 *  are fitted to takes no cards. */
export function skillEconomy(nodes: CourseNode[], cards: { count: number; worth: number } = { count: 0, worth: 0 }): SkillEconomy {
  const key = JSON.stringify(cards), known = worked.get(nodes) ?? {};
  worked.set(nodes, known);
  return (known[key] ??= workOut(nodes, cards));
}
/** Worked out once for a course: it takes about half a second. */
const worked = new WeakMap<CourseNode[], Record<string, SkillEconomy>>();

function workOut(nodes: CourseNode[], cards: { count: number; worth: number }): SkillEconomy {
  const N = nodes.length + cards.count * cards.worth;
  if (nodes.length < 1 + 1) throw new Error("a skill economy needs at least two skills");
  const m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
  // The scale: a minute of one building, s·q·m₀ = FIRST_LESSON_EARNS; of all with every upgrade, s·q^N·N·m_M·(1 + UPGRADES) = END_PLAY_EARNS.
  const q = Math.pow((END_PLAY_EARNS * m0) / (FIRST_LESSON_EARNS * N * mM * (1 + UPGRADES)), 1 / (N - 1));
  const s = FIRST_LESSON_EARNS / (q * m0);
  const h = Math.pow(TUNING.lastUpgrade, 1 / (UPGRADES - 1)), ladder = Array.from({ length: UPGRADES }, (_, l) => Math.pow(h, l)).reduce((a, x) => a + x, 0);
  const seeds = Array.from({ length: RUNS }, (_, k) => 97 * (k + 1)), timedNodes = timed(nodes);
  // The start: the skills taken in the first TUNING.startMinutes of play.
  let R = 1, first = 0;
  for (const n of timedNodes.filter((n) => !n.prereqs.length && !n.after.length)) { first += n.minutes.lesson; if (first >= TUNING.startMinutes) break; R++; }
  /** Prices from a budget for each skill and the twelve upgrades that go with it, half for each. */
  const priced = (budget: number[]) => {
    const extra = Math.ceil(cards.count * cards.worth) + 1, last = budget.at(-1)!, rise = nodes.length > 1 ? Math.pow(last / budget[0], 1 / (nodes.length - 1)) : 1;
    const all = [...budget, ...Array.from({ length: extra }, (_, i) => last * Math.pow(rise, i + 1))];
    const skills = all.map((b, n) => (n ? b / 2 : 0));
    const upgrades = Array.from({ length: UPGRADES * nodes.length }, (_, J) => { const n = Math.floor(J / UPGRADES), t = J / UPGRADES - n; return (Math.pow(all[n], 1 - t) * Math.pow(all[n + 1], t)) / 2 / ladder; });
    return { s, q, h, R, skills, upgrades, fund: skills.slice(0, R).reduce((a, x) => a + x, 0) };
  };
  // What is earned depends on the prices, and the prices on what is earned: repeated until they agree.
  let budget = Array.from({ length: nodes.length }, (_, n) => TUNING.startMinutes * Math.pow(q, n));
  for (let round = 0; round < 12; round++) {
    const runs = seeds.map((x) => simulate(nodes, priced(budget), x, { pace: TUNING.fastPace })), count = Math.min(...runs.map((h) => h.length));
    const earned = Array.from({ length: count + 1 }, (_, n) => runs.reduce((a, h) => a + (h[n]?.earned ?? h.earned), 0) / RUNS);
    const worth = steadySlopes(earned.slice(1));
    if (!worth.length || worth.some((w) => !(w > 0))) break;
    budget = budget.map((b, n) => Math.sqrt(b * worth[Math.min(worth.length - 1, Math.max(0, n - 1))]));
  }
  // The highest such prices that never leave the typical player waiting, and a fast one only a few minutes.
  const fits = (k: number) => seeds.every((x) => [[1, 0], [TUNING.fastPace, TUNING.fastWait]].every(([pace, most]) => simulate(nodes, priced(budget.map((b) => b * k)), x, { pace }).every((p) => p.waited <= most)));
  let low = 0, high = 2;
  for (let i = 0; i < 9; i++) { const mid = (low + high) / 2; if (fits(mid)) low = mid; else high = mid; }
  return { ...priced(budget.map((b) => b * (low || high))), card: cards.worth };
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
/** The skill price after x skills' worth of purchases, between two skills too. The first is free ("The start"). */
export function skillPrice(x: number): number {
  const p = economy().skills, n = Math.min(Math.floor(x), p.length - 1), t = x - n;
  return n < 1 ? (t ? p[1] : 0) : p[n] * Math.pow((p[n + 1] ?? p[n]) / p[n], t);
}
/** The price of `k` cards from position x: each its share of a skill's. */
export const cardPrice = (x: number, k: number) => Array.from({ length: k }, (_, i) => economy().card * skillPrice(x + i * economy().card)).reduce((a, p) => a + p, 0);

/** An upgrade's price after `bought` upgrades and monuments, for a building that has `level` upgrades. */
export const upgradePrice = (bought: number, level: number) => Math.max(1, (economy().upgrades[bought] ?? economy().upgrades.at(-1)!) * Math.pow(economy().h, level));

/** What finding something hidden in town pays, the first time: a share of the next skill's price. */
export const findBonus = (x: number) => TUNING.findShare * skillPrice(Math.max(1, x));

/** A building's coins a minute of play with `b` buildings built, its skill's unit at stability `stab`, before its
 *  upgrades. */
export const buildingRate = (b: number, stab: number) => economy().s * Math.pow(economy().q, b) * Math.log1p(nextInterval(stab));

/** Whether a unit's or card's review is due on day `today` (planner.ts dueUnits). */
export const isDue = (m: { s: number; last: number }, today: number) => today >= m.last + nextInterval(m.s);
