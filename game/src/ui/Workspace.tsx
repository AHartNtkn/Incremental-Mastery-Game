// One problem on its table, in a card over the town (interfaces/README.md "The interfaces"; the table is
// interfaces/src/library/table.tsx). Every drop is kept and timed, undo is free and gives no time back, and nothing is
// judged here: the card judges the table the player hands in with Done.
//
// Modes:
// - `free`: practice and scored problems. Done is offered once anything has been moved, since no problem starts solved;
//   it never depends on what is on the table, which would tell the player something about the answer.
// - `walk`: the worked example, or the solution after a miss, walked with the player's own hands (core/walk.ts). The
//   piece to drag and where it goes are marked, with the solution's line where it has one, and only that drop is kept.
//   Steps that use skills the player already has are left to them. Done is offered once every step is made.
// - `play`: a puzzle. Done is offered once the table is a solution.
//
// Where a component plays something out once its table is submitted (table.tsx `Kind.submitted`), Done shows that first
// and "Next" goes on. The table handed in is the one the player left.

import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from "react";
import { DraggableRenderer } from "dragology";
import { playedOut, skillOfLast, type SolutionDrop } from "../../../interfaces/src/library/problems";
import { CANVAS, FONT, layout, tableDraggable, type Kinds, type Rect, type Table } from "../../../interfaces/src/library/table";
import type { TimedDrop } from "../core/pace";
import { showStretch, spelledOut, stepTo, type Place } from "../core/walk";

/** Milliseconds each table of what plays out is shown, as in the maker's view (interfaces/src/library/view.tsx). */
const FRAME = 110;

/** What a run hands on: the table it ended with, and each drop it made with its time (undone ones included). */
export type Run = { end: Table; drops: TimedDrop[] };

export function Workspace(props: {
  kinds: Kinds;
  start: Table;
  mode: "free" | "walk" | "play";
  /** Walk mode: the solution's drops, and the skill the problem is for. */
  walk?: { steps: SolutionDrop[]; skill: string };
  /** Play mode: whether a table is a solution. */
  solved?: (t: Table) => boolean;
  submitLabel?: string;
  /** Practice only: reopen the worked example. Never passed to a scored problem (interfaces/README.md "The
   *  example uses the same tools"). */
  onLookBack?: () => void;
  /** The table was submitted and is playing something out (true), or that is over (false). */
  onPlaying?: (on: boolean) => void;
  onDone: (r: Run) => void;
}) {
  const { kinds, mode, walk } = props;
  const drawing = useMemo(() => tableDraggable(kinds), [kinds]);
  const [history, setHistory] = useState<Place[]>([{ t: props.start, at: 0, shown: 0 }]);
  const place = history[history.length - 1], now = place.t;
  const [refused, setRefused] = useState(0); // bumped to redraw the table as it was, after a refused drop
  const [msg, setMsg] = useState<string | null>(null);
  const drops = useRef<TimedDrop[]>([]);
  const last = useRef(Date.now());
  useEffect(() => { last.current = Date.now(); }, []);

  // once submitted: what plays out, and how far it has come
  const [played, setPlayed] = useState<{ frames: Table[]; at: number }>();
  useEffect(() => {
    if (!played || played.at + 1 >= played.frames.length) return;
    const timer = setTimeout(() => setPlayed({ ...played, at: played.at + 1 }), FRAME);
    return () => clearTimeout(timer);
  }, [played]);
  const finish = () => {
    props.onPlaying?.(false);
    props.onDone({ end: now, drops: drops.current });
  };
  const submit = () => {
    const frames = playedOut(kinds, now);
    if (!frames.length) return finish();
    setMsg(null);
    props.onPlaying?.(true);
    setPlayed({ frames, at: 0 });
  };

  const step = walk?.steps[place.at];
  const told = !!walk && spelledOut(walk.steps, walk.skill, place);
  const walked = !!walk && !step;

  const onDrop = (t: Table) => {
    if (t === now || played) return;
    const at = Date.now();
    drops.current.push({ skill: skillOfLast(t), ms: at - last.current });
    last.current = at;
    const next = walk ? stepTo(walk.steps, walk.skill, place, t) : { ...place, t };
    if (!next) {
      setMsg(walked ? "That's all of it." : "Not that one.");
      setRefused((x) => x + 1);
      return;
    }
    setMsg(null);
    setHistory((h) => [...h, next]);
  };
  const undo = () => { setHistory((h) => h.slice(0, -1)); setMsg(null); };
  const offered = mode === "walk" ? walked : mode === "play" ? !!props.solved?.(now) : history.length > 1;
  const line = walked ? "That's it." : told ? step!.move.say : "You know how to do this part.";
  const view = useMemo(() => viewOf(kinds, props.start), [kinds, props.start]);
  const fit = useFit(view);
  return (
    <div className="runner">
      {mode === "walk" && (
        <p className="guide">
          {line ?? " "}
          {!walked && !told && <> <button className="ghost" onClick={() => { setHistory((h) => [...h, showStretch(walk!.steps, walk!.skill, place)]); setMsg(null); }}>Show me</button></>}
        </p>)}
      <div className="canvas" ref={fit.box}>
        <div className="view" style={{ width: view.w * fit.k, height: view.h * fit.k }}>
          <div className="table" ref={fit.table} style={{ width: CANVAS.w, height: CANVAS.h, transform: `scale(${fit.k}) translate(${-view.x}px, ${-view.y}px)`, fontFamily: FONT }}>
            <DraggableRenderer key={refused} draggable={drawing} state={played ? played.frames[played.at] : now} onDropState={onDrop} width={CANVAS.w} height={CANVAS.h} />
            {told && <Pointer key={`${place.at}/${refused}`} kinds={kinds} step={step!} root={fit.table} />}
          </div>
        </div>
      </div>
      {msg && <p className="say">{msg}</p>}
      <div className="actions">
        {history.length > 1 && !played && <button className="ghost" aria-label="Undo" title="Undo" onClick={undo}>↶</button>}
        {props.onLookBack && !played && <button className="ghost" onClick={props.onLookBack}>See the example</button>}
        {played ? <button className="primary" onClick={finish}>Next</button>
          : <button className="primary" onClick={submit} disabled={!offered}>{props.submitLabel ?? "Done"}</button>}
      </div>
    </div>
  );
}

/** Room left around components that fill only part of the table, for a piece carried past their edge. */
const MARGIN = 32;

/** The part of the table the player needs to see: all of it where it has a bench or tools, else its components, whose
 *  size doesn't change with how far the work has come (table.tsx `size`). */
function viewOf(kinds: Kinds, t: Table): Rect {
  const lay = layout(kinds, t);
  const at = t.parts.flatMap((p) => (lay.frames[p.id] ? [{ ...lay.frames[p.id], ...kinds[p.kind].size(p.s) }] : []));
  if (lay.bench || !at.length) return { x: 0, y: 0, ...CANVAS };
  const x = Math.max(0, Math.min(...at.map((r) => r.x)) - MARGIN), y = Math.max(0, Math.min(...at.map((r) => r.y)) - MARGIN);
  const right = Math.min(CANVAS.w, Math.max(...at.map((r) => r.x + r.w)) + MARGIN), bottom = Math.min(CANVAS.h, Math.max(...at.map((r) => r.y + r.h)) + MARGIN);
  return { x, y, w: right - x, h: bottom - y };
}

/** The scale at which this part of the table fits its card on this screen, full size at most. */
function useFit(view: Rect) {
  const box = useRef<HTMLDivElement>(null), table = useRef<HTMLDivElement>(null);
  const [k, setK] = useState(1);
  const measure = useCallback(() => {
    const el = box.current, card = el?.closest<HTMLElement>(".card"), veil = card?.parentElement;
    if (!el || !card || !veil || !el.clientWidth) return; // not on screen
    const pad = getComputedStyle(veil), around = card.scrollHeight - el.offsetHeight;
    const tall = veil.clientHeight - parseFloat(pad.paddingTop) - parseFloat(pad.paddingBottom) - around;
    setK(Math.max(0, Math.min(1, el.clientWidth / view.w, tall / view.h)));
  }, [view]);
  // the lines around the table come and go, so it is measured again whenever anything is drawn
  useLayoutEffect(measure);
  useLayoutEffect(() => {
    const seen = new ResizeObserver(measure);
    const veil = box.current?.closest(".card")?.parentElement;
    if (veil) seen.observe(veil);
    return () => seen.disconnect();
  }, [measure]);
  return { box, table, k };
}

/** The mark on the piece the walk's next drop drags, and on the place it goes. A carried piece goes to its drop's
 *  zone. A piece that slides goes to where the table after the drop draws it, which is read off that drawing. */
function Pointer({ kinds, step, root }: { kinds: Kinds; step: SolutionDrop; root: React.RefObject<HTMLDivElement | null> }) {
  const { zone, piece, to } = step.drop;
  const after = useRef<HTMLDivElement>(null);
  const drawing = useMemo(() => tableDraggable(kinds), [kinds]);
  const [goal, setGoal] = useState<Rect | undefined>(zone);
  useEffect(() => {
    const el = root.current?.querySelector(`[id="${CSS.escape(piece)}"]`);
    el?.classList.add("hint");
    return () => el?.classList.remove("hint");
  }, [piece, root]);
  useLayoutEffect(() => {
    if (zone || !after.current) return;
    const box = after.current.getBoundingClientRect(), el = after.current.querySelector(`[id="${CSS.escape(piece)}"]`);
    if (!el || !box.width) return;
    const r = el.getBoundingClientRect(), k = box.width / CANVAS.w;
    setGoal({ x: (r.left - box.left) / k, y: (r.top - box.top) / k, w: r.width / k, h: r.height / k });
  }, [zone, piece]);
  return (
    <>
      {!zone && <div className="after" ref={after} aria-hidden="true"><DraggableRenderer draggable={drawing} state={to} width={CANVAS.w} height={CANVAS.h} /></div>}
      {goal && <div className="goal" style={{ left: goal.x, top: goal.y, width: goal.w, height: goal.h }} />}
    </>
  );
}
