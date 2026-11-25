import { describe, expect, it } from "vitest";
import { Session } from "../engine/session";
import { catalog } from "./catalog";
import { enumerateRoutes, partialCertificate } from "../engine/enumerate";
import { SLICE_ITEMS } from "./skills/items";

describe("slice scripts replay", () => {
  for (const item of SLICE_ITEMS)
    it(item.id, () => {
      const s = new Session(catalog, item, "test");
      for (const st of item.script) {
        const r = s.commit(st.move);
        expect(r.verdict, JSON.stringify(st.move)).toEqual({ ok: true });
      }
      expect(s.submit()).toEqual({ ok: true });
    });
});

describe("tests are scored once", () => {
  it("a submitted test accepts no more moves, undos or submissions", () => {
    const item = SLICE_ITEMS[0];
    const s = new Session(catalog, item, "test");
    const wrong = s.offers().find((m) => !catalog.spec(m.kind).verdict(s.state, m).ok)!;
    s.commit(wrong);
    expect(s.submit().ok).toBe(false);
    expect(s.undo()).toBe(false);
    expect(s.commit(item.script[0].move).accepted).toBe(false);
    expect(s.submit().ok).toBe(false);
  });
  it("a false line fails even when the goal is also shown", () => {
    const item = SLICE_ITEMS[0];
    const s = new Session(catalog, item, "test");
    s.commit(s.offers().find((m) => !catalog.spec(m.kind).verdict(s.state, m).ok)!);
    // the cap is 1, so the right move would exceed it; check the grade directly
    const t = new Session(catalog, { ...item, budget: 2 }, "test");
    t.commit(t.offers().find((m) => !catalog.spec(m.kind).verdict(t.state, m).ok)!);
    t.commit(item.script[0].move);
    expect(t.submit().ok).toBe(false);
  });
});

describe("partial certificate (theory/37 Q4)", () => {
  it("a cut-off search states only bounds the prefix and the script witness support", () => {
    const item = SLICE_ITEMS.find((i) => i.id === "equilateral-gate")!;
    const full = enumerateRoutes(catalog, item);
    const cut = enumerateRoutes(catalog, item, { stateLimit: 2000 });
    expect(cut.exhausted).toBe(false);
    const c = partialCertificate(catalog, item, cut);
    const shortest = Math.min(...full.routes.map((r) => r.size));
    expect(c.shortest.lower).toBe(cut.depthCompleted + 1);
    expect(c.shortest.upper).toBeGreaterThanOrEqual(shortest);
    expect(c.shortest.lower).toBeLessThanOrEqual(shortest);
    // witness bounds hold against the exhaustive answer
    for (const u of full.forced) expect(c.forcedAtMost).toContain(u);
    for (const u of c.possibleAtLeast) expect(full.possible).toContain(u);
    expect(c.status).toBe("provisional");
  }, 60_000);
});
