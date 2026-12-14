import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { factorPairs, isBase, layDrop, maxD, maxQ, pairDrop, type PairsState } from "./factor_pairs";

// The skill defines no own steps and the step library has no rule for it (`judge` answers nothing), so the
// rules this component names itself are judged here, from what they mean:
//   fp.divide [n, d] -> q   is right when q = floor(n / d)
//   fp.pair [n, d, q] -> [d, q]   is right when d * q = n
const divideRight = (n: number, d: number, q: number) => q === Math.floor(n / d);
const pairRight = (n: number, d: number, q: number) => d * q === n;

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const land = (s: PairsState): PairsState => ({ ...s, g: undefined, held: undefined });
const strip = (s: PairsState) => JSON.stringify({ ...s, g: undefined, held: undefined });

describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s).toMatchObject({ n: 36, tries: [], pairs: [], steps: [] });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("decides base the way fact_quotient takes its values", () => {
    expect(isBase(48, 6)).toBe(true); // 6 x 8
    expect(isBase(48, 5)).toBe(true); // 5 x 9 = 45, 3 over
    expect(isBase(48, 4)).toBe(false); // quotient 12
    expect(isBase(48, 1)).toBe(false);
    expect(isBase(96, 12)).toBe(false); // divisor over 9
    expect(isBase(36, 4)).toBe(true);
    expect(isBase(36, 3)).toBe(false);
  });

  it("fp.divide, base: the player chooses d, the component works out the rows, however far down the handle went", () => {
    const s = factorPairs.start({ n: 48 });
    const a = land(layDrop(s, 6, 3)), b = land(layDrop(s, 6, 40));
    for (const r of [a, b]) {
      expect(last(r)).toMatchObject({ rule: "fp.divide", inputs: [48, 6], result: 8 });
      expect(r.tries[0]).toMatchObject({ d: 6, q: 8, placed: 48, loose: 0 });
      expect(divideRight(48, 6, last(r).result as number)).toBe(true);
    }
    // a d that does not go in: the component still works out the rows, and the rest stays loose
    const c = land(layDrop(s, 5, 2));
    expect(last(c)).toMatchObject({ inputs: [48, 5], result: 9 });
    expect(c.tries[0]).toMatchObject({ placed: 45, loose: 3 });
    expect(divideRight(48, 5, 9)).toBe(true);
  });

  it("fp.divide, not base: the player supplies the quotient by the rows; right and wrong are carried out as given", () => {
    const s = factorPairs.start({ n: 48 });
    const right = land(layDrop(s, 4, 12));
    expect(last(right)).toMatchObject({ rule: "fp.divide", inputs: [48, 4], result: 12 });
    expect(right.tries[0]).toMatchObject({ d: 4, q: 12, placed: 48, loose: 0 });
    expect(divideRight(48, 4, 12)).toBe(true);
    const few = land(layDrop(s, 4, 10)); // two rows short
    expect(few.tries[0]).toMatchObject({ q: 10, placed: 40, loose: 8 });
    expect(divideRight(48, 4, 10)).toBe(false);
    const many = land(layDrop(s, 4, 14)); // runs out of tiles
    expect(many.tries[0]).toMatchObject({ q: 14, placed: 48, loose: 0 });
    expect(divideRight(48, 4, 14)).toBe(false);
    const big = land(layDrop(factorPairs.start({ n: 96 }), 12, 8));
    expect(last(big)).toMatchObject({ inputs: [96, 12], result: 8 });
    expect(divideRight(96, 12, 8)).toBe(true);
  });

  it("fp.pair: the rectangle goes to the tray whether or not it used the n tiles", () => {
    let s = land(layDrop(factorPairs.start({ n: 48 }), 6, 1));
    s = land(layDrop(s, 5, 1));
    expect(s.tries.map((t) => t.d)).toEqual([6, 5]);
    const good = land(pairDrop(s, s.tries[0]));
    expect(last(good)).toMatchObject({ rule: "fp.pair", inputs: [48, 6, 8], result: [6, 8] });
    expect(pairRight(48, 6, 8)).toBe(true);
    const bad = land(pairDrop(good, good.tries[0])); // 5 x 9 with 3 loose
    expect(last(bad)).toMatchObject({ rule: "fp.pair", inputs: [48, 5, 9], result: [5, 9] });
    expect(pairRight(48, 5, 9)).toBe(false);
    expect(factorPairs.result(bad)).toEqual([[6, 8], [5, 9]]);
    expect(bad.tries).toEqual([]);
    expect(records(bad).map((r) => (r.record as Own).rule)).toEqual(["fp.divide", "fp.divide", "fp.pair", "fp.pair"]);
  });

  it("works on any n, records every drop, and moves are the drags' targets", () => {
    for (const n of [1, 2, 7, 36, 48, 97, 100, 144]) {
      const s = factorPairs.start({ n });
      const ms = factorPairs.moves(s);
      expect(ms.length).toBe(maxD(n) * maxQ(n));
      expect(ms.every((m) => m.steps.length === 1 && factorPairs.dragged(m) === "corner")).toBe(true);
    }
    let s = land(layDrop(factorPairs.start({ n: 12 }), 3, 4));
    const ms = factorPairs.moves(s);
    const pairs = ms.filter((m) => factorPairs.dragged(m) === "t-0");
    expect(pairs.length).toBe(1);
    expect(factorPairs.dragged(pairs[0])).toBe("t-0");
    // two drops that differ only in where the handle was dropped lead to the same state when the step is base
    const q = factorPairs.start({ n: 48 });
    expect(strip(layDrop(q, 6, 2))).toBe(strip(layDrop(q, 6, 30)));
    s = land(pairs[0]);
    expect(s.pairs).toEqual([[3, 4]]);
  });
});
