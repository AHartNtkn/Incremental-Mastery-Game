// The legal bindings of a `ports` pick (theory/69 §4 rules 1 and 4): the set law decided as a flow agrees
// with a search over every order, and the ordered counts agree with enumerating the groups.
import { describe, expect, it } from "vitest";
import { boundGroups, countByEnumeration, countOrdered, countSet, legalOrdered, legalSet, parses, type Ports, type Reading, type Sorted, type Tok } from "./bindings";

const H: Reading = { cap: null, repeaters: null, repStar: false, repBounded: true, reach: "sort" };
const t = (s: string, lo = 1, hi: number | null = 1, ref: string[] | null = null): Tok => [s, ref, lo, hi];
const n: Sorted = [["number", null]], w: Sorted = [["word", null]], pf: Sorted = [["pt", null], ["fact", "eq"]];
// every order of the set, parsed (the definition the flow replaces)
const bySearch = (p: Ports, vals: Sorted[]) => {
  const perms = (xs: number[]): number[][] => (xs.length <= 1 ? [xs] : xs.flatMap((x, i) => perms([...xs.slice(0, i), ...xs.slice(i + 1)]).map((r) => [x, ...r])));
  return perms(vals.map((_, i) => i)).some((o) => !parses(p, o.map((i) => vals[i])).next().done);
};

describe("legal bindings (theory/69 §4)", () => {
  it("decides a set by a flow exactly as a search over its orders does", () => {
    const sigs: Ports[] = [
      { sigs: [[t("number"), t("number"), t("word")]], extras: null },
      { sigs: [[t("pt"), t("pt"), t("fact", 0, null, ["eq"])]], extras: null },
      { sigs: [[t("number", 1, null)], [t("word"), t("number", 2, 3)]], extras: null },
      { sigs: [[t("pt"), t("fact", 1, 1, ["eq"])]], extras: 2 },
    ];
    const pool = [n, w, pf, [["pt", null]] as Sorted, [["fact", "line"]] as Sorted];
    let tried = 0;
    for (const p of sigs) for (let size = 1; size <= 4; size++) {
      const go = (acc: Sorted[]) => {
        if (acc.length === size) { tried++; expect(legalSet(p, acc.map((_, i) => String(i)), acc)).toBe(bySearch(p, acc)); return; }
        for (const x of pool) go([...acc, x]);
      };
      go([]);
    }
    expect(tried).toBeGreaterThan(1000);
    // a set holds a carrier once
    expect(legalSet({ sigs: [[t("number"), t("number")]], extras: null }, ["a", "a"], [n, n])).toBe(false);
  });

  it("counts ordered groups as enumerating them does, and sets by sort", () => {
    const p: Ports = { sigs: [[t("number"), t("number"), t("word")], [t("number", 1, null)]], extras: null };
    const disp = [n, n, n, w, w];
    expect(countOrdered(p, { number: 3, word: 2 }, H)).toBe(countByEnumeration(p, disp, H));
    const q: Ports = { sigs: [[t("number"), t("number"), t("word")]], extras: null };
    expect(countSet(q, { number: 3, word: 2 })).toBe(countByEnumeration(q, disp, undefined));
    expect(countSet(q, { number: 3, word: 2 })).toBe(3 * 2);
    // the bound is never below the count
    expect(boundGroups(q, disp, undefined)).toBeGreaterThanOrEqual(countSet(q, { number: 3, word: 2 }));
    expect(boundGroups(p, disp, H)).toBeGreaterThanOrEqual(countOrdered(p, { number: 3, word: 2 }, H));
  });

  it("keeps the reading: (H) lets a single port's carrier repeat, never a * run's", () => {
    const p: Ports = { sigs: [[t("number"), t("number")]], extras: null }, r: Ports = { sigs: [[t("number", 1, null)]], extras: null };
    expect(legalOrdered(p, ["a", "a"], [n, n], H)).toBe(true);
    expect(legalOrdered(r, ["a", "a"], [n, n], H)).toBe(false);
    expect(legalOrdered(r, ["a", "b"], [n, n], H)).toBe(true);
  });
});
