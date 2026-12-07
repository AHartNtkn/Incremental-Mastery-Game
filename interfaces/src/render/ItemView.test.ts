import { describe, expect, it } from "vitest";
import { boxesOf, fieldResponse, fieldValue, orderedPick, relationResponse } from "./ItemView";

describe("a typed response in the move language", () => {
  it("writes numbers as numbers and anything else as JSON text", () => {
    expect(fieldValue(" 72 ")).toBe("72");
    expect(fieldValue("[3, 4]")).toBe("[3,4]");
    expect(fieldValue("0.25")).toBe("0.25");
    expect(fieldValue("tenths")).toBe('"tenths"');
  });
});

describe("field editors follow the record's parse", () => {
  it("writes a chart lowest place first, without empty high places", () => {
    expect(boxesOf("digits, lowest place first").length).toBe(7);
    expect(fieldResponse("digits, lowest place first", ["", "", "", "1", "2", "3", "4"])).toBe("[4,3,2,1]");
  });
  it("writes pairs, fractions and counts with units as lists", () => {
    expect(fieldResponse("[n, d]", ["3", "4"])).toBe("[3,4]");
    expect(fieldResponse("[n, unit]", ["7", "tenths"])).toBe('[7,"tenths"]');
    expect(fieldResponse("decimal string", ["0.25"])).toBe('"0.25"');
    expect(fieldResponse("integer", ["72"])).toBe("72");
  });
  it("writes a relation as its sign, if one is chosen, then its quantities", () => {
    expect(relationResponse({ sign: "×", qs: ["3", "14"] })).toBe('["×",3,14]');
    expect(relationResponse({ sign: "√", qs: ["25"] })).toBe('["√",25]');
    expect(relationResponse({ sign: "", qs: ["5", "24", "5", "24"] })).toBe("[5,24,5,24]");
  });
});

describe("the pick is ordered where the record says so", () => {
  it("orders a ports pick whose law is ordered (note 104), and leaves an unordered one a set", () => {
    const ports = { pick: { binds: "ports" as const, state: "any" }, drop: null };
    expect(orderedPick({ "number-field": { ...ports, pick: { ...ports.pick, order: "ordered" as const } } })).toBe(true);
    expect(orderedPick({ "number-field": ports })).toBe(false);
    expect(orderedPick({ cite: { pick: { binds: "one" as const, state: "palette" }, drop: { on: "operands", among: "operands" } } })).toBe(true);
  });
});
