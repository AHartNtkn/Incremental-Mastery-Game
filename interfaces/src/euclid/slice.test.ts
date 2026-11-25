import { describe, expect, it } from "vitest";
import { Session } from "../engine/session";
import { catalog } from "./catalog";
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
