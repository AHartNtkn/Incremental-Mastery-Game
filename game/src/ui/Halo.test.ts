import { expect, it } from "vitest";
import { ringsOf } from "./Halo";

it("the glow surrounds a building's outline, weaker outward, and leaves the building itself clear", () => {
  const dot = { width: 1, height: 1, data: new Uint8ClampedArray([9, 9, 9, 255]) }, r = ringsOf(dot), mid = (r.width - 1) / 2;
  const alpha = Array.from({ length: mid + 1 }, (_, i) => r.data[4 * (mid * r.width + mid + i) + 3]);
  expect(alpha).toEqual([0, 255, 255, 255, 190, 95]);
});

it("the glow is as many times wider as asked for, for a town seen from further away", () => {
  const dot = { width: 1, height: 1, data: new Uint8ClampedArray([9, 9, 9, 255]) };
  expect(ringsOf(dot, 3).width - 1).toBe(3 * (ringsOf(dot).width - 1));
});
