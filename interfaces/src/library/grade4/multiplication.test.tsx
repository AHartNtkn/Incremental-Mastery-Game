import { describe, expect, it } from "vitest";
import { table, tableDrops, type Table } from "../table";
import { multiplication } from "./multiplication";

type S = ReturnType<typeof multiplication.start>;
const start = (a?: string, b?: string) => multiplication.start({ a, b });
const value = (s: S) => multiplication.outlets!(s)[0]?.value;

/** The one drop of this piece that leaves what `want` says. */
function find(s: S, piece: string, want: (t: S) => boolean) {
  const found = multiplication.drops(s).filter((d) => d.piece === piece && want(d.to));
  expect(found.length, piece).toBe(1);
  return found[0];
}
type Move = (s: S) => ReturnType<typeof find>;
const n = (s: S, t: number, i: number) => s.trays[t].cols[i].n;
const heap = (s: S, what: string, t: number, i: number) => `${what}${t}.${i - s.trays[t].zeros.length}`;
/** Digit `k` of the second number (as written) into tray `t`'s socket. */
const socket = (k: number, t: number): Move => (s) => find(s, `b${k}`, (x) => x.trays[t].m === k);
/** Digit `k` of the first number into column `i` of tray `t`. */
const pour = (k: number, t: number, i: number): Move => (s) => find(s, `a${k}`, (x) => n(x, t, i) > n(s, t, i));
/** The rods (r), beads (o) or brought beads (c) of a column to another. */
const carry = (what: "r" | "o" | "c", t: number, i: number, j: number): Move => (s) => find(s, heap(s, what, t, i), (x) => n(x, t, j) > n(s, t, j));
const up = (t: number, i: number): Move => carry("r", t, i, i + 1);
const tip = (t: number, u: number): Move => (s) => find(s, `grip${t}`, (x) => !!x.trays[u].got && n(x, u, 0) + n(x, u, 1) + n(x, u, 2) + n(x, u, 3) !== n(s, u, 0) + n(s, u, 1) + n(s, u, 2) + n(s, u, 3));
const zero = (k: number, t: number): Move => (s) => find(s, `b${k}`, (x) => x.trays[t].zeros.length > s.trays[t].zeros.length);
const play = (s: S, ...moves: Move[]) => moves.reduce((x, m) => m(x).to, s);
const stepsOf = (s: S, ...moves: Move[]) => moves.map((m) => { const d = m(s); s = d.to; return d.step === "move" ? "move" : d.step.skill; });

/** A line of a first number made of 9s, by a 9, in tray `t` from column `base`. */
const nines = (digits: number, t: number, base: number): Move[] =>
  Array.from({ length: digits }, (_, k) => [pour(digits - 1 - k, t, base + k), up(t, base + k)]).flat();

describe("Multiply", () => {
  it("multiplies by one digit, each step its skill's", () => {
    const moves = [socket(0, 0), pour(1, 0, 0), up(0, 0), pour(0, 0, 1)];
    expect(value(play(start("23", "4"), ...moves))).toBe("92");
    expect(stepsOf(start("23", "4"), ...moves)).toEqual(["multiply.1", "line.2", "along.1", "along.1"]);
    expect(value(play(start("1", "1"), socket(0, 0), pour(0, 0, 0)))).toBe("1");
    expect(value(play(start("9999", "9"), socket(0, 0), ...nines(4, 0, 0)))).toBe("89991");
  });
  it("adds up lines, and carries in the tray that took them", () => {
    const moves = [
      socket(1, 1), ...nines(3, 1, 0), socket(0, 0), ...nines(3, 0, 1),
      tip(0, 1), up(1, 1), up(1, 2), up(1, 3),
    ];
    expect(value(play(start("999", "99"), ...moves))).toBe("98901");
    expect(stepsOf(start("999", "99"), ...moves).slice(-4)).toEqual(["total.1", "total.1", "total.1", "total.1"]);
    const three = play(start("99", "999"),
      socket(2, 2), ...nines(2, 2, 0), socket(1, 1), ...nines(2, 1, 1), socket(0, 0), ...nines(2, 0, 2),
      tip(0, 2), tip(1, 2), up(2, 1), up(2, 2), up(2, 3));
    expect(value(three)).toBe("98901");
  });
  it("puts a 0 back at the end", () => {
    const moves = [socket(0, 1), pour(2, 1, 0), up(1, 0), pour(0, 1, 2), up(1, 2), zero(1, 1)];
    expect(value(play(start("407", "30"), ...moves))).toBe("12210");
    expect(stepsOf(start("407", "30"), ...moves).at(-1)).toBe("multiply.3");
    expect(value(play(start("12", "300"), socket(0, 2), pour(1, 2, 0), pour(0, 2, 1), zero(1, 2), zero(2, 2)))).toBe("3600");
  });
  it("gives no line to a 0 inside the second number", () => {
    // 38 × 205
    const s = play(start("38", "205"),
      socket(2, 2), pour(1, 2, 0), up(2, 0), pour(0, 2, 1), up(2, 1),
      socket(0, 0), pour(1, 0, 2), up(0, 2), pour(0, 0, 3), tip(0, 2));
    expect(value(s)).toBe("7790");
  });

  // one wrong way for each skill, and each is left as it was done
  it("along.1: rods left behind read as two figures, and a rod carried two columns over is one bead there", () => {
    const s = play(start("23", "4"), socket(0, 0), pour(1, 0, 0), pour(0, 0, 1));
    expect(value(s)).toBe("812");
    expect(carry("r", 0, 0, 2)(s).step).toEqual({ skill: "along.1" });
    expect(value(play(s, carry("r", 0, 0, 2)))).toBe("182");
  });
  // 12 × 23: the lines are 36 and 240, and nothing has to be carried
  it("line.2: a tens line started in the ones column", () => {
    const s = play(start("12", "23"), socket(1, 1), pour(1, 1, 0), pour(0, 1, 1), socket(0, 0));
    expect(pour(1, 0, 0)(s).step).toEqual({ skill: "line.2" });
    expect(value(play(s, pour(1, 0, 0), pour(0, 0, 1), tip(0, 1)))).toBe("510");
  });
  it("total.1: a line not added is missing from the product", () => {
    const s = play(start("12", "23"), socket(1, 1), pour(1, 1, 0), pour(0, 1, 1), socket(0, 0), pour(1, 0, 1), pour(0, 0, 2));
    expect(value(s)).toBe("36");
    expect(value(play(s, tip(0, 1)))).toBe("276");
  });
  it("multiply.1: one digit of the second number given two lines, the other none", () => {
    const s = play(start("12", "23"), socket(1, 1), pour(1, 1, 0), pour(0, 1, 1));
    expect(socket(1, 0)(s).step).toEqual({ skill: "multiply.1" });
    expect(value(play(s, socket(1, 0), pour(1, 0, 1), pour(0, 0, 2), tip(0, 1)))).toBe("396");
  });
  it("multiply.3: the 0 forgotten, or set twice", () => {
    const s = play(start("12", "30"), socket(0, 1), pour(1, 1, 0), pour(0, 1, 1));
    expect(value(s)).toBe("36");
    expect(value(play(s, zero(1, 1), zero(1, 1)))).toBe("3600");
  });

  it("takes up again what was put down", () => {
    const s = play(start("58", "7"), socket(0, 0), pour(1, 0, 0));
    // carried rods go back as rods, or on elsewhere as the beads they became
    const carried = play(s, up(0, 0));
    expect(n(carried, 0, 1)).toBe(5);
    expect(carry("c", 0, 1, 0)(carried).step).toBe("move");
    expect(play(carried, carry("c", 0, 1, 0)).trays[0].cols).toEqual(s.trays[0].cols);
    expect(n(play(carried, carry("c", 0, 1, 2)), 0, 2)).toBe(5);
    // a 0 taken off the end, and the multiplier out of its socket
    const shoved = play(start("12", "30"), socket(0, 1), pour(1, 1, 0), zero(1, 1));
    expect(value(find(shoved, "z1", () => true).to)).toBe("6");
    expect(find(s, "m0", (x) => x.trays[0].m === undefined).to).toEqual(start("58", "7"));
  });

  it("takes carried numbers and gives its product away", () => {
    let t: Table = table({ multiplication }, [{ kind: "multiplication", givens: { a: "3", b: "3" } }, { kind: "multiplication" }]);
    expect(tableDrops({ multiplication }, t).some((d) => d.piece === "p0.product")).toBe(false);
    const empty = t.parts[1].s as S;
    const [a, b] = multiplication.inlets!(empty);
    expect(a.put("3.5")).toBe(empty);
    expect(b.put("25").trays).toHaveLength(2);
    expect(multiplication.inlets!(a.put("41"))).toHaveLength(2);
    t = { ...t, parts: [{ ...t.parts[0], s: play(t.parts[0].s as S, socket(0, 0), pour(0, 0, 0)) }, t.parts[1]] };
    expect(value(t.parts[0].s as S)).toBe("9");
  });
});
