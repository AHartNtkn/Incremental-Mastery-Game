import { describe, expect, it } from "vitest";
import type { LogEntry } from "../../../interfaces/src/engine/types";
import { outcomeOf } from "./blame";
import type { Node } from "../content/schema";

const node = { id: "n", unit: "col.add", components: ["col.add", "add.fact", "pv.ones", "pv.tens"] } as unknown as Node;
const entry = (unit: string, ok: boolean, unscored = false) =>
  ({ accepted: true, unit, verdict: { ok }, right: ok, unscored } as unknown as LogEntry);

describe("blame after a wrong commit (note 79 §2.2)", () => {
  it("fails only the wrong commit when later acts are graded right on their actual inputs", () => {
    const out = outcomeOf(node, false, [entry("add.fact", false), entry("pv.ones", true), entry("pv.tens", true)]);
    expect(out.units).toEqual({ "add.fact": false, "pv.ones": true, "pv.tens": true });
  });
  it("observes nothing from an unscored act", () => {
    const out = outcomeOf(node, false, [entry("add.fact", false), entry("pv.ones", false, true)]);
    expect(out.units).toEqual({ "add.fact": false });
  });
});

describe("a failure with no wrong commit (note 25 C6c: failure to respond)", () => {
  it("fails the units left undone, not the node's own unit", () => {
    const out = outcomeOf(node, false, [entry("pv.ones", true)], undefined, ["pv.tens"]);
    expect(out.units).toEqual({ "pv.ones": true, "pv.tens": false });
  });
  it("falls back to the node's own unit when nothing is named", () => {
    expect(outcomeOf(node, false, [entry("pv.ones", true)]).units).toEqual({ "pv.ones": true, "col.add": false });
  });
});

