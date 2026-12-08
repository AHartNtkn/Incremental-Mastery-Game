// The `interfaces` stage of a subject's pipeline: each skill's problems made into the items the game poses
// (P, "A skill's problems" and step 5; interfaces/README.md, "Components work on any values").
//
//   node --import tsx <repo>/interfaces/scripts/package_items.ts <subject>
//   (procedure/pipeline.py runs it from content/<subject>/procedure)
//
// Reads, and nothing else:
//   content/<subject>/procedure/solved/<node>.json   each skill's problems, made for it by the problems stage
//                                                    (never a collected problem), each with its worked solution;
//   content/<subject>/procedure/translation_types.json  each step type's component (the types stage): the
//                                                    template guessing beats least, and the instrument's laws;
//   content/<subject>/names.json                     the player-facing words for each step type;
//   content/<subject>/number_words.json              numbers its pages may write as words, where there are any;
//   content/<subject>/procedure/productions.py       which step types have a finite domain (`domain`).
//
// Writes interfaces/src/<subject>/items.json (schema skill-items/1) and interfaces/src/<subject>/index.ts, the
// game's module, which makes every item from items.json with engine/skill.ts.
//
// Per skill it computes, and never takes from a stored solution:
//   - the draw (engine/skillfree.ts): each problem's answer class, and g, what one problem passes to random
//     play: every act it asks guessed at its component's rate (the types stage's g), or, for a step whose skill
//     is choosing what to use, the share of picks of the page's values that are the asked ones;
//   - whether a player without the skill passes a posing, which is one problem, at most MAX_GUESS of the time
//     (design.md, "How rarely guessing can pass"; engine/skillfree.ts posingRate).
// A skill whose problems don't meet that bound, or that has no problems, is listed, not hidden: the fix is in
// the problems (P, "The problem writer is free").

import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync, writeFileSync, mkdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { MAX_GUESS } from "../../game/src/core/constants.generated";
import { atLesson, posingRate, type Draw } from "../src/engine/skillfree";
import { answersOf, type Component, type SkillProblem, type SkillRecord } from "../src/engine/skill";
import type { TraceStep } from "../src/engine/types";
import { indexSource } from "./index_source";

const ROOT = resolve(new URL("..", import.meta.url).pathname, "..");
// `--only <node> --out <dir>`: one skill's item alone, written to <dir> (for looking at one problem as it is made,
// with scripts/preview.ts), never to the game's module
const [subject, ...rest] = process.argv.slice(2);
const flag = (f: string) => { const i = rest.indexOf(f); return i >= 0 ? rest[i + 1] : undefined; };
const ONLY = flag("--only");
if (!subject || (ONLY === undefined) !== (flag("--out") === undefined)) { console.error("usage: package_items.ts <subject> [--only <node> --out <dir>]"); process.exit(2); }
const PROC = join(ROOT, "content", subject, "procedure");
const OUT = flag("--out") ? resolve(flag("--out")!) : join(ROOT, "interfaces", "src", subject);
const refuse = (msg: string): never => { console.error(`package_items ${subject}: ${msg}`); process.exit(1); };
const canon = (v: unknown) => JSON.stringify(v);

const TYPES = join(PROC, "translation_types.json");
if (!existsSync(TYPES)) refuse("no components (procedure/translation_types.json): run the types stage first");
type TypeRow = { template: string | null; g?: number; options?: unknown[] };
type Law = { pick: { binds: string; order?: string; state: string }; drop: null | { on: string; among: string } };
const types = JSON.parse(readFileSync(TYPES, "utf8")) as { conventions: { laws: Record<string, Law>; field_templates: Record<string, { parse: string; places?: string[]; signs?: string[] }>; canvas?: { board_positions?: [number, number] } }; types: Record<string, TypeRow> };
const conv = types.conventions;
const NAMES = existsSync(join(PROC, "..", "names.json")) ? (JSON.parse(readFileSync(join(PROC, "..", "names.json"), "utf8")) as { types?: Record<string, string> }).types ?? {} : {};
type Solved = { node: string; seeds: { seed: number; givens: Record<string, unknown>; traces: { method: string; answer: string | string[]; steps: TraceStep[] }[]; needs?: string[]; posed?: { requested?: string } }[]; uncovered?: string[]; short?: number };
type Seed = Solved["seeds"][number];
const SOLVED = join(PROC, "solved");
const solved: Solved[] = existsSync(SOLVED) ? readdirSync(SOLVED).filter((n) => n.endsWith(".json")).sort().map((n) => JSON.parse(readFileSync(join(SOLVED, n), "utf8")) as Solved).filter((f) => ONLY === undefined || f.node === ONLY) : [];
const dag = JSON.parse(readFileSync(join(ROOT, "content", subject, "dag.json"), "utf8")) as { nodes: { id: string; title: string }[] };

// every step type the problems use, with its component; a step type with no template is the base `copy` (a value
// taken as it is, which needs no act) or a finding
const components: Record<string, Component> = {};
const optionsOf = new Map<string, Map<string, unknown>>(); // a choice's options over every problem that uses it
const resultsOf = new Map<string, unknown[]>();          // each template's results, for its tiles
for (const f of solved) for (const x of f.seeds) for (const t of x.traces) for (const st of t.steps) {
  const row = types.types[st.rule];
  if (!row?.template) continue;
  components[st.rule] ??= { template: row.template };
  if (row.template === "option-drop") {
    const m = optionsOf.get(st.rule) ?? new Map<string, unknown>();
    for (const o of (st.options ?? row.options ?? [st.result]) as unknown[]) m.set(canon(o), o);
    m.set(canon(st.result), st.result); // the right answer is always a chip
    optionsOf.set(st.rule, m);
  }
  resultsOf.set(row.template, [...(resultsOf.get(row.template) ?? []), st.result]);
}
// A vocabulary that names its options by what they are to the problem ("the length unit") holds none of the
// rule's values: its chips are then the values themselves, every result of the rules sharing that vocabulary.
const vocabKey = (r: string) => canon(types.types[r]?.options ?? null);
for (const [r, m] of optionsOf) {
  const opts = types.types[r]?.options as unknown[] | undefined;
  if (!opts || opts.some((o) => resultsOf.get(types.types[r]!.template!)!.some((x) => canon(x) === canon(o)))) continue;
  for (const [q, n] of optionsOf) if (vocabKey(q) === vocabKey(r)) for (const k of [...n.keys()]) if (!opts.some((o) => canon(o) === k)) m.set(k, n.get(k));
  for (const o of opts) m.delete(canon(o));
}
// a step of the base (a value taken as it is) is an act only where a problem asks it (engine/skill.ts)
if (components.copy) components.copy.base = true;
for (const [r, m] of optionsOf) components[r].options = [...m.values()].sort((a, b) => canon(a).localeCompare(canon(b)));

/** Numbers a page may write as words ("twice as many"), each with its value: content/<subject>/number_words.json,
 *  where the subject's pages write any. */
const NUMBER_WORDS: Record<string, number> = existsSync(join(PROC, "..", "number_words.json"))
  ? (JSON.parse(readFileSync(join(PROC, "..", "number_words.json"), "utf8")) as { words: Record<string, number> }).words : {};

/** What guessing passes one act at most. A relation (the relation field: an operation and its quantities) is
 *  guessed by taking the operation the skill's problems use most (an answer sheet) and quantities among the
 *  numbers the page shows, in any order where the operation doesn't care about order (+ and ×): the share of
 *  the skill's problems with that operation over the ways of choosing the quantities. Any other act at its
 *  component's rate, random play on the template (the types stage's g). */
function actRate(x: TraceStep, q: SkillProblem, skill: TraceStep[]): number {
  const base = types.types[x.rule]?.g ?? 1;
  if (components[x.rule]?.template !== "relation-field" || !Array.isArray(x.result)) return base;
  const [op, ...qs] = x.result as unknown[];
  const ops = skill.filter((y) => y.rule === x.rule && Array.isArray(y.result)).map((y) => canon((y.result as unknown[])[0]));
  const share = ops.filter((o) => o === canon(op)).length / Math.max(1, ops.length);
  const texts = Object.values(q.givens).flatMap((v) => (Array.isArray(v) ? v : [v]));
  const shown = new Set<number>();
  for (const v of texts) {
    if (typeof v === "number") shown.add(v);
    else if (v && typeof v === "object" && typeof (v as { text?: unknown }).text === "string")
      for (const m of (v as { text: string }).text.matchAll(/\d[\d,]*|[A-Za-z]+/g)) {
        const w = /^\d/.test(m[0]) ? Number(m[0].replace(/,/g, "")) : NUMBER_WORDS[m[0].toLowerCase()];
        if (w !== undefined) shown.add(w);
      }
  }
  const n = shown.size, k = qs.length;
  if (!qs.every((v) => typeof v === "number" && shown.has(v)) || n < k) return base;   // a quantity not shown: typed, so random play
  let ways = 1;
  for (let i = 0; i < k; i++) ways *= n - i;
  if (op === "+" || op === "×") for (let i = 2; i <= k; i++) ways /= i;
  return Math.min(1, share / ways);
}

const findings: string[] = [];
const items: Record<string, SkillRecord> = {};
const report: Record<string, { problems: number; guess: number; met: boolean }> = {};
for (const f of solved) {
  if (!f.seeds.length) { findings.push(`${f.node}: no problems`); continue; }
  const missing = [...new Set(f.seeds.flatMap((x) => x.traces[0].steps.map((s) => s.rule)))].filter((r) => !components[r]);
  if (missing.length) { findings.push(`${f.node}: no component for ${missing.join(", ")}`); continue; }
  // a problem whose asked step has no component (a value taken as it is) poses no act that could answer it
  const askedRules = (x: Seed) => answersOf(x.traces[0]).map((a) => x.traces[0].steps.find((s) => `step:${s.id}` === a)?.rule);
  const unaskable = f.seeds.filter((x) => askedRules(x).some((r) => !components[r ?? ""]));
  if (unaskable.length) findings.push(`${f.node}: ${unaskable.length} of its ${f.seeds.length} problems ask a step with no component (${[...new Set(unaskable.flatMap(askedRules))].filter((r) => !components[r ?? ""]).join(", ")}), and are left out`);
  f.seeds = f.seeds.filter((x) => !unaskable.includes(x));
  if (!f.seeds.length) continue;
  const problems: SkillProblem[] = f.seeds.map((x) => ({ givens: x.givens, steps: x.traces[0].steps, answer: x.traces[0].answer, ...(x.needs?.length ? { needs: x.needs } : {}) }));
  // each problem's asked steps: one, or several asked at once (right only when every one is)
  const askedAll = problems.map((q) => answersOf(q).map((a) => q.steps.find((s) => `step:${s.id}` === a)!));
  const asked = askedAll.map((xs) => xs[0]);
  // the answer classes: problems one fixed answer passes together are one class. For a step, its result. For
  // a choice of what to use (a where-step), the player holds the operation, so a fixed answer is a fixed
  // pick: the carriers taken, by where they stand on the page
  const where = f.node.startsWith("aux:");
  const keys: string[] = [];
  const classes = askedAll.map((xs) => { const k = canon(where ? [...xs[0].inputs].sort() : xs.length > 1 ? xs.map((st) => st.result) : xs[0].result); const i = keys.indexOf(k); return i >= 0 ? i : keys.push(k) - 1; });
  // random play on one problem: every act it asks guessed, each at its component's rate (a copy step not asked
  // is no act, engine/skill.ts pose); for a where-step, the pick alone (the operation on what was picked is held)
  const g = asked.map((st, k) => {
    if (!where) return problems[k].steps.filter((x) => components[x.rule] && !(components[x.rule].base && !askedAll[k].includes(x)))
      .reduce((p, x) => p * actRate(x, problems[k], askedAll.flat()), 1);
    const gs = types.types[st.rule]?.g ?? 1;
    const page = Object.values(problems[k].givens).flatMap((v) => (Array.isArray(v) ? [v, ...v] : [v])).map(canon);
    const want = st.inputs.map((i) => {
      const m = /^(given|step):([^#]+)(?:#(\d+))?$/.exec(i);
      if (!m) return undefined;
      const v = m[1] === "given" ? problems[k].givens[m[2]] : problems[k].steps.find((s) => s.id === m[2])?.result;
      return canon(m[3] === undefined ? v : (v as unknown[])[Number(m[3])]);
    });
    if (want.some((w) => w === undefined || !page.includes(w))) return gs;     // the inputs are made on the way: no pick counted
    // a random ordered pick of as many carriers as the step takes holds the asked values with this chance
    return want.reduce((p, w) => p * page.filter((v) => v === w).length / page.length, 1);
  });
  const needs = Object.fromEntries(problems.flatMap((q, k) => (q.needs?.length ? [[k, q.needs]] : [])));
  // where the asked step gives one answer on every problem of the skill and no case of the skill is left
  // unshown, holding that answer is holding the skill, so an answer sheet is no skill-free strategy (theory/135)
  const sheet = keys.length > 1 || !!f.uncovered?.length;
  const draw: Draw = { classes, accepts: keys.map((_, c) => [c]), g, sheet, ...(Object.keys(needs).length ? { needs } : {}) };
  // a posing is one problem: what a player without the skill passes, posed from the problems open at the
  // lesson or from all of them, at its worst
  const guess = Math.max(posingRate(draw, atLesson(draw)), posingRate(draw, () => true));
  const met = guess <= MAX_GUESS;
  const prompt = f.seeds[0].posed?.requested ?? dag.nodes.find((x) => x.id === f.node)?.title ?? f.node;
  const palette = [...new Set(problems.flatMap((q) => q.steps.map((s) => s.rule)).filter((r) => components[r]))].sort();
  items[f.node] = { node: f.node, prompt, problems, palette, draw };
  report[f.node] = { problems: problems.length, guess, met };
  // Problems against the interfaces rules (interfaces/README.md: "There's no text box", "No textbook questions",
  // "Hands, not reading"). Why this check exists, by CLAUDE.md "Adding a step to the work":
  //   1. The failure: the 16 pilot problems of rel.times_as_many were stories to read, answered on a keypad
  //      with Enter, and passed every other check; 202 of 280 skills' problems answer through such a field.
  //   2. The cause is in the types stage (tools/translate.py offers field templates) and in skill definitions
  //      that take sentences (productions.py); both are to be fixed, and until they are, nothing else stops a
  //      maker or a reviewer from taking a field or a story as allowed.
  //   3. It reads only what the packager already holds, and it names every such skill on every run.
  //   4. Removed once translate.py can no longer offer a field and no step type takes a clause, since it
  //      can then never fire.
  const typed = palette.filter((r) => components[r].template in types.conventions.field_templates);
  if (typed.length) findings.push(`${f.node}: answered by writing into a field, not by moving pieces (${typed.join(", ")}; interfaces/README.md, "No textbook questions")`);
  const sentences = problems.some((q) => Object.values(q.givens).flatMap((v) => (Array.isArray(v) ? v : [v]))
    .some((v) => !!v && typeof v === "object" && typeof (v as { text?: unknown }).text === "string"));
  if (sentences) findings.push(`${f.node}: its problems are sentences to read (interfaces/README.md, "Hands, not reading")`);
  if (!met) {
    const over = g.flatMap((x, k) => (x > MAX_GUESS ? [k] : []));
    findings.push(`${f.node}: a player without the skill passes a posing ${guess.toPrecision(3)} of the time, above ${MAX_GUESS}` +
      (over.length ? ` (problems ${over.join(", ")} can be guessed alone)` : " (one answer passes too many of its problems)"));
  }
}
for (const n of dag.nodes) if ((ONLY === undefined || n.id === ONLY) && !items[n.id] && !findings.some((x) => x.startsWith(`${n.id}:`))) findings.push(`${n.id}: no problems`);


// the instrument the renderer draws (src/render/ItemView.tsx): each used template's law, each field's parse and
// tiles, the number board's detents (every board position: nothing on it depends on an answer), the chart's
// place labels, and each component's caption
const used = [...new Set(Object.values(components).map((c) => c.template))].sort();
// the tiles a field is built from beyond the digits: the signs, words and marks the subject's results on that
// template are written with, over every skill's problems (a sign between spaces is one tile with its spaces)
const tilesFor = (t: string): string[] => {
  const parse = conv.field_templates[t].parse;
  const out = new Set<string>();
  for (const r of resultsOf.get(t) ?? []) {
    const text = typeof r === "string" && /string$/.test(parse) ? r : JSON.stringify(r);
    for (const m of text.matchAll(/ [^\sA-Za-z0-9] |[A-Za-z?]+|[^\sA-Za-z0-9]| /g)) out.add(m[0]);
  }
  return [...out].sort();
};
// a field with a declared vocabulary of signs (the relation-field's) offers all of them, whatever the results use
const fields = Object.fromEntries(used.filter((t) => conv.field_templates[t]?.parse).map((t) => [t, { parse: conv.field_templates[t].parse, tiles: tilesFor(t), ...(conv.field_templates[t].signs ? { signs: conv.field_templates[t].signs } : {}) }]));
const [lo, hi] = conv.canvas?.board_positions ?? [0, -1];
const boards = Object.fromEntries(Object.entries(components).filter(([, c]) => conv.laws[c.template]?.drop?.among === "board").map(([r]) => [r, Array.from({ length: hi - lo + 1 }, (_, i) => lo + i)]));
const names = Object.fromEntries(Object.keys(components).flatMap((r) => (NAMES[r] ? [[r, NAMES[r].charAt(0).toUpperCase() + NAMES[r].slice(1)]] : [])));
const instrument = { laws: Object.fromEntries(used.map((t) => [t, conv.laws[t]])), boards, fields, places: conv.field_templates["chart-field"]?.places, names };

mkdirSync(OUT, { recursive: true });
// one item per line: a change to one skill's problems is a one-line diff
writeFileSync(join(OUT, "items.json"), `{"schema": "skill-items/1", "subject": ${canon(subject)}, "instrument": ${canon(instrument)}, "components": ${canon(components)},\n"report": ${canon(report)},\n"findings": ${canon(findings)},\n"items": {\n${Object.entries(items).map(([k, v]) => `${canon(k)}: ${canon(v)}`).join(",\n")}\n}}\n`);
if (ONLY === undefined) writeFileSync(join(OUT, "index.ts"), indexSource(subject));
const met = Object.values(report).filter((x) => x.met).length;
console.log(`package_items ${subject}: ${Object.keys(items).length} of ${dag.nodes.length} skills have items; ${met} meet the guessing bound; ${findings.length} findings`);
for (const x of findings) console.log(`  - ${x}`);
