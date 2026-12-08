// Turn one scored attempt into per-unit outcomes for the memory model (the decisions log (removed 2026-12-08; see git history) 2026-11-24, "blame is
// attributed per skill through the call tree"; note 25 C7b), following the end state (decision 2026-12-01
// "Items are playgrounds, not replays of one stored method", rule 5; the project lead's words (file removed 2026-12-07; see git history)
// §1 and §5: "The student should not be docked for making a wrong step", and "a failed end state is blamed on
// the components that produced it"):
// - a passed attempt observes success on the node's own unit and on every unit its standing right acts
//   executed (their units and compact holes). K(node) is what the gate problem exercises; a drawn problem
//   that skips a case (no lend, no zero place) never executes that case's units, and under note 42's
//   channel a vote's pass probability does not depend on a unit it does not execute, so the pass observes
//   nothing about them (note 133). An attempt with no standing commits (a stub) credits K(node);
// - a failed attempt observes failure on the units the end state names (the item's `judge`): `faulty`, the
//   units of wrong acts the standing answer attempts were made from, and `missing`, the units every stored
//   method needs that no standing step or right act shows. A standing right act observes its unit's success.
//   A wrong act that was undone, or that the answer was not made from, observes nothing. When the end state
//   names nothing, the node's own unit fails.
// An item without `judge` (the stub's) falls back to its standing commits: a standing wrong
// commit fails its unit. An entry the session marks `unscored` observes nothing.

import type { LogEntry, UnitId } from "../../../interfaces/src/engine/types";
import { keptCommits } from "../../../interfaces/src/engine/correction";
import type { Outcome } from "./game";
import type { Node } from "../content/schema";
import type { Paces } from "./pace";

export type EndState = { faulty: UnitId[]; missing: UnitId[] };

export function outcomeOf(node: Node, pass: boolean, log: LogEntry[], pace?: Paces, end?: EndState): Outcome {
  const units: Record<string, boolean> = {};
  if (pass) {
    const done = keptCommits(log).filter((e) => !e.unscored && (e.right ?? e.verdict.ok)).flatMap((e) => [e.unit, ...(e.holes ?? [])]);
    for (const u of done.length ? done : node.components) if (node.components.includes(u)) units[u] = true;
    units[node.unit] = true;
    return { pass, units, ...(pace ? { pace } : {}) };
  }
  const mark = (u: string, ok: boolean) => {
    if (node.components.includes(u)) units[u] = (units[u] ?? true) && ok;
  };
  // A commit also executes the units of its compact holes (a times-table fact inside a column digit): they
  // share the commit's outcome.
  for (const e of keptCommits(log)) {
    if (e.unscored) continue;
    const right = e.right ?? e.verdict.ok;
    if (right || !end) for (const u of [e.unit, ...(e.holes ?? [])]) mark(u, right);
  }
  for (const u of end ? [...end.faulty, ...end.missing] : []) mark(u, false);
  if (!Object.values(units).some((ok) => !ok)) units[node.unit] = false;
  return { pass, units };
}
