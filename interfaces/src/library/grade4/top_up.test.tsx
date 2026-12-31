import { describe, expect, it } from "vitest";
import { laid, topUp } from "./top_up";

type S = ReturnType<typeof topUp.start>;
/** Lay the digit k between places i and i+1 above row r, from the rack. */
function lay(s: S, k: number, over: boolean, r: number, i: number) {
  const id = s.tiles.ids[k], name = `${r}.${i}.${over ? "over" : "under"}`;
  const found = topUp.drops(s).filter((d) => d.piece === id && d.to.tiles.laid[name]?.id === id);
  expect(found.length).toBe(1);
  expect(found[0].step).toEqual({ skill: "plus:ad" });
  return found[0].to;
}

describe("What must be added?", () => {
  it("builds a tower from the player's own cards, right or wrong", () => {
    let s = topUp.start({ top: "385" });
    s = lay(s, 5, false, 1, 0);
    s = lay(s, 7, true, 1, 1);
    s = lay(s, 9, false, 2, 0);
    expect([laid(s, 1, 0), laid(s, 1, 1), laid(s, 2, 0)]).toEqual([{ add: 5, over: false }, { add: 7, over: true }, { add: 9, over: false }]);
  });
  it("offers a place only once both digits above it stand", () => {
    const s = topUp.start({ top: "385" });
    expect(topUp.drops(s).some((d) => d.to.tiles.laid["2.0.under"])).toBe(false);
  });
  it("a place holds one card, and a card taken off goes back", () => {
    let s = lay(lay(topUp.start({ top: "72" }), 4, false, 1, 0), 5, true, 1, 0);
    expect(laid(s, 1, 0)).toEqual({ add: 5, over: true });
    const off = topUp.drops(s).find((d) => d.piece === s.tiles.laid["1.0.over"]!.id && d.step === "move" && d.to !== s)!;
    s = off.to;
    expect(laid(s, 1, 0)).toBeUndefined();
    expect(topUp.outlets!(s)).toEqual([]);
  });
  it("takes its digits from another component when it has none", () => {
    let s = topUp.start({});
    expect(topUp.drops(s)).toEqual([]);
    for (const v of ["7", "2"]) s = topUp.inlets!(s)[0].put(v);
    expect(s.top).toEqual([7, 2]);
    s = lay(s, 5, true, 1, 0);
    expect(topUp.outlets!(s).map((o) => o.value)).toEqual(["5", "5"]);
  });
});

describe("What must be added?, once submitted", () => {
  it("plays out with nothing left to move, and keeps the answers", () => {
    const s = lay(topUp.start({ top: "72" }), 4, true, 1, 0);
    const frames = topUp.submitted!(s);
    expect(frames.length).toBeGreaterThan(9);
    for (const f of frames) expect(topUp.drops(f)).toEqual([]);
    expect(laid(frames[frames.length - 1], 1, 0)).toEqual({ add: 4, over: true });
  });
});
