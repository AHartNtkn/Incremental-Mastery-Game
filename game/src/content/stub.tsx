// The test fixture course's modules: a small hand-written course the core tests run on (the game itself runs only
// real subjects, grade 4 being the demo). Its DAG, town and coin schedule are data in game/test-fixtures/stub/,
// assembled like any subject's (src/content/package.ts; the package is stub-package.ts). It has no items; its one
// puzzle is built on a library component of its own, made with the same framework as every subject's
// (interfaces/src/library/framework.ts), so monuments exercise the same code path they use with real content.
// A test fixture, not a skill analysis.

import { begin, own, type ComponentDef, type ComponentState } from "../../../interfaces/src/library/framework";
import type { Puzzle } from "../../../interfaces/src/library/puzzle";
import type { SubjectParts } from "./package";

/** The stub skill "area"'s component: a rectangle on a grid, resized by dragging its corner. */
export type RectState = ComponentState & { w: number; h: number; max: number };
const CELL = 20;
const sizes = (s: RectState): RectState[] => {
  const out: RectState[] = [];
  for (let w = 1; w <= s.max; w++) for (let h = 1; h <= s.max; h++) out.push(own(s, "resize", [w, h], w * h, { w, h }));
  return out;
};
export const AREA: ComponentDef<RectState> = {
  skill: "area",
  start: (g) => begin("area", { w: 1, h: 1, max: (g.max as number) ?? 12 }),
  draggable: ({ state: s, d }) => (
    <g>
      <rect id="field" width={s.w * CELL} height={s.h * CELL} fill="#dcfce7" stroke="#15803d" />
      <circle id="corner" cx={s.w * CELL} cy={s.h * CELL} r={8} fill="#15803d" dragologyOnDrag={() => d.closest(sizes(s))} />
    </g>
  ),
  moves: sizes,
  dragged: () => "corner",
  result: (s) => s.w * s.h,
  size: { w: 300, h: 300 },
};

/** The fixture's one puzzle: a field of 36 squares, fenced with as little fence and as few moves as can be. Two
 *  metrics, so the hypervolume's trade-offs are exercised; a test fixture, not a chosen puzzle. */
const FIELD = 36, GRID = 12;
export const PUZZLES: Record<string, Puzzle<RectState>> = {
  field: {
    id: "field", prompt: `Fence a field of ${FIELD} squares with as little fence as you can.`,
    def: AREA, givens: { max: GRID }, uses: [AREA],
    solved: (s) => s.w * s.h === FIELD,
    metrics: [
      { id: "fence", name: "fence", worst: 2 * (FIELD / 3 + 3), ideal: 4 * Math.sqrt(FIELD), of: (s) => 2 * (s.w + s.h) },
      { id: "moves", name: "moves", worst: 4, ideal: 1, of: (s) => s.steps.length },
    ],
    curated: [[24, 1]],
    epsilon: 0.1,
  },
};

export const STUB_LABEL = "stub (placeholder content)";
export const STUB_PARTS: SubjectParts = { puzzles: PUZZLES };
