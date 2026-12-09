// The grade of each skill's success from the time its own drops took (design.md "How speed is rated", "Where
// Good ends", "Blame and credit go to the right skill"; note 155).
//
// Time per skill: each drop owns the wall time since the drop before it (or since the problem appeared), so the
// time spent on a drop that is later undone, or on a refused try, is its own. A drop belongs to the skill whose
// component it was made in (interfaces/src/library/item.ts skillOf). The time between the last drop and Done is
// no skill's. An undo takes no time back: the undone drop keeps its time and the redo has its own.
//
// Par per skill is the Keystroke-Level Model's prediction of the posed problem's worked example (note 155 §2):
// one standard drop time (procedure/durations.py item_par) for each drop of its script made in that skill's
// component, and the prompt's reading for the item's own skill. A time up to PACE_EASY times par is Easy, up to
// PACE_GOOD times par Good, and past that Hard: the multiples a skilled, error-free run stays within with
// probability 0.9 and 0.99 (game/tools/constants.py). A failed attempt's skills are graded the same way. A skill
// with no par, and every skill of an item with no par, is Good.

import type { Grade } from "./memory";
import { PACE_EASY, PACE_GOOD } from "./constants.generated";

/** An item's par in minutes: the prompt's reading, and one drop. */
export type ItemPar = { read: number; drop: number };
/** Minutes a skill took, and its par on the posed problem. */
export type Pace = { minutes: number; par: number };
export type Paces = Record<string, Pace>;
/** One drop of an attempt: the skill it was made in, and the milliseconds it took. */
export type TimedDrop = { skill: string; ms: number };

const MS_PER_MINUTE = 60_000;

export function gradeOf(p: Pace | undefined): Grade {
  if (!p || !(p.par > 0)) return "good";
  if (p.minutes <= PACE_EASY * p.par) return "easy";
  return p.minutes <= PACE_GOOD * p.par ? "good" : "hard";
}

/** Each skill's pace in one attempt at item `skill`'s problem: its drops' time against its par, the worked
 *  example's drops made in it (`script`, per skill) at the item's drop time; none when the item has no par. */
export function pacesOf(drops: TimedDrop[], par: ItemPar | undefined, script: Record<string, number>, skill: string): Paces | undefined {
  if (!par) return undefined;
  const out: Paces = {};
  const at = (s: string) => (out[s] ??= { minutes: 0, par: 0 });
  for (const d of drops) at(d.skill).minutes += d.ms / MS_PER_MINUTE;
  for (const [s, n] of Object.entries(script)) at(s).par += n * par.drop;
  at(skill).par += par.read;
  return out;
}

/** Several attempts' paces as one, skill by skill: times and pars summed. */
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
