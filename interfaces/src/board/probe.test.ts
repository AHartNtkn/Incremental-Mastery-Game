import { expect, it } from "vitest";
import { putDown, sidesOf, slid, squareCorner, swung, type At } from "./probe";

// a slanted shape with two pairs of parallel sides, 100 and 60 long
const at: At[] = [[50, 150], [150, 150], [186, 102], [86, 102]];
const figure = { w: 300, h: 230, marks: [{ path: at, close: true }, { path: [[0, 0], [9, 9]] as At[], thin: true }] };
const sides = sidesOf(figure);
const near = (a: At[], b: At[]) => a.forEach((p, i) => p.forEach((v, j) => expect(v).toBeCloseTo(b[i][j], 6)));

it("takes the thick lines as sides", () => expect(sides).toHaveLength(4));
it("slides a side without turning it, and settles it on a corner", () => near(slid(sides[0], [33, -45], sides), [at[3], at[2]]));
it("turns a side without stretching it, and lays it along another that is shorter", () => {
  const on = swung(sides[0], 0, [183, 100], sides);
  near([on[1]], [at[1]]);
  expect(Math.hypot(on[0][0] - on[1][0], on[0][1] - on[1][1])).toBeCloseTo(100, 6);
  near([on[0]], [[150 + 60, 150 - 80]]);
});
it("turns a square corner about its corner and keeps it square", () => {
  const [a, v, b] = swung([[50, 88], [50, 150], [112, 150]], 2, [90, 93], sides);
  near([v], [at[0]]);
  expect((a[0] - v[0]) * (b[0] - v[0]) + (a[1] - v[1]) * (b[1] - v[1])).toBeCloseTo(0, 6);
});
it("keeps a probe that lies on a corner wherever the finger is, and its ends within reach", () => {
  const edge = { ...figure, marks: [{ path: [[100, 200], [285, 15]] as At[] }] };
  const on = putDown(squareCorner([285, 15]), [305, 10], edge)!;
  near([on[1]], [[285, 15]]);
  for (const [x, y] of on) expect(x >= 0 && x <= 300 && y >= 0 && y <= 230).toBe(true);
  expect(putDown(squareCorner([200, 15]), [305, 10], edge)).toBeUndefined();
});
