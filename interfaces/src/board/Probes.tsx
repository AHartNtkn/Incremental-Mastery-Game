// A drawing whose sides can be lifted off it, with a square corner to lay on it: to see whether two sides are equally
// long or run the same way, and whether a corner is square. It never says what a probe shows (probe.ts).
import { useRef, useState, type PointerEvent } from "react";
import type { Figure } from "./problem";
import { ARM, ends, farFrom, putDown, sidesOf, slid, squareCorner, swung, type At, type Probe } from "./probe";
import "./board.css";

/** The strip beside the drawing where the square corner lies. */
const TRAY = 84;
/** How near a finger has to be to an end, and to a line. */
const END = 20, LINE = 16;

type Held = { id: number; from: At; points: At[]; end?: number; moved: boolean };

export function Probes({ figure }: { figure: Figure }) {
  const svg = useRef<SVGSVGElement>(null), next = useRef(1), held = useRef<Held>(undefined);
  const [probes, setProbes] = useState<Probe[]>([]);
  const sides = sidesOf(figure), tray = squareCorner([-TRAY + 12, figure.h - 14]);
  const at = (e: PointerEvent): At => {
    const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.current!.getScreenCTM()!.inverse());
    return [p.x, p.y];
  };
  const down = (e: PointerEvent) => {
    if (held.current || !e.isPrimary) return;
    const from = at(e), top = [...probes].reverse();
    const near = top.flatMap((p) => ends(p.points).map((end) => ({ p, end, d: Math.hypot(p.points[end][0] - from[0], p.points[end][1] - from[1]) }))).filter((n) => n.d < END).sort((a, b) => a.d - b.d)[0];
    const body = top.find((p) => farFrom(p.points, from) < LINE);
    const side = [...sides].map((s) => ({ s, d: farFrom(s, from) })).filter((n) => n.d < LINE).sort((a, b) => a.d - b.d)[0]?.s;
    const inTray = from[0] < 0 && from[1] > figure.h - ARM - 34;
    if (near) held.current = { id: near.p.id, from, points: near.p.points, end: near.end, moved: true };
    else if (body) held.current = { id: body.id, from, points: body.points, moved: true };
    else if (inTray || side) held.current = { id: next.current++, from, points: inTray ? tray : side!, moved: false };
    else return;
    svg.current!.setPointerCapture(e.pointerId);
  };
  const move = (e: PointerEvent) => {
    const h = held.current;
    if (!h) return;
    const to = at(e), by: At = [to[0] - h.from[0], to[1] - h.from[1]];
    if (!h.moved && Math.hypot(...by) < 5) return;
    h.moved = true;
    const points = h.end === undefined ? slid(h.points, by, sides) : swung(h.points, h.end, to, sides);
    setProbes((ps) => [...ps.filter((p) => p.id !== h.id), { id: h.id, points }]);
  };
  const up = (e: PointerEvent) => {
    const h = held.current, finger = at(e);
    held.current = undefined;
    if (h && h.end === undefined) setProbes((ps) => ps.flatMap((p) => {
      const points = p.id === h.id ? putDown(p.points, finger, figure) : p.points;
      return points ? [{ ...p, points }] : [];
    }));
  };
  return (
    <div className="probes">
      <svg ref={svg} viewBox={`${-TRAY} 0 ${TRAY + figure.w} ${figure.h}`} role="img" aria-label="A drawing to look at and measure by hand"
        onPointerDown={down} onPointerMove={move} onPointerUp={up} onPointerCancel={up}>
        <line className="probes-edge" x1="0" x2="0" y1="0" y2={figure.h} />
        <Shown points={tray} />
        {figure.marks.map((m, i) => ("text" in m ? <text key={i} className="board-type probes-words" x={m.at[0]} y={m.at[1] + m.size * 0.33} fontSize={m.size}>{m.text}</text>
          : <path key={i} className={m.thin ? "probes-thin" : "probes-side"} d={line(m.path) + (m.close ? "Z" : "")} strokeDasharray={m.dash ? "7 7" : undefined} />))}
        {probes.map((p) => <Shown key={p.id} points={p.points} ends />)}
      </svg>
      <div className="probes-foot">
        {probes.length ? <button className="ghost" onClick={() => setProbes([])}>Clear</button> : <p>Drag a side or the square corner to lay it somewhere else. Then drag its end to turn it.</p>}
      </div>
    </div>
  );
}

const line = (points: At[]) => `M${points.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join("L")}`;

function Shown({ points, ends: dots }: { points: At[]; ends?: boolean }) {
  const [a, v, b] = points, k = 13 / ARM, along = (p: At): At => [(p[0] - v[0]) * k, (p[1] - v[1]) * k];
  return (
    <g className="probe">
      <path d={line(points)} />
      {b && <path className="probe-square" d={line([[v[0] + along(a)[0], v[1] + along(a)[1]], [v[0] + along(a)[0] + along(b)[0], v[1] + along(a)[1] + along(b)[1]], [v[0] + along(b)[0], v[1] + along(b)[1]]])} />}
      {dots && ends(points).map((i) => <circle key={i} cx={points[i][0]} cy={points[i][1]} r="6" />)}
    </g>
  );
}
