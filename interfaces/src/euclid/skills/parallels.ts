// Parallels (batch 3): parallels make alternate angles equal, equal alternate angles make lines
// parallel, and finding alternate angles on a transversal. Subject content: the learner does not read this.

import type { SkillModule } from "../../engine/types";
import { answerOracle, answerSpec, inferenceOracle, inferenceSpec, type InferenceDef, type RecognitionDef } from "../kit/ledger";
import { ang, angKey, angPts, between, drawnThrough, fact, onObj, oppositeSides, pt, seg, segPts, type EState } from "../kit/state";

/** The drawn straight object through both points (a transversal or a line), if any. */
const lineThrough = (s: EState, p: string, q: string) => s.objs.find((o) => o.kind !== "circle" && onObj(s, p, o.id) && onObj(s, q, o.id));
/** E lies on the segment named x (one of the given lines): inside it, or at one of its ends (a parallelogram's corner). */
const inside = (s: EState, x: string, E: string) => { const [a, b] = segPts(x); return E === a || E === b || between(s, a, E, b); };
const lineDeps = (s: EState, pts: string[]) =>
  s.objs.filter((o) => o.kind !== "circle").flatMap((o) => pts.filter((p) => onObj(s, p, o.id)).map((p) => `on:${p}:${o.id}`));
/** Segments between points of one line: its ends and the marked point. */
const segsOn = (x: string, E: string) => { const [a, b] = segPts(x); return E === a || E === b ? [x] : [seg(a, b), seg(a, E), seg(E, b)]; };

/** Lines of a parallel statement, ordered so the first holds E and the second F. */
function linesFor(s: EState, f: string, E: string, F: string): [string, string] | null {
  const [x, y] = fact(s, f)!.s;
  if (inside(s, x, E) && inside(s, y, F)) return [x, y];
  if (inside(s, y, E) && inside(s, x, F)) return [y, x];
  return null;
}

export const parAltDef: InferenceDef = {
  // a binding is a crossing pair: E and F on a drawn line, one on each parallel (in either order)
  shape: (s, [f, E, F]) => !!lineThrough(s, E, F) && !!linesFor(s, f, E, F),
  recognizedBy: "rec.alt", unit: "inf.par_alt", kind: "infer.par_alt", slots: ["par", "pt", "pt"], caption: "parallels make alternate angles equal", concl: "ang_eq", maxDeps: 10,
  premiseError: (s, [f, E, F]) => {
    if (!linesFor(s, f, E, F)) return `${E} and ${F} are not where the transversal crosses the two parallels.`;
    if (!lineThrough(s, E, F)) return `No drawn line crosses both parallels at ${E} and ${F}.`;
    return null;
  },
  follows: (s, [f, E, F]) => {
    const [x, y] = linesFor(s, f, E, F)!;
    return segPts(x).filter((P) => P !== E).flatMap((P) => segPts(y).filter((Q) => Q !== F && oppositeSides(s, P, Q, E, F)).map((Q) => [ang(P, E, F), ang(E, F, Q)]));
  },
  conclusionSegs: (s, [f, E, F]) => {
    const ends = fact(s, f)!.s.flatMap((x) => segPts(x));
    // toward the other crossing and toward the transversal's far end: alternate, same-side, corresponding, vertical
    const tr = lineThrough(s, E, F);
    const away = (v: string, w: string) => (tr ? [tr.a, tr.b].filter((p) => p !== w && Math.hypot(pt(s, p).x - pt(s, v).x, pt(s, p).y - pt(s, v).y) < Math.hypot(pt(s, p).x - pt(s, w).x, pt(s, p).y - pt(s, w).y)) : []);
    return [E, F].flatMap((v) => { const w = v === E ? F : E; return ends.filter((P) => P !== v).flatMap((P) => [w, ...away(v, w)].filter((R) => R !== v && R !== P).map((R) => ang(P, v, R))); });
  },
  deps: (s, [f, E, F]) => [`fact:${f}`, ...lineDeps(s, [E, F])],
};

export const altParDef: InferenceDef = {
  // a binding is the two vertices of the statement's angles; the verdict needs no single drawn object
  // through both (one may be on a segment produced), so neither does the shape (review of batch C)
  shape: (s, [f, E, F]) => { const v = fact(s, f)!.s.map((x) => angPts(x)[1]); return v.includes(E) && v.includes(F) && E !== F; },
  recognizedBy: "rec.alt", unit: "inf.alt_par", kind: "infer.alt_par", slots: ["afact", "pt", "pt"], caption: "equal alternate angles make lines parallel", concl: "par", maxDeps: 10,
  premiseError: (s, [f, E, F]) => {
    const [a1, a2] = fact(s, f)!.s.map(angPts);
    const at = (a: string[], v: string, w: string) => a[1] === v && (a[0] === w || a[2] === w);
    const [g1, g2] = at(a1, E, F) && at(a2, F, E) ? [a1, a2] : at(a2, E, F) && at(a1, F, E) ? [a2, a1] : [null, null];
    if (!g1 || !g2) return `The equal angles are not one at ${E} and one at ${F}, each turning on ${E}${F}.`;
    const P = g1[0] === F ? g1[2] : g1[0], Q = g2[0] === E ? g2[2] : g2[0];
    if (!oppositeSides(s, P, Q, E, F)) return "The two angles are on the same side of the transversal, so they are not alternate.";
    if (!lineFor(s, E, P) || !lineFor(s, F, Q)) return `The angles' other arms are not lines through ${E} and ${F}.`;
    return null;
  },
  follows: (s, [f, E, F]) => {
    const [a1, a2] = fact(s, f)!.s.map(angPts);
    const [g1, g2] = a1[1] === E ? [a1, a2] : [a2, a1];
    const P = g1[0] === F ? g1[2] : g1[0], Q = g2[0] === E ? g2[2] : g2[0];
    const l1 = lineFor(s, E, P)!, l2 = lineFor(s, F, Q)!;
    return segsOn(l1, E).flatMap((x) => segsOn(l2, F).map((y) => [x, y]));
  },
  conclusionSegs: (s, [, E, F]) => [...new Set(s.objs.filter((o) => o.kind === "seg" && (onObj(s, E, o.id) || onObj(s, F, o.id))).flatMap((o) => {
    const inner = onObj(s, E, o.id) ? E : F;
    return o.a === inner || o.b === inner ? [seg(o.a, o.b)] : segsOn(seg(o.a, o.b), inner);
  }))],
  deps: (s, [f, E, F]) => [`fact:${f}`, ...lineDeps(s, [E, F])],
};
/** The line the arm EP runs along: the drawn segment that E lies strictly inside and P is an end of, or
 *  else the drawn arm EP itself (I.27 needs only straight lines; the arm need not run on past E). */
function lineFor(s: EState, E: string, P: string): string | null {
  const o = s.objs.find((o) => o.kind === "seg" && (o.a === P || o.b === P) && between(s, o.a, E, o.b));
  return o ? seg(o.a, o.b) : drawnThrough(s, E, P) ? seg(E, P) : null;
}

/** Same angle as drawn: same vertex, same two ray directions. */
function sameAngle(s: EState, x: string, y: string): boolean {
  const [a, v, b] = angPts(x), [c, w, d] = angPts(y);
  if (v !== w) return false;
  const dir = (p: string) => { const P = pt(s, p), V = pt(s, v), L = Math.hypot(P.x - V.x, P.y - V.y); return [(P.x - V.x) / L, (P.y - V.y) / L]; };
  const same = (p: string, q: string) => { const [u1, u2] = dir(p), [w1, w2] = dir(q); return Math.abs(u1 - w1) < 1e-6 && Math.abs(u2 - w2) < 1e-6; };
  return (same(a, c) && same(b, d)) || (same(a, d) && same(b, c));
}

/** A question names an angle at one crossing V between a line end P and the other crossing W. */
function crossingOf(s: EState, q: string) {
  const [a, V, b] = angPts(q);
  const W = [a, b].find((p) => pt(s, p).on.length >= 2)!, P = W === a ? b : a;
  const tr = lineThrough(s, V, W)!;
  const d = (p: string, q: string) => Math.hypot(pt(s, p).x - pt(s, q).x, pt(s, p).y - pt(s, q).y);
  const at = (X: string, Y: string) => ({
    line: s.objs.find((o) => o.kind === "seg" && o.id !== tr.id && onObj(s, X, o.id))!,
    // the transversal's end on X's side (order along a drawn line, read off the figure)
    beyond: [tr.a, tr.b].find((p) => d(p, X) < d(p, Y))!,
  });
  return { V, W, P, atV: at(V, W), atW: at(W, V) };
}

/** Find the angle alternate to a given one (the transversal crosses two lines at E and F). */
export const recAltDef: RecognitionDef = {
  unit: "rec.alt", kind: "pick.alt", caption: "alternate angle", question: ([q]) => `The angle alternate to ∠${q}:`,
  // Every angle at either crossing between the line there and the transversal, one name per angle:
  // the alternate one and the confusable ones (vertical, corresponding, same-side interior).
  options: (s, [q]) => {
    const { V, W, atV, atW } = crossingOf(s, q);
    const opts: string[] = [];
    for (const [X, Y, at] of [[V, W, atV], [W, V, atW]] as const)
      for (const P of [at.line.a, at.line.b]) for (const R of [Y, at.beyond]) opts.push(ang(P, X, R));
    return opts.filter((x) => !sameAngle(s, x, q));
  },
  correct: (s, [q], ans) => {
    const { V, W, P, atW } = crossingOf(s, q);
    const Q = [atW.line.a, atW.line.b].find((x) => oppositeSides(s, P, x, V, W))!;
    return sameAngle(s, ans, ang(Q, W, V));
  },
  keyOf: (s, ans) => angKey(s, ans),
};

const mod = (def: InferenceDef, ann: { goal: string; direction: string; why: string }, extra: string): SkillModule<EState> => ({
  unit: def.unit, role: "infer", node: `gate:${def.unit}`, moves: [inferenceSpec(def)], oracle: inferenceOracle(def),
  annotations: { "state with reason": { ...ann, direction: ann.direction.replace("{caption}", def.caption) } },
  explain: (_s, _m, v) => `${v.error ?? ""} ${extra}`.trim(),
});
export const PAR_ALT = mod(parAltDef, {
  goal: "Say what the parallels give at the two crossings.",
  direction: "Tap the card '{caption}', tap the parallel statement, then the crossing on the first line and the crossing on the second, then name the two angles.",
  why: "A line falling on two parallels makes the alternate angles equal.",
}, "Alternate angles are on opposite sides of the transversal, each between it and one of the parallels.");
export const ALT_PAR = mod(altParDef, {
  goal: "Say what the equal angles show about the two lines.",
  direction: "Tap the card '{caption}', tap the equality, then the two crossings, then name the two lines.",
  why: "If a line falling on two lines makes the alternate angles equal, the two lines are parallel.",
}, "The equal angles must be alternate: at the two crossings, on opposite sides of the transversal.");
const pickAlt = answerSpec(recAltDef);
export const REC_ALT: SkillModule<EState> = {
  unit: "rec.alt", role: "recognize", node: "gate:rec.alt", moves: [pickAlt], oracle: answerOracle(pickAlt),
  annotations: { "pick answer": {
    goal: "Find the angle alternate to the one asked about.",
    direction: "Tap the angle on the other side of the transversal, at the other crossing, between the transversal and the other line.",
    why: "Alternate angles lie between the two lines, on opposite sides of the line that crosses them.",
  } },
  explain: (_s, _m, v) => `${v.error ?? ""} Alternate angles are inside the two lines and on opposite sides of the transversal.`.trim(),
};
export const PARALLEL_SKILLS = [PAR_ALT, ALT_PAR, REC_ALT];
