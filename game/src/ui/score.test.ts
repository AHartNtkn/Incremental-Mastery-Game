import { describe, expect, it } from "vitest";
import { BARS, FORM, PARTS, PIANO, STEPS, notesOf, players } from "./score";
import { INSTRUMENTS, bars } from "./music";

const names = Object.keys(PARTS);
const towns = import.meta.glob("../../content/*/town/layout.json", { eager: true, import: "default" }) as Record<string, { neighborhoods?: Record<string, { instrument: string }> }>;

describe("the town's music", () => {
  it("has whole phrases for every instrument, and an instrument for every part", () => {
    expect(Object.keys(INSTRUMENTS).sort()).toEqual([...names].sort());
    for (const p of ["A", "B"] as const) {
      expect(PIANO[p]).toHaveLength(BARS);
      for (const name of names) {
        for (const bar of PARTS[name][p]) expect(bar.split(" "), `${name} ${p}: ${bar}`).toHaveLength(STEPS);
        expect(PARTS[name][p]).toHaveLength(BARS);
        expect(notesOf(PARTS[name][p]).length).toBeGreaterThan(0);
      }
    }
  });
  it("lets every instrument be heard within one playing, never more than three at once", () => {
    for (let k = 1; k <= names.length; k++) {
      const have = names.slice(0, k), heard = new Set<string>();
      for (let n = 0; n < FORM.length; n++) { const who = players(have, n); expect(who.length).toBeLessThanOrEqual(3); who.forEach((x) => heard.add(x)); }
      expect([...heard].sort()).toEqual([...have].sort());
    }
  });
  it("brings the newest instrument in first, alone", () => expect(players(["a", "b", "c"], 0)).toEqual(["c"]));
  it("plays the instruments the towns name", () => {
    for (const t of Object.values(towns)) for (const n of Object.values(t.neighborhoods ?? {})) expect(names).toContain(n.instrument);
  });
  it("lays bars end to end and rests between playings", () => {
    const it = bars(() => names, 0), at = Array.from({ length: FORM.length * BARS + 1 }, () => it.next().value!.at);
    const bar = at[1] - at[0];
    expect(at[FORM.length * BARS - 1] - at[0]).toBeCloseTo(bar * (FORM.length * BARS - 1));
    expect(at[FORM.length * BARS] - at[FORM.length * BARS - 1]).toBeGreaterThan(30);
  });
});
