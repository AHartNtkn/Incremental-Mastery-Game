import { useEffect, useMemo, useState } from "react";
import type { ContentPackage } from "../content/schema";
import { normalize } from "../content/schema";
import { Model } from "../core/planner";
import { capacity, collect, ripeningPerDay } from "../core/economy";
import {
  DAY_MS, advance, buildReward, buy, canAfford, finishLesson, finishReview, lessonChoices, lessonsLeft, meanLessonMin, newGame, nowMs,
  pendingReviews, researchDue, researchFill, reviewReward, studyMore, type GameState,
} from "../core/game";
import { outcomeOf } from "../core/blame";
import { Town, plotPositions, wonderPosition, type Bubble, type PlotView } from "./Town";
import { Card, coins } from "./Card";

const saveKey = (pkg: ContentPackage) => `mastery-town:${pkg.dag.subject}`;

function load(pkg: ContentPackage): GameState {
  try {
    const raw = localStorage.getItem(saveKey(pkg));
    if (raw) {
      const g = JSON.parse(raw) as GameState;
      if (g.version === 1 && g.content === pkg.dag.subject) return g;
    }
  } catch {
    /* a fresh town */
  }
  return newGame(pkg.dag.subject, meanLessonMin(normalize(pkg)));
}

const when = (days: number) =>
  days < 1 / 24 ? "Research is almost done." : days < 1 ? `Research due in ${Math.ceil(days * 24)} hours.` : days < 1.5 ? "Research due tomorrow." : `Research due in ${Math.round(days)} days.`;

type Open = { id: string; kind: "build" | "research"; started: boolean; first: boolean } | null;

export function App({ pkg }: { pkg: ContentPackage }) {
  const nodes = useMemo(() => normalize(pkg), [pkg]);
  const model = useMemo(() => new Model(nodes), [nodes]);
  const byId = useMemo(() => new Map(nodes.map((n) => [n.id, n])), [nodes]);
  const positions = useMemo(() => plotPositions(nodes), [nodes]);
  const dev = useMemo(() => new URLSearchParams(location.search).has("dev"), []);
  const [g, setG] = useState<GameState>(() => advance(load(pkg), nodes, model));
  const [open, setOpen] = useState<Open>(null);
  const [peek, setPeek] = useState<{ id: string; x: number; y: number } | null>(null);
  const [gain, setGain] = useState<{ text: string; k: number } | null>(null);
  const [wonderNote, setWonderNote] = useState(false);

  useEffect(() => {
    const h = setInterval(() => setG((x) => advance(x, nodes, model)), 1000);
    return () => clearInterval(h);
  }, [nodes, model]);
  useEffect(() => {
    try {
      localStorage.setItem(saveKey(pkg), JSON.stringify(g));
    } catch {
      /* the town still runs without saving */
    }
  }, [g, pkg]);
  useEffect(() => {
    if (!gain) return;
    const h = setTimeout(() => setGain(null), 1800);
    return () => clearTimeout(h);
  }, [gain]);
  const flash = (x: number) => x >= 0.5 && setGain({ text: `+${coins(x)}`, k: Date.now() });

  const price = g.day?.price ?? 0;
  const cap = capacity(price);
  const reviews = pendingReviews(g);
  const choices = lessonsLeft(g) > 0 ? lessonChoices(g, nodes, model) : [];
  const built = nodes.filter((n) => g.sites[n.id] === "built");
  const allBuilt = built.length === nodes.length;
  const ripe = g.purse.ripe ?? 0;

  const plots: PlotView[] = nodes.flatMap((n): PlotView[] => {
    const site = g.sites[n.id];
    let bubble: Bubble | undefined;
    if (site === "built" && reviews.includes(n.id)) bubble = { kind: "research", label: `+${Math.round(reviewReward(g, n).coins)}` };
    else if (site !== "built" && choices.includes(n.id)) bubble = { kind: "build", label: site === "laid" ? "again" : `+${Math.round(buildReward(g, n).coins)}` };
    if (!site && !bubble) return [];
    const m = g.mem[n.unit];
    return [{ node: n, state: site === "built" ? "built" : site === "laid" ? "laid" : "plot", bubble, fill: bubble ? 1 : researchFill(g, n), growth: m ? Math.min(4, Math.log2(1 + m.s / 4)) : 0 }];
  });
  const busy = plots.some((p) => p.bubble);
  const hall: Bubble | undefined = !busy && !allBuilt && g.day ? { kind: "more", label: "more" } : undefined;

  const onBubble = (id: string) => {
    setPeek(null);
    if (id === "granary") {
      flash(ripe);
      return setG((x) => ({ ...x, purse: collect(x.purse) }));
    }
    if (id === "hall") return setG((x) => studyMore(x, nodes, model));
    if (id === "wonder") return setWonderNote(true);
    const n = byId.get(id)!;
    setOpen({ id, kind: g.sites[id] === "built" ? "research" : "build", started: false, first: g.sites[id] !== "laid" });
    void n;
  };

  const card = open && byId.get(open.id);
  let offer = "", startLabel = "Start", canStart = true;
  if (card && open) {
    if (open.kind === "research") {
      const r = reviewReward(g, card);
      offer = `The researchers found something. Solve it to earn ${coins(r.coins)}.`;
    } else if (!open.first) {
      offer = "Have another go. It's free this time.";
      startLabel = "Build";
    } else {
      const r = buildReward(g, card);
      canStart = canAfford(g, card) || open.started;
      offer = canStart
        ? `Build it for ${coins(price)}. It pays ${coins(r.coins)}, then about ${coins(r.perDay)} more each day.`
        : `It costs ${coins(price)}. The harvest will cover it soon.`;
      startLabel = "Build";
    }
  }

  return (
    <main className="screen">
      <Town
        plots={plots}
        positions={positions}
        wonder={{ ...wonderPosition(nodes.length), open: allBuilt, show: built.length >= Math.min(3, nodes.length) }}
        hall={hall}
        granary={{ fill: Math.min(1, (g.purse.store + ripe) / Math.max(cap, 1)), bubble: ripe >= 0.5 ? { kind: "harvest", label: `+${Math.round(ripe)}` } : undefined }}
        onBubble={onBubble}
        onBuilding={(id) => setPeek(peek?.id === id ? null : { id, x: 0, y: 0 })}
        onGround={() => setPeek(null)}
      />
      <div className="hud" aria-live="polite">
        <div className="purse">{coins(g.purse.store)}</div>
        <div className="meter" title="Harvest"><i style={{ width: `${Math.min(100, (100 * (g.purse.store + ripe)) / Math.max(cap, 1))}%` }} /></div>
        <div className="rate">{ripeningPerDay(g.purse, cap) > 0 ? `+${Math.round(ripeningPerDay(g.purse, cap) / 24)} ◆ an hour, up to ${coins(cap)}` : g.purse.store + ripe >= cap - 1e-6 ? "The granary is full." : ""}</div>
        {gain && <div key={gain.k} className="gain">{gain.text}</div>}
      </div>
      {peek && byId.get(peek.id) && (
        <div className="peek" role="status">
          <b>{byId.get(peek.id)!.title}</b>
          <span>{g.sites[peek.id] === "built" ? (reviews.includes(peek.id) ? "Research is ready." : when(researchDue(g, byId.get(peek.id)!))) : "Not built yet."}</span>
        </div>
      )}
      {wonderNote && (
        <div className="peek" role="status" onClick={() => setWonderNote(false)}>
          <b>The wonder</b>
          <span>{allBuilt ? "Everything is ready for it. It isn't in this version yet." : "It can rise once every building stands."}</span>
        </div>
      )}
      {card && open && (
        <Card
          key={open.id + open.kind}
          pkg={pkg}
          node={card}
          kind={open.kind}
          offer={offer}
          startLabel={startLabel}
          canStart={canStart}
          dev={dev}
          onStart={() => {
            if (open.kind === "build" && open.first && !open.started) setG((x) => buy(x, card));
            setOpen({ ...open, started: true });
          }}
          onScored={(r) => {
            const out = outcomeOf(card, r.verdict.ok, r.log);
            if (open.kind === "build") {
              const res = finishLesson(g, card, out, open.first);
              setG(res.g);
              flash(res.earned + res.freed);
            } else {
              const res = finishReview(g, card, out);
              setG(res.g);
              if (r.verdict.ok) flash(res.earned);
            }
          }}
          onClose={() => setOpen(null)}
        />
      )}
      {dev && <DevTools g={g} setG={setG} pkg={pkg} lessonMin={meanLessonMin(nodes)} />}
    </main>
  );
}

/** Developer tools: only with ?dev in the address. Clock, saves, a new town. */
function DevTools({ g, setG, pkg, lessonMin }: { g: GameState; setG: (f: (x: GameState) => GameState) => void; pkg: ContentPackage; lessonMin: number }) {
  const [openPanel, setOpenPanel] = useState(false);
  const [armed, setArmed] = useState(false);
  const jump = (ms: number) => setG((x) => ({ ...x, offsetMs: x.offsetMs + ms }));
  if (!openPanel) return <button className="devbtn ghost" onClick={() => setOpenPanel(true)}>dev</button>;
  return (
    <div className="devpanel">
      <div className="row">
        <button onClick={() => jump(DAY_MS / 24)}>+1 h</button>
        <button onClick={() => jump(DAY_MS / 4)}>+6 h</button>
        <button onClick={() => jump(DAY_MS)}>+1 day</button>
        <button onClick={() => jump(7 * DAY_MS)}>+1 week</button>
      </div>
      <div className="row">
        <button onClick={() => {
          const a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([JSON.stringify(g)], { type: "application/json" }));
          a.download = `town-${new Date(nowMs(g)).toISOString().slice(0, 10)}.json`;
          a.click();
        }}>Export</button>
        <label className="filebtn">Import<input type="file" accept="application/json" onChange={(e) => e.target.files?.[0]?.text().then((t) => setG(() => JSON.parse(t)))} /></label>
        <button onClick={() => { if (armed) { setG(() => newGame(pkg.dag.subject, lessonMin)); setArmed(false); } else setArmed(true); }}>{armed ? "Erase and restart" : "New town"}</button>
        <button className="ghost" onClick={() => setOpenPanel(false)}>×</button>
      </div>
    </div>
  );
}
