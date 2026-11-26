// What coins buy, on the screen (game/README.md choice 14; notes 76 and 82).
// An investment's button shows the wait for the cheapest open flourish before and
// after buying it, at today's income (note 82 §5a). A locked item says how much
// knowledge it still needs (note 76 §4 item 9). Nothing here changes the state
// except through the buy callback.

import { DAY_MS, nowLattice, type GameState } from "../core/game";
import {
  buildingIncome, income, investmentWaits, price, threshold, unlocked, type CoinItem,
} from "../core/coins";
import { COIN_FLOURISH_LEVELS, COIN_LADDER_FACTOR } from "../core/constants.generated";
import type { Node } from "../content/schema";
import { countdown } from "./clock";

export const coins = (x: number) => `${(Math.round(x) || 0).toLocaleString()} 🪙`;
export const KNOWLEDGE = "📚";

/** The flourishes every building can carry, cheapest first (placeholder art, choice 1). */
export const FLOURISHES = [
  { icon: "🌷", name: "Flowers" },
  { icon: "🌳", name: "A tree" },
  { icon: "🪨", name: "A stone path" },
  { icon: "🏮", name: "Lanterns" },
  { icon: "⛲", name: "A fountain" },
];
export const flourishOf = (level: number) => FLOURISHES[level - 1] ?? { icon: "✿", name: `Flourish ${level}` };

const perHour = (perDay: number) => perDay / 24;
const wait = (days: number) => (days === 0 ? "now" : Number.isFinite(days) ? countdown(days * DAY_MS) : "–");

function label(item: CoinItem, g: GameState): string {
  if (item.kind === "open") return "🏭 Open the workshop";
  if (item.kind === "workshop") return `🏭 Workshops ×${COIN_LADDER_FACTOR} (level ${g.coins.level + 1})`;
  const f = flourishOf(item.level);
  return `${f.icon} ${f.name}`;
}

/** One buy button: price, or what it still needs; and, for an investment, the wait it changes. */
export function BuyButton({ g, nodes, item, onBuy }: { g: GameState; nodes: Node[]; item: CoinItem; onBuy: (item: CoinItem) => void }) {
  const built = (id: string) => g.sites[id] === "built";
  const t = nowLattice(g);
  const cost = price(item, g.coins);
  if (!unlocked(item, g.coins)) {
    const need = Math.ceil(threshold(item, g.coins) - g.coins.L);
    return (
      <button className="buy locked" disabled>
        <span>{label(item, g)}</span>
        <small>{`🔒 ${need.toLocaleString()} more ${KNOWLEDGE}, from research and lessons on any building`}</small>
      </button>
    );
  }
  const waits = investmentWaits(g.coins, g.mem, nodes, built, item, t);
  const y = income(g.coins, g.mem, nodes, t);
  const short = g.coins.m < cost;
  const goal = waits && flourishOf((waits.goal as { level: number }).level);
  return (
    <button className="buy" disabled={short} onClick={() => onBuy(item)}>
      <span>{`${label(item, g)} · ${cost < 0.5 ? "free" : coins(cost)}`}</span>
      {waits && goal && waits.before > 0 && <small>{`${goal.icon} ${wait(waits.before)} → ${wait(waits.after)}`}</small>}
      {!waits && short && <small>{`in ${wait(y > 0 ? (cost - g.coins.m) / y : Infinity)}`}</small>}
    </button>
  );
}

/** The coin line of the counter: coins held, income, knowledge, and the town's workshop level. */
export function CoinHud({ g, nodes, onBuy }: { g: GameState; nodes: Node[]; onBuy: (item: CoinItem) => void }) {
  const t = nowLattice(g);
  const y = income(g.coins, g.mem, nodes, t);
  const anyBuilt = nodes.some((n) => g.sites[n.id] === "built");
  if (!anyBuilt) return null;
  return (
    <div className="coinhud">
      <div className="coinrow">
        <b>{coins(g.coins.m)}</b>
        <span className="rate">{y > 0 ? `+${coins(perHour(y))} an hour` : "Open a workshop to earn."}</span>
        <span className="rate" title="Knowledge: what lessons and research add up to">{`${KNOWLEDGE} ${Math.floor(g.coins.L).toLocaleString()}`}</span>
      </div>
      {g.coins.open.length > 0 && <BuyButton g={g} nodes={nodes} item={{ kind: "workshop" }} onBuy={onBuy} />}
    </div>
  );
}

/** A building's coin panel: its production, what its next research adds, its opening and next flourish. */
export function BuildingCoins({ g, nodes, n, researchAdds, onBuy }: { g: GameState; nodes: Node[]; n: Node; researchAdds?: number; onBuy: (item: CoinItem) => void }) {
  const t = nowLattice(g);
  const level = (g.coins.flourish[n.id] ?? 0) + 1;
  const isOpen = g.coins.open.includes(n.id);
  const own = buildingIncome(g.coins, g.mem, n, t);
  return (
    <div className="shop">
      {isOpen && <span>{`🏭 +${coins(perHour(own))} an hour${researchAdds && perHour(researchAdds) >= 0.5 ? `, next research adds +${coins(perHour(researchAdds))}` : ""}`}</span>}
      {!isOpen && <BuyButton g={g} nodes={nodes} item={{ kind: "open", node: n.id }} onBuy={onBuy} />}
      {level <= COIN_FLOURISH_LEVELS && <BuyButton g={g} nodes={nodes} item={{ kind: "flourish", node: n.id, level }} onBuy={onBuy} />}
    </div>
  );
}
