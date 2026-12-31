import { describe, expect, it } from "vitest";
import { picture, type Animal } from "./wild";

const all = import.meta.glob<Animal>("../../content/*/town/life/wild/*.ts", { eager: true, import: "default" });

describe.each(Object.entries(all))("%s", (_, animal) => {
  const steps = [0, 1, 2].flatMap((n) => Array.from({ length: animal.loop }, (_, k) => animal.step(k, n)));

  it("stays within its reach, on whole pixels", () => {
    for (const s of steps) {
      if (!s) continue;
      const x = s.x ?? 0, y = s.y ?? 0;
      expect(Number.isInteger(x) && Number.isInteger(y), `${s.key} at ${x},${y}`).toBe(true);
      expect(Math.abs(x)).toBeLessThanOrEqual(animal.reach.x);
      expect(Math.abs(y)).toBeLessThanOrEqual(animal.reach.y);
    }
  });

  it("shows something, and none of its pictures is cut off at an edge", () => {
    const keys = new Set(steps.flatMap((s) => (s ? [s.key] : [])));
    expect(keys.size).toBeGreaterThan(0);
    for (const key of keys) {
      const p = picture(animal, key);
      for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++)
        if (x === 0 || y === 0 || x === p.w - 1 || y === p.h - 1) expect(p.data[(y * p.w + x) * 4 + 3], `${key} reaches the edge at ${x},${y}`).toBe(0);
    }
  });
});
