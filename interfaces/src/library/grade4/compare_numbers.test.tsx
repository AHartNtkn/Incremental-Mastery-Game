import { describe, expect, it } from "vitest";
import { compareNumbers as k, type State } from "./compare_numbers";

/** Make the drop that leaves `want`, and say whose step it was. */
function play(s: State, piece: string, want: Partial<State>) {
  const found = k.drops(s).filter((d) => d.piece === piece && Object.entries(want).every(([f, v]) => d.to[f as keyof State] === v));
  expect(found.length, `${piece} to ${JSON.stringify(want)} in ${JSON.stringify(s)}`).toBe(1);
  const step = found[0].step;
  return { s: found[0].to, skill: step === "move" ? "move" : step.skill };
}
/** Slide the lower strip to `at`, then put the key in each column in turn. */
function solve(a: string, b: string, at: number, keys: number[]) {
  let r = play(k.start({ a, b }), "b", { at });
  const skills = [r.skill];
  for (const key of keys) { r = play(r.s, "key", { key }); skills.push(r.skill); }
  return { s: r.s, skills, sign: k.outlets!(r.s)[0]?.value };
}

describe("compare-numbers", () => {
  it("starts with nothing worked out", () => {
    const s = k.start({ a: "7", b: "12" });
    expect(s).toEqual({ a: "7", b: "12", at: null, key: null });
    expect(k.outlets!(s)).toEqual([]);
    expect(k.drops(s).some((d) => d.piece === "key")).toBe(false);
  });

  it("plays right solutions", () => {
    expect(solve("7", "12", 0, [0]).sign).toBe("<");
    expect(solve("40876", "40879", 4, [4, 5, 6, 7, 8])).toMatchObject({ sign: "<", skills: ["compare.1", "climb.2", "decide.4", "decide.4", "decide.4", "decide.4"] });
    expect(solve("12.30", "12.3", 2, [2, 3, 4, 5]).sign).toBe("=");
    expect(solve("0.45", "0.5", 1, [1, 2]).sign).toBe("<");
    expect(solve("10000", "9999", 4, [3]).sign).toBe(">");
    expect(solve("5", "5", 1, [1]).sign).toBe("=");
    expect(solve("99.99", "9.9", 4, [3]).sign).toBe(">");
  });

  it("lets the places be lined up wrongly (compare.1)", () => {
    // first digits together: 7 over the 1 of 12
    expect(solve("7", "12", 1, [1])).toMatchObject({ sign: ">", skills: ["compare.1", "climb.2"] });
    // the longer decimal pushed flush right puts its 4 over nothing
    expect(solve("0.45", "0.5", 2, [2]).sign).toBe(">");
  });

  it("lets the comparing start at the last digits (climb.2)", () => {
    expect(solve("91", "19", 1, [2])).toMatchObject({ sign: "<", skills: ["compare.1", "climb.2"] });
  });

  it("lets equal digits be taken as the answer, or the first difference passed by (decide.4)", () => {
    expect(solve("407", "409", 2, [2]).sign).toBe("=");
    expect(solve("4719", "4691", 3, [3, 4, 5, 6])).toMatchObject({ sign: ">", skills: ["compare.1", "climb.2", "decide.4", "decide.4", "decide.4"] });
  });

  it("pins the strip while the key is in, and lets both be put back", () => {
    const { s } = solve("7", "12", 0, [0]);
    expect(k.drops(s).some((d) => d.piece === "b")).toBe(false);
    const out = play(s, "key", { key: null });
    expect(out.skill).toBe("move");
    expect(play(out.s, "b", { at: 1 }).skill).toBe("compare.1");
    expect(play(out.s, "b", { at: null }).skill).toBe("move");
  });

  it("takes carried numbers into empty places", () => {
    let s = k.start({});
    expect(k.drops(s)).toEqual([]);
    s = k.inlets!(s)[0].put("3.5");
    s = k.inlets!(s)[1].put("3.45");
    s = play(s, "b", { at: 2 }).s;
    s = play(s, "key", { key: 3 }).s;
    expect(k.outlets!(s)[0].value).toBe(">");
  });
});
