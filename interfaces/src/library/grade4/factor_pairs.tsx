// The component of `factor_pairs` (grade 4): every factor pair of a whole number n (1 to 100), each listed once.
// Notes 163 (the tests) and 169 (the framework).
//
// The picture is the number as a heap of n unit tiles, and a frame to deal them into. The frame is r rows by c
// columns; the tiles go into it row by row, as many as fit, and what is left stays in the heap. The frame has two
// handles: the bottom one sets the rows r, the right one sets the columns c. A pair is found by choosing r and
// stretching the frame to the c it takes, then keeping the frame: its card, "r x c", is carried to the list.
//
// Own steps (the judge has no rule for this skill, so the rules are decided here, from the definition):
//   fp.partner  stretch the right handle (the bottom handle's drags are `part`s of it: they choose the rows).
//               inputs [n, r], result c, the columns the player stretched the frame to. Right when r x c = n.
//               Base (the quotient fact_quotient: n = b x q, b 1 to 9, q 0 to 9) when r is 1 to 9, divides n and
//               n / r is at most 9: the player chose r, and the component sets c = n / r wherever the handle is
//               let go. Otherwise the player supplies c by how far the handle is pulled. The gesture is the
//               same on every value.
//   fp.list     carry the card "r x c" to the list. inputs [n, the list before, r, c], result the list with [r, c]
//               added. Never base: whether this frame is worth keeping, and whether that pair is already in the
//               list, is the player's to see. Right when r x c = n and neither [r, c] nor [c, r] is already in
//               the list. Any card goes to the list as it is.
// Not a step with a drag: stopping (every pair found is read off the list when the result is judged).
//
// While a handle is held, the rest of the screen shows the frame as it was (`blind`), so where the drop leaves
// the tiles shows only once it is let go.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, blind, own, part, shows, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Pair = [number, number];
type Ghost = { x: number; y: number };
export type PairsState = ComponentState & {
  n: number;
  r: number; // rows of the frame
  c: number; // columns of the frame
  pairs: Pair[]; // the list, in the order kept
  last?: string; // the piece of the last drop
  g?: Ghost; // where the card is, in a preview of its drop
};

export const PARTNER = "fp.partner";
export const LIST = "fp.list";

// ---- layout ---------------------------------------------------------------------------------------------
const FX = 76, FY = 270; // the frame's top-left corner
const rmax = (n: number) => Math.min(n, 10); // the smaller side of a pair is at most 10
const cmax = (n: number) => n;
/** A tile's side: every column the frame can have, and every row, fits. */
const unit = (n: number) => Math.max(6, Math.min(32, Math.floor(800 / cmax(n)), Math.floor(300 / rmax(n))));
const HEAP = { x: 30, y: 86 };
const heapCols = (n: number) => Math.ceil(Math.sqrt(2 * n));
const CARD = { x: 30, y: 10, w: 130, h: 62 };
const TOK = { x: 190, y: 20, w: 150, h: 46 };
const LISTBOX = { x: 370, y: 10, w: 510, h: 236 };
const PW = 156, PH = 44;
const slotAt = (j: number) => ({ x: LISTBOX.x + 12 + (j % 3) * (PW + 8), y: LISTBOX.y + 34 + Math.floor(j / 3) * (PH + 8) });

/** A tile's place: in the frame's cell if the frame holds it, else in the heap, a little off its cell by a fixed jiggle. */
function tileAt(s: PairsState, i: number): { x: number; y: number } {
  const u = unit(s.n);
  if (i < Math.min(s.n, s.r * s.c)) return { x: FX + (i % s.c) * u, y: FY + Math.floor(i / s.c) * u };
  const hc = heapCols(s.n), cell = u * 1.5;
  const jx = ((i * 37) % 11) / 11 - 0.5, jy = ((i * 53) % 13) / 13 - 0.5;
  return { x: HEAP.x + (i % hc) * cell + jx * u * 0.5, y: HEAP.y + Math.floor(i / hc) * cell + jy * u * 0.5 };
}

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, r: 1, c: 1, pairs: [] as Pair[] });
}

/** Whether the quotient step on these values is the base's (fact_quotient: n = b x q, b 1 to 9, q 0 to 9). */
export function isBase(n: number, r: number): boolean {
  return r >= 1 && r <= 9 && n % r === 0 && n / r <= 9;
}

// ---- what each drop leads to (every target state is built with `own` or `part`) --------------------------
/** The drop of the bottom handle: the frame gets r rows. */
export const rowsDrop = (s: PairsState, r: number): PairsState => part(s, PARTNER, { r, last: "hr", g: undefined });
/** The drop of the right handle, wherever it is let go at column c: where the step is base, the quotient. */
export const colsDrop = (s: PairsState, c: number): PairsState => {
  const to = isBase(s.n, s.r) ? s.n / s.r : c;
  return own(s, PARTNER, [s.n, s.r], to, { c: to, last: "hc", g: undefined });
};
const slotCenter = (j: number) => ({ x: slotAt(j).x + PW / 2, y: slotAt(j).y + PH / 2 });
/** The drop of the card "r x c" on the list: [r, c] is listed, and the frame is cleared for the next one. */
export const keepDrop = (s: PairsState): PairsState =>
  own(s, LIST, [s.n, s.pairs, s.r, s.c], [...s.pairs, [s.r, s.c]], { pairs: [...s.pairs, [s.r, s.c]], r: 1, c: 1, last: "tok" });
/** One pair listed straight away: the keep drop of a frame set to [a, b]. */
export const pinDrop = (s: PairsState, a: number, b: number): PairsState => keepDrop({ ...s, r: a, c: b });

const rowCands = (s: PairsState) => Array.from({ length: rmax(s.n) }, (_, i) => rowsDrop(s, i + 1));
const colCands = (s: PairsState) => (isBase(s.n, s.r) ? [colsDrop(s, 1)] : Array.from({ length: cmax(s.n) }, (_, i) => colsDrop(s, i + 1)));
function moves(s: PairsState): PairsState[] {
  return [...rowCands(s), ...colCands(s), keepDrop(s)];
}
const dragged = (to: PairsState): string => to.last as string;

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", tile: "#bfdbfe", tileLine: "#2563eb", handle: "#fde68a", handleLine: "#b45309", box: "#f8fafc" };

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const els: ReactElement[] = [];
  const u = unit(s.n);
  const z = (id: string) => (draggedId === id ? "/1" : false);

  // the number, unless a caller already shows it
  if (shows(s, "n")) els.push(
    <g id="card" transform={translate(CARD.x, CARD.y)}>
      <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );

  // the two rulers: one tick to a tile, along the frame's top and left side
  const ticks: ReactElement[] = [];
  for (let k = 0; k <= cmax(s.n); k++) {
    const big = k % 10 === 0, mid = k % 5 === 0;
    ticks.push(<line x1={FX + k * u} x2={FX + k * u} y1={FY - 4} y2={FY - (big ? 12 : mid ? 9 : 6)} stroke={COL.line} strokeWidth={1} />);
    if (big && k > 0) ticks.push(<text transform={translate(FX + k * u, FY - 16)} textAnchor="middle" fontSize={11} fill={COL.muted}>{k}</text>);
  }
  for (let k = 0; k <= rmax(s.n); k++) {
    const big = k % 5 === 0;
    ticks.push(<line x1={FX - 4} x2={FX - (big ? 12 : 6)} y1={FY + k * u} y2={FY + k * u} stroke={COL.line} strokeWidth={1} />);
    if (big && k > 0) ticks.push(<text transform={translate(FX - 16, FY + k * u + 4)} textAnchor="end" fontSize={11} fill={COL.muted}>{k}</text>);
  }
  els.push(<g id="rulers">{ticks}</g>);

  // the frame: its cells, outlined
  const lines: string[] = [];
  for (let i = 1; i < s.c; i++) lines.push(`M${FX + i * u} ${FY}V${FY + s.r * u}`);
  for (let j = 1; j < s.r; j++) lines.push(`M${FX} ${FY + j * u}H${FX + s.c * u}`);
  els.push(
    <g id="frame">
      <rect transform={translate(FX, FY)} width={s.c * u} height={s.r * u} fill="#ffffff" stroke={COL.muted} strokeWidth={1.5} />
      <path d={lines.join("")} stroke={COL.faint} strokeWidth={1} fill="none" />
    </g>,
  );

  // the tiles: in the frame, or in the heap
  for (let i = 0; i < s.n; i++) {
    const p = tileAt(s, i);
    els.push(<rect id={`t-${i}`} transform={translate(p.x, p.y)} width={u - 1.5} height={u - 1.5} rx={Math.min(3, u / 6)} fill={COL.tile} stroke={COL.tileLine} strokeWidth={1} style={{ pointerEvents: "none" }} />);
  }

  // the handles: bottom sets rows, right sets columns; blind while held (the screen keeps the frame as it was)
  const hw = 16;
  const rowsSpec = () => d.closest(rowCands(s)).with(blind(s)).withFloating();
  const colsSpec = () => d.closest(colCands(s)).with(blind(s)).withFloating();
  const barW = 34, barH = Math.max(s.r * u, 36);
  els.push(
    <g id="hr" transform={translate(FX - 68, FY + s.r * u - hw / 2)} dragologyZIndex={z("hr")} dragologyOnDrag={rowsSpec as never} style={{ cursor: "ns-resize" }}>
      <rect width={barW} height={hw} rx={5} fill={COL.handle} stroke={COL.handleLine} strokeWidth={1.5} />
      <text transform={translate(barW / 2, hw - 4)} textAnchor="middle" fontSize={11} fill={COL.ink}>rows</text>
    </g>,
  );
  els.push(
    <g id="hc" transform={translate(FX + s.c * u + 4, FY)} dragologyZIndex={z("hc")} dragologyOnDrag={colsSpec as never} style={{ cursor: "ew-resize" }}>
      <rect width={hw} height={barH} rx={5} fill={COL.handle} stroke={COL.handleLine} strokeWidth={1.5} />
      <text transform={`${translate(hw / 2 + 4, barH / 2)} rotate(-90)`} textAnchor="middle" fontSize={12} fill={COL.ink}>cols</text>
    </g>,
  );

  // the list: each pair kept, as a card holding its two sides
  els.push(
    <g id="list" transform={translate(LISTBOX.x, LISTBOX.y)}>
      <rect width={LISTBOX.w} height={LISTBOX.h} rx={10} fill={COL.box} stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(12, 22)} fontSize={15} fill={COL.muted}>pairs</text>
    </g>,
  );
  const shownPairs = s.g ? s.pairs.length - 1 : s.pairs.length;
  s.pairs.slice(0, shownPairs).forEach((p, j) => {
    const at = slotAt(j);
    els.push(
      <g id={`pair-${j}`} transform={translate(at.x, at.y)}>
        <rect width={PW} height={PH} rx={8} fill="#ffffff" stroke={COL.ink} strokeWidth={1.5} />
        <g id={`pair-${j}-0`} transform={translate(8, 6)}>
          <rect width={56} height={PH - 12} rx={6} fill="#dbeafe" stroke="#2563eb" strokeWidth={1.2} />
          <text transform={translate(28, 24)} textAnchor="middle" fontSize={20} fontFamily="monospace" fill={COL.ink}>{p[0]}</text>
        </g>
        <text transform={translate(PW / 2, 29)} textAnchor="middle" fontSize={18} fill={COL.muted}>×</text>
        <g id={`pair-${j}-1`} transform={translate(PW - 64, 6)}>
          <rect width={56} height={PH - 12} rx={6} fill="#dcfce7" stroke="#15803d" strokeWidth={1.2} />
          <text transform={translate(28, 24)} textAnchor="middle" fontSize={20} fontFamily="monospace" fill={COL.ink}>{p[1]}</text>
        </g>
      </g>,
    );
  });

  // the card of the frame, "r x c": carried to the list to keep the pair
  const shownDims: Pair = s.g ? s.pairs[s.pairs.length - 1] : [s.r, s.c];
  const at = s.g ? { x: s.g.x - PW / 2, y: s.g.y - PH / 2 } : TOK;
  const tokSpec = () => d.closest([{ ...keepDrop(s), g: slotCenter(s.pairs.length) }]).whenFar(s, { gap: 260 }).withFloating().onDrop((p: PairsState) => ({ ...p, g: undefined }));
  if (!s.g) els.push(<rect id="tok-home" transform={translate(TOK.x, TOK.y)} width={TOK.w} height={TOK.h} rx={9} fill="none" stroke={COL.faint} strokeWidth={2} strokeDasharray="6 5" />);
  els.push(
    <g id="tok" transform={translate(at.x, at.y)} dragologyZIndex={z("tok")} dragologyOnDrag={tokSpec as never} style={{ cursor: "grab" }}>
      <rect width={s.g ? PW : TOK.w} height={s.g ? PH : TOK.h} rx={9} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate((s.g ? PW : TOK.w) / 2, (s.g ? PH : TOK.h) / 2 + 8)} textAnchor="middle" fontSize={s.g ? 20 : 24} fontFamily="monospace" fill={COL.ink}>{shownDims[0]} × {shownDims[1]}</text>
    </g>,
  );
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.pairs.length ? s.pairs : undefined),
  resultPieces: (s) => s.pairs.flatMap((p, j) => [
    { id: `pair-${j}`, value: p },
    { id: `pair-${j}-0`, value: p[0] },
    { id: `pair-${j}-1`, value: p[1] },
  ]),
  size: { w: 900, h: 600 },
};
