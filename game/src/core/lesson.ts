// The lesson's pass rule and its scored items (docs/theory/archive/42-pass-rules-answer.md, Q1–Q2).
//
// Target: the new unit is encoded, the state FSRS-6's first interval assumes
// (theory/154 §2: under K3 no release threshold of ours is left to set).
//
// Profile (design.md's locked mastery section): a worked example and
// practice, then scored whole items: two, and a third only if the two
// disagree; the verdict is the majority. If a scored item passes a player
// without the skill with probability at most g and fails one with it with
// probability at most s, the two conditional errors are at most 3e^2 - 2e^3
// for e = g and e = s (note 42 Q2).
//
// Each scored item gives one vote for the new unit: the unit's outcome in
// the item's end state (blame.ts; decision 2026-12-01 "Items are
// playgrounds, not replays of one stored method", rule 5), so a wrong act
// the player undid or abandoned does not vote. A unit the end state does
// not observe votes with the whole item's verdict.

import type { Node } from "../content/schema";
import type { Outcome } from "./game";
import { sumPaces } from "./pace";
import { LESSON_AGREEING_SCORED as AGREE, MAX_SCORED } from "./constants.generated";

// MAX_SCORED = 2a - 1 is derived by the game-constants stage.
export { MAX_SCORED };

export function voteOf(node: Node, out: Outcome): boolean {
  return out.units[node.unit] ?? out.pass;
}

/** "pass" | "fail" once decided, "more" while another scored item is needed. */
export function lessonVerdict(votes: boolean[]): "pass" | "fail" | "more" {
  const yes = votes.filter(Boolean).length, no = votes.length - yes;
  if (yes >= AGREE) return "pass";
  if (no >= AGREE) return "fail";
  return "more";
}

/** One memory update per unit for the whole lesson (all items share one timestamp): a unit fails if it failed on any item. */
export function mergeOutcomes(pass: boolean, outs: Outcome[]): Outcome {
  const units: Record<string, boolean> = {};
  for (const o of outs) for (const [u, ok] of Object.entries(o.units)) units[u] = (units[u] ?? true) && ok;
  const pace = sumPaces(outs.map((o) => o.pace));
  return { pass, units, ...(pace ? { pace } : {}) };
}
