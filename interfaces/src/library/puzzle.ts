// A puzzle: an open-ended problem built from the subject's library components (design.md "Puzzles": "built from
// the same components as the skills"; note 76 Prop. 8). Subject-free.
//
// - Its workspace is a component of its own (framework.ts ComponentDef) whose pieces are the library components it
//   calls. The skills it uses, and so when its monument opens, are those components' skills, read from `uses`,
//   the library components themselves, never a list of names (game/src/content/monuments.ts).
// - It is not study: nothing in it is judged, and the game records no memory, harvest or planner time for it.
// - A solution is a state `solved` accepts. It is scored on several metrics, each a number with a worst value
//   counted (the reference point) and a best possible one (the ideal point), so the rate is bounded. The game pays
//   on the hypervolume all the player's solutions dominate, which no new solution lowers and every non-dominated
//   one raises (game/src/core/puzzles.ts).
// - `curated` holds the scores of the solutions found while the puzzle set was chosen (note 76 §5): the curated
//   best g_best of note 85 §1 is their gap. `epsilon` is the ε of note 85's B_p(g), 0 < ε ≤ g_best.
//
// The metrics, the reference and ideal points, the curated scores and ε are the puzzle's chosen inputs; the
// hypervolume, the gap and the bonus are computed from them.

import type { AnyDef, ComponentDef, ComponentState, Givens } from "./framework";

/** One score of a solution. Lower or higher may be better: `ideal` says which way, by lying beyond `worst`. */
export type Metric<S> = {
  id: string;
  /** What the player sees beside the number. */
  name: string;
  /** The reference point's value: a solution scoring this or worse counts nothing on this metric. */
  worst: number;
  /** The best possible value. */
  ideal: number;
  /** The metric of a solved state (its records are the drops that stand). */
  of(s: S): number;
};

export interface Puzzle<S extends ComponentState = ComponentState> {
  id: string;
  /** The one line the player reads: what to make. */
  prompt: string;
  /** The workspace, started on `givens`. */
  def: ComponentDef<S>;
  givens: Givens;
  /** The library components the workspace calls: the skills the puzzle uses are theirs. */
  uses: AnyDef[];
  /** Whether a state is a solution. */
  solved(s: S): boolean;
  metrics: Metric<S>[];
  /** The scores of the solutions found while the puzzle set was chosen (note 76 §5), one vector per solution, metrics in order. */
  curated: number[][];
  /** ε of note 85 §1's B_p(g). */
  epsilon: number;
}

/** A solution's scores, metrics in order. */
export const scoresOf = <S extends ComponentState>(p: Puzzle<S>, s: S) => p.metrics.map((m) => m.of(s));
