// The research forecast is FSRS-6's own due date: a building shows research today exactly when its unit is due,
// and the day's plan then covers it.
import { expect, it } from "vitest";
import { Model } from "./planner";
import { DAY_MS, advance, buy, canAfford, finishLesson, finishReview, newGame, pendingReviews, researchDays, type GameState } from "./game";
import { collect } from "./economy";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB), model = new Model(nodes), byId = new Map(nodes.map((n) => [n.id, n]));
const ok = (id: string) => ({ pass: true, units: Object.fromEntries(byId.get(id)!.components.map((u) => [u, true])) });

it("names today exactly for the buildings whose unit is due, and the day's plan reviews them", () => {
  let g: GameState = advance(newGame("stub", nodes), nodes, model);
  let checked = 0;
  for (let day = 0; day < 30; day++) {
    const covered = new Set(g.day!.reviews.flatMap((id) => [byId.get(id)!.unit, ...byId.get(id)!.components]));
    for (const [id, d] of researchDays(g, nodes, model)) {
      expect(d).toBeGreaterThanOrEqual(0);
      if (d === 0) { expect(covered.has(byId.get(id)!.unit)).toBe(true); checked++; }
    }
    g = { ...g, purse: collect(g.purse) };
    for (const id of pendingReviews(g)) g = finishReview(g, byId.get(id)!, ok(id), nodes).g;
    for (const id of g.day!.lessons) {
      if (g.sites[id] === "built" || !canAfford(g, byId.get(id)!)) continue;
      g = finishLesson(buy(g, byId.get(id)!), byId.get(id)!, ok(id), nodes).g;
    }
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
  }
  expect(checked).toBeGreaterThan(0);
});

it("forecasts while a paid lesson is not taken yet, whichever skill it is", () => {
  const g0 = advance(newGame("stub", nodes), nodes, model);
  const g = { ...g0, purse: { ...g0.purse, store: 1e9 } };
  for (const n of nodes.filter((n) => g.sites[n.id] !== "built")) expect(() => researchDays(buy(g, n), nodes, model)).not.toThrow();
});
