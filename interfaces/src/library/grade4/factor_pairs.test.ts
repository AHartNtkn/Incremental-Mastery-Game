import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { factorPairs, fileDrops, isBase, rowDrops, widthDrops, type PairsState } from "./factor_pairs";

// The brief's judge knows no rule of this skill (its definition lists no own steps), so the skill's own steps
// are judged here by the rules decided in factor_pairs.tsx.
const judge = (rule: string, inputs: number[], result: unknown): "right" | "wrong" | "out" => {
  if (rule === "fp.try") { const [last, mate] = inputs; return last >= mate ? "out" : result === last + 1 ? "right" : "wrong"; }
  if (rule === "fp.rows") { const [n, K] = inputs; return (result as number) === Math.floor(n / K) ? "right" : "wrong"; }
  const [n, K, h] = inputs; return K * h === n ? "right" : "wrong";
};
type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const verdict = (s: PairsState) => judge(last(s).rule, last(s).inputs as number[], last(s).result);
const land = (s: PairsState): PairsState => ({ ...s, g: undefined });
const width = (s: PairsState, K: number) => land(widthDrops(s).find((c) => c.g!.K === K)!);
const rows = (s: PairsState, h: number) => land(rowDrops(s).find((c) => c.g!.h === h)!);

describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s).toMatchObject({ n: 36, K: 0, h: 0, pairs: [], steps: [] });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("fp.try: the width is the player's; the next number is judged right, a skipped one wrong, one past the stop out", () => {
    let s = width(factorPairs.start({ n: 36 }), 1);
    expect(last(s)).toMatchObject({ rule: "fp.try", inputs: [0, 36], result: 1 });
    expect(verdict(s)).toBe("right");
    s = width(s, 5); // skipped 2, 3, 4
    expect(verdict(s)).toBe("wrong");
    expect(isBase("fp.try", [0, 36], 1)).toBe(false);
    s = { ...s, tried: 6, mate: 6 };
    expect(verdict(width(s, 7))).toBe("out");
  });

  it("fp.rows: base on a fact quotient (the quotient wherever the pull ends), the player's otherwise", () => {
    // 36 ÷ 4 = 9: base
    const s = width(factorPairs.start({ n: 36 }), 4);
    expect(isBase("fp.rows", [36, 4], 9)).toBe(true);
    const drops = rowDrops(s);
    expect(drops.length).toBeGreaterThan(9);
    expect(new Set(drops.map((c) => c.h))).toEqual(new Set([9]));
    expect(drops.map((c) => c.g!.h)).toContain(3); // the hand's pull is shown as pulled
    expect(verdict(rows(s, 3))).toBe("right");
    expect(rows(s, 3).mate).toBe(9);
    // 36 ÷ 5: not a fact quotient; the rows are as pulled, right at 7 with a square left over, wrong at 8
    const t = width(factorPairs.start({ n: 36 }), 5);
    expect(isBase("fp.rows", [36, 5], 7)).toBe(false);
    expect(verdict(rows(t, 7))).toBe("right");
    expect(rows(t, 7).mate).toBe(36);
    expect(verdict(rows(t, 8))).toBe("wrong");
    expect(rows(t, 3).h).toBe(3);
    // 72 ÷ 12 = 6: 12 is over 9, so the rows are the player's
    const u = width(factorPairs.start({ n: 72 }), 12);
    expect(isBase("fp.rows", [72, 12], 6)).toBe(false);
    expect(rows(u, 5).h).toBe(5);
    expect(verdict(rows(u, 6))).toBe("right");
    expect(isBase("fp.rows", [72, 8], 9)).toBe(true);
    expect(isBase("fp.rows", [90, 9], 10)).toBe(false);
  });

  it("fp.file: files the block as it stands, exact or not; the frame is cleared", () => {
    const s = rows(width(factorPairs.start({ n: 24 }), 4), 6);
    const f = land(fileDrops(s)[0]);
    expect(last(f)).toMatchObject({ rule: "fp.file", inputs: [24, 4, 6], result: [4, 6] });
    expect(verdict(f)).toBe("right");
    expect(f).toMatchObject({ K: 0, h: 0, pairs: [[4, 6]] });
    const t = width(factorPairs.start({ n: 24 }), 5);
    const bad = land(fileDrops(rows(t, 4))[0]);
    expect(verdict(bad)).toBe("wrong");
    expect(factorPairs.result(bad)).toEqual([[5, 4]]);
    expect(fileDrops(factorPairs.start({ n: 24 }))).toEqual([]);
  });

  it("a whole run is recorded in order, on any number, and every move is one recorded drop", () => {
    let s = factorPairs.start({ n: 12 });
    for (const K of [1, 2, 3]) {
      s = rows(width(s, K), 12 / K);
      s = land(fileDrops(s)[0]);
    }
    expect(factorPairs.result(s)).toEqual([[1, 12], [2, 6], [3, 4]]);
    expect(records(s).map((r) => (r.record as Own).rule)).toEqual(["fp.try", "fp.rows", "fp.file", "fp.try", "fp.rows", "fp.file", "fp.try", "fp.rows", "fp.file"]);
    for (const n of [1, 2, 97, 100, 360]) {
      const st = factorPairs.start({ n });
      const ms = factorPairs.moves(st);
      expect(ms.length).toBeGreaterThan(0);
      expect(ms.every((c) => c.steps.length === 1 && factorPairs.dragged(c) === "hw")).toBe(true);
      const w = width(st, 1);
      expect(factorPairs.moves(w).every((c) => c.steps.length === w.steps.length + 1)).toBe(true);
    }
    expect(judge("fp.try", [0, 12], 1)).toBe("right");
  });
});
