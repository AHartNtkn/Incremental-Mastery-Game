import { execFileSync } from "node:child_process";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { COLLECT, TRIAL, carryDrop, factorPairs as def, handleDrops, isBase, layPair, pullDrop, rodDrops, type PairsState } from "./factor_pairs";
import { LIBRARY } from "../index";
import { records } from "../framework";

/** The procedure's judge, on many acts at once: [rule, inputs by name, result] each, answered "right", "wrong" or "out". */
function judge(cases: [string, Record<string, unknown>, unknown][]): string[] {
  const py = [
    "import sys, json",
    "sys.path.insert(0, 'procedure')",
    "import rules",
    "R = rules.load('content/grade4')['factor_pairs']",
    "print(json.dumps([rules.verdict(R[c[0]], c[1], c[2]) for c in json.load(sys.stdin)]))",
  ].join("\n");
  return JSON.parse(execFileSync("python3", ["-c", py], { cwd: "..", input: JSON.stringify(cases), encoding: "utf8" }));
}
const one = (rule: string, inputs: Record<string, unknown>, result: unknown) => judge([[rule, inputs, result]])[0];

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const owns = (s: PairsState) => s.steps.filter((r): r is Own => r.kind === "own");

/** A player who knows the method: each k up to the last whose square is at most n goes to the bench (a factor) or the
 *  bin, and a factor's array is pulled to n ÷ k columns. */
function play(n: number): PairsState {
  let s = def.start({ n });
  for (let k = 1; k * k <= n; k++) {
    if (n % k === 0) s = layPair(s, k, n / k);
    else s = carryDrop(s, k, false);
  }
  return s;
}

describe("factor_pairs component", () => {
  it("is in the library; starts from the givens alone: nothing tried, nothing laid, no result", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(def);
    const s = def.start({ n: 24 });
    expect(s).toMatchObject({ skill: "factor_pairs", n: 24, bin: [], bench: [], steps: [], calls: {} });
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
    expect(def.moves(s).length).toBe(20); // each of ten rods, to the bench and to the bin
  });

  it("fp.trial: a rod carried to the bench or the bin is recorded as the rule `trial` takes it, right and wrong alike", () => {
    const cases: [number, number][] = [[91, 7], [91, 3], [24, 4], [24, 5], [100, 10], [97, 1], [1, 1]];
    for (const [n, k] of cases) {
      const s = def.start({ n });
      const [toBench, toBin] = [carryDrop(s, k, true), carryDrop(s, k, false)];
      expect(rodDrops(s, k).map((t) => t.bench.length + "/" + t.bin.length).sort()).toEqual(["0/1", "1/0"]);
      const a = owns(toBench)[0], b = owns(toBin)[0];
      expect(a).toMatchObject({ rule: TRIAL, inputs: [n, k], result: true });
      expect(b).toMatchObject({ rule: TRIAL, inputs: [n, k], result: false });
      const [ja, jb] = judge([["trial", { n, k }, a.result], ["trial", { n, k }, b.result]]);
      // exactly one of the two sortings is right, and which one is the player's to say
      expect([ja, jb].sort()).toEqual(["right", "wrong"]);
      expect(ja === "right").toBe(n % k === 0);
    }
  });

  it("a trial is the player's on values beyond the one-digit tables and the base's within them (the same gesture on both)", () => {
    // `fact_quotient`: n = b × q, b 1 to 9, q 0 to 9; `one_digit_product`: factors 0 to 9. So k up to 9 and n up to 81 is read off the tables.
    expect(isBase(TRIAL, [24, 3])).toBe(true);
    expect(isBase(TRIAL, [72, 8])).toBe(true);
    expect(isBase(TRIAL, [81, 9])).toBe(true);
    expect(isBase(TRIAL, [91, 7])).toBe(false); // 7 × 13
    expect(isBase(TRIAL, [100, 10])).toBe(false); // ten is no one-digit factor
    expect(isBase(TRIAL, [96, 8])).toBe(false); // 8 × 12
    expect(isBase(COLLECT, [24, 3])).toBe(false);
    // the component carries both kinds out the same way: a rod to a place, recorded as it is
    for (const [n, k] of [[24, 3], [91, 7]]) expect(owns(carryDrop(def.start({ n }), k, true))[0]).toMatchObject({ rule: TRIAL, inputs: [n, k], result: true });
  });

  it("fp.collect: pulling an array's handle lays that many columns and records the pair, right or wrong, as given", () => {
    let s = carryDrop(def.start({ n: 91 }), 7, true);
    expect(s.bench).toEqual([{ k: 7, q: 1 }]);
    const right = pullDrop(s, 7, 13), wrong = pullDrop(s, 7, 12);
    expect(owns(right).pop()).toMatchObject({ rule: COLLECT, inputs: [91, 7], result: [7, 13] });
    expect(owns(wrong).pop()).toMatchObject({ rule: COLLECT, inputs: [91, 7], result: [7, 12] });
    // 91 = 7 × 13 has the pairs 1 × 91 and 7 × 13: with the rod 1 laid too, the right pull is right and the wrong one is not
    const both = (x: PairsState) => (def.result(layPair(x, 1, 91)) as number[][]);
    expect([one("result", { n: 91 }, both(right)), one("result", { n: 91 }, both(wrong))]).toEqual(["right", "wrong"]);
    expect(one("result", { n: 91 }, def.result(right))).toBe("wrong"); // 1 × 91 is not there yet
    expect(handleDrops(s, 7).map((t) => t.bench[0].q)).toEqual(Array.from({ length: 100 }, (_, i) => i + 1).filter((q) => q !== 1));
    // pulled again, the array is as pulled the last time
    expect(pullDrop(right, 7, 14).bench).toEqual([{ k: 7, q: 14 }]);
    // a rod moved to the bin takes its array with it; moved back it starts again from its one column
    const back = carryDrop(carryDrop(right, 7, false), 7, true);
    expect(back.bench).toEqual([{ k: 7, q: 1 }]);
  });

  it("what the player builds agrees with the skill: a finished result is right by rule `result` on every n from 1 to 100", () => {
    const ns = Array.from({ length: 100 }, (_, i) => i + 1);
    const verdicts = judge(ns.map((n) => ["result", { n }, def.result(play(n))] as [string, Record<string, unknown>, unknown]));
    expect(verdicts.every((v) => v === "right")).toBe(true);
    // and each trial of those plays is right by rule `trial`
    const trials = ns.flatMap((n) => owns(play(n)).filter((r) => r.rule === TRIAL).map((r) => ["trial", { n, k: r.inputs[1] }, r.result] as [string, Record<string, unknown>, unknown]));
    expect(judge(trials).every((v) => v === "right")).toBe(true);
    // a square is one pair; a prime has the one pair
    expect(def.result(play(36))).toEqual([[1, 36], [2, 18], [3, 12], [4, 9], [6, 6]]);
    expect(def.result(play(97))).toEqual([[1, 97]]);
  });

  it("wrong builds are carried out as they are and judged wrong: a missing pair, a repeat, a wrong count, a non-factor laid", () => {
    const n = 24;
    let s = def.start({ n });
    for (const k of [1, 2, 3]) s = layPair(s, k, n / k); // 4 is missing
    expect(one("result", { n }, def.result(s))).toBe("wrong");
    const full = layPair(s, 4, 6);
    expect(one("result", { n }, def.result(full))).toBe("right");
    // 4 × 6 and 6 × 4 listed together: the judge's checker takes a pair as a set and a list as a set of pairs, so it
    // says right although the pair is listed twice; the result as the component holds it does show both
    expect(def.result(layPair(full, 6, 4))).toEqual([[1, 24], [2, 12], [3, 8], [4, 6], [6, 4]]);
    expect(one("result", { n }, def.result(layPair(s, 4, 5)))).toBe("wrong"); // 4 × 5
    expect(one("result", { n }, def.result(layPair(full, 5, 5)))).toBe("wrong"); // 5 is no factor, laid
    expect(def.result(layPair(def.start({ n }), 4, 6))).toEqual([[4, 6]]);
  });

  it("records, moves and dragged: every drop is one recorded step; dragged names the piece whose drop it is", () => {
    let s = def.start({ n: 91 });
    s = carryDrop(s, 7, true);
    s = pullDrop(s, 7, 13);
    s = carryDrop(s, 2, false);
    const r = records(s);
    expect(r.map((x) => x.record.kind)).toEqual(["own", "own", "own"]);
    expect(r.every((x) => x.chain.join(">") === "factor_pairs")).toBe(true);
    const m = def.moves(s);
    expect(m.length).toBe(8 * 2 + 1 + 1 + 99); // eight rods on the shelf (two drops each), rods 7 and 2 (one each), the handle of rod 7 (99)
    for (const t of m) {
      const id = def.dragged(t);
      expect(id).toMatch(/^(rod|h)-\d+$/);
    }
    // rod 7 is on the bench: it can go to the bin only; rod 2 is in the bin: to the bench only
    expect(rodDrops(s, 7).length).toBe(1);
    expect(rodDrops(s, 2).length).toBe(1);
    expect(rodDrops(s, 3).length).toBe(2);
    expect(def.resultPieces!(s)).toEqual([{ id: "rod-7", value: 7 }, { id: "q-7", value: 13 }]);
  });

  const html = (st: PairsState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 960, height: 690, onDropState: () => {} } as never));

  it("draws every piece with an id, the number once (not where a caller shows it), and shows nothing before a move that depends on n", () => {
    const s = def.start({ n: 91 });
    const h = html(s);
    expect(h.match(/>91</g)?.length).toBe(1);
    expect(html({ ...s, shown: ["n"] })).not.toContain(">91<");
    for (let k = 1; k <= 10; k++) expect(h).toContain(`id="rod-${k}"`);
    expect(h).toContain('id="bin"');
    expect(h).toContain('id="bench"');
    // the picture before any move is the same whatever the number is (nothing on it is chosen by n)
    const strip = (x: string) => x.replace(/<g id="card"[\s\S]*?<\/g>/, "");
    expect(strip(html(def.start({ n: 24 })))).toBe(strip(html(def.start({ n: 97 }))));
    // laid pieces are drawn with ids a caller can act on
    const t = layPair(layPair(s, 1, 91), 7, 13);
    const ht = html(t);
    for (const p of def.resultPieces!(t)) expect(ht).toContain(`id="${p.id}"`);
    expect(ht).toContain('id="array-7"');
    expect(ht).toContain('id="h-7"');
  });

  it("a wrong or a right build looks alike: nothing is coloured or marked by what is correct", () => {
    const right = layPair(def.start({ n: 91 }), 7, 13), wrong = layPair(def.start({ n: 91 }), 7, 12);
    const norm = (x: string) => x.replace(/<g id="(array|h)-7"[\s\S]*?<\/g>/g, "").replace(/>1[23]</g, ">q<");
    expect(norm(html(right))).toBe(norm(html(wrong)));
  });

  it("works at the largest values: n = 100 and 97 are played through with every drop recorded", () => {
    for (const n of [100, 97, 96]) {
      const s = play(n);
      expect(owns(s).length).toBe(Math.floor(Math.sqrt(n)) + (def.result(s) as number[][]).length);
      expect(html(s)).toContain("array-1");
    }
  });
});
