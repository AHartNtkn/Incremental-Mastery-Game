// The grade of each step's success from the time its own skill took (design.md "How speed is rated", "Where
// Good ends", "Blame and credit go to the right skill"; note 155).
//
// Time per skill: each kept commit owns the wall time since the commit before it was kept (the session's onset
// to its release), so refused tries and undos before it are its own. The first commit's time includes reading
// the prompt. The time between the last commit and Done is no skill's. An undo takes no time back: the undone
// commit keeps its time and the redo has its own, while par counts only the commits that stand.
//
// Par per skill is the Keystroke-Level Model's prediction of one commit of its step (note 155 §2), written into
// the DAG as items[id].par by procedure/durations.py; the prompt's reading is added to the first commit's unit.
// A unit's par is its standing commits' sum. A time up to PACE_EASY times par is Easy, up to PACE_GOOD times par
// Good, and past that Hard: the multiples a skilled, error-free run stays within with probability 0.9 and 0.99
// (game/tools/constants.py). A failed item's right commits are graded the same way. A unit with no commit, and
// every unit of an item with no par, is Good.

import type { LogEntry } from "../../../interfaces/src/engine/types";
import type { Grade } from "./memory";
import { PACE_EASY, PACE_GOOD } from "./constants.generated";

/** An item's par in minutes: the prompt's reading, and one commit of each unit's step. */
export type ItemPar = { read?: number; commit?: Record<string, number> };
/** Minutes a unit took, and the par of the same commits. */
export type Pace = { minutes: number; par: number };
export type Paces = Record<string, Pace>;

const MS_PER_MINUTE = 60_000;

export function gradeOf(p: Pace | undefined): Grade {
  if (!p || !(p.par > 0)) return "good";
  if (p.minutes <= PACE_EASY * p.par) return "easy";
  return p.minutes <= PACE_GOOD * p.par ? "good" : "hard";
}

/** Each unit's pace in one scored item, from its session log; none when the item has no par. */
export function pacesOf(log: LogEntry[], par: ItemPar | undefined): Paces | undefined {
  if (!par?.commit) return undefined;
  const out: Paces = {};
  const add = (u: string, ms: number, par: number) => {
    const p = (out[u] ??= { minutes: 0, par: 0 });
    p.minutes += ms / MS_PER_MINUTE; p.par += par;
  };
  const standing: string[] = [];
  let first = true;
  for (const e of log) {
    if (e.unit === "glue") {
      if (e.step === "undo") standing.pop();
      continue;
    }
    if (!e.accepted) continue;
    add(e.unit, e.release - e.onset, 0);
    if (first && par.read) add(e.unit, 0, par.read);
    first = false;
    standing.push(e.unit);
  }
  for (const u of standing) {
    const c = par.commit[u];
    if (c) add(u, 0, c);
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
      const o = (out[u] ??= { minutes: 0, par: 0 });
      o.minutes += q.minutes; o.par += q.par;
    }
  return out;
}
