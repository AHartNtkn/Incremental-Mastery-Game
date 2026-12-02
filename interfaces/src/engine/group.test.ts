import { describe, expect, it } from "vitest";
import { CATALOG, ITEMS } from "../grade4/index";
import { Session } from "./session";

// A scored repeat is posed with other stored problems side by side (theory/129 §3): the group of stored,
// gated problems compiles, and its worked solution replays to a pass in a test session.
describe("stored problems posed together at play time (theory/129 §3)", () => {
  const ids = Object.keys(ITEMS).filter((id) => (ITEMS[id].stored ?? 0) >= 3 && ITEMS[id].group).filter((_, i) => i % 9 === 0);
  it.each(ids)("%s", (id) => {
    const { item: g, seeds } = ITEMS[id].group!([1, 2, 3]);
    expect(seeds.length).toBeGreaterThan(1);
    const t = new Session(CATALOG, g, "test", () => 0, 0, 0);
    for (const st of g.script) expect(t.commit(st.move).accepted).toBe(true);
    expect(t.submit().ok).toBe(true);

  });
});
