// Review 20 of note 110 (round 10, reader B): measurements only; writes nothing.
//
// 1. Slack under a made cap. For every compiled grade 4 item: the budget (the longest method's length),
//    the shortest method's length and the script's length. Counted: the items on which a run that makes
//    one wrong commit, undoes it and then completes some method stays within the budget, when the budget
//    counts commits made (shortest + 1 <= budget) and when it counts commits and undos (shortest + 2 <=
//    budget); and, of the 172 items whose script is as long as the budget, how many have such a shorter
//    method.
// 2. That run, executed. On each item with such slack, a test session makes one wrong commit of the
//    first step's kind of the shortest method, undoes it, then commits that method's right acts as the session
//    offers them, while kept < budget, and submits. Counted: the runs that pass with commits made <= budget.
// 3. The same run without the undo (U3), on today's offers: the wrong commit stays kept, then the
//    method's right acts while kept < budget. Counted: the runs that pass.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-20-check.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session } from "../../../interfaces/src/engine/session";
import type { BankProblem, Translation } from "../../../interfaces/src/engine/types";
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

const compiled: { q: BankProblem; c: any }[] = [];
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  try { compiled.push({ q, c: compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }) }); } catch { /* not compiled */ }
}

console.log(`1. Slack under a made cap (${compiled.length} compiled)`);
let slackMade = 0, slackBoth = 0, full = 0, fullSlack = 0, multi = 0;
const slackItems: any[] = [];
for (const { q, c } of compiled) {
  const lens = c.methods.map((m: any) => m.steps.length);
  const shortest = Math.min(...lens), budget = c.item.budget, script = c.item.script.length;
  if (new Set(lens).size > 1) multi++;
  if (shortest + 1 <= budget) { slackMade++; slackItems.push({ q, c, shortest }); }
  if (shortest + 2 <= budget) slackBoth++;
  if (script === budget) { full++; if (shortest + 1 <= budget) fullSlack++; }
}
console.log(`  items with methods of different lengths: ${multi}`);
console.log(`  shortest + 1 <= budget (commits made): ${slackMade}; shortest + 2 <= budget (commits and undos): ${slackBoth}`);
console.log(`  script = budget: ${full}, of which with a shorter method (shortest + 1 <= budget): ${fullSlack}`);

console.log("\n2. Wrong commit, undo, then the shortest method, in a test");
let tried = 0, pass = 0, within = 0;
for (const { c, shortest } of slackItems) {
  const { catalog: cat, item } = c;
  const m = c.methods.find((x: any) => x.steps.length === shortest);
  const ses = new Session(cat, item, "test", () => 0, 0, 0);
  const keys = new Set(m.steps.map((s: any) => s.key));
  const rightIn = (o: any) => keys.has(o.args?.[0]) && cat.spec(o.kind).verdict(ses.state, o).ok;
  const slip = ses.offers().find((o: any) => keys.has(o.args?.[0]) && !cat.spec(o.kind).verdict(ses.state, o).ok)
    ?? ses.offers().find((o: any) => !cat.spec(o.kind).verdict(ses.state, o).ok);
  if (!slip) continue;
  tried++;
  try {
    ses.commit(slip); ses.undo();
    for (let guard = 0; guard < 1000 && ses.kept < item.budget; guard++) {
      const o = ses.offers().find(rightIn);
      if (!o) break;
      ses.commit(o);
    }
  } catch { /* stop */ }
  const made = ses.log.filter((e: any) => e.accepted && e.move.kind !== "undo").length;
  const v = ses.submit();
  if (v.ok) { pass++; if (made <= item.budget) within++; }
}
console.log(`  runs tried ${tried}; pass ${pass}; pass with commits made <= budget ${within}`);

console.log("\n3. The same, without the undo (U3), on today's offers");
{
  let tried = 0, pass = 0;
  for (const { c, shortest } of slackItems) {
    const { catalog: cat, item } = c;
    const m = c.methods.find((x: any) => x.steps.length === shortest);
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    const keys = new Set(m.steps.map((s: any) => s.key));
    const rightIn = (o: any) => keys.has(o.args?.[0]) && cat.spec(o.kind).verdict(ses.state, o).ok;
    const slip = ses.offers().find((o: any) => keys.has(o.args?.[0]) && !cat.spec(o.kind).verdict(ses.state, o).ok)
      ?? ses.offers().find((o: any) => !cat.spec(o.kind).verdict(ses.state, o).ok);
    if (!slip) continue;
    tried++;
    try {
      ses.commit(slip);
      for (let guard = 0; guard < 1000 && ses.kept < item.budget; guard++) {
        const o = ses.offers().find(rightIn);
        if (!o) break;
        ses.commit(o);
      }
    } catch { /* stop */ }
    if (ses.submit().ok) pass++;
  }
  console.log(`  runs tried ${tried}; pass ${pass}`);
}
