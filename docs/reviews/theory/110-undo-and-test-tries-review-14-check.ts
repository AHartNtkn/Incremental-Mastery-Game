// Theory review 14 of note 110 (round 7, reader B): measurements only; writes nothing.
//
// A. L8, test, the exhaustive search of review 12 check 1 (any number of wrong commits): after each
//    commit, is its step still offered, and does a step open that was not offered before?
// B. (α)'s first half (a step with a kept commit takes no further commit, right or wrong) laid over the
//    session's offers, test, exhaustive. The second half (steps after a wrong commit open on its value)
//    cannot run until theory 69 §4 compiles, so offers here are a lower bound. States at kept = budget
//    that still offer a commit, and items with a passing state after a kept wrong commit.
// C. Lesson (every right commit, exhaustive) and the scripted walk: does (α) remove any offer?
//
// Run from the repository root (about eight minutes):
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-14-check.ts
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
const key = (m: Move) => String(m.args[0]);
const ok = (cat: any, s: any, m: Move) => cat.spec(m.kind).verdict(s, m).ok;

console.log("\nA. L8 in a test, every transition of the exhaustive search (any number of wrong commits)");
{
  let wr = 0, wrStill = 0, wrOpens = 0, rt = 0, rtStill = 0, rtOpens = 0, rtOpenItems = new Set<string>();
  let atCapA = 0, atCapOfferA = 0, atCapPassOfferA = 0, overAny = 0, statesA = 0, slipPass = 0, slipItems = 0;
  for (const { id, c } of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    const go = () => {
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept + "|" + (ses as any).afterWrong;
      if (seen.has(k)) return; seen.add(k);
      const offers = ses.offers();
      if (ses.kept === item.budget) return;
      const before = new Set(offers.map(key));
      for (const m of offers) {
        const right = ok(cat, ses.state, m);
        try { ses.commit(m); } catch { continue; }
        const after = new Set(ses.offers().map(key));
        const still = after.has(key(m));
        const opens = [...after].some((x) => !before.has(x));
        if (right) { rt++; if (still) rtStill++; if (opens) { rtOpens++; rtOpenItems.add(id); } }
        else { wr++; if (still) wrStill++; if (opens) wrOpens++; }
        go();
        ses.undo();
      }
    };
    go();
  }
  console.log(`  right commits ${rt}: step still offered after ${rtStill}; a new step opens after ${rtOpens} (${rtOpenItems.size} items)`);
  console.log(`  wrong commits ${wr}: step still offered after ${wrStill}; a new step opens after ${wrOpens}`);

  console.log("\nB. (α)'s first half (a step with a kept commit takes no further commit), test, exhaustive; dependents of a wrong commit cannot open until 69 §4");
  for (const { id, c } of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    const keys: string[] = [];
    let slipped = false;
    const offA = () => ses.offers().filter((m) => !keys.includes(key(m)));
    const go = () => {
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept + "|" + (ses as any).afterWrong + "|" + [...keys].sort().join(",");
      if (seen.has(k)) return; seen.add(k); statesA++;
      const offers = offA();
      if (ses.kept > item.budget) overAny++;
      if (ses.kept === item.budget) { atCapA++; if (offers.length) { atCapOfferA++; if (item.grade(ses.state).ok) atCapPassOfferA++; } return; }
      if ((ses as any).afterWrong && item.grade(ses.state).ok) slipped = true;
      for (const m of offers) {
        try { ses.commit(m); } catch { continue; }
        keys.push(key(m)); go(); keys.pop(); ses.undo();
      }
    };
    go();
    if (slipped) slipPass++;
  }
  console.log(`  ${statesA} states; at kept = budget ${atCapA}, with an (α) commit offered ${atCapOfferA} (passing ${atCapPassOfferA}); over budget ${overAny}`);
  console.log(`  items with a passing state after a kept wrong commit: ${slipPass} of ${items.length}`);
}

console.log("\nC. Lesson and guide: does (α) remove any offer?");
{
  let lessonStates = 0, removedL = 0, guideStates = 0, removedG = 0;
  for (const { c } of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    const ses = new Session(cat, item, "lesson", () => 0, 0, 0);
    const keys: string[] = [];
    const go = () => {
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + [...keys].sort().join(",");
      if (seen.has(k)) return; seen.add(k); lessonStates++;
      const offers = ses.offers();
      if (offers.some((m) => keys.includes(key(m)))) removedL++;
      for (const m of offers) {
        if (!ok(cat, ses.state, m)) continue; // refused in a lesson: the state does not change
        try { ses.commit(m); } catch { continue; }
        keys.push(key(m)); go(); keys.pop(); ses.undo();
      }
    };
    go();
    // guide: the script's walk
    const g = new Session(cat, item, "lesson", () => 0, 0, 0);
    const gk: string[] = [];
    for (const x of item.script) { guideStates++; if (g.offers().some((m) => gk.includes(key(m)))) removedG++; g.commit(x.move); gk.push(key(x.move)); }
  }
  console.log(`  lesson states ${lessonStates}: (α) removes an offer at ${removedL}; scripted walk states ${guideStates}: at ${removedG}`);
}
