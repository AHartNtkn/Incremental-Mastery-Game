// The grade of a scored success from its time (decision 2026-12-01 "Lessons and reviews are graded by time
// against par"; Anthony 2026-11-24 "tracking wasted or unproductive moves + time spent against mastery" and
// 2026-12-01).
//
// A scored item's time is the wall time from when it is shown to its submission. An undo or a refused try
// takes nothing back, so needing one shows up as time. Its par is two numbers from procedure/durations.py,
// written per item into the DAG (items[id].par), both the item's shortest correct run priced by the
// Keystroke-Level Model box of the subject's durations.json:
//   fast     every feature at its fast end (a-): an expert's execution, one quick mental step per move;
//   careful  every feature at its slow end (a+): the careful correct run the game plans lessons by
//            (decision 2026-12-01 "Lessons are priced at a careful correct run, not the worst case").
// Inside the box the player executed as a skilled user does, so the grade is FSRS's Good. At or under its
// fast end it is Easy. Past its slow end the player needed more than the box allows a skilled user, and the
// grade is Hard. A failed item has no pace: par prices a complete correct run, so its right commits are
// Good. An item with no par (a placeholder or the stub) grades Good.

import type { Grade } from "./memory";

export type Par = { fast: number; careful: number };
/** Minutes taken and the par of the same items (sums over a lesson's passed scored items). */
export type Pace = { minutes: number } & Par;

export function gradeOf(p: Pace | undefined): Grade {
  if (!p || !(p.careful > 0)) return "good";
  if (p.minutes <= p.fast) return "easy";
  return p.minutes <= p.careful ? "good" : "hard";
}

/** The pace of one passed item, or none when it failed or has no par. */
export const paceOf = (pass: boolean, minutes: number | undefined, par: Par | undefined): Pace | undefined =>
  pass && par && minutes !== undefined ? { minutes, ...par } : undefined;

/** Several items' paces as one: their times and their pars summed. */
export function sumPaces(ps: (Pace | undefined)[]): Pace | undefined {
  const xs = ps.filter((p): p is Pace => !!p);
  if (!xs.length) return undefined;
  return xs.reduce((a, b) => ({ minutes: a.minutes + b.minutes, fast: a.fast + b.fast, careful: a.careful + b.careful }));
}
