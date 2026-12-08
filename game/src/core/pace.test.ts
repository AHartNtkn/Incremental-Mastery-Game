import { describe, expect, it } from "vitest";
import type { LogEntry } from "../../../interfaces/src/engine/types";
import { gradeOf, pacesOf, sumPaces, type ItemPar } from "./pace";
import { D_LESSON, firstStability, observe, sSameDay, sSuccess, S0, type Memory } from "./memory";
import { S0_AGAIN } from "./constants.generated";
import { mergeOutcomes } from "./lesson";
import { DAY_MS, finishLesson, finishReview, newGame, latticeDay, nowMs } from "./game";
import type { Node } from "../content/schema";

// a drag at 2.4 s fast and 4.5 s careful; a prompt read in 0.3 s fast, 28 s careful (seconds / 60 = minutes)
const m = (s: number) => s / 60;
const par: ItemPar = { fast: m(10), careful: m(40), read: [m(0.3), m(28)], commit: { a: [m(2.4), m(4.5)], b: [m(2.4), m(4.5)] } };
const commit = (unit: string, onset: number, release: number, accepted = true) =>
  ({ unit, step: unit, accepted, onset, release, verdict: { ok: true } } as unknown as LogEntry);
const glue = (step: string, at: number) => ({ unit: "glue", step, accepted: true, onset: at, release: at, verdict: { ok: true } } as unknown as LogEntry);

describe("grading each skill by its own time against its par (decision 2026-12-01)", () => {
  it("gives each kept commit the time since the one before, the prompt to the first, and grades per unit", () => {
    // a: read and commit in 20 s (box 2.7 to 32.5 s): Easy; b: 7 s (box 2.4 to 4.5, Good to 8.4 s): Good
    const p = pacesOf(true, [commit("a", 0, 20_000), commit("b", 20_000, 27_000), glue("submit", 30_000)], par)!;
    expect(gradeOf(p.a)).toBe("easy");
    expect(gradeOf(p.b)).toBe("good");
  });
  it("is Easy inside the box, Good one box-width further on a log scale, Hard past that", () => {
    const g = (t: number) => gradeOf({ minutes: m(t), fast: m(2), careful: m(4) });
    expect([g(1), g(4), g(4.1), g(8), g(8.1)]).toEqual(["easy", "easy", "good", "good", "hard"]);
  });
  it("counts a slow step against its own skill only", () => {
    const p = pacesOf(true, [commit("a", 0, 3_000), commit("b", 3_000, 30_000)], par)!;
    expect(gradeOf(p.a)).toBe("easy");
    expect(gradeOf(p.b)).toBe("hard");
  });
  it("takes no time back on an undo: the undone commit's time stays and its par goes", () => {
    // b committed in 4 s, undone, redone in 4 s: 8 s against one commit's 4.5 s, past the box: Good
    const p = pacesOf(true, [commit("a", 0, 3_000), commit("b", 3_000, 7_000), glue("undo", 7_500), commit("b", 7_000, 11_000)], par)!;
    expect(p.b.minutes).toBeCloseTo(m(8));
    expect(p.b.careful).toBeCloseTo(m(4.5));
    expect(gradeOf(p.b)).toBe("good");
  });
  it("gives a failed item, or one with no par, no pace: Good", () => {
    expect(pacesOf(false, [commit("a", 0, 1_000)], par)).toBeUndefined();
    expect(pacesOf(true, [commit("a", 0, 1_000)], undefined)).toBeUndefined();
    expect(gradeOf(undefined)).toBe("good");
  });
  it("sums a lesson's passed scored items unit by unit", () => {
    const one = pacesOf(true, [commit("a", 0, 1_000)], par);
    const s = sumPaces([one, undefined, one])!;
    expect(s.a.minutes).toBeCloseTo(m(2));
    const out = mergeOutcomes(true, [{ pass: true, units: { a: true }, pace: one }, { pass: true, units: { a: true }, pace: one }]);
    expect(gradeOf(out.pace!.a)).toBe("easy");
  });
  it("orders the FSRS transition Hard < Good < Easy, and first stabilities w1 < w2 < w3", () => {
    expect(sSuccess(10, D_LESSON, 0.9, "hard")).toBeLessThan(sSuccess(10, D_LESSON, 0.9));
    expect(sSuccess(10, D_LESSON, 0.9, "easy")).toBeGreaterThan(sSuccess(10, D_LESSON, 0.9));
    expect(firstStability.hard).toBeLessThan(firstStability.good);
    expect(firstStability.easy).toBeGreaterThan(firstStability.good);
    // a new skill's planned lesson (first rating Again, then same-day Goods) leaves less than a recalled Hard
    expect(S0).toBeLessThan(firstStability.hard);
    const mem: Memory = { u: { s: 10, d: D_LESSON, last: 0, mastered: true } };
    observe(mem, "u", true, 10, "hard");
    expect(mem.u.s).toBeCloseTo(sSuccess(10, D_LESSON, 0.9, "hard"));
  });
  it("starts a passed lesson's new unit at Again when taught, at its first grade when the teaching was skipped (note 146)", () => {
    const node = { id: "n", unit: "b", prereqs: [], components: ["a", "b"], lessonMin: 4, reviewMin: 1 } as unknown as Node;
    let g = newGame("x", [node, { ...node, id: "m" }]);
    const d = latticeDay(nowMs(g));
    g = { ...g, mem: { a: { s: 10, d: D_LESSON, last: d - 10, mastered: true } } };
    const slowB = pacesOf(true, [commit("a", 0, 2_000), commit("b", 2_000, 60_000)], par);
    const fastB = pacesOf(true, [commit("a", 0, 2_000), commit("b", 2_000, 6_000)], par);
    const units = { a: true, b: true };
    const slow = finishLesson(g, node, { pass: true, units, pace: slowB, items: ["hard", "hard"], taught: true }, [node]).g;
    const fast = finishLesson(g, node, { pass: true, units, pace: fastB, items: ["easy", "easy"], taught: true }, [node]).g;
    const known = finishLesson(g, node, { pass: true, units, pace: fastB, items: ["easy", "easy"], taught: false }, [node]).g;
    expect(slow.mem.b.s).toBe(S0_AGAIN); // a same-day Hard never raises S
    expect(fast.mem.b.s).toBe(sSameDay(sSameDay(S0_AGAIN, "easy"), "easy"));
    expect(known.mem.b.s).toBe(sSameDay(firstStability.easy, "easy"));
    expect(fast.mem.b.s).toBeLessThan(1); // a taught skill comes back the next day
    expect(slow.mem.a.s).toBe(fast.mem.a.s); // a was as quick in both
    const later = { ...slow, offsetMs: slow.offsetMs + 3 * DAY_MS };
    const good = finishReview(later, node, { pass: true, units: { b: true }, pace: pacesOf(true, [commit("b", 0, 60_000)], par) }, [node]).g;
    const hard = finishReview(later, node, { pass: true, units: { b: true }, pace: pacesOf(true, [commit("b", 0, 900_000)], par) }, [node]).g;
    expect(hard.mem.b.s).toBeLessThan(good.mem.b.s);
  });
});
