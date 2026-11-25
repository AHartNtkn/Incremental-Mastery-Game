// Views on item states. A view only shows the state and turns gestures into
// the engine's moves; it computes nothing that is a skill step (decisions.md
// 2026-11-24). Unknown widgets fall back to a generic view: the item's text
// rendering plus the engine's offered moves as buttons.

import { DraggableRenderer, inOrder, param, translate, type Draggable } from "dragology";
import { useMemo, useState } from "react";
import type { Move } from "../../../interfaces/src/engine/types";
import type { Session } from "../../../interfaces/src/engine/session";
import { openSlots, plan, type G4State } from "../../../interfaces/src/grade4/kit";

export type WidgetProps = {
  session: Session<any>;
  commit: (m: Move) => void;
  disabled: boolean;
  show?: (s: any) => string;
  /** The move the guide is directing, if its direction is showing. */
  directed?: Move;
};

function NumberWidget({ session, commit, disabled }: WidgetProps) {
  const s = session.state as { widget: string; q: string; value: number | string | null };
  const free = s.widget === "text";
  const [text, setText] = useState("");
  const kind = session.catalog.visible(session.item.palette)[0]?.kind;
  const go = () => {
    if ((!free && !/^-?\d+$/.test(text.trim())) || !text.trim() || !kind) return;
    commit({ kind, args: [free ? text.trim() : Number(text.trim())] });
    setText("");
  };
  return (
    <div className="numw">
      {free ? (
        <p className="numa">Your answer: <span className={s.value === null ? "blank" : "val"}>{s.value ?? "none yet"}</span></p>
      ) : (
        <div className="numq">
          {s.q} = <span className={s.value === null ? "blank" : "val"}>{s.value ?? "?"}</span>
        </div>
      )}
      <div className="row">
        <input aria-label="Answer" inputMode={free ? "text" : "numeric"} className={free ? "wide" : ""} value={text} disabled={disabled} autoFocus onChange={(e) => setText(e.target.value)} onKeyDown={(e) => e.key === "Enter" && go()} />
        <button disabled={disabled || !text.trim()} onClick={go}>Enter</button>
      </div>
    </div>
  );
}

type RectView = { w: number; h: number; max: number };
const U = 26, OX = 16, OY = 16;

function RectWidget({ session, commit, disabled }: WidgetProps) {
  const s = session.state as RectView;
  const kind = session.catalog.visible(session.item.palette)[0]?.kind;
  const draggable = useMemo<Draggable<RectView>>(
    () => ({ state, d }) => (
      <g transform={translate(OX, OY)}>
        <rect width={state.max * U} height={state.max * U} fill="var(--canvas)" />
        {Array.from({ length: state.max + 1 }, (_, i) => (
          <g id={`grid-${i}`}>
            <line x1={i * U} y1={0} x2={i * U} y2={state.max * U} stroke="var(--grid)" />
            <line x1={0} y1={i * U} x2={state.max * U} y2={i * U} stroke="var(--grid)" />
          </g>
        ))}
        <rect id="rect" width={state.w * U} height={state.h * U} fill="var(--accent-soft)" stroke="var(--accent)" strokeWidth={2.5} />
        <circle
          id="corner"
          transform={translate(state.w * U, state.h * U)}
          r={11}
          fill="var(--accent)"
          style={{ cursor: disabled ? "default" : "nwse-resize" }}
          dragologyOnDrag={disabled ? undefined : () =>
            d.vary(state, [param("w"), param("h")], { constraint: (x) => [...inOrder([1, x.w, x.max]), ...inOrder([1, x.h, x.max])] }).onDrop((x) => ({ ...x, w: Math.round(x.w), h: Math.round(x.h) }))
          }
        />
      </g>
    ),
    [disabled],
  );
  return (
    <div className="canvas">
      <DraggableRenderer
        key={`${s.w}x${s.h}-${session.kept}`}
        draggable={draggable}
        state={{ w: s.w, h: s.h, max: s.max }}
        onDropState={(x) => {
          const w = Math.round(x.w), h = Math.round(x.h);
          if (kind && (w !== s.w || h !== s.h)) commit({ kind, args: [w, h] });
        }}
        width={s.max * U + 2 * OX}
        height={s.max * U + 2 * OY}
      />
    </div>
  );
}

function GenericWidget({ session, commit, disabled, show, directed }: WidgetProps) {
  const offers = session.offers().slice(0, 60);
  const describe = (m: Move) => {
    try {
      return session.catalog.spec(m.kind).describe(session.state, m);
    } catch {
      return `${m.kind}(${m.args.join(", ")})`;
    }
  };
  return (
    <div className="generic">
      <pre className="show">{show ? show(session.state) : JSON.stringify(session.state, null, 1).slice(0, 1200)}</pre>
      <div className="offers">
        {offers.map((m, i) => (
          <button key={i} disabled={disabled} className={directed && directed.kind === m.kind && directed.args.join() === m.args.join() ? "directed" : ""} onClick={() => commit(m)}>
            {describe(m)}
          </button>
        ))}
        {!offers.length && <p className="muted">This item has no offered moves to list.</p>}
      </div>
    </div>
  );
}

/** The 4th-grade slot kit: a worksheet of the task's slots in layout order. A slot opens once the
 *  slots it reads are filled; the player picks or types its value. The view never fills a slot. */
function SlotWidget({ session, commit, disabled, directed }: WidgetProps) {
  const s = session.state as G4State;
  const slots = plan(s);
  const open = new Set(openSlots(s).map((x) => x.id));
  const [typed, setTyped] = useState<Record<string, string>>({});
  const [note, setNote] = useState<string | null>(null);
  const put = (unit: string, id: string, v: string | number) => { setNote(null); commit({ kind: unit, args: [id, v] }); };
  // Numeric slots are typed, so the offered values aren't shown as a menu to guess from.
  const enter = (x: { unit: string; id: string; options: (string | number)[] }) => {
    const t = (typed[x.id] ?? "").trim().replace(/,/g, "");
    const o = x.options.find((v) => String(v).replace(/,/g, "") === t);
    if (o !== undefined) put(x.unit, x.id, o);
    else if (t) setNote(`${t} can't be entered in that slot.`);
  };
  const openId = openSlots(s)[0]?.id;
  return (
    <>
    {s.widget === "protractor" && <Protractor g={s.g} value={s.v.ans} disabled={disabled || openId !== "ans"} onPick={(d) => put(slots[0].unit, "ans", d)} />}
    {note && <p className="fail small">{note}</p>}
    <ol className="slots">
      {slots.map((x) => {
        const has = Object.prototype.hasOwnProperty.call(s.v, x.id);
        const isDir = directed && String(directed.args[0]) === x.id;
        return (
          <li key={x.id} className={`${has ? "filled" : open.has(x.id) ? "open" : "waiting"}${isDir ? " directed" : ""}`}>
            <span className="slabel">{x.label}</span>
            {has ? <span className="sval">{String(s.v[x.id])}</span> : !open.has(x.id) ? <span className="muted small">after the slots it needs</span> : x.options.some((o) => !/^-?\d+$/.test(String(o))) && x.options.length <= 12 ? (
              <span className="chips">{x.options.map((o) => <button key={String(o)} disabled={disabled} onClick={() => put(x.unit, x.id, o)}>{String(o)}</button>)}</span>
            ) : (
              <span className="row">
                <input id={`slot-${x.id}`} aria-label={x.label} value={typed[x.id] ?? ""} disabled={disabled} onChange={(e) => setTyped({ ...typed, [x.id]: e.target.value })}
                  onKeyDown={(e) => { if (e.key === "Enter") { enter(x); } }} />
                <button disabled={disabled} onClick={() => enter(x)}>Enter</button>
              </span>
            )}
          </li>
        );
      })}
    </ol>
    </>
  );
}

/** The angle, and a protractor the player places: drag its body to move it, drag the round
 *  handle to turn it. Centring it, lining it up and choosing the scale are the player's work
 *  (the guide names them), so the view never does them. Two scales, as on a real protractor.
 *  Drawing: click where the second ray should point (5-degree steps). */
function Protractor({ g, value, disabled, onPick }: { g: Record<string, any>; value: unknown; disabled: boolean; onPick: (deg: number) => void }) {
  const W = 420, H = 380, R = 130, vx = 210, vy = 210, rot = Number(g.rot ?? 0);
  const [pose, setPose] = useState({ x: 110, y: 330, a: 0 });
  const [drag, setDrag] = useState<null | { kind: "move" | "turn"; dx: number; dy: number; sx: number; sy: number; moved: boolean }>(null);
  const ray = (deg: number, r: number) => {
    const t = ((rot + deg) * Math.PI) / 180;
    return [vx + r * Math.cos(t), vy - r * Math.sin(t)] as const;
  };
  const second = g.op === "measure" ? Number(g.deg) : value !== undefined ? Number(value) : null;
  const toSvg = (e: React.PointerEvent | React.MouseEvent, el: SVGSVGElement) => {
    const b = el.getBoundingClientRect();
    return [((e.clientX - b.left) / b.width) * W, ((e.clientY - b.top) / b.height) * H] as const;
  };
  const onDown = (kind: "move" | "turn") => (e: React.PointerEvent) => {
    e.stopPropagation();
    const svg = (e.currentTarget as SVGElement).ownerSVGElement!;
    const [x, y] = toSvg(e, svg);
    svg.setPointerCapture(e.pointerId);
    setDrag({ kind, dx: x - pose.x, dy: y - pose.y, sx: x, sy: y, moved: false });
  };
  const onMove = (e: React.PointerEvent<SVGSVGElement>) => {
    if (!drag) return;
    const [x, y] = toSvg(e, e.currentTarget);
    if (!drag.moved && Math.hypot(x - drag.sx, y - drag.sy) > 3) setDrag({ ...drag, moved: true });
    if (drag.kind === "move") setPose({ ...pose, x: x - drag.dx, y: y - drag.dy });
    else setPose({ ...pose, a: Math.round((Math.atan2(pose.y - y, x - pose.x) * 180) / Math.PI) });
  };
  const pickAt = (x: number, y: number) => {
    if (disabled || g.op !== "draw") return;
    let d = (Math.atan2(vy - y, x - vx) * 180) / Math.PI - rot;
    d = ((d % 360) + 360) % 360;
    const snapped = Math.round(d / 5) * 5;
    if (snapped >= 5 && snapped <= 175) onPick(snapped);
  };
  const pick = (e: React.MouseEvent<SVGSVGElement>) => {
    if (drag) return;
    pickAt(...toSvg(e, e.currentTarget));
  };
  const onUp = (e: React.PointerEvent<SVGSVGElement>) => {
    // A press on the protractor that didn't move it is a click through it.
    if (drag && !drag.moved && drag.kind === "move") pickAt(...toSvg(e, e.currentTarget));
    setTimeout(() => setDrag(null));
  };
  const P = (deg: number, r: number) => [r * Math.cos((deg * Math.PI) / 180), -r * Math.sin((deg * Math.PI) / 180)] as const;
  const [hx, hy] = P(0, R + 16);
  return (
    <div className="protwrap">
      <svg className="protractor" viewBox={`0 0 ${W} ${H}`} width={W} onPointerMove={onMove} onPointerUp={onUp} onClick={pick} role="img" aria-label="An angle and a protractor you can move and turn">
        <rect width={W} height={H} fill="var(--canvas)" rx="10" />
        <line x1={vx} y1={vy} x2={ray(0, 175)[0]} y2={ray(0, 175)[1]} stroke="var(--ink)" strokeWidth="2.5" />
        {second !== null && <line x1={vx} y1={vy} x2={ray(second, 175)[0]} y2={ray(second, 175)[1]} stroke="var(--gold)" strokeWidth="3" />}
        <circle cx={vx} cy={vy} r="3.5" fill="var(--ink)" />
        <g transform={`translate(${pose.x} ${pose.y}) rotate(${-pose.a})`} className="prot">
          <path d={`M${R} 0 A${R} ${R} 0 0 0 ${-R} 0 Z`} fill="var(--accent-soft)" stroke="var(--accent)" onPointerDown={onDown("move")} style={{ cursor: "move" }} />
          {Array.from({ length: 181 }, (_, t) => {
            const [x1, y1] = P(t, R), [x2, y2] = P(t, R - (t % 10 === 0 ? 12 : t % 5 === 0 ? 8 : 4));
            const [ox, oy] = P(t, R - 21), [ix, iy] = P(t, R - 36);
            return (
              <g key={t} pointerEvents="none">
                <line x1={x1} y1={y1} x2={x2} y2={y2} stroke="var(--ink)" strokeWidth={t % 10 === 0 ? 1.3 : t % 5 === 0 ? 0.8 : 0.45} />
                {t % 10 === 0 && <text x={ox} y={oy + 3.5} fontSize="9" textAnchor="middle" fill="var(--ink)">{t}</text>}
                {t % 10 === 0 && <text x={ix} y={iy + 3.5} fontSize="8" textAnchor="middle" fill="var(--muted)">{180 - t}</text>}
              </g>
            );
          })}
          <line x1={-R} y1={0} x2={R} y2={0} stroke="var(--accent)" pointerEvents="none" />
          <circle r="3" fill="var(--accent)" pointerEvents="none" />
          <circle cx={hx} cy={hy} r="9" fill="var(--accent)" onPointerDown={onDown("turn")} style={{ cursor: "grab" }} />
        </g>
      </svg>
      <p className="muted small">Drag the protractor to move it; drag the round handle to turn it.{g.op === "draw" ? " Click where the new ray should point." : ""}</p>
    </div>
  );
}

const WIDGETS: Record<string, (p: WidgetProps) => React.JSX.Element> = { number: NumberWidget, text: NumberWidget, rect: RectWidget };

export function Widget(p: WidgetProps & { widget?: string }) {
  // The state's own widget tag wins (a placeholder item declares "text" whatever the DAG's format).
  const st = p.session.state as { widget?: string; g?: unknown; v?: unknown };
  if (st && typeof st === "object" && st.g && st.v) return <SlotWidget {...p} />;
  const W = WIDGETS[st?.widget ?? ""] || (p.widget && WIDGETS[p.widget]) || GenericWidget;
  return <W {...p} />;
}
