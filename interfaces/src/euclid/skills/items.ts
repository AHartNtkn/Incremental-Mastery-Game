// Gate items of the first slice, with their annotated solution scripts.
// Subject content: the learner does not read this (decision 2026-11-25).

import type { Item, Move, ScriptStep, Verdict } from "../../engine/types";
import { rng, type XY } from "../kit/geom";
import { hasFact, seg, type EState, type Fact, type Obj, type Pt } from "../kit/state";

type GivenPt = { id: string; at: XY; on?: string[] };
function givens(pts: GivenPt[], objs: Omit<Obj, "id">[], facts: [string, string][] = []): EState {
  const o: Obj[] = objs.map((x, i) => ({ ...x, id: `o${i + 1}` }));
  const p: Pt[] = pts.map((g) => ({ id: g.id, x: g.at.x, y: g.at.y, on: [...(g.on ?? [])] }));
  for (const ob of o) for (const d of ob.kind === "seg" ? [ob.a, ob.b] : [ob.b]) {
    const q = p.find((x) => x.id === d)!;
    if (!q.on.includes(ob.id)) q.on.push(ob.id);
  }
  const f: Fact[] = facts.map(([a, b], i) => ({ id: `f${i + 1}`, s: [a, b].sort() as [string, string], rule: "given", prem: [], sound: true, given: true }));
  return { pts: p, objs: o, facts: f, nObj: o.length, nFact: f.length };
}

const polar = (c: XY, r: number, deg: number): XY => ({ x: c.x + r * Math.cos((deg * Math.PI) / 180), y: c.y + r * Math.sin((deg * Math.PI) / 180) });
/** Seed 0 is the canonical figure; other seeds jitter it (fresh givens for replay, §7.9 item 9). */
const jitter = (seed: number) => {
  const r = rng(seed * 7919 + 1);
  return (v: number, amp: number) => (seed === 0 ? v : v + (r() * 2 - 1) * amp);
};
const mv = (kind: string, ...args: (string | number)[]): Move => ({ kind, args });
const step = (move: Move, instructional = true, extra: Partial<ScriptStep> = {}): ScriptStep => ({ move, instructional, ...extra });
const need = (ok: boolean, error: string): Verdict => (ok ? { ok: true } : { ok: false, error });

export const radiiGate: Item<EState> = {
  id: "radii-gate", node: "gate:inf.radii", claim: "inf.radii", kind: "gate",
  prompt: "Show that AB = AE.",
  palette: ["inf.radii"], budget: 2, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), A = { x: j(190, 20), y: j(220, 20) }, r = j(110, 15), C = { x: j(430, 20), y: j(230, 20) }, r2 = j(80, 10);
    return givens(
      [{ id: "A", at: A }, { id: "B", at: polar(A, r, j(10, 15)) }, { id: "C", at: C }, { id: "D", at: polar(C, r2, j(200, 15)) },
       { id: "E", at: polar(A, r, j(120, 20)), on: ["o1"] }, { id: "F", at: polar(C, r2, j(60, 20)), on: ["o2"] },
       { id: "G", at: polar(A, r * 0.62, j(250, 20)) }],
      [{ kind: "circle", a: "A", b: "B" }, { kind: "circle", a: "C", b: "D" }],
    );
  },
  grade: (s) => need(hasFact(s, "AB", "AE"), "AB = AE is not yet shown by a sound statement."),
  script: [step(mv("infer.radii", "o1", "B", "E", "AB", "AE"))],
};

export const transGate: Item<EState> = {
  id: "trans-gate", node: "gate:inf.trans_seg", claim: "inf.trans_seg", kind: "gate",
  prompt: "Show that AB = EF.",
  palette: ["inf.trans_seg"], budget: 2, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed), P = (x: number, y: number) => ({ x: j(x, 15), y: j(y, 15) });
    return givens(
      [{ id: "A", at: P(80, 90) }, { id: "B", at: P(220, 70) }, { id: "C", at: P(300, 160) }, { id: "D", at: P(420, 120) },
       { id: "E", at: P(90, 300) }, { id: "F", at: P(230, 330) }, { id: "G", at: P(330, 300) }, { id: "H", at: P(470, 340) }],
      [{ kind: "seg", a: "A", b: "B" }, { kind: "seg", a: "C", b: "D" }, { kind: "seg", a: "E", b: "F" }, { kind: "seg", a: "G", b: "H" }],
      [["AB", "CD"], ["EF", "CD"], ["GH", "AB"]],
    );
  },
  grade: (s) => need(hasFact(s, "AB", "EF"), "AB = EF is not yet shown by a sound statement."),
  script: [step(mv("infer.trans", "f1", "f2", "AB", "EF"))],
};

const equilateralDone = (s: EState, a: string, b: string): Verdict => {
  for (const r of s.pts) {
    if (r.id === a || r.id === b) continue;
    const drawn = (p: string) => s.objs.some((o) => o.kind === "seg" && seg(o.a, o.b) === seg(p, r.id));
    if (drawn(a) && drawn(b) && hasFact(s, seg(a, b), seg(a, r.id)) && hasFact(s, seg(a, b), seg(b, r.id)) && hasFact(s, seg(a, r.id), seg(b, r.id)))
      return { ok: true };
  }
  return { ok: false, error: `No triangle on ${a}${b} is drawn with all three sides shown equal.` };
};

export const equilateralGate: Item<EState> = {
  id: "equilateral-gate", node: "equilateral-on-segment", claim: "tool.equilateral", kind: "gate",
  prompt: "Construct an equilateral triangle on AB, and show its three sides are equal.",
  palette: ["inf.radii", "inf.trans_seg"], budget: 8, goalLeaves: 5,
  givens: (seed) => {
    const j = jitter(seed);
    return givens([{ id: "A", at: { x: j(250, 40), y: j(260, 30) } }, { id: "B", at: { x: j(390, 40), y: j(255, 30) } }], [{ kind: "seg", a: "A", b: "B" }]);
  },
  grade: (s) => equilateralDone(s, "A", "B"),
  script: [
    step(mv("circle", "A", "B")), step(mv("circle", "B", "A")), step(mv("mark", "o2", "o3", 0)),
    step(mv("join", "A", "C")), step(mv("join", "B", "C")),
    step(mv("infer.radii", "o2", "B", "C", "AB", "AC")), step(mv("infer.radii", "o3", "A", "C", "AB", "BC")),
    step(mv("infer.trans", "f1", "f2", "AC", "BC")),
  ],
};

export const copySegmentGate: Item<EState> = {
  id: "copy-segment-gate", node: "copy-segment-to-point", claim: "tool.copy", kind: "gate",
  prompt: "Place at A a segment equal to BC, and show it is equal.",
  palette: ["inf.radii", "inf.trans_seg", "inf.sub_seg", "tool.equilateral"], budget: 12, goalLeaves: 1,
  givens: (seed) => {
    const j = jitter(seed);
    return givens([{ id: "A", at: { x: j(250, 25), y: j(300, 25) } }, { id: "B", at: { x: j(330, 20), y: j(250, 20) } }, { id: "C", at: { x: j(420, 25), y: j(310, 25) } }],
      [{ kind: "seg", a: "B", b: "C" }]);
  },
  grade: (s) => need(s.pts.some((L) => L.id !== "A" && hasFact(s, seg("A", L.id), "BC")), "No segment at A is yet shown equal to BC."),
  script: [
    step(mv("join", "A", "B")), step(mv("cite.equilateral", "A", "B", 0)),
    step(mv("extend", "D", "A")), step(mv("extend", "D", "B")),
    step(mv("circle", "B", "C")), step(mv("mark", "o6", "o7", 0)),
    step(mv("circle", "D", "E")), step(mv("mark", "o5", "o8", 0)),
    step(mv("infer.radii", "o7", "C", "E", "BC", "BE")), step(mv("infer.radii", "o8", "E", "F", "DE", "DF")),
    step(mv("infer.sub", "f3", "f5", "AF", "BE")), step(mv("infer.trans", "f4", "f6", "AF", "BC")),
  ],
};

export const SLICE_ITEMS = [radiiGate, transGate, equilateralGate, copySegmentGate];
