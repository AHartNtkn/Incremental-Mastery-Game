// What coins buy, on the screen (design.md A8; coins.ts). Each building has its own upgrades, bought one at a
// time in any order the player picks; each multiplies the building's coin production. An upgrade's button shows
// its price, what it adds to the building's coins an hour, and, if it can't be bought yet, what it waits for:
// skills still to learn, or coins. Nothing here changes the state except through the buy
// callback.

import { learnedCount, learnedIn, nowLattice, type GameState } from "../core/game";
import { buildingIncome, income, levelGain, maxLevel, nextLevel, price, threshold, unlocked, type CoinItem } from "../core/coins";
import type { Flourish, Node } from "../content/schema";

export const coins = (x: number) => `${(Math.round(x) || 0).toLocaleString()} 🪙`;

/** Each building's own upgrades (game/content/<subject>/town/buildings/<node>/building.json, through the town),
 *  picked by the player in any order. Set when a content package loads. */
let UPGRADES: Record<string, Flourish[]> = {};
export const setUpgrades = (byNode: Record<string, Flourish[]>) => { UPGRADES = byNode; };
export const lookOf = (id: string, i: number): Flourish => UPGRADES[id]?.[i] ?? { id: `upgrade-${i + 1}`, icon: "✿", name: `Upgrade ${i + 1}` };
/** A building's upgrades on the town, in the order bought. */
export const flourishesOf = (c: { looks: Record<string, number[]> }, id: string): Flourish[] => (c.looks[id] ?? []).map((i) => lookOf(id, i));

const perHour = (perDay: number) => perDay / 24;

/** A building's next upgrade: a choice of every upgrade not yet picked, all at the one price (only the count
 *  matters; the player picks which). */
export function LevelButton({ g, nodes, n, item, onBuy }: { g: GameState; nodes: Node[]; n: Node; item: CoinItem; onBuy: (item: CoinItem) => void }) {
  const cost = price(item, g.coins);
  const adds = levelGain(g.coins, g.mem, nodes, n, learnedIn(g), nowLattice(g));
  const picks = Array.from({ length: maxLevel() }, (_, i) => i).filter((i) => !(g.coins.looks[n.id] ?? []).includes(i));
  const label = (look: number) => { const f = lookOf(n.id, look); return `${f.icon} ${f.name}`; };
  const learned = learnedCount(g);
  const locked = !unlocked(item, learned);
  const short = g.coins.m < cost;
  const head = locked
    ? `🔒 learn ${threshold(item) - learned} more skill${threshold(item) - learned === 1 ? "" : "s"} first`
    : `${coins(cost)} · +${coins(perHour(adds))} an hour${short ? ` · ${coins(cost - g.coins.m)} to go` : ""}`;
  return (
    <div className="levels">
      <small>{`Next upgrade, pick one: ${head}`}</small>
      <div className="picks">
        {picks.map((look) => (
          <button key={look} className={`buy${locked ? " locked" : ""}`} disabled={locked || short} onClick={() => onBuy({ ...item, look })}>{label(look)}</button>
        ))}
      </div>
    </div>
  );
}

/** The coin line of the counter: coins held, and what is arriving now. */
export function CoinHud({ g, nodes }: { g: GameState; nodes: Node[] }) {
  if (!nodes.some((n) => g.sites[n.id] === "built")) return null;
  const y = income(g.coins, g.mem, nodes, learnedIn(g), nowLattice(g));
  return (
    <div className="coinhud">
      <div className="coinrow">
        <b>{coins(g.coins.m)}</b>
        <span className="rate">{`+${coins(perHour(y))} an hour`}</span>
      </div>
    </div>
  );
}

/** A building's coin panel: what it produces now, what a review would add, and its next upgrade. */
export function BuildingCoins({ g, nodes, n, reviewAdds, onBuy }: { g: GameState; nodes: Node[]; n: Node; reviewAdds: number; onBuy: (item: CoinItem) => void }) {
  const own = buildingIncome(g.coins, g.mem, nodes, n, learnedIn(g), nowLattice(g));
  const next = nextLevel(g.coins, n.id);
  return (
    <div className="shop">
      <span>{`🏭 +${coins(perHour(own))} an hour${Math.round(perHour(reviewAdds)) > 0 ? `. A review adds +${coins(perHour(reviewAdds))}` : ""}`}</span>
      {next ? <LevelButton g={g} nodes={nodes} n={n} item={next} onBuy={onBuy} /> : <span>{`All ${maxLevel()} upgrades built.`}</span>}
    </div>
  );
}
