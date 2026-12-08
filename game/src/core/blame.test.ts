import { describe, expect, it } from "vitest";
import type { LogEntry } from "../../../interfaces/src/engine/types";
import { outcomeOf } from "./blame";
import type { Node } from "../content/schema";

const node = { id: "n", unit: "col.add", components: ["col.add", "add.fact", "pv.ones", "pv.tens"] } as unknown as Node;
const entry = (unit: string, ok: boolean, unscored = false) =>
  ({ accepted: true, unit, step: unit, verdict: { ok }, right: ok, unscored } as unknown as LogEntry);
const undo = { accepted: true, unit: "glue", step: "undo", move: { kind: "undo", args: [] }, verdict: { ok: true } } as unknown as LogEntry;

describe("blame follows the end state (decision 2026-12-01, playgrounds rule 5)", () => {
  it("fails the units the end state names and credits standing right acts", () => {
    const out = outcomeOf(node, false, [entry("add.fact", false), entry("pv.ones", true)], undefined, { faulty: ["add.fact"], missing: ["pv.tens"] });
    expect(out.units).toEqual({ "add.fact": false, "pv.ones": true, "pv.tens": false });
  });
  it("docks nothing for a wrong act the answer was not made from", () => {
    const out = outcomeOf(node, false, [entry("add.fact", false), entry("pv.ones", true)], undefined, { faulty: [], missing: ["pv.tens"] });
    expect(out.units).toEqual({ "pv.ones": true, "pv.tens": false });
  });
  it("docks nothing for a wrong act that was undone", () => {
    const out = outcomeOf(node, false, [entry("add.fact", false), undo, entry("pv.ones", true)]);
    expect(out.units).toEqual({ "pv.ones": true, "col.add": false });
  });
  it("observes nothing from an unscored act", () => {
    const out = outcomeOf(node, false, [entry("add.fact", false), entry("pv.ones", false, true)]);
    expect(out.units).toEqual({ "add.fact": false });
  });
  it("falls back to the node's own unit when nothing is named", () => {
    expect(outcomeOf(node, false, [entry("pv.ones", true)], undefined, { faulty: [], missing: [] }).units).toEqual({ "pv.ones": true, "col.add": false });
  });
  it("keeps a failed item's paces, so its right steps are graded by their own time", () => {
    const pace = { "pv.ones": { minutes: 9, fast: 0.1, careful: 0.2 } };
    expect(outcomeOf(node, false, [entry("add.fact", false), entry("pv.ones", true)], pace, { faulty: ["add.fact"], missing: [] }).pace).toBe(pace);
  });
  it("credits the node's unit and the units a pass executed, nothing it skipped", () => {
    expect(outcomeOf(node, true, [entry("add.fact", true), entry("pv.ones", true)]).units).toEqual({ "col.add": true, "add.fact": true, "pv.ones": true });
  });
  it("credits a composite's own unit on a pass", () => {
    const comp = { id: "c", unit: "c", components: ["add.fact", "pv.ones"] } as unknown as Node;
    expect(outcomeOf(comp, true, [entry("add.fact", true)]).units).toEqual({ c: true, "add.fact": true });
  });
  it("credits every component on a pass with no standing commits", () => {
    expect(outcomeOf(node, true, []).units).toEqual({ "col.add": true, "add.fact": true, "pv.ones": true, "pv.tens": true });
  });
});
