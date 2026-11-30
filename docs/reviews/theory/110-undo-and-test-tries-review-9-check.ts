// Theory review 9 of note 110 (round 5, reader A). Measurements only; writes nothing.
//
// 1. Hand-written items at 3d's budget 1, in a lesson: after the right commit, does the session still take a
//    further commit (the number stubs offer their entry through `accepts`, so `offers()` lists nothing)?
// 2. 4d's test leg, "blame.ts reads the same failure under every option": on the compiled fixture (27 + 45) in a
//    test under F1, a wrong first commit, then (U3) every continuation within budget, or (one undo) the undo and
//    the script. Which runs pass, and what does blame.ts's outcomeOf observe for the slipped unit?
//
// Run from interfaces/:  node_modules/.bin/tsx ../docs/reviews/theory/110-undo-and-test-tries-review-9-check.ts
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session } from "../../../interfaces/src/engine/session";
import type { BankProblem, Item, Move, Translation } from "../../../interfaces/src/engine/types";
import { STUB_MODULE } from "../../../game/src/content/stub";
import { fallbackItems } from "../../../game/src/content/fallback";
import { outcomeOf } from "../../../game/src/core/blame";

console.log("1. Hand-written items at budget 1, lesson, after the right commit");
const fb = fallbackItems({ nodes: [{ id: "n" }], items: { f1: { node: "n", example: { prompt: "p", answer: "42" } } } } as any, () => false);
const cases: [string, any, Item<any>][] = [
  ...Object.keys(STUB_MODULE.ITEMS).map((id) => [`stub ${id}`, STUB_MODULE.CATALOG, { ...(STUB_MODULE.ITEMS[id] as Item<any>), budget: 1 }] as [string, any, Item<any>]),
  ["fallback f1", fb.catalog, { ...fb.items.f1, budget: 1 }],
];
let takes = 0;
for (const [label, cat, it] of cases) {
  const ses = new Session(cat, it, "lesson", () => 0, 0, 0);
  const right = label.startsWith("fallback") ? { kind: it.script[0].move.kind, args: ["42"] } : it.script[0].move;
  ses.commit(right);
  let r; try { r = ses.commit(right); } catch (e) { r = { accepted: false, verdict: { ok: false }, explanation: (e as Error).message }; }
  if (r.accepted) takes++;
  console.log(`  ${label}: offers() ${ses.offers().length}; the same right commit again accepted ${r.accepted}, kept now ${ses.kept}`);
}
console.log(`  ${takes} of ${cases.length} take a second right commit at kept = budget`);

console.log("2. Compiled fixture q1 in a test under F1: a slip, then U3 or one undo");
const problem: BankProblem = {
  id: "q1", family: "add2", givens: { a: [2, 7], b: [4, 5] },
  traces: [
    { method: "columns", steps: [
      { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "r" },
      { id: "s2", rule: "add.decide_carry", kind: "decision", inputs: ["step:s1"], result: "carry", options: ["carry", "no carry"], feature: "f", reason: "r" },
      { id: "s3", rule: "add.tens_carry", inputs: ["given:a#0", "given:b#0", "step:s2"], result: 7, reason: "r" },
      { id: "s4", rule: "write.two", inputs: ["step:s3", "step:s1"], result: 72, reason: "r" },
    ] },
    { method: "tens_first", steps: [
      { id: "t1", rule: "add.tens", inputs: ["given:a#0", "given:b#0"], result: 60, reason: "r" },
      { id: "t2", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "r" },
      { id: "t3", rule: "add.whole", inputs: ["step:t1", "step:t2"], result: 72, reason: "r" },
    ] },
  ],
} as any;
const tr: Translation = { types: {
  "add.ones": { mode: "drag", template: "number-board" }, "add.decide_carry": { mode: "drag", template: "option-drop" },
  "add.tens_carry": { mode: "drag", template: "number-board" }, "write.two": { mode: "entry", template: "number-field" },
  "add.tens": { mode: "drag", template: "number-board" }, "add.whole": { mode: "entry", template: "number-field" },
}, conventions: { carriers: ["number-card", "option-chip", "answer-slot"] }, families: { add2: { layout_id: "rack" } } } as any;
const kit: TemplateKit = {
  responses: (template, step) => (template === "option-drop" ? step.options ?? [] : ["0"].concat(step.result as any)),
  givenCarrier: () => "number-card",
  productCarrier: (template) => (template === "option-drop" ? "option-chip" : "answer-slot"),
} as any;
const c = compileItem(problem, tr, kit, { prompt: "Add 27 and 45.", base: new Set<string>() });
const node = { id: "n", unit: "node", components: [...new Set(c.methods.flatMap((m) => m.steps.map((st: any) => st.unit ?? st.rule)))] } as any;
const fresh = () => new Session(c.catalog, c.item, "test", () => 0, 0, 0);
const wrongs = fresh().offers().filter((m) => !c.catalog.spec(m.kind).verdict(fresh().state, m).ok);
let u3Pass = 0, u3Runs = 0, undoPass = 0;
const slipUnits = new Set<string>();
for (const w of wrongs) {
  // U3, F1: depth-first over every continuation within budget
  const walk = (ses: Session<any>, path: Move[]) => {
    if (ses.kept >= c.item.budget || !ses.offers().length) {
      u3Runs++;
      const s2 = fresh(); for (const m of path) s2.commit(m);
      if (s2.submit().ok) u3Pass++;
      return;
    }
    for (const m of ses.offers()) { const s2 = fresh(); for (const p of [...path, m]) s2.commit(p); walk(s2, [...path, m]); }
    const s2 = fresh(); for (const p of path) s2.commit(p); u3Runs++; if (s2.submit().ok) u3Pass++;
  };
  const s0 = fresh(); s0.commit(w); walk(s0, [w]);
  // one undo, then the first method's script
  const s1 = fresh(); s1.commit(w); s1.undo();
  for (const st of c.item.script) s1.commit(st.move);
  const v = s1.submit();
  if (v.ok) undoPass++;
  const out = outcomeOf(node, v.ok, s1.log);
  const slipped = s1.log.find((e) => e.accepted && e.unit !== "glue" && e.right === false)?.unit;
  if (slipped) slipUnits.add(`${slipped}: observed ${out.units[slipped]}`);
}
console.log(`  first-commit slips: ${wrongs.length}`);
console.log(`  U3, F1: ${u3Pass} of ${u3Runs} continuations pass`);
console.log(`  one undo then the script: ${undoPass} of ${wrongs.length} pass; slipped unit as blame.ts observes it: ${[...slipUnits].join("; ")}`);
