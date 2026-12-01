// Theory review 19 of note 110 (round 10, reader A), E2: m3's whole-number probe. Measurements only; writes nothing.
//
// m3 probes the (consumer, input) pairs fed by an answer-, relation- or equation-field product with the
// whole numbers "7", "0" and "1000000" as JavaScript strings. On the pairs those close, the right value at
// the probed position is an integer inside a list, and grade 4's sort `numbers` (productions.py SORTS)
// takes only integers in a list, while `number` takes an integer or a digit string. This check probes the
// same pairs with the same whole numbers once as strings (m3) and once as integers, the form the right
// value itself has, and lists each pair the string closes with its right value.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-19-check.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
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
const MIXED = new Set(["answer-field", "relation-field", "equation-field"]);
const PROBES = ["1/2", "apple", "x=1"];
const AS_STRING = ["7", "0", "1000000"];
const AS_INT = [7, 0, 1000000];
type Case = { item: string; rule: string; vals: unknown[]; slot: number; part: number | null; tpl: string; bindsPart: boolean };
const cases: Case[] = [];
let n = 0;
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  let c: any;
  try { c = compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }); } catch { continue; }
  n++;
  const steps = new Map<string, any>();
  for (const m of c.methods) for (const s of m.steps) steps.set(s.sig, s);
  const split = (id: string): [string, string | undefined] => { const m = /^(.*)#(\d+)$/.exec(id); return m ? [m[1], m[2]] : [id, undefined]; };
  const valueOf = (id: string): unknown => {
    const [head, k] = split(id);
    let v: unknown;
    if (head.startsWith("given:")) v = (q.givens as any)[head.slice(6)];
    else v = JSON.parse(steps.get(head.slice(8))?.result ?? "null");
    return k === undefined ? v : (v as unknown[])[Number(k)];
  };
  const seen = new Set<string>();
  for (const s of steps.values()) {
    s.inputs.forEach((id: string, slot: number) => {
      if (!id.startsWith("product:")) return;
      const [head, k] = split(id);
      const p = steps.get(head.slice(8));
      if (!p || !MIXED.has((tr.types as any)[p.rule]?.template)) return;
      const key = `${s.rule}|${s.inputs.join(",")}|${slot}`;
      if (seen.has(key)) return; seen.add(key);
      const v = valueOf(id);
      cases.push({ item: q.id, rule: s.rule, vals: s.inputs.map(valueOf), slot, part: k === undefined && Array.isArray(v) ? v.length - 1 : null, tpl: (tr.types as any)[p.rule].template, bindsPart: k !== undefined });
    });
  }
}
const probe = (probes: unknown[]) => JSON.parse(execFileSync("python3", ["-c", [
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2])",
  "cs = json.load(sys.stdin); probes = json.loads(sys.argv[3]); res = []",
  "for c in cs:",
  "  right = C.fits(P, c['rule'], c['vals']); bad = []",
  "  for pr in probes:",
  "    vals = json.loads(json.dumps(c['vals']))",
  "    if c['part'] is None: vals[c['slot']] = pr",
  "    else: vals[c['slot']][c['part']] = pr",
  "    if not C.fits(P, c['rule'], vals): bad.append(pr)",
  "  res.append({'item': c['item'], 'rule': c['rule'], 'tpl': c['tpl'], 'right': bool(right), 'closed_by': bad})",
  "print(json.dumps(res))",
].join("\n"), join(ROOT, "procedure"), PROC, JSON.stringify(probes)], { encoding: "utf8", input: JSON.stringify(cases) }));
const s = probe(AS_STRING), i = probe(AS_INT);
const closed = (rs: any[]) => rs.map((r: any, k: number) => [r, k] as const).filter(([r]) => r.right && r.closed_by.length);
const cs = closed(s), ci = closed(i);
console.log(`${n} items compiled; ${cases.length} pairs`);
console.log(`closed by a whole number as a string ("7", "0", "1000000"): ${cs.length} pairs on ${new Set(cs.map(([r]) => r.item)).size} items`);
console.log(`closed by the same whole numbers as integers (7, 0, 1000000): ${ci.length} pairs on ${new Set(ci.map(([r]) => r.item)).size} items`);
for (const [r, k] of cs) { const c = cases[k]; console.log(`  ${r.item} ${r.rule} (${r.tpl}): input ${JSON.stringify(c.vals[c.slot])}, probed position ${c.part}, right value there ${JSON.stringify((c.vals[c.slot] as any)[c.part!])}`); }
