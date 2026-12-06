import { describe, expect, it } from "vitest";
import { collect, economy, rateOf, reward, ripen, skillEconomy, TUNING, unripe } from "./economy";
import { recall, S0, S_MAX, sLapse, sSuccess, TARGET } from "./memory";
import { Model, SimState, frontier, planDay, scoreFirstDays } from "./planner";
import { DAY_MS, advance, buy, canAfford, daySeed, finishLesson, finishReview, latticeDay, lessonChoices, lessonsLeft, meanLessonMin, newGame, unstarted, nowMs, pendingReviews, studyMore, type GameState } from "./game";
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

  it("reaches and holds the cap on the singleton success path after a lapse", () => {
    const single = new Model([{ ...nodes[0], components: [], prereqs: [] }]);
    const st = SimState.from(single, {}, 0);
    expect(planDay(single, st, 8, 1).actions).toEqual([]);
    expect(planDay(single, st, 8.5, 1).actions).toEqual([{ kind: "lesson", node: 0 }]);
    const u = single.own[0];
    st.learned[u] = 1;
    st.s[u] = S0;
    let reviews = 0;
    while (st.s[u] < S_MAX && st.t < 100000) {
      if (planDay(single, st, 2, 1).actions.length) {
        const s = st.s[u], r = st.R()[u];
        st.s[u] = reviews++ === 0 ? sLapse(s, r) : sSuccess(s, r);
        expect(st.s[u]).toBeGreaterThanOrEqual(reviews === 1 ? 1 : Math.min(2 * s, S_MAX));
        st.last[u] = st.t + 1;
      }
      st.t++;
    }
    expect(st.s[u]).toBe(S_MAX);
    expect(reviews).toBeLessThanOrEqual(1 + Math.ceil(Math.log2(S_MAX)));
    const locked = planDay(single, st, 2, 1);
    expect(locked.actions).toEqual([{ kind: "review", node: 0 }]);
    expect(st.R()[u]).toBe(1);
    expect(sSuccess(st.s[u], st.R()[u])).toBe(S_MAX);
    expect(locked.biasLossLog2Upper).toBe(-Infinity);
    expect(planDay(single, st, 1.5, 1).biasLossLog2Upper).toBeUndefined();
  });

  it("preserves a tiny positive starting stability on a qualifying lapse", () => {
    expect(sLapse(1e-20, recall(1e-20, 1))).toBe(1e-20);
    expect(recall(Number.MIN_VALUE, 1)).toBeGreaterThan(0);
    expect(sLapse(Number.MIN_VALUE, recall(Number.MIN_VALUE, 1))).toBe(Number.MIN_VALUE);
  });

  it("records the multi-node and single-unit guarantees in the saved day event", () => {
    const town = advance(newGame("stub", nodes), nodes, model);
    expect(town.day?.lessonSlots).toBe(1);
    expect(town.events.at(-1)?.note).toMatch(/gain loss ≤ 0 nodes, bias loss ≤ 2\^188 node-days/);
    const one = [{ ...nodes[0], components: [], prereqs: [] }];
    const start = advance(newGame("single", nodes), one, new Model(one));
    expect(start.day?.lessonSlots).toBe(1);
    expect(start.events.at(-1)?.note).toMatch(/gain loss ≤ 0 nodes, bias loss ≤ 2\^\d+ node-days/);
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
  // a town with add built; sub fails with add's commit wrong, and add is weak afterwards
  const failSub = (sAdd: number, days = 1) => {
    let g: GameState = newGame("stub", nodes);
    g = advance({ ...g, purse: { ...g.purse, store: 1e9 } }, nodes, model);
    const add = byId.get("add")!, sub = byId.get("sub")!;
    g = finishLesson(buy(g, add), add, { pass: true, units: { add: true } }, nodes).g;
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    g = finishLesson(buy(g, sub), sub, { pass: false, units: { add: false, sub: false } }, nodes).g;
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
      const [retry, remedy] = scoreFirstDays(model, st, g.day!.budget, daySeed(t - g.founded), [[{ kind: "lesson", node: sub }], [{ kind: "review", node: add }]]);
      const held = "sub" in g.day!.remediate;
      seen.add(held);
      expect(held).toBe(remedy > retry);
      expect(lessonChoices(g, nodes, model).includes("sub")).toBe(!held);
      if (held) expect(pendingReviews(g)).toContain("add");
    }
    // On the planner's model a lesson attempt also practises every earlier unit of its node (applyDay), so a
    // retry that fits the day does what the remediation would and may also teach the unit: the retry wins
    // in every one of these towns, however weak the prerequisite or long ago the failure.
    expect(seen).toEqual(new Set([false]));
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
    const V = nodes.reduce((a, n) => a + n.reviewMin, 0) / S0;
    // the first lesson (after one purchase, at the first stability) earns 1
    expect(e.s * e.q * m * L).toBeCloseTo(1, 12);
    // the day after everything is mastered (every unit just passed, at S₀) harvests a billion
    expect(e.s * e.q ** nodes.length * m * V / 1e9).toBeCloseTo(1, 9);
    // option B: the shortest lesson's credit buys exactly q next prices' worth (a = q)
    expect((e.s * m * L) / e.P1).toBeCloseTo(e.q, 12);
    // the fund buys six skills back to back, and not a seventh
    const cost = (k: number) => Array.from({ length: k }, (_, i) => e.P1 * e.q ** i).reduce((a, b) => a + b, 0);
    expect(e.fund / cost(6)).toBeGreaterThan(1 - 1e-12);
    expect(e.fund).toBeLessThan(cost(7));
  });
});
