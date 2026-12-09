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

/** A driver that makes one drag per call and counts them. */
function player(a: number, b: number) {
  const P = { s: productAB1.start({ a, b }) as ProductState, drags: 0 };
  const drag = (cands: ProductState[], pick: (c: ProductState) => boolean) => {
    const c = cands.filter(pick);
    expect(c.length, "one drop").toBeGreaterThan(0);
    P.s = land(c[0]); P.drags++;
  };
  const body = (id: string, pick: (c: ProductState) => boolean) => drag(bodyDrops(P.s, id), pick);
  const split = (row: "a" | "b") => body(`f-${row}`, (c) => last(c).rule === "pv.split");
  const at = (id: string) => tilePoint(P.s, id);
  const mul = (x: string, y: string) => body(x, (c) => last(c).rule.startsWith("mul.") && c.g!.x === at(y).x && c.g!.y === at(y).y);
  const term = (id: string) => body(id, (c) => last(c).rule === "pv.term");
  const termOn = (chip: string, tile: string) => body(chip, (c) => last(c).rule === "pv.term" && c.g!.x === at(tile).x && c.g!.y === at(tile).y);
  const pull = (id: string, n: number) => drag(pullDrops(P.s, id), (c) => (last(c).result as number) === (last(c).inputs[0] as number) * 10 ** n);
  const answer = (id: string) => body(id, (c) => last(c).rule === "ans.state");
  const lastChip = () => P.s.work[P.s.work.length - 1];
  return { P, split, mul, term, termOn, pull, answer, lastChip };
}
/** Where a chart digit or a one-digit factor sits (what the drop's ghost is compared with). */
function tilePoint(s: ProductState, id: string) {
  const m = /^d-([ab])-(\d+)$/.exec(id);
  if (!m) { const y = id === "f-a" ? 76 : 134; return { x: 40 + 17, y: y + 24 }; }
  const k = Number(m[2]);
  return { x: 330 + (s.K - 1 - k) * 56 + 28, y: (m[1] === "a" ? 76 : 134) + 24 };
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

  it("pv.times_pow10: the player supplies which factor is the number and how many zeros; the zeros follow", () => {
    // 12 x 100: pull two zeros out of 12
    let p = player(12, 100);
    p.pull("f-a", 2);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.times_pow10", inputs: [12, 100], result: 1200 });
    expect(judge("pv.times_pow10", [12, 100], 1200)).toBe("right");
    expect(p.P.s.fac[0]).toMatchObject({ digits: "12", zeros: 2 });
    p.answer("f-a");
    expect(productAB1.result(p.P.s)).toBe(1200);
    expect(p.P.drags).toBe(2);
    // the zeros wrong: one zero too many is carried out as given
    p = player(12, 100);
    p.pull("f-a", 3);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.times_pow10", inputs: [12, 100], result: 12000 });
    expect(judge("pv.times_pow10", [12, 100], 12000)).toBe("wrong");
    // the number wrong: the power was taken as the number
    p = player(12, 100);
    p.pull("f-b", 1);
    expect(last(p.P.s)).toMatchObject({ inputs: [100, 12], result: 1000 });
    expect(judge("pv.times_pow10", [100, 12], 1000)).toBe("out");
    // every pull length is one drop
    expect(pullDrops(productAB1.start({ a: 12, b: 100 }), "f-a").length).toBe(5);
  });

  it("pv.place_product: the piece and how many zeros are the player's; the terms are the two latest", () => {
    const p = player(40, 30);
    p.split("a"); p.split("b");
    p.mul("d-a-1", "d-b-1");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [4, 3], result: 12 });
    expect(canPlace(p.P.s, "c-0")).toBe(false); // no terms yet
    p.term("d-a-1"); p.term("d-b-1");
    expect(p.P.s.work.map((c) => [c.digits, c.zeros])).toEqual([["12", 0], ["4", 1], ["3", 1]]);
    expect(canPlace(p.P.s, "c-0")).toBe(true);
    // wrong: one zero short
    const q = { ...p.P.s };
    const wrong = land(pullDrops(q, "c-0").find((c) => last(c).result === 120)!);
    expect(last(wrong)).toMatchObject({ rule: "pv.place_product", inputs: [12, 40, 30], result: 120 });
    expect(judge("pv.place_product", [12, 40, 30], 120)).toBe("wrong");
    expect(wrong.work[0]).toMatchObject({ digits: "12", zeros: 1, pulled: true });
    // right
    p.pull("c-0", 2);
    expect(last(p.P.s)).toMatchObject({ rule: "pv.place_product", inputs: [12, 40, 30], result: 1200 });
    expect(judge("pv.place_product", [12, 40, 30], 1200)).toBe("right");
    // terms that do not go with the product are carried out and judged out
    expect(judge("pv.place_product", [12, 40, 5], 600)).toBe("out");
    p.answer("c-0");
    expect(productAB1.result(p.P.s)).toBe(1200);
    expect(p.P.drags).toBe(7);
    const rules = records(p.P.s).map((r) => (r.record as Own).rule);
    expect(rules).toEqual(["pv.split", "pv.split", "mul.fact", "pv.term", "pv.term", "pv.place_product", "ans.state"]);
  });

  it("base steps: a fact, a zero, a digit at its place; the component works the results out", () => {
    // 7 x 8: one drag onto the other, then the answer
    let p = player(7, 8);
    p.mul("f-a", "f-b");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [7, 8], result: 56 });
    p.answer(p.lastChip().id);
    expect(productAB1.result(p.P.s)).toBe(56);
    expect(p.P.drags).toBe(2);
    p = player(7, 0);
    p.mul("f-a", "f-b");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.zero", result: 0 });
    // 300 x 4: split, 3 x 4, that at the hundreds
    p = player(300, 4);
    p.split("a");
    p.mul("d-a-2", "f-b");
    expect(last(p.P.s)).toMatchObject({ rule: "mul.fact", inputs: [3, 4], result: 12 });
    p.termOn(p.lastChip().id, "d-a-2");
    expect(last(p.P.s)).toMatchObject({ rule: "pv.term", inputs: [12, 2], result: 1200 });
    p.answer(p.lastChip().id);
    expect(productAB1.result(p.P.s)).toBe(1200);
    expect(p.P.drags).toBe(4);
    // the same on a place the player picked wrongly shows its own result
    p = player(300, 4);
    p.split("a"); p.mul("d-a-2", "f-b");
    p.termOn(p.lastChip().id, "d-a-1");
    expect(last(p.P.s)).toMatchObject({ rule: "pv.term", inputs: [12, 1], result: 120 });
  });

  it("works on any values and records every drop", () => {
    for (const [a, b] of [[23, 40], [58, 13], [406, 7], [0, 5], [1000, 6]]) {
      const s = productAB1.start({ a, b });
      expect(s.K).toBeGreaterThanOrEqual(4);
      expect(bodyDrops(s, "f-a").every((c) => c.steps.length === 1)).toBe(true);
      expect(pullDrops(s, "f-b").every((c) => c.steps.length === 1)).toBe(true);
    }
  });
});
