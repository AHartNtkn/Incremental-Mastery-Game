// A skill's item as the game plays it: the skill's problems posed on its library component (note 170;
// interfaces/README.md). Subject-free. The interfaces stage writes the record (scripts/package_library.ts,
// items.json schema skill-items/2); this module replays a problem's worked example on the component, judges an
// attempt's end state, and splits an attempt's drops among the skills they were made in.
//
// - The worked example is the problem's script replayed from the component's start on its givens: each drop is
//   one of `allMoves` there (note 170 §2). The walk spells out the drops made in the skill's own component, each
//   with its worked step's reason, and leaves the drops inside a contained skill's component to the player
//   (interfaces/README.md "After a failed problem": "Steps that use skills the player already has are left for
//   them to do without instructions").
// - An attempt passes when every player's step in its end state is right, judged by its rule on the values the
//   player gave it, and the end state's answer is the checker's (note 170 C4). A base step is carried out by the
//   component and is never judged (note 169 §2).
// - Blame and credit go to the skill each record was made in (note 169 §2: "each record sits under the chain of
//   skills it was made in"): the last skill of its chain.

import type { Rules } from "../engine/rules";
import type { Draw } from "../engine/skillfree";
import { allMoves, records, type AnyDef, type ComponentState, type Givens, type Placed, type StepRecord, type Value } from "./framework";

/** One step of a worked solution (content/<subject>/procedure/solved/). */
export type WorkedStep = { id: string; rule: string; inputs: string[]; result: Value; reason?: string; base?: string | null };
export type Problem = { givens: Givens; steps: WorkedStep[]; answer: string | string[]; needs?: string[] };
/** One skill's item in items.json (schema skill-items/2). */
export type ItemRecord = { node: string; component: string; prompt: string; problems: Problem[]; scripts: number[][][]; draw: Draw };
/** Finds a skill's component in the subject's library. */
export type Library = (skill: string) => AnyDef | undefined;
/** An item ready to play: its record, its component, the subject's library, and the checker its result is
 *  judged by (the skill's `produces` in the DAG). */
export type SkillItem = ItemRecord & { def: AnyDef; lib: Library; checker: string };

/** The record one drop added, with the chain of skills it was made in: the one record in `after` that is not
 *  in `before` (records are kept by reference from state to state, framework.ts `own` and `call`). */
export function dropped(before: ComponentState, after: ComponentState): Placed | undefined {
  const had = new Set(records(before).map((p) => p.record));
  const fresh = records(after).filter((p) => !had.has(p.record));
  return fresh.length === 1 ? fresh[0] : undefined;
}

/** The skill a placed record belongs to: the component it was made in. */
export const skillOf = (p: Placed) => p.chain[p.chain.length - 1];

/** One drop of a worked example: the record it makes, and the reason of the worked step it belongs to (the
 *  step's own drop, or the call that step needs first; none for the drop that states the answer). */
export type WalkDrop = { record: Placed; reason?: string; step?: number };

/** The worked example of problem `k`: its script replayed on the component, drop by drop. Throws where the
 *  script does not replay, which the interfaces stage rules out (note 170: such a problem is not posed). */
export function walkOf(item: SkillItem, k: number): WalkDrop[] {
  const p = item.problems[k], script = item.scripts[k];
  let s = item.def.start(p.givens);
  const out: WalkDrop[] = [];
  script.forEach((entry, i) => {
    for (const ix of entry) {
      const next = allMoves(item.def, s, item.lib)[ix];
      const rec = next && dropped(s, next);
      if (!rec) throw new Error(`${item.node}: problem ${k}'s script does not replay at entry ${i}`);
      out.push({ record: rec, ...(i < p.steps.length ? { reason: p.steps[i].reason, step: i } : {}) });
      s = next;
    }
  });
  return out;
}

/** Whether two records are the same act: the same kind, rule or call, on the same values, with the same result. */
export function sameAct(a: StepRecord, b: StepRecord): boolean {
  return JSON.stringify(a) === JSON.stringify(b);
}

/** Whether a drop's record belongs to the walk's instructions: made in the item's own component. Drops inside a
 *  contained component are that skill's, which the player already has. */
export const instructed = (item: SkillItem, d: Placed) => d.chain.length === 1 && d.chain[0] === item.node;

/** How one record of an end state stands. */
export type Mark = Placed & { verdict: "right" | "wrong" | "out" | "base" | "unjudged" };
export type Verdict = { ok: boolean; answer: boolean; marks: Mark[] };

/** Judge an end state of problem `k` (note 170 C4): each own record by its rule on the values it was given,
 *  unless the step is base on them, and the answer by the skill's checker on the problem's givens. A rule the
 *  subject does not register, or a checker it lacks, is an error of the content, not a wrong answer. */
export function judge(item: SkillItem, k: number, end: ComponentState, rules: Rules): Verdict {
  const marks: Mark[] = records(end).map((p) => {
    const r = p.record;
    if (r.kind !== "own") return { ...p, verdict: "unjudged" };
    if (rules.base(r.rule, r.inputs, r.result)) return { ...p, verdict: "base" };
    const v = rules.judge(r.rule, r.inputs, r.result);
    if (v === undefined) throw new Error(`${item.node}: rule ${r.rule} is not in the subject's step library`);
    return { ...p, verdict: v };
  });
  const result = item.def.result(end);
  const answer = result !== undefined && (() => {
    const v = rules.check(item.checker, item.problems[k].givens, result);
    if (v === undefined) throw new Error(`${item.node}: checker ${item.checker} is not in the subject's step library`);
    return v;
  })();
  return { ok: answer && marks.every((m) => m.verdict === "right" || m.verdict === "base" || m.verdict === "unjudged"), answer, marks };
}

/** What an attempt shows of each skill (design.md "Blame and credit go to the right skill"): a skill with a
 *  wrong or out-of-rule record failed, one whose player's records are all right succeeded. Base records and call
 *  records observe nothing. A failed attempt with no wrong record fails the item's own skill: its method did
 *  not reach the answer. A passed attempt succeeds on the item's own skill. */
export function observed(item: SkillItem, v: Verdict): Record<string, boolean> {
  const out: Record<string, boolean> = {};
  for (const m of v.marks) {
    if (m.verdict !== "right" && m.verdict !== "wrong" && m.verdict !== "out") continue;
    const s = skillOf(m);
    out[s] = (out[s] ?? true) && m.verdict === "right";
  }
  if (v.ok) out[item.node] = true;
  else if (!Object.values(out).some((ok) => !ok)) out[item.node] = false;
  return out;
}

/** How many drops of problem `k`'s worked example each skill makes: what its par is counted from. */
export function scriptDrops(item: SkillItem, k: number): Record<string, number> {
  const out: Record<string, number> = {};
  for (const d of walkOf(item, k)) out[skillOf(d.record)] = (out[skillOf(d.record)] ?? 0) + 1;
  return out;
}
