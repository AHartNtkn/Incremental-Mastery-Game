// One problem on its library component, in a card over the town (interfaces/README.md "The interfaces").
// The component is drawn and dragged by its own drawing (dragology); every drop adds one record, counted toward a skill only when it works that skill's pieces
// (interfaces/src/library/framework.ts). Undo is free and gives no time back. Nothing is judged here: the card
// judges the end state the player hands in with Done (interfaces/src/library/item.ts judge).
//
// Modes:
// - `free`: any drop is kept (practice and scored problems). Done is offered once the component holds an answer.
// - `walk`: the worked example, or the intended solution after a miss, walked with the player's own hands
//   (interfaces/README.md "The example uses the same tools", "After a failed problem"). Each drop of the walk made
//   in the item's own component is spelled out by its worked step's reason, and only that drop is kept; drops
//   inside a contained skill's component are the player's own, kept without instructions. Each step appears as
//   soon as the one before is done, and the piece its drop drags is marked (framework.ts `draggedPiece`). Done is
//   offered once every step is.
// - `play`: a puzzle. Any drop is kept, and Done is offered once the state is a solution.

import { useEffect, useMemo, useRef, useState } from "react";
import { DraggableRenderer } from "dragology";
import { allMoves, draggedPiece, type AnyDef, type ComponentState } from "../../../interfaces/src/library/framework";
import { dropped, instructed, sameAct, skillOf, type Library, type SkillItem, type WalkDrop } from "../../../interfaces/src/library/item";
import type { TimedDrop } from "../core/pace";

/** What a run hands on: its end state, and each drop it made with its time (undone ones included). */
export type Run = { end: ComponentState; drops: TimedDrop[] };

type Walk = { item: SkillItem; drops: WalkDrop[] };

export function Workspace(props: {
  def: AnyDef;
  lib: Library;
  start: ComponentState;
  mode: "free" | "walk" | "play";
  /** The walk's drops, in walk mode. */
  walk?: Walk;
  /** Play mode: whether a state is a solution. */
  solved?: (s: ComponentState) => boolean;
  submitLabel?: string;
  /** Practice only: reopen the worked example. Never passed to a scored problem (interfaces/README.md "The
   *  example uses the same tools"). */
  onLookBack?: () => void;
  onDone: (r: Run) => void;
}) {
  const { def, lib, mode, walk } = props;
  // each kept drop's state, and the walk's place after it: how many of the walk's drops are done
  const [history, setHistory] = useState<{ s: ComponentState; at: number }[]>([{ s: props.start, at: 0 }]);
  const { s: state, at } = history[history.length - 1];
  const [shown, setShown] = useState(0); // bumped to redraw the component as it was, after a refused drop
  const [msg, setMsg] = useState<string | null>(null);
  const drops = useRef<TimedDrop[]>([]);
  const last = useRef(Date.now());
  useEffect(() => { last.current = Date.now(); }, []);

  // the next drop the walk spells out, once the player can make it: the next instructed drop, once it is among
  // the drops the state offers (the contained work before it is the player's, without instructions)
  const next = useMemo(() => {
    if (!walk) return undefined;
    const i = walk.drops.findIndex((d, k) => k >= at && instructed(walk.item, d.record));
    if (i < 0) return undefined;
    const d = walk.drops[i];
    const to = allMoves(def, state, lib).find((x) => { const r = dropped(state, x); return !!r && sameAct(r.record, d.record.record) && sameChain(r.chain, d.record.chain); });
    return { i, d, offered: !!to, piece: to && draggedPiece(def, state, to, lib) };
  }, [walk, at, state, def, lib]);
  // mark the piece the next spelled-out drop drags. A piece drawn inside a contained component carries the
  // call places on its way down in its drawn id (dragology `embed`), so it is the element whose id ends with the
  // piece's id and names each of those places.
  const canvas = useRef<HTMLDivElement>(null);
  const piece = next?.piece;
  useEffect(() => {
    const root = canvas.current;
    if (!root || !piece) return;
    const el = [...root.querySelectorAll<SVGElement>("[id]")].find((e) =>
      piece.at.length === 0 ? e.id === piece.id : e.id.endsWith(piece.id) && piece.at.every((a) => e.id.includes(a)));
    el?.classList.add("hint");
    return () => el?.classList.remove("hint");
  }, [piece?.id, piece?.at.join("/"), state, shown]);
  const walkDone = !!walk && !next && def.result(state) !== undefined;

  const onDrop = (after: ComponentState) => {
    const rec = dropped(state, after);
    let place = at;
    if (mode === "walk" && walk) {
      // the spelled-out drop moves the walk on; a drop inside a contained component is the player's own
      const directed = !!rec && !!next && sameAct(rec.record, next.d.record.record) && sameChain(rec.chain, next.d.record.chain);
      if (directed) place = next!.i + 1;
      else if (!rec || instructed(walk.item, rec)) { setMsg("Not that one."); setShown((x) => x + 1); return; }
    }
    const now = Date.now();
    drops.current.push({ skill: rec ? skillOf(rec) : def.skill, ms: now - last.current });
    last.current = now;
    setMsg(null);
    setHistory((h) => [...h, { s: after, at: place }]);
  };
  const undo = () => {
    if (history.length < 2) return;
    setHistory(history.slice(0, -1));
    setMsg(null);
  };
  const offered = mode === "walk" ? walkDone : mode === "play" ? !!props.solved?.(state) : def.result(state) !== undefined;
  const w = def.size?.w ?? 900, h = def.size?.h ?? 600;
  const line = mode !== "walk" ? undefined
    : walkDone ? "That's it." : next?.offered ? (next.d.reason ?? "Put the answer in its place.") : undefined;
  return (
    <div className="runner">
      {mode === "walk" && <p className="guide">{line ?? " "}</p>}
      <div className="canvas" ref={canvas} style={{ width: w, height: h }}>
        <DraggableRenderer key={shown} draggable={def.draggable} state={state} onDropState={onDrop} width={w} height={h} />
      </div>
      {msg && <p className="say">{msg}</p>}
      <div className="actions">
        {history.length > 1 && <button className="ghost" aria-label="Undo" title="Undo" onClick={undo}>↶</button>}
        {props.onLookBack && <button className="ghost" onClick={props.onLookBack}>See the example</button>}
        <button className="primary" onClick={() => props.onDone({ end: state, drops: drops.current })} disabled={!offered}>{props.submitLabel ?? "Done"}</button>
      </div>
    </div>
  );
}

const sameChain = (a: string[], b: string[]) => a.length === b.length && a.every((x, i) => x === b[i]);
