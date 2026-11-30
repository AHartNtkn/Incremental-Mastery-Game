// When a monument opens, derived from its puzzle (note 76 §4 items 5 and 6; note 88 §4c; decision 2026-11-30
// "A monument opens when the units its puzzle's moves use are learned"). The puzzle's move set is the chosen
// input; the units it uses are the units that own those moves in the subject's catalog (each MoveSpec's unit),
// and a unit is learned when the lesson that introduces it is passed, that is when the building of the node
// whose new unit it is stands (note 88 §4a: a passed lesson is a mastered unit). A unit of the catalog's base
// modules is known before the course. Nothing here is typed per monument: it is read from the catalog and the DAG.

import type { Catalog } from "../../../interfaces/src/engine/session";
import type { Monument, Node } from "./schema";
import { DAY_MS, latticeDay, type Event } from "../core/game";

/** The units a puzzle's moves use: the owning unit of each move kind in the catalog. Refuses an unknown kind. */
export function puzzleUnits(m: Monument, catalog: Catalog<any>): string[] {
  if (!m.puzzle.moves.length) throw new Error(`monument ${m.id}: its puzzle ${m.puzzle.id} declares no moves`);
  return [...new Set(m.puzzle.moves.map((kind) => {
    const spec = catalog.specs.get(kind);
    if (!spec) throw new Error(`monument ${m.id}: move ${kind} of puzzle ${m.puzzle.id} is not in the subject's catalog`);
    return spec.unit;
  }))].sort();
}

/** The nodes whose buildings must stand before the monument opens: for each unit its puzzle uses, the node that
 *  introduces it. A base unit needs none. Refuses a unit that no node introduces and no base module owns. */
export function monumentNeeds(m: Monument, catalog: Catalog<any>, nodes: Node[]): string[] {
  const base = new Set(catalog.base.map((b) => b.unit));
  const introducedBy = new Map(nodes.map((n) => [n.unit, n.id]));
  const needs = new Set<string>();
  for (const u of puzzleUnits(m, catalog)) {
    if (introducedBy.has(u)) needs.add(introducedBy.get(u)!);
    else if (!base.has(u)) throw new Error(`monument ${m.id}: unit ${u} of puzzle ${m.puzzle.id} is introduced by no node of the DAG and is not a base unit`);
  }
  return [...needs].sort();
}

/** The lattice day on which each node's building first stood: the day of its first passed lesson, from the
 *  town's lesson events (event times are in days since the epoch, as nowDays gives them). */
export function builtDays(events: Event[]): Record<string, number> {
  const out: Record<string, number> = {};
  for (const e of events) if (e.kind === "lesson" && e.ok && e.node && out[e.node] === undefined) out[e.node] = latticeDay(e.t * DAY_MS);
  return out;
}

/** Whether the monument is open on lattice day `today`, by the reference path's rule (tools/reference_path.ts
 *  openingOn, which the coin schedule prices on): from the first return after the last node it needs is built,
 *  so from the lattice day after that building's day. A monument that needs no node is open from the start. */
export const monumentOpen = (needs: string[], built: Record<string, number>, today: number) =>
  needs.every((id) => built[id] !== undefined && built[id] < today);
