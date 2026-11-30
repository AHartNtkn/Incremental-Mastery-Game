// Theory review 15 of note 110 (round 8, reader A): measurements only; writes nothing.
//
// Independent re-measure of note 110's m2 (3c, "acts are offered at kept = budget, on passing states").
// For each compiled grade 4 item: run the item's script in a test Session; record whether it ends at
// kept = budget with grade passing. At that end state read the display (item.display) and, for each
// script step, whether (a) every one of its trace inputs is a carrier id on the display, and (b) its
// template's stored law (translation.json conventions.laws) is legal in that state: pick "ports" with
// state "any" (any visible carrier), and a drop target that a filled product does not use up (drop null,
// or among "vocabulary" or "board"). (a) and (b) together make the step's own binding a legal 69 §4 item 1
// binding at the end, so an act is offered there. Reported for any step and for skill (non-base) steps.
// (2) is at the end of the file.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-15-check.ts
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
const laws: Record<string, any> = (tr as any).conventions.laws;
const families: { id: string; requested?: string }[] = JSON.parse(readFileSync(join(PROC, "domain", "families.json"), "utf8"));
const goal = new Map(families.map((f) => [f.id, f.requested]));
const sig: { base: string[]; roles: Record<string, any> } = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
  "print(json.dumps({'base': sorted(C.base_of(P)), 'roles': {k: p.get('role') for k, p in sorted(P.items()) if p.get('role')}}))",
  join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
const base = new Set(sig.base);
const stays = (t: string) => { const l = laws[t]; return !!l && l.pick.binds === "ports" && l.pick.state === "any" && (l.drop === null || ["vocabulary", "board"].includes(l.drop.among)); };
let n = 0, full = 0, endPass = 0, endAtCap = 0, anyStep = 0, skillStep = 0, inputsMissing = 0, short = 0, shortNoOpen = 0;
const misses: string[] = [];
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  let c;
  try { c = compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base, roles: sig.roles }); } catch { continue; }
  n++;
  const { catalog, item, methods } = c as any;
  const ses = new Session(catalog, item, "test", () => 0, 0, 0);
  for (const s of item.script) ses.commit(s.move);
  const atCap = ses.kept === item.budget, pass = item.grade(ses.state).ok;
  if (!atCap) { short++; continue; }
  full++; if (pass) endPass++; endAtCap++;
  const ids = new Set(item.display(ses.state).map((x: any) => x.id));
  const steps = methods[0].steps as any[];
  let hitAny = false, hitSkill = false;
  for (const st of steps) {
    const t = (tr.types as any)[st.rule]?.template;
    if (!stays(t)) continue;
    if (!st.inputs.every((i: string) => ids.has(i))) { inputsMissing++; continue; }
    hitAny = true; if (!base.has(st.rule)) hitSkill = true;
  }
  if (pass && hitAny) anyStep++;
  if (pass && hitSkill) skillStep++;
  if (pass && !hitAny) misses.push(`${item.id} [${[...new Set(steps.map((s: any) => (tr.types as any)[s.rule]?.template))].join(",")}]`);
}
console.log(`${n} items compiled; script ends at kept = budget on ${full} (passing ${endPass}); script shorter than budget ${short}`);
console.log(`passing end state at kept = budget with a script step whose own binding stays legal (inputs on the display, law open): ${anyStep}; counting skill (non-base) steps only: ${skillStep}`);
console.log(`(step, item) pairs with an open law whose inputs are not all on the display: ${inputsMissing}`);
console.log(`not reached: ${misses.join("; ")}`);

// (2) L8's dependents' channel under 69 §4 item 1: a binding is legal only when each carrier's value is of
// its port's declared sort (law_grammar "pick.binds": "ports", construct.fits on the values). On the two
// items whose answer-field product feeds a later step, the consumer's binding with the right product, with a
// wrong product of the same sort, and with a wrong product of another sort the answer-field's language
// allows ("a number …, a fraction, a decimal, a word … or an equation" per box).
console.log("\n(2) consumer binding legal under the declared port sorts (construct.fits):");
console.log(execFileSync("python3", ["-c", [
  "import sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2])",
  "cases = {'MCAS-2024-7c': ([5000,300,50], [5000,300,49], [5000,300,'1/2'], [[5000,200,60,9], '>']),",
  "         'NYSTP-2024-40': ([4000,600,90,9], [4000,600,90,8], [4000,600,90,'9/1'], [[4000,700,80], '<'])}",
  "for k, (r, w1, w2, rest) in cases.items(): print(f'  {k} ans.state <- ans.state: right {C.fits(P, \"ans.state\", [r] + rest)}, wrong same sort {C.fits(P, \"ans.state\", [w1] + rest)}, wrong other sort {C.fits(P, \"ans.state\", [w2] + rest)}')",
].join("\n"), join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
