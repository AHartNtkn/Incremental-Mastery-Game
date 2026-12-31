// What every skill's problems must hold to, whatever the skill (problems.ts).
import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { KINDS } from "./index";
import type { BoardProblem } from "../board/problem";
import { deadlocked, onBoard, passes, problemsOf, replay, skillsTaken, startOf, type BoardSet, type Problem, type ProblemSet } from "./problems";

const files = import.meta.glob("../../../content/*/problems/*.json", { eager: true, import: "default" }) as Record<string, ProblemSet | BoardSet>;

describe("every skill's problems", () => {
  for (const [path, set] of Object.entries(files)) {
    const [, subject, file] = /content\/([^/]+)\/problems\/(.+)\.json$/.exec(path)!;
    const nodes = (JSON.parse(readFileSync(new URL(`../../../content/${subject}/dag.json`, import.meta.url), "utf8")) as { nodes: { id: string }[] }).nodes;
    describe(`${subject} ${file}`, () => {
      const all = problemsOf<Problem | BoardProblem>(set);
      it("is named for a skill of the graph, and gives each problem its own id", () => {
        expect(set.skill).toBe(file);
        expect(nodes.map((n) => n.id)).toContain(set.skill);
        expect(new Set(all.map((p) => p.id)).size).toBe(all.length);
      });
      it("gives no two problems the same idea", () => {
        const ideas = all.flatMap((p) => ("idea" in p && p.idea ? [p.idea] : []));
        expect(new Set(ideas).size).toBe(ideas.length);
      });
      if (onBoard(set)) return it("are walked to their answers, each step into squares that are there and empty", () => {
        for (const p of problemsOf(set)) {
          const there = new Set(p.walk.rows.flatMap((r) => (r.only ?? [...Array(p.walk.cols).keys()]).map((i) => r.id + i))), at: Record<string, string> = { ...p.walk.given };
          for (const k of Object.keys(at)) expect(there, `${p.id}: ${k}`).toContain(k);
          for (const s of p.walk.steps) {
            for (const k of Object.keys(at)) if (s.clear?.includes(k.replace(/\d+$/, ""))) delete at[k];
            Object.assign(at, s.set);
            expect(s.open.length, `${p.id}: ${s.say}`).toBeGreaterThan(0);
            for (const [k, v] of s.open) {
              expect(there, `${p.id}: ${k}`).toContain(k);
              expect(at[k], `${p.id}: ${k} before "${s.say}"`).toBeUndefined();
              expect(v).toMatch(/^[\d<>=✓×.]$/);
              at[k] = v;
            }
            for (const k of s.look ?? []) expect(there, `${p.id} looks at ${k}`).toContain(k);
          }
          if (p.walk.answer) expect([...Array(p.walk.cols).keys()].reverse().map((i) => at[p.walk.answer! + i] ?? "").join(""), p.id).toBe(p.answer);
        }
      });
      it("can each be solved as written, by moves that take the skill, and none starts solved", () => {
        const kinds = KINDS[subject];
        for (const p of problemsOf(set)) {
          expect(passes(kinds, p, startOf(kinds, p)), `${p.id} starts solved`).toBe(false);
          const end = replay(kinds, p);
          expect(passes(kinds, p, end), `${p.id}'s solution`).toBe(true);
          expect(end.log.some((r) => r.step !== "move" && r.step.skill === set.skill), `${p.id} takes ${set.skill}`).toBe(true);
        }
      });
    });
  }
  // Why this check is here (AGENTS.md, "Adding a step to the work"):
  // 1. Failure: a component recorded a drop under a skill that comes after the one its problems are for, so the game
  //    held each back until the other was learned and never offered either (2026-12-31).
  // 2. It can't be prevented instead: a component does several skills and says which from its state, and only its maker
  //    knows which is meant.
  // 3. It fails at once for whoever writes the problems, for well under a second, instead of a skill silently missing
  //    from the game.
  // 4. Removed if it catches no real problem in its first 20 new problem sets.
  for (const subject of new Set(Object.keys(files).map((path) => path.split("/").at(-3)!))) it(`never makes ${subject}'s skills wait for each other`, () => {
    const { nodes } = JSON.parse(readFileSync(new URL(`../../../content/${subject}/dag.json`, import.meta.url), "utf8")) as { nodes: { id: string; prereqs: string[] }[] };
    const sets = Object.entries(files).filter(([path]) => path.split("/").at(-3) === subject).map(([, s]) => s).filter((s): s is ProblemSet => !onBoard(s));
    const more = new Map(sets.map((s) => [s.skill, skillsTaken(KINDS[subject], s).filter((k) => k !== s.skill)]));
    for (const [skill, ks] of more) for (const k of ks) expect(nodes.map((n) => n.id), `${skill}'s problems take ${k}`).toContain(k);
    expect(deadlocked(Object.fromEntries(nodes.map((n) => [n.id, [...n.prereqs, ...(more.get(n.id) ?? [])]])))).toEqual([]);
  });
  it("is there to check", () => { expect(Object.keys(files).length).toBeGreaterThan(0); });
});
