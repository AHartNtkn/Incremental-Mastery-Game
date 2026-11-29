// The reference path of note 88 §4, by note 90's Rule R: the planner simulator's class run.
//
//   npx tsx tools/reference_path.ts <dag.json>      (writes the path as JSON on stdout)
//
// The member (note 90 §§1-2): a session at every daily return (note 11 δ₋ = 1), every task passed on its
// first attempt (the all-pass path: applyDay with rng = () => 0, as nextReviewDays uses), the day planned
// by the game's own planDay at the budget the game gives it (assumedBudget over its own study record) and
// the game's seed for that day (daySeed). Its pace must be note 11's λ₊ = 1 lesson a day: the run refuses
// any day with a lesson open whose plan does not hold exactly one lesson.
//
// The start day (note 90 §3): the planner reads the calendar through daySeed and the rotation phase, so
// the run plays every start residue modulo Q, the lcm of daySeed's period and every rotation period that
// occurs, and takes the pointwise lower envelope of m̄ and L over the starts (note 85's envelope).
//
// Nothing here is a chosen number. Every rule it applies is the game's function that implements it:
// normalize, Model, planDay, applyDay, courseSchedule, rotationPeriod, assumedBudget, daySeed, dayKey,
// latticeMs, newCoins, collectKnowledge, startKnowledge, amplifierDays.

import { readFileSync } from "node:fs";
import { Model, SimState, applyDay, frontier, planDay, type Action } from "../src/core/planner";
import { courseSchedule, rotationPeriod } from "../src/core/course-schedule";
import { assumedBudget, dayKey, daySeed, latticeMs, type GameState } from "../src/core/game";
import { amplifierDays, collectKnowledge, newCoins, startKnowledge, type Coins } from "../src/core/coins";
import type { Memory } from "../src/core/memory";
import { normalize, type DagFile, type Node } from "../src/content/schema";
import type { ReferencePath } from "../src/core/coin-schedule";

export class Refusal extends Error {}

/** One start's run: the member's day-by-day record (note 90 §3, before the envelope). */
export type StartRun = {
  start: number;
  /** Node ids in the order built: order[j] is built at return j. */
  order: string[];
  budgets: number[];
  regimes: string[];
  /** Rotation periods met on this run. */
  periods: number[];
  /** Per return j = 0..N: mean amplifier over [j, j + 1) after that return's tasks, and L on arrival. */
  mbar: number[];
  L: number[];
};

const memoryOf = (m: Model, st: SimState): Memory => {
  const mem: Memory = {};
  m.units.forEach((u, k) => { if (st.learned[k]) mem[u] = { s: st.s[k], last: st.last[k] }; });
  return mem;
};

/** Play the member from calendar day `start` through t_c + δ₋ (note 90 §§1-2). */
export function runFrom(nodes: Node[], m: Model, start: number): StartRun {
  const st = SimState.from(m, {}, start);
  const minutes: Record<string, number> = {};
  const built = new Set<string>();
  let coins: Coins = newCoins(start);
  const run: StartRun = { start, order: [], budgets: [], regimes: [], periods: [], mbar: [], L: [] };
  for (let j = 0; ; j++) {
    const t = start + j;
    const key = dayKey(latticeMs(t));
    const open = frontier(m, st).length > 0;
    const budget = assumedBudget({ minutes } as GameState, key);
    const schedule = courseSchedule(m, budget);
    if (schedule.regime === "rotate" && !run.periods.includes(rotationPeriod(schedule))) run.periods.push(rotationPeriod(schedule));
    const plan = planDay(m, st, budget, daySeed(t));
    const lessons = plan.actions.filter((a) => a.kind === "lesson");
    if (open && lessons.length !== 1)
      throw new Refusal(`start ${start}, day ${j}: a lesson is open but the plan at the game's budget ${budget} min (regime ${schedule.regime}) holds ${lessons.length} lessons, not note 11's λ₊ = 1 (note 90 §2)`);
    run.budgets.push(budget);
    run.regimes.push(schedule.regime);
    // L on arrival, before the return's tasks (note 90 §3), then the knowledge the tasks collect, as the game does.
    run.L.push(coins.L);
    const before = memoryOf(m, st);
    const practised = new Set<string>();
    const own = new Set(lessons.map((a) => nodes[a.node].unit));
    for (const a of plan.actions as Action[])
      for (const u of nodes[a.node].components) if (!own.has(u) && before[u] && before[u].last <= t) practised.add(u);
    coins = collectKnowledge(coins, before, nodes, (id) => built.has(id), practised, t + 1);
    applyDay(m, st, plan.actions, () => 0);
    for (const a of lessons) {
      const n = nodes[a.node];
      if (st.learned[m.own[a.node]] !== 1) throw new Refusal(`start ${start}, day ${j}: lesson ${n.id} did not pass on the all-pass path`);
      built.add(n.id);
      run.order.push(n.id);
      coins = startKnowledge(coins, n.id, t + 1);
    }
    minutes[key] = lessons.reduce((s, a) => s + m.lessonMin[a.node], 0);
    // m̄ over [t, t + 1) on the memory after the return's tasks.
    const mem = memoryOf(m, st);
    const ids = nodes.filter((n) => built.has(n.id));
    run.mbar.push(ids.reduce((s, n) => s + amplifierDays(mem, n.unit, t, t + 1), 0) / ids.length);
    // The return after the last lesson is t_c + δ₋, the path's last (note 88 §4a).
    if (!open) return run;
  }
}

const gcd = (a: number, b: number): number => (b === 0 ? a : gcd(b, a % b));
const lcm = (a: number, b: number) => (a / gcd(a, b)) * b;

/** daySeed's least period p in whole days, checked over [0, 2p + span), the days a run reads from a start residue
 *  (note 90 §3; that it holds for every calendar day is daySeed's closed form, a residual). */
export function seedPeriod(span: number): number {
  for (let p = 1; ; p++) {
    let ok = true;
    for (let t = 0; ok && t < 2 * p + span; t++) ok = daySeed(t + p) === daySeed(t);
    if (ok) return p;
  }
}

export type ReferenceOutput = { about: string; subject: string; Q: number; seedPeriod: number; rotationPeriods: number[]; path: ReferencePath; starts: StartRun[] };

/** Note 90 Rule R: the envelope over every start residue modulo Q. */
export function referencePath(dag: DagFile): ReferenceOutput {
  for (const k of ["puzzles", "monuments", "capstone"]) if ((dag as Record<string, unknown>)[k] !== undefined)
    throw new Refusal(`the DAG declares ${k}, but the content contract does not say which units a puzzle uses, so its opening cannot be read (note 90 §3)`);
  const nodes = normalize({ dag, catalog: null as never, items: {}, label: dag.subject });
  const m = new Model(nodes);
  const runs = new Map<number, StartRun>();
  const seed = seedPeriod(nodes.length + 1);
  let Q = seed;
  for (;;) {
    for (let s = 0; s < Q; s++) if (!runs.has(s)) runs.set(s, runFrom(nodes, m, s));
    const next = [...runs.values()].flatMap((r) => r.periods).reduce(lcm, seed);
    if (next === Q) break;
    Q = next;
  }
  const starts = [...runs.values()].filter((r) => r.start < Q);
  const R = starts[0].mbar.length;
  if (starts.some((r) => r.mbar.length !== R)) throw new Refusal("the starts do not finish on the same return");
  const path: ReferencePath = {
    returns: Array.from({ length: R }, (_, j) => ({ mbar: Math.min(...starts.map((r) => r.mbar[j])), L: Math.min(...starts.map((r) => r.L[j])) })),
    buildings: Array.from({ length: R - 1 }, (_, j) => ({ id: String(j + 1), at: j })),
    monuments: [],
    puzzles: [],
  };
  const rotationPeriods = [...new Set(starts.flatMap((r) => r.periods))].sort((a, b) => a - b);
  return {
    about: "Written by `python3 procedure/pipeline.py run game reference-path` (game/tools/reference_path.ts, note 90 Rule R); do not edit. `path` is the ReferencePath of game/src/core/coin-schedule.ts: the pointwise lower envelope over every start residue of the fastest member following the planner; buildings carry their order of building as ids. `starts` are the per-start runs it is taken over.",
    subject: dag.subject, Q, seedPeriod: seed, rotationPeriods, path, starts,
  };
}

if (process.argv[1] && process.argv[1].endsWith("reference_path.ts")) {
  const file = process.argv[2];
  if (!file) { console.error("usage: npx tsx tools/reference_path.ts <dag.json>"); process.exit(2); }
  // normalize warns about items with no module yet; that is the game's concern, not the path's.
  console.warn = () => {};
  try {
    process.stdout.write(JSON.stringify(referencePath(JSON.parse(readFileSync(file, "utf8")) as DagFile), null, 1) + "\n");
  } catch (e) {
    if (e instanceof Refusal) { console.error(`refused: ${e.message}`); process.exit(1); }
    throw e;
  }
}
