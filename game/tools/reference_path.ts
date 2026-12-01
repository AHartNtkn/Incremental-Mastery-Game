// The reference path of note 88 §4, by note 90's Rule R: the planner simulator's class run.
//
//   npx tsx tools/reference_path.ts      (writes game/content/<subject>/reference.json for every subject with a DAG,
//                                          tools/subjects.ts)
//
// The member (note 90 §§1-2, as amended after review 1): a session at every daily return (note 11 δ₋ = 1),
// at the start of each lattice day, every task passed on its first attempt, playing the game's own loop:
// advance (which plans the day with planDay at assumedBudget and daySeed) and then completeToday, the
// all-pass follower the game's research forecast uses (collect the ripe inspiration, do the day's research,
// build the planned lessons while the store pays for them). The lesson's price in inspiration can hold a
// lesson back; a held member is slower, and the run keeps it as it is. It takes as many lessons a day as the
// plan holds (no cap: note 90 §1 as amended 2026-12-01). On a day with a lesson open and none planned it takes
// the offer's first lesson (note 90 §2 as amended); it refuses a day with a node unbuilt and the offer empty.
//
// The start day (note 90 §3): the planner reads the calendar through daySeed and the rotation phase, so
// the run plays every start residue modulo Q, the lcm of daySeed's period and every rotation period that
// occurs, and takes the envelope: each building at the latest return any start builds its j-th building,
// and the pointwise least m̄ and L.
//
// Nothing here is a chosen number. Every rule it applies is the game's function that implements it:
// normalize, Model, newGame, advance, completeToday, meanLessonMin, courseSchedule, rotationPeriod,
// daySeed, DAY_MS, amplifierDays. The clock is the run's: the time zone is UTC and each return is at a
// lattice day's start, so the lattice day is the calendar day (residual, note 90 §5).

process.env.TZ = "UTC";

import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import type { Catalog } from "../../interfaces/src/engine/session";
import { monumentNeeds } from "../src/content/monuments";
import { join } from "node:path";
import { subjects } from "./subjects";
import { Model } from "../src/core/planner";
import { courseSchedule, rotationPeriod } from "../src/core/course-schedule";
import { DAY_MS, advance, buy, canAfford, completeToday, daySeed, finishLesson, lessonChoices, meanLessonMin, newGame, success, type GameState } from "../src/core/game";
import { amplifierDays } from "../src/core/coins";
import { normalize, type DagFile, type Monument, type Node } from "../src/content/schema";
import type { ReferencePath } from "../src/core/coin-schedule";

export class Refusal extends Error {}

/** One start's run: the member's day-by-day record (note 90 §3, before the envelope). */
export type StartRun = {
  start: number;
  /** Node ids in the order built, and the return at which each was built. */
  order: string[];
  at: number[];
  budgets: number[];
  regimes: string[];
  /** Returns at which the planned lesson was held back by its price. */
  held: number[];
  /** Returns at which the plan had no lesson while one was open, so the member took the offer's first (note 90 §2). */
  more: number[];
  /** Rotation periods met on this run. */
  periods: number[];
  /** Per return j: mean amplifier over [j, j + 1) after that return's tasks, and L on arrival. */
  mbar: number[];
  L: number[];
};

/** Play the member from calendar day `start`, through the return after its last lesson, or through return
 *  `until` − 1 if that is later (so that every start is read on the same returns). */
export function runFrom(nodes: Node[], m: Model, subject: string, start: number, until = 0): StartRun {
  const realNow = Date.now;
  let clock = start * DAY_MS;
  Date.now = () => clock;
  try {
    let g: GameState = newGame(subject, meanLessonMin(nodes));
    const run: StartRun = { start, order: [], at: [], budgets: [], regimes: [], held: [], more: [], periods: [], mbar: [], L: [] };
    let end = Infinity;
    for (let j = 0; j < Math.max(end, until); j++) {
      clock = (start + j) * DAY_MS;
      const t = start + j;
      g = advance(g, nodes, m);
      const day = g.day!;
      const open = nodes.some((n) => g.sites[n.id] !== "built");
      const schedule = courseSchedule(m, day.budget);
      if (schedule.regime === "rotate" && !run.periods.includes(rotationPeriod(schedule))) run.periods.push(rotationPeriod(schedule));
      run.budgets.push(day.budget);
      run.regimes.push(schedule.regime);
      run.L.push(g.coins.L);
      const before = new Set(nodes.filter((n) => g.sites[n.id] === "built").map((n) => n.id));
      g = completeToday(g, nodes);
      // Note 90 §2 as amended 2026-12-01: a lesson is open and the day's plan held none (every ready lesson is longer
      // than the budget), so the member takes the offer's first lesson (game.ts lessonChoices), as a player who wants to
      // go on may: the least departure from the plan that still finishes the course.
      if (open && day.lessonSlots === 0) {
        const id = lessonChoices(g, nodes, m)[0];
        if (id === undefined) {
          const stuck = nodes.filter((n) => g.sites[n.id] !== "built").map((n) => n.id);
          throw new Refusal(`start ${start}, return ${j}: ${stuck.length} nodes are unbuilt but none is a ready lesson (game.ts lessonChoices is empty), e.g. ${stuck.slice(0, 5).join(", ")}`);
        }
        const n = nodes.find((x) => x.id === id)!;
        if (canAfford(g, n)) { g = finishLesson(buy(g, n), n, success(n), g.sites[id] !== "laid", nodes).g; run.more.push(j); }
      }
      const now = nodes.filter((n) => g.sites[n.id] === "built" && !before.has(n.id));
      if (open && !now.length) run.held.push(j);
      for (const n of now) { run.order.push(n.id); run.at.push(j); }
      const ids = nodes.filter((n) => g.sites[n.id] === "built");
      run.mbar.push(ids.length ? ids.reduce((s, n) => s + amplifierDays(g.mem, n.unit, t, t + 1), 0) / ids.length : 0);
      // The return after the last lesson is t_c + δ₋, the path's last (note 88 §4a).
      if (end === Infinity && !nodes.some((n) => g.sites[n.id] !== "built")) end = j + 2;
    }
    return run;
  } finally {
    Date.now = realNow;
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

/** A monument as the run reads it: its id, its puzzle's id, and the nodes whose buildings must stand before it
 *  opens (monumentNeeds of src/content/monuments.ts, from the town file and the subject's catalog). */
export type MonumentNeeds = { id: string; puzzle: string; needs: string[] };

/** One start's opening of a monument: the first return after the last node it needs is built (note 88 §4c), or
 *  return 0 when it needs none. */
export function openingOn(run: StartRun, needs: string[]): number {
  return needs.length ? 1 + Math.max(...needs.map((id) => {
    const k = run.order.indexOf(id);
    if (k < 0) throw new Refusal(`start ${run.start}: node ${id} is never built, so a monument that needs it never opens`);
    return run.at[k];
  })) : 0;
}

/** Note 90 Rule R: the envelope over every start residue modulo Q. Monuments open, on the envelope, at the
 *  latest opening over the starts (note 90 §3), and each holds its one puzzle (note 88 §4c). */
export function referencePath(dag: DagFile, monuments: MonumentNeeds[] = []): ReferenceOutput {
  for (const k of ["puzzles", "monuments", "capstone"]) if ((dag as Record<string, unknown>)[k] !== undefined)
    throw new Refusal(`the DAG declares ${k}; monuments and their puzzles are town content (game/content/<subject>/town/monuments.json, decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned")`);
  const nodes = normalize({ dag, catalog: null as never, items: {}, label: dag.subject });
  const m = new Model(nodes);
  const runs = new Map<number, StartRun>();
  const seed = seedPeriod(nodes.length + 1);
  let Q = seed;
  for (;;) {
    for (let s = 0; s < Q; s++) if (!runs.has(s)) runs.set(s, runFrom(nodes, m, dag.subject, s));
    const next = [...runs.values()].flatMap((r) => r.periods).reduce(lcm, seed);
    if (next === Q) break;
    Q = next;
  }
  // Read every start on the same returns: through the latest start's t_c + δ₋.
  const R = Math.max(...[...runs.values()].map((r) => r.mbar.length));
  const starts = [...runs.values()].filter((r) => r.start < Q).map((r) => (r.mbar.length < R ? runFrom(nodes, m, dag.subject, r.start, R) : r));
  const path: ReferencePath = {
    returns: Array.from({ length: R }, (_, j) => ({ mbar: Math.min(...starts.map((r) => r.mbar[j])), L: Math.min(...starts.map((r) => r.L[j])) })),
    buildings: nodes.map((_, j) => ({ id: String(j + 1), at: Math.max(...starts.map((r) => r.at[j])) })),
    monuments: monuments.map((mo) => ({ id: mo.id, opens: Math.max(...starts.map((r) => openingOn(r, mo.needs))) })),
    puzzles: monuments.map((mo) => ({ id: mo.puzzle, monument: mo.id })),
  };
  const rotationPeriods = [...new Set(starts.flatMap((r) => r.periods))].sort((a, b) => a - b);
  return {
    about: "Written by `python3 procedure/pipeline.py run game reference-path` (game/tools/reference_path.ts, note 90 Rule R); do not edit. `path` is the ReferencePath of game/src/core/coin-schedule.ts: the envelope over every start residue of the fastest member playing the game's loop (each building at the latest return any start builds its j-th, the least m̄ and L at each return); buildings carry their order of building as ids. `starts` are the per-start runs it is taken over.",
    subject: dag.subject, Q, seedPeriod: seed, rotationPeriods, path, starts,
  };
}

/** Every subject with a DAG: its reference path, with the monuments its town/monuments.json declares. */
async function main() {
  // normalize warns about items with no module yet; that is the game's concern, not the path's.
  console.warn = () => {};
  for (const { subject, dag, dir, module } of subjects()) {
    try {
      const d = JSON.parse(readFileSync(dag, "utf8")) as DagFile;
      const monumentsFile = join(dir, "town", "monuments.json");
      const declared = existsSync(monumentsFile) ? (JSON.parse(readFileSync(monumentsFile, "utf8")) as Monument[]) : [];
      let monuments: MonumentNeeds[] = [];
      if (declared.length) {
        if (!module) throw new Refusal(`its town declares monuments, but it has no item module (interfaces/src/${subject}/index.ts) whose catalog says which units their puzzles' moves use`);
        const { CATALOG } = (await import(module)) as { CATALOG: Catalog<any> };
        const nodes = normalize({ dag: d, catalog: CATALOG, items: {}, label: subject });
        try {
          monuments = declared.map((m) => ({ id: m.id, puzzle: m.puzzle.id, needs: monumentNeeds(m, CATALOG, nodes) }));
        } catch (e) { throw new Refusal((e as Error).message); }
      }
      const out = referencePath(d, monuments);
      mkdirSync(dir, { recursive: true });
      writeFileSync(join(dir, "reference.json"), JSON.stringify(out, null, 1) + "\n");
    } catch (e) {
      if (e instanceof Refusal) { console.error(`${subject}: refused: ${e.message}`); process.exit(1); }
      throw e;
    }
  }
}

if (process.argv[1] && process.argv[1].endsWith("reference_path.ts")) main();
