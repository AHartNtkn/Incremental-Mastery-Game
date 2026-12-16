import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { allMoves, draggedPiece, records } from "../framework";
import { LIBRARY } from "../index";
import { primesAmong, type PrimesAmongState } from "./primes_among";
import { verdictDrops, type PrimeTestPairsState } from "./prime_test_by_factor_pairs";

const lib = (s: string) => LIBRARY.grade4[s];
/** The drawing without factor_pairs' board numbering (its units, not a given). */
const unruled = (h: string) => h.replace(/<text id="[^"]*\bn[ab]-\d+"[^>]*>\d+<\/text>/g, "");
const ready = (ns: number[]) => primesAmong.start({ xs: ns });
const open = (s: PrimesAmongState, i: number) => primesAmong.moves(s).find((t) => t.open === i && t.calls[`t${i}`] && !s.calls[`t${i}`])!;
/** The verdict drop of the test held at t<i>: its card carried to a bin, as the contained component offers it. */
const verdict = (s: PrimesAmongState, i: number, v: "prime" | "composite"): PrimesAmongState => {
  const inner = s.calls[`t${i}`] as PrimeTestPairsState;
  return { ...s, calls: { ...s.calls, [`t${i}`]: verdictDrops(inner).find((c) => c.verdict === v)! } };
};

describe("primes_among component", () => {
  it("is in the library; starts with nothing called and no result; one move per number", () => {
    expect(LIBRARY.grade4["primes_among"]).toBe(primesAmong);
    const s = ready([6, 7, 9]);
    expect(s.steps).toEqual([]);
    expect(s.calls).toEqual({});
    expect(primesAmong.result(s)).toBeUndefined();
    expect(primesAmong.moves(s).length).toBe(3);
    expect(primesAmong.moves(open(s, 1)).length).toBe(2);
  });

  it("a call starts the prime test on that number, unchanged, number drawn by it alone (not in shown)", () => {
    const s = open(ready([6, 7, 9]), 1);
    expect(s.steps).toEqual([{ kind: "call", skill: "prime_test_by_factor_pairs", at: "t1", givens: { n: 7 } }]);
    expect(s.calls.t1).toEqual(LIBRARY.grade4.prime_test_by_factor_pairs.start({ n: 7 }));
    expect(s.calls.t1.shown).toBeUndefined();
    expect(primesAmong.dragged(s)).toBe("t1.card");
  });

  it("has no own step: every record is a call, or the contained components' own; the result is read from theirs", () => {
    let s = ready([6, 7, 9]);
    s = verdict(open(s, 0), 0, "composite");
    s = verdict(open(s, 1), 1, "prime");
    expect(primesAmong.result(s)).toBeUndefined(); // 9 not tested yet
    s = verdict(open(s, 2), 2, "composite");
    expect(primesAmong.result(s)).toEqual([7]);
    const own = records(s).filter((r) => r.record.kind === "own");
    expect(own.length).toBe(3);
    expect(own.every((r) => r.chain.join(">") === "primes_among>prime_test_by_factor_pairs")).toBe(true);
    expect(records(s).filter((r) => r.chain.length === 1).every((r) => r.record.kind === "call")).toBe(true);
    expect(primesAmong.resultPieces!(s)).toEqual([{ id: "t1.card", value: 7 }]);
  });

  it("a wrong verdict is carried out as given; carrying the card again gives the other; none prime gives []", () => {
    let s = verdict(open(ready([9]), 0), 0, "prime");
    expect(primesAmong.result(s)).toEqual([9]);
    s = verdict(s, 0, "composite");
    expect(primesAmong.result(s)).toEqual([]);
    expect(ready([4]).ns).toEqual([4]);
  });

  it("repeated numbers are listed once", () => {
    let s = ready([7, 7]);
    s = verdict(open(s, 0), 0, "prime");
    s = verdict(open(s, 1), 1, "prime");
    expect(primesAmong.result(s)).toEqual([7]);
  });

  it("moves are the union with the contained components' moves; dragged names the piece", () => {
    const s = open(ready([6, 7]), 0);
    const all = allMoves(primesAmong, s, lib);
    expect(all.length).toBe(primesAmong.moves(s).length + lib("prime_test_by_factor_pairs").moves(s.calls.t0).length + lib("factor_pairs").moves((s.calls.t0 as PrimeTestPairsState).calls.fp).length);
    for (const t of all) {
      const p = draggedPiece(primesAmong, s, t, lib)!;
      if (p.at.length === 0) expect(p.id).toBe("t1.card");
    }
  });

  it("draws each number once: a waiting card, then the test's card from the same id", () => {
    const html = (st: PrimesAmongState) => unruled(renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: primesAmong.draggable, initialState: st, width: 1560, height: 590, onDropState: () => {} } as never)));
    const s0 = ready([6, 7, 9]);
    const h0 = html(s0);
    for (const n of [6, 7, 9]) expect(h0.match(new RegExp(`>${n}<`, "g"))?.length).toBe(1);
    expect(h0).toContain('id="t1.card"');
    const s1 = open(s0, 1);
    const h1 = html(s1);
    expect(h1.match(/>7</g)?.length).toBe(1);
    expect(h1).toContain('id="t1.card"');
    expect(h1).toContain('id="t1.fp.strip-1"');
    // a put-away test: its card is placed on the tally, the number still drawn once
    const s2 = open(verdict(s1, 1, "prime"), 2);
    const h2 = html(s2);
    expect(h2.match(/>7</g)?.length).toBe(1);
    expect(h2.match(/>9</g)?.length).toBe(1);
  });
});

describe("primes_among reopening", () => {
  it("a put-away test comes back whole by a drop that counts for nothing", async () => {
    const { reopenDrop } = await import("./primes_among");
    const { counts } = await import("../framework");
    let s = primesAmong.start({ xs: [7, 12] });
    s = primesAmong.moves(s)[0]; // 7 to the bench
    s = primesAmong.moves(s).find((t) => t.open === 1)!; // 12 to the bench: 7 is put away
    const back = reopenDrop(s, 0);
    expect(primesAmong.moves(s)).toContainEqual(back);
    expect(back.open).toBe(0);
    expect(back.calls).toBe(s.calls);
    const last = back.steps[back.steps.length - 1];
    expect(last.kind).toBe("move");
    expect(counts(last)).toBe(false);
  });
});
