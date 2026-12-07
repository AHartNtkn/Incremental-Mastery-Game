import { describe, expect, it } from "vitest";
import { collect, economy, harvestRate, openBeforeHarvest, ripe, ripen, skillEconomy, skillPrice, TUNING } from "./economy";
import { MAX_INTERVAL, nextInterval, recall, S0, sLapse, STABILITY_MIN, TARGET, W } from "./memory";
import { S_MASTERED } from "./constants.generated";
import { Model, SimState, dueUnits, frontier, planDay } from "./planner";
import { DAY_MS, advance, buy, canAfford, finishLesson, finishReview, latticeDay, lessonChoices, newGame, perDayOf, unstarted, nowMs, pendingReviews, type GameState } from "./game";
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

describe("harvests (design.md A3)", () => {
  it("fill over one day at the building's rate, then wait to be collected", () => {
    const p = ripen({ store: 0, harvests: {} }, { a: 10 }, 0.5);
    expect(p.harvests.a.amount).toBeCloseTo(5);
    expect(ripe(p)).toBe(0);
    const q = ripen(p, { a: 10 }, 30);
    // a building holds at most one harvest: a month away still brings one day's worth
    expect(q.harvests.a.amount).toBeCloseTo(10 * TUNING.ripenDays);
    expect(ripe(q)).toBeCloseTo(10);
    const c = collect(q);
    expect(c.store).toBeCloseTo(10);
    expect(c.harvests.a).toEqual({ amount: 0, filled: 0 });
  });
  it("collect one building, or every full one", () => {
    const p = ripen(ripen({ store: 0, harvests: {} }, { a: 1 }, 0.5), { a: 1, b: 2 }, 0.5);
    expect(ripe(p)).toBeCloseTo(1);
    expect(collect(p, "b")).toEqual(p);
    expect(collect(p, "a").store).toBeCloseTo(1);
    expect(collect(p, "a").harvests.b.amount).toBeCloseTo(1);
  });
});

describe("planner", () => {
  it("follows FSRS-6's intervals: a unit is due once its interval since its last practice has run out", () => {
    // at desired retention 0.9 the interval is the stability, rounded, between one day and MAX_INTERVAL
    expect(nextInterval(S0)).toBe(1);
    expect(nextInterval(10.4)).toBe(10);
    expect(nextInterval(1e6)).toBe(MAX_INTERVAL);
    const st = SimState.from(model, {}, 100);
    const u = model.own[0];
    st.learned[u] = 1; st.s[u] = 10; st.last[u] = 91;
    expect(dueUnits(st).has(u)).toBe(false);
    st.last[u] = 90;
    expect(dueUnits(st).has(u)).toBe(true);
  });

  it("plans every due review and every ready lesson, whatever the minutes", () => {
    const st = SimState.from(model, {}, 100);
    const plan = planDay(model, st);
    expect(plan.filter((a) => a.kind === "lesson").map((a) => a.node).sort()).toEqual(frontier(model, st).sort());
    expect(plan.some((a) => a.kind === "review")).toBe(false);
    for (const i of frontier(model, st)) { const u = model.own[i]; st.learned[u] = 1; st.s[u] = 1; st.last[u] = 99; }
    const covered = new Set(planDay(model, st).filter((a) => a.kind === "review").flatMap((a) => model.K[a.node]));
    for (const u of dueUnits(st)) expect(covered.has(u)).toBe(true);
  });

  it("caps a lapse at S / e^(w17 w18) and never lets it fall below FSRS-6's floor", () => {
    expect(sLapse(1, recall(1, 1))).toBeLessThanOrEqual(1 / Math.exp(W[17] * W[18]));
    expect(sLapse(STABILITY_MIN, recall(STABILITY_MIN, 30))).toBe(STABILITY_MIN);
    expect(sLapse(1.01 * STABILITY_MIN, recall(1.01 * STABILITY_MIN, 30))).toBe(STABILITY_MIN);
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
        const c = lessonChoices(g, nodes, model)[0];
        if (!c) break;
        const n = byId.get(c)!;
        if (!canAfford(g, n)) break;
        g = buy(g, n);
        g = finishLesson(g, n, { pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }, nodes).g;
        built++;
      }
      const before = g.purse.store + ripe(g.purse);
      g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
      // every built building brought at most one day's harvest at its rate
      expect(g.purse.store + ripe(g.purse) - before).toBeLessThanOrEqual(perDayOf(g, nodes) * TUNING.ripenDays * (1 + 1e-12));
      g = { ...g, purse: collect(g.purse) };
    }
    expect(built).toBe(nodes.length);
    expect(reviews).toBeGreaterThan(0);
    expect(g.purse.store).toBeGreaterThan(0);
  });
  it("pays a harvest without a review: a building whose review is overdue still fills", () => {
    let g: GameState = advance(newGame("stub", nodes), nodes, model);
    const n = nodes.find((x) => x.prereqs.length === 0)!;
    g = finishLesson(buy(g, n), n, { pass: true, units: { [n.unit]: true } }, nodes).g;
    g = advance({ ...g, offsetMs: g.offsetMs + 10 * DAY_MS }, nodes, model);
    expect(pendingReviews(g)).toContain(n.id);
    // its first harvest: one building at a taught lesson's interval earns 1 ("The scale")
    expect(ripe(g.purse)).toBeCloseTo(1, 9);
  }, 30000);
});

describe("lesson offer", () => {
  it("offers every ready lesson, whatever the day planned", () => {
    let g: GameState = newGame("stub", nodes);
    g = advance(g, nodes, model);
    const st = SimState.from(model, g.mem, latticeDay(nowMs(g)));
    const ready = frontier(model, st).map((i) => nodes[i].id).filter((id) => g.sites[id] !== "built");
    expect(new Set(lessonChoices(g, nodes, model))).toEqual(new Set(ready));
    // taking many lessons keeps the rest on offer
    g = { ...g, lessonsDone: 5 };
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

describe("after a failed lesson, a blamed prerequisite (note 153 item 6)", () => {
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
  it("a failure the same day as its practice leaves the prerequisite mastered; its lapse brings its review due by FSRS", () => {
    let g = finishReview(mastered(), add, { pass: true, units: { add: true } }, nodes).g;
    const sBefore = g.mem.add.s;
    g = finishLesson(buy(g, sub), sub, { pass: false, units: { add: false, sub: false } }, nodes).g;
    expect(g.mem.add.mastered).toBe(true);
    expect(g.mem.add.s).toBeLessThanOrEqual(sBefore);
    expect(lessonChoices(g, nodes, model)).not.toContain("sub");
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    expect(lessonChoices(g, nodes, model)).toContain("sub");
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
});

describe("skill economy (theory/160)", () => {
  it("keeps a paid skill paid when its lesson is closed unfinished", () => {
    const g0 = newGame("stub", nodes);
    const n = nodes.find((x) => x.prereqs.length === 0)!;
    const g1 = buy(g0, n);
    expect(g1.sites[n.id]).toBe("laid");
    expect(g1.purse.store).toBe(g0.purse.store);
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
  it("charges nothing for the first skill", () => {
    expect(skillPrice(0)).toBe(0);
  });
  it("meets theory/160 on the stub course", () => {
    const e = skillEconomy(nodes);
    const N = nodes.length, m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
    // the first lesson earns 1, and a day's harvest with everything just mastered is a billion
    expect(e.s * e.q * m0).toBeCloseTo(1, 12);
    expect((e.s * e.q ** N * N * mM) / 1e9).toBeCloseTo(1, 9);
    expect(harvestRate(1, S0)).toBeCloseTo(1, 12);
    // the worst player who keeps up affords the next skill from a day's harvest at every stage the fund does not
    // cover, exactly at both ends
    expect(e.R).toBe(Math.min(openBeforeHarvest(nodes), N - 1));
    const rho = (n: number) => (e.s * e.q ** n * n * m0) / (e.P1 * e.r ** n);
    for (let n = e.R; n < N; n++) expect(rho(n)).toBeGreaterThan(1 - 1e-9);
    expect(rho(e.R)).toBeCloseTo(1, 9);
    expect(rho(N - 1)).toBeCloseTo(1, 9);
    // the fund buys every skill open before the first harvest
    let cost = 0;
    for (let n = 1; n < e.R; n++) cost += e.P1 * e.r ** n;
    expect(e.fund).toBeCloseTo(cost, 9);
  });
});
