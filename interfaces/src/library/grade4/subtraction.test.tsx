import { describe, expect, it } from "vitest";
import { table, tableDrops, type Table, type TableDrop } from "../table";
import { addition } from "./addition";
import { subtraction } from "./subtraction";

type S = ReturnType<typeof subtraction.start>;
const start = (a?: string, b?: string) => subtraction.start({ a, b });
const value = (s: S) => subtraction.outlets!(s)[0]?.value;

/** A move: a rod of some size, or the single bead, from the rack or from a column, to a column or back. */
type Move = { rod: number; on?: number; to: number | "rack" } | { one: true; on?: number; to: number | "rack" };
const R = (rod: number, to: number): Move => ({ rod, to });
const O = (to: number): Move => ({ one: true, to });

function find(s: S, m: Move) {
  const id = "rod" in m ? (m.on === undefined ? s.rack[m.rod] : s.cols[m.on].rod!.id) : m.on === undefined ? s.spare : s.cols[m.on].one!;
  const found = subtraction.drops(s).filter((d) => {
    if (d.piece !== id) return false;
    if (m.to === "rack") return d.step === "move" && d.to !== s;
    const c = d.to.cols[m.to];
    return ("rod" in m ? c?.rod?.id : c?.one) === id;
  });
  expect(found.length, JSON.stringify(m)).toBe(1);
  return found[0];
}
const go = (s: S, m: Move) => find(s, m).to;
const play = (a: string, b: string, moves: Move[]) => moves.reduce(go, start(a, b));

describe("Subtract", () => {
  it("52 − 7: one ten used", () => {
    expect(value(play("52", "7", [R(5, 0), O(1), R(4, 1)]))).toBe("45");
  });
  it("the largest: four tens in a row", () => {
    const s = play("50000", "12345", [R(5, 0), O(1), R(5, 1), O(2), R(6, 2), O(3), R(7, 3), O(4), R(3, 4)]);
    expect(value(s)).toBe("37655");
  });
  it("a lower 9 with one more is ten", () => {
    expect(value(play("403", "195", [R(8, 0), O(1), R(0, 1), O(2), R(2, 2)]))).toBe("208");
  });
  it("small numbers, equal numbers, zeros in front", () => {
    expect(value(play("7", "2", [R(5, 0)]))).toBe("5");
    expect(value(play("0", "0", [R(0, 0)]))).toBe("0");
    expect(value(play("99999", "99999", [0, 1, 2, 3, 4].map((i) => R(0, i))))).toBe("0");
    expect(value(play("10000", "9999", [R(1, 0), O(1), R(0, 1), O(2), R(0, 2), O(3), R(0, 3), O(4), R(0, 4)]))).toBe("1");
  });
  it("gives no difference until every column has a rod and both numbers are there", () => {
    expect(value(play("52", "7", [R(5, 0)]))).toBeUndefined();
    expect(value(go(start("9"), R(5, 0)))).toBeUndefined();
  });

  it("plus:ad: taking the upper from the lower gives a wrong digit, left as it is", () => {
    const s = start("52", "7");
    expect(find(s, R(3, 0)).step).toEqual({ skill: "plus:ad" });
    expect(value(play("52", "7", [R(3, 0), O(1), R(4, 1)]))).toBe("43");
  });
  it("take.1: the bead forgotten", () => {
    expect(value(play("52", "7", [R(5, 0), R(5, 1)]))).toBe("55");
  });
  it("take.1: the bead on a column that needs none", () => {
    const s = start("58", "23");
    expect(find(s, O(1)).step).toEqual({ skill: "take.1" });
    expect(value(play("58", "23", [R(5, 0), O(1), R(2, 1)]))).toBe("25");
  });

  it("takes up again, moves and replaces what was put down", () => {
    let s = play("52", "7", [R(3, 0), R(5, 0)]);
    expect(s.cols[0].rod!.k).toBe(5);
    expect(s.rack[3]).toBe("rod3.0");
    s = go(s, { rod: 5, on: 0, to: 1 });
    expect(s.cols[0].rod).toBeUndefined();
    s = go(s, { rod: 5, on: 1, to: "rack" });
    expect(s.cols[1].rod).toBeUndefined();
    s = go(go(s, O(0)), { one: true, on: 0, to: 1 });
    expect(s.cols[0].one).toBeUndefined();
    s = go(s, { one: true, on: 1, to: "rack" });
    expect(s.cols[1].one).toBeUndefined();
  });

  it("offers a column no second bead, and takes a rod off anywhere but on a column", () => {
    const s = play("52", "7", [O(1), R(5, 0)]);
    expect(subtraction.drops(s).filter((d) => d.piece === s.spare)).toHaveLength(1);
    const rod = subtraction.drops(s).filter((d) => d.piece === s.cols[0].rod!.id);
    const off = rod.find((d) => d.zone!.w === subtraction.size(s).w)!;
    expect(off.to.cols[0].rod).toBeUndefined();
    // on its own column it stays
    expect(rod.filter((d) => d.to === s)).toHaveLength(1);
  });

  it("takes carried numbers and gives its difference away", () => {
    const kinds = { addition, subtraction };
    let t: Table = table(kinds, [{ kind: "subtraction", givens: { a: "7", b: "2" } }, { kind: "addition" }]);
    const drop = (f: (d: TableDrop) => boolean) => tableDrops(kinds, t).find(f)!;
    expect(tableDrops(kinds, t).some((d) => d.piece === "p0.diff")).toBe(false);
    t = drop((d) => d.piece === "p0.rod5.0").to;
    expect(value(t.parts[0].s as S)).toBe("5");
    // put away, it still gives its difference to the tool that is open
    t = { ...t, open: "p1" };
    t = drop((d) => d.piece === "card-p0.diff").to;
    expect(t.parts[1].s).toMatchObject({ a: "5" });
    expect(t.parts[0].taken).toEqual(["diff"]);
    const [a, b] = subtraction.inlets!(start());
    expect(a.put("41")).toMatchObject({ a: "41" });
    expect(b.put("007").b).toBe("7");
    expect(b.put("3.5").b).toBeUndefined();
    expect(subtraction.inlets!(a.put("41"))).toHaveLength(2);
    expect(subtraction.inlets!(start("7", "2"))).toHaveLength(0);
  });
});
