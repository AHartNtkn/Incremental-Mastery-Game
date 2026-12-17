import { execFileSync } from "node:child_process";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { FINISH, TIMES, countOf, equivScale as def, handleDrops, isBase, liftDrop, pullDrop, type EquivState } from "./equiv_scale";
import { LIBRARY } from "../index";
import { records } from "../framework";

/** The procedure's judge, on many acts at once: [rule, inputs by name, result] each, answered "right", "wrong" or "out". */
function judge(cases: [string, Record<string, unknown>, unknown][]): string[] {
  const py = [
    "import sys, json",
    "sys.path.insert(0, 'procedure')",
    "import rules",
    "R = rules.load('content/grade4')['equiv_scale']",
    "print(json.dumps([rules.verdict(R[c[0]], c[1], c[2]) for c in json.load(sys.stdin)]))",
  ].join("\n");
  return JSON.parse(execFileSync("python3", ["-c", py], { cwd: "..", input: JSON.stringify(cases), encoding: "utf8" }));
}
const one = (rule: string, inputs: Record<string, unknown>, result: unknown) => judge([[rule, inputs, result]])[0];

type Own = Extract<EquivState["steps"][number], { kind: "own" }>;
const owns = (s: EquivState) => s.steps.filter((r): r is Own => r.kind === "own");

/** Lay a count on the counter, one pull per place that needs chips. */
const lay = (s: EquivState, c: number): EquivState => {
  String(c).split("").reverse().forEach((ch, p) => { if (Number(ch) !== s.digits[p]) s = pullDrop(s, p, Number(ch)); });
  return s;
};
/** A player who knows the method: n × k into the numerator slot, then d × k into the denominator slot. */
function play(x: string, k: number, order: ("num" | "den")[] = ["num", "den"]): EquivState {
  const [n, d] = x.split("/").map(Number);
  let s = def.start({ x, k });
  for (const slot of order) s = liftDrop(lay(s, (slot === "num" ? n : d) * k), slot);
  return s;
}

describe("equiv_scale component", () => {
  it("is in the library; starts from the givens alone: an empty counter, empty slots, no result", () => {
    expect(LIBRARY.grade4["equiv_scale"]).toBe(def);
    const s = def.start({ x: "3/4", k: 5 });
    expect(s).toMatchObject({ skill: "equiv_scale", n: 3, d: 4, k: 5, digits: [0, 0, 0, 0, 0], steps: [], calls: {} });
    expect(s.num).toBeUndefined();
    expect(def.result(s)).toBeUndefined();
    expect(def.resultPieces!(s)).toEqual([]);
    expect(def.moves(s).length).toBe(5 * 9 + 2); // every handle to every other height, and the counter to each slot
  });

  it("es.times: the first count lifted onto a slot is recorded as rule `times` takes it, right and wrong alike", () => {
    const cases: [string, number, number][] = [["3/4", 5, 15], ["3/4", 5, 16], ["99/100", 100, 9900], ["99/100", 100, 9000], ["1/100", 100, 100], ["7/9", 8, 56], ["0/5", 7, 0]];
    for (const [x, k, c] of cases) {
      const [n, d] = x.split("/").map(Number);
      for (const slot of ["num", "den"] as const) {
        const s = liftDrop(lay(def.start({ x, k }), c), slot);
        const r = owns(s).pop()!;
        const part = slot === "num" ? n : d;
        expect(r).toMatchObject({ rule: TIMES, inputs: [part, k], result: c });
        expect(one("times", { part, k }, r.result)).toBe(c === part * k ? "right" : "wrong");
      }
    }
  });

  it("es.finish: the second count lifted writes the fraction; recorded as rule `finish` takes it, either order, right and wrong alike", () => {
    for (const order of [["num", "den"], ["den", "num"]] as const) {
      let s = def.start({ x: "7/9", k: 8 });
      s = liftDrop(lay(s, order[0] === "num" ? 56 : 72), order[0]);
      s = liftDrop(lay(s, order[1] === "num" ? 56 : 72), order[1]);
      const r = owns(s).pop()!;
      expect(r.rule).toBe(FINISH);
      expect(r.result).toBe("56/72");
      expect(r.inputs).toEqual(["7/9", 8, order[0] === "num" ? 56 : 72]);
      expect(one("finish", { x: "7/9", k: 8, scaled: r.inputs[2] }, r.result)).toBe("right");
    }
    // a wrong second count, and a slot that already held one being replaced
    let s = liftDrop(lay(def.start({ x: "7/9", k: 8 }), 56), "num");
    const bad = liftDrop(lay(s, 71), "den");
    expect(one("finish", { x: "7/9", k: 8, scaled: 56 }, owns(bad).pop()!.result)).toBe("wrong");
    const again = liftDrop(lay(bad, 72), "den");
    expect(def.result(again)).toBe("56/72");
    expect(owns(again).map((r) => r.rule)).toEqual([TIMES, FINISH, FINISH]);
    // the same count lifted twice onto the first slot is the first product again: nothing is finished
    const twice = liftDrop(lay(liftDrop(lay(def.start({ x: "7/9", k: 8 }), 56), "num"), 50), "num");
    expect(def.result(twice)).toBeUndefined();
  });

  it("what the player builds agrees with the skill: a finished result is right by rule `result`, at the largest values too", () => {
    const xs: [string, number][] = [["3/4", 5], ["7/8", 12], ["1/2", 1], ["100/100", 100], ["99/100", 100], ["1/100", 99], ["100/1", 100], ["37/64", 83], ["5/3", 1], ["0/7", 9], ["9/10", 10]];
    const cases = xs.flatMap(([x, k]) => (["num", "den"] as const).map((first) => [x, k, first] as const));
    const verdicts = judge(cases.map(([x, k, first]) => ["result", { x, k }, def.result(play(x, k, first === "num" ? ["num", "den"] : ["den", "num"]))]));
    expect(verdicts.every((v) => v === "right")).toBe(true);
    // each own step of the plays is right by its rule
    const acts = cases.flatMap(([x, k, first]) => owns(play(x, k, first === "num" ? ["num", "den"] : ["den", "num"])).map((r) =>
      r.rule === TIMES ? ["times", { part: r.inputs[0], k }, r.result] : ["finish", { x, k, scaled: r.inputs[2] }, r.result]) as [string, Record<string, unknown>, unknown][]);
    expect(judge(acts).every((v) => v === "right")).toBe(true);
    expect(def.result(play("99/100", 100))).toBe("9900/10000");
  });

  it("wrong builds are carried out as they are and judged wrong: unscaled, one number scaled, the fraction upside down, a wrong product", () => {
    const x = "3/4", k = 5;
    const fin = (a: number, b: number) => def.result(liftDrop(lay(liftDrop(lay(def.start({ x, k }), a), "num"), b), "den"));
    expect(one("result", { x, k }, fin(15, 20))).toBe("right");
    expect(one("result", { x, k }, fin(3, 4))).toBe("wrong"); // not scaled
    expect(one("result", { x, k }, fin(15, 4))).toBe("wrong"); // one number scaled
    expect(one("result", { x, k }, fin(20, 15))).toBe("wrong"); // upside down
    expect(one("result", { x, k }, fin(15, 21))).toBe("wrong"); // a slipped product
    expect(one("result", { x, k }, fin(18, 24))).toBe("wrong"); // equal, but scaled by 6
  });

  it("a `times` is the base's on one-digit factors and the player's beyond (the same gesture on both)", () => {
    // `one_digit_product` takes factors 0 to 9; nothing in the base list gives a larger product
    expect(isBase(TIMES, [3, 5])).toBe(true);
    expect(isBase(TIMES, [9, 9])).toBe(true);
    expect(isBase(TIMES, [0, 7])).toBe(true);
    expect(isBase(TIMES, [10, 5])).toBe(false);
    expect(isBase(TIMES, [7, 12])).toBe(false);
    expect(isBase(TIMES, [100, 100])).toBe(false);
    expect(isBase(FINISH, [3, 5, 4])).toBe(false);
    // the component carries both kinds out the same way: chips laid by the hand, recorded as laid
    for (const [x, k, c] of [["3/4", 5, 15], ["37/64", 83, 3071]] as [string, number, number][]) {
      const s = liftDrop(lay(def.start({ x, k }), c), "num");
      expect(owns(s)[0]).toMatchObject({ rule: TIMES, result: c });
    }
  });

  it("records, moves and dragged: every drop is one recorded step; dragged names the piece whose drop it is", () => {
    let s = def.start({ x: "3/4", k: 5 });
    s = pullDrop(pullDrop(s, 0, 5), 1, 1);
    expect(s.steps.map((r) => r.kind)).toEqual(["part", "part"]);
    expect(s.steps.every((r) => r.kind === "part" && r.rule === TIMES)).toBe(true);
    s = liftDrop(s, "num");
    expect(s.steps.map((r) => r.kind)).toEqual(["part", "part", "own"]);
    expect(s.digits).toEqual([0, 0, 0, 0, 0]); // the counter is empty again
    s = pullDrop(s, 2, 3);
    expect(s.steps.at(-1)).toEqual({ kind: "part", rule: FINISH }); // with a count in a slot, laying another is the finishing step's
    const r = records(s);
    expect(r.every((x) => x.chain.join(">") === "equiv_scale")).toBe(true);
    const m = def.moves(s);
    expect(m.length).toBe(5 * 9 + 2);
    const ids = new Set(m.map((t) => def.dragged(t)));
    expect([...ids].sort()).toEqual(["h-0", "h-1", "h-2", "h-3", "h-4", "pad"]);
    expect(def.dragged(liftDrop(s, "den"))).toBe("pad");
    expect(def.dragged(pullDrop(s, 3, 1))).toBe("h-3");
    expect(handleDrops(s, 2).map((t) => t.digits[2])).toEqual([0, 1, 2, 4, 5, 6, 7, 8, 9]);
    expect(countOf([4, 3, 2, 1, 1])).toBe(11234);
    expect(def.resultPieces!(s)).toEqual([{ id: "num", value: 15 }]);
    expect(def.resultPieces!(liftDrop(s, "den"))).toEqual([{ id: "num", value: 15 }, { id: "den", value: 300 }]);
  });

  const html = (st: EquivState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 900, height: 570, onDropState: () => {} } as never));

  it("draws every piece with an id; the givens once, and not where a caller shows them; nothing before a move depends on the answer", () => {
    const s = def.start({ x: "3/4", k: 5 });
    const h = html(s);
    expect(h.match(/>3\/4</g)?.length).toBe(1);
    expect(html({ ...s, shown: ["x"] })).not.toContain(">3/4<");
    expect(html({ ...s, shown: ["x"] })).not.toContain('id="bar"');
    expect(html({ ...s, shown: ["k"] })).not.toContain("× 5");
    for (const id of ["num", "den", "pad", "h-0", "h-4", "counter"]) expect(h).toContain(`id="${id}"`);
    // the empty counter and slots are drawn the same whatever the fraction and the multiplier are
    const mine = (x: string) => (x.match(/<[a-z]+ id="(counter|board|col-\d|h-\d|chip-[^"]*|pad|num|den|vinculum)"[^>]*>/g) ?? []).join("");
    expect(mine(html(def.start({ x: "3/4", k: 5 })))).toBe(mine(html(def.start({ x: "99/100", k: 100 }))));
    expect(mine(h)).toContain('id="den"');
    // laid pieces are drawn with ids a caller can act on
    const t = play("3/4", 5);
    const ht = html(t);
    for (const p of def.resultPieces!(t)) expect(ht).toContain(`id="${p.id}"`);
  });

  it("a right and a wrong build look alike: nothing is coloured or marked by what is correct", () => {
    const right = play("3/4", 5), wrong = liftDrop(lay(liftDrop(lay(def.start({ x: "3/4", k: 5 }), 15), "num"), 21), "den");
    expect(html(right).replace(/>\d+</g, ">q<")).toBe(html(wrong).replace(/>\d+</g, ">q<"));
  });

  it("works at the largest values: 100/100, 1/100, 100/1 and 99/100 times 100 are played through and drawn", () => {
    for (const [x, k] of [["100/100", 100], ["99/100", 100], ["1/100", 100], ["100/1", 100], ["100/99", 99], ["100/3", 97]] as [string, number][]) {
      const s = play(x, k);
      expect(owns(s).length).toBe(2);
      expect(html(s)).toContain('id="bar"');
      expect(html(s)).toContain('id="lens"');
    }
  });
});
