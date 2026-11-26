import { describe, expect, it } from "vitest";
import { fieldValue } from "./ItemView";

describe("a typed response in the move language", () => {
  it("writes numbers as numbers and anything else as JSON text", () => {
    expect(fieldValue(" 72 ")).toBe("72");
    expect(fieldValue("[3, 4]")).toBe("[3,4]");
    expect(fieldValue("0.25")).toBe("0.25");
    expect(fieldValue("tenths")).toBe('"tenths"');
  });
});
