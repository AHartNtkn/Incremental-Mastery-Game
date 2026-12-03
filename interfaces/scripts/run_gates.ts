// The `gates` stage of a subject's pipeline (P step 6; note 15 §7.16 rule 5, §7.18 rule 13;
// brainstorm 08 §§2-5 as amended; note 56 §2).
//
//   node --import tsx <repo>/interfaces/scripts/run_gates.ts <subject> [--state-limit N]
//   (procedure/pipeline.py runs it from content/<subject>/procedure, after the interfaces stage)
//
// Runs every item gate on the subject's compiled items (interfaces/src/<subject>/index.ts, made by the
// interfaces stage), against the stored worked solutions (procedure/bank), the translation record
// (procedure/translation.json) and the registry of productions (procedure/productions.py, roles and
// the base B through procedure/construct.py). Gates that read the DAG (G6 edges, G7 palette and realized
// calls, G15 gate columns) are not run here: the DAG is built from these routes after this stage, and
// those gates reproduce it in the stage after the DAG.
//
// Writes, and nothing else:
//   procedure/gates/report.md    every gate, item and finding (nothing is waived silently);
//   procedure/gates/routes.json  schema routes/1: per item, whether its routes conform (G10 passes on the
//                                routes the bounded search found) and, if so, each route found as the
//                                method it realizes and its step sigs. The dag stage reads it.
// The route search is bounded (P §7.15 item 12 as amended 2026-12-01): it stops at --state-limit states
// (default 20,000) and an unfinished search is not a failure. Each gate runs in its own try/catch, and
// any gate that takes over 5 s on one item is printed.
// Exits 1 if any gate fails; the files are still written so the findings can be read.

import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { join, relative, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { together, type CState, type TemplateKit } from "../src/engine/compile";
import { g10Conformance } from "../src/engine/conformance";
import { enumerateRoutes, type Enumeration } from "../src/engine/enumerate";
import { g1Contract, g11Presentation, g2ModeBlind, g3NoAutomation, g4Solvable, g5Guide, g8WrongOptions, g9Log, type GateResult, type Registry } from "../src/engine/gates";
import { g12Carriers, g13DisplayTiming, g14GuessRate, g16Support, MAX_GUESS } from "../src/engine/presentation";
import type { Catalog } from "../src/engine/session";
import type { BankProblem, Item, Translation } from "../src/engine/types";

const ROOT = resolve(new URL("..", import.meta.url).pathname, "..");
const subject = process.argv[2];
if (!subject || subject.startsWith("-")) { console.error("usage: run_gates.ts <subject> [--state-limit N]"); process.exit(2); }
const li = process.argv.indexOf("--state-limit");
const stateLimit = li > 0 ? Number(process.argv[li + 1]) : 20_000;
const PROC = join(ROOT, "content", subject, "procedure");
const OUT = join(PROC, "gates");
const MOD = join(ROOT, "interfaces", "src", subject, "index.ts");
if (!existsSync(MOD)) { console.error(`run_gates ${subject}: no compiled items (${relative(ROOT, MOD)}): run the interfaces stage first`); process.exit(1); }

// The gates run on CATALOG, the one catalog the game runs (game/src/content/load.ts), not on the
// per-item catalogs it is merged from: what is certified is what the player gets.
const { ITEMS, CATALOG, CONSTANT } = (await import(pathToFileURL(MOD).href)) as { ITEMS: Record<string, Item<CState>>; CATALOG: Catalog<CState>; CONSTANT: string[] };
// the constant step types G4 reads (theory/135 §3)
const constant = new Set(CONSTANT);
const compiled = JSON.parse(readFileSync(join(ROOT, "interfaces", "src", subject, "items.json"), "utf8")) as { items: Record<string, { methods: { method: string; steps: { sig: string; key: string }[] }[] }>; refused?: { problem: string; family: string; reason: string }[] };
const tr: Translation | undefined = existsSync(join(PROC, "translation.json")) ? JSON.parse(readFileSync(join(PROC, "translation.json"), "utf8")) : undefined;
const bank: Record<string, BankProblem> = {};
for (const n of readdirSync(join(PROC, "bank"))) if (n.endsWith(".json")) { const q = JSON.parse(readFileSync(join(PROC, "bank", n), "utf8")); bank[q.id] = q; }
// a subject that stores each skill's problems (procedure/solved, its problems stage) poses those: each is a
// stored worked solution under its posed id, <family>@<seed>
if (existsSync(join(PROC, "solved"))) for (const n of readdirSync(join(PROC, "solved"))) if (n.endsWith(".json")) {
  const f = JSON.parse(readFileSync(join(PROC, "solved", n), "utf8")) as { family: string; seeds: { seed: number; givens: BankProblem["givens"]; traces: BankProblem["traces"] }[] };
  for (const x of f.seeds) bank[`${f.family}@${x.seed}`] = { id: `${f.family}@${x.seed}`, family: f.family, givens: x.givens, traces: x.traces } as BankProblem;
}
// an item posed as several problems side by side (compile_items.ts; theory/131) is posed on their stored worked
// solutions read as one problem, the one engine/compile.ts together() makes: that is its stored solution
for (const r of Object.values(compiled.items as Record<string, { together?: BankProblem[] }>))
  if (r.together && r.together.length > 1) { const q = together(r.together, {} as TemplateKit).problem; bank[q.id] = q; }
// The registry G1 checks against: every production with its role, and the base B.
const reg: Registry = { ...JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
  "print(json.dumps({'registry': {k: {'role': p.get('role') or 'base'} for k, p in sorted(P.items())}, 'base': sorted(C.base_of(P))}))",
  join(ROOT, "procedure"), PROC], { encoding: "utf8" })), problems: {} };
// a supposition is a step type of the subject's traces with no production of its own: the step of supposing
// (procedure/construct.py step_types, note 51), whose role is to open a scope
const supposing = (xs: BankProblem["traces"][number]["steps"]): void => { for (const st of xs) if (st.kind === "suppose") { reg.registry[st.rule] ??= { role: "scope" }; supposing(st.expansion ?? []); } };
for (const q of Object.values(bank)) for (const t of q.traces) supposing(t.steps);
// Sources a module could hide a mode or an oracle call in (G2, G3): the compiler and the subject's kit.
const sources: Record<string, string> = {};
for (const p of [join(ROOT, "interfaces/src/engine/compile.ts"), ...walk(join(ROOT, "interfaces/src/kits", subject))]) sources[relative(join(ROOT, "interfaces"), p)] = readFileSync(p, "utf8");
function walk(d: string): string[] {
  if (!existsSync(d)) return [];
  return readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(join(d, e.name)) : /\.tsx?$/.test(e.name) && !e.name.endsWith(".test.ts") ? [join(d, e.name)] : []));
}

const results: GateResult[] = [];
// P: the units come from procedure P, and the translation is recorded (procedure/check.py --stage translate).
try {
  execFileSync("python3", [join(ROOT, "procedure/check.py"), join(ROOT, "content", subject), "--stage", "translate"], { stdio: "pipe" });
  results.push({ gate: "P procedure P produced the units", pass: true, findings: [] });
} catch (e) {
  const out = String((e as { stdout?: Buffer }).stdout ?? (e as Error).message);
  results.push({ gate: "P procedure P produced the units", pass: false, findings: out.split("\n").filter((l) => l.startsWith("  - ")).map((l) => l.slice(4)) });
}

// B: the session judges a pick by src/engine/bindings.ts, written again from the subject's tools/bindings.py;
// scripts/check_bindings.ts reproduces its counts and decodings on every stored context (theory/69 §4)
try {
  const got = execFileSync(process.execPath, ["--import", join(ROOT, "interfaces/node_modules/tsx/dist/loader.mjs"), join(ROOT, "interfaces/scripts/check_bindings.ts"), subject], { encoding: "utf8", stdio: "pipe" });
  results.push({ gate: "B bindings reproduce the subject's", pass: true, findings: [got.trim()] });
} catch (e) {
  const out = String((e as { stderr?: Buffer }).stderr ?? (e as Error).message);
  results.push({ gate: "B bindings reproduce the subject's", pass: false, findings: out.split("\n").filter((l) => l.startsWith("  - ")).map((l) => l.slice(4)) });
}

const routes: Record<string, unknown> = {};
const ids = Object.keys(ITEMS).sort();
for (const [k, id] of ids.entries()) {
  const it = ITEMS[id], cat = CATALOG;
  const t0 = Date.now();
  let e: Enumeration;
  try { e = enumerateRoutes(cat, it, { stateLimit }); } catch (x) {
    results.push({ gate: "route search", item: id, pass: false, findings: [(x as Error).message] });
    routes[id] = { certified: false, reason: (x as Error).message };
    continue;
  }
  const run = (name: string, f: () => GateResult): GateResult => {
    const t = Date.now();
    let r: GateResult;
    try { r = f(); } catch (x) { r = { gate: name, pass: false, findings: [`threw: ${(x as Error).message}`] }; }
    const ms = Date.now() - t;
    if (ms > 5000) console.error(`  slow: ${name} on ${id} took ${(ms / 1000).toFixed(1)} s`);
    return r;
  };
  const g10 = run("G10 solvability", () => g10Conformance(it, e, bank));
  const itemResults = [
    run("G1", () => g1Contract(cat, [it], reg, [])), run("G2", () => g2ModeBlind(cat, [it], 20, sources)),
    run("G3", () => g3NoAutomation(cat, [it], sources)), run("G4", () => g4Solvable(cat, it, undefined, constant)), run("G5", () => g5Guide(cat, it)),
    run("G8", () => g8WrongOptions(cat, it)), run("G9", () => g9Log(cat, [it])), g10, run("G11", () => g11Presentation(cat, it, e, tr)),
    run("G12", () => g12Carriers(cat, it, e, bank, tr)), run("G13", () => g13DisplayTiming(cat, it, e)), run("G14", () => g14GuessRate(cat, it, MAX_GUESS, e)), run("G16", () => g16Support(cat, it)),
  ].map((r) => ({ ...r, item: id }));
  results.push(...itemResults);
  const methods = compiled.items[id].methods.map((m) => ({ method: m.method, sigs: m.steps.map((s) => s.sig).sort() }));
  const sigOf = new Map(compiled.items[id].methods.flatMap((m) => m.steps.map((s) => [s.key, s.sig] as const))); // a move names its step by key
  routes[id] = g10.pass
    ? { certified: true, depth: e.depthCompleted, states: e.states, routes: e.routes.map((r) => {
        const sigs = (r.moveList ?? []).map((m) => sigOf.get(String(m.args[0]))!).sort();
        return { methods: methods.filter((m) => m.sigs.join("\n") === sigs.join("\n")).map((m) => m.method), sigs, rules: [...new Set(r.steps?.map((s) => s.rule))].sort() };
      }) }
    : { certified: false, depth: e.depthCompleted, states: e.states, reason: "G10 fails" };
  console.error(`[${k + 1}/${ids.length}] ${id}: ${e.states} states, exhausted ${e.exhausted}, ${itemResults.filter((r) => !r.pass).length} gates fail, ${Date.now() - t0} ms`);
}

mkdirSync(OUT, { recursive: true });
writeFileSync(join(OUT, "routes.json"), `{"schema": "routes/1", "subject": ${JSON.stringify(subject)}, "items": {\n${Object.entries(routes).map(([k, v]) => `${JSON.stringify(k)}: ${JSON.stringify(v)}`).join(",\n")}\n}}\n`);
const byGate = new Map<string, { pass: number; fail: number }>();
for (const r of results) { const g = byGate.get(r.gate) ?? { pass: 0, fail: 0 }; r.pass ? g.pass++ : g.fail++; byGate.set(r.gate, g); }
const esc = (s: string) => s.replace(/\|/g, "\\|").replace(/\n/g, " ");
writeFileSync(join(OUT, "report.md"), [
  `# Gate report: ${subject}`, "",
  "Generated by `interfaces/scripts/run_gates.ts` (the gates stage). Do not edit.", "",
  `${ids.length} compiled items; ${Object.values(routes).filter((r) => (r as { certified: boolean }).certified).length} whose routes conform.`, "",
  "**What a pass does not yet show** (theory/69 §5): a compiled item takes an act on every legal binding of its",
  "template's pick law, and a wrong act sets its product (theory/69 §4 rules 1-3).",
  "The route search, G10 and G12 still run on the listed acts,",
  "each enabled step's binding with every response its template lists: the production-correct acts on other",
  "bindings need the productions run on them, and the legal groups are too many to list (rule 5). So for compiled",
  "items they reproduce the construction, and a pass is not yet a pass of §7.18 rule 7(b). This line stays until",
  "the route search expands the offered space.", "",
  "| Gate | Pass | Fail |", "|---|---|---|",
  ...[...byGate].map(([g, c]) => `| ${g} | ${c.pass} | ${c.fail} |`), "",
  "## Failures", "",
  "| Gate | Item | Findings |", "|---|---|---|",
  ...results.filter((r) => !r.pass).map((r) => `| ${r.gate} | ${r.item ?? "all"} | ${esc(r.findings.slice(0, 6).join("; "))}${r.findings.length > 6 ? ` (+${r.findings.length - 6} more)` : ""} |`),
  "", "## Not built", "",
  "Problems of families the translation record refuses (no feasible joint build): not compiled, so not gated.", "",
  ...(compiled.refused?.length ? ["| Problem | Family | The record's reason |", "|---|---|---|", ...compiled.refused.map((r) => `| ${r.problem} | ${r.family} | ${esc(r.reason)} |`)] : ["None."]),
].join("\n") + "\n");
for (const [g, c] of byGate) console.log(`${c.fail ? "FAIL" : "PASS"}  ${g}: ${c.pass} pass, ${c.fail} fail`);
process.exit(results.every((r) => r.pass) ? 0 : 1);
