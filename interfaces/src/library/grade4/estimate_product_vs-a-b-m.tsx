// The component of `estimate_product_vs(a, b, m)` (grade 4): whether the product of a and b is less than, equal
// to or more than m, by writing the product and m in a place-value chart and comparing them. Notes 163 (the
// tests) and 169 (the framework).
//
// The skill contains `product(a, b)#1`. Dragging one given onto another calls it on those two givens: the
// product component is held at calls.p and drawn there by its own drawing (`call`, `drawCall`), at full size
// while the player works the product, then as a small picture in the corner. When it has an answer, that answer
// (`callResult`) is the piece p that the comparison goes on with.
//
// Own steps, each one drag, each a move of a comparison sign piece (the "<", "=" or ">" a comparison left):
//   cmp.decide_more_places  the sign of the two numbers' place counts is dropped on the answer (the places
//                           decided it) or on the highest place of the chart (line the places up). The player
//                           supplies which of the two the sign goes to; the component writes the answer or
//                           marks the column. There is no list of options: both are parts of the problem.
//   cmp.decide_next_place   the sign of two digits is dropped on the answer (this place settled it) or on the
//                           next place down (go on). Same: the player supplies where the sign goes.
// Base steps (the player chooses the pieces, the component works out the result):
//   pv.split          a number's chip dropped on a place of its row in the chart: its digits, one per place
//   pv.count_places   a number's chip dropped on the places tray: how many places it has
//   cmp.digits        a count piece dropped on the other count piece, or a digit dropped on the other row:
//                     the sign of the two
//   ans.state         the sign "=" of the ones digits dropped on the answer (no place is left to go on to)
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { scale, translate } from "dragology";
import { begin, call, callResult, drawCall, own, type ComponentDef, type ComponentState, type Value } from "../framework";
import { productAB1 } from "./product-a-b-m1";

type Sign = "<" | "=" | ">";
type Row = "p" | "m";
/** A comparison sign piece: of two place counts (`count`, with the column of the highest place of the two) or
 *  of two digits (`digit`, at the column it was dropped on). */
type SignPiece = { id: string; kind: "count" | "digit"; col: number; v: Sign };
type Ghost = { id: string; x: number; y: number };
export type EstimateState = ComponentState & {
  a: number; b: number; m: number;
  K: number; // columns of the chart
  split: { p: boolean; m: boolean }; // whose digits are written in the chart
  counts: { p?: number; m?: number }; // the place counts made
  signs: SignPiece[];
  at?: number; // the place the comparison has been taken on to
  answer?: Sign;
  n: number;
  g?: Ghost; // where the dragged piece sits in a preview of a drop; cleared when the drop lands
};

// ---- layout ---------------------------------------------------------------------------------------------
const CELL = 28, CH = 38;
const PROD = { x: 4, y: 4, s: 0.55 }; // where the product component is drawn: always, so nothing shifts when it has an answer
const BX = 510; // left edge of the board
const HEAD_Y = 30, HEAD_H = 22, ROW_Y = { p: 58, m: 138 }, ROW_H = 44, SIGN_Y = 104;
const TRAY = { x: BX, y: 206, w: 382, h: 52 };
const SLOT = { p: { x: 580, y: 232 }, m: { x: 820, y: 232 }, sign: { x: 700, y: 232 } };
const ANS = { x: 590, y: 320, w: 240, h: 72 };
const GIVEN_Y = 270;
const GIVEN_X = { a: 150, b: 400, m: 650 };

const digitsOf = (n: number): number[] => String(n).split("").reverse().map(Number); // ones first
const cmp = (x: number, y: number): Sign => (x < y ? "<" : x > y ? ">" : "=");
const colW = (s: EstimateState) => Math.min(52, Math.floor((892 - BX - s.K * CELL - 10) / s.K));
const colX = (s: EstimateState, k: number) => 892 - s.K * colW(s) + (s.K - 1 - k) * colW(s);
const cellC = (s: EstimateState, r: Row, k: number) => ({ x: colX(s, k) + (colW(s) - 3) / 2, y: ROW_Y[r] + ROW_H / 2 });
const headC = (s: EstimateState, k: number) => ({ x: colX(s, k) + (colW(s) - 3) / 2, y: HEAD_Y + HEAD_H / 2 });
const chipW = (n: number) => String(n).length * CELL;
const prod = (s: EstimateState): number | undefined => callResult(s, productAB1, "p") as number | undefined;
const numOf = (s: EstimateState, r: Row): number | undefined => (r === "p" ? prod(s) : s.m);

function start(g: Record<string, Value>): EstimateState {
  const a = g.a as number, b = g.b as number, m = g.m as number;
  const L = (n: number) => String(n).length;
  return begin("estimate_product_vs(a, b, m)", {
    a, b, m,
    K: Math.max(L(a) + L(b), L(a) + L(m), L(b) + L(m), 4),
    split: { p: false, m: false },
    counts: {},
    signs: [] as SignPiece[],
    n: 0,
  });
}

// ---- what each drop leads to (every target state is built with `own` or `call`, so every drop is recorded) --
const withGhost = (s: EstimateState, id: string, x: number, y: number): EstimateState => ({ ...s, g: { id, x, y } });
const GIVENS = ["a", "b", "m"] as const;
const givenC = (k: (typeof GIVENS)[number], s: EstimateState) => ({ x: GIVEN_X[k] + chipW(s[k]) / 2, y: GIVEN_Y + CH / 2 });

/** Dropping a given on another calls the product component on those two. */
export function callDrops(s: EstimateState, from: (typeof GIVENS)[number]): EstimateState[] {
  if (s.calls.p) return [];
  return GIVENS.filter((o) => o !== from).map((o) => {
    const c = givenC(o, s);
    return withGhost(call(s, productAB1, "p", { a: s[from], b: s[o] }), `est-${from}`, c.x, c.y);
  });
}

/** The drops of a number's chip: onto a place of its row (write it in the chart), onto the tray (count its places). */
export function chipDrops(s: EstimateState, r: Row): EstimateState[] {
  const v = numOf(s, r);
  if (v === undefined) return [];
  const out: EstimateState[] = [];
  const id = `est-chip-${r}`;
  if (!s.split[r])
    for (let k = 0; k < s.K; k++) {
      const c = cellC(s, r, k);
      out.push(withGhost(own(s, "pv.split", [v], digitsOf(v), { split: { ...s.split, [r]: true } }), id, c.x, c.y));
    }
  const slot = SLOT[r];
  out.push(withGhost(own(s, "pv.count_places", [digitsOf(v)], String(v).length, { counts: { ...s.counts, [r]: String(v).length } }), id, slot.x, slot.y));
  return out;
}

const addSign = (s: EstimateState, kind: SignPiece["kind"], col: number, v: Sign): Partial<EstimateState> => ({
  signs: [...s.signs.filter((x) => !(x.kind === kind && (kind === "count" || x.col === col))), { id: `est-sign-${s.n}`, kind, col, v }],
  n: s.n + 1,
});

/** The drops of a count piece: onto the other count piece, which compares the two counts. */
export function countDrops(s: EstimateState, r: Row): EstimateState[] {
  const o: Row = r === "p" ? "m" : "p";
  if (s.counts[r] === undefined || s.counts[o] === undefined) return [];
  const [cp, cm] = [s.counts.p!, s.counts.m!];
  const sign = cmp(cp, cm);
  const top = Math.max(cp, cm) - 1;
  const at = SLOT[o];
  return [withGhost(own(s, "cmp.digits", [cp, cm], sign, addSign(s, "count", top, sign)), `est-count-${r}`, at.x, at.y)];
}

const digitAt = (s: EstimateState, r: Row, k: number): number => digitsOf(numOf(s, r) ?? 0)[k] ?? 0;
/** The drops of a digit: onto a place of the other row, which compares the two digits there. */
export function digitDrops(s: EstimateState, r: Row, k: number): EstimateState[] {
  const o: Row = r === "p" ? "m" : "p";
  if (!s.split[o]) return [];
  const out: EstimateState[] = [];
  for (let k2 = 0; k2 < s.K; k2++) {
    const [dp, dm] = r === "p" ? [digitAt(s, r, k), digitAt(s, o, k2)] : [digitAt(s, o, k2), digitAt(s, r, k)];
    const sign = cmp(dp, dm);
    const c = cellC(s, o, k2);
    out.push(withGhost(own(s, "cmp.digits", [dp, dm], sign, addSign(s, "digit", k2, sign)), `est-tile-${r}-${k}`, c.x, c.y));
  }
  return out;
}

/** The drops of a sign piece: onto the answer (it settles it), or onto the next place (go on). */
export function signDrops(s: EstimateState, id: string): EstimateState[] {
  const p = s.signs.find((x) => x.id === id);
  if (!p) return [];
  const out: EstimateState[] = [];
  const ac = { x: ANS.x + ANS.w / 2, y: ANS.y + ANS.h / 2 };
  const settle =
    p.kind === "count" ? "cmp.decide_more_places" : p.col > 0 || p.v !== "=" ? "cmp.decide_next_place" : "ans.state";
  const settled = p.kind === "count" ? "more places wins" : "settled";
  out.push(withGhost(own(s, settle, [p.v], settle === "ans.state" ? p.v : settled, { answer: p.v }), id, ac.x, ac.y));
  if (p.kind === "count") {
    const h = headC(s, p.col);
    out.push(withGhost(own(s, "cmp.decide_more_places", [p.v], "line up the places", { at: p.col }), id, h.x, h.y));
  } else if (p.col > 0) {
    const h = headC(s, p.col - 1);
    out.push(withGhost(own(s, "cmp.decide_next_place", [p.v], "compare the next place", { at: p.col - 1 }), id, h.x, h.y));
  }
  return out;
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", head: "#e2e8f0",
  a: { fill: "#dbeafe", line: "#2563eb" }, b: { fill: "#dcfce7", line: "#15803d" },
  p: { fill: "#fef3c7", line: "#b45309" }, m: { fill: "#ede9fe", line: "#6d28d9" },
};

function cells(n: number, t: { fill: string; line: string }, size = CELL): ReactElement[] {
  return String(n).split("").map((ch, i) => (
    <g transform={translate(i * size, 0)}>
      <rect width={size - 2} height={CH} rx={4} fill={t.fill} stroke={t.line} strokeWidth={1.5} />
      <text transform={translate((size - 2) / 2, CH / 2 + 6)} textAnchor="middle" fontSize={19} fontFamily="monospace" fill={COL.ink}>{ch}</text>
    </g>
  ));
}

const draggable: Draggable<EstimateState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: EstimateState[]) => () => d.closest(cands).withFloating().whenFar(s, { gap: 70 }).onDrop((p: EstimateState) => ({ ...p, g: undefined }));
  const els: ReactElement[] = [];
  const at = (id: string, x: number, y: number, w: number, h: number) => (s.g && s.g.id === id ? { x: s.g.x - w / 2, y: s.g.y - h / 2 } : { x, y });
  const grab = (cands: EstimateState[]) => (cands.length ? { dragologyOnDrag: spec(cands) as never } : {});
  const p = prod(s);
  const called = !!s.calls.p;

  // before the product is called: the three givens; drop one on another to call the product on the two
  // (a preview of the call, g set, still shows the givens: the dragged one sits on the one it would call on)
  const calling = !!s.g && /^est-[abm]$/.test(s.g.id);
  if (!called || calling) {
    for (const k of GIVENS) {
      const pos = at(`est-${k}`, GIVEN_X[k], GIVEN_Y, chipW(s[k]), CH);
      els.push(
        <g id={`est-${k}`} transform={translate(pos.x, pos.y)} dragologyZIndex={z(`est-${k}`)} {...grab(callDrops(s, k))} style={{ cursor: "grab" }}>
          {cells(s[k], COL[k === "m" ? "m" : k])}
        </g>,
      );
      els.push(<text id={`est-lbl-${k}`} transform={translate(GIVEN_X[k], GIVEN_Y - 10)} fontSize={15} fontFamily="monospace" fill={COL[k === "m" ? "m" : k].line}>{k}</text>);
    }
    return <g>{els}</g>;
  }

  // the product component, by its own drawing, at a fixed place and size
  els.push(<g id="est-product" transform={translate(PROD.x, PROD.y) + scale(PROD.s)}>{drawCall(props, productAB1, "p")}</g>);

  // the board: the place-value chart, one row for the product and one for m
  const cw = colW(s);
  const grid: ReactElement[] = [];
  for (let k = 0; k < s.K; k++) {
    grid.push(
      <g id={`est-head-${k}`} transform={translate(colX(s, k), HEAD_Y)}>
        <rect width={cw - 3} height={HEAD_H} rx={4} fill={COL.head} stroke={COL.line} />
        <text transform={translate((cw - 3) / 2, HEAD_H / 2 + 5)} textAnchor="middle" fontSize={12} fontFamily="monospace" fill={COL.ink}>{10 ** k}</text>
      </g>,
    );
    for (const r of ["p", "m"] as const)
      grid.push(<rect id={`est-cell-${r}-${k}`} transform={translate(colX(s, k), ROW_Y[r])} width={cw - 3} height={ROW_H} rx={4} fill="#ffffff" stroke={COL.faint} />);
  }
  els.push(<g id="est-chart" dragologyZIndex={-1}>{grid}</g>);
  if (s.at !== undefined)
    els.push(<rect id="est-at" transform={translate(colX(s, s.at) - 2, HEAD_Y - 3)} width={cw + 1} height={ROW_Y.m + ROW_H - HEAD_Y + 6} rx={6} fill="none" stroke={COL.ink} strokeWidth={2} strokeDasharray="6 4" dragologyZIndex={-1} />);

  // the places tray
  els.push(
    <g id="est-tray" dragologyZIndex={-1}>
      <rect transform={translate(TRAY.x, TRAY.y)} width={TRAY.w} height={TRAY.h} rx={8} fill="none" stroke={COL.faint} strokeDasharray="5 4" />
      <text transform={translate(TRAY.x + 4, TRAY.y - 6)} fontSize={13} fill={COL.muted}>places</text>
    </g>,
  );

  // the numbers, as chips at the left of their rows
  for (const r of ["p", "m"] as const) {
    const v = numOf(s, r);
    if (v === undefined) continue;
    const pos = at(`est-chip-${r}`, BX, ROW_Y[r] + (ROW_H - CH) / 2, chipW(v), CH);
    els.push(
      <g id={`est-chip-${r}`} transform={translate(pos.x, pos.y)} dragologyZIndex={z(`est-chip-${r}`)} {...grab(chipDrops(s, r))} style={{ cursor: "grab" }}>
        {cells(v, COL[r])}
      </g>,
    );
  }

  // the digits in the chart
  for (const r of ["p", "m"] as const) {
    if (!s.split[r]) continue;
    digitsOf(numOf(s, r) ?? 0).forEach((dg, k) => {
      const id = `est-tile-${r}-${k}`;
      const c = cellC(s, r, k);
      const pos = at(id, c.x - 17, c.y - CH / 2, 34, CH);
      els.push(
        <g id={id} transform={translate(pos.x, pos.y)} dragologyZIndex={z(id)} {...grab(digitDrops(s, r, k))} style={{ cursor: "grab" }}>
          <rect width={34} height={CH} rx={5} fill={COL[r].fill} stroke={COL[r].line} strokeWidth={1.5} />
          <text transform={translate(17, 26)} textAnchor="middle" fontSize={19} fontFamily="monospace" fill={COL.ink}>{dg}</text>
        </g>,
      );
    });
  }

  // the place counts
  for (const r of ["p", "m"] as const) {
    const n = s.counts[r];
    if (n === undefined) continue;
    const id = `est-count-${r}`;
    const pos = at(id, SLOT[r].x - 36, SLOT[r].y - 19, 72, 38);
    els.push(
      <g id={id} transform={translate(pos.x, pos.y)} dragologyZIndex={z(id)} {...grab(countDrops(s, r))} style={{ cursor: "grab" }}>
        <rect width={72} height={38} rx={5} fill={COL[r].fill} stroke={COL[r].line} strokeWidth={1.5} />
        <text transform={translate(20, 26)} textAnchor="middle" fontSize={19} fontFamily="monospace" fill={COL.ink}>{n}</text>
        <text transform={translate(48, 24)} textAnchor="middle" fontSize={11} fill={COL.muted}>places</text>
      </g>,
    );
  }

  // the comparison signs
  for (const sg of s.signs) {
    const home = sg.kind === "count" ? SLOT.sign : { x: colX(s, sg.col) + (cw - 3) / 2, y: SIGN_Y + 15 };
    const pos = at(sg.id, home.x - 16, home.y - 16, 32, 32);
    els.push(
      <g id={sg.id} transform={translate(pos.x, pos.y)} dragologyZIndex={z(sg.id)} {...grab(signDrops(s, sg.id))} style={{ cursor: "grab" }}>
        <circle cx={16} cy={16} r={16} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
        <text transform={translate(16, 23)} textAnchor="middle" fontSize={20} fontFamily="monospace" fill={COL.ink}>{sg.v}</text>
      </g>,
    );
  }

  // the answer
  const ans = s.answer;
  els.push(
    <g id="est-answer" transform={translate(ANS.x, ANS.y)} dragologyZIndex={-1}>
      <rect width={ANS.w} height={ANS.h} rx={8} fill="#fef9c3" stroke="#a16207" strokeWidth={1.5} strokeDasharray={ans === undefined ? "6 4" : undefined} />
      <text transform={translate(ANS.w / 2, ANS.h / 2 + 9)} textAnchor="middle" fontSize={ans === undefined ? 15 : 32} fontFamily="monospace" fill={ans === undefined ? "#a16207" : COL.ink}>
        {ans === undefined ? "answer" : ans}
      </text>
    </g>,
  );

  return <g>{els}</g>;
};

/** Every drop of a given, a number's chip, a count, a chart digit or a sign. */
function moves(s: EstimateState): EstimateState[] {
  const out: EstimateState[] = GIVENS.flatMap((k) => callDrops(s, k));
  for (const r of ["p", "m"] as const) {
    out.push(...chipDrops(s, r), ...countDrops(s, r));
    if (s.split[r]) digitsOf(numOf(s, r) ?? 0).forEach((_, k) => out.push(...digitDrops(s, r, k)));
  }
  for (const x of s.signs) out.push(...signDrops(s, x.id));
  return out;
}

export const estimateProductVs: ComponentDef<EstimateState> = {
  skill: "estimate_product_vs(a, b, m)",
  start,
  draggable,
  moves,
  dragged: (to: EstimateState) => to.g!.id,
  result: (s) => s.answer,
};
