import { describe, expect, it } from "vitest";
import { COINS, collect, capacity, priceAt, rateOf, ripen, TUNING } from "./economy";
import { recall, S0, TARGET } from "./memory";
import { Model, SimState, planDay } from "./planner";
import { DAY_MS, advance, buy, finishLesson, finishReview, lessonChoices, lessonsLeft, meanLessonMin, newGame, pendingReviews, studyMore, type GameState } from "./game";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub";

const nodes = normalize(STUB);
const model = new Model(nodes);
const byId = new Map(nodes.map((n) => [n.id, n]));

describe("memory", () => {
  it("an interval equals the stability at the 90% target", () => {
    expect(recall(S0, S0)).toBeCloseTo(TARGET, 12);
  });
});

describe("harvest", () => {
  it("ripens over the window and never beyond what was funded", () => {
    const p = ripen({ store: 0, fields: [{ total: 100, left: 100, start: 0 }] }, 0, 0.5, 1000);
    expect(p.ripe).toBeCloseTo(50);
    const q = ripen(p, 0.5, 30, 1000);
    expect(q.ripe).toBeCloseTo(100);
    expect(collect(q).store).toBeCloseTo(100);
    expect(q.fields).toHaveLength(0);
  });
  it("pauses while the storehouse is full and loses nothing", () => {
    const p = ripen({ store: 0, fields: [{ total: 100, left: 100, start: 0 }] }, 0, 5, 40);
    expect(p.ripe).toBeCloseTo(40);
    expect(p.fields[0].left).toBeCloseTo(60);
    const q = ripen({ ...p, ripe: 0 }, 5, 10, 1000);
    expect(q.ripe).toBeCloseTo(60);
  });
});

describe("planner", () => {
  it("plans a first lesson on an empty town within the budget", () => {
    const st = SimState.from(model, {}, 100);
    const plan = planDay(model, st, 15, 1);
    expect(plan.actions.some((a) => a.kind === "lesson")).toBe(true);
    const minutes = plan.actions.reduce((a, x) => a + (x.kind === "lesson" ? model.lessonMin[x.node] : model.reviewMin[x.node]), 0);
    expect(minutes).toBeLessThanOrEqual(15);
  });
});

describe("a few days of play", () => {
  it("runs the loop: buy, build, harvest, review", () => {
    let g: GameState = newGame("stub", meanLessonMin(nodes));
    g = advance(g, nodes, model);
    expect(g.purse.store).toBeCloseTo(TUNING.startBuildings * priceAt(COINS, meanLessonMin(nodes)));
    let built = 0, reviews = 0;
    for (let day = 0; day < 30; day++) {
      for (let k = 0; k < 6; k++) {
        const r = pendingReviews(g)[0];
        if (r) {
          const n = byId.get(r)!;
          g = finishReview(g, n, { pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }).g;
          reviews++;
          continue;
        }
        if (lessonsLeft(g) > 0) {
          const c = lessonChoices(g, nodes, model)[0];
          if (!c) break;
          const n = byId.get(c)!;
          if (g.purse.store < g.day!.price && g.sites[c] !== "laid") break;
          g = buy(g, n);
          g = finishLesson(g, n, { pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }, true).g;
          built++;
          continue;
        }
        g = studyMore(g, nodes, model);
        if (!pendingReviews(g).length && !lessonsLeft(g)) break;
      }
      g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
      g = { ...g, purse: collect(g.purse) };
      expect(g.purse.store).toBeLessThanOrEqual(capacity(g.day!.price) + TUNING.freedShare * g.day!.price + 1e-6);
    }
    expect(built).toBe(nodes.length);
    expect(reviews).toBeGreaterThan(0);
    expect(rateOf(g.mem)).toBeGreaterThan(COINS);
  }, 30000);
});

describe("lesson offer (theory/47)", () => {
  it("offers one more lesson than lessons left when the frontier allows it", () => {
    let g: GameState = newGame("stub", meanLessonMin(nodes));
    g = advance(g, nodes, model);
    const left = lessonsLeft(g);
    expect(left).toBeGreaterThan(0);
    const choices = lessonChoices(g, nodes, model);
    expect(choices.length).toBeGreaterThanOrEqual(Math.min(left + 1, 2));
    expect(choices.length).toBeLessThanOrEqual(left + 1);
  });
});
