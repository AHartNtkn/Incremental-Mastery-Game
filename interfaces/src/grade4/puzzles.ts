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

type Rec = {
  id: string; family: string; prompt: string; givens: Record<string, unknown>; traces: BankProblem["traces"];
  metrics: { id: string; name: string; worst: number; ideal: number }[]; curated: number[][]; epsilon: number;
  commits: Record<string, Record<string, { size: number; listed: string[] }>>; sorts: Record<string, Sorted>; units: string[];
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

/** Family "share": a stated answer [q, r] whose derivation divides a number made of some cards by one other
 *  card. Read off the valid carriers: every quotient digit (div.qdigit) is taken against one card, b; the other
 *  cards the derivation reads are a's digits, each card once, and q·b + r = a with r < b. */
function shareOf(made: Made[], givens: Record<string, unknown>): { q: number; r: number; cards: number } | undefined {
  const byId = new Map(made.map((x) => [x.id, x]));
  const node = (id: string) => byId.get(id.replace(/#\d+$/, ""));
  let found: { q: number; r: number; cards: number } | undefined;
  for (const ans of made.filter((x) => x.rule === "ans.state")) {
    const v = JSON.parse(ans.value) as unknown;
    if (!Array.isArray(v) || v.length !== 2 || !v.every((x) => Number.isInteger(x))) continue;
    const [q, r] = v as number[];
    const seen = new Set<string>(), leaves = new Set<string>(), divisors = new Set<string>();
    const walk = (id: string) => {
      if (seen.has(id)) return;
      seen.add(id);
      if (id.startsWith("given:")) { leaves.add(id); return; }
      const x = node(id);
      if (!x) return;
      if (x.rule === "div.qdigit") divisors.add(x.inputs[1]);
      x.inputs.forEach(walk);
    };
    ans.inputs.forEach(walk);
    if (divisors.size !== 1) continue;
    const bId = [...divisors][0], b = givens[bId.slice(6)];
    if (!bId.startsWith("given:c") || typeof b !== "number" || r < 0 || r >= b) continue;
    const digits = [...leaves].filter((id) => id !== bId && /^given:c\d+$/.test(id)).map((id) => givens[id.slice(6)] as number);
    const a = q * b + r;
    if (a < 10 || String(a).split("").sort().join() !== digits.map(String).sort().join()) continue;
    found = { q, r, cards: digits.length + 1 };
  }
  return found;
}

const READINGS: Record<string, (made: Made[], g: Record<string, unknown>) => number[] | undefined> = {
  "puzzle:share": (made, g) => { const x = shareOf(made, g); return x && [Math.abs(x.q - (g.target as number)), x.cards, x.r]; },
};

function pose(rec: Rec): Puzzle<CState> {
  const problem: BankProblem = { id: `puzzle:${rec.id}`, family: rec.family, givens: rec.givens, traces: rec.traces };
  const rules = [...new Set(rec.traces.flatMap((t) => t.steps.map((s) => s.rule)))].sort();
  const need = <T,>(k: "types" | "ports" | "roles", r: string): T => { const x = rowOf(k, r); if (x === undefined && k !== "ports") throw new Error(`puzzle ${rec.id}: no ${k} row for ${r} in the grade 4 record`); return x as T; };
  const tr = { types: Object.fromEntries(rules.map((r) => [r, need<{ mode: string; template: string }>("types", r)])), conventions: { carriers: CARRIERS, laws: INSTRUMENT.laws }, families: { [rec.family]: { layout_id: "rack" } } };
  const ports = Object.fromEntries(rules.flatMap((r) => { const p = rowOf("ports", r) as Ports | undefined; return p ? [[r, p]] : []; }));
  // each commit's language, as the puzzles stage computed it with the record's own function
  const kit = { ...KIT, responses: (_t: string, st: { rule: string }, _g: unknown, at: { trace: number; id: string }) => {
    const x = rec.commits[String(at.trace)]?.[at.id];
    if (!x) throw new Error(`puzzle ${rec.id}: no commit for trace ${at.trace} ${at.id} (${st.rule}); run the puzzles stage`);
    return x;
  } } as typeof KIT;
  const c = compileItem(problem, tr as Parameters<typeof compileItem>[1], kit, {
    prompt: rec.prompt, base: new Set(rules.filter((r) => BASE.has(r))), roles: Object.fromEntries(rules.map((r) => [r, need<Role>("roles", r)])),
    ports, sortOf: (v: string) => (v in rec.sorts ? rec.sorts[v] : undefined), reading: (INSTRUMENT as { reading?: Reading }).reading, rules: RULES,
  });
  // the one catalog dispatches by the state's problem (compile.ts mergeCatalogs), so the puzzle's moves run there
  CATALOGS[problem.id] = c.catalog;
  const read = READINGS[rec.family];
  if (!read) throw new Error(`puzzle ${rec.id}: no reading for family ${rec.family}`);
  const scores = (s: CState) => read(c.item.made!(s), rec.givens);
  const metrics: Metric<CState>[] = rec.metrics.map((m, i) => ({ ...m, of: (s) => scores(s)?.[i] ?? m.worst }));
  return {
    id: rec.id, prompt: rec.prompt, moves: rules,
    givens: () => c.item.givens(0),
    solved: (s) => (RULES ? (scores(s) ? { ok: true } : { ok: false, error: "There is no stated answer made this way yet." }) : { ok: false, error: "The rules did not load, so no answer can be judged." }),
    metrics, curated: rec.curated, epsilon: rec.epsilon,
    display: c.item.display, face: c.item.face, layout: c.item.layout, cellOf: c.item.cellOf,
  };
}

export const PUZZLES: Record<string, Puzzle<CState>> = Object.fromEntries(Object.values(files).map((r) => [r.id, pose(r)]));
