import { describe, expect, it } from "vitest";
import { table, tableDrops, type Kind } from "../table";
import { placeValue } from "./place_value";

type S = ReturnType<typeof placeValue.start>;
const start = (n?: string) => placeValue.start({ n });
const parts = (s: S) => placeValue.outlets!(s).map((o) => o.value);

/** The one drop that takes digit k's cup to notch m, or home under its digit. */
function drop(s: S, k: number, m: number | "home") {
  const found = placeValue.drops(s).filter((d) => d.piece === `cup${k}` && (d.to.at[k] ?? "home") === m);
  expect(found.length, `cup${k} -> ${m}`).toBe(1);
  return found[0];
}
const play = (n: string, moves: [number, number | "home"][]) => moves.reduce((s, [k, m]) => drop(s, k, m).to, start(n));
const steps = (n: string, moves: [number, number | "home"][]) => {
  let s = start(n);
  return moves.map(([k, m]) => { const d = drop(s, k, m); s = d.to; return d.step === "move" ? "move" : d.step.skill; });
};

describe("What digits are worth", () => {
  it("takes a two-digit number apart", () => {
    expect(parts(play("37", [[0, 1], [1, 0]]))).toEqual(["30", "7"]);
    expect(steps("37", [[0, 1], [1, 0]])).toEqual(["worth.1", "apart.2"]);
  });
  it("leaves the zeros inside where they are", () => {
    expect(parts(play("3052", [[0, 3], [2, 1], [3, 0]]))).toEqual(["3000", "50", "2"]);
    expect(parts(play("90407", [[0, 4], [2, 2], [4, 0]]))).toEqual(["90000", "400", "7"]);
    expect(steps("90407", [[0, 4], [2, 2], [4, 0]])).toEqual(["worth.1", "apart.2", "apart.2"]);
  });
  it("takes the largest number apart, in any order", () => {
    expect(parts(play("99999", [[4, 0], [3, 1], [2, 2], [1, 3], [0, 4]]))).toEqual(["90000", "9000", "900", "90", "9"]);
  });
  it("takes the smallest and a number with zeros behind", () => {
    expect(parts(play("10", [[0, 1]]))).toEqual(["10"]);
    expect(parts(play("10000", [[0, 4]]))).toEqual(["10000"]);
  });
  it("counts moving a cup to another notch as worth, and putting it back as nothing", () => {
    expect(steps("37", [[0, 0], [0, 1], [0, "home"], [0, 1], [1, 0], [1, 2]])).toEqual(["worth.1", "worth.1", "move", "worth.1", "apart.2", "worth.1"]);
    expect(parts(play("37", [[0, 1], [0, "home"]]))).toEqual([]);
  });

  // one wrong way for each skill, and each is left as it was done
  it("worth.1: a cup stopped at the wrong notch", () => {
    expect(parts(play("3052", [[0, 2], [2, 1], [3, 0]]))).toEqual(["300", "50", "2"]);
    expect(parts(play("37", [[0, 0], [1, 0]]))).toEqual(["3", "7"]);
  });
  it("apart.2: cups left behind, or a 0 taken for a part", () => {
    expect(parts(play("3052", [[0, 3]]))).toEqual(["3000"]);
    const s = play("407", [[0, 2]]);
    expect(drop(s, 1, 1).step).toEqual({ skill: "apart.2" });
    expect(parts(drop(s, 1, 1).to)).toEqual(["400", "0"]);
  });

  it("rings the digits a problem marks, and takes no drop away for it", () => {
    const marked = placeValue.start({ n: "7377", mark: "0,2" });
    expect(marked.mark).toEqual([0, 2]);
    expect(placeValue.drops(marked).map((d) => d.piece)).toEqual(placeValue.drops(start("7377")).map((d) => d.piece));
    expect(placeValue.start({ n: "37", mark: "5" }).mark).toBeUndefined();
  });

  it("has an inlet while it has no number, and takes a carried one until a cup is pulled", () => {
    expect(placeValue.drops(start())).toEqual([]);
    const s = placeValue.inlets!(start())[0].put("407");
    expect(placeValue.inlets!(s)[0].put("52").n).toBe("52");
    expect(placeValue.inlets!(drop(s, 0, 2).to)).toEqual([]);
    expect(placeValue.inlets!(start("407"))).toEqual([]);
  });
  it("lets each part be carried into another component", () => {
    // a place above the bench that takes a number
    const sink: Kind<{ got?: unknown }> = {
      kind: "sink", name: "Sink", scene: true, skills: {}, start: () => ({}), size: () => ({ w: 100, h: 50 }),
      draw: () => <g />, drops: () => [], card: () => "", samples: [],
      inlets: () => [{ type: "number", zone: { x: 0, y: 0, w: 100, h: 50 }, put: (got) => ({ got }) }],
    };
    const t = table({ "place-value": placeValue, sink }, [{ kind: "sink" }, { kind: "place-value", givens: { n: "37" } }]);
    const down = tableDrops({ "place-value": placeValue, sink }, t).find((d) => d.piece === "p1.cup0" && (d.to.parts[1].s as S).at[0] === 1)!.to;
    const carried = tableDrops({ "place-value": placeValue, sink }, down).filter((d) => d.piece === "p1.part0");
    expect(carried.map((d) => (d.to.parts[0].s as { got?: unknown }).got)).toEqual(["30"]);
    expect(carried[0].to.log.at(-1)!.step).toBe("move");
  });
});
