import { describe, expect, it } from "vitest";
import { table, type Drop, type Kind, type Kinds, type Table } from "../../../interfaces/src/library/table";
import { solutionDrops, type Problem } from "../../../interfaces/src/library/problems";
import { showStretch, spelledOut, stepTo, type Place } from "./walk";

// three slides: x is skill "mine", y and z are skill "had"
type S = { x: number; y: number; z: number };
const slides: Kind<S> = {
  kind: "slides", name: "Slides", skills: { mine: "x", had: "y or z" },
  start: () => ({ x: 0, y: 0, z: 0 }), size: () => ({ w: 10, h: 10 }), draw: () => null as never, card: () => "", samples: [{}],
  drops: (s) => (["x", "y", "z"] as const).flatMap((k) => [0, 1, 2].filter((v) => v !== s[k]).map((v): Drop<S> => ({ piece: k, to: { ...s, [k]: v }, step: { skill: k === "x" ? "mine" : "had" } }))),
};
const kinds: Kinds = { slides };
const p: Problem = { id: "p", parts: [{ kind: "slides" }], answer: [], solution: [{ piece: "p0.x", slide: 0 }, { piece: "p0.y", slide: 0 }, { piece: "p0.z", slide: 1 }, { piece: "p0.x", slide: 1 }] };
const steps = solutionDrops(kinds, p);
const to = (t: Table, s: Partial<S>): Table => ({ ...t, parts: [{ ...t.parts[0], s: { ...t.parts[0].s, ...s } }] });
const start: Place = { t: table(kinds, p.parts), at: 0, shown: 0 };

describe("walking a solution (interfaces/README.md 'After a failed problem')", () => {
  it("spells out the problem's own skill and keeps only that drop", () => {
    expect(spelledOut(steps, "mine", start)).toBe(true);
    expect(stepTo(steps, "mine", start, to(start.t, { x: 2 }))).toBeUndefined();
    expect(stepTo(steps, "mine", start, to(start.t, { x: 1 }))!.at).toBe(1);
  });
  it("leaves steps of a skill the player has to them, in any order, and goes on once the table is right", () => {
    let q = stepTo(steps, "mine", start, to(start.t, { x: 1 }))!;
    expect(spelledOut(steps, "mine", q)).toBe(false);
    q = stepTo(steps, "mine", q, to(q.t, { z: 1 }))!; // off the way: kept, and the walk waits
    expect(q.at).toBe(1);
    q = stepTo(steps, "mine", q, to(q.t, { z: 2 }))!;
    q = stepTo(steps, "mine", q, to(q.t, { y: 1 }))!;
    expect(q.at).toBe(3);
    expect(spelledOut(steps, "mine", q)).toBe(true);
  });
  it("spells those steps out from where the solution last was, when asked", () => {
    let q = stepTo(steps, "mine", start, to(start.t, { x: 1 }))!;
    q = showStretch(steps, "mine", stepTo(steps, "mine", q, to(q.t, { y: 2 }))!);
    expect((q.t.parts[0].s as S).y).toBe(0);
    expect(spelledOut(steps, "mine", q)).toBe(true);
    q = stepTo(steps, "mine", q, to(q.t, { y: 1 }))!;
    expect(spelledOut(steps, "mine", q)).toBe(true);
    q = stepTo(steps, "mine", q, to(q.t, { z: 2 }))!;
    q = stepTo(steps, "mine", q, to(q.t, { x: 2 }))!;
    expect(q.at).toBe(steps.length);
    expect(stepTo(steps, "mine", q, to(q.t, { x: 1 }))).toBeUndefined();
  });
});
