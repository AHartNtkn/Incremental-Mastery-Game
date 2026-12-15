import { describe, expect, it } from "vitest";
import { allMoves, draggedPiece, records } from "../framework";
import { LIBRARY } from "../index";
import { COLLECT, callDrop, collectDrops, primesAmong, type PrimesAmongState } from "./primes_among";
import { verdictDrops, type PrimeTestPairsState } from "./prime_test_by_factor_pairs";

const lib = (s: string) => LIBRARY.grade4[s];
const isPrime = (n: number) => n > 1 && Array.from({ length: n }, (_, i) => i + 1).filter((d) => n % d === 0).length === 2;
type Own = Extract<PrimesAmongState["steps"][number], { kind: "own" }>;
const lastOwn = (s: PrimesAmongState) => s.steps[s.steps.length - 1] as Own;
// pa.collect is not in the judge (the skill lists no own rules): right when the result is "primes" exactly when n is prime.
const collectRight = ([n]: [number, string | null], result: string) => (result === "primes") === isPrime(n);

const ready = (ns: number[]) => primesAmong.start({ ns });
const inTest = (s: PrimesAmongState, i: number, f: (p: PrimeTestPairsState) => PrimeTestPairsState): PrimesAmongState => ({ ...s, calls: { ...s.calls, [`t${i}`]: f(s.calls[`t${i}`] as PrimeTestPairsState) } });
const verdict = (s: PrimesAmongState, i: number, v: string) => inTest(s, i, (p) => verdictDrops(p).find((c) => c.verdict === v)!);
const to = (s: PrimesAmongState, i: number, tray: string) => collectDrops(s, i).find((c) => lastOwn(c).result === tray)!;

describe("primes_among component", () => {
  it("is in the library; starts with nothing called, no result; each number's card can be carried to the bench", () => {
    expect(LIBRARY.grade4["primes_among"]).toBe(primesAmong);
    const s = ready([9, 13, 7]);
    expect(s.steps).toEqual([]);
    expect(primesAmong.result(s)).toBeUndefined();
    expect(primesAmong.moves(s).length).toBe(3);
  });

  it("calls prime_test_by_factor_pairs on the number, the number shown once (the contained card)", () => {
    const s = callDrop(ready([9, 13]), 1);
    expect(s.steps).toEqual([{ kind: "call", skill: "prime_test_by_factor_pairs", at: "t1", givens: { n: 13 } }]);
    expect(s.calls.t1.shown).toEqual(["n"]);
    expect(() => callDrop(s, 1)).toThrow();
    expect(primesAmong.dragged(s)).toBe("t1.card");
  });

  it("collect, right and wrong, both carried out and recorded", () => {
    let s = callDrop(ready([13, 15]), 0);
    s = verdict(inTest(s, 0, (p) => ({ ...p, calls: { fp: { ...(p.calls.fp as object), pairs: [[1, 13]] } as never } })), 0, "prime");
    const right = to(s, 0, "primes"), wrong = to(s, 0, "not primes");
    expect(lastOwn(right)).toMatchObject({ rule: COLLECT, inputs: [13, "prime"], result: "primes" });
    expect(collectRight(lastOwn(right).inputs as never, "primes")).toBe(true);
    expect(collectRight(lastOwn(wrong).inputs as never, "not primes")).toBe(false);
    expect(primesAmong.result(right)).toEqual([13]);
    expect(primesAmong.result(wrong)).toEqual([]);
    expect(primesAmong.resultPieces!(right)).toEqual([{ id: "t0.card", value: 13 }]);
    // a card in a tray goes to the other tray only; the move is carried out again
    expect(collectDrops(right, 0).map((c) => lastOwn(c).result)).toEqual(["not primes"]);
    expect(primesAmong.result(to(right, 0, "not primes"))).toEqual([]);
  });

  it("a card carried before its test has a verdict is carried out as given", () => {
    const s = to(callDrop(ready([7]), 0), 0, "primes");
    expect(lastOwn(s).inputs).toEqual([7, null]);
    expect(collectRight(lastOwn(s).inputs as never, "primes")).toBe(true);
  });

  it("a whole session: records of all three levels in order; moves and dragged agree", () => {
    let s = ready([6, 7]);
    s = callDrop(s, 0);
    s = verdict(s, 0, "composite");
    s = to(s, 0, "not primes");
    s = callDrop(s, 1); // the next test; 6 is in its tray
    s = to(s, 1, "primes");
    expect(primesAmong.result(s)).toEqual([7]);
    const chains = records(s).map((r) => r.chain.join(">") + ":" + r.record.kind);
    expect(chains[0]).toBe("primes_among:call");
    expect(chains).toContain("primes_among>prime_test_by_factor_pairs:own");
    expect(chains.filter((c) => c === "primes_among:own").length).toBe(2);
    const mid = callDrop(callDrop(ready([6, 7, 9]), 0), 2);
    const all = allMoves(primesAmong, mid, lib);
    expect(all.length).toBe(primesAmong.moves(mid).length + 2 * lib("prime_test_by_factor_pairs").moves(mid.calls.t0).length + lib("factor_pairs").moves((mid.calls.t0 as PrimeTestPairsState).calls.fp).length + lib("factor_pairs").moves((mid.calls.t2 as PrimeTestPairsState).calls.fp).length);
    for (const t of all) {
      const p = draggedPiece(primesAmong, mid, t, lib)!;
      if (p.at.length === 0) expect(p.id).toMatch(/^t\d\.card$/);
    }
    // a repeated number is listed once
    const dup = to(to(callDrop(callDrop(ready([7, 7]), 0), 1), 0, "primes"), 1, "primes");
    expect(primesAmong.result(dup)).toEqual([7]);
  });
});
