// The economy: one currency, coins (docs/design.md, economy philosophy, A3, A4 and A8; derived in docs/theory/174).
// - Every built building makes A·s·q^b·ln(1 + I) coins a minute while the game is being played: b the buildings built, I
//   its skill's review interval in days (FSRS-6's scheduled interval), A = 1 + the upgrades it has, each adding as much
//   as the building makes by itself. A building whose review is due makes nothing until the review is done.
// - The skill bought after n purchases costs P₁·r^n; the first is free. An upgrade costs U·g^J·h^ℓ, J the purchases so
//   far of upgrades and monuments, ℓ the upgrades its building has.
// - s and q come from "The scale", and U, g and h from how soon an upgrade pays for itself. r, P₁ and the start come from
//   a typical player who does every lesson and review open to it and buys upgrades with the coins it has to spare:
//   skill prices grow as its income does, and are the highest that never leave it short of the next skill. So a player
//   who leaves the reviews or the upgrades alone is held up. Nothing here is typed: skillEconomy computes it from the
//   course when it loads.
// - A flash card counts as a fraction of a skill everywhere (design.md "What a card is worth"): with c cards at
//   fraction w, "n purchases" and "b buildings" above include c·w, so a card's price is its share of the price line
//   and its income is w of a building's.

import type { SkillMem } from "./memory";
import { nextInterval, recall, sLapse, sSuccess, nextD } from "./memory";
import { D_LESSON, END_PLAY_EARNS, FIRST_LESSON_EARNS, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The upgrades a building has (design.md "Twelve upgrades per building"). */
export const UPGRADES = TUNING.upgrades;

/** The economy of one course: the rate scale s and income factor q; the skills' price factor r and first price P₁, the
 *  starting coins, and R, the skills the start buys (the free first among them); and the upgrades' first price U, its
 *  factor g for every purchase and h for every upgrade its building has. */
export type SkillEconomy = { s: number; q: number; r: number; P1: number; fund: number; R: number; U: number; g: number; h: number;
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
/** One skill bought: the play so far in minutes, what the town makes a minute then, the minutes waited for its price,
 *  and the skills open and how many of them the coins held would buy. */
export type Step = { day: number; minutes: number; perMinute: number; waited: number; open: number; affords: number };

/** A player who keeps up, day by day: every review due, then every lesson open to it, a skill opening once every skill
 *  it builds on is mastered. After each, it buys the upgrades that pay for themselves soonest, as long as it can still
 *  pay for the next skill, or the upgrade earns its price back within a lesson. A review succeeds with FSRS-6's own
 *  recall at that age, rated Good, and lapses otherwise. Seeded, so the economy is the same every load. Without
 *  `waits`, it stops at the first skill it can't pay for and returns undefined. Skills that can never open are left out. */
export function typicalPlayer(course: CourseNode[], e: Omit<SkillEconomy, "card" | "R">, seed: number, waits = true, habits: Habits = {}): { steps: Step[]; upgrades: number } | undefined {
  let x = seed;
  const rand = () => ((x = (x * 1103515245 + 12345) % 2147483648) / 2147483648);
  const { pace = 1, reviews = true, upgrades = UPGRADES } = habits;
  type Built = { s: number; d: number; last: number; due: number; makes: number; review: number; mastered: boolean; level: number };
  const nodes = timed(course), steps: Step[] = [], town = new Map<string, Built>();
  const ladder = Array.from({ length: UPGRADES }, (_, l) => Math.pow(e.h, l));
  const lesson = (pace * nodes.reduce((a, n) => a + n.minutes.lesson, 0)) / nodes.length;
  const priceOf = (n: number) => (n ? e.P1 * Math.pow(e.r, n) : 0);
  let coins = e.fund, minutes = 0, day = 0, bought = 0, perMinute = 0, factor = e.s;
  const count = () => { perMinute = 0; for (const u of town.values()) if (u.due > day) perMinute += factor * (1 + u.level) * u.makes; };
  const play = (m: number) => { coins += m * perMinute; minutes += m; };
  const upgrade = () => {
    for (;;) {
      let best: Built | undefined, soonest = Infinity;
      const at = e.U * Math.pow(e.g, bought);
      for (const u of town.values()) if (u.level < upgrades && u.due > day) {
        const t = (at * ladder[u.level]) / (factor * u.makes);
        if (t < soonest) { soonest = t; best = u; }
      }
      if (!best) return;
      const cost = at * ladder[best.level];
      if (cost > coins || (coins - cost < priceOf(town.size) && soonest > lesson)) return;
      coins -= cost; bought++; best.level++; perMinute += factor * best.makes;
    }
  };
  const makes = (stab: number) => Math.log1p(nextInterval(stab));
  for (; town.size < nodes.length; day++) {
    count();
    if (reviews) for (const u of town.values()) if (u.due <= day) {
      play(pace * u.review);
      const r = recall(u.s, day - u.last), ok = rand() < r;
      u.s = ok ? sSuccess(u.s, u.d, r) : sLapse(u.s, u.d, r); u.d = nextD(u.d, ok ? 3 : 1);
      u.mastered = ok; u.last = day; u.due = day + nextInterval(u.s); u.makes = makes(u.s);
      count(); upgrade();
    }
    const open = nodes.filter((n) => !town.has(n.id) && n.prereqs.every((p) => town.get(p)?.mastered) && n.after.every((p) => town.has(p)));
    if (!open.length && (!reviews || [...town.values()].every((u) => u.mastered))) break;
    for (const [i, n] of open.entries()) {
      const price = priceOf(town.size), before = minutes;
      if (coins < price - 1e-9 * price) {
        if (!waits) return undefined;
        if (perMinute <= 0) break;
        play((price - coins) / perMinute);
      }
      let affords = 0;
      for (let left = coins - price; left >= -1e-9 * price && affords < open.length - i; left -= priceOf(town.size + affords)) affords++;
      steps.push({ day, minutes, perMinute, waited: minutes - before, open: open.length - i, affords });
      coins -= price;
      upgrade();
      play(pace * n.minutes.lesson);
      town.set(n.id, { s: S0, d: D_LESSON, last: day, due: day + nextInterval(S0), makes: makes(S0), review: n.minutes.review, mastered: false, level: 0 });
      factor = e.s * Math.pow(e.q, town.size);
      count(); upgrade();
    }
  }
  return { steps, upgrades: bought };
}

/** The course's economy (theory/174), with its flash cards: how many, and what each counts for. The player the prices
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
  // Upgrades: the first pays for itself in TUNING.paysBack[0] minutes and a building's last in [1]. Twelve purchases raise
  // prices by as much as one more building raises what an upgrade adds, so that holds from the first building to the last.
  const [soon, late] = TUNING.paysBack;
  const U = soon * FIRST_LESSON_EARNS, g = Math.pow(q, 1 / UPGRADES), h = Math.pow(late / soon, 1 / (UPGRADES - 1));
  const seeds = Array.from({ length: RUNS }, (_, k) => 97 * (k + 1));
  const first = typicalPlayer(nodes, { s, q, U, g, h, r: 1, P1: 0, fund: 0 }, seeds[0])!.steps;
  // The start: the skills taken in the first TUNING.startMinutes of play.
  let R = 1;
  while (R < first.length && first[R].minutes < TUNING.startMinutes) R++;
  // Skill prices: the highest line P₁·r^n, in the mean of its logarithm, that never leaves the typical player short. For a
  // given r that is the highest P₁; a small r is held down by the first day and a large one by the last skills.
  const at = (P1: number, r: number) => { let fund = 0; for (let n = 1; n < R; n++) fund += P1 * Math.pow(r, n); return { s, q, r, P1, fund, U, g, h }; };
  const kept = (P1: number, r: number) => seeds.every((x) => typicalPlayer(nodes, at(P1, r), x, false));
  const highest = (r: number) => {
    let low = -20, high = Math.log(FIRST_LESSON_EARNS * TUNING.startMinutes * 10);
    for (let i = 0; i < 11; i++) { const mid = (low + high) / 2; if (kept(Math.exp(mid), r)) low = mid; else high = mid; }
    return low;
  };
  const height = (lnr: number) => highest(Math.exp(lnr)) + (lnr * (nodes.length - 1)) / 2;
  let a = Math.log(q), c = 3 * a;
  while (c - a > 0.004) { const m1 = a + (c - a) / 3, m2 = c - (c - a) / 3; if (height(m1) < height(m2)) a = m1; else c = m2; }
  const r = Math.exp((a + c) / 2), P1 = Math.exp(highest(r));
  return { ...at(P1, r), R, card: cards.worth };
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

/** An upgrade's price after `bought` upgrades and monuments, for a building that has `level` upgrades. */
export const upgradePrice = (bought: number, level: number) => economy().U * Math.pow(economy().g, bought) * Math.pow(economy().h, level);

/** What finding something hidden in town pays, the first time: a share of the next skill's price. */
export const findBonus = (x: number) => TUNING.findShare * skillPrice(Math.max(1, x));

/** A building's coins a minute of play with `b` buildings built, its skill's unit at stability `stab`, before its
 *  upgrades. */
export const buildingRate = (b: number, stab: number) => economy().s * Math.pow(economy().q, b) * Math.log1p(nextInterval(stab));

/** Whether a unit's or card's review is due on day `today` (planner.ts dueUnits). */
export const isDue = (m: { s: number; last: number }, today: number) => today >= m.last + nextInterval(m.s);
