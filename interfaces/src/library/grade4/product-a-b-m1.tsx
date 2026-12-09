// The component of `product(a, b)#1` (grade 4): the product of two whole numbers when it takes one fact, one
// shift or one place: a fact, a number times ten / a hundred / a thousand, a digit times a number at a place,
// and a term times a term. Notes 163 (the tests) and 169 (the framework).
//
// The two numbers are drawn as written: whole, on the left, and again digit by digit under their place values
// in the chart (reading a number's digits off its place values is not a step). Writing a number's digits into
// the chart and taking a digit's value belong to `digit_value(g, n)`, which has no component yet, so this
// component offers neither as a drag of a contained skill.
//
// Whether an own step is the base's or the player's depends on its values (P, "Where the graph starts"), the
// way `component_brief.py base` says (`isBase` below). Where a step is base, the player chooses the pieces and
// the component works out the result: the handle gives the one result the rule gives, and no other is offered.
// Where it isn't, the player supplies the result by how far the handle is pulled.
// Own steps, each one drag:
//   pv.times_pow10   pull the handle of a factor: its digits get that many zeros after them. Never base. The
//                    player supplies the number of zeros; the factor pulled is the number, the other the power.
//   pv.term          pull the handle of a digit in the chart: a new piece, the digit with zeros after it; or
//                    pull the handle of a product at one of the digits it was made with: the piece gets zeros.
//                    Base while the digit's value (the piece's value and its new value) stays under a
//                    thousand: the component gives the place's zeros. Otherwise the player supplies the
//                    number of zeros; the place is the digit's.
//   pv.place_product pull the handle of a digit product ("4 x 3") whose two terms are made: it gets that many
//                    zeros. Never base. The player supplies the number of zeros.
//   mul.one          a digit dropped on a 1 (base: the component gives the digit); or, where the number
//                    times one is not a single digit, pull the copy handle of the factor: a new piece holding
//                    that many copies of it. The player supplies the number of copies.
// Base steps (the player chooses the pieces, the component works out the result):
//   mul.zero/mul.fact  drag a digit (or a one-digit factor) onto another digit: their product, a new piece
//   ans.state          drag a piece onto the answer
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Value } from "../framework";

type Row = "a" | "b";
type Kind = "factor" | "p" | "term";
/** A piece: its digits, then `zeros` zeros after them. `row` is the factor it comes from (colour). `src`: the
 *  operands (tile or factor ids) a digit product was made from; `rest`: the digits of those that a pv.term
 *  handle of this piece can still go to (their place and colour). */
type Rest = { k: number; row: Row };
type Chip = { id: string; kind: Kind; digits: string; zeros: number; label?: string; row?: Row; pulled?: boolean; src?: string[]; rest?: Rest[] };
/** Where a dragged piece sits in a preview of a drop (cleared when the drop lands). */
type Ghost = { id: string; x: number; y: number; row?: Row };
export type ProductState = ComponentState & {
  a: number; b: number;
  K: number; // columns of the chart
  fac: Chip[]; // the two factors, a then b
  work: Chip[]; // the pieces made so far
  n: number;
  answer?: number;
  g?: Ghost;
};

// ---- layout ---------------------------------------------------------------------------------------------
const CELL = 34, CH = 38; // one digit of a piece
const X0 = 330, CW = 66; // chart: left edge, column width
const HEAD_Y = 44, HEAD_H = 24;
const ROW_Y: Record<Row, number> = { a: 76, b: 134 }, ROW_H = 48;
const WORK_Y = 232;
const SLOT = { x: 640, y: 250, w: 220, h: 70 }; // the answer
const MAXZ = 5; // fewest zeros the longest pull can give
const MAXC = 5; // most copies one pull can give
const HW = 22, TH = 14; // handle widths: of a piece, of a digit in the chart

/** Most zeros one pull can give: enough for the places of every digit of both numbers. */
const maxZ = (s: ProductState) => Math.max(MAXZ, 2 * (s.K - 1));

/** Whether a step on these values is the base's, as `component_brief.py grade4 base` answers: a term is base
 *  while its inputs and its value are under a thousand; a number times one, while both are single digits. */
export function isBase(rule: string, inputs: number[], result: number): boolean {
  if (rule === "pv.term") return [...inputs, result].every((v) => v < 1000);
  if (rule === "mul.one") return inputs.every((v) => v <= 9);
  return false;
}

const val = (c: Chip) => Number(c.digits) * 10 ** c.zeros;
const digitsOf = (n: number): number[] => String(n).split("").reverse().map(Number); // ones first
const width = (c: Chip) => (c.digits.length + c.zeros) * CELL;
const colX = (s: ProductState, k: number) => X0 + (s.K - 1 - k) * CW;
const workLH = (len: number) => Math.min(48, Math.floor(330 / Math.max(len, 1)));
const workY = (i: number, len: number) => WORK_Y + 30 + i * workLH(len);
const facPos = (id: string) => ({ x: 40, y: id === "f-a" ? ROW_Y.a + (ROW_H - CH) / 2 : ROW_Y.b + (ROW_H - CH) / 2 });
const rowOf = (id: string): Row => (id === "f-a" ? "a" : "b");

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): ProductState {
  const a = g.a as number, b = g.b as number;
  return begin("product(a, b)#1", {
    a, b,
    K: Math.max(4, String(a).length, String(b).length),
    fac: [
      { id: "f-a", kind: "factor", digits: String(a), zeros: 0, row: "a" },
      { id: "f-b", kind: "factor", digits: String(b), zeros: 0, row: "b" },
    ] as Chip[],
    work: [] as Chip[],
    n: 0,
  });
}

// ---- the pieces of the picture --------------------------------------------------------------------------
type Tile = { id: string; row: Row; k: number; d: number; cx: number; cy: number };
function tiles(s: ProductState): Tile[] {
  const out: Tile[] = [];
  for (const row of ["a", "b"] as const)
    digitsOf(s[row]).forEach((d, k) => out.push({ id: `d-${row}-${k}`, row, k, d, cx: colX(s, k) + CW / 2, cy: ROW_Y[row] + ROW_H / 2 }));
  return out;
}
const allChips = (s: ProductState): Chip[] => [...s.fac, ...s.work];
const posOf = (s: ProductState, id: string): { x: number; y: number } => {
  if (id.startsWith("f-")) return facPos(id);
  const i = s.work.findIndex((c) => c.id === id);
  return { x: 40, y: workY(i, s.work.length) };
};
/** A digit that can be multiplied: a digit of the chart, or a one-digit factor still as written. */
type Operand = { id: string; d: number; row: Row; k: number; cx: number; cy: number };
function operands(s: ProductState): Operand[] {
  const out: Operand[] = tiles(s).map((t) => ({ id: t.id, d: t.d, row: t.row, k: t.k, cx: t.cx, cy: t.cy }));
  for (const f of s.fac)
    if (f.digits.length === 1 && f.zeros === 0) {
      const p = facPos(f.id);
      out.push({ id: f.id, d: Number(f.digits), row: f.row!, k: 0, cx: p.x + CELL / 2, cy: p.y + CH / 2 });
    }
  return out;
}
/** A one-digit factor and its own digit in the chart are one digit, not two. */
const sameDigit = (x: string, y: string) => (x.startsWith("f-") ? rowOf(x) === (/^d-(.)-/.exec(y)?.[1] ?? "") : y.startsWith("f-") ? rowOf(y) === (/^d-(.)-/.exec(x)?.[1] ?? "") : false);
/** A factor the copy handle belongs to: more than one digit, as written, while the other factor is a 1. */
const timesOne = (s: ProductState, id: string): boolean => {
  const c = s.fac.find((x) => x.id === id), o = s.fac.find((x) => x.id !== id);
  return !!c && !!o && c.digits.length > 1 && c.zeros === 0 && o.digits === "1" && o.zeros === 0;
};

// ---- what each drop leads to (every target state is built with `own`, so every drop is recorded) ---------
const withGhost = (s: ProductState, g: Ghost): ProductState => ({ ...s, g });
const nextId = (s: ProductState) => `c-${s.n}`;
const added = (s: ProductState, c: Chip): Pick<ProductState, "work" | "n"> => ({ work: [...s.work, c], n: s.n + 1 });
const nextSlot = (s: ProductState) => ({ x: 40 + CELL, y: workY(s.work.length, s.work.length + 1) + CH / 2 });
const newY = (s: ProductState) => workY(s.work.length, s.work.length + 1);

/** The terms a digit product is written with: the latest term made of each digit it was made from (none
 *  where a digit has no term yet). */
function terms(s: ProductState, p: Chip): Chip[] {
  const out = (p.src ?? []).map((id) => [...s.work].reverse().find((c) => c.kind === "term" && c.src?.[0] === id));
  return out.every((c) => c) ? (out as Chip[]) : [];
}
export function canPlace(s: ProductState, id: string): boolean {
  const c = s.work.find((x) => x.id === id);
  return !!c && c.kind === "p" && !c.pulled && terms(s, c).length === 2;
}
export function canShift(s: ProductState, id: string): boolean {
  const c = s.fac.find((x) => x.id === id);
  return !!c && !c.pulled;
}
export const canTerm = (s: ProductState, id: string): number => (s.work.find((x) => x.id === id)?.rest ?? []).length;

/** The drops of a piece's body: a digit onto another digit, a piece onto the answer. */
export function bodyDrops(s: ProductState, id: string): ProductState[] {
  const out: ProductState[] = [];
  const push = (n: ProductState, x: number, y: number) => out.push(withGhost(n, { id, x, y }));
  const me = operands(s).find((o) => o.id === id);
  const chip = allChips(s).find((c) => c.id === id);
  if (me)
    for (const o of operands(s).filter((o) => o.id !== id && !sameDigit(id, o.id))) {
      const rule = me.d === 0 || o.d === 0 ? "mul.zero" : me.d === 1 || o.d === 1 ? "mul.one" : "mul.fact";
      const c: Chip = { id: nextId(s), kind: "p", digits: String(me.d * o.d), zeros: 0, label: `${me.d} × ${o.d}`, src: [id, o.id], rest: [{ k: me.k, row: me.row }, { k: o.k, row: o.row }] };
      push(own(s, rule, [me.d, o.d], me.d * o.d, added(s, c)), o.cx, o.cy);
    }
  if (chip) push(own(s, "ans.state", [val(chip)], val(chip), { answer: val(chip) }), SLOT.x + SLOT.w / 2, SLOT.y + SLOT.h / 2);
  return out;
}

// ---- handles: where each sits, and the drops of each ---------------------------------------------------
// A handle's id says what it belongs to; in a preview of one of its drops it is drawn where that drop puts it.
const hZero = (id: string) => `hz-${id}`; // zeros: of a factor, a digit, a product's place
const hTerm = (id: string, i: number) => `ht-${id}@${i}`; // zeros at the i-th digit a product was made from
const hCopy = (id: string) => `hc-${id}`; // copies of a factor, times one

/** The drops of a handle: where the step is base, the one the rule gives; else n = 1 .. maxZ zeros (or MAXC copies). */
export function pullDrops(s: ProductState, hid: string): ProductState[] {
  const out: ProductState[] = [];
  const m = /^h([zct])-([^@]+)(?:@(\d+))?$/.exec(hid);
  if (!m) return out;
  const [, kind, id, ix] = m;
  const tile = kind === "z" && id.startsWith("d-") ? tiles(s).find((x) => x.id === id) : undefined;
  const part = kind === "t" ? s.work.find((c) => c.id === id)?.rest?.[Number(ix)] : undefined;
  // the zeros the rule gives, where the step is base on its values
  const rule = tile ? [tile.d, tile.k] : part ? [val(s.work.find((c) => c.id === id)!), part.k] : undefined;
  const base = rule && isBase("pv.term", rule, rule[0] * 10 ** rule[1]);
  const [from, to] = kind === "c" ? [1, MAXC] : base ? [rule![1], rule![1]] : [1, maxZ(s)];
  for (let n = from; n <= to; n++) {
    if (kind === "z" && id.startsWith("f-")) {
      const me = s.fac.find((c) => c.id === id)!, other = s.fac.find((c) => c.id !== id)!;
      const fac = s.fac.map((c) => (c.id === id ? { ...c, zeros: c.zeros + n, pulled: true } : c));
      out.push(withGhost(own(s, "pv.times_pow10", [val(me), val(other)], val(me) * 10 ** n, { fac }), { id: hid, x: 40 + (me.digits.length + me.zeros + n) * CELL + 4, y: facPos(id).y }));
    } else if (tile) {
      const c: Chip = { id: nextId(s), kind: "term", digits: String(tile.d), zeros: n, row: tile.row, src: [tile.id] };
      out.push(withGhost(own(s, "pv.term", [tile.d, tile.k], tile.d * 10 ** n, added(s, c)), { id: hid, x: 40 + (1 + n) * CELL + 4, y: newY(s) }));
    } else if (kind === "z") {
      const me = s.work.find((c) => c.id === id)!;
      const [ta, tb] = terms(s, me);
      const work = s.work.map((c) => (c.id === id ? { ...c, zeros: c.zeros + n, pulled: true, rest: [] } : c));
      out.push(withGhost(own(s, "pv.place_product", [val(me), val(ta), val(tb)], val(me) * 10 ** n, { work }), { id: hid, x: 40 + width(me) + n * CELL + 4, y: posOf(s, id).y }));
    } else if (kind === "t") {
      const me = s.work.find((c) => c.id === id)!, r = me.rest![Number(ix)];
      const work = s.work.map((c) => (c.id === id ? { ...c, zeros: c.zeros + n, pulled: true, rest: me.rest!.filter((_, j) => j !== Number(ix)) } : c));
      out.push(withGhost(own(s, "pv.term", [val(me), r.k], val(me) * 10 ** n, { work }), { id: hid, x: 40 + width(me) + n * CELL + 4, y: posOf(s, id).y, row: r.row }));
    } else if (timesOne(s, id)) {
      const me = s.fac.find((c) => c.id === id)!, other = s.fac.find((c) => c.id !== id)!;
      const inputs = id === "f-a" ? [val(me), val(other)] : [val(other), val(me)];
      const c: Chip = { id: nextId(s), kind: "p", digits: String(val(me) * n), zeros: 0, label: `${n} × ${val(me)}`, src: [id] };
      out.push(withGhost(own(s, "mul.one", inputs, val(me) * n, added(s, c)), { id: hid, x: 40 + CELL * 2 + n * 24, y: newY(s) + 6 }));
    }
  }
  return out;
}

/** The handles a piece has now: id, the colour of the digit it goes with, and what it is. */
type Handle = { id: string; row?: Row };
function chipHandles(s: ProductState, c: Chip): Handle[] {
  const out: Handle[] = [];
  if (c.kind === "factor") { if (canShift(s, c.id)) out.push({ id: hZero(c.id) }); }
  else {
    if (canPlace(s, c.id)) out.push({ id: hZero(c.id) });
    (c.rest ?? []).forEach((r, i) => out.push({ id: hTerm(c.id, i), row: r.row }));
  }
  return out;
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", head: "#e2e8f0",
  a: { fill: "#dbeafe", line: "#2563eb" }, b: { fill: "#dcfce7", line: "#15803d" }, p: { fill: "#fef3c7", line: "#b45309" },
  zero: "#f1f5f9",
};
const tone = (c: Chip) => (c.row ? COL[c.row] : COL.p);

function chipBody(c: Chip, x0: number, y0: number, drag: (() => unknown) | undefined, z: string | false, ghost?: Ghost) {
  const t = tone(c);
  let x = x0, y = y0;
  if (ghost) { x = ghost.x - width(c) / 2; y = ghost.y - CH / 2; }
  const cells: ReactElement[] = [];
  for (let i = 0; i < c.digits.length + c.zeros; i++) {
    const isZero = i >= c.digits.length;
    cells.push(
      <g transform={translate(i * CELL, 0)}>
        <rect width={CELL - 2} height={CH} rx={4} fill={isZero ? COL.zero : t.fill} stroke={isZero ? COL.line : t.line} strokeWidth={1.5} strokeDasharray={isZero ? "4 3" : undefined} />
        <text transform={translate((CELL - 2) / 2, CH / 2 + 6)} textAnchor="middle" fontSize={19} fontFamily="monospace" fill={isZero ? COL.muted : COL.ink}>{isZero ? "0" : c.digits[i]}</text>
      </g>,
    );
  }
  return (
    <g id={c.id} transform={translate(x, y)} opacity={ghost ? 0.85 : 1} dragologyZIndex={z} {...(drag ? { dragologyOnDrag: drag as never } : {})} style={{ cursor: drag ? "grab" : "default" }}>
      {cells}
    </g>
  );
}

/** One handle: a small tab on the right of a piece, pulled out to the right. In a preview of its drop (`rest`)
 *  it is drawn where that drop puts it, and carries no drag of its own. */
function handleEl(s: ProductState, hid: string, rest: Ghost | undefined, at: { x: number; y: number }, w: number, h: number, fill: string, stroke: string, glyph: string, z: string | false, cands: () => ProductState[], spec: (c: ProductState[]) => () => unknown) {
  const p = rest ?? at;
  return (
    <g id={hid} transform={translate(p.x, p.y)} dragologyZIndex={z} {...(rest ? {} : { dragologyOnDrag: spec(cands()) as never })} style={{ cursor: "ew-resize" }}>
      <rect width={w} height={h} rx={4} fill={fill} stroke={stroke} strokeWidth={1.5} />
      <text transform={translate(w / 2, h / 2 + 6)} textAnchor="middle" fontSize={h > 30 ? 20 : 15} fill={COL.ink}>{glyph}</text>
    </g>
  );
}

const draggable: Draggable<ProductState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: ProductState[]) => () => d.closest(cands).withFloating().whenFar(s, { gap: 70 }).onDrop((p: ProductState) => ({ ...p, g: undefined }));
  const els: ReactElement[] = [];
  const pulled = (hid: string) => (s.g && s.g.id === hid ? s.g : undefined);

  // the chart: places across, one row per factor
  const grid: ReactElement[] = [];
  for (let k = 0; k < s.K; k++) {
    const x = colX(s, k);
    grid.push(
      <g id={`head-${k}`} transform={translate(x, HEAD_Y)}>
        <rect width={CW - 3} height={HEAD_H} rx={4} fill={COL.head} stroke={COL.line} />
        <text transform={translate((CW - 3) / 2, HEAD_H / 2 + 5)} textAnchor="middle" fontSize={13} fontFamily="monospace" fill={COL.ink}>{10 ** k}</text>
      </g>,
    );
    for (const row of ["a", "b"] as const)
      grid.push(<rect id={`cell-${row}-${k}`} transform={translate(x, ROW_Y[row])} width={CW - 3} height={ROW_H} rx={4} fill="#ffffff" stroke={COL.faint} />);
  }
  els.push(<g id="chart" dragologyZIndex={-1}>{grid}</g>);

  // the work area, and where the next piece goes
  els.push(<text id="lbl-work" transform={translate(40, WORK_Y + 14)} fontSize={13} fill={COL.muted}>work</text>);
  els.push(<line id="work-rule" x1={40} x2={600} y1={WORK_Y + 22} y2={WORK_Y + 22} stroke={COL.faint} />);
  const nx = nextSlot(s);
  els.push(<rect id="next-slot" transform={translate(40, nx.y - CH / 2)} width={CELL * 2} height={CH} rx={5} fill="none" stroke={COL.faint} strokeDasharray="5 4" />);

  // the answer
  const ans = s.answer;
  els.push(
    <g id="answer-slot" transform={translate(SLOT.x, SLOT.y)}>
      <rect width={SLOT.w} height={SLOT.h} rx={8} fill="#fef9c3" stroke="#a16207" strokeWidth={1.5} strokeDasharray={ans === undefined ? "6 4" : undefined} />
      <text transform={translate(SLOT.w / 2, SLOT.h / 2 + 8)} textAnchor="middle" fontSize={ans === undefined ? 15 : 26} fontFamily="monospace" fill={ans === undefined ? "#a16207" : COL.ink}>
        {ans === undefined ? "answer" : ans.toLocaleString("en-US")}
      </text>
    </g>,
  );

  // the digits in the chart, each with its handle for zeros (right) and, where a 1 is in the picture, for copies (left)
  for (const t of tiles(s)) {
    const tone2 = COL[t.row];
    const ghost = s.g && s.g.id === t.id ? s.g : undefined;
    const tx = t.cx - 16, ty = t.cy - 15;
    const at = ghost ? { x: ghost.x - 15, y: ghost.y - 14 } : { x: tx, y: ty };
    els.push(
      <g id={t.id} transform={translate(at.x, at.y)} dragologyZIndex={z(t.id)} dragologyOnDrag={spec(bodyDrops(s, t.id)) as never} style={{ cursor: t.d === 1 ? "default" : "grab" }}>
        <rect width={ghost ? 30 : 32} height={ghost ? 28 : 30} rx={5} fill={tone2.fill} stroke={tone2.line} strokeWidth={1.5} />
        <text transform={translate(ghost ? 15 : 16, ghost ? 19 : 21)} textAnchor="middle" fontSize={19} fontFamily="monospace" fill={COL.ink}>{t.d}</text>
      </g>,
    );
    const hz = hZero(t.id);
    els.push(handleEl(s, hz, pulled(hz), { x: tx + 34, y: ty + 2 }, TH, 26, COL.head, COL.line, "›", z(hz), () => pullDrops(s, hz), spec));
  }

  // the factors and the pieces made
  for (const c of allChips(s)) {
    const p = posOf(s, c.id);
    const ghost = s.g && s.g.id === c.id ? s.g : undefined;
    els.push(chipBody(c, p.x, p.y, spec(bodyDrops(s, c.id)), z(c.id), ghost));
    // the handles: while one of them is pulled in a preview, only it is drawn, at the end of the piece
    const hs = chipHandles(s, c);
    const mine = s.g && new RegExp(`^h[zt]-${c.id}(@\\d+)?$`).test(s.g.id) ? s.g : undefined; // a preview of one of this piece's handles
    const live: Handle | undefined = mine ? { id: mine.id, row: mine.row } : undefined;
    const shown = live ? [live] : hs;
    if (c.label && !ghost) els.push(<text id={`${c.id}-label`} transform={translate(p.x + width(c) + 12 + shown.length * (HW + 4), p.y + CH / 2 + 5)} fontSize={14} fill={COL.muted}>{c.label}</text>);
    shown.forEach((h, j) => {
      const at = { x: p.x + width(c) + 4 + j * (HW + 4), y: p.y };
      const col = h.row ? COL[h.row] : { fill: COL.head, line: COL.line };
      els.push(handleEl(s, h.id, pulled(h.id), at, HW, CH, col.fill, col.line, "›", z(h.id), () => pullDrops(s, h.id), spec));
    });
    // a factor's copy handle, where it is more than a digit and the other factor is a 1:
    if (c.kind === "factor" && (timesOne(s, c.id) || pulled(hCopy(c.id)))) {
      const hc = hCopy(c.id);
      els.push(handleEl(s, hc, pulled(hc), { x: p.x - 13, y: p.y + 6 }, 11, 26, COL.head, COL.line, "×", z(hc), () => pullDrops(s, hc), spec));
    }
  }
  for (const f of s.fac)
    els.push(<text id={`lbl-${f.id}`} transform={translate(14, facPos(f.id).y + CH / 2 + 6)} fontSize={15} fontFamily="monospace" fill={COL[f.row!].line}>{f.row}</text>);

  return <g>{els}</g>;
};

/** Every handle there is now. */
function allHandles(s: ProductState): string[] {
  const out: string[] = [];
  for (const t of tiles(s)) out.push(hZero(t.id));
  for (const c of allChips(s)) {
    out.push(...chipHandles(s, c).map((h) => h.id));
    if (c.kind === "factor" && timesOne(s, c.id)) out.push(hCopy(c.id));
  }
  return out;
}

/** Every drop of a piece, a chart digit or a handle. */
function moves(s: ProductState): ProductState[] {
  const ids = [...tiles(s).map((t) => t.id), ...allChips(s).map((c) => c.id)];
  return [...ids.flatMap((id) => bodyDrops(s, id)), ...allHandles(s).flatMap((h) => pullDrops(s, h))];
}

export const productAB1: ComponentDef<ProductState> = {
  skill: "product(a, b)#1",
  start,
  draggable,
  moves,
  dragged: (to: ProductState) => to.g!.id,
  result: (s) => s.answer,
};
