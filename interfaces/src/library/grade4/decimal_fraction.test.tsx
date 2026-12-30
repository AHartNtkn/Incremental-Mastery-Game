import { describe, expect, it } from "vitest";
import { table, tableDrops } from "../table";
import { decimalFraction as K } from "./decimal_fraction";

type S = ReturnType<typeof K.start>;
const results = (s: S) => Object.fromEntries(K.outlets!(s).map((o) => [o.piece, o.value]));
const frac = (top: string, bottom: string) => K.start({ top, bottom });
const dec = (decimal: string) => K.start({ decimal });

/** A move: the cab to a column (or the cart to its siding); a zero from the supply into a column; a digit (by the
 *  column it is in) or the pin to the bin. */
type Move = ["cab", number | null] | ["zero", number] | ["bin", number | "pin"];
function find(s: S, [kind, at]: Move) {
  const found = K.drops(s).filter((d) => {
    if (kind === "cab") return d.piece === "cart" && d.to.cab === at;
    if (kind === "zero") return d.piece === `z${s.made}` && d.to.load[at as number]?.id === `z${s.made}`;
    if (at === "pin") return d.piece === "pin" && d.to.pin === null;
    const x = s.load[at as number]!;
    return d.piece === x.id && !d.to.load.some((y) => y?.id === x.id);
  });
  expect(found.length, `${kind} ${at}`).toBe(1);
  return found[0];
}
const play = (s: S, moves: Move[]) => moves.reduce((a, m) => find(a, m).to, s);
const stepOf = (s: S, m: Move) => find(s, m).step;

describe("fraction to decimal", () => {
  it.each([
    ["7", "10", [["cab", 4], ["zero", 4]], "0.7"],
    ["999", "100", [["cab", 3]], "9.99"],
    ["257", "100", [["cab", 3]], "2.57"],
    ["7", "100", [["cab", 3], ["zero", 4], ["zero", 3]], "0.07"],
    ["45", "100", [["zero", 3], ["cab", 3]], "0.45"],
    ["30", "10", [["cab", 4]], "3.0"],
    ["100", "100", [["cab", 3]], "1.00"],
  ] as [string, string, Move[], string][])("%s/%s", (top, bottom, moves, want) => {
    expect(results(play(frac(top, bottom), moves))).toEqual({ decimal: want });
  });

  it("leaves what a wrong column or a missing zero makes", () => {
    expect(results(play(frac("257", "100"), [["cab", 4]]))).toEqual({ decimal: "25.7" });
    expect(results(play(frac("257", "100"), [["cab", 2]]))).toEqual({ decimal: ".257" });
    expect(results(play(frac("7", "100"), [["cab", 3]]))).toEqual({ decimal: "._7" });
    expect(results(play(frac("7", "100"), [["cab", 3], ["zero", 4]]))).toEqual({ decimal: ".07" });
  });

  it("records todecimal.1, and putting back as a move", () => {
    const s = frac("7", "100");
    expect(stepOf(s, ["cab", 0])).toEqual({ skill: "todecimal.1" });
    expect(stepOf(s, ["zero", 8])).toEqual({ skill: "todecimal.1", part: true });
    const t = play(s, [["cab", 2], ["zero", 0]]);
    expect(stepOf(t, ["bin", 0])).toBe("move");
    expect(stepOf(t, ["cab", null])).toBe("move");
    expect(play(t, [["bin", 0], ["cab", null]]).load).toEqual(s.load);
  });
});

describe("decimal to fraction", () => {
  it.each([
    ["0.3", [["cab", 4], ["bin", "pin"]], "3", "10"],
    ["99.99", [["cab", 3], ["bin", "pin"]], "9999", "100"],
    ["0.07", [["bin", "pin"], ["cab", 3]], "7", "100"],
    ["3.5", [["cab", 4], ["bin", "pin"]], "35", "10"],
    ["12.50", [["cab", 3], ["bin", "pin"]], "1250", "100"],
    ["0.07", [["cab", 3], ["bin", "pin"], ["bin", 3], ["bin", 4]], "7", "100"],
  ] as [string, Move[], string, string][])("%s", (d, moves, top, bottom) => {
    expect(results(play(dec(d), moves))).toEqual({ top, bottom });
  });

  it("leaves what a wrong pull, a pin left in or a digit thrown away makes", () => {
    expect(results(play(dec("0.07"), [["cab", 4], ["bin", "pin"]]))).toEqual({ top: "7", bottom: "10" });
    expect(results(play(dec("0.3"), [["cab", 3], ["bin", "pin"]]))).toEqual({ top: "3", bottom: "100" });
    expect(results(play(dec("99.99"), [["cab", 3]]))).toEqual({ top: "99.99", bottom: "100" });
    expect(results(play(dec("3.5"), [["cab", 4], ["bin", "pin"], ["bin", 5]]))).toEqual({ top: "3", bottom: "10" });
  });

  it("records fromdecimal.1, and takes back from the bin", () => {
    const s = dec("0.3");
    expect(stepOf(s, ["cab", 0])).toEqual({ skill: "fromdecimal.1" });
    expect(stepOf(s, ["bin", "pin"])).toEqual({ skill: "fromdecimal.1", part: true });
    expect(stepOf(s, ["bin", 4])).toEqual({ skill: "fromdecimal.1", part: true });
    const t = play(s, [["bin", "pin"], ["bin", 4]]);
    const back = K.drops(t).find((d) => d.piece === "d0" && d.to.load[4]?.id === "d0")!;
    expect(back.step).toBe("move");
    const pinned = K.drops(back.to).find((d) => d.piece === "pin" && d.to.pin === s.pin)!;
    expect(pinned.step).toBe("move");
    expect(pinned.to.load).toEqual(s.load);
  });
});

describe("on the table", () => {
  it("takes carried values, lets them be changed until work starts, and keeps what it cannot read out", () => {
    let s = K.start({});
    expect(K.inlets!(s).length).toBe(3);
    s = K.inlets!(s)[1].put("100");
    s = K.inlets!(s).find((n) => n.zone.y < 100)!.put("7");
    expect(K.card(s)).toBe("7 / 100");
    s = K.inlets!(s)[0].put("45");
    expect(K.card(s)).toBe("45 / 100");
    expect(K.inlets!(s)[1].put("7")).toBe(s);
    expect(K.inlets!(play(s, [["cab", 3]]))).toEqual([]);
    expect(K.card(K.inlets!(K.start({}))[2].put("3.5"))).toBe("3.5");
  });


  it("carries its results into another of its kind", () => {
    const kinds = { "decimal-fraction": { ...K, scene: true } };
    const t = table(kinds, [{ kind: "decimal-fraction", givens: { decimal: "0.3" } }, { kind: "decimal-fraction", givens: {} }]);
    const carried = tableDrops(kinds, t).filter((d) => d.piece === "p0.bottom" && d.zone);
    expect(carried.map((d) => (d.to.parts[1].s as S).inp)).toContainEqual({ bottom: "1" });
  });
});
