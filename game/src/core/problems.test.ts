import { describe, expect, it } from "vitest";
import { pickSeed } from "./problems";
import { expose, recall, W, type UnitMem } from "./memory";
import { atLesson, posable, posingRate, type Draw } from "../../../interfaces/src/engine/skillfree";
import type { SkillItem } from "../../../interfaces/src/library/item";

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

describe("posingRate: a posing is one problem (theory/136)", () => {
  const all = () => true;
  it("is the worst problem's own guessing rate where no answer sheet applies", () => {
    expect(posingRate({ classes: [0, 1, 2], accepts: [[0], [1], [2]], g: [0.01, 0.2, 0.05], sheet: false }, all)).toBe(0.2);
  });
  it("is the share of the posable problems one answer passes, where that is higher", () => {
    const d: Draw = { classes: [0, 0, 1, 2], accepts: [[0], [1], [2]], g: [0, 0, 0, 0], sheet: true };
    expect(posingRate(d, all)).toBe(0.5);
    expect(posingRate(d, (s) => s >= 1)).toBeCloseTo(1 / 3);
  });
});

describe("a problem's own prerequisites (P, locked, \"Made for this skill\")", () => {
  // six problems in six answer classes; seeds 4 and 5 need skill B, seed 5 skill C too
  const draw: Draw = { classes: [0, 1, 2, 3, 4, 5], accepts: [[0], [1], [2], [3], [4], [5]], g: [0.01, 0.01, 0.01, 0.01, 0.01, 0.01], sheet: false, needs: { 4: ["B"], 5: ["B", "C"] } };
  const onlyB = posable(draw, (k) => k === "B"), both = posable(draw, (k) => k === "B" || k === "C"), none = posable(draw, () => false);
  it("opens a problem once every skill it needs is learned", () => {
    expect([0, 1, 2, 3, 4, 5].filter(none)).toEqual([0, 1, 2, 3]);
    expect([0, 1, 2, 3, 4, 5].filter(onlyB)).toEqual([0, 1, 2, 3, 4]);
    expect([0, 1, 2, 3, 4, 5].filter(both)).toEqual([0, 1, 2, 3, 4, 5]);
    expect([0, 1, 2, 3, 4, 5].filter(atLesson(draw))).toEqual([0, 1, 2, 3]);
  });
  it("never poses a locked problem, in any posing or pick", () => {
    for (let k = 0; k < 200; k++) {
      expect(pickSeed(5, {}, 0, none)).toBeLessThan(4);
    }
    // with every open problem met, the least recalled open one comes back, never a locked one
    const met: Record<number, UnitMem> = { 0: expose(undefined, "good", 0), 1: expose(undefined, "good", 0), 2: expose(undefined, "good", 0), 3: expose(undefined, "easy", 0) };
    expect(pickSeed(5, met, 10, none)).toBeLessThan(3);
    expect(pickSeed(5, met, 10, both)).toBeGreaterThanOrEqual(4);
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
    expect(plain[id("multf")].item).toBeUndefined();
    const draw: Draw = { classes: [0, 1, 2], accepts: [[0], [1], [2]], g: [0.01, 0.01, 0.01], sheet: false, needs: { 0: ["add"], 1: ["sub", "area"], 2: ["add", "sub"] } };
    const withDraw = (d: Draw) => ({ ...STUB, items: { ...STUB.items, multf: { node: "multf", draw: d } as unknown as SkillItem } });
    const nodes = normalize(withDraw(draw)), model = new Model(nodes);
    expect(nodes[id("multf")].item).toBe("multf");
    expect(nodes[id("multf")].opens).toEqual([["add"], ["area", "sub"]]);
    // one problem that needs nothing more and the lesson opens with the prerequisites
    const open = normalize(withDraw({ ...draw, needs: { 0: ["add"] } }));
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
