import { describe, expect, it } from "vitest";
import { economy, findBonus, skillEconomy, skillPrice, simulate, START_COINS, TUNING, UPGRADES, TYPICAL } from "./economy";
import { D_LESSON, MAX_INTERVAL, nextInterval, observeSameDay, recall, S0, sLapse, STABILITY_MIN, TARGET, W, type Grade, type Memory } from "./memory";
import { S_MASTERED } from "./constants.generated";
import { Model, SimState, dueUnits, frontier, planDay } from "./planner";
import { DAY_MS, advance, buy, canAfford, dayStartMs, endTutorial, find, finishLesson, finishReview, latticeDay, lessonChoices, newGame, perMinuteOf, unstarted, nowMs, pendingReviews, settle, type GameState } from "./game";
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
  it("runs the loop: buy, build, review", () => {
    let g: GameState = newGame("stub", nodes);
    // from the morning, so that no day starts while it plays
    g = { ...g, offsetMs: dayStartMs(nowMs(g)) + 6 * 3_600_000 - nowMs(g) };
    g = advance(g, nodes, model);
    // the tutorial's coin buys the first skill, in a course with no facts
    expect(g.coins.m).toBe(0);
    g = endTutorial(endTutorial(g));
    expect(g.coins.m).toBe(START_COINS);
    expect(skillPrice(0)).toBeCloseTo(START_COINS, 9);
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
      // every review done, the town makes coins as it is played
      for (const r of pendingReviews(g)) { const n = byId.get(r)!; g = finishReview(g, n, { pass: true, units: Object.fromEntries(n.components.map((u) => [u, true])) }, nodes).g; reviews++; }
      const held = g.coins.m, rate = perMinuteOf(g, nodes);
      g = play(g, 10);
      expect((g.coins.m - held) / (10 * rate)).toBeCloseTo(1, 2);
    }
    expect(built).toBe(nodes.length);
    expect(reviews).toBeGreaterThan(0);
    expect(g.coins.m).toBeGreaterThan(0);
  });
  it("makes nothing while the game is closed, nor from a building whose review is due until it is done", () => {
    let g: GameState = advance(endTutorial(newGame("stub", nodes)), nodes, model);
    const n = nodes.find((x) => x.prereqs.length === 0)!, done = { pass: true, units: { [n.unit]: true } };
    g = finishLesson(buy(g, n), n, done, nodes).g;
    const held = g.coins.m;
    // the first building makes TUNING.firstEarns a minute
    expect((play(g, 3).coins.m - held) / (3 * TUNING.firstEarns)).toBeCloseTo(1, 1);
    g = advance({ ...g, offsetMs: g.offsetMs + 10 * DAY_MS }, nodes, model);
    expect(g.coins.m).toBe(held);
    expect(pendingReviews(g)).toContain(n.id);
    expect(play(g, 3).coins.m).toBe(held);
    const r = finishReview(g, n, done, nodes);
    expect(r.perMinute).toBeGreaterThan(TUNING.firstEarns);
    expect((play(r.g, 3).coins.m - held) / (3 * r.perMinute)).toBeCloseTo(1, 1);
  }, 30000);
  it("pays a small bonus the first time something hidden is found, and never again for it", () => {
    const g = endTutorial(newGame("stub", nodes)), one = find(g, nodes, "octopus");
    expect(one.coins.m - g.coins.m).toBeCloseTo(findBonus(0), 9);
    expect(findBonus(0)).toBeLessThan(skillPrice(0));
    expect(find(one, nodes, "octopus").coins.m).toBe(one.coins.m);
    expect(find(one, nodes, "frog").found).toEqual(["octopus", "frog"]);
  });
});

describe("lesson offer", () => {
  it("offers every ready lesson, whatever the day planned", () => {
    let g: GameState = endTutorial(newGame("stub", nodes));
    g = advance(g, nodes, model);
    const st = SimState.from(model, g.mem, latticeDay(nowMs(g)));
    const ready = frontier(model, st).map((i) => nodes[i].id).filter((id) => g.sites[id] !== "built");
    expect(new Set(lessonChoices(g, nodes, model))).toEqual(new Set(ready));
    // taking many lessons keeps the rest on offer
    g = { ...g, lessonsDone: 5 };
    expect(new Set(lessonChoices(g, nodes, model))).toEqual(new Set(ready));
  });

  it("holds a lesson failed today until a later day, and keeps the others on offer", () => {
    let g: GameState = endTutorial(newGame("stub", nodes));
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
    let g: GameState = endTutorial(newGame("stub", nodes));
    g = advance({ ...g, coins: { ...g.coins, m: 1e9 } }, nodes, model);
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

describe("the economy (theory/175)", () => {
  it("keeps a paid skill paid when its lesson is closed unfinished", () => {
    const g0 = endTutorial(newGame("stub", nodes));
    const n = nodes.find((x) => x.prereqs.length === 0)!;
    const g1 = buy(g0, n);
    expect(g1.sites[n.id]).toBe("laid");
    expect(g1.coins.m).toBeCloseTo(0, 9);
    // the lesson was closed: buying again charges nothing
    expect(canAfford(g1, n)).toBe(true);
    expect(buy(g1, n).coins.m).toBe(g1.coins.m);
    // one paid lesson at a time: no other skill is bought until this one's lesson is taken
    expect(unstarted(g1)).toBe(n.id);
    const other = nodes.find((x) => x.prereqs.length === 0 && x.id !== n.id);
    if (other) expect(() => buy(g1, other)).toThrow();
    const g2 = finishLesson(g1, n, { pass: false, units: { [n.unit]: false } }, nodes).g;
    expect(unstarted(g2)).toBeUndefined();
  });
  it("meets the scale: the first building earns 60 a minute, and a finished town a billion", () => {
    const e = skillEconomy(nodes), N = nodes.length, m0 = Math.log1p(nextInterval(S0)), mM = Math.log1p(nextInterval(S_MASTERED));
    expect(e.s * e.q * m0).toBeCloseTo(60, 9);
    expect((e.s * e.q ** N * N * mM * (1 + UPGRADES)) / 1e9).toBeCloseTo(1, 9);
  });
  it("lets a player who buys everything at once have the share of the upgrades on offer that it has of the skills", async () => {
    const { pkg } = await loadContent("grade4"), course = normalize(pkg), e = skillEconomy(course, cardsWorth(pkg)), N = course.length;
    const all = (h?: Parameters<typeof simulate>[4]) => simulate(course, cardsWorth(pkg), e, 679, h), waited = (r: ReturnType<typeof all>) => r.steps.reduce((a, s) => a + s.waited, 0);
    const typical = all(), fast = all({ pace: 1 / TYPICAL }), minutes = typical.steps.at(-1)!.minutes;
    for (const r of [typical, fast, all({ pace: 3 })]) expect(r.steps).toHaveLength(N);
    // with n of the N skills it has about n/N of the upgrades its n buildings offer, over several players: one alone is a tenth or
    // two ahead or behind for a while, as the luck of its reviews has it
    const several = [679, 1, 2, 3, 4, 5, 99, 1234].map((seed) => simulate(course, cardsWorth(pkg), e, seed).steps);
    for (let n = 2; n < N; n++) expect(Math.abs(several.reduce((a, s) => a + s[n].upgrades, 0) / several.length / (n * UPGRADES) - n / N), `after ${n}`).toBeLessThan(0.1);
    expect(typical.steps[1].upgrades).toBe(1);
    expect(typical.steps[10].upgrades).toBeLessThan(15);
    // a wait of a minute or two at most, whether or not it learns facts, and little of it in all
    for (const r of [typical, all({ cards: false })]) { expect(Math.max(...r.steps.map((s) => s.waited))).toBeLessThan(3); expect(waited(r)).toBeLessThan(minutes / 100); }
    // it runs low: a skilled player gets to the next skill with about its price, and a typical one with a few times that
    const held = (r: ReturnType<typeof all>) => { const h = r.steps.slice(1).map((s, n) => s.had / e.skills[n + 1]).sort((a, b) => a - b); return h[h.length >> 1]; };
    expect(held(fast)).toBeLessThan(2); expect(held(typical)).toBeLessThan(4);
    // another seed than the prices were fitted to, so a little over their bound
    expect(Math.max(...fast.steps.map((s) => s.waited))).toBeLessThan(8);
    expect(waited(all({ upgrades: 0 }))).toBeGreaterThan(minutes / 5);
    expect(all({ reviews: false }).steps.length).toBeLessThan(N / 5);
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
