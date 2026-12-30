import { describe, expect, it } from "vitest";
import { linePlot as k, type State } from "./line_plot";

/** Pull the cap over `mark` to `n` crosses, and say whose step it was. */
function pull(s: State, mark: number, n: number) {
  const found = k.drops(s).filter((d) => d.piece === `cap-${mark}` && d.to.counts[mark] === n);
  expect(found.length, `cap ${mark} to ${n} in ${JSON.stringify(s)}`).toBe(1);
  const step = found[0].step;
  return { s: found[0].to, skill: step === "move" ? "move" : step.skill };
}
/** Pull the caps in turn, each [mark, crosses]. */
function play(givens: Record<string, unknown>, pulls: [number, number][]) {
  let s = k.start(givens);
  const skills: string[] = [];
  for (const [m, n] of pulls) { const r = pull(s, m, n); s = r.s; skills.push(r.skill); }
  return { s, skills };
}
/** The counts over the marks of a finished plot, from the first mark on. */
const plot = (s: State) => Array.from({ length: Number(s.den) }, (_, i) => s.counts[i + 1] ?? 0);
const eighths = ["3", "7", "1", "3", "5", "2", "8", "4", "6"];

describe("line-plot", () => {
  it("starts with nothing worked out", () => {
    const s = k.start({ den: "8", data: eighths });
    expect(s.counts).toEqual({});
    expect(k.drops(s).filter((d) => d.piece.startsWith("cap-")).length).toBe(8 * 9);
  });

  it("plays whole plots (over.1)", () => {
    const small = play({ den: "2", data: ["2", "1"] }, [[1, 1], [2, 1]]);
    expect(plot(small.s)).toEqual([1, 1]);
    expect(small.skills).toEqual(["over.1", "over.1"]);
    const big = play({ den: "8", data: eighths }, [[1, 1], [2, 1], [3, 2], [4, 1], [5, 1], [6, 1], [7, 1], [8, 1]]);
    expect(plot(big.s)).toEqual([1, 1, 2, 1, 1, 1, 1, 1]);
    expect(plot(play({ den: "8", data: Array(9).fill("5") }, [[5, 9]]).s)).toEqual([0, 0, 0, 0, 9, 0, 0, 0]);
    expect(plot(play({ den: "4", data: ["1", "4", "4", "2", "1", "4"] }, [[1, 2], [2, 1], [4, 3]]).s)).toEqual([2, 1, 0, 3]);
  });

  it("counts one mark (howmany.1), with a cap over that mark only", () => {
    const r = play({ den: "8", data: ["3", "5", "3", "8", "3", "5", "3"], mark: "3" }, [[3, 4]]);
    expect(r.skills).toEqual(["howmany.1"]);
    expect(plot(r.s)).toEqual([0, 0, 4, 0, 0, 0, 0, 0]);
    expect(new Set(k.drops(r.s).filter((d) => d.piece.startsWith("cap-")).map((d) => d.piece))).toEqual(new Set(["cap-3"]));
  });

  it("lets a measurement be missed or counted twice (howmany.1)", () => {
    const g = { den: "8", data: ["3", "5", "3", "8", "3"], mark: "3" };
    expect(play(g, [[3, 2]]).s.counts[3]).toBe(2);
    expect(play(g, [[3, 4]]).s.counts[3]).toBe(4);
  });

  it("lets a mark be skipped or a count stand over its neighbour (over.1)", () => {
    const g = { den: "4", data: ["1", "3", "3"] };
    expect(plot(play(g, [[1, 1]]).s)).toEqual([1, 0, 0, 0]);
    expect(plot(play(g, [[1, 1], [2, 2]]).s)).toEqual([1, 2, 0, 0]);
  });

  it("lets a column be changed and taken back, and a card be nudged", () => {
    const { s } = play({ den: "4", data: ["1", "3"] }, [[1, 2]]);
    expect(pull(s, 1, 1).skill).toBe("over.1");
    expect(pull(s, 1, 0).skill).toBe("move");
    const nudge = k.drops(s).find((d) => d.piece === "m-1")!;
    expect(nudge).toMatchObject({ step: "move", to: { down: [1] } });
    expect(k.drops(nudge.to).find((d) => d.piece === "m-1")!.to.down).toEqual([]);
  });

  it("offers each mark's top number, and takes carried values into empty places", () => {
    expect(k.outlets!(k.start({ den: "4", data: ["1", "3"] })).map((o) => o.value)).toEqual(["1", "2", "3", "4"]);
    let s = k.start({ data: ["1", ""], mark: "" });
    expect(k.drops(s).some((d) => d.piece.startsWith("cap-"))).toBe(false);
    const put = (x: State, i: number, v: string) => k.inlets!(x)[i].put(v);
    expect(k.inlets!(s).length).toBe(3);
    s = put(s, 0, "3");
    s = put(s, 1, "4");
    s = put(s, 2, "3");
    expect(s).toMatchObject({ den: "4", data: ["1", "3"], mark: "3" });
    s = pull(s, 3, 1).s;
    // a wrong value can be replaced, and a new mark starts its column over
    expect(put(s, 2, "1")).toMatchObject({ mark: "1", counts: {} });
  });
});
