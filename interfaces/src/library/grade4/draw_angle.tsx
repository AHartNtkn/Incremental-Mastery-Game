// The component of `draw_angle` (grade 4): a ray and a number of degrees; a second ray from the ray's endpoint that
// makes an angle of that size with it. Notes 163 (the tests) and 169 (the framework).
//
// The picture: a sheet of plain paper (150 by 100 units, 6 pixels to a unit, nothing printed on it, no grid), a
// pencil standing on its start spot, and a tray of tools: a round 360-degree protractor (0 at the base line,
// outer numbers counterclockwise, inner numbers clockwise, a tick for every degree), a right-angle template, a
// marker dot, and in the corner an angle gauge showing the wanted angle as a wedge with its number and a copy of
// that wedge lying exactly on it. Nothing marks a place that is right: no mark, no target, and the one snap
// there is (below) is to a thing the player put there themselves or to the ray's own endpoint.
//
// Own steps, each one drag, each named as the skill's rule names it (what is judged is the step's result):
//   first_ray       drag the pencil out of its start spot: the ray from that spot through where it is let go. Any
//                   ray is right (nothing to get wrong; the skill takes a ray). inputs [d].
//   place           drag the protractor: its centre where it is let go (whole numbers; within 1.5 units of the ray's
//                   endpoint it lands on the endpoint, a slip of the hand). Its base line is kept parallel to the
//                   ray all the time (the tools turn to the ray when it is drawn): the player supplies where the
//                   centre goes. inputs [ray], result {center, zero}: the centre and a point on its 0 degree line.
//   mark            drag the marker dot: it rides the protractor's rim to the nearest whole degree of where it is let
//                   go, counted counterclockwise from the 0 line. The player supplies the reading of the scale for the
//                   angle wanted (the number is the doubled one if they have doubled). inputs [wanted degrees,
//                   protractor {center, zero}], result the point.
//   through_mark    drag the pencil from the ray's endpoint (it can be drawn out only once there is a mark): the second
//                   ray from the endpoint to where it is let go; let go near the line through the mark it is the mark
//                   (the ray goes through the player's own mark). inputs [ray, mark], result {rays: [ray, second]}.
//   right_template  drag the template (turned to the ray): its corner where it is let go (within 1.5 units of the
//                   endpoint it lands on it); the second ray runs from the corner along the template's other side,
//                   the ray turned a quarter counterclockwise. inputs [ray], result {rays: [ray, second]}.
//   double          turn the copy of the gauge's wedge around the gauge: it ends at a whole number of degrees from
//                   the 0 line; the number at its far edge, shown once it is let go, is that angle plus the wedge's.
//                   inputs [d], result that sum.
//   fold            drag the little handle on the second ray (its flap) to where the player lays it, usually onto the
//                   first ray: the crease is a ray from the second ray's endpoint halfway between the second ray and
//                   where the flap was let go (to the whole degree). While the handle is held the crease isn't
//                   drawn. inputs [{rays: [ray, second]}], result {rays: [ray, crease]}.
// The result is {rays: [ray, the latest second ray or crease]}. Base or not (`isBase`): `double` is the base's
// `add_sub_within_1000` (d + d) when the sum is at most 1,000, the player's above; the others take points, rays and
// degrees, which nothing in the base list does.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { param, rotateDeg, translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Givens, type Value } from "../framework";

export type Pt = [number, number];
export type Ray = [Pt, Pt];
export type P = { x: number; y: number };
export type DrawState = ComponentState & {
  d: number;
  ray?: Ray;
  /** The pencil's tip (the start spot, or the ray's endpoint once there is a ray), the protractor's centre, the marker, the template's corner,
   *  the fold handle: where each is, as it is held or left. */
  pen: P; prot: P; dotp: P; tmpl: P; flap: P;
  dot?: Pt;
  second?: Ray;
  crease?: Ray;
  /** The turn of the gauge's copy, in degrees from its 0 line, and the sum its last drop made. */
  twin: number;
  doubled?: number;
  last?: string;
};

export const FIRST_RAY = "first_ray", PLACE = "place", MARK = "mark", THROUGH = "through_mark", TEMPLATE = "right_template", DOUBLE = "double", FOLD = "fold";

// ---- the sheet (units) ------------------------------------------------------------------------------------
export const W = 150, H = 100, S = 6;
export const R = 22; // the protractor's radius
const LEG = 20, FLAP = 12, CREASE = 20, CAP = 1.5;
export const START: Pt = [48, 44];
const PROT0: P = { x: 122, y: 30 }, DOT0: P = { x: 140, y: 90 }, TMPL0: P = { x: 98, y: 70 };
const GAUGE: Pt = [15, 82], GR = 11;

const rad = (a: number) => (a * Math.PI) / 180;
const deg = (r: number) => (r * 180) / Math.PI;
const r2 = (x: number) => Math.round(x * 100) / 100;
export const dirOf = (r: Ray) => deg(Math.atan2(r[1][1] - r[0][1], r[1][0] - r[0][0]));
const norm180 = (a: number) => { const m = ((((a + 180) % 360) + 360) % 360) - 180; return m === -180 ? 180 : m; };
const sx = (x: number) => x * S, sy = (y: number) => (H - y) * S;
const clampX = (x: number) => Math.min(W, Math.max(0, Math.round(x)));
const clampY = (y: number) => Math.min(H, Math.max(0, Math.round(y)));
const at = (p: Pt): P => ({ x: p[0], y: p[1] });
const tipOf = (r: Ray): P => { const a = rad(dirOf(r)); return { x: r2(r[0][0] + FLAP * Math.cos(a)), y: r2(r[0][1] + FLAP * Math.sin(a)) }; };

export const phi = (s: DrawState) => (s.ray ? dirOf(s.ray) : 0);
/** The angle the player is marking: the doubled one once they have doubled, else the given. */
export const wanted = (s: DrawState) => s.doubled ?? s.d;
/** Whether a step on these values is the base's (this component's reading of the base list). */
export function isBase(rule: string, inputs: Value[], _result: Value): boolean {
  return rule === DOUBLE && typeof inputs[0] === "number" && 2 * inputs[0] <= 1000;
}

// ---- the start and each drop ---------------------------------------------------------------------------------
function start(g: Givens): DrawState {
  const ray = g.ray as Ray | undefined;
  const o = ray ? ray[0] : START;
  return begin("draw_angle", { d: g.d as number, ...(ray ? { ray } : {}), pen: at(o), prot: PROT0, dotp: DOT0, tmpl: TMPL0, flap: { x: 0, y: 0 }, twin: 0 });
}
const O = (s: DrawState): Pt => (s.ray ? s.ray[0] : START);
/** A point let go: whole numbers on the sheet; near the ray's endpoint, the endpoint. */
export function settle(s: DrawState, x: number, y: number): Pt {
  const p: Pt = [clampX(x), clampY(y)];
  const o = s.ray?.[0];
  return o && Math.hypot(p[0] - o[0], p[1] - o[1]) <= CAP ? o : p;
}
export const pose = (s: DrawState, c: Pt = [s.prot.x, s.prot.y]) => {
  const [o, a] = s.ray!;
  return { center: c, zero: [c[0] + a[0] - o[0], c[1] + a[1] - o[1]] as Pt };
};

export function drawRay(s: DrawState, x: number, y: number): DrawState {
  const t: Pt = [clampX(x), clampY(y)];
  if (t[0] === START[0] && t[1] === START[1]) return s;
  const ray: Ray = [START, t];
  return own(s, FIRST_RAY, [s.d], ray, { ray, pen: at(START), last: "pen" });
}
export function layProtractor(s: DrawState, x: number, y: number): DrawState {
  const c = settle(s, x, y);
  if (c[0] === s.prot.x && c[1] === s.prot.y) return s;
  return own(s, PLACE, [s.ray], pose(s, c), { prot: at(c), last: "prot" });
}
export function markAt(s: DrawState, theta: number): DrawState {
  const a = rad(phi(s) + theta);
  const m: Pt = [r2(s.prot.x + R * Math.cos(a)), r2(s.prot.y + R * Math.sin(a))];
  return own(s, MARK, [wanted(s), pose(s)], m, { dot: m, dotp: at(m), last: "dot" });
}
export function drawSecond(s: DrawState, x: number, y: number): DrawState {
  const o = O(s);
  let t: Pt = [clampX(x), clampY(y)];
  if (s.dot) {
    const [mx, my] = [s.dot[0] - o[0], s.dot[1] - o[1]], [tx, ty] = [t[0] - o[0], t[1] - o[1]];
    const len = Math.hypot(tx, ty);
    if (len > 0 && mx * tx + my * ty > 0 && Math.abs(mx * ty - my * tx) / len <= CAP) t = s.dot;
  }
  if (t[0] === o[0] && t[1] === o[1]) return s;
  const second: Ray = [o, t];
  return own(s, THROUGH, [s.ray, s.dot], { rays: [s.ray, second] }, { second, crease: undefined, flap: tipOf(second), pen: at(o), last: "pen" });
}
export function layTemplate(s: DrawState, x: number, y: number): DrawState {
  const c = settle(s, x, y);
  const a = rad(phi(s));
  const second: Ray = [c, [r2(c[0] - LEG * Math.sin(a)), r2(c[1] + LEG * Math.cos(a))]];
  return own(s, TEMPLATE, [s.ray], { rays: [s.ray, second] }, { tmpl: at(c), second, crease: undefined, flap: tipOf(second), last: "tmpl" });
}
export function foldAt(s: DrawState, psi: number): DrawState {
  const e = s.second![0], th = dirOf(s.second!);
  const a = rad(th + norm180(psi - th) / 2);
  const crease: Ray = [e, [r2(e[0] + CREASE * Math.cos(a)), r2(e[1] + CREASE * Math.sin(a))]];
  return own(s, FOLD, [{ rays: [s.ray, s.second] }], { rays: [s.ray, crease] }, { crease, flap: tipOf(s.second!), last: "flap" });
}
export function doubleAt(s: DrawState, turn: number): DrawState {
  const t = ((Math.round(turn) % 360) + 360) % 360;
  if (t === s.twin) return s;
  return own(s, DOUBLE, [s.d], t + s.d, { twin: t, doubled: t + s.d, last: "twin" });
}

function moves(s: DrawState): DrawState[] {
  const out: DrawState[] = [];
  const grid = (f: (x: number, y: number) => DrawState, skip?: (x: number, y: number) => boolean) => {
    for (let x = 0; x <= W; x++) for (let y = 0; y <= H; y++) if (!skip?.(x, y)) { const t = f(x, y); if (t !== s) out.push(t); }
  };
  const nearEnd = (x: number, y: number) => { const o = s.ray![0]; return Math.hypot(x - o[0], y - o[1]) <= CAP && !(x === o[0] && y === o[1]); };
  if (!s.ray) grid((x, y) => drawRay(s, x, y));
  else {
    grid((x, y) => layProtractor(s, x, y), nearEnd);
    for (let k = 0; k < 360; k++) out.push(markAt(s, k));
    if (s.dot) grid((x, y) => drawSecond(s, x, y));
    grid((x, y) => layTemplate(s, x, y), nearEnd);
    if (s.second) for (let psi = -179; psi <= 180; psi++) out.push(foldAt(s, psi));
  }
  for (let t = 0; t < 360; t++) { const n = doubleAt(s, t); if (n !== s) out.push(n); }
  return out;
}
const dragged = (to: DrawState): string => to.last as string;

/** The ray the player has made, as the skill's result takes it. */
function whole(s: DrawState): Value | undefined {
  const r = s.crease ?? s.second;
  return s.ray && r ? { rays: [s.ray, r] } : undefined;
}

// ---- drawing -----------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", paper: "#ffffff", edge: "#94a3b8", prot: "#2563eb", ray: "#0f172a", second: "#ea580c", crease: "#0d9488", tool: "#f59e0b", zero: "#dc2626" };

/** Where a ray from `o` along `a` degrees leaves the sheet. */
function exitOf(o: Pt, a: number): Pt {
  const c = Math.cos(rad(a)), n = Math.sin(rad(a));
  let t = 1e9;
  if (c > 1e-9) t = Math.min(t, (W - o[0]) / c); else if (c < -1e-9) t = Math.min(t, -o[0] / c);
  if (n > 1e-9) t = Math.min(t, (H - o[1]) / n); else if (n < -1e-9) t = Math.min(t, -o[1] / n);
  return [o[0] + t * c, o[1] + t * n];
}
function wedge(r: number, a: number): string {
  const e = Math.min(a, 359.99);
  return `M0 0L${r} 0A${r} ${r} 0 ${e > 180 ? 1 : 0} 0 ${r * Math.cos(rad(e))} ${-r * Math.sin(rad(e))}Z`;
}

const draggable: Draggable<DrawState> = (props) => {
  const { state: s, d, draggedId } = props;
  const els: ReactElement[] = [];
  const has = !!s.ray;
  const turn = phi(s);
  const held = (id: string) => draggedId === id;
  const z = (id: string, z0: number) => (held(id) ? "/1" : z0);

  els.push(<rect id="sheet" width={W * S} height={H * S} fill={COL.paper} stroke={COL.edge} strokeWidth={2} dragologyZIndex={-5} />);

  // rays
  const ray = (id: string, r: Ray, col: string, w: number, dash?: string) => {
    const a = dirOf(r), e = exitOf(r[0], a), px = sx(e[0]), py = sy(e[1]);
    els.push(
      <g id={id} dragologyZIndex={-3}>
        <line x1={sx(r[0][0])} y1={sy(r[0][1])} x2={px} y2={py} stroke={col} strokeWidth={w} strokeLinecap="round" strokeDasharray={dash} />
        <path d="M0 0L-16 -6L-16 6Z" transform={translate(px, py) + rotateDeg(-a)} fill={col} />
        <circle transform={translate(sx(r[0][0]), sy(r[0][1]))} r={w + 2} fill={col} />
      </g>,
    );
  };
  if (s.ray) ray("ray1", s.ray, COL.ray, 4);
  if (s.second) ray("ray2", s.second, COL.second, s.crease ? 2.5 : 4, s.crease ? "10 6" : undefined);
  if (s.crease && !held("flap")) ray("crease", s.crease, COL.crease, 4);
  // the line the pencil is drawing while it is held
  if (held("pen")) {
    const o = O(s);
    els.push(<line id="rubber" x1={sx(o[0])} y1={sy(o[1])} x2={sx(s.pen.x)} y2={sy(s.pen.y)} stroke={COL.muted} strokeWidth={2} strokeDasharray="4 5" dragologyZIndex={-2} />);
  }

  // the angle gauge: the wanted angle as a wedge, and a copy of it that can be turned around
  const [gx, gy] = [sx(GAUGE[0]), sy(GAUGE[1])], gr = GR * S;
  els.push(
    <g id="gauge" transform={translate(gx, gy)} dragologyZIndex={-1}>
      <circle r={gr} fill="#f8fafc" stroke={COL.edge} strokeWidth={1.5} />
      <path d={wedge(gr, s.d)} fill={COL.prot} fillOpacity={0.45} stroke={COL.prot} strokeWidth={2} />
      <text transform={translate(gr * 0.55 * Math.cos(rad(Math.min(s.d, 359) / 2)), -gr * 0.55 * Math.sin(rad(Math.min(s.d, 359) / 2)) + 5)} textAnchor="middle" fontSize={15} fontFamily="monospace" fill={COL.ink}>{`${s.d}°`}</text>
    </g>,
  );
  els.push(
    <g id="twin" transform={translate(gx, gy) + rotateDeg(-s.twin)} dragologyZIndex={z("twin", 0)} dragologyOnDrag={(() => d.vary(s, param("twin")).onDrop((q: DrawState) => doubleAt(s, q.twin))) as never} style={{ cursor: "grab" }}>
      <path d={wedge(gr, s.d)} fill={COL.second} fillOpacity={0.4} stroke={COL.second} strokeWidth={2} />
    </g>,
  );
  if (s.doubled !== undefined && !held("twin")) {
    const a = rad(s.twin + s.d);
    els.push(<text id="doubled" transform={translate(gx + (gr + 16) * Math.cos(a), gy - (gr + 16) * Math.sin(a) + 5)} textAnchor="middle" fontSize={15} fontFamily="monospace" fill={COL.second}>{`${s.doubled}°`}</text>);
  }

  // the right-angle template, turned to the ray
  const L = LEG * S;
  els.push(
    <g id="tmpl" transform={translate(sx(s.tmpl.x), sy(s.tmpl.y)) + rotateDeg(-turn)} dragologyZIndex={z("tmpl", 1)} {...(has ? { dragologyOnDrag: (() => d.vary(s, [param("tmpl", "x"), param("tmpl", "y")]).onDrop((q: DrawState) => layTemplate(s, q.tmpl.x, q.tmpl.y))) as never } : {})} style={{ cursor: has ? "grab" : "default" }}>
      <path d={`M0 0L${L} 0L0 ${-L}Z`} fill={COL.tool} fillOpacity={0.4} stroke={COL.tool} strokeWidth={2.5} strokeLinejoin="round" />
      <path d="M0 -14L14 -14L14 0" fill="none" stroke={COL.tool} strokeWidth={2} />
    </g>,
  );

  // the protractor, turned to the ray: base line on the ray's direction
  const Rp = R * S;
  let ticks = "";
  for (let k = 0; k < 360; k++) {
    const len = k % 10 === 0 ? 14 : k % 5 === 0 ? 10 : 6, c = Math.cos(rad(k)), n = Math.sin(rad(k));
    ticks += `M${(Rp - len) * c} ${-(Rp - len) * n}L${Rp * c} ${-Rp * n}`;
  }
  const num = (k: number, r: number, v: number, size: number, fill: string) => {
    const flip = k > 90 && k < 270;
    return <text transform={`rotate(${-k}) translate(${r} 0) rotate(${flip ? 180 : 0})`} textAnchor="middle" dominantBaseline="central" fontSize={size} fontFamily="monospace" fill={fill}>{v}</text>;
  };
  const nums: ReactElement[] = [];
  for (let k = 0; k < 360; k += 10) {
    nums.push(<g id={`o${k}`}>{num(k, Rp - 26, k, 11, COL.ink)}</g>);
    nums.push(<g id={`i${k}`}>{num(k, Rp - 46, (360 - k) % 360, 8.5, COL.muted)}</g>);
  }
  els.push(
    <g id="prot" transform={translate(sx(s.prot.x), sy(s.prot.y)) + rotateDeg(-turn)} dragologyZIndex={z("prot", 2)} {...(has ? { dragologyOnDrag: (() => d.vary(s, [param("prot", "x"), param("prot", "y")]).onDrop((q: DrawState) => layProtractor(s, q.prot.x, q.prot.y))) as never } : {})} style={{ cursor: has ? "grab" : "default" }}>
      <circle r={Rp} fill={COL.prot} fillOpacity={0.14} stroke={COL.prot} strokeWidth={2} />
      <path d={ticks} stroke={COL.prot} strokeWidth={1} fill="none" />
      {nums}
      <line x1={0} y1={0} x2={Rp} y2={0} stroke={COL.zero} strokeWidth={2} />
      <path d="M-9 0L9 0M0 -9L0 9" stroke={COL.ink} strokeWidth={1.5} />
      <circle r={3} fill="none" stroke={COL.ink} strokeWidth={1.5} />
    </g>,
  );

  // the marker dot: rides the rim where it is let go
  els.push(
    <g id="dot" transform={translate(sx(s.dotp.x), sy(s.dotp.y))} dragologyZIndex={z("dot", 4)} {...(has ? { dragologyOnDrag: (() => d.vary(s, [param("dotp", "x"), param("dotp", "y")]).onDrop((q: DrawState) => {
      const c = s.prot, a = deg(Math.atan2(q.dotp.y - c.y, q.dotp.x - c.x));
      return markAt(s, ((Math.round(a - phi(s)) % 360) + 360) % 360);
    })) as never } : {})} style={{ cursor: has ? "grab" : "default" }}>
      <circle r={13} fill="#ffffff" fillOpacity={0.01} />
      <circle r={6} fill="#ffffff" stroke={COL.second} strokeWidth={3} />
      <circle r={1.8} fill={COL.second} />
    </g>,
  );

  // the fold handle on the second ray
  if (s.second) {
    els.push(
      <g id="flap" transform={translate(sx(s.flap.x), sy(s.flap.y))} dragologyZIndex={z("flap", 3)} dragologyOnDrag={(() => d.vary(s, [param("flap", "x"), param("flap", "y")]).onDrop((q: DrawState) => {
        const e = s.second![0];
        return foldAt(s, Math.round(deg(Math.atan2(q.flap.y - e[1], q.flap.x - e[0]))));
      })) as never} style={{ cursor: "grab" }}>
        <circle r={14} fill="#ffffff" fillOpacity={0.01} />
        <circle r={7} fill={COL.crease} fillOpacity={0.35} stroke={COL.crease} strokeWidth={2.5} />
      </g>,
    );
  }

  // the pencil: stands on the start spot, then on the ray's endpoint
  const penOn = !has || !!s.dot;
  els.push(
    <g id="pen" transform={translate(sx(s.pen.x), sy(s.pen.y))} dragologyZIndex={z("pen", 5)} {...(penOn ? { dragologyOnDrag: (() => d.vary(s, [param("pen", "x"), param("pen", "y")]).onDrop((q: DrawState) => (has ? drawSecond(s, q.pen.x, q.pen.y) : drawRay(s, q.pen.x, q.pen.y)))) as never } : {})} style={{ cursor: penOn ? "grab" : "default" }}>
      <circle r={14} fill="#ffffff" fillOpacity={0.01} />
      <path d="M0 0L-5 -14L5 -14Z" fill="#fde68a" stroke={COL.ink} strokeWidth={1.5} strokeLinejoin="round" />
      <path d="M-5 -14L5 -14L5 -46L-5 -46Z" fill={COL.tool} stroke={COL.ink} strokeWidth={1.5} strokeLinejoin="round" />
      <circle r={2} fill={COL.ink} />
    </g>,
  );
  return <g>{els}</g>;
};

export const drawAngle: ComponentDef<DrawState> = {
  skill: "draw_angle",
  start,
  draggable,
  moves,
  dragged,
  result: whole,
  resultPieces: (s) => (s.ray && (s.crease ?? s.second) ? [{ id: s.crease ? "crease" : "ray2", value: (s.crease ?? s.second) as Value }] : []),
  size: { w: W * S, h: H * S },
};
