// Runs one item in one mode on the engine's Session. The mode changes only
// what happens after a commit (lesson: a wrong commit is refused with the
// reason; test: kept, one submission; guide: only the directed move).

import { useEffect, useMemo, useState } from "react";
import { Session, type Catalog, type Mode } from "../../../interfaces/src/engine/session";
import { scriptOf } from "../../../interfaces/src/engine/annotate";
import type { Item, LogEntry, Move, Verdict } from "../../../interfaces/src/engine/types";
import { Widget } from "./widgets";

export type RunResult = { verdict: Verdict; log: LogEntry[] };

export function ItemRunner(props: {
  catalog: Catalog<any>;
  item: Item<any>;
  mode: Mode;
  seed: number;
  widget?: string;
  show?: (s: any) => string;
  dev?: boolean;
  submitLabel?: string;
  onDone: (r: RunResult) => void;
}) {
  const { catalog, item, mode, seed } = props;
  const session = useMemo(() => new Session(catalog, item, mode, () => Date.now(), seed, 4000), [catalog, item, mode, seed]);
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
      if (!r.accepted) setMsg({ text: mode === "guide" ? "Not that one." : r.explanation ?? "Not that move.", tone: "bad" });
      else setMsg(null);
    } catch (e) {
      setMsg({ text: String((e as Error).message), tone: "bad" });
    }
    refresh();
  };

  const submit = () => {
    const v = session.submit();
    refresh();
    if (mode === "lesson" && !v.ok) {
      setMsg({ text: "Not quite yet. Have another look.", tone: "bad" });
      return;
    }
    props.onDone({ verdict: v, log: session.log });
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
  const directed = gv?.direction ? scriptOf(item, seed)[gv.step]?.move : undefined;
  const prompt = item.promptFor?.(seed) ?? item.prompt;
  const guideDone = !!session.guide?.done;
  // At most two lines of text: the prompt, and the guide's goal or (once shown) its direction.
  return (
    <div className="runner">
      <p className="prompt">{prompt}</p>
      {session.guide && !guideDone && <p className="guide">{gv?.direction ?? gv?.goal}</p>}
      <Widget session={session} commit={commit} disabled={!!session.submitted || guideDone} show={props.show} directed={directed} widget={props.widget} />
      {msg && <p className="say">{msg.text}</p>}
      <div className="actions">
        <button className="ghost" aria-label="Undo" title="Undo" onClick={() => { session.undo(); setMsg(null); refresh(); }} disabled={!session.kept || !!session.submitted || guideDone}>↶</button>
        {props.dev && !session.guide && <button className="ghost dev" onClick={devSolve}>solve</button>}
        <button className="primary" onClick={submit} disabled={!!session.guide && !guideDone}>{props.submitLabel ?? "Done"}</button>
      </div>
    </div>
  );
}
