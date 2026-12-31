// When a monument opens (note 76 §4 items 5 and 6; note 88 §4c; design.md A9 "When a monument can be bought"). The town
// names each monument's puzzle, and the puzzle's own module (interfaces/src/<subject>/puzzles.ts, PUZZLES;
// interfaces/src/library/puzzle.ts) names the skills its moves use. A skill is learned when its lesson is passed, that is
// when its building stands (note 88 §4a).

import type { Monument, Node } from "./schema";
import { DAY_MS, latticeDay, type Event } from "../core/game";

/** What the monuments read of a puzzle: its id and the skills it uses. */
export type PuzzleUses = { id: string; skills: string[] };

/** The skills a puzzle uses. Refuses a puzzle that uses none. */
export function puzzleSkills(p: PuzzleUses): string[] {
  if (!p.skills.length) throw new Error(`puzzle ${p.id} uses no skill`);
  return [...new Set(p.skills)].sort();
}

/** The puzzle a monument holds, from the subject's puzzles. Refuses a monument whose puzzle is not there. */
export function puzzleOf<P extends PuzzleUses>(m: Monument, puzzles: Record<string, P>): P {
  const p = puzzles[m.puzzle];
  if (!p) throw new Error(`monument ${m.id}: its puzzle ${m.puzzle} is not among the subject's puzzles (interfaces/src/<subject>/puzzles.ts)`);
  return p;
}

/** The nodes whose buildings must stand before the monument opens: one for each skill its puzzle uses.
 *  Refuses a skill that is no node of the DAG. */
export function monumentNeeds(m: Monument, puzzles: Record<string, PuzzleUses>, nodes: Node[]): string[] {
  const p = puzzleOf(m, puzzles);
  const ids = new Set(nodes.map((n) => n.id));
  for (const s of puzzleSkills(p)) if (!ids.has(s)) throw new Error(`monument ${m.id}: puzzle ${p.id} uses ${s}, which is no skill of the DAG`);
  return puzzleSkills(p);
}

/** The lattice day on which each node's building first stood: the day of its first passed lesson, from the
 *  town's lesson events (event times are in days since the epoch, as nowDays gives them). */
export function builtDays(events: Event[]): Record<string, number> {
  const out: Record<string, number> = {};
  for (const e of events) if (e.kind === "lesson" && e.ok && e.node && out[e.node] === undefined) out[e.node] = latticeDay(e.t * DAY_MS);
  return out;
}

/** Whether the monument is open on lattice day `today`: once the player has learned every skill its puzzle
 *  uses (design.md, "Harder than a skill problem, using only what's learned"), that is once each building it
 *  needs stands. */
export const monumentOpen = (needs: string[], built: Record<string, number>, today: number) =>
  needs.every((id) => built[id] !== undefined && built[id] <= today);
