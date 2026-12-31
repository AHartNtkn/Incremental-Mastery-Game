import { describe, expect, it } from "vitest";
import { digit, signs, type Stroke } from "./read";

const line = (...ps: [number, number][]): Stroke => ps;
const one = (x: number): Stroke => line([x, 10], [x, 25], [x, 40]);
const seven = (x: number): Stroke => line([x, 10], [x + 10, 10], [x + 20, 10], [x + 15, 25], [x + 10, 40]);

describe("reading what is written", () => {
  it("reads digits, side by side", () => {
    expect(digit([seven(0)]).d).toBe(7);
    expect(signs([one(0), seven(20)]).map((s) => s.c)).toEqual(["1", "7"]);
  });
  it("reads + × − = from their strokes", () => {
    const level = (y: number, x = 0) => line([x, y], [x + 10, y], [x + 20, y]);
    expect(signs([level(20), line([10, 10], [10, 30])]).map((s) => s.c)).toEqual(["+"]);
    expect(signs([line([0, 0], [20, 20]), line([20, 0], [0, 20])]).map((s) => s.c)).toEqual(["×"]);
    expect(signs([level(20)]).map((s) => s.c)).toEqual(["−"]);
    expect(signs([level(15), level(25)]).map((s) => s.c)).toEqual(["="]);
  });
});
