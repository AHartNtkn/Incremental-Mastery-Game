// The component of `factor_pairs` (grade 4): every factor pair of a whole number, each listed once. Notes 163
// (the tests) and 169 (the framework).
//
// The picture: a corner board, and a list. Every rectangle on the board starts at its top-left corner, and the
// board is ruled in units, numbered along its top (across) and its left side (down). The player holds the pin
// that sits in the corner, stretches a rectangle out of it like a rubber band, and lets go at the rectangle's
// far corner: that rectangle, a across and b down, is laid on the board and listed as the pair a x b. Nothing
// says what its area is or whether it is the number: the player reads a x b against the number themselves.
// What the drops leave shows by how the pieces sit: the rectangles of one number's pairs all reach the same
// curve, so one of another area sticks out of it or falls short; each laid rectangle shows, dashed, itself
// turned on its side, so a pair laid again the other way round lands on a shape already there (a x b and b x a
// are one pair); and a number times itself is the one rectangle that is its own turned shape.
//
// The board shows as many units as fit at a size a hand can aim at; where the number is larger than that, two
// sliders, under the board and beside it, move the view along in tens (a drop that belongs to no skill). They
// follow only what the player pulls, so they say nothing of where a pair lies.
//
// The skill contains no other skill and its definition lists no own-step rules, so its one step is decided
// here, from the definition ("every factor pair, each listed once") and the base list:
//   fac.partner   drag the pin to a grid point and let go: the pair a x b is laid and listed. inputs
//                 [n, a, the pairs listed before], result b. a is where across the pin is let go (the player's
//                 choice of what to try), b is where down. Right when a x b = n and the pair is not listed yet,
//                 either way round. Base where n / a is a fact quotient (a from 1 to 9, n = a x q with q from 1
//                 to 9): the component then lays the rectangle n / a down wherever the pin is let go in that
//                 column. While the pin is held nothing but the stretched rectangle and its two sides show, the
//                 same on every column, so nothing before the drop tells base columns, or divisors, from others.
//                 Elsewhere the player supplies b by how far down the pin is let go.
// Not a step with a drag: stopping. The list is the result; a player who stops early hands in a short list,
// and one who tries past the point where pairs repeat lays shapes already on the board.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { param, translate } from "dragology";
import { begin, move, own, shows, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Pair = [number, number];
export type PairsState = ComponentState & {
  n: number;
  pairs: Pair[]; // the list, in the order laid, each as laid (across, down)
  a0: number; // the view: the first unit across shown is a0 + 1
  b0: number; // and down
  g?: { x: number; y: number }; // the pin while it is held, in pixels from the board's corner
  pa?: number; // the across slider while it is held (a continuous a0)
  pb?: number; // the down slider while it is held
  slid?: "a" | "b"; // the slider the last view drop moved
};

export const PARTNER = "fac.partner";

// ---- layout ---------------------------------------------------------------------------------------------
const X0 = 90, Y0 = 150; // the board's corner
const L = 420; // the board's side
const MINU = 10, MAXU = 40; // a unit's size on the board: never smaller than a hand can aim at
const STEP = 10; // the view moves in tens
const LIST = { x: 588, y: 112, cols: 2, rows: 5, w: 146, h: 52, gap: 8 };
const LIST_H = LIST.rows * (LIST.h + LIST.gap);
const SW = 30, SH = 26; // a side's chip
const SLIDE = 14; // a slider's thickness

/** A unit's size on the board for the number n: the board holds n units either way where they fit at a size a
 *  hand can aim at, else as many as fit at that size. */
export const unit = (n: number): number => Math.max(MINU, Math.min(MAXU, Math.floor(L / Math.max(n, 1))));
/** How many units the board shows either way. */
export const span = (n: number): number => Math.floor(L / unit(n));
/** The furthest the view can move: far enough that n itself shows, in tens. */
export const maxOffset = (n: number): number => Math.max(0, Math.ceil((n - span(n)) / STEP) * STEP);

/** Whether a step on these values is the base's: the quotient of n by a is a fact (a from 1 to 9, n = a x q
 *  with q from 1 to 9: fact_quotient). `component_brief.py base` does not run (see the report), so this is
 *  the base list's own wording. */
export function isBase(rule: string, inputs: unknown[]): boolean {
  if (rule !== PARTNER) return false;
  const [n, a] = inputs as number[];
  return a >= 1 && a <= 9 && n % a === 0 && n / a >= 1 && n / a <= 9;
}

const same = (p: Pair, q: Pair) => (p[0] === q[0] && p[1] === q[1]) || (p[0] === q[1] && p[1] === q[0]);
/** Whether a drop's record is right by the rule above (the judge has no rule for this skill's step). */
export function partnerRight(n: number, a: number, listed: Pair[], b: number): boolean {
  return a * b === n && !listed.some((p) => same(p, [a, b]));
}

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, pairs: [] as Pair[], a0: 0, b0: 0 });
}

// ---- what each drop leads to ----------------------------------------------------------------------------
const clean = <T extends PairsState>(t: T): T => ({ ...t, g: undefined, pa: undefined, pb: undefined });

/** The drop of the pin at the grid point a across, b down: the rectangle laid and listed (on a base column the
 *  base's b, wherever the pin was let go in it). */
export function pinDrop(s: PairsState, a: number, b: number): PairsState {
  const base = isBase(PARTNER, [s.n, a]);
  const bb = base ? s.n / a : b;
  return own(clean(s), PARTNER, [s.n, a, s.pairs], bb, { pairs: [...s.pairs, [a, bb] as Pair], slid: undefined });
}
/** Every drop of the pin: each grid point the board shows (one per base column). */
export function pinDrops(s: PairsState): PairsState[] {
  const V = span(s.n), out: PairsState[] = [];
  for (let a = s.a0 + 1; a <= s.a0 + V; a++) {
    if (isBase(PARTNER, [s.n, a])) { out.push(pinDrop(s, a, s.n / a)); continue; }
    for (let b = s.b0 + 1; b <= s.b0 + V; b++) out.push(pinDrop(s, a, b));
  }
  return out;
}
/** Where a pin let go at (x, y) pixels from the board's corner lands: a grid point the board shows, or none. */
function pinAt(s: PairsState, x: number, y: number): PairsState {
  const u = unit(s.n), V = span(s.n);
  const i = Math.round(x / u), j = Math.round(y / u);
  if (i < 1 || j < 1 || i > V || j > V) return clean(s); // let go off the board: nothing laid
  return pinDrop(s, s.a0 + i, s.b0 + j);
}

/** The drop of a slider: the view moved to `to` (a tens offset). A drop that belongs to no skill. */
export function slideDrop(s: PairsState, k: "a" | "b", to: number): PairsState {
  return move(clean(s), k === "a" ? { a0: to, slid: "a" } : { b0: to, slid: "b" });
}
export function slideDrops(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  const M = maxOffset(s.n);
  for (const k of ["a", "b"] as const) for (let o = 0; o <= M; o += STEP) if (o !== (k === "a" ? s.a0 : s.b0)) out.push(slideDrop(s, k, o));
  return out;
}
const snap = (n: number, v: number) => Math.max(0, Math.min(maxOffset(n), Math.round(v / STEP) * STEP));

function moves(s: PairsState): PairsState[] {
  const seen = new Set<string>(), out: PairsState[] = [];
  for (const t of pinDrops(s)) { const k = JSON.stringify(t.pairs); if (!seen.has(k)) { seen.add(k); out.push(t); } }
  return [...out, ...slideDrops(s)];
}
function dragged(to: PairsState): string {
  const r = to.steps[to.steps.length - 1];
  if (r.kind === "own") return "pin";
  return to.slid === "b" ? "slide-b" : "slide-a";
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#e2e8f0", mid: "#cbd5e1",
  cell: "#bfdbfe", edge: "#2563eb", pin: "#1d4ed8", entry: "#fef3c7", entryLine: "#b45309", band: "#f59e0b",
};

/** The id of one side of the pair in list entry i (k 0 or 1): a piece of the result a caller can act on. */
export const sideId = (i: number, k: number) => `pair-${i}-${k}`;

/** One side of a pair, as a chip with its number; its origin is its top-left corner. */
function Side({ v }: { v: number }) {
  const len = String(v).length;
  return (
    <g>
      <rect width={SW} height={SH} rx={6} fill="#fffbeb" stroke={COL.entryLine} strokeWidth={1.2} />
      <text transform={translate(SW / 2, SH / 2 + (len > 3 ? 4 : 6))} textAnchor="middle" fontSize={len > 3 ? 10 : len > 2 ? 13 : 16} fontFamily="monospace" fill={COL.ink}>{v}</text>
    </g>
  );
}

/** How many entries the list shows: those it holds and one empty one, where the next pair lands. */
const nSlots = (held: number) => held + 1;
/** An entry's height: the list keeps its height, so its entries shrink once it holds more than ten. */
const slotH = (slots: number) => Math.min(LIST.h, LIST_H / Math.ceil(slots / LIST.cols) - LIST.gap);
const slotAt = (i: number, slots: number) => {
  const h = slotH(slots);
  return { x: LIST.x + (i % LIST.cols) * (LIST.w + LIST.gap), y: LIST.y + 34 + Math.floor(i / LIST.cols) * (h + LIST.gap), h };
};

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const u = unit(s.n), V = span(s.n), M = maxOffset(s.n);
  const L = V * u; // the board's side as drawn: a whole number of units
  // the view, as it is or as a held slider has it
  const a0 = s.pa ?? s.a0, b0 = s.pb ?? s.b0;
  const els: ReactElement[] = [];

  // the number, unless a caller already shows it
  if (shows(s, "n")) els.push(
    <g id="number" transform={translate(X0, 36)}>
      <rect width={130} height={62} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(65, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );

  // ---- the board: its rules, numbered every unit where there is room, else every five
  const lab = u >= 24 ? 1 : u >= 14 ? 2 : 5;
  const rules: ReactElement[] = [];
  const first = Math.floor(Math.min(a0, b0)), last = Math.ceil(Math.max(a0, b0)) + V + 1;
  for (let k = first; k <= last; k++) {
    const w = k % 10 === 0 ? 1.4 : k % 5 === 0 ? 1 : 0.6;
    const c = k % 10 === 0 ? COL.line : k % 5 === 0 ? COL.mid : COL.faint;
    const x = (k - a0) * u, y = (k - b0) * u;
    if (x >= 0 && x <= L) rules.push(<line x1={x} x2={x} y1={0} y2={L} stroke={c} strokeWidth={w} />);
    if (y >= 0 && y <= L) rules.push(<line x1={0} x2={L} y1={y} y2={y} stroke={c} strokeWidth={w} />);
  }
  const nums: ReactElement[] = [];
  for (let k = Math.ceil(a0) + 1; k <= a0 + V; k++) if (k % lab === 0) {
    nums.push(<text id={`na-${k}`} transform={translate(X0 + (k - a0) * u, Y0 - 7)} textAnchor="middle" fontSize={13} fontFamily="monospace" fill={COL.muted}>{k}</text>);
  }
  for (let k = Math.ceil(b0) + 1; k <= b0 + V; k++) if (k % lab === 0) {
    nums.push(<text id={`nb-${k}`} transform={translate(X0 - 7, Y0 + (k - b0) * u + 4)} textAnchor="end" fontSize={13} fontFamily="monospace" fill={COL.muted}>{k}</text>);
  }

  // the laid rectangles, each with itself turned on its side, dashed; all from the board's corner
  const laid: ReactElement[] = [];
  // a rectangle from the board's corner to (a, b), cut to the part of it the view shows
  const box = (a: number, b: number) => {
    const w = Math.max(0, Math.min(L, (a - a0) * u)), h = Math.max(0, Math.min(L, (b - b0) * u));
    return { x: 0, y: 0, width: w, height: h, visibility: w > 0 && h > 0 ? undefined : ("hidden" as const) };
  };
  s.pairs.forEach(([a, b], i) => {
    if (a !== b) laid.push(<rect id={`turned-${i}`} {...box(b, a)} fill="none" stroke={COL.edge} strokeWidth={1.4} strokeDasharray="5 4" opacity={0.7} />);
  });
  s.pairs.forEach(([a, b], i) => {
    laid.push(<rect id={`rect-${i}`} {...box(a, b)} fill={COL.cell} fillOpacity={0.3} stroke={COL.edge} strokeWidth={2.2} />);
    const cx = (a - a0) * u, cy = (b - b0) * u;
    laid.push(<circle id={`corner-${i}`} transform={translate(cx, cy)} r={4} fill={COL.edge} visibility={cx >= 0 && cx <= L && cy >= 0 && cy <= L ? undefined : "hidden"} />);
  });
  // the rectangle being stretched, while the pin is held
  const g = s.g;
  let band: ReactElement | null = null;
  if (g) {
    const gx = Math.max(0, Math.min(L, g.x)), gy = Math.max(0, Math.min(L, g.y));
    band = <rect id="band" width={gx} height={gy} fill={COL.band} fillOpacity={0.12} stroke={COL.band} strokeWidth={2.5} />;
  }
  els.push(
    <g id="board" transform={translate(X0, Y0)}>
      <rect id="board-bg" width={L} height={L} fill="#ffffff" stroke={COL.line} strokeWidth={1.5} />
      <g id="board-in">
        {rules}
        {laid}
        {band}
      </g>
      {/* an edge the view has moved past is torn: the board, and every rectangle on it, goes on past it */}
      {a0 > 0 ? <line id="torn-a" x1={0} x2={0} y1={0} y2={L} stroke={COL.muted} strokeWidth={4} strokeDasharray="3 5" /> : null}
      {b0 > 0 ? <line id="torn-b" x1={0} x2={L} y1={0} y2={0} stroke={COL.muted} strokeWidth={4} strokeDasharray="3 5" /> : null}
    </g>,
  );
  els.push(<g id="numbers">{nums}</g>);

  // the sliders that move the view along, where the number is larger than the board
  if (M > 0) {
    const len = Math.max(40, (L * V) / (M + V));
    const pos = (o: number) => ((L - len) * o) / M;
    const slide = (k: "a" | "b") => () =>
      d.vary({ ...s, [k === "a" ? "pa" : "pb"]: k === "a" ? s.a0 : s.b0 }, param(k === "a" ? "pa" : "pb"))
        .onDrop((p: PairsState) => {
          const to = snap(s.n, (k === "a" ? p.pa : p.pb) ?? 0);
          return to === (k === "a" ? s.a0 : s.b0) ? s : slideDrop(s, k, to);
        });
    els.push(<rect id="track-a" transform={translate(X0, Y0 + L + 10)} width={L} height={SLIDE} rx={7} fill={COL.faint} />);
    els.push(<rect id="track-b" transform={translate(X0 + L + 10, Y0)} width={SLIDE} height={L} rx={7} fill={COL.faint} />);
    els.push(
      <g id="slide-a" transform={translate(X0 + pos(a0), Y0 + L + 10)} dragologyZIndex={draggedId === "slide-a" ? "/1" : 2} dragologyOnDrag={slide("a") as never} style={{ cursor: "ew-resize" }}>
        <rect width={len} height={SLIDE} rx={7} fill={COL.line} />
        <text transform={translate(len / 2, SLIDE - 3)} textAnchor="middle" fontSize={12} fill="#ffffff">⇔</text>
      </g>,
    );
    els.push(
      <g id="slide-b" transform={translate(X0 + L + 10, Y0 + pos(b0))} dragologyZIndex={draggedId === "slide-b" ? "/1" : 2} dragologyOnDrag={slide("b") as never} style={{ cursor: "ns-resize" }}>
        <rect width={SLIDE} height={len} rx={7} fill={COL.line} />
        <text transform={translate(SLIDE / 2, len / 2 + 4)} textAnchor="middle" fontSize={12} fill="#ffffff">⇕</text>
      </g>,
    );
  }

  // ---- the list: each pair as laid, its two sides as chips, and an empty entry where the next lands
  els.push(<text id="list-title" transform={translate(LIST.x, LIST.y + 14)} fontSize={20} fill={COL.muted}>pairs</text>);
  const slots = nSlots(s.pairs.length);
  for (let i = 0; i < slots; i++) {
    const m = slotAt(i, slots);
    if (i === s.pairs.length) {
      els.push(<rect id={`slot-${i}`} transform={translate(m.x, m.y)} width={LIST.w} height={m.h} rx={7} fill="none" stroke={COL.mid} strokeDasharray="4 4" />);
      continue;
    }
    const [a, b] = s.pairs[i];
    const sy = m.y + (m.h - SH) / 2;
    els.push(
      <g id={`pair-${i}`} transform={translate(m.x, m.y)}>
        <rect width={LIST.w} height={m.h} rx={7} fill={COL.entry} stroke={COL.entryLine} strokeWidth={1.2} />
        <text transform={translate(14 + SW + 12, m.h / 2 + 5)} textAnchor="middle" fontSize={16} fill={COL.ink}>×</text>
      </g>,
    );
    els.push(<g id={sideId(i, 0)} transform={translate(m.x + 14, sy)}><Side v={a} /></g>);
    els.push(<g id={sideId(i, 1)} transform={translate(m.x + 14 + SW + 24, sy)}><Side v={b} /></g>);
  }

  // ---- the pin: in the board's corner, held to stretch a rectangle out of it
  const p = g ?? { x: 0, y: 0 };
  const held = g ? { a: Math.round(a0 + Math.max(0, p.x) / u), b: Math.round(b0 + Math.max(0, p.y) / u) } : undefined;
  els.push(
    <g id="pin" transform={translate(X0 + p.x, Y0 + p.y)} dragologyZIndex={draggedId === "pin" ? "/1" : 2}
      dragologyOnDrag={(() => d.vary({ ...s, g: { x: 0, y: 0 } }, [param("g", "x"), param("g", "y")]).onDrop((q: PairsState) => (q.g ? pinAt(s, q.g.x, q.g.y) : s))) as never}
      style={{ cursor: "grab" }}>
      <circle r={22} fill="#ffffff" fillOpacity={0.01} />
      <circle r={10} fill={COL.pin} stroke="#ffffff" strokeWidth={2.5} />
      <circle r={3} fill="#ffffff" />
      {held && held.a >= 1 && held.b >= 1 ? (
        <text transform={translate(16, 30)} fontSize={18} fontFamily="monospace" fill={COL.ink} stroke="#ffffff" strokeWidth={4} paintOrder="stroke">{`${held.a} × ${held.b}`}</text>
      ) : null}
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
  resultPieces: (s) => s.pairs.flatMap((p, i) => [0, 1].map((k) => ({ id: sideId(i, k), value: p[k] }))),
  size: { w: 900, h: 600 },
};
