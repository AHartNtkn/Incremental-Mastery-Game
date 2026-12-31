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
const v = (s: S, t: number, i: number) => s.trays[t].cols[i].v;
const cols = (s: S, t: number) => s.trays[t].cols.map((c) => c.v);
/** The first number set down on tray `t`, its ones in column `i`. */
const lay = (t: number, i = 0): Move => (s) => find(s, "num", (x) => cols(x, t).findIndex((c, j) => c !== v(s, t, j)) === i);
/** Digit `k` of the second number (as written) pressed on column `i` of tray `t`. */
const press = (k: number, t: number, i: number): Move => (s) => find(s, `b${k}`, (x) => x.trays[t].cols[i].by !== s.trays[t].cols[i].by);
/** The tile `r` places from the right in column `i`, to column `j`: by default its tens, to the next column. */
const carry = (t: number, i: number, j = i + 1, r = 1): Move => (s) =>
  find(s, `d${t}.${s.trays[t].cols[i].key}.${r}`, (x) => v(x, t, j) !== v(s, t, j));
const tip = (t: number, u: number): Move => (s) => find(s, `grip${t}`, (x) => !!x.trays[u].got && cols(x, u).join() !== cols(s, u).join());
/** The 0 that is digit `k` of the second number into column `i` of tray `t`. */
const zero = (k: number, t: number, i = 0): Move => (s) =>
  find(s, `b${k}`, (x) => x.trays[t].zeros.length > s.trays[t].zeros.length && x.trays[t].zeros.at(-1)!.at === i);
const play = (s: S, ...moves: Move[]) => moves.reduce((x, m) => m(x).to, s);
const stepsOf = (s: S, ...moves: Move[]) => moves.map((m) => { const d = m(s); s = d.to; return d.step === "move" ? "move" : d.step.skill; });

describe("Multiply", () => {
  it("has the first number standing where there is one digit to multiply by", () => {
    expect(cols(start("407", "3"), 0).slice(0, 4)).toEqual(["7", "0", "4", ""]);
    expect(multiplication.drops(start("407", "3")).some((d) => d.piece === "num")).toBe(false);
    expect(value(start("407", "3"))).toBe("407");
  });
  it("multiplies by one digit, every step its skill's", () => {
    const moves = [press(0, 0, 0), press(0, 0, 1), carry(0, 0), carry(0, 1)];
    expect(value(play(start("37", "6"), ...moves))).toBe("222");
    expect(stepsOf(start("37", "6"), ...moves)).toEqual(["along.1", "along.1", "along.1", "along.1"]);
    // a 0 inside the number: the carry lands on it
    expect(value(play(start("407", "3"), press(0, 0, 0), press(0, 0, 1), press(0, 0, 2), carry(0, 0), carry(0, 2)))).toBe("1221");
  });
  it("along.1: a number of two figures left standing reads long; the ones carried instead, or too far, go wrong", () => {
    const s = play(start("23", "4"), press(0, 0, 0), press(0, 0, 1));
    expect(value(s)).toBe("812");
    expect(value(play(s, carry(0, 0, 1, 0)))).toBe("101");
    expect(value(play(s, carry(0, 0)))).toBe("92");
    expect(value(play(s, carry(0, 0, 2)))).toBe("182");
  });
  it("along.1: what is carried onto a column before it is pressed is multiplied with it", () => {
    expect(value(play(start("23", "4"), press(0, 0, 0), carry(0, 0), press(0, 0, 1)))).toBe("122");
  });
  it("along.1: only the ones multiplied, or a column pressed twice", () => {
    expect(value(play(start("12", "4"), press(0, 0, 0)))).toBe("18");
    expect(value(play(start("12", "4"), press(0, 0, 0), press(0, 0, 0)))).toBe("132");
  });
  it("adds up lines, a line started where the player sets the number down", () => {
    const moves = [lay(1), press(1, 1, 0), press(1, 1, 1), lay(0, 1), press(0, 0, 1), press(0, 0, 2)];
    const s = play(start("12", "23"), ...moves);
    expect([value(s, 0), value(s, 1)]).toEqual(["240", "36"]);
    expect(stepsOf(start("12", "23"), ...moves).slice(0, 3)).toEqual(["line.2", "multiply.1", "along.1"]);
    expect(value(play(s, tip(0, 1)))).toBe("276");
    expect(value(play(s, tip(1, 0)), 0)).toBe("276");
    expect(stepsOf(s, tip(0, 1))).toEqual(["total.1"]);
    // the tens line started in the ones column
    expect(value(play(start("12", "23"), lay(1), press(1, 1, 0), press(1, 1, 1), lay(0), press(0, 0, 0), press(0, 0, 1), tip(0, 1)))).toBe("510");
  });
  it("puts a 0 in the column the player chooses", () => {
    const moves = [lay(1), press(0, 1, 0), press(0, 1, 2), carry(1, 0), carry(1, 2), zero(1, 1)];
    expect(value(play(start("407", "30"), ...moves))).toBe("12210");
    expect(stepsOf(start("407", "30"), ...moves).at(-1)).toBe("multiply.3");
    const s = play(start("12", "30"), lay(1), press(0, 1, 0), press(0, 1, 1));
    expect(value(play(s, zero(1, 1)))).toBe("360");
    expect(value(play(s, zero(1, 1, 1)))).toBe("306");
    expect(cols(find(play(s, zero(1, 1, 1)), "z1.0", () => true).to, 1)).toEqual(cols(s, 1));
  });
  it("takes carried numbers and gives its product away", () => {
    let t: Table = table({ multiplication }, [{ kind: "multiplication", givens: { a: "3", b: "3" } }, { kind: "multiplication" }]);
    const none = t.parts[1].s as S;
    const [a, b] = multiplication.inlets!(none);
    expect(a.put("3.5")).toBe(none);
    expect(b.put("25").trays).toHaveLength(2);
    expect(multiplication.inlets!(a.put("41"))).toHaveLength(2);
    t = { ...t, parts: [{ ...t.parts[0], s: play(t.parts[0].s as S, press(0, 0, 0)) }, t.parts[1]] };
    expect(value(t.parts[0].s as S)).toBe("9");
  });
});
