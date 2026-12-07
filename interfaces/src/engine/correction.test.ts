import { describe, expect, it } from "vitest";
import { CATALOG, ITEMS } from "../grade4/index";
import { Session } from "./session";
import { correction, keptCommits } from "./correction";
import { scriptOf } from "./annotate";
import type { Move } from "./types";

// A scored attempt that follows the script, makes one wrong commit at step k, then goes on with every
// later script step it still can; its correction must keep the steps before k, direct only the rest,
// and the guide must run from the restored state to a passing end (note 25 C5).
let exercised = 0;
/** The script's move with another response of its component's language: another option, or another number. */
function wrongOf(s: Parameters<typeof CATALOG.spec>[0] extends string ? ReturnType<typeof CATALOG.spec>["apply"] extends (s: infer S, m: Move) => unknown ? S : never : never, m: Move | undefined): Move | undefined {
  if (!m) return undefined;
  const spec = CATALOG.spec(m.kind), r = String(m.args[1]);
  const v = JSON.parse(r) as unknown;
  const others = spec.vocabulary?.length ? spec.vocabulary.filter((x) => x !== r) : typeof v === "number" ? [JSON.stringify(v + 1)] : Array.isArray(v) && v.length && typeof v[0] === "number" ? [JSON.stringify([(v[0] as number) + 1, ...v.slice(1)])] : [];
  const w = others.map((x) => ({ kind: m.kind, args: [m.args[0], x] })).find((x) => spec.accepts(s, x) && !spec.verdict(s, x).ok);
  return w;
}
describe("a correction resumes at the first wrong step (note 25 C5)", () => {
  const ids = Object.keys(ITEMS).filter((_, i) => i % 7 === 0);
  it.each(ids)("%s", (id) => {
    const item = ITEMS[id];
    const seed = item.stored ? 1 : 0;
    const script = scriptOf(item, seed);
    for (const k of [0, Math.floor(script.length / 2), script.length - 1]) {
      const t = new Session(CATALOG, item, "test", () => 0, seed, 0);
      script.slice(0, k).forEach((st) => t.commit(st.move));
      const wrong: Move | undefined = wrongOf(t.state, script[k]?.move);
      if (!wrong) continue;
      t.commit(wrong);
      exercised++;
      for (const st of script.slice(k)) {
        try {
          t.commit(st.move);
        } catch {
          /* no longer offered after the wrong commit */
        }
      }
      t.submit();
      const c = correction(CATALOG, item, seed, t.log);
      expect(c.restore.length).toBeGreaterThanOrEqual(k);
      expect(c.restore.length + c.script.length).toBe(script.length);
      expect(c.diagnosed).toContain(CATALOG.spec(wrong.kind).unit);
      const g = new Session(CATALOG, item, "guide", () => 0, seed, 0, c);
      for (const st of c.script) expect(g.commit(st.move).accepted).toBe(true);
      expect(g.guide!.done).toBe(true);
      expect(g.submit().ok).toBe(true);
    }
  });

  it("the wrong-commit case was exercised", () => expect(exercised).toBeGreaterThan(30));

  it("an undone commit is not kept", () => {
    const item = ITEMS[Object.keys(ITEMS).find((id) => scriptOf(ITEMS[id]).length >= 2)!];
    const seed = 0;
    const t = new Session(CATALOG, item, "test", () => 0, seed, 0);
    const script = scriptOf(item, seed);
    t.commit(script[0].move);
    t.commit(script[1].move);
    t.undo();
    expect(keptCommits(t.log).map((e) => e.move)).toEqual([script[0].move]);
  });
});
