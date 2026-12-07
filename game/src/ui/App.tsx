import { useEffect, useMemo, useState } from "react";
import type { ContentPackage, Node } from "../content/schema";
import { normalize, resolveItem } from "../content/schema";
import { Model } from "../core/planner";
import { collect, daysUntil, isRipe, nextRipe, rates, ripe as ripeOf, setSkillEconomy, skillEconomy, TUNING } from "../core/economy";
import {
  DAY_MS, advance, buildReward, nowDays, perDayOf, settle, learnedIn, latticeDay, buy, buyCoins, buyMonumentNow, solvePuzzle, canAfford, unstarted, recordProblem, finishLesson, finishReview, lessonChoices, newGame, nowMs, priceNow,
  pendingReviews, researchForecast, reviewReward, type GameState,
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
import { countdown, dayBar, researchBar } from "./clock";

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
const ICON = { research: "🔬", build: "🔨", day: "☀", harvest: "🌾" } as const;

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
  const byId = useMemo(() => new Map(nodes.map((n) => [n.id, n])), [nodes]);
  const dev = useMemo(() => new URLSearchParams(location.search).has("dev"), []);
  const [g, setG] = useState<GameState>(() => advance(load(pkg), nodes, model));
  const [open, setOpen] = useState<Open>(null);
  const [peek, setPeek] = useState<{ id: string; x: number; y: number } | null>(null);
  const [gain, setGain] = useState<{ text: string; k: number } | null>(null);
  const [note, setNote] = useState<{ title: string; text: string } | null>(null);
  const [monument, setMonument] = useState<string | null>(null);
  const [playing, setPlaying] = useState<string | null>(null);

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
  // A task pays by raising what the buildings make each day.
  const flash = (perDay: number) => {
    if (perDay >= 0.5) setGain({ text: `${ICON.harvest} +${inspiration(perDay)} a day`, k: Date.now() });
  };

  const price = priceNow(g);
  const reviews = pendingReviews(g);
  const choices = lessonChoices(g, nodes, model);
  const built = nodes.filter((n) => g.sites[n.id] === "built");
  const builtOn = builtDays(g.events);
  const ripe = ripeOf(g.purse);
  const rateById = rates(nodes, g.sites, g.mem);
  const perDay = perDayOf(g, nodes);
  const nextHarvest = nextRipe(g.purse, rateById);
  const day = dayBar(g);
  // When each building's research next comes (core/game.ts researchForecast): replayed one
  // day per slice whenever the state the planner reads changes; the last answer stays up meanwhile.
  const [nextResearch, setNextResearch] = useState<Map<string, number>>(new Map());
  const [forecastDone, setForecastDone] = useState(false);
  useEffect(() => {
    const it = researchForecast(g, nodes, model);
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
    const harvest = g.purse.harvests[n.id];
    if (site === "built" && reviews.includes(n.id)) bubble = { kind: "research", label: `${ICON.research} ${ICON.harvest} +${inspiration(reviewReward(g, n, nodes).perDay)} a day` };
    else if (site === "built" && harvest && isRipe(harvest)) bubble = { kind: "harvest", label: `${ICON.harvest} +${inspiration(harvest.amount)}` };
    else if (site !== "built" && choices.includes(n.id)) {
      // The bubble is the whole offer: what it costs and how much more the town then makes each day. Tapping it builds.
      const pays = `${ICON.harvest} +${inspiration(buildReward(g, n, nodes).perDay)} a day`;
      bubble = site === "laid" || price === 0 ? { kind: "build", label: `${ICON.build} free → ${pays}` } : { kind: "build", label: `${ICON.build} ${inspiration(price)} → ${pays}`, dim: !canAfford(g, n) };
    }
    if (!site && !bubble) return [];
    const m = g.mem[n.unit];
    const researching = bubble?.kind === "research";
    const next = site === "built" && !researching ? nextResearch.get(n.id) : undefined;
    const bar = m && next !== undefined ? researchBar(g, m.last, next) : undefined;
    // The harvest bar, apart from the research bar: it fills over a day and then waits to be collected.
    const filled = harvest?.filled ?? 0, harvestLeft = (TUNING.ripenDays - filled) * DAY_MS;
    return [{
      node: n, state: site === "built" ? "built" : site === "laid" ? "laid" : "plot", bubble,
      fill: researching ? 1 : bar?.fill ?? 0, barLabel: bar ? `${ICON.research} ${countdown(bar.left)}` : site === "built" && !researching && forecastDone ? `${ICON.research} –` : undefined,
      harvestFill: site === "built" ? filled / TUNING.ripenDays : undefined,
      harvestLabel: site === "built" && rateById[n.id] !== undefined ? (harvestLeft > 0 ? `${ICON.harvest} ${countdown(harvestLeft)}` : `${ICON.harvest} ready`) : undefined,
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
    const n = byId.get(id)!;
    if (g.sites[id] === "built") {
      if (reviews.includes(id)) return setOpen({ id, kind: "research", first: false });
      const h = g.purse.harvests[id];
      if (!h || !isRipe(h)) return;
      setGain({ text: `+${inspiration(h.amount)}`, k: Date.now() });
      return setG((x) => { const y = settle(x, nodes); return { ...y, purse: collect(y.purse, id) }; });
    }
    const paid = unstarted(g);
    if (paid !== undefined && paid !== id)
      return setNote({ title: n.title, text: `First take the lesson you paid for: ${byId.get(paid)!.title}.` });
    if (!canAfford(g, n)) {
      const wait = daysUntil(g.purse, rateById, price - g.purse.store);
      return setNote({
        title: n.title,
        text: wait === 0 ? "Collect the harvests that are ready to pay for it."
          : Number.isFinite(wait) ? `Enough is harvested within ${countdown(wait * DAY_MS)}. Then collect it.`
          : `It needs ${inspiration(price - g.purse.store - ripe)} more than the next harvests bring. They come in every day, and research makes them bigger.`,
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
        onBubble={onBubble}
        onBuilding={(id) => { setNote(null); setPeek(peek?.id === id ? null : { id, x: 0, y: 0 }); }}
        onGround={() => { setPeek(null); setNote(null); setMonument(null); }}
      />
      <div className="hud">
        <div className="purse" aria-live="polite">
          {inspiration(g.purse.store)}
          {ripe >= 0.5 && (
            <button className="collect" onClick={() => { setGain({ text: `+${inspiration(ripe)}`, k: Date.now() }); setG((x) => { const y = settle(x, nodes); return { ...y, purse: collect(y.purse) }; }); }}>
              {`Collect +${inspiration(ripe)}`}
            </button>
          )}
        </div>
        <div className="rate">
          {built.length === 0 ? "Each skill you learn becomes a building that makes inspiration every day."
            : Number.isFinite(nextHarvest) ? `${ICON.harvest} +${inspiration(perDay)} a day. Next harvest in ${countdown(nextHarvest * DAY_MS)}`
            : `${ICON.harvest} +${inspiration(perDay)} a day. Collect your harvests to start the next ones.`}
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
          problems={g.problems}
          now={nowDays(g)}
          learned={learnedIn(g)}
          onMet={(item, seed, how) => setG((x) => recordProblem(x, item, seed, how, nowDays(x)))}
          missedText={missedText}
          onScored={(out) => {
            // applied to the state as it stands after the problems the card has just recorded (onMet)
            if (open.kind === "build" && !Array.isArray(out)) {
              const res = finishLesson(g, card, out, nodes);
              setG((x) => finishLesson(x, card, out, nodes).g);
              flash(res.perDay);
            } else {
              const res = finishReview(g, card, out, nodes);
              setG((x) => finishReview(x, card, out, nodes).g);
              if ((Array.isArray(out) ? out : [out]).every((o) => o.pass)) flash(res.perDay);
            }
          }}
          onClose={() => setOpen(null)}
        />
      )}
      {/* Prototype only: move the clock on a day, to see what the town does over time. */}
      <button className="ffwd" aria-label="Skip ahead a day" title="Skip ahead a day" onClick={() => setG((x) => advance({ ...x, offsetMs: x.offsetMs + DAY_MS }, nodes, model))}>⏩</button>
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
