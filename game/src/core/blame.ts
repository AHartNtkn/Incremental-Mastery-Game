// Turn one scored attempt into per-unit outcomes for the memory model (design.md "Blame and credit go to the
// right skill"; interfaces/README.md "The interfaces"), following the end state the player reached:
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
// commit fails its unit. An entry the session marks `unscored` observes nothing. Paces are kept on a
// failed attempt too, so its right steps are graded by their own time (pace.ts).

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
  return { pass, units, ...(pace ? { pace } : {}) };
}
