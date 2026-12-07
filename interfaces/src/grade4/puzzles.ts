// Grade 4's puzzles (note 76 Prop. 8; note 88 §4c: one per monument, game/content/grade4/town/monuments.json;
// note 116: how they are made and chosen).
//
// Each puzzle is written by the subject's puzzles stage (content/grade4/procedure/tools/puzzles.py) as givens,
// stored worked solutions (the intended one first), metrics with their box, the curated front and ε. It is
// posed here on the skills' own components (engine/skill.ts SkillBook): the same drag components as the
// lessons, so every act is taken on any pieces and judged by its rule ("Components work on any values"). A
// solution is read off the carriers the state made validly (SkillBook.made), by the family's reading below.

import type { Metric, Puzzle } from "../engine/puzzle";
import type { SState } from "../engine/skill";
import type { BankProblem } from "../engine/types";
import { BOOK, RULES } from "./index";

type Rec = {
  id: string; family: string; operands: number; table: Record<string, number[]>; metric_ids: string[]; prompt: string; givens: Record<string, unknown>; traces: BankProblem["traces"];
  metrics: { id: string; name: string; worst: number; ideal: number }[]; curated: number[][]; epsilon: number;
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

type Made = ReturnType<typeof BOOK.made>[number];

/** A solution read off the carriers the state made validly (Item.made), as the puzzles stage reads its stored
 *  solutions (content/grade4/procedure/tools/puzzles.py reading_key): from the last stated answer (ans.state)
 *  back through what made it, the numbers made from cards (a number read off cards by pv.compose, or one card on
 *  its own), each card once, and the answer. Every act was judged by its rule, so the answer is right for what it
 *  was made from. The stage scored every solution in the metrics' box by that reading (rec.table); one made from
 *  the design's count of numbers but outside the box solves the puzzle and scores the box's worst. */
function solutionOf(made: Made[], g: Record<string, unknown>, rec: Rec): number[] | undefined {
  const byId = new Map(made.map((x) => [x.id, x]));
  const node = (id: string) => byId.get(id.replace(/#\d+$/, ""));
  const card = (id: string) => /^given:c\d+$/.exec(id.replace(/#\d+$/, ""))?.[0];
  let found: number[] | undefined;
  for (const ans of made.filter((x) => x.rule === "ans.state")) {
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
      ...[...leaves].filter((c) => !inCompose.includes(c)).map((c) => g[c.slice(6)] as number)].sort((a, b) => a - b);
    if (nums.length !== rec.operands) continue;
    const key = JSON.stringify([nums, JSON.parse(ans.value)]);
    const s = rec.table[key];
    if (s) return s;
    if (nums.includes(JSON.parse(ans.value) as number)) continue;         // a number made stated as the answer
    found ??= rec.metrics.map((m) => m.worst);
  }
  return found;
}

function pose(rec: Rec): Puzzle<SState> {
  // the target is the goal, stated in the prompt, not a piece on the table: no worked solution reads it, and on
  // the rack it would look like one more card to use
  const { target: _goal, ...pieces } = rec.givens;
  const rules = [...new Set(rec.traces.flatMap((t) => t.steps.map((s) => s.rule)))].filter((r) => r in BOOK.components).sort();
  const key = `puzzle:${rec.id}`;
  BOOK.pose(key, [{ givens: pieces, steps: rec.traces[0].steps, answer: "" }]);
  const start: SState = { posing: key, acts: [] };
  // one reading per state: every metric reads the same solution
  let last: [SState, number[] | undefined] | undefined;
  const scores = (s: SState) => { if (last?.[0] !== s) last = [s, solutionOf(BOOK.made(s), rec.givens, rec)]; return last![1]; };
  const metrics: Metric<SState>[] = rec.metrics.map((m, i) => ({ ...m, of: (s) => scores(s)?.[i] ?? m.worst }));
  return {
    id: rec.id, prompt: rec.prompt, moves: rules,
    givens: () => start,
    solved: (s) => (RULES ? (scores(s) ? { ok: true } : { ok: false, error: "There is no stated answer made this way yet." }) : { ok: false, error: "The rules did not load, so no answer can be judged." }),
    metrics, curated: rec.curated, epsilon: rec.epsilon,
    display: (s) => BOOK.display(s), face: BOOK.kit.face,
  };
}

// puzzles/designs.json is the stage's report of every design through the filter, not a puzzle. A puzzle whose
// stored solutions use a step type no skill's component does is not posed: a puzzle never adds anything that
// would be a skill (design.md, "What a puzzle is"), so it is remade by the puzzles stage; it is listed here.
const recs = Object.values(files).filter((r) => "traces" in r);
const stale = (r: Rec) => [...new Set(r.traces.flatMap((t) => t.steps.map((s) => s.rule)))].filter((k) => !(k in BOOK.components) && k !== "copy");
/** Each stored puzzle that is not posed, with the step types it uses that no skill has a component for. */
export const UNPOSED: Record<string, string[]> = Object.fromEntries(recs.flatMap((r) => (stale(r).length ? [[r.id, stale(r)]] : [])));
export const PUZZLES: Record<string, Puzzle<SState>> = Object.fromEntries(recs.filter((r) => !UNPOSED[r.id]).map((r) => [r.id, pose(r)]));
