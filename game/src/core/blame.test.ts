import { describe, expect, it } from "vitest";
import { outcomeOf } from "./blame";

// a problem of skill "n" whose solution also takes skill "c"
const paces = { n: { minutes: 2, par: 1 }, c: { minutes: 1, par: 0.5 } };
const unitOf = (s: string) => ({ n: "n", c: "c", x: "x" } as Record<string, string>)[s];

describe("blame and credit go to the right skill (design.md)", () => {
  it("counts a passed attempt for its own skill and for every other skill it was meant to take and took", () => {
    expect(outcomeOf("n", true, ["n", "c", "c"], paces, unitOf)).toEqual({ pass: true, units: { n: true, c: true }, pace: paces });
    expect(outcomeOf("n", true, ["n"], paces, unitOf).units).toEqual({ n: true });
  });
  it("fails the problem's own skill alone on a wrong answer: no step is judged", () => {
    expect(outcomeOf("n", false, ["n", "c"], paces, unitOf)).toEqual({ pass: false, units: { n: false }, pace: { n: paces.n } });
  });
  it("reads nothing from a skill the solution doesn't take, or one that is no node", () => {
    const more = { ...paces, x: { minutes: 1, par: 0 }, y: { minutes: 1, par: 1 } };
    expect(outcomeOf("n", true, ["x", "y"], more, unitOf).units).toEqual({ n: true });
  });
});
