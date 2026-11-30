// Theory review 11 of note 110 (round 6, reader A). Measurements only; writes nothing.
//
// On every compiled grade 4 bank item, test mode, a slip (a wrong commit of the first scripted
// step's kind) as the first commit. Two continuations, each run up to kept = budget, where F1
// offers nothing and F2 would end the item failed on the next commit:
//   (a) the right commit at the same step, then the script;
//   (b) no correction: the rest of the script after its first step.
// At kept = budget: is the state failing, and is a commit still offered (so F1 shows its reason and
// F2 takes a commit)? Then, under F1, the player undoes every kept commit (LIFO, as session.ts
// `undo`) and follows the script: does the item pass? The most undos at one site is recorded (U2 needs
// u at least that). Under F2 the same player's commit at kept = budget ends the item failed.
// Also: under F2, the commit at kept = budget is the right commit of the next script step; is its unit
// one that blame.ts (outcomeOf) leaves unobserved under F1 (submit at kept = budget)?
//
// Run from the repository root:
//   interfaces/node_modules/.bin/tsx docs/reviews/theory/110-undo-and-test-tries-review-11-check.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session } from "../../../interfaces/src/engine/session";
import type { BankProblem, Move, Translation } from "../../../interfaces/src/engine/types";
import { KIT as G4KIT } from "../../../interfaces/src/kits/grade4/index";
import { outcomeOf } from "../../../game/src/core/blame";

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

for (const variant of ["a", "b"] as const) {
  let n = 0, reached = 0, failOffer = 0, recover = 0, newUnit = 0;
  const maxU: Record<number, number> = {};
  for (const { c } of items) {
    const { catalog: cat, item } = c;
    const script = item.script.map((x) => x.move);
    const probe = new Session(cat, item, "test", () => 0, 0, 0);
    const slip = probe.offers().find((m) => m.kind === script[0].kind && !cat.spec(m.kind).verdict(probe.state, m).ok);
    if (!slip) continue;
    n++;
    const ses = new Session(cat, item, "test", () => 0, 0, 0);
    ses.commit(slip);
    const rest = variant === "a" ? script : script.slice(1);
    let i = 0, next: Move | undefined;
    try {
      for (; i < rest.length && ses.kept < item.budget; i++) ses.commit(rest[i]);
    } catch { continue; }
    if (ses.kept !== item.budget) continue;
    reached++;
    next = rest[i];
    const offered = ses.offers().length > 0;
    if (item.grade(ses.state).ok || !offered) continue;
    failOffer++;
    // F2's extra commit: the next script step, if any; its unit vs F1's observation
    if (next) {
      const f1 = outcomeOf({ unit: "node", components: [...cat.modules.keys()] } as any, false, ses.log);
      const u = cat.spec(next.kind).unit;
      if (!(u in f1.units)) newUnit++;
    }
    // F1, then undo everything and follow the script
    const sites: Record<string, number> = {};
    while (ses.kept > 0) {
      const hist = (ses as any).history as unknown[];
      const st = hist[hist.length - 1];
      const lastKept = [...ses.log].reverse().find((e) => e.accepted && e.unit !== "glue")!;
      const site = item.site ? item.site(st as any, lastKept.move) : "?";
      sites[site] = (sites[site] ?? 0) + 1;
      ses.undo();
    }
    try { for (const m of script) ses.commit(m); } catch { continue; }
    const v = ses.submit();
    if (v.ok) {
      recover++;
      const mu = Math.max(...Object.values(sites));
      maxU[mu] = (maxU[mu] ?? 0) + 1;
    }
  }
  console.log(`(${variant}) ${n} items with a slip; ${reached} reach kept = budget; failing with a commit offered there ${failOffer}; ` +
    `F1 then undo all and the script passes ${recover} (most undos at one site: ${JSON.stringify(maxU)}); ` +
    `F2's commit (the next script step) is of a unit F1 leaves unobserved on ${newUnit}`);
}

// 2. As note 110's m1 item 1b, with up to two wrong commits on the path (m1 stops at one): test
//    states at kept = budget that grade pass and still offer a commit (F2 would end them failed).
if (process.env.SKIP2 === undefined) {
  const LIMIT = Number(process.env.LIMIT ?? 40000);
  let states = 0, atCap = 0, passOffer = 0, cut = 0;
  const passItems = new Set<string>();
  for (const { id, c } of items) {
    const { catalog: cat, item } = c;
    const seen = new Set<string>();
    let n = 0, stop = false;
    const go = (hist: Move[], slips: number) => {
      if (n > LIMIT) { stop = true; return; }
      const ses = new Session(cat, item, "test", () => 0, 0, 0);
      for (const m of hist) ses.commit(m);
      const k = (item.stateKey?.(ses.state) ?? JSON.stringify(ses.state)) + "|" + ses.kept + "|" + slips;
      if (seen.has(k)) return; seen.add(k); n++;
      const offers = ses.offers();
      if (ses.kept === item.budget) {
        atCap++;
        if (item.grade(ses.state).ok && offers.length) { passOffer++; passItems.add(id); }
        return;
      }
      for (const m of offers) {
        const ok = cat.spec(m.kind).verdict(ses.state, m).ok;
        if (ok) go([...hist, m], slips); else if (slips < 2) go([...hist, m], slips + 1);
      }
    };
    go([], 0);
    states += n; if (stop) cut++;
  }
  console.log(`2. up to two wrong commits: ${states} states (${cut} items cut at ${LIMIT}); at kept = budget ${atCap}: passing with a commit offered ${passOffer} (${[...passItems].slice(0, 5).join(", ")})`);
}
