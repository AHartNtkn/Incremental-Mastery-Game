// The day's plan: FSRS-6's own schedule at its published default desired retention (the constraints file (removed 2026-12-07; see git history) K3;
// decisions 2026-12-07 "The schedule does not plan around how long a player studies" and "Scheduling is
// FSRS-6's own, with nothing of ours over it"; note 153). A unit is due on the day its interval since its last
// practice runs out (memory.ts nextInterval); the day's reviews retrieve every due unit, and every ready lesson
// is offered. Nothing depends on the player's minutes: a player who does fewer reviews than are due bears it.

import { RHO, S0, nextInterval, recall, sLapse, sSuccess } from "./memory";
import type { Memory } from "./memory";
import type { Node } from "../content/schema";

export type Action = { kind: "review" | "lesson"; node: number };

export class Model {
  readonly N: number;
  readonly units: string[];
  readonly unitIdx = new Map<string, number>();
  readonly own: number[];
  readonly K: number[][];
  readonly OLD: number[][];
  readonly PRE: number[][];
  /** Per node, the sets of skills one of which must also be learned before its lesson opens, where none of its
   *  problems can be posed with its prerequisites alone (Node.opens; design.md A5); empty where it opens with them. */
  readonly OPENS: number[][][];
  /** The own units of every skill below each node (its prerequisites, transitively): all must be mastered
   *  before its lesson is offered (design.md "Philosophy: mastery learning", the frontier). */
  readonly BELOW: number[][];
  constructor(readonly nodes: Node[]) {
    this.N = nodes.length;
    const units: string[] = [];
    const add = (u: string) => {
      if (!this.unitIdx.has(u)) {
        this.unitIdx.set(u, units.length);
        units.push(u);
      }
      return this.unitIdx.get(u)!;
    };
    nodes.forEach((n) => add(n.unit));
    nodes.forEach((n) => n.components.forEach(add));
    this.units = units;
    const idx = new Map(nodes.map((n, i) => [n.id, i]));
    this.own = nodes.map((n) => this.unitIdx.get(n.unit)!);
    this.K = nodes.map((n) => [...new Set([this.unitIdx.get(n.unit)!, ...n.components.map((c) => this.unitIdx.get(c)!)])]);
    this.OLD = this.K.map((k, i) => k.filter((u) => u !== this.own[i]));
    this.PRE = nodes.map((n) => n.prereqs.map((p) => idx.get(p)!));
    this.OPENS = nodes.map((n) => (n.opens ?? []).map((set) => set.map((p) => idx.get(p)!)));
    const below: (Set<number> | undefined)[] = [];
    const visit = (i: number): Set<number> => below[i] ??= new Set(this.PRE[i].flatMap((p) => [this.own[p], ...visit(p)]));
    this.BELOW = nodes.map((_, i) => [...visit(i)]);
  }
}

export class SimState {
  /** mastered: the unit's skill is mastered (memory.ts SkillMem); the frontier needs every prerequisite mastered. */
  constructor(public learned: Uint8Array, public s: Float64Array, public last: Float64Array, public t: number,
    public mastered: Uint8Array = new Uint8Array(learned.length)) {}
  static from(model: Model, mem: Memory, t: number): SimState {
    const U = model.units.length;
    const st = new SimState(new Uint8Array(U), new Float64Array(U).fill(1), new Float64Array(U), t);
    model.units.forEach((u, k) => {
      const m = mem[u];
      if (m) {
        st.learned[k] = 1;
        st.mastered[k] = m.mastered ? 1 : 0;
        st.s[k] = m.s;
        st.last[k] = m.last;
      }
    });
    return st;
  }
  copy(): SimState {
    return new SimState(this.learned.slice(), this.s.slice(), this.last.slice(), this.t, this.mastered.slice());
  }
  R(t = this.t): Float64Array {
    const r = new Float64Array(this.s.length);
    for (let u = 0; u < r.length; u++) r[u] = this.learned[u] ? recall(this.s[u], t - this.last[u]) : 0;
    return r;
  }
}

export const nodeLearned = (m: Model, st: SimState, i: number) => st.learned[m.own[i]] === 1;

export function skillP(m: Model, st: SimState, t = st.t): Float64Array {
  const r = st.R(t);
  const P = new Float64Array(m.N);
  for (let i = 0; i < m.N; i++) {
    if (!nodeLearned(m, st, i)) continue;
    let p = 1;
    for (const u of m.K[i]) p *= r[u];
    P[i] = p;
  }
  return P;
}

/** Whether some problem of node i's lesson can be posed: beyond its prerequisites, every skill of one of its
 *  OPENS sets learned (a problem is posed once the player has learned every skill it needs, design.md A5). */
export const opens = (m: Model, st: SimState, i: number) => !m.OPENS[i].length || m.OPENS[i].some((set) => set.every((p) => nodeLearned(m, st, p)));

export function frontier(m: Model, st: SimState): number[] {
  const out: number[] = [];
  for (let i = 0; i < m.N; i++) if (!nodeLearned(m, st, i) && m.BELOW[i].every((u) => st.mastered[u] === 1) && opens(m, st, i)) out.push(i);
  return out;
}

export function readiness(m: Model, i: number, r: Float64Array): number {
  let p = RHO;
  for (const u of m.OLD[i]) p *= r[u];
  return p;
}

/** Simulate one day of actions under the model (sampled outcomes). The day's practice is placed at its end
 *  (t + 1): each retrieval and lesson is judged by the recall then, and stamps t + 1, so practice on
 *  consecutive days is one day apart and the next morning starts fresh (decision 2026-12-07 "Practice is
 *  judged at the end of its day"; note 41's day integral of the day itself uses the morning state). */
export function applyDay(m: Model, st: SimState, actions: Action[], rng: () => number): void {
  const t = st.t;
  const r = st.R(t + 1);
  const explicit = new Set<number>(), implicit = new Set<number>(), lessons: number[] = [];
  for (const a of actions) {
    if (a.kind === "review") {
      if (nodeLearned(m, st, a.node)) explicit.add(m.own[a.node]);
      for (const u of m.OLD[a.node]) if (st.learned[u]) implicit.add(u);
    } else {
      for (const u of m.OLD[a.node]) implicit.add(u);
      lessons.push(a.node);
    }
  }
  const lessonUnits = new Set(lessons.map((i) => m.own[i]));
  for (const i of lessons) {
    if (nodeLearned(m, st, i)) continue;
    if (rng() < readiness(m, i, r)) {
      const u = m.own[i];
      st.learned[u] = 1;
      st.s[u] = S0;
      st.last[u] = t + 1;
    }
  }
  for (const u of new Set([...explicit, ...implicit])) {
    if (lessonUnits.has(u) || !st.learned[u] || st.last[u] === t + 1) continue;
    // the model's reviews are Good: a success masters, a failure takes mastery away (a lesson is taught, so never)
    const ok = rng() < r[u];
    st.s[u] = ok ? sSuccess(st.s[u], r[u]) : Math.min(st.s[u], sLapse(st.s[u], r[u]));
    st.mastered[u] = ok ? 1 : 0;
    st.last[u] = t + 1;
  }
  st.t = t + 1;
}


/** Units due at the start of day st.t: learned, and their FSRS-6 interval since the last practice has run out. */
export function dueUnits(st: SimState): Set<number> {
  const due = new Set<number>();
  for (let u = 0; u < st.learned.length; u++) if (st.learned[u] && st.t >= st.last[u] + nextInterval(st.s[u])) due.add(u);
  return due;
}

/** The day's reviews: every learned skill whose own unit FSRS-6 has due (design.md "When reviews come up": every
 *  review that's due is offered, with no scheduling rules of our own). */
export function dueReviews(m: Model, st: SimState): Action[] {
  const due = dueUnits(st);
  return [...Array(m.N).keys()].filter((i) => nodeLearned(m, st, i) && due.has(m.own[i])).map((node): Action => ({ kind: "review", node }));
}

/** The day's plan: every due review, and every lesson available (the frontier). */
export function planDay(m: Model, st: SimState): Action[] {
  return [...dueReviews(m, st), ...frontier(m, st).map((node): Action => ({ kind: "lesson", node }))];
}

/** Days from the start of day st.t until each learned node's own unit is next due (0 = due today), with no
 *  further practice: FSRS-6's interval from its last practice. */
export function nextDueDays(m: Model, st: SimState): Map<number, number> {
  const out = new Map<number, number>();
  for (let i = 0; i < m.N; i++) if (nodeLearned(m, st, i)) {
    const u = m.own[i];
    out.set(i, Math.max(0, st.last[u] + nextInterval(st.s[u]) - st.t));
  }
  return out;
}

export function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Rollout k's random stream: common random numbers across candidates. */
