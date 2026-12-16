import { execFileSync } from "node:child_process";
import { resolve } from "node:path";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { allMoves, records } from "../framework";
import { LIBRARY } from "../index";
import { COLLECT, TRIAL, factorPairs as def, isBase, pinDrop, pullDrop, pullDrops, settled, trialDrop, type Pair, type PairsState } from "./factor_pairs";

const ROOT = resolve(new URL("../../../..", import.meta.url).pathname);
/** The skill's judge (procedure/rules.py): `right`, `wrong` or `out`. Inputs by name. */
const judge = (rule: string, inputs: unknown, result: unknown): string =>
  execFileSync("python3", ["procedure/rules.py", "judge", "content/grade4", "factor_pairs", rule, JSON.stringify(inputs), JSON.stringify(result)], { cwd: ROOT }).toString().trim();
type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const lastOwn = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
const lib = (s: string) => LIBRARY.grade4[s];

/** The method done right with the component's own drops: every number up to the last whose square is at most n, a
 *  factor to the bench with its partner dealt, the rest to the bin. */
function honest(n: number, upTo = Math.floor(Math.sqrt(n))): PairsState {
  let s = def.start({ n });
  for (let k = 1; k <= upTo; k++) {
    if (n % k === 0) s = settled(pullDrop(trialDrop(s, true), n / k));
    else s = trialDrop(s, false);
  }
  return s;
}

describe("factor_pairs component", () => {
  it("is in the library; starts from the givens alone: nothing tried, nothing listed, no result", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(def);
    const s = def.start({ n: 24 });
    expect(s).toMatchObject({ n: 24, t: 0, phase: "try", pairs: [], no: [], steps: [], calls: {} });
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
    expect(def.moves(s).length).toBe(2); // the first strip to either place: nothing says which
  });

  it("trial: both verdicts on every number are carried out, and the judge's rule agrees with divisibility", () => {
    const cases: [number, number][] = [[1, 1], [24, 4], [24, 5], [91, 7], [91, 8], [97, 2], [97, 1], [100, 10], [100, 9], [64, 8]];
    for (const [n, k] of cases) {
      let s = def.start({ n });
      for (let j = 1; j < k; j++) s = trialDrop(s, false); // the numbers before k, sent on
      const yes = trialDrop(s, true), no = trialDrop(s, false);
      for (const v of [yes, no]) expect(lastOwn(v)).toMatchObject({ kind: "own", rule: TRIAL, inputs: [n, k] });
      expect(lastOwn(yes).result).toBe(true);
      expect(lastOwn(no).result).toBe(false);
      const isFactor = n % k === 0;
      expect(judge("trial", { n, k }, lastOwn(yes).result)).toBe(isFactor ? "right" : "wrong");
      expect(judge("trial", { n, k }, lastOwn(no).result)).toBe(isFactor ? "wrong" : "right");
    }
  });

  it("trial moves the number's strip only: a factor sent to the bin is carried out as it is, and stays tried", () => {
    const s = trialDrop(def.start({ n: 12 }), false); // 1, a factor, sent to the bin
    expect(s.no).toEqual([1]);
    expect(s.t).toBe(1);
    expect(def.result(s)).toBeUndefined(); // wrong, and nothing says so
    expect(lastOwn(s).result).toBe(false);
  });

  it("collect: the pair is k and the rows dealt; right or wrong are both carried out; the result is the pairs, in order", () => {
    let s = trialDrop(def.start({ n: 24 }), true);
    expect(s.phase).toBe("deal");
    expect(pullDrops(s).length).toBe(100); // a pull of 1 to 100 rows, the same for every number
    const good = settled(pullDrop(s, 24)), bad = settled(pullDrop(s, 23));
    expect(lastOwn(good)).toMatchObject({ rule: COLLECT, inputs: [24, 1, []], result: [[1, 24]] });
    expect(def.result(good)).toEqual([[1, 24]]);
    expect(def.result(bad)).toEqual([[1, 23]]);
    expect(good.phase).toBe("try");
    expect(good.t).toBe(1);
    expect(def.resultPieces!(good)).toEqual([{ id: "pair-0-0", value: 1 }, { id: "pair-0-1", value: 24 }]);
    // inputs carry what was found before
    s = trialDrop(trialDrop(good, false), true);
    expect(lastOwn(settled(pullDrop(s, 8))).inputs).toEqual([24, 3, [[1, 24]]]);
  });

  it("collect agrees with the skill: its pair is a factor pair of n exactly when k x rows is n", () => {
    // The judge takes the whole list (rule `result`): a pair is right when it is one pair of n.
    const s = trialDrop(def.start({ n: 12 }), true);
    for (const q of [11, 12, 13]) {
      const t = settled(pullDrop(s, q));
      const pairs = def.result(t) as Pair[];
      expect(pairs[0][0] * pairs[0][1] === 12).toBe(q === 12);
    }
  });

  it("a whole honest run agrees with rule `result` on numbers small, large, prime, square and 100", () => {
    for (const n of [1, 12, 24, 36, 64, 91, 97, 100]) {
      const s = honest(n);
      expect(judge("result", { n }, def.result(s))).toBe("right");
      // every own step is one of the two rules, one per drag
      const own = records(s).filter((r) => r.record.kind === "own");
      expect(own.length).toBe(s.steps.length);
      expect(own.every((r) => [TRIAL, COLLECT].includes((r.record as Own).rule))).toBe(true);
      // each trial in the run was right by the judge, each collect's pair has product n
      for (const r of own.map((x) => x.record as Own)) {
        if (r.rule === TRIAL) expect(judge("trial", { n: r.inputs[0], k: r.inputs[1] }, r.result)).toBe("right");
        else { const p = (r.result as Pair[]).at(-1)!; expect(p[0] * p[1]).toBe(n); }
      }
    }
  });

  it("wrong runs are carried out and the judge calls them wrong: a missed factor, stopping early, a wrong partner", () => {
    // a missed factor: 2 sent to the bin
    let s = def.start({ n: 12 });
    s = settled(pullDrop(trialDrop(s, true), 12));
    s = trialDrop(s, false);
    s = settled(pullDrop(trialDrop(s, true), 4));
    expect(judge("result", { n: 12 }, def.result(s))).toBe("wrong");
    // stopping early: only up to 2 of 12 (3 x 4 missing)
    expect(judge("result", { n: 12 }, def.result(honest(12, 2)))).toBe("wrong");
    // going on past the root repeats a pair (4 x 3 after 3 x 4): the judge's `result` takes the list as a set and
    // says right to a repeat, so the repeat is only recorded here, as a pair made
    const g = settled(pullDrop(trialDrop(honest(12), true), 3));
    expect(def.result(g)).toEqual([[1, 12], [2, 6], [3, 4], [4, 3]]);
    // a wrong partner
    const w = settled(pullDrop(trialDrop(def.start({ n: 12 }), true), 11));
    expect(judge("result", { n: 12 }, def.result(w))).toBe("wrong");
  });

  it("isBase: a trial never; a collect where k is a factor and so n / k is the rectangle's other side, on values of both kinds", () => {
    expect(isBase(TRIAL, [91, 7], true)).toBe(false);
    expect(isBase(TRIAL, [97, 2], false)).toBe(false);
    expect(isBase(COLLECT, [24, 4, []], [[4, 6]])).toBe(true); // single digits: fact_quotient
    expect(isBase(COLLECT, [91, 7, [[1, 91]]], [[1, 91], [7, 13]])).toBe(true); // a quotient of 13: rectangle_area_relation
    expect(isBase(COLLECT, [91, 7, []], [[7, 12]])).toBe(false); // not a quotient of n
  });

  it("every state's moves are single own drops; dragged names the strip or the handle; contained use sees the same", () => {
    const s = def.start({ n: 24 });
    for (const to of def.moves(s)) { expect(to.steps.length).toBe(1); expect(def.dragged(to)).toBe("strip-1"); }
    const d = trialDrop(s, true);
    expect(allMoves(def, d, lib).length).toBe(100);
    for (const to of def.moves(d)) expect(def.dragged(to)).toBe("pull");
    const later = trialDrop(settled(pullDrop(d, 24)), false);
    for (const to of def.moves(later)) expect(def.dragged(to)).toBe("strip-3");
  });

  it("pinDrop makes a pair from where the work stands, the numbers before it sent to the bin", () => {
    const s = pinDrop(def.start({ n: 16 }), 4, 4);
    expect(s.pairs).toEqual([[4, 4]]);
    expect(s.no).toEqual([1, 2, 3]);
  });

  const html = (st: PairsState) =>
    renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 900, height: 600, onDropState: () => {} } as never));
  const ids = (h: string) => [...h.matchAll(/ id="([^"]+)"/g)].map((m) => m[1]);

  it("draws on every value, each id once; the number once, or not at all where the caller shows it; each result piece with its place", () => {
    for (const n of [1, 24, 91, 97, 100]) {
      for (const st of [def.start(n === 1 ? { n } : { n }), honest(n), trialDrop(def.start({ n }), true), pullDrop(trialDrop(def.start({ n }), true), Math.min(n, 100))]) {
        const h = html(st);
        const all = ids(h);
        expect(new Set(all).size).toBe(all.length);
        expect(h.match(new RegExp(`>${n}<`, "g"))?.length ?? 0).toBeGreaterThanOrEqual(1);
      }
      const s = honest(n);
      const h = html(s);
      s.pairs.forEach((_, i) => { expect(h).toContain(`id="pair-${i}-0"`); expect(h).toContain(`id="pair-${i}-1"`); expect(h).toContain(`id="slot-${i}"`); });
      const shownOff = html({ ...def.start({ n }), shown: ["n"] });
      expect(shownOff).not.toContain('id="card"');
      expect(html(def.start({ n }))).toContain('id="card"');
    }
  });

  it("while the handle is held its rows show what was dealt and the pair is not in the tray yet; let go, they become the pair", () => {
    const held = pullDrop(trialDrop(def.start({ n: 24 }), true), 6);
    const h = html(held);
    expect(ids(h).filter((i) => i.startsWith("row-")).length).toBe(6);
    expect(h).not.toContain('id="pair-0-0"');
    const done = html(settled(held));
    expect(ids(done).filter((i) => i.startsWith("row-")).length).toBe(0);
    expect(done).toContain('id="pair-0-0"');
  });
});
