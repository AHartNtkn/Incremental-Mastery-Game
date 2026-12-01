// Review 18 of note 110 (round 9, reader B): measurements only; writes nothing.
//
// 1. Undo in a test against the cap. For every compiled grade 4 item, a test session makes one wrong
//    commit of the first scripted step's kind, undoes it, then runs the script while kept < budget
//    (F1). Counted: the runs that pass, the commits made (the log's accepted commits, the withdrawn one
//    included) and the moves logged (undo included), against the item's budget.
// 2. The sort channel beyond m3's three templates. For every (consumer, input) pair whose input is a
//    product of a step of any other template, the consumer's fit (construct.fits) with the right inputs
//    and with that input replaced by each of the producing step's other options (its wrong responses,
//    where the step lists them). Also counted: m3's own pairs that bind a part (#k) of a product.
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-18-check.ts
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
const MIXED = new Set(["answer-field", "relation-field", "equation-field"]);

const compiled: { q: BankProblem; c: any }[] = [];
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  try { compiled.push({ q, c: compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }) }); } catch { /* not compiled */ }
}

console.log(`1. Test, one wrong commit at the first step, undo, then the script under F1 (${compiled.length} compiled)`);
{
  let n = 0, noSlip = 0, pass = 0, over = 0, overPass = 0;
  for (const { c } of compiled) {
    const { catalog: cat, item } = c;
    const first = item.script[0].move;
    const probe = new Session(cat, item, "test", () => 0, 0, 0);
    const slip = probe.offers().find((m: any) => m.kind === first.kind && !cat.spec(m.kind).verdict(probe.state, m).ok);
    if (!slip) { noSlip++; continue; }
    n++;
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    try {
      ses.commit(slip); ses.undo();
      for (const s of item.script) if (ses.kept < item.budget) ses.commit(s.move);
    } catch { /* stop where the state no longer offers the act */ }
    const commits = ses.log.filter((e: any) => e.accepted && e.move.kind !== "undo").length;
    const v = ses.submit();
    if (v.ok) pass++;
    if (commits > item.budget) { over++; if (v.ok) overPass++; }
  }
  console.log(`  ${n} items with a wrong commit of the first step's kind (${noSlip} without); pass ${pass}; commits made > budget ${over}, of which pass ${overPass}`);
}

console.log("\n2. Consumers of products of other templates, probed with the producer's other options");
{
  const cases: any[] = [];
  let parts = 0, mixedPairs = 0;
  const partItems = new Set<string>(), mixedItems = new Set<string>();
  for (const { q, c } of compiled) {
    const steps = new Map<string, any>();
    for (const m of c.methods) for (const s of m.steps) steps.set(s.sig, s);
    const split = (id: string): [string, string | undefined] => { const m = /^(.*)#(\d+)$/.exec(id); return m ? [m[1], m[2]] : [id, undefined]; };
    const valueOf = (id: string): unknown => {
      const [head, k] = split(id);
      const v = head.startsWith("given:") ? (q.givens as any)[head.slice(6)] : JSON.parse(steps.get(head.slice(8))?.result ?? "null");
      return k === undefined ? v : (v as unknown[])[Number(k)];
    };
    const seen = new Set<string>();
    for (const s of steps.values()) {
      s.inputs.forEach((id: string, slot: number) => {
        if (!id.startsWith("product:")) return;
        const [head, k] = split(id);
        const p = steps.get(head.slice(8));
        if (!p) return;
        const key = `${s.rule}|${s.inputs.join(",")}|${slot}`;
        if (seen.has(key)) return; seen.add(key);
        const tpl = (tr.types as any)[p.rule]?.template;
        if (MIXED.has(tpl)) { mixedPairs++; mixedItems.add(q.id); if (k !== undefined) { parts++; partItems.add(q.id); } return; }
        if (k !== undefined) return;
        const probes = (p.options ?? []).filter((o: string) => o !== p.result).map((o: string) => JSON.parse(o));
        cases.push({ item: q.id, rule: s.rule, tpl, vals: s.inputs.map(valueOf), slot, probes });
      });
    }
  }
  const out = JSON.parse(execFileSync("python3", ["-c", [
    "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2])",
    "res = []",
    "for c in json.load(sys.stdin):",
    "  bad = []",
    "  for pr in c['probes']:",
    "    vals = json.loads(json.dumps(c['vals'])); vals[c['slot']] = pr",
    "    if not C.fits(P, c['rule'], vals): bad.append(pr)",
    "  res.append({'item': c['item'], 'tpl': c['tpl'], 'right': bool(C.fits(P, c['rule'], c['vals'])), 'probed': len(c['probes']) > 0, 'closed': len(bad) > 0})",
    "print(json.dumps(res))",
  ].join("\n"), join(ROOT, "procedure"), PROC], { encoding: "utf8", input: JSON.stringify(cases) }));
  const by: Record<string, number[]> = {};
  for (const r of out) { const t = (by[r.tpl] ??= [0, 0, 0]); t[0]++; if (r.probed) t[1]++; if (r.right && r.closed) t[2]++; }
  console.log(`  m3's pairs (fed by ${[...MIXED].join(", ")}): ${mixedPairs} on ${mixedItems.size} items; binding a part (#k): ${parts} on ${partItems.size} items`);
  for (const [t, [a, b, cl]] of Object.entries(by)) console.log(`  ${t}: pairs ${a}, with listed wrong options ${b}, closed by a wrong option while the right one fits ${cl}`);
}
