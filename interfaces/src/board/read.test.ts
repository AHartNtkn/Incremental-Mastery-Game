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
  it("reads a 0 however wide, tall, short of closing or run past its start", () => {
    const round = (w: number, h: number, turns: number): Stroke => Array.from({ length: 41 }, (_, i) => [100 + w / 2 * Math.sin(-i / 40 * turns * 2 * Math.PI), 100 - h / 2 * Math.cos(i / 40 * turns * 2 * Math.PI)]);
    for (const h of [30, 55, 150]) for (const w of [.55, .8, 1.05]) for (const turns of [.93, 1, 1.1]) expect(signs([round(w * h, h, turns)]).map((s) => s.c), `${w} by ${h}, ${turns} turns`).toEqual(["0"]);
  });
  it("reads a 5 whose bar floats clear of it", () => {
    expect(signs([line([10, 12], [8, 30], [22, 28], [32, 36], [30, 48], [20, 55], [6, 52]), line([16, 2], [40, 0])]).map((s) => s.c)).toEqual(["5"]);
  });
  it("tells an open 9 from a 4 by how the hand moves", () => {
    // the same outline: a 9 goes left first and round, a 4 goes down first
    const nine = line([30, 4], [22, 1], [12, 5], [6, 14], [8, 23], [17, 26], [26, 20], [32, 8], [32, 20], [31, 35], [30, 50]);
    const four = [line([8, 0], [6, 12], [5, 24], [18, 24], [34, 23]), line([26, 6], [26, 25], [25, 50])];
    expect(signs([nine]).map((s) => s.c)).toEqual(["9"]);
    expect(signs(four).map((s) => s.c)).toEqual(["4"]);
    expect(signs([[...four[0], ...four[1]]]).map((s) => s.c)).toEqual(["4"]);
  });
  it("reads a 9 whose stem rises above a narrow loop that starts past it, in any order of strokes", () => {
    const loop = line([46, 10], [36, 13], [24, 18], [12, 28], [3, 42], [2, 50], [10, 52], [20, 47], [27, 36], [30, 22]), top: [number, number] = [31, 0];
    const stem = line(top, [32, 12], [34, 28], [38, 44], [43, 58]);
    for (const ss of [[[...loop, ...stem]], [[...loop, top], stem], [loop, stem], [stem, loop]]) expect(signs(ss).map((s) => s.c)).toEqual(["9"]);
    // and a 4 with a closed top is still a 4
    const four = [line([30, 2], [20, 16], [10, 30], [2, 40], [20, 40], [44, 38]), stem];
    expect(signs(four).map((s) => s.c)).toEqual(["4"]);
    expect(signs([stem, four[0]]).map((s) => s.c)).toEqual(["4"]);
  });
  it("reads + × − = from their strokes", () => {
    const level = (y: number, x = 0) => line([x, y], [x + 10, y], [x + 20, y]);
    expect(signs([level(20), line([10, 10], [10, 30])]).map((s) => s.c)).toEqual(["+"]);
    expect(signs([line([0, 0], [20, 20]), line([20, 0], [0, 20])]).map((s) => s.c)).toEqual(["×"]);
    expect(signs([level(20)]).map((s) => s.c)).toEqual(["−"]);
    expect(signs([level(15), level(25)]).map((s) => s.c)).toEqual(["="]);
  });
});
