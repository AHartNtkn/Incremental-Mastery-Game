// The component of `equiv_scale` (grade 4): the fraction equal to x with its numerator and its denominator both
// multiplied by a whole number k. Notes 163 (the tests) and 169 (the framework).
//
// The picture, two linked views of the fraction x = n/d: a bar on a number line (the whole cut into d parts,
// n of them shaded; as many wholes as the fraction reaches), and under it a lens: the first part of the bar
// drawn large and cut into k equal parts, which is what the multiplier does to every part. Both are drawn from
// the givens alone and never change. Below, the result is built in two views: a counter (a pad of five place
// columns of chips: ones, tens, hundreds, thousands, ten thousands) on which a count is laid, and a fraction frame
// with a numerator slot over a denominator slot, empty to begin with.
//
// The method (the skill's rules `times` and `finish`): one of x's two numbers times k, then the other times k,
// and the two written as the new fraction, numerator over denominator.
//
// Own steps (each is built by drops on the counter, then the counter is lifted onto a slot):
//   es.times    lay a count on the counter and lift it onto a slot of the frame while the other slot is empty: the
//               count is the numerator (upper slot) or the denominator (lower slot) times k. inputs [part, k],
//               result the count as laid. The player supplies the product: how many chips in each place. The drops
//               that lay it, pulling a column's handle, are `part` of this step.
//   es.finish   the same with one slot already filled: the count lifted onto the other slot is the other number
//               times k, and the two slots then read as the new fraction. inputs [x, k, scaled], result the fraction
//               "c/e" as the slots now stand. The drops that lay the count are `part` of this step.
// The place a count is lifted to says only which of x's numbers it is a product of (and so where it sits in the
// fraction): nothing on the screen says which product a count is, or whether it is right.
// A count lifted onto a slot that is full replaces what was there. The result is the fraction written in the
// frame once both slots hold a count.
//
// What the component does by itself, each predictable at a glance and none working anything out: a pulled handle
// lays whole chips of its place under the hand and the digit under the column reads off the chips laid (hidden while
// the handle is held); a lifted counter puts its count in the slot as a number and the counter goes back to empty;
// the frame reads the two slots as numerator over denominator.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, blind, own, part, shows, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Slot = "num" | "den";
export type EquivState = ComponentState & {
  x: string;
  n: number;
  d: number;
  k: number;
  /** The chips laid on the counter, by place (ones first). */
  digits: number[];
  /** The counts lifted onto the slots. */
  num?: number;
  den?: number;
  /** The id of the piece the last drop moved. */
  piece?: string;
  /** In a preview of a drop only: where the counter would be drawn (the middle of the slot it would go to). */
  g?: { dx: number; dy: number };
};

export const TIMES = "es.times";
export const FINISH = "es.finish";
const PLACES = 5; // ones to ten thousands: a number up to 100 times a number up to 100 is at most 10,000

/** Whether a `times` step on these values is the base's, read from the base list's words: `one_digit_product` takes
 *  factors 0 to 9, so one of x's numbers and k both at most 9 is a table fact. Beyond that it is the player's (no
 *  entry of the base list multiplies larger numbers; `properties_within_100` splits a product, it doesn't give one).
 *  The component carries both kinds out the same way. `finish` joins a second product to the first: the same. */
export function isBase(rule: string, inputs: number[]): boolean {
  if (rule !== TIMES) return false;
  const [p, k] = inputs;
  return p <= 9 && k <= 9;
}

export const parseFraction = (x: string): { n: number; d: number } => {
  const m = /^\s*(\d+)\s*\/\s*(\d+)\s*$/.exec(String(x));
  return m ? { n: Number(m[1]), d: Number(m[2]) } : { n: NaN, d: NaN };
};
export const countOf = (digits: number[]): number => digits.reduce((a, v, p) => a + v * 10 ** p, 0);

function start(g: Record<string, Value>): EquivState {
  const x = String(g.x);
  const { n, d } = parseFraction(x);
  return begin("equiv_scale", { x, n, d, k: Number(g.k), digits: Array(PLACES).fill(0) as number[] });
}

// ---- what each drop leads to (every target state is built with `own` or `part`) ----------------------------
const stepRule = (s: EquivState) => (s.num !== undefined || s.den !== undefined ? FINISH : TIMES);

/** The handle of place p let go with v chips laid there (part of the step the count is for). */
export function pullDrop(s: EquivState, p: number, v: number): EquivState {
  const digits = s.digits.slice();
  digits[p] = v;
  return part(s, stepRule(s), { digits, piece: `h-${p}` });
}
/** The counter lifted onto a slot: the step's last drop, `times` for the first count and `finish` for the other. */
export function liftDrop(s: EquivState, slot: Slot): EquivState {
  const c = countOf(s.digits);
  const other = slot === "num" ? s.den : s.num;
  const next = { digits: Array(PLACES).fill(0) as number[], [slot]: c, piece: "pad" } as Partial<EquivState>;
  if (other === undefined) return own(s, TIMES, [slot === "num" ? s.n : s.d, s.k], c, next);
  const frac = slot === "num" ? `${c}/${other}` : `${other}/${c}`;
  return own(s, FINISH, [s.x, s.k, other], frac, next);
}
/** The drops of one place's handle: every number of chips but the one laid. */
export function handleDrops(s: EquivState, p: number): EquivState[] {
  return Array.from({ length: 10 }, (_, v) => v).filter((v) => v !== s.digits[p]).map((v) => pullDrop(s, p, v));
}
function moves(s: EquivState): EquivState[] {
  return [...Array.from({ length: PLACES }, (_, p) => handleDrops(s, p)).flat(), liftDrop(s, "num"), liftDrop(s, "den")];
}
const dragged = (to: EquivState): string => to.piece as string;
const resultOf = (s: EquivState): string | undefined => (s.num !== undefined && s.den !== undefined ? `${s.num}/${s.den}` : undefined);

// ---- layout ----------------------------------------------------------------------------------------------
const W = 900, H = 570;
const BX = 40, BW = 820; // the bar: left edge, width
const BAR = { y: 78, h: 38 };
const LENS = { y: 168, h: 34 };
const PAD = { x: 30, y: 258, w: 410, h: 304 };
const COLW = 74, CHIP = { w: 62, h: 20 }, STACK_BASE = 224; // inside the pad
const colX = (p: number) => 18 + (PLACES - 1 - p) * COLW;
const SLOT = { x: 560, w: 280, h: 96, num: { y: 292 }, den: { y: 442 }, line: 410 };
const slotCenter = (slot: Slot) => ({ x: SLOT.x + SLOT.w / 2, y: SLOT[slot].y + SLOT.h / 2 });
const padCenter = { x: PAD.x + PAD.w / 2, y: PAD.y + PAD.h - 26 }; // the middle of the plate it is lifted by

const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", zone: "#f8fafc", shade: "#60a5fa", edge: "#1d4ed8", cell: "#dbeafe", chip: ["#fde68a", "#bbf7d0", "#bfdbfe", "#fbcfe8", "#ddd6fe"] };

// ---- drawing ---------------------------------------------------------------------------------------------
const draggable: Draggable<EquivState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const els: ReactElement[] = [];

  // the givens, unless a caller already shows them
  if (shows(s, "x")) {
    const wholes = Math.max(1, Math.ceil(s.n / s.d));
    const L = BW / wholes;
    const unit = L / s.d;
    const fine = unit >= 2.5;
    els.push(
      <g id="x-card" transform={translate(20, 8)}>
        <rect width={150} height={52} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
        <text transform={translate(75, 38)} textAnchor="middle" fontSize={30} fontFamily="monospace" fill={COL.ink}>{s.x}</text>
      </g>,
      <g id="bar" transform={translate(BX, BAR.y)}>
        <rect width={BW} height={BAR.h} fill="#ffffff" stroke={COL.line} strokeWidth={1} />
        <rect width={Math.min(BW, (s.n / s.d) * L)} height={BAR.h} fill={COL.shade} />
        {fine && Array.from({ length: wholes * s.d + 1 }, (_, i) => (
          <line id={`bt-${i}`} x1={i * unit} x2={i * unit} y1={0} y2={BAR.h} stroke={i % s.d === 0 ? COL.ink : COL.edge} strokeOpacity={i % s.d === 0 ? 1 : 0.55} strokeWidth={i % s.d === 0 ? 2 : 1} />
        ))}
        {!fine && Array.from({ length: wholes + 1 }, (_, i) => <line id={`bw-${i}`} x1={i * L} x2={i * L} y1={0} y2={BAR.h} stroke={COL.ink} strokeWidth={2} />)}
        <rect width={BW} height={BAR.h} fill="none" stroke={COL.ink} strokeWidth={2} />
        <text transform={translate(0, BAR.h + 20)} textAnchor="middle" fontSize={16} fill={COL.muted}>0</text>
        <text transform={translate(BW, BAR.h + 20)} textAnchor="middle" fontSize={16} fill={COL.muted}>{wholes}</text>
      </g>,
    );
  }
  if (shows(s, "k")) {
    const wholes = Math.max(1, Math.ceil((shows(s, "x") ? s.n / s.d : 1)));
    const unitW = shows(s, "x") ? BW / wholes / s.d : BW;
    const fillFirst = !shows(s, "x") || s.n >= 1;
    els.push(
      <g id="k-card" transform={translate(200, 8)}>
        <rect width={110} height={52} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
        <text transform={translate(55, 38)} textAnchor="middle" fontSize={30} fontFamily="monospace" fill={COL.ink}>× {s.k}</text>
      </g>,
      <g id="lens" transform={translate(BX, LENS.y)}>
        {shows(s, "x") && (
          <path d={`M 0 ${BAR.y + BAR.h - LENS.y} L 0 0 M ${unitW} ${BAR.y + BAR.h - LENS.y} L ${BW} 0`} fill="none" stroke={COL.line} strokeWidth={1} strokeDasharray="4 4" />
        )}
        <rect width={BW} height={LENS.h} fill={fillFirst ? COL.shade : "#ffffff"} />
        {Array.from({ length: s.k + 1 }, (_, i) => <line id={`lt-${i}`} x1={(i * BW) / s.k} x2={(i * BW) / s.k} y1={0} y2={LENS.h} stroke={COL.ink} strokeWidth={i === 0 || i === s.k ? 2 : 1} strokeOpacity={i === 0 || i === s.k ? 1 : 0.6} />)}
        <rect width={BW} height={LENS.h} fill="none" stroke={COL.ink} strokeWidth={2} />
      </g>,
    );
  }

  // the counter: five place columns, each a stack of chips with a handle on top, and a plate to lift it by
  const gx = s.g ? s.g.dx : 0, gy = s.g ? s.g.dy : 0;
  const pad: ReactElement[] = [
    <rect id="board" width={PAD.w} height={PAD.h} rx={12} fill={COL.zone} stroke={COL.line} strokeWidth={1.5} />,
  ];
  for (let p = 0; p < PLACES; p++) {
    const v = s.digits[p];
    const x = colX(p);
    const holding = draggedId === `h-${p}`;
    pad.push(
      <g id={`col-${p}`}>
        {Array.from({ length: v }, (_, i) => (
          <g id={`chip-${p}-${i}`} transform={translate(x, STACK_BASE - (i + 1) * CHIP.h)}>
            <rect width={CHIP.w} height={CHIP.h - 2} rx={4} fill={COL.chip[p]} stroke={COL.ink} strokeWidth={1} />
            <text transform={translate(CHIP.w / 2, CHIP.h - 6)} textAnchor="middle" fontSize={12} fontFamily="monospace" fill={COL.ink}>{10 ** p}</text>
          </g>
        ))}
        <rect transform={translate(x - 4, STACK_BASE)} width={CHIP.w + 8} height={3} fill={COL.ink} />
        <text transform={translate(x + CHIP.w / 2, STACK_BASE + 32)} textAnchor="middle" fontSize={26} fontFamily="monospace" fill={COL.ink}>{holding ? "…" : v}</text>
      </g>,
    );
    const drag = () => d.closest([...handleDrops(s, p), s]).whenFar(s, { gap: 90 });
    pad.push(
      <g id={`h-${p}`} transform={translate(x, STACK_BASE - v * CHIP.h - 26)} dragologyZIndex={z(`h-${p}`)} dragologyOnDrag={drag as never} style={{ cursor: "ns-resize" }}>
        <rect width={CHIP.w} height={22} rx={6} fill="#e2e8f0" stroke={COL.muted} strokeWidth={1.5} />
        <text transform={translate(CHIP.w / 2, 17)} textAnchor="middle" fontSize={15} fill={COL.ink}>▲</text>
      </g>,
    );
  }
  const lift = () => d.closest([liftDrop(s, "num"), liftDrop(s, "den")].map((t, i) => ({ ...t, g: { dx: slotCenter(i === 0 ? "num" : "den").x - padCenter.x, dy: slotCenter(i === 0 ? "num" : "den").y - padCenter.y } })).concat([s as never])).with(blind(s)).withFloating().whenFar(s, { gap: 160 }).onDrop((t: EquivState) => ({ ...t, g: undefined }));
  pad.push(
    <g id="pad" transform={translate(0, 0)} dragologyZIndex={z("pad")} dragologyOnDrag={lift as never} style={{ cursor: "grab" }}>
      <rect transform={translate(20, PAD.h - 40)} width={PAD.w - 40} height={28} rx={8} fill="#e2e8f0" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(PAD.w / 2, PAD.h - 20)} textAnchor="middle" fontSize={18} fill={COL.ink}>⇨</text>
    </g>,
  );
  els.push(<g id="counter" transform={translate(PAD.x + gx, PAD.y + gy)} dragologyZIndex={z("pad")}>{pad}</g>);

  // the fraction frame: numerator over denominator, each a slot
  const slot = (id: Slot, val: number | undefined): ReactElement => (
    <g id={id} transform={translate(SLOT.x, SLOT[id].y)}>
      <rect width={SLOT.w} height={SLOT.h} rx={12} fill={val === undefined ? COL.zone : "#ffffff"} stroke={COL.ink} strokeWidth={2} strokeDasharray={val === undefined ? "8 6" : undefined} />
      {val !== undefined && <text transform={translate(SLOT.w / 2, SLOT.h / 2 + 16)} textAnchor="middle" fontSize={48} fontFamily="monospace" fill={COL.ink}>{val}</text>}
    </g>
  );
  els.push(
    slot("num", s.num),
    <line id="vinculum" x1={SLOT.x} x2={SLOT.x + SLOT.w} y1={SLOT.line} y2={SLOT.line} stroke={COL.ink} strokeWidth={5} />,
    slot("den", s.den),
  );
  return <g>{els}</g>;
};

export const equivScale: ComponentDef<EquivState> = {
  skill: "equiv_scale",
  start,
  draggable,
  moves,
  dragged,
  result: resultOf,
  resultPieces: (s) => [
    ...(s.num !== undefined ? [{ id: "num", value: s.num }] : []),
    ...(s.den !== undefined ? [{ id: "den", value: s.den }] : []),
  ],
  size: { w: W, h: H },
};
