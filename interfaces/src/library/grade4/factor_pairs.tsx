// The component of `factor_pairs` (grade 4): the factor pairs of a whole number n. Notes 163 (the tests) and
// 169 (the framework).
//
// The picture: a number line from 0 with a wall at n (the number), and a hopper that skips along it in
// strides. Below the line, a rectangle grows one row for each hop (a columns wide, one row per hop), and on the
// right is a shelf the pairs are put on, each as the rectangle it is (a x b and b x a are the same rectangle
// turned, and sit on the shelf as two rectangles of one shape). Nothing marks which strides or hop counts are
// right: the wall is the given, the hops are the player's, and where they land shows by how they sit.
//
// Own steps (the skill's definition lists none; decided here from its definition and the governing notes):
//   fp.partner  for a trial factor a, the number of strides of a that make n: the partner b = n / a. Two kinds
//               of drag:
//                 stride (a `part` of it): pull the stride handle out of the hopper's start: the player
//                   supplies the size a of the stride they try.
//                 hops (the `own` that finishes it): pull the hopper along the line: the player supplies the
//                   number of hops, so where it lands. Where a is not a factor no number of hops lands on the
//                   wall; the player sees that by how the hops sit and pulls the hopper back. Base (fact_quotient)
//                   where a is 1 to 9 and n = a x q with q 0 to 9: the hopper does the same gesture and the
//                   component carries out q hops wherever the pull ends. Otherwise the player's pull stands,
//                   right or wrong, and the component draws the hops they asked for.
//   fp.list     put the rectangle of a pair on the shelf: one drag of the rectangle. The pair it lists is the
//               one the player's strides and hops made, whether or not its sides multiply to n.
// Not a step of its own: knowing when every pair is found. The end state is the shelf; what is missing from it
// or listed twice is for the checker.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, part, type ComponentDef, type ComponentState, type Value } from "../framework";

type Pair = [number, number];
/** Where a dragged piece sits in a preview of a drop (cleared when the drop lands). */
type Ghost = { id: string; a?: number; k?: number };
export type PairsState = ComponentState & {
  n: number;
  a: number; // the stride tried (0: none yet)
  k: number; // the hops made with it
  pairs: Pair[]; // the shelf, in the order they were put there
  tried: number[]; // the strides that have been hopped, in the order tried (a record of the player's moves)
  g?: Ghost;
};

// ---- layout ---------------------------------------------------------------------------------------------
const LX = 50, LW = 740, LY = 150; // the line: left edge, length (0 to 1.25 n), height
const RX = 70, RY = 300, RW = 380, RH = 265; // the rectangle's room
const SH = { x: 490, y: 250, w: 390, h: 330 }; // the shelf

const scaleOf = (s: PairsState) => LW / (1.25 * Math.max(1, s.n));
const px = (s: PairsState, v: number) => LX + v * scaleOf(s);
/** Most hops one pull can give: as far as 1.25 n, and at least one. */
export const maxHops = (n: number, a: number) => Math.max(1, Math.floor((1.25 * n) / a));

/** Whether a step on these values is the base's (fact_quotient): n = a x q with a from 1 to 9 and q from 0 to 9. */
export function isBase(n: number, a: number): boolean {
  return a >= 1 && a <= 9 && n % a === 0 && n / a <= 9;
}

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  return begin("factor_pairs", { n: g.n as number, a: 0, k: 0, pairs: [] as Pair[], tried: [] as number[] });
}

// ---- what each drop leads to (every target state is built with `own` / `part`, so every drop is recorded) ---
const ghost = (s: PairsState, g: Ghost): PairsState => ({ ...s, g });
export const strideDrop = (s: PairsState, a: number): PairsState => ghost(part(s, "fp.partner", { a, k: 0 }), { id: "stride" });
/** The drop of the hopper at k hops. Where the step is base the component works out the hops. */
export const hopDrop = (s: PairsState, k: number): PairsState => {
  const result = isBase(s.n, s.a) ? s.n / s.a : k;
  return ghost(own(s, "fp.partner", [s.n, s.a], result, { k: result, tried: result > 0 && !s.tried.includes(s.a) ? [...s.tried, s.a] : s.tried }), { id: "hopper" });
};
export const listDrop = (s: PairsState): PairsState =>
  ghost(own(s, "fp.list", [s.a, s.k], [s.a, s.k], { pairs: [...s.pairs, [s.a, s.k] as Pair], a: 0, k: 0 }), { id: "rect", a: s.a, k: s.k });

const canStride = (_s: PairsState) => true;
const canHop = (s: PairsState) => s.a > 0;
const canList = (s: PairsState) => s.a > 0 && s.k > 0;
const hopCands = (s: PairsState): PairsState[] => {
  if (isBase(s.n, s.a)) return [hopDrop(s, s.n / s.a)];
  const out: PairsState[] = [];
  for (let k = 0; k <= maxHops(s.n, s.a); k++) out.push(hopDrop(s, k));
  return out;
};
const strideCands = (s: PairsState): PairsState[] => Array.from({ length: s.n + 1 }, (_, a) => strideDrop(s, a));

// ---- drawing --------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", past: "#f1f5f9",
  wall: "#b91c1c", hop: "#2563eb", hop2: "#60a5fa", stride: "#b45309", strideFill: "#fef3c7",
  cell: "#dbeafe", cellLine: "#2563eb", shelf: "#f8fafc",
};

/** The cell sizes (px) a w x h rectangle is drawn with in a box: square cells as large as fit (at most cmax), but
 *  never thinner than tmin across, so a thin rectangle stays a strip that can be seen and grabbed. */
function fit(bw: number, bh: number, w: number, h: number, cmax: number, tmin: number): { cw: number; ch: number } {
  const c = Math.min(bw / Math.max(1, w), bh / Math.max(1, h), cmax);
  return { cw: Math.max(c, tmin / Math.max(1, w)), ch: Math.max(c, tmin / Math.max(1, h)) };
}

/** A rectangle of w columns by h rows with cell sizes cw x ch, its top-left at 0,0. It is one group scaled from
 *  unit cells, so a grab at any point of it is the same point of it in every state. */
function grid(id: string, w: number, h: number, cw: number, ch: number, hit = 0): ReactElement {
  const pid = `pat-${id}`, px = hit / cw, py = hit / ch;
  const sw = cw >= 8 && ch >= 8 ? 1 : cw >= 2.5 && ch >= 2.5 ? 0.5 : 0;
  return (
    <g transform={`scale(${cw},${ch})`}>
      <defs>
        <pattern id={pid} width={1} height={1} patternUnits="userSpaceOnUse">
          <rect width={1} height={1} fill={COL.cell} stroke={COL.cellLine} strokeWidth={sw} vectorEffect="non-scaling-stroke" />
        </pattern>
      </defs>
      <rect x={-px} y={-py} width={w + 2 * px} height={h + 2 * py} fill="transparent" />
      <rect width={w} height={h} fill={`url(#${pid})`} stroke={COL.cellLine} strokeWidth={1.5} vectorEffect="non-scaling-stroke" />
    </g>
  );
}

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: PairsState[], gap: number, always = false) => () => {
    const t = d.closest(cands).withFloating();
    return (always ? t : t.whenFar(s, { gap })).onDrop((p: PairsState) => ({ ...p, g: undefined }));
  };
  const els: ReactElement[] = [];
  const u = scaleOf(s);
  const X = (v: number) => px(s, v);
  const wallX = X(s.n);

  // the line, the stretch past the wall, the unit ticks and the numbers on them
  els.push(<rect id="past" x={wallX} y={LY - 70} width={LX + LW - wallX} height={100} fill={COL.past} />);
  els.push(<line id="line" x1={LX} x2={LX + LW} y1={LY} y2={LY} stroke={COL.line} strokeWidth={2} />);
  const steps = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000];
  const tick = steps.find((t) => t * u >= 5) ?? 10000;
  const lab = steps.find((t) => t * u >= 30) ?? 10000;
  let dd = "";
  for (let v = 0; v <= 1.25 * s.n; v += tick) dd += `M${X(v)},${LY - 4}V${LY + 4}`;
  for (let v = 0; v <= 1.25 * s.n; v += lab) dd += `M${X(v)},${LY - 8}V${LY + 8}`;
  els.push(<path id="ticks" d={dd} stroke={COL.line} strokeWidth={1} fill="none" />);
  for (let v = 0, i = 0; v <= 1.25 * s.n; v += lab, i++) {
    if (Math.abs(X(v) - wallX) < 14 && v !== s.n) continue;
    els.push(<text id={`tl-${i}`} transform={translate(X(v), LY + 21)} textAnchor="middle" fontSize={11} fontFamily="monospace" fill={COL.muted}>{v}</text>);
  }
  els.push(<line id="wall" x1={wallX} x2={wallX} y1={LY - 66} y2={LY + 22} stroke={COL.wall} strokeWidth={3} />);
  els.push(<text id="wall-n" transform={translate(wallX, LY - 74)} textAnchor="middle" fontSize={22} fontFamily="monospace" fill={COL.wall}>{s.n}</text>);

  // the hops made, one arc each
  const showArcs = s.a * u >= 4;
  if (s.k > 0 && showArcs) {
    for (let i = 0; i < s.k; i++) {
      const x1 = X(i * s.a), x2 = X((i + 1) * s.a), h = Math.min(46, (x2 - x1) * 0.6 + 6);
      els.push(<path id={`arc-${i}`} d={`M${x1},${LY}Q${(x1 + x2) / 2},${LY - 2 * h}  ${x2},${LY}`} fill="none" stroke={i % 2 ? COL.hop2 : COL.hop} strokeWidth={2.5} />);
    }
  } else if (s.k > 0) els.push(<line id="run" x1={X(0)} x2={X(s.k * s.a)} y1={LY - 6} y2={LY - 6} stroke={COL.hop} strokeWidth={4} strokeDasharray="2 2" />);

  // the stride: a rail under the line with a grip riding on it, always there to pull
  const SY = LY + 40;
  els.push(<line id="rail" x1={X(0)} x2={X(1.25 * s.n)} y1={SY} y2={SY} stroke={COL.faint} strokeWidth={8} strokeLinecap="round" />);
  const xe = X(s.a);
  if (s.a > 0) {
    els.push(<line id="stride-bar" x1={X(0)} x2={xe} y1={SY} y2={SY} stroke={COL.stride} strokeWidth={8} strokeLinecap="round" opacity={0.85} />);
    els.push(<text id="stride-a" transform={translate(xe, SY + 36)} textAnchor="middle" fontSize={20} fontFamily="monospace" fontWeight="bold" fill={COL.stride}>{s.a}</text>);
  }
  els.push(
    <g id="stride" transform={translate(xe, SY)} dragologyZIndex={z("stride")} dragologyOnDrag={spec(strideCands(s), 80) as never} style={{ cursor: "ew-resize" }}>
      <rect x={-22} y={-18} width={44} height={36} rx={9} fill={COL.strideFill} stroke={COL.stride} strokeWidth={2.5} />
      <path d="M-8,-7L-15,0L-8,7M8,-7L15,0L8,7" fill="none" stroke={COL.stride} strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" />
      <path d="M-3,-8V8M3,-8V8" stroke={COL.stride} strokeWidth={2} strokeLinecap="round" />
    </g>,
  );
  // the strides already hopped, in the order tried
  const gap = Math.min(30, 640 / Math.max(1, s.tried.length));
  s.tried.forEach((a, i) => {
    els.push(
      <g id={`tried-${i}`} transform={translate(LX + 16 + i * gap, SY + 74)}>
        <rect x={-13} y={-10} width={26} height={20} rx={6} fill={COL.strideFill} stroke={COL.stride} strokeWidth={1} />
        <text textAnchor="middle" y={4} fontSize={a > 99 ? 10 : 12} fontFamily="monospace" fill={COL.stride}>{a}</text>
      </g>,
    );
  });

  // the hopper: where the hops have taken it, with the number of hops on it; a ring marks where it starts
  if (canHop(s)) {
    if (s.k > 0 && !isBase(s.n, s.a)) els.push(<circle id="home" cx={X(0)} cy={LY} r={14} fill="none" stroke={COL.muted} strokeWidth={2} strokeDasharray="4 3" />);
    els.push(
      <g id="hopper" transform={translate(X(s.k * s.a), LY)} dragologyZIndex={z("hopper")} dragologyOnDrag={spec(hopCands(s), 90, isBase(s.n, s.a)) as never} style={{ cursor: "grab" }}>
        <circle r={16} fill="#fff" stroke={COL.hop} strokeWidth={3} />
        <circle r={s.k > 0 ? 0 : 4} fill={COL.hop} />
        <text textAnchor="middle" y={5} fontSize={s.k > 99 ? 11 : 14} fontFamily="monospace" fontWeight="bold" fill={COL.hop}>{s.k > 0 ? s.k : ""}</text>
      </g>,
    );
  }

  // the rectangle: a columns, a row for each hop
  if (canList(s) || s.g?.id === "rect") {
    const a = s.g?.id === "rect" ? s.g.a! : s.a, k = s.g?.id === "rect" ? s.g.k! : s.k;
    if (s.g?.id === "rect") {
      const p = slot(s.pairs.length - 1, s.pairs.length), f = fit(p.w, p.h, a, k, 14, 10);
      els.push(<g id="rect" transform={translate(p.x + (p.w - a * f.cw) / 2, p.y + (p.h - k * f.ch) / 2)} opacity={0.9}>{grid("rect", a, k, f.cw, f.ch)}</g>);
    } else {
      const f = fit(RW, RH, a, k, 22, 12);
      els.push(
        <g id="rect" transform={translate(RX, RY)} dragologyZIndex={z("rect")} dragologyOnDrag={spec([s, listDrop(s)], 0, true) as never} style={{ cursor: "grab" }}>
          {grid("rect", a, k, f.cw, f.ch, 10)}
        </g>,
      );
      els.push(<text id="rect-a" transform={translate(RX + (a * f.cw) / 2, RY - 8)} textAnchor="middle" fontSize={16} fontFamily="monospace" fill={COL.muted}>{a}</text>);
      els.push(<text id="rect-k" transform={translate(RX - 10, RY + (k * f.ch) / 2 + 6)} textAnchor="end" fontSize={16} fontFamily="monospace" fill={COL.muted}>{k}</text>);
    }
  }

  // the shelf of pairs: each piece with its label directly under it
  els.push(<rect id="shelf" x={SH.x} y={SH.y} width={SH.w} height={SH.h} rx={10} fill={COL.shelf} stroke={COL.faint} strokeWidth={2} strokeDasharray={s.pairs.length ? undefined : "8 6"} />);
  s.pairs.forEach(([a, b], i) => {
    const p = slot(i, s.pairs.length), f = fit(p.w, p.h, a, b, 14, 10);
    if (!(s.g?.id === "rect" && i === s.pairs.length - 1)) // the last is drawn as the piece being dropped
      els.push(<g id={`pair-${i}`} transform={translate(p.x + (p.w - a * f.cw) / 2, p.y + (p.h - b * f.ch) / 2)}>{grid(`p${i}`, a, b, f.cw, f.ch)}</g>);
    els.push(<text id={`pair-${i}-label`} transform={translate(p.x + p.w / 2, p.y + p.h + 15)} textAnchor="middle" fontSize={14} fontFamily="monospace" fill={COL.ink}>{a} × {b}</text>);
  });
  return <g>{els}</g>;
};

// ---- the shelf's slots: a piece's box, with its label under the box ------------------------------------
function slot(i: number, count: number): { x: number; y: number; w: number; h: number } {
  const cols = count > 20 ? 5 : count > 12 ? 4 : 3, rows = Math.max(3, Math.ceil(count / cols));
  const sw = (SH.w - 20) / cols, sh = Math.min(100, (SH.h - 16) / rows);
  return { x: SH.x + 10 + (i % cols) * sw + 6, y: SH.y + 8 + Math.floor(i / cols) * sh, w: sw - 12, h: sh - 28 };
}

// ---- the component ----------------------------------------------------------------------------------------
function moves(s: PairsState): PairsState[] {
  return [...(canStride(s) ? strideCands(s) : []), ...(canHop(s) ? hopCands(s) : []), ...(canList(s) ? [listDrop(s)] : [])];
}

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: (to: PairsState) => to.g!.id,
  result: (s) => (s.pairs.length ? s.pairs : undefined),
};
