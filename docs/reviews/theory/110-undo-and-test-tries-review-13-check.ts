// Theory review 13 of note 110 (round 7, reader A): L8 and rule 9 (α) on the compiled grade 4 items.
// Measurements only; writes nothing.
//
// 1. L8. Every test state reached by right commits and at most one wrong commit (as m1 item 1b), below
//    kept = budget. At each, for every step offering both a right and a wrong commit, the steps offered
//    after the right commit against those after the first wrong one: (a) the step stays offered after
//    the wrong commit and not after the right; (b) a step the right commit opens is not offered after
//    the wrong (a dependent stays closed); (c) a step offered after the wrong commit is gone after the
//    right (another method's, since `apply` narrows `alive` on a right commit only).
// 2. Rule 9 (α) as stated, simulated on step identity: a wrong commit marks its step done as the right
//    commit there would (its value set aside) and leaves `alive` as `apply` leaves it after a wrong
//    commit. Every state with at most two slips, to kept = budget: how many there offer a commit.
// 3. As 2, with a wrong commit narrowing `alive` by its step, as a right commit does.
//
// Run from the repository root (about six minutes; SKIP1=1 skips part 1):
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-13-check.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session } from "../../../interfaces/src/engine/session";
import type { BankProblem, Move, Translation } from "../../../interfaces/src/engine/types";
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
const items: { id: string; c: ReturnType<typeof compileItem> }[] = [];
for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
  const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
  const fam = (tr.families as any)?.[q.family];
  if (!fam || fam.refused !== undefined || !goal.get(q.family)) continue;
  try { items.push({ id: q.id, c: compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }) }); } catch { /* refused */ }
}
console.log(`${items.length} grade 4 items compiled`);
const stepOf = (m: Move) => `${m.kind}:${String(m.args[0])}`;
const steps = (ms: Move[]) => new Set(ms.map(stepOf));

console.log("\n1. L8: offers after a right and a wrong commit at the same step, in a test");
if (!process.env.SKIP1) {
  let pairs = 0, a = 0, b = 0, c = 0, any = 0, cItems = new Set<string>(), multi = 0;
  for (const { id, c: ci } of items) {
    const { catalog: cat, item } = ci;
    if ((item as any).script && ci.item) { /* */ }
    const seen = new Set<string>();
    const go = (hist: Move[], slipped: boolean) => {
      const ses = new Session(cat, item, "test", () => 0, 0, 0);
      for (const m of hist) ses.commit(m);
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept + "|" + slipped;
      if (seen.has(k) || ses.kept >= item.budget) return; seen.add(k);
      const offers = ses.offers();
      const bySite = new Map<string, Move[]>();
      for (const m of offers) bySite.set(stepOf(m), [...(bySite.get(stepOf(m)) ?? []), m]);
      for (const [site, ms] of bySite) {
        const r = ms.find((m) => cat.spec(m.kind).verdict(ses.state, m).ok);
        const ws = ms.filter((m) => !cat.spec(m.kind).verdict(ses.state, m).ok);
        if (!r || !ws.length) continue;
        const after = (m: Move) => { const s = new Session(cat, item, "test", () => 0, 0, 0); for (const h of [...hist, m]) s.commit(h); return steps(s.offers()); };
        const before = steps(offers), ar = after(r);
        for (const w of ws.slice(0, 1)) {
          pairs++;
          const aw = after(w);
          let differs = false;
          if (aw.has(site) && !ar.has(site)) { a++; differs = true; }
          if ([...ar].some((x) => !before.has(x) && !aw.has(x))) { b++; differs = true; }
          if ([...aw].some((x) => x !== site && !ar.has(x))) { c++; cItems.add(id); differs = true; }
          if (differs) any++;
        }
      }
      for (const m of offers) {
        const ok = cat.spec(m.kind).verdict(ses.state, m).ok;
        if (ok) go([...hist, m], slipped); else if (!slipped) go([...hist, m], true);
      }
    };
    go([], false);
  }
  console.log(`  ${pairs} (state, step) pairs with a right and a wrong commit offered (first wrong response each)`);
  console.log(`  offers differ after right and wrong: ${any}`);
  console.log(`  (a) step stays offered after wrong, closes after right: ${a}`);
  console.log(`  (b) a step opened by the right commit is not offered after the wrong: ${b}`);
  console.log(`  (c) a step offered after the wrong commit is gone after the right (another method's): ${c}, on ${cItems.size} items`);
}

console.log("\n2-3. α on step identity: a wrong commit marks its step done; alive kept (2) or narrowed (3)");
{
  for (const narrow of [false, true]) {
    let states = 0, atCap = 0, offerAtCap = 0, passAtCap = 0, failOfferAtCap = 0, overBudget = 0;
    const its = new Set<string>();
    for (const { id, c: ci } of items) {
      const { catalog: cat, item } = ci;
      const offersAt = (s: any) => cat.visible(item.palette).flatMap((x) => x.offers(s));
      const seen = new Set<string>();
      const go = (s: any, kept: number, slips: number) => {
        const k = JSON.stringify([Object.keys(s.done).sort(), [...s.alive].sort(), slips > 0]) + "|" + kept;
        if (seen.has(k)) return; seen.add(k); states++;
        const offers = offersAt(s);
        if (kept > item.budget) { overBudget++; return; }
        if (kept === item.budget) {
          atCap++;
          if (offers.length) { offerAtCap++; its.add(id); if (!item.grade(s).ok) failOfferAtCap++; }
          return;
        }
        const bySite = new Map<string, Move[]>();
        for (const m of offers) bySite.set(stepOf(m), [...(bySite.get(stepOf(m)) ?? []), m]);
        for (const ms of bySite.values()) {
          const r = ms.find((m) => cat.spec(m.kind).verdict(s, m).ok);
          const w = ms.find((m) => !cat.spec(m.kind).verdict(s, m).ok);
          if (!r) continue;
          const after = cat.spec(r.kind).apply(s, r).state as any;
          go(after, kept + 1, slips);
          if (w && slips < 2) go({ ...after, alive: narrow ? after.alive : s.alive, wrong: [...s.wrong, "slip"] }, kept + 1, slips + 1);
        }
      };
      go(item.givens(0), 0, 0);
    }
    console.log(`  alive ${narrow ? "narrowed" : "kept"}: ${states} states, up to two slips; at kept = budget ${atCap}, of which offer a commit ${offerAtCap} (${failOfferAtCap} failing) on ${its.size} items; past budget ${overBudget}`);
  }
}
