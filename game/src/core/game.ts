// Game state and the rules that change it. Pure functions over plain data,
// so the state saves as JSON and the rules can be tested without a browser.

import { S0, expose, firstStability, observe, sSameDay, unitRecall, type Exposure, type Grade, type Memory, type UnitMem } from "./memory";
import { S0_AGAIN } from "./constants.generated";
import { gradeOf, type Paces } from "./pace";
import { bought, collect, economy, rateOf, ripen, setSkillEconomy, skillEconomy, skillPrice, TUNING, type Purse } from "./economy";
import { Model, SimState, frontier, nextDueDays, planDay } from "./planner";
import { accrue, buyItem, buyMonument, collectKnowledge, recordSolution, income, newCoins, startKnowledge, type CoinItem, type Coins } from "./coins";
import { LESSON_AGREEING_SCORED } from "./constants.generated";
import { groupSize } from "./problems";
import { posable, type Draw } from "../../../interfaces/src/engine/skillfree";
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

export type Event = { t: number; kind: "lesson" | "review" | "day"; node?: string; ok?: boolean; minutes?: number; earned?: number; note?: string;
  /** A failed lesson's call-tree evidence: the earlier units it observed failing. */
  failed?: string[] };

export type GameState = {
  content: string;
  offsetMs: number;
  mem: Memory;
  sites: Record<string, SiteState>;
  purse: Purse;
  tick: number;
  day?: DayPlan;
  doneReviews: string[];
  lessonsDone: number;
  /** Standard minutes studied per day key. */
  minutes: Record<string, number>;
  events: Event[];
  /** The second currency and the knowledge that gates it (coins.ts, README choice 14). */
  coins: Coins;
  /** The lattice day the town was founded. The planner's rollout seed counts days from it, not calendar days,
   *  so the plan is a function of the town's own history (decision 2026-12-01 "The planner's seed counts the
   *  town's days"). */
  founded: number;
  /** Per item, the memory of each stored problem of its family the player has met, by seed (note 129 §3;
   *  game/src/core/problems.ts): unmet problems are posed first, then the one least likely recalled. */
  problems: Record<string, Record<number, UnitMem>>;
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
 * The memory model's day lattice (planner.ts SimState, sim/mastery_sim.py): the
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

/** A new town on the course `nodes`, whose skill economy it puts in force and whose starting fund it holds. */
export function newGame(content: string, nodes: Node[]): GameState {
  const g: GameState = {
    content, offsetMs: 0, mem: {}, sites: {}, purse: { store: 0, ripe: 0, fields: [] }, tick: 0,
    doneReviews: [], lessonsDone: 0, minutes: {}, events: [], coins: newCoins(0), founded: 0, problems: {},
  };
  g.tick = nowDays(g);
  g.coins = newCoins(nowLattice(g));
  g.founded = latticeDay(nowMs(g));
  setSkillEconomy(skillEconomy(nodes));
  g.purse.store = economy().fund;
  return g;
}

export const meanLessonMin = (nodes: Node[]) => nodes.reduce((a, n) => a + n.lessonMin, 0) / Math.max(nodes.length, 1);

/** Record that the problem `seed` of `item` was met, and how, at game time t in days (GameState.problems). */
export const recordProblem = (g: GameState, item: string, seed: number, how: Exposure, t: number): GameState =>
  ({ ...g, problems: { ...g.problems, [item]: { ...g.problems[item], [seed]: expose(g.problems[item]?.[seed], how, t) } } });

export const isBuilt = (g: GameState, n: Node) => g.sites[n.id] === "built";
/** Whether the player has learned a skill, by its node id: its lesson passed. */
export const learnedIn = (g: GameState) => (skill: string) => g.sites[skill] === "built";

/** Bring the state up to the current time: ripen the fields and, on a new day, post prices and plan. */
/** How each item's stored problems are drawn (the content's `draw`, theory/136) and how many it poses at its
 *  standard minutes (`n`, its worked example's group), for the scored groups a day's
 *  tasks need (note 129 §3); absent where the content is not at hand (the tests' stub). */
export type DrawOf = (item: string) => { draw: Draw; n: number } | undefined;

/** The model with each day's minutes (note 129 §3): a task whose scored problems the player may still recall
 *  is posed as a group of stored problems, each member past the item's own n (its standard minutes' group) a
 *  1/n share of a scored item's time, so a review costs (m − n)/n more items and a lesson as much more for each
 *  of its LESSON_AGREEING_SCORED scored items, m the group the problems' recall needs on that day (groupSize at the day's start, the memories as they stand now; later
 *  meetings in a rollout are not tracked). The problems drawn from are those posable as the town stands now:
 *  one with prerequisites of its own counts once all of them are learned (engine/skillfree.ts posable), and
 *  skills learned later in a rollout are not tracked either. Today's plan prices today's groups; each later rollout day prices
 *  that day's, so a retry left to fade costs less (planner.ts continuation). The standard model is unchanged. */
export function withGroups(g: GameState, nodes: Node[], model: Model, drawOf?: DrawOf): Model {
  if (!drawOf) return model;
  const std = model.standard ?? model;
  const items = nodes.map((n) => [n.gateItems[0], n.reviewItems[0]] as const);
  const sized = items.map(([gi, ri]) => [gi && drawOf(gi), ri && drawOf(ri)] as const);
  if (!items.some(([gi, ri]) => (gi && g.problems[gi]) || (ri && g.problems[ri]))) return model;
  const days = new Map<number, Model>();
  const learned = learnedIn(g);
  const view = (lessonMin: number[], reviewMin: number[]): Model =>
    Object.assign(Object.create(Object.getPrototypeOf(std)) as Model, std, { lessonMin, reviewMin, standard: std, dayModel });
  const dayModel = (t: number): Model => {
    const d = Math.floor(t);
    if (!days.has(d)) {
      // t is the planner's town day (townState); the problems' memories are kept in game days
      const extra = (k: number, j: 0 | 1) => { const it = items[k][j]; const z = sized[k][j]; return it && z ? Math.max(0, groupSize(z.draw, g.problems[it], d + g.founded, posable(z.draw, learned)) - z.n) / z.n : 0; };
      const lessonMin = nodes.map((_, i) => std.lessonMin[i] + extra(i, 0) * LESSON_AGREEING_SCORED * std.reviewMin[i]);
      const reviewMin = nodes.map((_, i) => std.reviewMin[i] * (1 + extra(i, 1)));
      days.set(d, view(lessonMin, reviewMin));
    }
    return days.get(d)!;
  };
  return view(std.lessonMin, std.reviewMin);
}

export function advance(g: GameState, nodes: Node[], model: Model, drawOf?: DrawOf): GameState {
  const t = nowDays(g);
  g = { ...g, purse: ripen(g.purse, g.tick, t), tick: t, coins: accrue(g.coins, g.mem, nodes, nowLattice(g)) };
  const key = dayKey(nowMs(g));
  if (g.day?.key !== key) g = startDay(g, nodes, withGroups(g, nodes, model, drawOf), key);
  return g;
}

/** A review's standard duration: one scored item (a review is one FSRS rating). */
export const reviewMinutes = (_g: GameState, n: Node) => n.reviewMin;

/** The planner's state at lattice day t, in the town's own days: time counts from the day the town was
 *  founded, and each unit's last practice is shifted with it. Memory depends only on t − last, so this is the
 *  same state; what reads the clock itself, the rollout seed and the rotation phase (course-schedule.ts
 *  phaseOf), then reads the town's day, not the calendar's (decision 2026-12-01 "The planner's seed counts the
 *  town's days"). */
export function townState(model: Model, g: GameState, t: number): SimState {
  const mem: Memory = {};
  for (const [u, m] of Object.entries(g.mem)) mem[u] = { ...m, last: m.last - g.founded };
  return SimState.from(model, mem, t - g.founded);
}

/** The planner's random seed for a day: the town's day number (days since it was founded), kept in a small
 *  integer range. */
export const daySeed = (day: number) => Math.floor(day * 1000) % 100000;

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

/** Plots offered for a lesson now: every ready lesson, whatever was planned or studied today and
 *  however long it takes. A player takes as many lessons as they want (the project lead, 2026-12-01; and
 *  2026-11-25: "why would we want to limit the number of things the player sees?"), so neither the
 *  day's planned lesson count nor note 47's menu of one more than it bounds the offer. Each appears as a
 *  bubble on its building when available; no order is modelled (the project lead, 12-07 02:37). A lesson failed today
 *  waits for a later day (note 42 Q3: "a fail stops the lesson and reschedules it"; Math Academy moves
 *  the student on to other lessons and brings the failed one back later), while every other ready
 *  lesson stays on offer. */
export function lessonChoices(g: GameState, nodes: Node[], model: Model): string[] {
  if (!g.day) return [];
  const st = townState(model, g, practiceDay(g).at);
  const today = latticeDay(nowMs(g));
  const failed = new Set(g.events.filter((e) => e.kind === "lesson" && e.ok === false && latticeDay(e.t * DAY_MS) === today).map((e) => e.node));
  const order = frontier(model, st);
  return order.map((i) => nodes[i].id).filter((id) => g.sites[id] !== "built" && !failed.has(id));
}

/** The next skill's price now: P₁·q^n after n bought. */
export const priceNow = (g: GameState) => skillPrice(bought(g.sites));

export const canAfford = (g: GameState, n: Node) => g.sites[n.id] === "laid" || g.purse.store + 1e-6 >= priceNow(g);

/** Outcome of one task, per unit (blame through the call tree). Missing = unobserved. */
/** A practice's result. A lesson adds the grade of each passing scored item, in order, and whether the skill
 *  was taught before them (the worked example walked or practice posed): note 146. */
export type Outcome = { pass: boolean; units: Record<string, boolean>; pace?: Paces; items?: Grade[]; taught?: boolean };

function credit(g: GameState, minutes: number): { g: GameState; earned: number } {
  const earned = minutes * rateOf(bought(g.sites), g.mem);
  const t = nowDays(g);
  const key = dayKey(nowMs(g));
  return { g: { ...g, purse: { ...g.purse, fields: [...g.purse.fields, { total: earned, left: earned, start: t }] }, minutes: { ...g.minutes, [key]: (g.minutes[key] ?? 0) + minutes } }, earned };
}

/** The paid skill whose first lesson has not been taken yet, if any. Buying a skill starts its first lesson
 *  (the project lead, 2026-12-02 02:42), so a player holds at most one: no other skill is bought until it is taken. That
 *  is the purchase rule under which one lesson per ripening window always funds the next skill (decision
 *  2026-12-02 "Skill prices grow by one multiplier, scaled from the first lesson to the end harvest"). */
export const unstarted = (g: GameState): string | undefined =>
  Object.keys(g.sites).find((id) => g.sites[id] === "laid" && !g.events.some((e) => e.kind === "lesson" && e.node === id));

/** Pay for a construction and start its first lesson. The site is laid out at payment, so a paid skill stays
 *  paid: closing its lesson unfinished loses nothing, and every later attempt is free. */
export function buy(g: GameState, n: Node): GameState {
  if (g.sites[n.id] === "laid") return g;
  if (unstarted(g) !== undefined) throw new Error("a paid lesson is not taken yet");
  const price = priceNow(g);
  if (g.purse.store + 1e-6 < price) throw new Error("cannot afford");
  return { ...g, purse: { ...g.purse, store: g.purse.store - price }, sites: { ...g.sites, [n.id]: "laid" } };
}

/**
 * The memory model's day lattice (planner.ts applyDay, sim/mastery_sim.py apply_day):
 * practice on a day is placed at the day's end: it is judged by the recall at the
 * next day start and stamped there, so practice on consecutive days is one day
 * apart, and a unit already practised today is not updated again (decision
 * 2026-12-07 "Practice is judged at the end of its day"). The game
 * follows it, so the memory is the planner's whatever the hour the player works,
 * and the research countdown's replay does not depend on it.
 */
function practiceDay(g: GameState): { at: number; stamp: number } {
  const at = latticeDay(nowMs(g));
  return { at, stamp: at + 1 };
}

/** Apply one task's items to the units not yet practised today: in order, at their standard
 *  spacing from the day's end, then stamp every unit touched at the next day start.
 *  `before` sees the units about to be practised while `mem` is still the memory before. */
function practise(mem: Memory, items: Outcome[], spacingDays: number, day: { at: number; stamp: number }, skip?: string, before?: (fresh: Set<string>) => void): void {
  const fresh = new Set(items.flatMap((o) => Object.keys(o.units)).filter((u) => u !== skip && mem[u] && mem[u].last <= day.at));
  before?.(fresh);
  items.forEach((out, k) => {
    for (const [u, ok] of Object.entries(out.units)) if (fresh.has(u)) observe(mem, u, ok, day.stamp + k * spacingDays, gradeOf(out.pace?.[u]));
  });
  for (const u of fresh) mem[u] = { ...mem[u], last: day.stamp };
}

/** Coins accrued to now on the memory before a practice, then the node-days of every built node the
 *  practice touches collected at its day stamp (note 76 §3). Returns the hook for `practise`. */
function coinPractice(g: GameState, nodes: Node[], day: { at: number; stamp: number }): { coins: Coins; before: (fresh: Set<string>) => void } {
  const box = { coins: accrue(g.coins, g.mem, nodes, nowLattice(g)), before: (_: Set<string>) => {} };
  box.before = (fresh) => { box.coins = collectKnowledge(box.coins, g.mem, nodes, (id) => g.sites[id] === "built", fresh, day.stamp); };
  return box;
}

/** The stability a passed lesson leaves (note 146; decision 2026-12-06 "The memory model is FSRS-6"). FSRS's
 *  first rating is the grade at the skill's first presentation: Again when the lesson taught it first (w0), the
 *  first scored item's grade when the player skipped the teaching and solved it unaided. Every later scored
 *  item is a same-day review. Without item grades, a new skill's planned lesson: S0. */
export function lessonStability(out: Outcome): number {
  const items = out.items;
  if (!items?.length) return S0;
  const recalled = out.taught === false;
  let s = recalled ? firstStability[items[0]] : S0_AGAIN;
  for (const g of recalled ? items.slice(1) : items) s = sSameDay(s, g);
  return s;
}

/** Whether a passed lesson masters its skill: only when the teaching was skipped and the first scored
 *  problem, the skill's first rating, was rated Good or Easy (design.md "Philosophy: mastery learning"). */
export const lessonMasters = (out: Outcome): boolean =>
  out.pass && out.taught === false && !!out.items?.length && out.items[0] !== "hard";

export function finishLesson(g: GameState, n: Node, out: Outcome, nodes: Node[]): { g: GameState; earned: number } {
  const t = nowDays(g), day = practiceDay(g);
  const mem = { ...g.mem };
  const cp = coinPractice(g, nodes, day);
  // Encompassed units exercised by the lesson's gate get their observed outcomes first.
  practise(mem, [out], 0, day, n.unit, cp.before);
  if (out.pass) mem[n.unit] = { s: lessonStability(out), last: day.stamp, mastered: lessonMasters(out) };
  const coins = out.pass ? startKnowledge(cp.coins, n.id, day.stamp) : cp.coins;
  let next: GameState = { ...g, mem, coins, sites: { ...g.sites, [n.id]: out.pass ? "built" : "laid" }, lessonsDone: g.lessonsDone + 1 };
  let earned = 0;
  if (out.pass) {
    const c = credit(next, n.lessonMin);
    next = c.g;
    earned = c.earned;
  } else {
    // Failed lessons earn no inspiration, but the time still counts toward the assumed budget.
    const key = dayKey(nowMs(g));
    next = { ...next, minutes: { ...next.minutes, [key]: (next.minutes[key] ?? 0) + n.lessonMin } };
  }
  const failedUnits = out.pass ? [] : Object.entries(out.units).filter(([u, ok]) => !ok && u !== n.unit).map(([u]) => u);
  next.events = [...next.events, { t, kind: "lesson", node: n.id, ok: out.pass, minutes: n.lessonMin, earned, ...(failedUnits.length ? { failed: failedUnits } : {}) }];
  return { g: next, earned };
}

/** Finish a review of one or more items (theory/42 Q3). Items are applied in order at their
 *  standard spacing; the review is credited once at its standard duration (theory/44). */
export function finishReview(g: GameState, n: Node, outs: Outcome | Outcome[], nodes: Node[]): { g: GameState; earned: number } {
  const items = Array.isArray(outs) ? outs : [outs];
  const t = nowDays(g), day = practiceDay(g);
  const mem = { ...g.mem };
  const cp = coinPractice(g, nodes, day);
  practise(mem, items, n.reviewMin / 1440, day, undefined, cp.before);
  const minutes = reviewMinutes(g, n);
  const pass = items.every((o) => o.pass);
  const c = credit({ ...g, mem, coins: cp.coins, doneReviews: [...g.doneReviews, n.id] }, minutes);
  c.g.events = [...c.g.events, { t, kind: "review", node: n.id, ok: pass, minutes, earned: c.earned, note: `${items.length} item(s)` }];
  return { g: c.g, earned: c.earned };
}

/** Research bar of a built node: 0..1, full when its unit reaches the 90% recall target. */
export function researchFill(g: GameState, n: Node): number {
  const m = g.mem[n.unit];
  if (!m) return 0;
  return Math.min(1, Math.max(0, (nowLattice(g) - m.last) / m.s));
}

export const recallOf = (g: GameState, u: string) => unitRecall(g.mem, u, nowLattice(g));

/** What a task pays if it goes well, shown before the player starts it (rewards are never opaque).
 *  inspiration: what it earns, coming in over the day; perDay: how much more a standard study day then earns;
 *  coinsPerDay: how much more coin production a day the town then has (note 76 §4 item 9). */
export type Reward = { inspiration: number; perDay: number; coinsPerDay: number };

function rewardAfter(g: GameState, mem: Memory, minutes: number, nodes: Node[], sites = g.sites): Reward {
  const t = nowLattice(g);
  const before = rateOf(bought(g.sites), g.mem), after = rateOf(bought(sites), mem);
  return { inspiration: minutes * after, perDay: (after - before) * TUNING.standardDayMin, coinsPerDay: income(g.coins, mem, nodes, t) - income(g.coins, g.mem, nodes, t) };
}

export function buildReward(g: GameState, n: Node, nodes: Node[]): Reward {
  return rewardAfter(g, { ...g.mem, [n.unit]: { s: S0, last: practiceDay(g).stamp, mastered: false } }, n.lessonMin, nodes, { ...g.sites, [n.id]: "built" });
}

export function reviewReward(g: GameState, n: Node, nodes: Node[]): Reward {
  const mem = { ...g.mem };
  practise(mem, [{ pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }], 0, practiceDay(g));
  return rewardAfter(g, mem, reviewMinutes(g, n), nodes);
}

/** Buy a monument (coins.ts), `open` when its puzzle's units are learned (content/monuments.ts monumentOpen):
 *  production is added up to now first. */
export function buyMonumentNow(g: GameState, nodes: Node[], id: string, open: boolean): GameState {
  return { ...g, coins: buyMonument(accrue(g.coins, g.mem, nodes, nowLattice(g)), id, open) };
}

/** Record a solution to an opened puzzle (coins.ts). Production is added up to now first, at the old factor.
 *  Nothing else changes: puzzle play updates no memory, earns no inspiration and is not study time (note 76 Prop. 8
 *  condition 2). */
export function solvePuzzle(g: GameState, nodes: Node[], puzzle: string, scores: number[]): GameState {
  return { ...g, coins: recordSolution(accrue(g.coins, g.mem, nodes, nowLattice(g)), puzzle, scores) };
}

/** Buy a building's next coin level (coins.ts): production is added up to now first, on today's memory. */
export function buyCoins(g: GameState, nodes: Node[], item: CoinItem): GameState {
  return { ...g, coins: buyItem(accrue(g.coins, g.mem, nodes, nowLattice(g)), item, (id) => g.sites[id] === "built") };
}

/** Every unit of a node succeeds: the outcome on the forecast path. */
export const success = (n: Node): Outcome => ({ pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) });

/** Finish what is left of today's plan on the forecast path: the player collects the
 *  inspiration, does every due research and builds every affordable available lesson,
 *  and every task succeeds. */
export function completeToday(g: GameState, nodes: Node[]): GameState {
  const byId = new Map(nodes.map((n) => [n.id, n]));
  let h: GameState = { ...g, purse: collect(g.purse) };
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
