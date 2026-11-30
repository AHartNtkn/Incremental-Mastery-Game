// When a monument opens, derived from its puzzle (note 76 §4 items 5 and 6; note 88 §4c; decision 2026-11-30
// "A monument opens when the units its puzzle's moves use are learned"). The puzzle's move set is the chosen
// input; the units it uses are the units that own those moves in the subject's catalog (each MoveSpec's unit),
// and a unit is learned when the lesson that introduces it is passed, that is when the building of the node
// whose new unit it is stands (note 88 §4a: a passed lesson is a mastered unit). A unit of the catalog's base
// modules is known before the course. Nothing here is typed per monument: it is read from the catalog and the DAG.

import type { Catalog } from "../../../interfaces/src/engine/session";
import type { Monument, Node } from "./schema";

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

/** Whether the monument is open in a town: every node it needs is built. */
export const monumentOpen = (needs: string[], sites: Record<string, string>) => needs.every((id) => sites[id] === "built");
