// Tests of the reference-path run (note 90). Reproduction checks of Rule R on the stub course, and its refusals.
import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { Refusal, openingOn, referencePath, runFrom } from "./reference_path";
import { normalize } from "../src/content/schema";
import { Model } from "../src/core/planner";
import type { DagFile } from "../src/content/schema";

const stub = JSON.parse(readFileSync(new URL("../test-fixtures/stub/dag.json", import.meta.url), "utf8")) as DagFile;

const nodes = normalize({ dag: stub, catalog: null as never, items: {}, label: stub.subject });
const model = new Model(nodes);

describe("reference path (note 90 Rule R)", () => {
  const out = referencePath(stub);
  it("builds each building at the latest return any start builds its j-th, in order, through t_c + δ₋", () => {
    const at = out.path.buildings.map((b) => b.at);
    at.forEach((a, j) => { if (j) expect(a).toBeGreaterThanOrEqual(at[j - 1]); });
    for (const s of out.starts) s.at.forEach((a, j) => expect(at[j]).toBeGreaterThanOrEqual(a));
    expect(out.path.returns.length).toBe(at[at.length - 1] + 2);
  });
  it("is at or below every start at every return", () => {
    for (const s of out.starts) s.mbar.forEach((m, j) => {
      expect(out.path.returns[j].mbar).toBeLessThanOrEqual(m);
      expect(out.path.returns[j].L).toBeLessThanOrEqual(s.L[j]);
    });
  });
  it("covers every start residue modulo Q, the lcm of the rotation periods met (1 when none)", () => {
    expect(out.starts.map((s) => s.start)).toEqual(Array.from({ length: out.Q }, (_, i) => i));
    expect(out.Q).toBe(out.rotationPeriods.reduce((a, p) => (a % p === 0 ? a : a * p), 1));
  });
  it("gives the same member from every start day when no rotation period occurs (the seed counts the town's days)", () => {
    const a = runFrom(nodes, model, stub.subject, 0), b = runFrom(nodes, model, stub.subject, 37);
    if (!a.periods.length) expect({ ...b, start: 0 }).toEqual(a);
  });
  it("reproduces the stored stage output (the same on every run: no sampling outside the planner's seeded rollouts)", () => {
    const stored = JSON.parse(readFileSync(new URL("../test-fixtures/stub/reference.json", import.meta.url), "utf8"));
    expect(JSON.parse(JSON.stringify(out.path))).toEqual(stored.path);
  });
  it("takes the offer's first lesson when every ready lesson is longer than the day's budget, and still builds the course (note 90 §2 as amended)", () => {
    const heavy = { ...stub, nodes: stub.nodes.map((n) => ({ ...n, minutes: { lesson: 60, review: 1 } })) } as DagFile;
    const h = referencePath(heavy);
    for (const s of h.starts) {
      expect(s.order.length).toBe(stub.nodes.length);
      expect(s.more.length).toBeGreaterThan(0);
    }
  }, 60_000);
  it("refuses a DAG that declares puzzles", () => {
    expect(() => referencePath({ ...stub, puzzles: [] } as DagFile)).toThrow(Refusal);
  });
  it("opens each monument at the first return after the last node it needs is built, latest over the starts (note 90 §3)", () => {
    const withMon = referencePath(stub, [{ id: "w", puzzle: "q", needs: ["sub", "multf"] }, { id: "b", puzzle: "r", needs: [] }]);
    const w = withMon.path.monuments.find((m) => m.id === "w")!;
    expect(w.opens).toBe(Math.max(...withMon.starts.map((r) => 1 + Math.max(r.at[r.order.indexOf("sub")], r.at[r.order.indexOf("multf")]))));
    expect(withMon.path.monuments.find((m) => m.id === "b")!.opens).toBe(0);
    expect(withMon.path.puzzles).toEqual([{ id: "q", monument: "w" }, { id: "r", monument: "b" }]);
    expect(withMon.path.returns).toEqual(out.path.returns);
  }, 60_000); // a second full run of the stub course; the push gate runs the suites side by side
  it("refuses a monument that needs a node no start builds", () => {
    expect(() => openingOn(out.starts[0], ["nowhere"])).toThrow(Refusal);
  });
});
