import { useEffect, useMemo, useState } from "react";
import type { ContentPackage, Node } from "../content/schema";
import { normalize } from "../content/schema";
import { Model } from "../core/planner";
import { capacity, rateOf, unripe, TUNING } from "../core/economy";
import {
  DAY_MS, advance, buy, canAfford, finishLesson, finishReview, lessonChoices, lessonsLeft, meanLessonMin, newGame, nowDays, nowMs, pendingReviews, recallOf, researchFill, studyMore,
  type GameState,
} from "../core/game";
import { outcomeOf } from "../core/blame";
import { Town, type NodeView } from "./Town";
import { TaskFlow } from "./TaskFlow";

const saveKey = (pkg: ContentPackage) => `mastery-town:${pkg.dag.subject}`;
const fmt = (x: number) => Math.floor(x + 1e-9).toLocaleString();

function load(pkg: ContentPackage): GameState {
  try {
    const raw = localStorage.getItem(saveKey(pkg));
    if (raw) {
      const g = JSON.parse(raw) as GameState;
      if (g.version === 1 && g.content === pkg.dag.subject) return g;
    }
  } catch {
    /* fresh game */
  }
  return newGame(pkg.dag.subject, meanLessonMin(normalize(pkg)));
}

type Task = { node: Node; kind: "lesson" | "review"; firstAttempt: boolean };

export function App({ pkg, note }: { pkg: ContentPackage; note?: string }) {
  const nodes = useMemo(() => normalize(pkg), [pkg]);
  const model = useMemo(() => new Model(nodes), [nodes]);
  const byId = useMemo(() => new Map(nodes.map((n) => [n.id, n])), [nodes]);
  const [g, setG] = useState<GameState>(() => advance(load(pkg), nodes, model));
  const [sel, setSel] = useState<string | undefined>();
  const [task, setTask] = useState<Task | null>(null);
  const [toast, setToast] = useState<string | null>(null);
  const [dev, setDev] = useState(() => new URLSearchParams(location.search).has("dev"));
  const [wonderMsg, setWonderMsg] = useState(false);

  useEffect(() => {
    const h = setInterval(() => setG((x) => advance(x, nodes, model)), 1000);
    return () => clearInterval(h);
  }, [nodes, model]);
  useEffect(() => {
    try {
      localStorage.setItem(saveKey(pkg), JSON.stringify(g));
    } catch {
      /* storage unavailable: the game still runs */
    }
  }, [g, pkg]);
  useEffect(() => {
    if (!toast) return;
    const h = setTimeout(() => setToast(null), 5000);
    return () => clearTimeout(h);
  }, [toast]);

  const reviews = pendingReviews(g);
  const left = lessonsLeft(g);
  const choices = left > 0 ? lessonChoices(g, nodes, model) : [];
  const price = g.day?.price ?? 0;
  const cap = capacity(price);
  const rate = rateOf(g.mem);
  const builtCount = nodes.filter((n) => g.sites[n.id] === "built").length;
  const allBuilt = builtCount === nodes.length;

  const views: NodeView[] = nodes.map((n) => {
    const built = g.sites[n.id] === "built";
    return {
      node: n, built, laid: g.sites[n.id] === "laid",
      visible: built || !n.prereqs.length || n.prereqs.some((p) => g.sites[p] === "built"),
      choosable: !built && choices.includes(n.id),
      findings: reviews.includes(n.id),
      // A building whose findings the planner has scheduled shows a full bar.
      fill: reviews.includes(n.id) ? 1 : researchFill(g, n),
    };
  });

  const start = (n: Node, kind: "lesson" | "review") => {
    if (kind === "lesson") {
      const first = g.sites[n.id] !== "laid";
      if (first) {
        if (!canAfford(g, n)) return setToast("The storehouse doesn't hold enough yet. It fills as the fields ripen.");
        setG(buy(g, n));
      }
      setTask({ node: n, kind, firstAttempt: first });
    } else setTask({ node: n, kind, firstAttempt: false });
  };

  const scored = (t: Task, r: { verdict: { ok: boolean }; log: any[] }) => {
    const out = outcomeOf(t.node, r.verdict.ok, r.log);
    if (t.kind === "lesson") {
      const res = finishLesson(g, t.node, out, t.firstAttempt);
      setG(res.g);
      const parts = [];
      if (res.freed) parts.push(`The crew is free for the next site: +${fmt(res.freed)} to the storehouse.`);
      if (res.earned) parts.push(`This study set ${fmt(res.earned)} growing in the fields.`);
      if (parts.length) setToast(parts.join(" "));
    } else {
      const res = finishReview(g, t.node, out);
      setG(res.g);
      setToast(`This study set ${fmt(res.earned)} growing in the fields.`);
    }
  };

  const selNode = sel ? byId.get(sel) : undefined;
  const selView = views.find((v) => v.node.id === sel);

  if (task)
    return (
      <main className="app">
        <TaskFlow pkg={pkg} node={task.node} kind={task.kind} dev={dev} onScored={(r) => scored(task, r)} onClose={() => setTask(null)} />
      </main>
    );

  const nothingLeft = !reviews.length && !choices.length;
  return (
    <main className="app">
      <header className="top">
        <h1>Mastery Town</h1>
        <div className="purse">
          <div className="store" title="Storehouse">
            <span className="coin">◆</span> {fmt(g.purse.store)} <span className="muted">/ {fmt(cap)}</span>
            <div className="meter"><div style={{ width: `${Math.min(100, (100 * g.purse.store) / Math.max(cap, 1))}%` }} /></div>
          </div>
          <div className="fields muted" title="Ripening in the fields">
            🌾 {fmt(unripe(g.purse))} ripening{g.purse.store >= cap - 1e-6 && unripe(g.purse) > 0 ? " (storehouse full; it waits)" : ""}
          </div>
          <div className="muted">Town rate {rate.toFixed(0)} per study minute</div>
        </div>
      </header>
      {note && <p className="note">{note}</p>}
      {toast && <p className="toast" role="status">{toast}</p>}
      <div className="layout">
        <Town views={views} selected={sel} onSelect={setSel} wonderOpen={allBuilt} onWonder={() => setWonderMsg(true)} />
        <aside className="side">
          <section>
            <h3>Today</h3>
            <p className="muted small">Building price today: ◆ {fmt(price)}</p>
            {reviews.length > 0 && (
              <>
                <p>Researchers have findings at:</p>
                <ul className="tasks">
                  {reviews.map((id) => <li key={id}><button onClick={() => start(byId.get(id)!, "review")}>★ {byId.get(id)!.title}</button></li>)}
                </ul>
              </>
            )}
            {choices.length > 0 && (
              <>
                <p>{left === 1 ? "A crew is ready for one construction. Choose a site:" : `Crews are ready for ${left} constructions. Choose a site:`}</p>
                <ul className="tasks">
                  {choices.map((id) => {
                    const n = byId.get(id)!;
                    const laid = g.sites[id] === "laid";
                    return <li key={id}><button disabled={!canAfford(g, n)} onClick={() => start(n, "lesson")}>{laid ? "↻" : "⚒"} {n.title} <span className="muted">{laid ? "free" : `◆ ${fmt(price)}`}</span></button></li>;
                  })}
                </ul>
              </>
            )}
            {nothingLeft && (
              <>
                <p>{allBuilt ? "Every building stands." : "That's everything planned for today. The fields ripen while you're away."}</p>
                {!allBuilt && <button onClick={() => setG(studyMore(g, nodes, model))}>I'd like to keep going</button>}
              </>
            )}
          </section>
          {selNode && selView && (
            <section className="detail">
              <h3>{selNode.title}</h3>
              <p className="muted small">{selNode.topic}</p>
              {selView.built ? (
                <>
                  <p>Research: {Math.round(selView.fill * 100)}%{selView.findings ? ", findings ready" : selView.fill >= 1 ? ", nearly ready" : ""}</p>
                  {selView.findings && <button className="primary" onClick={() => start(selNode, "review")}>Collect the findings</button>}
                </>
              ) : selView.visible ? (
                <>
                  <p>{selView.laid ? "Laid out, waiting for another go." : "Construction site."} Roads in: {selNode.prereqs.filter((p) => g.sites[p] === "built").length} of {selNode.prereqs.length}.</p>
                  {selView.choosable && <button className="primary" disabled={!canAfford(g, selNode)} onClick={() => start(selNode, "lesson")}>{selView.laid ? "Try again (free)" : `Build for ◆ ${fmt(price)}`}</button>}
                </>
              ) : (
                <p className="muted">Beyond the fog.</p>
              )}
            </section>
          )}
          {wonderMsg && (
            <section className="detail">
              <h3>The wonder</h3>
              <p>{allBuilt ? "Every building stands. The wonder's capstone isn't in this prototype yet." : `It can be raised once every building stands (${builtCount} of ${nodes.length}).`}</p>
              <button onClick={() => setWonderMsg(false)}>Close</button>
            </section>
          )}
          <DevPanel g={g} setG={setG} nodes={nodes} pkg={pkg} dev={dev} setDev={setDev} />
        </aside>
      </div>
    </main>
  );
}

function DevPanel({ g, setG, nodes, pkg, dev, setDev }: { g: GameState; setG: (f: GameState | ((x: GameState) => GameState)) => void; nodes: Node[]; pkg: ContentPackage; dev: boolean; setDev: (b: boolean) => void }) {
  const [armed, setArmed] = useState(false);
  const jump = (ms: number) => setG((x) => ({ ...x, offsetMs: x.offsetMs + ms }));
  const exportSave = () => {
    const blob = new Blob([JSON.stringify(g, null, 1)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `mastery-town-${pkg.dag.subject}-${new Date(nowMs(g)).toISOString().slice(0, 10)}.json`;
    a.click();
  };
  const importSave = (f: File) => f.text().then((t) => setG(JSON.parse(t) as GameState));
  return (
    <section className="devpanel">
      <label className="small"><input type="checkbox" checked={dev} onChange={(e) => setDev(e.target.checked)} /> Developer tools</label>
      {dev && (
        <>
          <p className="small muted">Content: {pkg.label}. Game time {new Date(nowMs(g)).toLocaleString()}.</p>
          <div className="row wrap">
            <button onClick={() => jump(DAY_MS / 24)}>+1 hour</button>
            <button onClick={() => jump(DAY_MS / 4)}>+6 hours</button>
            <button onClick={() => jump(DAY_MS)}>+1 day</button>
            <button onClick={() => jump(7 * DAY_MS)}>+1 week</button>
          </div>
          <div className="row wrap">
            <button onClick={exportSave}>Export save</button>
            <label className="filebtn">Import save<input type="file" accept="application/json" onChange={(e) => e.target.files?.[0] && importSave(e.target.files[0])} /></label>
            <button onClick={() => { if (armed) { setG(newGame(pkg.dag.subject, meanLessonMin(nodes))); setArmed(false); } else setArmed(true); }}>{armed ? "Erase the save and start over" : "New town"}</button>
          </div>
          <p className="small muted">Plan: {g.day?.candidate}, budget {g.day?.budget.toFixed(0)} min, round {g.day?.rounds}. Tuning: {JSON.stringify(TUNING)}</p>
          <table className="mem">
            <thead><tr><th>unit</th><th>S (days)</th><th>recall</th><th>age</th></tr></thead>
            <tbody>
              {nodes.filter((n) => g.mem[n.unit]).map((n) => (
                <tr key={n.id}><td>{n.unit}</td><td>{g.mem[n.unit].s.toFixed(1)}</td><td>{recallOf(g, n.unit).toFixed(2)}</td><td>{(nowDays(g) - g.mem[n.unit].last).toFixed(1)}</td></tr>
              ))}
            </tbody>
          </table>
          <details>
            <summary className="small">Event log ({g.events.length})</summary>
            <ol className="small evlog">
              {g.events.slice(-40).reverse().map((e, i) => <li key={i}>{new Date(e.t * DAY_MS).toLocaleString()}: {e.kind} {e.node ?? ""} {e.ok === undefined ? "" : e.ok ? "pass" : "fail"} {e.earned ? `+${e.earned.toFixed(0)}` : ""} {e.note ?? ""}</li>)}
            </ol>
          </details>
        </>
      )}
    </section>
  );
}
