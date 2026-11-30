// Theory review 7 of note 110 (round 4, reader A). Measurements only; writes nothing.
//
// Review 5's search, rerun on round 4's §3 (3a, 3c, 3d, 3e, 3f) under both forms of the cap (3a):
//   F1: no commit at kept = budget;  F2: the first commit past budget is kept, logged and ends the item, failed.
// 3e is applied as round 4 states it: in a lesson, Done is offered only after a kept commit or an undo since the
// last failed Done (a refused commit does not count); in a guide only once the walk is done; a test once.
// It also counts, under F2: lesson runs that the past-cap commit ends (and whether every commit was right), and
// test runs whose past-cap commit throws in the session (an item with no gradeAct after a kept wrong commit);
// and guide runs that the refusal bound ends before the walk is done (rule 6 then offers no Done).
//
// Run from interfaces/:  node_modules/.bin/tsx ../docs/reviews/theory/110-undo-and-test-tries-review-7-check.ts
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { compileItem, type TemplateKit } from "../../../interfaces/src/engine/compile";
import { Session, type Mode, type Catalog } from "../../../interfaces/src/engine/session";
import type { BankProblem, Item, Move, Translation } from "../../../interfaces/src/engine/types";
import { STUB_MODULE } from "../../../game/src/content/stub";
import { fallbackItems } from "../../../game/src/content/fallback";
import { KIT as G4KIT } from "../../../interfaces/src/kits/grade4/index";

const MAXSTEPS = Number(process.env.MAXSTEPS ?? 4);   // one-method items up to this many distinct steps
const MAXMULTI = Number(process.env.MAXMULTI ?? 9);   // items with two or more methods up to this many
type Undo = "none" | "u1" | "free";
type Form = "F1" | "F2";
const FORMS: Form[] = (process.env.FORMS ?? "F1,F2").split(",") as Form[];
type Act = { t: "commit"; m: Move } | { t: "undo" } | { t: "done" };
type Max = { kept: number; refused: number; undos: number; submits: number; commits: number; excess: number };

function explore<S>(cat: Catalog<S>, item: Item<S>, mode: Mode, undo: Undo, form: Form, cands: (s: Session<S>) => Move[]) {
  let cyc = false, lessonCapLeak = 0, nodes = 0, stuck = 0, f2Ends = 0, f2RightEnds = 0, throws = 0, guideEndedNoDone = 0;
  const memo = new Map<string, Max>();
  const onStack = new Set<string>();
  // a node of the run graph: the session, and what §3 needs beside it: whether an act was made since the
  // last failed Done (3f), undos per site (U2), the site of each kept commit. Nodes are deep-copied
  // (sharing only the catalog, the item and the guide's script) instead of replayed.
  type Node = { ses: Session<S>; actSince: boolean; ended: boolean; undosAt: Map<string, number>; keptSites: string[] };
  const SHARED = new Set(["catalog", "item", "clock", "script", "keyOf"]);
  const clone = (o: any, seen = new Map()): any => {
    if (o === null || typeof o !== "object") return o;
    if (seen.has(o)) return seen.get(o);
    if (o instanceof Map) { const m = new Map(); seen.set(o, m); for (const [k, v] of o) m.set(k, clone(v, seen)); return m; }
    if (o instanceof Set) { const m = new Set(); seen.set(o, m); for (const v of o) m.add(clone(v, seen)); return m; }
    const c = Array.isArray(o) ? [] : Object.create(Object.getPrototypeOf(o)); seen.set(o, c);
    for (const k of Object.keys(o)) c[k] = SHARED.has(k) ? o[k] : clone(o[k], seen);
    return c;
  };
  const step = (n: Node, a: Act): Node => {
    const ses: Session<S> = clone(n.ses); (ses as any).log.length = 0;
    const r: Node = { ses, actSince: n.actSince, ended: n.ended, undosAt: new Map(n.undosAt), keptSites: [...n.keptSites] };
    if (a.t === "commit") {
      const site = mode === "guide" ? `guide:${ses.guide!.view(0).step}` : item.site!(ses.state, a.m);
      let c;
      try { c = ses.commit(a.m); } catch (e) { throws++; r.ended = true; return r; }
      if (c.accepted) { r.keptSites.push(site); r.actSince = true; }
      if (c.accepted && form === "F2" && ses.kept > item.budget) {
        r.ended = true; f2Ends++;
        if (mode === "lesson") f2RightEnds++; // a lesson keeps only right commits, so every kept commit was right
      }
    } else if (a.t === "undo") {
      const site = r.keptSites.pop()!; r.undosAt.set(site, (r.undosAt.get(site) ?? 0) + 1); ses.undo(); r.actSince = true;
    } else {
      const v = ses.submit();
      if (mode !== "lesson" || v.ok) r.ended = true; else r.actSince = false;
    }
    return r;
  };
  const root: Node = { ses: new Session(cat, item, mode, () => 0, 0, 0), actSince: true, ended: false, undosAt: new Map(), keptSites: [] };
  type R = Node;
  const offered = (r: R): Act[] => {
    const { ses } = r;
    if (mode === "guide" && ses.submitted && !ses.guide!.done) guideEndedNoDone++;
    if (r.ended || ses.submitted) return [];
    const out: Act[] = [];
    const guideDone = mode === "guide" && ses.guide!.done;
    // 3c: at kept = budget no commit, in every mode; 3a: a finished guide offers no commit
    if ((ses.kept < item.budget || (form === "F2" && ses.kept === item.budget)) && !guideDone) for (const m of cands(ses)) out.push({ t: "commit", m });
    if (mode === "lesson" && ses.kept >= item.budget && cands(ses).length) lessonCapLeak++;
    if (ses.kept > 0 && !guideDone) {
      const site = r.keptSites[r.keptSites.length - 1];
      if (undo === "free" || (undo === "u1" && (r.undosAt.get(site) ?? 0) < 1)) out.push({ t: "undo" });
    }
    // Done: a lesson only after an act since the last failed one (3f); a test once; a guide once it is done (ItemRunner)
    if (mode === "lesson" ? r.actSince : mode === "test" ? true : guideDone) out.push({ t: "done" });
    return out;
  };
  const keyOf = (r: R) => JSON.stringify([r.ses.state, (r.ses as any).history, r.ses.refusedAt.size ? [...r.ses.refusedAt] : 0,
    r.ses.guide?.step ?? -1, r.actSince, r.ended, !!r.ses.submitted, undo === "u1" ? [...r.undosAt].sort() : 0, r.keptSites]);
  const go = (r: R, depth: number): Max => {
    const k = keyOf(r);
    if (memo.has(k)) return memo.get(k)!;
    if (undo === "free" && cyc) return { kept: 0, refused: 0, undos: 0, submits: 0, commits: 0, excess: 0 };
    if (onStack.has(k) || depth > 60) { cyc = true; return { kept: 0, refused: 0, undos: 0, submits: 0, commits: 0, excess: 0 }; }
    onStack.add(k); nodes++; if (process.env.TIMING && nodes % 50000 === 0) console.log(`        ${mode} ${undo}: ${nodes} states, depth ${depth}`);
    const best: Max = { kept: r.ses.kept, refused: 0, undos: 0, submits: 0, commits: 0, excess: -Infinity };
    const next = offered(r);
    if (!next.length) { best.excess = 0; if (!r.ended && !r.ses.submitted) stuck++; }
    for (const a of next) {
      const before = r.ses.refused;
      const r2 = step(r, a);
      const sub = go(r2, depth + 1);
      const dRef = r2.ses.refused - before;
      const isAct = a.t === "undo" || (a.t === "commit" && r2.ses.kept > r.ses.kept) || (a.t === "commit" && r2.ended && !r.ended) ? 1 : 0;
      best.kept = Math.max(best.kept, sub.kept);
      best.refused = Math.max(best.refused, sub.refused + dRef);
      best.undos = Math.max(best.undos, sub.undos + (a.t === "undo" ? 1 : 0));
      best.submits = Math.max(best.submits, sub.submits + (a.t === "done" ? 1 : 0));
      best.commits = Math.max(best.commits, sub.commits + (a.t === "commit" ? 1 : 0));
      best.excess = Math.max(best.excess, sub.excess + (a.t === "done" ? 1 : 0) - isAct);
    }
    onStack.delete(k); memo.set(k, best);
    return best;
  };
  const m = go(root, 0);
  return { ...m, cyc, lessonCapLeak, nodes, stuck, f2Ends, f2RightEnds, throws, guideEndedNoDone };
}

function report<S>(label: string, cat: Catalog<S>, item: Item<S>, s: number, sg: number, cands: (s: Session<S>) => Move[], guideCands: (s: Session<S>) => Move[], compiled = true) {
  const rows: string[] = [];
  let bad = 0, noted = 0;
  for (const form of FORMS) for (const mode of ["lesson", "test", "guide"] as Mode[]) for (const undo of ["none", "u1", "free"] as Undo[]) {
    const t0 = Date.now();
    // U2 in a lesson or guide is explored over right commits only (refusals are bounded per site whatever
    // undo does, since refusedAt survives an undo; with them the state space passes millions)
    const base = mode === "guide" ? guideCands : cands;
    const pick = undo === "u1" && mode !== "test" ? (x: Session<S>) => base(x).filter((m) => cat.spec(m.kind).verdict(x.state, m).ok) : base;
    const r = explore(cat, item, mode, undo, form, pick);
    if (process.env.TIMING) console.log(`      ${mode} ${undo}: ${Date.now() - t0} ms, ${r.nodes} states`);
    const sites = mode === "guide" ? sg : s;
    const fails: string[] = [], notes: string[] = [];
    if (undo !== "free") {
      if (r.cyc) fails.push("UNBOUNDED");
      if (r.kept > item.budget + (form === "F2" ? 1 : 0)) fails.push(`kept ${r.kept} > budget${form === "F2" ? " + 1" : ""}`);
      if (form === "F2" && mode === "lesson" && r.f2RightEnds) notes.push(`F2 ends a lesson after a right commit (${r.f2RightEnds} transitions)`);
      if (r.throws) notes.push(`session throws on ${r.throws} commits`);
      if (r.guideEndedNoDone) notes.push(`guide ended by refusals with no Done (${r.guideEndedNoDone} states)`);
      if (mode !== "test" && r.refused > 2 * sites + 1) fails.push(`refused ${r.refused} > 2s+1`);
      if (r.excess > 1) fails.push(`submissions exceed acts + 1 by ${r.excess}`);
      if (undo === "none" && mode === "test" && r.commits > item.budget + (form === "F2" ? 1 : 0)) fails.push(`test commits ${r.commits} > budget (+1 under F2)`);
      if (undo === "u1" && r.undos > sites) fails.push(`undos ${r.undos} > s`);
      if (undo === "u1" && mode === "test" && r.commits > item.budget + sites + (form === "F2" ? 1 : 0)) fails.push(`test commits ${r.commits} > budget + s`);
      if (r.stuck) fails.push(`${r.stuck} states with no act and the item not ended`);
      if (compiled && r.lessonCapLeak) fails.push(`lesson: a commit offered at kept = budget (${r.lessonCapLeak} states)`);
    } else if (!r.cyc && !(mode === "guide" && sg === 1)) fails.push("free undo did not loop");
    // (a one-step guide cannot loop: undo needs a kept commit, and the walk is done after it, ItemRunner)
    bad += fails.length;
    if (notes.length) noted++;
    rows.push(`    ${form} ${mode.padEnd(6)} ${undo.padEnd(4)} ${r.cyc ? "loops" : "finite"}; max kept ${r.kept}, commits ${r.commits}, refused ${r.refused}, undos ${r.undos}, Done ${r.submits}, Done-acts ${r.excess}, dead ends ${r.stuck}; states ${r.nodes}${fails.length ? "  ** " + fails.join("; ") : ""}${notes.length ? "  -- " + notes.join("; ") : ""}`);
  }
  console.log(`  ${label}: budget ${item.budget}, s ${s}, s_g ${sg}${bad ? "  FAIL" : "  ok"}`);
  if (bad || noted || process.env.VERBOSE) console.log(rows.filter((x) => process.env.VERBOSE || x.includes("**") || x.includes("--")).join("\n"));
  return bad;
}

const compiledCands = (cat: Catalog<any>, item: Item<any>) => (ses: Session<any>) => cat.visible(item.palette).flatMap((sp) => sp.offers(ses.state));
const directedPlusOne = (cat: Catalog<any>, item: Item<any>) => (ses: Session<any>) => {
  const st = item.script[ses.guide!.view(0).step]; if (!st) return [];
  const other = compiledCands(cat, item)(ses).find((m) => m.kind !== st.move.kind || m.args.join() !== st.move.args.join());
  return other ? [st.move, other] : [st.move];
};
let failures = 0;
const runCompiled = (label: string, c: ReturnType<typeof compileItem>) => {
  const s = new Set(c.methods.flatMap((m) => m.steps.map((st) => st.key!))).size;
  failures += report(label, c.catalog, c.item, s, c.item.script.length, compiledCands(c.catalog, c.item), directedPlusOne(c.catalog, c.item));
};

console.log("1. Compiled fixture (compile.test.ts, 27 + 45, two methods)");
{
  const problem: BankProblem = {
    id: "q1", family: "add2", givens: { a: [2, 7], b: [4, 5] },
    traces: [
      { method: "columns", steps: [
        { id: "s1", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "r" },
        { id: "s2", rule: "add.decide_carry", kind: "decision", inputs: ["step:s1"], result: "carry", options: ["carry", "no carry"], feature: "f", reason: "r" },
        { id: "s3", rule: "add.tens_carry", inputs: ["given:a#0", "given:b#0", "step:s2"], result: 7, reason: "r" },
        { id: "s4", rule: "write.two", inputs: ["step:s3", "step:s1"], result: 72, reason: "r" },
      ] },
      { method: "tens_first", steps: [
        { id: "t1", rule: "add.tens", inputs: ["given:a#0", "given:b#0"], result: 60, reason: "r" },
        { id: "t2", rule: "add.ones", inputs: ["given:a#1", "given:b#1"], result: 12, reason: "r" },
        { id: "t3", rule: "add.whole", inputs: ["step:t1", "step:t2"], result: 72, reason: "r" },
      ] },
    ],
  } as any;
  const tr: Translation = { types: {
    "add.ones": { mode: "drag", template: "number-board" }, "add.decide_carry": { mode: "drag", template: "option-drop" },
    "add.tens_carry": { mode: "drag", template: "number-board" }, "write.two": { mode: "entry", template: "number-field" },
    "add.tens": { mode: "drag", template: "number-board" }, "add.whole": { mode: "entry", template: "number-field" },
  }, conventions: { carriers: ["number-card", "option-chip", "answer-slot"] }, families: { add2: { layout_id: "rack" } } } as any;
  const kit: TemplateKit = {
    responses: (template, step) => (template === "option-drop" ? step.options ?? [] : ["0"].concat(step.result as any)),
    givenCarrier: () => "number-card",
    productCarrier: (template) => (template === "option-drop" ? "option-chip" : "answer-slot"),
  } as any;
  const q1 = compileItem(problem, tr, kit, { prompt: "Add 27 and 45.", base: new Set<string>() });
  runCompiled("q1", q1);
  (globalThis as any).__q1 = q1;
}

console.log(`2. Compiled grade 4 bank problems (non-chart; one method: s <= ${MAXSTEPS}; two or more: s <= ${MAXMULTI})`);
{
  const ROOT = resolve(new URL("../../..", import.meta.url).pathname);
  const PROC = join(ROOT, "content", "grade4", "procedure");
  const tr: Translation = JSON.parse(readFileSync(join(PROC, "translation.json"), "utf8"));
  const families: { id: string; requested?: string }[] = JSON.parse(readFileSync(join(PROC, "domain", "families.json"), "utf8"));
  const goal = new Map(families.map((f) => [f.id, f.requested]));
  const sig: { base: string[]; roles: Record<string, any> } = JSON.parse(execFileSync("python3", ["-c",
    "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
    "print(json.dumps({'base': sorted(C.base_of(P)), 'roles': {k: p.get('role') for k, p in sorted(P.items()) if p.get('role')}}))",
    join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
  let n = 0, multi = 0, skipped = 0;
  for (const f of readdirSync(join(PROC, "bank")).filter((x) => x.endsWith(".json")).sort()) {
    const q: BankProblem = JSON.parse(readFileSync(join(PROC, "bank", f), "utf8"));
    const fam = (tr.families as any)?.[q.family];
    if (process.env.IDS && !process.env.IDS.split(",").includes(q.id)) continue;
    if (!fam || fam.refused !== undefined || fam.layout_id === "chart" || !goal.get(q.family)) { if (process.env.IDS) console.log(`  ${q.id}: family ${fam?.layout_id ?? "refused"}, skipped`); skipped++; continue; }
    let c; try { c = compileItem(q, tr, G4KIT as TemplateKit, { prompt: goal.get(q.family)!, base: new Set(sig.base), roles: sig.roles }); } catch (e) { if (process.env.IDS) console.log(`  ${q.id}: not compiled: ${(e as Error).message.slice(0, 120)}`); skipped++; continue; }
    const s = new Set(c.methods.flatMap((m) => m.steps.map((st) => st.key!))).size;
    if (s > (c.methods.length > 1 ? MAXMULTI : MAXSTEPS)) { if (process.env.IDS) console.log(`  ${q.id}: s = ${s}, skipped`); skipped++; continue; }
    n++; if (c.methods.length > 1) multi++;
    runCompiled(`${q.id} (${c.methods.length} method${c.methods.length > 1 ? "s" : ""})`, c);
  }
  console.log(`  ${n} grade 4 items explored (${multi} with more than one method); ${skipped} skipped (larger, chart, refused or not compiling)`);
}

console.log("3. Stub items (every one) and a fallback item, budget 1 (3d)");
{
  for (const [id, it0] of Object.entries(STUB_MODULE.ITEMS)) {
    const it = { ...(it0 as Item<any>), budget: 1 };
    const right = it.scriptFor ? it.scriptFor(0)[0].move : it.script[0].move;
    const wrong: Move = right.kind.startsWith("resize") ? { kind: right.kind, args: [1, 1] } : { kind: right.kind, args: [Number(right.args[0]) + 1] };
    const both = () => [right, wrong];
    failures += report(`stub ${id}`, STUB_MODULE.CATALOG as any, it, 1, 1, both, both, false);
  }
  const fb = fallbackItems({ nodes: [{ id: "n" }], items: { f1: { node: "n", example: { prompt: "p", answer: "42" } } } } as any, () => false);
  const f1 = { ...fb.items.f1, budget: 1 };
  const k = f1.script[0].move.kind; const both = () => [{ kind: k, args: ["42"] }, { kind: k, args: ["41"] }];
  failures += report("fallback f1", fb.catalog, f1, 1, 1, both, both, false);
}

console.log(failures ? `FAILURES: ${failures}` : "All of round 4's §3 bounds hold on every item, mode, cap form and undo option probed; free undo loops.");
