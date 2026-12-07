// Game state and the rules that change it. Pure functions over plain data,
// so the state saves as JSON and the rules can be tested without a browser.

import { S0, S_MAX, expose, firstStability, observe, sSameDay, unitRecall, type Exposure, type Grade, type Memory, type UnitMem } from "./memory";
import { S0_AGAIN } from "./constants.generated";
import { gradeOf, type Paces } from "./pace";
import { bought, collect, economy, rateOf, ripen, setSkillEconomy, skillEconomy, skillPrice, TUNING, type Purse } from "./economy";
import { Model, SimState, frontier, nextReviewDays, offerNodes, planDay, scoreFirstDays, type Action } from "./planner";
import { chooseReviewTree, minutePrice, type ReviewTree } from "./review";
import { courseSchedule } from "./course-schedule";
import { accrue, buyItem, buyMonument, collectKnowledge, recordSolution, income, newCoins, startKnowledge, type CoinItem, type Coins } from "./coins";
import { LESSON_AGREEING_SCORED, PLANNER_HORIZON_DAYS, RECENT_DAYS } from "./constants.generated";
import { groupSize } from "./problems";
import { posable, type Draw } from "../../../interfaces/src/engine/skillfree";
import type { Node } from "../content/schema";

export const DAY_MS = 86_400_000;

export type SiteState = "built" | "laid";

export type DayPlan = {
  key: string;
  start: number;
  budget: number;
  reviews: string[];
  lessonSlots: number;
  /** Each planned review's item tree (theory/42 Q3); its cap × item minutes is the review's
   *  standard duration and budget charge (theory/44). */
  reviewTrees: Record<string, ReviewTree>;
  /** Nodes the planner chose for today's lessons, in its order. */
  lessons: string[];
  /** Failed lessons held today while a prerequisite is remediated first (note 42 Q3): lesson node → the
   *  prerequisite nodes whose research comes first. The lesson returns the next day. */
  remediate: Record<string, string[]>;
  candidate: string;
  rounds: number;
};

export type Event = { t: number; kind: "lesson" | "review" | "day"; node?: string; ok?: boolean; minutes?: number; earned?: number; note?: string;
  /** A failed lesson's call-tree evidence: the earlier units it observed failing (note 42 Q3's remediation reads it). */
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

/** The study budget the planner assumes: mean of recent study days, 15 minutes for a new player. */
export function assumedBudget(g: GameState, today: string): number {
  const days = Object.entries(g.minutes).filter(([k, v]) => k < today && v > 0).sort(([a], [b]) => (a < b ? -1 : 1)).slice(-RECENT_DAYS);
  if (!days.length) return TUNING.standardDayMin;
  return Math.max(TUNING.standardDayMin, days.reduce((a, [, v]) => a + v, 0) / days.length);
}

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

/** Size each planned review (theory/42 Q3) and keep reviews, in plan order, while every
 *  task's longest execution fits the budget together (theory/44 Q3 hard certificate). */
function sizeReviews(model: Model, st: SimState, nodes: Node[], reviews: number[], lessonMinutes: number, budget: number): { kept: string[]; trees: Record<string, ReviewTree> } {
  const lambda = minutePrice(model, st, budget);
  let left = budget - lessonMinutes;
  const protectBasket = courseSchedule(model, budget).regime !== "outside";
  let reserved = protectBasket ? reviews.reduce((sum, i) => sum + model.reviewMin[i], 0) : 0;
  const kept: string[] = [], trees: Record<string, ReviewTree> = {};
  for (const i of reviews) {
    const itemMin = model.reviewMin[i];
    if (protectBasket) reserved -= itemMin;
    if (itemMin > left) continue;
    const tree = chooseReviewTree(model, st, i, Math.max(1, Math.floor((left - reserved) / itemMin)), lambda);
    kept.push(nodes[i].id);
    trees[nodes[i].id] = tree;
    left -= tree.cap * itemMin;
  }
  return { kept, trees };
}

/** A review's standard duration: its tree's longest execution (theory/44: τ = U). */
export const reviewMinutes = (g: GameState, n: Node) => (g.day?.reviewTrees[n.id]?.cap ?? 1) * n.reviewMin;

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
  // The day is planned as of its start (local midnight), whenever the player
  // first opens it: the plan is then a function of the state and the day
  // alone, so researchDays can replay it exactly before the day comes.
  const t = latticeDay(nowMs(g));
  const budget = assumedBudget(g, key);
  const st = townState(model, g, t);
  const plan = planDay(model, st, budget, daySeed(st.t));
  // today's tasks at today's minutes (their scored groups, note 129 §3)
  const today = model.dayModel?.(st.t) ?? model;
  const remediate = remediation(g, nodes, today, st, budget, plan.actions, daySeed(st.t));
  const held = new Set(Object.keys(remediate));
  const lessons = plan.actions.filter((a) => a.kind === "lesson" && !held.has(nodes[a.node].id));
  const lessonMinutes = lessons.reduce((a, x) => a + today.lessonMin[x.node], 0);
  const idx = new Map(nodes.map((n, i) => [n.id, i]));
  const planned = plan.actions.filter((a) => a.kind === "review").map((a) => a.node);
  const extra = [...new Set(Object.values(remediate).flat())].map((id) => idx.get(id)!).filter((i) => !planned.includes(i));
  const sized = sizeReviews(today, st, nodes, [...planned, ...extra], lessonMinutes, budget);
  const day: DayPlan = {
    key, start: t, budget, candidate: plan.candidate, rounds: 1,
    reviews: sized.kept, reviewTrees: sized.trees,
    lessonSlots: lessons.length,
    lessons: lessons.map((a) => nodes[a.node].id),
    remediate,
  };
  // Note 150's answer, Q1: against the cap ceiling every policy loses at a positive rate, so no finite bias bound exists.
  const bias = "no finite bias bound against the cap ceiling exists (note 150)";
  const note = `plan ${plan.candidate}: ${day.reviews.length} reviews, ${day.lessonSlots} lessons, budget ${budget.toFixed(0)} min. `
    + `Daily model at this budget: gain loss ≤ ${plan.gainLossUpper.toLocaleString("en")} nodes a day, ${bias}`
    + (plan.leaves === "relative" ? " (note 75: rollouts undiscounted, leaves scored by the basket rule's relative value)." : ".");
  return { ...g, day, doneReviews: [], lessonsDone: 0, events: [...g.events, { t, kind: "day", note }] };
}

/**
 * Note 42 Q3: after a failed lesson, "remediate a prerequisite first if its own call-tree evidence makes
 * that intervention preferable to retrying the new unit under the declared scheduling loss". The evidence
 * is the lesson's last failure: the earlier units it observed failing (Event.failed). The remediation is
 * research on the built nodes that own those units, while none of them has been practised since that
 * failure (a remediation is done once per failure). The two first days, today's planned reviews and other
 * lessons plus the retry, or plus the remediation, are scored by the planner's own objective at today's
 * budget (planner.ts scoreFirstDays); the remediation is chosen only when it scores strictly higher. The
 * lesson is then held for the day and its prerequisites' research is offered. Math Academy's version
 * (remedial reviews of key prerequisites after a second failure, The Math Academy Way, Remediation FAQ)
 * is a fixed rule; note 42 decides by the scheduling loss instead, at any failure.
 */
export function remediation(g: GameState, nodes: Node[], model: Model, st: SimState, budget: number, planned: Action[], seed: number): Record<string, string[]> {
  const out: Record<string, string[]> = {};
  for (const i of frontier(model, st)) {
    const v = nodes[i];
    if (g.sites[v.id] === "built") continue;
    const last = [...g.events].reverse().find((e) => e.kind === "lesson" && e.node === v.id);
    if (!last || last.ok !== false || !last.failed?.length) continue;
    const stamp = latticeDay(last.t * DAY_MS) + 1;
    const owners = nodes.map((n, k) => [n, k] as const).filter(([n]) => isBuilt(g, n) && last.failed!.includes(n.unit) && (g.mem[n.unit]?.last ?? Infinity) <= stamp);
    if (!owners.length) continue;
    const ws = new Set(owners.map(([, k]) => k));
    const base = planned.filter((a) => !(a.kind === "lesson" && a.node === i) && !(a.kind === "review" && ws.has(a.node)));
    let left = budget - base.reduce((x, a) => x + (a.kind === "lesson" ? model.lessonMin[a.node] : model.reviewMin[a.node]), 0);
    const fix: Action[] = [];
    for (const [, k] of owners) if (model.reviewMin[k] <= left) { fix.push({ kind: "review", node: k }); left -= model.reviewMin[k]; }
    if (!fix.length) continue;
    const [retry, remedy] = scoreFirstDays(model, st, budget, seed, [[...base, { kind: "lesson", node: i }], [...base, ...fix]]);
    if (remedy > retry) out[v.id] = fix.map((a) => nodes[a.node].id);
  }
  return out;
}

/** The player keeps going after the day's plan: replan with one more standard day's minutes
 *  (decision 2026-11-24 "No daily goal"). Lessons are always offered (lessonChoices), so what this
 *  adds is the research the planner would do with the extra time. */
export function studyMore(g: GameState, nodes: Node[], base: Model, drawOf?: DrawOf): GameState {
  if (!g.day) return g;
  const t = latticeDay(nowMs(g));
  const model = withGroups(g, nodes, base, drawOf);
  const st = townState(model, g, t);
  // one more standard day, and never less than the longest single task, so any lesson or research fits a round
  const extra = Math.max(TUNING.standardDayMin, ...nodes.map((n) => Math.max(n.lessonMin, n.reviewMin)));
  const plan = planDay(model, st, extra, daySeed(st.t) + g.day.rounds);
  // A unit already practised today is not practised again today (as in the simulator).
  const planned = plan.actions.filter((a) => a.kind === "review" && !g.day!.reviews.includes(nodes[a.node].id)).map((a) => a.node);
  const slots = plan.actions.filter((a) => a.kind === "lesson").length;
  const today = model.dayModel?.(st.t) ?? model;
  const lessonMinutes = plan.actions.filter((a) => a.kind === "lesson").reduce((a, x) => a + today.lessonMin[x.node], 0);
  const sized = sizeReviews(today, st, nodes, planned, lessonMinutes, extra);
  const reviews = sized.kept;
  const lessons = [...g.day.lessons, ...plan.actions.filter((a) => a.kind === "lesson").map((a) => nodes[a.node].id)];
  return { ...g, day: { ...g.day, reviews: [...g.day.reviews, ...reviews], reviewTrees: { ...g.day.reviewTrees, ...sized.trees }, lessonSlots: g.day.lessonSlots + slots, lessons, rounds: g.day.rounds + 1 } };
}

export const pendingReviews = (g: GameState) => (g.day?.reviews ?? []).filter((r) => !g.doneReviews.includes(r));
/** Lessons the day's plan still recommends. It bounds nothing the player may do; only the forecast
 *  path, which follows the plan, reads it. */
export const lessonsLeft = (g: GameState) => Math.max(0, (g.day?.lessonSlots ?? 0) - g.lessonsDone);

/** Plots offered for a lesson now: every ready lesson, whatever was planned or studied today and
 *  however long it takes. A player takes as many lessons as they want (the project lead, 2026-12-01; and
 *  2026-11-25: "why would we want to limit the number of things the player sees?"), so neither the
 *  day's planned lesson count nor note 47's menu of one more than it bounds the offer. The planner's
 *  scores (note 41 §5) only order it: its best lessons for today come first. A lesson failed today
 *  waits for a later day (note 42 Q3: "a fail stops the lesson and reschedules it"; Math Academy moves
 *  the student on to other lessons and brings the failed one back later), while every other ready
 *  lesson stays on offer. */
export function lessonChoices(g: GameState, nodes: Node[], model: Model): string[] {
  if (!g.day) return [];
  const st = townState(model, g, practiceDay(g).at);
  const idx = new Map(nodes.map((n, i) => [n.id, i]));
  const reviews = g.day.reviews.map((r) => idx.get(r)!).filter((i) => i !== undefined);
  const ready = frontier(model, st);
  const ranked = offerNodes(model, st, g.day.budget, reviews, ready.length);
  const order = [...ranked, ...ready.filter((i) => !ranked.includes(i))];
  const today = latticeDay(nowMs(g));
  const failed = new Set(g.events.filter((e) => e.kind === "lesson" && e.ok === false && latticeDay(e.t * DAY_MS) === today).map((e) => e.node));
  // a lesson whose prerequisite is remediated first waits for the next day (note 42 Q3, remediation)
  for (const id of Object.keys(g.day.remediate)) failed.add(id);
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
 *  inspiration, does every pending research and builds the planner's lessons in its order,
 *  and every task succeeds. */
export function completeToday(g: GameState, nodes: Node[]): GameState {
  const byId = new Map(nodes.map((n) => [n.id, n]));
  let h: GameState = { ...g, purse: collect(g.purse) };
  for (const id of pendingReviews(h)) h = finishReview(h, byId.get(id)!, success(byId.get(id)!), nodes).g;
  // a skill paid for and not yet taken is taken first: no other is bought until it is (unstarted)
  const paid = unstarted(h);
  if (paid !== undefined && lessonsLeft(h) > 0) h = finishLesson(h, byId.get(paid)!, success(byId.get(paid)!), nodes).g;
  for (const id of h.day?.lessons ?? []) {
    if (unstarted(h) !== undefined) break;
    const n = byId.get(id);
    if (!n || lessonsLeft(h) <= 0 || h.sites[id] === "built" || !canAfford(h, n)) continue;
    h = finishLesson(buy(h, n), n, success(n), nodes).g;
  }
  return h;
}

/**
 * When each building's research next comes, in day starts from now (1 = the
 * next midnight), on the forecast path: today's plan is finished with every
 * task succeeding, and so is each later day's, at the time of day it is now
 * (the hour decides how much inspiration has come in to pay for lessons; memory
 * does not depend on it, practiceDay). The next PLANNER_HORIZON_DAYS
 * days are replayed with the game's own rules (advance plans each day as of its
 * midnight, so the replay is the plan the game will make on that path). Beyond
 * them, the planner's own continuation is run (planner.ts nextReviewDays), as
 * its rollouts assume. A building absent from the map gets no research of its
 * own within S_MAX days: the buildings that use it keep it fresh, or nothing
 * does. Off the path (a failure, a skipped task, another pick), the state
 * changes and the forecast is recomputed from it. It yields before each
 * replayed day, so a screen can run it in slices without freezing.
 */
export function* researchForecast(g: GameState, nodes: Node[], model: Model, drawOf?: DrawOf): Generator<undefined, Map<string, number>> {
  const out = new Map<string, number>();
  if (!g.day) return out;
  let h = completeToday(g, nodes);
  for (let d = 1; d <= PLANNER_HORIZON_DAYS; d++) {
    yield;
    // the same time of day tomorrow: the hour sets how much inspiration has come in to pay for lessons
    const now = nowMs(h);
    h = advance({ ...h, offsetMs: h.offsetMs + nextDayStartMs(now) + (now - dayStartMs(now)) - now }, nodes, model, drawOf);
    for (const id of h.day?.reviews ?? []) if (!out.has(id)) out.set(id, d);
    if (nodes.every((n) => h.sites[n.id] !== "built" || out.has(n.id))) return out;
    h = completeToday(h, nodes);
  }
  const rest = nextReviewDays(model, townState(model, h, latticeDay(nowMs(h))), h.day?.budget ?? TUNING.standardDayMin, [], S_MAX);
  for (const [i, d] of rest) if (!out.has(nodes[i].id)) out.set(nodes[i].id, PLANNER_HORIZON_DAYS + d);
  return out;
}

/** researchForecast run to the end at once (a replayed day takes one planner run). */
export function researchDays(g: GameState, nodes: Node[], model: Model, drawOf?: DrawOf): Map<string, number> {
  const it = researchForecast(g, nodes, model, drawOf);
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
