import { translate, type Draggable } from "dragology";
import type { Mode } from "../common";
import type { Domain, Problem } from "../Shell";
import { commit, dist, geoProblems, newIntersections, pt, reachable, type GeoState, type Obj } from "./model";

const INK = "var(--ink)";
const FAINT = "var(--faint)";
const ACCENT = "var(--accent)";

function drawObj(s: GeoState, o: Obj, stroke: string, dashed = false) {
  const a = pt(s, o.a), b = pt(s, o.b);
  const dash = dashed ? "5 4" : undefined;
  if (o.kind === "seg")
    return <line id={`obj-${o.id}`} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={stroke} strokeWidth={2} strokeDasharray={dash} />;
  return <circle id={`obj-${o.id}`} transform={translate(a.x, a.y)} r={dist(a, b)} fill="none" stroke={stroke} strokeWidth={1.5} strokeDasharray={dash} />;
}

function makeDraggable(mode: Mode): Draggable<GeoState> {
  return ({ state, d, draggedId }) => {
    const draftObj: Obj | null = state.draft
      ? { id: "draft", kind: state.draft.kind, a: state.draft.from, b: state.draft.to }
      : null;
    const previewPts = draftObj && mode === "lesson" ? newIntersections({ ...state, objs: [...state.objs, draftObj] }, draftObj) : [];
    return (
      <g>
        <rect width={620} height={460} fill="var(--canvas)" />
        {state.objs.map((o) => (
          <g id={`wrap-${o.id}`}>{drawObj(state, o, INK)}</g>
        ))}
        {draftObj && mode === "lesson" && <g id="draft">{drawObj(state, draftObj, ACCENT, true)}</g>}
        {state.draft && (
          <circle id="target-ring" transform={translate(pt(state, state.draft.to).x, pt(state, state.draft.to).y)} r={9} fill="none" stroke={ACCENT} strokeWidth={2} />
        )}
        {previewPts.map((p) => (
          <circle id={`prev-${p.id}`} transform={translate(p.x, p.y)} r={5} fill="none" stroke={ACCENT} strokeWidth={1.5} />
        ))}
        {state.points.map((p) => (
          <g id={`pt-${p.id}`} transform={translate(p.x, p.y)} dragologyZIndex={2}>
            <circle r={4.5} fill={INK} />
            <text x={8} y={-8} fontSize={15} fill={INK} style={{ userSelect: "none" }}>
              {p.label}
            </text>
          </g>
        ))}
        {/* One pen per point. Dragging a pen from P draws with the current tool from P. */}
        {state.points.map((p) => {
          const at = state.draft && state.draft.from === p.id ? pt(state, state.draft.to) : p;
          const dragging = draggedId === `pen-${p.id}`;
          return (
            <circle
              id={`pen-${p.id}`}
              transform={translate(at.x, at.y)}
              r={13}
              fill={dragging ? "var(--accent-soft)" : "transparent"}
              stroke={dragging ? ACCENT : FAINT}
              strokeWidth={dragging ? 1.5 : 0.8}
              style={{ cursor: "crosshair" }}
              dragologyZIndex={dragging ? "/1" : 3}
              dragologyOnDrag={() =>
                d.closest(reachable(state, p.id)).whenFar(state, { gap: 28 }).withFloating().onDrop(commit)
              }
            />
          );
        })}
      </g>
    );
  };
}

export const geometryDomain: Domain<GeoState> = {
  name: "geometry",
  blurb: (
    <>
      State: points, segments, circles. Moves: drag from a point to another point to draw a segment or a circle
      (Euclid's postulates 1 and 3). Intersections become new points. The grader reads the final state, not the
      drawing: it looks for a point at the required distances and the required segments.
    </>
  ),
  problems: geoProblems as Problem<GeoState>[],
  makeDraggable: (mode) => makeDraggable(mode),
  width: 620,
  height: 460,
  controls: (state, setState) => (
    <div className="seg" role="group" aria-label="Tool">
      {(["circle", "seg"] as const).map((t) => (
        <button key={t} className={state.tool === t ? "on" : ""} onClick={() => setState({ ...state, tool: t })}>
          {t === "circle" ? "Compass" : "Straightedge"}
        </button>
      ))}
    </div>
  ),
  modeNote: {
    lesson: "Lesson mode: while you drag, the circle or segment you'd draw and the points it would create are previewed.",
    test: "Test mode: no preview. You have to know where the circle will fall and which points it will make.",
  },
};
