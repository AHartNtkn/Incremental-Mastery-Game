// Theory review 6 of note 110 (round 3, reader B). Measurements only; writes nothing.
//
// 1. Note 110 round 3's §3 (3a, 3c in every mode, 3d budget 1 on hand-written items, rule 5 the
//    finished guide, 3f the lesson's Done; 3b dropped; undo set aside) applied as a filter on what
//    the running session offers, with Done as an act. Every play-through is enumerated on a
//    compiled two-method item (compile.test.ts's 27 + 45 fixture), on stub items of both widgets
//    and on a fallback item, in lesson, test and guide mode. Done ends a lesson on a pass and a
//    guide when pressed (game/src/ui/ItemRunner.tsx), and a test always (Session.submit).
// 2. 3c's claim "It changes no lesson of a compiled item": the lesson states at which the 3c filter
//    removes a commit the session offers today.
// 3. What 3c removes in a test with no undo: the per-unit outcomes game/src/core/blame.ts reads from a
//    failed test, with and without a commit past the cap.
// 4. Undo under U2 (u = 1 per site, the withdrawn commit's site) added to 1, in a test, against §4b's
//    "U2's cost is at most s more commits and s undos per run".
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-6-check.ts
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session, type Mode, type Catalog } from "../../../interfaces/src/engine/session";
import type { BankProblem, Item, Move, Translation } from "../../../interfaces/src/engine/types";
import { STUB_MODULE } from "../../../game/src/content/stub";
import { fallbackItems } from "../../../game/src/content/fallback";
import { outcomeOf } from "../../../game/src/core/blame";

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

type Act = { k: "commit"; m: Move } | { k: "done" } | { k: "undo" };
type Opts = { undoPerSite?: number; cap?: boolean };

// Round 3's §3 over the session as it runs. `actSince` is 3f's "an act since the last failed submission".
class Run<S> {
  ses: Session<S>; actSince = true; ended = false; submits = 0; undos = new Map<string, number>(); sitesKept: string[] = [];
  constructor(readonly mk: () => Session<S>, readonly item: Item<S>, readonly mode: Mode, readonly o: Opts) { this.ses = mk(); }
  commitsOffered(cands: Move[]): Move[] {
    if (this.ended || this.ses.submitted) return [];
    if (this.mode === "guide" && this.ses.guide?.done) return [];              // rule 5
    if ((this.o.cap ?? true) && this.ses.kept >= this.item.budget) return [];  // 3c, every mode
    return cands;
  }
  doneOffered(): boolean {
    if (this.ended) return false;
    if (this.mode === "guide") return !!this.ses.guide?.done;                  // ItemRunner: Done only once the walk is done
    if (this.mode === "lesson" && !this.ses.submitted) return this.actSince;   // 3f
    return true;                                                               // test; or an ended lesson hands its verdict on
  }
  undoOffered(): boolean {
    if (this.ended || this.ses.submitted || !this.o.undoPerSite || !this.ses.kept) return false;
    const site = this.sitesKept[this.sitesKept.length - 1];
    return (this.undos.get(site) ?? 0) < this.o.undoPerSite;                    // U2: u undos at a site
  }
  apply(a: Act) {
    if (a.k === "commit") {
      const site = this.mode === "guide" ? `guide:${this.ses.guide!.view(0).step}` : this.item.site!(this.ses.state, a.m);
      let r;
      try { r = this.ses.commit(a.m); } catch { this.ended = true; return; }   // the session throws (stub items grade no act after a kept wrong one)
      if (r.accepted) this.sitesKept.push(site);
      this.actSince = true;
    } else if (a.k === "undo") {
      const site = this.sitesKept.pop()!;
      this.undos.set(site, (this.undos.get(site) ?? 0) + 1);
      this.ses.undo(); this.actSince = true;
    } else {
      const wasEnded = !!this.ses.submitted;
      const v = this.ses.submit(); this.submits++;
      if (this.mode === "test" || this.mode === "guide" || v.ok || wasEnded) this.ended = true;
      else this.actSince = false;
    }
  }
}

// A memoized search over distinct run states (everything that bears on what follows), with a cycle
// check: a cycle among reachable states is an unbounded run. Each counter is maximized over all runs.
type Max = { acts: number; commits: number; refused: number; submits: number; undos: number; kept: number };
function explore<S>(label: string, mk: () => Session<S>, item: Item<S>, mode: Mode, cands: (r: Run<S>) => Move[], o: Opts) {
  const memo = new Map<string, Max>(), onStack = new Set<string>();
  let states = 0, cycle = false, deep = false;
  const keyOf = (r: Run<S>) => JSON.stringify([r.ses.state, (r.ses as any).history, (r.ses as any).afterWrong, [...r.ses.refusedAt].sort(), r.ses.refused,
    !!r.ses.submitted, r.ses.guide?.step, r.actSince, r.ended, [...r.undos].sort(), r.sitesKept]);
  const go = (prefix: Act[]): Max => {
    const r = new Run(mk, item, mode, o);
    for (const a of prefix) r.apply(a);
    const key = keyOf(r);
    if (memo.has(key)) return memo.get(key)!;
    if (prefix.length > 30) deep = true;
    if (onStack.has(key) || prefix.length > 30) { if (onStack.has(key)) cycle = true; return { acts: Infinity, commits: Infinity, refused: Infinity, submits: Infinity, undos: Infinity, kept: Infinity }; }
    onStack.add(key); states++;
    const next: Act[] = [
      ...r.commitsOffered(cands(r)).map((m) => ({ k: "commit", m }) as Act),
      ...(r.undoOffered() ? [{ k: "undo" } as Act] : []),
      ...(r.doneOffered() ? [{ k: "done" } as Act] : []),
    ];
    const best: Max = { acts: 0, commits: 0, refused: 0, submits: 0, undos: 0, kept: r.ses.kept };
    for (const a of next) {
      const after = new Run(mk, item, mode, o); for (const b of prefix) after.apply(b);
      const ref0 = after.ses.refused; after.apply(a);
      const sub = go([...prefix, a]);
      best.acts = Math.max(best.acts, 1 + sub.acts);
      best.commits = Math.max(best.commits, (a.k === "commit" ? 1 : 0) + sub.commits);
      best.refused = Math.max(best.refused, (after.ses.refused - ref0) + sub.refused);
      best.submits = Math.max(best.submits, (a.k === "done" ? 1 : 0) + sub.submits);
      best.undos = Math.max(best.undos, (a.k === "undo" ? 1 : 0) + sub.undos);
      best.kept = Math.max(best.kept, sub.kept);
    }
    onStack.delete(key); memo.set(key, best);
    return best;
  };
  const m = go([]);
  console.log(`  ${label} ${mode}${o.undoPerSite ? ` (U2, u=${o.undoPerSite})` : ""}${o.cap === false ? " (no 3c)" : ""}: ${states} states, ${cycle ? "CYCLE (unbounded)" : deep ? "a run passed 30 acts (unbounded)" : "no cycle"}; max acts ${m.acts}, commits ${m.commits}, refused ${m.refused}, submissions ${m.submits}, undos ${m.undos}, kept ${m.kept}`);
  return m;
}

const c = compileItem(problem, tr, kit, { prompt: "Add 27 and 45.", base: new Set<string>() });
const s = new Set(c.methods.flatMap((m) => m.steps.map((st) => st.key!))).size;
const compiledCands = (r: Run<any>) => c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(r.ses.state));
const guideCands = (r: Run<any>) => {
  const st = c.item.script[r.ses.guide!.view(0).step]; if (!st) return [];
  const other = compiledCands(r).find((m) => m.kind !== st.move.kind || m.args.join() !== st.move.args.join());
  return other ? [st.move, other] : [st.move];
};

console.log("1. Round 3's §3, undo set aside, Done as an act");
console.log(`  compiled q1: s = ${s}, budget ${c.item.budget}, guide script ${c.item.script.length}`);
for (const mode of ["lesson", "test"] as Mode[]) explore("compiled q1", () => new Session(c.catalog, c.item, mode, () => 0), c.item, mode, compiledCands, {});
explore("compiled q1", () => new Session(c.catalog, c.item, "guide", () => 0, 0, 0), c.item, "guide", guideCands, {});

const stubIds = Object.keys(STUB_MODULE.ITEMS);
const rectId = stubIds.find((id) => (STUB_MODULE.ITEMS[id] as Item<any>).script[0].move.kind.startsWith("resize"));
const numId = stubIds.find((id) => (STUB_MODULE.ITEMS[id] as Item<any>).script[0].move.kind.startsWith("answer"));
const handItems: [string, Catalog<any>, Item<any>, Move[]][] = [];
for (const id of [numId, rectId].filter(Boolean) as string[]) {
  const it = { ...(STUB_MODULE.ITEMS[id] as Item<any>), budget: 1 };   // 3d: the stub declares budget 1
  const right = it.script[0].move;
  const wrong: Move = right.kind.startsWith("resize") ? { kind: right.kind, args: [1, 1] } : { kind: right.kind, args: [Number(right.args[0]) + 1] };
  handItems.push([`stub ${id}`, STUB_MODULE.CATALOG as any, it, [right, wrong]]);
}
const fb = fallbackItems({ nodes: [{ id: "n" }], items: { f1: { node: "n", example: { prompt: "p", answer: "42" } } } } as any, () => false);
const f1 = { ...fb.items.f1, budget: 1 };
handItems.push(["fallback f1", fb.catalog, f1, [{ kind: f1.script[0].move.kind, args: ["42"] }, { kind: f1.script[0].move.kind, args: ["41"] }]]);
for (const [label, cat, it, mv] of handItems)
  for (const mode of ["lesson", "test", "guide"] as Mode[])
    explore(label, () => new Session(cat, it, mode, () => 0, 0, 0), it, mode, () => mv, {});
console.log("  the same hand-written items at their declared budget (Infinity), 3c and 3d not applied:");
for (const [label, cat, it0, mv] of handItems) {
  const it = { ...it0, budget: Infinity };
  explore(label, () => new Session(cat, it, "test", () => 0, 0, 0), it, "test", () => mv, { cap: false });
}

console.log("2. Lesson states of compiled q1 where 3c removes a commit the session offers today");
{
  let states = 0, removed = 0;
  const seen = new Set<string>();
  const go = (prefix: Move[]) => {
    const ses = new Session(c.catalog, c.item, "lesson", () => 0);
    for (const m of prefix) ses.commit(m);
    if (ses.submitted) return;
    const key = JSON.stringify(ses.state) + "|" + ses.kept + "|" + [...ses.refusedAt].join();
    if (seen.has(key)) return; seen.add(key); states++;
    const offs = c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(ses.state));
    if (ses.kept >= c.item.budget && offs.length) removed++;
    for (const m of offs) go([...prefix, m]);
  };
  go([]);
  console.log(`  ${states} distinct lesson states; 3c removes an offered commit at ${removed}`);
}

console.log("3. A failed test with no undo: per-unit outcomes blame.ts reads, with and without a commit past the cap");
{
  const node = { id: "q1", unit: "add2", components: ["add.ones", "add.decide_carry", "add.tens_carry", "write.two", "add.tens", "add.whole", "add2"] } as any;
  const ses = new Session(c.catalog, c.item, "test", () => 0);
  const pick = (rule: string, right: boolean) => {
    const offs = c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(ses.state)).filter((m) => m.kind === rule);
    return offs.find((m) => c.catalog.spec(m.kind).verdict(ses.state, m).ok === right)!;
  };
  // the columns method (budget-length), with one slip at add.ones corrected at once
  for (const [rule, right] of [["add.ones", false], ["add.ones", true], ["add.decide_carry", true], ["add.tens_carry", true]] as [string, boolean][]) ses.commit(pick(rule, right));
  const atCap = ses.kept, offeredAtCap = c.catalog.visible(c.item.palette).flatMap((sp) => sp.offers(ses.state)).filter((m) => m.kind === "write.two").length;
  const under3c = new Session(c.catalog, c.item, "test", () => 0);
  for (const e of ses.log) under3c.commit(e.move);
  const v3c = under3c.submit();
  const o3c = outcomeOf(node, v3c.ok, under3c.log);
  ses.commit(pick("write.two", true));
  const v = ses.submit();
  const o = outcomeOf(node, v.ok, ses.log);
  console.log(`  at kept ${atCap} = budget ${c.item.budget}, write.two offered today: ${offeredAtCap > 0}`);
  console.log(`  under 3c (write.two not offered): verdict ${v3c.ok ? "pass" : "fail"}; units ${JSON.stringify(o3c.units)}`);
  console.log(`  today (write.two committed, kept ${ses.kept}): verdict ${v.ok ? "pass" : "fail: " + v.error}; units ${JSON.stringify(o.units)}`);
}

console.log("4. Undo under U2 (u = 1 per site) with round 3's §3, in a test and a lesson");
{
  const t = explore("compiled q1", () => new Session(c.catalog, c.item, "test", () => 0), c.item, "test", compiledCands, { undoPerSite: 1 });
  console.log(`    §4b's claim: at most budget + s = ${c.item.budget + s} commits and s = ${s} undos`);
  explore("compiled q1", () => new Session(c.catalog, c.item, "lesson", () => 0), c.item, "lesson", compiledCands, { undoPerSite: 1 });
}
