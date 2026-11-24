import { translate, type Draggable } from "dragology";
import { blind } from "../blind";
import type { Mode } from "../common";
import type { Domain, Problem } from "../Shell";
import {
  algProblems,
  canDivide,
  chooseSign,
  combine,
  divideBy,
  moveTerm,
  other,
  termText,
  tidy,
  type AlgState,
  type Side,
  type Term,
} from "./model";

const W = 640, H = 260, EQ_X = 320, ROW_Y = 130, CHIP_H = 44, GAP = 8;

function chipLabel(t: Term, first: boolean, pending: boolean): string {
  const sign = pending ? "?" : t.c.n < 0 ? "−" : first ? "" : "+";
  return `${sign}${sign ? " " : ""}${termText(t)}`;
}
const chipWidth = (label: string) => 22 + label.length * 13;

function layout(s: AlgState): Map<string, { x: number; w: number; label: string }> {
  const out = new Map<string, { x: number; w: number; label: string }>();
  const place = (side: Side) => {
    const ts = s[side];
    const labels = ts.map((t, i) => chipLabel(t, i === 0, s.pending === t.id));
    const widths = labels.map(chipWidth);
    const total = widths.reduce((a, b) => a + b, 0) + GAP * Math.max(0, ts.length - 1);
    let x = side === "lhs" ? EQ_X - 34 - total : EQ_X + 34;
    ts.forEach((t, i) => {
      out.set(t.id, { x, w: widths[i], label: labels[i] });
      x += widths[i] + GAP;
    });
  };
  place("lhs");
  place("rhs");
  return out;
}

function makeDraggable(mode: Mode): Draggable<AlgState> {
  const playerSign = mode === "test";
  return ({ state, d, draggedId, setState }) => {
    const pos = layout(state);
    const specFor = (t: Term, side: Side) => () => {
      const positions: AlgState[] = [];
      for (const to of [side, other(side)] as Side[]) {
        const n = state[to].length - (to === side ? 1 : 0);
        for (let k = 0; k <= n; k++) positions.push(moveTerm(state, t.id, to, k, playerSign));
      }
      const targets = state[side]
        .filter((u) => u.id !== t.id && (mode === "test" || u.x === t.x))
        .map((u) => d.dropTarget(`chip-${u.id}`, combine(state, t.id, u.id), { boundsState: state }));
      if (canDivide(state, t.id, mode)) targets.push(d.dropTarget("eq-sign", divideBy(state, t.id), { boundsState: state }));
      // Test mode: a combine or divide drop shows nothing until it lands.
      const hidden = mode === "test" ? targets.map((x) => x.with(blind<AlgState>(() => state))) : targets;
      return d.closest([d.closest(positions).withFloating(), ...hidden]).onDrop(tidy);
    };
    return (
      <g>
        <rect width={W} height={H} fill="var(--canvas)" />
        <g id="eq-sign" transform={translate(EQ_X, ROW_Y)}>
          <rect x={-22} y={-CHIP_H / 2} width={44} height={CHIP_H} rx={8} fill="var(--well)" />
          <text textAnchor="middle" dominantBaseline="central" fontSize={28} fill="var(--ink)">
            =
          </text>
        </g>
        {(["lhs", "rhs"] as Side[]).flatMap((side) =>
          state[side].map((t) => {
            const p = pos.get(t.id)!;
            const isPending = state.pending === t.id;
            const dragging = draggedId === `chip-${t.id}`;
            return (
              <g
                id={`chip-${t.id}`}
                transform={translate(p.x, ROW_Y - CHIP_H / 2)}
                dragologyZIndex={dragging ? "/1" : false}
                dragologyOnDrag={state.pending ? undefined : specFor(t, side)}
                style={{ cursor: state.pending ? "default" : "grab" }}
              >
                <rect
                  width={p.w}
                  height={CHIP_H}
                  rx={8}
                  fill={t.x ? "var(--chip-x)" : "var(--chip-k)"}
                  stroke={isPending ? "var(--accent)" : "var(--chip-edge)"}
                  strokeWidth={isPending ? 2.5 : 1}
                />
                <text x={p.w / 2} y={CHIP_H / 2} textAnchor="middle" dominantBaseline="central" fontSize={22} fill="var(--ink)" style={{ userSelect: "none" }}>
                  {p.label}
                </text>
                {isPending &&
                  ([1, -1] as const).map((sg, i) => (
                    <g
                      id={`sign-${sg}`}
                      transform={translate(p.w / 2 + (i === 0 ? -22 : 22), -26)}
                      onClick={() => setState(chooseSign(state, sg))}
                      style={{ cursor: "pointer" }}
                    >
                      <circle r={16} fill="var(--accent)" />
                      <text textAnchor="middle" dominantBaseline="central" fontSize={22} fill="white" style={{ userSelect: "none" }}>
                        {sg === 1 ? "+" : "−"}
                      </text>
                    </g>
                  ))}
              </g>
            );
          }),
        )}
      </g>
    );
  };
}

export const algebraDomain: Domain<AlgState> = {
  name: "algebra",
  blurb: (
    <>
      State: the two sides of a linear equation, as lists of terms. Moves: drag a term to reorder it, across the "="
      to transpose it, onto another term to combine them, or onto "=" to divide both sides by its coefficient. Every
      move is checked for whether the equation still has its original solution, so a wrong final answer names the
      move type that first broke it.
    </>
  ),
  problems: algProblems as Problem<AlgState>[],
  makeDraggable,
  width: W,
  height: H,
  modeNote: {
    lesson:
      "Lesson mode: only legal moves are offered, and the interface carries them out (a transposed term arrives with its sign already changed; a combine previews the sum).",
    test:
      "Test mode: illegal moves are offered too (combining unlike terms, dividing part of a side), nothing is previewed, and after moving a term across \"=\" you choose its sign yourself.",
  },
};
