import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { allMoves, callResult, draggedPiece, records } from "../framework";
import { LIBRARY } from "../index";
import { factorPairs, bodyDrops, heightDrops, widthDrops, type PairsState } from "./factor_pairs";
import { VERDICT, primeTestByFactorPairs as def, verdictDrops, type PrimeTestPairsState } from "./prime_test_by_factor_pairs";

const lib = (s: string) => LIBRARY.grade4[s];
// The judge has no rule for this skill's own step (it prints None), so a verdict is right by the rule in the
// component's header: the shelf holds every pair, and "prime" exactly when that is the one pair 1 x n.
const allPairs = (n: number) => { const o: number[][] = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) o.push([a, n / a]); return o; };
const rightVerdict = (n: number, shelf: number[][]) => (shelf.length === allPairs(n).length && shelf.every(([a, b]) => a * b === n) ? (shelf.length === 1 ? "prime" : "composite") : undefined);

const inFp = (s: PrimeTestPairsState, f: (c: PairsState) => PairsState): PrimeTestPairsState => ({ ...s, calls: { ...s.calls, fp: f(s.calls.fp as PairsState) } });
/** One pair listed in the contained component, by its own drops. */
const list = (s: PrimeTestPairsState, a: number, b: number) => inFp(s, (c) => {
  if (c.a !== a) c = { ...widthDrops(c).find((t) => t.a === a)!, g: undefined };
  c = { ...heightDrops(c).find((t) => t.b === b)!, g: undefined };
  return { ...bodyDrops(c).find((t) => t.pairs.length > c.pairs.length)!, g: undefined };
});
const carry = (s: PrimeTestPairsState, v: string) => verdictDrops(s).find((t) => t.verdict === v)!;
type Own = Extract<PrimeTestPairsState["steps"][number], { kind: "own" }>;
const lastOwn = (s: PrimeTestPairsState) => s.steps[s.steps.length - 1] as Own;

describe("prime_test_by_factor_pairs component", () => {
  it("is in the library; starts from the givens alone with factor_pairs called, nothing listed, no result", () => {
    expect(LIBRARY.grade4["prime_test_by_factor_pairs"]).toBe(def);
    const s = def.start({ n: 12 });
    expect(s.n).toBe(12);
    expect(s.steps).toEqual([{ kind: "call", skill: "factor_pairs", at: "fp", givens: { n: 12 } }]);
    expect(s.calls.fp).toEqual({ ...factorPairs.start({ n: 12 }), shown: ["n"] }); // its number is this card
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
  });

  it("ptfp.verdict: right and wrong are both carried out, with the shelf as inputs", () => {
    let s = def.start({ n: 12 });
    for (const [a, b] of [[1, 12], [2, 6], [3, 4]]) s = list(s, a, b);
    expect(callResult(s, factorPairs, "fp")).toEqual(allPairs(12));
    const right = carry(s, "composite"), wrong = carry(s, "prime");
    expect(lastOwn(right)).toMatchObject({ rule: VERDICT, inputs: [12, allPairs(12)], result: "composite" });
    expect(rightVerdict(12, allPairs(12))).toBe("composite");
    expect(lastOwn(wrong).result).toBe("prime");
    expect(def.result(wrong)).toBe("prime");
    // carried again, the other verdict, as it is
    expect(def.result(carry(wrong, "composite"))).toBe("composite");
    // a prime: the one pair
    let p = list(def.start({ n: 7 }), 1, 7);
    expect(rightVerdict(7, (callResult(p, factorPairs, "fp") as number[][]))).toBe("prime");
    expect(def.result(carry(p, "prime"))).toBe("prime");
  });

  it("a verdict is never blocked: before any pair, or on a short list, it is carried out and recorded", () => {
    const s = def.start({ n: 12 });
    expect(lastOwn(carry(s, "prime"))).toMatchObject({ inputs: [12, []], result: "prime" });
    const short = list(s, 1, 12);
    expect(rightVerdict(12, callResult(short, factorPairs, "fp") as number[][])).toBeUndefined();
    expect(lastOwn(carry(short, "prime")).inputs).toEqual([12, [[1, 12]]]);
  });

  it("records: the start's call, the contained component's own drops, then the verdict, in that chain", () => {
    let s = list(def.start({ n: 6 }), 1, 6);
    s = carry(s, "composite");
    const r = records(s);
    expect(r[0].record.kind).toBe("call");
    expect(r.filter((x) => x.chain.length === 2).every((x) => x.chain.join(">") === "prime_test_by_factor_pairs>factor_pairs")).toBe(true);
    expect(r.filter((x) => x.chain.length === 1 && x.record.kind === "own").length).toBe(1);
  });

  it("moves are the verdict drops (both bins always); with the contained moves; dragged names the card", () => {
    const s = list(def.start({ n: 12 }), 1, 12);
    expect(def.moves(s).length).toBe(2);
    expect(new Set(def.moves(s).map((t) => def.dragged(t)))).toEqual(new Set(["card"]));
    const all = allMoves(def, s, lib);
    expect(all.length).toBe(2 + factorPairs.moves(s.calls.fp as PairsState).length);
    for (const t of all) {
      const p = draggedPiece(def, s, t, lib)!;
      if (p.at.length === 0) expect(p.id).toBe("card");
      else expect(p.at).toEqual(["fp"]);
    }
    expect(def.resultPieces!(carry(s, "prime")).map((x) => x.id)).toEqual(["card", "bin-prime"]);
  });

  it("draws the number once, as the card, and the contained component whole", () => {
    const html = (st: PrimeTestPairsState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 1070, height: 570, onDropState: () => {} } as never));
    for (const st of [def.start({ n: 12 }), carry(def.start({ n: 12 }), "prime")]) {
      const h = html(st);
      expect(h.match(/>12</g)?.length).toBe(1);
      expect(h).toContain('id="card"');
      expect(h).toContain('id="fp.edge-w"');
      expect(h).toContain('id="bin-prime"');
      expect(h).toContain('id="bin-composite"');
    }
  });
});
