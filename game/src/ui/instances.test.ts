import { describe, expect, it } from "vitest";
import { pickSeed } from "./instances";
import { withSeen } from "../core/game";

describe("pickSeed", () => {
  it("never repeats an instance while an unseen one is left, then brings back the oldest", () => {
    let seen: number[] = [];
    for (let k = 0; k < 4; k++) seen = withSeen(seen, pickSeed(3, seen));
    expect([...seen].sort()).toEqual([0, 1, 2, 3]);
    const oldest = seen[0];
    expect(pickSeed(3, seen)).toBe(oldest);
    expect(withSeen(seen, oldest).at(-1)).toBe(oldest);
  });
  it("poses the bank problem when the family has no stored instances", () => {
    expect(pickSeed(undefined, [])).toBe(0);
    expect(pickSeed(0, [0])).toBe(0);
  });
});
