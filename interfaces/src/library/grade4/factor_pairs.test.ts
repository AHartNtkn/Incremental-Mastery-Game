import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { allMoves, records } from "../framework";
import { LIBRARY } from "../index";
import { PAIR_OR_GO_ON, PARTNER, baseRows, bodyDrops, factorPairs, heightDrops, isBase, widthDrops, type PairsState } from "./factor_pairs";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "judge", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const land = (s: PairsState): PairsState => ({ ...s, g: undefined });
const wide = (s: PairsState, a: number) => land(widthDrops(s).find((c) => c.a === a)!);
const tall = (s: PairsState, b: number) => land(heightDrops(s).find((c) => c.b === b)!);
const carry = (s: PairsState, rule: "pair" | "go on") => land(bodyDrops(s).find((c) => last(c).result === rule)!);

// The skill's own rules are not in the judge (it knows the step library's rules; this skill's definition lists
// none), so the verdict of a record is what the rule above says, and the judge is asked where a rule of the
// library says the same thing (the fact quotient, for a base partner).
const partnerRight = (n: number, a: number, b: number) => a * b === n;

describe("factor_pairs component", () => {
  it("is in the library and starts from the givens alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s).toMatchObject({ n: 36, a: 1, b: 0, pairs: [], steps: [] });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("fac.partner, off the base: the player supplies the rows; right and wrong are both carried out", () => {
    const s0 = wide(factorPairs.start({ n: 36 }), 2);
    expect(s0.steps).toEqual([{ kind: "part", rule: PARTNER }]);
    expect(isBase(PARTNER, [36, 2])).toBe(false);
    expect(heightDrops(s0).length).toBeGreaterThan(18);
    const right = tall(s0, 18), wrong = tall(s0, 17);
    expect(last(right)).toMatchObject({ rule: PARTNER, inputs: [36, 2], result: 18 });
    expect(partnerRight(36, 2, 18)).toBe(true);
    expect(last(wrong)).toMatchObject({ result: 17 });
    expect(wrong.b).toBe(17);
    expect(partnerRight(36, 2, 17)).toBe(false);
    // a width over 9 is never base
    expect(isBase(PARTNER, [96, 12])).toBe(false);
  });

  it("fac.partner, on the base: the component gives the rows wherever the edge is let go", () => {
    const s0 = wide(factorPairs.start({ n: 36 }), 4);
    expect(isBase(PARTNER, [36, 4])).toBe(true);
    const d = heightDrops(s0);
    expect(d.length).toBe(1);
    expect(last(d[0])).toMatchObject({ inputs: [36, 4], result: 9 });
    expect(judge("div.fact", [36, 4], last(d[0]).result)).toBe("right");
    // a width that does not divide: the most rows that fit, so the rectangle is not the number
    const s1 = wide(factorPairs.start({ n: 36 }), 5);
    expect(heightDrops(s1).map((c) => c.b)).toEqual([baseRows(36, 5)]);
    expect(isBase(PARTNER, [36, 5])).toBe(true);
    expect(isBase(PARTNER, [36, 3])).toBe(false); // 12 rows is not a fact
  });

  it("fac.pair_or_go_on: the shelf and the bin take any rectangle, as it is", () => {
    let s = wide(factorPairs.start({ n: 36 }), 6);
    s = tall(s, 6);
    const pair = carry(s, "pair"), go = carry(s, "go on");
    expect(last(pair)).toMatchObject({ rule: PAIR_OR_GO_ON, inputs: [36, 6, 6], result: "pair" });
    expect(pair.pairs).toEqual([[6, 6]]);
    expect(pair.b).toBe(0);
    expect(go.pairs).toEqual([]);
    // a rectangle that is not the number is listed as it is
    const bad = carry(tall(wide(factorPairs.start({ n: 36 }), 5), 7), "pair");
    expect(bad.pairs).toEqual([[5, 7]]);
    expect(5 * 7 === 36).toBe(false);
    // no rectangle, nothing to carry
    expect(bodyDrops(factorPairs.start({ n: 36 }))).toEqual([]);
  });

  it("a whole session on 12 gives the shelf the pairs, and its records are all there", () => {
    let s = factorPairs.start({ n: 12 }) as PairsState;
    for (const [a, b] of [[1, 12], [2, 6], [3, 4]]) {
      if (a !== s.a) s = wide(s, a);
      s = tall(s, b); s = carry(s, "pair");
    }
    expect(factorPairs.result(s)).toEqual([[1, 12], [2, 6], [3, 4]]);
    expect(records(s).filter((r) => r.record.kind === "own").length).toBe(6);
    expect(s.steps.filter((r) => r.kind === "part").length).toBe(2); // the width starts at 1, so no pull for the first
  });

  it("moves are the union of the drops, and dragged names the piece", () => {
    let s = wide(factorPairs.start({ n: 12 }), 3);
    s = tall(s, 4);
    const m = factorPairs.moves(s);
    expect(m.length).toBe(widthDrops(s).length + heightDrops(s).length + 2);
    expect(allMoves(factorPairs, s, () => undefined).length).toBe(m.length);
    const ids = new Set(m.map((t) => factorPairs.dragged(t)));
    expect([...ids].sort()).toEqual(["edge-h", "edge-w", "rect"]);
  });
});

describe("factor_pairs shelf", () => {
  it("never runs out: twelve rectangles all go on the shelf, each within it", () => {
    let s = factorPairs.start({ n: 12 });
    for (let i = 0; i < 12; i++) {
      s = { ...heightDrops(s)[0], g: undefined };
      const to = bodyDrops(s).find((c) => c.pairs.length > s.pairs.length)!;
      expect(to.g!.y).toBeLessThan(120 + 34 + 5 * 64);
      s = { ...to, g: undefined };
    }
    expect(s.pairs.length).toBe(12);
    expect(factorPairs.resultPieces!(s).length).toBe(24);
  });
});
