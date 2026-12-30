import { describe, expect, it } from "vitest";
import { table, tableDrops, type Table } from "../table";
import { rounding } from "./rounding";

type S = ReturnType<typeof rounding.start>;
const start = (x?: string, to?: string) => rounding.start({ x, to });
const value = (s: S) => rounding.outlets!(s)[0]?.value;

/** Where a move goes: the wheel of a place, or the box. */
const PLACE = { ones: 0, tens: 1, hundreds: 2, thousands: 3, tenThousands: 4, hundredThousands: 5 };
type Move = ["peg", number] | ["cup", number, number | "box"] | ["wipe", number];

/** Play one drop: a new peg on a wheel, the peg in a cup on a wheel or into the box, or the squeegee left of so many. */
function go(s: S, m: Move): S {
  const all = rounding.drops(s);
  if (m[0] === "wipe") {
    const d = all.filter((x) => x.piece === "squeegee" && x.to.at === m[1]);
    expect(d.length, `squeegee to ${m[1]}`).toBe(1);
    return d[0].to;
  }
  const piece = m[0] === "peg" ? `peg${s.pegs}` : s.cups[m[1]][0];
  const zoned = all.filter((x) => x.piece === piece);
  // the drops of one piece come wheel by wheel from the ones, then the box
  const to = m[0] === "peg" ? m[1] : m[2];
  const d = zoned[to === "box" ? s.r.length : to];
  expect(d, `${m.join(" ")}`).toBeDefined();
  return d.to;
}
const play = (x: string, to: string, moves: Move[]) => moves.reduce(go, start(x, to));
const { ones, tens, hundreds, thousands, tenThousands } = PLACE;

/** The whole carry of a peg from wheel `from` up to wheel `to`. */
const carry = (from: number, to: number): Move[] => Array.from({ length: to - from }, (_, i) => ["cup", from + i, from + i + 1]);

describe("Round", () => {
  it("goes up and clears what comes after", () => {
    expect(value(play("47", "10", [["peg", tens], ["wipe", 1]]))).toBe("50");
    expect(value(play("43", "10", [["wipe", 1]]))).toBe("40");
    expect(value(play("805", "100", [["wipe", 2]]))).toBe("800");
    expect(value(play("62815", "1000", [["peg", thousands], ["wipe", 3]]))).toBe("63000");
  });
  it("carries through 9s into a new digit", () => {
    expect(value(play("9950", "100", [["wipe", 2], ["peg", hundreds], ...carry(hundreds, tenThousands)]))).toBe("10000");
    expect(value(play("99950", "100", [["wipe", 2], ["peg", hundreds], ...carry(hundreds, 5)]))).toBe("100000");
    expect(value(play("99995", "10", [["wipe", 1], ["peg", tens], ...carry(tens, 5)]))).toBe("100000");
    expect(value(play("96", "10", [["peg", tens], ["wipe", 1], ...carry(tens, hundreds)]))).toBe("100");
    expect(value(play("50000", "10000", [["wipe", 4]]))).toBe("50000");
  });
  it("records whose step each drop is", () => {
    const s = start("99", "10");
    expect(rounding.drops(s).find((d) => d.piece === "peg0")!.step).toEqual({ skill: "up.2" });
    expect(rounding.drops(s).find((d) => d.piece === "squeegee")!.step).toEqual({ skill: "round.1" });
    const up = go(s, ["peg", tens]);
    const cup = rounding.drops(up).filter((d) => d.piece === "peg0");
    expect(cup.map((d) => d.step)).toEqual([...up.r.map(() => ({ skill: "group40.1" })), "move"]);
    expect(rounding.drops(go(s, ["wipe", 1])).find((d) => d.to.at === 0)!.step).toBe("move");
  });

  // wrong ways, each left as it was done
  it("round.1: the wrong digit judged", () => {
    // 4 is the digit after the hundreds of 2349; going by the 9 gives 2400
    expect(value(play("2349", "100", [["peg", hundreds], ["wipe", 2]]))).toBe("2400");
  });
  it("round.1: rounded in several steps", () => {
    expect(value(play("2349", "100", [["peg", tens], ["wipe", 1], ["peg", hundreds], ["wipe", 2]]))).toBe("2400");
  });
  it("round.1: later digits left, or one too many cleared", () => {
    expect(value(play("2371", "100", [["peg", hundreds], ["wipe", 1]]))).toBe("2470");
    expect(value(play("2371", "100", [["peg", hundreds], ["wipe", 3]]))).toBe("2000");
  });
  it("up.2: the peg on the wrong wheel", () => {
    expect(value(play("47", "10", [["peg", ones], ["wipe", 1]]))).toBe("40");
  });
  it("group40.1: not carried, or carried to the wrong wheel", () => {
    const left = play("96", "10", [["wipe", 1], ["peg", tens]]);
    expect(value(left)).toBe("0");
    expect(left.cups[tens]).toHaveLength(1);
    expect(value(play("995", "10", [["wipe", 1], ["peg", tens], ["cup", tens, thousands]]))).toBe("1900");
  });

  it("restores nothing when the squeegee is pushed back, and lets a peg be put away", () => {
    const s = play("47", "10", [["wipe", 2], ["wipe", 0]]);
    expect(value(s)).toBe("0");
    expect(value(play("99", "10", [["peg", tens], ["cup", tens, "box"]]))).toBe("9");
    expect(play("99", "10", [["peg", tens], ["cup", tens, "box"]]).cups.flat()).toEqual([]);
  });
  it("keeps a peg in its cup when the carry rolls the same wheel again", () => {
    const s = play("9", "10", [["peg", ones], ["cup", ones, tens]]);
    expect(value(s)).toBe("10");
  });

  it("offers nothing to move until it has its number", () => {
    expect(rounding.drops(start(undefined, "10"))).toEqual([]);
    expect(value(start(undefined, "10"))).toBeUndefined();
  });
  it("takes carried numbers and gives its own away", () => {
    const [x, to] = rounding.inlets!(rounding.start({}));
    const s = to.put("100");
    expect(x.put("9950")).toMatchObject({ x: "9950", r: [0, 5, 9, 9, 0] });
    expect(s.to).toBe("100");
    expect(to.put("7").to).toBeUndefined();
    expect(x.put("3.5").x).toBeUndefined();
    expect(rounding.inlets!(start("47", "10"))).toEqual([]);
    let t: Table = table({ rounding }, [{ kind: "rounding", givens: { x: "47", to: "10" } }, { kind: "rounding" }]);
    t = tableDrops({ rounding }, t).find((d) => d.piece === "p0.peg0" && (d.to.parts[0].s as S).r[1] === 5)!.to;
    expect(t.log.at(-1)!.step).toEqual({ skill: "up.2" });
    expect(value(t.parts[0].s as S)).toBe("57");
  });
});
