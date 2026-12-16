import { execFileSync } from "node:child_process";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { allMoves, counts, records } from "../framework";
import { LIBRARY } from "../index";
import { DOUBLE, FIRST_RAY, FOLD, MARK, PLACE, START, THROUGH, TEMPLATE, W, H, doubleAt, drawAngle as def, drawRay, drawSecond, foldAt, isBase, layProtractor, layTemplate, markAt, dirOf, type DrawState } from "./draw_angle";

/** The procedure's judge, on many acts at once: [rule, inputs by name, result] each, answered "right", "wrong" or "out". */
function judge(cases: [string, Record<string, unknown>, unknown][]): string[] {
  const py = [
    "import sys, json",
    "sys.path.insert(0, 'procedure')",
    "import rules",
    "R = rules.load('content/grade4')['draw_angle']",
    "print(json.dumps([rules.verdict(R[c[0]], c[1], c[2]) for c in json.load(sys.stdin)]))",
  ].join("\n");
  return JSON.parse(execFileSync("python3", ["-c", py], { cwd: "..", input: JSON.stringify(cases), encoding: "utf8" }));
}
type Own = Extract<DrawState["steps"][number], { kind: "own" }>;
const owns = (s: DrawState) => s.steps.filter((r): r is Own => r.kind === "own");
const last = (s: DrawState) => owns(s).at(-1)!;
/** The step's record, by the rule's inputs by name, judged. */
const byName = (rule: string, a: unknown, b: unknown): Record<string, unknown> => ({
  [FIRST_RAY]: { d: a }, [PLACE]: { ray: a }, [MARK]: { d: a, protractor: b }, [THROUGH]: { ray: a, mark: b }, [TEMPLATE]: { ray: a }, [DOUBLE]: { d: a },
}[rule]!);
function verdict(r: Own): string {
  const [a, b] = r.inputs as unknown[];
  return judge([[r.rule, byName(r.rule, a, b), r.result]])[0];
}
const resultOf = (d: number, s: DrawState) => judge([["result", { d }, def.result(s)]])[0];

describe("draw_angle component", () => {
  it("is in the library; starts from the givens alone: nothing drawn, no step, no result", () => {
    expect(LIBRARY.grade4["draw_angle"]).toBe(def);
    const s = def.start({ d: 60 });
    expect(s).toMatchObject({ skill: "draw_angle", d: 60, steps: [], calls: {} });
    expect(s.ray).toBeUndefined();
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
    expect(def.start({ d: 60, ray: [[10, 10], [40, 10]] }).ray).toEqual([[10, 10], [40, 10]]);
  });

  it("first_ray: any ray from the start spot is one own step, judged right", () => {
    for (const to of [[110, 44], [60, 90], [0, 0], [48, 100]] as [number, number][]) {
      const s = drawRay(def.start({ d: 30 }), ...to);
      expect(last(s)).toMatchObject({ rule: FIRST_RAY, inputs: [30], result: [START, to] });
      expect(verdict(last(s))).toBe("right");
      expect(def.dragged(s)).toBe("pen");
    }
  });

  it("protractor route: place, mark, through_mark each agree with their rule; the result with the skill, on every kind of angle and ray", () => {
    const cases: [string, Record<string, unknown>, unknown][] = [];
    const ask = (r: Own) => { const [a, b] = r.inputs as unknown[]; cases.push([r.rule, byName(r.rule, a, b), r.result]); };
    for (const d of [1, 30, 60, 90, 100, 135, 179, 180, 181, 250, 270, 359]) {
      for (const to of [[110, 44], [48, 95], [10, 70], [70, 5]] as [number, number][]) {
        let s = drawRay(def.start({ d }), ...to);
        s = layProtractor(s, ...s.ray![0]);
        ask(last(s));
        s = markAt(s, d);
        expect(last(s)).toMatchObject({ rule: MARK, inputs: [d, expect.anything()] });
        ask(last(s));
        s = drawSecond(s, ...s.dot!);
        expect(last(s)).toMatchObject({ rule: THROUGH, inputs: [s.ray, s.dot] });
        ask(last(s));
        cases.push(["result", { d }, def.result(s)]);
        expect(records(s).every((x) => x.chain.join() === "draw_angle")).toBe(true);
      }
    }
    expect(judge(cases).every((v) => v === "right")).toBe(true);
  });

  it("each step wrong in its own way is carried out as it is and judged wrong", () => {
    const d = 70;
    let s = drawRay(def.start({ d }), 110, 44);
    const off = layProtractor(s, 60, 44);
    expect(verdict(last(off))).toBe("wrong"); // centre on the ray but not on its endpoint
    expect(verdict(last(layProtractor(s, 48, 50)))).toBe("wrong");
    s = layProtractor(s, 48, 44);
    const bad = markAt(s, 110); // the other scale read, 70 from the far side
    expect(verdict(last(bad))).toBe("wrong");
    expect(resultOf(d, drawSecond(bad, ...bad.dot!))).toBe("wrong");
    const m = markAt(s, d);
    const crooked = drawSecond(m, 100, 90); // not through the mark
    expect(verdict(last(crooked))).toBe("wrong");
    expect(resultOf(d, crooked)).toBe("wrong");
  });

  it("a slip of the hand: let go within 1.5 units of the endpoint the protractor sits on it; a ray let go near the line through the mark goes through it", () => {
    let s = drawRay(def.start({ d: 40 }), 110, 44);
    s = layProtractor(s, 49, 45);
    expect([s.prot.x, s.prot.y]).toEqual([48, 44]);
    s = markAt(s, 40);
    const [mx, my] = s.dot!;
    const t = drawSecond(s, Math.round(2.5 * (mx - 48)) + 48, Math.round(2.5 * (my - 44)) + 44); // far out along the line
    expect(last(t).result).toEqual({ rays: [s.ray, [[48, 44], s.dot]] });
    expect(verdict(last(t))).toBe("right");
    const u = drawSecond(s, 60, 70);
    expect(verdict(last(u))).toBe("wrong");
  });

  it("right_template: the corner on the endpoint gives a right angle; a corner elsewhere is carried out and wrong", () => {
    for (const to of [[110, 44], [60, 90], [20, 20]] as [number, number][]) {
      let s = drawRay(def.start({ d: 90 }), ...to);
      const ok = layTemplate(s, ...s.ray![0]);
      expect(verdict(last(ok))).toBe("right");
      expect(resultOf(90, ok)).toBe("right");
      expect(resultOf(45, ok)).toBe("wrong");
      s = layTemplate(s, 70, 60);
      expect(verdict(last(s))).toBe("wrong");
      expect(resultOf(90, s)).toBe("wrong");
    }
  });

  it("double and fold: 45 from a right angle folded in half; the doubling is the player's turn of the copy", () => {
    for (const to of [[110, 44], [100, 70], [30, 80]] as [number, number][]) {
      let s = def.start({ d: 45 });
      s = doubleAt(s, 45);
      expect(last(s)).toMatchObject({ rule: DOUBLE, inputs: [45], result: 90 });
      expect(verdict(last(s))).toBe("right");
      expect(s.doubled).toBe(90);
      s = drawRay(s, ...to);
      s = layTemplate(s, ...s.ray![0]);
      const psi = Math.round(dirOf(s.ray!));
      const folded = foldAt(s, psi);
      expect(last(folded)).toMatchObject({ rule: FOLD, inputs: [{ rays: [s.ray, s.second] }] });
      expect(resultOf(45, folded)).toBe("right");
      expect(resultOf(45, foldAt(s, psi + 30))).toBe("wrong");
      expect(def.resultPieces!(folded)[0].id).toBe("crease");
    }
    const gap = doubleAt(def.start({ d: 45 }), 60);
    expect(verdict(last(gap))).toBe("wrong");
    expect(verdict(last(doubleAt(def.start({ d: 45 }), 359)))).toBe("wrong");
  });

  it("the fold method marks the doubled angle: 30 from a 60 drawn with the protractor, folded", () => {
    let s = doubleAt(def.start({ d: 30 }), 30);
    s = drawRay(s, 110, 44);
    s = layProtractor(s, 48, 44);
    s = markAt(s, 60);
    expect(last(s)).toMatchObject({ rule: MARK, inputs: [60, expect.anything()] });
    expect(verdict(last(s))).toBe("right");
    s = drawSecond(s, ...s.dot!);
    s = foldAt(s, 0);
    expect(resultOf(30, s)).toBe("right");
  });

  it("base or not: double is the base's while the sum is within 1,000, the player's past it; every other step is the player's", () => {
    expect(isBase(DOUBLE, [45], 90)).toBe(true);
    expect(isBase(DOUBLE, [500], 1000)).toBe(true);
    expect(isBase(DOUBLE, [501], 1002)).toBe(false);
    expect(isBase(DOUBLE, [1000], 2000)).toBe(false);
    for (const r of [FIRST_RAY, PLACE, MARK, THROUGH, TEMPLATE, FOLD]) expect(isBase(r, [45], 90)).toBe(false);
  });

  it("nothing is blocked: every whole-number place for each tool is a drop, every degree for the marker, and each counts as one step", () => {
    const s0 = def.start({ d: 60 });
    const m0 = def.moves(s0);
    expect(m0.length).toBe((W + 1) * (H + 1) - 1 + 359);
    expect(m0.every((t) => owns(t).length === 1 && counts(t.steps.at(-1)!))).toBe(true);
    expect(allMoves(def, s0, (k) => LIBRARY.grade4[k]).length).toBe(m0.length);
    const s1 = drawRay(s0, 110, 44);
    const m1 = def.moves(s1);
    for (const t of m1) { expect(owns(t).length).toBe(2); expect(["prot", "dot", "tmpl", "twin"]).toContain(def.dragged(t)); }
    const s2 = markAt(layProtractor(s1, 48, 44), 60);
    const ids = new Set(def.moves(s2).map(def.dragged));
    expect([...ids].sort()).toEqual(["dot", "pen", "prot", "tmpl", "twin"]);
    const s3 = drawSecond(s2, ...s2.dot!);
    expect(new Set(def.moves(s3).map(def.dragged)).has("flap")).toBe(true);
    // the drops of the right steps are among the moves
    const key = (t: DrawState) => JSON.stringify(last(t));
    expect(def.moves(s2).map(key)).toContain(key(drawSecond(s2, ...s2.dot!)));
    expect(def.moves(s1).map(key)).toContain(key(layProtractor(s1, 48, 44)));
    expect(def.moves(s1).map(key)).toContain(key(markAt(s1, 60)));
  });

  it("draws every tool in every state, the largest values included, with the ray once", () => {
    const html = (st: DrawState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 900, height: 600, onDropState: () => {} } as never));
    for (const d of [0, 1, 90, 180, 360, 1000]) {
      let s = def.start({ d });
      const states = [s];
      s = drawRay(s, 110, 44); states.push(s);
      s = layProtractor(s, 48, 44); states.push(s);
      s = markAt(s, d % 360); states.push(s);
      s = drawSecond(s, ...s.dot!); states.push(s);
      s = foldAt(s, 0); states.push(doubleAt(s, 120));
      for (const st of states) {
        const out = html(st);
        for (const id of ["sheet", "gauge", "twin", "tmpl", "prot", "dot", "pen"]) expect(out).toContain(`id="${id}"`);
        expect(out.match(/id="ray1"/g)?.length ?? 0).toBe(st.ray ? 1 : 0);
      }
    }
  });
});
