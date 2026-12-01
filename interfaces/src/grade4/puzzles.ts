// Grade 4's puzzles (note 76 Prop. 8; note 88 §4c: one per monument, game/content/grade4/town/monuments.json).
//
// PLACEHOLDERS. The real puzzles are chosen after the subject's DAG and interfaces are complete, as a maximal
// feasible set (decision 2026-11-30 "A course's puzzles are a maximal feasible set", note 95 P3), and Anthony
// asked for them to come after the skill graph. Until then each monument holds a stand-in that runs the whole
// puzzle machinery on real grade 4 content: a gate item's givens, posed as a free drag workspace with exactly
// the moves that item offers, solved when the item's own grade passes, and scored on one metric, the moves
// kept. The worked solution's length is both the curated best and the ideal point, and a solution twice as
// long counts nothing. ε is the gap of one move over the best, the finest step a solution can show, so the
// bonus keeps "each halving of the gap pays the same" (note 82 R3) down to the last move. These are not puzzles in note 76's sense (they have one route, not many), so they say
// so on the screen (Puzzle.placeholder) and the loader says how many there are.

import type { Puzzle } from "../engine/puzzle";
import type { CState } from "../engine/compile";
import { CATALOG, ITEMS } from "./index";

/** A stand-in puzzle on the gate item of a DAG node: its moves, givens and grade, scored on moves kept. */
function placeholder(node: string, item: string): Puzzle<CState> {
  const it = ITEMS[item];
  if (!it) throw new Error(`placeholder puzzle: no grade 4 item ${item}`);
  const shortest = it.script.length;
  return {
    id: `placeholder-${node}`,
    prompt: it.prompt,
    moves: CATALOG.visible(it.palette).map((s) => s.kind),
    givens: () => it.givens(0),
    solved: (s) => it.grade(s),
    metrics: [{ id: "moves", name: "moves", worst: shortest + shortest, ideal: shortest, of: (_s, moves) => moves.length }],
    curated: [[shortest]],
    epsilon: 1 / shortest,
    display: it.display, face: it.face, layout: it.layout, cellOf: it.cellOf,
    placeholder: true,
  };
}

/** The nodes, early, middle and late in the course, whose gate items (content/grade4/dag.json) the stand-ins are posed on. */
const ON: [string, string][] = [["add_multi", "MCAS-2026-14"], ["mul_2by2", "NYSTP-2026-4"], ["factors", "NYSTP-2024-37"]];

export const PUZZLES: Record<string, Puzzle<CState>> = Object.fromEntries(ON.map(([n, i]) => placeholder(n, i)).map((p) => [p.id, p]));
