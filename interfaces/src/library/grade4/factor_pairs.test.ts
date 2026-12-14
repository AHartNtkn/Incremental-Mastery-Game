import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { cardDrops, factorPairs, isBase, pinDrops, tagDrops, verdict, type PairsState } from "./factor_pairs";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "judge", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const land = (s: PairsState): PairsState => ({ ...s, g: undefined });
/** the pin pulled to column a and row q (the drop whose pin ends there) */
const pull = (s: PairsState, a: number, q: number) => land(pinDrops(s).find((c) => c.g!.a === a && c.g!.q === q)!);

describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s.n).toBe(36);
    expect(s.steps).toEqual([]);
    expect(s.frame).toBeUndefined();
    expect(factorPairs.result(s)).toBeUndefined();
    expect(tagDrops(s)).toEqual([]); // nothing to list yet
  });

  it("fp.fit: the player supplies the rows (a non-base value); right and wrong are both carried out", () => {
    const s0 = factorPairs.start({ n: 36 });
    // 36 / 3: not a fact (the quotient is 12): the pin's row is the result
    const right = pull(s0, 3, 12);
    expect(last(right)).toMatchObject({ rule: "fp.fit", inputs: [36, 3], result: 12 });
    expect(verdict("fp.fit", [36, 3], 12)).toBe("right");
    expect(isBase("fp.fit", [36, 3], 12)).toBe(false);
    expect(right.frame).toEqual({ a: 3, q: 12 });
    const wrong = pull(s0, 3, 11);
    expect(last(wrong)).toMatchObject({ result: 11 });
    expect(verdict("fp.fit", [36, 3], 11)).toBe("wrong");
    expect(wrong.frame).toEqual({ a: 3, q: 11 }); // carried out as given
    // a factor that doesn't go in: the whole rows it holds
    expect(verdict("fp.fit", [36, 5], 7)).toBe("right");
    expect(last(pull(s0, 5, 7))).toMatchObject({ inputs: [36, 5], result: 7 });
    // the step library judges the fact the same way where it knows it
    expect(judge("div.fact", [36, 4], 9)).toBe("right");
    expect(judge("div.fact", [36, 3], 12)).toBe("out");
  });

  it("fp.fit on a base value: the component gives the fact wherever the pin ends in that column", () => {
    const s0 = factorPairs.start({ n: 36 });
    expect(isBase("fp.fit", [36, 4], 9)).toBe(true);
    for (const qy of [1, 5, 9, 30]) {
      const s = pull(s0, 4, qy);
      expect(last(s)).toMatchObject({ rule: "fp.fit", inputs: [36, 4], result: 9 });
      expect(s.frame).toEqual({ a: 4, q: 9 });
      expect(judge("div.fact", [36, 4], 9)).toBe("right");
    }
    // 36 / 2 and 36 / 12 are not facts (quotient or divisor past 9)
    expect(last(pull(s0, 2, 3)).result).toBe(3);
    expect(last(pull(s0, 12, 1)).result).toBe(1);
    // the same gesture everywhere: a drop for every column and row
    expect(pinDrops(s0).length).toBe(36 * 36);
  });

  it("fp.pair: listing the rectangle; a right and a wrong pair are both listed as made", () => {
    let s = pull(factorPairs.start({ n: 12 }), 3, 4);
    const [t] = tagDrops(s);
    expect(last(t)).toMatchObject({ rule: "fp.pair", inputs: [12, 3, 4], result: [3, 4] });
    expect(verdict("fp.pair", [12, 3, 4], [3, 4])).toBe("right");
    s = land(t);
    s = pull(s, 5, 3); // 15 cells for 12 squares: hollow cells
    const [bad] = tagDrops(s);
    expect(last(bad)).toMatchObject({ rule: "fp.pair", inputs: [12, 5, 3], result: [5, 3] });
    expect(verdict("fp.pair", [12, 5, 3], [5, 3])).toBe("wrong");
    s = land(bad);
    expect(factorPairs.result(s)).toEqual([[3, 4], [5, 3]]);
    // a card taken back off the shelf is part of the same step
    const back = cardDrops(s)[1];
    expect(back.steps[back.steps.length - 1]).toEqual({ kind: "part", rule: "fp.pair" });
    expect(factorPairs.result(land(back))).toEqual([[3, 4]]);
    expect(factorPairs.dragged(back)).toBe("card-1");
    expect(factorPairs.dragged(bad)).toBe("tag");
    expect(factorPairs.dragged(pinDrops(s)[0])).toBe("pin");
    expect(records(s).map((r) => (r.record as Own).rule)).toEqual(["fp.fit", "fp.pair", "fp.fit", "fp.pair"]);
  });

  it("works on any values and its moves are its drags' targets", () => {
    for (const n of [1, 2, 7, 36, 97, 100, 150]) {
      const s = pull(factorPairs.start({ n }), 1, 1);
      const ms = factorPairs.moves(s);
      expect(ms.length).toBeGreaterThan(0);
      expect(ms.every((c) => c.steps.length === s.steps.length + 1)).toBe(true);
    }
  });
});
