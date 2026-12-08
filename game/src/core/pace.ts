// The grade of each scored success from the time its own skill took (decision 2026-12-01 "Lessons and
// reviews are graded by time against par"; the project lead 2026-11-24: "if the player is slow on a particular skill
// ... we can distribute blame across the different skill interfaces", and "tracking wasted or unproductive
// moves + time spent against mastery"; 2026-12-01).
//
// Time per skill (note 25 C7a, exclusive time): each kept commit owns the wall time since the commit before
// it was kept (the session's onset to its release), so refused tries and undos before it are its own. The
// first commit's time includes reading the prompt. The time between the last commit and Done is no skill's.
// An undo takes no time back: the undone commit keeps its time and the redo has its own, while par counts
// only the commits that stand, so needing an undo shows up as time.
//
// Par per skill comes from procedure/durations.py (item_par), written into the DAG as items[id].par: one
// commit of each unit's step priced by the subject's Keystroke-Level Model box at its fast end (a-, an
// expert's execution) and its slow end (a+, the careful run the game plans by), and the prompt's lines,
// added to the first commit's unit. A unit's par is its standing commits' sum.
// Bands (the project lead 2026-12-01: within a small multiple of par, or better, is easy; then medium and hard past
// that). Par is the fast end, the steps' own time. The small multiple is the box's own spread r = careful /
// fast: anywhere inside the box the skill was executed as a skilled user does, with no effort beyond one
// routine mental step per move, so it is Easy. Past it the time is extra effort. Times are compared on a log
// scale (note 25 C7a takes log time as the response), and the next band has the same width: up to r^2 times
// par is Good (medium), and past that is Hard.
// A failed item's right commits are graded the same way, by their own commits' time against their own par
// (design.md "Blame and credit go to the right skill": a quick, correct step counts for its skill, a slow one
// against it, even inside a failed problem). A unit with no commit, and every unit of an item with no par
// (the stub's), is Good.

import type { LogEntry } from "../../../interfaces/src/engine/types";
import type { Grade } from "./memory";

export type Par = { fast: number; careful: number };
export type ItemPar = Par & { read?: [number, number]; commit?: Record<string, [number, number]> };
/** Minutes a unit took, and the par of the same commits. */
export type Pace = { minutes: number } & Par;
export type Paces = Record<string, Pace>;

const MS_PER_MINUTE = 60_000;

export function gradeOf(p: Pace | undefined): Grade {
  if (!p || !(p.careful > 0)) return "good";
  if (p.minutes <= p.careful) return "easy";
  return p.minutes * p.fast <= p.careful * p.careful ? "good" : "hard";
}

/** Each unit's pace in one scored item, from its session log; none when the item has no par. */
export function pacesOf(log: LogEntry[], par: ItemPar | undefined): Paces | undefined {
  if (!par?.commit) return undefined;
  const out: Paces = {};
  const add = (u: string, ms: number, fast: number, careful: number) => {
    const p = (out[u] ??= { minutes: 0, fast: 0, careful: 0 });
    p.minutes += ms / MS_PER_MINUTE; p.fast += fast; p.careful += careful;
  };
  const standing: string[] = [];
  let first = true;
  for (const e of log) {
    if (e.unit === "glue") {
      if (e.step === "undo") standing.pop();
      continue;
    }
    if (!e.accepted) continue;
    add(e.unit, e.release - e.onset, 0, 0);
    if (first && par.read) add(e.unit, 0, par.read[0], par.read[1]);
    first = false;
    standing.push(e.unit);
  }
  for (const u of standing) {
    const c = par.commit[u];
    if (c) add(u, 0, c[0], c[1]);
  }
  return out;
}

/** Several items' paces as one, unit by unit: times and pars summed. */
export function sumPaces(ps: (Paces | undefined)[]): Paces | undefined {
  const xs = ps.filter((p): p is Paces => !!p);
  if (!xs.length) return undefined;
  const out: Paces = {};
  for (const p of xs)
    for (const [u, q] of Object.entries(p)) {
      const o = (out[u] ??= { minutes: 0, fast: 0, careful: 0 });
      o.minutes += q.minutes; o.fast += q.fast; o.careful += q.careful;
    }
  return out;
}
