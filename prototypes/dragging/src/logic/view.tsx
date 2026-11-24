import { translate, type Draggable } from "dragology";
import { blind } from "../blind";
import type { Mode } from "../common";
import type { Domain, Problem } from "../Shell";
import { andElim, dropOn, logicProblems, show, type Card, type LogicState } from "./model";

const W = 640, H = 400, CW = 190, CH = 48, COLS = 3, GX = 20, GY = 18, WS_Y = 300;
const cardPos = (i: number) => ({ x: 20 + (i % COLS) * (CW + GX), y: 20 + Math.floor(i / COLS) * (CH + GY) });

function makeDraggable(mode: Mode): Draggable<LogicState> {
  return ({ state, d, draggedId }) => {
    const draggedCard = draggedId?.startsWith("card-") ? draggedId.slice(5) : null;
    const legalTargets = new Set(
      draggedCard ? state.cards.filter((c) => c.id !== draggedCard && dropOn(state, draggedCard, c.id).legal).map((c) => c.id) : [],
    );
    const cardSpec = (c: Card) => () => {
      const targets = state.cards
        .filter((y) => y.id !== c.id)
        .map((y) => ({ y, r: dropOn(state, c.id, y.id) }))
        .filter(({ r }) => mode === "test" || r.legal)
        .map(({ y, r }) => {
          const t = d.dropTarget(`card-${y.id}`, r.state, { boundsState: state });
          return mode === "test" ? t.with(blind<LogicState>(() => state)) : t;
        });
      return d.closest([state, ...targets]).withFloating();
    };
    const sideSpec = (c: Card, side: "l" | "r") => () => {
      const t = d.dropTarget("workspace", andElim(state, c.id, side), { boundsState: state });
      return d.closest([state, mode === "test" ? t.with(blind<LogicState>(() => state)) : t]).withFloating();
    };
    return (
      <g>
        <rect width={W} height={H} fill="var(--canvas)" />
        <g id="workspace" transform={translate(20, WS_Y)}>
          <rect width={W - 40} height={80} rx={10} fill="var(--well)" stroke="var(--grid)" strokeDasharray="6 5" />
          <text x={(W - 40) / 2} y={40} textAnchor="middle" dominantBaseline="central" fontSize={14} fill="var(--muted)">
            Drop one side of an ∧ here to take it out
          </text>
        </g>
        <text transform={translate(W - 20, WS_Y - 14)} textAnchor="end" fontSize={15} fill="var(--muted)">
          {`goal: ${show(state.goal)}`}
        </text>
        {state.cards.map((c, i) => {
          const p = cardPos(i);
          const dragging = draggedId === `card-${c.id}`;
          const hint = mode === "lesson" && legalTargets.has(c.id);
          const fill = !c.sound ? "var(--bad-soft)" : c.how === "given" ? "var(--chip-k)" : "var(--chip-x)";
          return (
            <g
              id={`card-${c.id}`}
              transform={translate(p.x, p.y)}
              dragologyZIndex={dragging ? "/1" : false}
              dragologyOnDrag={cardSpec(c)}
              style={{ cursor: "grab" }}
            >
              <rect width={CW} height={CH} rx={8} fill={fill} stroke={hint ? "var(--accent)" : "var(--chip-edge)"} strokeWidth={hint ? 3 : 1} />
              {c.f.k === "and" ? (
                (["l", "r"] as const).map((side) => c.f.k === "and" && (
                  <g
                    id={`side-${c.id}-${side}`}
                    transform={translate(side === "l" ? CW * 0.27 : CW * 0.73, CH / 2)}
                    dragologyOnDrag={sideSpec(c, side)}
                    style={{ cursor: "grab" }}
                  >
                    <rect x={-30} y={-15} width={60} height={30} rx={6} fill="var(--canvas)" stroke="var(--chip-edge)" />
                    <text textAnchor="middle" dominantBaseline="central" fontSize={18} fill="var(--ink)" style={{ userSelect: "none" }}>
                      {show(c.f[side], 4)}
                    </text>
                  </g>
                ))
              ) : (
                <text x={CW / 2} y={CH / 2} textAnchor="middle" dominantBaseline="central" fontSize={20} fill="var(--ink)" style={{ userSelect: "none" }}>
                  {show(c.f)}
                </text>
              )}
              {c.f.k === "and" && (
                <text x={CW / 2} y={CH / 2} textAnchor="middle" dominantBaseline="central" fontSize={18} fill="var(--ink)">
                  ∧
                </text>
              )}
            </g>
          );
        })}
      </g>
    );
  };
}

export const logicDomain: Domain<LogicState> = {
  name: "logic",
  blurb: (
    <>
      State: the cards derived so far. Moves: drop one card onto another (modus ponens, or ∧ introduction), or drag a
      side of an ∧ card to the workspace (∧ elimination). The grader asks whether the goal was derived soundly.
    </>
  ),
  problems: logicProblems as Problem<LogicState>[],
  makeDraggable,
  width: W,
  height: H,
  modeNote: {
    lesson: "Lesson mode: while you drag a card, the cards it can legally combine with are outlined, and the derived card is previewed.",
    test: "Test mode: any card can be dropped on any card. An illegal drop gives the conclusion the misconception would draw, shaded red, and the log names the misconception.",
  },
};
