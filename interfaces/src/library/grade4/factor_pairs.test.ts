import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { basePartner, colsOf, factorPairs, isBase, land, rowsOf, RULE, type PairsState } from "./factor_pairs";

// The subject's step library has no rule for this skill's own step yet (its definition lists no own steps, and
// `component_brief.py judge fp.pair ...` answers None), so the test judges records by the rule as the component
// states it: fp.pair on [n, K] is right when K × q = n, out when K is not a whole number from 1.
const judge = (rule: string, inputs: number[], result: number): "right" | "wrong" | "out" => {
  if (rule !== RULE) throw new Error(`no rule ${rule}`);
  const [n, k] = inputs;
  if (!Number.isInteger(k) || k < 1) return "out";
  return k * result === n ? "right" : "wrong";
};
type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const verdict = (s: PairsState) => judge(last(s).rule, last(s).inputs as number[], last(s).result as number);

describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 24 });
    expect(s).toMatchObject({ n: 24, rects: [], steps: [], drag: { x: 0, y: 0 } });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("fp.pair, not base: the player supplies both sides; right and wrong are recorded alike", () => {
    let s = factorPairs.start({ n: 96 });
    s = land(s, 2, 48);
    expect(last(s)).toMatchObject({ rule: "fp.pair", inputs: [96, 2], result: 48 });
    expect(isBase(RULE, [96, 2], 48)).toBe(false);
    expect(verdict(s)).toBe("right");
    s = land(s, 3, 30); // a wrong partner: the frame holds 90, six tiles are left over
    expect(last(s)).toMatchObject({ inputs: [96, 3], result: 30 });
    expect(verdict(s)).toBe("wrong");
    s = land(s, 5, 20); // 5 is no factor of 96: every frame 5 rows high is wrong
    expect(verdict(s)).toBe("wrong");
    expect(factorPairs.result(s)).toEqual([[2, 48], [3, 30], [5, 20]]);
  });

  it("fp.pair, base: the player chooses K and the component gives the partner", () => {
    const s0 = factorPairs.start({ n: 24 });
    expect(basePartner(24, 3)).toBe(8);
    expect(isBase(RULE, [24, 3], 8)).toBe(true);
    for (const q of [1, 5, 8, 20]) {
      const s = land(s0, 3, q);
      expect(last(s)).toMatchObject({ inputs: [24, 3], result: 8 });
      expect(s.rects[0]).toMatchObject({ k: 3, q: 8 });
    }
    // values of the other kind on the same n: 2 × 12 (partner past 9), 5 (no partner), 1 × 24
    expect(basePartner(24, 2)).toBeUndefined();
    expect(basePartner(24, 5)).toBeUndefined();
    expect(basePartner(24, 1)).toBeUndefined();
    expect(land(s0, 2, 11).rects[0]).toMatchObject({ k: 2, q: 11 });
    expect(verdict(land(s0, 2, 11))).toBe("wrong");
    expect(verdict(land(s0, 2, 12))).toBe("right");
    expect(basePartner(7, 1)).toBe(7);
    expect(basePartner(81, 9)).toBe(9);
    expect(basePartner(90, 9)).toBeUndefined(); // 90 ÷ 9 = 10, past the facts
  });

  it("finds all pairs of 24 in four drags, by the method", () => {
    let s = factorPairs.start({ n: 24 });
    for (const [k, q] of [[1, 24], [2, 12], [3, 8], [4, 6]]) s = land(s, k, q);
    expect(factorPairs.result(s)).toEqual([[1, 24], [2, 12], [3, 8], [4, 6]]);
    expect(records(s).map((r) => (r.record as Own).inputs)).toEqual([[24, 1], [24, 2], [24, 3], [24, 4]]);
    expect(s.steps.filter((r) => r.kind === "own").every((r) => isBase(RULE, (r as Own).inputs as number[], (r as Own).result as number) || judge(RULE, (r as Own).inputs as number[], (r as Own).result as number) === "right")).toBe(true);
  });

  it("its moves are the frame let go at every cell of the grid, each one drop with one record", () => {
    for (const n of [1, 7, 24, 36, 96, 100]) {
      const s = factorPairs.start({ n });
      const ms = factorPairs.moves(s);
      const R = rowsOf(n), C = colsOf(n);
      expect(R === n || R * R > n).toBe(true); // every K, or past the last worth trying: its height says nothing
      const baseRows = Array.from({ length: R }, (_, i) => i + 1).filter((k) => basePartner(n, k) !== undefined).length;
      expect(ms.length).toBe(baseRows + (R - baseRows) * C);
      expect(ms.every((m) => m.steps.length === 1 && m.rects.length === 1 && m.drag.x === 0 && m.drag.y === 0)).toBe(true);
      expect(ms.every((m) => factorPairs.dragged(m) === "knob")).toBe(true);
      expect(new Set(ms.map((m) => JSON.stringify(m.rects[0]))).size).toBe(ms.length);
    }
  });
});
