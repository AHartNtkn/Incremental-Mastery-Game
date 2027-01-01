import { useEffect, useMemo, useState } from "react";
import type { ContentPackage, Node } from "../content/schema";
import { normalize } from "../content/schema";
import { Model } from "../core/planner";
import { capOf, collect, minutesUntil, minutesUntilFull, setSkillEconomy, skillEconomy } from "../core/economy";
import {
  DAY_MS, advance, buildReward, learnedCount, nowDays, perMinuteOf, settle, latticeDay, buy, buyCoins, buyMonumentNow, solvePuzzle, canAfford, unstarted, recordProblem, finishLesson, finishReview, lessonChoices, newGame, nowMs, priceNow,
  pendingReviews, researchForecast, reviewReward, type GameState,
} from "../core/game";
import { lasts, soundsOf, type Arriving } from "./Arrival";
import { isQuiet, play, setInstruments, setMusic, setQuiet } from "./sound";
import { lessMotion } from "./motion";
import { Town, type Offer, type PlotView } from "./Town";
import { townOf } from "../content/town";
import { builtDays, monumentNeeds, monumentOpen } from "../content/monuments";
import { Card, inspiration } from "./Card";
import { BuildingCoins, CoinHud, coins, flourishesOf, lookOf, setUpgrades } from "./CoinShop";
import { canBuy, canBuyMonument, coinsShown, setCoinSchedule, setPuzzles, type CoinItem } from "../core/coins";
import { gap } from "../core/puzzles";
import { MonumentPanel, PuzzleCard, monumentLabel } from "./Monument";
import { noSchedule } from "../core/coin-schedule";
import { answerCard, buyCards, cardsWorth, deckOf, dueCards, freshCards } from "../core/cards";
import { FlashCards } from "./FlashCards";
import { countdown, dayBar, researchBar } from "./clock";

const saveKey = (pkg: ContentPackage) => `mastery-town:${pkg.dag.subject}`;

function load(pkg: ContentPackage): GameState {
  try {
    const raw = localStorage.getItem(saveKey(pkg));
    if (raw) {
      const g = JSON.parse(raw) as GameState;
      // a building whose skill the graph no longer has is dropped
      const ids = new Set(pkg.dag.nodes.map((n) => n.id));
      if (g.content === pkg.dag.subject) return { ...g, cards: g.cards ?? {}, sites: Object.fromEntries(Object.entries(g.sites).filter(([id]) => ids.has(id))) };
    }
  } catch {
    /* a fresh town */
  }
  return newGame(pkg.dag.subject, normalize(pkg), cardsWorth(pkg));
}

// One icon per kind of thing that can happen, used on what is offered and on the bar that leads to it.
const ICON = { research: "🔬", build: "🔨", day: "☀", harvest: "🌾" } as const;

type Open = { id: string; kind: "build" | "research"; first: boolean } | null;

export function App({ pkg }: { pkg: ContentPackage }) {
  // The coin schedule comes with the package when one is derived (docs/theory/161), before anything reads a
  // price. Without one, only the openings are offered and the coin side stays hidden.
  const nodes = useMemo(() => normalize(pkg), [pkg]);
  // The town is the subject's town folder, with placeholder art for what it hasn't drawn (src/content/town.ts).
  const town = useMemo(() => townOf(nodes, pkg.town), [nodes, pkg]);
  // What each monument needs built before it opens, read from its puzzle (src/content/monuments.ts).
  const puzzles = pkg.puzzles ?? {};
  const monumentNeedsById = useMemo(() => new Map(town.monuments.map((m) => [m.id, monumentNeeds(m, puzzles, nodes)])), [town, pkg, nodes]); // eslint-disable-line react-hooks/exhaustive-deps
  useMemo(() => {
    setUpgrades(Object.fromEntries(Object.entries(town.plots).map(([id, p]) => [id, p.levels])));
    setCoinSchedule(pkg.schedule ?? noSchedule());
    setSkillEconomy(skillEconomy(nodes, cardsWorth(pkg)));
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
  const [hushed, setHushed] = useState(isQuiet);
  const deck = useMemo(() => deckOf(pkg), [pkg]);
  const [recalling, setRecalling] = useState(false);
  const [playing, setPlaying] = useState<string | null>(null);
  // the building or upgrade arriving now; it starts once its card is closed, and a tap ends it, but moving the view doesn't
  const [arriving, setArriving] = useState<Arriving | undefined>();
  const waiting = !!open;
  const endArrival = () => { if (arriving && !open) setArriving(undefined); };
  useEffect(() => {
    if (!arriving || waiting) return;
    const h = setTimeout(() => setArriving(undefined), lessMotion() ? 0 : lasts(arriving));
    const calls = lessMotion() ? [] : soundsOf(arriving).map(([name, at]) => play(name, at));
    return () => { clearTimeout(h); calls.forEach((off) => off()); };
  }, [arriving, waiting]);

  useEffect(() => {
    // Only while the page is being looked at: a hidden game is not being played, so its town makes no inspiration.
    const h = setInterval(() => { if (!document.hidden) setG((x) => advance(x, nodes, model)); }, 1000);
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
  // A task pays by raising what the buildings make each minute.
  const flash = (perMinute: number) => {
    if (perMinute >= 0.5) setGain({ text: `${ICON.harvest} +${inspiration(perMinute)} a minute`, k: Date.now() });
  };

  const price = priceNow(g);
  // a skill with no problems can't be taught or tested, so nothing is offered on it (src/content/package.ts)
  const reviews = pendingReviews(g).filter((id) => byId.get(id)?.taught);
  const choices = lessonChoices(g, nodes, model).filter((id) => byId.get(id)?.taught);
  const built = nodes.filter((n) => g.sites[n.id] === "built");
  const builtOn = builtDays(g.events);
  // The music gains each neighborhood's instrument with its first building, and there is none while a problem is open.
  const instruments = [...new Set(g.events.flatMap((e) => (e.kind === "lesson" && e.ok && e.node && town.neighborhoodOf[e.node] ? [town.neighborhoodOf[e.node].instrument] : [])))].join();
  useEffect(() => setInstruments(instruments ? instruments.split(",") : []), [instruments]);
  const studying = !!open || !!playing || recalling;
  useEffect(() => { setMusic(!studying); return () => setMusic(false); }, [studying]);
  const cardsDue = dueCards(g, deck).length, cardsNew = freshCards(g, deck).length;
  const ripe = g.purse.center;
  const perMinute = perMinuteOf(g, nodes);
  const untilFull = minutesUntilFull(g.purse, perMinute);
  const collectAll = () => { play("collect"); setGain({ text: `+${inspiration(ripe)}`, k: Date.now() }); setG((x) => { const y = settle(x, nodes); return { ...y, purse: collect(y.purse) }; }); };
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
    let offer: Offer | undefined;
    if (site === "built" && reviews.includes(n.id)) offer = { kind: "research", label: `${ICON.research} +${inspiration(reviewReward(g, n, nodes).perMinute)} a minute` };
    else if (site !== "built" && choices.includes(n.id)) {
      // The whole offer: what it costs and how much more the town then makes each minute. Tapping the book builds.
      const pays = `+${inspiration(buildReward(g, n, nodes).perMinute)} a minute`;
      offer = site === "laid" || price === 0 ? { kind: "build", label: `Free\n${pays}` } : { kind: "build", label: `${inspiration(price)}\n${pays}`, dim: !canAfford(g, n) };
    }
    if (!site && !offer) return [];
    const m = g.mem[n.unit];
    const researching = offer?.kind === "research";
    const next = site === "built" && !researching ? nextResearch.get(n.id) : undefined;
    const bar = m && next !== undefined ? researchBar(g, m.last, next) : undefined;
    return [{
      node: n, state: site === "built" ? "built" : site === "laid" ? "laid" : "plot", offer,
      fill: researching ? 1 : bar?.fill ?? 0, barLabel: bar ? `${ICON.research} ${countdown(bar.left)}` : site === "built" && !researching && forecastDone ? `${ICON.research} –` : undefined,
      flourishes: flourishesOf(g.coins, n.id),
      buyable: coinsShown() && site === "built" && canBuy(g.coins, n.id, learnedCount(g)),
    }];
  });

  const onOffer = (id: string) => {
    setPeek(null);
    setNote(null);
    setMonument(null);
    if (id === "hall") {
      if (ripe >= 0.5) return collectAll();
      return setNote({ title: "Town center", text: `The town's income gathers here. A new day starts in ${countdown(day.left)}, and that's when the day's research is chosen.` });
    }
    if (id.startsWith("monument:")) return setMonument(id.slice(9));
    const n = byId.get(id)!;
    if (g.sites[id] === "built") return setOpen({ id, kind: "research", first: false });
    const paid = unstarted(g);
    if (paid !== undefined && paid !== id)
      return setNote({ title: n.title, text: `First take the lesson you paid for: ${byId.get(paid)!.title}.` });
    if (!canAfford(g, n)) {
      const wait = minutesUntil(g.purse, perMinute, price - g.purse.store);
      return setNote({
        title: n.title,
        text: wait === 0 ? "Collect at the town center to pay for it."
          : Number.isFinite(wait) ? `The town center has enough in ${countdown(wait * 60_000)}. Then collect it.`
          : `It costs ${inspiration(price - g.purse.store - capOf(perMinute))} more than the town center holds. Collect and keep learning: research and new buildings raise the town's income.`,
      });
    }
    const first = g.sites[id] !== "laid";
    if (first) setG((x) => buy(x, n));
    setOpen({ id, kind: "build", first });
  };

  const card = open && byId.get(open.id);

  const buyCoin = (item: CoinItem) => {
    setG((x) => buyCoins(x, nodes, item));
    setArriving({ id: item.node, upgrade: lookOf(item.node, item.look ?? 0).id, k: Date.now() });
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
    <main className="screen" onPointerDownCapture={(e) => { if (!(e.target as Element).closest(".town")) endArrival(); }}>
      <Town
        plots={plots}
        town={town}
        arriving={open ? undefined : arriving}
        still={studying}
        keep={`mastery-town-day:${pkg.dag.subject}`}
        monuments={town.monuments.map((m) => {
          const open = monumentOpen(monumentNeedsById.get(m.id) ?? [], builtOn, latticeDay(nowMs(g)));
          const label = coinsShown() ? monumentLabel(g, m.id, m.puzzle) : undefined;
          const bought = g.coins.monuments.includes(m.id);
          return { id: m.id, open, offer: label ? { kind: bought ? "research" : "build", label, dim: !bought && !canBuyMonument(g.coins, m.id, open) } : undefined };
        })}
        onTap={endArrival}
        onOffer={onOffer}
        onBuilding={(id) => { setNote(null); setPeek(peek?.id === id ? null : { id, x: 0, y: 0 }); }}
        onGround={() => { setPeek(null); setNote(null); setMonument(null); }}
      />
      <div className="hud">
        <div className="purse" aria-live="polite">
          {inspiration(g.purse.store)}
          {ripe >= 0.5 && (
            <button className="collect" onClick={collectAll}>
              {`Collect +${inspiration(ripe)}`}
            </button>
          )}
        </div>
        <div className="rate">
          {built.length === 0 ? "Each skill you learn becomes a building that adds to the town's income."
            : untilFull > 0 ? `${ICON.harvest} +${inspiration(perMinute)} a minute. The town center is full in ${countdown(untilFull * 60_000)}`
            : `${ICON.harvest} +${inspiration(perMinute)} a minute. The town center is full: collect to keep it filling.`}
        </div>
        <div className="daybar" title="A new day brings the day's new plots and research">
          <span className="meter"><i style={{ width: `${100 * day.fill}%` }} /></span>
          <span className="rate">{`${ICON.day} New day in ${countdown(day.left)}`}</span>
        </div>
        {(cardsDue > 0 || cardsNew > 0) && (
          <button onClick={() => { setPeek(null); setNote(null); setMonument(null); setRecalling(true); }}>
            {`🃏 ${[cardsDue && `${cardsDue} to recall`, cardsNew && `${cardsNew} new`].filter(Boolean).join(", ")}`}
          </button>
        )}
        {coinsShown() && <CoinHud g={g} nodes={nodes} />}
        {gain && <div key={gain.k} className="gain">{gain.text}</div>}
      </div>
      {peek && byId.get(peek.id) && (
        <div className="peek" role="status">
          <b>{byId.get(peek.id)!.title}</b>
          <span>{peekText(peek.id)}</span>
          {g.sites[peek.id] === "built" && coinsShown() && (
            <BuildingCoins g={g} nodes={nodes} n={byId.get(peek.id)!} reviewAdds={reviewReward(g, byId.get(peek.id)!, nodes).coinsPerHour} onBuy={buyCoin} />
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
        <PuzzleCard pkg={pkg} puzzle={puzzles[playing]}
          onSolved={(scores) => setG((x) => solvePuzzle(x, nodes, playing, scores))}
          onClose={() => setPlaying(null)} />
      )}
      {recalling && (
        <FlashCards g={g} deck={deck} nodes={nodes} wordsPerMinute={pkg.players?.wordsPerMinute}
          onBuy={(ids) => setG((x) => buyCards(x, ids, nodes))}
          onAnswer={(id, ok, grade) => { const next = answerCard(g, id, ok, grade, nodes); setG((x) => answerCard(x, id, ok, grade, nodes)); flash(perMinuteOf(next, nodes) - perMinuteOf(g, nodes)); }}
          onClose={() => setRecalling(false)} />
      )}
      {card && open && (
        <Card
          key={open.id + open.kind}
          pkg={pkg}
          node={card}
          kind={open.kind}
          met={g.problems[card.id] ?? {}}
          now={nowDays(g)}
          onMet={(id, how) => setG((x) => recordProblem(x, card.id, id, how, nowDays(x)))}
          missedText={missedText}
          onScored={(out) => {
            // applied to the state as it stands after the problems the card has just recorded (onMet)
            if (open.kind === "build" && !Array.isArray(out)) {
              const res = finishLesson(g, card, out, nodes);
              setG((x) => finishLesson(x, card, out, nodes).g);
              if (out.pass && lessMotion()) flash(res.perMinute);
              else if (out.pass) setArriving({ id: card.id, label: `${ICON.harvest} +${inspiration(res.perMinute)} a minute`, k: Date.now() });
            } else {
              const res = finishReview(g, card, out, nodes);
              setG((x) => finishReview(x, card, out, nodes).g);
              if ((Array.isArray(out) ? out : [out]).every((o) => o.pass)) flash(res.perMinute);
            }
          }}
          onClose={() => setOpen(null)}
        />
      )}
      <button className="corner mute" aria-pressed={hushed} aria-label="Sound off" title={hushed ? "Sound on" : "Sound off"} onClick={() => { setQuiet(!hushed); setHushed(!hushed); }}>{hushed ? "🔇" : "🔉"}</button>
      {/* Prototype only: move the clock on a day, to see what the town does over time. */}
      <button className="corner ffwd" aria-label="Skip ahead a day" title="Skip ahead a day" onClick={() => setG((x) => advance({ ...x, offsetMs: x.offsetMs + DAY_MS }, nodes, model))}>⏩</button>
      {dev && <DevTools g={g} setG={setG} pkg={pkg} nodes={nodes} onArrive={() => {
        const last = g.events.filter((e) => e.kind === "lesson" && e.ok && e.node && byId.has(e.node)).at(-1);
        if (last) setArriving({ id: last.node!, label: `${ICON.harvest} +${inspiration(last.perMinute ?? 0)} a minute`, k: Date.now() });
      }} />}
    </main>
  );
}

/** Developer tools: only with ?dev in the address. Clock, saves, a new town. */
function DevTools({ g, setG, pkg, nodes, onArrive }: { onArrive: () => void; g: GameState; setG: (f: (x: GameState) => GameState) => void; pkg: ContentPackage; nodes: Node[] }) {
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
        <button onClick={onArrive}>Replay the last building's arrival</button>
      </div>
      <div className="row">
        <button onClick={() => {
          const a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([JSON.stringify(g)], { type: "application/json" }));
          a.download = `town-${new Date(nowMs(g)).toISOString().slice(0, 10)}.json`;
          a.click();
        }}>Export</button>
        <label className="filebtn">Import<input type="file" accept="application/json" onChange={(e) => e.target.files?.[0]?.text().then((t) => setG(() => JSON.parse(t)))} /></label>
        <button onClick={() => { if (armed) { setG(() => newGame(pkg.dag.subject, nodes, cardsWorth(pkg))); setArmed(false); } else setArmed(true); }}>{armed ? "Erase and restart" : "New town"}</button>
        <button className="ghost" onClick={() => setOpenPanel(false)}>×</button>
      </div>
    </div>
  );
}
