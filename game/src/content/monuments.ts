// When a monument opens, derived from its puzzle (note 76 §4 items 5 and 6; note 88 §4c; decision 2026-11-30
// "A monument opens when the units its puzzle's moves use are learned"). The town names each monument's puzzle;
// the puzzle's own module (interfaces/src/<subject>/puzzles.ts, PUZZLES) declares its move set, the moves the
// puzzle slot offers and the only ones, so the set the schedule reads is the set the puzzle plays. The units it uses are the units that own those moves in the subject's catalog (each MoveSpec's unit),
// and a unit is learned when the lesson that introduces it is passed, that is when the building of the node
// whose new unit it is stands (note 88 §4a: a passed lesson is a mastered unit). A unit of the catalog's base
// modules is known before the course. Nothing here is typed per monument: it is read from the catalog and the DAG.

import type { Catalog } from "../../../interfaces/src/engine/session";
import type { Monument, Node } from "./schema";
import { DAY_MS, latticeDay, type Event } from "../core/game";

/** What the monuments read of a puzzle: its id and its move set. */
export type PuzzleMoves = { id: string; moves: string[] };

/** The units a puzzle's moves use: the owning unit of each move kind in the catalog. Refuses an unknown kind. */
export function puzzleUnits(p: PuzzleMoves, catalog: Catalog<any>): string[] {
  if (!p.moves.length) throw new Error(`puzzle ${p.id} declares no moves`);
  return [...new Set(p.moves.map((kind) => {
    const spec = catalog.specs.get(kind);
    if (!spec) throw new Error(`move ${kind} of puzzle ${p.id} is not in the subject's catalog`);
    return spec.unit;
  }))].sort();
}

/** The puzzle a monument holds, from the subject's puzzles. Refuses a monument whose puzzle is not there. */
export function puzzleOf<P extends PuzzleMoves>(m: Monument, puzzles: Record<string, P>): P {
  const p = puzzles[m.puzzle];
  if (!p) throw new Error(`monument ${m.id}: its puzzle ${m.puzzle} is not among the subject's puzzles (interfaces/src/<subject>/puzzles.ts)`);
  return p;
}

/** The nodes whose buildings must stand before the monument opens: for each unit its puzzle uses, the node that
 *  introduces it. A base unit needs none, nor does a step that is no unit (`local`, the DAG's: committed as local
 *  work wherever it occurs, theory/137). Refuses a unit that no node introduces and no base module owns. */
export function monumentNeeds(m: Monument, puzzles: Record<string, PuzzleMoves>, catalog: Catalog<any>, nodes: Node[], local: readonly string[] = []): string[] {
  const p = puzzleOf(m, puzzles);
  const base = new Set([...catalog.base.map((b) => b.unit), ...local]);
  const introducedBy = new Map(nodes.map((n) => [n.unit, n.id]));
  const needs = new Set<string>();
  for (const u of puzzleUnits(p, catalog)) {
    if (introducedBy.has(u)) needs.add(introducedBy.get(u)!);
    else if (!base.has(u)) throw new Error(`monument ${m.id}: unit ${u} of puzzle ${p.id} is introduced by no node of the DAG and is not a base unit`);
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
