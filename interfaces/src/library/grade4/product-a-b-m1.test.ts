import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { bodyDrops, canPlace, productAB1, pullDrops, type ProductState } from "./product-a-b-m1";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "judge", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

type Own = Extract<ProductState["steps"][number], { kind: "own" }>;
const last = (s: ProductState) => s.steps[s.steps.length - 1] as Own;
const land = (s: ProductState): ProductState => ({ ...s, g: undefined });
/** the verdict of the judge on the record a drop left */
const verdict = (s: ProductState) => judge(last(s).rule, last(s).inputs, last(s).result);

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
    expect(pullDrops(productAB1.start({ a: 12, b: 100 }), "hz-f-a").length).toBe(5);
  });

  it("pv.term: the zeros of a digit are the player's; the place is the digit's", () => {
    let p = player(600, 50);
    p.pull("hz-d-a-2", 2);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.term", inputs: [6, 2], result: 600 });
    expect(verdict(p.P.s)).toBe("right");
    expect(p.lastChip()).toMatchObject({ kind: "term", digits: "6", zeros: 2 });
    p = player(600, 50);
    p.pull("hz-d-a-2", 1);
    expect(last(p.P.s)).toMatchObject({ inputs: [6, 2], result: 60 });
    expect(verdict(p.P.s)).toBe("wrong");
    // a product at a digit's place: 5 x 80, 5 x 8 at the tens digit
    p = player(5, 80);
    p.mul("d-a-0", "d-b-1");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [5, 8], result: 40 });
    expect(verdict(p.P.s)).toBe("right");
    p.pull("ht-c-0@1", 1);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.term", inputs: [40, 1], result: 400 });
    expect(verdict(p.P.s)).toBe("right");
    p.answer("c-0");
    expect(productAB1.result(p.P.s)).toBe(400);
    // a chain: 600 x 50, 6 x 5 at the hundreds, then at the tens
    p = player(600, 50);
    p.mul("d-a-2", "d-b-1");
    p.pull("ht-c-0@0", 2);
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

  it("mul.one: the copies are the player's; the pull is offered only where a 1 is in the picture", () => {
    expect(productAB1.moves(productAB1.start({ a: 7, b: 8 })).some((c) => last(c).rule === "mul.one")).toBe(false);
    expect(productAB1.moves(productAB1.start({ a: 7, b: 1 })).filter((c) => last(c).rule === "mul.one").length).toBe(10);
    const p = player(7, 1);
    p.pull("hc-d-a-0", 1);
    expect(last(p.P.s)).toMatchObject({ rule: "mul.one", inputs: [7, 1], result: 7 });
    expect(verdict(p.P.s)).toBe("right");
    p.answer("c-0");
    expect(productAB1.result(p.P.s)).toBe(7);
    const q = player(7, 1);
    q.pull("hc-d-a-0", 2);
    expect(last(q.P.s)).toMatchObject({ rule: "mul.one", inputs: [7, 1], result: 14 });
    expect(verdict(q.P.s)).toBe("wrong");
  });

  it("base steps: a fact or a zero is one drag the component works out; a 1 is never multiplied by a drop", () => {
    let p = player(7, 8);
    p.mul("f-a", "f-b");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [7, 8], result: 56 });
    p.answer(p.lastChip().id);
    expect(productAB1.result(p.P.s)).toBe(56);
    expect(p.P.drags).toBe(2);
    p = player(7, 0);
    p.mul("f-a", "f-b");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.zero", result: 0 });
    expect(bodyDrops(productAB1.start({ a: 7, b: 1 }), "f-a").every((c) => last(c).rule === "ans.state")).toBe(true);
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
