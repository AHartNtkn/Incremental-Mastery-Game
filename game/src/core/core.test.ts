import { describe, expect, it } from "vitest";
import { collect, minutesUntil, economy, gather, skillEconomy, skillPrice, typicalPlayer, TUNING } from "./economy";
import { D_LESSON, MAX_INTERVAL, nextInterval, observeSameDay, recall, S0, sLapse, STABILITY_MIN, TARGET, W, type Grade, type Memory } from "./memory";
import { S_MASTERED } from "./constants.generated";
import { Model, SimState, dueUnits, frontier, planDay } from "./planner";
import { DAY_MS, advance, buy, canAfford, finishLesson, finishReview, latticeDay, lessonChoices, newGame, perMinuteOf, unstarted, nowMs, pendingReviews, settle, type GameState } from "./game";
import { normalize } from "../content/schema";
import { loadContent } from "../content/load";
import { cardsWorth } from "./cards";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB);
const model = new Model(nodes);
const byId = new Map(nodes.map((n) => [n.id, n]));

/** Play `minutes` with the game open: the clock moves a second at a time, as the screen ticks. */
function play(g: GameState, minutes: number): GameState {
  for (let i = 0; i < minutes * 60; i++) g = settle({ ...g, offsetMs: g.offsetMs + 1000 }, nodes);
  return g;
}

describe("memory", () => {
  it("an interval equals the stability at the 90% target", () => {
    expect(recall(S0, S0)).toBeCloseTo(TARGET, 12);
  });
});

describe("the town center (design.md A3)", () => {
  it("gathers the town's income and stops when it is full", () => {
    const p = gather({ store: 0, center: 0 }, 10, 0.5);
    expect(p.center).toBeCloseTo(5);
    const q = gather(p, 10, 30);
    expect(q.center).toBeCloseTo(10 * TUNING.fillMinutes);
    expect(collect(q)).toEqual({ store: q.center, center: 0 });
    // a center over a lower cap keeps what it holds
    expect(gather(q, 1, 1).center).toBeCloseTo(q.center);
  });
  it("says when it will hold an amount, or that it can't", () => {
    const full = 10 * TUNING.fillMinutes;
    expect(minutesUntil({ store: 0, center: 2 }, 10, 7)).toBeCloseTo(0.5);
    expect(minutesUntil({ store: 0, center: 8 }, 10, 7)).toBe(0);
    expect(minutesUntil({ store: 0, center: 0 }, 10, full + 1)).toBe(Infinity);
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
    expect(sLapse(1, D_LESSON, recall(1, 1))).toBeLessThanOrEqual(1 / Math.exp(W[17] * W[18]));
    expect(sLapse(STABILITY_MIN, D_LESSON, recall(STABILITY_MIN, 30))).toBe(STABILITY_MIN);
    expect(sLapse(1.01 * STABILITY_MIN, D_LESSON, recall(1.01 * STABILITY_MIN, 30))).toBe(STABILITY_MIN);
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
      g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
      g = play(g, TUNING.fillMinutes + 1);
      // the town center holds at most fillMinutes of income
      expect(g.purse.center).toBeCloseTo(perMinuteOf(g, nodes) * TUNING.fillMinutes, 6);
      g = { ...g, purse: collect(g.purse) };
    }
    expect(built).toBe(nodes.length);
    expect(reviews).toBeGreaterThan(0);
    expect(g.purse.store).toBeGreaterThan(0);
  });
  it("makes nothing while the game is closed, and pays without a review while it is played", () => {
    let g: GameState = advance(newGame("stub", nodes), nodes, model);
    const n = nodes.find((x) => x.prereqs.length === 0)!;
    g = finishLesson(buy(g, n), n, { pass: true, units: { [n.unit]: true } }, nodes).g;
    const held = g.purse.center;
    g = advance({ ...g, offsetMs: g.offsetMs + 10 * DAY_MS }, nodes, model);
    expect(g.purse.center).toBe(held);
    expect(pendingReviews(g)).toContain(n.id);
    // one building at a taught lesson's interval earns 1 a minute ("The scale")
    expect(play(g, 3).purse.center - held).toBeCloseTo(3, 1);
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
  it("a failure the same day as its practice is FSRS-6's same-day review: it lowers stability and takes mastery away", () => {
    let g = finishReview(mastered(), add, { pass: true, units: { add: true } }, nodes).g;
    const before = g.mem.add;
    g = finishLesson(buy(g, sub), sub, { pass: false, units: { add: false, sub: false } }, nodes).g;
    expect(g.mem.add.mastered).toBe(false);
    expect(g.mem.add.s).toBeLessThan(before.s);
    expect(g.mem.add.last).toBe(before.last);
    g = advance({ ...g, offsetMs: g.offsetMs + DAY_MS }, nodes, model);
    expect(lessonChoices(g, nodes, model)).not.toContain("sub");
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
  it("meets the scale: the first lesson earns 1 a minute, and a harvest with everything just mastered is a billion", () => {
    const e = skillEconomy(nodes), N = nodes.length, m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
    expect(e.s * e.q * m0).toBeCloseTo(1, 12);
    expect((e.s * e.q ** N * N * mM * TUNING.fillMinutes) / 1e9).toBeCloseTo(1, 9);
  });
  it("never leaves the typical player short of the next skill, and lets it buy only some of a new town's", async () => {
    const { pkg } = await loadContent("grade4"), course = normalize(pkg), e = skillEconomy(course, cardsWorth(pkg));
    const runs = Array.from({ length: 20 }, (_, k) => typicalPlayer(course, e.s, e.q, 97 * (k + 1)));
    const price = (n: number) => (n ? e.P1 * e.r ** n : 0), open = course.filter((n) => !n.prereqs.length && !n.after.length).length;
    let paid = 0, least = Infinity;
    for (let n = 0; n < course.length; n++) {
      paid += price(n);
      const left = (e.fund + runs.reduce((a, h) => a + h[n].earned, 0) / runs.length - paid) / price(Math.max(1, n));
      if (n >= e.R) least = Math.min(least, left);
      expect(left).toBeGreaterThan(-1e-9);
    }
    // the highest such prices: at one point the player has just enough
    expect(least).toBeCloseTo(0, 6);
    // the start buys a few of the skills open from the first, never all of them
    expect(e.R).toBeGreaterThan(1);
    expect(e.R).toBeLessThan(open / 2);
    expect(e.fund).toBeLessThan(Array.from({ length: open }, (_, n) => price(n)).reduce((a, x) => a + x, 0));
  }, 60000);
});

describe("same-day review (fsrs 6.3.4 Scheduler._short_term_stability)", () => {
  // Values from fsrs 6.3.4 with its default parameters.
  const cases: [number, boolean, Grade, number][] = [
    [0.5, false, "good", 0.1858041538884619], [0.5, true, "good", 0.5498762115047141], [0.5, true, "easy", 0.9459532818568193],
    [3, true, "hard", 3], [20, false, "good", 5.8304202974691846], [20, true, "easy", 29.683433333285013],
  ];
  it.each(cases)("S %f, ok %s, %s", (s, ok, grade, want) => {
    const m: Memory = { u: { s, d: 5, last: 1, mastered: true } };
    observeSameDay(m, "u", ok, grade);
    expect(m.u.s).toBeCloseTo(want, 12);
    expect(m.u.last).toBe(1);
    expect(m.u.mastered).toBe(ok);
  });
});
