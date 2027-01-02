import { describe, expect, it } from "vitest";
import { outlineOf } from "./Tap";

const picture = (...rows: string[]) => {
  const width = rows[0].length, data = new Uint8ClampedArray(4 * width * rows.length);
  rows.forEach((r, y) => [...r].forEach((c, x) => { if (c !== ".") data[4 * (y * width + x) + 3] = c === "#" ? 255 : 97; }));
  return { width, height: rows.length, data };
};

describe("the outline that answers a tap", () => {
  it("covers what is drawn, about the picture's middle, and neither the empty rows nor the shadow", () => {
    expect(outlineOf(picture("......", ".##...", ".##ss.", "......"), 6, 4)).toBe("M-2 -1h2v2h-2z");
  });
  it("closes small gaps and leaves large ones open", () => {
    expect(outlineOf(picture("#..#"), 4, 1)).toBe("M-2 -0.5h4v1h-4z");
    expect(outlineOf(picture("#..........#"), 12, 1).match(/M/g)).toHaveLength(2);
  });
  it("is as large as the picture is drawn", () => {
    expect(outlineOf(picture("##", "##"), 1, 1)).toBe("M-0.5 -0.5h1v1h-1z");
  });
});
