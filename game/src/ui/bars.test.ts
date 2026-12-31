import { describe, expect, it } from "vitest";
import { barAt, type Block } from "./bars";

const own: Block = { x: 0, y: 0, width: 10 };
/** Whether a bar there touches the building. */
const over = (p: { x: number; y: number }, b: Block) => Math.abs(p.x - b.x) < b.width * 5 + 18 && p.y + 15 > b.y - 45 && p.y < b.y + 40;

describe("a building's bar", () => {
  it("is under its front when nothing nearer stands there", () => {
    expect(barAt(own, [own, { x: 0, y: -70, width: 12 }, { x: 0, y: 130, width: 12 }], 1)).toEqual({ x: 0, y: 50 });
  });
  it("goes to the side that a nearer building leaves open", () => {
    const near = { x: -45, y: 70, width: 8 }, at = barAt(own, [near], 1);
    expect(at.x).toBeGreaterThan(0);
    expect(at.y).toBe(50);
    expect(over(at, near)).toBe(false);
  });
  it("goes up on its own front when a nearer building takes the whole width", () => {
    const near = { x: 0, y: 70, width: 12 }, at = barAt(own, [near], 1.4);
    expect(at.y).toBeLessThan(50);
    expect(over(at, near)).toBe(false);
  });
});
