import { describe, expect, it } from "vitest";
import { allMoves, callResult, draggedPiece, records } from "../framework";
import { LIBRARY } from "../index";
import { LIST, callDrop, factors, takeDrops, type FactorsState } from "./factors";
import { factorPairs, bodyDrops, heightDrops, widthDrops, type PairsState } from "./factor_pairs";

const lib = (s: string) => LIBRARY.grade4[s];
type Own = Extract<FactorsState["steps"][number], { kind: "own" }>;
const lastOwn = (s: FactorsState) => s.steps[s.steps.length - 1] as Own;
// fac.list is not in the judge (the skill lists no own rules): right when [a, b] is a pair of n, v is a side of it,
// and v is not listed yet.
const listRight = ([n, p, v, listed]: [number, [number, number], number, number[]]) => p[0] * p[1] === n && p.includes(v) && !listed.includes(v);

const inner = (s: FactorsState, f: (p: PairsState) => PairsState): FactorsState => ({ ...s, calls: { ...s.calls, fp: f(s.calls.fp as PairsState) } });
const land = (p: PairsState): PairsState => ({ ...p, g: undefined });
/** Make the pair a x b on the shelf, by the contained component's own drops. */
const shelve = (s: FactorsState, a: number, b: number): FactorsState => {
  let r = s;
  if ((r.calls.fp as PairsState).a !== a) r = inner(r, (p) => land(widthDrops(p).find((c) => c.a === a)!));
  r = inner(r, (p) => land(heightDrops(p).find((c) => c.b === b)!));
  return inner(r, (p) => land(bodyDrops(p).find((c) => (c.pairs.length > p.pairs.length))!));
};
const take = (s: FactorsState, id: string) => takeDrops(s).find((c) => c.tile === id)!;

describe("factors component", () => {
  it("is in the library; starts from the givens alone; the first drop calls factor_pairs unchanged", () => {
    expect(LIBRARY.grade4["factors"]).toBe(factors);
    const s0 = factors.start({ n: 16 });
    expect(s0).toMatchObject({ n: 16, taken: [], listed: [], steps: [], calls: {} });
    expect(factors.result(s0)).toBeUndefined();
    expect(factors.moves(s0).length).toBe(1);
    const s1 = callDrop(s0)[0];
    expect(s1.steps).toEqual([{ kind: "call", skill: "factor_pairs", at: "fp", givens: { n: 16 } }]);
    expect(s1.calls.fp).toEqual(factorPairs.start({ n: 16 }));
    expect(factors.dragged(s1)).toBe("card");
    expect(takeDrops(s1)).toEqual([]); // no pair on the shelf, no tile
  });

  it("fac.list: a tile goes to the tray as it is; right and wrong (a repeat) are both carried out", () => {
    let s = callDrop(factors.start({ n: 16 }))[0];
    s = shelve(s, 4, 4);
    expect(callResult(s, factorPairs, "fp")).toEqual([[4, 4]]);
    const t = takeDrops(s);
    expect(t.map((c) => c.tile)).toEqual(["tile-0-0", "tile-0-1"]); // a square shows two tiles
    const one = take(s, "tile-0-0");
    expect(lastOwn(one)).toMatchObject({ rule: LIST, inputs: [16, [4, 4], 4, []], result: [4] });
    expect(listRight(lastOwn(one).inputs as never)).toBe(true);
    const twice = take(one, "tile-0-1");
    expect(twice.listed).toEqual([4, 4]);
    expect(listRight(lastOwn(twice).inputs as never)).toBe(false);
    expect(takeDrops(twice)).toEqual([]);
    // a pair that is not the number: its tiles are listed as they are
    let w = callDrop(factors.start({ n: 16 }))[0];
    w = shelve(w, 3, 5);
    const bad = take(w, "tile-0-0");
    expect(bad.listed).toEqual([3]);
    expect(listRight(lastOwn(bad).inputs as never)).toBe(false);
  });

  it("a whole session on 12: every factor once, records of both skills in order", () => {
    let s = callDrop(factors.start({ n: 12 }))[0];
    for (const [a, b] of [[1, 12], [2, 6], [3, 4]]) s = shelve(s, a, b);
    for (const id of ["tile-0-0", "tile-0-1", "tile-1-0", "tile-1-1", "tile-2-0", "tile-2-1"]) s = take(s, id);
    expect(factors.result(s)).toEqual([1, 12, 2, 6, 3, 4]);
    expect([...(factors.result(s) as number[])].sort((x, y) => x - y)).toEqual([1, 2, 3, 4, 6, 12]);
    const chains = records(s).map((r) => r.chain.join(">") + ":" + r.record.kind);
    expect(chains[0]).toBe("factors:call");
    expect(chains.filter((c) => c.startsWith("factors>factor_pairs")).length).toBe(s.calls.fp.steps.length);
    expect(chains.filter((c) => c === "factors:own").length).toBe(6);
    expect(records(s).filter((r) => r.chain.length === 1 && r.record.kind === "own").every((r) => (r.record as Own).rule === LIST)).toBe(true);
  });

  it("moves are the union of the drops (its own and the contained component's), and dragged names the piece", () => {
    let s = callDrop(factors.start({ n: 12 }))[0];
    s = shelve(s, 1, 12);
    const m = allMoves(factors, s, lib);
    expect(m.length).toBe(factors.moves(s).length + factorPairs.moves(s.calls.fp as PairsState).length);
    expect(factors.moves(s).length).toBe(2);
    for (const to of m) {
      const p = draggedPiece(factors, s, to, lib)!;
      if (p.at.length === 0) expect(["card", "tile-0-0", "tile-0-1"]).toContain(p.id);
      else expect(["edge-w", "edge-h", "rect"]).toContain(p.id);
    }
  });
});
