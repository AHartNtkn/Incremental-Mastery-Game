import { describe, expect, it } from "vitest";
import { isMore, lessonNext, lessonOutcome } from "./lesson";

const T = true, F = false;
describe("the lesson (docs/design.md 'Mastery learning')", () => {
  it("is an easy, a medium and a hard problem, and three right pass it", () => {
    expect([[], [T], [T, T], [T, T, T]].map(lessonNext)).toEqual(["easy", "medium", "hard", "pass"]);
  });
  it("goes on after a wrong one, and then asks for two more hard ones", () => {
    expect([[F], [F, F], [F, F, F], [T, T, F], [F, T, T, T]].map(lessonNext)).toEqual(["medium", "hard", "hard", "hard", "hard"]);
    expect(lessonNext([F, T, T, T, T])).toBe("pass");
    expect([[T, T], [F, T, T]].map(isMore)).toEqual([F, T]);
  });
  it("ends at a wrong one of those two", () => {
    expect([[F, T, T, F], [T, F, T, T, F]].map(lessonNext)).toEqual(["fail", "fail"]);
  });
  it("updates each unit once: a failure on any problem is a failure", () => {
    const o = lessonOutcome(true, [{ pass: true, units: { a: true, b: true } }, { pass: false, units: { a: false } }], ["good"], true);
    expect(o.units).toEqual({ a: false, b: true });
  });
});
