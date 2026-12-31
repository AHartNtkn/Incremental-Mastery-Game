import { describe, expect, it } from "vitest";
import { gradeOf, minutesOf, pacesOf as pacesOfProblem, readMinutes, sumPaces, type TimedDrop } from "./pace";
import { D_LESSON, firstStability, observe, sSameDay, sSuccess, S0, type Memory } from "./memory";
import { DONE_MINUTES, DROP_MINUTES, S0_AGAIN } from "./constants.generated";
import { lessonOutcome } from "./lesson";
import { DAY_MS, finishLesson, finishReview, newGame, latticeDay, nowMs } from "./game";
import type { Node } from "../content/schema";

// a drag's KLM par 3.75 s, the prompt's reading 2 s (seconds / 60 = minutes); Easy up to 1.498 x par, Good to 2.202 x
const m = (s: number) => s / 60;
// a problem of skill "a" whose solution makes one drop of a's, one that is nobody's and one of b's
const pacesOf = (drops: TimedDrop[]) => pacesOfProblem(drops, ["a", undefined, "b"], m(2), "a");
const commit = (skill: string, onset: number, release: number): TimedDrop => ({ skill, ms: release - onset });

describe("grading each skill by its own time against its par (design.md 'How speed is rated', 'Where Good ends')", () => {
  it("gives each drop the time since the one before, the prompt to the item's own skill, and grades per skill", () => {
    // a: read and drop in 8 s against 5.75 s: Easy; b: 7 s against 3.75 s: Good
    const p = pacesOf([commit("a", 0, 8_000), commit("b", 8_000, 15_000)])!;
    expect(gradeOf(p.a)).toBe("easy");
    expect(gradeOf(p.b)).toBe("good");
  });
  it("is Easy up to PACE_EASY times par, Good up to PACE_GOOD times, Hard past that", () => {
    const g = (t: number) => gradeOf({ minutes: m(t), par: m(2) });
    expect([g(1), g(2.99), g(3.0), g(4.4), g(4.41)]).toEqual(["easy", "easy", "good", "good", "hard"]);
  });
  it("counts a slow step against its own skill only", () => {
    const p = pacesOf([commit("a", 0, 3_000), commit("b", 3_000, 30_000)])!;
    expect(gradeOf(p.a)).toBe("easy");
    expect(gradeOf(p.b)).toBe("hard");
  });
  it("takes no time back on an undo: the undone drop's time stays, and par is the worked example's", () => {
    // b dropped in 4 s, undone, redone in 4 s: 8 s against the worked example's one drop, 3.75 s: Good
    const p = pacesOf([commit("a", 0, 3_000), commit("b", 3_000, 7_000), commit("b", 7_000, 11_000)])!;
    expect(p.b.minutes).toBeCloseTo(m(8));
    expect(p.b.par).toBeCloseTo(m(3.75));
    expect(gradeOf(p.b)).toBe("good");
  });
  it("counts a drop that is nobody's step for no skill, and grades a skill with no par Good", () => {
    const p = pacesOf([commit("a", 0, 1_000), { ms: 90_000 }, commit("c", 91_000, 99_000)]);
    expect(p.a.minutes).toBeCloseTo(m(1));
    expect(gradeOf(p.c)).toBe("good");
    expect(gradeOf(undefined)).toBe("good");
  });
  it("adds a skill's lesson and review up from its problems", () => {
    const two = { prompt: "Four words to read.", solution: [{ say: "Do it." }, {}] }, one = { solution: [{}] };
    const t = minutesOf({ example: two, easy: one, medium: two, pool: [one, two] }, 60);
    const t1 = DROP_MINUTES + DONE_MINUTES, t2 = 2 * DROP_MINUTES + DONE_MINUTES + m(4);
    expect(readMinutes(undefined, 60)).toBe(0);
    expect(t.lesson).toBeCloseTo(t2 + m(2) + t1 + t2 + (t1 + t2) / 2, 12);
    expect(t.review).toBeCloseTo((t1 + t2) / 2 + 0.1 * (t1 + t2 + m(2)) / 2, 12);
  });
  it("sums a lesson's problems unit by unit", () => {
    const one = pacesOf([commit("a", 0, 1_000)]);
    const s = sumPaces([one, undefined, one])!;
    expect(s.a.minutes).toBeCloseTo(m(2));
    const out = lessonOutcome(true, [{ pass: true, units: { a: true }, pace: one }, { pass: true, units: { a: true }, pace: one }], [], true);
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
    const node = { id: "n", unit: "b", prereqs: [], after: [], taught: true, components: ["a", "b"], lessonMin: 4, reviewMin: 1 } as unknown as Node;
    let g = newGame("x", [node, { ...node, id: "m" }]);
    const d = latticeDay(nowMs(g));
    g = { ...g, mem: { a: { s: 10, d: D_LESSON, last: d - 10, mastered: true } } };
    const slowB = pacesOf([commit("a", 0, 2_000), commit("b", 2_000, 60_000)]);
    const fastB = pacesOf([commit("a", 0, 2_000), commit("b", 2_000, 6_000)]);
    const units = { a: true, b: true };
    const slow = finishLesson(g, node, { pass: true, units, pace: slowB, items: ["hard", "hard"], taught: true }, [node]).g;
    const fast = finishLesson(g, node, { pass: true, units, pace: fastB, items: ["easy", "easy"], taught: true }, [node]).g;
    const known = finishLesson(g, node, { pass: true, units, pace: fastB, items: ["easy", "easy"], taught: false }, [node]).g;
    expect(slow.mem.b.s).toBe(S0_AGAIN); // a same-day Hard never raises S
    expect(fast.mem.b.s).toBe(sSameDay(sSameDay(S0_AGAIN, "easy"), "easy"));
    expect(known.mem.b.s).toBe(sSameDay(firstStability.easy, "easy"));
    const missed = finishLesson(g, node, { pass: true, units, pace: fastB, items: ["again", "good", "good"], taught: false }, [node]).g;
    expect(missed.mem.b.s).toBe(sSameDay(sSameDay(S0_AGAIN, "good"), "good")); // a first hard problem missed is a first rating of Again
    expect(fast.mem.b.s).toBeLessThan(1); // a taught skill comes back the next day
    expect(slow.mem.a.s).toBe(fast.mem.a.s); // a was as quick in both
    const later = { ...slow, offsetMs: slow.offsetMs + 3 * DAY_MS };
    const good = finishReview(later, node, { pass: true, units: { b: true }, pace: pacesOf([commit("b", 0, 7_000)]) }, [node]).g;
    const hard = finishReview(later, node, { pass: true, units: { b: true }, pace: pacesOf([commit("b", 0, 900_000)]) }, [node]).g;
    expect(hard.mem.b.s).toBeLessThan(good.mem.b.s);
  });
});
