import { describe, expect, it } from "vitest";
import { CATALOG, ITEMS } from "../grade4/index";
import { Session } from "./session";

// A scored repeat is posed with other stored problems side by side (theory/129 §3): for one item of every
// family, six stored, gated problems compile as one item, and its worked solution replays to a pass.
describe("stored problems posed together at play time (theory/129 §3)", () => {
  const fams = new Map<string, string>();
  for (const [id, it] of Object.entries(ITEMS)) if (it.group && (it.stored ?? 0) >= 6 && it.family && !fams.has(it.family)) fams.set(it.family, id);
  it.each([...fams.values()])("%s", (id) => {
    const { item: g, seeds } = ITEMS[id].group!([1, 2, 3, 4, 5, 6]);
    expect(seeds.length).toBe(6);
    const t = new Session(CATALOG, g, "test", () => 0, 0, 0);
    for (const st of g.script) expect(t.commit(st.move).accepted).toBe(true);
    expect(t.submit().ok).toBe(true);
  });
});
