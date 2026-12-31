// What the hard problems of "What a digit is worth" must defeat (procedure/content-creation.md, "It must take the skill
// to pass"). Each wrong way here is a number of 0s put after the ringed digit; each must be wrong on every hard problem.
import { describe, expect, it } from "vitest";
import { KINDS } from "../index";
import { passes, replay, type ProblemSet } from "../problems";
import { tableDrops } from "../table";
import set from "../../../../content/grade4/problems/worth.1.json";

/** How many 0s a wrong way puts after digit `k` of `n`. */
const WRONG: Record<string, (n: string, k: number) => number> = {
  "the digit itself": () => 0,
  "places counted from the left": (_n, k) => k,
  "the digit's own place counted too": (n, k) => n.length - k,
  "one 0 too few": (n, k) => Math.max(0, n.length - k - 2),
  "every digit given the first one's place": (n) => n.length - 1,
  "0s in the number not counted": (n, k) => [...n.slice(k + 1)].filter((d) => d !== "0").length,
  "only the 0s in the number counted": (n, k) => [...n.slice(k + 1)].filter((d) => d === "0").length,
};
/** Every ringed digit of a problem, over all its numbers. */
/** The digits a problem asks for, ringed or to be found from their worths, over all its numbers. */
const read = (p: (typeof set.pool)[number]) => p.parts.flatMap((x, i) => {
  const g = x.givens as { n?: string; mark?: string };
  if (x.kind !== "place-value") return [];
  return [{ n: g.n!, marks: g.mark !== undefined ? g.mark.split(",").map(Number) : p.answer.filter((a) => a.part === i).map((a) => Number(a.piece.slice(4))) }];
});

describe("What a digit is worth: the hard problems", () => {
  it("are passed by no wrong way", () => {
    for (const p of set.pool)
      for (const [name, zeros] of Object.entries(WRONG))
        expect(read(p).some(({ n, marks }) => marks.some((k) => zeros(n, k) !== n.length - 1 - k)), `${p.id}: ${name}`).toBe(true);
  });
  it("ask for two digits or more, never a 0 and never every part of a number", () => {
    for (const p of set.pool) {
      // or one digit, and the sign that compares its worth
      expect(read(p).flatMap((x) => x.marks).length + p.parts.filter((x) => x.kind === "compare-numbers").length, p.id).toBeGreaterThanOrEqual(2);
      for (const { n, marks } of read(p)) {
        expect(marks.every((k) => n[k] !== "0"), p.id).toBe(true);
        // asking for every digit that is not 0 would be taking the number apart, a later skill
        expect(marks.length, p.id).toBeLessThan([...n].filter((d) => d !== "0").length);
      }
    }
  });
  it("give every problem an idea of its own, and no number twice", () => {
    const all = [set.example, set.easy, set.medium, ...set.pool];
    expect(new Set(all.map((p) => p.why)).size).toBe(all.length);
    const numbers = all.flatMap((p) => read(p).map((x) => x.n));
    expect(new Set(numbers).size).toBe(numbers.length);
  });
});

it("a problem that asks which digit is not passed by making a further one too", () => {
  const found = (set as unknown as ProblemSet).pool.filter((p) => p.only);
  expect(found.length).toBeGreaterThan(0);
  for (const p of found) {
    const end = replay(KINDS.grade4, p);
    const further = tableDrops(KINDS.grade4, end).find((d) => /^p\d\.digit\d$/.test(d.piece))!;
    expect(passes(KINDS.grade4, p, end), p.id).toBe(true);
    expect(passes(KINDS.grade4, p, further.to), p.id).toBe(false);
  }
});
