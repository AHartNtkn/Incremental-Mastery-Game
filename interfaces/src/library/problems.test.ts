// What every skill's problems must hold to, whatever the skill (problems.ts).
import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { KINDS } from "./index";
import { passes, replay, startOf, type ProblemSet } from "./problems";

const files = import.meta.glob("../../../content/*/problems/*.json", { eager: true, import: "default" }) as Record<string, ProblemSet>;

describe("every skill's problems", () => {
  for (const [path, set] of Object.entries(files)) {
    const [, subject, file] = /content\/([^/]+)\/problems\/(.+)\.json$/.exec(path)!;
    const nodes = (JSON.parse(readFileSync(new URL(`../../../content/${subject}/dag.json`, import.meta.url), "utf8")) as { nodes: { id: string }[] }).nodes;
    describe(`${subject} ${file}`, () => {
      const all = [set.example, ...set.practice, ...set.pool];
      it("is named for a skill of the graph, and gives each problem its own id", () => {
        expect(set.skill).toBe(file);
        expect(nodes.map((n) => n.id)).toContain(set.skill);
        expect(new Set(all.map((p) => p.id)).size).toBe(all.length);
      });
      it("gives no two problems the same idea", () => {
        const ideas = all.flatMap((p) => (p.idea ? [p.idea] : []));
        expect(new Set(ideas).size).toBe(ideas.length);
      });
      it("can each be solved as written, by moves that take the skill, and none starts solved", () => {
        const kinds = KINDS[subject];
        for (const p of all) {
          expect(passes(kinds, p, startOf(kinds, p)), `${p.id} starts solved`).toBe(false);
          const end = replay(kinds, p);
          expect(passes(kinds, p, end), `${p.id}'s solution`).toBe(true);
          expect(end.log.some((r) => r.step !== "move" && r.step.skill === set.skill), `${p.id} takes ${set.skill}`).toBe(true);
        }
      });
    });
  }
  it("is there to check", () => { expect(Object.keys(files).length).toBeGreaterThan(0); });
});
