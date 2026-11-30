// Note 110 round 8, §3c: under theory 69 §4 (offers from the display), does a passing state at
// kept = budget offer an act? Measurements only; writes nothing.
//
// 69 §4 item 1: "the item offers every legal binding of visible carriers to the type's input ports.
// A binding is legal when the template's pick and drop law and the ports' declared sorts allow it."
// For each compiled grade 4 item whose script is as long as its budget (so the script's end is a
// passing state at kept = budget), count the script steps whose template's stored law
// (translation.json conventions.laws) picks the ports in any state ("binds": "ports", "state": "any")
// and drops on no place that must be empty (drop null, or "among" other than empty-product and
// cell-of-product). Such a step's own binding is its trace inputs: givens or committed products, which
// stay visible (a right product stays on the item's display by compile.ts `display`; 69 §4 item 3 is
// about wrong ones), and which fit its ports' sorts. Only "ports" picks are counted, so the count is a
// lower bound: place-drop (pick "one") keeps its binding legal too (review 15 E3). So at the script's end that binding is
// still legal, and 69 §4 offers an act there.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/theory/110-measurements/m2-display-offers-at-cap.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import type { BankProblem, Translation } from "../../../interfaces/src/engine/types";
import { KIT as G4KIT } from "../../../interfaces/src/kits/grade4/index";

const ROOT = resolve(new URL("../../..", import.meta.url).pathname);
const PROC = join(ROOT, "content", "grade4", "procedure");
const tr: Translation = JSON.parse(readFileSync(join(PROC, "translation.json"), "utf8"));
const laws: Record<string, { pick: { binds: string; state: string }; drop: { on: string; among: string } | null }> = (tr as any).conventions.laws;
const families: { id: string; requested?: string }[] = JSON.parse(readFileSync(join(PROC, "domain", "families.json"), "utf8"));
const goal = new Map(families.map((f) => [f.id, f.requested]));
const sig: { base: string[]; roles: Record<string, any> } = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
  "print(json.dumps({'base': sorted(C.base_of(P)), 'roles': {k: p.get('role') for k, p in sorted(P.items()) if p.get('role')}}))",
  join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
const open = (t: string) => {
  const l = laws[t];
  return !!l && l.pick.binds === "ports" && l.pick.state === "any" && (l.drop === null || !["empty-product", "cell-of-product"].includes(l.drop.among));
};
let n = 0, full = 0, offered = 0;
const byTemplate: Record<string, number> = {};
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  let c;
  try { c = compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }); } catch { continue; }
  n++;
  if (c.item.script.length !== c.item.budget) continue;
  full++;
  const templates = [...new Set(c.item.script.map((s) => (tr.types as any)[s.move.kind]?.template as string))];
  const hit = templates.filter(open);
  if (hit.length) { offered++; for (const t of hit) byTemplate[t] = (byTemplate[t] ?? 0) + 1; }
}
console.log(`${n} grade 4 items compiled; script as long as budget: ${full}; of these, a script step's binding stays legal at the end under 69 §4: ${offered}`);
console.log(`templates giving it: ${JSON.stringify(byTemplate)}`);
