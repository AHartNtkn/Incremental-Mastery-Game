import { describe, expect, it } from "vitest";
import { laid, topUp } from "./top_up";

type S = ReturnType<typeof topUp.start>;
/** Pull k beads between places i and i+1 above row r. */
function pull(s: S, k: number, over: boolean, r: number, i: number) {
  const found = topUp.drops(s).filter((d) => {
    const c = d.to.made[`${r}.${i}`];
    return d.piece === `pull${r}.${i}` && c?.k === k && c.way === (over ? "over" : "under");
  });
  expect(found.length).toBe(1);
  expect(found[0].step).toEqual({ skill: "missing.1" });
  return found[0].to;
}

describe("What must be added?", () => {
  it("builds a tower from the player's own beads, right or wrong", () => {
    let s = topUp.start({ top: "385" });
    s = pull(s, 5, false, 1, 0);
    s = pull(s, 7, true, 1, 1);
    s = pull(s, 9, false, 2, 0);
    expect([laid(s, 1, 0), laid(s, 1, 1), laid(s, 2, 0)]).toEqual([{ add: 5, over: false }, { add: 7, over: true }, { add: 9, over: false }]);
  });
  it("offers a string only once both numbers above it stand", () => {
    expect(topUp.drops(topUp.start({ top: "385" })).some((d) => d.piece === "pull2.0")).toBe(false);
  });
  it("can be pulled again, or let back to rest", () => {
    let s = pull(pull(topUp.start({ top: "72" }), 4, false, 1, 0), 5, true, 1, 0);
    expect(laid(s, 1, 0)).toEqual({ add: 5, over: true });
    s = topUp.drops(s).find((d) => d.step === "move")!.to;
    expect(laid(s, 1, 0)).toBeUndefined();
    expect(topUp.outlets!(s)).toEqual([]);
  });
  it("takes its digits from another component when it has none", () => {
    let s = topUp.start({});
    expect(topUp.drops(s)).toEqual([]);
    for (const v of ["7", "2"]) s = topUp.inlets!(s)[0].put(v);
    s = pull(s, 5, true, 1, 0);
    expect(topUp.outlets!(s).map((o) => o.value)).toEqual(["5", "5"]);
  });
  it("once submitted, plays out with nothing left to move and keeps the answers", () => {
    const s = pull(topUp.start({ top: "72" }), 4, true, 1, 0);
    const frames = topUp.submitted!(s);
    expect(frames.length).toBeGreaterThan(9);
    for (const f of frames) expect(topUp.drops(f)).toEqual([]);
    expect(laid(frames[frames.length - 1], 1, 0)).toEqual({ add: 4, over: true });
  });
});
