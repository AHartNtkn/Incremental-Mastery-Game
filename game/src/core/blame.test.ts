import { describe, expect, it } from "vitest";
import type { Mark, SkillItem, Verdict } from "../../../interfaces/src/library/item";
import { outcomeOf } from "./blame";

// item "n" contains skill "c"; each record is marked as the subject's rules judged it
const item = { node: "n" } as unknown as SkillItem;
const mark = (chain: string[], verdict: Mark["verdict"]): Mark => ({ chain, record: { kind: "own", rule: "r", inputs: [], result: 0 }, verdict });
const v = (ok: boolean, ...marks: Mark[]): Verdict => ({ ok, answer: ok, marks });
const unitOf = (s: string) => ({ n: "n", c: "c" } as Record<string, string>)[s];

describe("blame and credit go to the skill each record was made in (design.md)", () => {
  it("fails the skill whose record is wrong and credits the others' right records", () => {
    expect(outcomeOf(item, v(false, mark(["n"], "right"), mark(["n", "c"], "wrong")), unitOf).units).toEqual({ n: true, c: false });
  });
  it("counts a record outside its rule's inputs as wrong", () => {
    expect(outcomeOf(item, v(false, mark(["n"], "out")), unitOf).units).toEqual({ n: false });
  });
  it("fails the item's own skill when the answer is wrong and no record is", () => {
    expect(outcomeOf(item, v(false, mark(["n", "c"], "right")), unitOf).units).toEqual({ n: false, c: true });
  });
  it("credits the item's skill on a pass, and observes nothing from base records", () => {
    expect(outcomeOf(item, v(true, mark(["n", "c"], "base")), unitOf).units).toEqual({ n: true });
  });
  it("records each skill under its unit, and leaves out a skill that is no node", () => {
    expect(outcomeOf(item, v(true, mark(["n", "x"], "right")), unitOf).units).toEqual({ n: true });
  });
  it("keeps a failed attempt's paces, by unit", () => {
    const pace = { c: { minutes: 1, par: 0.5 }, n: { minutes: 2, par: 1 } };
    expect(outcomeOf(item, v(false, mark(["n", "c"], "wrong")), unitOf, pace).pace).toEqual(pace);
  });
});
