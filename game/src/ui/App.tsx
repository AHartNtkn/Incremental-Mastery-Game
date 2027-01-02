import { useEffect, useMemo, useRef, useState } from "react";
import type { ContentPackage, Node } from "../content/schema";
import { normalize } from "../content/schema";
import { Model } from "../core/planner";
import { setSkillEconomy, skillEconomy, skillPrice, START_COINS, TUNING, starters } from "../core/economy";
import {
  DAY_MS, advance, bonusNow, buildReward, endTutorial, find, nowDays, perMinuteOf, latticeDay, buy, buyCoins, buyMonumentNow, solvePuzzle, canAfford, unstarted, recordProblem, finishLesson, finishReview, lessonChoices, newGame, nowMs, practiceDay, priceNow,
  pendingReviews, researchForecast, reviewReward, type GameState,
} from "../core/game";
import { lasts, soundsOf, type Arriving } from "./Arrival";
import { isQuiet, play, setInstruments, setMusic, setQuiet } from "./sound";
import { lessMotion } from "./motion";
import { Town, type CardsView, type Offer, type PlotView } from "./Town";
import { townOf } from "../content/town";
import { builtDays, monumentNeeds, monumentOpen } from "../content/monuments";
import { Card } from "./Card";
import { BuildingCoins, coins, flourishesOf, lookOf, setUpgrades } from "./CoinShop";
import { canBuy, canBuyMonument, newCoins, setCoinSchedule, setPuzzles, type CoinItem } from "../core/coins";
import { gap } from "../core/puzzles";
import { MonumentPanel, PuzzleCard, monumentLabel } from "./Monument";
import { noSchedule } from "../core/coin-schedule";
import { answerCard, buyCards, cardStates, cardsReward, cardsWorth, deckOf, dueCards, freshCards, nextGroup, priceOf } from "../core/cards";
import { nextInterval } from "../core/memory";
import { FlashCards, toLearn, toRecall, type Turn } from "./FlashCards";
import { Tutorial } from "./Tutorial";
import { countdown, dayBar, researchBar } from "./clock";

const saveKey = (pkg: ContentPackage) => `mastery-town:${pkg.dag.subject}`;

function load(pkg: ContentPackage, nodes: Node[]): GameState {
  try {
    const raw = localStorage.getItem(saveKey(pkg));
    if (raw) {
      const g = JSON.parse(raw) as GameState;
      // a building whose skill the graph no longer has is dropped
      const ids = new Set(pkg.dag.nodes.map((n) => n.id));
      const sites = Object.fromEntries(Object.entries(g.sites).filter(([id]) => ids.has(id)));
      // a town from before the tutorial starts with enough for a few skills, at its own prices
      const coins = g.told ? g.coins : { ...(g.found ? g.coins : newCoins()), m: 5 * skillPrice(Object.keys(sites).length) };
      if (g.content === pkg.dag.subject) return { ...g, cards: g.cards ?? {}, sites, coins, found: g.found ?? [], told: g.told ?? (Object.keys(sites).length ? ["start", "built", "review"] : []) };
    }
  } catch {
    /* a fresh town */
  }
  return newGame(pkg.dag.subject, nodes, cardsWorth(pkg));
}

// One icon per kind of thing that can happen, used on what is offered and on the bar that leads to it.
const ICON = { research: "🔬", build: "🔨", day: "☀" } as const;

type Open = { id: string; kind: "build" | "research"; first: boolean } | null;

export function App({ pkg }: { pkg: ContentPackage }) {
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
  const [g, setG] = useState<GameState>(() => advance(load(pkg, nodes), nodes, model));
  const [open, setOpen] = useState<Open>(null);
  const [peek, setPeek] = useState<{ id: string; x: number; y: number } | null>(null);
  const [gain, setGain] = useState<{ text: string; k: number } | null>(null);
  const [note, setNote] = useState<{ title: string; text: string } | null>(null);
  const [monument, setMonument] = useState<string | null>(null);
  const [hushed, setHushed] = useState(isQuiet);
  const deck = useMemo(() => deckOf(pkg), [pkg]);
  const cardById = useMemo(() => new Map(deck.map((c) => [c.id, c])), [deck]);
  const [recalling, setRecalling] = useState<{ name: string; turns: Turn[] } | null>(null);
  const [look, setLook] = useState<{ x: number; y: number; k: number }>();
  const [anew, setAnew] = useState(false);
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

  const touched = useRef(Date.now());
  useEffect(() => {
    // Only while the game is being played: a hidden page, or one left alone for a while, makes no coins.
    const here = () => { touched.current = Date.now(); }, signs = ["pointerdown", "pointermove", "keydown", "wheel"] as const;
    for (const e of signs) addEventListener(e, here, { capture: true, passive: true });
    const h = setInterval(() => { if (!document.hidden && Date.now() - touched.current < TUNING.idleMinutes * 60_000) setG((x) => advance(x, nodes, model)); }, 1000);
    return () => { clearInterval(h); for (const e of signs) removeEventListener(e, here, { capture: true }); };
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
    if (perMinute >= 0.5) setGain({ text: `+${coins(perMinute)} a minute`, k: Date.now() });
  };

  const price = priceNow(g), start = starters(nodes, deck);
  // a skill with no problems can't be taught or tested, so nothing is offered on it (src/content/package.ts)
  const reviews = pendingReviews(g).filter((id) => byId.get(id)?.taught);
  const choices = lessonChoices(g, nodes, model, start).filter((id) => byId.get(id)?.taught);
  const built = nodes.filter((n) => g.sites[n.id] === "built");
  const builtOn = builtDays(g.events);
  // The music gains each neighborhood's instrument with its first building, and there is none while a problem is open.
  const instruments = [...new Set(g.events.flatMap((e) => (e.kind === "lesson" && e.ok && e.node && town.neighborhoodOf[e.node] ? [town.neighborhoodOf[e.node].instrument] : [])))].join();
  useEffect(() => setInstruments(instruments ? instruments.split(",") : []), [instruments]);
  // the part of the tutorial to read now, once nothing else has the player's eye
  const busy = !!open || !!playing || !!recalling || !!arriving;
  const part = !g.told.includes("start") ? "start" as const : busy ? undefined
    : built.length > 0 && !g.told.includes("built") ? "built" as const
    : (reviews.length > 0 || dueCards(g, deck).length > 0) && !g.told.includes("review") ? "review" as const : undefined;
  const studying = !!open || !!playing || !!recalling || !!part;
  useEffect(() => { setMusic(!studying); return () => setMusic(false); }, [studying]);
  const perMinute = perMinuteOf(g, nodes);
  // The first time something hidden in town is found, it pays a few coins.
  const onFound = (name: string) => {
    if (part || g.found.includes(name)) return;
    play("collect");
    setGain({ text: `+${coins(bonusNow(g))}`, k: Date.now() });
    setG((x) => find(x, nodes, name));
  };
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
    if (site === "built" && reviews.includes(n.id)) offer = { kind: "research", label: `${ICON.research} +${coins(reviewReward(g, n, nodes))} a minute` };
    else if (site !== "built" && choices.includes(n.id)) {
      // The whole offer: what it costs and how much more the town then makes each minute. Tapping the book builds.
      const pays = `+${coins(buildReward(g, n, nodes))} a minute`;
      offer = site === "laid" ? { kind: "build", label: `Free\n${pays}` } : { kind: "build", label: `${coins(price)}\n${pays}`, dim: !canAfford(g, n) };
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
      buyable: site === "built" && canBuy(g.coins, n.id),
    }];
  });

  // The flash cards, by the place in town they stand in: how each looks, and what the place offers. Recalling comes first.
  const states = cardStates(g, deck);
  const cardsAt = (place: string) => Object.keys(town.cards[place].at).flatMap((id) => cardById.get(id) ?? []);
  const cardViews: CardsView[] = Object.keys(town.cards).map((id) => {
    const here = cardsAt(id), due = here.filter((c) => states.get(c.id) === "due").length, next = freshCards(g, here)[0];
    let offer: Offer | undefined;
    if (due) offer = { kind: "research", label: `${due} to recall` };
    else if (next) {
      const group = nextGroup(g, here), ids = group.length ? group : [next.id], price = priceOf(g, ids);
      offer = { kind: "build", label: `${ids.length} new: ${price ? coins(price) : "paid"}\n+${coins(cardsReward(g, ids, nodes))} a minute`, dim: !group.length };
    }
    return { id, states: new Map(here.flatMap((c) => { const s = states.get(c.id); return s ? [[c.id, s] as const] : []; })), offer };
  });
  const onCard = (place: string, id: string) => {
    setPeek(null); setNote(null); setMonument(null);
    const { name } = town.cards[place], here = cardsAt(place), state = states.get(id);
    const begin = (turns: Turn[]) => setRecalling({ name, turns });
    if (state === "due") return begin(toRecall(dueCards(g, here).sort((a, b) => Number(b.id === id) - Number(a.id === id))));
    const m = g.cards[id];
    // what it asks, without its answer: seeing that now would spoil the next check
    const days = m ? Math.ceil(m.last + nextInterval(m.s) - practiceDay(g).at) : 0;
    if (m) return setNote({ title: cardById.get(id)!.asks[0].replace("{a}", "?"), text: `You know this one. It comes up again ${days > 1 ? `in ${days} days` : "tomorrow"}.` });
    const group = nextGroup(g, here, id);
    if (!group.length) return setNote({ title: name, text: shortOf(priceOf(g, [id])) });
    setG((x) => buyCards(x, group, nodes));
    begin(toLearn(group.map((c) => cardById.get(c)!)));
  };
  const shortOf = (price: number) => { const short = price - g.coins.m; return `${coins(short)} to go${perMinute > 0 ? `, ${countdown((short / perMinute) * 60_000)} of play at the town's income now` : ""}.`; };

  const onOffer = (id: string) => {
    setPeek(null);
    setNote(null);
    setMonument(null);
    if (id === "hall") {
      return setNote({ title: "Town center", text: `A new day starts in ${countdown(day.left)}, and that's when the day's research is chosen.` });
    }
    if (id.startsWith("monument:")) return setMonument(id.slice(9));
    const n = byId.get(id)!;
    if (g.sites[id] === "built") return setOpen({ id, kind: "research", first: false });
    const paid = unstarted(g);
    if (paid !== undefined && paid !== id)
      return setNote({ title: n.title, text: `First take the lesson you paid for: ${byId.get(paid)!.title}.` });
    if (!canAfford(g, n)) {
      return setNote({ title: n.title, text: `${shortOf(price)} ${reviews.length ? "Research" : "Upgrades"} will raise it.` });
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
      if (reviews.includes(id)) return "Research is ready. It makes no coins until that is done.";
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
          const label = monumentLabel(g, m.id, m.puzzle);
          const bought = g.coins.monuments.includes(m.id);
          return { id: m.id, open, offer: label ? { kind: bought ? "research" : "build", label, dim: !bought && !canBuyMonument(g.coins, m.id, open) } : undefined };
        })}
        cards={cardViews}
        look={look}
        onCard={onCard}
        onTap={endArrival}
        onOffer={onOffer}
        onFound={onFound}
        onBuilding={(id) => { setNote(null); setPeek(peek?.id === id ? null : { id, x: 0, y: 0 }); }}
        onGround={() => { setPeek(null); setNote(null); setMonument(null); }}
      />
      <div className="hud">
        <div className="purse" aria-live="polite">
          {coins(g.coins.m)}
        </div>
        <div className="rate">
          {`+${coins(perMinute)} a minute${reviews.length ? `. ${reviews.length === 1 ? "1 building is" : `${reviews.length} buildings are`} waiting for you` : ""}`}
        </div>
        <div className="daybar" title="A new day brings the day's new plots and research">
          <span className="meter"><i style={{ width: `${100 * day.fill}%` }} /></span>
          <span className="rate">{`${ICON.day} New day in ${countdown(day.left)}`}</span>
        </div>
        {gain && <div key={gain.k} className="gain">{gain.text}</div>}
      </div>
      {peek && byId.get(peek.id) && (
        <div className="peek" role="status">
          <b>{byId.get(peek.id)!.title}</b>
          <span>{peekText(peek.id)}</span>
          {g.sites[peek.id] === "built" && (
            <BuildingCoins g={g} nodes={nodes} n={byId.get(peek.id)!} onBuy={buyCoin} />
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
        <FlashCards name={recalling.name} turns={recalling.turns} wordsPerMinute={pkg.players?.wordsPerMinute}
          onAnswer={(id, ok, grade) => { const next = answerCard(g, id, ok, grade, nodes); setG((x) => answerCard(x, id, ok, grade, nodes)); flash(perMinuteOf(next, nodes) - perMinuteOf(g, nodes)); }}
          onClose={() => setRecalling(null)} />
      )}
      {part && <Tutorial key={part} part={part} plot={town.plots[part === "start" ? start[0] : built[0]?.id ?? nodes[0].id]} card={Object.values(town.cards)[0]?.looks.open.art}
        onDone={() => {
          // the first cards are the next thing to buy, so they are shown
          const beds = part === "built" && cardViews.flatMap((v) => Object.entries(town.cards[v.id].at).filter(([id]) => v.states.get(id) === "open").slice(0, 1).map(([, at]) => at))[0];
          if (beds) setLook({ ...beds, k: Date.now() });
           if (part === "start") { play("collect"); setGain({ text: `+${coins(START_COINS)}`, k: Date.now() }); } setG((x) => endTutorial(x, part)); }} />}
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
              else if (out.pass) setArriving({ id: card.id, label: `+${coins(res.perMinute)} a minute`, k: Date.now() });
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
      {/* Prototype only: a new town from the tutorial on, after a second tap. */}
      <button className="corner anew" aria-label="Start a new town" title="Start a new town" onBlur={() => setAnew(false)}
        onClick={() => { if (!anew) return setAnew(true); setAnew(false); setOpen(null); setPeek(null); setNote(null); setG(() => advance(newGame(pkg.dag.subject, nodes, cardsWorth(pkg)), nodes, model)); }}>{anew ? "New town?" : "🌱"}</button>
      {dev && <DevTools g={g} setG={setG} pkg={pkg} nodes={nodes} onArrive={() => {
        const last = g.events.filter((e) => e.kind === "lesson" && e.ok && e.node && byId.has(e.node)).at(-1);
        if (last) setArriving({ id: last.node!, label: `+${coins(last.perMinute ?? 0)} a minute`, k: Date.now() });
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
