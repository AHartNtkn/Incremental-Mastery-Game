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
// Round 10 (review 17 E2): "apple" and "x=1" are not in every producing template's language, so the
// counts are given per producing template, and they are an upper bound on the channel. Round 11
// (review 19 E2): the pairs are also probed with whole numbers in the form the fields parse them into
// (the integers 7, 0, 1000000; round 10 probed the strings, which a role list of integers never holds).
// A whole number is in every one of the three fields' languages; it closes no pair, so it gives no lower
// bound. Also reported (review 18 E3): the pairs whose input is a part (#k) of a product.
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
const WHOLE = [7, 0, 1000000];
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
const out = probe(PROBES);
const channel = out.filter((r: any) => r.right && r.closed_by.length);
console.log(`${n} grade 4 items compiled; (consumer, input) pairs fed by an answer-, relation- or equation-field product: ${out.length}, on ${new Set(out.map((r: any) => r.item)).size} items`);
console.log(`of these, the right value fits and a probe of another sort does not: ${channel.length}, on ${new Set(channel.map((r: any) => r.item)).size} items`);
for (const r of channel) console.log(`  ${r.item} ${r.rule}: closed by ${r.closed_by.join(", ")}`);

const whole = probe(WHOLE).filter((r: any) => r.right && r.closed_by.length);
const per = (rs: any[]) => { const m: Record<string, [number, Set<string>]> = {}; for (const r of rs) { (m[r.tpl] ??= [0, new Set()])[0]++; m[r.tpl][1].add(r.item); } return Object.entries(m).sort().map(([k, [c, s]]) => `${k} ${c} on ${s.size}`).join("; "); };
console.log(`by producing template, closed by "1/2", "apple" or "x=1" (upper bound): ${per(channel)}`);
console.log(`closed by a whole number (7, 0 or 1000000, as parsed), which every one of these fields takes: ${whole.length}, on ${new Set(whole.map((r: any) => r.item)).size} items; by template: ${per(whole)}`);
const bp = cases.filter((c) => c.bindsPart);
console.log(`pairs whose input is a part (#k) of a product: ${bp.length}, on ${new Set(bp.map((c) => c.item)).size} items; producing templates: ${[...new Set(bp.map((c) => c.tpl))].sort().join(", ")}`);
