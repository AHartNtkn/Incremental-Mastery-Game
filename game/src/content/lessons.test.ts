import { describe, expect, it } from "vitest";
import type { ProblemSet } from "../../../interfaces/src/library/problems";
import type { Kind, Drop, Kinds } from "../../../interfaces/src/library/table";
import { advance, lessonChoices, newGame } from "../core/game";
import { Model, SimState, frontier } from "../core/planner";
import { loadContent, subjects } from "./load";
import { assemble } from "./package";
import { normalize } from "./schema";
import { STUB } from "./stub-package";

/** A component with one switch a skill, and the problems of `skill` that turn these on. */
const switches: Kind<Record<string, boolean>> = {
  kind: "switches", name: "Switches", skills: {}, start: () => ({}), size: () => ({ w: 10, h: 10 }), draw: () => null as never, card: () => "", samples: [{}],
  drops: (s) => STUB.dag.nodes.map((n): Drop<Record<string, boolean>> => ({ piece: n.id, to: { ...s, [n.id]: true }, step: { skill: n.id } })),
};
const kinds: Kinds = { switches };
const set = (skill: string, ...on: string[]): ProblemSet => {
  const problem = (id: string, pieces: string[]) => ({ id, parts: [{ kind: "switches" }], answer: [], solution: pieces.map((x) => ({ piece: `p0.${x}`, slide: 0 })) });
  return { skill, example: problem("example", [skill]), easy: problem("easy", [skill]), medium: problem("medium", [skill]), pool: [problem("hard", [skill, ...on])] };
};
const withSets = (...problems: ProblemSet[]) => assemble("stub", STUB.dag, { kinds, problems, players: { wordsPerMinute: 100 } }, { layout: STUB.town!.layout });

describe("a skill's problems make its lesson", () => {
  it("offers a skill whose problems also take a later one only once that is learned (content-creation.md 'Enough problems')", () => {
    // multf has no prerequisites, and one of its problems also takes add
    const nodes = normalize(withSets(set("multf", "add"), set("mult1", "add", "multf")).pkg), model = new Model(nodes);
    const id = (k: string) => nodes.findIndex((n) => n.id === k);
    expect(nodes[id("multf")]).toMatchObject({ taught: true, after: ["add"] });
    expect(nodes[id("mult1")].after).toEqual([]); // both come before it
    expect(nodes[id("add")]).toMatchObject({ taught: false, after: [] });
    const st = SimState.from(model, {}, 0), ready = () => frontier(model, st).map((i) => nodes[i].id);
    expect(ready()).not.toContain("multf");
    const g = advance(newGame("stub", nodes), nodes, model);
    expect(lessonChoices(g, nodes, model)).not.toContain("multf");
    st.learned[model.own[id("add")]] = 1;
    expect(ready()).toContain("multf");
  });
  it("waits for a skill its makers name, too", () => {
    expect(normalize(withSets({ ...set("multf"), after: ["add"] }).pkg).find((n) => n.id === "multf")!.after).toEqual(["add"]);
  });
  it("plays on without skills that wait for each other, and says which", () => {
    expect(withSets(set("add", "area")).notes.join()).not.toMatch(/can't unlock/);
    // multf waits for area, which comes after it: neither opens, nor what builds on them
    const { pkg, notes } = withSets(set("multf", "area")), nodes = normalize(pkg), model = new Model(nodes);
    expect(notes.join()).toMatch(/can't unlock.*: multf, divf, mult1, area, area_perim\./);
    expect(lessonChoices(advance(newGame("stub", nodes), nodes, model), nodes, model)).toEqual(["add"]);
  });
  it("refuses problems for no skill of the graph", () => {
    expect(() => withSets({ ...set("add"), skill: "nope" })).toThrow(/no skill of the DAG/);
  });
});

describe("every subject", () => {
  it.each(subjects())("%s loads, whatever skills still have no problems", async (subject) => {
    const { pkg } = await loadContent(subject);
    const nodes = normalize(pkg), model = new Model(nodes);
    const g = advance(newGame(subject, nodes), nodes, model);
    expect(lessonChoices(g, nodes, model).length).toBeGreaterThan(0);
  }, 20_000);
});
