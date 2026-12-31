import { describe, expect, it } from "vitest";
import { pickProblem } from "./problems";
import { expose, recall, W, type UnitMem } from "./memory";

describe("pickProblem (note 129 §3)", () => {
  const pool = ["a", "b", "c", "d"];
  it("poses every unmet problem before any repeat", () => {
    const met: Record<string, UnitMem> = {};
    for (let k = 0; k < pool.length; k++) { const id = pickProblem(pool, met, 0); expect(met[id]).toBeUndefined(); met[id] = expose(undefined, "good", 0); }
    expect(Object.keys(met).sort()).toEqual(pool);
  });
  it("then poses the problem least likely recalled", () => {
    const met: Record<string, UnitMem> = { a: expose(undefined, "easy", 0), b: expose(undefined, "again", 0), c: expose(undefined, "good", 5) };
    expect(pickProblem(["a", "b", "c"], met, 10)).toBe("b");
  });
});

describe("expose", () => {
  it("starts a shown problem at w0 and a solved one at its grade's first stability", () => {
    expect(expose(undefined, "again", 0).s).toBe(W[0]);
    expect(expose(undefined, "good", 0).s).toBeGreaterThan(W[0]);
  });
  it("a problem shown again never gains stability; one solved again does", () => {
    const m = expose(undefined, "good", 0);
    expect(expose(m, "again", 30).s).toBeLessThanOrEqual(m.s);
    expect(expose(m, "good", 30).s).toBeGreaterThan(m.s);
    expect(recall(m.s, 30)).toBeLessThan(1);
  });
});
