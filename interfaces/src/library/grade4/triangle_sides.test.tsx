import { describe, expect, it } from "vitest";
import { triangleSides as k, type TriangleSides } from "./triangle_sides";

type S = TriangleSides;
const start = (a?: string, b?: string, c?: string) => k.start({ a, b, c });
const PART = { skill: "trianglebysides.1", part: true };
/** The one drop of `piece` that leaves what `want` says. */
function drop(s: S, piece: string, want: (t: S) => boolean) {
  const found = k.drops(s).filter((d) => d.piece === piece && want(d.to));
  expect(found.length, `${piece} in ${JSON.stringify(s)}`).toBe(1);
  return found[0];
}
const hang = (s: S, side: "a" | "b" | "c", i: number) => {
  const d = drop(s, `tag-${side}`, (t) => t.pegs[i].includes(side));
  expect(d.step).toEqual(PART);
  return d.to;
};
const say = (s: S, w: string) => {
  const d = drop(s, `name-${w}`, (t) => t.name === w);
  expect(d.step).toEqual(PART);
  return d.to;
};
const gives = (s: S) => k.outlets!(s).map((o) => [o.type, o.value]);
/** The lengths that lie on each peg. */
const piles = (s: S) => s.pegs.map((p) => p.map((side) => s.lengths[side]));

describe("triangle by its sides", () => {
  it("none equal: three pegs, scalene", () => {
    const s = say(hang(hang(hang(start("3", "4", "5"), "a", 0), "b", 1), "c", 2), "scalene");
    expect(piles(s)).toEqual([["3"], ["4"], ["5"]]);
    expect(gives(s)).toEqual([["triangle", "scalene"]]);
  });
  it("two equal, a near miss: isosceles, whichever pegs are used", () => {
    const s = say(hang(hang(hang(start("99", "98", "99"), "b", 2), "a", 1), "c", 1), "isosceles");
    expect(piles(s)).toEqual([[], ["99", "99"], ["98"]]);
    expect(gives(s)).toEqual([["triangle", "isosceles"]]);
  });
  it("all equal: equilateral, the name hung first", () => {
    let s = say(start("7", "7", "7"), "equilateral");
    s = hang(hang(hang(s, "a", 0), "b", 0), "c", 0);
    expect(piles(s)).toEqual([["7", "7", "7"], [], []]);
    expect(gives(s)).toEqual([["triangle", "equilateral"]]);
  });
  it("wrong: 49 piled on 48, or equal lengths kept apart, is taken as readily", () => {
    const together = say(hang(hang(hang(start("48", "49", "48"), "a", 0), "b", 0), "c", 0), "equilateral");
    expect(piles(together)).toEqual([["48", "49", "48"], [], []]);
    expect(gives(together)).toEqual([["triangle", "equilateral"]]);
    const apart = say(hang(hang(hang(start("48", "49", "48"), "a", 0), "b", 1), "c", 2), "scalene");
    expect(gives(apart)).toEqual([["triangle", "scalene"]]);
    const misnamed = say(apart, "isosceles");
    expect(gives(misnamed)).toEqual([["triangle", "isosceles"]]);
  });
  it("nothing is carried off before every tag is on a peg and a name is in", () => {
    const two = hang(hang(start("3", "4", "5"), "a", 0), "b", 1);
    expect(gives(say(two, "scalene"))).toEqual([]);
    expect(gives(hang(two, "c", 2))).toEqual([]);
  });
  it("tags and names are taken back and put anew", () => {
    const fresh = start("12", "7", "12");
    let s = hang(hang(fresh, "a", 0), "b", 0);
    s = hang(s, "a", 1);
    expect(piles(s)).toEqual([["7"], ["12"], []]);
    const back = drop(s, "tag-a", (t) => t.pegs.every((p) => !p.includes("a")));
    expect(back.step).toBe("move");
    const gone = drop(back.to, "tag-b", (t) => t.pegs.every((p) => !p.length));
    expect(gone.to).toEqual(fresh);
    const named = say(fresh, "scalene");
    expect(say(named, "isosceles").name).toBe("isosceles");
    const out = drop(named, "name-scalene", (t) => !t.name);
    expect(out.step).toBe("move");
    expect(out.to.name).toBeUndefined();
  });
  it("missing lengths are carried in, and may be carried anew while on their side", () => {
    let s = start("25");
    expect(k.inlets!(s).map((n) => n.type)).toEqual(["number", "number"]);
    expect(k.drops(s).some((d) => d.piece === "tag-b")).toBe(false);
    s = k.inlets!(s)[0].put("31");
    expect(s.lengths.b).toBe("31");
    expect(k.inlets!(s).length).toBe(2);
    s = k.inlets!(s)[0].put("25");
    expect(s.lengths.b).toBe("25");
    expect(k.inlets!(s)[1].put("123")).toEqual(s);
    expect(k.inlets!(hang(s, "b", 0)).length).toBe(1);
    expect(k.card(s)).toBe("sides 25, 25, ?");
    expect(k.inlets!(start("3", "4", "5"))).toEqual([]);
  });
});
