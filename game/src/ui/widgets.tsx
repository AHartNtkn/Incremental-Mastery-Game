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
  const put = (unit: string, id: string, v: string | number) => commit({ kind: unit, args: [id, v] });
  return (
    <ol className="slots">
      {slots.map((x) => {
        const has = Object.prototype.hasOwnProperty.call(s.v, x.id);
        const isDir = directed && String(directed.args[0]) === x.id;
        return (
          <li key={x.id} className={`${has ? "filled" : open.has(x.id) ? "open" : "waiting"}${isDir ? " directed" : ""}`}>
            <span className="slabel">{x.label}</span>
            {has ? <span className="sval">{String(s.v[x.id])}</span> : !open.has(x.id) ? <span className="muted small">after the slots it needs</span> : x.options.length <= 12 ? (
              <span className="chips">{x.options.map((o) => <button key={String(o)} disabled={disabled} onClick={() => put(x.unit, x.id, o)}>{String(o)}</button>)}</span>
            ) : (
              <span className="row">
                <input id={`slot-${x.id}`} aria-label={x.label} value={typed[x.id] ?? ""} disabled={disabled} onChange={(e) => setTyped({ ...typed, [x.id]: e.target.value })}
                  onKeyDown={(e) => { if (e.key === "Enter") { const o = x.options.find((v) => String(v) === (typed[x.id] ?? "").trim()); if (o !== undefined) put(x.unit, x.id, o); } }} />
                <button disabled={disabled} onClick={() => { const o = x.options.find((v) => String(v) === (typed[x.id] ?? "").trim()); if (o !== undefined) put(x.unit, x.id, o); }}>Enter</button>
              </span>
            )}
          </li>
        );
      })}
    </ol>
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
