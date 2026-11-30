// Theory review 12 of note 110 (round 6, reader B): measurements only; writes nothing.
//
// 1. Test, every commit offered (right or wrong, any number of wrong commits), every compiled grade 4
//    item: states at kept = budget. Does any pass (item.grade) with a commit still offered?
//    (m1 item 1b stops at one wrong commit.)
// 2. Test, one slip at the first scripted step, then the script while kept < budget (no undo): the
//    states at kept = budget that fail and still offer a commit, where F1 and F2 differ. From each,
//    with undo (the session's stack undo), does undoing back past the slip and following the script
//    reach a passing state with kept <= budget? Under F2 the commit offered there ends the item failed.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-12-check.ts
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

console.log("\n1. Test, any commits: states at kept = budget");
{
  const LIMIT = Number(process.env.LIMIT ?? 200000);
  let states = 0, atCap = 0, passOffer = 0, failOffer = 0, cut = 0;
  const passItems = new Set<string>(), cutItems: string[] = [];
  for (const { id, c } of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    let n = 0, stop = false;
    // depth-first with the session's own undo as the backtrack (undo restores the state and afterWrong)
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    const go = () => {
      if (n > LIMIT) { stop = true; return; }
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept + "|" + (ses as any).afterWrong;
      if (seen.has(k)) return; seen.add(k); n++;
      const offers = ses.offers();
      if (ses.kept === item.budget) {
        atCap++;
        if (offers.length && item.grade(ses.state).ok) { passOffer++; passItems.add(id); }
        if (offers.length && !item.grade(ses.state).ok) failOffer++;
        return;
      }
      for (const m of offers) {
        try { ses.commit(m); } catch { continue; }
        go();
        ses.undo();
      }
    };
    go();
    states += n; if (stop) { cut++; cutItems.push(id); }
  }
  console.log(`  ${states} states (${cut} items cut at ${LIMIT}${cut ? ": " + cutItems.slice(0, 8).join(", ") : ""}); at kept = budget ${atCap}: passing with a commit offered ${passOffer} (${[...passItems].slice(0, 5).join(", ")}); failing with a commit offered ${failOffer}`);
}

console.log("\n2. Test, a slip at the first step, the script to kept = budget, then undo");
{
  let n = 0, offerAtCap = 0, recover = 0;
  for (const { c } of items) {
    const { catalog: cat, item } = c;
    const first = item.script[0].move;
    const probe = new Session(cat, item, "test", () => 0, 0, 0);
    const slip = probe.offers().find((m) => m.kind === first.kind && !cat.spec(m.kind).verdict(probe.state, m).ok);
    if (!slip) continue;
    n++;
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    ses.commit(slip);
    try { for (const x of item.script) { if (ses.kept === item.budget) break; ses.commit(x.move); } } catch { /* no longer offered */ }
    if (ses.kept !== item.budget || !ses.offers().length || item.grade(ses.state).ok) continue;
    offerAtCap++;
    while (ses.kept > 0) ses.undo();
    try { for (const x of item.script) ses.commit(x.move); } catch { continue; }
    if (ses.kept <= item.budget && ses.submit().ok) recover++;
  }
  console.log(`  ${n} items with such a slip; failing with a commit offered at kept = budget: ${offerAtCap}; with undo, a pass within budget from there: ${recover}`);
}
