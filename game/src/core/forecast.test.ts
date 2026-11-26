// Reproduction check (note 56 §3): on its declared path, researchForecast's
// next-day answer is the plan advance() then makes, for every built building.
import { expect, it } from "vitest";
import { Model } from "./planner";
import { advance, buy, canAfford, finishLesson, finishReview, lessonsLeft, meanLessonMin, newGame, nextDayStartMs, nowMs, pendingReviews, researchDays, type GameState } from "./game";
import { collect } from "./economy";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub";

const nodes = normalize(STUB), model = new Model(nodes), byId = new Map(nodes.map((n) => [n.id, n]));
const ok = (id: string) => ({ pass: true, units: Object.fromEntries(byId.get(id)!.components.map((u) => [u, true])) });

it("the research countdown names the day the game then plans it, on the declared path", () => {
  let g: GameState = advance(newGame("stub", meanLessonMin(nodes)), nodes, model);
  let checked = 0;
  for (let day = 0; day < 12; day++) {
    g = { ...g, purse: collect(g.purse) };
    for (const id of pendingReviews(g)) g = finishReview(g, byId.get(id)!, ok(id)).g;
    for (const id of g.day!.lessons ?? []) {
      if (lessonsLeft(g) <= 0 || g.sites[id] === "built" || !canAfford(g, byId.get(id)!)) continue;
      g = finishLesson(buy(g, byId.get(id)!), byId.get(id)!, ok(id), g.sites[id] !== "laid").g;
    }
    const forecast = researchDays(g, nodes, model);
    g = advance({ ...g, offsetMs: g.offsetMs + nextDayStartMs(nowMs(g)) - nowMs(g) }, nodes, model);
    for (const n of nodes.filter((n) => g.sites[n.id] === "built")) {
      expect([n.id, forecast.get(n.id) === 1]).toEqual([n.id, g.day!.reviews.includes(n.id)]);
      checked++;
    }
  }
  expect(checked).toBeGreaterThan(0);
}, 120000);
