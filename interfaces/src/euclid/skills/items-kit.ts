// Shared helpers for gate items: givens, jitter for fresh seeds, script steps, strict grading.
// Subject content: the learner does not read this.

import type { Move, ScriptStep, Verdict } from "../../engine/types";
import { rng, type XY } from "../kit/geom";
import { type EState, type Fact, type FactKind, type Obj, type Pt } from "../kit/state";

export type GivenPt = { id: string; at: XY; on?: string[] };
export function givens(pts: GivenPt[], objs: Omit<Obj, "id">[], facts: ([string, string] | { kind: FactKind; s: string[] })[] = []): EState {
  const o: Obj[] = objs.map((x, i) => ({ ...x, id: `o${i + 1}` }));
  const p: Pt[] = pts.map((g) => ({ id: g.id, x: g.at.x, y: g.at.y, on: [...(g.on ?? [])] }));
  for (const ob of o) for (const d of ob.kind === "seg" ? [ob.a, ob.b] : [ob.b]) {
    const q = p.find((x) => x.id === d)!;
    if (!q.on.includes(ob.id)) q.on.push(ob.id);
  }
  const f: Fact[] = facts.map((x, i) => {
    const t = Array.isArray(x) ? { kind: "seg_eq" as FactKind, s: x } : x;
    return { id: `f${i + 1}`, s: t.kind === "right" ? [...t.s] : [...t.s].sort(), kind: t.kind === "seg_eq" ? undefined : t.kind, rule: "given", prem: [], sound: true, given: true };
  });
  return { pts: p, objs: o, facts: f, nObj: o.length, nFact: f.length };
}

export const polar = (c: XY, r: number, deg: number): XY => ({ x: c.x + r * Math.cos((deg * Math.PI) / 180), y: c.y + r * Math.sin((deg * Math.PI) / 180) });
/** Seed 0 is the canonical figure; other seeds jitter it (fresh givens for replay, §7.9 item 9). */
export const jitter = (seed: number) => {
  const r = rng(seed * 7919 + 1);
  return (v: number, amp: number) => (seed === 0 ? v : v + (r() * 2 - 1) * amp);
};
export const mv = (kind: string, ...args: (string | number)[]): Move => ({ kind, args });
export const step = (move: Move, instructional = true, extra: Partial<ScriptStep> = {}): ScriptStep => ({ move, instructional, ...extra });
export const need = (ok: boolean, error: string): Verdict => (ok ? { ok: true } : { ok: false, error });
/** A written proof with a false line fails, whatever else it shows (review P3). */
export const strict = (grade: (s: EState) => Verdict) => (s: EState): Verdict =>
  s.facts.some((f) => !f.sound) ? { ok: false, error: "A stated line does not follow." } : grade(s);
export const g = (goal: string, direction?: string, why?: string): Partial<ScriptStep> => ({ goal, direction, why });

