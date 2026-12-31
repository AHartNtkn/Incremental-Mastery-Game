import { describe, expect, it } from "vitest";
import { cable } from "./cable";

type S = ReturnType<typeof cable.start>;
const result = (s: S) => Object.fromEntries(cable.outlets!(s).map((o) => [o.piece, o.value]));
/** The one drop of a piece that leaves what is wanted. */
function drop(s: S, piece: string, want: (to: S) => boolean) {
  const found = cable.drops(s).filter((d) => d.piece === piece && want(d.to));
  expect(new Set(found.map((d) => JSON.stringify(d.to))).size, piece).toBe(1);
  return found[0].to;
}
const look = (s: S, k: number) => (s.at === k ? s : drop(s, "lens", (t) => t.at === k));
const pull = (s: S, k: number, v: number) => drop(look(s, k), "end", (t) => t.n[k] === v);
const squeeze = (s: S, k: number) => drop(look(s, k), `coil${k}.0`, (t) => t.at === k + 1);
const put = (s: S, tile: number, name: string) => drop(s, `loose${tile}.0`, (t) => t.laid[name] === tile);
/** The whole of a right solution of a number whose digits are all given. */
function solve(a: string, b: number): S {
  let s = cable.start({ a, b: String(b) }), over = 0;
  for (let k = 0; k <= a.length; k++) {
    const v = Number(a[a.length - 1 - k] ?? 0) * b + over;
    if (v) s = pull(s, k, v);
    if (v > 9) s = squeeze(s, k);
    over = Math.floor(v / 10);
  }
  return s;
}

describe("Cable", () => {
  it.each([["1", 1], ["305", 7], ["3334", 3], ["1089", 9], ["9999", 9], ["8786", 8]] as const)("%s by %i", (a, b) => {
    expect(result(solve(a, b))).toEqual({ line: String(Number(a) * b) });
  });
  it("hangs only the links that fill no row, until the coils are squeezed and pulled at the next size", () => {
    let s = pull(cable.start({ a: "36", b: "4" }), 0, 24);
    expect(result(s)).toEqual({ line: "4" });
    s = squeeze(s, 0);
    expect(s.came[1]).toBe(2);
    expect(result(pull(s, 1, 12))).toEqual({ line: "24" }); // what waits is not added by itself
  });
  it("gives no cable while a place is empty", () => {
    let s = cable.start({ a: "??", b: "?", tiles: "346", cable: "_58" });
    expect(result(s)).toEqual({});
    s = put(put(put(s, 2, "m"), 1, "0"), 0, "1");
    expect(result(s)).toEqual({ sky: "43", sign: "6", line: "58" });
    expect(result(pull(s, 2, 2)).line).toBe("258");
  });
  it("copies what hangs at a size into the places ringed for it", () => {
    const s = pull(cable.start({ a: "BA7", b: "4" }), 0, 28);
    expect(result(pull(squeeze(s, 0), 1, 34)).line).toBe("48");
  });
  it("squeezes with the window too, and leaves what was pulled at the next size until it is pulled anew", () => {
    let s = pull(cable.start({ a: "47", b: "6", made: "242" }), 0, 42);
    s = look(s, 1);
    expect([s.n[0], s.n[1], s.came[1]]).toEqual([2, 4, 4]);
    expect(result(s)).toEqual({ line: "242" });
  });
  it("plays out what was handed in without a move left in it", () => {
    for (const s of [solve("9999", 9), pull(cable.start({ a: "47", b: "6" }), 0, 3)]) {
      const film = cable.submitted!(s);
      expect(film.length).toBeGreaterThan(10);
      expect(film.flatMap((t) => cable.drops(t))).toEqual([]);
    }
  });
});
