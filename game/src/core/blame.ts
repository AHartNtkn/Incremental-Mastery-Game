// Turn one attempt into per-unit outcomes for the memory model (design.md "Blame and credit go to the right skill").
// Only the submitted table is judged, never a step. An attempt that doesn't pass fails the problem's own skill and
// says nothing of the others. One that passes counts for its own skill and for every other skill the problem's solution
// takes that the player's standing drops took too, each graded by its own time (pace.ts). A skill the solution doesn't
// take has no expected time, so nothing is read from it. Each skill is recorded under its node's memory unit.

import type { Outcome } from "./game";
import type { Paces } from "./pace";

/** `took`: the skills of the drops that stand in the submitted table. `unitOf`: the memory unit of a skill of the graph;
 *  undefined for a skill that is no node. */
export function outcomeOf(skill: string, pass: boolean, took: string[], paces: Paces, unitOf: (skill: string) => string | undefined): Outcome {
  const units: Record<string, boolean> = {}, pace: Paces = {};
  const seen = new Set([skill, ...(pass ? took.filter((s) => paces[s]?.par > 0) : [])]);
  for (const s of seen) {
    const u = unitOf(s);
    if (u === undefined) continue;
    units[u] = pass;
    if (paces[s]) pace[u] = { minutes: (pace[u]?.minutes ?? 0) + paces[s].minutes, par: (pace[u]?.par ?? 0) + paces[s].par };
  }
  return { pass, units, pace };
}
