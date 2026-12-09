import { describe, expect, it } from "vitest";
import { allMoves, begin, call, callResult, draggedPiece, own, records, type AnyDef, type ComponentDef, type ComponentState } from "./framework";
import { LIBRARY } from "./index";

// Two made-up skills, only to exercise the framework: "inner" joins two heaps by one own step; "outer"
// calls "inner" on two of its three heaps and then joins the result with the third.
type Inner = ComponentState & { heaps: number[]; joined?: number };
const inner: ComponentDef<Inner> = {
  skill: "inner",
  start: (g) => begin("inner", { heaps: [g.a as number, g.b as number] }),
  draggable: () => null as never,
  moves: (s) => (s.joined === undefined ? [{ ...own(s, "join", s.heaps, s.heaps[0] + s.heaps[1], { joined: s.heaps[0] + s.heaps[1] }), g: "heap-0" }] : []),
  dragged: (to) => (to as Inner & { g: string }).g,
  result: (s) => s.joined,
};
type Outer = ComponentState & { heaps: number[]; total?: number };
const outer: ComponentDef<Outer> = {
  skill: "outer",
  start: (g) => begin("outer", { heaps: g.xs as number[] }),
  draggable: () => null as never,
  moves: () => [],
  dragged: () => "none",
  result: (s) => s.total,
};

describe("component framework (note 169)", () => {
  it("names the piece a drop drags, down the chain of calls it is made in", () => {
    const lib = (k: string): AnyDef | undefined => (k === "inner" ? inner : undefined);
    const s = call(outer.start({ xs: [3, 4, 5] }), inner, "first", { a: 3, b: 4 });
    const [to] = allMoves(outer, s, lib);
    expect(draggedPiece(outer, s, to, lib)).toEqual({ at: ["first"], id: "heap-0" });
  });

  it("starts from the givens alone, with nothing recorded", () => {
    const s = outer.start({ xs: [3, 4, 5] });
    expect(s).toEqual({ skill: "outer", heaps: [3, 4, 5], steps: [], calls: {} });
    expect(outer.result(s)).toBeUndefined();
  });

  it("records each own step and each call, with the chain it was made in", () => {
    let s = outer.start({ xs: [3, 4, 5] });
    s = call(s, inner, "first", { a: 3, b: 4 });
    const held = s.calls.first as Inner;
    s = { ...s, calls: { ...s.calls, first: own(held, "join", [3, 4], 8, { joined: 8 }) } }; // a wrong join
    expect(callResult(s, inner, "first")).toBe(8);
    s = own(s, "join", [8, 5], 13, { total: 13 });
    expect(outer.result(s)).toBe(13);
    expect(records(s)).toEqual([
      { chain: ["outer"], record: { kind: "call", skill: "inner", at: "first", givens: { a: 3, b: 4 } } },
      { chain: ["outer", "inner"], record: { kind: "own", rule: "join", inputs: [3, 4], result: 8 } },
      { chain: ["outer"], record: { kind: "own", rule: "join", inputs: [8, 5], result: 13 } },
    ]);
  });

  it("refuses two calls held at one place", () => {
    const s = call(outer.start({ xs: [1, 2, 3] }), inner, "p", { a: 1, b: 2 });
    expect(() => call(s, inner, "p", { a: 2, b: 3 })).toThrow();
  });

  it("files each library component under its own skill id", () => {
    for (const defs of Object.values(LIBRARY))
      for (const [id, def] of Object.entries(defs)) expect(def.skill).toBe(id);
  });
});
