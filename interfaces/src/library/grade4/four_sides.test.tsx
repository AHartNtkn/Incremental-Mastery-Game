import { describe, expect, it } from "vitest";
import { fourSides as k, type State } from "./four_sides";

/** The one drop of `piece` in this state. */
function drop(s: State, piece: string) {
  const found = k.drops(s).filter((d) => d.piece === piece);
  expect(found.length, `${piece} in ${JSON.stringify(s)}`).toBe(1);
  return found[0];
}
/** Shoot these bolts, then pull the lever; what is left is the name on the plate. */
function play(sample: number, bolts: string[]) {
  let s = k.start(k.samples[sample]);
  expect(k.outlets!(s)).toEqual([]);
  for (const b of bolts) {
    const d = drop(s, b);
    expect(d.step).toEqual({ skill: "foursides.1", part: true });
    s = d.to;
  }
  const d = drop(s, "lever");
  expect(d.step).toEqual({ skill: "foursides.1" });
  expect(d.to.down).toBe(true);
  return d.to;
}
const named = (s: State) => k.outlets!(s).map((o) => [o.piece, o.type, o.value]);
const plate = (name: string) => [["plate", "shape", name]];
const [SQUARE, RECTANGLE, RHOMBUS, PARALLELOGRAM, TRAPEZOID, KITE, ONE_RIGHT] = [0, 1, 2, 3, 4, 5, 6];

describe("foursides.1", () => {
  it.each([
    [SQUARE, ["a", "b", "c", "s"], "square"],
    [RECTANGLE, ["a", "b", "s"], "rectangle"],
    [RHOMBUS, ["a", "b", "c"], "rhombus"],
    [PARALLELOGRAM, ["a", "b"], "parallelogram"],
    [TRAPEZOID, ["a", "s"], "trapezoid"],
    [TRAPEZOID, ["b"], "trapezoid"],
    [KITE, [], "other"],
    [KITE, ["c"], "other"],
    [ONE_RIGHT, ["s"], "other"],
  ])("sample %i, bolts %j, is stamped %s", (i, bolts, name) => {
    expect(named(play(i, bolts))).toEqual(plate(name));
  });
  it.each([
    ["a square judged by its look on a corner", SQUARE, ["a", "b", "c"], "rhombus"],
    ["a square given up early", SQUARE, ["a", "b", "s"], "rectangle"],
    ["parallels seen that carry no arrows", KITE, ["a"], "trapezoid"],
    ["ticks on opposite sides read as neighbours", RECTANGLE, ["a", "b", "s", "c"], "square"],
  ])("wrong: %s", (_, i, bolts, name) => {
    expect(named(play(i, bolts))).toEqual(plate(name));
  });
  it("the sixteen settings give six names", () => {
    const count: Record<string, number> = {};
    for (let m = 0; m < 16; m++) {
      const [o] = k.outlets!(play(SQUARE, ["a", "b", "c", "s"].filter((_, i) => m & (1 << i))));
      count[o.value as string] = (count[o.value as string] ?? 0) + 1;
    }
    expect(count).toEqual({ square: 1, rhombus: 1, rectangle: 1, parallelogram: 1, trapezoid: 8, other: 4 });
  });
});

describe("taking back", () => {
  it("a changed bolt lifts the lever and blanks the plate", () => {
    const set = play(SQUARE, ["a"]);
    for (const b of ["a", "b"]) {
      const s = drop(set, b).to;
      expect(s.down).toBe(false);
      expect(k.outlets!(s)).toEqual([]);
    }
    expect(drop(set, "a").to).toEqual(k.start(k.samples[SQUARE]));
  });
  it("the lever can be lifted by hand", () => {
    const d = drop(play(KITE, []), "lever");
    expect(d.step).toBe("move");
    expect(d.to.down).toBe(false);
  });
  it("a missing shape is carried in", () => {
    const empty = k.start({});
    expect(empty.figure).toBeUndefined();
    const [inlet] = k.inlets!(empty);
    expect(inlet.type).toBe("figure");
    expect(inlet.put((k.samples[KITE] as { figure: unknown }).figure)).toEqual(k.start(k.samples[KITE]));
    expect(inlet.put("kite")).toEqual(empty);
  });
});
