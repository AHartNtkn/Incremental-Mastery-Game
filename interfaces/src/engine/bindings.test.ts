// The legal bindings of a `ports` pick (theory/69 §4 rules 1 and 4): the set law decided as a flow agrees
// with a search over every order, and the ordered counts agree with enumerating the groups.
import { describe, expect, it } from "vitest";
import { boundGroups, countByEnumeration, countFree, countOrdered, countSet, legalOrdered, legalSet, parses, type Ports, type Reading, type Sorted, type Tok } from "./bindings";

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
    expect(legalOrdered(p, ["a", "a"], [n, n], H, [n, n])).toBe(true);
    expect(legalOrdered(r, ["a", "a"], [n, n], H, [n, n])).toBe(false);
    expect(legalOrdered(r, ["a", "b"], [n, n], H, [n, n])).toBe(true);
  });

  it("counts ordered groups over carriers in two sorts exactly, as enumerating them does (countFree)", () => {
    const free: Reading = { cap: null, repeaters: null, repStar: true, repBounded: true, reach: "all" };
    const pt: Sorted = [["pt", null]], fe: Sorted = [["fact", "eq"]], fl: Sorted = [["fact", "line"]];
    const ports: Ports[] = [
      { sigs: [[t("pt"), t("pt"), t("fact", 1, 1, ["eq"])]], extras: null },
      // two signatures that parse one word, so a group must be counted once
      { sigs: [[t("pt"), t("fact")], [t("pt"), t("fact", 1, 1, ["eq"])], [t("pt", 1, null)]], extras: null },
      // two variadic ports (Book I's rec.sector shape) and an optional port
      { sigs: [[t("pt", 1, 2), t("fact", 0, null)]], extras: null },
      { sigs: [[t("fact", 0, 1, ["line"]), t("pt", 1, null)], [t("pt"), t("fact", 1, 2)]], extras: null },
    ];
    const displays: Sorted[][] = [[pf, pt, fe], [pf, pf, fl], [pt, fe, fl, pf], [pf]];
    // every word of carriers that some signature parses with each `*` run no longer than its reach (all
    // carriers here): the definition the automaton replaces
    const byWords = (p: Ports, d: Sorted[]) => {
      const most = Math.max(...p.sigs.map((toks) => toks.reduce((a, tk) => a + (tk[3] ?? d.length), 0)));
      let out = 0;
      const go = (acc: number[]) => {
        if (acc.length && [...parses(p, acc.map((i) => d[i]))].some(([toks, runs]) => toks.every((tk, k) => tk[3] !== null || runs[k].length <= d.length))) out++;
        if (acc.length < most) for (let i = 0; i < d.length; i++) go([...acc, i]);
      };
      go([]);
      return out;
    };
    let tried = 0;
    for (const p of ports) for (const d of displays) { tried++; expect(countFree(p, d, free)).toBe(byWords(p, d)); }
    expect(tried).toBe(16);
    // on disjoint sorts it is countOrdered's count under the same free reading
    const star: Reading = { ...free, reach: "sort" };
    const q: Ports = { sigs: [[t("word"), t("word"), t("number", 1, null)], [t("number", 2, 3)]], extras: null };
    expect(countFree(q, [n, n, n, w, w], star)).toBe(countOrdered(q, { number: 3, word: 2 }, star));
    // the session takes no repeating `*` run longer than its reach, so it accepts the groups it counts
    // (tool review 7, R7-1): one `*` point port, two points, every word of length 1 or 2
    const st: Ports = { sigs: [[t("pt", 1, null)]], extras: null }, two = [pt, pt];
    expect(countFree(st, two, star)).toBe(6);
    expect(legalOrdered(st, ["a", "b"], two, star, two)).toBe(true);
    expect(legalOrdered(st, ["a", "a", "a"], [pt, pt, pt], star, two)).toBe(false);
    expect(legalOrdered(st, ["a", "b", "a", "b"], [pt, pt, pt, pt], star, two)).toBe(false);
    // a reading with caps is not counted there
    expect(() => countFree(q, [n, w], H)).toThrow(/no caps/);
  });
});
