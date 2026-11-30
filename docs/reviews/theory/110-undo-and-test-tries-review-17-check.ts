// Theory review 17 of note 110 (round 9, reader A): m3 re-measured, split by the producing template
// and by probe set. Measurements only; writes nothing.
//
// m3 replaces a product (or its last part) with "1/2", "apple" or "x=1" whatever template produced it.
// Here the same (consumer, input) pairs are probed with three sets, and each pair is counted under the
// producing template: (a) m3's set; (b) whole numbers ("7", "0", "1000000"), which every field's
// language holds; (c) other entries ("1÷2", "1 ÷ 2", "x", "x = 1", "5 × b = 16", "3 + 4 = 7", "1.5").
// Reported per (template, probe set): the pairs where the right value fits and some probe does not.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-17-check.ts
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
const SETS: Record<string, string[]> = {
  "a m3": ["1/2", "apple", "x=1"],
  "b whole": ["7", "0", "1000000"],
  "c other": ["1÷2", "1 ÷ 2", "x", "x = 1", "5 × b = 16", "3 + 4 = 7", "1.5"],
};
type Case = { prod: string; item: string; rule: string; vals: unknown[]; slot: number; part: number | null };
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
      cases.push({ prod: (tr.types as any)[p.rule]?.template, item: q.id, rule: s.rule, vals: s.inputs.map(valueOf), slot, part: k === undefined && Array.isArray(v) ? v.length - 1 : null });
    });
  }
}
for (const [name, probes] of Object.entries(SETS)) {
  const out = JSON.parse(execFileSync("python3", ["-c", [
    "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2])",
    "cs = json.load(sys.stdin); probes = json.loads(sys.argv[3]); res = []",
    "for c in cs:",
    "  right = C.fits(P, c['rule'], c['vals']); bad = []",
    "  for pr in probes:",
    "    vals = json.loads(json.dumps(c['vals']))",
    "    if c['part'] is None: vals[c['slot']] = pr",
    "    else: vals[c['slot']][c['part']] = pr",
    "    if not C.fits(P, c['rule'], vals): bad.append(pr)",
    "  res.append({'prod': c['prod'], 'item': c['item'], 'right': bool(right), 'closed_by': bad})",
    "print(json.dumps(res))",
  ].join("\n"), join(ROOT, "procedure"), PROC, JSON.stringify(probes)], { encoding: "utf8", input: JSON.stringify(cases) }));
  const ch = out.filter((r: any) => r.right && r.closed_by.length);
  console.log(`${name}: ${ch.length} of ${out.length} pairs closed, on ${new Set(ch.map((r: any) => r.item)).size} items`);
  const by = new Map<string, any[]>();
  for (const r of ch) by.set(`${r.prod} closed by ${r.closed_by.join(", ")}`, [...(by.get(`${r.prod} closed by ${r.closed_by.join(", ")}`) ?? []), r]);
  for (const [k, rs] of by) console.log(`  ${k}: ${rs.length} pairs, ${new Set(rs.map((r) => r.item)).size} items`);
}
console.log(`(${n} items compiled)`);
