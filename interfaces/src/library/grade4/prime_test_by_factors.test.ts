import { describe, expect, it } from "vitest";
import { allMoves, callResult, draggedPiece, records } from "../framework";
import { LIBRARY } from "../index";
import { VERDICT, callDrop, primeTestByFactors, verdictDrops, type PrimeTestState } from "./prime_test_by_factors";
import { factors, takeDrops, type FactorsState } from "./factors";
import { bodyDrops, heightDrops, widthDrops, type PairsState } from "./factor_pairs";

const lib = (s: string) => LIBRARY.grade4[s];
type Own = Extract<PrimeTestState["steps"][number], { kind: "own" }>;
const lastOwn = (s: PrimeTestState) => s.steps[s.steps.length - 1] as Own;
const divisors = (n: number) => Array.from({ length: n }, (_, i) => i + 1).filter((d) => n % d === 0);
// ptf.verdict is not in the judge (the skill lists no own rules): right when the list is every factor of n once and
// the result is "prime" exactly when n has only 1 and itself.
const verdictRight = ([n, listed]: [number, number[]], result: string) => {
  const ds = divisors(n);
  const complete = listed.length === ds.length && ds.every((d) => listed.includes(d));
  return complete && result === (ds.length === 2 ? "prime" : "composite");
};

const inFac = (s: PrimeTestState, f: (p: FactorsState) => FactorsState): PrimeTestState => ({ ...s, calls: { ...s.calls, fac: f(s.calls.fac as FactorsState) } });
const inFp = (s: PrimeTestState, f: (p: PairsState) => PairsState): PrimeTestState =>
  inFac(s, (fs) => ({ ...fs, calls: { ...fs.calls, fp: f(fs.calls.fp as PairsState) } }));
const land = (p: PairsState): PairsState => ({ ...p, g: undefined });
/** The factors component's own drops, made inside this one: call factor_pairs, shelve a x b, carry tiles. */
const callFp = (s: PrimeTestState) => inFac(s, (f) => factors.moves(f).map((m) => m).find((m) => m.calls.fp)!);
const shelve = (s: PrimeTestState, a: number, b: number): PrimeTestState => {
  let r = s;
  if ((r.calls.fac.calls.fp as PairsState).a !== a) r = inFp(r, (p) => land(widthDrops(p).find((c) => c.a === a)!));
  r = inFp(r, (p) => land(heightDrops(p).find((c) => c.b === b)!));
  return inFp(r, (p) => land(bodyDrops(p).find((c) => c.pairs.length > p.pairs.length)!));
};
const take = (s: PrimeTestState, id: string) => inFac(s, (f) => takeDrops(f).find((c) => c.tile === id)!);
const ready = (n: number): PrimeTestState => callFp(callDrop(primeTestByFactors.start({ n }))[0]);

describe("prime_test_by_factors component", () => {
  it("is in the library; starts from the givens alone; the first drop calls factors unchanged", () => {
    expect(LIBRARY.grade4["prime_test_by_factors"]).toBe(primeTestByFactors);
    const s0 = primeTestByFactors.start({ n: 12 });
    expect(s0).toMatchObject({ n: 12, steps: [], calls: {} });
    expect(primeTestByFactors.result(s0)).toBeUndefined();
    expect(primeTestByFactors.moves(s0).length).toBe(1); // no bin to carry the card to before the list is begun
    const s1 = callDrop(s0)[0];
    expect(s1.steps).toEqual([{ kind: "call", skill: "factors", at: "fac", givens: { n: 12 } }]);
    expect(s1.calls.fac).toEqual(factors.start({ n: 12 }));
    expect(primeTestByFactors.dragged(s1)).toBe("ptf-card");
  });

  it("ptf.verdict on a prime: right and wrong are both carried out, and recorded", () => {
    let s = ready(7);
    s = shelve(s, 1, 7);
    s = take(take(s, "tile-0-0"), "tile-0-1");
    expect(callResult(s, factors, "fac")).toEqual([1, 7]);
    const [toComposite, toPrime] = [verdictDrops(s).find((c) => c.verdict === "composite")!, verdictDrops(s).find((c) => c.verdict === "prime")!];
    expect(lastOwn(toPrime)).toMatchObject({ rule: VERDICT, inputs: [7, [1, 7]], result: "prime" });
    expect(verdictRight(lastOwn(toPrime).inputs as never, lastOwn(toPrime).result as string)).toBe(true);
    expect(verdictRight(lastOwn(toComposite).inputs as never, lastOwn(toComposite).result as string)).toBe(false);
    expect(primeTestByFactors.result(toPrime)).toBe("prime");
    // the card can go to the other bin after: another record, the verdict as given
    const again = verdictDrops(toComposite).find((c) => c.verdict === "prime")!;
    expect(again.steps.filter((r) => r.kind === "own").length).toBe(2);
  });

  it("ptf.verdict on a composite, and from a short list: carried out as given, wrong as the judge says", () => {
    let s = ready(4);
    s = shelve(s, 1, 4);
    s = shelve(s, 2, 2);
    for (const id of ["tile-0-0", "tile-0-1", "tile-1-0"]) s = take(s, id);
    expect(callResult(s, factors, "fac")).toEqual([1, 4, 2]);
    const right = verdictDrops(s).find((c) => c.verdict === "composite")!;
    expect(verdictRight(lastOwn(right).inputs as never, "composite")).toBe(true);
    // a player who stops with [1, 4] has a short list: "prime" is wrong whatever the number, and it is carried out
    const short = take(shelve(ready(4), 1, 4), "tile-0-0");
    const early = verdictDrops(short).find((c) => c.verdict === "prime")!;
    expect(early.verdict).toBe("prime");
    expect(verdictRight(lastOwn(early).inputs as never, "prime")).toBe(false);
  });

  it("a whole session on 6: records of the three skills in order; moves are the union; dragged names the piece", () => {
    let s = ready(6);
    for (const [a, b] of [[1, 6], [2, 3]]) s = shelve(s, a, b);
    for (const id of ["tile-0-0", "tile-0-1", "tile-1-0", "tile-1-1"]) s = take(s, id);
    s = verdictDrops(s).find((c) => c.verdict === "composite")!;
    expect(primeTestByFactors.result(s)).toBe("composite");
    const chains = records(s).map((r) => r.chain.join(">") + ":" + r.record.kind);
    expect(chains[0]).toBe("prime_test_by_factors:call");
    expect(chains[1]).toBe("prime_test_by_factors>factors:call");
    expect(chains.filter((c) => c.startsWith("prime_test_by_factors>factors>factor_pairs")).length).toBe((s.calls.fac.calls.fp as PairsState).steps.length);
    expect(chains.filter((c) => c === "prime_test_by_factors:own").length).toBe(1);
    const mid = shelve(ready(6), 1, 6);
    const all = allMoves(primeTestByFactors, mid, lib);
    expect(all.length).toBe(primeTestByFactors.moves(mid).length + factors.moves(mid.calls.fac as FactorsState).length + inner(mid));
    for (const to of all) {
      const p = draggedPiece(primeTestByFactors, mid, to, lib)!;
      if (p.at.length === 0) expect(p.id).toBe("ptf-card");
      else if (p.at.length === 1) expect(["card", "tile-0-0", "tile-0-1"]).toContain(p.id);
      else expect(["edge-w", "edge-h", "rect"]).toContain(p.id);
    }
  });
});

/** how many moves the factor_pairs component has in `s` (the third level). */
function inner(s: PrimeTestState): number {
  return lib("factor_pairs").moves((s.calls.fac as FactorsState).calls.fp).length;
}
