import { describe, expect, it } from "vitest";
import { table, type Table } from "../table";
import { multiplication } from "./multiplication";

type S = ReturnType<typeof multiplication.start>;
const start = (a?: string, b?: string) => multiplication.start({ a, b });
/** A tray's own number: by default the bottom one's. */
const value = (s: S, t = s.trays.length - 1) => multiplication.outlets!(s).find((o) => o.piece === `product${t}`)?.value;

/** The one drop of this piece that leaves what `want` says. */
function find(s: S, piece: string, want: (t: S) => boolean) {
  const found = multiplication.drops(s).filter((d) => d.piece === piece && want(d.to));
  expect(found.length, piece).toBe(1);
  return found[0];
}
type Move = (s: S) => ReturnType<typeof find>;
const n = (s: S, t: number, i: number) => s.trays[t].cols[i].n;
const counts = (s: S, t: number) => s.trays[t].cols.map((c) => c.n);
const heap = (s: S, what: string, t: number, i: number) => `${what}${t}.${s.trays[t].cols[i].key}`;
/** The first number set down on tray `t`, its ones in column `i`. */
const lay = (t: number, i = 0): Move => (s) =>
  find(s, "num", (x) => n(x, t, i) - n(s, t, i) === Number(s.a!.at(-1)) && counts(x, t).findIndex((v, j) => v !== counts(s, t)[j]) === i + [...s.a!].reverse().findIndex((d) => d !== "0"));
/** Digit `k` of the second number (as written) pressed on column `i` of tray `t`. */
const press = (k: number, t: number, i: number): Move => (s) => find(s, `b${k}`, (x) => x.trays[t].cols[i].by !== s.trays[t].cols[i].by);
/** The tens (r) or the ones (o) of a column to another. */
const carry = (what: "r" | "o", t: number, i: number, j: number): Move => (s) => find(s, heap(s, what, t, i), (x) => n(x, t, j) > n(s, t, j));
const up = (t: number, i: number): Move => carry("r", t, i, i + 1);
const tip = (t: number, u: number): Move => (s) => find(s, `grip${t}`, (x) => !!x.trays[u].got && counts(x, u).join() !== counts(s, u).join());
/** The 0 that is digit `k` of the second number into column `i` of tray `t`. */
const zero = (k: number, t: number, i = 0): Move => (s) =>
  find(s, `b${k}`, (x) => x.trays[t].zeros.length > s.trays[t].zeros.length && x.trays[t].zeros.at(-1)!.at === i);
const play = (s: S, ...moves: Move[]) => moves.reduce((x, m) => m(x).to, s);
const stepsOf = (s: S, ...moves: Move[]) => moves.map((m) => { const d = m(s); s = d.to; return d.step === "move" ? "move" : d.step.skill; });

/** A line of `digits` 9s by digit `k` of the second number, in tray `t` from column `base`. */
const nines = (digits: number, k: number, t: number, base: number): Move[] =>
  [lay(t, base), ...Array.from({ length: digits }, (_, i) => press(k, t, base + i)), ...Array.from({ length: digits }, (_, i) => up(t, base + i))];

describe("Multiply", () => {
  it("multiplies by one digit, every step its skill's", () => {
    const moves = [lay(0), press(0, 0, 0), press(0, 0, 1), up(0, 0)];
    expect(value(play(start("23", "4"), ...moves))).toBe("92");
    expect(stepsOf(start("23", "4"), ...moves)).toEqual(["along.1", "along.1", "along.1", "along.1"]);
    expect(value(play(start("9999", "9"), ...nines(4, 0, 0, 0)))).toBe("89991");
    // a 0 inside the number: nothing there to press, and the carry lands in it
    expect(value(play(start("407", "3"), lay(0), press(0, 0, 0), press(0, 0, 2), up(0, 0)))).toBe("1221");
  });
  it("adds up lines, and carries in the tray that took them", () => {
    const moves = [...nines(3, 1, 1, 0), ...nines(3, 0, 0, 1), tip(0, 1), up(1, 1), up(1, 2), up(1, 3)];
    expect(value(play(start("999", "99"), ...moves))).toBe("98901");
    expect(stepsOf(start("999", "99"), ...moves).slice(0, 3)).toEqual(["line.2", "multiply.1", "along.1"]);
    expect(stepsOf(start("999", "99"), ...moves).slice(-4)).toEqual(["total.1", "total.1", "total.1", "total.1"]);
  });
  it("adds the same whichever line is moved onto the other, and shows each line's own number", () => {
    const s = play(start("12", "23"), lay(1), press(1, 1, 0), press(1, 1, 1), lay(0, 1), press(0, 0, 1), press(0, 0, 2));
    expect([value(s, 0), value(s, 1)]).toEqual(["240", "36"]);
    const down = play(s, tip(0, 1)), upward = play(s, tip(1, 0));
    expect([value(down, 0), value(down, 1)]).toEqual([undefined, "276"]);
    expect([value(upward, 0), value(upward, 1)]).toEqual(["276", undefined]);
  });
  it("puts a 0 in the column the player chooses", () => {
    const moves = [lay(1), press(0, 1, 0), up(1, 0), press(0, 1, 2), up(1, 2), zero(1, 1)];
    expect(value(play(start("407", "30"), ...moves))).toBe("12210");
    expect(stepsOf(start("407", "30"), ...moves).at(-1)).toBe("multiply.3");
    expect(value(play(start("12", "300"), lay(2), press(0, 2, 0), press(0, 2, 1), zero(1, 2), zero(2, 2)))).toBe("3600");
    // or first, the line then started beside it
    expect(value(play(start("12", "30"), zero(1, 1), lay(1, 1), press(0, 1, 1), press(0, 1, 2)))).toBe("360");
  });

  // wrong ways, each left as it was done
  it("along.1: a ten left behind reads as two figures; the ones carried instead or the ten too far go wrong", () => {
    const s = play(start("23", "4"), lay(0), press(0, 0, 0), press(0, 0, 1));
    expect(value(s)).toBe("812");
    expect(carry("o", 0, 0, 1)(s).step).toEqual({ skill: "along.1" });
    expect(value(play(s, carry("o", 0, 0, 1)))).toBe("1010");
    expect(value(play(s, carry("r", 0, 0, 2)))).toBe("182");
  });
  it("along.1: what is carried onto a column before it is pressed is multiplied with it", () => {
    // 23 × 4, the ten taken on first: the tens column holds 2 + 1, and prints 12
    expect(value(play(start("23", "4"), lay(0), press(0, 0, 0), up(0, 0), press(0, 0, 1)))).toBe("122");
    expect(value(play(start("23", "4"), lay(0), press(0, 0, 0), press(0, 0, 1), up(0, 0)))).toBe("92");
  });
  it("along.1: only the ones multiplied, the rest left as they were; a column pressed twice", () => {
    expect(value(play(start("12", "4"), lay(0), press(0, 0, 0)))).toBe("18");
    expect(value(play(start("12", "4"), lay(0), press(0, 0, 0), press(0, 0, 0)))).toBe("132");
  });
  it("line.2: a tens line started in the ones column", () => {
    const s = play(start("12", "23"), lay(1), press(1, 1, 0), press(1, 1, 1));
    expect(lay(0)(s).step).toEqual({ skill: "line.2" });
    expect(value(play(s, lay(0), press(0, 0, 0), press(0, 0, 1), tip(0, 1)))).toBe("510");
  });
  it("total.1: a line not added is missing from the product", () => {
    const s = play(start("12", "23"), lay(1), press(1, 1, 0), press(1, 1, 1), lay(0, 1), press(0, 0, 1), press(0, 0, 2));
    expect(value(s)).toBe("36");
    expect(value(play(s, tip(0, 1)))).toBe("276");
  });
  it("multiply.3: the 0 forgotten, set twice, or set in the wrong column", () => {
    const s = play(start("12", "30"), lay(1), press(0, 1, 0), press(0, 1, 1));
    expect(value(s)).toBe("36");
    expect(value(play(s, zero(1, 1), zero(1, 1)))).toBe("3600");
    expect(value(play(s, zero(1, 1, 1)))).toBe("306");
    expect(counts(find(play(s, zero(1, 1, 1)), "z1.0", () => true).to, 1)).toEqual(counts(s, 1));
  });

  it("takes carried numbers and gives its product away", () => {
    let t: Table = table({ multiplication }, [{ kind: "multiplication", givens: { a: "3", b: "3" } }, { kind: "multiplication" }]);
    const bare = t.parts[1].s as S;
    const [a, b] = multiplication.inlets!(bare);
    expect(a.put("3.5")).toBe(bare);
    expect(b.put("25").trays).toHaveLength(2);
    expect(multiplication.inlets!(a.put("41"))).toHaveLength(2);
    t = { ...t, parts: [{ ...t.parts[0], s: play(t.parts[0].s as S, lay(0), press(0, 0, 0)) }, t.parts[1]] };
    expect(value(t.parts[0].s as S)).toBe("9");
  });
});
