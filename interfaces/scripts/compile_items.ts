// The `interfaces` stage of a subject's pipeline (P step 5; note 56 §4; note 66 §6 item 1).
//
//   node --import tsx <repo>/interfaces/scripts/compile_items.ts <subject>
//   (procedure/pipeline.py runs it from content/<subject>/procedure)
//
// Reads each skill's problems with their stored worked solutions (procedure/solved/*.json, the problems
// stage), its translation record (procedure/translation.json, §7.18 rule 14), the skill definitions
// (content/<subject>/skills.json: the goal sentence of each family, its `requested` result, §7.18 rules 1
// and 10), the base B (procedure/construct.py base_of over productions.py) and the subject's template kit
// (interfaces/src/kits/<subject>/index.ts, a chosen input written by the subject's thread: each
// published template's language at a step). It calls compileItem, the one function that builds an
// item, on every skill's problems. It never reads the sampled material (procedure/tasks.md).
//
// Writes, and nothing else:
//   interfaces/src/<subject>/items.json   the compiled record (schema compiled-items/1): per item its
//                                         problem, prompt, base, the translation rows it uses, and per
//                                         method the compiled steps with their mode, template and
//                                         counts; read by the gates and the dag and durations stages;
//   interfaces/src/<subject>/instances.json  each compiled skill's other problems (procedure/solved, the
//                                         problems stage): per stored problem its
//                                         problem, a sample compiled here so that a refusal is found at
//                                         the stage, and posed at load (Item.at);
//   interfaces/src/<subject>/index.ts     the game's module: ITEMS and CATALOGS, made by compileItem at
//                                         load from items.json and the kit (no item is written by hand).
//
// It refuses, writing nothing, if any problem does not compile: a refusal is a finding about the
// inputs (the trace, the record, the kit), fixed there (note 56 §6).

import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { LESSON_WRONG_ANSWERS } from "../../game/src/core/constants.generated";
import { chartOf, compileItem, componentOf, placeIn, together, writtenInOf, type CState, type TemplateKit } from "../src/engine/compile";
import { contextCounts, MAX_GUESS } from "../src/engine/presentation";
import { atLesson, freshSize, within, type Draw } from "../src/engine/skillfree";
import { scriptOf } from "../src/engine/annotate";
import type { Catalog } from "../src/engine/session";
import type { Item } from "../src/engine/types";
import { KEPT_AT_COMMIT } from "../src/engine/session";
import { sentences } from "../src/engine/gates";
import { indexSource } from "./index_source";
import type { Ports, Reading, Sorted } from "../src/engine/bindings";
import type { BankProblem, Role, Translation } from "../src/engine/types";

const ROOT = resolve(new URL("..", import.meta.url).pathname, "..");
// a preview (decision "Compiled items are previewed by the game's renderer") compiles one family into a
// given file, --family <id> --out <items.json>, from the record in procedure/ (in pipeline.py preview's
// scratch copy, the family's own record); the pipeline stage passes neither
const [subject, ...flags] = process.argv.slice(2);
const flag = (name: string) => { const i = flags.indexOf(`--${name}`); return i < 0 ? undefined : resolve(flags[i + 1] ?? ""); };
const onlyFamily = flags.includes("--family") ? flags[flags.indexOf("--family") + 1] : undefined;
const outFile = flag("out");
if (!subject || (onlyFamily === undefined) !== (outFile === undefined)) {
  console.error("usage: compile_items.ts <subject> [--family <id> --out <items.json>]"); process.exit(2);
}
const PROC = join(ROOT, "content", subject, "procedure");
const OUT = join(ROOT, "interfaces", "src", subject);
const KIT = join(ROOT, "interfaces", "src", "kits", subject, "index.ts");
const refuse = (msg: string): never => { console.error(`compile_items ${subject}: ${msg}`); process.exit(1); };

const TR = join(PROC, "translation.json");
if (!existsSync(TR)) refuse("no translation record (procedure/translation.json): run the translate stages first (§7.18 rule 14)");
if (!existsSync(KIT)) refuse(`no template kit at ${KIT.slice(ROOT.length + 1)}: the subject's thread writes it (each published template's responses at a step, resolution of problem 38 §3)`);
const tr: Translation = JSON.parse(readFileSync(TR, "utf8"));
// a subject that publishes its ports reading (tools/translate.py PORTS_LAW, an ordered reading of note 104
// in tools/bindings.py LAWS) has stated how its ports picks are read: a ports law whose record entry does
// not yet carry pick.order is read under it, so items need not wait for the record to be rerun
{
  const laws = (tr.conventions?.laws ?? {}) as Record<string, { pick: { binds?: string; order?: string } }>;
  const published = existsSync(join(PROC, "tools", "bindings.py")) && existsSync(join(PROC, "tools", "translate.py")) && /^PORTS_LAW\s*=/m.test(readFileSync(join(PROC, "tools", "translate.py"), "utf8"));
  if (published) for (const l of Object.values(laws)) if (l.pick?.binds === "ports" && !l.pick.order) l.pick.order = "ordered";
}
const NAMES_PATH = join(PROC, "..", "names.json");
const NAMES: { families?: Record<string, { title?: string; goal?: string }>; types?: Record<string, string> } | undefined =
  existsSync(NAMES_PATH) ? JSON.parse(readFileSync(NAMES_PATH, "utf8")) : undefined;
// each family's declaration, from the skill definitions (content/<subject>/skills.json, procedure/definitions.py):
// the problem side never reads the sampled material (procedure/tasks.md). One step posed alone states each
// problem's goal as a value (its `posed` goal, `requested: null`); the kit's goal() gives its words (§7.18 rule 1)
const SKILLS = join(PROC, "..", "skills.json");
if (!existsSync(SKILLS)) refuse("no skill definitions (content/<subject>/skills.json): run the dag stage, which writes them");
const goal = new Map(Object.entries((JSON.parse(readFileSync(SKILLS, "utf8")) as { families: Record<string, { requested?: string | null; goal?: unknown }> }).families));
// The base B and each production's registered role, from productions.py through procedure/construct.py
const sig: { base: string[]; roles: Record<string, Role> } = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]).PRODUCTIONS; " +
  "print(json.dumps({'base': sorted(C.base_of(P)), 'roles': {k: p.get('role') for k, p in sorted(P.items()) if p.get('role')}}))",
  join(ROOT, "procedure"), PROC], { encoding: "utf8" }));
const base = sig.base;
// the acts on every legal binding (theory/69 §4 rule 1) need each step type's ports (productions.py
// `ports` through construct.port_table, note 69 §5), the sorts each shown value is in with their
// refinements (productions.py SORTS and REFINE; a value may be in two, as a Book I point made with facts
// is), and, for an ordered pick, the reading the subject publishes (note 104: grade 4's
// tools/translate.py PORTS_LAW, one of tools/bindings.py's LAWS)
const PY = (code: string, input?: unknown) => JSON.parse(execFileSync("python3", ["-c", code, join(ROOT, "procedure"), PROC], { encoding: "utf8", maxBuffer: 1 << 28, ...(input !== undefined ? { input: JSON.stringify(input) } : {}) }));
const PORTS: Record<string, Ports> = Object.fromEntries(Object.entries(PY(
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2]); t = C.port_table(P, require_all=False); " +
  "print(json.dumps({k: {'sigs': [[list(C.parse_token(x)) for x in sig] for sig in v['ports']], 'extras': v.get('extras')} for k, v in t['productions'].items()}, default=lambda x: sorted(x)))",
) as Record<string, Ports>));
// a supposition is no production, so port_table has no ports for it: they are its relation-chips', one
// signature per chip, from the record's published conventions (Book I's TRANSLATE.md §1, "The supposition")
const RELATIONS = tr.conventions?.relations;
if (RELATIONS && !PORTS.suppose) PORTS.suppose = PY(
  "import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; " +
  "print(json.dumps({'sigs': [[list(C.parse_token(x)) for x in sig] for sig in json.load(sys.stdin)], 'extras': None}, default=lambda x: sorted(x)))",
  Object.values(RELATIONS).map((r) => r.ports)) as Ports;
const sorts = new Map<string, Sorted>();
const sortAll = (vals: Iterable<string>) => {
  const need = [...new Set(vals)].filter((v) => !sorts.has(v));
  if (!need.length) return;
  const got = PY("import json,sys; sys.path.insert(0, sys.argv[1]); import construct as C; P = C.signature(sys.argv[2])\n" +
    "print(json.dumps([C.sorts_of(P, json.loads(v)) for v in json.load(sys.stdin)]))", need) as Sorted[];
  need.forEach((v, i) => sorts.set(v, got[i]));
};
// every value a problem's carriers can hold before any act: its givens, their parts and characters (a
// read component of a number is its digit), and every result of its traces with theirs; inside a
// supposition (note 51), the fact supposed, its figure and its argument's results too
const universe = (q: { givens: Record<string, unknown>; traces: BankProblem["traces"] }): string[] => {
  const out = new Set<string>();
  const rec = (v: unknown) => {
    out.add(JSON.stringify(v));
    if (Array.isArray(v)) v.forEach(rec);
    else if (v !== null && typeof v === "object" && (v as { points?: unknown }).points && typeof (v as { points?: unknown }).points === "object") {
      // a construction that makes several points: each point is a component (compile.ts componentOf)
      for (const k of Object.keys((v as { points: object }).points)) rec(componentOf(v, k));
      ((v as { facts?: unknown[] }).facts ?? []).forEach(rec);
    } else if (typeof v === "number" || typeof v === "string") for (const ch of String(v)) out.add(JSON.stringify(ch));
  };
  Object.values(q.givens).forEach(rec);
  const steps = (xs: BankProblem["traces"][number]["steps"]) => {
    for (const st of xs) {
      rec(st.result);
      if (st.kind !== "suppose") continue;
      rec(st.supposed);
      Object.values(st.figure ?? {}).forEach(rec);
      steps(st.expansion ?? []);
    }
  };
  for (const t of q.traces) steps(t.steps);
  return [...out];
};
const orderedLaw = Object.values(tr.conventions?.laws ?? {}).some((l) => l.pick.order === "ordered");
if (orderedLaw && !existsSync(join(PROC, "tools", "bindings.py"))) refuse("a pick law is ordered, but the subject publishes no reading (procedure/tools/bindings.py LAWS and translate.py PORTS_LAW; note 104)");
const READING: Reading | undefined = orderedLaw ? (([cap, repeaters, [repStar, repBounded], reach]) => ({ cap, repeaters, repStar, repBounded, reach }))(PY(
  "import json,sys; sys.path.insert(0, sys.argv[2] + '/tools'); import translate, bindings; print(json.dumps(bindings.LAWS[translate.PORTS_LAW]))") as [number | null, number | null, [boolean, boolean], "sort" | "all"]) : undefined;
// the subject's bounds table (theory/79 §2.2: grade 4's bounds.json, written by its record stage): per
// item, the drag-carried values it can show and each tabulated production's run on them
type Bounds = { pool: unknown[]; productions: Record<string, [unknown[], unknown][]>; not_tabulated?: string[] };
const BOUNDS: Record<string, Bounds> = existsSync(join(PROC, "bounds.json")) ? JSON.parse(readFileSync(join(PROC, "bounds.json"), "utf8")) : {};
const portOpts = (q: { givens: Record<string, unknown>; traces: BankProblem["traces"] }) => {
  sortAll(universe(q));
  return { ports: PORTS, sortOf: (v: string) => sorts.get(v), reading: READING };
};
// what an item's record carries for the module to compile it again at load: the ports of its step types,
// the sorts of every value it can show
const portRecord = (rules: string[], values: string[]) => {
  sortAll(values);
  return { ports: Object.fromEntries(rules.filter((r) => PORTS[r]).map((r) => [r, PORTS[r]])), sorts: Object.fromEntries(values.map((v) => [v, sorts.get(v) ?? []])) };
};
const kit: TemplateKit = (await import(pathToFileURL(KIT).href)).KIT;
if (!kit?.responses || !kit.givenCarrier || !kit.productCarrier) refuse(`${KIT.slice(ROOT.length + 1)} exports no KIT with responses(), givenCarrier() and productCarrier() (§7.18 rules 7-10)`);

// `needs`: the skills beyond the node's own prerequisites a problem needs (procedure/prereqs.py; P, locked,
// "Made for this skill"), absent where it needs none
type InstanceFile = { family: string; node?: string; whole?: boolean; seeds: { seed: number; givens: Record<string, unknown>; traces: BankProblem["traces"]; posed?: { requested?: string; goal?: unknown }; needs?: string[] }[] };
// The game poses each skill's own problems (procedure/solved/<node>.json, the problems stage; P "A skill's
// problems"), never a sampled one: one item per skill, its first problem the worked example and every other
// one posed. A subject whose skills have no problems yet compiles no items.
const SOLVED = join(PROC, "solved");
const solvedFiles: InstanceFile[] = existsSync(SOLVED) ? readdirSync(SOLVED).filter((n) => n.endsWith(".json")).sort().map((n) => JSON.parse(readFileSync(join(SOLVED, n), "utf8")) as InstanceFile) : [];
const solvedBy = new Map(solvedFiles.map((f) => [f.family, f]));
const instancesOf = (f: string): InstanceFile | undefined => solvedBy.get(f);
// the constant step types (theory/135 §3): every occurrence in the posed problems' stored worked solutions
// has one result. G4 reads them: on such a step the example's answer is the unit.
const constant: string[] = (() => {
  const seen = new Map<string, Set<string>>();
  const add = (traces: BankProblem["traces"]) => { for (const t of traces ?? []) for (const st of t.steps) { const r = seen.get(st.rule) ?? new Set<string>(); r.add(JSON.stringify(st.result)); seen.set(st.rule, r); } };
  for (const f of solvedFiles) for (const x of f.seeds) add(x.traces);
  return [...seen].filter(([, v]) => v.size === 1).map(([k]) => k).sort();
})();
const constantSet = new Set(constant);
// each instance is a problem of its own: the family's id and the seed
const seedId = (f: string, k: number) => `${f}@${k}`;
// one step posed alone is marked with the step it is; where its product sits is the record's (skills.json)
const anchorOf = (f: string) => (f.startsWith("step:") ? { written_anchor: f.slice(5) } : {});
// each skill's worked example (its first problem) stands for its item; the rest are its instances
// (a worked example that states its own goal, one step posed alone on its own figure, carries it as `posed`)
type Posed = { requested?: string; goal?: unknown };
const bank: (BankProblem & { node?: string; posed?: Posed })[] = solvedFiles.filter((f) => f.seeds.length)
  .map((f) => ({ id: seedId(f.family, f.seeds[0].seed), family: f.family, node: f.node, givens: f.seeds[0].givens, traces: f.seeds[0].traces, ...anchorOf(f.family), ...(f.seeds[0].posed ? { posed: f.seeds[0].posed } : {}) }) as BankProblem & { node?: string; posed?: Posed })
  .filter((q) => !onlyFamily || q.family === onlyFamily);
if (onlyFamily && !bank.length) refuse(`no problems of family ${onlyFamily}`);
// the worked example is shown at the lesson, so it needs nothing beyond the skill's own prerequisites; a step
// posed whole poses its whole domain together, so none of its problems can wait for other skills (theory/137)
for (const f of solvedFiles) {
  if (f.seeds[0]?.needs?.length) refuse(`${f.family}: the worked example (the first problem of solved/${f.node ?? f.family}.json) needs ${f.seeds[0].needs.join(", ")}, beyond the skill's own prerequisites; the problems stage puts one that needs none first`);
  if (f.whole && f.seeds.some((x) => x.needs?.length)) refuse(`${f.family}: a step posed whole has a problem with prerequisites of its own`);
}

// a chart family's products are placed by the subject's one placing function (theory/79 §1), the one
// its certify stage counts the chart with: procedure/tools/chart.py place_of(traces, keys) -> one
// {step id: (column, production, ordinal)} per trace of the instance, under the family's kind of keys,
// which the record writes (families[f].keys, theory/101 Rule K; "trace" where it writes none). Called here, at compile time, and stored with the item. The numbers
// written into the chart, on its given rows, are the steps of chart.py's SPLIT production, the ones its
// observe() counts as given_rows: the same module's definition, so the count and the rows agree.
const chartFamilies = new Set(Object.entries(tr.families ?? {}).filter(([, f]) => f.layout_id === "chart").map(([k]) => k));
const places: Record<string, Record<string, [number, string, number]>[]> = {};
const written: Record<string, string[][]> = {};
if (chartFamilies.size) {
  if (!existsSync(join(PROC, "tools", "chart.py"))) refuse(`families ${[...chartFamilies].join(", ")} are laid out on a chart, but procedure/tools/chart.py (place_of) is missing (theory/79 §1)`);
  const keysOf = (f: string) => ((tr.families?.[f] as { keys?: string } | undefined)?.keys ?? "trace");
  const traces = Object.fromEntries(bank.filter((q) => chartFamilies.has(q.family)).map((q) => [q.id, { keys: keysOf(q.family), ts: q.traces.map((t) => t.steps) }]));
  // the families' stored instances are placed by the same function
  for (const f of new Set(bank.map((q) => q.family).filter((f) => chartFamilies.has(f)))) {
    const inst = instancesOf(f);
    for (const x of inst?.seeds ?? []) traces[seedId(f, x.seed)] = { keys: keysOf(f), ts: x.traces.map((t) => t.steps) };
  }
  const got = JSON.parse(execFileSync("python3", ["-c",
    "import json,sys; sys.path.insert(0, sys.argv[1]); from chart import place_of, SPLIT; d = json.load(sys.stdin); " +
    "print(json.dumps({q: {'places': [{k: list(v) for k, v in p.items()} for p in place_of(x['ts'], x['keys'])], " +
    "'written': [[s['id'] for s in steps if s['rule'] == SPLIT] for steps in x['ts']]} for q, x in d.items()}))",
    join(PROC, "tools")], { encoding: "utf8", input: JSON.stringify(traces), maxBuffer: 1 << 28 })) as Record<string, { places: Record<string, [number, string, number]>[]; written: string[][] }>;
  for (const [q, v] of Object.entries(got)) { places[q] = v.places; written[q] = v.written; }
}

// every value the worked examples and their families' instances can show, sorted by the subject's SORTS in one
// call: one call per instance took most of a 5-minute compile
sortAll([...bank.flatMap((q) => universe(q)), ...[...new Set(bank.map((q) => q.family))].flatMap((f) => {
  const inst = instancesOf(f);
  return inst ? inst.seeds.flatMap((x) => universe(x)) : [];
})]);

// the probability that random input solves the item on its worked script (G14's number, g14GuessRate)
const guessOf = (cat: Catalog<CState>, item: Item<CState>): number => {
  let s = item.givens(0), g = 1;
  for (const st of scriptOf(item, 0)) { const sp = cat.spec(st.move.kind); const { m, a } = contextCounts(sp, s, st.move); if (m > 0) g *= a / m; s = sp.apply(s, st.move).state; }
  return g;
};
const refusals: string[] = [];
const items: Record<string, unknown> = {};
// per family: its stored instances, each compiled once here (a refusal is a finding about the instance's
// stored trace or the record, as for a worked example) and stored for the module to pose at load
type InstRec = { problem: BankProblem; prompt?: string; base: string[]; roles: Record<string, Role>; types: Record<string, unknown>; places?: Record<string, [number, string, number]>[]; written?: string[][]; ports: Record<string, Ports>; sorts: Record<string, Sorted> };
const instances: Record<string, { seeds: InstRec[]; budget_max: number }> = {};
const SAMPLE = 3; // instances compiled per family at build (the first seeds)
const compileInstances = (q: BankProblem, familyPrompt: string): number | undefined => {
  const f = q.family;
  if (instances[f]) return instances[f].budget_max;
  const inst = instancesOf(f);
  if (!inst) return undefined;
  let max = 0;
  const one = (id: string, givens: Record<string, unknown>, traces: BankProblem["traces"], posed?: { requested?: string; goal?: unknown }): InstRec | undefined => {
    const problem: BankProblem = { id, family: f, givens, traces };
    // a problem posed with its points renamed states its own goal (content/<subject>/procedure/tools/relabel.py)
    const own = posed ? posed.requested || (posed.goal !== undefined ? kit.goal?.(posed.goal) : undefined) : undefined;
    const prompt = own ?? familyPrompt;
    const place = places[id] ? (at: { trace: number; id: string }) => places[id][at.trace]?.[at.id] : undefined;
    const writtenIn = written[id] ? (at: { trace: number; id: string }) => written[id][at.trace]?.includes(at.id) ?? false : undefined;
    // the module compiles an instance when it is first posed; here only a sample of each family is
    // compiled, to find a family whose instances do not compile, and the rest are stored as their traces
    // give them (compiling all 9,608 of grade 4's took 10 minutes; the project lead 2026-12-01: no run past ~15)
    // every step's rule, a supposition's argument's included
    const rulesIn = (xs: BankProblem["traces"][number]["steps"]): string[] => xs.flatMap((s) => [s.rule, ...rulesIn(s.expansion ?? [])]);
    const rules = [...new Set(traces.flatMap((t) => rulesIn(t.steps)))].filter((r) => tr.types[r]).sort();
    max = Math.max(max, ...traces.map((t) => t.steps.length));
    let values = universe(problem);
    if (sampled++ < SAMPLE) {
      try { values = compileItem(problem, tr, kit, { prompt, base: new Set(base), roles: sig.roles, place, writtenIn, ...portOpts(problem) }).values; }
      catch (e) { refusals.push(`instance ${id} of ${q.id}: ${(e as Error).message}`); return undefined; }
    }
    return { problem, ...(own ? { prompt } : {}), base: base.filter((b) => rules.includes(b)), roles: Object.fromEntries(rules.filter((r) => sig.roles[r]).map((r) => [r, sig.roles[r]])),
      types: Object.fromEntries(rules.map((r) => [r, tr.types[r]])), ...(places[id] ? { places: places[id], written: written[id] } : {}), ...portRecord(rules, values) };
  };
  let sampled = 0;
  const seeds = inst.seeds.map((x) => one(seedId(f, x.seed), x.givens, x.traces, x.posed)).filter((x): x is InstRec => !!x);
  instances[f] = { seeds, budget_max: max };
  return max;
};
// a family the record refuses (no feasible joint build, §7.18 rule 11; the resolution of problem 38's
// "reportable obstruction") is not built: its problems are listed with the record's reason, not compiled
const notBuilt: { problem: string; family: string; reason: string }[] = [];
for (const q of bank) {
  const refusedBy = (tr.families?.[q.family] as { refused?: unknown } | undefined)?.refused;
  if (refusedBy !== undefined) { notBuilt.push({ problem: q.id, family: q.family, reason: typeof refusedBy === "string" ? refusedBy : JSON.stringify(refusedBy) }); continue; }
  const fam = { ...goal.get(q.family), ...q.posed };
  // the family's declared goal, or the worked example's own, verbatim: rewording it would be text with no
  // source; a goal stated as a value reads as the kit's sentence for it
  const req = fam.requested || (fam.goal !== undefined ? kit.goal?.(fam.goal) : undefined);
  if (!req) { refusals.push(`${q.id}: family ${q.family} declares no requested result, and no goal the kit's goal() phrases, in skills.json (§7.18 rule 1)`); continue; }
  // the player-facing goal sentence where the subject names its families (content/<subject>/names.json):
  // a family's own goal, or a one-step family's step name
  const cap = (x: string) => x.charAt(0).toUpperCase() + x.slice(1);
  const prompt = NAMES?.families?.[q.family]?.goal
    ?? (q.family.startsWith("step:") && NAMES?.types?.[q.family.slice(5)] ? `${cap(NAMES.types[q.family.slice(5)])}.` : req);
  let c;
  const place = places[q.id] ? (at: { trace: number; id: string }) => places[q.id][at.trace]?.[at.id] : undefined;
  const writtenIn = written[q.id] ? (at: { trace: number; id: string }) => written[q.id][at.trace]?.includes(at.id) ?? false : undefined;
  try { c = compileItem(q, tr, kit, { prompt, base: new Set(base), roles: sig.roles, place, writtenIn, ...portOpts(q) }); } catch (e) { refusals.push((e as Error).message); continue; }
  // an item a player without the skill passes too often is posed as n of its family's problems side by side
  // (engine/compile.ts together; theory/136). The skill-free player mixes, per member, random play (G14),
  // an answer chosen without the skill (copying the worked example, the commonest answer, any fixed answer)
  // and recall of a problem met before; the game draws each member's answer class uniformly from those it can
  // still pose (game/src/core/problems.ts scoredSeeds), so a fresh group of n is passed skill-free with at
  // most freshWorst(draw, n), and n is the fewest that brings it to MAX_GUESS (engine/skillfree.ts). The
  // members compiled here are the worked example's group: the worked example, then one problem of each next
  // class in turn. Where no group of the family's distinct problems meets the bound (a class too small, or
  // one answer right on every class), random play alone sizes it and G4 reports the rest.
  let members: BankProblem[] | undefined;
  let draw: Draw | undefined;
  let memberSeeds: number[] | undefined;
  {
    const g = guessOf(c.catalog, c.item);
    const inst = instancesOf(q.family);
    // the item poses every stored problem of its family but its own (index_source.ts othersOf), at seeds 1..
    const others = inst?.seeds.filter((x) => JSON.stringify(x.givens) !== JSON.stringify(q.givens)) ?? [];
    if (others.length) {
      const asProblem = (x: (typeof others)[number]) => ({ id: seedId(q.family, x.seed), family: q.family, givens: x.givens, traces: x.traces }) as BankProblem;
      const pool = [q, ...others.map(asProblem)];
      // a problem's answers: each stored solution's results on the steps that are not constant (theory/135)
      const vec = (t: BankProblem["traces"][number]) => JSON.stringify(t.steps.filter((st) => !constantSet.has(st.rule)).map((st) => st.result));
      const vectors: string[] = [], classKeys: string[] = [];
      const id = (xs: string[], k: string) => { const i = xs.indexOf(k); return i >= 0 ? i : xs.push(k) - 1; };
      const classes = pool.map((p) => id(classKeys, vec(p.traces[0])));
      const accepts: number[][] = classKeys.map(() => []);
      pool.forEach((p, k) => { for (const t of p.traces) { const a = id(vectors, vec(t)); if (!accepts[classes[k]].includes(a)) accepts[classes[k]].push(a); } });
      // an answer sheet is no skill-free strategy where every step is constant (the answer is the unit,
      // theory/135) or a construction is copied (copying the construction is doing it, G4)
      const steps = pool.flatMap((p) => p.traces.flatMap((t) => t.steps));
      const sheet = !steps.some((st) => base.includes(st.rule)) && steps.some((st) => !constantSet.has(st.rule));
      // a step with a declared finite domain is posed whole, every stored problem together (theory/137)
      // a problem with prerequisites of its own is drawn only once they are learned (engine/skillfree.ts posable)
      const needs = Object.fromEntries([undefined, ...others.map((x) => x.needs)].flatMap((x, k) => (x?.length ? [[k, x]] : [])));
      draw = { classes, accepts: accepts.map((a) => a.sort((x, y) => x - y)), g1: g, sheet, ...(inst?.whole ? { whole: true } : {}), ...(Object.keys(needs).length ? { needs } : {}) };
      // the worked example's group is posed at the lesson, so it is sized on the problems posable there and
      // drawn from them
      const open = atLesson(draw);
      const distinct = new Set(pool.filter((_, k) => open(k)).map((p) => JSON.stringify(p.givens))).size;
      let n = freshSize(within(draw, open), MAX_GUESS) ?? (g > MAX_GUESS ? Math.ceil(Math.log(MAX_GUESS) / Math.log(g)) : 1);
      const chart = chartFamilies.has(q.family);
      if (n >= 2 && distinct >= 2) {
        // the worked example's group: the worked example, then the first unused problem of each next class
        const order: number[] = [0], ks = [...new Set(classes.filter((_, k) => open(k)))];
        for (let i = 1; order.length < Math.min(n, pool.filter((_, k) => open(k)).length); i++) {
          const c = ks[(ks.indexOf(classes[0]) + i) % ks.length];
          const k = classes.findIndex((x, j) => x === c && open(j) && !order.includes(j));
          if (k >= 0) order.push(k);
        }
        n = order.length;
        memberSeeds = order;
        members = order.map((k) => pool[k]);
        const T = together(members, kit);
        const ids = members.map((p) => p.id), fam = tr.families![q.family]!;
        const trG = chart ? { ...tr, families: { ...tr.families, [q.family]: { ...fam, chart: chartOf(fam.chart!, n) } } } : tr;
        const onChart = chart ? { place: placeIn(ids, (id) => places[id]), writtenIn: writtenInOf(ids, (id) => written[id]) } : {};
        try { c = compileItem(T.problem, trG, T.kit, { prompt, base: new Set(base), roles: sig.roles, ...onChart, ...portOpts(T.problem) }); }
        catch (e) { refusals.push(`${q.id} posed ${n} together: ${(e as Error).message}`); continue; }
      }
    }
  }
  const instanceMax = compileInstances(q, prompt);
  const rules = [...new Set(c.methods.flatMap((m) => m.steps.map((s) => s.rule)))].sort();
  const lang = (sp: string, rule: string) => {
    const spec = c.catalog.spec(rule);
    const st = c.methods.flatMap((m) => m.steps).find((s) => s.sig === sp)!;
    return spec.counts!(c.item.givens(0), { kind: rule, args: [st.key!, st.result] });
  };
  items[q.node ?? q.id] = {
    problem: q,
    // the problems posed side by side (the first is q), where the item is posed as several (G14)
    ...(members ? { together: members, together_seeds: memberSeeds } : {}),
    // how the game draws the family's stored problems for a scored posing, and what a player without the
    // skill passes on them (engine/skillfree.ts; theory/136)
    ...(draw ? { draw } : {}),
    family: q.family,
    layout_id: tr.families![q.family]!.layout_id!, // compileItem refuses a family without one
    // a chart family's chart, rows and tray, and where its traces' steps sit (theory/79 §2)
    ...(chartFamilies.has(q.family) ? { chart: tr.families![q.family]!.chart, rows: tr.families![q.family]!.rows, tray: tr.families![q.family]!.tray, places: places[q.id], written: written[q.id] } : {}),
    carriers: tr.conventions!.carriers!,
    prompt,
    prompt_sentences: sentences(prompt),
    base: base.filter((b) => rules.includes(b)),
    roles: Object.fromEntries(rules.filter((r) => sig.roles[r]).map((r) => [r, sig.roles[r]])),
    types: Object.fromEntries(rules.map((r) => [r, tr.types[r]])),
    budget: c.item.budget,
    // the largest budget over the family's stored instances, where it has them (each instance's budget
    // is its own methods' length; the item posed at a seed runs that one)
    ...(instanceMax !== undefined ? { budget_max: Math.max(c.item.budget, instanceMax) } : {}),
    goal_leaves: c.item.goalLeaves,
    // what the session enforces (interfaces/src/engine/session.ts; decision 2026-12-01 "Items are
    // playgrounds, not replays of one stored method"): no move is refused and nothing caps the kept moves
    // (kept is the intended solution's length; kept_at_commit lists no mode); Done is offered again only
    // after an act (done_after_act, theory/110 rule 6); undo is unbounded, so none is published; a lesson
    // fails at its LESSON_WRONG_ANSWERS-th wrong practice instance, each answered once (theory/127)
    cap: { kept: c.item.budget, kept_at_commit: Object.fromEntries(Object.entries(KEPT_AT_COMMIT).filter(([, v]) => v)), done_after_act: true, wrong_submissions: LESSON_WRONG_ANSWERS },
    // no mode shows a line after a move: the end state is judged at Done
    feedback: { lesson: null, test: null },
    methods: c.methods.map((m) => ({
      method: m.method,
      steps: m.steps.map((s) => {
        const t = tr.types[s.rule];
        const { m: size, a } = lang(s.sig, s.rule);
        return { sig: s.sig, key: s.key, rule: s.rule, kind: s.kind, path: s.path, ...(s.scope ? { scope: s.scope } : {}), inputs: s.inputs, deps: s.deps, after: s.after, result: s.result, ...(s.pick ? { pick: s.pick } : {}),
          options: s.options?.length ?? null, mode: t.mode, template: t.template, responses: size, accepted: a, reason: s.reason };
      }),
    })),
    // each directed step's key (its compiled step, the guided walk's commit site), so the walk is priced per step
    script: c.item.script.map((x) => ({ key: x.step ?? String(x.move.args[0]), goal: x.goal, direction: x.direction })),
    // the ports of its step types and the sorts of the values it can show (theory/69 §4 rule 1), and its
    // bounds table where the subject writes one (theory/79 §2.2)
    ...portRecord(rules, c.values),
    ...(BOUNDS[q.id] ? { bounds: BOUNDS[q.id] } : {}),
  };
}
// the instrument the renderer draws (src/render/ItemView.tsx): each used template's pick and drop law,
// each number-board type's detents (its certified results R_T, note 78 rule 5, within the record's
// board positions), each field's parse and the chart's place labels (note 79 §3), all from the record
// (§7.18 rule 6; note 69 §5)
const conv = (tr.conventions ?? {}) as { laws?: Record<string, unknown>; canvas?: { board_positions?: [number, number] }; field_templates?: Record<string, { parse?: string; places?: string[] }> };
const results = ((tr as unknown as { results?: Record<string, [number, number][]> }).results ?? {});
const usedTypes = new Map<string, string>(); // step type -> template, over every compiled item
for (const it of Object.values(items) as { types: Record<string, { template: string }> }[]) for (const [r, t] of Object.entries(it.types)) usedTypes.set(r, t.template);
const used = [...new Set(usedTypes.values())].sort();
for (const t of used) if (!conv.laws?.[t]) refusals.push(`template ${t} has no pick and drop law in the translation record (conventions.laws; note 69 §5)`);
const boards: Record<string, number[]> = {};
const [lo, hi] = conv.canvas?.board_positions ?? [NaN, NaN];
if (used.some((t) => (conv.laws?.[t] as { drop?: { among?: string } } | undefined)?.drop?.among === "board") && !conv.canvas?.board_positions) refusals.push("the number board is used but the record declares no conventions.canvas.board_positions (note 78 rule 5)");
for (const [r, t] of [...usedTypes].sort()) {
  if ((conv.laws?.[t] as { drop?: { among?: string } } | undefined)?.drop?.among !== "board") continue;
  if (!results[r]) { refusals.push(`number-board type ${r} has no certified results R_T in the record (results; note 78 rule 5)`); continue; }
  const vals = results[r].flatMap(([a, b]) => Array.from({ length: b - a + 1 }, (_, i) => a + i));
  if (!(vals.every((v) => v >= lo && v <= hi))) refusals.push(`number-board type ${r} has results outside the record's board positions ${lo}-${hi} (conventions.canvas.board_positions; note 78 rule 5)`);
  boards[r] = vals;
}
for (const t of used) if ((conv.laws?.[t] as { drop?: unknown } | undefined)?.drop === null && !conv.field_templates?.[t]?.parse)
  refusals.push(`field template ${t} has no parse in the translation record (conventions.field_templates)`);
// the tiles a field is built from beyond the digits (the project lead 2026-12-01: no text input): the signs, words and
// marks the subject's stored results for that template are written with. A sign between spaces is one tile
// with its spaces, as the field's language writes it (an equation string)
const tilesFor = (t: string): string[] => {
  const parse = conv.field_templates![t].parse!;
  const out = new Set<string>();
  for (const q of bank) for (const tc of q.traces) for (const st of tc.steps) {
    if (tr.types[st.rule]?.template !== t) continue;
    const text = typeof st.result === "string" && /string$/.test(parse) ? st.result : JSON.stringify(st.result);
    for (const m of text.matchAll(/ [^\sA-Za-z0-9] |[A-Za-z?]+|[^\sA-Za-z0-9]| /g)) out.add(m[0]);
  }
  return [...out].sort();
};
const fields = Object.fromEntries(used.filter((t) => conv.field_templates?.[t]?.parse).map((t) => [t, { parse: conv.field_templates![t].parse!, tiles: tilesFor(t) }]));
// the chart's place labels belong to the declared chart template (note 79 §3): the chart-field's
const placeLabels = conv.field_templates?.["chart-field"]?.places;
if (chartFamilies.size && Object.values(items).some((it) => (it as { layout_id: string }).layout_id === "chart") && !placeLabels?.length)
  refusals.push("a family is laid out on the chart, but the record declares no place labels for it (conventions.field_templates[\"chart-field\"].places, lowest place first; note 79 §3)");
// a template drawn as one row or board per step type (a vocabulary, a number board) is drawn whole for
// the item, so where an item draws two or more of its step types together each is captioned with the
// kit's words for it (TemplateKit.typeName; tool review 4, C2); an item that needs a caption the kit
// does not give is refused
const names: Record<string, string> = {};
for (const [id, it] of Object.entries(items) as [string, { types: Record<string, { template: string }> }][]) {
  const byT = new Map<string, string[]>();
  for (const [r, t] of Object.entries(it.types)) {
    const law = conv.laws?.[t.template] as { pick?: { binds?: string }; drop?: { among?: string } | null } | undefined, among = law?.drop?.among;
    // a field whose pick binds ports is drawn per step type where two or more share it (theory/69 §4)
    if (among === "board" || among === "vocabulary" || (law?.drop === null && law.pick?.binds === "ports")) byT.set(t.template, [...(byT.get(t.template) ?? []), r]);
  }
  for (const [t, rs] of byT) if (rs.length > 1) for (const r of rs) {
    const n = kit.typeName?.(r);
    if (n) names[r] = n; else refusals.push(`${id}: draws ${rs.length} step types on ${t} together, and the kit gives no words for ${r} (TemplateKit.typeName; tool review 4, C2)`);
  }
}
const instrument = { laws: Object.fromEntries(used.map((t) => [t, conv.laws?.[t]])), boards, fields, ...(placeLabels ? { places: placeLabels } : {}), ...(Object.keys(names).length ? { names } : {}), ...(READING ? { reading: READING } : {}) };

// a refused problem is left out and listed; the items that compiled are written (the project lead 2026-12-01: output
// now, with what exists). Nothing is written only when no item compiled.
if (refusals.length) {
  // a refusal names its problem first ("<id>: ...", "instance <id> of <id>: ..."); one problem can have several (tool review 5, I5-3)
  const named = new Set(refusals.map((r) => /^(?:instance \S+ of )?([^\s:/]+)/.exec(r)?.[1]).filter((x): x is string => !!x && bank.some((q) => q.id === x)));
  console.error(`compile_items ${subject}: ${refusals.length} refusals, naming ${named.size} of ${bank.length} problems; those are left out. Fix the inputs (note 56 §6):`);
  for (const r of refusals) console.error(`  - ${r}`);
  if (!Object.keys(items).length) { console.error(`compile_items ${subject}: no item compiled; nothing written`); process.exit(1); }
}

mkdirSync(outFile ? join(outFile, "..") : OUT, { recursive: true });
// one item per line: compact, and a change to one item is a one-line diff
writeFileSync(outFile ?? join(OUT, "items.json"), `{"schema": "compiled-items/1", "subject": ${JSON.stringify(subject)}, "instrument": ${JSON.stringify(instrument)}, "constant": ${JSON.stringify(constant)}, "refused": ${JSON.stringify(notBuilt)}, "not_compiled": ${JSON.stringify(refusals)}, "items": {\n${Object.entries(items).map(([k, v]) => `${JSON.stringify(k)}: ${JSON.stringify(v)}`).join(",\n")}\n}}\n`);
if (outFile) { console.log(`compile_items ${subject}: ${Object.keys(items).length} items of ${onlyFamily} compiled into ${outFile}${notBuilt.length ? `; ${notBuilt.length} not built, refused by the record` : ""}`); process.exit(0); }
// what a family's instances share (the record's rows, the ports, every value's sorts) is stored once per
// family, and each instance keeps only its problem and layout: storing them per instance made 9,608 grade 4
// instances 72 MB
const shareOf = (v: (typeof instances)[string]) => {
  const all = v.seeds;
  const shared = { base: [...new Set(all.flatMap((x) => x.base))].sort(), roles: Object.assign({}, ...all.map((x) => x.roles)), types: Object.assign({}, ...all.map((x) => x.types)),
    ports: Object.assign({}, ...all.map((x) => x.ports)), sorts: Object.assign({}, ...all.map((x) => x.sorts)) };
  const own = (x: InstRec) => ({ id: x.problem.id, ...(x.prompt ? { prompt: x.prompt } : {}), ...(x.places ? { places: x.places, written: x.written } : {}) });
  return { shared, seeds: v.seeds.map(own), budget_max: v.budget_max };
};
writeFileSync(join(OUT, "instances.json"), `{\n${Object.entries(instances).sort(([a], [b]) => a.localeCompare(b)).map(([k, v]) => `${JSON.stringify(k)}: ${JSON.stringify(shareOf(v))}`).join(",\n")}\n}\n`);
writeFileSync(join(OUT, "index.ts"), indexSource(subject));

console.log(`compile_items ${subject}: ${Object.keys(items).length} items compiled into interfaces/src/${subject}/${notBuilt.length ? `; ${notBuilt.length} problems not built, their families refused by the record: ${[...new Set(notBuilt.map((r) => r.family))].join(", ")}` : ""}`);
