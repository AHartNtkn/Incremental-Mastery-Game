import { describe, expect, it } from "vitest";
import { table, tableDrops, type Drop, type Table, type TableDrop } from "../table";
import { longDivision } from "./long_division";
import { subtraction } from "./subtraction";

type S = ReturnType<typeof longDivision.start>;
const start = (n?: string, d?: string) => longDivision.start({ n, d });
const out = (s: S) => longDivision.outlets!(s).map((o) => o.value);
const col = (s: S) => s.pulled.length - 1;

/** A move: bring a digit down (by its index), try a digit, add the marble over a place to a place, lay a figure in a
 *  place, set the bead on a place. Places count from the column being worked, 0. */
type Move = { down: number } | { cog: number } | { marble: [number, number] } | { lay: [number, number] } | { bead: number };
const P = (down: number): Move => ({ down });
const Q = (cog: number): Move => ({ cog });
const M = (from: number, to: number): Move => ({ marble: [from, to] });
const L = (place: number, d: number): Move => ({ lay: [place, d] });
const B = (bead: number): Move => ({ bead });

function find(s: S, m: Move): Drop<S> {
  const all = longDivision.drops(s);
  let found: Drop<S>[];
  if ("down" in m) found = all.filter((d) => d.piece === `x${m.down}` && d.to.pulled.length > s.pulled.length);
  else if ("cog" in m) found = all.filter((d) => d.piece === s.digits.ids[m.cog] && d.to.digits.laid[`q${col(s)}`]?.id === d.piece);
  else if ("lay" in m) found = all.filter((d) => d.piece === s.digits.ids[m.lay[1]] && d.to.digits.laid[`l${m.lay[0]}`]?.id === d.piece);
  else if ("bead" in m) found = all.filter((d) => d.piece === s.spare && d.to.beads[m.bead] === s.spare);
  else {
    const mb = s.stamp!.marbles.find((x) => x.at === m.marble[0])!;
    // the drop onto a place is the one whose zone is that many columns left of the ones
    const zones = all.filter((d) => d.piece === mb.id).sort((a, b) => b.zone!.x - a.zone!.x);
    found = [zones[m.marble[1]]];
  }
  expect(found.length, JSON.stringify(m)).toBe(1);
  return found[0];
}
const play = (s: S, moves: Move[]) => moves.reduce((a, m) => find(a, m).to, s);
const run = (n: string, d: string, moves: Move[]) => play(start(n, d), moves);
const skill = (s: S, m: Move) => {
  const step = find(s, m).step;
  return step === "move" ? step : step.skill;
};
const stamped = (s: S) => Object.keys(s.stamp!.digits).map(Number).sort((a, b) => b - a).map((i) => s.stamp!.digits[i].d).join("");

/** 9072 ÷ 28 with three guesses too large. */
const LONG: Move[] = [
  P(0), P(1),
  Q(4), M(0, 1), M(1, 2), Q(3), M(0, 1), L(0, 6), B(1), L(1, 0),
  P(2), Q(3), M(0, 1), Q(2), M(0, 1), L(0, 1), B(1), L(1, 1),
  P(3), Q(5), M(0, 1), M(1, 2), Q(4), M(0, 1), M(1, 2), L(0, 0),
];

describe("Divide by a longer number", () => {
  it("84 ÷ 21", () => {
    const s = run("84", "21", [P(0), P(1), Q(4), L(0, 0)]);
    expect(stamped(s)).toBe("84");
    expect(out(s)).toEqual(["4", "0"]);
  });
  it("9072 ÷ 28, with wrong guesses on the way", () => {
    expect(out(run("9072", "28", LONG))).toEqual(["324", "0"]);
  });
  it("a zero in the quotient needs no taking away: 2142 ÷ 21", () => {
    const s = run("2142", "21", [P(0), P(1), Q(1), L(0, 0), P(2), Q(0), P(3), Q(2), L(0, 0)]);
    expect(out(s)).toEqual(["102", "0"]);
  });
  it("three-digit divisors: 9876 ÷ 123 and 2715 ÷ 905, and a number smaller than the divisor", () => {
    // 9876: 987 ÷ 123 = 8 (984) left 3; 36 is smaller: 0
    const a = run("9876", "123", [P(0), P(1), P(2), Q(8), M(0, 1), M(1, 2), L(0, 3), P(3), Q(0)]);
    expect(out(a)).toEqual(["80", "36"]);
    // 2715 = 3 × 905
    const b = run("2715", "905", [P(0), P(1), P(2), P(3), Q(3), M(0, 1), M(2, 3), L(0, 0)]);
    expect(stamped(b)).toBe("2715");
    expect(out(b)).toEqual(["3", "0"]);
    expect(out(run("100", "999", [P(0), P(1), P(2), Q(0)]))).toEqual(["0", "100"]);
    expect(out(run("10", "99", [P(0), P(1), Q(0)]))).toEqual(["0", "10"]);
  });
  it("the largest quotient: 9999 ÷ 10", () => {
    const s = run("9999", "10", [P(0), P(1), Q(9), L(0, 9), P(2), Q(9), L(0, 9), P(3), Q(9), L(0, 9)]);
    expect(out(s)).toEqual(["999", "9"]);
  });

  it("each digit tried has the skill of what is there", () => {
    expect(skill(run("84", "21", [P(0), P(1)]), Q(4))).toBe("estimate.1");
    expect(skill(run("2715", "28", [P(0), P(1), P(2)]), Q(9))).toBe("estimate.2");
    expect(skill(run("84", "84", [P(0), P(1)]), Q(1))).toBe("tooshort.1");
    expect(skill(run("84", "21", [P(0), P(1), Q(5)]), Q(4))).toBe("judged.2");
    expect(skill(run("84", "21", [P(0), P(1), Q(4)]), Q(4))).toBe("move");
  });

  it("divide.2: the second digit brought first", () => {
    const s = start("84", "21");
    expect(skill(s, P(1))).toBe("divide.2");
    expect(out(play(s, [P(1), P(0), Q(2), L(0, 6)]))).toEqual(["2", "6"]);
  });
  it("bring.2: a later digit brought out of order", () => {
    const s = run("9072", "28", LONG.slice(0, 10));
    expect(skill(s, P(3))).toBe("bring.2");
    expect(out(play(s, [P(3)]))).toEqual(["3", "62"]);
  });
  it("tooshort.1: no digit where a 0 belongs leaves the 0 out", () => {
    const s = run("2142", "21", [P(0), P(1), Q(1), L(0, 0), P(2), P(3), Q(2), L(0, 0)]);
    expect(out(s)).toEqual(["12", "0"]);
  });
  it("estimate.1: a guess too small leaves too much", () => {
    expect(out(run("84", "21", [P(0), P(1), Q(3), L(1, 2), L(0, 1)]))).toEqual(["3", "21"]);
  });
  it("estimate.2: 8 where 9 belongs", () => {
    expect(out(run("2715", "28", [P(0), P(1), P(2), Q(8), M(0, 1), L(0, 7), B(1), L(1, 4)]))).toEqual(["8", "47"]);
  });
  it("group22.1: a marble left behind, or added to the wrong place", () => {
    const s = run("9072", "28", [P(0), P(1), Q(3)]);
    expect(stamped(s)).toBe("64");
    expect(s.stamp!.marbles.map((m) => [m.at, m.v])).toEqual([[0, 2]]);
    expect(stamped(play(s, [M(0, 1)]))).toBe("84");
    expect(stamped(play(s, [M(0, 0)]))).toBe("66");
    expect(skill(s, M(0, 1))).toBe("group22.1");
    // ten or more throws another
    const t = run("9072", "28", [P(0), P(1), Q(4), M(0, 1)]);
    expect(stamped(t)).toBe("12");
    expect(t.stamp!.marbles.map((m) => [m.at, m.v])).toEqual([[1, 1]]);
  });
  it("take.1: the ten forgotten", () => {
    const s = run("9072", "28", [P(0), P(1), Q(3), M(0, 1)]);
    expect(skill(s, L(0, 6))).toBe("take.1");
    expect(out(play(s, [L(0, 6), L(1, 1)]))).toEqual(["3", "16"]);
  });
  it("judged.2: a guess too large kept and taken away gives nonsense", () => {
    expect(out(run("84", "21", [P(0), P(1), Q(5), M(1, 2), L(0, 9), B(1), L(1, 7)]))[0]).toBe("5");
  });

  it("another digit stamps afresh and clears what was laid; what is put down comes up again", () => {
    let s = run("84", "21", [P(0), P(1), Q(5), L(0, 9), B(1), Q(4)]);
    expect(stamped(s)).toBe("84");
    expect(Object.keys(s.digits.laid)).toEqual(["q1"]);
    expect(s.beads).toEqual({});
    expect(s.digits.ids[5]).toBe("n5.0");
    const back = (piece: string, to: (x: S) => boolean) => longDivision.drops(s).find((d) => d.piece === piece && d.step === "move" && to(d.to))!.to;
    s = play(s, [L(0, 3), B(1)]);
    s = back(s.digits.laid.l0.id, (x) => !x.digits.laid.l0);
    s = back(s.beads[1], (x) => !x.beads[1]);
    expect(Object.keys(s.digits.laid)).toEqual(["q1"]);
    s = back(s.digits.laid.q1.id, (x) => !x.digits.laid.q1);
    expect(s.stamp).toBeUndefined();
    s = back("x1", (x) => x.pulled.length === 1);
    expect(s.work[0].id).toBe("x0");
    expect(find(s, P(1)).to.pulled).toEqual([0, 1]);
  });

  it("takes carried numbers and gives quotient and remainder away", () => {
    const kinds = { longDivision, subtraction };
    let t: Table = table(kinds, [{ kind: "longDivision", givens: { n: "85", d: "21" } }, { kind: "subtraction" }]);
    const drop = (f: (d: TableDrop) => boolean) => { t = tableDrops(kinds, t).find(f)!.to; };
    const s = () => t.parts[0].s as S;
    for (const m of [P(0), P(1), Q(4), L(0, 1)]) t = { ...t, parts: [{ ...t.parts[0], s: find(s(), m).to }, t.parts[1]] };
    expect(out(s())).toEqual(["4", "1"]);
    t = { ...t, open: "p1" };
    drop((d) => d.piece === "card-p0.rem");
    expect(t.parts[1].s).toMatchObject({ a: "1" });
    const [n, d] = longDivision.inlets!(start());
    expect(n.put("407")).toMatchObject({ n: "407" });
    expect(d.put("28")).toMatchObject({ d: "28" });
    expect(d.put("7").d).toBeUndefined();
    expect(n.put("3.5").n).toBeUndefined();
    expect(longDivision.inlets!(start("84", "21"))).toHaveLength(0);
  });
});
