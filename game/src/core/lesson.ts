// The lesson (docs/design.md "Mastery learning"): after the worked example come an easy, a medium and a hard problem.
// Getting any of them wrong doesn't fail the lesson. Three right pass it. Any wrong brings LESSON_MORE more hard
// problems, which must all be right: a wrong one ends the lesson for the day.

import type { Exposure } from "./memory";
import type { Outcome } from "./game";
import { sumPaces } from "./pace";
import { LESSON_MORE } from "./constants.generated";

export type Level = "easy" | "medium" | "hard";
export const FIRST: readonly Level[] = ["easy", "medium", "hard"];

/** What follows these results, in order: the level of the next problem, or the lesson's end. */
export function lessonNext(results: readonly boolean[]): Level | "pass" | "fail" {
  if (results.length < FIRST.length) return FIRST[results.length];
  const more = results.slice(FIRST.length);
  if (more.includes(false)) return "fail";
  return more.length < LESSON_MORE && results.includes(false) ? "hard" : "pass";
}

/** Whether the problem posed after these results is one of the more hard ones, posed without help. */
export const isMore = (results: readonly boolean[]) => results.length >= FIRST.length;

/** One memory update per unit for the whole lesson (all its problems share one timestamp): a unit fails if it failed on
 *  any problem. `hard`: how each hard problem went, in order; `taught`: whether the worked example was walked. */
export function lessonOutcome(pass: boolean, outs: Outcome[], hard: Exposure[], taught: boolean): Outcome {
  const units: Record<string, boolean> = {};
  for (const o of outs) for (const [u, ok] of Object.entries(o.units)) units[u] = (units[u] ?? true) && ok;
  const pace = sumPaces(outs.map((o) => o.pace));
  return { pass, units, ...(pace ? { pace } : {}), items: hard, taught };
}
