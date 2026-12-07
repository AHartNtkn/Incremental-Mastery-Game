import { describe, expect, it } from "vitest";
import { groupSize, pickSeed, scoredSeeds } from "./problems";
import { expose, recall, W, type UnitMem } from "./memory";
import { atLesson, posable, type Draw } from "../../../interfaces/src/engine/skillfree";

const all = () => true;

describe("pickSeed (note 129 §3)", () => {
  it("poses every unmet problem before any repeat", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 4; k++) { const s = pickSeed(3, met, 0, all); expect(met[s]).toBeUndefined(); met[s] = expose(undefined, "good", 0); }
    expect(Object.keys(met).length).toBe(4);
  });
  it("then poses the problem least likely recalled", () => {
    const met: Record<number, UnitMem> = { 0: expose(undefined, "easy", 0), 1: expose(undefined, "again", 0), 2: expose(undefined, "good", 5) };
    expect(pickSeed(2, met, 10, all)).toBe(1);
  });
  it("poses the bank problem when the family has no stored instances", () => {
    expect(pickSeed(undefined, {}, 0, all)).toBe(0);
    expect(pickSeed(0, { 0: expose(undefined, "good", 0) }, 1, all)).toBe(0);
  });
});

describe("expose", () => {
  it("starts a shown problem at w0 and a solved one at its grade's first stability", () => {
    expect(expose(undefined, "again", 0).s).toBe(W[0]);
    expect(expose(undefined, "good", 0).s).toBeGreaterThan(W[0]);
  });
  it("a problem shown again never gains stability; one solved again does", () => {
    const m = expose(undefined, "good", 0);
    expect(expose(m, "again", 30).s).toBeLessThanOrEqual(m.s);
    expect(expose(m, "good", 30).s).toBeGreaterThan(m.s);
    expect(recall(m.s, 30)).toBeLessThan(1);
  });
});

describe("scoredSeeds (theory/136)", () => {
  // twenty problems in two answer classes; one problem's random play passes 0.1
  const two: Draw = { classes: Array.from({ length: 20 }, (_, k) => k % 2), accepts: [[0], [1]], g1: 0.1, sheet: true };
  const many: Draw = { classes: Array.from({ length: 30 }, (_, k) => k), accepts: Array.from({ length: 30 }, (_, k) => [k]), g1: 0.01, sheet: true };
  it("poses a whole posing's every problem, each once (theory/137)", () => {
    const ss = scoredSeeds({ ...two, whole: true }, { 3: expose(undefined, "good", 0) }, 0.01, 0.05, all);
    expect([...ss].sort((a, b) => a - b)).toEqual(Array.from({ length: 20 }, (_, k) => k));
    expect(groupSize({ ...two, whole: true }, undefined, 0, all)).toBe(20);
  });
  it("poses one unmet problem alone where a skill-free answer is rare", () => {
    expect(scoredSeeds(many, { 0: expose(undefined, "good", 0) }, 1, 0.05, all).length).toBe(1);
  });
  it("poses a two-way decision as five fresh problems, each recorded by its own seed", () => {
    const ss = scoredSeeds(two, {}, 0, 0.05, all);
    expect(ss.length).toBe(5);
    expect(new Set(ss).size).toBe(5);
  });
  it("prefers unmet problems, and adds members while recall stays high", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 18; k++) met[k] = expose(undefined, "again", 0);
    // classes drawn in turn (0, 1, 0, ...): each class's unmet problem comes first
    let i = 0;
    const ss = scoredSeeds(two, met, 0.01, 0.05, all, () => (i++ % 4 < 2 ? 0 : 0.99));
    expect(ss.slice(0, 2).sort()).toEqual([18, 19]);
    expect(ss.length).toBeGreaterThan(5);
  });
  it("adds problems until the product of recall-or-guess is at most the bound", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 30; k++) met[k] = expose(undefined, "again", 0);
    const ss = scoredSeeds(many, met, 27, 0.05, all);
    const r = recall(W[0], 27), q = r + (1 - r) * (1 / 30);
    expect(ss.length).toBe(Math.ceil(Math.log(0.05) / Math.log(q)));
  });
});

describe("groupSize (theory/136)", () => {
  it("is 1 with no draw, the fresh group otherwise, and grows as recall stays high", () => {
    const many: Draw = { classes: [0, 1, 2, 3, 4, 5], accepts: [[0], [1], [2], [3], [4], [5]], g1: 0.01, sheet: false };
    expect(groupSize(undefined, undefined, 0, all)).toBe(1);
    expect(groupSize(many, { 0: expose(undefined, "good", 0) }, 1, all)).toBe(1);
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 6; k++) met[k] = expose(undefined, "again", 0);
    expect(groupSize(many, met, 2, all)).toBeGreaterThan(groupSize(many, met, 200, all));
  });
});

describe("withGroups (note 129 §3)", () => {
  it("prices each day's review by the group its problems' recall needs that day", async () => {
    const { normalize } = await import("../content/schema");
    const { STUB } = await import("../content/stub-package");
    const { Model } = await import("./planner");
    const { newGame, withGroups } = await import("./game");
    const nodes = normalize(STUB), model = new Model(nodes);
    const n = nodes[0], item = n.reviewItems[0];
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 6; k++) met[k] = expose(undefined, "again", 0);
    const g = { ...newGame("stub", nodes), founded: 0, problems: { [item]: met } };
    expect(withGroups(g, nodes, model)).toBe(model);
    const draw: Draw = { classes: [0, 1, 2, 3, 4, 5], accepts: [[0], [1], [2], [3], [4], [5]], g1: 0.01, sheet: false };
    const m = withGroups(g, nodes, model, (id) => (id === item ? { draw, n: 1 } : undefined));
    expect(m.reviewMin).toEqual(model.reviewMin);
    const d1 = m.dayModel!(1), d300 = m.dayModel!(300);
    expect(d1.reviewMin[0]).toBe(model.reviewMin[0] * groupSize(draw, met, 1, all));
    expect(d1.reviewMin[0]).toBeGreaterThan(d300.reviewMin[0]);
    expect(d1.reviewMin[1]).toBe(model.reviewMin[1]);
    expect(d1.standard).toBe(model);
  });
});

describe("a problem's own prerequisites (P, locked, \"Made for this skill\")", () => {
  // six problems in six answer classes; seeds 4 and 5 need skill B, seed 5 skill C too
  const draw: Draw = { classes: [0, 1, 2, 3, 4, 5], accepts: [[0], [1], [2], [3], [4], [5]], g1: 0.01, sheet: false, needs: { 4: ["B"], 5: ["B", "C"] } };
  const onlyB = posable(draw, (k) => k === "B"), both = posable(draw, (k) => k === "B" || k === "C"), none = posable(draw, () => false);
  it("opens a problem once every skill it needs is learned", () => {
    expect([0, 1, 2, 3, 4, 5].filter(none)).toEqual([0, 1, 2, 3]);
    expect([0, 1, 2, 3, 4, 5].filter(onlyB)).toEqual([0, 1, 2, 3, 4]);
    expect([0, 1, 2, 3, 4, 5].filter(both)).toEqual([0, 1, 2, 3, 4, 5]);
    expect([0, 1, 2, 3, 4, 5].filter(atLesson(draw))).toEqual([0, 1, 2, 3]);
  });
  it("never poses a locked problem, in any posing or pick", () => {
    for (let k = 0; k < 200; k++) {
      for (const s of scoredSeeds(draw, {}, 0, 1e-9, none)) expect(s).toBeLessThan(4);
      for (const s of scoredSeeds(draw, {}, 0, 1e-9, onlyB)) expect(s).not.toBe(5);
      expect(pickSeed(5, {}, 0, none)).toBeLessThan(4);
    }
    // with every open problem met, the least recalled open one comes back, never a locked one
    const met: Record<number, UnitMem> = { 0: expose(undefined, "good", 0), 1: expose(undefined, "good", 0), 2: expose(undefined, "good", 0), 3: expose(undefined, "easy", 0) };
    expect(pickSeed(5, met, 10, none)).toBeLessThan(3);
    expect(pickSeed(5, met, 10, both)).toBeGreaterThanOrEqual(4);
  });
  it("draws from the classes the open problems hold", () => {
    // the last class drawn each time: the last open problem
    const last = () => 0.99;
    expect(scoredSeeds(draw, {}, 0, 0.05, none, last)[0]).toBe(3);
    expect(scoredSeeds(draw, {}, 0, 0.05, onlyB, last)[0]).toBe(4);
    expect(scoredSeeds(draw, {}, 0, 0.05, both, last)[0]).toBe(5);
  });
  it("sizes a group on the open problems only", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 6; k++) met[k] = expose(undefined, "again", 0);
    // recall is high just after the problems were shown, so every open problem is taken
    expect(groupSize(draw, met, 0.01, none)).toBe(4);
    expect(groupSize(draw, met, 0.01, both)).toBe(6);
  });
  it("prices the planner's day on the problems the town can be posed now", async () => {
    const { normalize } = await import("../content/schema");
    const { STUB } = await import("../content/stub-package");
    const { Model } = await import("./planner");
    const { newGame, withGroups } = await import("./game");
    const nodes = normalize(STUB), model = new Model(nodes);
    const item = nodes[0].reviewItems[0], other = nodes[1].id;
    const gated: Draw = { ...draw, needs: { 4: [other], 5: [other] } };
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 6; k++) met[k] = expose(undefined, "again", 0);
    const g = { ...newGame("stub", nodes), founded: 0, problems: { [item]: met } };
    const sized = (h: typeof g) => withGroups(h, nodes, model, (id) => (id === item ? { draw: gated, n: 1 } : undefined)).dayModel!(0).reviewMin[0];
    expect(sized(g)).toBe(model.reviewMin[0] * groupSize(gated, met, 0, (s) => s < 4));
    expect(sized({ ...g, sites: { ...g.sites, [other]: "built" } })).toBe(model.reviewMin[0] * groupSize(gated, met, 0, all));
  });
});

describe("a lesson opens once one of its problems can be posed (design.md A5)", () => {
  it("offers a choice whose every problem serves another step only once one such step is learned", async () => {
    const { normalize } = await import("../content/schema");
    const { STUB } = await import("../content/stub-package");
    const { Model, SimState, frontier } = await import("./planner");
    const { advance, lessonChoices, newGame } = await import("./game");
    const plain = normalize(STUB);
    const id = (k: string) => plain.findIndex((n) => n.id === k);
    // multf has no prerequisites; each of its problems needs add, or both sub and area
    const item = plain[id("multf")].lessonItems[0];
    const draw: Draw = { classes: [0, 1, 2], accepts: [[0], [1], [2]], g1: 0.01, sheet: false, needs: { 0: ["add"], 1: ["sub", "area"], 2: ["add", "sub"] } };
    const pkg = { ...STUB, items: { ...STUB.items, [item]: { ...STUB.items[item], draw } } };
    const nodes = normalize(pkg), model = new Model(nodes);
    expect(nodes[id("multf")].opens).toEqual([["add"], ["area", "sub"]]);
    // one problem that needs nothing more and the lesson opens with the prerequisites
    const open = normalize({ ...STUB, items: { ...STUB.items, [item]: { ...STUB.items[item], draw: { ...draw, needs: { 0: ["add"] } } } } });
    expect(open[id("multf")].opens).toBeUndefined();
    const learned = (...ks: string[]) => {
      const st = SimState.from(model, {}, 0);
      for (const k of ks) { st.learned[model.own[id(k)]] = 1; st.mastered[model.own[id(k)]] = 1; }
      return frontier(model, st).map((i) => nodes[i].id);
    };
    expect(learned()).not.toContain("multf");
    expect(learned("add")).toContain("multf");
    expect(learned("area")).not.toContain("multf");
    expect(learned("area", "sub")).toContain("multf");
    // the game's offer is the same frontier
    const g = advance(newGame("stub", nodes), nodes, model);
    expect(lessonChoices(g, nodes, model)).not.toContain("multf");
    expect(lessonChoices(g, nodes, model)).toContain("add");
  });
});
