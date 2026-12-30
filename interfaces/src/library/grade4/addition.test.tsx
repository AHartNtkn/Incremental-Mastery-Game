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
  const places = Object.keys(t.beads).map(Number);
  if (piece === "stock") return places.find((p) => t.beads[p].filter((x) => x.frame !== undefined).length > (s.beads[p]?.filter((x) => x.frame !== undefined).length ?? 0));
  const grew = places.filter((p) => t.beads[p].length > (s.beads[p]?.length ?? 0));
  return grew.length === 1 ? grew[0] : grew.length ? undefined : "home";
}
/** Lay a frame on tray p and carry it to tray q. */
function carry(s: S, p: number, q: number): S {
  const f = s.carries;
  return go(go(s, "stock", p), `f${f}`, q);
}
const count = (s: S, p: number) => s.beads[p]?.length ?? 0;
const play = (a: string, b: string, moves: [string, number | "home"][]) => moves.reduce((s, [p, to]) => go(s, p, to), start(a, b));
const stepOf = (s: S, piece: string, to: number) => addition.drops(s).find((d) => d.piece === piece && goes(s, d.to, piece) === to)!.step;

describe("Add", () => {
  it("makes a ten and sends it on", () => {
    const s = play("7", "8", [["bag0", 0]]);
    expect(value(s)).toBe("15");
    expect(value(carry(s, 0, 1))).toBe("15");
    expect([count(carry(s, 0, 1), 0), count(carry(s, 0, 1), 1)]).toEqual([5, 1]);
  });
  it("adds the largest whole numbers", () => {
    let s = start("99999", "99999");
    for (let p = 0; p < 5; p++) s = carry(go(s, `bag${4 - p}`, p), p, p + 1);
    expect(value(s)).toBe("199998");
  });
  it("does one asked column with the ten carried to it", () => {
    let s = addition.start({ a: "4725", b: "3168", ask: [1], carried: [1] });
    s = go(go(s, "bag2", 1), "g1", 1);
    expect([count(s, 1), count(s, 2)]).toEqual([9, 7]);
    s = go(s, "g1", "home");
    expect(count(s, 1)).toBe(8);
  });
  it("adds nothing for a 0 and offers its bag nowhere", () => {
    const s = play("40007", "0", []);
    expect(addition.drops(s).some((d) => d.piece === "bag0")).toBe(false);
    expect(value(s)).toBe("40007");
  });
  it("adds decimals, the carry passing the point", () => {
    let s = play("99.99", "99.99", [["bag3", -2]]);
    s = carry(s, -2, -1);
    s = carry(go(s, "bag2", -1), -1, 0);
    s = carry(go(s, "bag1", 0), 0, 1);
    s = go(carry(go(s, "bag0", 1), 1, 2), "point", 0);
    expect(value(s)).toBe("199.98");
    expect(value(play("12", "3.4", [["bag1", -1], ["bag0", 0], ["point", 0]]))).toBe("15.4");
  });
  it("offers no sum until every bag is poured and the point is down", () => {
    expect(value(start("7", "8"))).toBeUndefined();
    expect(value(play("3.5", "1.2", [["bag1", -1], ["bag0", 0]]))).toBeUndefined();
  });

  // wrong ways, each left as it was done
  it("decimals poured flush right give a wrong sum", () => {
    const s = start("3.5", "12.75");
    expect(stepOf(s, "bag3", -1)).toEqual({ skill: "group40.1" });
  });
  it("a ten left where it is reads as two figures", () => {
    expect(value(play("58", "67", [["bag1", 0], ["bag0", 1]]))).toBe("1115");
  });
  it("a part-filled frame carried takes all it holds", () => {
    const s = carry(play("3", "4", [["bag0", 0]]), 0, 1);
    expect([count(s, 0), count(s, 1)]).toEqual([0, 7]);
  });
  it("the loose ones carried and the ten left", () => {
    const s = go(go(play("7", "8", [["bag0", 0]]), "stock", 0), "l0", 1);
    expect([count(s, 0), count(s, 1)]).toEqual([10, 5]);
  });
  it("sum.2: the point in the wrong gap", () => {
    const s = play("3.5", "1.2", [["bag1", -1], ["bag0", 0]]);
    expect(stepOf(s, "point", 1)).toEqual({ skill: "sum.2" });
    expect(value(go(s, "point", 1))).toBe("0.47");
  });

  it("takes up again what was put down", () => {
    let s = play("58", "67", [["bag1", 2], ["bag1", 0]]);
    s = go(s, "stock", 0);
    // the bag's beads are partly inside the frame, so it stays put until the frame is taken away
    expect(addition.drops(s).some((d) => d.piece === "bag1")).toBe(false);
    s = go(s, "f0", "home");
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
