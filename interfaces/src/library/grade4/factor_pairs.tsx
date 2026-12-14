// The component of `factor_pairs` (grade 4): every factor pair of a whole number, each listed once. Notes 163
// (the tests) and 169 (the framework).
//
// The pieces: n unit squares in a heap, a table to lay them out on, and a shelf for the rectangles kept. A
// factor pair is a rectangle the n squares make exactly, so the table holds a frame that is pulled out at its
// corner, a wide and q tall, and the squares flow into it in rows from the heap. Whatever the frame's shape,
// the squares sit as they fall: leftover squares stay in the heap, cells beyond the last square stay empty. The
// number of squares in the frame is never written; the pieces show it by how they sit.
//
// The skill's definition lists no own steps, so these two are decided here, from the method a teacher shows
// (try a factor a: how many a's does n hold, and does that leave nothing over; each rectangle that does is a
// pair, listed once):
//   fp.fit   [n, a] -> q   pull the corner pin of the frame out to a columns and q rows: the player supplies
//                          both, a is the factor tried (what it works on) and q the number of rows of a that
//                          the n squares fill. The same gesture on every value. Where fact_quotient is the
//                          base's (a at most 9, n = a x q with q at most 9, `isBase`), the component carries out
//                          that q wherever the pin ends in the column of a: nothing before the drop tells.
//   fp.pair  [n, a, q] -> [a, q]   drag the tag of the frame ("a x q") onto the shelf: the rectangle is listed
//                          as a pair. Never base. The player decides it is a pair; a frame with squares left
//                          over, or hollow cells, is listed the same way if the player puts it there.
//   (part of fp.pair)      drag a card off the shelf: taking a listed pair back.
// Only the final list is the result; whether it is every pair, each once, is the problem's checker's.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, part, type ComponentDef, type ComponentState, type Value } from "../framework";

type Pair = [number, number];
/** A piece in a preview of its drop (cleared when the drop lands). pin: where the corner is pulled to, in
 *  columns and rows; card: the pair taken off the shelf. */
type Ghost = { id: string; a?: number; q?: number; pair?: Pair };
export type PairsState = ComponentState & {
  n: number;
  frame?: { a: number; q: number }; // none until the pin is first pulled out
  kept: Pair[]; // the shelf, in the order listed, each as made
  g?: Ghost;
};

// ---- layout ---------------------------------------------------------------------------------------------
const LIM = 120; // most columns or rows the table has
const OX = 40, OY = 80; // the table's top-left corner
const HEAP = { x: 610, y: 20 };
const SHELF = { x: 610, y: 240, w: 270, h: 340 };
const TAGW = 64, TAGH = 24;

const lim = (n: number) => Math.min(n, LIM);
/** One square's side on the table: the table is lim(n) squares each way, and fits on the screen. */
export const cellOf = (n: number) => Math.max(4, Math.min(24, Math.floor(500 / (lim(n) + 1))));

/** Whether fp.fit on these values is the base's: n ÷ a is a fact (fact_quotient: a from 1 to 9, n = a × q, q
 *  from 0 to 9), as `component_brief.py grade4 base` answers for that entry. fp.pair never is. */
export function isBase(rule: string, inputs: number[], result: unknown): boolean {
  if (rule !== "fp.fit") return false;
  const [n, a] = inputs, q = result as number;
  return a >= 1 && a <= 9 && q >= 0 && q <= 9 && n === a * q;
}
/** The step's own rules, as the test judges them (the step library has no entry for either): fit is right
 *  when q is how many whole a's n holds, pair when the product of the two is n. */
export const verdict = (rule: string, inputs: number[], result: unknown): "right" | "wrong" =>
  rule === "fp.fit" ? (Math.floor(inputs[0] / inputs[1]) === result ? "right" : "wrong")
  : (inputs[1] * inputs[2] === inputs[0] && (result as Pair)[0] === inputs[1] && (result as Pair)[1] === inputs[2] ? "right" : "wrong");

const filled = (s: PairsState) => (s.frame ? Math.min(s.n, s.frame.a * s.frame.q) : 0);

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, kept: [] as Pair[] });
}

// ---- what each drop leads to (every target state is built with `own` or `part`) -----------------------
/** The drops of the corner pin: any column a and row qy of the table. Where the step is the base's on (n, a)
 *  the frame lands with the rows the fact gives; otherwise with the rows the pin was pulled to. */
export function pinDrops(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  const m = lim(s.n);
  for (let a = 1; a <= m; a++) {
    const fact = s.n % a === 0 && isBase("fp.fit", [s.n, a], s.n / a) ? s.n / a : undefined;
    for (let qy = 1; qy <= m; qy++) {
      const q = fact ?? qy;
      out.push(own(s, "fp.fit", [s.n, a], q, { frame: { a, q }, g: { id: "pin", a, q: qy } }));
    }
  }
  return out;
}
/** The drop of the tag: the rectangle as it is now goes on the shelf. */
export function tagDrops(s: PairsState): PairsState[] {
  const f = s.frame;
  return f ? [own(s, "fp.pair", [s.n, f.a, f.q], [f.a, f.q], { kept: [...s.kept, [f.a, f.q] as Pair], g: { id: "tag" } })] : [];
}
/** The drops of the cards: each taken off the shelf. */
export function cardDrops(s: PairsState): PairsState[] {
  return s.kept.map((p, i) => part(s, "fp.pair", { kept: s.kept.filter((_, j) => j !== i), g: { id: `card-${i}`, pair: p } }));
}
function moves(s: PairsState): PairsState[] {
  return [...pinDrops(s), ...tagDrops(s), ...cardDrops(s)];
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#e2e8f0", sq: "#dbeafe", sqLine: "#2563eb", pin: "#fef3c7", pinLine: "#b45309", tag: "#fef9c3" };

/** A cheap pseudo-random in [0,1) for a square of the heap: the pile looks like a pile, and no rectangle is in it. */
const rnd = (i: number, k: number) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };

function heapPath(n: number, count: number, c: number): string {
  const cols = Math.ceil(Math.sqrt(n * 1.6)) + 1, sp = c * 1.5;
  const d: string[] = [];
  for (let i = 0; i < count; i++) {
    const cx = HEAP.x + 20 + (i % cols) * sp + (rnd(i, 1) - 0.5) * c * 0.8 + (Math.floor(i / cols) % 2) * sp * 0.4;
    const cy = HEAP.y + 70 + Math.floor(i / cols) * sp + (rnd(i, 2) - 0.5) * c * 0.8;
    const t = (rnd(i, 3) - 0.5) * 0.6, h = (c - 1) / 2, co = Math.cos(t) * h, si = Math.sin(t) * h;
    d.push(`M${cx - co + si} ${cy - si - co}L${cx + co + si} ${cy + si - co}L${cx + co - si} ${cy + si + co}L${cx - co - si} ${cy - si + co}Z`);
  }
  return d.join("");
}

const slot = (i: number, count: number) => {
  const rowH = Math.min(92, Math.floor(300 / Math.max(1, Math.ceil(count / 2))));
  return { x: SHELF.x + 6 + (i % 2) * 135, y: SHELF.y + 26 + Math.floor(i / 2) * rowH, h: rowH - 4 };
};

/** A kept rectangle as a small card: lying flat (a rectangle turned is the same rectangle), labelled as made. */
function card(id: string, p: Pair, x: number, y: number, h: number, opacity: number, z: string | false, drag?: () => unknown): ReactElement {
  const w = Math.max(p[0], p[1]), t = Math.min(p[0], p[1]);
  const m = Math.min(110 / w, Math.max(6, h - 26) / t, 12);
  return (
    <g id={id} transform={translate(x, y)} opacity={opacity} dragologyZIndex={z} {...(drag ? { dragologyOnDrag: drag as never } : {})} style={{ cursor: drag ? "grab" : "default" }}>
      <rect width={130} height={h} rx={6} fill="#ffffff" stroke={COL.line} />
      <rect x={10} y={6} width={w * m} height={t * m} fill={COL.sq} stroke={COL.sqLine} strokeWidth={1} />
      <text transform={translate(65, h - 8)} textAnchor="middle" fontSize={14} fontFamily="monospace" fill={COL.ink}>{p[0]} × {p[1]}</text>
    </g>
  );
}

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: PairsState[], gap = 70) => () => d.closest(cands).withFloating().whenFar(s, { gap }).onDrop((p: PairsState) => ({ ...p, g: undefined }));
  const c = cellOf(s.n), g = s.g;
  const els: ReactElement[] = [];

  // while the pin is being pulled the frame is only an outline, and the squares wait in the heap: what the
  // drop would give is not shown (P step 5, rule 2)
  const pulling = g?.id === "pin";
  const f = pulling ? { a: g!.a!, q: g!.q! } : s.frame;
  const inFrame = pulling ? 0 : filled(s);
  const pinAt = f ? { x: OX + f.a * c, y: OY + f.q * c } : { x: OX, y: OY };

  // the table
  if (f) {
    const grid: string[] = [];
    for (let i = 0; i <= f.a; i++) grid.push(`M${OX + i * c} ${OY}v${f.q * c}`);
    for (let j = 0; j <= f.q; j++) grid.push(`M${OX} ${OY + j * c}h${f.a * c}`);
    const sq: string[] = [];
    for (let i = 0; i < inFrame; i++) sq.push(`M${OX + (i % f.a) * c + 0.5} ${OY + Math.floor(i / f.a) * c + 0.5}h${c - 1}v${c - 1}h${-(c - 1)}z`);
    els.push(
      <g id="frame">
        <rect transform={translate(OX, OY)} width={f.a * c} height={f.q * c} fill="#ffffff" />
        <path d={grid.join("")} stroke={COL.faint} strokeWidth={1} fill="none" />
        <path d={sq.join("")} fill={COL.sq} stroke={COL.sqLine} strokeWidth={c >= 8 ? 1 : 0} />
        <rect transform={translate(OX, OY)} width={f.a * c} height={f.q * c} fill="none" stroke={COL.line} strokeWidth={1.5} />
      </g>,
    );
    if (!pulling) {
      els.push(<text id="lbl-a" transform={translate(OX + (f.a * c) / 2, OY - 8)} textAnchor="middle" fontSize={13} fontFamily="monospace" fill={COL.muted}>{f.a}</text>);
      els.push(<text id="lbl-q" transform={translate(OX - 8, OY + (f.q * c) / 2 + 5)} textAnchor="end" fontSize={13} fontFamily="monospace" fill={COL.muted}>{f.q}</text>);
    }
  }

  // the pin, at the corner
  els.push(
    <g id="pin" transform={translate(pinAt.x - 9, pinAt.y - 9)} dragologyZIndex={z("pin")} dragologyOnDrag={spec(pinDrops(s)) as never} style={{ cursor: "nwse-resize" }}>
      <circle cx={9} cy={9} r={9} fill={COL.pin} stroke={COL.pinLine} strokeWidth={1.5} />
      <text transform={translate(9, 14)} textAnchor="middle" fontSize={13} fill={COL.ink}>↘</text>
    </g>,
  );

  // the heap, and n
  els.push(<text id="n" transform={translate(HEAP.x + 4, HEAP.y + 34)} fontSize={30} fontFamily="monospace" fill={COL.ink}>{s.n.toLocaleString("en-US")}</text>);
  els.push(<path id="heap" d={heapPath(s.n, s.n - inFrame, c)} fill={COL.sq} stroke={COL.sqLine} strokeWidth={c >= 8 ? 1 : 0.5} />);

  // the shelf
  els.push(
    <g id="shelf">
      <rect transform={translate(SHELF.x, SHELF.y)} width={SHELF.w} height={SHELF.h} rx={8} fill="#f8fafc" stroke={COL.line} strokeDasharray={s.kept.length ? undefined : "6 4"} />
      <text transform={translate(SHELF.x + 10, SHELF.y + 17)} fontSize={12} fill={COL.muted}>pairs</text>
    </g>,
  );
  const tagging = g?.id === "tag";
  s.kept.forEach((p, i) => {
    if (tagging && i === s.kept.length - 1) return;
    const sl = slot(i, s.kept.length);
    els.push(card(`card-${i}`, p, sl.x, sl.y, sl.h, 1, z(`card-${i}`), g ? undefined : spec(cardDrops(s).filter((t) => t.g!.id === `card-${i}`), 150)));
  });
  if (g?.id.startsWith("card-") && g.pair) els.push(card(g.id, g.pair, OX + 150, OY + 250, 70, 0.9, "/1"));

  // the tag of the frame, "a × q": dragged to the shelf to list the rectangle
  if (s.frame && !pulling) {
    const home = { x: Math.max(OX, OX + s.frame.a * c - TAGW), y: OY - 44 };
    const at = tagging ? { x: slot(s.kept.length - 1, s.kept.length).x + 33, y: slot(s.kept.length - 1, s.kept.length).y + 20 } : home;
    els.push(
      <g id="tag" transform={translate(at.x, at.y)} dragologyZIndex={z("tag")} dragologyOnDrag={spec(tagDrops(s), 120) as never} style={{ cursor: "grab" }}>
        <rect width={TAGW} height={TAGH} rx={5} fill={COL.tag} stroke={COL.pinLine} strokeWidth={1.5} />
        <text transform={translate(TAGW / 2, TAGH / 2 + 5)} textAnchor="middle" fontSize={13} fontFamily="monospace" fill={COL.ink}>{s.frame.a} × {s.frame.q}</text>
      </g>,
    );
  }
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: (to: PairsState) => to.g!.id,
  result: (s) => (s.kept.length ? s.kept.map((p) => [...p]) : undefined),
};
