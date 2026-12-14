import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { capOf, factorPairs, isBase, isBaseDivision, pullDrops, stateDrops, takeBackDrops, PARTNER, STATE, type PairsState } from "./factor_pairs";

// The skill's definition lists no own steps and the judge has no rules for them, so the verdict of `fp.partner`
// is the checker's own relation: the side given times the side made is the number.
const verdict = (inputs: number[], result: number) => (inputs[1] * result === inputs[0] ? "right" : "wrong");

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const land = (s: PairsState): PairsState => ({ ...s, g: undefined });

/** The drop of a handle that leaves side `v` there. */
const pull = (s: PairsState, axis: "a" | "b", v: number): PairsState => {
  const c = pullDrops(s, axis).filter((x) => (axis === "a" ? x.a : x.b) === v);
  expect(c.length, `a drop of ${axis} to ${v}`).toBe(1);
  return land(c[0]);
};

describe("factor_pairs component", () => {
  it("is in the library and starts from the number alone, nothing worked out", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s).toMatchObject({ n: 36, kept: [], steps: [] });
    expect(s.a).toBeUndefined();
    expect(s.b).toBeUndefined();
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("fp.partner, base values: the player chooses a side, the component works out the other, in one drag", () => {
    const s = pull(factorPairs.start({ n: 36 }), "a", 4);
    expect(s.steps).toHaveLength(1);
    expect(last(s)).toMatchObject({ kind: "own", rule: PARTNER, inputs: [36, 4], result: 9 });
    expect(s).toMatchObject({ a: 4, b: 9 });
    expect(isBase(PARTNER, [36, 4], 9)).toBe(true);
    expect(verdict([36, 4], 9)).toBe("right");
    // the same from the other side
    const t = pull(factorPairs.start({ n: 36 }), "b", 6);
    expect(last(t)).toMatchObject({ inputs: [36, 6], result: 6 });
    expect(t).toMatchObject({ a: 6, b: 6 });
    // with a base side in place the handle offers the one result the rule gives, no other
    const again = pullDrops(s, "b");
    expect(again).toHaveLength(1);
    expect(again[0].b).toBe(9);
  });

  it("fp.partner, values that are not base: the first drag is a part, the player supplies the other side", () => {
    // 36 = 3 x 12: the quotient is over 9
    expect(isBaseDivision(36, 3)).toBe(false);
    let s = pull(factorPairs.start({ n: 36 }), "a", 3);
    expect(s.steps).toEqual([{ kind: "part", rule: PARTNER }]);
    expect(s.a).toBe(3);
    expect(s.b).toBeUndefined();
    // every whole number up to the ruler's end is a drop, the right one and the wrong ones alike
    expect(pullDrops(s, "b").map((c) => c.b)).toEqual(Array.from({ length: capOf(36) }, (_, i) => i + 1));
    const right = pull(s, "b", 12);
    expect(last(right)).toMatchObject({ kind: "own", rule: PARTNER, inputs: [36, 3], result: 12 });
    expect(verdict(last(right).inputs as number[], 12)).toBe("right");
    expect(isBase(PARTNER, [36, 3], 12)).toBe(false);
    const wrong = pull(s, "b", 11);
    expect(last(wrong)).toMatchObject({ inputs: [36, 3], result: 11 });
    expect(verdict([36, 3], 11)).toBe("wrong");
    expect(wrong.b).toBe(11); // carried out as given: 33 squares in the rectangle, 3 left over
    // a side that does not divide: still only a part, and any other side can be made
    s = pull(factorPairs.start({ n: 36 }), "a", 5);
    expect(s.steps).toEqual([{ kind: "part", rule: PARTNER }]);
    expect(verdict([36, 5], 8)).toBe("wrong");
    expect(last(pull(s, "b", 8))).toMatchObject({ inputs: [36, 5], result: 8 });
    // a number whose sides are all over 9, and a prime
    s = pull(factorPairs.start({ n: 97 }), "a", 1); // 97 = 1 x 97: the quotient is over 9
    expect(s.steps).toEqual([{ kind: "part", rule: PARTNER }]);
    expect(last(pull(s, "b", 97))).toMatchObject({ inputs: [97, 1], result: 97 });
    // where n is small, the same step is base: 7 = 1 x 7
    expect(last(pull(factorPairs.start({ n: 7 }), "a", 1))).toMatchObject({ kind: "own", inputs: [7, 1], result: 7 });
  });

  it("fp.state: a finished rectangle is taken to the tray, and a pair back out; every pull drop is recorded", () => {
    let s = pull(pull(factorPairs.start({ n: 36 }), "a", 4), "b", 9);
    expect(stateDrops(factorPairs.start({ n: 36 }))).toEqual([]); // nothing to take yet
    const d = stateDrops(s);
    expect(d).toHaveLength(1);
    s = land(d[0]);
    expect(s.kept).toEqual([[4, 9]]);
    expect(s.a).toBeUndefined();
    expect(last(s)).toMatchObject({ rule: STATE, inputs: [4, 9], result: [4, 9] });
    expect(isBase(STATE, [4, 9], 0)).toBe(true);
    s = pull(pull(s, "a", 3), "b", 12);
    s = land(stateDrops(s)[0]);
    expect(factorPairs.result(s)).toEqual([[4, 9], [3, 12]]);
    // a wrong pair is stated as it is
    s = pull(pull(s, "a", 5), "b", 8);
    s = land(stateDrops(s)[0]);
    expect(s.kept.at(-1)).toEqual([5, 8]);
    // and taken back
    const back = land(takeBackDrops(s, 2)[0]);
    expect(back.kept).toEqual([[4, 9], [3, 12]]);
    expect(back).toMatchObject({ a: 5, b: 8 });
    expect(records(s).map((r) => (r.record as Own).rule)).toEqual([PARTNER, PARTNER, STATE, PARTNER, PARTNER, STATE, PARTNER, PARTNER, STATE]);
  });

  it("works on any number; its moves are its drags' targets and name the piece dragged", () => {
    for (const n of [1, 2, 7, 36, 97, 100, 240]) {
      const s = factorPairs.start({ n });
      const ms = factorPairs.moves(s);
      expect(ms.length).toBe(2 * capOf(n));
      for (const m of ms) {
        expect(m.steps).toHaveLength(1);
        expect(["h-a", "h-b"]).toContain(factorPairs.dragged(m));
      }
    }
    const s = pull(pull(factorPairs.start({ n: 12 }), "a", 3), "b", 4);
    const ms = factorPairs.moves(s);
    expect(ms.filter((m) => factorPairs.dragged(m) === "piece")).toHaveLength(1);
    expect(ms.every((m) => m.steps.length === s.steps.length + 1)).toBe(true);
  });
});
