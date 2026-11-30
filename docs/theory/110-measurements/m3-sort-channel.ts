// Note 110 round 9, 4a: the sort channel under theory 69 §4. Measurements only; writes nothing.
//
// 69 §4 item 1 makes a binding legal when "the template's pick and drop law and the ports' declared
// sorts allow it", and grade 4's law_grammar checks each carrier's value against its port's declared
// sort (construct.fits). A wrong product whose value is of another sort than the consuming port takes
// can then leave the consuming step unoffered, where the right product opens it. That needs a producing
// template whose language holds values of more than one sort: of grade 4's field templates, the
// answer-field ("a number …, a fraction, a decimal, a word … or an equation" per box), the
// relation-field (a relation word and quantities in role boxes) and the equation-field.
//
// For every compiled grade 4 item and every step of every method: each input that is a product
// (or a part of one) of a step whose template is one of those three. For each such (item, consumer,
// input), the consumer's fits with the right inputs, and with that input's value (or the part's)
// replaced by a probe of another sort: the fraction "1/2", the word "apple" and the equation "x=1".
// Reported: the pairs, and those where the right value fits and some probe does not.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/theory/110-measurements/m3-sort-channel.ts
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
type Case = { item: string; rule: string; vals: unknown[]; slot: number; part: number | null };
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
      cases.push({ item: q.id, rule: s.rule, vals: s.inputs.map(valueOf), slot, part: k === undefined && Array.isArray(v) ? v.length - 1 : null });
    });
  }
}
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
  "  res.append({'item': c['item'], 'rule': c['rule'], 'right': bool(right), 'closed_by': bad})",
  "print(json.dumps(res))",
].join("\n"), join(ROOT, "procedure"), PROC, JSON.stringify(PROBES)], { encoding: "utf8", input: JSON.stringify(cases) }));
const channel = out.filter((r: any) => r.right && r.closed_by.length);
console.log(`${n} grade 4 items compiled; (consumer, input) pairs fed by an answer-, relation- or equation-field product: ${out.length}, on ${new Set(out.map((r: any) => r.item)).size} items`);
console.log(`of these, the right value fits and a probe of another sort does not: ${channel.length}, on ${new Set(channel.map((r: any) => r.item)).size} items`);
for (const r of channel) console.log(`  ${r.item} ${r.rule}: closed by ${r.closed_by.join(", ")}`);
