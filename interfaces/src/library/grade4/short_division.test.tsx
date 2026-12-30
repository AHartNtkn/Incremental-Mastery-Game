import { describe, expect, it } from "vitest";
import { table, tableDrops, type Table, type TableDrop } from "../table";
import { shortDivision } from "./short_division";

const kinds = { "short-division": shortDivision };
type S = ReturnType<typeof shortDivision.start>;
const start = (n?: string, d?: string) => shortDivision.start({ n, d });
const result = (s: S) => shortDivision.outlets!(s).map((o) => o.value);

/** A move: a blind pulled to some rows; a tray tile or the tile at a place set down at a place, or put away. */
type Move = ["pull", number, number | null] | ["tile", number | string, string];
function find(s: S, [kind, what, to]: Move) {
  const piece = kind === "pull" ? `bar${what}`
    : typeof what === "number" ? `n${what}.${s.made[what]}`
    : `n${s.tiles[what].d}.${s.tiles[what].k}`;
  const id = piece.slice(1);
  const found = shortDivision.drops(s).filter((x) => {
    if (x.piece !== piece) return false;
    if (kind === "pull") return x.to.rows[what as number] === to;
    const at = Object.entries(x.to.tiles).find(([, t]) => `${t.d}.${t.k}` === id)?.[0];
    return (at ?? "tray") === to;
  });
  expect(found.length, `${kind} ${what} ${to}`).toBe(1);
  return found[0];
}
const go = (s: S, m: Move) => find(s, m).to;
const play = (n: string, d: string, moves: Move[]) => moves.reduce(go, start(n, d));
/** A whole right solution, move by move. */
function solve(n: string, d: number): Move[] {
  const moves: Move[] = [];
  let left = 0;
  [...n].forEach((c, k) => {
    const here = left * 10 + Number(c), q = Math.floor(here / d);
    // a 0 in front may be left blank; inside the quotient it has to be put
    if (q || Number(n.slice(0, k + 1)) >= d || k === n.length - 1) moves.push(["pull", k, q]);
    left = here - q * d;
    if (!left) return;
    moves.push(["tile", left, `l${k}`]);
    if (k < n.length - 1) moves.push(["tile", `l${k}`, `p${k + 1}`]);
  });
  return moves;
}

describe("Divide by one digit", () => {
  it.each([["52", 4], ["99999", 7], ["8", 9], ["1", 1], ["08", 3], ["100", 9], ["90009", 9], ["407", 2], ["401", 1], ["99999", 1]] as const)(
    "%s by %i", (n, d) => {
      expect(result(play(n, String(d), solve(n, d)))).toEqual([String(Math.floor(Number(n) / d)), String(Number(n) % d)]);
    });

  it("leaves an untouched roller blank, and closes up a blank inside the quotient", () => {
    expect(result(start("401", "1"))).toEqual(["0"]); // only what is left: there is no quotient yet
    expect(result(play("401", "1", [["pull", 0, 4], ["pull", 2, 1]]))).toEqual(["41", "0"]);
    expect(result(play("401", "1", [["pull", 0, 4], ["pull", 1, 0], ["pull", 2, 1]]))).toEqual(["401", "0"]);
    expect(find(play("52", "4", [["pull", 0, 1]]), ["pull", 0, null]).step).toBe("move");
  });
  it("sets a rack digit straight in front of a digit", () => {
    const x = find(start("52", "4"), ["tile", 1, "p1"]);
    expect(x.step).toEqual({ skill: "bring.2" });
    expect(x.to.tiles).toEqual({ p1: { d: 1, k: 0 } });
  });
  it("records the step of each skill", () => {
    let s = start("52", "4");
    const steps = solve("52", 4).map((m) => { const x = find(s, m); s = x.to; return x.step === "move" ? "move" : x.step.skill; });
    expect(steps).toEqual(["fits:abc", "bring.1", "bring.2", "fits:abc"]);
  });
  it("fits:abc: too few or too many rows are left as pulled", () => {
    expect(result(play("52", "4", [["pull", 0, 2]]))).toEqual(["2", "0"]);
    expect(result(play("8", "9", [["pull", 0, 9]]))).toEqual(["9", "0"]);
  });
  it("bring.1: a wrong tile for what is left", () => {
    const s = play("52", "4", [["pull", 0, 1], ["tile", 2, "l0"], ["tile", "l0", "p1"], ["pull", 1, 5], ["tile", 2, "l1"]]);
    expect(result(s)).toEqual(["15", "2"]);
  });
  it("bring.2: what is left taken before the wrong digit, or not at all", () => {
    const s = play("932", "4", [["pull", 0, 2], ["tile", 1, "l0"]]);
    expect(find(s, ["tile", "l0", "p2"]).step).toEqual({ skill: "bring.2" });
    expect(find(s, ["tile", "l0", "p0"]).step).toEqual({ skill: "bring.2" });
    expect(result(play("932", "4", [["pull", 0, 2], ["pull", 1, 0 + 3], ["pull", 2, 8]]))).toEqual(["238", "0"]);
  });

  it("takes up again what was put down", () => {
    let s = play("52", "4", [["pull", 0, 3], ["pull", 0, null], ["tile", 1, "l0"], ["tile", "l0", "p1"]]);
    expect(s.rows).toEqual([null, null]);
    expect(find(s, ["tile", "p1", "l0"]).step).toBe("move");
    s = go(s, ["tile", "p1", "tray"]);
    expect(s.tiles).toEqual({});
    // a tile set on another takes its place
    s = play("52", "4", [["tile", 1, "l0"], ["tile", 3, "l0"]]);
    expect(Object.values(s.tiles).map((t) => t.d)).toEqual([3]);
  });

  it("takes carried numbers and gives away the quotient and what is left", () => {
    const [n, d] = shortDivision.inlets!(start());
    expect(n.put("08")).toMatchObject({ n: "08", rows: [null, null] });
    expect(d.put("7").d).toBe("7");
    expect(d.put("12").d).toBeUndefined();
    let t: Table = table(kinds, [{ kind: "short-division", givens: { n: "7", d: "2" } }, { kind: "short-division" }]);
    const drop = (f: (x: TableDrop) => boolean) => tableDrops(kinds, t).find(f)!;
    t = drop((x) => x.piece === "p0.bar0" && (x.to.parts[0].s as S).rows[0] === 3).to;
    t = drop((x) => x.piece === "p0.n1.0" && "l0" in (x.to.parts[0].s as S).tiles).to;
    const outs = shortDivision.outlets!(t.parts[0].s as S);
    expect(outs.map((o) => [o.piece, o.value])).toEqual([["quot", "3"], ["n1.0", "1"]]);
  });
});
