import { describe, expect, it } from "vitest";
import { foldCheck } from "./fold_check";
import { mirrorPicture as k, type Mirror } from "./mirror_picture";

const start = (...rows: string[]) => k.start({ rows });
const whole = (s: Mirror) => k.outlets!(s)[0].value as string[];
/** The well at (row, column of the whole row). */
const at = (s: Mirror, r: number, c: number) => r * 2 * s.half![0].length + c;
/** The copy lying on the given marble in a well. */
const copy = (s: Mirror, home: number) => k.drops(s).find((d) => d.piece.startsWith(`c${home}-`) && !Object.values(s.placed).some(([h, c]) => d.piece === `c${h}-${c}`))!.piece;
/** The one drop of `piece` that is let go in well `to`. */
function carry(s: Mirror, piece: string, to: number) {
  const found = k.drops(s).filter((d) => d.piece === piece && d.to.placed[to] && piece === `c${d.to.placed[to].join("-")}` && d.zone!.w < 80);
  expect(found.length, `${piece} to ${to}`).toBe(1);
  return found[0];
}
/** Moves as [row, column of the marble, column it is set in]. */
function play(s: Mirror, moves: [number, number, number][]) {
  for (const [r, from, to] of moves) {
    const d = carry(s, copy(s, at(s, r, from)), at(s, r, to));
    expect(d.step).toEqual({ skill: "mirror.1", part: true });
    s = d.to;
  }
  return s;
}
/** Every marble of the given half across, the same distance from the fold. */
const solution = (s: Mirror) => s.half!.flatMap((row, r) => [...row].flatMap((c, x): [number, number, number][] => {
  const col = x + (s.side === "left" ? 0 : row.length);
  return c === "1" ? [[r, col, 2 * row.length - 1 - col]] : [];
}));
const mirrored = (s: Mirror) => s.half!.map((r) => {
  const other = [...r].reverse().join("");
  return s.side === "left" ? `${r}|${other}` : `${other}|${r}`;
});

describe("mirror", () => {
  it("every sample picture, solved", () => {
    for (const g of k.samples) {
      const s = k.start(g), done = play(s, solution(s));
      expect(whole(done)).toEqual(mirrored(s));
      expect(Object.keys(done.placed).length).toBe(solution(s).length);
    }
  });
  it("a small one, written out, and Fold takes it", () => {
    let s = start("11|00", "01|00", "10|00", "11|00");
    s = play(s, [[0, 1, 2], [0, 0, 3], [1, 1, 2], [2, 0, 3], [3, 1, 2], [3, 0, 3]]);
    expect(whole(s)).toEqual(["11|11", "01|10", "10|01", "11|11"]);
    const fold = foldCheck.inlets!(foldCheck.start({})).find((n) => n.type === "picture")!;
    expect(fold.put(whole(s))).toEqual(foldCheck.start({ rows: whole(s) }));
  });
  it("a half given on the right", () => {
    const s = start("000|100", "000|010", "000|001", "000|011");
    expect(s.side).toBe("right");
    expect(whole(play(s, solution(s)))).toEqual(["001|100", "010|010", "100|001", "110|011"]);
  });
  it("wrong flip: a row slid across unreversed is taken as readily", () => {
    const s = play(start("110|000"), [[0, 0, 3], [0, 1, 4]]);
    expect(whole(s)).toEqual(["110|110"]);
  });
  it("wrong mirror: rows forgotten stay bare", () => {
    const s = play(start("10|00", "01|00", "00|00", "11|00"), [[0, 0, 3]]);
    expect(whole(s)).toEqual(["10|01", "01|00", "00|00", "11|00"]);
  });
  it("wrong: a marble may go in another row", () => {
    const s = start("10|00", "00|00");
    expect(whole(carry(s, copy(s, 0), at(s, 1, 2)).to)).toEqual(["10|00", "00|10"]);
  });
});

describe("taking back and changing", () => {
  it("the original stays, and every bare well is open to every copy", () => {
    const s = start("11|00", "00|00", "00|00", "00|00");
    expect(k.drops(s).length).toBe(2 * 8);
    const one = play(s, [[0, 0, 3]]);
    expect(one.half).toEqual(s.half);
    expect(k.drops(one).some((d) => d.piece === copy(one, 0))).toBe(true);
  });
  it("a set-down marble moves or goes back", () => {
    let s = play(start("11|00"), [[0, 0, 2]]);
    const piece = `c${s.placed[2].join("-")}`;
    s = carry(s, piece, 3).to;
    expect(whole(s)).toEqual(["11|01"]);
    const back = k.drops(s).find((d) => d.piece === piece && d.step === "move")!;
    expect(back.to).toEqual(start("11|00"));
  });
  it("a filled well takes the newcomer in place of what it held", () => {
    const s = play(start("11|00"), [[0, 0, 2], [0, 1, 2]]);
    expect(whole(s)).toEqual(["11|10"]);
    expect(Object.keys(s.placed).length).toBe(1);
  });
  it("a missing picture is carried in", () => {
    const empty = k.start({});
    expect(empty.half).toBeUndefined();
    expect(k.drops(empty)).toEqual([]);
    expect(k.outlets!(empty)).toEqual([]);
    expect(k.inlets!(empty)[0].put(["10|00"])).toEqual(start("10|00"));
    expect(k.inlets!(start("10|00"))).toEqual([]);
  });
  it("fits whatever is carried in", () => {
    for (const g of [{}, ...k.samples, { rows: Array(7).fill("111111|000000") }]) {
      const z = k.size(k.start(g));
      expect(z.w).toBeLessThanOrEqual(776);
      expect(z.h).toBeLessThanOrEqual(404);
    }
  });
});
