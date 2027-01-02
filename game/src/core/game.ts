// Game state and the rules that change it. Pure functions over plain data,
// so the state saves as JSON and the rules can be tested without a browser.

import { D_LESSON, S0, d0, expose, firstStability, nextD, observe, observeSameDay, ratingOf, sSameDay, unitRecall, type Exposure, type Grade, type Memory, type UnitMem } from "./memory";
import { S0_AGAIN } from "./constants.generated";
import { gradeOf, type Paces } from "./pace";
import { findBonus, position, setSkillEconomy, skillEconomy, skillPrice, START_COINS, type Cards, type CourseCards } from "./economy";
import { Model, SimState, frontier, nextDueDays, planDay } from "./planner";
import { affords, buyItem, buyMonument, income, newCoins, pay, rates, recordSolution, type CoinItem, type Coins } from "./coins";
import type { Node } from "../content/schema";

export const DAY_MS = 86_400_000;

export type SiteState = "built" | "laid";

export type DayPlan = {
  key: string;
  start: number;
  /** The reviews due today (FSRS-6's own schedule, planner.ts dueReviews). */
  reviews: string[];
  /** The lessons available at the day's start. */
  lessons: string[];
};

export type Event = { t: number; kind: "lesson" | "review" | "day"; node?: string; ok?: boolean;
  /** How much the town's coins a minute changed. */
  perMinute?: number; note?: string;
  /** A failed lesson's call-tree evidence: the earlier units it observed failing. */
  failed?: string[] };

export type GameState = {
  content: string;
  offsetMs: number;
  mem: Memory;
  sites: Record<string, SiteState>;
  tick: number;
  day?: DayPlan;
  doneReviews: string[];
  lessonsDone: number;
  events: Event[];
  /** The coins held and what they bought (coins.ts). */
  coins: Coins;
  /** The hidden things in town found so far, by name; each paid a bonus the first time. */
  found: string[];
  /** The parts of the tutorial read (ui/Tutorial.tsx); the end of the first gives the first coin. */
  told: string[];
  /** Per skill, the memory of each of its hard problems the player has met, by problem id (note 129 §3;
   *  game/src/core/problems.ts): unmet problems are posed first, then the one least likely recalled. */
  problems: Record<string, Record<string, UnitMem>>;
  /** The flash cards bought (cards.ts). */
  cards: Cards;
};

export const nowMs = (g: GameState) => Date.now() + g.offsetMs;
export const nowDays = (g: GameState) => nowMs(g) / DAY_MS;

/** Local midnight that starts the day containing `ms`, and the one after it. */
export function dayStartMs(ms: number): number {
  const d = new Date(ms);
  return new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime();
}
export function nextDayStartMs(ms: number): number {
  const d = new Date(ms);
  return new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1).getTime();
}

/**
 * The memory model's day lattice (planner.ts SimState, archive/sim/mastery_sim.py): the
 * local calendar date of `ms` as a whole day number, so ages between practice
 * days are whole numbers of days, daylight-saving changes included (note 49's
 * prefix continuation needs integer ages).
 */
export function latticeDay(ms: number): number {
  const d = new Date(ms);
  return Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / DAY_MS;
}
/** The local midnight that starts lattice day `day`. */
export function latticeMs(day: number): number {
  const d = new Date(Math.floor(day) * DAY_MS);
  return new Date(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()).getTime();
}
/** Now on the lattice: today's day number plus the share of the local day gone. */
export function nowLattice(g: GameState): number {
  const now = nowMs(g), a = dayStartMs(now);
  return latticeDay(now) + (now - a) / (nextDayStartMs(now) - a);
}

export function dayKey(ms: number): string {
  const d = new Date(ms);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

/** A new town on the course `nodes`, whose skill economy it puts in force and before its tutorial. */
export function newGame(content: string, nodes: Node[], cards?: CourseCards): GameState {
  const g: GameState = {
    content, offsetMs: 0, mem: {}, sites: {}, tick: 0,
    doneReviews: [], lessonsDone: 0, events: [], coins: newCoins(), found: [], told: [], problems: {}, cards: {},
  };
  g.tick = nowDays(g);
  setSkillEconomy(skillEconomy(nodes, cards));
  return g;
}

/** End a part of the tutorial; the end of the first pays the first coin. */
export const endTutorial = (g: GameState, part = "start"): GameState =>
  g.told.includes(part) ? g : { ...g, told: [...g.told, part], coins: { ...g.coins, m: g.coins.m + (part === "start" ? START_COINS : 0) } };

/** Record that a hard problem of a skill was met, and how, at game time t in days (GameState.problems). */
export const recordProblem = (g: GameState, skill: string, id: string, how: Exposure, t: number): GameState =>
  ({ ...g, problems: { ...g.problems, [skill]: { ...g.problems[skill], [id]: expose(g.problems[skill]?.[id], how, t) } } });

/** Whether the player has learned a skill, by its node id: its lesson passed. */
export const learnedIn = (g: GameState) => (skill: string) => g.sites[skill] === "built";
export const isBuilt = (g: GameState, n: Node) => g.sites[n.id] === "built";
const builtIn = (g: GameState) => (id: string) => g.sites[id] === "built";
/** Skills learned: the buildings built. */
export const learnedCount = (g: GameState) => Object.values(g.sites).filter((s) => s === "built").length;

/** The longest gap between two ticks that still counts as play. The screen ticks every second while it is being looked
 *  at (ui/App.tsx), so a longer gap is a closed game, a hidden page or a sleeping device, and earns nothing. */
export const PLAY_GAP_MS = 5000;

/** Add the coins made since the last tick, for play only: nothing comes in while the game is closed. */
export function settle(g: GameState, nodes: Node[]): GameState {
  const t = nowDays(g), gap = (t - g.tick) * DAY_MS;
  if (gap > PLAY_GAP_MS) return { ...g, tick: t };
  return { ...g, coins: { ...g.coins, m: g.coins.m + (perMinuteOf(g, nodes) * Math.max(0, gap)) / 60_000 }, tick: t };
}

/** Each building's and card's coins a minute of play now, and the town's. */
export const ratesOf = (g: GameState, nodes: Node[]) => rates(g, nodes, latticeDay(nowMs(g)));
export const perMinuteOf = (g: GameState, nodes: Node[]) => income(ratesOf(g, nodes));

/** What finding something hidden pays now, the first time. */
export const bonusNow = (g: GameState) => findBonus(position(g.sites, g.cards));

/** Something hidden was found: it pays once (design.md "Things to find"). */
export function find(g: GameState, nodes: Node[], name: string): GameState {
  if (g.found.includes(name)) return g;
  g = settle(g, nodes);
  return { ...g, coins: { ...g.coins, m: g.coins.m + bonusNow(g) }, found: [...g.found, name] };
}

/** Bring the state up to the current time: gather the income and, on a new day, plan. */
export function advance(g: GameState, nodes: Node[], model: Model): GameState {
  g = settle(g, nodes);
  const key = dayKey(nowMs(g));
  if (g.day?.key !== key) g = startDay(g, nodes, model, key);
  return g;
}

/** The planner's state at lattice day t. */
export const townState = (model: Model, g: GameState, t: number): SimState => SimState.from(model, g.mem, t);

function startDay(g: GameState, nodes: Node[], model: Model, key: string): GameState {
  // The day is planned as of its start (local midnight), whenever the player first opens it: the plan is
  // then a function of the state and the day alone.
  const t = latticeDay(nowMs(g));
  const st = townState(model, g, t);
  const plan = planDay(model, st);
  const day: DayPlan = {
    key, start: t,
    reviews: plan.filter((a) => a.kind === "review").map((a) => nodes[a.node].id),
    lessons: plan.filter((a) => a.kind === "lesson").map((a) => nodes[a.node].id),
  };
  const note = `FSRS-6 at desired retention: ${day.reviews.length} reviews due, ${day.lessons.length} lessons ready.`;
  return { ...g, day, doneReviews: [], lessonsDone: 0, events: [...g.events, { t, kind: "day", note }] };
}

export const pendingReviews = (g: GameState) => (g.day?.reviews ?? []).filter((r) => !g.doneReviews.includes(r));

/** Plots offered for a lesson now: every skill on the frontier not yet built (design.md A4 "Buying skills":
 *  no limit on how many lessons a day). A lesson failed today waits for a later day ("Philosophy: mastery
 *  learning": a failed lesson ends for the day), while every other one stays on offer.
 *  Until the first building stands, only the `start` skills are (economy.ts starters), unless all of them failed today. */
export function lessonChoices(g: GameState, nodes: Node[], model: Model, start: string[] = []): string[] {
  if (!g.day) return [];
  const st = townState(model, g, practiceDay(g).at);
  const today = latticeDay(nowMs(g));
  const failed = new Set(g.events.filter((e) => e.kind === "lesson" && e.ok === false && latticeDay(e.t * DAY_MS) === today).map((e) => e.node));
  const order = frontier(model, st);
  const open = order.filter((i) => nodes[i].facts.every((c) => g.cards[c])).map((i) => nodes[i].id).filter((id) => g.sites[id] !== "built" && !failed.has(id));
  const begin = learnedCount(g) ? [] : open.filter((id) => start.includes(id));
  return begin.length ? begin : open;
}

/** The next skill's price now: P₁·r^n after n bought, the first free. */
export const priceNow = (g: GameState) => skillPrice(learnedCount(g) ? position(g.sites, g.cards) : 0);

export const canAfford = (g: GameState, n: Node) => g.sites[n.id] === "laid" || affords(g.coins, priceNow(g));

/** Outcome of one task, per unit (blame through the call tree). Missing = unobserved. */
/** A practice's result. A lesson adds how each of its hard problems went, in order, and whether the worked example
 *  was walked before them (design.md "What a lesson tells the memory model"). */
export type Outcome = { pass: boolean; units: Record<string, boolean>; pace?: Paces; items?: Exposure[]; taught?: boolean };

/** The paid skill whose first lesson has not been taken yet, if any. Buying a skill starts its lesson (design.md
 *  A4 "Buying skills"), so a player holds at most one: no other skill is bought until it is taken, which keeps
 *  every purchase followed by its lesson, the history the price chain's guarantee covers (123–124 answer §4). */
export const unstarted = (g: GameState): string | undefined =>
  Object.keys(g.sites).find((id) => g.sites[id] === "laid" && !g.events.some((e) => e.kind === "lesson" && e.node === id));

/** Pay for a construction and start its first lesson. The site is laid out at payment, so a paid skill stays
 *  paid: closing its lesson unfinished loses nothing, and every later attempt is free. */
export function buy(g: GameState, n: Node): GameState {
  if (g.sites[n.id] === "laid") return g;
  if (unstarted(g) !== undefined) throw new Error("a paid lesson is not taken yet");
  return { ...g, coins: pay(g.coins, priceNow(g)), sites: { ...g.sites, [n.id]: "laid" } };
}

/**
 * The memory model's day lattice, Anki's whole-day clock: practice on a day is placed at the day's end, judged by
 * the recall at the next day start and stamped there, so practice on consecutive days is one day apart and the
 * memory model is told how much time really passed (design.md "Late reviews are rated honestly").
 */
export function practiceDay(g: GameState): { at: number; stamp: number } {
  const at = latticeDay(nowMs(g));
  return { at, stamp: at + 1 };
}

/** Apply one task's items to its units, in order. A unit's first practice of the day is a review at the day's
 *  stamp; a unit already practised today gets FSRS-6's same-day review (design.md "When reviews come up": FSRS-6
 *  with no scheduling rules of ours). */
function practise(mem: Memory, items: Outcome[], day: { at: number; stamp: number }, skip?: string): void {
  for (const out of items) for (const [u, ok] of Object.entries(out.units)) {
    if (u === skip || !mem[u]) continue;
    const grade = gradeOf(out.pace?.[u]);
    if (mem[u].last <= day.at) observe(mem, u, ok, day.stamp, grade);
    else observeSameDay(mem, u, ok, grade);
  }
}

/** The stability and difficulty a passed lesson leaves (note 146; design.md "What a lesson tells the memory model"). FSRS's
 *  first rating is Again (w0) when the lesson taught the skill first, and its first hard problem's when the player
 *  skipped the worked example. Every later hard problem is a same-day review, which updates the difficulty too.
 *  Without them, a new skill's planned lesson: S0 and D_LESSON. */
export function lessonMemory(out: Outcome): { s: number; d: number } {
  const items = out.items;
  if (!items?.length) return { s: S0, d: D_LESSON };
  const recalled = out.taught === false, first = items[0];
  let s = recalled && first !== "again" ? firstStability[first] : S0_AGAIN, d = d0(recalled ? ratingOf(items[0]) : 1);
  for (const g of recalled ? items.slice(1) : items) { s = sSameDay(s, g); d = nextD(d, ratingOf(g)); }
  return { s, d };
}

/** Whether a passed lesson masters its skill: only when the worked example was skipped and a hard problem was rated
 *  Good or Easy (design.md "Mastery learning"). */
export const lessonMasters = (out: Outcome): boolean =>
  out.pass && out.taught === false && !!out.items?.some((x) => x === "good" || x === "easy");

export function finishLesson(g: GameState, n: Node, out: Outcome, nodes: Node[]): { g: GameState; perMinute: number } {
  g = settle(g, nodes);
  const t = nowDays(g), day = practiceDay(g);
  const mem = { ...g.mem };
  // Encompassed units exercised by the lesson's gate get their observed outcomes first.
  practise(mem, [out], day, n.unit);
  if (out.pass) mem[n.unit] = { ...lessonMemory(out), last: day.stamp, mastered: lessonMasters(out) };
  // A passed lesson builds the building, which adds to the income from now on; a failed one builds nothing.
  const sites = { ...g.sites, [n.id]: out.pass ? "built" as const : "laid" as const };
  const next: GameState = { ...g, mem, sites, lessonsDone: g.lessonsDone + 1 };
  // With no building yet nothing comes in, so a failed first lesson gives its coin back for another skill.
  if (!learnedCount(next)) next.coins = { ...g.coins, m: Math.max(g.coins.m, START_COINS) };
  const perMinute = perMinuteOf(next, nodes) - perMinuteOf(g, nodes);
  const failedUnits = out.pass ? [] : Object.entries(out.units).filter(([u, ok]) => !ok && u !== n.unit).map(([u]) => u);
  next.events = [...next.events, { t, kind: "lesson", node: n.id, ok: out.pass, perMinute, ...(failedUnits.length ? { failed: failedUnits } : {}) }];
  return { g: next, perMinute };
}

/** Finish a review of one or more items (theory/42 Q3). Items are applied in order. It pays nothing at once: it changes the rates of the buildings whose units it rated. */
export function finishReview(g: GameState, n: Node, outs: Outcome | Outcome[], nodes: Node[]): { g: GameState; perMinute: number } {
  g = settle(g, nodes);
  const items = Array.isArray(outs) ? outs : [outs];
  const t = nowDays(g), day = practiceDay(g);
  const mem = { ...g.mem };
  practise(mem, items, day);
  const pass = items.every((o) => o.pass);
  const next = { ...g, mem, doneReviews: [...g.doneReviews, n.id] };
  const perMinute = perMinuteOf(next, nodes) - perMinuteOf(g, nodes);
  next.events = [...next.events, { t, kind: "review", node: n.id, ok: pass, perMinute, note: `${items.length} item(s)` }];
  return { g: next, perMinute };
}

/** Research bar of a built node: 0..1, full when its unit reaches the 90% recall target. */
export function researchFill(g: GameState, n: Node): number {
  const m = g.mem[n.unit];
  if (!m) return 0;
  return Math.min(1, Math.max(0, (nowLattice(g) - m.last) / m.s));
}

export const recallOf = (g: GameState, u: string) => unitRecall(g.mem, u, nowLattice(g));

/** What a task pays if it goes well, shown before the player starts it (rewards are never opaque).
 *  the coins a minute it adds to what the town's
 *  buildings make, all of them together. */

const rewardAfter = (g: GameState, mem: Memory, nodes: Node[], sites = g.sites) => perMinuteOf({ ...g, sites, mem }, nodes) - perMinuteOf(g, nodes);

export function buildReward(g: GameState, n: Node, nodes: Node[]): number {
  return rewardAfter(g, { ...g.mem, [n.unit]: { s: S0, d: D_LESSON, last: practiceDay(g).stamp, mastered: false } }, nodes, { ...g.sites, [n.id]: "built" });
}

export function reviewReward(g: GameState, n: Node, nodes: Node[]): number {
  const mem = { ...g.mem };
  practise(mem, [{ pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }], practiceDay(g));
  return rewardAfter(g, mem, nodes);
}

/** Buy a monument (coins.ts), `open` when its puzzle's units are learned (content/monuments.ts monumentOpen):
 *  income is added up to now first. */
export function buyMonumentNow(g: GameState, nodes: Node[], id: string, open: boolean): GameState {
  g = settle(g, nodes);
  return { ...g, coins: buyMonument(g.coins, id, open) };
}

/** Record a solution to an opened puzzle (coins.ts). Income is added up to now first, at the old factor.
 *  Nothing else changes: puzzle play updates no memory, and is not study time (note 76 Prop. 8
 *  condition 2). */
export function solvePuzzle(g: GameState, nodes: Node[], puzzle: string, scores: number[]): GameState {
  g = settle(g, nodes);
  return { ...g, coins: recordSolution(g.coins, puzzle, scores) };
}

/** Buy a building's next upgrade (coins.ts): income is added up to now first. */
export function buyCoins(g: GameState, nodes: Node[], item: CoinItem): GameState {
  g = settle(g, nodes);
  return { ...g, coins: buyItem(g.coins, item, builtIn(g)) };
}

/** Every unit of a node succeeds: the outcome on the forecast path. */
export const success = (n: Node): Outcome => ({ pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) });

/** Finish what is left of today's plan on the forecast path: the player
 *  does every due research and builds every affordable available lesson,
 *  and every task succeeds. */
export function completeToday(g: GameState, nodes: Node[]): GameState {
  const byId = new Map(nodes.map((n) => [n.id, n]));
  let h: GameState = settle(g, nodes);
  for (const id of pendingReviews(h)) h = finishReview(h, byId.get(id)!, success(byId.get(id)!), nodes).g;
  // a skill paid for and not yet taken is taken first: no other is bought until it is (unstarted)
  const paid = unstarted(h);
  if (paid !== undefined) h = finishLesson(h, byId.get(paid)!, success(byId.get(paid)!), nodes).g;
  for (const id of h.day?.lessons ?? []) {
    if (unstarted(h) !== undefined) break;
    const n = byId.get(id);
    if (!n || h.sites[id] === "built" || !canAfford(h, n)) continue;
    h = finishLesson(buy(h, n), n, success(n), nodes).g;
  }
  return h;
}

/** When each built building's research next comes, in day starts from now (0 = due today): FSRS-6's interval
 *  from its unit's last practice (planner.ts nextDueDays). Practice of a building that uses it resets it; the
 *  screen recomputes from the state. A generator so a screen can run it in slices. */
export function* researchForecast(g: GameState, nodes: Node[], model: Model): Generator<undefined, Map<string, number>> {
  const out = new Map<string, number>();
  const st = townState(model, g, latticeDay(nowMs(g)));
  for (const [i, d] of nextDueDays(model, st)) out.set(nodes[i].id, d);
  return out;
}

/** researchForecast run to the end at once. */
export function researchDays(g: GameState, nodes: Node[], model: Model): Map<string, number> {
  const it = researchForecast(g, nodes, model);
  for (;;) {
    const r = it.next();
    if (r.done) return r.value;
  }
}

/** Days until a built building's unit reaches the recall target (0 when there). */
export function researchDue(g: GameState, n: Node): number {
  const m = g.mem[n.unit];
  return m ? Math.max(0, m.last + m.s - nowLattice(g)) : Infinity;
}
