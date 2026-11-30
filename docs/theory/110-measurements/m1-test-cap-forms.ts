// Note 110 round 6, §3c: what the test's forms at the cap do on the compiled grade 4 items.
// Measurements only; writes nothing.
//
// 1. Test mode, right commits only (verdict ok), every method: states at kept = budget. For each,
//    whether the state grades pass (item.grade, no cap) and whether a commit is still offered there.
//    A passing state with a commit offered is a run F2 would end failed after a success within budget.
// 1b. As 1, with at most one wrong commit anywhere on the path (every wrong commit offered).
// 2. Test mode, one slip at the first scripted step (a wrong commit of the same kind), then the right
//    commit at that step and the rest of the script with no cap: whether kept reaches budget + 1 and
//    the state then grades pass (item.grade, no cap) while the state at kept = budget did not. That is
//    a run a form grading budget + 1 kept commits on the state alone would pass, not within budget.
// 3. Every compiled item, lesson and test: after the script, the last right commit made again. Does the
//    session take it (kept rises)? A commit at a done step has no trace step (note 15 §7.16 rule 5).
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/theory/110-measurements/m1-test-cap-forms.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session } from "../../../interfaces/src/engine/session";
import type { BankProblem, Move, Translation } from "../../../interfaces/src/engine/types";
import { KIT as G4KIT } from "../../../interfaces/src/kits/grade4/index";

const ROOT = resolve(new URL("../../..", import.meta.url).pathname);
const PROC = join(ROOT, "content", "grade4", "procedure");
const tr: Translation = JSON.parse(readFileSync(join(PROC, "translation.json"), "utf8"));
const families: { id: string; requested?: string }[] = JSON.parse(readFileSync(join(PROC, "domain", "families.json"), "utf8"));
const goal = new Map(families.map((f) => [f.id, f.requested]));
const sig: { base: string[]; roles: Record<string, any> } = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
  "print(json.dumps({'base': sorted(C.base_of(P)), 'roles': {k: p.get('role') for k, p in sorted(P.items()) if p.get('role')}}))",
  join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
const items: { id: string; c: ReturnType<typeof compileItem> }[] = [];
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  try { items.push({ id: q.id, c: compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }) }); } catch { /* refused */ }
}
console.log(`${items.length} grade 4 items compiled`);

console.log("\n1. Test, right commits only: states at kept = budget");
{
  const LIMIT = Number(process.env.LIMIT ?? 20000);
  let states = 0, atCap = 0, passOffer = 0, failOffer = 0, cut = 0;
  const passItems = new Set<string>();
  for (const { id, c } of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    let n = 0, stop = false;
    const go = (hist: Move[]) => {
      if (n > LIMIT) { stop = true; return; }
      const ses = new Session(cat, item, "test", () => 0, 0, 0);
      for (const m of hist) ses.commit(m);
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept;
      if (seen.has(k)) return; seen.add(k); n++;
      const right = ses.offers().filter((m) => cat.spec(m.kind).verdict(ses.state, m).ok);
      if (ses.kept === item.budget) {
        atCap++;
        const offered = ses.offers().length > 0;
        if (item.grade(ses.state).ok && offered) { passOffer++; passItems.add(id); }
        if (!item.grade(ses.state).ok && offered) failOffer++;
        return;
      }
      for (const m of right) go([...hist, m]);
    };
    go([]);
    states += n; if (stop) cut++;
  }
  console.log(`  ${states} states (${cut} items cut at ${LIMIT}); at kept = budget ${atCap}: passing with a commit offered ${passOffer} (on ${passItems.size} items: ${[...passItems].slice(0, 5).join(", ")}${passItems.size > 5 ? ", ..." : ""}); failing with a commit offered ${failOffer}`);
}

console.log("\n1b. Test, right commits and at most one wrong commit: states at kept = budget");
{
  const LIMIT = Number(process.env.LIMIT ?? 20000);
  let states = 0, atCap = 0, passOffer = 0, cut = 0;
  const passItems = new Set<string>();
  for (const { id, c } of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    let n = 0, stop = false;
    const go = (hist: Move[], slipped: boolean) => {
      if (n > LIMIT) { stop = true; return; }
      const ses = new Session(cat, item, "test", () => 0, 0, 0);
      for (const m of hist) ses.commit(m);
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept + "|" + slipped;
      if (seen.has(k)) return; seen.add(k); n++;
      const offers = ses.offers();
      if (ses.kept === item.budget) {
        atCap++;
        if (item.grade(ses.state).ok && offers.length) { passOffer++; passItems.add(id); }
        return;
      }
      for (const m of offers) {
        const ok = cat.spec(m.kind).verdict(ses.state, m).ok;
        if (ok) go([...hist, m], slipped); else if (!slipped) go([...hist, m], true);
      }
    };
    go([], false);
    states += n; if (stop) cut++;
  }
  console.log(`  ${states} states (${cut} items cut at ${LIMIT}); at kept = budget ${atCap}: passing with a commit offered ${passOffer} (on ${passItems.size} items: ${[...passItems].slice(0, 5).join(", ")}${passItems.size > 5 ? ", ..." : ""})`);
}

console.log("\n2. Test, a slip at the first step, then the right commit and the script, no cap");
{
  let n = 0, overPass = 0;
  for (const { c } of items) {
    const { catalog: cat, item } = c;
    const first = item.script[0].move;
    const probe = new Session(cat, item, "test", () => 0, 0, 0);
    const slip = probe.offers().find((m) => m.kind === first.kind && !cat.spec(m.kind).verdict(probe.state, m).ok);
    if (!slip) continue;
    n++;
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    ses.commit(slip);
    let atBudgetPass: boolean | undefined;
    try {
      for (const m of item.script.map((x) => x.move)) {
        if (ses.kept === item.budget) atBudgetPass = item.grade(ses.state).ok;
        ses.commit(m);
      }
    } catch { /* an act the state no longer offers */ }
    if (ses.kept === item.budget + 1 && item.grade(ses.state).ok && atBudgetPass === false) overPass++;
  }
  console.log(`  ${n} items with such a slip; budget + 1 kept commits, state passes, state at kept = budget failed: ${overPass}`);
}

console.log("\n3. After the script, the last right commit made again: does kept rise?");
{
  const acc: Record<string, number> = { lesson: 0, test: 0 };
  for (const { c } of items) {
    for (const mode of ["lesson", "test"] as const) {
      const ses = new Session(c.catalog, c.item, mode, () => 0, 0, 0);
      for (const x of c.item.script) ses.commit(x.move);
      const before = ses.kept;
      try { ses.commit(c.item.script[c.item.script.length - 1].move); } catch { /* refused */ }
      if (ses.kept > before) acc[mode]++;
    }
  }
  console.log(`  ${items.length} items; kept rises in a lesson on ${acc.lesson}, in a test on ${acc.test}`);
}
