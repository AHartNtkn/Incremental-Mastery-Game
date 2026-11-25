// Run every gate on the Book I slice; write derived routes for the DAG thread.
//   npx tsx scripts/gates.ts [--state-limit N]
// Output: content/euclid-book1/derived/{routes.json,gates_report.md}. Exit 1 if any gate fails.

import { readFileSync, readdirSync, statSync, writeFileSync, mkdirSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { join, relative } from "node:path";
import { enumerateRoutes, partialCertificate, twoDistance } from "../src/engine/enumerate";
import { g1Contract, g11Presentation, g2ModeBlind, g3NoAutomation, g4Solvable, g5Guide, g7Routes, g8WrongOptions, g9Log, type GateResult, type Registry } from "../src/engine/gates";
import { g10Conformance } from "../src/engine/conformance";
import { presentationGates } from "../src/engine/presentation";
import type { BankProblem, Translation } from "../src/engine/types";
import { catalog } from "../src/euclid/catalog";
import { SLICE_ITEMS } from "../src/euclid/skills/items";

const ROOT = new URL("..", import.meta.url).pathname;
const OUT = join(ROOT, "../content/euclid-book1/derived");
const limitArg = process.argv.indexOf("--state-limit");
const stateLimit = limitArg > 0 ? Number(process.argv[limitArg + 1]) : 1_500_000;

const reg: Registry = JSON.parse(readFileSync(join(ROOT, "src/euclid/registry.json"), "utf8"));
const PENDING_BASE: string[] = []; // units declared base here before the registry has them (none now)

const sources: Record<string, string> = {};
(function scan(d: string) {
  for (const n of readdirSync(d)) {
    const p = join(d, n);
    if (statSync(p).isDirectory()) scan(p);
    else if (/\.tsx?$/.test(n) && !n.endsWith(".test.ts")) sources[relative(ROOT, p)] = readFileSync(p, "utf8");
  }
})(join(ROOT, "src"));

const results: GateResult[] = [];
// P: the units must come from procedure P run on stored worked solutions (decision 2026-11-25,
// note 15 §7.3 and §7.16; procedure/check.py). Nothing built on units that fail this is realized.
const SUBJECT = join(ROOT, "../content/euclid-book1");
try {
  // --stage translate: interfaces come after the translation of note 15 §7.18 is recorded.
  execFileSync("python3", [join(ROOT, "../procedure/check.py"), SUBJECT, "--stage", "translate"], { stdio: "pipe" });
  results.push({ gate: "P procedure P produced the units", pass: true, findings: [] });
} catch (e) {
  const out = String((e as { stdout?: Buffer }).stdout ?? (e as Error).message);
  results.push({ gate: "P procedure P produced the units", pass: false, findings: out.split("\n").filter((l) => l.startsWith("  - ")).map((l) => l.slice(4)) });
}
// G10 reads the stored worked solutions of procedure P step 2 (content/<subject>/procedure/bank).
const BANK_DIR = join(SUBJECT, "procedure/bank");
const bank: Record<string, BankProblem> = {};
let translation: Translation | undefined;
try { translation = JSON.parse(readFileSync(join(SUBJECT, "procedure/translation.json"), "utf8")); } catch { /* none: G11 fails every item */ }
try { for (const n of readdirSync(BANK_DIR)) if (n.endsWith(".json")) { const q = JSON.parse(readFileSync(join(BANK_DIR, n), "utf8")); bank[q.id] = q; } } catch { /* no bank: G10 fails every item */ }
results.push(g1Contract(catalog, SLICE_ITEMS, reg, PENDING_BASE));
results.push(g2ModeBlind(catalog, SLICE_ITEMS, 20, Object.fromEntries(Object.entries(sources).filter(([p]) => /euclid\/(kit|skills)\//.test(p)))));
results.push(g3NoAutomation(catalog, SLICE_ITEMS, sources));
results.push(g9Log(catalog, SLICE_ITEMS));

// A claim is realized only by an item that passes its own gates (review of batch 5): G4, G5 and G8
// first, then G7 to a fixed point, since an item's G7 can depend on another item being realized.
let realized = new Set<string>();
// Strict predecessors from the DAG thread's current build (palette rule, note 15 §7.15 item 10).
const DAG = join(ROOT, "../content/euclid-book1/containment_report.md");
// Strict predecessors come from the committed DAG. A palette unit that is not one passes only if
// every admitted route of the item calls it (then the call is the edge, see g7Routes).
let edges: string[][] = [];
let rebuiltEdges: string[][] = [];
const readEdges = (text: string) => [...text.split("## Covering edges")[1]?.split("\n## ")[0].matchAll(/- `([^`]+)` → `([^`]+)`/g) ?? []].map((m) => [m[1], m[2]]);
const preds = (n: string) => {
  const out = new Set<string>(); let frontier = [n];
  while (frontier.length) { const next: string[] = []; for (const x of frontier) for (const [a, b] of edges) if (b === x && !out.has(a)) { out.add(a); next.push(a); } frontier = next; }
  return out;
};

const derived: Record<string, unknown> = {};
const enumerations = new Map<string, ReturnType<typeof enumerateRoutes>>();
const diffs: string[] = [];
const shape: string[] = []; // its own gate line, so a DAG-shape regression is never hidden behind a pending diff
for (const it of SLICE_ITEMS) {
  results.push(g4Solvable(catalog, it));
  results.push(g5Guide(catalog, it));
  results.push(g8WrongOptions(catalog, it));
  const t = Date.now();
  const e = enumerateRoutes(catalog, it, { stateLimit });
  console.error(`${it.id}: ${e.states} states, ${Date.now() - t} ms, exhausted ${e.exhausted}`);
  enumerations.set(it.id, e);
  results.push(g10Conformance(it, e, bank));
  results.push(g11Presentation(catalog, it, e, translation));
  const claimDist = it.palette.includes(it.claim) ? twoDistance(e, (r) => r.units.includes(it.claim)) : undefined;
  const uniq = [...new Map(e.routes.map((r) => [r.units.join(" "), r])).values()];
  derived[it.node] = {
    item: it.id, claim: it.claim, palette: it.palette, cap: it.budget, exhausted: e.exhausted, depthCompleted: e.depthCompleted,
    states: e.states, routes: Object.fromEntries(uniq.map((r, i) => [`r${i + 1}`, r.units])), witnesses: uniq.map((r) => r.moves),
    forced: e.exhausted ? e.forced : undefined, possible: e.exhausted ? e.possible : undefined, twoDistance: e.exhausted ? claimDist : undefined,
    // theory/37 Q4: a non-exhausted search publishes bounds and a disposition, never a route set
    certificate: e.exhausted ? { status: "certified" } : (({ witnesses, ...c }) => ({ ...c, witnesses: [...new Map(witnesses.map((w) => [[...w.moves].sort().join("|"), w.moves])).values()], witnessOrders: witnesses.length }))(partialCertificate(catalog, it, e)),
  };
}
mkdirSync(OUT, { recursive: true });
writeFileSync(join(OUT, "routes.json"), JSON.stringify(derived, null, 1) + "\n");
// G6: rebuild the DAG with the DAG thread's own build on these routes and compare with the committed DAG.
// The report file belongs to the DAG work: it is restored afterwards, and any difference is a trace change to hand off.
const committed = readFileSync(DAG, "utf8");
try {
  execFileSync("python3", [join(ROOT, "../content/euclid-book1/containment.py")], { cwd: join(ROOT, ".."), stdio: "pipe" });
  const rebuilt = readFileSync(DAG, "utf8");
  rebuiltEdges = readEdges(rebuilt);
  if (rebuilt !== committed) diffs.push("the DAG rebuilt on these routes differs from the committed DAG: hand the routes to the DAG thread");
  if (!/One new unit per node: every node passes/.test(rebuilt)) shape.push("a node introduces more than one new unit");
  if (!/Lesson availability: every node passes/.test(rebuilt)) shape.push("a lesson is unavailable when it opens");
  for (const it of SLICE_ITEMS) if (!new RegExp(`Realized (by enumerating|but called by no gate)[^\\n]*${it.node.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`).test(rebuilt)) diffs.push(`${it.node}: not counted as realized by the DAG build`);
} catch (e) {
  diffs.push(`containment.py failed: ${(e as Error).message.split("\n")[0]}`);
} finally {
  writeFileSync(DAG, committed);
}
edges = readEdges(committed);
const committedEdges = edges;
const predsIn = (es: string[][]) => (n: string) => { edges = es; const r = preds(n); edges = committedEdges; return r; };
const perItemOk = (id: string) => results.filter((r) => r.item === id).every((r) => r.pass);
realized = new Set(SLICE_ITEMS.filter((i) => perItemOk(i.id)).map((i) => i.claim));
let g7 = new Map<string, GateResult>();
for (;;) {
  g7 = new Map(SLICE_ITEMS.map((it) => [it.id, g7Routes(catalog, it, enumerations.get(it.id)!, realized, preds(it.node), predsIn(rebuiltEdges))]));
  const next = new Set(SLICE_ITEMS.filter((i) => perItemOk(i.id) && g7.get(i.id)!.pass).map((i) => i.claim));
  if (next.size === realized.size) break;
  realized = next;
}
for (const it of SLICE_ITEMS) results.push(g7.get(it.id)!);
// G12–G16: the presentation rules of note 15 §7.18 (carriers, display timing, counts, columns, support).
results.push(...presentationGates(catalog, SLICE_ITEMS, enumerations, bank, translation, committedEdges as [string, string][], { stateLimit, nodeLimit: 200_000 }));
results.push({ gate: "G6 edges from real traces", pass: diffs.length === 0, findings: diffs });
results.push({ gate: "G6b rebuilt DAG: one new unit, lessons available", pass: shape.length === 0, findings: shape });
const lines = ["# Gate report: Book I interface slice", "", "Generated by `interfaces/scripts/gates.ts`. Subject content.", "",
  "| Gate | Item | Result | Findings |", "|---|---|---|---|",
  ...results.map((r) => `| ${r.gate} | ${r.item ?? "all"} | ${r.pass ? "pass" : "**fail**"} | ${r.findings.slice(0, 6).join("; ").replace(/\|/g, "\\|")}${r.findings.length > 6 ? ` (+${r.findings.length - 6} more)` : ""} |`)];
writeFileSync(join(OUT, "gates_report.md"), lines.join("\n") + "\n");
for (const r of results) console.log(`${r.pass ? "PASS" : "FAIL"}  ${r.gate}${r.item ? ` [${r.item}]` : ""}${r.pass ? "" : "\n      " + r.findings.slice(0, 8).join("\n      ")}`);
process.exit(results.every((r) => r.pass) ? 0 : 1);
