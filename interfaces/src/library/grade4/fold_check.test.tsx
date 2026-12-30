import { describe, expect, it } from "vitest";
import { foldCheck as k, type Fold } from "./fold_check";

const start = (...rows: string[]) => k.start({ rows });
/** The one drop of `piece` that leaves what `want` says. */
function drop(s: Fold, piece: string, want: (t: Fold) => boolean) {
  const found = k.drops(s).filter((d) => d.piece === piece && want(d.to));
  expect(found.length, `${piece} in ${JSON.stringify(s)}`).toBe(1);
  return found[0];
}
const carry = (s: Fold, home: number, to: number) => drop(s, `m${home}`, (t) => t.at[home] === to);
const say = (s: Fold, w: "yes" | "no") => drop(s, w, (t) => t.said === w);
function play(s: Fold, moves: [number, number][]) {
  for (const [home, to] of moves) {
    const d = carry(s, home, to);
    expect(d.step).toEqual({ skill: "fold.1", part: true });
    s = d.to;
  }
  return s;
}
/** How many marbles each well holds. */
function held(s: Fold) {
  const n: Record<number, number> = {};
  for (const i of Object.values(s.at)) n[i] = (n[i] ?? 0) + 1;
  return n;
}

describe("fold", () => {
  it("one row that matches, two and three to a side", () => {
    const two = play(start("10|01"), [[0, 3]]);
    expect(held(two)).toEqual({ 3: 2 });
    expect(say(two, "yes").step).toEqual({ skill: "fold.1" });
    const three = play(start("110|011"), [[0, 5], [1, 4]]);
    expect(held(three)).toEqual({ 4: 2, 5: 2 });
    expect(say(three, "yes").to.said).toBe("yes");
  });
  it("one row, one square different: a marble is left alone", () => {
    const s = play(start("110|001"), [[0, 5], [1, 4]]);
    expect(held(s)).toEqual({ 4: 1, 5: 2 });
    expect(say(s, "no").to.said).toBe("no");
  });
  it("wrong: a shifted copy slid across looks paired, and yes is taken as readily as no", () => {
    const s = play(start("110|110"), [[0, 3], [1, 4]]);
    expect(held(s)).toEqual({ 3: 2, 4: 2 });
    expect(say(s, "yes").to.said).toBe("yes");
  });
});

describe("symmetric", () => {
  it("every row matches", () => {
    let s = start("10|01", "01|10", "11|11", "00|00");
    s = play(s, [[0, 3], [5, 6], [9, 10], [8, 11]]);
    expect(held(s)).toEqual({ 3: 2, 6: 2, 10: 2, 11: 2 });
    const d = say(s, "yes");
    expect(d.step).toEqual({ skill: "symmetric.1" });
    expect(k.outlets!(d.to)).toEqual([{ piece: "yes", type: "yesno", value: "yes" }]);
  });
  it("the last row is a shifted copy", () => {
    let s = start("111|111", "111|111", "111|111", "110|110");
    const mirror: [number, number][] = [0, 1, 2].flatMap((r) => [0, 1, 2].map((c): [number, number] => [6 * r + c, 6 * r + 5 - c]));
    s = play(s, [...mirror, [18, 23], [19, 22]]);
    expect(held(s)[21]).toBe(1);
    expect(held(s)[23]).toBe(1);
    expect(say(s, "no").to.said).toBe("no");
  });
  it("wrong: one matching row taken for all", () => {
    const s = play(start("10|01", "10|10", "00|00", "00|00"), [[0, 3]]);
    const d = say(s, "yes");
    expect(d.step).toEqual({ skill: "symmetric.1" });
    expect(held(d.to)).toEqual({ 3: 2, 4: 1, 6: 1 });
  });
});

describe("taking back", () => {
  it("a marble goes home or elsewhere across, never elsewhere on its own side", () => {
    const s = play(start("10|01"), [[0, 2]]);
    expect(carry(s, 0, 3).step).toEqual({ skill: "fold.1", part: true });
    const home = carry(s, 0, 0);
    expect(home.step).toBe("move");
    expect(home.to).toEqual(start("10|01"));
    expect(k.drops(s).some((d) => d.piece === "m0" && d.to.at[0] === 1)).toBe(false);
  });
  it("a token can be swapped or put back", () => {
    const yes = say(start("10|01"), "yes").to;
    expect(say(yes, "no").to.said).toBe("no");
    expect(drop(yes, "yes", (t) => !t.said).step).toBe("move");
  });
  it("a missing picture and a verdict are carried in", () => {
    const empty = k.start({});
    expect(empty.rows).toBeUndefined();
    const [verdict, picture] = k.inlets!(empty);
    expect(picture.put(["10|01"])).toEqual(start("10|01"));
    expect(verdict.put("no")).toEqual({ ...empty, said: "no" });
    expect(k.inlets!(start("10|01")).map((n) => n.type)).toEqual(["yesno"]);
  });
});
