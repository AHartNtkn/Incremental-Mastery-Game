import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { allMoves, counts, records } from "../framework";
import { LIBRARY } from "../index";
import { PAIR, factorPairs as def, isBase, listDrop, pinDrop, type Pair, type PairsState } from "./factor_pairs";

const lib = (s: string) => LIBRARY.grade4[s];
type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const lastOwn = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
/** The pulls a player makes: the tab of "across" or "down" pulled to k cells (a drop of the component's own). */
const pulled = (s: PairsState, tab: "ha" | "hb", k: number) => def.moves(s).find((t) => t.last === tab && t[tab === "ha" ? "a" : "b"] === k)!;
// The judge has no rule for this skill (it lists no own steps and prints None), so a step is right by the rule in
// the component's header: across x down is the number, and no listed pair is the same up to order.
const right = ([n, listed]: [number, Pair[]], [a, b]: Pair) => a * b === n && !listed.some(([x, y]) => (x === a && y === b) || (x === b && y === a));

describe("factor_pairs component", () => {
  it("is in the library; starts from the givens alone: nothing built, nothing listed, no result", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(def);
    const s = def.start({ n: 24 });
    expect(s).toMatchObject({ n: 24, a: 0, b: 0, pairs: [], steps: [], calls: {} });
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
    expect(def.moves(s).every((t) => t.pairs.length === 0)).toBe(true); // no rectangle yet, so nothing to carry
  });

  it("the pulls are parts of the step; the carry finishes it and is recorded with the pair as built", () => {
    let s = def.start({ n: 24 });
    s = pulled(s, "ha", 8);
    s = pulled(s, "hb", 3);
    expect(s.steps).toEqual([{ kind: "part", rule: PAIR }, { kind: "part", rule: PAIR }]);
    expect(s).toMatchObject({ a: 8, b: 3 });
    const done = def.moves(s).find((t) => t.pairs.length === 1)!;
    expect(lastOwn(done)).toMatchObject({ kind: "own", rule: PAIR, inputs: [24, []], result: [8, 3] });
    expect(right([24, []], [8, 3])).toBe(true);
    expect(done).toMatchObject({ a: 0, b: 0, pairs: [[8, 3]] });
    expect(def.result(done)).toEqual([[8, 3]]);
    expect(def.dragged(done)).toBe("pair-0");
    expect(def.dragged(s)).toBe("hb");
  });

  it("a wrong pair, the same pair twice and the pair turned round are all carried out as built", () => {
    let s = def.start({ n: 24 });
    s = listDrop(pulled(pulled(s, "ha", 5), "hb", 5)); // 5 x 5
    expect(lastOwn(s).result).toEqual([5, 5]);
    expect(right([24, []], [5, 5])).toBe(false);
    s = pinDrop(s, 4, 6);
    expect(right([24, [[5, 5]]], [4, 6])).toBe(true);
    s = pinDrop(s, 6, 4); // turned round: listed all the same
    expect(lastOwn(s)).toMatchObject({ inputs: [24, [[5, 5], [4, 6]]], result: [6, 4] });
    expect(right([24, [[5, 5], [4, 6]]], [6, 4])).toBe(false);
    s = pinDrop(s, 4, 6);
    expect(def.result(s)).toEqual([[5, 5], [4, 6], [6, 4], [4, 6]]);
  });

  it("works on the largest values: 100 = 1 x 100, 100 x 1 and 10 x 10; a prime; a square", () => {
    for (const [n, a, b] of [[100, 1, 100], [100, 100, 1], [100, 10, 10], [97, 1, 97], [91, 7, 13], [49, 7, 7]] as [number, number, number][]) {
      const s = pinDrop(def.start({ n }), a, b);
      expect(lastOwn(s).result).toEqual([a, b]);
      expect(right([n, []], [a, b])).toBe(true);
    }
    const s = def.start({ n: 100 });
    expect(def.moves(pulled(s, "ha", 100)).some((t) => t.last === "ha")).toBe(true); // and not to 100 again
    expect(def.moves(pulled(s, "ha", 100)).some((t) => t.last === "ha" && t.a === 100)).toBe(false); // already there: no move to it
    expect(pulled(s, "hb", 100).b).toBe(100);
  });

  it("base or not by the sides: one-digit sides are the base's facts, a side of two digits is not", () => {
    expect(isBase(PAIR, [12, []], [3, 4])).toBe(true);
    expect(isBase(PAIR, [81, []], [9, 9])).toBe(true);
    expect(isBase(PAIR, [91, []], [7, 13])).toBe(false);
    expect(isBase(PAIR, [97, []], [1, 97])).toBe(false);
    expect(isBase(PAIR, [100, []], [10, 10])).toBe(false);
  });

  it("nothing is blocked: a carry needs a rectangle, and every other drop is a pull to any length 0 to 100", () => {
    const s = pulled(def.start({ n: 12 }), "ha", 4);
    const m = def.moves(s);
    expect(m.filter((t) => t.steps.at(-1)!.kind === "own").length).toBe(0); // only one side built: no rectangle to carry
    expect(m.length).toBe(100 + 100); // across: 0..100 but 4; down: 1..100 (it is at 0)
    const full = pulled(s, "hb", 3);
    expect(def.moves(full).filter((t) => t.steps.at(-1)!.kind === "own").length).toBe(1);
    expect(def.moves(full).every((t) => counts(t.steps.at(-1)!))).toBe(true);
  });

  it("records, moves and the pieces: each entry and each of its two sides, with ids", () => {
    let s = def.start({ n: 12 });
    s = pinDrop(pinDrop(s, 3, 4), 2, 6);
    expect(records(s).every((r) => r.chain.join() === "factor_pairs")).toBe(true);
    expect(def.resultPieces!(s)).toEqual([
      { id: "pair-0", value: [3, 4] }, { id: "pair-0-0", value: 3 }, { id: "pair-0-1", value: 4 },
      { id: "pair-1", value: [2, 6] }, { id: "pair-1-0", value: 2 }, { id: "pair-1-1", value: 6 },
    ]);
    expect(allMoves(def, s, lib).length).toBe(def.moves(s).length);
    for (const t of def.moves(s)) expect(["ha", "hb"]).toContain(def.dragged(t));
  });

  it("draws the number once unless the caller shows it, the pieces with ids, and the listed pair's sides", () => {
    const html = (st: PairsState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 760, height: 560, onDropState: () => {} } as never));
    const s0 = def.start({ n: 12 });
    const h0 = html(s0);
    expect(h0.match(/>12</g)?.length).toBe(1);
    expect(h0).toContain('id="card"');
    expect(html({ ...s0, shown: ["n"] })).not.toContain('id="card"');
    const s1 = listDrop(pulled(pulled(s0, "ha", 3), "hb", 4));
    const h1 = html(s1);
    for (const id of ["ha", "hb", "pair-0", "pair-0-0", "pair-0-1"]) expect(h1).toContain(`id="${id}"`);
    const h2 = html(pulled(pulled(s0, "ha", 3), "hb", 4));
    expect(h2).toContain('id="pair-0"'); // the rectangle being made carries the id its entry will have
  });
});
