import { execFileSync } from "node:child_process";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { GROUP, LADDER, SHELF, TRADE, columnsAt, composeUnits as def, handleOf, isBase, leftDrop, nextUnit, ribbonDrop, squaresAt, tradeDrop, type UnitsState } from "./compose_units";
import { LIBRARY } from "../index";
import { records } from "../framework";

/** The procedure's judge, on many acts at once: [rule, inputs by name, result] each, answered "right", "wrong" or "out". */
function judge(cases: [string, Record<string, unknown>, unknown][]): string[] {
  const py = [
    "import sys, json",
    "sys.path.insert(0, 'procedure')",
    "import rules",
    "R = rules.load('content/grade4')['compose_units']",
    "print(json.dumps([rules.verdict(R[c[0]], c[1], c[2]) for c in json.load(sys.stdin)]))",
  ].join("\n");
  return JSON.parse(execFileSync("python3", ["-c", py], { cwd: "..", input: JSON.stringify(cases), encoding: "utf8" }));
}
const one = (rule: string, inputs: Record<string, unknown>, result: unknown) => judge([[rule, inputs, result]])[0];

type Own = Extract<UnitsState["steps"][number], { kind: "own" }>;
const owns = (s: UnitsState) => s.steps.filter((r): r is Own => r.kind === "own");
const parts = (s: UnitsState) => s.steps.filter((r) => r.kind === "part");

/** A player who knows the method: as many columns as groups of ten, the rest as single squares, then the block of
 *  the next larger unit carried onto the lanes. */
function play(c: number, u: string): UnitsState {
  let s = def.start({ c, u });
  s = ribbonDrop(s, Math.floor(c / 10));
  s = leftDrop(s, c % 10);
  return tradeDrop(s, nextUnit(u));
}
const UNITS = ["ones", "tens", "hundreds", "thousands", "ten thousands"];
const COUNTS = [10, 11, 19, 20, 37, 40, 99, 100, 101, 250, 372, 999, 1000, 1001, 2500, 3472, 9990, 9999, 10000];

describe("compose_units component", () => {
  it("is in the library; starts from the givens alone: nothing laid, nothing traded, no result", () => {
    expect(LIBRARY.grade4["compose_units"]).toBe(def);
    const s = def.start({ c: 37, u: "ones" });
    expect(s).toMatchObject({ skill: "compose_units", c: 37, u: "ones", g: 0, gSet: false, r: 0, rSet: false, steps: [], calls: {} });
    expect(s.traded).toBeUndefined();
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
    expect(def.moves(s).length).toBe(1001 + 11 + SHELF.length); // every count of columns, of squares, every block
  });

  it("cu.group: the two handles record the step as `group` takes it, right and wrong alike", () => {
    const acts: [string, Record<string, unknown>, unknown][] = [], want: string[] = [];
    for (const [c, u] of [[37, "ones"], [372, "ones"], [2500, "hundreds"], [10000, "tens"], [10, "thousands"]] as [number, string][]) {
      const g = Math.floor(c / 10), r = c % 10;
      const s0 = def.start({ c, u });
      // the first handle let go is a part, the second finishes the step; either order
      const a = leftDrop(ribbonDrop(s0, g), r), b = ribbonDrop(leftDrop(s0, r), g);
      for (const s of [a, b]) {
        expect(parts(s).length).toBe(1);
        expect(owns(s).length).toBe(1);
        expect(owns(s)[0]).toMatchObject({ rule: GROUP, inputs: [c, u], result: { groups: g, left: r, unit: u } });
        acts.push(["group", { c, u }, owns(s)[0].result]); want.push("right");
      }
      // wrong ones are carried out as they are
      for (const [wg, wr] of [[g + 1, r], [g, (r + 1) % 10], [g - 1, 9 - r], [c, 0], [0, 10]]) {
        if (wg === g && wr === r) continue;
        const w = leftDrop(ribbonDrop(s0, wg), wr);
        expect(owns(w)[0].result).toEqual({ groups: wg, left: wr, unit: u });
        acts.push(["group", { c, u }, owns(w)[0].result]); want.push("wrong");
      }
    }
    expect(judge(acts)).toEqual(want);
    // pulled again after both are set, the step is made again
    const s = leftDrop(ribbonDrop(def.start({ c: 37, u: "ones" }), 3), 7);
    expect(owns(ribbonDrop(s, 4)).length).toBe(2);
    expect(owns(leftDrop(s, 6)).length).toBe(2);
  });

  it("cu.trade: a block carried onto the lanes is recorded as `trade` takes it; exactly one block is right for a unit", () => {
    for (const u of [...UNITS, "hundred thousands", "tenths"]) {
      const c = 37, s = leftDrop(ribbonDrop(def.start({ c, u }), 3), 7);
      const cases = SHELF.map((n) => {
        const t = tradeDrop(s, n);
        const r = owns(t).at(-1)!;
        expect(r).toMatchObject({ rule: TRADE, inputs: [3, 7, u] });
        return ["trade", { groups: 3, left: 7, unit: u }, r.result] as [string, Record<string, unknown>, unknown];
      });
      const v = judge(cases);
      expect(v.filter((x) => x === "right").length).toBe(1);
      expect(SHELF[v.indexOf("right")]).toBe(nextUnit(u));
    }
    expect(LADDER.indexOf("tens") - LADDER.indexOf("ones")).toBe(1);
    // a unit written singular is named as the ladder does
    expect(nextUnit("hundred")).toBe("thousands");
    expect(nextUnit("ten thousand")).toBe("hundred thousands");
    // nothing left over: nothing is said of the first unit
    expect(def.result(play(30, "ones"))).toBe("3 tens");
  });

  it("what the player builds agrees with the skill: a finished result is right by rule `result`, on every unit and count", () => {
    const cases = UNITS.flatMap((u) => COUNTS.map((c) => [c, u] as [number, string])).filter(([c, u]) => !(u === "ten thousands" && c > 100));
    const verdicts = judge(cases.map(([c, u]) => ["result", { c, u }, def.result(play(c, u))] as [string, Record<string, unknown>, unknown]));
    expect(verdicts.every((v) => v === "right")).toBe(true);
    const steps = cases.flatMap(([c, u]) => owns(play(c, u)).map((r) => (r.rule === GROUP ? ["group", { c, u }, r.result] : ["trade", { groups: r.inputs[0], left: r.inputs[1], unit: r.inputs[2] }, r.result]) as [string, Record<string, unknown>, unknown]));
    expect(judge(steps).every((v) => v === "right")).toBe(true);
    expect(def.result(play(37, "ones"))).toBe("3 tens 7 ones");
    expect(def.result(play(10000, "ones"))).toBe("1000 tens");
    expect(def.result(play(14, "tenths"))).toBe("1 ones 4 tenths");
  });

  it("wrong builds are carried out as they are and judged wrong: too few groups, one too many, a wrong block", () => {
    const [c, u] = [372, "ones"];
    const build = (g: number, r: number, n: string) => tradeDrop(leftDrop(ribbonDrop(def.start({ c, u }), g), r), n);
    const builds: [number, number, string][] = [[37, 2, "tens"], [36, 10, "tens"], [37, 2, "hundreds"], [38, 2, "tens"], [37, 0, "tens"]];
    expect(judge(builds.map((b) => ["result", { c, u }, def.result(build(...b))] as [string, Record<string, unknown>, unknown]))).toEqual(["right", "wrong", "wrong", "wrong", "wrong"]); // 36 groups and ten left over is a group of ten not traded
    expect(def.result(build(36, 10, "tens"))).toBe("36 tens 10 ones");
  });

  it("a step is the player's on values beyond the place-value table and the base's within it (the same gesture on both)", () => {
    // `place_value_within_1000`: a number below 1,000 as its hundreds, tens and ones: a count of ones or tens below 100 is read off as digits
    expect(isBase(GROUP, 37, "ones")).toBe(true);
    expect(isBase(TRADE, 99, "tens")).toBe(true);
    expect(isBase(GROUP, 100, "ones")).toBe(false); // 10 tens: two digits of groups
    expect(isBase(GROUP, 372, "ones")).toBe(false);
    expect(isBase(GROUP, 25, "hundreds")).toBe(false); // 2,500 is beyond the entry
    expect(isBase(GROUP, 14, "tenths")).toBe(false);
    expect(isBase("other", 37, "ones")).toBe(false);
    // the component carries both kinds out the same way
    for (const [c, u] of [[37, "ones"], [372, "ones"]] as [number, string][]) expect(owns(play(c, u)).map((r) => r.rule)).toEqual([GROUP, TRADE]);
  });

  it("the handles turn a position into columns and squares by whole numbers, and back, up to 1,000 columns", () => {
    for (let g = 0; g <= 1000; g++) { const h = handleOf(g); expect(columnsAt(h.x, h.y)).toBe(g); }
    expect(handleOf(1000)).toEqual({ x: 30 + 100 * 6, y: 86 + 9 * 74 + 30 });
    for (let r = 0; r <= 10; r++) expect(squaresAt(86 + 60 - r * 6)).toBe(r);
    expect(columnsAt(-500, -500)).toBe(0);
    expect(columnsAt(5000, 5000)).toBe(1000);
    expect(squaresAt(-100)).toBe(10);
    expect(squaresAt(900)).toBe(0);
  });

  it("records, moves and dragged: every drop is one recorded step; dragged names the piece whose drop it is", () => {
    let s = def.start({ c: 3472, u: "ones" });
    s = ribbonDrop(s, 347);
    s = leftDrop(s, 2);
    s = tradeDrop(s, "tens");
    expect(records(s).map((x) => x.record.kind)).toEqual(["part", "own", "own"]);
    expect(records(s).every((x) => x.chain.join(">") === "compose_units")).toBe(true);
    const m = def.moves(s);
    expect(m.length).toBe(1000 + 10 + (SHELF.length - 1));
    for (const t of m) expect(def.dragged(t)).toMatch(/^(hg|hr|blk-[a-z-]+)$/);
    expect(def.dragged(ribbonDrop(s, 5))).toBe("hg");
    expect(def.dragged(leftDrop(s, 5))).toBe("hr");
    expect(def.dragged(tradeDrop(s, "ones"))).toBe("blk-ones");
    expect(ribbonDrop(s, 5).traded).toBeUndefined(); // a trade made before is undone by laying again
    expect(def.result(s)).toBe("347 tens 2 ones");
    expect(def.resultPieces!(s)).toEqual([{ id: "big", value: "347 tens" }, { id: "rest", value: "2 ones" }]);
    expect(def.resultPieces!(play(30, "ones"))).toEqual([{ id: "big", value: "3 tens" }]);
  });

  const html = (st: UnitsState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: def.size!.w, height: def.size!.h, onDropState: () => {} } as never));

  it("draws every piece with an id, the count and unit once (not where a caller shows them), the same picture whatever the count", () => {
    const s = def.start({ c: 3472, u: "ones" });
    const h = html(s);
    expect(h.match(/>3472 ones</g)?.length).toBe(1);
    expect(html({ ...s, shown: ["c", "u"] })).not.toContain("3472");
    expect(html({ ...s, shown: ["c"] })).toContain(">ones<");
    for (const id of ["hg", "hr", "board", "lane-0", "lane-9", "shelf"]) expect(h).toContain(`id="${id}"`);
    for (const n of SHELF) expect(h).toContain(`id="blk-${n.replace(/ /g, "-")}"`);
    const strip = (x: string) => x.replace(/<g id="card"[\s\S]*?<\/g>/, "");
    expect(strip(html(def.start({ c: 12, u: "ones" })))).toBe(strip(html(def.start({ c: 10000, u: "tens" }))));
    const t = play(3472, "ones");
    const ht = html(t);
    for (const p of def.resultPieces!(t)) expect(ht).toContain(`id="${p.id}"`);
    expect(ht).toContain('id="ribbon-3"');
    expect(ht).not.toContain('id="ribbon-4"');
  });

  it("a wrong or a right build looks alike: nothing is coloured or marked by what is correct", () => {
    const mk = (g: number) => tradeDrop(leftDrop(ribbonDrop(def.start({ c: 372, u: "ones" }), g), 2), "tens");
    const norm = (x: string) => x.replace(/<g id="(ribbon-0|hg|big)"[\s\S]*?<\/g>/g, "");
    expect(norm(html(mk(37)))).toBe(norm(html(mk(36))));
  });

  it("works at the largest values: 10,000 ones is a thousand groups over ten full lanes, and played through", () => {
    const s = play(10000, "ones");
    expect(s.g).toBe(1000);
    const h = html(s);
    for (let i = 0; i < 10; i++) expect(h).toContain(`id="ribbon-${i}"`);
    expect(def.result(s)).toBe("1000 tens");
    expect(one("result", { c: 10000, u: "ones" }, def.result(s))).toBe("right");
    expect(owns(play(10000, "ones")).length).toBe(2);
  });
});
