// Review 2 of note 112 (round 1, reader B): measurements only; writes nothing.
//
// Counts, on every compiled grade 4 item, whether a player who keeps a step of one method can
// switch to another method under an accepted cap and finish it (see the comment below the
// compilation). The compilation is review 20 of note 110's.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/112-undo-encoding-sources-review-2-check.ts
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

// Method switch under an accepted cap. A lesson refuses a commit on no alive method (theory 69 §4
// item 2), so under U3 a player who has kept a step of method A that B lacks cannot commit a step
// that only B has. Under an accepted cap (budget counts accepted commits, kept or later undone) the
// player can undo the A-only commits and follow B. The kept record then follows B to its end only if
// (A-only commits made before the switch, at least 1) + len(B) <= budget. Counted per item: methods
// with different step sets; whether some ordered pair (A, B) with an A step not in B finishes B
// after one undone commit; and the items where no such pair exists, on which a switching run stops
// at the budget with B unfinished.
let multiSet = 0, switchFits = 0;
const fitIds: string[] = [];
for (const { q, c } of compiled) {
  const sets = c.methods.map((m: any) => new Set(m.steps.map((s: any) => s.key)));
  const keyOf = (s: Set<string>) => [...s].sort().join("|");
  if (new Set(sets.map(keyOf)).size < 2) continue;
  multiSet++;
  let fits = false;
  for (let a = 0; a < sets.length; a++) for (let b = 0; b < sets.length; b++) {
    if (a === b) continue;
    const aOnly = [...sets[a]].some((k) => !sets[b].has(k));
    if (aOnly && 1 + c.methods[b].steps.length <= c.item.budget) fits = true;
  }
  if (fits) { switchFits++; fitIds.push(q.id ?? "?"); }
}
console.log(`compiled items: ${compiled.length}`);
console.log(`items whose methods have different step sets: ${multiSet}`);
console.log(`  of which a switch after one undone A-only commit can finish B within the budget: ${switchFits}`);
console.log(`  of which every switch stops at the budget with B unfinished: ${multiSet - switchFits}`);
console.log(`  items where the switch fits: ${fitIds.join(", ")}`);
