import { expect, it } from "vitest";
import { ringsOf } from "./Halo";

it("the glow surrounds a building's outline, weaker outward, and leaves the building itself clear", () => {
  const dot = { width: 1, height: 1, data: new Uint8ClampedArray([9, 9, 9, 255]) }, r = ringsOf(dot), mid = (r.width - 1) / 2;
  const alpha = Array.from({ length: mid + 1 }, (_, i) => r.data[4 * (mid * r.width + mid + i) + 3]);
  expect(alpha).toEqual([0, 255, 255, 190, 120, 60]);
});
