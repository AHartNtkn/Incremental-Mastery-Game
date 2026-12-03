import { useEffect, useMemo, useState } from "react";
import type { ContentPackage, Node } from "../content/schema";
import { normalize, resolveItem } from "../content/schema";
import { Model } from "../core/planner";
import { collect, ripeningPerDay, setSkillEconomy, skillEconomy } from "../core/economy";
import {
  DAY_MS, advance, buildReward, nowDays, latticeDay, buy, buyCoins, buyMonumentNow, solvePuzzle, canAfford, unstarted, recordProblem, finishLesson, finishReview, lessonChoices, newGame, nowMs, priceNow,
  pendingReviews, studyMore, researchForecast, reviewReward, type GameState,
} from "../core/game";
import { Town, type Bubble, type PlotView } from "./Town";
import { townOf } from "../content/town";
import { builtDays, monumentNeeds, monumentOpen } from "../content/monuments";
import { Card, inspiration } from "./Card";
import { BuildingCoins, CoinHud, coins, flourishesOf, lookOf, setUpgrades, workshop } from "./CoinShop";
import { canBuy, canBuyMonument, coinsShown, setCoinSchedule, setPuzzles, type CoinItem } from "../core/coins";
import { gap } from "../core/puzzles";
import { MonumentPanel, PuzzleCard, monumentLabel } from "./Monument";
import { coinSchedule } from "../core/coin-schedule";
import { countdown, dayBar, inflowForecast, researchBar, untilRipe } from "./clock";

const saveKey = (pkg: ContentPackage) => `mastery-town:${pkg.dag.subject}`;

function load(pkg: ContentPackage): GameState {
  try {
    const raw = localStorage.getItem(saveKey(pkg));
    if (raw) {
      const g = JSON.parse(raw) as GameState;
      if (g.content === pkg.dag.subject) return g;
    }
  } catch {
    /* a fresh town */
  }
  return newGame(pkg.dag.subject, normalize(pkg));
}

// One icon per kind of thing that can happen, used on the bubble and on the bar that leads to it.
const ICON = { research: "🔬", build: "🔨", day: "☀", incoming: "⏳" } as const;

type Open = { id: string; kind: "build" | "research"; first: boolean } | null;

export function App({ pkg }: { pkg: ContentPackage }) {
  // The coin schedule comes with the package, computed at build time (note 85; the coin-schedule stage),
  // before anything reads a price. Without one, coinSchedule({}) offers the openings and names what is missing.
  const nodes = useMemo(() => normalize(pkg), [pkg]);
  // The town is the subject's town file, with the stopgap for what it leaves out (src/content/town.ts).
  const town = useMemo(() => townOf(nodes, pkg.town), [nodes, pkg]);
  // What each monument needs built before it opens, derived from its puzzle's moves (src/content/monuments.ts).
  const puzzles = pkg.puzzles ?? {};
  const monumentNeedsById = useMemo(() => new Map(town.monuments.map((m) => [m.id, monumentNeeds(m, puzzles, pkg.catalog, nodes, pkg.dag.local)])), [town, pkg, nodes]); // eslint-disable-line react-hooks/exhaustive-deps
  useMemo(() => {
    setUpgrades(Object.fromEntries(Object.entries(town.plots).map(([id, p]) => [id, p.levels])));
    setCoinSchedule(pkg.schedule ?? coinSchedule({}));
    setSkillEconomy(skillEconomy(nodes));
    // Each monument's puzzle, with what its bonus reads: its metrics' bounds, the curated gap g_best and ε (puzzles.ts).
    setPuzzles(Object.fromEntries(town.monuments.map((m) => {
      const p = puzzles[m.puzzle], bounds = p.metrics.map((x) => ({ worst: x.worst, ideal: x.ideal }));
      return [p.id, { monument: m.id, bounds, gBest: gap(p.curated, bounds), epsilon: p.epsilon }];
    })));
  }, [pkg, town]); // eslint-disable-line react-hooks/exhaustive-deps
  const model = useMemo(() => new Model(nodes), [nodes]);
  // each item's stored problems, for the scored groups a day's tasks need (note 129 §3; game.ts withGroups)
  const drawOf = useMemo(() => (id: string) => { const it = resolveItem(pkg, id)?.item; return it?.draw ? { draw: it.draw, n: it.members?.length ?? 1 } : undefined; }, [pkg]);
  const byId = useMemo(() => new Map(nodes.map((n) => [n.id, n])), [nodes]);
  const dev = useMemo(() => new URLSearchParams(location.search).has("dev"), []);
  const [g, setG] = useState<GameState>(() => advance(load(pkg), nodes, model, drawOf));
  const [open, setOpen] = useState<Open>(null);
  const [peek, setPeek] = useState<{ id: string; x: number; y: number } | null>(null);
  const [gain, setGain] = useState<{ text: string; k: number } | null>(null);
  const [note, setNote] = useState<{ title: string; text: string } | null>(null);
  const [monument, setMonument] = useState<string | null>(null);
  const [playing, setPlaying] = useState<string | null>(null);

  useEffect(() => {
    const h = setInterval(() => setG((x) => advance(x, nodes, model, drawOf)), 1000);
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
  // Task rewards inspire the town: they come in over the day.
  const flash = (earned: number) => {
    const parts = [earned >= 0.5 ? `${ICON.incoming} +${inspiration(earned)} over the day` : ""].filter(Boolean);
    if (parts.length) setGain({ text: parts.join("  "), k: Date.now() });
  };

  const price = priceNow(g);
  const reviews = pendingReviews(g);
  const choices = lessonChoices(g, nodes, model);
  const built = nodes.filter((n) => g.sites[n.id] === "built");
  const builtOn = builtDays(g.events);
  const allBuilt = built.length === nodes.length;
  const ripe = g.purse.ripe;
  const forecast = inflowForecast(g.purse);
  const perHour = ripeningPerDay(g.purse) / 24;
  const day = dayBar(g);
  // When each building's research next comes (core/game.ts researchForecast): replayed one
  // day per slice whenever the state the planner reads changes; the last answer stays up meanwhile.
  const [nextResearch, setNextResearch] = useState<Map<string, number>>(new Map());
  const [forecastDone, setForecastDone] = useState(false);
  useEffect(() => {
    const it = researchForecast(g, nodes, model, drawOf);
    let h = 0;
    setForecastDone(false);
    const step = () => {
      const r = it.next();
      if (r.done) { setNextResearch(r.value); setForecastDone(true); }
      else h = window.setTimeout(step, 0);
    };
    h = window.setTimeout(step, 0);
    return () => clearTimeout(h);
  }, [g.mem, g.day, g.doneReviews, g.lessonsDone, g.sites, nodes, model]); // eslint-disable-line react-hooks/exhaustive-deps

  const plots: PlotView[] = nodes.flatMap((n): PlotView[] => {
    const site = g.sites[n.id];
    let bubble: Bubble | undefined;
    if (site === "built" && reviews.includes(n.id)) bubble = { kind: "research", label: `${ICON.research} ${ICON.incoming} +${inspiration(reviewReward(g, n, nodes).inspiration)}` };
    else if (site !== "built" && choices.includes(n.id)) {
      // The bubble is the whole offer: what it costs and what it pays. Tapping it builds.
      // ⏳ marks inspiration that comes in over the day, not into the purse at once (principle 13).
      const pays = `${ICON.incoming} +${inspiration(buildReward(g, n, nodes).inspiration)}`;
      bubble = site === "laid" ? { kind: "build", label: `${ICON.build} free → ${pays}` } : { kind: "build", label: `${ICON.build} ${inspiration(price)} → ${pays}`, dim: !canAfford(g, n) };
    }
    if (!site && !bubble) return [];
    const m = g.mem[n.unit];
    const next = site === "built" && !bubble ? nextResearch.get(n.id) : undefined;
    const bar = m && next !== undefined ? researchBar(g, m.last, next) : undefined;
    return [{
      node: n, state: site === "built" ? "built" : site === "laid" ? "laid" : "plot", bubble,
      fill: bubble ? 1 : bar?.fill ?? 0, barLabel: bar ? `${ICON.research} ${countdown(bar.left)}` : site === "built" && !bubble && forecastDone ? `${ICON.research} –` : undefined,
      growth: m ? Math.min(4, Math.log2(1 + m.s / 4)) : 0,
      flourishes: flourishesOf(g.coins, n.id),
      buyable: coinsShown() && site === "built" && canBuy(g.coins, n.id),
    }];
  });

  const onBubble = (id: string) => {
    setPeek(null);
    setNote(null);
    setMonument(null);
    if (id === "hall")
      return setNote({ title: "Town hall", text: `A new day starts in ${countdown(day.left)}. That's when the day's research is chosen.` });
    if (id.startsWith("monument:")) return setMonument(id.slice(9));
    if (id === "wonder")
      return setNote({ title: "The wonder", text: allBuilt ? "Everything is ready for it. It isn't in this version yet." : `It can rise once every building stands. ${built.length} of ${nodes.length} stand now.` });
    const n = byId.get(id)!;
    if (g.sites[id] === "built") return setOpen({ id, kind: "research", first: false });
    const paid = unstarted(g);
    if (paid !== undefined && paid !== id)
      return setNote({ title: n.title, text: `First take the lesson you paid for: ${byId.get(paid)!.title}.` });
    if (!canAfford(g, n)) {
      const wait = untilRipe(g.purse, price - g.purse.store);
      return setNote({
        title: n.title,
        text: wait === 0 ? "Collect the inspiration that has come in to pay for it."
          : Number.isFinite(wait) ? `Enough comes in within ${countdown(wait)}. Then collect it.`
          : `It needs ${inspiration(price - forecast.end)} more than is coming in. Research and building inspire more.`,
      });
    }
    const first = g.sites[id] !== "laid";
    if (first) setG((x) => buy(x, n));
    setOpen({ id, kind: "build", first });
  };

  const card = open && byId.get(open.id);

  const buyCoin = (item: CoinItem) => {
    setG((x) => buyCoins(x, nodes, item));
    setGain({ text: (item.look === undefined ? workshop(item.node) : lookOf(item.node, item.look)).icon, k: Date.now() });
  };

  const peekText = (id: string) => {
    const n = byId.get(id)!, m = g.mem[n.unit];
    if (g.sites[id] === "built") {
      if (reviews.includes(id)) return "Research is ready.";
      const next = nextResearch.get(id);
      if (m && next !== undefined) return `Next research in ${countdown(researchBar(g, m.last, next).left)}.`;
      if (!forecastDone) return "";
      const callers = nodes.filter((c) => c.id !== id && g.sites[c.id] === "built" && c.components.includes(n.unit));
      return callers.length ? "No research planned here. The buildings that use it keep it fresh." : "No research planned here for now.";
    }
    return "Laid out. Trying again is free on a day it's offered.";
  };
  const missedText = !open ? "" : open.kind === "research"
    ? "Not quite. The bar under it shows when the researchers are back."
    : "Not quite. Trying again is free on a later day.";

  return (
    <main className="screen">
      <Town
        plots={plots}
        town={town}
        monuments={town.monuments.map((m) => {
          const open = monumentOpen(monumentNeedsById.get(m.id) ?? [], builtOn, latticeDay(nowMs(g)));
          const label = coinsShown() ? monumentLabel(g, m.id, m.puzzle) : undefined;
          const bought = g.coins.monuments.includes(m.id);
          return { id: m.id, open, bubble: label ? { kind: bought ? "research" : "build", label, dim: !bought && !canBuyMonument(g.coins, m.id, open) } : undefined };
        })}
        wonder={{ open: allBuilt, show: built.length >= Math.min(3, nodes.length), label: `🏠 ${built.length} of ${nodes.length}` }}
        onBubble={onBubble}
        onBuilding={(id) => { setNote(null); setPeek(peek?.id === id ? null : { id, x: 0, y: 0 }); }}
        onGround={() => { setPeek(null); setNote(null); setMonument(null); }}
      />
      <div className="hud">
        <div className="purse" aria-live="polite">
          {inspiration(g.purse.store)}
          {ripe >= 0.5 && (
            <button className="collect" onClick={() => { setGain({ text: `+${inspiration(ripe)}`, k: Date.now() }); setG((x) => ({ ...x, purse: collect(x.purse) })); }}>
              {`Collect +${inspiration(ripe)}`}
            </button>
          )}
        </div>
        <div className="meter" title="Inspiration">
          <b style={{ width: "100%" }} />
          <i style={{ width: `${Math.min(100, (100 * (g.purse.store + ripe)) / Math.max(forecast.end, 1))}%` }} />
        </div>
        <div className="rate">
          {forecast.left > 0 ? `${ICON.incoming} +${inspiration(Math.max(1, perHour))} an hour, all in (${inspiration(forecast.end)}) in ${countdown(forecast.left)}`
            : "Nothing coming in. Building and research inspire more."}
        </div>
        <div className="daybar" title="A new day brings the day's new plots and research">
          <span className="meter"><i style={{ width: `${100 * day.fill}%` }} /></span>
          <span className="rate">{`${ICON.day} New day in ${countdown(day.left)}`}</span>
        </div>
        {coinsShown() && <CoinHud g={g} nodes={nodes} />}
        {gain && <div key={gain.k} className="gain">{gain.text}</div>}
      </div>
      {peek && byId.get(peek.id) && (
        <div className="peek" role="status">
          <b>{byId.get(peek.id)!.title}</b>
          <span>{peekText(peek.id)}</span>
          {g.sites[peek.id] === "built" && coinsShown() && (
            <BuildingCoins g={g} nodes={nodes} n={byId.get(peek.id)!} researchAdds={reviewReward(g, byId.get(peek.id)!, nodes).coinsPerDay} onBuy={buyCoin} />
          )}
        </div>
      )}
      {note && (
        <div className="peek" role="status" onClick={() => setNote(null)}>
          <b>{note.title}</b>
          <span>{note.text}</span>
        </div>
      )}
      {monument && town.monuments.some((m) => m.id === monument) && (() => {
        const m = town.monuments.find((x) => x.id === monument)!;
        const isOpen = monumentOpen(monumentNeedsById.get(m.id) ?? [], builtOn, latticeDay(nowMs(g)));
        return (
          <MonumentPanel g={g} nodes={nodes} id={m.id} puzzle={puzzles[m.puzzle]} open={isOpen}
            onBuy={() => { setG((x) => buyMonumentNow(x, nodes, m.id, isOpen)); setGain({ text: "🧩", k: Date.now() }); }}
            onPlay={() => { setMonument(null); setPlaying(m.puzzle); }}
            onClose={() => setMonument(null)} />
        );
      })()}
      {playing && puzzles[playing] && (
        <PuzzleCard pkg={pkg} puzzle={puzzles[playing]} dev={dev}
          onSolved={(scores) => setG((x) => solvePuzzle(x, nodes, playing, scores))}
          onClose={() => setPlaying(null)} />
      )}
      {card && open && (
        <Card
          key={open.id + open.kind}
          pkg={pkg}
          node={card}
          kind={open.kind}
          dev={dev}
          reviewTree={g.day?.reviewTrees[card.id]}
          problems={g.problems}
          now={nowDays(g)}
          onMet={(item, seed, how) => setG((x) => recordProblem(x, item, seed, how, nowDays(x)))}
          missedText={missedText}
          onScored={(out) => {
            // applied to the state as it stands after the problems the card has just recorded (onMet)
            if (open.kind === "build" && !Array.isArray(out)) {
              const res = finishLesson(g, card, out, nodes);
              setG((x) => finishLesson(x, card, out, nodes).g);
              flash(res.earned);
            } else {
              const res = finishReview(g, card, out, nodes);
              // the day's research is done and the player is still here: the planner plans the extra time
              // (decision 2026-11-24 "No daily goal")
              setG((x) => { const r = finishReview(x, card, out, nodes).g; return pendingReviews(r).length ? r : studyMore(r, nodes, model, drawOf); });
              if ((Array.isArray(out) ? out : [out]).every((o) => o.pass)) flash(res.earned);
            }
          }}
          onClose={() => setOpen(null)}
        />
      )}
      {/* Prototype only: move the clock on a day, to see what the town does over time. */}
      <button className="ffwd" aria-label="Skip ahead a day" title="Skip ahead a day" onClick={() => setG((x) => advance({ ...x, offsetMs: x.offsetMs + DAY_MS }, nodes, model, drawOf))}>⏩</button>
      {dev && <DevTools g={g} setG={setG} pkg={pkg} nodes={nodes} />}
    </main>
  );
}

/** Developer tools: only with ?dev in the address. Clock, saves, a new town. */
function DevTools({ g, setG, pkg, nodes }: { g: GameState; setG: (f: (x: GameState) => GameState) => void; pkg: ContentPackage; nodes: Node[] }) {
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
        <button onClick={() => { if (armed) { setG(() => newGame(pkg.dag.subject, nodes)); setArmed(false); } else setArmed(true); }}>{armed ? "Erase and restart" : "New town"}</button>
        <button className="ghost" onClick={() => setOpenPanel(false)}>×</button>
      </div>
    </div>
  );
}
