import { DraggableRenderer, type Draggable } from "dragology";
import { useMemo, useState, type ReactNode } from "react";
import type { Mode, Move, Verdict } from "./common";

export type Problem<S> = {
  key: string;
  title: string;
  prompt: string;
  start: () => S;
  grade: (s: S) => Verdict;
  /** Optional facts about the problem shown under it (e.g. guess rate). */
  facts?: string[];
};

export type Domain<S extends { log: Move[] }> = {
  name: string;
  blurb: ReactNode;
  problems: Problem<S>[];
  makeDraggable: (mode: Mode, problem: Problem<S>) => Draggable<S>;
  width: number;
  height: number;
  /** Controls outside the canvas (tool pickers etc.). */
  controls?: (state: S, setState: (s: S) => void, mode: Mode) => ReactNode;
  /** What the lesson/test switch changes in this domain. */
  modeNote: Record<Mode, string>;
};

export function Shell<S extends { log: Move[] }>({ domain }: { domain: Domain<S> }) {
  const [pi, setPi] = useState(0);
  const [mode, setMode] = useState<Mode>("lesson");
  const problem = domain.problems[pi];
  const [state, setState] = useState<S>(() => problem.start());
  const [verdict, setVerdict] = useState<Verdict | null>(null);
  const [attempts, setAttempts] = useState(0);
  const draggable = useMemo(() => domain.makeDraggable(mode, problem), [domain, mode, problem]);

  const reset = (p = problem) => {
    setState(p.start());
    setVerdict(null);
    setAttempts(0);
  };

  return (
    <section className="domain">
      <p className="blurb">{domain.blurb}</p>
      <div className="row">
        <label>
          Problem{" "}
          <select
            value={pi}
            onChange={(e) => {
              const i = Number(e.target.value);
              setPi(i);
              reset(domain.problems[i]);
            }}
          >
            {domain.problems.map((p, i) => (
              <option key={p.key} value={i}>
                {p.title}
              </option>
            ))}
          </select>
        </label>
        <div className="seg" role="group" aria-label="Mode">
          {(["lesson", "test"] as Mode[]).map((m) => (
            <button key={m} className={m === mode ? "on" : ""} onClick={() => {
                setMode(m);
                reset();
              }}>
              {m === "lesson" ? "Lesson mode" : "Test mode"}
            </button>
          ))}
        </div>
      </div>
      <p className="modenote">{domain.modeNote[mode]}</p>
      <p className="prompt">{problem.prompt}</p>
      {domain.controls && <div className="row">{domain.controls(state, (s) => setState(s), mode)}</div>}
      <div className="canvas">
        <DraggableRenderer
          key={`${domain.name}-${problem.key}-${mode}`}
          draggable={draggable}
          state={state}
          onDropState={(s) => setState(s)}
          width={domain.width}
          height={domain.height}
        />
      </div>
      <div className="row">
        <button
          className="primary"
          onClick={() => {
            setAttempts((a) => a + 1);
            setVerdict(problem.grade(state));
          }}
        >
          Submit
        </button>
        <button onClick={() => reset()}>Start over</button>
        {verdict && (
          <span className={verdict.pass ? "pass" : "fail"}>
            {verdict.pass ? "Pass. " : "Not yet. "}
            {verdict.message}
            {attempts > 1 ? ` (submission ${attempts})` : ""}
          </span>
        )}
      </div>
      {problem.facts && (
        <ul className="facts">
          {problem.facts.map((f) => (
            <li key={f}>{f}</li>
          ))}
        </ul>
      )}
      <details open>
        <summary>Move log ({state.log.length})</summary>
        {state.log.length === 0 ? (
          <p className="muted">No moves yet.</p>
        ) : (
          <ol className="log">
            {state.log.map((m, i) => (
              <li key={i} className={m.ok ? "" : "bad"}>
                <code>{m.kind}</code> {m.detail}
              </li>
            ))}
          </ol>
        )}
      </details>
    </section>
  );
}
