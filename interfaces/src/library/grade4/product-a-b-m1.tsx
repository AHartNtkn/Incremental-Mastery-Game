// The component of `product(a, b)#1` (grade 4): the product of two whole numbers when it takes one fact, one
// shift or one place: a fact, a number times ten / a hundred / a thousand, a digit times a number at a place,
// and a term times a term. Notes 163 (the tests) and 169 (the framework).
//
// Own steps, each one drag, each by pulling zeros out of a piece's right-hand handle:
//   pv.times_pow10   pull the handle of a factor: its digits get that many zeros after them. The player
//                    supplies which factor is the number (the other is the power) and how many zeros.
//   pv.place_product pull the handle of a digit product (the "4 x 3" piece, 12): it gets that many zeros after
//                    it, which is writing it in its place. The player supplies which piece and how many zeros;
//                    the terms it goes with are those of the two digits it was made from. There is no row of places: the
//                    result is the piece with the zeros that were pulled out.
// Base steps (the player chooses the pieces, the component works out the result):
//   pv.split         drag a factor into the chart: its digits, one per place
//   mul.zero/one/fact drag a digit (or a one-digit factor) onto another digit: their product, a new piece
//   pv.term          drag a digit out of the chart, to the work area: the digit with its place's zeros; or drag a
//                    product piece onto a digit of the chart: the piece at that digit's place
//   ans.state        drag a piece onto the answer
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Value } from "../framework";

type Kind = "factor" | "p" | "term" | "res";
/** A piece: its digits, then `zeros` zeros after them. `row` is the factor it comes from (colour). */
type Chip = { id: string; kind: Kind; digits: string; zeros: number; label?: string; row?: "a" | "b"; pulled?: boolean; src?: string[] };
// `src`: the digits a piece was made from (a digit product: its two digits; a term: its digit)
type Ghost = { id: string; x: number; y: number };
export type ProductState = ComponentState & {
  a: number; b: number;
  K: number; // columns of the chart
  fac: Chip[]; // the two factors, a then b
  split: { a: boolean; b: boolean }; // whose digits are written in the chart
  work: Chip[]; // the pieces made so far
  n: number;
  answer?: number;
  g?: Ghost; // where the dragged piece sits in a preview of a drop; cleared when the drop lands
};

// ---- layout ---------------------------------------------------------------------------------------------
const CELL = 34, CH = 38; // one digit of a piece
const X0 = 330, CW = 56; // chart: left edge, column width
const HEAD_Y = 44, HEAD_H = 24;
const ROW_Y = { a: 76, b: 134 }, ROW_H = 48;
const WORK_Y = 232;
const SLOT = { x: 640, y: 250, w: 220, h: 70 }; // the answer
const PLACES = ["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands", "millions"];
const PLACE_ONE = ["one", "ten", "hundred", "thousand", "ten-thousand", "hundred-thousand", "million"];
const placeName = (n: number, k: number) => (n === 1 ? PLACE_ONE[k] : PLACES[k]);
const MAXZ = 5; // most zeros one pull can give

const val = (c: Chip) => Number(c.digits) * 10 ** c.zeros;
const digitsOf = (n: number): number[] => String(n).split("").reverse().map(Number); // ones first
const width = (c: Chip) => (c.digits.length + c.zeros) * CELL;
const colX = (s: ProductState, k: number) => X0 + (s.K - 1 - k) * CW;
const workLH = (len: number) => Math.min(48, Math.floor(330 / Math.max(len, 1)));
const workY = (i: number, len: number) => WORK_Y + 30 + i * workLH(len);
const facPos = (id: string) => ({ x: 40, y: id === "f-a" ? ROW_Y.a + (ROW_H - CH) / 2 : ROW_Y.b + (ROW_H - CH) / 2 });
const rowOf = (id: string): "a" | "b" => (id === "f-a" ? "a" : "b");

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
    split: { a: false, b: false },
    work: [] as Chip[],
    n: 0,
  });
}

// ---- the pieces of the picture --------------------------------------------------------------------------
type Tile = { id: string; row: "a" | "b"; k: number; d: number; cx: number; cy: number };
function tiles(s: ProductState): Tile[] {
  const out: Tile[] = [];
  for (const row of ["a", "b"] as const) {
    if (!s.split[row]) continue;
    digitsOf(s[row]).forEach((d, k) => out.push({ id: `d-${row}-${k}`, row, k, d, cx: colX(s, k) + CW / 2, cy: ROW_Y[row] + ROW_H / 2 }));
  }
  return out;
}
const allChips = (s: ProductState): Chip[] => [...s.fac, ...s.work];
const posOf = (s: ProductState, id: string): { x: number; y: number } => {
  if (id.startsWith("f-")) return facPos(id);
  const i = s.work.findIndex((c) => c.id === id);
  return { x: 40, y: workY(i, s.work.length) };
};
/** A digit the player can multiply or take a term of: a tile of the chart, or a one-digit factor. */
type Operand = { id: string; d: number; cx: number; cy: number };
function operands(s: ProductState): Operand[] {
  const out: Operand[] = tiles(s).map((t) => ({ id: t.id, d: t.d, cx: t.cx, cy: t.cy }));
  for (const f of s.fac)
    if (f.digits.length === 1 && f.zeros === 0) {
      const p = facPos(f.id);
      out.push({ id: f.id, d: Number(f.digits), cx: p.x + CELL / 2, cy: p.y + CH / 2 });
    }
  return out;
}

// ---- what each drop leads to (every target state is built with `own`, so every drop is recorded) ---------
const withGhost = (s: ProductState, g: Ghost): ProductState => ({ ...s, g });
const nextId = (s: ProductState) => `c-${s.n}`;
const added = (s: ProductState, c: Chip): Pick<ProductState, "work" | "n"> => ({ work: [...s.work, c], n: s.n + 1 });
const nextSlot = (s: ProductState) => ({ x: 40 + CELL, y: workY(s.work.length, s.work.length + 1) + CH / 2 });
const mulRule = (x: number, y: number) => (x === 0 || y === 0 ? "mul.zero" : x === 1 || y === 1 ? "mul.one" : "mul.fact");

/** The terms a digit product is written with: the term of each digit it was made from, once the player has
 *  made them (none where a digit has no term yet). */
function terms(s: ProductState, p: Chip): Chip[] {
  const out = (p.src ?? []).map((d) => s.work.find((c) => c.kind === "term" && c.src?.[0] === d));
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

/** The drops of a piece's body: onto a digit, into the chart, onto the answer, to the work area. */
export function bodyDrops(s: ProductState, id: string): ProductState[] {
  const out: ProductState[] = [];
  const push = (n: ProductState, x: number, y: number) => out.push(withGhost(n, { id, x, y }));
  const tile = tiles(s).find((t) => t.id === id);
  const chip = allChips(s).find((c) => c.id === id);
  const ops = operands(s).filter((o) => o.id !== id);
  const mine = tile ? tile.d : chip && chip.digits.length === 1 && chip.zeros === 0 ? Number(chip.digits) : undefined;

  if (mine !== undefined)
    for (const o of ops) {
      const c: Chip = { id: nextId(s), kind: "p", digits: String(mine * o.d), zeros: 0, label: `${mine} × ${o.d}`, src: [id, o.id] };
      push(own(s, mulRule(mine, o.d), [mine, o.d], mine * o.d, added(s, c)), o.cx, o.cy);
    }
  if (tile) {
    const c: Chip = { id: nextId(s), kind: "term", digits: String(tile.d), zeros: tile.k, label: `${tile.d} ${placeName(tile.d, tile.k)}`, row: tile.row, src: [tile.id] };
    const at = nextSlot(s);
    push(own(s, "pv.term", [tile.d, tile.k], tile.d * 10 ** tile.k, added(s, c)), at.x, at.y);
  }
  if (chip) {
    if (chip.kind === "factor" && !chip.pulled && !s.split[rowOf(id)]) {
      const row = rowOf(id);
      for (let k = 0; k < s.K; k++)
        push(own(s, "pv.split", [val(chip)], digitsOf(val(chip)), { split: { ...s.split, [row]: true } }), colX(s, k) + CW / 2, ROW_Y[row] + ROW_H / 2);
    }
    if (chip.kind === "p")
      for (const t of tiles(s)) {
        const c: Chip = { id: nextId(s), kind: "res", digits: chip.digits, zeros: chip.zeros + t.k, label: `${val(chip)} ${placeName(val(chip), t.k)}` };
        push(own(s, "pv.term", [val(chip), t.k], val(chip) * 10 ** t.k, added(s, c)), t.cx, t.cy);
      }
    push(own(s, "ans.state", [val(chip)], val(chip), { answer: val(chip) }), SLOT.x + SLOT.w / 2, SLOT.y + SLOT.h / 2);
  }
  return out;
}

/** The drops of a piece's handle: the same piece with n more zeros after its digits, n = 1 .. MAXZ. */
export function pullDrops(s: ProductState, id: string): ProductState[] {
  const out: ProductState[] = [];
  for (let n = 1; n <= MAXZ; n++) {
    if (id.startsWith("f-")) {
      const i = s.fac.findIndex((c) => c.id === id);
      const me = s.fac[i], other = s.fac[1 - i];
      const fac = s.fac.map((c) => (c.id === id ? { ...c, zeros: c.zeros + n, pulled: true } : c));
      out.push(withGhost(own(s, "pv.times_pow10", [val(me), val(other)], val(me) * 10 ** n, { fac }), { id: `pull-${id}`, x: 0, y: 0 }));
    } else {
      const me = s.work.find((c) => c.id === id)!;
      const [ta, tb] = terms(s, me);
      const work = s.work.map((c) => (c.id === id ? { ...c, zeros: c.zeros + n, pulled: true } : c));
      out.push(withGhost(own(s, "pv.place_product", [val(me), val(ta), val(tb)], val(me) * 10 ** n, { work }), { id: `pull-${id}`, x: 0, y: 0 }));
    }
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

const draggable: Draggable<ProductState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: ProductState[]) => () => d.closest(cands).withFloating().whenFar(s, { gap: 70 }).onDrop((p: ProductState) => ({ ...p, g: undefined }));
  const els: ReactElement[] = [];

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

  // the digits in the chart
  for (const t of tiles(s)) {
    const tone2 = COL[t.row];
    const ghost = s.g && s.g.id === t.id ? s.g : undefined;
    const at = ghost ? { x: ghost.x - 15, y: ghost.y - 14 } : { x: t.cx - 17, y: t.cy - CH / 2 };
    els.push(
      <g id={t.id} transform={translate(at.x, at.y)} dragologyZIndex={z(t.id)} dragologyOnDrag={spec(bodyDrops(s, t.id)) as never} style={{ cursor: "grab" }}>
        <rect width={ghost ? 30 : 34} height={ghost ? 28 : CH} rx={5} fill={tone2.fill} stroke={tone2.line} strokeWidth={1.5} />
        <text transform={translate(ghost ? 15 : 17, ghost ? 19 : 26)} textAnchor="middle" fontSize={19} fontFamily="monospace" fill={COL.ink}>{t.d}</text>
      </g>,
    );
  }

  // the factors and the pieces made
  for (const c of allChips(s)) {
    const p = posOf(s, c.id);
    const ghost = s.g && s.g.id === c.id ? s.g : undefined;
    els.push(chipBody(c, p.x, p.y, spec(bodyDrops(s, c.id)), z(c.id), ghost));
    if (c.label && !ghost) els.push(<text id={`${c.id}-label`} transform={translate(p.x + width(c) + 14, p.y + CH / 2 + 5)} fontSize={14} fill={COL.muted}>{c.label}</text>);
    const pulling = !!s.g && s.g.id === `pull-${c.id}`; // a preview of this handle's drop: the piece is already pulled
    const canPull = c.kind === "factor" ? canShift(s, c.id) : canPlace(s, c.id);
    if (canPull || pulling) {
      const hx = p.x + width(c) + 4;
      els.push(
        <g id={`pull-${c.id}`} transform={translate(hx, p.y)} dragologyZIndex={z(`pull-${c.id}`)} {...(canPull ? { dragologyOnDrag: spec(pullDrops(s, c.id)) as never } : {})} style={{ cursor: "ew-resize" }}>
          <rect width={22} height={CH} rx={5} fill={COL.head} stroke={COL.line} strokeWidth={1.5} />
          <text transform={translate(11, CH / 2 + 7)} textAnchor="middle" fontSize={20} fill={COL.ink}>›</text>
        </g>,
      );
    }
  }
  for (const f of s.fac)
    els.push(<text id={`lbl-${f.id}`} transform={translate(16, facPos(f.id).y + CH / 2 + 6)} fontSize={15} fontFamily="monospace" fill={COL[f.row!].line}>{f.row}</text>);

  return <g>{els}</g>;
};

/** Every drop of a piece, a chart digit or a handle. */
function moves(s: ProductState): ProductState[] {
  const ids = [...tiles(s).map((t) => t.id), ...allChips(s).map((c) => c.id)];
  const out = ids.flatMap((id) => bodyDrops(s, id));
  for (const c of allChips(s)) if (c.kind === "factor" ? canShift(s, c.id) : canPlace(s, c.id)) out.push(...pullDrops(s, c.id));
  return out;
}

export const productAB1: ComponentDef<ProductState> = {
  skill: "product(a, b)#1",
  start,
  draggable,
  moves,
  result: (s) => s.answer,
};
