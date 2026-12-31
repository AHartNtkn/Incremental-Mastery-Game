// The grade of each skill's success from the time its own drops took (design.md "How speed is rated", "Where
// Good ends", "Blame and credit go to the right skill"; note 155), and the standard minutes of a skill's lesson and
// review, which prices are computed from (note 166; core/economy.ts).
//
// Time per skill: each drop owns the wall time since the drop before it (or since the problem appeared), so the
// time spent on a drop that is later undone, or on a refused try, is its own. A drop belongs to the skill whose
// step it is (interfaces/src/library/table.tsx `Step`); a drop that is nobody's step, and the time between the last
// drop and Done, are no skill's. An undo takes no time back: the undone drop keeps its time and the redo has its own.
//
// Par per skill is the Keystroke-Level Model's prediction of the posed problem's solution (note 155 §2): one standard
// drop for each of its drops that is that skill's step, and the prompt's reading for the problem's own skill. A time up
// to PACE_EASY times par is Easy, up to PACE_GOOD times par Good, and past that Hard: the multiples a skilled,
// error-free run stays within with probability 0.9 and 0.99 (game/tools/constants.py). A skill with no par is Good.

import type { Grade } from "./memory";
import type { BoardProblem } from "../../../interfaces/src/board/problem";
import type { BoardSet, ProblemSet } from "../../../interfaces/src/library/problems";
import { DONE_MINUTES, DROP_MINUTES, PACE_EASY, PACE_GOOD, TARGET, THINK_MINUTES } from "./constants.generated";

/** Minutes a skill took, and its par on the posed problem. */
export type Pace = { minutes: number; par: number };
export type Paces = Record<string, Pace>;
/** One drop of an attempt: the skill whose step it was, if any, and the milliseconds it took. */
export type TimedDrop = { skill?: string; ms: number };

const MS_PER_MINUTE = 60_000;

export function gradeOf(p: Pace | undefined): Grade {
  if (!p || !(p.par > 0)) return "good";
  if (p.minutes <= PACE_EASY * p.par) return "easy";
  return p.minutes <= PACE_GOOD * p.par ? "good" : "hard";
}

/** Minutes to read a line once. */
export const readMinutes = (text: string | undefined, wordsPerMinute: number) =>
  (text ?? "").split(/\s+/).filter(Boolean).length / wordsPerMinute;

/** Each skill's pace in one attempt at a problem of `skill`: its drops' time against its par, the solution's drops
 *  that are its steps (`solution`: each drop's skill) at the standard drop, and for `skill` the prompt's reading. */
export function pacesOf(drops: TimedDrop[], solution: (string | undefined)[], reading: number, skill: string): Paces {
  const out: Paces = {};
  const at = (s: string) => (out[s] ??= { minutes: 0, par: 0 });
  for (const d of drops) if (d.skill !== undefined) at(d.skill).minutes += d.ms / MS_PER_MINUTE;
  for (const s of solution) if (s !== undefined) at(s).par += DROP_MINUTES;
  at(skill).par += reading;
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

/** What a table problem's standard time is made of: its prompt, and its solution's drops with the line said at each. */
type Timed = { prompt?: string; solution: { say?: string }[] };

/** The standard minutes of a problem done on the board, from its first sight to pressing Answer. Writing a sign is the
 *  same act as a drag: decide, point, press, move, let go. Each square of its walk is one written sign, or one act of
 *  the mind where its row is kept in the head. An answer that stands on the board already is handed in with one drag of
 *  the clip; any other is written where it goes. A number is ringed with one tap. */
export function boardMinutes(p: BoardProblem, wordsPerMinute: number): number {
  const head = new Set(p.walk.rows.filter((r) => r.held).map((r) => r.id));
  const squares = p.walk.steps.flatMap((s) => s.open).reduce((a, [k]) => a + (head.has(k.replace(/\d+$/, "")) ? THINK_MINUTES : DROP_MINUTES), 0);
  return readMinutes(p.ask, wordsPerMinute) + squares + (p.walk.answer ? 1 : p.ring ? p.answer.split("|").length : p.answer.replaceAll("|", "").length) * DROP_MINUTES + DONE_MINUTES;
}

/** The expected minutes the typical player spends on a skill's lesson and on one review of it (note 166 §4), as the
 *  game runs them (ui/Card.tsx): the lesson is the worked example and the three problems that pass it; a review is one
 *  hard problem, and, as often as a due skill is forgotten, the walk through its solution. */
export function minutesOf(set: ProblemSet | BoardSet | { example: Timed; easy: Timed; medium: Timed; pool: Timed[] }, wordsPerMinute: number): { lesson: number; review: number } {
  type P = Timed | BoardProblem;
  const said = (p: P) => ("walk" in p ? p.walk.steps : p.solution).reduce((a, m) => a + readMinutes(m.say, wordsPerMinute), 0);
  const time = (p: P) => ("walk" in p ? boardMinutes(p, wordsPerMinute) : readMinutes(p.prompt, wordsPerMinute) + p.solution.length * DROP_MINUTES + DONE_MINUTES);
  const walk = (p: P) => time(p) + said(p);
  const pool: P[] = set.pool, mean = (f: (p: P) => number) => pool.reduce((a, p) => a + f(p), 0) / pool.length;
  return {
    lesson: walk(set.example) + time(set.easy) + time(set.medium) + mean(time),
    review: mean(time) + (1 - TARGET) * mean(walk),
  };
}
