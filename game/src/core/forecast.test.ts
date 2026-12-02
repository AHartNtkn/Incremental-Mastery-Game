// Reproduction check (note 56 §3): on its declared path, every day researchForecast
// names (1 to PLANNER_HORIZON_DAYS) is the day advance() then plans that building's
// research, with the player working in the afternoon (review game-review-1 F1).
import { expect, it } from "vitest";
import { Model } from "./planner";
import { PLANNER_HORIZON_DAYS } from "./constants.generated";
import { DAY_MS, advance, buy, dayStartMs, canAfford, finishLesson, finishReview, lessonsLeft, meanLessonMin, newGame, nowMs, pendingReviews, researchDays, type GameState } from "./game";
import { collect } from "./economy";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB), model = new Model(nodes), byId = new Map(nodes.map((n) => [n.id, n]));
const ok = (id: string) => ({ pass: true, units: Object.fromEntries(byId.get(id)!.components.map((u) => [u, true])) });

for (const hour of [0, 14, 23]) it(`names the day the game then plans, working at ${hour}:00`, () => {
  let g: GameState = newGame("stub", nodes);
  const at = (x: GameState, day: number) => ({ ...x, offsetMs: x.offsetMs + dayStartMs(nowMs(x)) + day * DAY_MS + hour * DAY_MS / 24 - nowMs(x) });
  g = advance(at(g, 1), nodes, model);
  const open: { id: string; due: number }[] = [];
  let checked = 0;
  for (let day = 0; day < 16; day++) {
    for (const n of nodes.filter((n) => g.sites[n.id] === "built")) {
      const hit = g.day!.reviews.includes(n.id);
      for (let k = open.length - 1; k >= 0; k--) {
        if (open[k].id !== n.id || (!hit && open[k].due !== day)) continue;
        expect([n.id, open[k].due]).toEqual([n.id, day]);
        checked++;
        open.splice(k, 1);
      }
    }
    g = { ...g, purse: collect(g.purse) };
    for (const id of pendingReviews(g)) g = finishReview(g, byId.get(id)!, ok(id), nodes).g;
    for (const id of g.day!.lessons) {
      if (lessonsLeft(g) <= 0 || g.sites[id] === "built" || !canAfford(g, byId.get(id)!)) continue;
      g = finishLesson(buy(g, byId.get(id)!), byId.get(id)!, ok(id), nodes).g;
    }
    for (const [id, d] of researchDays(g, nodes, model)) if (d <= PLANNER_HORIZON_DAYS && g.sites[id] === "built") open.push({ id, due: day + d });
    g = advance(at(g, 1), nodes, model);
  }
  expect(checked).toBeGreaterThan(0);
}, 300000);

it("forecasts while a paid lesson is not taken yet, whichever skill it is", () => {
  const g0 = advance(newGame("stub", nodes), nodes, model);
  const g = { ...g0, purse: { ...g0.purse, store: 1e9 } };
  for (const n of nodes.filter((n) => g.sites[n.id] !== "built")) expect(() => researchDays(buy(g, n), nodes, model)).not.toThrow();
}, 300000);
