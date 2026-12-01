// The lesson's pass rule and its scored items (docs/theory/archive/42-pass-rules-resolution.md, Q1–Q2).
//
// Target: the new unit's first spaced use. A unit is released when its
// retrieval at the first nominal interval S0 has probability at least
// p* = C_P / (C_P + C_F); the declared cost ratio of nine to one gives 0.9,
// which an encoded unit at S0 meets exactly (recall(S0, S0) = 0.9).
//
// Profile: a worked example, one whole practice item with feedback, then
// scored whole items: two, and a third only if the two disagree; the
// verdict is the majority. With declared channel errors g, s <= 0.10 both
// conditional errors are at most 3e^2 - 2e^3 <= 0.028, with at most four
// whole items including practice (mean 3 to 3.18).
//
// Each scored item gives one vote for the new unit: the unit's outcome in
// the item's end state (blame.ts; decision 2026-12-01 "Items are
// playgrounds, not replays of one stored method", rule 5), so a wrong act
// the player undid or abandoned does not vote. A unit the end state does
// not observe votes with the whole item's verdict.

import type { Node } from "../content/schema";
import type { Outcome } from "./game";
import { sumPaces } from "./pace";
import { LESSON_AGREEING_SCORED as AGREE, MAX_SCORED, P_STAR } from "./constants.generated";

// P_STAR = C_P / (C_P + C_F) and MAX_SCORED = 2a - 1 are derived by the game-constants stage.
export { MAX_SCORED, P_STAR };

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
