import { describe, expect, it } from "vitest";
import { frameOf, inside, leastZoom, middle, opening, openingZoom, type Screen } from "./camera";

const city = { x: -800, y: -600, w: 1600, h: 1400 };
const phone: Screen = { w: 390, h: 844, dpr: 3 }, laptop: Screen = { w: 1440, h: 900, dpr: 2 }, desktop: Screen = { w: 1920, h: 1080, dpr: 1 };

describe("the view of the town", () => {
  it("draws a pixel of art as a whole number of the screen's, large enough to tap, on any screen", () => {
    for (const s of [phone, laptop, desktop]) {
      const zoom = openingZoom(s);
      expect(Number.isInteger(zoom)).toBe(true);
      expect(zoom / s.dpr).toBeGreaterThan(1.2);
      expect(leastZoom(s, city)).toBeLessThanOrEqual(zoom);
    }
  });
  it("lays the art exactly on the screen's pixels, and keeps to the city", () => {
    for (const s of [phone, laptop, desktop]) for (const at of [{ x: 0, y: 0 }, { x: 5000, y: -5000 }, { x: 13.37, y: 77.7 }]) {
      const zoom = openingZoom(s), f = frameOf({ ...at, zoom }, s, city);
      expect(f.x * zoom).toBeCloseTo(Math.round(f.x * zoom), 6);
      expect(f.x).toBeGreaterThanOrEqual(city.x - 1); expect(f.y).toBeGreaterThanOrEqual(city.y - 1);
      expect(f.x + f.w).toBeLessThanOrEqual(city.x + city.w + 1); expect(f.y + f.h).toBeLessThanOrEqual(city.y + city.h + 1);
      expect(inside(f, middle(f))).toBe(true);
    }
  });
  it("opens on the hall if the nearest thing to do is in view from there, and otherwise nearer to that", () => {
    for (const s of [phone, laptop, desktop]) {
      const zoom = openingZoom(s), hall = { x: 0, y: 0 }, near = { x: -200, y: 160 };
      const f = frameOf({ ...opening(hall, [{ x: 700, y: 0 }, near], s), zoom }, s, city);
      expect(inside(f, near, 80)).toBe(true);
      if (s !== phone) expect(inside(f, hall, 60)).toBe(true);
    }
    expect(opening({ x: 0, y: 0 }, [], phone)).toEqual({ x: 0, y: 0 });
  });
  it("centres a city smaller than the screen", () => {
    expect(middle(frameOf({ x: 99, y: 99, zoom: 1 }, desktop, { x: 0, y: 0, w: 300, h: 200 }))).toEqual({ x: 150, y: 100 });
  });
});
