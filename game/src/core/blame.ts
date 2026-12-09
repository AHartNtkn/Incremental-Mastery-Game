// Turn one judged attempt into per-unit outcomes for the memory model (design.md "Blame and credit go to the
// right skill"; interfaces/README.md "The interfaces"), from the end state the player reached
// (interfaces/src/library/item.ts `observed`): a skill with a wrong record in it failed, one whose player's
// records are all right succeeded, and a failed attempt with no wrong record fails the item's own skill. A record
// the player undid is not in the end state and observes nothing; base records observe nothing. Each skill is
// recorded under its node's memory unit. Paces are kept on a failed attempt too, so its right skills are graded
// by their own time (pace.ts).

import { observed, type SkillItem, type Verdict } from "../../../interfaces/src/library/item";
import type { Outcome } from "./game";
import type { Paces } from "./pace";

/** `unitOf`: the memory unit of a skill of the graph; undefined for a skill that is no node. */
export function outcomeOf(item: SkillItem, v: Verdict, unitOf: (skill: string) => string | undefined, pace?: Paces): Outcome {
  const units: Record<string, boolean> = {};
  for (const [s, ok] of Object.entries(observed(item, v))) {
    const u = unitOf(s);
    if (u !== undefined) units[u] = (units[u] ?? true) && ok;
  }
  const paces: Paces = {};
  for (const [s, p] of Object.entries(pace ?? {})) {
    const u = unitOf(s);
    if (u !== undefined) paces[u] = { minutes: (paces[u]?.minutes ?? 0) + p.minutes, par: (paces[u]?.par ?? 0) + p.par };
  }
  return { pass: v.ok, units, ...(pace ? { pace: paces } : {}) };
}
