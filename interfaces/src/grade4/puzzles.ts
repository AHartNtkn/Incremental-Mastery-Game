// Grade 4's puzzles (note 76 Prop. 8; note 88 §4c: one per monument, game/content/grade4/town/monuments.json;
// note 116: how they are made and chosen).
//
// Each puzzle is written by the subject's puzzles stage (content/grade4/procedure/tools/puzzles.py) as givens,
// stored worked solutions (the intended one first), metrics with their box, the curated front and ε. It is
// posed here by compileItem on the grade 4 record's own templates, ports and roles for its rules: the same
// drag components as the lessons (interfaces-in-anthonys-words §8), so every act is taken on any pieces and
// judged by its rule (decision 2026-12-01 "Items are playgrounds, not replays of one stored method"). A
// solution is read off the carriers the state made validly (Item.made), by the family's reading below.

import type { Metric, Puzzle } from "../engine/puzzle";
import { compileItem, type CState } from "../engine/compile";
import type { BankProblem, Role } from "../engine/types";
import type { Ports, Reading, Sorted } from "../engine/bindings";
import { KIT } from "../kits/grade4/index";
import { CATALOGS, INSTRUMENT, RULES } from "./index";
import data from "./items.json";

type Op = "add" | "sub" | "mul" | "div";
type Fam = NonNullable<Parameters<typeof compileItem>[1]["families"]>[string];
type Rec = {
  id: string; family: string; ops: Op[]; metric_ids: string[]; prompt: string; givens: Record<string, unknown>; traces: BankProblem["traces"];
  metrics: { id: string; name: string; worst: number; ideal: number }[]; curated: number[][]; epsilon: number;
  commits: Record<string, Record<string, { size: number; listed: string[] }>>; sorts: Record<string, Sorted>; units: string[];
  /** The puzzle's layout as the puzzles stage derived it with the subject's chart module (note 79 §2.2), and
   *  each stored solution's chart places and the steps that write a number in (chart.py place_of, SPLIT). */
  layout: { layout_id: string; chart?: Fam["chart"]; rows?: Fam["rows"]; tray?: Fam["tray"];
    places?: Record<string, [number, string, number]>[]; written?: string[][] };
};
let files: Record<string, Rec>;
try {
  files = import.meta.glob<Rec>("../../../content/grade4/procedure/puzzles/*.json", { eager: true, import: "default" });
} catch { // under node: the same files from disk
  const fsName = "node:fs", pathName = "node:path", urlName = "node:url";
  const fs = (await import(/* @vite-ignore */ fsName)) as typeof import("node:fs"), path = (await import(/* @vite-ignore */ pathName)) as typeof import("node:path"), url = (await import(/* @vite-ignore */ urlName)) as typeof import("node:url");
  const dir = path.join(path.dirname(url.fileURLToPath(import.meta.url)), "../../../content/grade4/procedure/puzzles");
  files = fs.existsSync(dir) ? Object.fromEntries(fs.readdirSync(dir).filter((n) => n.endsWith(".json")).map((n) => [n, JSON.parse(fs.readFileSync(path.join(dir, n), "utf8")) as Rec])) : {};
}

// The record's rows are one per rule across the subject (translation.json): read each from any item that uses it.
type ItemRec = { types: Record<string, { mode: string; template: string }>; ports: Record<string, Ports>; roles: Record<string, Role>; base: string[]; carriers: string[] };
const RECS = Object.values((data as unknown as { items: Record<string, ItemRec> }).items);
const rowOf = (k: "types" | "ports" | "roles", rule: string): unknown => RECS.find((r) => rule in r[k])?.[k][rule];
const BASE = new Set(RECS.flatMap((r) => r.base));
const CARRIERS = [...new Set(RECS.flatMap((r) => r.carriers))];

type Made = NonNullable<ReturnType<NonNullable<ReturnType<typeof compileItem>["item"]["made"]>>>[number];

/** A solution read off the carriers the state made validly (Item.made), for the stage's designs
 *  (content/grade4/procedure/tools/puzzles.py): a stated answer (ans.state) whose derivation makes numbers from
 *  cards, each card once (a number read off cards by pv.compose, or one card on its own), and which is those
 *  numbers combined by the design's operations in some order. Every act was judged by its rule, so the answer is
 *  right for what it was made from; this reads what it was made from. Its scores, in the record's metric order:
 *  how far from the target, and the design's others (cards used, the largest number made, what is left over). */
function solutionOf(made: Made[], g: Record<string, unknown>, ops: Op[], metrics: string[]): number[] | undefined {
  const byId = new Map(made.map((x) => [x.id, x]));
  const node = (id: string) => byId.get(id.replace(/#\d+$/, ""));
  const card = (id: string) => /^given:c\d+$/.exec(id.replace(/#\d+$/, ""))?.[0];
  const target = g.target as number, k = ops.length + 1;
  let found: number[] | undefined;
  for (const ans of made.filter((x) => x.rule === "ans.state")) {
    const v = JSON.parse(ans.value) as unknown;
    const seen = new Set<string>(), leaves = new Set<string>(), composed = new Map<string, string[]>();
    const walk = (id: string) => {
      const base = id.replace(/#\d+$/, "");
      if (seen.has(base)) return;
      seen.add(base);
      if (card(id)) { leaves.add(card(id)!); return; }
      const x = node(id);
      if (!x) return;
      if (x.rule === "pv.compose" && x.inputs.every((i) => card(i))) composed.set(x.id, x.inputs.map((i) => card(i)!));
      x.inputs.forEach(walk);
    };
    ans.inputs.forEach(walk);
    const inCompose = [...composed.values()].flat();
    if (new Set(inCompose).size !== inCompose.length) continue;          // a card used twice
    const nums = [...[...composed.keys()].map((id) => Number(JSON.parse(byId.get(id)!.value))),
      ...[...leaves].filter((c) => !inCompose.includes(c)).map((c) => g[c.slice(6)] as number)];
    if (nums.length !== k) continue;
    for (const order of perms(nums)) {
      if (ops[0] === "div") {
        if (!Array.isArray(v) || v.length !== 2) break;
        const [q, r] = v as number[], [a, b] = order;
        if (b >= 2 && r >= 0 && r < b && q * b + r === a) { found = score(Math.abs(q - target), leaves.size, Math.max(...nums), r, metrics); break; }
        continue;
      }
      let x = order[0];
      ops.forEach((op, i) => { const b = order[i + 1]; x = op === "add" ? x + b : op === "sub" ? x - b : x * b; });
      if (Number.isInteger(v) && x === v && x >= 0) { found = score(Math.abs(x - target), leaves.size, Math.max(...nums), 0, metrics); break; }
    }
  }
  return found;
}

function score(distance: number, cards: number, largest: number, left: number, metrics: string[]): number[] {
  const of: Record<string, number> = { distance, cards, largest, left };
  return metrics.map((m) => { if (!(m in of)) throw new Error(`no reading for the metric ${m}`); return of[m]; });
}

function* perms<T>(xs: T[]): Generator<T[]> {
  if (xs.length <= 1) { yield xs; return; }
  for (let i = 0; i < xs.length; i++) for (const p of perms([...xs.slice(0, i), ...xs.slice(i + 1)])) yield [xs[i], ...p];
}

function pose(rec: Rec): Puzzle<CState> {
  // the target is the goal, stated in the prompt, not a piece on the table: no worked solution reads it, and on
  // the rack it would look like one more card to use
  const { target: _goal, ...pieces } = rec.givens;
  const problem: BankProblem = { id: `puzzle:${rec.id}`, family: rec.family, givens: pieces, traces: rec.traces };
  const rules = [...new Set(rec.traces.flatMap((t) => t.steps.map((s) => s.rule)))].sort();
  const need = <T,>(k: "types" | "ports" | "roles", r: string): T => { const x = rowOf(k, r); if (x === undefined && k !== "ports") throw new Error(`puzzle ${rec.id}: no ${k} row for ${r} in the grade 4 record`); return x as T; };
  const tr = { types: Object.fromEntries(rules.map((r) => [r, need<{ mode: string; template: string }>("types", r)])), conventions: { carriers: CARRIERS, laws: INSTRUMENT.laws }, families: { [rec.family]: { layout_id: rec.layout.layout_id, chart: rec.layout.chart, rows: rec.layout.rows, tray: rec.layout.tray } } };
  const ports = Object.fromEntries(rules.flatMap((r) => { const p = rowOf("ports", r) as Ports | undefined; return p ? [[r, p]] : []; }));
  // each commit's language, as the puzzles stage computed it with the record's own function
  const kit = { ...KIT, responses: (_t: string, st: { rule: string }, _g: unknown, at: { trace: number; id: string }) => {
    const x = rec.commits[String(at.trace)]?.[at.id];
    if (!x) throw new Error(`puzzle ${rec.id}: no commit for trace ${at.trace} ${at.id} (${st.rule}); run the puzzles stage`);
    return x;
  } } as typeof KIT;
  const c = compileItem(problem, tr as Parameters<typeof compileItem>[1], kit, {
    prompt: rec.prompt, base: new Set(rules.filter((r) => BASE.has(r))), roles: Object.fromEntries(rules.map((r) => [r, need<Role>("roles", r)])),
    place: rec.layout.places ? (at) => rec.layout.places![at.trace]?.[at.id] : undefined,
    writtenIn: rec.layout.written ? (at) => rec.layout.written![at.trace]?.includes(at.id) ?? false : undefined,
    ports, sortOf: (v: string) => (v in rec.sorts ? rec.sorts[v] : undefined), reading: (INSTRUMENT as { reading?: Reading }).reading, rules: RULES,
  });
  // the one catalog dispatches by the state's problem (compile.ts mergeCatalogs), so the puzzle's moves run there
  CATALOGS[problem.id] = c.catalog;
  // one reading per state: every metric reads the same solution
  let last: [CState, number[] | undefined] | undefined;
  const scores = (s: CState) => { if (last?.[0] !== s) last = [s, solutionOf(c.item.made!(s), rec.givens, rec.ops, rec.metric_ids)]; return last[1]; };
  const metrics: Metric<CState>[] = rec.metrics.map((m, i) => ({ ...m, of: (s) => scores(s)?.[i] ?? m.worst }));
  return {
    id: rec.id, prompt: rec.prompt, moves: rules,
    givens: () => c.item.givens(0),
    solved: (s) => (RULES ? (scores(s) ? { ok: true } : { ok: false, error: "There is no stated answer made this way yet." }) : { ok: false, error: "The rules did not load, so no answer can be judged." }),
    metrics, curated: rec.curated, epsilon: rec.epsilon,
    display: c.item.display, face: c.item.face, layout: c.item.layout, cellOf: c.item.cellOf,
  };
}

// puzzles/designs.json is the stage's report of every design through the filter, not a puzzle
export const PUZZLES: Record<string, Puzzle<CState>> = Object.fromEntries(Object.values(files).filter((r) => "traces" in r).map((r) => [r.id, pose(r)]));
