import { describe, expect, it } from "vitest";
import { laid, topUp } from "./top_up";

type S = ReturnType<typeof topUp.start>;
/** Lay the coin of size k on link i, from the rack. */
function lay(s: S, k: number, i: number, over: boolean) {
  const found = topUp.drops(s).filter((d) => d.piece === s.rack[k] && d.to.links[i]?.coin.id === s.rack[k] && (d.to.links[i]!.way === "over") === over);
  expect(found.length).toBe(1);
  expect(found[0].step).toEqual({ skill: "plus:ad" });
  return found[0].to;
}

describe("What must be added?", () => {
  it("keeps the coin and the way the player chose, right or wrong", () => {
    let s = topUp.start({ path: "728" });
    s = lay(s, 5, 0, true);
    s = lay(s, 3, 1, false);
    expect([laid(s, 0), laid(s, 1)]).toEqual([{ add: 5, over: true }, { add: 3, over: false }]);
  });
  it("a link holds one coin, and a coin taken off goes back", () => {
    let s = lay(lay(topUp.start({ path: "72" }), 4, 0, false), 5, 0, true);
    expect(laid(s, 0)).toEqual({ add: 5, over: true });
    const off = topUp.drops(s).find((d) => d.piece === s.links[0]!.coin.id && d.step === "move" && d.to !== s)!;
    s = off.to;
    expect(laid(s, 0)).toBeUndefined();
    expect(topUp.outlets!(s)).toEqual([]);
  });
  it("takes its digits from another component when it has none", () => {
    let s = topUp.start({});
    expect(topUp.drops(s)).toEqual([]);
    for (const v of ["7", "2"]) s = topUp.inlets!(s)[0].put(v);
    expect(s.path).toEqual([7, 2]);
    s = lay(s, 5, 0, true);
    expect(topUp.outlets!(s).map((o) => [o.piece.replace(/^c.*/, "coin"), o.value])).toEqual([["coin", "5"], ["socket0.over", "5"]]);
  });
});
