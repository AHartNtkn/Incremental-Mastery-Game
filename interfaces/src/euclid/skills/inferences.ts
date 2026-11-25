// Segment-equality inference modules of the first slice. Subject content:
// the learner does not read this (decision 2026-11-25).

import type { SkillModule } from "../../engine/types";
import { inferenceOracle, inferenceSpec, rejectOracle, rejectSpec, type InferenceDef } from "../kit/ledger";
import { between, fact, obj, onObj, seg, segPts, type EState } from "../kit/state";

const segsAmong = (ids: string[]) => {
  const u = [...new Set(ids)].sort();
  return u.flatMap((a, i) => u.slice(i + 1).map((b) => a + b));
};

export const radiiDef: InferenceDef = {
  unit: "inf.radii", kind: "infer.radii", slots: ["circle", "pt", "pt"], caption: "radii of one circle",
  premiseError: (s, [c, x, y]) => {
    for (const p of [x, y]) if (!onObj(s, p, c)) return `${p} is not marked on that circle.`;
    return null;
  },
  follows: (s, [c, x, y]) => {
    const O = obj(s, c)!.a;
    return x === O || y === O ? [] : [[seg(O, x), seg(O, y)]];
  },
  conclusionSegs: (s, [c, x, y]) => segsAmong([obj(s, c)!.a, x, y]),
  deps: (_s, [c, x, y]) => [`obj:${c}`, `on:${x}:${c}`, `on:${y}:${c}`],
};

export const transDef: InferenceDef = {
  unit: "inf.trans_seg", kind: "infer.trans", slots: ["fact", "fact"], caption: "equal to the same are equal",
  premiseError: (s, [f1, f2]) => {
    const a = fact(s, f1)!.s, b = fact(s, f2)!.s;
    return a.some((x) => b.includes(x)) ? null : "These two statements share no segment.";
  },
  follows: (s, [f1, f2]) => {
    const a = fact(s, f1)!.s, b = fact(s, f2)!.s;
    const out: [string, string][] = [];
    for (const z of a) if (b.includes(z)) {
      const p = a[0] === z ? a[1] : a[0], q = b[0] === z ? b[1] : b[0];
      if (p !== q) out.push([p, q]);
    }
    return out;
  },
  conclusionSegs: (s, [f1, f2]) => [...new Set([...fact(s, f1)!.s, ...fact(s, f2)!.s])],
  deps: (_s, [f1, f2]) => [`fact:${f1}`, `fact:${f2}`],
};

/** Equals from equals (segments): wholes DL = DG, parts DA = DB, A between D and L, B between D and G ⇒ AL = BG. */
function subFollows(s: EState, wholes: string, parts: string): [string, string][] {
  const W = fact(s, wholes)!.s, P = fact(s, parts)!.s;
  const out: [string, string][] = [];
  const [w1, w2] = W.map(segPts), [p1, p2] = P.map(segPts);
  for (const D of w1) {
    if (!w2.includes(D) || !p1.includes(D) || !p2.includes(D)) continue;
    const L = w1.find((x) => x !== D)!, G = w2.find((x) => x !== D)!;
    const A = p1.find((x) => x !== D)!, B = p2.find((x) => x !== D)!;
    for (const [a, b] of [[A, B], [B, A]]) if (between(s, D, a, L) && between(s, D, b, G)) out.push([seg(a, L), seg(b, G)]);
  }
  return out;
}

export const subDef: InferenceDef = {
  unit: "inf.sub_seg", kind: "infer.sub", slots: ["fact", "fact"], caption: "equals from equals", maxDeps: 12,
  premiseError: () => null,
  follows: (s, [f1, f2]) => [...subFollows(s, f1, f2), ...subFollows(s, f2, f1)],
  conclusionSegs: (s, [f1, f2]) => segsAmong([...fact(s, f1)!.s, ...fact(s, f2)!.s].join("").split("")),
  // the betweenness it reads is enabled by the objects and marks of the four points (review S1)
  deps: (s, [f1, f2]) => [`fact:${f1}`, `fact:${f2}`, ...betweenDeps(s, f1, f2)],
};

function betweenDeps(s: EState, f1: string, f2: string): string[] {
  const pts = new Set([...fact(s, f1)!.s, ...fact(s, f2)!.s].join("").split(""));
  return s.objs.filter((o) => o.kind !== "circle").flatMap((o) => [...pts].filter((p) => onObj(s, p, o.id)).map((p) => `on:${p}:${o.id}`));
}

const inferenceModule = (def: InferenceDef, node: string, ann: { goal: string; direction: string; why: string }, explainExtra = ""): SkillModule<EState> => ({
  unit: def.unit, role: "infer", node, moves: [inferenceSpec(def)], oracle: inferenceOracle(def),
  annotations: { "state with reason": { ...ann, direction: ann.direction.replace("{caption}", def.caption) } },
  explain: (_s, _m, v) => `${v.error ?? ""} ${explainExtra}`.trim(),
});

/** The rule shelf, declared once (theory/25 C3). A card is on the menu when it has a type-correct
 *  binding in the current state; each foil names the confusion picking it would show. */
export const RULES_MENU = {
  site: "rules",
  options: ["inf.radii", "inf.trans_seg", "inf.sub_seg", "tool.equilateral", "inf.straight", "inf.sub_sum", "inf.sum_ang", "inf.right_eq", "inf.equal_supp_right", "inf.par_alt", "inf.alt_par", "inf.asa_side", "inf.ext_gt", "inf.whole_gt", "inf.eq_gt", "inf.contra", "inf.cong_area", "inf.sub_area", "inf.sas_side", "inf.sas_ang", "inf.sss_ang", "inf.side_ang_gt", "inf.ang_side_gt"],
  foils: {
    "inf.radii": "treating any two segments from one point as radii, without a circle through both ends",
    "inf.trans_seg": "chaining two equalities that share no segment",
    "inf.sub_seg": "taking away parts that do not start at the shared end or do not lie along the wholes",
    "tool.equilateral": "reading equal sides off a triangle that was not built with the construction",
    "inf.straight": "reading two angles as making two right angles when they do not stand on one straight line at one point",
    "inf.sub_sum": "equating the left-over angles of two sums that share no angle",
    "inf.sum_ang": "replacing an angle of a sum by one that is not shown equal to it",
    "inf.right_eq": "equating angles that are not both shown right",
    "inf.equal_supp_right": "calling an angle right when the equal angles are not the two parts of one straight angle",
    "inf.par_alt": "taking angles on the same side of the transversal, or corresponding angles, as the alternate pair",
    "inf.alt_par": "concluding parallels from equal angles that are not alternate",
    "inf.asa_side": "using two angles and a side that does not join them, or matching the triangles in the wrong order",
    "inf.ext_gt": "comparing the exterior angle with the interior angle next to it",
    "inf.whole_gt": "calling a part greater than its whole",
    "inf.eq_gt": "substituting a segment not shown equal, or turning the inequality around",
    "inf.contra": "claiming a contradiction from an equality and an inequality about different parts",
    "inf.cong_area": "claiming equal areas from two sides and an angle not between them",
    "inf.sub_area": "taking away parts that are not cut from their wholes along a side",
    "inf.sas_side": "using an angle that is not between the two equal sides",
    "inf.sas_ang": "using an angle that is not between the two equal sides, or pairing angles that are not opposite matching sides",
    "inf.sss_ang": "pairing angles that are not opposite matching sides",
    "inf.side_ang_gt": "putting the greater angle at an end of the greater side instead of opposite it",
    "inf.ang_side_gt": "taking an arm of the greater angle as the greater side instead of the side opposite it",
  },
  responseModel: "A player who wants a rule that is not on the shelf commits the closest card or no statement; both are scored as errors of the chosen card.",
};

export const RADII_BASE = inferenceModule(radiiDef, "gate:inf.radii", {
  goal: "Show two segments are equal.",
  direction: "Drag the card '{caption}' to the ledger, tap the circle and the two points on it, then name {3} and {4}.",
  why: "Every point marked on a circle is the same distance from its centre as the point it was drawn through.",
}, "A radius runs from the circle's centre to a point marked on that circle.");
export const RADII: SkillModule<EState> = { ...RADII_BASE, menus: [RULES_MENU] };

export const TRANS = inferenceModule(transDef, "gate:inf.trans_seg", {
  goal: "Combine two statements that share a segment.",
  direction: "Drag the card '{caption}' to the ledger, tap the two statements, then name {2} and {3}.",
  why: "Two segments each equal to the same segment are equal to each other.",
}, "The two statements must share one segment; the conclusion pairs the other two.");

export const SUB = inferenceModule(subDef, "gate:inf.sub_seg", {
  goal: "Take equal parts from equal wholes.",
  direction: "Drag the card '{caption}' to the ledger, tap the statement about the wholes and the one about the parts, then name {2} and {3}.",
  why: "If equal parts are cut from equal wholes starting at the same end, the remainders are equal.",
}, "The wholes and the parts must start at the same point, and each part must lie along its whole.");

/** Rejecting the radii rule for a statement it does not give (judge-not[inf.radii]). */
const rejectRadii = rejectSpec(radiiDef);
export const JUDGE_NOT_RADII: SkillModule<EState> = {
  unit: rejectRadii.unit, role: "recognize", node: "gate:judge-not[inf.radii]", moves: [rejectRadii], oracle: rejectOracle(rejectRadii),
  annotations: { "reject rule": {
    goal: "Decide whether this statement is two radii of one circle.",
    direction: "Tap 'not radii of one circle' beside the statement.",
    why: "Two segments are radii of one circle only when they start at that circle's centre and both other ends are marked on it.",
  } },
  explain: (_s, _m, v) => `${v.error ?? ""} Radii start at the centre and end at points marked on that circle.`.trim(),
};
