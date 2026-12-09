// The game's side of a packaged item (item.ts) on grade 4's pilot: product(a, b)'s problem replayed on its
// component, judged by the subject's own rules and checker (run in Pyodide, as the game runs them).
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { beforeAll, describe, expect, it } from "vitest";
import { pythonRules, type Rules } from "../engine/rules";
import { allMoves, begin, call, callResult, drawCall, type ComponentDef, type ComponentState } from "./framework";
import { LIBRARY } from "./index";
import { dropped, instructed, judge, observed, scriptDrops, walkOf, type ItemRecord, type SkillItem } from "./item";

const ROOT = join(__dirname, "../../..");
const PROC = join(ROOT, "content/grade4/procedure");
const read = (p: string) => readFileSync(p, "utf8");
const record = (JSON.parse(read(join(ROOT, "interfaces/src/grade4/items.json"))) as { items: Record<string, ItemRecord> }).items["product(a, b)"];
const lib = (s: string) => LIBRARY.grade4[s];
const item: SkillItem = { ...record, def: lib(record.component), lib, checker: "product" };

let rules: Rules;
beforeAll(async () => {
  rules = await pythonRules({
    construct: read(join(ROOT, "procedure/construct.py")),
    subject: Object.fromEntries(["productions.py", "checkers.py", "tools/base_map.py", "domain/collect/base.json"].map((f) => [f, read(join(PROC, f))])),
  });
}, 60_000);

/** The end state of problem k's worked example. */
function replayed(k: number): ComponentState {
  let s = item.def.start(item.problems[k].givens);
  for (const entry of item.scripts[k]) for (const ix of entry) s = allMoves(item.def, s, lib)[ix];
  return s;
}

describe("a packaged item, as the game plays it (note 170)", () => {
  it("walks the worked example drop by drop, each made in the skill's own component with its step's reason", () => {
    const walk = walkOf(item, 0);
    expect(walk.length).toBe(item.scripts[0].reduce((n, e) => n + e.length, 0));
    expect(walk.every((d) => instructed(item, d.record))).toBe(true);
    expect(walk.slice(0, -1).every((d) => d.reason)).toBe(true);
    expect(scriptDrops(item, 0)).toEqual({ "product(a, b)": walk.length });
  });
  it("passes the worked example's end state, judged by the rules and the checker, and credits the skill", () => {
    const v = judge(item, 0, replayed(0), rules);
    expect(v.answer).toBe(true);
    expect(v.ok).toBe(true);
    expect(v.marks.some((m) => m.verdict === "base")).toBe(true);
    expect(observed(item, v)).toEqual({ "product(a, b)": true });
  });
  it("fails a wrong step even where the player's answer is the product, and blames the skill", () => {
    // the worked example with its pv.place_product drop pulled one place too far, then stated
    let s = item.def.start(item.problems[0].givens);
    for (const entry of item.scripts[0].slice(0, -1)) for (const ix of entry) {
      const next = allMoves(item.def, s, lib)[ix];
      const r = dropped(s, next)!.record;
      s = r.kind === "own" && r.rule === "pv.place_product"
        ? allMoves(item.def, s, lib).find((x) => { const q = dropped(s, x)?.record; return q?.kind === "own" && q.rule === r.rule && q.result === (r.result as number) * 10; })!
        : next;
    }
    const stated = allMoves(item.def, s, lib).find((x) => { const q = dropped(s, x)?.record; return q?.kind === "own" && q.rule === "ans.state"; })!;
    const v = judge(item, 0, { ...stated, g: undefined } as ComponentState, rules);
    expect(v.answer).toBe(false);
    expect(v.ok).toBe(false);
    expect(v.marks.filter((m) => m.verdict === "wrong").map((m) => (m.record as { rule: string }).rule)).toEqual(["pv.place_product"]);
    expect(observed(item, v)).toEqual({ "product(a, b)": false });
  });
  it("gives no answer and fails an end state with nothing stated", () => {
    const v = judge(item, 0, item.def.start(item.problems[0].givens), rules);
    expect(v).toEqual({ ok: false, answer: false, marks: [] });
  });
});

/** A caller made only for this test: it calls product(a, b) on its givens and states the product as its answer. */
type CallerState = ComponentState & { a: number; b: number };
const caller: ComponentDef<CallerState> = {
  skill: "caller(a, b)",
  start: (g) => begin("caller(a, b)", { a: g.a as number, b: g.b as number }),
  draggable: (props) => <g id="caller">{drawCall(props, lib("product(a, b)"), "p")}</g>,
  result: (s) => callResult(s, lib("product(a, b)"), "p"),
  moves: (s) => (s.calls.p ? [] : [call(s, lib("product(a, b)"), "p", { a: s.a, b: s.b })]),
  dragged: () => "caller",
};

describe("a drop inside a contained skill's component (note 169, \"A contained skill is called, not copied\")", () => {
  const outer: SkillItem = { node: caller.skill, component: caller.skill, prompt: "", problems: [{ givens: { a: 20, b: 40 }, steps: [], answer: "" }], scripts: [[]], draw: { classes: [0], accepts: [[0]], g: [1], sheet: true }, def: caller, lib, checker: "product" };
  it("is the contained skill's: the call is the caller's, instructed in its walk; the drop inside is not", () => {
    const s0 = outer.def.start(outer.problems[0].givens);
    const s1 = allMoves(outer.def, s0, lib).find((x) => dropped(s0, x)?.record.kind === "call")!;
    const made = dropped(s0, s1)!;
    expect(made.chain).toEqual([outer.node]);
    expect(instructed(outer, made)).toBe(true);
    const s2 = allMoves(outer.def, s1, lib).find((x) => dropped(s1, x)?.chain.length === 2)!;
    const inner = dropped(s1, s2)!;
    expect(inner.chain).toEqual([outer.node, "product(a, b)"]);
    expect(instructed(outer, inner)).toBe(false);
    // judged by the subject's rules where it was made; a call observes nothing, and no answer fails the caller
    const v = judge(outer, 0, s2, rules);
    expect(v.marks.map((m) => m.chain.at(-1))).toEqual([outer.node, "product(a, b)"]);
    expect(v.ok).toBe(false);
    expect(observed(outer, v)[outer.node]).toBe(false);
  });
});
