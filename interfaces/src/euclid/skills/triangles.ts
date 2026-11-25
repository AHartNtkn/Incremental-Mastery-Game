// Triangles (batch 4): ASA (remaining sides equal), finding a pair of triangles that matches SAS,
// SSS or ASA data, judging whether such data are present, and matching a triangle with itself.
// Data are the marked equalities, given as statements. Subject content: the learner does not read this.

import type { SkillModule } from "../../engine/types";
import { answerOracle, answerSpec, inferenceOracle, inferenceSpec, type InferenceDef, type RecognitionDef } from "../kit/ledger";
import { ang, drawnThrough, fact, hasStmt, ptKey, seg, type EState } from "../kit/state";

export type Criterion = "sas" | "sss" | "asa";
const PERMS = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
const eqSeg = (s: EState, x: string, y: string) => x === y || hasStmt(s, "seg_eq", [x, y]);
const eqAng = (s: EState, x: string, y: string) => x === y || hasStmt(s, "ang_eq", [x, y]);

/** The criteria the given statements satisfy for P (in order) matched to Q (in order). */
export function criteriaFor(s: EState, P: string, Q: string): Set<Criterion> {
  const side = (i: number, j: number) => eqSeg(s, seg(P[i], P[j]), seg(Q[i], Q[j]));
  const angle = (i: number) => { const [j, k] = [0, 1, 2].filter((x) => x !== i); return eqAng(s, ang(P[j], P[i], P[k]), ang(Q[j], Q[i], Q[k])); };
  const out = new Set<Criterion>();
  for (const i of [0, 1, 2]) { const [j, k] = [0, 1, 2].filter((x) => x !== i); if (angle(i) && side(i, j) && side(i, k)) out.add("sas"); }
  if (side(0, 1) && side(1, 2) && side(0, 2)) out.add("sss");
  for (const [i, j] of [[0, 1], [0, 2], [1, 2]]) if (side(i, j) && angle(i) && angle(j)) out.add("asa");
  return out;
}
/** Some vertex matching of the two triangles satisfies the criterion. */
export const pairHas = (s: EState, T: string, U: string, c: Criterion) => PERMS.some((p) => criteriaFor(s, T, p.map((i) => U[i]).join("")).has(c));

const NAME: Record<Criterion, string> = { sas: "two sides and the angle between them", sss: "three sides", asa: "two angles and the side between them" };

/** Find the pair of drawn triangles whose marked parts match the criterion. Options: every pair. */
const recPair = (c: Criterion): RecognitionDef => ({
  unit: `rec.${c}`, kind: `pick.${c}`, caption: `triangles with ${NAME[c]} equal`,
  question: () => `The two triangles with ${NAME[c]} marked equal:`,
  options: (s) => { const t = s.tris ?? []; return t.flatMap((a, i) => t.slice(i + 1).map((b) => `${a}|${b}`)); },
  correct: (s, _q, ans) => { const [T, U] = ans.split("|"); return pairHas(s, T, U, c); },
  keyOf: (s, ans) => ans.split("|").map((t) => [...t].map((p) => ptKey(s, p)).sort().join(";")).sort().join("|"),
});

/** Judge whether the marked parts of the named pair match the criterion. */
const judgePair = (c: Criterion): RecognitionDef => ({
  unit: `jdg.${c}`, kind: `judge.${c}`, caption: `whether ${NAME[c]} are marked equal`,
  question: ([T, U]) => `Do ${T} and ${U} have ${NAME[c]} marked equal?`,
  options: () => ["yes", "no"],
  correct: (s, [T, U], ans) => (ans === "yes") === pairHas(s, T, U, c),
  keyOf: (_s, ans) => ans,
});

/** Match a triangle with itself in another vertex order so its marked parts give SAS. */
export const recSelfDef: RecognitionDef = {
  unit: "rec.self", kind: "pick.self", caption: "the triangle matched with itself",
  question: ([T]) => `Match ${T} with itself, in another order, so that two sides and the angle between them are equal:`,
  options: (_s, [T]) => PERMS.slice(1).map((p) => `${T}→${p.map((i) => T[i]).join("")}`),
  correct: (s, [T], ans) => criteriaFor(s, T, ans.split("→")[1]).has("sas"),
  keyOf: (s, ans) => { const [T, U] = ans.split("→"); return [...T].map((p, i) => `${ptKey(s, p)}>${ptKey(s, U[i])}`).join(","); },
};

/** ASA: angle at P = angle at Q, angle at R = angle at S, side PR = QS (between them) ⇒ the remaining sides. */
export const asaSideDef: InferenceDef = {
  menu: "congruence", recognizedBy: "rec.asa", unit: "inf.asa_side", kind: "infer.asa_side", slots: ["afact", "afact", "fact"], caption: "ASA: the remaining sides", maxDeps: 3,
  premiseError: (s, p) => (asaMatch(s, p) ? null : "These are not two angles and the side between them, matched in two triangles."),
  follows: (s, p) => {
    const m = asaMatch(s, p);
    if (!m) return [];
    const [T, U] = m; // T = P R X, U = Q S Y in matched order
    return [[seg(T[0], T[2]), seg(U[0], U[2])], [seg(T[1], T[2]), seg(U[1], U[2])]];
  },
  conclusionSegs: (s, p) => {
    const pts = [...new Set(p.flatMap((f) => fact(s, f)!.s.flatMap((x) => [...x])))].sort();
    const m = asaMatch(s, p);
    // matched: the sides of the two triangles; otherwise the segments joining the premises' points that are drawn
    return m ? m.flatMap(([a, b, c]) => [seg(a, b), seg(b, c), seg(a, c)]) : pts.flatMap((a, i) => pts.slice(i + 1).map((b) => a + b)).filter((x) => drawnThrough(s, x[0], x[1]) && p.some((f) => fact(s, f)!.s.some((y) => y.length === 2 ? y === x : y.includes(x[0]) && y.includes(x[1]))));
  },
  deps: (_s, p) => p.map((f) => `fact:${f}`),
};
/** The two triangles, in matched vertex order, if the premises are ASA data: the angle at P equals
 *  the angle at Q, the angle at R equals the angle at S, PR = QS, and the angles are those of
 *  triangles PRX and QSY (each angle's arms are the side and the third vertex). */
function asaMatch(s: EState, [a1, a2, sd]: string[]): [string, string] | null {
  const arms = (n: string) => [n[0], n[2]], vx = (n: string) => n[1];
  const [x, y] = fact(s, sd)!.s;
  for (const [g, h] of [[fact(s, a1)!.s, fact(s, a2)!.s], [fact(s, a2)!.s, fact(s, a1)!.s]])
    for (const [u, v] of [[g[0], g[1]], [g[1], g[0]]]) for (const [w, z] of [[h[0], h[1]], [h[1], h[0]]]) {
      const [P, Q, R, S] = [vx(u), vx(v), vx(w), vx(z)];
      if (!((seg(P, R) === x && seg(Q, S) === y) || (seg(P, R) === y && seg(Q, S) === x))) continue;
      const X = arms(u).find((t) => t !== R), Y = arms(v).find((t) => t !== S);
      if (!X || !Y || !arms(u).includes(R) || !arms(v).includes(S)) continue;
      if (!(arms(w).includes(P) && arms(w).includes(X)) || !(arms(z).includes(Q) && arms(z).includes(Y))) continue;
      if (new Set([P, R, X]).size < 3 || new Set([Q, S, Y]).size < 3) continue;
      return [P + R + X, Q + S + Y];
    }
  return null;
}


const recMod = (def: RecognitionDef, node: string, ann: { goal: string; direction: string; why: string }): SkillModule<EState> => {
  const spec = answerSpec(def);
  return { unit: def.unit, role: "recognize", node, moves: [spec], oracle: answerOracle(spec), annotations: { "pick answer": ann },
    explain: (_s, _m, v) => `${v.error ?? ""} Check which parts are marked equal, and where they sit in each triangle.`.trim() };
};
export const REC_SAS = recMod(recPair("sas"), "gate:rec.sas", { goal: "Find the two triangles with two sides and the angle between them marked equal.", direction: "Tap the pair whose equal angle lies between the equal sides.", why: "SAS needs the equal angle to be the one the two equal sides make." });
export const REC_SSS = recMod(recPair("sss"), "gate:rec.sss", { goal: "Find the two triangles with all three sides marked equal.", direction: "Tap the pair with three pairs of equal sides.", why: "SSS needs every side of one triangle matched to an equal side of the other." });
export const REC_ASA = recMod(recPair("asa"), "gate:rec.asa", { goal: "Find the two triangles with two angles and the side between them marked equal.", direction: "Tap the pair whose equal side joins the two equal angles.", why: "ASA needs the equal side to run between the two equal angles." });
export const JDG_SAS = recMod(judgePair("sas"), "gate:jdg.sas", { goal: "Decide whether SAS data are marked for this pair.", direction: "Answer yes only if the equal angle lies between the two equal sides.", why: "Two sides with an angle that is not between them is not SAS." });
export const JDG_SSS = recMod(judgePair("sss"), "gate:jdg.sss", { goal: "Decide whether SSS data are marked for this pair.", direction: "Answer yes only if all three sides are matched.", why: "Two equal sides are not enough for SSS." });
export const JDG_ASA = recMod(judgePair("asa"), "gate:jdg.asa", { goal: "Decide whether ASA data are marked for this pair.", direction: "Answer yes only if the equal side joins the two equal angles.", why: "Two angles and a side not between them is not ASA data." });
export const REC_SELF = recMod(recSelfDef, "gate:rec.self", { goal: "Match the triangle with itself so the marked parts give SAS.", direction: "Swap the two ends of the equal sides and keep the corner between them.", why: "With the two sides at one corner equal, the triangle read in the other direction has the same two sides and the same angle." });
export const ASA_SIDE: SkillModule<EState> = {
  unit: "inf.asa_side", role: "infer", node: "gate:inf.asa_side", moves: [inferenceSpec(asaSideDef)], oracle: inferenceOracle(asaSideDef),
  annotations: { "state with reason": { goal: "Say what the matched triangles give.", direction: "Tap the card 'ASA: the remaining sides', tap the two angle equalities and the side equality, then name a pair of remaining sides.", why: "Two triangles with two angles and the side between them equal have their remaining sides equal." } },
  explain: (_s, _m, v) => `${v.error ?? ""} The equal side must join the two equal angles in each triangle, matched in the same order.`.trim(),
};
export const TRIANGLE_SKILLS = [REC_SAS, REC_SSS, REC_ASA, JDG_SAS, JDG_SSS, JDG_ASA, REC_SELF, ASA_SIDE];
