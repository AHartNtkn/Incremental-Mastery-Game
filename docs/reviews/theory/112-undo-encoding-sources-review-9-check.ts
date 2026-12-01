// Review 9 of note 112 (round 5, reader A): measurements only; writes nothing. Built on review 2's check.
//
// Groups by family the grade 4 items on which a player who keeps a step of method A can undo it and
// finish method B under an accepted cap (note 112 §3's 12 items), to see whether any family's items
// all admit that switch. The compilation is review 20 of note 110's, as review 2 used it.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/112-undo-encoding-sources-review-9-check.ts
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

// Two sets of items, compared. Switch (note 112 §3, review 2's test): some ordered pair of methods (A, B)
// with an A step not in B has 1 + len(B) <= budget. Test leg (note 110 4d, review 20 of 110): a wrong
// commit, its undo and the shortest method fit within an accepted cap, i.e. 1 + min len <= budget.
const sw: string[] = [], tl: string[] = [];
for (const { q, c } of compiled) {
  const sets = c.methods.map((m: any) => new Set(m.steps.map((s: any) => s.key)));
  let fits = false;
  for (let a = 0; a < sets.length; a++) for (let b = 0; b < sets.length; b++) {
    if (a === b) continue;
    if ([...sets[a]].some((k) => !sets[b].has(k)) && 1 + c.methods[b].steps.length <= c.item.budget) fits = true;
  }
  if (fits) sw.push(q.id);
  if (1 + Math.min(...c.methods.map((m: any) => m.steps.length)) <= c.item.budget) tl.push(q.id);
}
const both = sw.filter((x) => tl.includes(x));
console.log(`compiled items: ${compiled.length}; switch set: ${sw.length}; test-leg set: ${tl.length}; in both: ${both.length}`);
