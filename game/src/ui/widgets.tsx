// Views on item states. A view only shows the state and turns gestures into
// the engine's moves; it computes nothing that is a skill step (decisions.md
// 2026-11-24). Unknown widgets fall back to a generic view: the item's text
// rendering plus the engine's offered moves as buttons.

import { DraggableRenderer, inOrder, param, translate, type Draggable } from "dragology";
import { useMemo, useState } from "react";
import type { Move } from "../../../interfaces/src/engine/types";
import type { Session } from "../../../interfaces/src/engine/session";
import { ItemView, type Instrument } from "../../../interfaces/src/render/ItemView";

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


const WIDGETS: Record<string, (p: WidgetProps) => React.JSX.Element> = { number: NumberWidget, text: NumberWidget, rect: RectWidget };

export function Widget(p: WidgetProps & { widget?: string; instrument?: Instrument }) {
  // a compiled item draws with the interfaces' own renderer (drag and drop on its layout)
  if (p.instrument) return <ItemView session={p.session} instrument={p.instrument} commit={p.commit} disabled={p.disabled} />;
  // The state's own widget tag wins (a placeholder item declares "text" whatever the DAG's format).
  const st = p.session.state as { widget?: string; g?: unknown; v?: unknown };
  const W = WIDGETS[st?.widget ?? ""] || (p.widget && WIDGETS[p.widget]) || GenericWidget;
  return <W {...p} />;
}
