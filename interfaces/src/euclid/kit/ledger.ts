// Inferences as statement and reason. The player picks the rule card, fills
// its premise slots, and names the conclusion's two segments; one commit
// (a declared ordered bundle). The interface never writes a conclusion: it
// stores what the player stated, scored after the commit. A wrong statement
// is kept in tests, marked unsound, and taints everything derived from it.

import type { Move, MoveSpec } from "../../engine/types";
import { addFact, allSegs, fact, factKey, hasFact, hasPt, obj, objKey, pairKey, ptKey, segKey, type EState } from "./state";

export type Slot = "circle" | "pt" | "fact";
export type Premises = string[];

export type InferenceDef = {
  unit: string;
  kind: string;
  slots: Slot[];
  caption: string;
  /** Why the premises can't be used, or null. Reads the figure; decides nothing. */
  premiseError(s: EState, p: Premises): string | null;
  /** The statements that follow from these premises by this rule (scoring only). */
  follows(s: EState, p: Premises): [string, string][];
  /** Segments offered for the conclusion blanks (right and wrong). */
  conclusionSegs(s: EState, p: Premises): string[];
  deps(s: EState, p: Premises): string[];
  /** Most distinct earlier commits one instance can depend on (checked during search). */
  maxDeps?: number;
};

const choose2 = <T,>(xs: T[]) => xs.flatMap((a, i) => xs.slice(i + 1).map((b) => [a, b] as [T, T]));

function slotValues(s: EState, k: Slot): string[] {
  if (k === "circle") return s.objs.filter((o) => o.kind === "circle").map((o) => o.id);
  if (k === "pt") return s.pts.map((p) => p.id);
  return s.facts.map((f) => f.id);
}

/** All type-correct premise tuples (distinct values in same-kind slots, unordered within a kind run). */
function premiseTuples(s: EState, slots: Slot[]): Premises[] {
  let out: Premises[] = [[]];
  for (let i = 0; i < slots.length; i++) {
    const vals = slotValues(s, slots[i]);
    out = out.flatMap((t) => vals.filter((v) => !(slots[i - 1] === slots[i] && v <= t[i - 1]) && !t.includes(v)).map((v) => [...t, v]));
  }
  return out;
}

function typeOk(s: EState, slots: Slot[], p: Premises): boolean {
  return p.length === slots.length && p.every((v, i) =>
    slots[i] === "circle" ? obj(s, v)?.kind === "circle" : slots[i] === "pt" ? hasPt(s, v) : !!fact(s, v));
}

const validSeg = (s: EState, x: string) => x.length === 2 && x[0] !== x[1] && hasPt(s, x[0]) && hasPt(s, x[1]);

/** Slot kinds per inference move kind, for views that build the bundle. */
export const SLOTS: Record<string, { slots: Slot[]; caption: string }> = {};

export function inferenceSpec(def: InferenceDef): MoveSpec<EState> {
  SLOTS[def.kind] = { slots: def.slots, caption: def.caption };
  const n = def.slots.length;
  const split = (m: Move) => ({ p: m.args.slice(0, n).map(String), c: [String(m.args[n]), String(m.args[n + 1])] as [string, string] });
  const verdict = (s: EState, m: Move) => {
    const { p, c } = split(m);
    const e = def.premiseError(s, p);
    if (e) return { ok: false, error: e };
    if (!def.follows(s, p).some(([a, b]) => pairKey(a, b) === pairKey(c[0], c[1])))
      return { ok: false, error: `${c[0]} = ${c[1]} does not follow from these premises by this rule.` };
    return { ok: true };
  };
  return {
    kind: def.kind, unit: def.unit, step: "state with reason", bundle: ["choose rule card", "fill premises", "name conclusion"],
    effects: ["statement"], maxDeps: def.maxDeps ?? def.slots.length, menu: "rules",
    offers: (s) => premiseTuples(s, def.slots).flatMap((p) =>
      choose2(def.conclusionSegs(s, p).sort()).map(([a, b]) => ({ kind: def.kind, args: [...p, a, b] }))),
    accepts: (s, m) => {
      const { p, c } = split(m);
      return m.args.length === n + 2 && typeOk(s, def.slots, p) && validSeg(s, c[0]) && validSeg(s, c[1]) && c[0] !== c[1];
    },
    apply: (s, m) => {
      const { p, c } = split(m);
      const v = verdict(s, m);
      const premFacts = p.filter((_, i) => def.slots[i] === "fact");
      const sound = v.ok && premFacts.every((f) => fact(s, f)!.sound);
      const r = addFact(s, c[0], c[1], def.unit, premFacts, sound);
      return { state: r.state, effects: [{ kind: "statement", unit: def.unit, detail: `${c[0]} = ${c[1]} (${def.caption})` }] };
    },
    verdict,
    deps: (s, m) => def.deps(s, split(m).p),
    products: (_b, after) => [`fact:${after.facts[after.facts.length - 1].id}`],
    key: (s, m) => {
      const { p, c } = split(m);
      // Every rule here reads its premises of one slot type as a set (what follows does not change when
      // they are tapped in another order), so the key sorts them within each type: the same commit
      // reached by tapping premises in another order is the same move (theory/37: set keys must not split
      // equivalent commits, or a restricted search over a script's moves misses its own routes).
      const pk = p.map((v, i) => `${def.slots[i]}:${def.slots[i] === "circle" ? objKey(s, v) : def.slots[i] === "pt" ? ptKey(s, v) : factKey(s, v)}`).sort();
      return `${def.unit}(${pk.join(";")}⇒${[segKey(s, c[0]), segKey(s, c[1])].sort().join("=")})`;
    },
    describe: (_s, m) => {
      const { p, c } = split(m);
      return `${c[0]} = ${c[1]} by ${def.caption} from ${p.join(", ")}`;
    },
  };
}

/** Oracle for gates and search only: sound instances whose statement is new. */
export function inferenceOracle(def: InferenceDef) {
  return (s: EState): Move[] =>
    premiseTuples(s, def.slots).filter((p) => !def.premiseError(s, p) && p.every((v, i) => def.slots[i] !== "fact" || fact(s, v)!.sound))
      .flatMap((p) => def.follows(s, p).filter(([a, b]) => !hasFact(s, a, b)).map(([a, b]) => ({ kind: def.kind, args: [...p, a, b] })));
}

export { allSegs, choose2 };

/** True if some sound binding of the rule concludes s1 = s2 in this state (scoring only). */
export function ruleGives(def: InferenceDef, s: EState, s1: string, s2: string): boolean {
  return premiseTuples(s, def.slots).some((p) => !def.premiseError(s, p) && p.every((v, i) => def.slots[i] !== "fact" || fact(s, v)!.sound)
    && def.follows(s, p).some(([a, b]) => pairKey(a, b) === pairKey(s1, s2)));
}

/**
 * Rejecting a rule for a statement to check (a Boolean recognition, judge-not[rule]). The player
 * commits "this rule does not give it"; the verdict scores that against the figure. The interface
 * never decides it and never marks which statements are which.
 */
export function rejectSpec(def: InferenceDef, unit = `judge-not[${def.unit}]`): MoveSpec<EState> {
  const kind = `reject.${def.kind.replace(/^infer\./, "")}`;
  const cand = (s: EState, m: Move) => (s.cands ?? []).find((c) => c.id === String(m.args[0]));
  const open = (s: EState) => (s.cands ?? []).filter((c) => !hasFact(s, c.s[0], c.s[1], false) && !(s.rejected ?? []).some((r) => r.cand === c.id && r.unit === unit));
  const verdict = (s: EState, m: Move) => {
    const c = cand(s, m)!;
    return ruleGives(def, s, c.s[0], c.s[1]) ? { ok: false, error: `${c.s[0]} = ${c.s[1]} does follow by ${def.caption}.` } : { ok: true };
  };
  return {
    kind, unit, step: "reject rule", effects: ["judgment"], maxDeps: 0,
    offers: (s) => open(s).map((c) => ({ kind, args: [c.id] })),
    accepts: (s, m) => m.args.length === 1 && open(s).some((c) => c.id === String(m.args[0])),
    apply: (s, m) => {
      const c = cand(s, m)!;
      const sound = verdict(s, m).ok;
      return { state: { ...s, rejected: [...(s.rejected ?? []), { cand: c.id, unit, sound }] }, effects: [{ kind: "judgment", unit, detail: `${c.s[0]} = ${c.s[1]}: not by ${def.caption}` }] };
    },
    verdict,
    deps: () => [],
    products: () => [],
    key: (s, m) => { const c = cand(s, m)!; return `${unit}(${[segKey(s, c.s[0]), segKey(s, c.s[1])].sort().join("=")})`; },
    describe: (s, m) => { const c = cand(s, m)!; return `${c.s[0]} = ${c.s[1]} is not given by ${def.caption}`; },
  };
}

/** Oracle for a rejection: the sound rejections still open. */
export const rejectOracle = (spec: MoveSpec<EState>) => (s: EState): Move[] => spec.offers(s).filter((m) => spec.verdict(s, m).ok);
