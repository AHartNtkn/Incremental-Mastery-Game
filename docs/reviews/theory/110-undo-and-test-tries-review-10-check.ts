// Theory review 10 of note 110 (round 5, reader B). Measurements only; writes nothing.
//
// 1. Hand-written items (14 stubs, one fallback) at 3d's budget 1, in a lesson: after the right commit,
//    which commits are still offered, which the lesson would accept (verdict ok), and the grade of the
//    state each accepted one leads to. This is what a form that ends the item on a past-cap commit,
//    graded on its state, would do in a lesson (not a form note 110 lists).
// 2. Every compiled grade 4 bank item, lesson mode, right commits only (a lesson keeps no other):
//    states at kept = budget that still offer any commit (3c: "enabled already offers nothing").
// 3. Every compiled grade 4 bank item, test mode, one slip at the first scripted step (a wrong commit of
//    the same kind), under F1 (no commit at kept = budget), three continuations:
//      U2: undo the slip, then the script;  U3a: no undo, the rest of the script;
//      U3b: no undo, the right commit at the same step, then the script while F1 allows.
//    Recorded: the verdict, and the units blame.ts observes (game/src/core/blame.ts outcomeOf).
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-10-check.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session } from "../../../interfaces/src/engine/session";
import type { BankProblem, Item, Move, Translation } from "../../../interfaces/src/engine/types";
import { STUB_MODULE } from "../../../game/src/content/stub";
import { fallbackItems } from "../../../game/src/content/fallback";
import { KIT as G4KIT } from "../../../interfaces/src/kits/grade4/index";
import { outcomeOf } from "../../../game/src/core/blame";

console.log("1. Hand-written items at budget 1, lesson, after the right commit");
{
  const fb = fallbackItems({ nodes: [{ id: "n" }], items: { f1: { node: "n", example: { prompt: "p", answer: "42" } } } } as any, () => false);
  const cases: [string, any, Item<any>][] = [
    ...Object.keys(STUB_MODULE.ITEMS).map((id) => [`stub ${id}`, STUB_MODULE.CATALOG, { ...(STUB_MODULE.ITEMS[id] as Item<any>), budget: 1 }] as [string, any, Item<any>]),
    ["fallback f1", fb.catalog, { ...fb.items.f1, budget: 1 }],
  ];
  let withOffers = 0, acceptedAll = 0, acceptedPass = 0;
  for (const [label, cat, it] of cases) {
    const ses = new Session(cat, it, "lesson", () => 0, 0, 0);
    const right = label.startsWith("fallback") ? { kind: it.script[0].move.kind, args: ["42"] } : it.script[0].move;
    ses.commit(right);
    const offers = ses.offers();
    const ok = offers.filter((m) => cat.spec(m.kind).verdict(ses.state, m).ok);
    const pass = ok.filter((m) => it.grade(cat.spec(m.kind).apply(ses.state, m).state).ok);
    if (offers.length) withOffers++;
    acceptedAll += ok.length; acceptedPass += pass.length;
    console.log(`  ${label}: grade ${it.grade(ses.state).ok ? "pass" : "fail"}; offered ${offers.length}, lesson accepts ${ok.length}, of which the state then grades pass ${pass.length}`);
  }
  console.log(`  ${cases.length} items, ${withOffers} still offer a commit; accepted past-cap commits ${acceptedAll}, leading to a passing state ${acceptedPass}`);
}

const ROOT = resolve(new URL("../../..", import.meta.url).pathname);
const PROC = join(ROOT, "content", "grade4", "procedure");
const tr: Translation = JSON.parse(readFileSync(join(PROC, "translation.json"), "utf8"));
const families: { id: string; requested?: string }[] = JSON.parse(readFileSync(join(PROC, "domain", "families.json"), "utf8"));
const goal = new Map(families.map((f) => [f.id, f.requested]));
const sig: { base: string[]; roles: Record<string, any> } = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
  "print(json.dumps({'base': sorted(C.base_of(P)), 'roles': {k: p.get('role') for k, p in sorted(P.items()) if p.get('role')}}))",
  join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
const items: ReturnType<typeof compileItem>[] = [];
let skipped = 0;
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) { skipped++; continue; }
  try { items.push(compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles })); } catch { skipped++; }
}
console.log(`\n(${items.length} grade 4 items compiled; ${skipped} bank problems refused or not compiling)`);

console.log("\n2. Lesson, right commits only: states at kept = budget that offer a commit");
{
  const LIMIT = Number(process.env.LIMIT ?? 20000);
  let total = 0, atCap = 0, leak = 0, capped = 0;
  for (const c of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    let n = 0, cut = false;
    const go = (hist: Move[]) => {
      if (n > LIMIT) { cut = true; return; }
      const ses = new Session(cat, item, "lesson", () => 0, 0, 0);
      for (const m of hist) ses.commit(m);
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept;
      if (seen.has(k)) return; seen.add(k); n++;
      const offers = ses.offers();
      if (ses.kept === item.budget) { atCap++; if (offers.length) leak++; return; }
      for (const m of offers) if (cat.spec(m.kind).verdict(ses.state, m).ok) go([...hist, m]);
    };
    go([]);
    total += n; if (cut) capped++;
  }
  console.log(`  ${items.length} items, ${total} lesson states (${capped} items cut at ${LIMIT}); at kept = budget: ${atCap} states, ${leak} offering a commit`);
}

console.log("\n3. Test, one slip at the first scripted step, F1");
{
  type R = { pass: boolean; observed: number; wrong: number; unobs: number };
  const tally: Record<string, { n: number; pass: number; unobs: number; wrongMarks: number }> = {};
  let n = 0, noSlip = 0, differ = 0, differObs = 0;
  for (const c of items) {
    const { catalog: cat, item } = c;
    const comps = [...new Set(item.script.map((s) => cat.spec(s.move.kind).unit))];
    const node: any = { id: item.node, unit: item.claim, components: [...new Set([...comps, item.claim])] };
    const first = item.script[0].move;
    const probe = new Session(cat, item, "test", () => 0, 0, 0);
    const slip = probe.offers().find((m) => m.kind === first.kind && !cat.spec(m.kind).verdict(probe.state, m).ok);
    if (!slip) { noSlip++; continue; }
    n++;
    const run = (plan: (ses: Session<any>) => void): R => {
      const ses = new Session(cat, item, "test", () => 0, 0, 0);
      try { plan(ses); } catch { /* an act the state no longer offers: stop there */ }
      const v = ses.submit();
      const o = outcomeOf(node, v.ok, ses.log);
      const obs = Object.keys(o.units).length, wrong = Object.values(o.units).filter((x) => !x).length;
      return { pass: v.ok, observed: obs, wrong, unobs: node.components.length - obs };
    };
    const F1 = (ses: Session<any>, m: Move) => { if (ses.kept < item.budget) ses.commit(m); };
    const rest = item.script.slice(1).map((s) => s.move);
    const r: Record<string, R> = {
      U2: run((s) => { s.commit(slip); s.undo(); for (const m of item.script.map((x) => x.move)) F1(s, m); }),
      U3a: run((s) => { s.commit(slip); for (const m of rest) F1(s, m); }),
      U3b: run((s) => { s.commit(slip); F1(s, first); for (const m of rest) F1(s, m); }),
    };
    for (const [k, x] of Object.entries(r)) {
      const t = (tally[k] ??= { n: 0, pass: 0, unobs: 0, wrongMarks: 0 });
      t.n++; if (x.pass) t.pass++; if (x.unobs) t.unobs++; if (x.wrong) t.wrongMarks++;
    }
    if (r.U2.pass !== r.U3a.pass || r.U2.pass !== r.U3b.pass) differ++;
    if (r.U2.observed !== r.U3b.observed || r.U2.wrong !== r.U3b.wrong) differObs++;
  }
  console.log(`  ${n} items with a wrong commit of the first step's kind (${noSlip} without)`);
  for (const [k, t] of Object.entries(tally)) console.log(`  ${k}: pass ${t.pass}/${t.n}; some unit marked wrong ${t.wrongMarks}; some component unobserved ${t.unobs}`);
  console.log(`  items whose verdict differs between U2 and U3: ${differ}; whose blame outcome differs between U2 and U3b: ${differObs}`);
}
