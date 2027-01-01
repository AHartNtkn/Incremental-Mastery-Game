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
/** Digit `d` from the rack put on the right half of column `i` of tray `t`, or with `left` on its left. */
const put = (d: number, i: number, t = 0, left = false): Move => (s) =>
  find(s, s.digits.ids[d], (x) => v(x, t, i) !== v(s, t, i) && !!x.trays[t].cols[i][left ? "hi" : "lo"] && !s.trays[t].cols[i][left ? "hi" : "lo"]);
/** A times fact put on column `i`. */
const fact = (n: number, i: number, t = 0): Move[] => [...(n >= 10 ? [put(Math.floor(n / 10), i, t, true)] : []), ...(n % 10 ? [put(n % 10, i, t)] : [])];
/** The tile `r` places from the right in column `i`, to column `j`: by default its tens, to the next column. */
const carry = (t: number, i: number, j = i + 1, r = 1): Move => (s) =>
  find(s, `d${t}.${s.trays[t].cols[i].key}.${r}`, (x) => v(x, t, j) !== v(s, t, j));
const tip = (t: number, u: number): Move => (s) => find(s, `grip${t}`, (x) => !!x.trays[u].got && cols(x, u).join() !== cols(s, u).join());
/** Digit `k` of the second number into tray `t`'s socket. */
const socket = (k: number, t: number): Move => (s) => find(s, `b${k}`, (x) => x.trays[t].m === k);
/** The 0 that is digit `k` of the second number into column `i` of tray `t`. */
const zero = (k: number, t: number, i = 0): Move => (s) =>
  find(s, `b${k}`, (x) => x.trays[t].zeros.length > s.trays[t].zeros.length && x.trays[t].zeros.at(-1)!.at === i);
const play = (s: S, ...moves: Move[]) => moves.reduce((x, m) => m(x).to, s);
const stepsOf = (s: S, ...moves: Move[]) => moves.map((m) => { const d = m(s); s = d.to; return d.step === "move" ? "move" : d.step.skill; });

describe("Multiply", () => {
  it("starts with nothing worked out", () => {
    expect(cols(start("407", "3"), 0).join("")).toBe("");
    expect(multiplication.outlets!(start("407", "3"))).toEqual([]);
  });
  // 37 × 6: 42, its 4 on to 18, and the 2 of 22 on
  it("multiplies by one digit: the facts are the player's, a carried figure is added", () => {
    const moves = [...fact(42, 0), carry(0, 0), ...fact(18, 1), carry(0, 1)];
    expect(value(play(start("37", "6"), ...moves))).toBe("222");
    expect(stepsOf(start("37", "6"), ...moves)).toEqual(Array(6).fill("along.1"));
  });
  it("along.1: a wrong fact, a carry forgotten or the ones carried carries on to the end", () => {
    expect(value(play(start("37", "6"), ...fact(42, 0), ...fact(18, 1)))).toBe("1842");
    expect(value(play(start("37", "6"), ...fact(48, 0), carry(0, 0), ...fact(18, 1), carry(0, 1)))).toBe("228");
    expect(value(play(start("37", "6"), ...fact(42, 0), carry(0, 0, 1, 0), ...fact(18, 1), carry(0, 1)))).toBe("204");
  });
  it("gives no way to add a digit over and over", () => {
    const has = (s: S, piece: string) => multiplication.drops(s).filter((d) => d.piece === piece && d.step !== "move");
    // a column takes one right figure
    const s = play(start("15", "6"), put(5, 0));
    expect(has(s, s.digits.ids[5]).every((d) => d.to.trays[0].cols[0].v === "5" || d.to.trays[0].cols[0].v === "55")).toBe(true);
    // and once it has given a figure away takes no more, while the one it went to takes no second
    const gone = play(s, carry(0, 0, 1, 0));
    expect(has(gone, gone.digits.ids[5]).every((d) => d.to.trays[0].cols[0].v === "")).toBe(true);
    const two = play(gone, put(5, 2));
    expect(has(two, `d0.${two.trays[0].cols[2].key}.0`).every((d) => d.to.trays[0].cols[1].v === "5")).toBe(true);
  });
  it("lets a digit be thrown back", () => {
    const s = play(start("12", "4"), put(8, 0));
    expect(find(s, "d0.0.0", (x) => cols(x, 0).join("") === "").step).toBe("move");
    expect(s.digits.ids[8]).not.toBe(start("12", "4").digits.ids[8]);
  });
  it("adds up lines, each started where its first digit is put", () => {
    // 12 × 23: 36, and 240
    const moves = [socket(1, 1), put(6, 0, 1), put(3, 1, 1), socket(0, 0), put(4, 1, 0), put(2, 2, 0)];
    const s = play(start("12", "23"), ...moves);
    expect([value(s, 0), value(s, 1)]).toEqual(["240", "36"]);
    expect(stepsOf(start("12", "23"), ...moves).slice(0, 3)).toEqual(["multiply.1", "digitproduct.1", "along.1"]);
    expect(value(play(s, tip(0, 1)))).toBe("276");
    expect(value(play(s, tip(1, 0)), 0)).toBe("276");
    expect(stepsOf(s, tip(0, 1))).toEqual(["multiply.1"]);
  });
  it("puts a 0 in the column the player chooses", () => {
    const s = play(start("12", "30"), socket(0, 1), put(6, 0, 1), put(3, 1, 1));
    expect(value(play(s, zero(1, 1)))).toBe("360");
    expect(value(play(s, zero(1, 1, 1)))).toBe("306");
    expect(stepsOf(s, zero(1, 1))).toEqual(["multiply.3"]);
    expect(cols(find(play(s, zero(1, 1, 1)), "z1.0", () => true).to, 1)).toEqual(cols(s, 1));
  });
  it("takes carried numbers and gives its product away", () => {
    let t: Table = table({ multiplication }, [{ kind: "multiplication", givens: { a: "3", b: "3" } }, { kind: "multiplication" }]);
    const none = t.parts[1].s as S;
    const [a, b] = multiplication.inlets!(none);
    expect(a.put("3.5")).toBe(none);
    expect(b.put("25").trays).toHaveLength(2);
    expect(multiplication.inlets!(a.put("41"))).toHaveLength(2);
    t = { ...t, parts: [{ ...t.parts[0], s: play(t.parts[0].s as S, put(9, 0)) }, t.parts[1]] };
    expect(value(t.parts[0].s as S)).toBe("9");
  });
});
