// The component of `factor_pairs` (grade 4): every factor pair of a number, each listed once. Notes 163 (the
// tests) and 169 (the framework).
//
// The method (the skill's rules `trial` and `collect`): try each whole number k from 1 up to the last whose square
// is at most n; where k is a factor, pair it with n divided by it; the pairs found are the result.
//
// The picture: a shelf of ten rods, 1 to 10 (a rod is a column of that many unit squares, its number under it), a
// bin "not a factor", and a bench "factor". A rod laid on the bench becomes the first column of an array: k rows,
// with a handle on its right that pulls out more columns, as many as the hand lays. At the left of each array on
// the bench: "q × k", the two numbers of the pair as they now stand (q the columns laid). The number n is a card;
// nothing on the screen is n squares long, so nothing shows where a rod's columns would end at n, or whether
// they would: no ruler, no mark.
//
// Own steps, each one drag (what the player supplies in each is what could be wrong):
//   fp.trial    carry a rod to the bench ("k is a factor") or to the bin ("it is not"). inputs [n, k], result true
//               or false by where the rod is let go: rule `trial`. The two places are the two ways of sorting a
//               tried number, the same whatever n and k are, and while the rod is held the rest of the screen keeps
//               what it was (blind), so nothing says which is right. The player supplies the division: whether
//               n ÷ k leaves nothing over. They are not places that stand for the step's possible results: the
//               result is the sorting itself, a finite set of two, reached by working the numbers.
//   fp.collect  pull the handle of an array on the bench: its columns become as many as the hand lays. inputs [n, k],
//               result the pair [k, columns laid]: rule `collect`'s pair for k. The player supplies n ÷ k as a
//               count of columns. There is no ruler or mark along the pull and no place stands for a count: the
//               columns appear only as the hand lays them, and the readout of the count is hidden while the handle
//               is held. The unit squares can be counted, and counting what is built is the player's own check.
// The result is the list of the pairs on the bench, in the order the rods were laid there. Which k to try and when
// to stop (the last k whose square is at most n) are the player's: ten rods are always there, and every pair of
// a number up to 100 has a side of at most 10.
//
// What the component does by itself, each predictable at a glance and none working anything out: a rod let go on
// the bench becomes the first column of a new array in the next place down, and one let go in the bin rests in the
// next place there; a rod leaves its place on the shelf empty; a pulled handle lays whole columns under the hand;
// the number at the left of an array reads off the columns laid (it hides while the handle is held).
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, blind, own, shows, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Pair = number[];
export type Lane = { k: number; q: number };
export type PairsState = ComponentState & {
  n: number;
  /** Rods carried to the bin "not a factor", in the order they were put there. */
  bin: number[];
  /** Rods carried to the bench, each with the columns laid, in the order they were put there. */
  bench: Lane[];
  /** The id of the piece the last drop moved. */
  piece?: string;
  /** In a preview of a drop only: where the piece being dragged would be drawn (the middle of the place it would go to). */
  g?: { id: string; x: number; y: number };
};

export const TRIAL = "fp.trial";
export const COLLECT = "fp.collect";
const RODS = 10; // the rods on the shelf: every pair of a number up to 100 has a side of at most 10
const MAXQ = 100; // the most columns a handle can lay

/** Whether a trial on these values is the base's, read from the base list's words: `fact_quotient` takes n = b × q with
 *  b from 1 to 9 and q from 0 to 9, and `one_digit_product` takes factors 0 to 9, so whether k (at most 9) divides n
 *  (at most 81) is read off the one-digit tables. Above that, and for k = 10, it is the player's. The component
 *  carries both kinds out the same way: nothing before the move tells them apart. */
export function isBase(rule: string, inputs: number[]): boolean {
  if (rule !== TRIAL) return false; // a pair is never read off the tables: it is a count the player builds
  const [n, k] = inputs;
  return k <= 9 && n <= 81;
}

// ---- layout ---------------------------------------------------------------------------------------------
const C = 8; // one unit square
const SHELF = { x: 6, y: 54, w: 500, h: 118 };
const BIN = { x: 518, y: 54, w: 436, h: 118 };
const BASE_Y = 150; // the rods stand on this line, on the shelf and in the bin
const BENCH = { x: 6, y: 182, w: 948, h: 498 };
const X0 = 132; // where an array starts
const shelfX = (k: number) => 26 + (k - 1) * 48;
const binX = (j: number) => BIN.x + 24 + j * 40;
const slotH = (k: number) => Math.max(C * k, 22) + 6;
const laneTop = (s: PairsState, i: number) => BENCH.y + 12 + s.bench.slice(0, i).reduce((a, l) => a + slotH(l.k), 0);

const place = (s: PairsState, k: number): { zone: "shelf" | "bin" | "bench"; i: number } => {
  const b = s.bench.findIndex((l) => l.k === k);
  if (b >= 0) return { zone: "bench", i: b };
  const j = s.bin.indexOf(k);
  return j >= 0 ? { zone: "bin", i: j } : { zone: "shelf", i: k - 1 };
};

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, bin: [] as number[], bench: [] as Lane[] });
}

// ---- what each drop leads to (every target state is built with `own`) -----------------------------------
/** Rod k carried to the bench (true) or to the bin (false): the trial of k on n. */
export function carryDrop(s: PairsState, k: number, toBench: boolean): PairsState {
  const bin = s.bin.filter((x) => x !== k), bench = s.bench.filter((l) => l.k !== k);
  return own(s, TRIAL, [s.n, k], toBench, toBench ? { bin, bench: [...bench, { k, q: 1 }], piece: `rod-${k}` } : { bin: [...bin, k], bench, piece: `rod-${k}` });
}
/** The handle of the array of rod k let go with q columns laid. */
export function pullDrop(s: PairsState, k: number, q: number): PairsState {
  return own(s, COLLECT, [s.n, k], [k, q], { bench: s.bench.map((l) => (l.k === k ? { ...l, q } : l)), piece: `h-${k}` });
}
/** Rod a carried to the bench and its handle pulled to b columns: two drops, for a caller's tests. */
export const layPair = (s: PairsState, a: number, b: number): PairsState => pullDrop(carryDrop(s, a, true), a, b);
/** The drops of rod k: to the bench and to the bin, wherever it is, except where it already is. */
export function rodDrops(s: PairsState, k: number): PairsState[] {
  const z = place(s, k).zone;
  return [...(z === "bench" ? [] : [carryDrop(s, k, true)]), ...(z === "bin" ? [] : [carryDrop(s, k, false)])];
}
/** The drops of the handle of rod k's array: every count of columns but the one laid. */
export function handleDrops(s: PairsState, k: number): PairsState[] {
  const cur = s.bench.find((l) => l.k === k)?.q;
  const out: PairsState[] = [];
  for (let q = 1; q <= MAXQ; q++) if (q !== cur) out.push(pullDrop(s, k, q));
  return out;
}
function moves(s: PairsState): PairsState[] {
  const rods = Array.from({ length: RODS }, (_, i) => i + 1);
  return [...rods.flatMap((k) => rodDrops(s, k)), ...s.bench.flatMap((l) => handleDrops(s, l.k))];
}
const dragged = (to: PairsState): string => to.piece as string;

const pairsOf = (s: PairsState): Pair[] => s.bench.map((l) => [l.k, l.q]);

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", zone: "#f8fafc", rod: "#2563eb", cell: "#bfdbfe", grid: "#60a5fa", five: "#1d4ed8" };

const draggable: Draggable<PairsState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const els: ReactElement[] = [];

  els.push(
    <defs>
      <pattern id="cells" width={C} height={C} patternUnits="userSpaceOnUse"><path d={`M ${C} 0 V ${C} H 0`} fill="none" stroke={COL.grid} strokeWidth={1} /></pattern>
      <pattern id="fives" width={5 * C} height={C} patternUnits="userSpaceOnUse"><path d={`M ${5 * C} 0 V ${C}`} fill="none" stroke={COL.five} strokeWidth={2} /></pattern>
    </defs>,
  );

  // the number, unless a caller already shows it
  if (shows(s, "n")) els.push(
    <g id="card" transform={translate(20, 4)}>
      <rect width={130} height={44} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(65, 33)} textAnchor="middle" fontSize={30} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );

  // the places a rod is carried to
  els.push(
    <g id="shelf" transform={translate(SHELF.x, SHELF.y)}>
      <rect width={SHELF.w} height={SHELF.h} rx={10} fill={COL.zone} stroke={COL.line} strokeWidth={1.5} />
    </g>,
    <g id="bin" transform={translate(BIN.x, BIN.y)}>
      <rect width={BIN.w} height={BIN.h} rx={10} fill={COL.zone} stroke={COL.line} strokeWidth={1.5} strokeDasharray="7 5" />
      <text transform={translate(BIN.w - 12, 22)} textAnchor="end" fontSize={16} fill={COL.muted}>not a factor</text>
    </g>,
    <g id="bench" transform={translate(BENCH.x, BENCH.y)}>
      <rect width={BENCH.w} height={BENCH.h} rx={10} fill="#ffffff" stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(BENCH.w - 12, BENCH.h - 12)} textAnchor="end" fontSize={16} fill={COL.muted}>factor</text>
    </g>,
  );

  // a rod: its column of squares (and its number under it, on the shelf and in the bin; at its left, on the bench)
  const rod = (k: number): ReactElement => {
    const p = place(s, k);
    const h = C * k;
    const ghosts = rodDrops(s, k).map((t) => ({ ...t, g: { id: `rod-${k}`, ...(t.bin.includes(k) ? { x: BIN.x + BIN.w / 2, y: BIN.y + BIN.h / 2 } : { x: BENCH.x + BENCH.w / 2, y: BENCH.y + BENCH.h / 2 }) } }));
    const drag = () => d.closest([...ghosts, s]).with(blind(s)).withFloating().whenFar(s, { gap: 300 }).onDrop((t: PairsState) => ({ ...t, g: undefined }));
    let at: { x: number; y: number };
    if (s.g?.id === `rod-${k}`) at = { x: s.g.x, y: s.g.y - h / 2 };
    else if (p.zone === "shelf") at = { x: shelfX(k), y: BASE_Y - h };
    else if (p.zone === "bin") at = { x: binX(p.i), y: BASE_Y - h };
    else at = { x: X0, y: laneTop(s, p.i) + (slotH(k) - 8 - h) / 2 };
    const onBench = p.zone === "bench";
    return (
      <g id={`rod-${k}`} transform={translate(at.x, at.y)} dragologyZIndex={z(`rod-${k}`)} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
        <rect transform={translate(onBench ? -56 : -14, -6)} width={onBench ? 56 + C + 4 : 36} height={h + (onBench ? 12 : 30)} rx={4} fill="#ffffff" fillOpacity={0.01} />
        <rect transform={translate(-54, h / 2 - 15)} width={46} height={30} rx={8} fill="#ffffff" fillOpacity={onBench ? 1 : 0} stroke={COL.ink} strokeOpacity={onBench ? 1 : 0} strokeWidth={2} style={onBench ? undefined : { pointerEvents: "none" }} />
        <rect width={C} height={h} fill={COL.rod} stroke={COL.five} strokeWidth={1} />
        <text data-rodn={k} transform={onBench ? translate(-31, h / 2 + 8) : translate(C / 2, h + 18)} textAnchor="middle" fontSize={onBench ? 24 : 17} fontFamily="monospace" fill={COL.ink}>{k}</text>
      </g>
    );
  };

  // the arrays on the bench: under their rods, with the handle on the right and the count read off at the left
  s.bench.forEach((l, i) => {
    const h = C * l.k;
    const top = laneTop(s, i) + (slotH(l.k) - 8 - h) / 2;
    const pulling = draggedId === `h-${l.k}`;
    els.push(
      <g id={`array-${l.k}`} transform={translate(X0, top)}>
        <rect width={C * l.q} height={h} fill={COL.cell} />
        <rect width={C * l.q} height={h} fill="url(#cells)" />
        <rect width={C * l.q} height={h} fill="url(#fives)" />
        <rect width={C * l.q} height={h} fill="none" stroke={COL.five} strokeWidth={1.5} />
      </g>,
      <g id={`q-${l.k}`} transform={translate(6, top + h / 2 - 15)}>
        <rect width={46} height={30} rx={8} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
        <text transform={translate(23, 22)} textAnchor="middle" fontSize={20} fontFamily="monospace" fill={COL.ink}>{pulling ? "…" : l.q}</text>
      </g>,
      <g id={`times-${l.k}`} transform={translate(65, top + h / 2 + 7)}>
        <text textAnchor="middle" fontSize={20} fill={COL.muted}>×</text>
      </g>,
    );
    const drag = () => d.closest([...handleDrops(s, l.k), s]).whenFar(s, { gap: 70 });
    els.push(
      <g id={`h-${l.k}`} transform={translate(X0 + C * l.q + 3, top + h / 2 - Math.max(h, 18) / 2)} dragologyZIndex={z(`h-${l.k}`)} dragologyOnDrag={drag as never} style={{ cursor: "ew-resize" }}>
        <rect width={14} height={Math.max(h, 18)} rx={4} fill="#e2e8f0" stroke={COL.muted} strokeWidth={1.5} />
        <text transform={translate(7, Math.max(h, 18) / 2 + 5)} textAnchor="middle" fontSize={15} fill={COL.ink}>›</text>
      </g>,
    );
  });
  for (let k = 1; k <= RODS; k++) els.push(rod(k));
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.bench.length ? pairsOf(s) : undefined),
  resultPieces: (s) => s.bench.flatMap((l) => [{ id: `rod-${l.k}`, value: l.k }, { id: `q-${l.k}`, value: l.q }]),
  size: { w: 960, h: 690 },
};
