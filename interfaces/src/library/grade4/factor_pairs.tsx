// The component of `factor_pairs` (grade 4): every factor pair of a whole number, each listed once. Notes 163
// (the tests) and 169 (the framework).
//
// The picture: a rectangle of unit cells that the player stretches, and a shelf. The number is written once, as
// given. The rectangle starts one cell wide and no cells tall. The player pulls its right edge to choose how
// wide it is (the candidate to try) and its bottom edge to choose how tall (the partner of that width). A
// rectangle shows its two sides and its cells, never what its area is or whether that is the number: the player
// reads a x b against the number themselves. A finished rectangle is carried to the shelf ("a pair") or to the
// bin ("not a pair", recorded as "go on"); the shelf is the result, the pairs as the rectangles carried to it (a rectangle turned on its
// side is the same pair, and sits as it was made).
//
// The skill has no contained skill and its definition lists no own-step rules, so the steps are decided here,
// from the definition ("every factor pair, each listed once") and the base list (one-digit products and
// quotients, area as a product of sides). Each is one kind of thing the player does that can be wrong:
//   fac.partner        the other side of the rectangle of a given width: pull the bottom edge. The right edge
//                      pulled first, to choose the width, is a `part` of this step (the player's choice of what
//                      to work on, whose result is nothing yet). inputs [n, a], result b as pulled. Base while
//                      the width is a digit (1 to 9) and the most rows of that width that fit under the number
//                      are one digit too (the fact quotient and one-digit products): the component then gives
//                      that many rows wherever the edge is let go, so no row of the rectangle stands for the
//                      step's result there. Otherwise the player supplies b by how far the edge is pulled.
//   fac.pair_or_go_on  carry the rectangle to the shelf (result "pair") or the bin (result "go on"). inputs
//                      [n, a, b]. Never base: it is the method's decision, taken by comparing a x b with the
//                      number, and the screen shows neither the product nor the verdict. Right when a x b = n
//                      and the pair is not already on the shelf (as a x b or b x a) for "pair", and when it is
//                      not for "go on".
// Not a step with a drag: stopping. The list is the result; a player who stops early hands in a short list,
// and one who tries a number past the point where pairs repeat only meets pairs already listed.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, part, shows, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Pair = [number, number];
/** Where the dragged rectangle sits in a preview of a drop (cleared when the drop lands): its centre, and the
 *  sides it carries. */
type Ghost = { x: number; y: number; a: number; b: number };
export type PairsState = ComponentState & {
  n: number;
  a: number; // width of the rectangle (columns)
  b: number; // height (rows); 0 until pulled
  pairs: Pair[]; // the shelf
  tried?: Pair[]; // the rectangles carried to the "not a pair" bin, in order: shown there, never part of the result
  c?: number; // the board's cell size, once it has zoomed out (see `view`)
  out?: true; // the last drop shrank the view
  g?: Ghost;
};

export const PARTNER = "fac.partner";
export const PAIR_OR_GO_ON = "fac.pair_or_go_on";

// ---- layout ---------------------------------------------------------------------------------------------
const FX = 90, FY = 150; // the rectangle's top-left corner
const BW = 540, BH = 420; // the board it is stretched on
const SHELF = { x: 654, y: 120, cols: 2, rows: 5, w: 114, h: 56, gap: 8 };
const SHELF_H = SHELF.rows * (SHELF.h + SHELF.gap); // the shelf's height, however many pairs it holds
const BIN = { x: 664, y: 500, w: 230, h: 110 };
const HW = 84, HT = 36;
const WH = 50; // the width handle's height: it stands just above the rectangle's top right corner, the height
// handle just under its bottom left one, so the two never meet and each is always in the same place on the rectangle // a handle's length and thickness: still easy to grab when a caller draws this smaller

/** Cell size: the rectangle can be pulled to n cells either way, and no cell is larger than 40. */
export const cellSize = (n: number): number => Math.max(2, Math.min(40, Math.floor(BH / Math.max(n, 1))));
/** The board's cell size now: it starts from the number (never below 8, so cells stay readable), and halves
 *  whenever a drop leaves the rectangle reaching the board's far edge, so a long side can be pulled further in
 *  the next drag. It follows only what the player has pulled, so it says nothing of where a partner lies. */
export const view = (s: PairsState): number => s.c ?? Math.max(8, cellSize(s.n));
const maxSide = (s: PairsState): number => Math.max(1, Math.min(s.n, Math.floor(BH / view(s))));
const maxWide = (s: PairsState): number => Math.max(1, Math.min(s.n, Math.floor(BW / view(s))));
/** The view after a drop: halved while the rectangle reaches past 85% of the board either way, doubled back
 *  while it is small. */
function zoom<T extends PairsState>(t: T): T {
  let c = view(t);
  const was = c;
  while (c > 1 && (t.a * c > 0.85 * BW || t.b * c > 0.85 * BH)) c = c / 2;
  // a view that just shrank says so by its handle, so the player knows a side can now be pulled further
  const out = c < was ? true : undefined;
  if (out !== t.out) t = { ...t, out };
  // and back in, up to where it started, while the rectangle would still fill under 40% of the board
  const home = Math.max(8, cellSize(t.n));
  while (c * 2 <= home && t.a * c * 2 <= 0.4 * BW && t.b * c * 2 <= 0.4 * BH) c = c * 2;
  return c === view(t) ? t : { ...t, c };
}

/** Whether a step on these values is the base's (the answer `component_brief.py base` would give; it does not
 *  run for this skill, so this is the rule above): a width of one digit whose most rows under the number are
 *  one digit too. */
export function isBase(rule: string, inputs: number[]): boolean {
  if (rule !== PARTNER) return false;
  const [n, a] = inputs;
  return a >= 1 && a <= 9 && Math.floor(n / a) <= 9;
}
/** The rows the base gives a width: the most that fit under the number. */
export const baseRows = (n: number, a: number): number => Math.floor(n / a);

const same = (p: Pair, q: Pair) => (p[0] === q[0] && p[1] === q[1]) || (p[0] === q[1] && p[1] === q[0]);

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, a: 1, b: 0, pairs: [] as Pair[] });
}

// ---- what each drop leads to (every target state is built with `own` or `part`) --------------------------
/** How many slots the shelf shows: ten, or one more than it holds once it holds ten (it never runs out, and
 *  how many it shows says nothing of how many pairs there are). */
const nSlots = (held: number) => Math.max(SHELF.cols * SHELF.rows, held + 1 + ((held + 1) % SHELF.cols));
/** A slot's height: the shelf keeps its height, so its slots shrink once it shows more than ten. */
const slotH = (slots: number) => Math.min(SHELF.h, SHELF_H / Math.ceil(slots / SHELF.cols) - SHELF.gap);
const slotCentre = (i: number, slots = SHELF.cols * SHELF.rows) => {
  const h = slotH(slots);
  return { x: SHELF.x + (i % SHELF.cols) * (SHELF.w + 6) + SHELF.w / 2, y: SHELF.y + 34 + Math.floor(i / SHELF.cols) * (h + SHELF.gap) + h / 2 };
};
const binCentre = { x: BIN.x + BIN.w / 2, y: BIN.y + BIN.h / 2 + 8 };

/** The drops of the right edge: a new width, the bottom edge back to nothing. */
export function widthDrops(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  for (let a = 1; a <= maxWide(s); a++) if (a !== s.a) out.push(part(s, PARTNER, { a, b: 0, g: undefined }));
  return out;
}
/** The drops of the bottom edge: where the step is base the one the rule gives, else each height it can be pulled to. */
export function heightDrops(s: PairsState): PairsState[] {
  const rows = isBase(PARTNER, [s.n, s.a]) ? [baseRows(s.n, s.a)] : Array.from({ length: maxSide(s) }, (_, i) => i + 1);
  return rows.map((b) => own(s, PARTNER, [s.n, s.a], b, { b, g: undefined }));
}
/** The drops of the rectangle itself: to the shelf, or to the bin. */
export function bodyDrops(s: PairsState): PairsState[] {
  if (s.b < 1) return [];
  const shelf = slotCentre(s.pairs.length, nSlots(s.pairs.length + 1)), inputs = [s.n, s.a, s.b];
  return [
    own(s, PAIR_OR_GO_ON, inputs, "pair", { pairs: [...s.pairs, [s.a, s.b] as Pair], b: 0, g: { ...shelf, a: s.a, b: s.b } }),
    own(s, PAIR_OR_GO_ON, inputs, "go on", { b: 0, tried: [...(s.tried ?? []), [s.a, s.b] as Pair], g: { ...binCentre, a: s.a, b: s.b } }),
  ];
}

/** Every drop of every piece. */
function moves(s: PairsState): PairsState[] {
  return [...widthDrops(s).map(zoom), ...heightDrops(s).map(zoom), ...bodyDrops(s)];
}
/** The piece a drop dragged. */
function dragged(to: PairsState): string {
  const r = to.steps[to.steps.length - 1];
  if (r.kind === "part") return "edge-w";
  if (r.kind === "own" && r.rule === PARTNER) return "edge-h";
  return "rect";
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", head: "#e2e8f0",
  cell: "#dbeafe", edge: "#2563eb", grip: "#bfdbfe", pair: "#fef3c7", pairLine: "#b45309", bin: "#f1f5f9",
};

/** A rectangle of a x b cells of size c, top-left at the origin of its group. */
function Cells({ a, b, c, fill, stroke, grid }: { a: number; b: number; c: number; fill: string; stroke: string; grid: boolean }) {
  const lines: ReactElement[] = [];
  if (grid) {
    for (let i = 1; i < a; i++) lines.push(<line key={`v${i}`} x1={i * c} x2={i * c} y1={0} y2={b * c} stroke={stroke} strokeWidth={0.8} opacity={0.6} />);
    for (let j = 1; j < b; j++) lines.push(<line key={`h${j}`} x1={0} x2={a * c} y1={j * c} y2={j * c} stroke={stroke} strokeWidth={0.8} opacity={0.6} />);
  }
  return (
    <g>
      <rect width={a * c} height={Math.max(b * c, 0)} fill={fill} stroke={stroke} strokeWidth={1.8} />
      {lines}
    </g>
  );
}

/** The id of one side of the pair in shelf slot i (k 0 or 1): a piece of the result a caller can act on. */
export const sideId = (i: number, k: number) => `pair-${i}-${k}`;
const SW = 30, SH = 26; // a side's chip

/** One side of a pair, as a chip with its number; its origin is its top-left corner. */
function Side({ v }: { v: number }) {
  return (
    <g>
      <rect width={SW} height={SH} rx={6} fill="#fffbeb" stroke={COL.pairLine} strokeWidth={1.2} />
      <text transform={translate(SW / 2, SH / 2 + 6)} textAnchor="middle" fontSize={String(v).length > 2 ? 13 : 16} fontFamily="monospace" fill={COL.ink}>{v}</text>
    </g>
  );
}

/** A pair as a small rectangle in a box, and its two sides as chips: a x b. */
function thumb(p: Pair, i: number, x: number, y: number, w: number, h: number): ReactElement[] {
  const bw = 30, bh = Math.min(40, h - 10), k = Math.min(bw / p[0], bh / p[1]);
  const sy = y + (h - SH) / 2;
  return [
    <g id={`pair-${i}`} transform={translate(x, y)}>
      <rect width={w} height={h} rx={7} fill={COL.pair} stroke={COL.pairLine} strokeWidth={1.2} />
      <g transform={translate(5 + (bw - p[0] * k) / 2, (h - p[1] * k) / 2)}>
        <Cells a={p[0]} b={p[1]} c={k} fill={COL.cell} stroke={COL.edge} grid={k >= 7} />
      </g>
      <text transform={translate(bw + 8 + SW + 5, h / 2 + 5)} textAnchor="middle" fontSize={13} fill={COL.ink}>×</text>
    </g>,
    <g id={sideId(i, 0)} transform={translate(x + bw + 8, sy)}><Side v={p[0]} /></g>,
    <g id={sideId(i, 1)} transform={translate(x + bw + 8 + SW + 10, sy)}><Side v={p[1]} /></g>,
  ];
}

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  // the board zooms only once a drop lands, so every target is where the hand put it
  // a handle pulled past the board's edge stops at the last place it can go, not back where it started
  const spec = (cands: PairsState[], gap = 70) => () => d.closest(cands).withFloating().whenFar(s, { gap }).onDrop((p: PairsState) => (p === s ? s : zoom({ ...p, g: undefined })));
  const c = view(s);
  const ghost = s.g;
  const els: ReactElement[] = [];

  // the number, unless a caller already shows it
  if (shows(s, "n")) els.push(
    <g id="number" transform={translate(FX, 36)}>
      <rect width={130} height={62} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(65, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );

  // the board, and the shelf and bin
  els.push(<rect id="board" transform={translate(FX - 30, FY - 10)} width={BW + 40} height={BH + 60} rx={8} fill="none" stroke={COL.faint} strokeDasharray="6 5" />);
  els.push(<text id="shelf-title" transform={translate(SHELF.x, SHELF.y + 14)} fontSize={20} fill={COL.muted}>pairs</text>);
  const nslots = nSlots(s.pairs.length), sh = slotH(nslots);
  for (let i = 0; i < nslots; i++) {
    const m = slotCentre(i, nslots);
    els.push(<rect id={`slot-${i}`} transform={translate(m.x - SHELF.w / 2, m.y - sh / 2)} width={SHELF.w} height={sh} rx={7} fill="none" stroke={COL.faint} strokeDasharray="4 4" />);
  }
  if (s.pairs.length === 0) {
    const m = slotCentre(0, nslots);
    els.push(<text id="shelf-hint" transform={translate(m.x - SHELF.w / 2 + 8, m.y + 5)} fontSize={16} fill={COL.muted}>a pair goes here</text>);
  }
  s.pairs.forEach((p, i) => {
    const m = slotCentre(i, nslots);
    els.push(...thumb(p, i, m.x - SHELF.w / 2, m.y - sh / 2, SHELF.w, sh));
  });
  els.push(
    <g id="bin" transform={translate(BIN.x, BIN.y)}>
      <rect width={BIN.w} height={BIN.h} rx={10} fill={COL.bin} stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(BIN.w / 2, 26)} textAnchor="middle" fontSize={19} fill={COL.muted}>not a pair</text>
      {(s.tried ?? []).map((p, j) => (
        <text transform={translate(12 + (j % 3) * 72, 54 + Math.floor(j / 3) * 20)} fontSize={15} fontFamily="monospace" fill={COL.ink}>{`${p[0]}×${p[1]}`}</text>
      ))}
    </g>,
  );

  // the rectangle: its cells, its sides, and the two edges that stretch it
  const px = FX, py = FY;
  // the rectangle is held at its centre, so that carrying it puts its middle where it is let go; in a preview of
  // a drop it is drawn full size where that drop puts it, and carries what the drop leaves of its sides
  if (ghost || s.b >= 1) {
    const ga = ghost ? ghost.a : s.a, gb = ghost ? ghost.b : s.b;
    const cx = ghost ? ghost.x : px + (ga * c) / 2, cy = ghost ? ghost.y : py + (gb * c) / 2;
    els.push(
      <g id="rect" transform={translate(cx, cy)} dragologyZIndex={z("rect")} {...(ghost ? {} : { dragologyOnDrag: spec(bodyDrops(s)) as never })} style={{ cursor: "grab" }}>
        <rect x={-Math.max(ga * c, 40) / 2} y={-Math.max(gb * c, 40) / 2} width={Math.max(ga * c, 40)} height={Math.max(gb * c, 40)} fill="#ffffff" fillOpacity={0.01} />
        <g transform={translate(-(ga * c) / 2, -(gb * c) / 2)}>
          <Cells a={ga} b={gb} c={c} fill={COL.cell} stroke={COL.edge} grid={c >= 5} />
        </g>
      </g>,
    );
  }
  const shownB = ghost ? 0 : s.b;
  if (shownB < 1 && !ghost) {
    // nothing pulled down yet: just the top edge of the rectangle
    els.push(<line id="top-edge" x1={px} x2={px + s.a * c} y1={py} y2={py} stroke={COL.edge} strokeWidth={3} />);
  }
  {
    const wB = ghost ? 0 : s.b;
    els.push(<text id="lbl-a" transform={translate(px + (s.a * c) / 2, py - 12)} textAnchor="middle" fontSize={26} fontFamily="monospace" fill={COL.edge}>{s.a}</text>);
    if (wB >= 1) els.push(<text id="lbl-b" transform={translate(px - 14, py + (wB * c) / 2 + 7)} textAnchor="end" fontSize={26} fontFamily="monospace" fill={COL.edge}>{wB}</text>);
    // the right edge: pulled out to choose the width
    els.push(
      <g id="edge-w" transform={translate(px + s.a * c + 6, py - WH)} dragologyZIndex={z("edge-w")} dragologyOnDrag={spec(widthDrops(s), 400) as never} style={{ cursor: "ew-resize" }}>
        <rect width={HT} height={WH} rx={5} fill={COL.grip} stroke={COL.edge} strokeWidth={1.5} />
        <text transform={translate(HT / 2, WH / 2 + 9)} textAnchor="middle" fontSize={26} fill={COL.ink}>⇔</text>
      </g>,
    );
    // the bottom edge: pulled down to choose the height
    els.push(
      <g id="edge-h" transform={translate(px, py + wB * c + 6)} dragologyZIndex={z("edge-h")} dragologyOnDrag={spec(heightDrops(s), 400) as never} style={{ cursor: "ns-resize" }}>
        <rect width={HW} height={HT} rx={5} fill={COL.grip} stroke={COL.edge} strokeWidth={1.5} />
        <text transform={translate(HW / 2, HT / 2 + 4)} textAnchor="middle" fontSize={26} fill={COL.ink}>⇕</text>
      </g>,
    );
    if (s.out && !ghost) els.push(<text id="zoomed" transform={translate(px + HW + 12, py + wB * c + 6 + HT / 2 + 6)} fontSize={17} fill={COL.muted}>the grid shrank: pull again to go further</text>);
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
  resultPieces: (s) => s.pairs.flatMap((p, i) => [0, 1].map((k) => ({ id: sideId(i, k), value: p[k] }))),
  size: { w: 900, h: 620 },
};
