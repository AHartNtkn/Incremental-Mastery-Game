import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { records } from "../framework";
import { LIBRARY } from "../index";
import { LIST, PARTNER, colsDrop, factorPairs as def, isBase, keepDrop, pinDrop, rowsDrop, type PairsState } from "./factor_pairs";

type Own = Extract<PairsState["steps"][number], { kind: "own" }>;
const lastOwn = (s: PairsState) => s.steps[s.steps.length - 1] as Own;
// The judge has no rule for this skill's own steps (it prints None for fp.partner and fp.list), so right is by the
// rules in the component's header: fp.partner [n, r] -> c is right when r x c = n; fp.list is right when r x c = n
// and neither [r, c] nor [c, r] is listed yet.
const partnerRight = ([n, r]: number[], c: number) => r * c === n;
const listRight = ([n, before, r, c]: [number, number[][], number, number]) => r * c === n && !before.some(([a, b]) => (a === r && b === c) || (a === c && b === r));
const allPairs = (n: number) => { const o: number[][] = []; for (let a = 1; a * a <= n; a++) if (n % a === 0) o.push([a, n / a]); return o; };
const html = (st: PairsState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 900, height: 600, onDropState: () => {} } as never));

describe("factor_pairs component", () => {
  it("is in the library; starts from the givens alone: a 1 x 1 frame, nothing listed, no result", () => {
    expect(LIBRARY.grade4["factor_pairs"]).toBe(def);
    const s = def.start({ n: 24 });
    expect(s).toMatchObject({ n: 24, r: 1, c: 1, pairs: [], steps: [], calls: {} });
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
  });

  it("which step is base: the quotient is base only where one-digit facts give it (r 1 to 9, n = r x q, q at most 9)", () => {
    expect(isBase(24, 4)).toBe(true); // 24 / 4 = 6
    expect(isBase(24, 3)).toBe(true);
    expect(isBase(24, 2)).toBe(false); // 12 is not a one-digit quotient
    expect(isBase(24, 5)).toBe(false); // does not divide
    expect(isBase(100, 5)).toBe(false); // 20
    expect(isBase(91, 7)).toBe(false); // 13
    expect(isBase(81, 9)).toBe(true);
    expect(isBase(100, 10)).toBe(false); // 10 is not a one-digit factor
  });

  it("fp.partner on a non-base value: the player supplies c; right and wrong are both carried out", () => {
    const s = rowsDrop(def.start({ n: 100 }), 5);
    expect(s.steps).toEqual([{ kind: "part", rule: PARTNER }]);
    const right = colsDrop(s, 20), wrong = colsDrop(s, 18);
    expect(right.c).toBe(20);
    expect(wrong.c).toBe(18);
    expect(lastOwn(right)).toMatchObject({ rule: PARTNER, inputs: [100, 5], result: 20 });
    expect(partnerRight(lastOwn(right).inputs as number[], lastOwn(right).result as number)).toBe(true);
    expect(partnerRight(lastOwn(wrong).inputs as number[], lastOwn(wrong).result as number)).toBe(false);
    // where the handle ends has as many outcomes as there are columns
    expect(new Set(def.moves(s).filter((t) => def.dragged(t) === "hc").map((t) => t.c)).size).toBe(100);
  });

  it("fp.partner on a base value: the component carries out the quotient wherever the handle ends", () => {
    const s = rowsDrop(def.start({ n: 24 }), 4);
    for (const c of [1, 6, 17, 24]) expect(colsDrop(s, c).c).toBe(6);
    const cols = def.moves(s).filter((t) => def.dragged(t) === "hc");
    expect(cols.length).toBe(1);
    expect(lastOwn(cols[0])).toMatchObject({ rule: PARTNER, inputs: [24, 4], result: 6 });
    // the same gesture on a value that is not base leaves what the player pulled to
    const t = rowsDrop(def.start({ n: 24 }), 2);
    expect(colsDrop(t, 11).c).toBe(11);
    expect(colsDrop(t, 12).c).toBe(12);
    // 4 rows on 91 is not a divisor, so nothing is base: the player's c stands
    expect(colsDrop(rowsDrop(def.start({ n: 91 }), 4), 22).c).toBe(22);
  });

  it("fp.list: a frame goes to the list as it is; right, wrong, and a repeat are all carried out", () => {
    let s = def.start({ n: 12 });
    s = pinDrop(s, 3, 4);
    expect(s.pairs).toEqual([[3, 4]]);
    expect(lastOwn(s)).toMatchObject({ rule: LIST, inputs: [12, [], 3, 4], result: [[3, 4]] });
    expect(listRight(lastOwn(s).inputs as never)).toBe(true);
    expect([s.r, s.c]).toEqual([1, 1]); // the frame is cleared
    const again = pinDrop(s, 4, 3); // the same pair turned round
    expect(again.pairs).toEqual([[3, 4], [4, 3]]);
    expect(listRight(lastOwn(again).inputs as never)).toBe(false);
    const bad = pinDrop(def.start({ n: 12 }), 5, 2);
    expect(bad.pairs).toEqual([[5, 2]]);
    expect(listRight(lastOwn(bad).inputs as never)).toBe(false);
    const keep = keepDrop(def.start({ n: 12 })); // an unmade frame is carried too
    expect(keep.pairs).toEqual([[1, 1]]);
  });

  it("a whole session on 12 by the handles: every pair once, records in order", () => {
    let s = def.start({ n: 12 });
    for (const [a, b] of allPairs(12)) {
      s = rowsDrop(s, a);
      s = colsDrop(s, b);
      s = keepDrop(s);
    }
    expect(def.result(s)).toEqual([[1, 12], [2, 6], [3, 4]]);
    const r = records(s);
    expect(r.every((x) => x.chain.join(">") === "factor_pairs")).toBe(true);
    expect(r.filter((x) => x.record.kind === "own" && x.record.rule === LIST).length).toBe(3);
    expect(r.filter((x) => x.record.kind === "own" && x.record.rule === PARTNER).every((x) => partnerRight((x.record as Own).inputs as number[], (x.record as Own).result as number))).toBe(true);
    expect(def.resultPieces!(s).map((p) => p.id)).toEqual(["pair-0", "pair-0-0", "pair-0-1", "pair-1", "pair-1-0", "pair-1-1", "pair-2", "pair-2-0", "pair-2-1"]);
    expect(def.resultPieces!(s)[1]).toEqual({ id: "pair-0-0", value: 1 });
  });

  it("moves are every drop of the pieces, each with a record; dragged names the piece; works on 1 and on 100", () => {
    for (const n of [1, 24, 97, 100]) {
      const s = def.start({ n });
      const m = def.moves(s);
      expect(m.length).toBe(Math.min(n, 10) + (isBase(n, 1) ? 1 : n) + 1);
      for (const t of m) {
        expect(t.steps.length).toBe(1);
        expect(["hr", "hc", "tok"]).toContain(def.dragged(t));
      }
    }
  });

  it("draws every tile, the handles, the list and its pairs as pieces with ids; the number only where not shown by a caller", () => {
    const s = pinDrop(def.start({ n: 12 }), 3, 4);
    const h = html(s);
    for (const id of ["hr", "hc", "tok", "frame", "list", "pair-0", "pair-0-0", "pair-0-1", "t-0", "t-11"]) expect(h).toContain(`id="${id}"`);
    expect(h).not.toContain('id="t-12"');
    expect(h).toContain('id="card"');
    const shown = html({ ...s, shown: ["n"] });
    expect(shown).not.toContain('id="card"');
    for (const n of [1, 100]) expect(html(def.start({ n }))).toContain(`id="t-${n - 1}"`);
  });
});
