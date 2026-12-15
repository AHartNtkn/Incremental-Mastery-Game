import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { allMoves, counts, records } from "../framework";
import { LIBRARY } from "../index";
import { MIRROR, completeSymmetric as def, corners, isBase, mirrorOf, release, sheetOf, type Half, type Pt, type SymState } from "./complete_symmetric";

const lib = (s: string) => LIBRARY.grade4[s];
type Own = Extract<SymState["steps"][number], { kind: "own" }>;
const lastOwn = (s: SymState) => s.steps[s.steps.length - 1] as Own;
// The judge lists no own step for this skill, so a step is right by the rule in the component's header: the pin lands
// on the corner's mirror image (to the nearest whole number).
const right = (r: Own) => {
  const m = mirrorOf(r.inputs[1] as Pt[], r.inputs[0] as Pt), p = r.result as Pt;
  return Math.round(m[0]) === p[0] && Math.round(m[1]) === p[1];
};
const small: Half = { line: [[10, 0], [10, 12]], polygon: [[10, 0], [4, 3], [2, 9], [10, 12]] };
const slant: Half = { line: [[0, 0], [30, 30]], polygon: [[0, 0], [30, 30], [30, 10]], points: { A: [20, 10], B: [28, 22] } };
const large: Half = { line: [[50, 0], [50, 100]], path: [[50, 0], [20, 30], [35, 60], [10, 95], [50, 100]], points: { P: [30, 50] } };
const huge: Half = { line: [[0, 100], [100, 100]], polygon: [[0, 100], [100, 100], [100, 0], [0, 0]] };

describe("complete_symmetric component", () => {
  it("is in the library; starts from the givens alone: every twin on its corner, no step, no result", () => {
    expect(LIBRARY.grade4["complete_symmetric"]).toBe(def);
    const s = def.start({ half: small });
    expect(s.steps).toEqual([]);
    expect(Object.values(s.pins)).toEqual([{ x: 10, y: 0 }, { x: 4, y: 3 }, { x: 2, y: 9 }, { x: 10, y: 12 }]);
    expect(def.result(s)).toBeUndefined();
  });

  it("a right and a wrong release of each kind of corner are each one own step, recorded as made", () => {
    for (const h of [small, slant, large]) {
      let s = def.start({ half: h });
      for (const c of corners(h)) {
        const [mx, my] = mirrorOf(h.line, c.at).map(Math.round);
        const ok = release(s, c.id, mx, my);
        expect(lastOwn(ok)).toMatchObject({ kind: "own", rule: MIRROR, inputs: [c.at, h.line], result: [mx, my] });
        expect(right(lastOwn(ok))).toBe(true);
        const bad = release(s, c.id, c.at[0] + 1 === mx ? mx + 2 : c.at[0] + 1, my + 1);
        expect(right(lastOwn(bad))).toBe(false);
        s = ok;
        expect(def.dragged(s)).toBe(c.id);
      }
      const r = def.result(s) as { half: Record<string, unknown>; mirror: Record<string, unknown> };
      expect(Object.keys(r.mirror).sort()).toEqual(Object.keys(r.half).sort());
      expect(records(s).every((x) => x.chain.join() === "complete_symmetric")).toBe(true);
    }
  });

  it("the whole figure of the small given, with a corner on the line left where it is", () => {
    let s = def.start({ half: small });
    s = release(s, "pin-poly-1", 16, 3);
    s = release(s, "pin-poly-2", 18, 9);
    expect(def.result(s)).toEqual({ half: { polygon: small.polygon }, mirror: { polygon: [[10, 0], [16, 3], [18, 9], [10, 12]] } });
    expect(def.resultPieces!(s).map((p) => p.id)).toEqual(["pin-poly-0", "pin-poly-1", "pin-poly-2", "pin-poly-3"]);
  });

  it("base or not: none of its steps is the base's, on small, large, slanted and on-the-line values alike", () => {
    expect(isBase(MIRROR, [[4, 3], small.line], [16, 3])).toBe(false);
    expect(isBase(MIRROR, [[10, 0], small.line], [10, 0])).toBe(false);
    expect(isBase(MIRROR, [[20, 10], slant.line], [10, 20])).toBe(false);
    expect(isBase(MIRROR, [[10, 95], large.line], [90, 95])).toBe(false);
  });

  it("nothing is blocked: every whole-number place on the paper, for every pin, is a drop; the paper comes from the givens", () => {
    const s = def.start({ half: small });
    const z = sheetOf(small);
    const per = (z.x1 - z.x0 + 1) * (z.y1 - z.y0 + 1) - 1;
    expect(def.moves(s).length).toBe(4 * per);
    expect(def.moves(s).every((t) => counts(t.steps.at(-1)!))).toBe(true);
    expect(def.moves(s).some((t) => t.pins["pin-poly-1"].x === 16 && t.pins["pin-poly-1"].y === 3)).toBe(true);
    expect(allMoves(def, s, lib).length).toBe(def.moves(s).length);
    for (const t of def.moves(s)) expect(def.dragged(t)).toMatch(/^pin-poly-/);
    // the paper is the same wherever the pins are (nothing laid out by the answer), and holds the mirror image
    const z2 = sheetOf(small);
    expect(z2).toEqual(z);
    for (const h of [small, slant, large, huge]) {
      const zz = sheetOf(h);
      for (const c of corners(h)) {
        const [mx, my] = mirrorOf(h.line, c.at);
        expect(mx >= zz.x0 && mx <= zz.x1 && my >= zz.y0 && my <= zz.y1).toBe(true);
      }
    }
  });

  it("works on the largest values: a 100 by 100 square, and the paper stays at a usable scale", () => {
    const s = def.start({ half: huge });
    const z = sheetOf(huge);
    expect(z.s).toBeGreaterThanOrEqual(2);
    const t = release(s, "pin-poly-2", 100, 200);
    expect(right(lastOwn(t))).toBe(true);
  });

  it("draws every corner as a pin with an id, the line once, in every state", () => {
    const html = (st: SymState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 900, height: 610, onDropState: () => {} } as never));
    for (const h of [small, slant, large, huge]) {
      const s0 = def.start({ half: h });
      const s1 = release(s0, corners(h)[1].id, 3, 3);
      for (const st of [s0, s1]) {
        const out = html(st);
        for (const c of corners(h)) expect(out).toContain(`id="${c.id}"`);
        expect(out.match(/id="fold"/g)?.length).toBe(1);
      }
    }
  });
});
