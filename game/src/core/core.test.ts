import { describe, expect, it } from "vitest";
import { collect, economy, rateOf, reward, ripen, skillEconomy, TUNING, unripe } from "./economy";
import { recall, S0, S_MAX, sLapse, STABILITY_MIN, sSuccess, TARGET, W } from "./memory";
import { S_MASTERED } from "./constants.generated";
import { Model, SimState, frontier, planDay, scoreFirstDays } from "./planner";
import { DAY_MS, advance, buy, canAfford, daySeed, finishLesson, remediation, finishReview, latticeDay, lessonChoices, lessonsLeft, meanLessonMin, newGame, unstarted, nowMs, pendingReviews, studyMore, type GameState } from "./game";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB);
const model = new Model(nodes);
const byId = new Map(nodes.map((n) => [n.id, n]));

describe("memory", () => {
  it("an interval equals the stability at the 90% target", () => {
    expect(recall(S0, S0)).toBeCloseTo(TARGET, 12);
  });
});

describe("inspiration coming in", () => {
  it("ripens over the window and never beyond what was funded", () => {
    const p = ripen({ store: 0, ripe: 0, fields: [{ total: 100, left: 100, start: 0 }] }, 0, 0.5);
    expect(p.ripe).toBeCloseTo(50);
    const q = ripen(p, 0.5, 30);
    expect(q.ripe).toBeCloseTo(100);
    expect(collect(q).store).toBeCloseTo(100);
    expect(q.fields).toHaveLength(0);
  });
  it("has no capacity: a large harvest all comes in over the window", () => {
    const p = ripen({ store: 500, ripe: 0, fields: [{ total: 1000, left: 1000, start: 0 }] }, 0, 30);
    expect(p.ripe).toBeCloseTo(1000);
    expect(p.fields).toHaveLength(0);
  });
});

describe("planner", () => {
  it("plans a first lesson on an empty town within the budget", () => {
    const st = SimState.from(model, {}, 100);
    for (let seed = 0; seed < 32; seed++) {
      const plan = planDay(model, st, 15, seed);
      expect(plan.actions.some((a) => a.kind === "lesson")).toBe(true);
      const minutes = plan.actions.reduce((a, x) => a + (x.kind === "lesson" ? model.lessonMin[x.node] : model.reviewMin[x.node]), 0);
      expect(minutes).toBeLessThanOrEqual(15);
    }
    expect(planDay(model, st, 0, 1).actions).toEqual([]);
  });

  it("caps a lapse at S / e^(w17 w18) and never lets it fall below FSRS-6's floor", () => {
    expect(sLapse(1, recall(1, 1))).toBeLessThanOrEqual(1 / Math.exp(W[17] * W[18]));
    expect(sLapse(STABILITY_MIN, recall(STABILITY_MIN, 30))).toBe(STABILITY_MIN);
    expect(sLapse(1.01 * STABILITY_MIN, recall(1.01 * STABILITY_MIN, 30))).toBe(STABILITY_MIN);
  });

  it("records the multi-node and single-unit guarantees in the saved day event", () => {
    const town = advance(newGame("stub", nodes), nodes, model);
    expect(town.day?.lessonSlots).toBe(1);
    expect(town.events.at(-1)?.note).toMatch(/gain loss ≤ [\d.]+ nodes a day, no finite bias bound against the cap ceiling exists/);
    const one = [{ ...nodes[0], components: [], prereqs: [] }];
    const start = advance(newGame("single", nodes), one, new Model(one));
    expect(start.day?.lessonSlots).toBe(1);
    expect(start.events.at(-1)?.note).toMatch(/gain loss ≤ [\d.]+ nodes a day, no finite bias bound against the cap ceiling exists/);
  });
});

describe("a few days of play", () => {
  it("runs the loop: buy, build, collect, review", () => {
    let g: GameState = newGame("stub", nodes);
    g = advance(g, nodes, model);
    const start = economy().fund;
    expect(g.purse.store).toBeCloseTo(start);
    let built = 0, reviews = 0;
    for (let day = 0; day < 30; day++) {
      for (let k = 0; k < 6; k++) {
        const r = pendingReviews(g)[0];
        if (r) {
          const n = byId.get(r)!;
          g = finishReview(g, n, { pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }, nodes).g;
          reviews++;
          continue;
        }
        if (lessonsLeft(g) > 0) {
          const c = lessonChoices(g, nodes, model)[0];
          if (!c) break;
          const n = byId.get(c)!;
          if (!canAfford(g, n)) break;
          g = buy(g, n);
          g = finishLesson(g, n, { pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }, nodes).g;
          built++;
          continue;
        }
        g = studyMore(g, nodes, model);
        if (!pendingReviews(g).length && !lessonsLeft(g)) break;
      }
      g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
      g = { ...g, purse: collect(g.purse) };
      // the capped harvest: what the town holds and has coming never exceeds the start plus what study and building funded
      const funded = g.events.reduce((a, e) => a + (e.earned ?? 0), 0);
      expect(g.purse.store + g.purse.ripe + unripe(g.purse)).toBeLessThanOrEqual(start + funded + 1e-6);
    }
    expect(built).toBe(nodes.length);
    expect(reviews).toBeGreaterThan(0);
    expect(rateOf(built, g.mem)).toBeGreaterThan(rateOf(0, {}));
    expect(reward(g.mem)).toBeGreaterThan(reward({}));
  }, 30000);
});

describe("lesson offer", () => {
  it("offers every ready lesson, whatever the day planned", () => {
    let g: GameState = newGame("stub", nodes);
    g = advance(g, nodes, model);
    const st = SimState.from(model, g.mem, latticeDay(nowMs(g)));
    const ready = frontier(model, st).map((i) => nodes[i].id).filter((id) => g.sites[id] !== "built");
    expect(new Set(lessonChoices(g, nodes, model))).toEqual(new Set(ready));
    // taking more lessons than the plan holds keeps the rest on offer
    g = { ...g, lessonsDone: (g.day?.lessonSlots ?? 0) + 5 };
    expect(new Set(lessonChoices(g, nodes, model))).toEqual(new Set(ready));
  });

  it("holds a lesson failed today until a later day, and keeps the others on offer", () => {
    let g: GameState = newGame("stub", nodes);
    g = advance(g, nodes, model);
    const id = lessonChoices(g, nodes, model)[0], n = byId.get(id)!;
    g = finishLesson(buy(g, n), n, { pass: false, units: {} }, nodes).g;
    const today = lessonChoices(g, nodes, model);
    expect(today).not.toContain(id);
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    expect(lessonChoices(g, nodes, model)).toContain(id);
  });
});

describe("prerequisite remediation after a failed lesson (note 42 Q3)", () => {
  // a town with add built and mastered (its teaching skipped, rated Good); the next day add is researched and
  // passed, then sub fails with add's commit wrong. Add was practised that day, so the failure is not a review
  // of it and add stays mastered; add is weak afterwards.
  const add = byId.get("add")!, sub = byId.get("sub")!;
  const mastered = (): GameState => {
    let g: GameState = newGame("stub", nodes);
    g = advance({ ...g, purse: { ...g.purse, store: 1e9 } }, nodes, model);
    g = finishLesson(buy(g, add), add, { pass: true, units: { add: true }, items: ["good", "good"], taught: false }, nodes).g;
    expect(g.mem.add.mastered).toBe(true);
    return advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
  };
  const failSub = (sAdd: number, days = 1) => {
    let g = finishReview(mastered(), add, { pass: true, units: { add: true } }, nodes).g;
    g = finishLesson(buy(g, sub), sub, { pass: false, units: { add: false, sub: false } }, nodes).g;
    expect(g.mem.add.mastered).toBe(true);
    expect(g.events.filter((e) => e.kind === "lesson").at(-1)!.failed).toEqual(["add"]);
    g = { ...g, mem: { ...g.mem, add: { ...g.mem.add, s: sAdd } } };
    return advance({ ...g, offsetMs: g.offsetMs + days * DAY_MS }, nodes, model);
  };

  it("holds the lesson and offers the prerequisite's research exactly when the planner's objective prefers it", () => {
    const seen = new Set<boolean>();
    for (const [s, days] of [[0.05, 1], [0.05, 4], [0.3, 4], [3, 4], [30, 4], [0.3, 12]]) {
      const g = failSub(s, days);
      const t = latticeDay(nowMs(g));
      const st = SimState.from(model, g.mem, t);
      const sub = nodes.findIndex((n) => n.id === "sub"), add = nodes.findIndex((n) => n.id === "add");
      const seed = daySeed(t - g.founded);
      const [retry, remedy] = scoreFirstDays(model, st, g.day!.budget, seed, [[{ kind: "lesson", node: sub }], [{ kind: "review", node: add }]]);
      // with nothing else planned, the rule holds the lesson exactly when the remediation scores higher
      expect("sub" in remediation(g, nodes, model, st, g.day!.budget, [], seed)).toBe(remedy > retry);
      const held = "sub" in g.day!.remediate;
      seen.add(held);
      expect(lessonChoices(g, nodes, model).includes("sub")).toBe(!held);
      if (held) expect(pendingReviews(g)).toContain("add");
    }
  });

  it("a failure on a later day takes the prerequisite's mastery away, and the lesson waits for a Good review of it", () => {
    let g = finishLesson(buy(mastered(), sub), sub, { pass: false, units: { add: false, sub: false } }, nodes).g;
    expect(g.mem.add.mastered).toBe(false);
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    expect(lessonChoices(g, nodes, model)).not.toContain("sub");
    g = finishReview(g, add, { pass: true, units: { add: true } }, nodes).g;
    expect(g.mem.add.mastered).toBe(true);
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    expect(lessonChoices(g, nodes, model)).toContain("sub");
  });

  it("a held lesson waits for the day; after the research the evidence is used up and it comes back", () => {
    let g = failSub(0.05, 4);
    g = { ...g, day: { ...g.day!, remediate: { sub: ["add"] } } };
    expect(lessonChoices(g, nodes, model)).not.toContain("sub");
    g = finishReview(g, byId.get("add")!, { pass: true, units: { add: true } }, nodes).g;
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    expect(g.day!.remediate).toEqual({});
    expect(lessonChoices(g, nodes, model)).toContain("sub");
  });

  it("never holds a lesson whose failure blamed no earlier unit", () => {
    let g: GameState = newGame("stub", nodes);
    g = advance(g, nodes, model);
    const add = byId.get("add")!;
    g = finishLesson(buy(g, add), add, { pass: false, units: { add: false } }, nodes).g;
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    expect(g.day!.remediate).toEqual({});
    expect(lessonChoices(g, nodes, model)).toContain("add");
  });
});

describe("skill economy (decision 2026-12-02)", () => {
  it("keeps a paid skill paid when its lesson is closed unfinished", () => {
    const g0 = newGame("stub", nodes);
    const n = nodes.find((x) => x.prereqs.length === 0)!;
    const g1 = buy(g0, n);
    expect(g1.sites[n.id]).toBe("laid");
    expect(g1.purse.store).toBeLessThan(g0.purse.store);
    // the lesson was closed: buying again charges nothing
    expect(canAfford(g1, n)).toBe(true);
    expect(buy(g1, n).purse.store).toBe(g1.purse.store);
    // one paid lesson at a time: no other skill is bought until this one's lesson is taken
    expect(unstarted(g1)).toBe(n.id);
    const other = nodes.find((x) => x.prereqs.length === 0 && x.id !== n.id);
    if (other) expect(() => buy(g1, other)).toThrow();
    const g2 = finishLesson(g1, n, { pass: false, units: { [n.unit]: false } }, nodes).g;
    expect(unstarted(g2)).toBeUndefined();
  });
  it("meets its three rules on the stub course", () => {
    const e = skillEconomy(nodes);
    const m = Math.log1p(S0), L = Math.min(...nodes.map((n) => n.lessonMin));
    const mM = Math.log1p(S_MASTERED), V = nodes.reduce((a, n) => a + n.reviewMin, 0) / Math.max(S_MASTERED, 1);
    // the first lesson (after one purchase, at the first stability) earns 1
    expect(e.s * e.q * m * L).toBeCloseTo(1, 12);
    // the day after everything is mastered (every unit just mastered, at S_MASTERED, reviewed once per interval)
    // harvests a billion
    expect(e.s * e.q ** nodes.length * mM * V / 1e9).toBeCloseTo(1, 9);
    // option B: the shortest lesson's credit buys exactly q next prices' worth (a = q)
    expect((e.s * m * L) / e.P1).toBeCloseTo(e.q, 12);
    // the fund buys six skills back to back, and not a seventh
    const cost = (k: number) => Array.from({ length: k }, (_, i) => e.P1 * e.q ** i).reduce((a, b) => a + b, 0);
    expect(e.fund / cost(6)).toBeGreaterThan(1 - 1e-12);
    expect(e.fund).toBeLessThan(cost(7));
  });
});
