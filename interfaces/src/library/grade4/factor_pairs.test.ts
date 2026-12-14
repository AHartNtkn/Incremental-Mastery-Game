import { describe, expect, it } from "vitest";
import { allMoves, records } from "../framework";
import { LIBRARY } from "../index";
import { factorPairs, isBase, keepDrops, pullDrops, type FactorPairsState } from "./factor_pairs";

// The skill's definition lists no own steps, so the judge (component_brief.py judge) knows no rule of this
// component. A step's record is checked here against what it must say: the rule's inputs and result.
type Own = Extract<FactorPairsState["steps"][number], { kind: "own" }>;
const last = (s: FactorPairsState) => s.steps[s.steps.length - 1] as Own;
const land = (s: FactorPairsState): FactorPairsState => ({ ...s, g: undefined });
const pull = (s: FactorPairsState, K: number, m: number) => land(pullDrops(s, K).find((c) => last(c).result === m)!);
const keep = (s: FactorPairsState, K: number) => land(keepDrops(s, K)[0]);

describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s.steps).toEqual([]);
    expect(s.rods.every((r) => r === 0)).toBe(true);
    expect(s.shelf).toEqual([]);
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("decides base the same way for every row, whatever n divides by", () => {
    expect(isBase("fp.rows", [36, 4])).toBe(true);
    expect(isBase("fp.rows", [36, 5])).toBe(true); // 5 does not divide 36: still base, by size alone
    expect(isBase("fp.rows", [36, 12])).toBe(false);
    expect(isBase("fp.rows", [96, 4])).toBe(false);
    expect(isBase("fp.keep", [36, 4, 9])).toBe(false);
  });

  it("fp.rows base: the player chooses the row, the component lays the train; one drop per row", () => {
    const s = factorPairs.start({ n: 36 });
    for (const K of [4, 5, 9]) expect(pullDrops(s, K).length).toBe(1);
    expect(last(pullDrops(s, 4)[0])).toMatchObject({ rule: "fp.rows", inputs: [36, 4], result: 9 });
    expect(last(pullDrops(s, 5)[0])).toMatchObject({ inputs: [36, 5], result: 7 }); // 7 rods fit, 1 short of the flag
    // where the single drop's tab is drawn does not depend on the result
    expect(pullDrops(s, 4)[0].g!.x).toBe(pullDrops(s, 5)[0].g!.x);
  });

  it("fp.rows not base: the player supplies the rods; right, short and past are all carried out", () => {
    const s = factorPairs.start({ n: 96 });
    expect(pullDrops(s, 4).map((c) => last(c).result)).toEqual(Array.from({ length: 25 }, (_, i) => i + 1));
    const right = pull(s, 4, 24), wrong = pull(s, 4, 20), past = pull(s, 4, 25);
    expect(last(right)).toMatchObject({ rule: "fp.rows", inputs: [96, 4], result: 24 });
    expect(right.rods[3] * 4).toBe(96); // the train ends on the flag
    expect(wrong.rods[3] * 4).toBe(80); // short of it, as given
    expect(past.rods[3] * 4).toBe(100); // past it, as given
    // a number that large rows are tried too (not base by K)
    expect(pullDrops(factorPairs.start({ n: 36 }), 12).length).toBe(4);
  });

  it("fp.keep: any train can be put down; the pair is as the train was laid", () => {
    let s = factorPairs.start({ n: 36 });
    expect(keepDrops(s, 4)).toEqual([]); // no train yet
    s = pull(s, 4, 9);
    s = pull(s, 5, 7);
    const a = keep(s, 4);
    expect(last(a)).toMatchObject({ rule: "fp.keep", inputs: [36, 4, 9], result: [4, 9] });
    const b = keep(a, 5); // a train that does not end on the flag goes onto the shelf just the same
    expect(last(b)).toMatchObject({ inputs: [36, 5, 7], result: [5, 7] });
    expect(factorPairs.result(b)).toEqual([[4, 9], [5, 7]]);
    expect(records(b).map((r) => r.record.kind)).toEqual(["own", "own", "own", "own"]);
  });

  it("moves are the drops of the drag specs, and each names the piece dragged", () => {
    let s = factorPairs.start({ n: 12 });
    s = pull(s, 3, 4);
    const ms = factorPairs.moves(s);
    expect(allMoves(factorPairs, s, () => undefined).length).toBe(ms.length);
    expect(ms.length).toBe(pullDrops(s, 1).length + pullDrops(s, 2).length + keepDrops(s, 3).length + [4, 5, 6, 7, 8, 9, 10, 11, 12].reduce((a, K) => a + pullDrops(s, K).length, 0) + pullDrops(s, 3).length);
    expect(new Set(ms.map((m) => factorPairs.dragged(m)))).toContain("train-3");
    expect(factorPairs.dragged(keepDrops(s, 3)[0])).toBe("train-3");
    expect(factorPairs.dragged(pullDrops(s, 7)[0])).toBe("tab-7");
  });
});
