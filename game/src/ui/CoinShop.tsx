// What coins buy, on the screen (note 85; game/README.md choice 14). Each building has its own
// line of levels: every level is the building's next flourish and multiplies what it produces.
// A level's button shows its price, what it adds to production an hour, and, if it can't be
// bought yet, when it can: the coins it waits for at today's income, or the knowledge it still
// needs and what adds knowledge (note 76 §4 item 9). Nothing here changes the state except
// through the buy callback.

import { DAY_MS, nowLattice, type GameState } from "../core/game";
import { buildingIncome, maxLevel, income, levelGain, nextLevel, price, threshold, unlocked, type CoinItem } from "../core/coins";
import type { Flourish, Node } from "../content/schema";
import { countdown } from "./clock";

export const coins = (x: number) => `${(Math.round(x) || 0).toLocaleString()} 🪙`;
export const KNOWLEDGE = "📚";

/** Each building's own upgrades (game/content/<subject>/town/buildings/<node>/building.json, through the town):
 *  level 1 opens the workshop (the first entry); every later level is one upgrade, picked by the player in any
 *  order. Set when a content package loads. */
let UPGRADES: Record<string, Flourish[]> = {};
export const setUpgrades = (byNode: Record<string, Flourish[]>) => { UPGRADES = byNode; };
const WORKSHOP_FALLBACK: Flourish = { id: "workshop", icon: "🏭", name: "Open the workshop" };
export const workshop = (id: string) => UPGRADES[id]?.[0] ?? WORKSHOP_FALLBACK;
export const lookOf = (id: string, i: number) => UPGRADES[id]?.[i] ?? { id: `level-${i}`, icon: "✿", name: `Upgrade ${i}` };
/** A building's upgrades on the town: the workshop once open, then the picked ones in the order bought. */
export const flourishesOf = (c: { levels: Record<string, number>; looks: Record<string, number[]> }, id: string): Flourish[] =>
  (c.levels[id] ?? 0) > 0 ? [workshop(id), ...(c.looks[id] ?? []).map((i) => lookOf(id, i))] : [];

const perHour = (perDay: number) => perDay / 24;
const wait = (days: number) => (Number.isFinite(days) ? countdown(days * DAY_MS) : "–");

/** A building's next level: the opening as one button, then a choice of every flourish not yet picked, all
 *  at the level's one price (only the count of levels matters; the player picks which). */
export function LevelButton({ g, nodes, n, item, onBuy }: { g: GameState; nodes: Node[]; n: Node; item: CoinItem; onBuy: (item: CoinItem) => void }) {
  const t = nowLattice(g);
  const cost = price(item, g.coins);
  const adds = perHour(levelGain(g.coins, g.mem, n, t));
  const picks = item.level === 1 ? [undefined] : Array.from({ length: maxLevel() - 1 }, (_, i) => i + 1).filter((i) => !(g.coins.looks[n.id] ?? []).includes(i));
  const label = (look?: number) => { const f = look === undefined ? workshop(n.id) : lookOf(n.id, look); return `${f.icon} ${f.name}`; };
  const locked = !unlocked(item, g.coins);
  const short = g.coins.m < cost;
  const y = income(g.coins, g.mem, nodes, t);
  const head = locked
    ? `🔒 ${Math.ceil(threshold(item) - g.coins.L).toLocaleString()} more ${KNOWLEDGE}, from research and lessons on any building`
    : `${cost < 0.5 ? "free" : coins(cost)} · +${coins(adds)} an hour${short ? ` · in ${wait(y > 0 ? (cost - g.coins.m) / y : Infinity)}` : ""}`;
  return (
    <div className="levels">
      <small>{item.level === 1 ? head : `Next upgrade, pick one: ${head}`}</small>
      <div className="picks">
        {picks.map((look) => (
          <button key={look ?? 0} className={`buy${locked ? " locked" : ""}`} disabled={locked || short} onClick={() => onBuy({ ...item, look })}>{label(look)}</button>
        ))}
      </div>
    </div>
  );
}

/** The coin line of the counter: coins held, income and knowledge. */
export function CoinHud({ g, nodes }: { g: GameState; nodes: Node[] }) {
  if (!nodes.some((n) => g.sites[n.id] === "built")) return null;
  const y = income(g.coins, g.mem, nodes, nowLattice(g));
  return (
    <div className="coinhud">
      <div className="coinrow">
        <b>{coins(g.coins.m)}</b>
        <span className="rate">{y > 0 ? `+${coins(perHour(y))} an hour` : "Open a workshop to earn."}</span>
        <span className="rate" title="Knowledge: what lessons and research add up to">{`${KNOWLEDGE} ${Math.floor(g.coins.L).toLocaleString()}`}</span>
      </div>
    </div>
  );
}

/** A building's coin panel: what it produces, what its next research adds, and its next level. */
export function BuildingCoins({ g, nodes, n, researchAdds, onBuy }: { g: GameState; nodes: Node[]; n: Node; researchAdds?: number; onBuy: (item: CoinItem) => void }) {
  const own = buildingIncome(g.coins, g.mem, n, nowLattice(g));
  const next = nextLevel(g.coins, n.id);
  return (
    <div className="shop">
      {own > 0 && <span>{`🏭 +${coins(perHour(own))} an hour${researchAdds && perHour(researchAdds) >= 0.5 ? `, next research adds +${coins(perHour(researchAdds))}` : ""}`}</span>}
      {next ? <LevelButton g={g} nodes={nodes} n={n} item={next} onBuy={onBuy} /> : <span>{`All ${maxLevel()} levels built.`}</span>}
    </div>
  );
}
