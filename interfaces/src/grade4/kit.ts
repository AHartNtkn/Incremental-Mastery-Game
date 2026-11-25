// The 4th-grade kit (content/grade4): one workspace of named slots.
//
// A task is laid out as slots (an operand's place in the chart, an answer
// digit, a quotient digit, a remainder, a sign). Each slot is owned by one
// unit and is filled only by a player commit of that unit: the kit never
// writes a value. A slot's right value is computed from the values the
// player actually committed (forward recursion), so a wrong earlier value
// changes what is right later but is itself graded wrong. Compact holes
// (a times-table fact inside a column product, a carry coming in) are
// declared per slot and become route events (MoveSpec.holes).
//
// Formats register a planner: the full slot list of a task given its
// givens and the values committed so far. Moves, menus and previews never
// depend on the mode: nothing here can see one.

import type { Annotation, Effect, Item, Move, MoveSpec, ScriptStep, SkillModule, UnitId, Verdict } from "../engine/types";

export type Val = number | string;
export type Slot = {
  id: string;
  unit: UnitId;
  /** Slots this slot's value reads; it can be filled only once they are. */
  deps: string[];
  /** The right value given the values committed so far. */
  right: Val;
  /** Other right values, where the task admits several (a common denominator: any common multiple). */
  accept?: Val[];
  /** Committable values, right and wrong (finite). */
  options: Val[];
  /** Compact hole fills of this commit. */
  holes: UnitId[];
  /** What the slot is, for people ("ones digit of the answer"). */
  label: string;
};
export type G4State = { widget: string; g: Record<string, any>; v: Record<string, Val> };
export type Planner = (s: G4State) => Slot[];

const PLANNERS = new Map<string, Planner>();
export const registerFormat = (fmt: string, p: Planner) => { PLANNERS.set(fmt, p); };
export const plan = (s: G4State): Slot[] => {
  const p = PLANNERS.get(s.widget);
  if (!p) throw new Error(`no planner for format ${s.widget}`);
  return p(s);
};
const filled = (s: G4State, id: string) => Object.prototype.hasOwnProperty.call(s.v, id);
export const openSlots = (s: G4State, unit?: UnitId) => plan(s).filter((x) => !filled(s, x.id) && x.deps.every((d) => filled(s, d)) && (!unit || x.unit === unit));
const slotOf = (s: G4State, id: string) => plan(s).find((x) => x.id === id);
const same = (a: Val, b: Val) => String(a) === String(b);

/** One move kind per unit: write a value into one of the unit's open slots. */
function writeSpec(unit: UnitId, maxDeps: number): MoveSpec<G4State> {
  const open = (s: G4State, id: string) => openSlots(s, unit).find((x) => x.id === id);
  return {
    kind: unit, unit, step: "write", effects: ["write"], maxDeps,
    offers: (s) => openSlots(s, unit).flatMap((x) => x.options.map((v) => ({ kind: unit, args: [x.id, v] }))),
    accepts: (s, m) => { const x = open(s, String(m.args[0])); return !!x && x.options.some((v) => same(v, m.args[1])); },
    apply: (s, m) => ({ state: { ...s, v: { ...s.v, [String(m.args[0])]: m.args[1] } }, effects: [{ kind: "write", unit, detail: `${m.args[0]} = ${m.args[1]}` } as Effect] }),
    verdict: (s, m): Verdict => {
      const x = slotOf(s, String(m.args[0]));
      return x && isRight(x, m.args[1]) ? { ok: true } : { ok: false, error: `${x?.label ?? m.args[0]}: ${m.args[1]} is not right` };
    },
    holes: (s, m) => slotOf(s, String(m.args[0]))?.holes ?? [],
    deps: (s, m) => (slotOf(s, String(m.args[0]))?.deps ?? []).map((d) => `slot:${d}`),
    products: (_b, _a, m) => [`slot:${m.args[0]}`],
    key: (_s, m) => `${unit}:${m.args[0]}=${m.args[1]}`,
    describe: (s, m) => `${slotOf(s, String(m.args[0]))?.label ?? m.args[0]}: ${m.args[1]}`,
  };
}

/** The sound commits in s (search and gates only, through the module's oracle). */
const soundIn = (unit: UnitId) => (s: G4State): Move[] => openSlots(s, unit).flatMap((x) => [x.right, ...(x.accept ?? [])].map((v) => ({ kind: unit, args: [x.id, v] })));
const isRight = (x: Slot, v: Val) => same(x.right, v) || (x.accept ?? []).some((a) => same(a, v));

export function moduleFor(unit: UnitId, role: SkillModule<G4State>["role"], caption: string, maxDeps = 8): SkillModule<G4State> {
  const ann: Annotation = { goal: `Fill the slot: {0}.`, direction: `Write {1}.`, why: caption };
  return { unit, role, node: unit, moves: [writeSpec(unit, maxDeps)], annotations: { write: ann }, oracle: soundIn(unit) };
}

/** State audit for G3: which slots a commit filled, and their owners. */
export function audit(before: G4State, after: G4State): { kind: string; unit?: UnitId }[] {
  return Object.keys(after.v).filter((k) => !Object.prototype.hasOwnProperty.call(before.v, k)).map((k) => ({ kind: "write", unit: slotOf(before, k)?.unit }));
}

/** The intended solution: fill the open slots in layout order with their right values. */
export function solve(s0: G4State): { moves: Move[]; labels: string[] } {
  let s = s0;
  const moves: Move[] = [], labels: string[] = [];
  for (let guard = 0; guard < 500; guard++) {
    const x = openSlots(s)[0];
    if (!x) break;
    moves.push({ kind: x.unit, args: [x.id, x.right] });
    labels.push(x.label);
    s = { ...s, v: { ...s.v, [x.id]: x.right } };
  }
  return { moves, labels };
}

export function gradeAll(s: G4State): Verdict {
  const slots = plan(s);
  const missing = slots.filter((x) => !filled(s, x.id));
  if (missing.length) return { ok: false, error: `not filled: ${missing[0].label}` };
  const wrong = slots.find((x) => !isRight(x, s.v[x.id]));
  return wrong ? { ok: false, error: `${wrong.label} is not right` } : { ok: true };
}

/** Deterministic generator randomness, seeded per item draw. */
export function rng(seed: number) {
  let a = (seed * 2654435761) >>> 0 || 1;
  const next = () => ((a = (a * 1664525 + 1013904223) >>> 0) / 4294967296);
  return { next, int: (lo: number, hi: number) => lo + Math.floor(next() * (hi - lo + 1)), pick: <T,>(xs: T[]) => xs[Math.floor(next() * xs.length)] };
}
export type Rng = ReturnType<typeof rng>;

export type ItemSpec = {
  id: string;            // "<node>/<item>" as in dag.json
  node: string;
  claim: UnitId | null;  // null for a composition node (the item certifies a combination)
  fmt: string;
  /** Givens for seed 0 (the example in content/grade4/traces.py). */
  example: Record<string, any>;
  /** Draw givens satisfying the item's constraints; return undefined to reject and redraw. */
  draw: (r: Rng) => Record<string, any> | undefined;
  prompt: (g: Record<string, any>) => string;
  show: (s: G4State) => string;
};
export type G4Item = Item<G4State> & { show: (s: G4State) => string; leavesFor: (seed: number) => number; slotsFor: (seed: number) => number };

export function makeItem(sp: ItemSpec): G4Item {
  const givensOf = (seed: number): Record<string, any> => {
    if (seed === 0) return sp.example;
    const r = rng(seed * 7919 + sp.id.length);
    for (let i = 0; i < 10000; i++) { const g = sp.draw(r); if (g) return g; }
    throw new Error(`${sp.id}: generator found no instance for seed ${seed}`);
  };
  const givens = (seed: number): G4State => ({ widget: sp.fmt, g: givensOf(seed), v: {} });
  const scriptFor = (seed: number): ScriptStep[] => {
    const { moves, labels } = solve(givens(seed));
    return moves.map((m, i) => ({ move: m, instructional: true, goal: `Fill ${labels[i]}.`, direction: `Write ${m.args[1]}.` }));
  };
  const slots0 = plan(givens(0));
  const leaves = (seed: number) => { const ps = plan(solvedState(givens(seed))); return ps.filter((x) => !ps.some((y) => y.deps.includes(x.id))).length; };
  const palette = [...new Set(slots0.map((x) => x.unit))];
  return {
    id: sp.id, node: sp.node, claim: sp.claim ?? `${sp.node}`, kind: "gate",
    prompt: sp.prompt(sp.example), promptFor: (seed) => sp.prompt(givensOf(seed)),
    palette, budget: Math.max(...Array.from({ length: 101 }, (_, k) => plan(solvedState(givens(k))).length)), givens, grade: gradeAll, goalLeaves: leaves(0),
    script: scriptFor(0), scriptFor,
    show: sp.show, leavesFor: leaves, slotsFor: (seed) => plan(solvedState(givens(seed))).length,
  };
}
const solvedState = (s: G4State): G4State => { let t = s; for (const m of solve(s).moves) t = { ...t, v: { ...t.v, [String(m.args[0])]: m.args[1] } }; return t; };

// ---------------------------------------------------------------- digits
export const digitsOf = (n: number): number[] => String(n).split("").reverse().map(Number); // ones first
export const PLACE = ["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands", "millions"];
export const fmtNum = (n: number) => n.toLocaleString("en-US");
export const uniq = (xs: Val[]) => [...new Map(xs.map((x) => [String(x), x])).values()];
export const near = (x: number, extra: number[] = []) => uniq([x, ...extra, x + 1, x - 1, x + 10, x - 10].filter((y) => y >= 0)) as number[];
