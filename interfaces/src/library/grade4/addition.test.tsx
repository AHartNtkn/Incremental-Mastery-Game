import { describe, expect, it } from "vitest";
import { table, tableDrops, type Table, type TableDrop } from "../table";
import { addition } from "./addition";

const kinds = { addition };
type S = ReturnType<typeof addition.start>;
const start = (a?: string, b?: string) => addition.start({ a, b });
const value = (s: S) => addition.outlets!(s)[0]?.value;

/** Play one drop: the piece, and where it goes: a place, a gap after a place, or home to the shelf. */
function go(s: S, piece: string, to: number | "home"): S {
  const found = addition.drops(s).filter((d) => d.piece === piece && goes(s, d.to, piece) === to);
  expect(found.length, `${piece} -> ${to}`).toBe(1);
  return found[0].to;
}
/** Where a drop leaves the piece it moved. */
function goes(s: S, t: S, piece: string): number | "home" | undefined {
  if (piece === "point") return t.point ?? "home";
  if (piece.startsWith("bag")) return t.poured[Number(piece.slice(3))] ?? "home";
  const grew = Object.keys(t.beads).map(Number).filter((p) => t.beads[p].length > (s.beads[p]?.length ?? 0));
  return grew.length === 1 ? grew[0] : undefined;
}
const play = (a: string, b: string, moves: [string, number | "home"][]) => moves.reduce((s, [p, to]) => go(s, p, to), start(a, b));
const stepOf = (s: S, piece: string, to: number) => addition.drops(s).find((d) => d.piece === piece && goes(s, d.to, piece) === to)!.step;

describe("Add", () => {
  it("adds two digits, the last carry becoming a new digit in front", () => {
    expect(value(play("7", "8", [["bag0", 0], ["f0.0", 1]]))).toBe("15");
  });
  it("adds the largest whole numbers", () => {
    const s = play("99999", "99999", [
      ["bag4", 0], ["f0.0", 1], ["bag3", 1], ["f1.0", 2], ["bag2", 2], ["f2.0", 3], ["bag1", 3], ["f3.0", 4], ["bag0", 4], ["f4.0", 5],
    ]);
    expect(value(s)).toBe("199998");
  });
  it("carries through a zero and keeps a zero in the middle", () => {
    expect(value(play("748", "395", [["bag2", 0], ["f0.0", 1], ["bag1", 1], ["f1.0", 2], ["bag0", 2], ["f2.0", 3]]))).toBe("1143");
    expect(value(play("105", "5", [["bag0", 0], ["f0.0", 1]]))).toBe("110");
  });
  it("adds nothing for a 0 and offers its bag nowhere", () => {
    const s = play("40007", "0", []);
    expect(addition.drops(s).some((d) => d.piece === "bag0")).toBe(false);
    expect(value(s)).toBe("40007");
  });
  it("adds decimals, the carry passing the point", () => {
    const s = play("3.5", "12.75", [["bag3", -2], ["bag2", -1], ["f-1.0", 0], ["bag1", 0], ["bag0", 1], ["point", 0]]);
    expect(value(s)).toBe("16.25");
    const big = play("99.99", "99.99", [
      ["bag3", -2], ["f-2.0", -1], ["bag2", -1], ["f-1.0", 0], ["bag1", 0], ["f0.0", 1], ["bag0", 1], ["f1.0", 2], ["point", 0],
    ]);
    expect(value(big)).toBe("199.98");
    expect(value(play("0.5", "0.4", [["bag1", -1], ["point", 0]]))).toBe("0.9");
    expect(value(play("12", "3.4", [["bag1", -1], ["bag0", 0], ["point", 0]]))).toBe("15.4");
  });
  it("offers no sum until every bag is poured and the point is down", () => {
    expect(value(start("7", "8"))).toBeUndefined();
    expect(value(play("3.5", "1.2", [["bag1", -1], ["bag0", 0]]))).toBeUndefined();
  });

  // one wrong way for each skill, and each is left as it was done
  it("sum.1: decimals poured flush right give a wrong sum", () => {
    const s = start("3.5", "12.75");
    expect(stepOf(s, "bag3", -1)).toEqual({ skill: "sum.1" });
    const wrong = play("3.5", "12.75", [["bag3", -1], ["bag2", 0], ["f-1.0", 0], ["bag1", 1], ["bag0", 2], ["point", 0]]);
    expect(value(wrong)).not.toBe("16.25");
  });
  it("group40.1: a ten left where it is reads as two figures", () => {
    expect(value(play("58", "67", [["bag1", 0], ["bag0", 1]]))).toBe("1115");
  });
  it("group40.1: a ten set down two places over", () => {
    const s = play("58", "67", [["bag1", 0]]);
    expect(stepOf(s, "f0.0", 2)).toEqual({ skill: "group40.1" });
    expect(value(go(go(s, "f0.0", 2), "bag0", 1))).toBe("1" + "11" + "5");
  });
  it("group40.1: the loose ones carried and the ten left", () => {
    const s = play("7", "8", [["bag0", 0]]);
    expect(stepOf(s, "f0.0", 1)).toEqual(stepOf(s, "f0.1", 1));
    expect(value(go(s, "f0.1", 1))).toBe("510");
  });
  it("keeps the zeros inside a sum", () => {
    expect(value(play("105", "200", [["bag0", 2]]))).toBe("305");
    expect(value(play("10", "20", [["bag0", 1]]))).toBe("30");
  });
  it("sum.2: the point in the wrong gap", () => {
    const s = play("3.5", "1.2", [["bag1", -1], ["bag0", 0]]);
    expect(stepOf(s, "point", 1)).toEqual({ skill: "sum.2" });
    expect(value(go(s, "point", 1))).toBe("0.47");
  });

  it("takes up again what was put down", () => {
    let s = play("58", "67", [["bag1", 2], ["bag1", 0], ["f0.0", 3]]);
    // the bag's beads are partly inside the ten, so it stays put until the ten is taken apart again
    expect(addition.drops(s).some((d) => d.piece === "bag1")).toBe(false);
    s = go(go(s, "c0", 1), "c0", 0);
    expect(s.beads[0].length).toBe(15);
    s = go(s, "bag1", "home");
    expect(s.beads[0].length).toBe(8);
    expect(s.poured).toEqual({});
    expect(go(play("3.5", "1.2", [["point", 1]]), "point", "home").point).toBeUndefined();
  });

  it("takes carried numbers and gives its sum away", () => {
    let t: Table = table(kinds, [{ kind: "addition", givens: { a: "6", b: "7" } }, { kind: "addition" }]);
    const drop = (f: (d: TableDrop) => boolean) => tableDrops(kinds, t).find(f)!;
    expect(tableDrops(kinds, t).some((d) => d.piece === "p0.sum")).toBe(false);
    t = drop((d) => d.piece === "p0.bag0" && (d.to.parts[0].s as S).poured[0] === 0).to;
    const [a, b] = addition.inlets!(t.parts[1].s as S);
    expect(a.put("3.5")).toMatchObject({ a: "3.5" });
    expect(b.put("12").b).toBe("12");
    expect(addition.inlets!(a.put("41"))).toHaveLength(2);
    expect(value(t.parts[0].s as S)).toBe("13");
  });
});
