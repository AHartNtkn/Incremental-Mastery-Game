// The component of `complete_symmetric` (grade 4): half a figure and a line along its edge; the whole figure, the
// half together with its mirror image across the line. Notes 163 (the tests) and 169 (the framework).
//
// The picture: a sheet of squared paper (unit squares, fives and tens set heavier, tens numbered along the left and
// bottom edges), the fold line across it, and the half drawn as given. Over every corner of the half (every vertex
// of its polygon or path, every labelled point) lies a twin pin, stacked on it; the twins are joined the way the
// corners are (a twin polygon, a twin path), so the copy sits exactly on the half until the pins are moved. The
// player takes each twin to where the folded-over corner would land: the pin follows the hand freely (with its
// coordinates beside it while held) and on release settles on the nearest whole-number corner of the paper. The
// mirror shape is drawn by where the pins sit, so a wrong pin shows as a wrong shape and nothing else says so.
// Nothing marks a place that is right: no mark, no snap to anything the half or the line supplies.
//
// Own step, one rule, one drag:
//   cs.mirror   inputs [the corner, the line], result [x, y]: the pin of that corner released at (x, y). Right when
//               (x, y) is the corner's mirror image across the line (the judge lists no own step for this skill, so
//               the rule is this component's). Never base: nothing in the base list takes or gives a point's
//               mirror image (`isBase`), a corner on the line included, whose twin the player simply leaves or
//               moves. The corners are the player's one at a time; moving the same pin again is the step again.
// The result is the whole figure as `{ half, mirror }`: `half` the given pieces (path, points, polygon, whichever
// there are) and `mirror` the same pieces as the pins sit. Its pieces: each pin (`pin-<piece>-<i or label>`, value
// [x, y]). The paper's extent follows from the givens alone (the half's box, plus its own size on the side away
// from the half), never from where the mirror falls. Whole-number coordinates are up to the corner's mirror image
// on the paper's whole-number points; a slanted line whose mirror image falls between them is released on the
// nearest one.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { param, translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Givens, type Value } from "../framework";

export type Pt = [number, number];
export type Half = { line: Pt[]; path?: Pt[]; points?: Record<string, Pt>; polygon?: Pt[] };
export type SymState = ComponentState & {
  half: Half;
  /** The twin pins' places, by corner id (they start on the corners). */
  pins: Record<string, { x: number; y: number }>;
  /** The pin of the last drop. */
  last?: string;
};

export const MIRROR = "cs.mirror";

/** Whether a step on these values is the base's (this component's reading of the base list): never. The base
 *  list's entries take and give numbers, counts, areas, fractions, times, lengths and polygon side counts; none
 *  takes a point and a line or gives a mirror image, so every step of this skill is the player's, including one
 *  whose point is on the line or whose line is vertical and numbers small. */
export function isBase(_rule: string, _inputs: Value[], _result: Value): boolean {
  return false;
}

// ---- the figure's corners ---------------------------------------------------------------------------------
export type Corner = { id: string; piece: "path" | "points" | "polygon"; at: Pt; label?: string };
export function corners(h: Half): Corner[] {
  const out: Corner[] = [];
  (h.path ?? []).forEach((p, i) => out.push({ id: `pin-path-${i}`, piece: "path", at: p }));
  Object.entries(h.points ?? {}).forEach(([l, p]) => out.push({ id: `pin-pt-${l}`, piece: "points", at: p, label: l }));
  (h.polygon ?? []).forEach((p, i) => out.push({ id: `pin-poly-${i}`, piece: "polygon", at: p }));
  return out;
}

/** The mirror image of a point across the line through the line's first two points (for tests and callers; the
 *  component never uses it). */
export function mirrorOf(line: Pt[], [x, y]: Pt): Pt {
  const [a, b] = line;
  const dx = b[0] - a[0], dy = b[1] - a[1], k = ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy);
  const fx = a[0] + k * dx, fy = a[1] + k * dy;
  return [2 * fx - x, 2 * fy - y];
}

// ---- the paper: from the givens alone ---------------------------------------------------------------------
export type Sheet = { x0: number; x1: number; y0: number; y1: number; s: number; ox: number; oy: number };
const PANE = { x: 52, y: 14, w: 830, h: 546 };
export function sheetOf(h: Half): Sheet {
  const all: Pt[] = [...h.line, ...corners(h).map((c) => c.at)];
  const xs = all.map((p) => p[0]), ys = all.map((p) => p[1]);
  let x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const D = Math.max(x1 - x0, y1 - y0, 4);
  const cs = corners(h).map((c) => c.at);
  const cx = cs.reduce((t, p) => t + p[0], 0) / Math.max(1, cs.length), cy = cs.reduce((t, p) => t + p[1], 0) / Math.max(1, cs.length);
  const [a, b] = h.line, dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy) || 1;
  const nx = -dy / len, ny = dx / len, side = Math.sign((cx - a[0]) * nx + (cy - a[1]) * ny);
  const ax = -side * nx, ay = -side * ny; // away from the half
  const m = Math.max(2, Math.ceil(D * 0.08));
  const ext = (v: number) => (Math.abs(v) > 0.2 || side === 0 ? D : 0);
  x0 = Math.floor(x0 - m - (ax < 0 || side === 0 ? ext(ax) : 0));
  x1 = Math.ceil(x1 + m + (ax > 0 || side === 0 ? ext(ax) : 0));
  y0 = Math.floor(y0 - m - (ay < 0 || side === 0 ? ext(ay) : 0));
  y1 = Math.ceil(y1 + m + (ay > 0 || side === 0 ? ext(ay) : 0));
  const s = Math.min(PANE.w / (x1 - x0), PANE.h / (y1 - y0));
  return { x0, x1, y0, y1, s, ox: PANE.x + (PANE.w - (x1 - x0) * s) / 2, oy: PANE.y + (PANE.h - (y1 - y0) * s) / 2 };
}
const px = (z: Sheet, x: number) => z.ox + (x - z.x0) * z.s;
const py = (z: Sheet, y: number) => z.oy + (z.y1 - y) * z.s;

// ---- the start and what each drop leads to -----------------------------------------------------------------
function start(g: Givens): SymState {
  const half = g.half as Half;
  const pins: SymState["pins"] = {};
  for (const c of corners(half)) pins[c.id] = { x: c.at[0], y: c.at[1] };
  return begin("complete_symmetric", { half, pins });
}
const cornerById = (s: SymState, id: string) => corners(s.half).find((c) => c.id === id)!;
/** The drop of one pin at (x, y) (whole numbers): the step, recorded as made. */
export function release(s: SymState, id: string, x: number, y: number): SymState {
  const c = cornerById(s, id);
  return own(s, MIRROR, [c.at, s.half.line], [x, y], { pins: { ...s.pins, [id]: { x, y } }, last: id });
}
function moves(s: SymState): SymState[] {
  const z = sheetOf(s.half), out: SymState[] = [];
  for (const id of Object.keys(s.pins))
    for (let x = z.x0; x <= z.x1; x++) for (let y = z.y0; y <= z.y1; y++)
      if (x !== s.pins[id].x || y !== s.pins[id].y) out.push(release(s, id, x, y));
  return out;
}
const dragged = (to: SymState): string => to.last as string;

/** The whole figure the pins and the half make. */
function whole(s: SymState): Value {
  const { line: _l, ...half } = s.half;
  const at = (id: string): Pt => [s.pins[id].x, s.pins[id].y];
  const mirror: Record<string, Value> = {};
  if (s.half.path) mirror.path = s.half.path.map((_, i) => at(`pin-path-${i}`));
  if (s.half.points) mirror.points = Object.fromEntries(Object.keys(s.half.points).map((l) => [l, at(`pin-pt-${l}`)]));
  if (s.half.polygon) mirror.polygon = s.half.polygon.map((_, i) => at(`pin-poly-${i}`));
  return { half, mirror };
}

// ---- drawing -----------------------------------------------------------------------------------------------
const COL = {
  ink: "#0f172a", muted: "#64748b", faint: "#e2e8f0", mid: "#cbd5e1", paper: "#ffffff",
  half: { fill: "#dbeafe", line: "#2563eb" }, twin: { fill: "#ffedd5", line: "#ea580c" }, fold: "#0d9488",
};

/** The fold line clipped to the sheet, as two end points. */
function clip(z: Sheet, [a, b]: Pt[]): [Pt, Pt] {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  let t0 = -1e9, t1 = 1e9;
  const edge = (p: number, q: number) => {
    if (p === 0) return;
    const t = q / p;
    if (p < 0) t0 = Math.max(t0, t); else t1 = Math.min(t1, t);
  };
  edge(-dx, a[0] - z.x0); edge(dx, z.x1 - a[0]); edge(-dy, a[1] - z.y0); edge(dy, z.y1 - a[1]);
  return [[a[0] + t0 * dx, a[1] + t0 * dy], [a[0] + t1 * dx, a[1] + t1 * dy]];
}

const draggable: Draggable<SymState> = (props) => {
  const { state: s, d, draggedId } = props;
  const z = sheetOf(s.half);
  const els: ReactElement[] = [];
  const W = (z.x1 - z.x0) * z.s, H = (z.y1 - z.y0) * z.s;
  const cs = corners(s.half);

  // the squared paper: lines are paths with a fixed number of segments (the sheet doesn't change)
  const lines = (every: number, skip: (k: number) => boolean) => {
    let dd = "";
    for (let x = Math.ceil(z.x0 / every) * every; x <= z.x1; x += every) if (!skip(x)) dd += `M${px(z, x)} ${z.oy}V${z.oy + H}`;
    for (let y = Math.ceil(z.y0 / every) * every; y <= z.y1; y += every) if (!skip(y)) dd += `M${z.ox} ${py(z, y)}H${z.ox + W}`;
    return dd;
  };
  els.push(<rect id="paper" transform={translate(z.ox, z.oy)} width={W} height={H} fill={COL.paper} stroke={COL.muted} strokeWidth={1.5} dragologyZIndex={-3} />);
  if (z.s >= 6) els.push(<path id="g1" d={lines(1, (k) => k % 5 === 0)} stroke={COL.faint} strokeWidth={1} fill="none" dragologyZIndex={-3} />);
  if (z.s >= 2.4) els.push(<path id="g5" d={lines(5, (k) => k % 10 === 0)} stroke={COL.mid} strokeWidth={1} fill="none" dragologyZIndex={-3} />);
  els.push(<path id="g10" d={lines(10, () => false)} stroke="#94a3b8" strokeWidth={1.3} fill="none" dragologyZIndex={-3} />);
  const lab = z.s >= 5 ? 10 : z.s >= 2.4 ? 20 : 50;
  for (let x = Math.ceil(z.x0 / lab) * lab; x <= z.x1; x += lab) els.push(<text id={`tx${x}`} transform={translate(px(z, x), z.oy + H + 16)} textAnchor="middle" fontSize={13} fill={COL.muted} fontFamily="monospace">{x}</text>);
  for (let y = Math.ceil(z.y0 / lab) * lab; y <= z.y1; y += lab) els.push(<text id={`ty${y}`} transform={translate(z.ox - 8, py(z, y) + 4)} textAnchor="end" fontSize={13} fill={COL.muted} fontFamily="monospace">{y}</text>);

  // the fold line: across the paper, and the given edge heavier
  const [c0, c1] = clip(z, s.half.line);
  els.push(<line id="fold" x1={px(z, c0[0])} y1={py(z, c0[1])} x2={px(z, c1[0])} y2={py(z, c1[1])} stroke={COL.fold} strokeWidth={2.5} strokeDasharray="10 6" dragologyZIndex={-2} />);
  const [l0, l1] = s.half.line;
  els.push(<line id="edge" x1={px(z, l0[0])} y1={py(z, l0[1])} x2={px(z, l1[0])} y2={py(z, l1[1])} stroke={COL.fold} strokeWidth={5} dragologyZIndex={-2} />);

  // a figure from corner places
  const shape = (pre: string, at: (id: string) => Pt, t: { fill: string; line: string }, dash?: string) => {
    const P = (id: string) => `${px(z, at(id)[0])} ${py(z, at(id)[1])}`;
    if (s.half.polygon) {
      els.push(<path id={`${pre}-poly`} d={s.half.polygon.map((_, i) => `${i ? "L" : "M"}${P(`pin-poly-${i}`)}`).join("") + "Z"} fill={t.fill} fillOpacity={0.55} stroke={t.line} strokeWidth={3} strokeLinejoin="round" strokeDasharray={dash} dragologyZIndex={pre === "mir" ? -0.5 : -1} />);
    }
    if (s.half.path && s.half.path.length > 0)
      els.push(<path id={`${pre}-path`} d={s.half.path.map((_, i) => `${i ? "L" : "M"}${P(`pin-path-${i}`)}`).join("")} fill="none" stroke={t.line} strokeWidth={3.5} strokeLinejoin="round" strokeLinecap="round" strokeDasharray={dash} dragologyZIndex={pre === "mir" ? -0.5 : -1} />);
  };
  shape("half", (id) => cornerById(s, id).at, COL.half);
  shape("mir", (id) => [s.pins[id].x, s.pins[id].y], COL.twin, "9 5");

  // the half's corners (and labels), under the twins
  for (const c of cs) {
    els.push(<circle id={`orig-${c.id}`} transform={translate(px(z, c.at[0]), py(z, c.at[1]))} r={4.5} fill={COL.half.line} dragologyZIndex={0} />);
    if (c.label !== undefined) els.push(<text id={`olab-${c.id}`} transform={translate(px(z, c.at[0]) - 12, py(z, c.at[1]) - 10)} textAnchor="end" fontSize={17} fontFamily="monospace" fill={COL.half.line} dragologyZIndex={0}>{c.label}</text>);
  }

  // the twin pins: each follows the hand and settles on a whole-number corner of the paper
  for (const c of cs) {
    const p = s.pins[c.id], id = c.id, held = draggedId === id;
    const spec = () => d.vary(s, [param("pins", id, "x"), param("pins", id, "y")]).onDrop((q: SymState) => {
      const x = Math.min(z.x1, Math.max(z.x0, Math.round(q.pins[id].x))), y = Math.min(z.y1, Math.max(z.y0, Math.round(q.pins[id].y)));
      return x === s.pins[id].x && y === s.pins[id].y ? s : release(s, id, x, y);
    });
    els.push(
      <g id={id} transform={translate(px(z, p.x), py(z, p.y))} dragologyZIndex={held ? "/1" : 1} dragologyOnDrag={spec as never} style={{ cursor: "grab" }}>
        <circle r={13} fill="#ffffff" fillOpacity={0.01} />
        <circle r={8} fill={COL.twin.fill} fillOpacity={0.6} stroke={COL.twin.line} strokeWidth={2.5} />
        {held ? <text transform={translate(14, -12)} fontSize={15} fontFamily="monospace" fill={COL.ink}>{`(${Math.round(p.x)}, ${Math.round(p.y)})`}</text> : <text transform={translate(14, -12)} fontSize={15} fill="none">{" "}</text>}
        {c.label !== undefined ? <text transform={translate(12, 18)} fontSize={17} fontFamily="monospace" fill={COL.twin.line}>{c.label + "′"}</text> : <text transform={translate(12, 18)} fontSize={17} fill="none">{" "}</text>}
      </g>,
    );
  }
  return <g>{els}</g>;
};

export const completeSymmetric: ComponentDef<SymState> = {
  skill: "complete_symmetric",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => (s.steps.some((r) => r.kind === "own") ? whole(s) : undefined),
  resultPieces: (s) => Object.entries(s.pins).map(([id, p]) => ({ id, value: [p.x, p.y] as Pt })),
  size: { w: 900, h: 610 },
};
