// The component of `factor_pairs` (grade 4): all the pairs of whole numbers whose product is a given number.
// Notes 163 (the tests) and 169 (the framework).
//
// The number is n loose unit squares. The player makes a rectangle of them, a wide and b tall, with two handles
// on rulers (width along the top, height down the left side): the squares move from the loose heap into the
// rectangle row by row, and a rectangle that needs more squares than there are shows its missing cells hollow,
// one that needs fewer leaves the rest loose. A finished rectangle is dragged onto the tray of pairs that are
// stated; that, and nothing else, is what the answer is made of.
//
// The skill's own steps are named here (the skill's definition lists none), by what the method does:
//   fp.partner   from n and one side of a rectangle, the other side: the number of squares across (or down)
//                that n squares make with that many down (or across). One step, one or two drags:
//                  - pull the width (or the height) handle: that side is the player's choice. Where the step is
//                    base (`isBaseDivision`: a side 1 to 9 that n divides into at most 9 of) the component
//                    works out the other side and the one drag is the whole step (`own`). Where it isn't, the
//                    drag is only the first part (`part`) and the other side is still to be made:
//                  - pull the other handle: the player supplies that side, whatever it is (`own`); where the
//                    side already there is a base divisor, the component works the answer out again and the
//                    handle offers that one result only, as every base step does.
//                The player supplies the length: which candidate to try, and the other side. No marked place on
//                the ruler stands for a result; every whole number up to the ruler's end is a pull.
//   fp.state     (base: the player chooses the piece, the component carries it) drag a finished rectangle onto
//                the tray, or a pair back out of it. Never judged.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, part, type ComponentDef, type ComponentState, type Value } from "../framework";

type Axis = "a" | "b";
/** Where a dragged piece sits in a preview of a drop (cleared when the drop lands). */
type Ghost = { id: string; x?: number; y?: number };
export type PairsState = ComponentState & {
  n: number;
  a?: number; // squares across the rectangle in the workspace, once the player has made it so
  b?: number; // squares down
  kept: [number, number][]; // the pairs stated, in the order they were
  g?: Ghost;
};

export const PARTNER = "fp.partner";
export const STATE = "fp.state";

/** Whether n ÷ d is a base fact (`fact_quotient`: n = d × q with d from 1 to 9 and q from 0 to 9). */
export const isBaseDivision = (n: number, d: number): boolean => Number.isInteger(d) && d >= 1 && d <= 9 && n % d === 0 && n / d >= 1 && n / d <= 9;

/** Whether an own step on these values is the base's (the component works out its result) or the player's. */
export function isBase(rule: string, inputs: number[], result: number): boolean {
  if (rule === STATE) return true;
  return rule === PARTNER && isBaseDivision(inputs[0], inputs[1]) && inputs[0] / inputs[1] === result;
}

/** The longest side a ruler reaches. */
export const capOf = (n: number): number => Math.max(n, 12);

// ---- layout ---------------------------------------------------------------------------------------------
const WX0 = 70, WY0 = 76; // the workspace: where the rectangle's corner is
const RW = 520, RH = 290; // the rulers' lengths (and the room the rectangle is fitted into)
const RULER_Y = 50, RULER_X = 44;
const PILE_Y = 446;
const PIECE = { x: 548, y: 380 }; // the finished rectangle, small, to take to the tray
const TRAY = { x: 690, y: 40, w: 190, h: 580 };
const trayStep = (len: number) => Math.min(44, 520 / Math.max(len, 1));
const traySlot = (i: number, len: number) => ({ x: TRAY.x + 14, y: TRAY.y + 44 + i * trayStep(len) });

const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", head: "#e2e8f0",
  fill: "#bfdbfe", edge: "#2563eb", band: "#93c5fd", tab: "#fef3c7", tabLine: "#b45309",
};

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, kept: [] as [number, number][] });
}

// ---- what each drop leads to (every target state is built with `own` or `part`, so every drop is recorded)
/** The drops of one handle: each whole number up to the ruler's end, or, where the other side is a base divisor, the one the
 *  rule gives. A side made with the other still missing is a `part`, unless the step is base (then it is the whole). */
export function pullDrops(s: PairsState, axis: Axis): PairsState[] {
  const other = axis === "a" ? s.b : s.a;
  const g: Ghost = { id: `h-${axis}` };
  const sides = (v: number, o: number | undefined): Partial<PairsState> => (axis === "a" ? { a: v, b: o, g } : { a: o, b: v, g });
  const out: PairsState[] = [];
  if (other !== undefined) {
    if (isBaseDivision(s.n, other)) out.push(own(s, PARTNER, [s.n, other], s.n / other, sides(s.n / other, other)));
    else for (let v = 1; v <= capOf(s.n); v++) out.push(own(s, PARTNER, [s.n, other], v, sides(v, other)));
  } else {
    for (let v = 1; v <= capOf(s.n); v++)
      out.push(isBaseDivision(s.n, v) ? own(s, PARTNER, [s.n, v], s.n / v, sides(v, s.n / v)) : part(s, PARTNER, sides(v, undefined)));
  }
  return out;
}

const complete = (s: PairsState) => s.a !== undefined && s.b !== undefined;
/** The drop of the rectangle onto the tray. */
export function stateDrops(s: PairsState): PairsState[] {
  if (!complete(s)) return [];
  const pair: [number, number] = [s.a!, s.b!];
  const at = traySlot(s.kept.length, s.kept.length + 1);
  return [own(s, STATE, pair, pair, { kept: [...s.kept, pair], a: undefined, b: undefined, g: { id: "piece", x: at.x, y: at.y } })];
}
/** The drop of a stated pair back into the workspace. */
export function takeBackDrops(s: PairsState, i: number): PairsState[] {
  const pair = s.kept[i];
  if (!pair) return [];
  return [own(s, STATE, pair, pair, { kept: s.kept.filter((_, j) => j !== i), a: pair[0], b: pair[1], g: { id: `k-${i}`, x: WX0, y: WY0 } })];
}

/** Every drop of the component's own pieces. */
function moves(s: PairsState): PairsState[] {
  return [...pullDrops(s, "a"), ...pullDrops(s, "b"), ...stateDrops(s), ...s.kept.flatMap((_, i) => takeBackDrops(s, i))];
}

// ---- drawing --------------------------------------------------------------------------------------------
/** A block of unit squares as one pattern-filled rectangle (cols by rows, cell size cs). The pattern's id carries
 *  its definition, so the same id is always the same pattern. */
function block(kind: "filled" | "hollow", x: number, y: number, cols: number, rows: number, cs: number): ReactElement {
  if (cols <= 0 || rows <= 0) return <g />;
  const id = `sq-${kind}-${cs.toFixed(2)}`;
  const sw = cs < 4 ? 0 : 0.8;
  return (
    <g>
      <defs>
        <pattern id={id} width={cs} height={cs} patternUnits="userSpaceOnUse">
          <rect x={sw / 2 + 0.3} y={sw / 2 + 0.3} width={cs - sw - 0.6} height={cs - sw - 0.6} fill={kind === "filled" ? COL.fill : "#ffffff"} stroke={kind === "filled" ? COL.edge : COL.faint} strokeWidth={sw} strokeDasharray={kind === "hollow" && cs >= 8 ? "3 2" : undefined} />
        </pattern>
      </defs>
      <rect transform={translate(x, y)} width={cols * cs} height={rows * cs} fill={`url(#${id})`} />
    </g>
  );
}

/** `count` filled squares in rows of `per`, from (x, y), as a block of full rows and a part row. */
function heap(count: number, per: number, cs: number, x: number, y: number): ReactElement[] {
  const full = Math.floor(count / per), rem = count % per;
  return [block("filled", x, y, per, full, cs), block("filled", x, y + full * cs, rem, 1, cs)];
}

const tickStep = (cap: number) => (cap <= 30 ? 5 : cap <= 80 ? 10 : cap <= 200 ? 20 : 50);
/** The value a ruler position stands for, on the two rulers. */
const rx = (v: number, cap: number) => WX0 + (v * RW) / cap;
const ry = (v: number, cap: number) => WY0 + (v * RH) / cap;

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: PairsState[]) => () => d.closest(cands).withFloating().whenFar(s, { gap: 70 }).onDrop((p: PairsState) => ({ ...p, g: undefined }));
  const els: ReactElement[] = [];
  const cap = capOf(s.n);

  // the number itself
  els.push(<text id="lbl-n" transform={translate(40, PILE_Y - 34)} fontSize={30} fontFamily="monospace" fill={COL.ink}>{s.n.toLocaleString("en-US")}</text>);
  els.push(<text id="lbl-sq" transform={translate(40 + 20 * (String(s.n).length + 1), PILE_Y - 34)} fontSize={14} fill={COL.muted}>squares</text>);

  // the rulers
  const step = tickStep(cap);
  const rulers: ReactElement[] = [];
  rulers.push(<line id="ruler-a" x1={WX0} x2={WX0 + RW} y1={RULER_Y} y2={RULER_Y} stroke={COL.line} strokeWidth={2} />);
  rulers.push(<line id="ruler-b" x1={RULER_X} x2={RULER_X} y1={WY0} y2={WY0 + RH} stroke={COL.line} strokeWidth={2} />);
  for (let v = 0; v <= cap; v++) {
    const major = v % step === 0;
    if (cap <= 120 || major) {
      rulers.push(<line id={`ta-${v}`} x1={rx(v, cap)} x2={rx(v, cap)} y1={RULER_Y} y2={RULER_Y + (major ? 9 : 4)} stroke={COL.line} />);
      rulers.push(<line id={`tb-${v}`} x1={RULER_X} x2={RULER_X + (major ? 9 : 4)} y1={ry(v, cap)} y2={ry(v, cap)} stroke={COL.line} />);
    }
    if (major && v > 0) {
      rulers.push(<text id={`la-${v}`} transform={translate(rx(v, cap), RULER_Y + 24)} textAnchor="middle" fontSize={11} fill={COL.muted}>{v}</text>);
      rulers.push(<text id={`lb-${v}`} transform={translate(RULER_X + 14, ry(v, cap) + 4)} fontSize={11} fill={COL.muted}>{v}</text>);
    }
  }
  if (s.a !== undefined) rulers.push(<rect id="band-a" x={WX0} y={RULER_Y - 3} width={(s.a * RW) / cap} height={5} fill={COL.band} />);
  if (s.b !== undefined) rulers.push(<rect id="band-b" x={RULER_X - 3} y={WY0} width={5} height={(s.b * RH) / cap} fill={COL.band} />);
  els.push(<g id="rulers" dragologyZIndex={-1}>{rulers}</g>);

  // the rectangle: its cells (filled with squares in rows, hollow where there are not enough) and the heap left over
  const a = s.a, b = s.b;
  const ca = a ?? 1, cb = b ?? 1;
  const cs = Math.min(34, RW / Math.max(ca, 1), RH / Math.max(cb, 1));
  let used = 0;
  if (a !== undefined || b !== undefined) {
    const w = ca * cs, h = cb * cs;
    if (complete(s)) {
      used = Math.min(s.n, a! * b!);
      const hollow = a! * b! > used;
      const body: ReactElement[] = [];
      body.push(block("hollow", 0, 0, hollow ? a! : 0, b!, cs));
      body.push(...heap(used, a!, cs, 0, 0));
      body.push(<rect width={w} height={h} fill="none" stroke={COL.edge} strokeWidth={1.5} />);
      els.push(<g id="frame" transform={translate(WX0, WY0)}>{body}</g>);
    } else {
      els.push(<rect id="frame-edge" transform={translate(WX0, WY0)} width={w} height={h} fill="none" stroke={COL.line} strokeWidth={1.5} strokeDasharray="5 4" />);
    }
  }
  // the finished rectangle as a small piece beside the workspace, to take to the tray (in a preview of that drop, it is there)
  if (complete(s)) els.push(...trayItem("piece", [a!, b!], PIECE.x, PIECE.y, spec(stateDrops(s)) as never, z("piece")));
  else if (s.g && s.g.id === "piece") els.push(...trayItem("piece", s.kept[s.kept.length - 1], s.g.x!, s.g.y!, undefined, 1));

  // the loose heap
  const loose = s.n - used;
  const pc = s.n > 400 ? 6 : 12, per = Math.floor(600 / pc);
  els.push(<g id="loose">{heap(Math.max(loose, 0), per, pc, 40, PILE_Y)}</g>);

  // the handles
  const handle = (axis: Axis) => {
    const v = axis === "a" ? s.a : s.b;
    const id = `h-${axis}`;
    const x = axis === "a" ? rx(v ?? 0, cap) : RULER_X, y = axis === "a" ? RULER_Y : ry(v ?? 0, cap);
    const lab = v === undefined ? "" : String(v);
    const w = Math.max(24, 9 * lab.length + 10), h = 24;
    const at = axis === "a" ? { x: x - w / 2, y: y - h - 4 } : { x: x - w - 4, y: y - h / 2 };
    return (
      <g id={id} transform={translate(at.x, at.y)} dragologyZIndex={z(id)} dragologyOnDrag={spec(pullDrops(s, axis)) as never} style={{ cursor: axis === "a" ? "ew-resize" : "ns-resize" }}>
        <rect width={w} height={h} rx={5} fill={COL.tab} stroke={COL.tabLine} strokeWidth={1.5} />
        <text transform={translate(w / 2, h / 2 + 5)} textAnchor="middle" fontSize={14} fontFamily="monospace" fill={COL.ink}>{lab || (axis === "a" ? "↔" : "↕")}</text>
      </g>
    );
  };
  els.push(handle("a"), handle("b"));

  // the tray of pairs stated
  els.push(
    <g id="tray" dragologyZIndex={-1}>
      <rect transform={translate(TRAY.x, TRAY.y)} width={TRAY.w} height={TRAY.h} rx={10} fill="#f8fafc" stroke={COL.line} strokeWidth={1.5} strokeDasharray="6 4" />
      <text transform={translate(TRAY.x + TRAY.w / 2, TRAY.y + 26)} textAnchor="middle" fontSize={14} fill={COL.muted}>pairs</text>
    </g>,
  );
  s.kept.forEach((pair, i) => {
    const p = traySlot(i, s.kept.length);
    els.push(...trayItem(`k-${i}`, pair, p.x, p.y, spec(takeBackDrops(s, i)) as never, z(`k-${i}`)));
  });
  // a pair on its way back into the workspace is drawn there, small
  if (s.g && /^k-\d+$/.test(s.g.id)) els.push(...trayItem(s.g.id, [s.a!, s.b!], WX0, WY0, undefined, 1));

  return <g>{els}</g>;
};

/** A stated pair as a small piece: its rectangle to scale and its two sides in words. */
function trayItem(id: string, pair: [number, number] | undefined, x: number, y: number, drag: never | undefined, z: string | false | 1): ReactElement[] {
  if (!pair) return [];
  const [a, b] = pair;
  const sc = Math.min(60 / Math.max(a, 1), 30 / Math.max(b, 1));
  return [
    <g id={id} transform={translate(x, y)} dragologyZIndex={z === 1 ? "/1" : z} {...(drag ? { dragologyOnDrag: drag } : {})} style={{ cursor: drag ? "grab" : "default" }}>
      <rect width={64} height={34} rx={4} fill="#ffffff" fillOpacity={0.001} />
      <rect x={2} y={2} width={a * sc} height={b * sc} fill={COL.fill} stroke={COL.edge} strokeWidth={1} />
      <text transform={translate(76, 23)} fontSize={16} fontFamily="monospace" fill={COL.ink}>{a} × {b}</text>
    </g>,
  ];
}

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: (to: PairsState) => to.g!.id,
  result: (s) => (s.kept.length ? s.kept : undefined),
  size: { w: 900, h: 640 },
};
