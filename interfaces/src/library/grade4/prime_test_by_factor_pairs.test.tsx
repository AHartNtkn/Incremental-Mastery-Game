import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { allMoves, begin, call, callResult, drawCall, type ComponentDef, type ComponentState, draggedPiece, records } from "../framework";
import { LIBRARY } from "../index";
import { VERDICT, primeTestByFactorPairs, verdictDrops, type PrimeTestPairsState } from "./prime_test_by_factor_pairs";
import { bodyDrops, heightDrops, widthDrops, type PairsState } from "./factor_pairs";

const lib = (s: string) => LIBRARY.grade4[s];
type Own = Extract<PrimeTestPairsState["steps"][number], { kind: "own" }>;
const lastOwn = (s: PrimeTestPairsState) => s.steps[s.steps.length - 1] as Own;
const divisors = (n: number) => Array.from({ length: n }, (_, i) => i + 1).filter((d) => n % d === 0);
// ptfp.verdict is not in the judge (the skill lists no own rules): right when the list is every factor pair of n once
// and the result is "prime" exactly when the only pair is 1 x n.
const verdictRight = ([n, listed]: [number, [number, number][]], result: string) => {
  const want = divisors(n).filter((a) => a * a <= n);
  const complete = listed.length === want.length && listed.every(([a, b]) => a * b === n) && want.every((a) => listed.some(([x, y]) => x === a || y === a));
  return complete && result === (want.length === 1 ? "prime" : "composite");
};

const inFp = (s: PrimeTestPairsState, f: (p: PairsState) => PairsState): PrimeTestPairsState => ({ ...s, calls: { ...s.calls, fp: f(s.calls.fp as PairsState) } });
const land = (p: PairsState): PairsState => ({ ...p, g: undefined });
/** factor_pairs' own drops, made inside this component: pull the width, the height, carry to the shelf. */
const shelve = (s: PrimeTestPairsState, a: number, b: number): PrimeTestPairsState => {
  let r = s;
  if ((r.calls.fp as PairsState).a !== a) r = inFp(r, (p) => land(widthDrops(p).find((c) => c.a === a)!));
  r = inFp(r, (p) => land(heightDrops(p).find((c) => c.b === b)!));
  return inFp(r, (p) => land(bodyDrops(p).find((c) => c.pairs.length > p.pairs.length)!));
};
const ready = (n: number): PrimeTestPairsState => primeTestByFactorPairs.start({ n });
const to = (s: PrimeTestPairsState, v: string) => verdictDrops(s).find((c) => c.verdict === v)!;

describe("prime_test_by_factor_pairs component", () => {
  it("is in the library; starts with factor_pairs called unchanged, the number shown once, here", () => {
    expect(LIBRARY.grade4["prime_test_by_factor_pairs"]).toBe(primeTestByFactorPairs);
    const s = ready(12);
    expect(primeTestByFactorPairs.result(s)).toBeUndefined();
    expect(s.steps).toEqual([{ kind: "call", skill: "factor_pairs", at: "fp", givens: { n: 12 } }]);
    expect(s.calls.fp.shown).toEqual(["n"]);
    expect(primeTestByFactorPairs.moves(s).length).toBe(2);
  });

  it("verdict on a prime: right and wrong are both carried out and recorded", () => {
    const s = shelve(ready(7), 1, 7);
    expect(callResult(s, LIBRARY.grade4.factor_pairs, "fp")).toEqual([[1, 7]]);
    const right = to(s, "prime"), wrong = to(s, "composite");
    expect(lastOwn(right)).toMatchObject({ rule: VERDICT, inputs: [7, [[1, 7]]], result: "prime" });
    expect(verdictRight(lastOwn(right).inputs as never, "prime")).toBe(true);
    expect(verdictRight(lastOwn(wrong).inputs as never, "composite")).toBe(false);
    expect(primeTestByFactorPairs.result(right)).toBe("prime");
    expect(primeTestByFactorPairs.resultPieces!(right)).toEqual([{ id: "card", value: 7 }]);
    expect(to(wrong, "prime").steps.filter((r) => r.kind === "own").length).toBe(2); // carried again: another record
  });

  it("verdict on a composite, and from a short list, as the judge says", () => {
    let s = shelve(ready(12), 1, 12);
    s = shelve(s, 2, 6);
    s = shelve(s, 3, 4);
    expect(verdictRight(lastOwn(to(s, "composite")).inputs as never, "composite")).toBe(true);
    expect(verdictRight(lastOwn(to(s, "prime")).inputs as never, "prime")).toBe(false);
    // a square counts once: 9 has 1 x 9 and 3 x 3
    const sq = shelve(shelve(ready(9), 1, 9), 3, 3);
    expect(verdictRight(lastOwn(to(sq, "composite")).inputs as never, "composite")).toBe(true);
    // a short list (only 1 x 12): "prime" is wrong; so is "composite" (the list is incomplete); both are carried out
    const short = shelve(ready(12), 1, 12);
    expect(verdictRight(lastOwn(to(short, "composite")).inputs as never, "composite")).toBe(false);
    expect(to(short, "prime").verdict).toBe("prime");
  });

  it("a whole session: records of both skills in order; moves are the union; dragged names the piece", () => {
    let s = ready(6);
    s = shelve(shelve(s, 1, 6), 2, 3);
    s = to(s, "composite");
    expect(primeTestByFactorPairs.result(s)).toBe("composite");
    const chains = records(s).map((r) => r.chain.join(">") + ":" + r.record.kind);
    expect(chains[0]).toBe("prime_test_by_factor_pairs:call");
    expect(chains.filter((c) => c === "prime_test_by_factor_pairs>factor_pairs:own").length).toBeGreaterThan(0);
    expect(chains.filter((c) => c === "prime_test_by_factor_pairs:own").length).toBe(1);
    const mid = shelve(ready(6), 1, 6);
    const all = allMoves(primeTestByFactorPairs, mid, lib);
    expect(all.length).toBe(primeTestByFactorPairs.moves(mid).length + lib("factor_pairs").moves(mid.calls.fp).length);
    for (const t of all) {
      const p = draggedPiece(primeTestByFactorPairs, mid, t, lib)!;
      if (p.at.length === 0) expect(p.id).toBe("card");
      else expect(["edge-w", "edge-h", "rect"]).toContain(p.id);
    }
  });
});

// Started the way a caller starts it: `call(..., shown)` from a minimal caller state that shows the number itself.
type CallerState = ComponentState & { n: number };
const caller: ComponentDef<CallerState> = {
  skill: "caller",
  start: (g) => call(begin("caller", { n: g.n as number }), primeTestByFactorPairs, "ptfp", { n: g.n }, {}, ["n"]),
  draggable: (props) => <g id="caller">{drawCall(props, primeTestByFactorPairs, "ptfp", { frame: { x: 0, y: 0, k: 0.6 } })}</g>,
  result: (s) => callResult(s, primeTestByFactorPairs, "ptfp"),
  moves: () => [],
  dragged: () => "caller",
};

describe("prime_test_by_factor_pairs inside a caller", () => {
  it("started by call(..., shown): the number draws once (the card), factor_pairs' own copy hidden", () => {
    const s = caller.start({ n: 12 }) as CallerState;
    expect(s.calls.ptfp.shown).toEqual(["n"]);
    expect(s.calls.ptfp.calls.fp.shown).toEqual(["n"]);
    expect(s.calls.ptfp.calls.fp).toEqual({ ...LIBRARY.grade4.factor_pairs.start({ n: 12 }), shown: ["n"] });
    const html = renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: caller.draggable, initialState: caller.start({ n: 12 }), width: 900, height: 500, onDropState: () => {} } as never));
    expect(html).toContain('id="ptfp.card"');
    expect(html).toContain('id="ptfp.fp.edge-w"');
    expect(html).not.toContain('id="ptfp.fp.number"');
    expect(html.match(/>12</g)?.length).toBe(1);
    // the caller sees the result once the card is in a bin
    expect(caller.result(s)).toBeUndefined();
    const done = allMoves(caller, s, lib).find((t) => (t.calls.ptfp as PrimeTestPairsState).verdict === "composite")!;
    expect(caller.result(done as CallerState)).toBe("composite");
    expect(records(done).map((r) => r.chain.join(">") + ":" + r.record.kind)).toEqual(["caller:call", "caller>prime_test_by_factor_pairs:call", "caller>prime_test_by_factor_pairs:own"]);
  });
});
