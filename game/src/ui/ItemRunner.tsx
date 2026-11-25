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
      if (!r.accepted) setMsg({ text: r.explanation ?? "Not that move.", tone: "bad" });
      else if (mode === "lesson") setMsg(r.verdict.ok ? { text: "Good.", tone: "good" } : null);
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
      setMsg({ text: `Not yet: ${v.error ?? "the requirements aren't met."}`, tone: "bad" });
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
  return (
    <div className="runner">
      <p className="prompt">{prompt}</p>
      {session.guide && (
        <div className="guide">
          {gv?.why && <p className="why">{gv.why}</p>}
          {guideDone ? <p>That's the whole solution. Continue when you're ready.</p> : (
            <>
              <p>{gv?.goal ?? "Next step."}</p>
              {gv?.direction ? <p className="dir">{gv.direction}</p> : <p className="muted small">Try it; a hint appears shortly.</p>}
            </>
          )}
        </div>
      )}
      <Widget session={session} commit={commit} disabled={!!session.submitted || guideDone} show={props.show} directed={directed} widget={props.widget} />
      {msg && <p className={msg.tone === "bad" ? "fail" : msg.tone === "good" ? "pass" : ""}>{msg.text}</p>}
      <div className="row">
        <button onClick={() => { session.undo(); setMsg(null); refresh(); }} disabled={!session.kept || !!session.submitted || guideDone}>Undo</button>
        <button className="primary" onClick={submit} disabled={!!session.guide && !guideDone}>
          {session.guide ? "Continue" : props.submitLabel ?? "Submit"}
        </button>
        {props.dev && !session.guide && <button className="dev" onClick={devSolve}>dev: play solution</button>}
      </div>
    </div>
  );
}
