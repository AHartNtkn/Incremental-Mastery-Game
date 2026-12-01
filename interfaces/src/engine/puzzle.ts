// A puzzle: an open-ended declarative-dragging slot whose moves are skill units (note 76 Prop. 8; decision
// 2026-11-26 "A second currency for interactions besides learning, gated by knowledge held"). Subject-free.
//
// - Its moves are move kinds of the subject's catalog, so the units it uses (and so when it opens) are read
//   from its move set, never declared (Prop. 8 condition 1; game/src/content/monuments.ts).
// - It is not study: it runs in the session's play mode, which keeps every offered move and grades none, and
//   the game records no memory, harvest or planner time for it (condition 2).
// - A solution is a state its `solved` accepts. It is scored on several metrics, each a number with a worst
//   value counted (the reference point) and a best possible one (the ideal point), so the rate is bounded
//   (condition 3). The game pays on the hypervolume all the player's solutions dominate, which no new
//   solution lowers and every non-dominated one raises (condition 4; game/src/core/puzzles.ts).
// - `curated` holds the scores of the solutions found while the puzzle set was chosen (note 76 §5): the curated
//   best g_best of note 85 §1 is their gap. `epsilon` is the ε of note 85's B_p(g), 0 < ε ≤ g_best: a chosen
//   input of the puzzle until a derivation fixes it (docs/research-candidates.md).
//
// The metrics, the reference and ideal points, the curated scores and ε are the puzzle's chosen inputs; the
// hypervolume, the gap and the bonus are computed from them.

import type { Carrier, ChartLayout, Item, Move, Verdict } from "./types";

/** One score of a solution. Lower or higher may be better: `ideal` says which way, by lying beyond `worst`. */
export type Metric<S> = {
  id: string;
  /** What the player sees beside the number. */
  name: string;
  /** The reference point's value: a solution scoring this or worse counts nothing on this metric. */
  worst: number;
  /** The best possible value. */
  ideal: number;
  /** The metric of a solved state and the moves kept to reach it. */
  of(s: S, moves: Move[]): number;
};

export interface Puzzle<S> {
  id: string;
  /** The one line the player reads: what to make. */
  prompt: string;
  /** Move kinds of the subject's catalog the puzzle offers, and only these. */
  moves: string[];
  givens(): S;
  /** Whether a state is a solution. */
  solved(s: S): Verdict;
  metrics: Metric<S>[];
  /** The scores of the solutions found while the puzzle set was chosen (note 76 §5), one vector per solution, metrics in order. */
  curated: number[][];
  /** ε of note 85 §1's B_p(g). */
  epsilon: number;
  /** Drawing, as for an item (types.ts Item). */
  display?(s: S): Carrier[];
  face?(carrier: string, value: unknown): string | undefined;
  layout?: { chart?: ChartLayout; tray?: string[] };
  cellOf?(key: string): string | undefined;
  /** Whether the puzzle is a stand-in until the subject's real puzzles are chosen (decision 2026-11-30 "A course's puzzles are a maximal feasible set"). */
  placeholder?: boolean;
}

/** The puzzle as an item the session runs in play mode: its moves only, no budget, solved when `solved` says. */
export function puzzleItem<S>(p: Puzzle<S>, units: string[]): Item<S> {
  return {
    id: `puzzle:${p.id}`, node: "", claim: "", kind: "gate", prompt: p.prompt,
    palette: units, moves: p.moves, budget: Infinity,
    givens: () => p.givens(), grade: (s) => p.solved(s), goalLeaves: 0, script: [],
    display: p.display, face: p.face, layout: p.layout, cellOf: p.cellOf,
  };
}

/** A solution's scores, metrics in order. */
export const scoresOf = <S,>(p: Puzzle<S>, s: S, moves: Move[]) => p.metrics.map((m) => m.of(s, moves));
