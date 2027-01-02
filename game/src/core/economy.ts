// The economy: one currency, coins (docs/design.md, economy philosophy, A3, A4 and A8; derived in docs/theory/175).
// - Every built building makes A·s·q^b·ln(1 + I) coins a minute while the game is being played: b the buildings built, I
//   its skill's review interval in days (FSRS-6's scheduled interval), A = 1 + the upgrades it has, each adding as much
//   as the building makes by itself. A building whose review is due makes nothing until the review is done.
// - Prices are set for a player who buys everything as soon as it can, lessons before upgrades, so that its share of the
//   upgrades on offer is its share of the skills, all through the course (docs/theory/177). A skill costs half of
//   what the town makes in an average lesson (docs/theory/178), and what is left pays for the upgrades due by then.
//   Nothing here is typed: skillEconomy computes it from the course when it loads.
// - A flash card counts as a fraction of a skill everywhere (design.md "What a card is worth"): with c cards at
//   fraction w, "n purchases" and "b buildings" above include c·w, so a card's price is its share of the price line
//   and its income is w of a building's.

import type { SkillMem } from "./memory";
import { nextInterval, recall, sLapse, sSuccess, nextD } from "./memory";
import { D_LESSON, END_PLAY_EARNS, PACE_EASY, PACE_GOOD, S0, S_MASTERED, TUNING } from "./constants.generated";

export { TUNING };

/** The upgrades a building has (design.md "Twelve upgrades per building"). */
export const UPGRADES = TUNING.upgrades;

/** The economy of one course: the rate scale s and income factor q; `skills`, the price of the skill bought after n;
 *  `upgrades`, the price of a building's first upgrade after J purchases, and h, its factor for every upgrade the
 *  building has. */
export type SkillEconomy = { s: number; q: number; skills: number[]; upgrades: number[]; h: number;
  /** What one flash card counts for, as a fraction of a skill; 0 without cards. */
  card: number };

type Minutes = { lesson: number; review: number };
type CourseNode = { id: string; prereqs: string[]; after: string[]; facts?: string[]; minutes?: Minutes };
/** A course's flash cards: what each counts for, and each one's minutes and the skills that open it, any one list. None
 *  opens before the first building. */
export type CourseCards = { worth: number; list: { id: string; opens: string[][]; minutes: Minutes }[] };
const NO_CARDS: CourseCards = { worth: 0, list: [] };

/** The skills a new player is offered: of those that build on nothing, the ones that open flash cards by themselves, so
 *  that there is something cheap to buy at once. All of them in a course where none does. */
export function starters(nodes: Omit<CourseNode, "minutes">[], cards: { opens: string[][] }[]): string[] {
  const open = nodes.filter((n) => !n.prereqs.length && !n.after.length && !n.facts?.length).map((n) => n.id);
  const opening = open.filter((id) => cards.some((c) => c.opens.some((l) => l.length === 1 && l[0] === id)));
  return opening.length ? opening : open;
}

/** The coins a new player has once the tutorial is over: what the first skill costs. */
export const START_COINS = 1;

/** These set only the calculation's resolution: how many seeded players prices are held to, and how many times
 *  prices and earnings are worked out from each other. */
const RUNS = 3, ROUNDS = 12;

/** Lessons and reviews in standard minutes, for a skill with no problems to time: the mean of those that have them
 *  (nobody can take it, so it sets no price), or one minute each in a course with none. */
function timed(nodes: CourseNode[]): (CourseNode & { minutes: Minutes })[] {
  const known = nodes.flatMap((n) => (n.minutes ? [n.minutes] : []));
  const mean = (f: (m: { lesson: number; review: number }) => number) => (known.length ? known.reduce((a, m) => a + f(m), 0) / known.length : 1);
  const rest = { lesson: mean((m) => m.lesson), review: mean((m) => m.review) };
  return nodes.map((n) => ({ ...n, minutes: n.minutes ?? rest }));
}

/** How long the typical player takes, in standard minutes: a problem rated Good takes between PACE_EASY and PACE_GOOD of
 *  them, and this is the middle. One on the standard time is skilled and makes no mistakes, so its pace is 1 / TYPICAL. */
export const TYPICAL = Math.sqrt(PACE_EASY * PACE_GOOD);

/** How a simulated player differs from the typical one. */
export type Habits = { /** times the typical player's minutes */ pace?: number; reviews?: boolean; /** whether it learns cards before a skill looks their fact up */ cards?: boolean; /** the most it buys for a building */ upgrades?: number; /** whether it buys an upgrade even when that leaves too little for the next thing to learn */ greedy?: boolean };
/** One skill bought: what the town earned before it, waits left out; the minutes waited since the last one; the play so
 *  far; the upgrades bought; `spare`, the coins it had had for upgrades; `had` and `perMinute`, its coins and income when it got there; and the skills open, with how many of them the coins held would buy. */
export type Step = { day: number; earned: number; waited: number; minutes: number; upgrades: number; spare: number; had: number; perMinute: number; cards: number; open: number; affords: number };
/** `steps`: each skill bought. `waits`: every wait, for whatever was being saved up for, in minutes, and when it began. */
export type Run = { steps: Step[]; waits: { at: number; long: number }[]; earned: number; /** what it spent on skills and cards */ learned: number };

/** A player who buys everything as soon as it can: a flash card, then a skill, and with what is left, upgrades. Each day it
 *  does every review due, then learns everything open to it. A skill opens once every skill it builds on is mastered
 *  and every fact it looks up is bought. When it can't pay for the next thing it waits until it can. A review succeeds
 *  with FSRS-6's own recall at that age, rated Good, and lapses otherwise. Seeded, so the economy is the same every load.
 *  Skills that can never open are left out. */
export function simulate(course: CourseNode[], deck: CourseCards, e: SkillEconomy, seed: number, habits: Habits = {}): Run {
  let x = seed;
  const rand = () => ((x = (x * 1103515245 + 12345) % 2147483648) / 2147483648);
  const { pace: of = 1, reviews = true, cards: eager = true, upgrades = UPGRADES, greedy = false } = habits, pace = of * TYPICAL;
  type Known = { s: number; d: number; last: number; due: number; makes: number; review: number; mastered: boolean; level: number; most: number; worth: number };
  const begin = starters(course, deck.list);
  const nodes = timed(course), ids = new Set(nodes.map((n) => n.id)), town = new Map<string, Known>(), run: Run = { steps: [], waits: [], earned: 0, learned: 0 };
  const ladder = Array.from({ length: UPGRADES }, (_, l) => Math.pow(e.h, l)), makes = (stab: number) => Math.log1p(nextInterval(stab));
  let coins = START_COINS, minutes = 0, waited = 0, day = 0, bought = 0, built = 0, cards = 0, perMinute = 0, factor = e.s;
  const position = () => built + cards * deck.worth, skill = () => priceAt(e.skills, position()), cheap = [...deck.list], rest = [...nodes];
  const count = () => { factor = e.s * Math.pow(e.q, position()); perMinute = 0; for (const u of town.values()) if (u.due > day) perMinute += factor * u.worth * (1 + u.level) * u.makes; };
  const play = (m: number) => { coins += m * perMinute; run.earned += m * perMinute; minutes += m; };
  const upgrade = (): { of: Known; price: number } | undefined => {
    let of: Known | undefined;
    for (const u of town.values()) if (u.level < u.most && u.due > day && (!of || u.level < of.level || (u.level === of.level && u.makes > of.makes))) of = u;
    return of && { of, price: Math.max(1, (e.upgrades[bought] ?? e.upgrades.at(-1)!) * ladder[of.level]) };
  };
  /** Buy every upgrade that leaves at least `keep` coins. */
  const spend = (keep: number) => { for (let u = upgrade(); u && coins - u.price >= (greedy ? 0 : keep); u = upgrade()) { coins -= u.price; u.of.level++; bought++; perMinute += factor * u.of.makes; } };
  /** Pay `price` for something to learn, waiting until it is there, and spend what is left on upgrades. False when
   *  nothing comes in. */
  const save = (price: number): boolean => {
    while (coins < price) {
      if (perMinute <= 0) return false;
      const u = greedy ? upgrade() : undefined, next = u && u.price <= price ? u.price : price, t = (next - coins) / perMinute;
      coins = next; run.waits.push({ at: minutes, long: t }); minutes += t; waited += t;
      if (next !== price) spend(0);
    }
    coins -= price; run.learned += price;
    return true;
  };
  const drop = (of: { id: string }[], id: string) => { const i = of.findIndex((n) => n.id === id); if (i >= 0) of.splice(i, 1); };
  const learn = (id: string, of: Minutes, worth: number, most: number) => {
    play(pace * of.lesson);
    town.set(id, { s: S0, d: D_LESSON, last: day, due: day + nextInterval(S0), makes: makes(S0), review: of.review, mastered: false, level: 0, most, worth });
    if (ids.has(id)) { built++; drop(rest, id); } else { cards++; drop(cheap, id); }
    count();
  };
  for (; built < nodes.length; day++) {
    count();
    if (reviews) for (const u of town.values()) if (u.due <= day) {
      play(pace * u.review);
      const r = recall(u.s, day - u.last), ok = rand() < r;
      u.s = ok ? sSuccess(u.s, u.d, r) : sLapse(u.s, u.d, r); u.d = nextD(u.d, ok ? 3 : 1);
      u.mastered = ok; u.last = day; u.due = day + nextInterval(u.s); u.makes = makes(u.s);
      count(); spend(skill());
    }
    const before = town.size;
    for (;;) {
      const ready = (n: CourseNode) => n.prereqs.every((p) => town.get(p)?.mastered) && n.after.every((p) => town.has(p));
      const card = built ? cheap.find((c) => (eager || rest.some((n) => ready(n) && n.facts?.includes(c.id))) && c.opens.some((l) => l.every((k) => town.has(k)))) : undefined;
      if (card) {
        if (!save(deck.worth * skill())) return run;
        spend(0);
        learn(card.id, card.minutes, deck.worth, 0);
        continue;
      }
      const open = rest.filter((n) => ready(n) && (n.facts ?? []).every((f) => town.has(f)) && (built > 0 || begin.includes(n.id)));
      if (!open.length) break;
      const price = skill(), spare = run.earned + START_COINS - run.learned, had = coins, rate = perMinute;
      if (!save(price)) return run;
      let affords = 0;
      for (let c = coins + price; affords < open.length && (c -= priceAt(e.skills, position() + affords)) >= 0;) affords++;
      run.steps.push({ day, earned: run.earned, waited, minutes, upgrades: bought, spare, had, perMinute: rate, cards, open: open.length, affords });
      waited = 0; spend(0);
      learn(open[0].id, open[0].minutes, 1, upgrades);
    }
    spend(0);
    if (town.size === before && (!reviews || [...town].every(([id, u]) => u.mastered || !ids.has(id)))) break;
  }
  return run;
}

/** The price line `p`, one entry for each skill, read at position x, between two skills too. */
function priceAt(p: number[], x: number): number {
  const n = Math.min(Math.floor(x), p.length - 1);
  return p[n] * Math.pow((p[n + 1] ?? p[n]) / p[n], x - n);
}

/** The slopes of the greatest convex curve under the points given, `y` at each `x` (0, 1, 2… when left out): the highest
 *  prices that never fall and never come to more, added up to any point, than what was earned by then. */
function steadySlopes(y: number[], x = y.map((_, i) => i)): number[] {
  const at = [0], slope = (a: number, b: number) => (y[b] - y[a]) / (x[b] - x[a]), out: number[] = [];
  for (let i = 1; i < y.length; i++) {
    while (at.length > 1 && slope(at.at(-2)!, at.at(-1)!) >= slope(at.at(-2)!, i)) at.pop();
    at.push(i);
  }
  for (let k = 1; k < at.length; k++) for (let i = at[k - 1]; i < at[k]; i++) out.push(slope(at[k - 1], at[k]));
  return out;
}

/** The nearest values to `y` that never fall: each run that falls shares its mean. */
function rising(y: number[]): number[] {
  const runs: { sum: number; n: number }[] = [];
  for (const v of y) {
    runs.push({ sum: v, n: 1 });
    for (let b = runs.at(-1)!, a = runs.at(-2); a && a.sum / a.n > b.sum / b.n; b = a, a = runs.at(-2)) { a.sum += b.sum; a.n += b.n; runs.pop(); }
  }
  return runs.flatMap((r) => new Array<number>(r.n).fill(r.sum / r.n));
}

/** The course's economy (theory/175, 176), with its flash cards. */
export function skillEconomy(nodes: CourseNode[], cards: CourseCards = NO_CARDS): SkillEconomy {
  const known = worked.get(nodes);
  if (known?.list === cards.list.length) return known.e;
  const e = workOut(nodes, cards);
  worked.set(nodes, { list: cards.list.length, e });
  return e;
}
/** Worked out once for a course: it takes about half a second. */
const worked = new WeakMap<CourseNode[], { list: number; e: SkillEconomy }>();

function workOut(nodes: CourseNode[], cards: CourseCards): SkillEconomy {
  const N = nodes.length + cards.list.length * cards.worth;
  if (nodes.length < 1 + 1) throw new Error("an economy needs at least two skills");
  const m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
  // The scale: the first building makes s·q·m₀ = TUNING.firstEarns a minute; all of them with every upgrade,
  // s·q^N·N·m_M·(1 + UPGRADES) = END_PLAY_EARNS.
  const q = Math.pow((END_PLAY_EARNS * m0) / (TUNING.firstEarns * N * mM * (1 + UPGRADES)), 1 / (N - 1)), s = TUNING.firstEarns / (q * m0);
  const h = Math.pow(TUNING.lastUpgrade, 1 / (UPGRADES - 1)), S = nodes.length;
  const seeds = Array.from({ length: RUNS }, (_, k) => 97 * (k + 1)), least = START_COINS / (cards.worth || 1);
  /** The first skill costs START_COINS, and no flash card after it costs less than that. */
  const line = (skill: number[]): number[] => {
    const own = skill.map((b, n) => (n ? Math.max(least, b) : START_COINS)), last = own.at(-1)!, rise = Math.pow(last / own[1], 1 / (S - 1));
    return [...own, ...Array.from({ length: Math.ceil(N - S) + 1 }, (_, i) => last * Math.pow(rise, i + 1))];
  };
  const economyOf = (skill: number[], upgrades: number[]): SkillEconomy => ({ s, q, h, skills: line(skill), upgrades, card: cards.worth });
  // With n of the S skills, the player has n/S of the upgrades on offer, UPGRADES·n²/S in all: so it has J of them at
  // due[J] skills. The first comes half-way to the second skill. x[J]: what J of them cost together when the first
  // upgrade of a building costs 1, each bought for the building that has the fewest.
  const due = Array.from({ length: UPGRADES * S + 1 }, (_, J) => (J > 1 ? Math.sqrt((J * S) / UPGRADES) : J / 2)), x = [0], levels: number[] = [];
  for (let J = 1; J < due.length; J++) {
    while (levels.length < Math.max(1, Math.ceil(due[J] - 1e-9))) levels.push(0);
    const i = levels.indexOf(Math.min(...levels));
    x.push(x[J - 1] + Math.pow(h, levels[i]++));
  }
  const mean = (runs: Run[], f: (r: Run, n: number) => number) => Array.from({ length: Math.min(...runs.map((r) => r.steps.length)) + 1 }, (_, n) => runs.reduce((a, r) => a + f(r, n), 0) / RUNS);
  /** Upgrade prices that take all the typical player has to spare by the time each is due. */
  const fit = (skill: number[], upgrades: number[]): number[] => {
    const spare = mean(seeds.map((seed) => simulate(nodes, cards, economyOf(skill, upgrades), seed)), (r, n) => (n ? r.steps[n]?.spare ?? r.earned + START_COINS - r.learned : 0));
    const at = (n: number) => { const i = Math.min(Math.floor(n), spare.length - 2); return spare[i] + (spare[i + 1] - spare[i]) * Math.min(1, n - i); };
    const worth = steadySlopes(due.map(at), x);
    return worth.every((w) => w > 0) ? upgrades.map((u, J) => Math.sqrt(u * worth[J])) : upgrades;
  };
  /** A skill costs half of what the town makes in an average lesson at the standard times, at the income the typical player
   *  has when it gets to that skill: the other half, and what comes in beyond it, is for the rest. No price is higher than a later one: where the income falls, neighbors share their mean. */
  const lesson = timed(nodes).reduce((a, n) => a + n.minutes.lesson, 0) / S;
  const charge = (skill: number[], upgrades: number[]): number[] => {
    const income = mean(seeds.map((seed) => simulate(nodes, cards, economyOf(skill, upgrades), seed)), (r, n) => r.steps[n]?.perMinute ?? 0);
    const want = rising(income.slice(1, S).map((m) => Math.log((Math.max(m, 1) * lesson) / 2)));
    return skill.map((p, n) => (n && want[n - 1] !== undefined ? Math.sqrt(p * Math.exp(want[n - 1])) : p));
  };
  // What is earned depends on the prices, and the prices on what is earned: repeated until they agree.
  let skill = Array.from({ length: S }, (_, n) => least * Math.pow(q, n)), upgrades = Array.from({ length: UPGRADES * S }, (_, J) => least * Math.pow(q, due[J + 1]));
  for (let round = 0; round < ROUNDS; round++) { skill = charge(skill, upgrades); upgrades = fit(skill, upgrades); }
  return economyOf(skill, upgrades);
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
/** The skill price after x skills' worth of purchases, between two skills too. */
export const skillPrice = (x: number) => priceAt(economy().skills, x);
/** The price of `k` cards from position x: each its share of a skill's. */
export const cardPrice = (x: number, k: number) => Array.from({ length: k }, (_, i) => economy().card * skillPrice(x + i * economy().card)).reduce((a, p) => a + p, 0);

/** An upgrade's price after `bought` upgrades and monuments, for a building that has `level` upgrades. */
export const upgradePrice = (bought: number, level: number) => Math.max(1, (economy().upgrades[bought] ?? economy().upgrades.at(-1)!) * Math.pow(economy().h, level));

/** What finding something hidden in town pays, the first time: a share of the next skill's price. */
export const findBonus = (x: number) => TUNING.findShare * skillPrice(x);

/** A building's coins a minute of play with `b` buildings built, its skill's unit at stability `stab`, before its
 *  upgrades. */
export const buildingRate = (b: number, stab: number) => economy().s * Math.pow(economy().q, b) * Math.log1p(nextInterval(stab));

/** Whether a unit's or card's review is due on day `today` (planner.ts dueUnits). */
export const isDue = (m: { s: number; last: number }, today: number) => today >= m.last + nextInterval(m.s);
