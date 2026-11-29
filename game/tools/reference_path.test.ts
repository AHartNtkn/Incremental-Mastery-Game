// Tests of the reference-path run (note 90). Reproduction checks of Rule R on the stub course, and its refusals.
import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { Refusal, referencePath } from "./reference_path";
import type { DagFile } from "../src/content/schema";

const stub = JSON.parse(readFileSync(new URL("../content/stub-dag.json", import.meta.url), "utf8")) as DagFile;

describe("reference path (note 90 Rule R)", () => {
  const out = referencePath(stub);
  it("builds one building a return, through t_c + δ₋", () => {
    expect(out.path.buildings.map((b) => b.at)).toEqual(stub.nodes.map((_, j) => j));
    expect(out.path.returns.length).toBe(stub.nodes.length + 1);
  });
  it("is at or below every start at every return", () => {
    for (const s of out.starts) s.mbar.forEach((m, j) => {
      expect(out.path.returns[j].mbar).toBeLessThanOrEqual(m);
      expect(out.path.returns[j].L).toBeLessThanOrEqual(s.L[j]);
    });
  });
  it("covers every start residue modulo Q, which daySeed's period divides", () => {
    expect(out.starts.map((s) => s.start)).toEqual(Array.from({ length: out.Q }, (_, i) => i));
    expect(out.Q % out.seedPeriod).toBe(0);
  });
  it("is the same on a second run (no sampling outside the planner's seeded rollouts)", () => {
    expect(referencePath(stub).path).toEqual(out.path);
  });
  it("refuses a course whose lessons the game's budget cannot hold one a day", () => {
    const heavy = { ...stub, nodes: stub.nodes.map((n) => ({ ...n, minutes: { lesson: 1e6, review: 1 } })) } as DagFile;
    expect(() => referencePath(heavy)).toThrow(Refusal);
  });
  it("refuses a DAG that declares puzzles", () => {
    expect(() => referencePath({ ...stub, puzzles: [] } as DagFile)).toThrow(Refusal);
  });
});
