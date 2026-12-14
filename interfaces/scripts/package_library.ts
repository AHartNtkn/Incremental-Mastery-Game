// The `interfaces` stage of a subject's pipeline: each skill's problems posed on its library component (note 170;
// P, "A skill's problems" and step 5; interfaces/README.md).
//
//   node --import tsx <repo>/interfaces/scripts/package_library.ts <subject>
//   (the subject's pipeline runs it as `npm run package-library -- <subject>`)
//
// Reads content/<subject>/procedure/solved/ (each skill's problems with their worked solutions, made by the
// problems stage), content/<subject>/skills.json (each skill's own steps) and the component library
// (src/library). Writes interfaces/src/<subject>/items.json (schema skill-items/2).
//
// For each problem of each skill that has a component, it replays the first worked solution on the component,
// one drop per step (a step a component does in several drops, framework.ts `part`, is not replayed yet: such a
// problem is listed as not replayable): from the component's start on the problem's givens,
// the drop (among `allMoves`) whose one new record is the step's rule on the step's values, giving the step's
// result. A drop into a contained component may first need the call that starts it. The replay is the worked
// example's script. A problem the component can't replay, or whose end state isn't the worked answer, is
// listed and left out.
//
// The script has one entry per worked step, in order: the drops it takes (none for a base step the component
// carries out without one), and a last entry for the drop that states the answer where the steps don't.
//
// Whether a step is the player's or the base's is decided step by step, from its values (P, "Where the graph
// starts"): a worked step tagged `base` is carried out by the component, so it may take no drop and no drop may
// offer another result; an untagged step of the skill's own rules is the player's.
//
// Random play on a problem (engine/skillfree.ts `g`): at each of the player's own steps, the drops that apply
// that rule to those same values are the step's options, and a player without the skill picks one of them;
// g is the product of 1/options. An own step with one option is one the component works out itself, which
// note 163 test 2 rules out, and is listed. The answer classes are the problems' results on the skill's own
// steps, and an answer sheet is always a strategy, since those results are all a player supplies. A posing is one problem (skillfree.ts posingRate); a skill whose posing a player without it passes
// more than MAX_GUESS of the time is listed.
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { MAX_GUESS } from "../../game/src/core/constants.generated";
import { atLesson, posingRate, type Draw } from "../src/engine/skillfree";
import { allMoves, records, type AnyDef, type ComponentState, type StepRecord } from "../src/library/framework";
import { LIBRARY } from "../src/library/index";

const ROOT = resolve(new URL("..", import.meta.url).pathname, "..");
const [subject] = process.argv.slice(2);
if (!subject) { console.error("usage: package_library.ts <subject>"); process.exit(2); }
const PROC = join(ROOT, "content", subject, "procedure");
const lib = LIBRARY[subject] ?? {};
const find = (skill: string): AnyDef | undefined => lib[skill];
const canon = (v: unknown) => JSON.stringify(v);

type Step = { id: string; rule: string; inputs: string[]; result: unknown; reason?: string; base?: string | null };
type Trace = { method: string; answer: string | string[]; steps: Step[] };
type Solved = { node: string; seeds: { seed: number; givens: Record<string, unknown>; traces: Trace[]; needs?: string[]; why?: string }[]; uncovered?: string[]; short?: number };
const skills = (JSON.parse(readFileSync(join(ROOT, "content", subject, "skills.json"), "utf8")) as { skills: Record<string, { own_steps?: string[] }> }).skills;
const SOLVED = join(PROC, "solved");
const solved: Solved[] = existsSync(SOLVED) ? readdirSync(SOLVED).filter((n) => n.endsWith(".json")).sort().map((n) => JSON.parse(readFileSync(join(SOLVED, n), "utf8")) as Solved) : [];

/** A step's input or answer reference, as its value: a given, an earlier step's result or a part of it, a place. */
function value(ref: string, givens: Record<string, unknown>, done: Map<string, unknown>): unknown {
  const m = /^(given|step|place):([^#]+)(?:#(\d+))?$/.exec(ref);
  if (!m) throw new Error(`unreadable reference ${ref}`);
  if (m[1] === "place") return Number(m[2]);
  const v = m[1] === "given" ? givens[m[2]] : done.get(m[2]);
  return m[3] === undefined ? v : (v as unknown[])[Number(m[3])];
}

const ownRecords = (s: ComponentState) => records(s).filter((p) => p.record.kind === "own").map((p) => p.record as Extract<StepRecord, { kind: "own" }>);
/** The one own record a drop added, if it added exactly one. */
function added(before: ComponentState, after: ComponentState) {
  const a = ownRecords(before), b = ownRecords(after);
  return b.length === a.length + 1 ? b[b.length - 1] : undefined;
}
const sameAct = (r: { rule: string; inputs: unknown[] }, rule: string, inputs: unknown[]) => r.rule === rule && canon(r.inputs) === canon(inputs);

type Replay = { ok: true; script: number[][]; g: number; ownResults: unknown[]; one: string[]; chosen: string[] } | { ok: false; why: string };

/** Replay a worked solution on a component: per step, the drops taken (a call first where needed, then the step). */
function replay(def: AnyDef, givens: Record<string, unknown>, tr: Trace, own: Set<string>): Replay {
  let s = def.start(givens);
  const done = new Map<string, unknown>();
  const script: number[][] = [];
  let g = 1;
  const ownResults: unknown[] = [];
  const one = new Set<string>(), chosen = new Set<string>();
  for (const st of tr.steps) {
    const inputs = st.inputs.map((i) => value(i, givens, done));
    const want = (x: ComponentState, from: ComponentState) => { const r = added(from, x); return !!r && sameAct(r, st.rule, inputs) && canon(r.result) === canon(st.result); };
    let path: number[] | undefined, next: ComponentState | undefined, at = s;
    const ms = allMoves(def, s, find);
    const i = ms.findIndex((x) => want(x, s));
    if (i >= 0) { path = [i]; next = ms[i]; }
    else {
      // a call first: a drop that adds a call record and no own record, then the step inside it
      for (const [j, c] of ms.entries()) {
        if (records(c).length !== records(s).length + 1 || records(c).at(-1)!.record.kind !== "call") continue;
        const ms2 = allMoves(def, c, find);
        const k = ms2.findIndex((x) => want(x, c));
        if (k >= 0) { path = [j, k]; next = ms2[k]; at = c; break; }
      }
    }
    if (!path || !next) {
      if (st.base) { script.push([]); done.set(st.id, st.result); continue; } // a base step the component carries out without a drop
      return { ok: false, why: `no drop does step ${st.id} (${st.rule} on ${canon(inputs)} giving ${canon(st.result)})` };
    }
    // the step's options: the drops from the same state that apply the rule to the same values
    const opts = new Set(allMoves(def, at, find).map((x) => added(at, x)).filter((r) => r && sameAct(r, st.rule, inputs)).map((r) => canon(r!.result)));
    if (st.base) {
      // a base step on these values: the component works out its result, so no drop may offer another
      if (opts.size > 1) chosen.add(st.rule);
    } else if (own.has(st.rule)) {
      g *= 1 / opts.size;
      if (opts.size === 1) one.add(st.rule);
      ownResults.push(st.result);
    }
    script.push(path);
    done.set(st.id, st.result);
    s = next;
  }
  const answer = Array.isArray(tr.answer) ? tr.answer.map((a) => value(a, givens, done)) : value(tr.answer, givens, done);
  // A worked solution names its answer without a step that states it; the replay ends with the drop that does
  // (ans.state on the answer), unless the last step already left the answer stated.
  if (canon(def.result(s)) !== canon(answer)) {
    const ms = allMoves(def, s, find);
    const i = ms.findIndex((x) => { const r = added(s, x); return !!r && r.rule === "ans.state" && canon(r.result) === canon(answer); });
    if (i >= 0) { script.push([i]); s = ms[i]; } // one entry past the steps: the answer stated
  }
  if (canon(def.result(s)) !== canon(answer)) return { ok: false, why: `the replay ends with ${canon(def.result(s))}, not the worked answer ${canon(answer)}` };
  return { ok: true, script, g, ownResults, one: [...one], chosen: [...chosen] };
}

const items: Record<string, unknown> = {};
const findings: string[] = [];
const report: Record<string, { problems: number; guess: number; met: boolean }> = {};
const rules = new Set<string>();
for (const f of solved) {
  const def = find(f.node);
  if (!def) { findings.push(`${f.node}: no component in the library`); continue; }
  const own = new Set(skills[f.node]?.own_steps ?? []);
  const kept: { seed: Solved["seeds"][number]; r: Extract<Replay, { ok: true }> }[] = [];
  for (const x of f.seeds) {
    const r = replay(def, x.givens, x.traces[0], own);
    if (!r.ok) { findings.push(`${f.node}: problem ${x.seed} ${canon(x.givens)} can't be done on its component: ${r.why}`); continue; }
    for (const rule of r.one) findings.push(`${f.node}: on problem ${x.seed} ${canon(x.givens)} the component works out its own step ${rule} itself, leaving the player nothing to get wrong (note 163 test 2)`);
    for (const rule of r.chosen) findings.push(`${f.node}: on problem ${x.seed} ${canon(x.givens)} the step ${rule} is base on its values, yet the component offers the player a choice of its result (note 169 §2)`);
    if (!r.ownResults.length) findings.push(`${f.node}: problem ${x.seed} ${canon(x.givens)} has no step of the player's: every step is base on its values`);
    kept.push({ seed: x, r });
  }
  if (!kept.length) continue;
  const keys: string[] = [];
  const classes = kept.map(({ r }) => { const k = canon(r.ownResults); const i = keys.indexOf(k); return i >= 0 ? i : keys.push(k) - 1; });
  const needs = Object.fromEntries(kept.flatMap(({ seed }, k) => (seed.needs?.length ? [[k, seed.needs]] : [])));
  const draw: Draw = { classes, accepts: keys.map((_, c) => [c]), g: kept.map(({ r }) => r.g), sheet: true, ...(Object.keys(needs).length ? { needs } : {}) };
  const guess = Math.max(posingRate(draw, atLesson(draw)), posingRate(draw, () => true));
  if (guess > MAX_GUESS) findings.push(`${f.node}: a player without the skill passes a posing ${guess.toPrecision(3)} of the time, above ${MAX_GUESS}`);
  for (const { seed } of kept) for (const st of seed.traces[0].steps) rules.add(st.rule);
  items[f.node] = {
    node: f.node, component: f.node, prompt: "",
    problems: kept.map(({ seed }) => ({ givens: seed.givens, steps: seed.traces[0].steps, answer: seed.traces[0].answer, ...(seed.needs?.length ? { needs: seed.needs } : {}) })),
    scripts: kept.map(({ r }) => r.script),
    draw,
  };
  report[f.node] = { problems: kept.length, guess, met: guess <= MAX_GUESS };
}
for (const id of Object.keys(skills)) if (!solved.some((f) => f.node === id)) findings.push(`${id}: no problems`);
// every step is one drag on a component (note 169), so each rule's component is the drag
const components = Object.fromEntries([...rules].sort().map((r) => [r, { template: "drag" }]));
mkdirSync(join(ROOT, "interfaces", "src", subject), { recursive: true });
writeFileSync(join(ROOT, "interfaces", "src", subject, "items.json"),
  JSON.stringify({ schema: "skill-items/2", subject, components, items, findings, report }, null, 1) + "\n");
const posed = Object.keys(items).length;
console.log(`${subject}: ${posed} skills posed on their components; ${findings.length} findings`);
for (const x of findings.filter((x) => !x.endsWith(": no problems"))) console.log(`  ${x}`);
