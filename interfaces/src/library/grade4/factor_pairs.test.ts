import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { allMoves, records } from "../framework";
import { LIBRARY } from "../index";
import { PARTNER, factorPairs, isBase, maxOffset, partnerRight, pinDrop, pinDrops, slideDrop, slideDrops, span, unit, type PairsState } from "./factor_pairs";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "judge", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;

// The judge has no rule for this skill's step (it answers "None" for fac.partner), so an own drop's verdict is
// the rule in factor_pairs.tsx (`partnerRight`); a base drop is checked against the judge's fact quotient.
describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s).toMatchObject({ n: 36, pairs: [], a0: 0, b0: 0, steps: [] });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("fac.partner, off the base: the player supplies b by where the pin is let go; right and wrong are both laid", () => {
    const s = factorPairs.start({ n: 36 });
    expect(isBase(PARTNER, [36, 2])).toBe(false);
    const right = pinDrop(s, 2, 18), wrong = pinDrop(s, 2, 17);
    expect(last(right)).toMatchObject({ rule: PARTNER, inputs: [36, 2, []], result: 18 });
    expect(partnerRight(36, 2, [], 18)).toBe(true);
    expect(last(wrong)).toMatchObject({ result: 17 });
    expect(wrong.pairs).toEqual([[2, 17]]);
    expect(partnerRight(36, 2, [], 17)).toBe(false);
    // every row of an own column is a drop
    expect(pinDrops(s).filter((t) => last(t).inputs[1] === 2).length).toBe(span(36));
    // a pair already listed, laid again the other way round, is wrong
    const again = pinDrop(right, 18, 2);
    expect(partnerRight(36, 18, right.pairs, 2)).toBe(false);
    expect(last(again).inputs[2]).toEqual([[2, 18]]);
    expect(isBase(PARTNER, [96, 12])).toBe(false); // a width over 9 is never base
  });

  it("fac.partner, on the base: the component lays n / a wherever the pin is let go in the column", () => {
    const s = factorPairs.start({ n: 36 });
    expect(isBase(PARTNER, [36, 4])).toBe(true);
    const t = pinDrop(s, 4, 3);
    expect(last(t)).toMatchObject({ inputs: [36, 4, []], result: 9 });
    expect(judge("div.fact", [36, 4], 9)).toBe("right");
    expect(pinDrops(s).filter((x) => last(x).inputs[1] === 4).every((x) => last(x).result === 9)).toBe(true);
    // a column whose quotient is not a fact is the player's: 36 / 3 is 12, and 5 does not divide 36
    expect(isBase(PARTNER, [36, 3])).toBe(false);
    expect(judge("div.fact", [36, 3], 12)).toBe("out");
    expect(isBase(PARTNER, [36, 5])).toBe(false);
    expect(pinDrop(s, 5, 7).pairs).toEqual([[5, 7]]);
  });

  it("a whole session on 12 lists the pairs, and its records are all there", () => {
    let s = factorPairs.start({ n: 12 });
    for (const [a, b] of [[1, 12], [2, 6], [3, 4]]) s = pinDrop(s, a, b);
    expect(factorPairs.result(s)).toEqual([[1, 12], [2, 6], [3, 4]]);
    expect(records(s).filter((r) => r.record.kind === "own").length).toBe(3);
    expect(factorPairs.resultPieces!(s).map((p) => p.id)).toEqual(["pair-0-0", "pair-0-1", "pair-1-0", "pair-1-1", "pair-2-0", "pair-2-1"]);
  });

  it("moves are the drops of the pin and of the sliders, and dragged names the piece", () => {
    const s = factorPairs.start({ n: 12 });
    expect(maxOffset(12)).toBe(0);
    const m = factorPairs.moves(s);
    expect(allMoves(factorPairs, s, () => undefined).length).toBe(m.length);
    expect(new Set(m.map((t) => factorPairs.dragged(t)))).toEqual(new Set(["pin"]));
    const big = factorPairs.start({ n: 91 });
    expect(unit(91)).toBe(10);
    expect(maxOffset(91)).toBe(50); // 91 shows once the view has moved on by 50
    const mb = factorPairs.moves(big);
    expect(new Set(mb.map((t) => factorPairs.dragged(t)))).toEqual(new Set(["pin", "slide-a", "slide-b"]));
    // a slider drop belongs to no skill and moves only the view
    const v = slideDrop(big, "b", 50);
    expect(v.steps).toEqual([{ kind: "move" }]);
    expect(v.pairs).toEqual([]);
    expect(slideDrops(big).length).toBe(10);
    // with the view moved on, the pin reaches 91
    expect(pinDrops(v).some((t) => t.pairs[0][0] === 1 && t.pairs[0][1] === 91)).toBe(true);
  });
});
