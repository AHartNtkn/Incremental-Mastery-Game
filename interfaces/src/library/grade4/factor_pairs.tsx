// The component of `factor_pairs` (grade 4): every pair of whole numbers whose product is the number, each listed
// once, found by trying 1, 2, 3, ... and pairing each factor with the number divided by it. Notes 163 (the
// tests) and 169 (the framework).
//
// The picture: the number is a card. Numbers to try arrive one at a time at the gate, as a strip of that many
// cells with its numeral, always the next whole number (1, 2, 3, ...: nothing about it is chosen or worked out).
// The player carries the strip to one of two places: the bench, "a factor", or the bin, "not a factor". At the
// bench its handle waits below it; pulling the handle deals out rows of the strip, k cells wide, ten rows to a
// block, one row for each step of the pull, and wherever the hand lets go is how many rows were dealt. Nothing
// on the screen marks where to stop: the number is only a numeral on its card, not a length or a shape to fill,
// so how many rows make k times as many cells as the number is the player's to work out. When it lets go, the
// strip and its rows become a pair, k and the rows dealt, in the tray on the right, as two chips with their
// "x"; the next number then arrives. Nothing stops the player when the squares pass the number: when to stop
// trying is the player's too.
//
// Own steps, the rules of the skill (skills.json), one drag each:
//   trial     carry a strip to a bin. inputs [n, k], result true (carried to "a factor") or false (to "not a
//             factor"). Never base: whether k divides n is not a fact the base list gives (`fact_quotient` takes
//             a number already known to be b x q), and nothing on the screen tells which bin; while the strip
//             is held the rest of the screen keeps showing what it showed (`blind`). The player supplies the
//             verdict by which bin the strip goes to, a finite set: a yes or a no, reached by moving the
//             number's own piece.
//   collect   pull the handle of the strip at the bench: k paired with the rows dealt. inputs [n, k, the pairs
//             found before], result those pairs and [k, q]. The player supplies q, how many rows they deal,
//             by their own work out of n and k: not by choosing among places for results (a pull has no
//             numbered places or ticks, and the rows only show what was dealt), and the length of the pull has
//             no mark at the number. Where k is a factor this is the base's `rectangle_area_relation` ("the other
//             side as area / side"), and where k <= 9 and q <= 9 `fact_quotient` too (`isBase`); the player
//             takes the step the same either way, nothing is done for it.
// The result is the list of pairs, in the order they were made. Its pieces: each pair's two chips
// (`pair-<i>-0`, `pair-<i>-1`), each in its own place in the tray (`slot-<i>`).
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, blind, own, shows, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Pair = [number, number];
export type PairsState = ComponentState & {
  n: number;
  /** The numbers sent on so far (the last whole number whose strip has been carried to a bin or pulled out). */
  t: number;
  /** Whether the next number's strip is at the gate or at the bench, waiting for its rows. */
  phase: "try" | "deal";
  /** The pairs made, in order. */
  pairs: Pair[];
  /** The numbers carried to "not a factor", in order. */
  no: number[];
  /** Only while the handle is held: the rows dealt at the hand (the drop clears it). */
  rows?: number;
};

export const TRIAL = "trial";
export const COLLECT = "collect";
const MAXK = 100; // the strips go up to the largest number the skill takes
const MAXQ = 100; // most rows one pull can deal: the same for every number

/** Whether an own step on these values is the base's (the brief's reading of the base list): a trial never;
 *  a collect whose k is a factor of n (the other side of a rectangle from its area and one side), and also a fact
 *  quotient when k and q are one digit. */
export function isBase(rule: string, inputs: Value[], result: Value): boolean {
  if (rule !== COLLECT) return false;
  const [n, k] = inputs as [number, number];
  const q = (result as Pair[])[(result as Pair[]).length - 1][1];
  return k * q === n;
}

// ---- layout ---------------------------------------------------------------------------------------------
const CARD = { x: 30, y: 10, w: 130, h: 62 };
const GATE = { x: 30, y: 112 };
const LAB = { w: 40, h: 26 }; // a numeral's chip
const BIN = { x: 330, y: 92, w: 250, h: 100 };
const BENCH = { x: 20, y: 204, w: 560, h: 388 };
const STRIP_AT_BENCH = { x: 36, y: 246 };
const TRAY = { x: 600, y: 10, w: 290, h: 580 };
const GAP = 12;

const cellG = (k: number) => Math.min(12, 250 / k); // a cell at the gate
const cellB = (k: number) => Math.max(4, Math.min(14, Math.floor(480 / (3 * k)))); // a cell on the bench
const rowsPerBlock = 10;
const blockW = (k: number) => k * cellB(k);
const perLine = (k: number) => Math.max(1, Math.floor((BENCH.w - 40 + GAP) / (blockW(k) + GAP)));
const Y0 = STRIP_AT_BENCH.y + 44;
/** Where row j (from 0) of the dealt rows sits on the bench: its top-left corner. */
const rowAt = (k: number, j: number) => {
  const b = Math.floor(j / rowsPerBlock), r = j % rowsPerBlock, L = perLine(k);
  return { x: STRIP_AT_BENCH.x + (b % L) * (blockW(k) + GAP), y: Y0 + Math.floor(b / L) * (rowsPerBlock * cellB(k) + 18) + r * cellB(k) };
};
const binAt = (j: number) => ({ x: BIN.x + 10 + (j % 5) * 46, y: BIN.y + 30 + Math.floor(j / 5) * 34 });
const slotAt = (i: number) => ({ x: TRAY.x + 10 + (i % 2) * 140, y: TRAY.y + 40 + Math.floor(i / 2) * 66 });

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, t: 0, phase: "try" as const, pairs: [] as Pair[], no: [] as number[] });
}

const current = (s: PairsState) => s.t + 1; // the number whose strip is at the gate or the bench
/** The number whose strip is at the bench: the one being dealt, or (while the handle is held) the one it is dealt for. */
const benchK = (s: PairsState): number | undefined => (s.rows !== undefined ? s.t : s.phase === "deal" ? current(s) : undefined);
const gateK = (s: PairsState): number | undefined => (s.phase === "try" && s.rows === undefined && current(s) <= MAXK ? current(s) : undefined);

// ---- what each drop leads to (every target state is built with `own`) -----------------------------------
/** The drop of the strip at the gate on a bin: the verdict. */
export function trialDrop(s: PairsState, factor: boolean): PairsState {
  const k = current(s);
  return own(s, TRIAL, [s.n, k], factor, factor ? { phase: "deal" } : { t: k, no: [...s.no, k] });
}
/** The drop of the handle after `q` rows: the pair [k, q] made. While held, the state shows the rows (`rows`). */
export function pullDrop(s: PairsState, q: number): PairsState {
  const k = current(s);
  return own(s, COLLECT, [s.n, k, s.pairs], [...s.pairs, [k, q]], { t: k, phase: "try", pairs: [...s.pairs, [k, q]], rows: q });
}
export function pullDrops(s: PairsState): PairsState[] {
  return s.phase === "deal" ? Array.from({ length: MAXQ }, (_, i) => pullDrop(s, i + 1)) : [];
}
/** A pair that was dropped, as it stands once let go. */
export const settled = (s: PairsState): PairsState => ({ ...s, rows: undefined });
/** Test and look helper: the pair k x q made from where the work stands: every number before k carried to
 *  "not a factor", k carried to "a factor", its handle let go after q rows. */
export const pinDrop = (s: PairsState, k: number, q: number): PairsState => {
  let c = s;
  while (current(c) < k && c.phase === "try") c = trialDrop(c, false);
  if (c.phase === "try") c = trialDrop(c, true);
  return settled(pullDrop(c, q));
};

function moves(s: PairsState): PairsState[] {
  return s.phase === "deal" ? pullDrops(s) : current(s) <= MAXK ? [trialDrop(s, true), trialDrop(s, false)] : [];
}
function dragged(to: PairsState): string {
  const r = to.steps[to.steps.length - 1];
  if (r.kind !== "own") return "pull";
  return r.rule === COLLECT ? "pull" : `strip-${(r.inputs as number[])[1]}`;
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", cell: "#dbeafe", cellLine: "#2563eb", row: "#e0ecff", bin: "#f1f5f9", bench: "#fafafa" };

const dividers = (k: number, cs: number, h: number) =>
  Array.from({ length: k - 1 }, (_, j) => `M ${(j + 1) * cs} 0 V ${h}`).join(" ") || "M 0 0 V 0";

const draggable: Draggable<PairsState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const els: ReactElement[] = [];

  // the places: the number's card, the bin, the bench, the tray
  if (shows(s, "n"))
    els.push(
      <g id="card" transform={translate(CARD.x, CARD.y)}>
        <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
        <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
      </g>,
    );
  els.push(
    <g id="bin" dragologyZIndex={-1} transform={translate(BIN.x, BIN.y)}>
      <rect width={BIN.w} height={BIN.h} rx={12} fill={COL.bin} stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(12, 20)} fontSize={15} fill={COL.muted}>not a factor</text>
    </g>,
    <g id="bench" dragologyZIndex={-1} transform={translate(BENCH.x, BENCH.y)}>
      <rect width={BENCH.w} height={BENCH.h} rx={12} fill={COL.bench} stroke={COL.line} strokeWidth={1.5} />
    </g>,
    <g id="well" dragologyZIndex={-1} transform={translate(STRIP_AT_BENCH.x - 4, STRIP_AT_BENCH.y - 4)}>
      <rect width={LAB.w + 8} height={LAB.h + 8} rx={8} fill="none" stroke={COL.faint} strokeWidth={1.5} strokeDasharray="6 5" />
      <text transform={translate(0, -8)} fontSize={15} fill={COL.muted}>a factor</text>
    </g>,
    <g id="tray" dragologyZIndex={-1} transform={translate(TRAY.x, TRAY.y)}>
      <rect width={TRAY.w} height={TRAY.h} rx={12} fill="#ffffff" stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(12, 24)} fontSize={15} fill={COL.muted}>pairs</text>
    </g>,
    <g id="gate" dragologyZIndex={-1} transform={translate(GATE.x - 8, GATE.y - 6)}>
      <rect width={LAB.w + 16 + 220} height={LAB.h + 12} rx={8} fill="none" stroke={COL.faint} strokeWidth={1.5} strokeDasharray="6 5" />
    </g>,
  );

  // a strip: its numeral and its k cells, at a place and cell size
  const strip = (k: number, x: number, y: number, cs: number, drag: (() => unknown) | undefined, hide = false) => (
    <g id={`strip-${k}`} transform={translate(x, y)} dragologyZIndex={z(`strip-${k}`)} {...(drag ? { dragologyOnDrag: drag as never } : {})} style={{ cursor: drag ? "grab" : "default" }}>
      <g>
        <rect width={LAB.w} height={LAB.h} rx={6} fill="#ffffff" stroke={COL.ink} strokeWidth={1.5} />
        <text transform={translate(LAB.w / 2, 19)} textAnchor="middle" fontSize={16} fontFamily="monospace" fill={COL.ink}>{k}</text>
      </g>
      <g transform={`${translate(LAB.w + 8, 1)} scale(${hide ? 0.001 : 1})`}>
        <rect width={k * cs} height={24} fill={COL.cell} stroke={COL.cellLine} strokeWidth={1.5} />
        <path d={dividers(k, cs, 24)} stroke={COL.cellLine} strokeWidth={1} fill="none" />
      </g>
    </g>
  );

  // the strip at the gate: carried to a bin
  const g = gateK(s);
  if (g !== undefined) {
    const drops = [trialDrop(s, true), trialDrop(s, false)];
    els.push(strip(g, GATE.x, GATE.y, cellG(g), () => d.closest(drops).with(blind(s)).withFloating().whenFar(s, { gap: 150 })));
  }

  // the numbers carried to the bin: each strip shrunk to its numeral
  s.no.forEach((k, j) => {
    const p = binAt(j);
    els.push(strip(k, p.x, p.y, cellG(k), undefined, true));
  });

  // the strip at the bench, its dealt rows and its handle
  const b = benchK(s);
  if (b !== undefined) {
    const cs = cellB(b);
    els.push(strip(b, STRIP_AT_BENCH.x, STRIP_AT_BENCH.y, cs, undefined));
    const q = s.rows ?? 0;
    for (let j = 0; j < q; j++) {
      const p = rowAt(b, j);
      els.push(
        <g id={`row-${j}`} transform={translate(p.x, p.y)}>
          <rect width={b * cs} height={cs} fill={COL.row} stroke={COL.cellLine} strokeWidth={1} />
          <path d={dividers(b, cs, cs)} stroke={COL.cellLine} strokeWidth={0.6} fill="none" />
        </g>,
      );
    }
    const p = rowAt(b, q);
    const hw = Math.max(b * cs, 44), hh = Math.max(cs, 18);
    const drops = pullDrops(s);
    els.push(
      <g id="pull" transform={translate(p.x, p.y)} dragologyZIndex={z("pull")}
        {...(s.rows === undefined ? { dragologyOnDrag: (() => d.closest(drops).withFloating().whenFar(s, { gap: 90 }).onDrop(settled as never)) as never } : {})}
        style={{ cursor: "grab" }}>
        <rect width={hw} height={hh} rx={4} fill="#ffffff" fillOpacity={0.9} stroke={COL.cellLine} strokeWidth={1.5} strokeDasharray="5 4" />
        <text transform={translate(hw / 2, hh / 2 + 5)} textAnchor="middle" fontSize={14} fill={COL.muted}>↓</text>
      </g>,
    );
    if (q > 0)
      els.push(<text id="rows-count" transform={translate(BENCH.x + BENCH.w - 14, BENCH.y + 24)} textAnchor="end" fontSize={15} fill={COL.muted}>{q} {q === 1 ? "row" : "rows"}</text>);
  }

  // the pairs made (the one being dealt, while its handle is held, is not in the tray yet)
  const shown = s.rows !== undefined ? s.pairs.length - 1 : s.pairs.length;
  for (let i = 0; i < shown; i++) {
    const p = slotAt(i), [a, c] = s.pairs[i];
    els.push(
      <g id={`slot-${i}`} dragologyZIndex={-1} transform={translate(p.x, p.y)}>
        <rect width={130} height={58} rx={8} fill="#f8fafc" stroke={COL.line} strokeWidth={1.5} />
        <text transform={translate(65, 36)} textAnchor="middle" fontSize={20} fill={COL.muted}>×</text>
      </g>,
      ...[a, c].map((v, j) => (
        <g id={`pair-${i}-${j}`} transform={translate(p.x + 8 + j * 70, p.y + 9)}>
          <rect width={48} height={40} rx={7} fill="#ffffff" stroke={COL.ink} strokeWidth={1.5} />
          <text transform={translate(24, 28)} textAnchor="middle" fontSize={22} fontFamily="monospace" fill={COL.ink}>{v}</text>
        </g>
      )),
    );
  }
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.pairs.length ? s.pairs : undefined),
  resultPieces: (s) => s.pairs.flatMap((p, i) => p.map((v, j) => ({ id: `pair-${i}-${j}`, value: v }))),
  size: { w: 900, h: 600 },
};
