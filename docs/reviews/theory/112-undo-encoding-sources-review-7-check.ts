// Review 7 of note 112 (round 4, reader A): measurements only; writes nothing. Built on review 2's check.
//
// Groups by family the grade 4 items on which a player who keeps a step of method A can undo it and
// finish method B under an accepted cap (note 112 §3's 12 items), to see whether any family's items
// all admit that switch. The compilation is review 20 of note 110's, as review 2 used it.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/112-undo-encoding-sources-review-7-check.ts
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

// Per item: does a switch after one undone A-only commit finish B within the budget (review 2's test)?
// Grouped by family: if every item of a family admitted it, a retake on another item of that family
// would meet the same case every time.
const byNode = new Map<string, { n: number; fit: number; kinds: Set<string> }>();
let total = 0;
for (const { q, c } of compiled) {
  const sets = c.methods.map((m: any) => new Set(m.steps.map((s: any) => s.key)));
  let fits = false;
  for (let a = 0; a < sets.length; a++) for (let b = 0; b < sets.length; b++) {
    if (a === b) continue;
    const aOnly = [...sets[a]].some((k) => !sets[b].has(k));
    if (aOnly && 1 + c.methods[b].steps.length <= c.item.budget) fits = true;
  }
  total++;
  const key = String(q.family); // compiled items carry no node; a family is one gate's item set
  const e = byNode.get(key) ?? { n: 0, fit: 0, kinds: new Set() };
  e.n++; if (fits) e.fit++; e.kinds.add(String(c.item.kind));
  byNode.set(key, e);
}
console.log(`compiled items: ${total}; families: ${byNode.size}`);
for (const [k, e] of [...byNode].sort()) if (e.fit > 0)
  console.log(`family ${k}: ${e.fit} of ${e.n} items admit the switch; kinds ${[...e.kinds].join(",")}`);
const whole = [...byNode].filter(([, e]) => e.fit === e.n);
console.log(`families whose every compiled item admits the switch: ${whole.length}`);
