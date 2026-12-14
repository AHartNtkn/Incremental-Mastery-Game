// The component of `factor_pairs` (grade 4): every pair of whole numbers whose product is a given number n.
// Notes 163 (the tests) and 169 (the framework).
//
// n is a strip of n unit tiles. A pair is a rectangle made of exactly those tiles, so trying a number d means
// laying the n tiles out in rows of d and seeing whether they come out even. The skill's own steps are decided
// here (its definition lists none, `own_steps` is empty and the step library has no entry for it; the rule
// names below are this component's own):
//
//   fp.divide  Pull the corner handle of the pad out to the right and down: d columns, q rows. The player
//              chooses d (the number to try). Whether the step is the base's depends on its values, as the
//              base entry `fact_quotient` takes them (b from 1 to 9, quotient 0 to 9; `isBase` below): where
//              d is 1 to 9 and n ÷ d is at most 9, the component works out the quotient: it lays the tiles in
//              full rows of d, however far down the handle was pulled, and what does not make a full row stays
//              loose. Otherwise the player supplies the quotient, by how many rows the handle is pulled
//              down: that many rows of d are laid from the n tiles, in order, and the tiles run out or are
//              left over as they fall. Record: inputs [n, d], result q (the rows laid).
//   fp.pair    Drag a laid rectangle onto the tray of pairs: the pair d × q is written there, whether or not
//              the rectangle used all n tiles. The player supplies the decision that this is a pair of n;
//              the component writes down the two numbers the rectangle has. Record: inputs [n, d, q], result
//              [d, q].
//
// Nothing is judged: a rectangle that fell short, ran over or left tiles loose is laid as it falls, and a
// pair is written the same whether or not it multiplies to n. The pad is drawn with unit lines and no numbers:
// the number of rows pulled is counted off it, it is not read from a scale.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Value } from "../framework";

/** A laid rectangle: d columns, q rows asked for; `placed` of the n tiles lie in it (row by row), `loose` do not. */
type Try = { id: string; d: number; q: number; placed: number; loose: number };
type Ghost = { id: string; x: number; y: number };
export type PairsState = ComponentState & {
  n: number;
  tries: Try[];
  pairs: [number, number][];
  k: number; // rectangles laid so far, for their ids
  held?: Try; // in a preview of a pair's drop, the rectangle being carried
  g?: Ghost; // where the dragged piece sits in a preview of a drop (cleared when the drop lands)
};

// ---- layout ---------------------------------------------------------------------------------------------
const STRIP = { x: 110, y: 30, w: 760, h: 22 };
const PAD = { x: 50, y: 120, w: 290, h: 440 };
const TRIES = { x: 370, y: 110, w: 280, h: 450 };
const TRAY = { x: 680, y: 110, w: 200, h: 450 };

/** Widest column and tallest row count the pad reaches: wide enough for the numbers up to a little past
 *  the square root of n and for every divisor's pair, tall enough for n rows (at most 120). */
export const maxD = (n: number) => Math.max(12, Math.ceil(Math.sqrt(n)) + 4);
export const maxQ = (n: number) => Math.min(Math.max(n, 12), 120);
const unitX = (n: number) => PAD.w / maxD(n);
const unitY = (n: number) => PAD.h / maxQ(n);
const handleAt = (n: number, d: number, q: number) => ({ x: PAD.x + d * unitX(n), y: PAD.y + q * unitY(n) });

/** Whether `fp.divide` on these values is the base's (`fact_quotient`: the divisor 1 to 9, the quotient 0 to 9). */
export function isBase(n: number, d: number): boolean {
  return d >= 1 && d <= 9 && Math.floor(n / d) <= 9;
}

// ---- what each drop leads to (every target state is built with `own`, so every drop is recorded) ---------
/** The tiles laid: in full rows where the step is base, else q rows of d, from the n tiles in order. */
export function lay(s: PairsState, d: number, q: number): Try {
  const rows = isBase(s.n, d) ? Math.floor(s.n / d) : q;
  const placed = Math.min(s.n, d * rows);
  return { id: `t-${s.k}`, d, q: rows, placed, loose: s.n - placed };
}
export function layDrop(s: PairsState, d: number, q: number): PairsState {
  const t = lay(s, d, q);
  const p = handleAt(s.n, d, q);
  return { ...own(s, "fp.divide", [s.n, d], t.q, { tries: [...s.tries, t], k: s.k + 1 }), g: { id: "corner", ...p } };
}
const trayPos = (i: number) => ({ x: TRAY.x + 14 + Math.floor(i / 14) * 90, y: TRAY.y + 44 + (i % 14) * 30 });
export function pairDrop(s: PairsState, t: Try): PairsState {
  const p = trayPos(s.pairs.length);
  return { ...own(s, "fp.pair", [s.n, t.d, t.q], [t.d, t.q], { tries: s.tries.filter((x) => x.id !== t.id), pairs: [...s.pairs, [t.d, t.q] as [number, number]] }), held: t, g: { id: t.id, x: p.x, y: p.y } };
}

function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, tries: [] as Try[], pairs: [] as [number, number][], k: 0 });
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#e2e8f0", tile: "#bfdbfe", tileLine: "#2563eb", loose: "#fde68a", looseLine: "#b45309", pair: "#dcfce7", pairLine: "#15803d" };

/** The size of one slot for `c` rectangles, the largest that lets them all be shown. */
function slotSize(c: number): number {
  for (const sz of [220, 160, 120, 90, 70, 56, 44, 34]) {
    const cols = Math.floor(TRIES.w / sz), rows = Math.floor(TRIES.h / (sz + 16));
    if (cols * rows >= c) return sz;
  }
  return 26;
}
const slotPos = (i: number, c: number) => {
  const sz = slotSize(c), cols = Math.floor(TRIES.w / sz);
  return { x: TRIES.x + (i % cols) * sz, y: TRIES.y + Math.floor(i / cols) * (sz + 16), sz };
};

/** A laid rectangle, drawn in a slot of size sz (its top-left at 0, 0). */
function tryBody(t: Try, sz: number): ReactElement[] {
  const looseCols = t.loose > 0 ? Math.min(t.loose, 4) : 0, looseRows = Math.ceil(t.loose / 4);
  const cols = t.d + (looseCols ? looseCols + 1 : 0), rows = Math.max(t.q, looseRows, 1);
  const u = Math.min(14, (sz - 8) / cols, (sz - 8) / rows), pad = u > 4 ? 1 : 0.3;
  const out: ReactElement[] = [];
  const total = t.d * t.q;
  for (let i = 0; i < total; i++) {
    const filled = i < t.placed;
    out.push(<rect transform={translate((i % t.d) * u, Math.floor(i / t.d) * u)} width={u - pad} height={u - pad} fill={filled ? COL.tile : "none"} stroke={filled ? COL.tileLine : COL.line} strokeWidth={u > 6 ? 1 : 0.4} strokeDasharray={filled || u < 6 ? undefined : "2 2"} />);
  }
  for (let i = 0; i < t.loose; i++)
    out.push(<rect transform={translate((t.d + 1 + (i % 4)) * u, Math.floor(i / 4) * u)} width={u - pad} height={u - pad} fill={COL.loose} stroke={COL.looseLine} strokeWidth={u > 6 ? 1 : 0.4} />);
  out.push(<text transform={translate(0, rows * u + 14)} fontSize={13} fontFamily="monospace" fill={COL.muted}>{t.d} × {t.q}</text>);
  return [<rect width={sz - 4} height={sz + 10} fill="#ffffff" fillOpacity={0.01} />, ...out];
}

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: PairsState[], gap: number) => () => d.closest(cands).withFloating().whenFar(s, { gap }).onDrop((p: PairsState) => ({ ...p, g: undefined, held: undefined }));
  const els: ReactElement[] = [];
  const ux = unitX(s.n), uy = unitY(s.n);
  const D = maxD(s.n), Q = maxQ(s.n);

  // n: a strip of n unit tiles
  const ct = Math.min(22, STRIP.w / s.n);
  els.push(<text id="n-label" transform={translate(40, STRIP.y + 20)} fontSize={22} fontFamily="monospace" fill={COL.ink}>{s.n}</text>);
  const strip: ReactElement[] = [];
  for (let i = 0; i < s.n; i++) strip.push(<rect transform={translate(STRIP.x + i * ct, STRIP.y)} width={Math.max(ct - (ct > 4 ? 1 : 0.2), 0.5)} height={STRIP.h} fill={COL.tile} stroke={ct > 4 ? COL.tileLine : "none"} />);
  els.push(<g id="strip" dragologyZIndex={-1}>{strip}</g>);

  // the pad: unit lines, every fifth stronger, no numbers
  const grid: ReactElement[] = [<rect transform={translate(PAD.x, PAD.y)} width={PAD.w} height={PAD.h} fill="#ffffff" stroke={COL.line} />];
  for (let c = 1; c <= D; c++) grid.push(<line x1={PAD.x + c * ux} x2={PAD.x + c * ux} y1={PAD.y} y2={PAD.y + PAD.h} stroke={c % 5 === 0 ? COL.line : COL.faint} strokeWidth={c % 5 === 0 ? 1.2 : 1} />);
  for (let r = 1; r <= Q; r++) if (uy >= 4 || r % 5 === 0) grid.push(<line x1={PAD.x} x2={PAD.x + PAD.w} y1={PAD.y + r * uy} y2={PAD.y + r * uy} stroke={r % 5 === 0 ? COL.line : COL.faint} strokeWidth={r % 5 === 0 ? 1.2 : 1} />);
  els.push(<g id="pad" dragologyZIndex={-1}>{grid}</g>);

  // the corner handle: at home it frames one tile; in a preview it is where that drop puts it
  const shown = s.g && s.g.id === "corner" ? s.g : handleAt(s.n, 1, 1);
  els.push(<rect id="frame" transform={translate(PAD.x, PAD.y)} width={shown.x - PAD.x} height={shown.y - PAD.y} fill="#bfdbfe" fillOpacity={0.45} stroke={COL.tileLine} strokeWidth={1.5} />);
  els.push(
    <g id="corner" transform={translate(shown.x, shown.y)} dragologyZIndex={z("corner")} dragologyOnDrag={spec(Array.from({ length: D * Q }, (_, i) => layDrop(s, (i % D) + 1, Math.floor(i / D) + 1)), 70) as never} style={{ cursor: "grab" }}>
      <circle r={9} fill="#ffffff" stroke={COL.tileLine} strokeWidth={2} />
      <circle r={3} fill={COL.tileLine} />
    </g>,
  );
  els.push(<circle id="origin" cx={PAD.x} cy={PAD.y} r={3} fill={COL.ink} />);

  // the rectangles laid so far
  s.tries.forEach((t, i) => {
    const p = slotPos(i, s.tries.length);
    const at = p;
    els.push(
      <g id={t.id} transform={translate(at.x, at.y)} dragologyZIndex={z(t.id)} dragologyOnDrag={spec([pairDrop(s, t)], 140) as never} style={{ cursor: "grab" }}>
        {tryBody(t, p.sz)}
      </g>,
    );
  });

  if (s.held) {
    const sz = slotSize(s.tries.length + 1);
    els.push(<g id={s.held.id} transform={translate(s.g!.x, s.g!.y)} dragologyZIndex={z(s.held.id)}>{tryBody(s.held, sz)}</g>);
  }

  // the tray of pairs
  els.push(
    <g id="tray" dragologyZIndex={-1}>
      <rect transform={translate(TRAY.x, TRAY.y)} width={TRAY.w} height={TRAY.h} rx={8} fill="#f8fafc" stroke={COL.line} strokeDasharray="6 4" />
      <text transform={translate(TRAY.x + 14, TRAY.y + 26)} fontSize={14} fill={COL.muted}>pairs</text>
    </g>,
  );
  s.pairs.forEach(([a, b], i) => {
    const p = trayPos(i);
    els.push(
      <g id={`pair-${i}`} transform={translate(p.x, p.y)}>
        <rect width={80} height={24} rx={5} fill={COL.pair} stroke={COL.pairLine} />
        <text transform={translate(40, 17)} textAnchor="middle" fontSize={14} fontFamily="monospace" fill={COL.ink}>{a} × {b}</text>
      </g>,
    );
  });
  return <g>{els}</g>;
};

/** Every drop of a piece: the corner handle to any point of the pad, a rectangle to the tray. */
function moves(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  for (let d = 1; d <= maxD(s.n); d++) for (let q = 1; q <= maxQ(s.n); q++) out.push(layDrop(s, d, q));
  for (const t of s.tries) out.push(pairDrop(s, t));
  return out;
}

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: (to: PairsState) => to.g!.id,
  result: (s) => (s.pairs.length ? s.pairs : undefined),
};
