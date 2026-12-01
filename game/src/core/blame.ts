// Turn one scored attempt into per-unit outcomes for the memory model
// (decisions.md 2026-11-24, "blame is attributed per skill through the call
// tree"). A provisional rule, noted in game/README.md until the engine
// question (theory/23 C7, theory/25's joint per-unit update) is built:
// - a passed gate observes success on every unit of K(node): by containment
//   every one of them was executed on the route;
// - a failed gate observes failure on each unit that committed a wrong move,
//   success on units whose commits were all right, and failure on the node's
//   own unit if no unit took the blame; units with no commit are unobserved;
// - an entry the session marks `unscored` (an act after a wrong commit whose
//   inputs fall outside its production's bounds) observes nothing. Acts after
//   a wrong commit that are in bounds arrive already graded on their actual
//   inputs (decision 2026-11-26 "Column digits are committed at their chart
//   cell; acts after a wrong commit are graded on their actual inputs", note
//   79 §2.2), so their mark `right` is used as it is.

import type { LogEntry } from "../../../interfaces/src/engine/types";
import type { Outcome } from "./game";
import type { Node } from "../content/schema";
import type { Paces } from "./pace";

export function outcomeOf(node: Node, pass: boolean, log: LogEntry[], pace?: Paces): Outcome {
  const units: Record<string, boolean> = {};
  if (pass) {
    for (const u of node.components) units[u] = true;
    return { pass, units, ...(pace ? { pace } : {}) };
  }
  // `unscored` and `right` are set by the session (note 79 §2.2); glue entries carry neither.
  const commits = log.filter((e) => e.accepted && e.unit !== "glue" && !e.unscored);
  // A commit also executes the units of its compact holes (a times-table fact inside a column
  // digit): they share the commit's outcome.
  for (const e of commits)
    for (const u of [e.unit, ...(e.holes ?? [])]) {
      if (!node.components.includes(u)) continue;
      units[u] = (units[u] ?? true) && (e.right ?? e.verdict.ok);
    }
  if (!Object.values(units).some((ok) => !ok)) units[node.unit] = false;
  return { pass, units };
}
