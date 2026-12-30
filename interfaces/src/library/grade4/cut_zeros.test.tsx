import { describe, expect, it } from "vitest";
import { table, tableDrops, type Table, type TableDrop } from "../table";
import { cutZeros } from "./cut_zeros";

const kinds = { "cut-zeros": cutZeros };
type S = ReturnType<typeof cutZeros.start>;
const start = (n?: string, d?: string) => cutZeros.start({ n, d });
const result = (s: S) => cutZeros.outlets!(s).map((o) => o.value);

/** The one drop that takes `piece` to a chute, or back to the cord. */
function find(s: S, piece: string, to: "q" | "r" | "cord") {
  const found = cutZeros.drops(s).filter((x) => x.piece === piece && (x.to.cut?.to ?? "cord") === to);
  expect(found.length, `${piece} to ${to}`).toBe(1);
  return found[0];
}
const go = (s: S, piece: string, to: "q" | "r" | "cord") => find(s, piece, to).to;
/** The digit that has `after` digits from it to the end, itself included; 0 is the knot. */
const from = (n: string, after: number) => (after ? `b${n.length - after}` : "end");
/** The right pull: as many digits as the divisor has zeros into "left over", or all of a shorter number. */
const solve = (n: string, d: string) => go(start(n, d), from(n, Math.min(n.length, d.length - 1)), "r");

describe("Divide by 10, 100 or 1000", () => {
  it.each([["47", "10"], ["40075", "1000"], ["7", "100"], ["1", "10"], ["99999", "10"], ["400", "100"], ["10000", "1000"], ["12", "100"], ["305", "1000"], ["08", "10"]])(
    "%s by %s", (n, d) => {
      expect(result(solve(n, d))).toEqual([String(Math.floor(Number(n) / Number(d))), String(Number(n) % Number(d))]);
    });

  it("cut.1: miscounted zeros, the 1 counted too, and the parts swapped are all left as made", () => {
    const s = start("40075", "1000");
    expect(result(go(s, "b3", "r"))).toEqual(["400", "75"]);
    expect(result(go(s, "b1", "r"))).toEqual(["4", "75"]);
    expect(result(go(s, "b2", "q"))).toEqual(["75", "40"]);
    expect(result(go(start("7", "100"), "b0", "q"))).toEqual(["7", "0"]);
    // past the last digit: nothing strung after the knot but the cord's end
    expect(result(go(start("47", "10"), "end", "r"))).toEqual(["47", "0"]);
    expect(result(go(start("47", "10"), "end", "q"))).toEqual(["0", "47"]);
  });

  it("every digit and the knot go to either chute, each as a step of cut.1", () => {
    const ds = cutZeros.drops(start("40075", "1000"));
    expect(ds.length).toBe(12);
    for (const d of ds) expect(d.step).toEqual({ skill: "cut.1" });
  });

  it("a strip goes back to the cord, for nobody's step, and can be cut again", () => {
    let s = go(start("40075", "1000"), "b3", "r");
    expect(find(s, "quot", "cord").step).toBe("move");
    s = go(s, "rem", "cord");
    expect(result(s)).toEqual([]);
    expect(result(go(s, "b2", "r"))).toEqual(["40", "75"]);
  });

  it("can't be cut until it has both numbers", () => {
    expect(cutZeros.drops(start("47"))).toEqual([]);
    expect(cutZeros.drops(start(undefined, "10"))).toEqual([]);
  });

  it("takes carried numbers and gives away the quotient and what is left", () => {
    const [n, d] = cutZeros.inlets!(start());
    expect(n.put("305").n).toBe("305");
    expect(n.put("3.5").n).toBeUndefined();
    expect(d.put("100").d).toBe("100");
    expect(d.put("7").d).toBeUndefined();
    let t: Table = table(kinds, [{ kind: "cut-zeros", givens: { n: "4700", d: "100" } }, { kind: "cut-zeros", givens: { d: "10" } }]);
    const drop = (f: (x: TableDrop) => boolean) => tableDrops(kinds, t).find(f)!;
    t = drop((x) => x.piece === "p0.b2" && (x.to.parts[0].s as S).cut?.to === "r").to;
    t = drop((x) => x.piece === "card-p1").to;
    t = drop((x) => x.piece === "card-p0.quot").to;
    expect((t.parts[1].s as S).n).toBe("47");
    t = drop((x) => x.piece === "p1.b1" && (x.to.parts[1].s as S).cut?.to === "r").to;
    expect(result(t.parts[1].s as S)).toEqual(["4", "7"]);
  });
});
