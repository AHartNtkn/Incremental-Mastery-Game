// Coins on the screen, and the upgrades they buy (design.md A8; coins.ts). Each building has its own upgrades, bought one
// at a time in any order the player picks; each adds as much as the building makes by itself. Nothing here changes the
// state except through the buy callback.

import { ratesOf, type GameState } from "../core/game";
import { affords, nextLevel, price, upgradeFactor, type CoinItem } from "../core/coins";
import { UPGRADES } from "../core/economy";
import type { Flourish, Node } from "../content/schema";

const short = new Intl.NumberFormat(undefined, { notation: "compact", maximumFractionDigits: 2 });
export const coins = (x: number) => `${Math.abs(x) >= 1e6 ? short.format(x) : (Math.round(x) || 0).toLocaleString()} 🪙`;

/** Each building's own upgrades (game/content/<subject>/town/buildings/<node>/building.json, through the town),
 *  picked by the player in any order. Set when a content package loads. */
let LOOKS: Record<string, Flourish[]> = {};
export const setUpgrades = (byNode: Record<string, Flourish[]>) => { LOOKS = byNode; };
export const lookOf = (id: string, i: number): Flourish => LOOKS[id]?.[i] ?? { id: `upgrade-${i + 1}`, icon: "✿", name: `Upgrade ${i + 1}` };
/** A building's upgrades on the town, in the order bought. */
export const flourishesOf = (c: { looks: Record<string, number[]> }, id: string): Flourish[] => (c.looks[id] ?? []).map((i) => lookOf(id, i));


/** A building's panel: what it makes now, and its next upgrade, a choice of every one not yet picked, all at the one
 *  price (only the count matters; the player picks which). */
export function BuildingCoins({ g, nodes, n, onBuy }: { g: GameState; nodes: Node[]; n: Node; onBuy: (item: CoinItem) => void }) {
  const own = ratesOf(g, nodes)[n.id] ?? 0, item = nextLevel(g.coins, n.id);
  if (!item) return <div className="shop"><span>{`+${coins(own)} a minute. All ${UPGRADES} upgrades built.`}</span></div>;
  const cost = price(item, g.coins), missing = !affords(g.coins, cost);
  const picks = Array.from({ length: UPGRADES }, (_, i) => i).filter((i) => !(g.coins.looks[n.id] ?? []).includes(i));
  return (
    <div className="shop">
      {own > 0 && <span>{`+${coins(own)} a minute`}</span>}
      <div className="levels">
        <small>{`Next upgrade, pick one: ${coins(cost)}${own > 0 ? ` · +${coins(own / upgradeFactor(g.coins, n.id))} a minute` : ""}${missing ? ` · ${coins(cost - g.coins.m)} to go` : ""}`}</small>
        <div className="picks">
          {picks.map((look) => { const f = lookOf(n.id, look); return (
            <button key={look} className="buy" disabled={missing} onClick={() => onBuy({ ...item, look })}>{`${f.icon} ${f.name}`}</button>
          ); })}
        </div>
      </div>
    </div>
  );
}
