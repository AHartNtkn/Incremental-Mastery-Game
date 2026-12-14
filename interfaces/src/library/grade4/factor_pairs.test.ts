import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { factorPairs, isBase, maxRows, rowsOf, type PairsState } from "./factor_pairs";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/component_brief.py", "grade4", "judge", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();

// The skill's definition lists no own steps, so the judge has no rule for fp.rows or fp.keep. Their meaning is
// stated here (see the component's header); where a step is the base's, the registered rules are the cross-check.
const rowsRight = (n: number, a: number, q: number) => a * q <= n && n < a * (q + 1);
const keepRight = (n: number, a: number, q: number) => a * q === n;

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const last = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const drop = (s: PairsState, pick: (c: PairsState) => boolean): PairsState => {
  const c = factorPairs.moves(s).filter(pick);
  expect(c.length, "one drop").toBeGreaterThan(0);
  return c[0];
};
const tab = (s: PairsState, a: number) => drop(s, (c) => c.a === a && c.steps.length === s.steps.length + 1 && c.steps[c.steps.length - 1].kind === "part");
const pull = (s: PairsState, q: number) => drop(s, (c) => c.q === q && last(c)?.rule === "fp.rows" && last(c).kind === "own" && c.steps.length === s.steps.length + 1);
const keep = (s: PairsState) => drop(s, (c) => last(c)?.kind === "own" && last(c).rule === "fp.keep");

describe("factor_pairs component", () => {
  it("is in the library and starts from the number alone", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(factorPairs);
    const s = factorPairs.start({ n: 36 });
    expect(s).toMatchObject({ n: 36, shelf: [], steps: [] });
    expect(factorPairs.result(s)).toBeUndefined();
  });

  it("fp.rows: the tab only chooses the row length; the player supplies the rows", () => {
    let s = tab(factorPairs.start({ n: 36 }), 5);
    expect(s.steps).toEqual([{ kind: "part", rule: "fp.rows" }]);
    expect(factorPairs.dragged(s)).toBe("tab");
    // not a divisor, not base: every row count 1..max is offered, right or wrong
    const offered = factorPairs.moves(s).filter((c) => last(c).kind === "own").map((c) => c.q);
    expect(offered).toEqual(Array.from({ length: maxRows(36, 5) }, (_, i) => i + 1));
    const right = pull(s, 7), wrong = pull(s, 6);
    expect(last(right)).toMatchObject({ rule: "fp.rows", inputs: [36, 5], result: 7 });
    expect(rowsRight(36, 5, 7)).toBe(true);
    expect(last(wrong)).toMatchObject({ result: 6 });
    expect(rowsRight(36, 5, 6)).toBe(false);
    expect(factorPairs.dragged(right)).toBe("handle");
    // a factor larger than the facts: the player's too
    s = tab(factorPairs.start({ n: 36 }), 3);
    expect(isBase("fp.rows", [36, 3], 12)).toBe(false);
    expect(factorPairs.moves(s).filter((c) => last(c).kind === "own").length).toBe(maxRows(36, 3));
    expect(rowsRight(36, 3, 12)).toBe(true);
    expect(rowsRight(36, 3, 11)).toBe(false);
  });

  it("fp.rows on a base value: the component carries out the one result, wherever the handle ends", () => {
    const s = tab(factorPairs.start({ n: 36 }), 4);
    const own = factorPairs.moves(s).filter((c) => last(c).kind === "own");
    expect(own.length).toBe(1);
    expect(last(own[0])).toMatchObject({ inputs: [36, 4], result: 9 });
    expect(isBase("fp.rows", [36, 4], 9)).toBe(true);
    expect(judge("div.fact", [36, 4], 9)).toBe("right"); // the base rule agrees
    expect(isBase("fp.rows", [36, 4], 8)).toBe(false);
    expect(isBase("fp.rows", [40, 4], 10)).toBe(false); // quotient past 9
    expect(isBase("fp.rows", [36, 12], 3)).toBe(false); // divisor past 9
    expect(isBase("fp.rows", [37, 4], 9)).toBe(false); // not even
    expect(rowsOf(37, 4)).toBe(9);
  });

  it("fp.keep: the player decides what is a pair; a wrong block is kept as it stands", () => {
    let s = pull(tab(factorPairs.start({ n: 36 }), 5), 6); // 5 x 6 does not use 36 tiles
    s = keep(s);
    expect(last(s)).toMatchObject({ rule: "fp.keep", inputs: [36, 5, 6], result: [5, 6] });
    expect(keepRight(36, 5, 6)).toBe(false);
    expect(judge("mul.fact", [5, 6], 36)).toBe("wrong");
    expect(factorPairs.dragged(s)).toBe("block");
    expect(s.a).toBeUndefined();
    let t = keep(pull(tab(factorPairs.start({ n: 36 }), 9), 4));
    expect(last(t)).toMatchObject({ inputs: [36, 9, 4], result: [4, 9] });
    expect(keepRight(36, 9, 4)).toBe(true);
    expect(judge("mul.fact", [9, 4], 36)).toBe("right");
    expect(factorPairs.result(t)).toEqual([[4, 9]]);
    t = keep(pull(tab(t, 4), 9)); // the same pair again, turned: kept as asked
    expect(factorPairs.result(t)).toEqual([[4, 9], [4, 9]]);
  });

  it("finds all the pairs of 12 in drags, and records each drop", () => {
    let s = factorPairs.start({ n: 12 });
    let drags = 0;
    for (const [a, q] of [[1, 12], [2, 6], [3, 4]]) {
      s = keep(pull(tab(s, a), q));
      drags += 3;
    }
    expect(factorPairs.result(s)).toEqual([[1, 12], [2, 6], [3, 4]]);
    expect(s.steps.length).toBe(drags);
    expect(records(s).map((r) => r.record.kind)).toEqual(["part", "own", "own", "part", "own", "own", "part", "own", "own"]);
    for (const r of s.steps) if (r.kind === "own") expect(r.rule === "fp.rows" ? rowsRight(12, r.inputs[1] as number, r.result as number) : keepRight(12, r.inputs[1] as number, r.inputs[2] as number)).toBe(true);
  });

  it("works on any number; every move is one drop with one record, and dragged names a drawn piece", () => {
    for (const n of [1, 2, 7, 36, 96, 100, 144]) {
      let s = factorPairs.start({ n });
      for (const step of [(x: PairsState) => tab(x, Math.min(3, n)), (x: PairsState) => pull(x, 1), keep]) {
        const ms = factorPairs.moves(s);
        expect(ms.length).toBeGreaterThan(0);
        for (const m of ms) {
          expect(m.steps.length).toBe(s.steps.length + 1);
          expect(["tab", "handle", "block"]).toContain(factorPairs.dragged(m));
        }
        s = step(s);
      }
      expect(s.shelf.length).toBe(1);
    }
  });
});
