// A viewer of compiled items (the interfaces stage's output, interfaces/src/<subject>/index.ts), for
// checking what the compiler made by eye. The item is drawn by the same renderer the game uses
// (src/render/ItemView.tsx), from the record's templates and laws; below it, what the session holds
// (every carrier with its template and origin, the log). Subject-free: it lists whatever subjects the
// interfaces stage has compiled.
import { StrictMode, useEffect, useMemo, useState } from "react";
import { createRoot } from "react-dom/client";
import type { CState } from "./engine/compile";
import { WRONG_SUBMISSIONS, Session, type Catalog, type Mode } from "./engine/session";
import type { Item, Move } from "./engine/types";
import { ItemView, type Instrument } from "./render/ItemView";
import "./style.css";

type Compiled = { ITEMS: Record<string, Item<CState>>; CATALOG: Catalog<CState>; INSTRUMENT: Instrument };
const SUBJECTS = import.meta.glob<Compiled>("./*/index.ts");
const subjectOf = (path: string) => path.split("/")[1];

function Viewer({ c }: { c: Compiled }) {
  const ids = useMemo(() => Object.keys(c.ITEMS).sort(), [c]);
  const [id, setId] = useState(ids[0]);
  const [mode, setMode] = useState<Mode>("lesson");
  const [n, setN] = useState(0); // bumps a render after a commit
  const [now, setNow] = useState(() => Date.now());
  const item = c.ITEMS[id];
  const ses = useMemo(() => new Session(c.CATALOG, item, mode), [c, item, mode]);
  const [note, setNote] = useState<string>();
  useEffect(() => { setNote(undefined); }, [ses]);
  useEffect(() => { if (!ses.guide) return; const t = setInterval(() => setNow(Date.now()), 250); return () => clearInterval(t); }, [ses]);

  const commit = (m: Move) => {
    const r = ses.commit(m);
    setNote(r.accepted ? undefined : r.explanation ?? r.verdict.error ?? "refused");
    setN(n + 1);
  };
  const offers = ses.submitted ? [] : ses.offers();
  const byKind = new Map<string, Move[]>();
  for (const m of offers) byKind.set(m.kind, [...(byKind.get(m.kind) ?? []), m]);
  const guide = ses.guide?.view(now);
  const grade = item.grade(ses.state);

  return (
    <>
      <div className="row">
        <select value={id} onChange={(e) => setId(e.target.value)}>
          {ids.map((k) => <option key={k} value={k}>{k} ({c.ITEMS[k].family})</option>)}
        </select>
        <div className="seg" role="group" aria-label="Mode">
          {(["guide", "lesson", "test"] as Mode[]).map((m) => (
            <button key={m} className={m === mode ? "on" : ""} onClick={() => setMode(m)}>{m}</button>
          ))}
        </div>
        <span>{ses.kept} moves kept · {ses.undos} undone{mode === "lesson" ? ` · ${ses.wrongSubmissions} of ${WRONG_SUBMISSIONS} wrong answers` : ""}</span>
      </div>
      <h2>{item.prompt}</h2>
      {guide && <p><b>{guide.goal}</b>{guide.direction ? ` ${guide.direction}` : ""}</p>}
      <ItemView session={ses} instrument={c.INSTRUMENT} commit={commit} disabled={!!ses.submitted} />
      {ses.submitted && <p>{ses.submitted.ok ? "Passed." : `Ended: ${ses.submitted.error ?? "failed"}`}</p>}
      {note && <p className="bad">{note}</p>}
      <div className="row">
        {ses.canUndo() && <button onClick={() => { ses.undo(); setN(n + 1); }}>Undo</button>}
        <button onClick={() => { ses.submit(); setN(n + 1); }} disabled={!ses.doneOffered()}>Done</button>
        {ses.closed && <span>{ses.closed}</span>}
        <span>{grade.ok ? "A stored method is complete." : ""}</span>
      </div>
      <details><summary>What the session holds</summary>
        <ul>{(item.display?.(ses.state) ?? []).map((x) => <li key={x.id}><code>{x.template}</code> {String(x.value ?? "")} <small>({x.origin})</small></li>)}</ul>
        <p>{offers.length} offers: {[...byKind].map(([k, ms]) => `${k} ×${ms.length}`).join(", ")}</p>
      </details>
      <h3>Log</h3>
      <ol>{ses.log.map((e) => <li key={e.seq}>{e.accepted ? "kept" : "refused"} <code>{e.move.kind}</code> {String(e.move.args[1] ?? "")}</li>)}</ol>
    </>
  );
}

function App() {
  const paths = Object.keys(SUBJECTS).sort();
  const [path, setPath] = useState(paths[0]);
  const [c, setC] = useState<Compiled>();
  const [err, setErr] = useState<string>();
  useEffect(() => { setC(undefined); if (path) SUBJECTS[path]().then(setC, (e: Error) => setErr(e.message)); }, [path]);
  return (
    <main>
      <header><h1>Compiled items</h1></header>
      {!paths.length ? <p>No subject has compiled items yet. Run its interfaces stage: <code>python3 procedure/pipeline.py run &lt;subject&gt; interfaces</code>.</p> : (
        <>
          <div className="row">
            <select value={path} onChange={(e) => setPath(e.target.value)}>
              {paths.map((p) => <option key={p} value={p}>{subjectOf(p)}</option>)}
            </select>
          </div>
          {err ? <p className="bad">{err}</p> : c ? <Viewer c={c} /> : <p>Loading…</p>}
        </>
      )}
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<StrictMode><App /></StrictMode>);
