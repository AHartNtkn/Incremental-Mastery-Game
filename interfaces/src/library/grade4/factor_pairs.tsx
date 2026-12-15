// The component of `factor_pairs` (grade 4): every factor pair of a whole number, each listed once. Notes 163
// (the tests) and 169 (the framework).
//
// The picture: a pair is a rectangle. Two bars of unit cells lie across the top, "across" (blue) and "down"
// (green), each empty at the start, each with a tab on its end. Pulling a tab out lays unit cells along its bar
// as far as the hand goes (a built length, with the tens set apart as in base-ten blocks, no numbers along the
// bar); the tab shows how many cells it has laid. Below, the rectangle those two lengths make (across by down)
// is drawn as a grid of unit cells, scaled to fit whatever the lengths are (1 x 100 and 10 x 10 alike). The
// player carries the rectangle to the list at the right: it shrinks into an entry, a small rectangle with its
// two sides as chips, and the bars are empty again for the next. Nothing on the screen says what the rectangle's
// area is or how it compares with the number (the number is a card at the top left, unless the caller shows it):
// whether the two lengths multiply to the number is the player's to work out, and a rectangle of any size can
// be carried to the list, and the same pair twice, or the pair turned round.
//
// Own step, one rule, taken in three drags or more: `part`, pull the across tab; `part`, pull the down tab;
// `own`, carry the rectangle to the list.
//   fp.pair   inputs [n, the pairs already listed], result [across, down]. Never base unless both sides are one
//             digit (`isBase`): then the arithmetic is a one-digit fact (base `one_digit_product`, `fact_quotient`).
//             Right when across x down = n and no listed pair is the same up to order (the judge has no rule for
//             this skill: it lists no own steps).
// The result is the list of pairs. Its pieces: each entry (`pair-<i>`, value [a, b]) and each side chip in it
// (`pair-<i>-0`, `pair-<i>-1`, value that side), each drawn as a piece with an id, so a caller can carry a side
// elsewhere. The player reaches the length by how far the hand pulls the tab, not from marked places: nothing
// is written along the bars, and the count the tab shows is only what the pull laid.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, blind, own, part, shows, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Pair = [number, number];
export type PairsState = ComponentState & {
  n: number;
  /** The two lengths laid on the bars (0 until pulled). */
  a: number;
  b: number;
  /** The list: each pair as it was built (across, down). */
  pairs: Pair[];
  /** The piece of the last drop: "ha", "hb", or the rectangle's id. */
  last?: string;
};

export const PAIR = "fp.pair";
export const MAXSIDE = 100;

/** Whether a step on these values is the base's (this component's reading of the base list): a pair whose sides
 *  are both one digit is one the base's one-digit products and quotients already give; every other pair takes a
 *  side beyond them. */
export function isBase(rule: string, _inputs: Value[], result: Pair): boolean {
  return rule === PAIR && result.every((v) => v >= 1 && v <= 9);
}

// ---- layout ---------------------------------------------------------------------------------------------
const U = 6, GAP = 4, X0 = 50, BH = 28, TAB = 38;
const BAR_Y = { a: 100, b: 160 };
const cellX = (i: number) => X0 + i * U + Math.floor(i / 10) * GAP;
const endX = (k: number) => (k === 0 ? X0 : cellX(k - 1) + U);
const REG = { x: 30, y: 208, w: 440, h: 342 }; // where the rectangle is made
const LIST = { x: 490, y: 208, w: 260, h: 342 };
const CARD = { x: 30, y: 10, w: 130, h: 62 };
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", box: "#f8fafc",
  a: { fill: "#dbeafe", line: "#2563eb" }, b: { fill: "#dcfce7", line: "#15803d" }, both: { fill: "#f1f5f9" },
};
const rowH = (count: number) => Math.min(64, (LIST.h - 20) / Math.max(count, 6));
const rowAt = (i: number, count: number) => ({ x: LIST.x + 12, y: LIST.y + 12 + i * rowH(count), h: rowH(count) });

// ---- the start and what each drop leads to (every target state is built with `own` or `part`) ------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, a: 0, b: 0, pairs: [] as Pair[] });
}
const rectId = (s: PairsState) => `pair-${s.pairs.length}`;
/** The drop of a tab pulled to `k` cells (a part of the step). */
const pull = (s: PairsState, which: "a" | "b", k: number): PairsState => part(s, PAIR, { [which]: k, last: `h${which}` } as Partial<PairsState>);
/** The drop of the rectangle on the list: the pair as built joins the list, and the bars are empty again. */
export function listDrop(s: PairsState): PairsState {
  const pair: Pair = [s.a, s.b];
  return own(s, PAIR, [s.n, s.pairs], pair, { pairs: [...s.pairs, pair], a: 0, b: 0, last: rectId(s) });
}
/** The state after one pair a x b is built and carried to the list in one go: for tests and callers that
 *  want a pair listed without the pulls (its record is the step's last drop alone). */
export function pinDrop(s: PairsState, a: number, b: number): PairsState {
  return listDrop({ ...s, a, b });
}
const canList = (s: PairsState) => s.a >= 1 && s.b >= 1;
function moves(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  for (const w of ["a", "b"] as const) for (let k = 0; k <= MAXSIDE; k++) if (k !== s[w]) out.push(pull(s, w, k));
  if (canList(s)) out.push(listDrop(s));
  return out;
}
const dragged = (to: PairsState): string => to.last as string;

// ---- drawing --------------------------------------------------------------------------------------------
/** A grid of a x b unit cells in cells of size c, with the tens drawn heavier. Its lines are paths, so the
 *  number of elements doesn't change with the sides (and nothing inside carries an id of its own, which
 *  would take it out of the piece it belongs to). */
function grid(a: number, b: number, c: number, fine: boolean): ReactElement[] {
  const w = a * c, h = b * c;
  // the same number of segments whatever the sides (the unused ones are a point at the corner), so the
  // drawing can move from one state to another
  let thin = "", thick = "";
  for (let i = 1; i < MAXSIDE; i++) {
    const v = fine && i < a ? `M${i * c} 0V${h}` : "M0 0V0", u = fine && i < b ? `M0 ${i * c}H${w}` : "M0 0H0";
    if (i % 10 === 0) thick += v + u; else thin += v + u;
  }
  return [
    <rect width={w} height={h} fill={COL.both.fill} />,
    <path d={thin} fill="none" stroke={COL.faint} strokeWidth={1} />,
    <path d={thick} fill="none" stroke={COL.muted} strokeWidth={1.6} />,
    <rect width={w} height={h} fill="none" stroke={COL.muted} strokeWidth={1.5} />,
    <line x1={0} x2={w} y1={0} y2={0} stroke={COL.a.line} strokeWidth={4} />,
    <line x1={0} x2={0} y1={0} y2={h} stroke={COL.b.line} strokeWidth={4} />,
  ];
}

const chip = (id: string, x: number, y: number, w: number, h: number, v: number, t: { fill: string; line: string }, size: number): ReactElement => (
  <g id={id} transform={translate(x, y)}>
    <rect width={w} height={h} rx={7} fill={t.fill} stroke={t.line} strokeWidth={1.5} />
    <text transform={translate(w / 2, h / 2 + size * 0.35)} textAnchor="middle" fontSize={size} fontFamily="monospace" fill={COL.ink}>{v}</text>
  </g>
);

const draggable: Draggable<PairsState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const els: ReactElement[] = [];

  // the number, unless a caller already shows it
  if (shows(s, "n")) els.push(
    <g id="card" transform={translate(CARD.x, CARD.y)}>
      <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );

  // the two bars, each with its tab: pulled out, the tab lays cells
  for (const w of ["a", "b"] as const) {
    const t = COL[w], y = BAR_Y[w], k = s[w];
    els.push(<text id={`lbl-${w}`} transform={translate(X0, y - 7)} fontSize={15} fill={t.line}>{w === "a" ? "across" : "down"}</text>);
    els.push(<g id={`track-${w}`} dragologyZIndex={-1}>{Array.from({ length: MAXSIDE }, (_, i) => <rect id={`e-${w}-${i}`} transform={translate(cellX(i), y)} width={U - 1} height={BH} fill="#ffffff" stroke={COL.faint} strokeWidth={1} />)}</g>);
    els.push(<g id={`bar-${w}`}>{Array.from({ length: k }, (_, i) => <rect id={`c-${w}-${i}`} transform={translate(cellX(i), y)} width={U - 1} height={BH} fill={t.fill} stroke={t.line} strokeWidth={1} />)}</g>);
    const cands = [s, ...Array.from({ length: MAXSIDE + 1 }, (_, j) => j).filter((j) => j !== k).map((j) => pull(s, w, j))];
    const spec = () => d.closest(cands).withFloating().whenFar(s, { gap: 160 });
    els.push(
      <g id={`h${w}`} transform={translate(endX(k) + 3, y)} dragologyZIndex={z(`h${w}`)} dragologyOnDrag={spec as never} style={{ cursor: "ew-resize" }}>
        <rect width={TAB} height={BH} rx={6} fill="#ffffff" stroke={t.line} strokeWidth={2} />
        <text transform={translate(TAB / 2, BH / 2 + 6)} textAnchor="middle" fontSize={18} fontFamily="monospace" fill={COL.ink}>{k}</text>
      </g>,
    );
  }

  // the place where the rectangle is made, and the list it is carried to
  els.push(<rect id="region" transform={translate(REG.x, REG.y)} width={REG.w} height={REG.h} rx={10} fill="none" stroke={COL.faint} strokeWidth={1.5} strokeDasharray="6 5" dragologyZIndex={-1} />);
  els.push(
    <g id="list" dragologyZIndex={-1}>
      <rect transform={translate(LIST.x, LIST.y)} width={LIST.w} height={LIST.h} rx={10} fill={COL.box} stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(LIST.x + 14, LIST.y - 8)} fontSize={16} fill={COL.muted}>pairs</text>
    </g>,
  );

  // the rectangle being made: carried to the list
  const rid = rectId(s);
  if (canList(s)) {
    const c = Math.min(30, (REG.w - 24) / s.a, (REG.h - 24) / s.b);
    const pos = { x: REG.x + (REG.w - s.a * c) / 2, y: REG.y + (REG.h - s.b * c) / 2 };
    const drop = listDrop(s);
    const spec = () => d.closest([drop, s]).whenFar(s, { gap: 300 }).with(blind(s)).withFloating();
    els.push(
      <g id={rid} transform={translate(pos.x, pos.y)} dragologyZIndex={z(rid)} dragologyOnDrag={spec as never} style={{ cursor: "grab" }}>
        {grid(s.a, s.b, c, c >= 4)}
      </g>,
    );
  }

  // the list: each pair as it was built, a small rectangle with its two sides as chips
  s.pairs.forEach(([a, b], i) => {
    const r = rowAt(i, s.pairs.length);
    const id = `pair-${i}`;
    const mw = 100, mh = r.h - 14;
    const c = Math.min(10, mw / a, mh / b);
    els.push(
      <g id={id} transform={translate(r.x + (mw - a * c) / 2, r.y + (mh + 14 - b * c) / 2)}>
        {grid(a, b, c, c >= 4)}
      </g>,
    );
    const ch = Math.min(40, r.h - 12), cy = r.y + (r.h - ch) / 2;
    els.push(chip(`${id}-0`, r.x + 114, cy, 42, ch, a, COL.a, 20));
    els.push(<text id={`${id}-x`} transform={translate(r.x + 160, cy + ch / 2 + 7)} fontSize={20} fill={COL.muted}>×</text>);
    els.push(chip(`${id}-1`, r.x + 176, cy, 42, ch, b, COL.b, 20));
  });
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.pairs.length ? s.pairs : undefined),
  resultPieces: (s) => s.pairs.flatMap((p, i) => [
    { id: `pair-${i}`, value: p },
    { id: `pair-${i}-0`, value: p[0] },
    { id: `pair-${i}-1`, value: p[1] },
  ]),
  size: { w: 760, h: 560 },
};
