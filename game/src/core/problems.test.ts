import { describe, expect, it } from "vitest";
import { groupSize, pickSeed, scoredSeeds } from "./problems";
import { expose, recall, W, type UnitMem } from "./memory";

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

describe("scoredSeeds (note 129 §3)", () => {
  it("poses one unmet problem alone", () => {
    expect(scoredSeeds(3, { 0: expose(undefined, "good", 0) }, 1, 0.05).length).toBe(1);
  });
  it("adds the next-least-recalled problems until the product of recalls is at most the bound", () => {
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 10; k++) met[k] = expose(undefined, "again", 0);
    const ss = scoredSeeds(9, met, 27, 0.05);
    const r = recall(W[0], 27);
    expect(ss.length).toBe(Math.ceil(Math.log(0.05) / Math.log(r)));
    expect(new Set(ss).size).toBe(ss.length);
  });
});

describe("groupSize (note 129 §3)", () => {
  it("is 1 with no stored problems or while an unmet one is left, and grows as recall stays high", () => {
    expect(groupSize(undefined, undefined, 0)).toBe(1);
    expect(groupSize(5, { 0: expose(undefined, "good", 0) }, 1)).toBe(1);
    const met: Record<number, UnitMem> = {};
    for (let k = 0; k < 6; k++) met[k] = expose(undefined, "again", 0);
    expect(groupSize(5, met, 2)).toBeGreaterThan(groupSize(5, met, 200));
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
    const m = withGroups(g, nodes, model, (id) => (id === item ? 5 : undefined));
    expect(m.reviewMin).toEqual(model.reviewMin);
    const d1 = m.dayModel!(1), d300 = m.dayModel!(300);
    expect(d1.reviewMin[0]).toBe(model.reviewMin[0] * groupSize(5, met, 1));
    expect(d1.reviewMin[0]).toBeGreaterThan(d300.reviewMin[0]);
    expect(d1.reviewMin[1]).toBe(model.reviewMin[1]);
    expect(d1.standard).toBe(model);
  });
});
