import { describe, expect, it } from "vitest";
import { groupSize, pickSeed, scoredSeeds } from "./problems";
import { expose, recall, W, type UnitMem } from "./memory";
import type { Draw } from "../../../interfaces/src/engine/skillfree";

describe("pickSeed (note 129 §3)", () => {
  it("poses every unmet problem before any repeat", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 4; k++) { const s = pickSeed(3, met, 0); expect(met[s]).toBeUndefined(); met[s] = expose(undefined, "good", 0); }
    expect(Object.keys(met).length).toBe(4);
  });
  it("then poses the problem least likely recalled", () => {
    const met: Record<number, UnitMem> = { 0: expose(undefined, "easy", 0), 1: expose(undefined, "again", 0), 2: expose(undefined, "good", 5) };
    expect(pickSeed(2, met, 10)).toBe(1);
  });
  it("poses the bank problem when the family has no stored instances", () => {
    expect(pickSeed(undefined, {}, 0)).toBe(0);
    expect(pickSeed(0, { 0: expose(undefined, "good", 0) }, 1)).toBe(0);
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
    const ss = scoredSeeds({ ...two, whole: true }, { 3: expose(undefined, "good", 0) }, 0.01, 0.05);
    expect([...ss].sort((a, b) => a - b)).toEqual(Array.from({ length: 20 }, (_, k) => k));
    expect(groupSize({ ...two, whole: true }, undefined, 0)).toBe(20);
  });
  it("poses one unmet problem alone where a skill-free answer is rare", () => {
    expect(scoredSeeds(many, { 0: expose(undefined, "good", 0) }, 1, 0.05).length).toBe(1);
  });
  it("poses a two-way decision as five fresh problems, each recorded by its own seed", () => {
    const ss = scoredSeeds(two, {}, 0, 0.05);
    expect(ss.length).toBe(5);
    expect(new Set(ss).size).toBe(5);
  });
  it("prefers unmet problems, and adds members while recall stays high", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 18; k++) met[k] = expose(undefined, "again", 0);
    // classes drawn in turn (0, 1, 0, ...): each class's unmet problem comes first
    let i = 0;
    const ss = scoredSeeds(two, met, 0.01, 0.05, () => (i++ % 4 < 2 ? 0 : 0.99));
    expect(ss.slice(0, 2).sort()).toEqual([18, 19]);
    expect(ss.length).toBeGreaterThan(5);
  });
  it("adds problems until the product of recall-or-guess is at most the bound", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 30; k++) met[k] = expose(undefined, "again", 0);
    const ss = scoredSeeds(many, met, 27, 0.05);
    const r = recall(W[0], 27), q = r + (1 - r) * (1 / 30);
    expect(ss.length).toBe(Math.ceil(Math.log(0.05) / Math.log(q)));
  });
});

describe("groupSize (theory/136)", () => {
  it("is 1 with no draw, the fresh group otherwise, and grows as recall stays high", () => {
    const many: Draw = { classes: [0, 1, 2, 3, 4, 5], accepts: [[0], [1], [2], [3], [4], [5]], g1: 0.01, sheet: false };
    expect(groupSize(undefined, undefined, 0)).toBe(1);
    expect(groupSize(many, { 0: expose(undefined, "good", 0) }, 1)).toBe(1);
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 6; k++) met[k] = expose(undefined, "again", 0);
    expect(groupSize(many, met, 2)).toBeGreaterThan(groupSize(many, met, 200));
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
    expect(d1.reviewMin[0]).toBe(model.reviewMin[0] * groupSize(draw, met, 1));
    expect(d1.reviewMin[0]).toBeGreaterThan(d300.reviewMin[0]);
    expect(d1.reviewMin[1]).toBe(model.reviewMin[1]);
    expect(d1.standard).toBe(model);
  });
});
