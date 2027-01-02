// A drawing by itself, with its probe if it has one (probe.ts), for where nothing is written on a board.
import { useRef, useState, type PointerEvent } from "react";
import type { Figure } from "./problem";
import { ShapeProbe, type At, type Held, type Piece } from "./probe";
import "./board.css";

/** How the shape probe is used, in words. */
export const HOW = "Drag a side, a corner or the square corner to lay it somewhere else. Then drag its end to turn it.";

export function Drawing({ figure }: { figure: Figure }) {
  const svg = useRef<SVGSVGElement>(null), held = useRef<Held>(undefined);
  const [pieces, setPieces] = useState<Piece[]>([]);
  const probe = figure.probe ? new ShapeProbe(figure) : undefined, room = ShapeProbe.room(figure);
  const at = (e: PointerEvent): At => {
    const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.current!.getScreenCTM()!.inverse());
    return [p.x, p.y];
  };
  const down = (e: PointerEvent) => {
    if (held.current || !e.isPrimary) return;
    held.current = probe?.grab(pieces, at(e));
    if (held.current) svg.current!.setPointerCapture(e.pointerId);
  };
  const move = (e: PointerEvent) => { const h = held.current, to = at(e); if (h) setPieces((ps) => probe!.drag(ps, h, to)); };
  const up = (e: PointerEvent) => { const h = held.current, to = at(e); held.current = undefined; if (h) setPieces((ps) => probe!.drop(ps, h, to)); };
  return (
    <div className="drawing">
      <svg ref={svg} viewBox={`${room.x} ${room.y} ${room.w} ${room.h}`} role="img" aria-label="A drawing" onPointerDown={down} onPointerMove={move} onPointerUp={up} onPointerCancel={up}>
        {figure.marks.map((m, i) => ("text" in m ? <text key={i} className="board-type drawing-words" x={m.at[0]} y={m.at[1] + m.size * 0.33} fontSize={m.size}>{m.text}</text>
          : <path key={i} className={m.thin ? "drawing-thin" : "drawing-side"} d={`M${m.path.map((p) => p.join(" ")).join("L")}${m.close ? "Z" : ""}`} strokeDasharray={m.dash ? "7 7" : undefined} />))}
        {probe && <g dangerouslySetInnerHTML={{ __html: probe.draw(pieces) }} />}
      </svg>
      {probe && <div className="probe-foot">{pieces.length ? <button className="ghost" onClick={() => setPieces([])}>Clear</button> : <p>{HOW}</p>}</div>}
    </div>
  );
}
