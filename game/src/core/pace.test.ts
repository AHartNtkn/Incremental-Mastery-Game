import { describe, expect, it } from "vitest";
import { gradeOf, paceOf, sumPaces } from "./pace";
import { firstStability, observe, sSuccess, S0, type Memory } from "./memory";
import { mergeOutcomes } from "./lesson";
import { DAY_MS, finishLesson, finishReview, newGame, latticeDay, nowMs } from "./game";
import type { Node } from "../content/schema";

const par = { fast: 0.1, careful: 0.6 };

describe("grading a success by its time against par (decision 2026-12-01)", () => {
  it("is Easy at or under the fast end, Good inside the box, Hard past the careful end", () => {
    expect(gradeOf(paceOf(true, 0.1, par))).toBe("easy");
    expect(gradeOf(paceOf(true, 0.4, par))).toBe("good");
    expect(gradeOf(paceOf(true, 0.61, par))).toBe("hard");
  });
  it("gives a failed item, or one with no par, no pace: Good", () => {
    expect(paceOf(false, 0.05, par)).toBeUndefined();
    expect(gradeOf(paceOf(true, 9, undefined))).toBe("good");
  });
  it("sums a lesson's passed scored items", () => {
    expect(sumPaces([paceOf(true, 0.5, par), undefined, paceOf(true, 0.8, par)])).toEqual({ minutes: 1.3, fast: 0.2, careful: 1.2 });
    const out = mergeOutcomes(true, [{ pass: true, units: { a: true }, pace: paceOf(true, 0.05, par) }, { pass: true, units: { a: true }, pace: paceOf(true, 0.1, par) }]);
    expect(gradeOf(out.pace)).toBe("easy");
  });
  it("orders the FSRS transition Hard < Good < Easy, and first stabilities w1 < w2 < w3", () => {
    expect(sSuccess(10, 0.9, "hard")).toBeLessThan(sSuccess(10, 0.9));
    expect(sSuccess(10, 0.9, "easy")).toBeGreaterThan(sSuccess(10, 0.9));
    expect(firstStability.good).toBe(S0);
    expect(firstStability.hard).toBeLessThan(S0);
    expect(firstStability.easy).toBeGreaterThan(S0);
    const m: Memory = { u: { s: 10, last: 0 } };
    observe(m, "u", true, 10, "hard");
    expect(m.u.s).toBeCloseTo(sSuccess(10, 0.9, "hard"));
  });
  it("starts a passed lesson's new unit at its grade, and grades a review's successes", () => {
    const node = { id: "n", unit: "new", components: ["new", "a"], lessonMin: 4, reviewMin: 1 } as unknown as Node;
    let g = newGame("x");
    const d = latticeDay(nowMs(g));
    g = { ...g, mem: { a: { s: 10, last: d - 10 } } };
    const slow = finishLesson(g, node, { pass: true, units: { new: true, a: true }, pace: paceOf(true, 2, par) }, true, [node]).g;
    const fast = finishLesson(g, node, { pass: true, units: { new: true, a: true }, pace: paceOf(true, 0.1, par) }, true, [node]).g;
    expect(slow.mem.new.s).toBe(firstStability.hard);
    expect(fast.mem.new.s).toBe(firstStability.easy);
    expect(slow.mem.a.s).toBeLessThan(fast.mem.a.s);
    const later = { ...slow, offsetMs: slow.offsetMs + 3 * DAY_MS };
    const good = finishReview(later, node, { pass: true, units: { new: true }, pace: paceOf(true, 0.3, par) }, [node]).g;
    const hard = finishReview(later, node, { pass: true, units: { new: true }, pace: paceOf(true, 5, par) }, [node]).g;
    expect(hard.mem.new.s).toBeLessThan(good.mem.new.s);
  });
});
