import { describe, expect, it } from "vitest";
import { table, tableDrops, type Kind } from "../table";
import { placeValue } from "./place_value";

type S = ReturnType<typeof placeValue.start>;
const start = (n?: string, mark?: string) => placeValue.start({ n, mark });
const parts = (s: S) => placeValue.outlets!(s).map((o) => o.value);
const one = (s: S, piece: string, k: number) => {
  const found = placeValue.drops(s).filter((d) => d.piece === piece && d.to.z[k] !== s.z[k]);
  expect(found.length, `${piece} on ${k}`).toBe(1);
  return found[0];
};
const down = (k: number) => (s: S) => one(s, `digit${k}`, k);
const zero = (k: number) => (s: S) => one(s, "coin", k);
const off = (k: number) => (s: S) => one(s, `zero${k}`, k);
type Move = ReturnType<typeof down>;
const play = (s: S, ...moves: Move[]) => moves.reduce((x, m) => m(x).to, s);
const steps = (s: S, ...moves: Move[]) => moves.map((m) => { const d = m(s); s = d.to; return d.step === "move" ? "move" : d.step.skill; });
const worth = (k: number, z: number) => [down(k), ...Array.from({ length: z }, () => zero(k))];

describe("What digits are worth", () => {
  it("makes each digit's worth from 0s the player lays", () => {
    expect(parts(play(start("37"), ...worth(0, 1), ...worth(1, 0)))).toEqual(["30", "7"]);
    expect(steps(start("37"), ...worth(0, 1), ...worth(1, 0))).toEqual(["worth.1", "worth.1", "worth.1"]);
    // only where the whole number is being taken apart is going on to the next digit that skill's step
    expect(steps(placeValue.start({ n: "37", apart: "yes" }), ...worth(0, 1), ...worth(1, 0))).toEqual(["worth.1", "worth.1", "apart.2"]);
    expect(parts(play(start("90407"), ...worth(0, 4), ...worth(2, 2), ...worth(4, 0)))).toEqual(["90000", "400", "7"]);
  });
  it("lays two 0s at once from the pile of pairs, as far as the most there can be", () => {
    const two = (s: S) => one(s, "coin2", 0);
    expect(parts(play(start("47305"), down(0), two, two))).toEqual(["40000"]);
    expect(placeValue.drops(play(start("47305"), down(0), two, two)).some((d) => d.piece === "coin2")).toBe(false);
  });
  it("takes a 0 off again, and the digit back", () => {
    expect(parts(play(start("37"), ...worth(0, 2), off(0)))).toEqual(["30"]);
    const s = play(start("37"), down(0));
    expect(parts(placeValue.drops(s).find((d) => d.piece === "lead0")!.to)).toEqual([]);
  });
  it("lets a worth be wrong: a 0 too few or too many", () => {
    expect(parts(play(start("3052"), ...worth(0, 2)))).toEqual(["300"]);
    expect(parts(play(start("37"), ...worth(0, 5)))).toEqual(["300000"]);
    expect(placeValue.drops(play(start("37"), ...worth(0, 5))).some((d) => d.piece === "coin")).toBe(false);
  });
  it("rings the digits a problem marks, and takes no drop away for it", () => {
    expect(start("7377", "0,2").mark).toEqual([0, 2]);
    expect(placeValue.drops(start("7377", "0,2")).map((d) => d.piece)).toEqual(placeValue.drops(start("7377")).map((d) => d.piece));
  });
  it("has an inlet while it has no number, and takes a carried one until a digit is taken down", () => {
    expect(placeValue.drops(start())).toEqual([]);
    const s = placeValue.inlets!(start())[0].put("407");
    expect(placeValue.inlets!(s)[0].put("52").n).toBe("52");
    expect(placeValue.inlets!(play(s, down(0)))).toEqual([]);
  });
  it("lets each part be carried into another component", () => {
    const sink: Kind<{ got?: unknown }> = {
      kind: "sink", name: "Sink", scene: true, skills: {}, start: () => ({}), size: () => ({ w: 100, h: 50 }),
      draw: () => <g />, drops: () => [], card: () => "", samples: [],
      inlets: () => [{ type: "number", zone: { x: 0, y: 0, w: 100, h: 50 }, put: (got) => ({ got }) }],
    };
    const kinds = { "place-value": placeValue, sink };
    const t = table(kinds, [{ kind: "sink" }, { kind: "place-value", givens: { n: "37" } }]);
    const set = { ...t, parts: [t.parts[0], { ...t.parts[1], s: play(t.parts[1].s as S, ...worth(0, 1)) }] };
    const carried = tableDrops(kinds, set).filter((d) => d.piece === "p1.part0");
    expect(carried.map((d) => (d.to.parts[0].s as { got?: unknown }).got)).toEqual(["30"]);
  });
});
