import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { bodyDrops, canPlace, isBase, productAB1, pullDrops, type ProductState } from "./product-a-b-m1";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "judge", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

type Own = Extract<ProductState["steps"][number], { kind: "own" }>;
const last = (s: ProductState) => s.steps[s.steps.length - 1] as Own;
const land = (s: ProductState): ProductState => ({ ...s, g: undefined });
/** the verdict of the judge on the record a drop left */
const verdict = (s: ProductState) => judge(last(s).rule, last(s).inputs, last(s).result);

/** what `component_brief.py base` says of a step on these values: the base's entry, or "own" */
const baseOf = (rule: string, inputs: number[], result: number): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "base", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

/** A driver that makes one drag per call and counts them. */
function player(a: number, b: number) {
  const P = { s: productAB1.start({ a, b }) as ProductState, drags: 0 };
  const drag = (cands: ProductState[], pick: (c: ProductState) => boolean = () => true) => {
    const c = cands.filter(pick);
    expect(c.length, "one drop").toBeGreaterThan(0);
    P.s = land(c[0]); P.drags++;
  };
  /** pull a handle n units out: the drop whose result is n units beyond the piece */
  const pull = (hid: string, n: number) => drag(pullDrops(P.s, hid), (c) => c.g!.x === pullDrops(P.s, hid)[n - 1].g!.x);
  const mul = (x: string, y: string) => drag(bodyDrops(P.s, x), (c) => last(c).rule.startsWith("mul.") && c.steps.length === P.s.steps.length + 1 && c.work[c.work.length - 1].src![1] === y);
  const answer = (id: string) => drag(bodyDrops(P.s, id), (c) => last(c).rule === "ans.state");
  const lastChip = () => P.s.work[P.s.work.length - 1];
  return { P, pull, mul, answer, lastChip };
}

describe("product(a, b)#1 component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["product(a, b)#1"]).toBe(productAB1);
    const s = productAB1.start({ a: 23, b: 40 });
    expect(s.fac.map((c) => c.digits)).toEqual(["23", "40"]);
    expect(s.steps).toEqual([]);
    expect(s.work).toEqual([]);
    expect(productAB1.result(s)).toBeUndefined();
  });

  it("pv.times_pow10: the player supplies the zeros; the factor pulled is the number", () => {
    let p = player(12, 100);
    p.pull("hz-f-a", 2);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.times_pow10", inputs: [12, 100], result: 1200 });
    expect(verdict(p.P.s)).toBe("right");
    expect(p.P.s.fac[0]).toMatchObject({ digits: "12", zeros: 2 });
    p.answer("f-a");
    expect(productAB1.result(p.P.s)).toBe(1200);
    expect(p.P.drags).toBe(2);
    // one zero too many is carried out as given
    p = player(12, 100);
    p.pull("hz-f-a", 3);
    expect(last(p.P.s)).toMatchObject({ result: 12000 });
    expect(verdict(p.P.s)).toBe("wrong");
    // the power taken as the number
    p = player(12, 100);
    p.pull("hz-f-b", 1);
    expect(last(p.P.s)).toMatchObject({ inputs: [100, 12], result: 1000 });
    expect(verdict(p.P.s)).toBe("out");
    expect(pullDrops(productAB1.start({ a: 12, b: 100 }), "hz-f-a").length).toBe(6);
  });

  it("pv.term: base under a thousand (the component gives the place's zeros), the player's above", () => {
    // 600 x 50: the digits' terms are base, one result offered
    let p = player(600, 50);
    expect(pullDrops(p.P.s, "hz-d-a-2").length).toBe(1);
    p.pull("hz-d-a-2", 1);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.term", inputs: [6, 2], result: 600 });
    expect(baseOf("pv.term", [6, 2], 600)).not.toBe("own");
    expect(p.lastChip()).toMatchObject({ kind: "term", digits: "6", zeros: 2 });
    // the ones digit has a term too, with no zeros
    expect(pullDrops(player(7, 8).P.s, "hz-d-a-0").map((c) => last(c).result)).toEqual([7]);
    // 4000 x 3: the term is 4000, not base: the zeros are the player's
    p = player(4000, 3);
    expect(pullDrops(p.P.s, "hz-d-a-3").length).toBeGreaterThan(1);
    p.pull("hz-d-a-3", 3);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.term", inputs: [4, 3], result: 4000 });
    expect(baseOf("pv.term", [4, 3], 4000)).toBe("own");
    expect(verdict(p.P.s)).toBe("right");
    p = player(4000, 3);
    p.pull("hz-d-a-3", 2);
    expect(last(p.P.s)).toMatchObject({ inputs: [4, 3], result: 400 });
    expect(verdict(p.P.s)).toBe("wrong");
    // the same rule decides the same way on values of both kinds
    for (const [x, k] of [[0, 0], [6, 2], [9, 2], [40, 1], [99, 1], [999, 0], [1, 3], [9, 3], [12, 2], [40, 3], [100, 1], [5, 4]])
      expect(isBase("pv.term", [x, k], x * 10 ** k), `${x} ${k}`).toBe(baseOf("pv.term", [x, k], x * 10 ** k) !== "own");
    // a product at a digit's place: 5 x 80, 5 x 8 at the tens digit, 40 -> 400, base
    p = player(5, 80);
    p.mul("d-a-0", "d-b-1");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [5, 8], result: 40 });
    expect(verdict(p.P.s)).toBe("right");
    expect(pullDrops(p.P.s, "ht-c-0@1").length).toBe(1);
    p.pull("ht-c-0@1", 1);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.term", inputs: [40, 1], result: 400 });
    p.answer("c-0");
    expect(productAB1.result(p.P.s)).toBe(400);
    // a product of 600 x 50: 30 at the hundreds (3000, not base), then at the tens
    p = player(600, 50);
    p.mul("d-a-2", "d-b-1");
    expect(pullDrops(p.P.s, "ht-c-0@0").length).toBeGreaterThan(1);
    p.pull("ht-c-0@0", 2);
    expect(last(p.P.s)).toMatchObject({ inputs: [30, 2], result: 3000 });
    expect(baseOf("pv.term", [30, 2], 3000)).toBe("own");
    p.pull("ht-c-0@0", 1);
    expect(p.P.s.steps.map((r) => (r as Own).result)).toEqual([30, 3000, 30000]);
    expect(p.lastChip()).toMatchObject({ digits: "30", zeros: 3 });
  });

  it("pv.place_product: the zeros are the player's; the terms are those of the two digits", () => {
    const p = player(40, 30);
    p.mul("d-a-1", "d-b-1");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [4, 3], result: 12 });
    expect(canPlace(p.P.s, "c-0")).toBe(false); // no terms yet
    p.pull("hz-d-a-1", 1);
    p.pull("hz-d-b-1", 1);
    expect(p.P.s.work.map((c) => [c.digits, c.zeros])).toEqual([["12", 0], ["4", 1], ["3", 1]]);
    expect(canPlace(p.P.s, "c-0")).toBe(true);
    const wrong = land(pullDrops(p.P.s, "hz-c-0").find((c) => last(c).result === 120)!);
    expect(last(wrong)).toMatchObject({ rule: "pv.place_product", inputs: [12, 40, 30], result: 120 });
    expect(judge("pv.place_product", [12, 40, 30], 120)).toBe("wrong");
    p.pull("hz-c-0", 2);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.place_product", inputs: [12, 40, 30], result: 1200 });
    expect(verdict(p.P.s)).toBe("right");
    expect(judge("pv.place_product", [12, 40, 5], 600)).toBe("out");
    p.answer("c-0");
    expect(productAB1.result(p.P.s)).toBe(1200);
    expect(p.P.drags).toBe(5);
    expect(records(p.P.s).map((r) => (r.record as Own).rule)).toEqual(["mul.fact", "pv.term", "pv.term", "pv.place_product", "ans.state"]);
  });

  it("mul.one: base on single digits (a drop), the player's on a larger number (the copies)", () => {
    // 7 x 1: the digit dropped on the 1, the component gives 7
    let p = player(7, 1);
    p.mul("d-a-0", "d-b-0");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.one", inputs: [7, 1], result: 7 });
    expect(baseOf("mul.one", [7, 1], 7)).not.toBe("own");
    expect(productAB1.moves(productAB1.start({ a: 7, b: 1 })).filter((c) => last(c).rule === "mul.one").every((c) => last(c).result === 7)).toBe(true);
    p.answer("c-0");
    expect(productAB1.result(p.P.s)).toBe(7);
    // 1 x 6, the other way round
    p = player(1, 6);
    p.mul("d-b-0", "d-a-0");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.one", inputs: [6, 1], result: 6 });
    // no copy handle on a single digit
    expect(pullDrops(productAB1.start({ a: 7, b: 1 }), "hc-f-a").length).toBe(0);
    // 12 x 1: not base; the copies are the player's
    expect(pullDrops(productAB1.start({ a: 12, b: 8 }), "hc-f-a").length).toBe(0);
    p = player(12, 1);
    expect(pullDrops(p.P.s, "hc-f-a").length).toBe(5);
    p.pull("hc-f-a", 1);
    expect(last(p.P.s)).toMatchObject({ rule: "mul.one", inputs: [12, 1], result: 12 });
    expect(baseOf("mul.one", [12, 1], 12)).toBe("own");
    expect(verdict(p.P.s)).toBe("right");
    p.answer("c-0");
    expect(productAB1.result(p.P.s)).toBe(12);
    const q = player(1, 25);
    q.pull("hc-f-b", 2);
    expect(last(q.P.s)).toMatchObject({ rule: "mul.one", inputs: [1, 25], result: 50 });
    expect(verdict(q.P.s)).toBe("wrong");
    for (const [x, y] of [[7, 1], [0, 1], [1, 1], [9, 1], [12, 1], [99, 1], [1, 25]])
      expect(isBase("mul.one", [x, y], x * y), `${x} ${y}`).toBe(baseOf("mul.one", [x, y], x * y) !== "own");
  });

  it("base steps: a fact or a zero is one drag the component works out; a 1 is a times-one", () => {
    let p = player(7, 8);
    p.mul("f-a", "f-b");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [7, 8], result: 56 });
    p.answer(p.lastChip().id);
    expect(productAB1.result(p.P.s)).toBe(56);
    expect(p.P.drags).toBe(2);
    p = player(7, 0);
    p.mul("f-a", "f-b");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.zero", result: 0 });
  });

  it("works on any values, records every drop, and its moves are its drags' targets", () => {
    for (const [a, b] of [[23, 40], [58, 13], [406, 7], [0, 5], [1000, 6], [1234567, 10]]) {
      const s = productAB1.start({ a, b });
      expect(s.K).toBeGreaterThanOrEqual(4);
      const ms = productAB1.moves(s);
      expect(ms.length).toBeGreaterThan(0);
      expect(ms.every((c) => c.steps.length === 1)).toBe(true);
    }
  });
});
