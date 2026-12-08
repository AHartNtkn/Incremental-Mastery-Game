import { describe, expect, it } from "vitest";
import { lessonVerdict, mergeOutcomes } from "./lesson";

describe("note 42 lesson rule", () => {
  it("two agreeing votes decide; a split takes a third; majority wins", () => {
    expect(lessonVerdict([true])).toBe("more");
    expect(lessonVerdict([true, true])).toBe("pass");
    expect(lessonVerdict([false, false])).toBe("fail");
    expect(lessonVerdict([true, false])).toBe("more");
    expect(lessonVerdict([true, false, true])).toBe("pass");
    expect(lessonVerdict([false, true, false])).toBe("fail");
  });
  it("three wrong answers in all, practice and scored together, end the lesson", () => {
    expect(lessonVerdict([false], 2)).toBe("fail");
    expect(lessonVerdict([true, false], 1)).toBe("more");
    expect(lessonVerdict([true, false], 2)).toBe("fail");
    expect(lessonVerdict([true, false], 0)).toBe("more");
    expect(lessonVerdict([true, true], 2)).toBe("pass");
  });
  it("one update per unit: a failure on any item is a failure", () => {
    const o = mergeOutcomes(true, [{ pass: true, units: { a: true, b: true } }, { pass: false, units: { a: false } }]);
    expect(o.units).toEqual({ a: false, b: true });
  });
  it("the rule's error is 3e^2 - 2e^3 (0.028 at e = 0.10) and takes at most 3 scored items", () => {
    const e = 0.1;
    let wrong = 0, maxLen = 0;
    const go = (votes: boolean[], p: number): void => {
      const v = lessonVerdict(votes);
      if (v === "more") { go([...votes, true], p * (1 - e)); go([...votes, false], p * e); return; }
      maxLen = Math.max(maxLen, votes.length);
      if (v === "fail") wrong += p; // truth: holds; a sound vote has probability 1 - e
    };
    go([], 1);
    expect(wrong).toBeCloseTo(3 * e * e - 2 * e ** 3, 12);
    expect(wrong).toBeLessThan(0.0281);
    expect(maxLen).toBe(3);
  });
});

