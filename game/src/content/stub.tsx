// The test fixture course's modules: a small hand-written course the core tests run on (the game itself runs only
// real subjects, grade 4 being the demo). Its DAG and town are data in game/test-fixtures/stub/, assembled like any
// subject's (src/content/package.ts; the package is stub-package.ts). It has no problems; its one puzzle is played on a
// component of its own, made like every subject's (interfaces/src/library/table.tsx), so monuments exercise the same
// code path they use with real content. A test fixture, not a skill analysis.

import type { Drop, Kind, Kinds, Table } from "../../../interfaces/src/library/table";
import type { Puzzle } from "../../../interfaces/src/library/puzzle";
import type { SubjectParts } from "./package";

/** The stub skill "area"'s component: a rectangle on a grid, resized by dragging its corner. */
export type Rect = { w: number; h: number; max: number };
const CELL = 20;
export const AREA: Kind<Rect> = {
  kind: "field", name: "Field", skills: { area: "Drag the corner." },
  start: (g) => ({ w: 1, h: 1, max: (g.max as number) ?? 12 }),
  size: (s) => ({ w: s.max * CELL + 2 * CELL, h: s.max * CELL + 2 * CELL }),
  draw: (s, ui) => (
    <g>
      <rect id="field" width={s.w * CELL} height={s.h * CELL} fill="#dcfce7" stroke="#15803d" />
      <g {...ui.piece("corner")} transform={`translate(${s.w * CELL}, ${s.h * CELL})`}><circle r={8} fill="#15803d" /></g>
    </g>),
  drops: (s) => {
    const out: Drop<Rect>[] = [];
    for (let w = 1; w <= s.max; w++) for (let h = 1; h <= s.max; h++) out.push({ piece: "corner", to: { ...s, w, h }, step: { skill: "area" } });
    return out;
  },
  outlets: (s) => [{ piece: "field", type: "number", value: String(s.w * s.h) }],
  card: (s) => `at most ${s.max} each way`,
  samples: [{ max: 12 }],
};
export const STUB_KINDS: Kinds = { field: AREA };

/** The fixture's one puzzle: a field of 36 squares, fenced with as little fence and as few moves as can be. Two
 *  metrics, so the hypervolume's trade-offs are exercised; a test fixture, not a chosen puzzle. */
const FIELD = 36, GRID = 12;
const field = (t: Table) => t.parts[0].s as Rect;
export const PUZZLES: Record<string, Puzzle> = {
  field: {
    id: "field", prompt: `Fence a field of ${FIELD} squares with as little fence as you can.`,
    parts: [{ kind: "field", givens: { max: GRID } }], skills: ["area"],
    solved: (t) => field(t).w * field(t).h === FIELD,
    metrics: [
      { id: "fence", name: "fence", worst: 2 * (FIELD / 3 + 3), ideal: 4 * Math.sqrt(FIELD), of: (t) => 2 * (field(t).w + field(t).h) },
      { id: "moves", name: "moves", worst: 4, ideal: 1, of: (t) => t.log.length },
    ],
    curated: [[24, 1]],
    epsilon: 0.1,
  },
};

export const STUB_LABEL = "stub (placeholder content)";
export const STUB_PARTS: SubjectParts = { kinds: STUB_KINDS, puzzles: PUZZLES };
