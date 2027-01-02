import { expect, it } from "vitest";
import { cornersOf, sidesOf, slid, squareCorner, stays, swung, type At } from "./probe";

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
it("puts away a piece let go off the drawing, unless it lies on a corner", () => {
  expect(stays(squareCorner(at[2]), [340, 100], figure)).toBe(true);
  expect(stays(squareCorner([250, 100]), [340, 100], figure)).toBe(false);
  expect(stays(squareCorner([250, 100]), [290, 100], figure)).toBe(true);
});
it("lifts a corner with both its sides, and none where a line just ends", () => {
  const corners = cornersOf(figure);
  expect(corners.map((c) => c[1]).sort()).toEqual([...at].sort());
  // facing sides are parallel, so each arm lies along the one that points the other way
  const against = (p: At, v: At, q: At, w: At) => (p[0] - v[0]) * (q[0] - w[0]) + (p[1] - v[1]) * (q[1] - w[1]);
  // the facing corner is the same one, turned halfway round
  const [a, b] = [at[0], at[2]].map((v) => corners.find((c) => c[1] === v || Math.hypot(c[1][0] - v[0], c[1][1] - v[1]) < 1)!);
  const moved = slid(a, [b[1][0] - a[1][0], b[1][1] - a[1][1]], sides), turned = swung(moved, 2, against(a[2], a[1], b[2], b[1]) < against(a[2], a[1], b[0], b[1]) ? b[2] : b[0], sides);
  for (const p of turned) expect(Math.min(...b.map((q) => Math.hypot(p[0] - q[0], p[1] - q[1])))).toBeLessThan(1e-6);
  expect(cornersOf({ ...figure, marks: [{ path: [[0, 0], [90, 0]] }] })).toEqual([]);
});
