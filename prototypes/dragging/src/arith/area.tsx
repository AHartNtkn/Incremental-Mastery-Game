// Build to spec: draw a rectangle on a grid with a given area and a
// perimeter limit (brainstorm 05's construct format).
//
// One continuous move: drag the corner. `d.vary` lets the corner follow
// the pointer, and the drop rounds to whole squares.

import { inOrder, param, translate, type Draggable } from "dragology";
import type { Mode, Move, Verdict } from "../common";
import type { Domain, Problem } from "../Shell";

export type AreaState = { w: number; h: number; log: Move[] };
const U = 22, MAX = 16, OX = 30, OY = 24;

const rounded = (s: AreaState): AreaState => {
  const w = Math.round(s.w), h = Math.round(s.h);
  return { w, h, log: [...s.log, { kind: "resize", detail: `${w} × ${h}`, ok: true }] };
};

function makeDraggable(mode: Mode): Draggable<AreaState> {
  return ({ state, d }) => {
    const w = state.w * U, h = state.h * U;
    const W = Math.round(state.w), H = Math.round(state.h);
    return (
      <g transform={translate(OX, OY)}>
        <rect width={MAX * U} height={MAX * U} fill="var(--canvas)" />
        {Array.from({ length: MAX + 1 }, (_, i) => (
          <g id={`grid-${i}`}>
            <line x1={i * U} y1={0} x2={i * U} y2={MAX * U} stroke="var(--grid)" />
            <line x1={0} y1={i * U} x2={MAX * U} y2={i * U} stroke="var(--grid)" />
          </g>
        ))}
        <rect id="rect" width={w} height={h} fill="var(--accent-soft)" stroke="var(--accent)" strokeWidth={2.5} />
        {mode === "lesson" && (
          <text id="readout" transform={translate(MAX * U + 16, 24)} fontSize={15} fill="var(--ink)">
            <tspan x={0}>{`${W} × ${H}`}</tspan>
            <tspan x={0} dy={22}>{`area ${W * H}`}</tspan>
            <tspan x={0} dy={22}>{`perimeter ${2 * (W + H)}`}</tspan>
          </text>
        )}
        <circle
          id="corner"
          transform={translate(w, h)}
          r={10}
          fill="var(--accent)"
          style={{ cursor: "nwse-resize" }}
          dragologyOnDrag={() =>
            d
              .vary(state, [param("w"), param("h")], {
                constraint: (s) => [...inOrder([1, s.w, MAX]), ...inOrder([1, s.h, MAX])],
              })
              .onDrop(rounded)
          }
        />
      </g>
    );
  };
}

function areaProblem(key: string, area: number, perimeter: number, exact: boolean): Problem<AreaState> {
  const ok = (w: number, h: number) => w * h === area && (exact ? 2 * (w + h) === perimeter : 2 * (w + h) <= perimeter);
  let passing = 0;
  for (let w = 1; w <= MAX; w++) for (let h = 1; h <= MAX; h++) if (ok(w, h)) passing++;
  const pLimit = exact ? `exactly ${perimeter}` : `at most ${perimeter}`;
  return {
    key,
    title: `Area ${area}, perimeter ${pLimit}`,
    prompt: `Draw a rectangle with area exactly ${area} squares and perimeter ${pLimit}.`,
    start: () => ({ w: 3, h: 2, log: [] }),
    grade: (s): Verdict => {
      const A = s.w * s.h, P = 2 * (s.w + s.h);
      if (A !== area) return { pass: false, message: `The area is ${A}; it must be ${area}.` };
      if (!ok(s.w, s.h)) return { pass: false, message: `The perimeter is ${P}; it must be ${pLimit}.` };
      return { pass: true, message: `${s.w} × ${s.h}: area ${A}, perimeter ${P}.` };
    },
    facts: [
      `Reachable answers: ${MAX * MAX} rectangles. Passing: ${passing}. A blind guess passes with probability ${(passing / (MAX * MAX)).toFixed(3)}.`,
    ],
  };
}

export const areaDomain: Domain<AreaState> = {
  name: "area",
  blurb: (
    <>
      State: two whole numbers, width and height. One move: drag the corner (a continuous drag, rounded to whole
      squares on drop). The grader checks the area and the perimeter, and the reachable answers can be counted
      exactly, so the guess rate is known.
    </>
  ),
  problems: [areaProblem("r48", 48, 32, false), areaProblem("r24", 24, 20, true), areaProblem("r36", 36, 26, true)],
  makeDraggable,
  width: MAX * U + 180,
  height: MAX * U + 50,
  modeNote: {
    lesson: "Lesson mode: the side lengths, area and perimeter are shown as you drag.",
    test: "Test mode: only the grid is shown. Working out the area and perimeter is the test.",
  },
};
