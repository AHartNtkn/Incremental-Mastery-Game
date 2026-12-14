// The component of `factor_pairs` (grade 4): all pairs of whole numbers whose product is a whole number n.
// Notes 163 (the tests) and 169 (the framework).
//
// n is a strip, n unit cells long, with its end marked. Under it the player lays a row of equal sticks end to
// end from the left: they set how long one stick is (a) and how many are laid (k). A row that ends exactly on
// the mark is a pair (a, k); one that stops short or runs past it is not, and shows it by how it sits. The
// player lowers a row they want onto the shelf (the row follows the hand down; it is kept when lowered
// onto the shelf, wherever along the row it was held), where it stays as a card "a x k", drawn to one scale
// with every other card so equal rectangles look equal, a rectangle and its turned twin side by side. A card
// pulled back up from the shelf is the row again. The shelf is the result: the pairs on it, in the order kept.
// Any row can be kept and nothing is checked before the end.
//
// The skill's own steps (the skill's definition lists none; these are decided from its definition, and each
// rule is named here, since the step library has no entry for them):
//   fp.fit    how many sticks of length a fit along n without passing it: the quotient of n by a (the next number
//             tried is the stick's length; its partner is the count). Pull the count handle at the end of the row;
//             the player supplies k by how far it is pulled. The stick length (the number tried) is chosen
//             with the length handle under the row: a `part` drop of this step, the player's choice of what to
//             work on, not a result. Base where n = a x q with a 1 to 9 and q 0 to 9 (`fact_quotient`): then
//             the count handle gives q wherever the pull ends and no other count is offered. Otherwise
//             (a larger factor, a quotient over 9, or an a that does not divide n) the pull is the player's.
//   fp.pair   keep a row as a factor pair: lower the row onto the shelf (or pull a card back up: a part of
//             this step). The player supplies which row; the component keeps whatever row it is given, flush
//             or not. Never base.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { inOrder, param, translate } from "dragology";
import { begin, own, part, type ComponentDef, type ComponentState, type Value } from "../framework";

export type FactorPairsState = ComponentState & {
  n: number;
  a: number; // the length of one stick, the number tried
  k: number; // the sticks laid
  kept: [number, number][]; // the pairs on the shelf, in the order kept
  lift?: number; // while a piece is held: how far it is moved down (the row) or up (a card), in pixels
  held?: "row" | number; // the piece held: the row, or the index in `kept` of a card
  via?: "len" | "count" | "row" | `card-${number}`; // the piece whose drop led to this state (cleared when the drop lands)
};

// ---- layout ---------------------------------------------------------------------------------------------
const X0 = 70, W = 760;
const STRIP_Y = 78, STRIP_H = 34;
const ROW_Y = 140, ROW_H = 50;
const SHELF = { x: 40, y: 270, w: 820, h: 480 };
/** How far the row must be lowered (it then overlaps the shelf), or a card raised, to count as kept or taken back. */
const KEEP_LIFT = 110, BACK_LIFT = 70;

/** The length the screen shows: the strip, and some room past its mark for a row that runs over. */
export const screenLen = (n: number) => Math.max(n + Math.ceil(n / 2), n + 3);
const unit = (n: number) => W / screenLen(n);
/** Most sticks of length a the screen holds. */
const maxCount = (n: number, a: number) => Math.floor(screenLen(n) / a);
/** The one scale every card on the shelf is drawn to: pixels per unit cell, so the tallest rectangle, 1 by n, fits. */
const cardScale = (n: number) => Math.min(10, 160 / n);

/** Whether fp.fit on these values is the base's: `fact_quotient` takes n = b x q with b 1 to 9, q 0 to 9. */
export function isBase(rule: string, inputs: number[], result: number | number[]): boolean {
  if (rule !== "fp.fit") return false;
  const [n, a] = inputs;
  return a >= 1 && a <= 9 && n % a === 0 && n / a <= 9 && result === n / a;
}

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): FactorPairsState {
  return begin("factor_pairs", { n: g.n as number, a: 1, k: 0, kept: [] as [number, number][] });
}

// ---- what each drop leads to (every target state is built with `own` or `part`) -------------------------
/** The drops of the length handle: the stick as long as a' units, for each a' the screen holds. */
export function lenDrops(s: FactorPairsState): FactorPairsState[] {
  const out: FactorPairsState[] = [];
  for (let a = 1; a <= screenLen(s.n); a++) if (a !== s.a) out.push(part(s, "fp.fit", { a, k: 0, via: "len" }));
  return out;
}
/** The drops of the count handle: where fp.fit is base, the one count the rule gives; else each count the screen holds. */
export function countDrops(s: FactorPairsState): FactorPairsState[] {
  const out: FactorPairsState[] = [];
  const base = isBase("fp.fit", [s.n, s.a], s.n / s.a);
  const [from, to] = base ? [s.n / s.a, s.n / s.a] : [0, maxCount(s.n, s.a)];
  for (let k = from; k <= to; k++) if (k !== s.k) out.push(own(s, "fp.fit", [s.n, s.a], k, { k, via: "count" }));
  return out;
}
/** The drop of the row on the shelf. */
export function keepDrops(s: FactorPairsState): FactorPairsState[] {
  if (s.k < 1) return [];
  return [own(s, "fp.pair", [s.n, s.a, s.k], [s.a, s.k], { kept: [...s.kept, [s.a, s.k]], a: 1, k: 0, via: "row" })];
}
/** The drops of the cards: each card pulled back up from the shelf is the row again (a part of fp.pair). */
export function takeBackDrops(s: FactorPairsState): FactorPairsState[] {
  return s.kept.map(([a, k], i) => part(s, "fp.pair", { kept: s.kept.filter((_, j) => j !== i), a, k, via: `card-${i}` as const }));
}
const moves = (s: FactorPairsState) => [...lenDrops(s), ...countDrops(s), ...keepDrops(s), ...takeBackDrops(s)];

// ---- the shelf's layout: one scale, a rectangle next to its turned twin -----------------------------------
type Slot = { x: number; y: number; w: number; h: number };
/** Where each card goes (by its index in `kept`) and where the next one would: cards in a flow, ordered by the
 *  shorter side and then wide before tall, so a rectangle and the same rectangle turned sit together. */
function shelfLayout(s: FactorPairsState): { cards: Slot[]; next: Slot } {
  const f = cardScale(s.n);
  const dims = (a: number, k: number): { w: number; h: number } => ({ w: Math.max(a * f + 16, 72), h: Math.max(k * f + 8 + 30, 66) });
  const order = s.kept.map((_, i) => i).sort((i, j) => {
    const [a, k] = s.kept[i], [b, m] = s.kept[j];
    return Math.min(a, k) - Math.min(b, m) || b - a || i - j;
  });
  const cards: Slot[] = new Array(s.kept.length);
  const all = [...order.map((i) => ({ i, ...dims(s.kept[i][0], s.kept[i][1]) })), { i: -1, w: 72, h: 66 }];
  const x0 = SHELF.x + 14, x1 = SHELF.x + SHELF.w - 14, gap = 8;
  let x = x0, y = SHELF.y + 40, band = 0, next: Slot = { x, y, w: 72, h: 66 };
  for (const c of all) {
    if (x > x0 && x + c.w > x1) { x = x0; y += band + gap; band = 0; }
    const slot = { x, y, w: c.w, h: c.h };
    if (c.i >= 0) cards[c.i] = slot; else next = slot;
    x += c.w + gap; band = Math.max(band, c.h);
  }
  return { cards, next };
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", head: "#e2e8f0",
  s1: { fill: "#dbeafe", line: "#2563eb" }, s2: { fill: "#bfdbfe", line: "#2563eb" },
  mark: "#b45309", past: "#f1f5f9",
};

function sticks(a: number, k: number, u: number, x: number, y: number, id: string, drag?: unknown, z?: string | false) {
  const els: ReactElement[] = [];
  const w = a * u;
  // every piece is a group of a rectangle and a label, so a row can change into any other
  const one = (x: number, width: number, fill: string, stroke: string, label: string, dash?: string) => (
    <g transform={translate(x, 0)}>
      <rect width={width} height={ROW_H} rx={3} fill={fill} stroke={stroke} strokeWidth={1.5} strokeDasharray={dash} />
      <text transform={translate(width / 2, ROW_H / 2 + 5)} textAnchor="middle" fontSize={14} fontFamily="monospace" fill={COL.ink}>{label}</text>
    </g>
  );
  if (k === 0) els.push(one(0, w, "none", COL.line, "", "5 4"));
  else if (w < 3) els.push(one(0, k * w, COL.s1.fill, COL.s1.line, ""));
  else for (let i = 0; i < k; i++) els.push(one(i * w, Math.max(w - 1.5, 1), (i % 2 ? COL.s2 : COL.s1).fill, COL.s1.line, w >= 9 * String(a).length + 8 ? String(a) : ""));
  return (
    <g id={id} transform={translate(x, y)} dragologyZIndex={z ?? false} {...(drag ? { dragologyOnDrag: drag as never } : {})} style={{ cursor: drag ? "grab" : "default" }}>
      {els}
    </g>
  );
}

function card(a: number, k: number, i: number, slot: Slot, f: number, dy: number, drag: unknown, z: string | false): ReactElement {
  const cells: ReactElement[] = [];
  if (a * k <= 400 && f >= 4) for (let r = 0; r < k; r++) for (let c = 0; c < a; c++) cells.push(<rect x={c * f} y={r * f} width={f} height={f} fill="none" stroke={COL.s1.line} strokeWidth={0.5} />);
  return (
    <g id={`card-${i}`} transform={translate(slot.x, slot.y + dy)} dragologyZIndex={z} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
      <rect width={slot.w} height={slot.h} rx={6} fill="#ffffff" stroke={COL.line} strokeWidth={1.5} />
      <g transform={translate(8, 8)}>
        <rect width={a * f} height={k * f} fill={COL.s1.fill} stroke={COL.s1.line} strokeWidth={1.5} />
        {cells}
      </g>
      <text transform={translate(slot.w / 2, slot.h - 10)} textAnchor="middle" fontSize={16} fontFamily="monospace" fill={COL.ink}>{a} × {k}</text>
    </g>
  );
}

/** Smallest of 1, 2, 5, 10, 20, 50 ... that is at least `px` pixels apart. */
function niceStep(u: number, px: number): number {
  for (let m = 1; ; m *= 10) for (const b of [1, 2, 5]) if (b * m * u >= px) return b * m;
}

const draggable: Draggable<FactorPairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const clear = (p: FactorPairsState): FactorPairsState => ({ ...p, lift: undefined, held: undefined, via: undefined });
  // a handle gives its drop wherever it is let go (base or not, the same gesture), and a press that doesn't move
  // leaves things as they are: the state itself is the nearest drop there
  const spec = (cands: FactorPairsState[]) => () => d.closest([s, ...cands]).withFloating().onDrop(clear);
  const els: ReactElement[] = [];
  const u = unit(s.n), L = screenLen(s.n);
  const endX = X0 + s.n * u;
  const f = cardScale(s.n);
  const held = s.held;

  // the strip and its ruler: ticks for every unit (when they are far enough apart), longer at every 5, and numbered
  els.push(<rect id="strip" transform={translate(X0, STRIP_Y)} width={s.n * u} height={STRIP_H} fill="#ffffff" stroke={COL.line} strokeWidth={1.5} dragologyZIndex={-1} />);
  const lab = niceStep(u, 30);
  const ticks: ReactElement[] = [], nums: ReactElement[] = [];
  for (let i = 1; i <= L; i++) {
    const x = X0 + i * u;
    const len = i % lab === 0 ? 16 : i % 5 === 0 && 5 * u >= 8 ? 11 : u >= 3 ? 6 : 0;
    if (len && i !== s.n) ticks.push(<line x1={x} x2={x} y1={STRIP_Y} y2={STRIP_Y + len} stroke={i % lab === 0 ? COL.muted : COL.line} />);
    if (i % lab === 0 && Math.abs(x - endX) > 22 && i < L - lab / 2) nums.push(<text transform={translate(x, STRIP_Y - 8)} textAnchor="middle" fontSize={12} fontFamily="monospace" fill={COL.muted}>{i}</text>);
  }
  els.push(<g id="ruler" dragologyZIndex={-1}>{ticks}{nums}</g>);
  els.push(<rect id="past" transform={translate(endX, STRIP_Y)} width={(L - s.n) * u} height={STRIP_H + (ROW_Y + ROW_H - STRIP_Y - STRIP_H) + 24} fill={COL.past} dragologyZIndex={-2} />);
  els.push(<text id="zero" transform={translate(X0, STRIP_Y - 8)} textAnchor="middle" fontSize={13} fontFamily="monospace" fill={COL.muted}>0</text>);
  els.push(<text id="n-label" transform={translate(endX, STRIP_Y - 8)} textAnchor="middle" fontSize={16} fontFamily="monospace" fontWeight="bold" fill={COL.mark}>{s.n}</text>);
  els.push(<line id="n-mark" x1={endX} x2={endX} y1={STRIP_Y - 2} y2={ROW_Y + ROW_H + 24} stroke={COL.mark} strokeWidth={2} strokeDasharray="6 3" dragologyZIndex={2} />);

  // the row of sticks: lowered by hand onto the shelf to keep it, wherever along it it is held
  const rowLift = held === "row" ? s.lift ?? 0 : 0;
  const keepSpec = () => d.vary({ ...s, lift: 0, held: "row" as const }, param("lift"), { constraint: (p: FactorPairsState) => inOrder([0, p.lift ?? 0, SHELF.y + 60 - ROW_Y]) })
    .onDrop((p: FactorPairsState) => ((p.lift ?? 0) >= KEEP_LIFT ? clear(keepDrops(s)[0]) : clear({ ...s })));
  els.push(sticks(s.a, s.k, u, X0, ROW_Y + rowLift, "row", s.k >= 1 ? keepSpec : undefined, z("row")));

  // the two handles; each shows its own number, the stick length and the sticks laid
  const cd = countDrops(s), ld = lenDrops(s);
  const ex = X0 + s.k * s.a * u;
  els.push(
    <g id="count-handle" transform={translate(ex, ROW_Y)} dragologyZIndex={z("count-handle")} {...(cd.length ? { dragologyOnDrag: spec(cd) as never } : {})} style={{ cursor: "ew-resize" }}>
      <rect width={s.a * u} height={ROW_H} rx={3} fill="none" stroke={COL.line} strokeWidth={1.5} strokeDasharray="5 4" />
      <rect x={-17} width={34} height={ROW_H} rx={6} fill={COL.head} stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(0, 20)} textAnchor="middle" fontSize={15} fontFamily="monospace" fontWeight="bold" fill={COL.ink}>{s.k}</text>
      <text transform={translate(0, 42)} textAnchor="middle" fontSize={20} fill={COL.ink}>›</text>
    </g>,
  );
  const lx = X0 + s.a * u, by = ROW_Y + ROW_H + 12;
  els.push(<path id="len-bracket" d={`M ${X0} ${by - 5} V ${by + 5} M ${X0} ${by} H ${lx} M ${lx} ${by - 5} V ${by + 5}`} fill="none" stroke={COL.muted} strokeWidth={1.5} />);
  els.push(
    <g id="len-handle" transform={translate(lx, by)} dragologyZIndex={z("len-handle")} {...(ld.length ? { dragologyOnDrag: spec(ld) as never } : {})} style={{ cursor: "ew-resize" }}>
      <rect x={-30} y={7} width={60} height={24} rx={6} fill={COL.head} stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(0, 24)} textAnchor="middle" fontSize={14} fontFamily="monospace" fontWeight="bold" fill={COL.ink}>‹ {s.a} ›</text>
    </g>,
  );

  // the shelf, with an empty slot where the next card will sit; cards can be pulled back up as rows
  const lay = shelfLayout(s);
  const lowered = held === "row" && (s.lift ?? 0) >= KEEP_LIFT;
  els.push(<rect id="shelf" transform={translate(SHELF.x, SHELF.y)} width={SHELF.w} height={SHELF.h} rx={10} fill="none" stroke={lowered ? COL.s1.line : COL.line} strokeWidth={lowered ? 3 : 1.5} strokeDasharray={lowered ? undefined : "7 5"} dragologyZIndex={-1} />);
  els.push(<text id="shelf-label" transform={translate(SHELF.x + 14, SHELF.y + 26)} fontSize={14} fill={COL.muted}>kept</text>);
  els.push(<rect id="slot" transform={translate(lay.next.x, lay.next.y)} width={lay.next.w} height={lay.next.h} rx={6} fill="none" stroke={COL.line} strokeWidth={1.5} strokeDasharray="5 4" dragologyZIndex={-1} />);
  s.kept.forEach(([a, k], i) => {
    const id = `card-${i}`;
    const back = () => d.vary({ ...s, lift: 0, held: i }, param("lift"), { constraint: (p: FactorPairsState) => inOrder([0, p.lift ?? 0, lay.cards[i].y - 30]) })
      .onDrop((p: FactorPairsState) => ((p.lift ?? 0) >= BACK_LIFT ? clear(takeBackDrops(s)[i]) : clear({ ...s })));
    els.push(card(a, k, i, lay.cards[i], f, held === i ? -(s.lift ?? 0) : 0, back, z(id)));
  });
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<FactorPairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: (to: FactorPairsState) => (to.via === "len" ? "len-handle" : to.via === "count" ? "count-handle" : to.via && to.via !== "row" ? to.via : "row"),
  result: (s) => (s.kept.length ? s.kept.map(([a, k]) => [a, k]) : undefined),
  size: { w: 900, h: 770 },
};
