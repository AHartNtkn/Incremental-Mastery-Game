import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { bodyDrops, type ProductState } from "./product-a-b-m1";
import { callDrops, chipDrops, countDrops, digitDrops, estimateProductVs as def, signDrops, type EstimateState } from "./estimate_product_vs-a-b-m";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "judge", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

type Own = Extract<EstimateState["steps"][number], { kind: "own" }>;
const last = (s: EstimateState) => s.steps[s.steps.length - 1] as Own;
const land = (s: EstimateState): EstimateState => ({ ...s, g: undefined });

/** A driver that makes one drag per call and counts them. */
function player(a: number, b: number, m: number) {
  const P = { s: def.start({ a, b, m }) as EstimateState, drags: 0 };
  const take = (cands: EstimateState[], pick: (c: EstimateState) => boolean = () => true) => {
    const c = cands.filter(pick);
    expect(c.length, "a drop").toBeGreaterThan(0);
    P.s = land(c[0]); P.drags++;
  };
  /** the product component's own drags: p's pieces, by its component's drops, lifted into the caller's state */
  const inProduct = (cands: (s: ProductState) => ProductState[], pick: (c: ProductState) => boolean) => {
    const inner = P.s.calls.p as ProductState;
    const c = cands(inner).filter(pick);
    expect(c.length).toBeGreaterThan(0);
    P.s = { ...P.s, calls: { ...P.s.calls, p: { ...c[0], g: undefined } as ProductState } }; P.drags++;
  };
  const call = (x: "a" | "b" | "m", y: "a" | "b" | "m") => take(callDrops(P.s, x), (c) => (c.steps[c.steps.length - 1] as { givens?: unknown }).givens !== undefined && JSON.stringify((c.steps[c.steps.length - 1] as { givens: unknown }).givens) === JSON.stringify({ a: P.s[x], b: P.s[y] }));
  const mulAndAnswer = () => {
    inProduct((s) => bodyDrops(s, "f-a"), (c) => (c.steps[c.steps.length - 1] as Own).rule.startsWith("mul."));
    inProduct((s) => bodyDrops(s, "c-0"), (c) => (c.steps[c.steps.length - 1] as Own).rule === "ans.state");
  };
  const writeBoth = () => {
    take(chipDrops(P.s, "p"), (c) => last(c).rule === "pv.split");
    take(chipDrops(P.s, "m"), (c) => last(c).rule === "pv.split");
  };
  const countBoth = () => {
    take(chipDrops(P.s, "p"), (c) => last(c).rule === "pv.count_places");
    take(chipDrops(P.s, "m"), (c) => last(c).rule === "pv.count_places");
    take(countDrops(P.s, "p"));
  };
  const sign = (i = P.s.signs.length - 1) => P.s.signs[i].id;
  /** compare digits at place k of both rows */
  const digits = (k: number) => take(digitDrops(P.s, "p", k), (c) => c.signs[c.signs.length - 1].col === k);
  return { P, call, mulAndAnswer, writeBoth, countBoth, sign, digits, take };
}

describe("estimate_product_vs(a, b, m) component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["estimate_product_vs(a, b, m)"]).toBe(def);
    const s = def.start({ a: 7, b: 8, m: 50 });
    expect([s.a, s.b, s.m]).toEqual([7, 8, 50]);
    expect(s.steps).toEqual([]);
    expect(s.calls).toEqual({});
    expect(def.result(s)).toBeUndefined();
  });

  it("calls product(a, b)#1 on the two givens the player drops together, and reads its answer", () => {
    const p = player(7, 8, 50);
    p.call("a", "b");
    expect(p.P.s.steps[0]).toEqual({ kind: "call", skill: "product(a, b)#1", at: "p", givens: { a: 7, b: 8 } });
    expect(callDrops(p.P.s, "a")).toEqual([]); // held once
    p.mulAndAnswer();
    expect(records(p.P.s).map((r) => [r.chain.length, (r.record as { rule?: string }).rule ?? "call"])).toEqual([[1, "call"], [2, "mul.fact"], [2, "ans.state"]]);
    expect(chipDrops(p.P.s, "p").length).toBeGreaterThan(0);
    // the other pairing is carried out as given
    const q = player(7, 8, 50);
    q.call("a", "m");
    expect(q.P.s.steps[0]).toMatchObject({ givens: { a: 7, b: 50 } });
  });

  it("cmp.decide_more_places: the sign goes to the answer or to the highest place; the consequence follows", () => {
    // 56 against 2000: the counts differ, so dropping the sign on the answer is right
    let p = player(7, 8, 2000);
    p.call("a", "b"); p.mulAndAnswer(); p.writeBoth(); p.countBoth();
    expect(p.P.s.signs[0]).toMatchObject({ kind: "count", v: "<", col: 3 });
    const ds = signDrops(p.P.s, p.sign());
    expect(ds.length).toBe(2); // onto the answer, onto the highest place
    const settle = ds.find((c) => last(c).result === "more places wins")!;
    expect(last(settle)).toMatchObject({ rule: "cmp.decide_more_places", inputs: ["<"], result: "more places wins" });
    expect(judge("cmp.decide_more_places", ["<"], "more places wins")).toBe("right");
    const on = ds.find((c) => last(c).result === "line up the places")!;
    expect(judge("cmp.decide_more_places", ["<"], "line up the places")).toBe("wrong");
    expect(land(on).at).toBe(3);
    p.take(ds, (c) => c === settle);
    expect(def.result(p.P.s)).toBe("<");
    // 56 against 57: equal counts; the same drop on the answer is wrong and shows its own answer
    p = player(7, 8, 57);
    p.call("a", "b"); p.mulAndAnswer(); p.writeBoth(); p.countBoth();
    const wrong = signDrops(p.P.s, p.sign()).find((c) => last(c).result === "more places wins")!;
    expect(judge("cmp.decide_more_places", ["="], "more places wins")).toBe("wrong");
    expect(land(wrong).answer).toBe("=");
    expect(judge("cmp.decide_more_places", ["="], "line up the places")).toBe("right");
  });

  it("cmp.decide_next_place: the sign goes to the answer or to the next place down", () => {
    const p = player(7, 8, 57); // 56 against 57
    p.call("a", "b"); p.mulAndAnswer(); p.writeBoth(); p.countBoth();
    p.take(signDrops(p.P.s, p.sign()), (c) => last(c).result === "line up the places");
    expect(p.P.s.at).toBe(1);
    p.digits(1); // 5 and 5
    expect(last(p.P.s)).toMatchObject({ rule: "cmp.digits", inputs: [5, 5], result: "=" });
    const ds = signDrops(p.P.s, p.sign());
    const wrong = ds.find((c) => last(c).result === "settled")!;
    expect(judge("cmp.decide_next_place", ["="], "settled")).toBe("wrong");
    expect(land(wrong).answer).toBe("=");
    p.take(ds, (c) => last(c).result === "compare the next place");
    expect(judge("cmp.decide_next_place", ["="], "compare the next place")).toBe("right");
    expect(p.P.s.at).toBe(0);
    p.digits(0); // 6 and 7
    expect(last(p.P.s)).toMatchObject({ rule: "cmp.digits", inputs: [6, 7], result: "<" });
    const here = signDrops(p.P.s, p.sign());
    expect(here.length).toBe(1); // no place is left to go on to
    p.take(here);
    expect(last(p.P.s)).toMatchObject({ rule: "cmp.decide_next_place", inputs: ["<"], result: "settled" });
    expect(judge("cmp.decide_next_place", ["<"], "settled")).toBe("right");
    expect(def.result(p.P.s)).toBe("<");
    // the drags: call, 2 in the product, 2 writes, 2 counts, count compare, decide, 2 compares, 2 decides
    expect(p.P.drags).toBe(1 + 2 + 2 + 3 + 1 + 1 + 1 + 1 + 1);
    const rules = records(p.P.s).map((r) => (r.record as { rule?: string }).rule ?? "call");
    expect(rules.filter((r) => r.startsWith("cmp.decide"))).toEqual(["cmp.decide_more_places", "cmp.decide_next_place", "cmp.decide_next_place"]);
  });

  it("works on any values, and every drop is recorded", () => {
    for (const [a, b, m] of [[23, 40, 900], [406, 7, 2842], [0, 5, 0], [1000, 6, 99999]]) {
      const s = def.start({ a, b, m });
      expect(s.K).toBeGreaterThanOrEqual(4);
      for (const k of ["a", "b", "m"] as const) expect(callDrops(s, k).every((c) => c.steps.length === 1 && c.calls.p)).toBe(true);
    }
  });
});
