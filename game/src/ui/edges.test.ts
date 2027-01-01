import { describe, expect, it } from "vitest";
import { arrowsTo } from "./edges";

const screen = { w: 400, h: 800 }, from = { x: 0, y: 0 };
const book = (x: number, y: number) => ({ x, y, kind: "build" as const }), due = (x: number, y: number) => ({ x, y, kind: "research" as const });

describe("the arrows at the screen's edge", () => {
  it("are one a side, toward the nearest that way, and count the rest", () => {
    const all = arrowsTo([book(-900, 10), book(-500, 0), book(0, 900)], from, screen, []);
    expect(all.map((a) => [a.side, a.to.x, a.n])).toEqual([["left", -500, 2], ["bottom", 0, 1]]);
  });
  it("lead to what is due before what is new", () => {
    expect(arrowsTo([book(500, 0), due(900, 0)], from, screen, [])[0]).toMatchObject({ kind: "research", to: { x: 900, y: 0 }, n: 2 });
  });
  it("keep clear of what lies over the town", () => {
    const hud = { left: 16, top: 12, right: 380, bottom: 140 };
    expect(arrowsTo([book(0, -900)], from, screen, [hud])[0]).toMatchObject({ x: 200, y: 162 });
    expect(arrowsTo([book(0, -900)], from, screen, [{ ...hud, right: 210 }])[0]).toMatchObject({ x: 232, y: 22 });
  });
});
