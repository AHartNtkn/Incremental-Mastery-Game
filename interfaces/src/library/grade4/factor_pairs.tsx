// The component of `factor_pairs` (grade 4): all the pairs of whole numbers whose product is a given number.
// Notes 163 (the tests) and 169 (the framework).
//
// The number is a ribbon of n unit tiles. The player folds it: a tab cut along the ribbon sets how long a row is,
// a handle pulled down from that row sets how many rows are made from the ribbon, and a block that is a pair is
// carried to the shelf. The tiles show what the player's moves produced by how they sit: the rows take their tiles
// from the front of the ribbon; the tiles that are left stay on the ribbon; where the rows reach past the end,
// the cells have no tile. No count of tiles left or missing is written anywhere.
//
// The skill's definition lists no own steps, so these are decided from the skill and the governing documents:
// the method tries a row length, finds how many rows it makes (a pair when none are left over, else goes on) and
// writes the pair down. Own steps, and their rules:
//   fp.rows  [n, a] -> q   (a drag of the tab: `part`, then a pull of the handle: `own`.) How many rows of a
//                    tiles the n tiles make. The row length a is only chosen; the player supplies q by how
//                    far the handle is pulled. Right when q is the most rows that can be made (a x q at most n,
//                    a x (q + 1) more). Where a divides n evenly it is the fact n / a. Base (fact_quotient) when
//                    n = a x q with a 1 to 9 and q 0 to 9: the handle then gives that q wherever it ends, and no
//                    other, and nothing is drawn differently before the move (`isBase`). Otherwise q is the
//                    player's, from 1 to as many rows as the screen holds.
//   fp.keep  [n, a, q] -> [least, greatest]   (one drag: the block to the shelf.) The pair written down. The
//                    player decides to keep a block, whether or not it used the ribbon exactly. Right when
//                    a x q = n. Never base.
// Not a drag: knowing they are all found. The player stops when they have all of them (the result is the shelf).
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, part, type ComponentDef, type ComponentState, type Givens } from "../framework";

export type Kept = { a: number; q: number };
export type PairsState = ComponentState & {
  n: number;
  a?: number; // the row length chosen with the tab
  q?: number; // the rows pulled out
  shelf: Kept[];
};

// ---- layout ---------------------------------------------------------------------------------------------
const X0 = 30, RIB_Y = 34, RIB_H = 26, RIB_W = 840;
const BX = 36, BY = 112, BH = 330; // the block's corner, and the height rows can use
const SHELF = { x: 30, y: 474, w: 840, h: 116 };
const BANDS = [36, 28, 22, 18, 14, 11, 9, 7, 6, 5, 4, 3, 2];

const ribCell = (n: number) => Math.min(30, RIB_W / n);
/** The side of one tile in the block: fits every row count a pull can give, in steps so no size tells the count. */
export function tileSide(n: number, a: number): number {
  const lim = Math.min(36, (RIB_W - 60) / a, BH / (Math.ceil(n / a) + 2));
  return BANDS.find((b) => b <= lim) ?? 2;
}
/** The most rows a pull can give. */
export const maxRows = (n: number, a: number) => Math.floor(BH / tileSide(n, a));

/** Whether fp.rows is the base's (fact_quotient) on these values: n = a x q, a 1 to 9, q 0 to 9. */
export function isBase(rule: string, inputs: number[], result: number): boolean {
  if (rule !== "fp.rows") return false;
  const [n, a] = inputs;
  return a >= 1 && a <= 9 && n % a === 0 && n / a <= 9 && result === n / a;
}
/** The rows the n tiles make in rows of a. */
export const rowsOf = (n: number, a: number) => Math.floor(n / a);

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Givens): PairsState {
  const v = typeof g.n === "number" ? g.n : (Object.values(g).find((x) => typeof x === "number") as number);
  return begin("factor_pairs", { n: v, shelf: [] as Kept[] });
}

// ---- what each drop leads to (every target state is built with `own` or `part`) -------------------------
const range = (lo: number, hi: number) => Array.from({ length: Math.max(0, hi - lo + 1) }, (_, i) => lo + i);
const pair = (k: Kept): [number, number] => [Math.min(k.a, k.q), Math.max(k.a, k.q)];

/** The tab: any row length 1 to n. Starting a row length starts a new attempt. */
function tabMoves(s: PairsState): PairsState[] {
  return range(1, s.n).map((a) => part(s, "fp.rows", { a, q: undefined }));
}
/** The handle: where the step is base, the rows the rule gives; else 1 .. as many rows as fit. */
function handleMoves(s: PairsState): PairsState[] {
  if (s.a === undefined) return [];
  const { n, a } = s;
  const qs = isBase("fp.rows", [n, a], rowsOf(n, a)) ? [rowsOf(n, a)] : range(1, maxRows(n, a));
  return qs.map((q) => own(s, "fp.rows", [n, a], q, { q }));
}
/** The block, carried to the shelf. */
function keepMoves(s: PairsState): PairsState[] {
  if (s.a === undefined || s.q === undefined) return [];
  const k: Kept = { a: s.a, q: s.q };
  return [own(s, "fp.keep", [s.n, s.a, s.q], pair(k), { shelf: [...s.shelf, k], a: undefined, q: undefined })];
}
function moves(s: PairsState): PairsState[] {
  return [...tabMoves(s), ...handleMoves(s), ...keepMoves(s)];
}
/** The piece a drop dragged, by the record it left. */
function dragged(to: PairsState): string {
  const r = to.steps[to.steps.length - 1];
  return r.kind === "part" ? "tab" : r.kind === "own" && r.rule === "fp.keep" ? "block" : "handle";
}

// ---- drawing --------------------------------------------------------------------------------------------
const C = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", head: "#e2e8f0",
  fill: "#dbeafe", edge: "#2563eb", cut: "#b45309", cutFill: "#fef3c7",
};

/** `cols` x `rows` cells of side `s` from the top-left, the first `have` of them (row by row) with a tile. */
function cells(cols: number, rows: number, have: number, s: number, mark?: number): ReactElement[] {
  const out: ReactElement[] = [];
  for (let r = 0; r < rows; r++)
    for (let c = 0; c < cols; c++) {
      const k = r * cols + c, tile = k < have;
      out.push(
        <rect transform={translate(c * s, r * s)} width={s} height={s} fill={tile ? C.fill : "none"} stroke={tile ? C.edge : C.line}
          strokeWidth={tile ? 1 : 1} strokeDasharray={tile ? undefined : "3 2"} opacity={mark !== undefined && k >= mark ? 0.55 : 1} />,
      );
    }
  return out;
}

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: PairsState[]) => () => d.closest(cands).withFloating();
  const els: ReactElement[] = [];
  const { n, a, q } = s;
  const cw = ribCell(n);
  const used = a !== undefined && q !== undefined ? a * q : 0;

  // the ribbon of n tiles: the ones the rows took are gone, the rest stay
  const rib: ReactElement[] = [];
  for (let i = 0; i < n; i++) {
    const gone = i < used, seg = a !== undefined && q === undefined && i < a;
    rib.push(
      <rect transform={translate(X0 + i * cw, RIB_Y)} width={cw} height={RIB_H} fill={gone ? "none" : C.fill} stroke={gone ? C.line : seg ? C.cut : C.edge}
        strokeWidth={seg ? 2 : 1} strokeDasharray={gone ? "3 2" : undefined} />,
    );
  }
  els.push(<g id="ribbon" dragologyZIndex={-1}>{rib}</g>);

  // the tab, cut along the ribbon at the row length (at the start until one is chosen)
  const tx = X0 + (a ?? 0) * cw;
  els.push(
    <g id="tab" transform={translate(tx, RIB_Y)} dragologyZIndex={z("tab")} dragologyOnDrag={spec(tabMoves(s)) as never} style={{ cursor: "ew-resize" }}>
      <line x1={0} x2={0} y1={-6} y2={RIB_H + 10} stroke={C.cut} strokeWidth={2.5} />
      <rect transform={translate(-11, RIB_H + 10)} width={22} height={18} rx={4} fill={C.cutFill} stroke={C.cut} strokeWidth={1.5} />
      <text transform={translate(0, RIB_H + 24)} textAnchor="middle" fontSize={13} fill={C.ink}>✂</text>
    </g>,
  );

  // the rows made from the ribbon, and the handle that pulls out more
  if (a !== undefined) {
    const qe = q ?? 1, side = tileSide(n, a), have = Math.max(0, Math.min(n, a * qe));
    const body = (
      <g id={q === undefined ? "segment" : "block"} transform={translate(BX, BY)} dragologyZIndex={z("block")}
        {...(q === undefined ? {} : { dragologyOnDrag: (() => d.closest(keepMoves(s)).withFloating().whenFar(s, { gap: 220 })) as never })}
        style={{ cursor: q === undefined ? "default" : "grab" }}>
        {cells(a, qe, have, side)}
      </g>
    );
    els.push(body);
    els.push(<text id="lbl-a" transform={translate(BX + (a * side) / 2, BY - 8)} textAnchor="middle" fontSize={14} fontFamily="monospace" fill={C.muted}>{a}</text>);
    if (q !== undefined) els.push(<text id="lbl-q" transform={translate(BX - 8, BY + (qe * side) / 2 + 5)} textAnchor="end" fontSize={14} fontFamily="monospace" fill={C.muted}>{qe}</text>);
    els.push(
      <g id="handle" transform={translate(BX + (a * side) / 2, BY + qe * side + 16)} dragologyZIndex={z("handle")} dragologyOnDrag={spec(handleMoves(s)) as never} style={{ cursor: "ns-resize" }}>
        <rect transform={translate(-16, -9)} width={32} height={18} rx={5} fill={C.head} stroke={C.line} strokeWidth={1.5} />
        <text transform={translate(0, 5)} textAnchor="middle" fontSize={14} fill={C.ink}>⌄</text>
      </g>,
    );
  }

  // the shelf of pairs kept
  els.push(<rect id="shelf" transform={translate(SHELF.x, SHELF.y)} width={SHELF.w} height={SHELF.h} rx={8} fill="#f8fafc" stroke={C.line} strokeDasharray="6 4" dragologyZIndex={-1} />);
  // every kept block is drawn with the same tile size, so a long thin pair and a square one stay comparable;
  // the size shrinks only as far as the pairs kept need to sit side by side along the shelf
  const LABEL = 66, maxLo = s.shelf.reduce((m, k) => Math.max(m, pair(k)[0]), 1);
  const slot = (hi: number, t: number) => Math.max(hi * t, LABEL) + 12;
  let t = Math.min(10, (SHELF.h - 34) / maxLo);
  while (t > 0.5 && s.shelf.reduce((w, k) => w + slot(pair(k)[1], t), 0) > SHELF.w - 24) t -= 0.25;
  const justKept = s.steps.length > 0 && s.steps[s.steps.length - 1].kind === "own" && (s.steps[s.steps.length - 1] as { rule: string }).rule === "fp.keep";
  let kx = SHELF.x + 12;
  s.shelf.forEach((k, i) => {
    const [lo, hi] = pair(k); // a kept block is turned so its long side lies along the shelf
    const id = justKept && i === s.shelf.length - 1 ? "block" : `kept-${i}`;
    els.push(
      <g id={id} transform={translate(kx, SHELF.y + 10)} dragologyZIndex={z(id)}>
        {cells(hi, lo, lo * hi, t)}
        <text transform={translate(0, lo * t + 16)} fontSize={13} fontFamily="monospace" fill={C.ink}>{lo} × {hi}</text>
      </g>,
    );
    kx += slot(hi, t);
  });
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.shelf.length ? s.shelf.map(pair).sort((x, y) => x[0] - y[0] || x[1] - y[1]) : undefined),
};
