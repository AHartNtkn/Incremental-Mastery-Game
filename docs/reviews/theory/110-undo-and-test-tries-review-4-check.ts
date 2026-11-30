// Theory review 4 of note 110 (round 2, reader B). Two measurements, no writes.
//
// 1. Note 110 §3's rules (3a to 3d, with undo set aside) applied as a filter on the running
//    session's offers, explored exhaustively on a compiled two-method item (compile.test.ts's
//    27 + 45 fixture) and on the game's stub and fallback items, in lesson, test and guide
//    mode. Prints the largest commit and refusal counts reached against §3e's bounds.
// 2. The lesson's "Done" (Session.submit, as game/src/ui/ItemRunner.tsx calls it) pressed
//    repeatedly on an unfinished stub item: how many presses the session accepts and logs.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-4-check.ts
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session, type Mode, REFUSED_PER_SITE } from "../../../interfaces/src/engine/session";
import type { BankProblem, Item, Move, Translation } from "../../../interfaces/src/engine/types";
import { STUB_MODULE } from "../../../game/src/content/stub";
import { fallbackItems } from "../../../game/src/content/fallback";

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
};
const tr: Translation = { types: {
  "add.ones": { mode: "drag", template: "number-board" }, "add.decide_carry": { mode: "drag", template: "option-drop" },
  "add.tens_carry": { mode: "drag", template: "number-board" }, "write.two": { mode: "entry", template: "number-field" },
  "add.tens": { mode: "drag", template: "number-board" }, "add.whole": { mode: "entry", template: "number-field" },
}, conventions: { carriers: ["number-card", "option-chip", "answer-slot"] }, families: { add2: { layout_id: "rack" } } };
const kit: TemplateKit = {
  responses: (template, step) => (template === "option-drop" ? step.options ?? [] : ["0", "1"].concat(step.result as any)),
  givenCarrier: () => "number-card",
  productCarrier: (template) => (template === "option-drop" ? "option-chip" : "answer-slot"),
};

type Run = { moves: { m: Move | "submit" }[] };

// §3 as a filter over what the session offers: 3b one standing commit per site (from item.site),
// 3c no commit in a test at kept = budget, 3a a finished guide offers nothing. 3d: budget finite.
function offered<S>(ses: Session<S>, item: Item<S>, standing: Set<string>, mode: Mode, cands: Move[]): Move[] {
  if (ses.submitted) return [];
  if (mode === "guide" && ses.guide?.done) return [];
  if (mode === "test" && ses.kept >= item.budget) return [];
  return cands.filter((m) => !standing.has(item.site!(ses.state, m)));
}

function explore<S>(label: string, mk: () => Session<S>, item: Item<S>, mode: Mode, cands: (s: Session<S>) => Move[], s: number) {
  let maxCommits = 0, maxRefused = 0, maxKept = 0, runs = 0;
  const go = (prefix: Move[]) => {
    const ses = mk(); const standing = new Set<string>();
    for (const m of prefix) {
      const site = mode === "guide" ? `guide:${ses.guide!.view(0).step}` : item.site!(ses.state, m);
      const r = ses.commit(m);
      if (r.accepted && mode !== "guide") standing.add(site);
    }
    const next = offered(ses, item, standing, mode, cands(ses));
    if (!next.length || prefix.length > 40) {
      runs++;
      maxCommits = Math.max(maxCommits, prefix.length); maxRefused = Math.max(maxRefused, ses.refused); maxKept = Math.max(maxKept, ses.kept);
      if (prefix.length > 40) console.log(`  ${label}: UNBOUNDED (over 40 commits)`);
      return;
    }
    for (const m of next) go([...prefix, m]);
  };
  go([]);
  const bound = mode === "test" ? `commits <= min(s, budget) = ${Math.min(s, item.budget)}`
    : mode === "lesson" ? `standing <= s = ${s}, refusals <= 2s+1 = ${2 * s + 1}`
    : `accepted <= s_g = ${s}, refused <= 2s_g+1 = ${2 * s + 1}`;
  console.log(`  ${label} ${mode}: runs ${runs}; max commits ${maxCommits}, kept ${maxKept}, refused ${maxRefused}  [${bound}]`);
}

console.log(`1. §3's rules, undo set aside (REFUSED_PER_SITE = ${REFUSED_PER_SITE})`);
const c = compileItem(problem, tr, kit, { prompt: "Add 27 and 45.", base: new Set<string>() });
const sites = new Set(c.methods.flatMap((m) => m.steps.map((st) => st.key!)));
console.log(`  compiled q1: s = ${sites.size} distinct sites over both methods, budget = ${c.item.budget}, script ${c.item.script.length} steps`);
const compiledCands = (ses: Session<any>) => c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(ses.state));
for (const mode of ["lesson", "test"] as Mode[]) explore("compiled q1", () => new Session(c.catalog, c.item, mode, () => 0), c.item, mode, compiledCands, sites.size);
// guide: the directed move, or one misdirected move (a wrong response at the directed step)
const guideCands = (ses: Session<any>) => {
  const st = c.item.script[ses.guide!.view(0).step]; if (!st) return [];
  const other = compiledCands(ses).find((m) => m.kind !== st.move.kind || m.args.join() !== st.move.args.join());
  return other ? [st.move, other] : [st.move];
};
explore("compiled q1", () => new Session(c.catalog, c.item, "guide", () => 0, 0, 0), c.item, "guide", guideCands, c.item.script.length);

// stub and fallback items with budget 1 (3d); answers: the right one and one wrong one
const stubIds = Object.keys(STUB_MODULE.ITEMS).slice(0, 2);
for (const id of stubIds) {
  const it0 = STUB_MODULE.ITEMS[id] as Item<any>; const it = { ...it0, budget: 1 };
  const right = it.scriptFor ? it.scriptFor(0)[0].move : it.script[0].move;
  const wrong: Move = right.kind.startsWith("resize") ? { kind: right.kind, args: [1, 1] } : { kind: right.kind, args: [Number(right.args[0]) + 1] };
  for (const mode of ["lesson", "test", "guide"] as Mode[])
    explore(`stub ${id}`, () => new Session(STUB_MODULE.CATALOG as any, it, mode, () => 0, 0, 0), it, mode, () => [right, wrong], 1);
}
const fb = fallbackItems({ nodes: [{ id: "n" }], items: { f1: { node: "n", example: { prompt: "p", answer: "42" } } } } as any, () => false);
const f1 = { ...fb.items.f1, budget: 1 };
for (const mode of ["lesson", "test", "guide"] as Mode[])
  explore("fallback f1", () => new Session(fb.catalog, f1, mode, () => 0, 0, 0), f1, mode, () => [{ kind: f1.script[0].move.kind, args: ["42"] }, { kind: f1.script[0].move.kind, args: ["41"] }], 1);

console.log("2. Lesson 'Done' on an unfinished item (Session.submit as ItemRunner.tsx calls it)");
for (const [label, cat, item] of [["stub " + stubIds[0], STUB_MODULE.CATALOG, STUB_MODULE.ITEMS[stubIds[0]]], ["compiled q1", c.catalog, c.item]] as const) {
  const ses = new Session(cat as any, item as any, "lesson", () => 0);
  let failed = 0;
  for (let i = 0; i < 1000; i++) if (!ses.submit().ok) failed++;
  console.log(`  ${label} lesson: 1000 presses of Done, ${failed} failed verdicts, ended ${!!ses.submitted}, submit entries logged ${ses.log.filter((e) => e.step === "submit").length}`);
}

console.log("3. A test today: a slip at a site, then the right commit at the same site, no undo (what 3b removes)");
{
  const ses = new Session(c.catalog, c.item, "test", () => 0);
  const byRule = (rule: string, right: boolean) => {
    const offs = c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(ses.state)).filter((m) => m.kind === rule);
    const ok = c.catalog.modules.get(rule)!.oracle!(ses.state)[0];
    return right ? ok : offs.find((m) => m.args.join() !== ok.args.join())!;
  };
  const seq: [string, boolean][] = [["add.tens", false], ["add.tens", true], ["add.ones", true], ["add.whole", true]];
  for (const [rule, right] of seq) ses.commit(byRule(rule, right));
  const v = ses.submit();
  console.log(`  compiled q1 test (method tens_first, 3 steps, budget ${c.item.budget}): kept ${ses.kept}, verdict ${v.ok ? "pass" : "fail: " + v.error}`);
}
