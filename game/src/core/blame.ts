// Turn one scored attempt into per-unit outcomes for the memory model
// (decisions.md 2026-11-24, "blame is attributed per skill through the call
// tree"). A provisional rule, noted in game/README.md until the engine
// question (theory/23 C7, theory/25's joint per-unit update) is built:
// - a passed gate observes success on every unit of K(node): by containment
//   every one of them was executed on the route;
// - a failed gate observes failure on each unit that committed a wrong move,
//   success on units whose commits were all right, and failure on the node's
//   own unit if no unit took the blame; units with no commit are unobserved.

import type { LogEntry } from "../../../interfaces/src/engine/types";
import type { Outcome } from "./game";
import type { Node } from "../content/schema";

export function outcomeOf(node: Node, pass: boolean, log: LogEntry[]): Outcome {
  const units: Record<string, boolean> = {};
  if (pass) {
    for (const u of node.components) units[u] = true;
    return { pass, units };
  }
  const commits = log.filter((e) => e.accepted && e.unit !== "glue");
  // A commit also executes the units of its compact holes (a times-table fact inside a column
  // digit): they share the commit's outcome.
  for (const e of commits)
    for (const u of [e.unit, ...(e.holes ?? [])]) {
      if (!node.components.includes(u)) continue;
      units[u] = (units[u] ?? true) && e.verdict.ok;
    }
  if (!Object.values(units).some((ok) => !ok)) units[node.unit] = false;
  return { pass, units };
}
