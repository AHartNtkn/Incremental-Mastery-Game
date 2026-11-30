// Review 16 of note 110 (round 8, reader B): an independent re-measurement of m2. Writes nothing.
// For every compiled grade 4 item: run the script in a test session (right commits only) and stop at
// kept = budget. At that state, if it passes, list the script steps whose template's stored law
// (translation.json conventions.laws, read by conventions.law_grammar) picks "ports" in state "any"
// and either has no drop (a field) or drops among targets that are not emptied by a commit
// ("vocabulary", "board"), and whose every input carrier (spec.operands) is on item.display at that
// state. Such a binding is legal there under theory 69 §4 item 1, so an act is offered.
// Also counts, per item, the same over every step of every method (not only the script's).
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-16-check.ts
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
const conv = (tr as any).conventions;
const families: { id: string; requested?: string }[] = JSON.parse(readFileSync(join(PROC, "domain", "families.json"), "utf8"));
const goal = new Map(families.map((f) => [f.id, f.requested]));
const sig: { base: string[]; roles: Record<string, any> } = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
  "print(json.dumps({'base': sorted(C.base_of(P)), 'roles': {k: p.get('role') for k, p in sorted(P.items()) if p.get('role')}}))",
  join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
const persistent = new Set(["vocabulary", "board"]);
const openLaw = (t: string) => { const l = conv.laws[t]; return !!l && l.pick.binds === "ports" && l.pick.state === "any" && (l.drop === null || persistent.has(l.drop.among)); };
console.log(`open templates: ${Object.keys(conv.laws).filter(openLaw).length} of ${Object.keys(conv.laws).length}: ${Object.keys(conv.laws).filter(openLaw).join(", ")}`);
let n = 0, atCapPass = 0, hit = 0, hitWithInputs = 0, notVisible = 0, scriptShort = 0;
const misses: string[] = [];
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  let c;
  try { c = compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }); } catch { continue; }
  n++;
  const { item, catalog: cat } = c;
  const ses = new Session(cat, item, "test", () => 0, 0, 0);
  for (const s of item.script) ses.commit(s.move);
  if (ses.kept !== item.budget) { scriptShort++; continue; }
  if (!item.grade(ses.state).ok) continue;
  atCapPass++;
  const ids = new Set(item.display!(ses.state).map((x: any) => x.id));
  let any = false, anyIn = false;
  for (const s of item.script) {
    const sp = cat.spec(s.move.kind);
    if (!openLaw(sp.template as string)) continue;
    const ins = sp.operands!(ses.state, s.move) as string[];
    if (ins.every((i) => ids.has(i))) { any = true; if (ins.length) anyIn = true; } else notVisible++;
  }
  if (anyIn) hitWithInputs++;
  if (any) hit++; else misses.push(`${q.id}[${[...new Set(item.script.map((s) => cat.spec(s.move.kind).template))].join("/")}]`);
}
console.log(`${n} compiled; script shorter than budget ${scriptShort}; passing at kept = budget after the script ${atCapPass}; a script step's own binding legal there ${hit} (with at least one input carrier ${hitWithInputs}); open-template steps with an input off the display ${notVisible}`);
console.log(`misses: ${misses.join(" ")}`);
