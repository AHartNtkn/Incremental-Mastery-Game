// The component of `factor_pairs` (grade 4): takes a whole number n, and its result is all pairs of whole
// numbers whose product is n. Notes 163 (the tests) and 169 (the framework).
//
// n is a heap of n unit tiles. Above the shelf is an empty frame on a grid of unit cells: the player grabs its
// corner and stretches it to K rows of q cells. When the corner is let go, the n tiles pour into the frame row
// by row, and the frame, filled, goes onto the shelf. The tiles show how the frame sits: it is filled exactly
// when K × q = n; where K × q is more, cells stay empty; where it is less, the tiles left over lie in a heap
// beside it. Nothing colours or judges it. The rectangles on the shelf are the result, as [K, q] pairs, in the
// order made.
//
// Own steps (the skill's definition names none; decided here, see the report of job 4):
//   fp.pair   one drag: the frame's corner stretched to K rows and q columns and let go. inputs [n, K], result
//             q. The player supplies both sides: K is the number tried, q its partner, so that K × q = n.
//             Base when it is a fact quotient (n = K × q with K from 1 to 9 and q from 0 to 9, `isBase`): there
//             the player chooses K by the row the corner is let go on, and the component works the partner
//             out (the frame lands on n ÷ K columns wherever along the row it was let go). Every row offers
//             the same drag before the drop, so nothing shows which rows are base, that is, which K divide n.
// Deciding whether a number tried has a partner, and when to stop trying, decide only what is made next; they
// have no drag of their own and show in which rectangles are on the shelf.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { and, inOrder, param, translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Value } from "../framework";

/** One rectangle on the shelf: K rows of q cells, with the n tiles poured into it. */
type Rect = { id: string; k: number; q: number };
export type PairsState = ComponentState & {
  n: number;
  rects: Rect[];
  next: number;
  /** The frame's corner, in cells from the grid's top-left corner (x columns, y rows); 0, 0 when not held. */
  drag: { x: number; y: number };
};

// ---- the rule, and where it is base -----------------------------------------------------------------------
export const RULE = "fp.pair";
/** Whether fp.pair on these values is the base's: a fact quotient, n = K × q with K from 1 to 9 and q from 0
 *  to 9 (base `fact_quotient`). */
export function isBase(rule: string, inputs: number[], result: number | null): boolean {
  if (rule !== RULE) return false;
  const [n, k] = inputs;
  return result !== null && k >= 1 && k <= 9 && result >= 0 && result <= 9 && k * result === n;
}
/** The partner the base rule gives K in n, where fp.pair on them is base; undefined where it isn't. */
export function basePartner(n: number, k: number): number | undefined {
  if (k < 1 || k > 9 || n % k !== 0) return undefined;
  const q = n / k;
  return isBase(RULE, [n, k], q) ? q : undefined;
}

// ---- layout ---------------------------------------------------------------------------------------------
const GX = 70, GY = 112; // the grid's top-left corner
const GW = 800, GH = 232; // room for the grid
const SHELF = { x: 70, y: 380, w: 800, h: 208 };
const HEAP = { x: 64, y: 50 };

/** A grid cell's side: the whole 1-by-n strip fits across. */
export const cellOf = (n: number) => Math.min(30, GW / Math.max(n, 1));
/** The grid's columns (every q up to n) and rows (as many as fit, at most n). */
export const colsOf = (n: number) => Math.max(n, 1);
export const rowsOf = (n: number) => Math.max(1, Math.min(n, Math.floor(GH / cellOf(n))));

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  const n = Math.max(0, Math.floor(Number(g.n)));
  return begin("factor_pairs", { n, rects: [] as Rect[], next: 0, drag: { x: 0, y: 0 } });
}

// ---- the one drop ---------------------------------------------------------------------------------------
/** The state the frame let go at K rows and q columns leads to: the rectangle on the shelf, its record. Where
 *  the step is base, the component gives the partner, whatever column the corner was let go at. */
export function land(s: PairsState, k: number, q: number): PairsState {
  const bq = basePartner(s.n, k);
  const qq = bq ?? q;
  const r: Rect = { id: `r-${s.next}`, k, q: qq };
  return own(s, RULE, [s.n, k], qq, { rects: [...s.rects, r], next: s.next + 1, drag: { x: 0, y: 0 } });
}

/** Every state one drop leads to: the frame let go at every K and q on the grid (one per base row). */
function moves(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  const R = rowsOf(s.n), C = colsOf(s.n);
  for (let k = 1; k <= R; k++) {
    if (basePartner(s.n, k) !== undefined) { out.push(land(s, k, 1)); continue; }
    for (let q = 1; q <= C; q++) out.push(land(s, k, q));
  }
  return out;
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#e2e8f0", grid: "#cbd5e1",
  tile: "#fcd34d", tileLine: "#b45309", frame: "#334155", knob: "#1e293b", empty: "#f8fafc",
};

/** Deterministic loose positions for m tiles in a heap (a sunflower spiral, so the heap has no rows). */
function heap(m: number, step: number): { x: number; y: number; a: number }[] {
  const out: { x: number; y: number; a: number }[] = [];
  for (let i = 0; i < m; i++) {
    const r = step * 0.62 * Math.sqrt(i + 0.5), t = i * 2.39996;
    out.push({ x: r * Math.cos(t), y: r * Math.sin(t), a: ((i * 37) % 31) - 15 });
  }
  return out;
}
const heapRadius = (m: number, step: number) => step * 0.62 * Math.sqrt(m) + step / 2;

/** One rectangle with the n tiles poured in, drawn with cells of side `s`; top-left at 0, 0. Its width, with
 *  the heap of tiles left over. */
function poured(r: Rect, n: number, s: number): { el: ReactElement; w: number; h: number } {
  const cells = r.k * r.q, inside = Math.min(n, cells), over = n - inside;
  const els: ReactElement[] = [];
  const t = Math.max(0.5, s * 0.08); // the gap around a tile
  for (let i = 0; i < cells; i++) {
    const row = Math.floor(i / r.q), col = i % r.q;
    const full = i < inside;
    els.push(<rect id={`${r.id}-c${i}`} transform={translate(col * s + t, row * s + t)} width={s - 2 * t} height={s - 2 * t} rx={Math.min(3, s / 6)}
      fill={full ? COL.tile : COL.empty} stroke={full ? COL.tileLine : COL.line} strokeWidth={s > 10 ? 1 : 0.5} strokeDasharray={full ? undefined : `${Math.max(1, s / 8)} ${Math.max(1, s / 8)}`} />);
  }
  els.push(<rect id={`${r.id}-edge`} width={r.q * s} height={r.k * s} fill="none" stroke={COL.frame} strokeWidth={2} />);
  let w = r.q * s, h = r.k * s;
  if (over > 0) {
    const rad = heapRadius(over, s), cx = r.q * s + 10 + rad, cy = Math.max(rad, (r.k * s) / 2);
    heap(over, s).forEach((p, i) => els.push(
      <rect id={`${r.id}-o${i}`} transform={translate(cx + p.x - s / 2 + t, cy + p.y - s / 2 + t) + ` rotate(${p.a} ${s / 2 - t} ${s / 2 - t})`} width={s - 2 * t} height={s - 2 * t} rx={Math.min(3, s / 6)} fill={COL.tile} stroke={COL.tileLine} strokeWidth={s > 10 ? 1 : 0.5} />,
    ));
    w = r.q * s + 10 + 2 * rad;
    h = Math.max(h, 2 * rad);
  }
  return { el: <g>{els}</g>, w, h };
}

/** Where each rectangle of the shelf sits, and the cell side they are drawn with: left to right, wrapping, as
 *  large as fits. */
function shelfLayout(s: PairsState): { cell: number; at: { x: number; y: number }[] } {
  const LABEL = 18, GAP = 22;
  let cell = Math.min(cellOf(s.n), 22);
  for (;;) {
    const at: { x: number; y: number }[] = [];
    let x = 0, y = 0, rowH = 0;
    for (const r of s.rects) {
      const { w, h } = poured(r, s.n, cell);
      if (x > 0 && x + w > SHELF.w) { x = 0; y += rowH + LABEL + GAP; rowH = 0; }
      at.push({ x, y });
      x += Math.max(w, 44) + GAP; rowH = Math.max(rowH, h);
    }
    if (y + rowH + LABEL <= SHELF.h || cell <= 1.5) return { cell, at };
    cell *= 0.9;
  }
}

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const n = s.n, c = cellOf(n), R = rowsOf(n), C = colsOf(n);
  const els: ReactElement[] = [];

  // the number: a heap of n tiles, and its numeral
  const hs = Math.min(7, 60 / Math.max(Math.sqrt(n), 1));
  els.push(
    <g id="heap" transform={translate(HEAP.x, HEAP.y)}>
      {heap(n, hs).map((p, i) => <rect transform={translate(p.x - hs / 2, p.y - hs / 2) + ` rotate(${p.a} ${hs / 2} ${hs / 2})`} width={hs * 0.86} height={hs * 0.86} rx={1} fill={COL.tile} stroke={COL.tileLine} strokeWidth={0.6} />)}
    </g>,
  );
  els.push(<text id="numeral" transform={translate(HEAP.x + heapRadius(n, hs) + 18, HEAP.y + 13)} fontSize={36} fontFamily="monospace" fill={COL.ink}>{n}</text>);

  // the grid, with its rulers
  const grid: ReactElement[] = [];
  grid.push(<rect width={C * c} height={R * c} fill="#ffffff" stroke={COL.grid} />);
  const thin = c < 9;
  for (let j = 1; j < C; j++) if (!thin || j % 5 === 0) grid.push(<line x1={j * c} x2={j * c} y1={0} y2={R * c} stroke={j % 10 === 0 ? COL.line : COL.faint} strokeWidth={1} />);
  for (let i = 1; i < R; i++) if (!thin || i % 5 === 0) grid.push(<line x1={0} x2={C * c} y1={i * c} y2={i * c} stroke={i % 10 === 0 ? COL.line : COL.faint} strokeWidth={1} />);
  const every = c >= 22 ? 1 : c >= 12 ? 2 : 5;
  for (let j = 1; j <= C; j++) if (j === 1 || j % every === 0) grid.push(<text transform={translate((j - 0.5) * c, -6)} textAnchor="middle" fontSize={11} fontFamily="monospace" fill={COL.muted}>{j}</text>);
  for (let i = 1; i <= R; i++) if (i === 1 || i % every === 0) grid.push(<text transform={translate(-6, (i - 0.5) * c + 4)} textAnchor="end" fontSize={11} fontFamily="monospace" fill={COL.muted}>{i}</text>);
  els.push(<g id="grid" transform={translate(GX, GY)} dragologyZIndex={-1}>{grid}</g>);

  // the frame while it is stretched: its outline at the cells the corner is nearest, and its sides
  const held = s.drag.x !== 0 || s.drag.y !== 0;
  const fk = Math.round(s.drag.y), fq = Math.round(s.drag.x);
  if (held && fk > 0 && fq > 0) {
    els.push(
      <g id={`r-${s.next}`} transform={translate(GX, GY)}>
        <g><rect id={`r-${s.next}-edge`} width={fq * c} height={fk * c} fill="#f1f5f9" fillOpacity={0.6} stroke={COL.frame} strokeWidth={2.5} /></g>
      </g>,
    );
    els.push(<text id="frame-size" transform={translate(GX + fq * c + 14, GY + fk * c + 22)} fontSize={18} fontFamily="monospace" fill={COL.ink}>{`${fk} × ${fq}`}</text>);
  }

  // the corner: the one piece the player moves
  const spec = () => d.vary(s, [param("drag", "x"), param("drag", "y")], {
    constraint: (t: PairsState) => and(...inOrder([0, t.drag.x, C]), ...inOrder([0, t.drag.y, R])),
  }).onDrop((p: PairsState) => {
    const k = Math.round(p.drag.y), q = Math.round(p.drag.x);
    return k > 0 && q > 0 ? land(s, k, q) : { ...s, drag: { x: 0, y: 0 } };
  });
  els.push(
    <g id="knob" transform={translate(GX + s.drag.x * c, GY + s.drag.y * c)} dragologyZIndex={draggedId === "knob" ? "/1" : false} dragologyOnDrag={spec as never} style={{ cursor: "nwse-resize" }}>
      <circle r={11} fill={COL.knob} stroke="#ffffff" strokeWidth={2} />
      <path d="M -4 -4 L 4 4 M 4 0 L 4 4 L 0 4" stroke="#ffffff" strokeWidth={1.8} fill="none" />
    </g>,
  );

  // the shelf: the rectangles made, filled
  els.push(<line id="shelf-rule" x1={SHELF.x} x2={SHELF.x + SHELF.w} y1={SHELF.y - 16} y2={SHELF.y - 16} stroke={COL.grid} />);
  const L = shelfLayout(s);
  s.rects.forEach((r, i) => {
    const p = poured(r, n, L.cell), at = L.at[i];
    els.push(
      <g id={r.id} transform={translate(SHELF.x + at.x, SHELF.y + at.y)}>
        {p.el}
        <text id={`${r.id}-size`} transform={translate(0, r.k * L.cell + 15)} fontSize={13} fontFamily="monospace" fill={COL.muted}>{`${r.k} × ${r.q}`}</text>
      </g>,
    );
  });

  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: () => "knob",
  result: (s) => (s.rects.length ? s.rects.map((r) => [r.k, r.q]) : undefined),
};
