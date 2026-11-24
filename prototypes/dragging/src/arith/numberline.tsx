// Place fractions on a number line marked in 24ths (brainstorm 05's
// "place" format). Each marker is a discrete drag: the reachable states
// are the 25 ticks plus the tray.

import { translate, type Draggable } from "dragology";
import type { Mode, Move, Verdict } from "../common";
import type { Domain, Problem } from "../Shell";

export type Mark = { id: string; n: number; d: number; at: number | null };
export type LineState = { marks: Mark[]; log: Move[] };

const DEN = 24, X0 = 40, LEN = 552, Y = 190, TRAY_Y = 275, LIFT = 48;
const tickX = (k: number) => X0 + (k * LEN) / DEN;

function setMark(s: LineState, id: string, at: number | null): LineState {
  return { ...s, marks: s.marks.map((m) => (m.id === id ? { ...m, at } : m)) };
}
function makeDraggable(mode: Mode): Draggable<LineState> {
  return ({ state, d, draggedId }) => (
    <g>
      <rect width={640} height={330} fill="var(--canvas)" />
      <line x1={X0} y1={Y} x2={X0 + LEN} y2={Y} stroke="var(--ink)" strokeWidth={2} />
      {Array.from({ length: DEN + 1 }, (_, k) => {
        const major = k === 0 || k === DEN || k === DEN / 2;
        return (
          <g id={`tick-${k}`} transform={translate(tickX(k), Y)}>
            <line y1={major ? -14 : -7} y2={major ? 14 : 7} stroke="var(--ink)" strokeWidth={major ? 2 : 1} />
            {(k === 0 || k === DEN) && (
              <text y={36} textAnchor="middle" fontSize={16} fill="var(--ink)">
                {k / DEN}
              </text>
            )}
          </g>
        );
      })}
      <rect id="tray" x={X0} y={TRAY_Y - 30} width={LEN} height={60} rx={8} fill="var(--well)" />
      {state.marks.map((m, i) => {
        const x = m.at === null ? X0 + 70 + i * 140 : tickX(m.at);
        const lift = 40 + i * LIFT; // stacked so neighbouring markers don't cover each other
        const y = m.at === null ? TRAY_Y : Y - lift;
        const dragging = draggedId === `mark-${m.id}`;
        return (
          <g
            id={`mark-${m.id}`}
            transform={translate(x, y)}
            dragologyZIndex={dragging ? "/1" : false}
            style={{ cursor: "grab" }}
            dragologyOnDrag={() => {
              const onTicks = Array.from({ length: DEN + 1 }, (_, k) => setMark(state, m.id, k));
              return d
                .closest([d.closest(onTicks).withFloating(), d.dropTarget("tray", setMark(state, m.id, null))])
                .onDrop((s) => {
                  const placed = s.marks.find((q) => q.id === m.id)!;
                  if (placed.at === m.at) return s;
                  const where = placed.at === null ? "tray" : `tick ${placed.at}/${DEN}`;
                  return { ...s, log: [...s.log, { kind: "place", detail: `${m.n}/${m.d} at ${where}`, ok: true }] };
                });
            }}
          >
            <rect x={-27} y={-20} width={54} height={40} rx={8} fill="var(--chip-k)" stroke="var(--chip-edge)" />
            <text textAnchor="middle" dominantBaseline="central" fontSize={20} fill="var(--ink)" style={{ userSelect: "none" }}>
              {`${m.n}/${m.d}`}
            </text>
            {m.at !== null && <line y1={20} y2={lift} stroke="var(--accent)" strokeWidth={2} />}
            {mode === "lesson" && m.at !== null && (
              <text x={32} y={0} dominantBaseline="central" fontSize={13} fill="var(--muted)">{`= ${m.at}/${DEN}`}</text>
            )}
          </g>
        );
      })}
    </g>
  );
}

function lineProblem(key: string, fracs: [number, number][]): Problem<LineState> {
  const label = fracs.map(([n, d]) => `${n}/${d}`).join(", ");
  const nTargets = DEN + 2; // 25 ticks + tray
  return {
    key,
    title: `Place ${label}`,
    prompt: `Place ${label} on the number line. It is marked in 24ths.`,
    start: () => ({ marks: fracs.map(([n, d], i) => ({ id: `m${i}`, n, d, at: null })), log: [] }),
    grade: (s): Verdict => {
      for (const m of s.marks) {
        if (m.at === null) return { pass: false, message: `${m.n}/${m.d} isn't on the line yet.` };
        if (m.at * m.d !== m.n * DEN) return { pass: false, message: `${m.n}/${m.d} isn't at the right tick.` };
      }
      return { pass: true, message: "All placed correctly." };
    },
    facts: [
      `Each marker can go on any of ${nTargets - 1} ticks, so a blind guess passes with probability about (1/${nTargets - 1})^${fracs.length} ≈ ${Math.pow(1 / (nTargets - 1), fracs.length).toExponential(1)}.`,
    ],
  };
}

export const lineDomain: Domain<LineState> = {
  name: "numberline",
  blurb: (
    <>
      State: each fraction's tick, or the tray. One discrete move per marker: the reachable states are the 25 ticks
      and the tray, so this is a 25-way choice per fraction with no text to read and no answer to type.
    </>
  ),
  problems: [
    lineProblem("n1", [[2, 3], [3, 4], [5, 8]]),
    lineProblem("n2", [[1, 6], [5, 12], [7, 8]]),
  ],
  makeDraggable,
  width: 640,
  height: 330,
  modeNote: {
    lesson: "Lesson mode: a placed marker shows which 24th it sits on.",
    test: "Test mode: no readout. Converting to 24ths is the test.",
  },
};
