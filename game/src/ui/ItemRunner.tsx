// Runs one item in one mode on the engine's Session. Every move is kept and
// undo is free; the modes differ in what ends the item (lesson and test: one
// submission; guide: only the directed move; play: Done until solved). A
// practice item may offer a look back at the worked example (onLookBack).
// The guide shows each step's goal with its direction. When a positive guide
// delay holds the direction back, a bar counts down to it, so its arrival is
// never a surprise.

import { useEffect, useMemo, useRef, useState } from "react";
import { Session, type Catalog, type Mode } from "../../../interfaces/src/engine/session";
import { scriptOf } from "../../../interfaces/src/engine/annotate";
import type { Item, LogEntry, Move, ScriptStep, Verdict } from "../../../interfaces/src/engine/types";
import { Widget } from "./widgets";
import type { Instrument } from "../../../interfaces/src/render/ItemView";

/** `state` and `moves` are the final state and the kept commits, which a puzzle's metrics read. */
export type RunResult = { verdict: Verdict; log: LogEntry[]; state?: unknown; moves?: Move[] };

export function ItemRunner(props: {
  catalog: Catalog<any>;
  item: Item<any>;
  mode: Mode;
  seed: number;
  widget?: string;
  instrument?: Instrument;
  show?: (s: any) => string;
  dev?: boolean;
  submitLabel?: string;
  /** How long the guide holds back each step's direction (note 25 C6b). The game passes 0. */
  guideDelayMs?: number;
  /** A guided correction: the player's sound commits restored and the script from there (note 25 C5). */
  resume?: { restore: Move[]; script: ScriptStep[] };
  /** Practice only: show the worked example again (the project lead, 2026-12-02 03:01). Never passed to a scored item,
   *  which note 42 Q2 requires unaided. */
  onLookBack?: () => void;
  onDone: (r: RunResult) => void;
}) {
  const { catalog, item, mode, seed } = props;
  const delay = props.guideDelayMs ?? 0;
  const session = useMemo(() => new Session(catalog, item, mode, () => Date.now(), seed, delay, props.resume), [catalog, item, mode, seed, delay, props.resume]);
  const [, bump] = useState(0);
  const [msg, setMsg] = useState<{ text: string; tone?: "good" | "bad" } | null>(null);
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const h = setInterval(() => setNow(Date.now()), 300);
    return () => clearInterval(h);
  }, []);
  const refresh = () => bump((x) => x + 1);

  const commit = (m: Move) => {
    try {
      const r = session.commit(m);
      if (!r.accepted) setMsg({ text: mode === "guide" && r.verdict.error !== "closed" ? "Not that one." : r.explanation ?? "Not that move.", tone: "bad" });
      else setMsg(null);
    } catch (e) {
      setMsg({ text: String((e as Error).message), tone: "bad" });
    }
    refresh();
  };

  const submit = () => {
    // An item the session has already ended (its bound on refused commits reached, in a lesson or a guided
    // walk) is over: Done hands its failed verdict on (session review 1; note 110 review 6).
    const ended = !!session.submitted;
    const v = session.submit();
    refresh();
    if (mode === "play" && !v.ok && !ended) {
      setMsg({ text: v.error ?? "Not solved yet.", tone: "bad" });
      return;
    }
    props.onDone({ verdict: v, log: session.log, state: session.state, moves: session.moves });
  };

  const devSolve = () => {
    for (const st of scriptOf(item, seed)) {
      try {
        session.commit(st.move);
      } catch {
        /* skip */
      }
    }
    refresh();
  };

  const gv = session.guide?.view(now);
  // the guide's own script: a correction's starts where the restored attempt left off
  const directed = gv?.direction ? session.guide?.script[gv.step]?.move : undefined;
  const prompt = item.promptFor?.(seed) ?? item.prompt;
  const guideDone = !!session.guide?.done;
  // The goal is left out when it only repeats the prompt (at most two lines of text).
  const goal = gv?.goal && gv.goal.trim() !== prompt.trim() ? gv.goal : undefined;
  // When the current step began, for the countdown to its direction.
  const onset = useRef<{ step: number; t: number }>({ step: -1, t: 0 });
  if (gv && onset.current.step !== gv.step) onset.current = { step: gv.step, t: now };
  const waiting = delay > 0 && gv && !gv.direction && !guideDone && !!session.guide?.script[gv.step]?.instructional;
  const hintLeft = waiting ? Math.max(0, onset.current.t + delay - now) : 0;
  // At most two lines of text: the prompt, and the guide's goal or (once shown) its direction.
  return (
    <div className="runner">
      <p className="prompt">{prompt}</p>
      {session.guide && !guideDone && (
        <p className="guide">{goal && <span className="goal">{goal}</span>}{goal && gv?.direction ? " " : ""}{gv?.direction}</p>
      )}
      {waiting && <div className="hint"><i><b style={{ width: `${100 * (1 - hintLeft / delay)}%` }} /></i>Hint in {Math.ceil(hintLeft / 1000)}s</div>}
      <Widget session={session} commit={commit} disabled={!!session.submitted || guideDone} show={props.show} directed={directed} widget={props.widget} instrument={props.instrument} />
      {msg && <p className="say">{msg.text}</p>}
      <div className="actions">
        {session.canUndo() && <button className="ghost" aria-label="Undo" title="Undo" onClick={() => { session.undo(); setMsg(null); refresh(); }}>↶</button>}
        {session.closed && <span className="budget">{session.closed}</span>}
        {props.onLookBack && !session.submitted && <button className="ghost" onClick={props.onLookBack}>See the example</button>}
        {props.dev && !session.guide && <button className="ghost dev" onClick={devSolve}>solve</button>}
        <button className="primary" onClick={submit} disabled={!session.doneOffered() && !session.submitted}>{props.submitLabel ?? "Done"}</button>
      </div>
    </div>
  );
}
