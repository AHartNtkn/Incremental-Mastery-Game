// A puzzle: an open-ended problem on a table of the subject's components (table.tsx; docs/design.md "Puzzles": "built
// from the same components as the skills"; note 76 Prop. 8). Subject-free.
//
// - It is not study: nothing in it is judged, and the game records no memory, harvest or planner time for it.
// - A solution is a table `solved` accepts. It is scored on several metrics, each a number with a worst value
//   counted (the reference point) and a best possible one (the ideal point), so the rate is bounded. The game pays
//   on the hypervolume all the player's solutions dominate, which no new solution lowers and every non-dominated
//   one raises (game/src/core/puzzles.ts).
// - `curated` holds the scores of the solutions found while the puzzle set was chosen (note 76 §5): the curated
//   best g_best of note 85 §1 is their gap. `epsilon` is the ε of note 85's B_p(g), 0 < ε ≤ g_best.
//
// The metrics, the reference and ideal points, the curated scores and ε are the puzzle's chosen inputs; the
// hypervolume, the gap and the bonus are computed from them.

import { table, type Givens, type Kinds, type Table } from "./table";

/** One score of a solution. Lower or higher may be better: `ideal` says which way, by lying beyond `worst`. */
export type Metric = {
  id: string;
  /** What the player sees beside the number. */
  name: string;
  /** The reference point's value: a solution scoring this or worse counts nothing on this metric. */
  worst: number;
  /** The best possible value. */
  ideal: number;
  /** The metric of a solved table (its log holds the drops that stand). */
  of(t: Table): number;
};

export interface Puzzle {
  id: string;
  /** The one line the player reads: what to make. */
  prompt: string;
  /** What lies on the table at the start, and the tool rail where it is not the parts' own, as in a problem. */
  parts: { kind: string; givens?: Givens }[];
  tools?: string[];
  /** The skills its moves use, by id: it opens once the player has learned them all. A component may do several
   *  skills, and a puzzle need not use every one. */
  skills: string[];
  /** Whether a table is a solution. */
  solved(t: Table): boolean;
  metrics: Metric[];
  /** The scores of the solutions found while the puzzle set was chosen (note 76 §5), one vector per solution, metrics in order. */
  curated: number[][];
  /** ε of note 85 §1's B_p(g). */
  epsilon: number;
}

export const puzzleStart = (kinds: Kinds, p: Puzzle): Table => table(kinds, p.parts, p.tools);

/** A solution's scores, metrics in order. */
export const scoresOf = (p: Puzzle, t: Table) => p.metrics.map((m) => m.of(t));
