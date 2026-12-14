import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { factorPairs, hopDrop, isBase, listDrop, maxHops, strideDrop, type PairsState } from "./factor_pairs";

// The judge (procedure/component_brief.py) knows none of this skill's own rules (the skill's definition lists
// none), so each record is checked here by the rule it names: a pair is a pair of n when a x b = n.
type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const land = (s: PairsState): PairsState => ({ ...s, g: undefined });
const right = (r: Own) => (r.rule === "fp.partner" ? (r.inputs[0] as number) === (r.inputs[1] as number) * (r.result as number) : (r.inputs[0] as number) * (r.inputs[1] as number) === 0);

const stride = (s: PairsState, a: number) => land(strideDrop(s, a));
const hop = (s: PairsState, k: number) => land(hopDrop(s, k));
const list = (s: PairsState) => land(listDrop(s));
const lastIsPart = (s: PairsState) => s.steps[s.steps.length - 1].kind === "part";

describe("factor_pairs component", () => {
  it("is in the library and starts from the given number alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s).toMatchObject({ n: 36, a: 0, k: 0, pairs: [], tried: [], steps: [] });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("fp.partner on values that are not base: the player supplies the stride and the hops", () => {
    // 36 = 2 x 18: 18 is past the one-digit quotients, so the hops are the player's
    expect(isBase(36, 2)).toBe(false);
    let s = stride(factorPairs.start({ n: 36 }), 2);
    expect(lastIsPart(s)).toBe(true);
    expect(s.steps[0]).toEqual({ kind: "part", rule: "fp.partner" });
    s = hop(s, 18);
    expect(last(s)).toMatchObject({ kind: "own", rule: "fp.partner", inputs: [36, 2], result: 18 });
    expect(right(last(s))).toBe(true);
    // a wrong count is carried out as given, and sits where it lands
    const wrong = hop(stride(factorPairs.start({ n: 36 }), 2), 17);
    expect(last(wrong)).toMatchObject({ rule: "fp.partner", inputs: [36, 2], result: 17 });
    expect(right(last(wrong))).toBe(false);
    expect(wrong.k).toBe(17);
    // a stride that is no factor has no right count: every count the pull offers is wrong
    const s5 = stride(factorPairs.start({ n: 36 }), 5);
    const counts = factorPairs.moves(s5).filter((m) => last(m).rule === "fp.partner" && last(m).kind === "own").map((m) => m.k);
    expect(counts).toEqual(Array.from({ length: maxHops(36, 5) + 1 }, (_, k) => k));
    expect(counts.some((k) => 5 * k === 36)).toBe(false);
    // and the hopper can be pulled back
    expect(hop(hop(s5, 7), 0).k).toBe(0);
  });

  it("fp.partner on base values: the same pull, and the component carries out the quotient wherever it ends", () => {
    expect(isBase(36, 4)).toBe(true);
    expect(isBase(36, 3)).toBe(false); // 12 hops
    expect(isBase(36, 5)).toBe(false); // not a factor
    expect(isBase(81, 9)).toBe(true);
    expect(isBase(40, 4)).toBe(false); // quotient 10
    const s = stride(factorPairs.start({ n: 36 }), 4);
    const hops = factorPairs.moves(s).filter((m) => m.steps[m.steps.length - 1].kind === "own");
    expect(hops.map((m) => m.k)).toEqual([9]); // the one result, whatever the pull
    expect(last(hops[0])).toMatchObject({ rule: "fp.partner", inputs: [36, 4], result: 9 });
    expect(factorPairs.dragged(hops[0])).toBe("hopper");
  });

  it("fp.list: puts the pair the player made on the shelf, right or wrong, and clears the bench", () => {
    let s = hop(stride(factorPairs.start({ n: 36 }), 3), 12);
    s = list(s);
    expect(last(s)).toMatchObject({ rule: "fp.list", inputs: [3, 12], result: [3, 12] });
    expect(3 * 12).toBe(36);
    expect(s.pairs).toEqual([[3, 12]]);
    expect([s.a, s.k]).toEqual([0, 0]);
    // 5 x 7 is no pair of 36, and is listed all the same
    const w = list(hop(stride(s, 5), 7));
    expect(w.pairs).toEqual([[3, 12], [5, 7]]);
    // the same pair turned over is listed again, and is two listings
    const t = list(hop(stride(w, 12), 3));
    expect(t.pairs).toHaveLength(3);
    expect(factorPairs.result(t)).toEqual([[3, 12], [5, 7], [12, 3]]);
  });

  it("a whole attempt: every record in order, tagged with the skill", () => {
    let s = factorPairs.start({ n: 12 });
    for (const [a, b] of [[1, 12], [2, 6], [3, 4]] as const) s = list(hop(stride(s, a), b));
    expect(records(s).map((r) => (r.record.kind === "own" || r.record.kind === "part" ? r.record.rule : "call"))).toEqual([
      "fp.partner", "fp.partner", "fp.list", "fp.partner", "fp.partner", "fp.list", "fp.partner", "fp.partner", "fp.list",
    ]);
    expect(records(s).every((r) => r.chain.join() === "factor_pairs")).toBe(true);
    expect(factorPairs.result(s)).toEqual([[1, 12], [2, 6], [3, 4]]);
  });

  it("moves are the targets of its drags, on any number, each leaving one record", () => {
    for (const n of [1, 2, 36, 48, 97, 100, 360]) {
      let s = factorPairs.start({ n });
      let ms = factorPairs.moves(s);
      expect(ms.length).toBe(n + 1); // only the stride can be pulled
      expect(ms.every((m) => m.steps.length === 1 && factorPairs.dragged(m) === "stride")).toBe(true);
      s = stride(s, 1);
      ms = factorPairs.moves(s);
      expect(ms.every((m) => m.steps.length === 2)).toBe(true);
      expect(new Set(ms.map((m) => factorPairs.dragged(m)))).toEqual(new Set(["stride", "hopper"]));
      s = hop(s, 1);
      ms = factorPairs.moves(s);
      expect(ms.filter((m) => factorPairs.dragged(m) === "rect")).toHaveLength(1);
      expect(ms.every((m) => ["stride", "hopper", "rect"].includes(factorPairs.dragged(m)))).toBe(true);
      // the stride can be pulled again after a hop, and starts the count over; the hop lengths tried are kept
      const again = stride(s, 2);
      expect(again).toMatchObject({ a: 2, k: 0, tried: [1] });
    }
  });
});
