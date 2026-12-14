import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { countDrops, factorPairs, isBase, keepDrops, lenDrops, screenLen, takeBackDrops, type FactorPairsState } from "./factor_pairs";

// The judge for this skill's own steps (the skill's definition lists none, so `component_brief.py judge` has no
// rule to answer with): fp.fit is right when k is the most sticks of a that fit in n; fp.pair is right when the
// row kept is flush with n.
const judge = (rule: string, inputs: number[], result: unknown): "right" | "wrong" => {
  if (rule === "fp.fit") return Math.floor(inputs[0] / inputs[1]) === result ? "right" : "wrong";
  const [n, a, k] = inputs;
  return a * k === n && JSON.stringify(result) === JSON.stringify([a, k]) ? "right" : "wrong";
};
type Own = Extract<FactorPairsState["steps"][number], { kind: "own" }>;
const last = (s: FactorPairsState) => s.steps[s.steps.length - 1] as Own;
const land = (s: FactorPairsState): FactorPairsState => ({ ...s, lift: undefined, held: undefined, via: undefined });
const pick = (c: FactorPairsState[], f: (s: FactorPairsState) => boolean) => { const r = c.filter(f); expect(r.length).toBe(1); return land(r[0]); };
const setLen = (s: FactorPairsState, a: number) => pick(lenDrops(s), (c) => c.a === a);
const setCount = (s: FactorPairsState, k: number) => pick(countDrops(s), (c) => c.k === k);
const keep = (s: FactorPairsState) => land(keepDrops(s)[0]);

describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone, nothing worked out", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 84 });
    expect(s).toMatchObject({ n: 84, a: 1, k: 0, kept: [], steps: [] });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("base: where n = a x q with a 1 to 9, q 0 to 9, the count is given and no other is offered", () => {
    expect(isBase("fp.fit", [36, 4], 9)).toBe(true);
    expect(isBase("fp.fit", [36, 3], 12)).toBe(false); // quotient over 9
    expect(isBase("fp.fit", [36, 12], 3)).toBe(false); // factor over 9
    expect(isBase("fp.fit", [36, 5], 7)).toBe(false); // does not divide
    expect(isBase("fp.pair", [36, 4, 9], [4, 9])).toBe(false);
    const s = setLen(factorPairs.start({ n: 36 }), 4);
    expect(countDrops(s).map((c) => c.k)).toEqual([9]);
    expect(judge("fp.fit", [36, 4], 9)).toBe("right");
    const t = setCount(s, 9);
    expect(last(t)).toMatchObject({ rule: "fp.fit", inputs: [36, 4], result: 9 });
  });

  it("fp.fit not base: the player supplies the count; a wrong one is carried out as given", () => {
    const s = setLen(factorPairs.start({ n: 84 }), 7);
    const offered = countDrops(s).map((c) => c.k);
    expect(offered.length).toBeGreaterThan(10);
    expect(offered).toContain(12);
    expect(offered).toContain(11);
    const right = setCount(s, 12);
    expect(last(right)).toMatchObject({ rule: "fp.fit", inputs: [84, 7], result: 12 });
    expect(judge("fp.fit", [84, 7], 12)).toBe("right");
    const wrong = setCount(s, 11);
    expect(last(wrong)).toMatchObject({ result: 11 });
    expect(judge(last(wrong).rule, last(wrong).inputs as number[], last(wrong).result)).toBe("wrong");
    expect(wrong.k).toBe(11);
    // a number that does not divide: the floor is right, a count that runs over is carried out too
    const t = setLen(factorPairs.start({ n: 84 }), 5);
    expect(judge("fp.fit", [84, 5], 16)).toBe("right");
    expect(setCount(t, 17).k).toBe(17);
  });

  it("the stick length is a part of fp.fit and lifts the row; the offered counts don't depend on the answer", () => {
    let s = setCount(setLen(factorPairs.start({ n: 84 }), 3), 20);
    s = setLen(s, 7);
    expect(s.k).toBe(0);
    expect(s.steps.map((x) => x.kind)).toEqual(["part", "own", "part"]);
    expect(Math.max(...countDrops(s).map((c) => c.k))).toBe(Math.floor(screenLen(84) / 7));
  });

  it("fp.pair: any row can be kept; the shelf holds what was kept, flush or not", () => {
    let s = factorPairs.start({ n: 84 });
    expect(keepDrops(s)).toEqual([]); // no row yet
    s = setCount(setLen(s, 7), 12);
    s = keep(s);
    expect(last(s)).toMatchObject({ rule: "fp.pair", inputs: [84, 7, 12], result: [7, 12] });
    expect(judge("fp.pair", [84, 7, 12], [7, 12])).toBe("right");
    expect(s).toMatchObject({ a: 1, k: 0 });
    s = keep(setCount(setLen(s, 5), 17));
    expect(last(s)).toMatchObject({ rule: "fp.pair", inputs: [84, 5, 17], result: [5, 17] });
    expect(judge("fp.pair", [84, 5, 17], [5, 17])).toBe("wrong");
    expect(factorPairs.result(s)).toEqual([[7, 12], [5, 17]]);
    expect(records(s).map((r) => (r.record as Own).rule)).toEqual(["fp.fit", "fp.fit", "fp.pair", "fp.fit", "fp.fit", "fp.pair"]);
  });

  it("a card pulled back up from the shelf is the row again, and is named by its card", () => {
    let s = keep(setCount(setLen(factorPairs.start({ n: 84 }), 5), 17));
    s = keep(setCount(setLen(s, 7), 12));
    const back = takeBackDrops(s);
    expect(back.map((c) => factorPairs.dragged(c))).toEqual(["card-0", "card-1"]);
    const t = land(back[0]);
    expect(t).toMatchObject({ kept: [[7, 12]], a: 5, k: 17 });
    expect(t.steps[t.steps.length - 1]).toEqual({ kind: "part", rule: "fp.pair" });
    expect(factorPairs.result(t)).toEqual([[7, 12]]);
  });

  it("moves are the drags' targets, each recorded, and dragged names the piece", () => {
    for (const n of [1, 2, 7, 36, 84, 360, 1000]) {
      let s = factorPairs.start({ n });
      const m0 = factorPairs.moves(s);
      expect(m0.length).toBeGreaterThan(0);
      expect(m0.every((c) => c.steps.length === 1 && ["len-handle", "count-handle"].includes(factorPairs.dragged(c)))).toBe(true);
      s = setCount(n === 1 ? s : setLen(s, 2), 1);
      const ms = factorPairs.moves(s);
      expect(ms.every((c) => c.steps.length === s.steps.length + 1)).toBe(true);
      const via = new Set(ms.map((c) => factorPairs.dragged(c)));
      expect(via.has("len-handle") && via.has("row")).toBe(true); // the count handle has no drop where the base count is the one laid
    }
  });
});
