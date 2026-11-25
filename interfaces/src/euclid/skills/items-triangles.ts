// Batch 4 of the generated single-step gates: triangles. Figures hold three pairs of triangles in a
// 3 x 2 grid; each pair carries one pattern of marked equalities (given statements), drawn per seed so
// no answer pattern repeats. Subject content: the learner does not read this.

import type { Item, ScriptStep } from "../../engine/types";
import { rng, type XY } from "../kit/geom";
import { ang, seg, type EState } from "../kit/state";
import { type Criterion, pairHas, recSelfDef } from "./triangles";
import { g, givens, mv, need, step, strict } from "./items-kit";

// "_c" patterns are drawn congruent but marked short of every rule, so the drawing never gives the answer away
export type Pattern = "sas" | "sas2" | "sss" | "asa" | "aas" | "ssa" | "ss" | "aa" | "ssa_c" | "ss_c" | "aa_c";
type Tri = [XY, XY, XY];
const rot = (p: XY, t: number): XY => ({ x: p.x * Math.cos(t) - p.y * Math.sin(t), y: p.x * Math.sin(t) + p.y * Math.cos(t) });
const centred = (t: Tri): Tri => { const c = { x: (t[0].x + t[1].x + t[2].x) / 3, y: (t[0].y + t[1].y + t[2].y) / 3 }; return t.map((p) => ({ x: p.x - c.x, y: p.y - c.y })) as Tri; };
const place = (t: Tri, at: XY, theta: number, flip: boolean): Tri => centred(t).map((p) => rot(flip ? { x: -p.x, y: p.y } : p, theta)).map((p) => ({ x: p.x + at.x, y: p.y + at.y })) as Tri;
const polarT = (r: number, deg: number): XY => ({ x: r * Math.cos((deg * Math.PI) / 180), y: -r * Math.sin((deg * Math.PI) / 180) });

/** Two triangles (vertex i matches vertex i) realizing the pattern, and the equalities it marks. */
function pairFor(p: Pattern, r: () => number): { T: Tri; U: Tri; sides: [number, number][]; angles: number[] } {
  const c = 95 + 25 * r(), beta = 45 + 25 * r(), b = 70 + 25 * r();
  const base: Tri = [{ x: 0, y: 0 }, { x: c, y: 0 }, polarT(b, beta)];
  const same = { T: base, U: base };
  switch (p) {
    case "sas": return { ...same, sides: [[0, 1], [0, 2]], angles: [0] };
    case "sss": return { ...same, sides: [[0, 1], [1, 2], [0, 2]], angles: [] };
    // SAS data plus a non-included angle: the included one must be picked out (review of authored batch B)
    case "sas2": return { ...same, sides: [[0, 1], [0, 2]], angles: [0, 2] };
    case "asa": return { ...same, sides: [[0, 1]], angles: [0, 1] };
    case "aas": return { ...same, sides: [[0, 1]], angles: [0, 2] };
    case "ss": return { T: base, U: [base[0], base[1], polarT(b, beta + 30)], sides: [[0, 1], [0, 2]], angles: [] };
    case "ssa_c": return { ...same, sides: [[0, 1], [1, 2]], angles: [0] };
    case "ss_c": return { ...same, sides: [[0, 1], [0, 2]], angles: [] };
    case "aa_c": return { ...same, sides: [], angles: [0, 1] };
    case "aa": return { T: base, U: base.map((q) => ({ x: q.x * 0.72, y: q.y * 0.72 })) as Tri, sides: [], angles: [0, 1] };
    case "ssa": {
      // the ambiguous case: angle at 0, side 01 and side 12 equal, two different triangles
      const cc = 120, bt = 32, bb = cc * Math.sin((bt * Math.PI) / 180) + 22, k = Math.sqrt(bb * bb - (cc * Math.sin((bt * Math.PI) / 180)) ** 2), m = cc * Math.cos((bt * Math.PI) / 180);
      const T: Tri = [{ x: 0, y: 0 }, { x: cc, y: 0 }, polarT(m + k, bt)], U: Tri = [{ x: 0, y: 0 }, { x: cc, y: 0 }, polarT(m - k, bt)];
      return { T, U, sides: [[0, 1], [1, 2]], angles: [0] };
    }
  }
}

const LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWX";
/** matched: each pair's triangles in matched vertex order (vertex i of one matches vertex i of the other). */
export type Fig = { state: EState; pairs: [string, string][]; matched: [string, string][] };
/** Three pairs in a 3 x 2 grid; pair k occupies cells shuffled per seed. Vertex order of the second
 *  triangle of a pair is permuted, so names never line up with the matching. */
export function figure(patterns: Pattern[], seed: number): Fig {
  const r = rng(seed * 6151 + 11);
  const cells = [0, 1, 2, 3, 4, 5];
  if (seed) for (let i = 5; i > 0; i--) { const k = Math.floor(r() * (i + 1)); [cells[i], cells[k]] = [cells[k], cells[i]]; }
  const tris: { pts: XY[]; cell: number }[] = [], facts: { kind: "seg_eq" | "ang_eq"; s: string[] }[] = [];
  const pairs: [number, number, number[]][] = [], data: ReturnType<typeof pairFor>[] = [];
  patterns.forEach((p, k) => {
    const d = pairFor(p, r), perm = seed ? [[0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1]][Math.floor(r() * 4)] : [0, 1, 2];
    const at = (cell: number) => ({ x: 115 + (cell % 3) * 205, y: 120 + Math.floor(cell / 3) * 225 });
    const T = place(d.T, at(cells[2 * k]), seed ? r() * 6.28 : 0, false), U = place(d.U, at(cells[2 * k + 1]), seed ? r() * 6.28 : 0.4, seed ? r() < 0.5 : false);
    tris.push({ pts: T, cell: cells[2 * k] }, { pts: perm.map((i) => U[i]), cell: cells[2 * k + 1] });
    pairs.push([2 * k, 2 * k + 1, perm]);
    data.push(d);
  });
  // labels in reading order of the cells, so a label says nothing about the pairing
  const order = tris.map((t, i) => i).sort((a, b) => tris[a].cell - tris[b].cell);
  const name: string[] = [];
  order.forEach((ti, n) => { name[ti] = LETTERS.slice(3 * n, 3 * n + 3); });
  const matched: [string, string][] = [];
  for (const [k, [ti, ui, perm]] of pairs.entries()) {
    const d = data[k], T = name[ti], Uraw = name[ui];
    // U's stored vertex j is matched vertex perm[j]; so matched vertex i is stored at perm.indexOf(i)
    const U = [0, 1, 2].map((i) => Uraw[perm.indexOf(i)]).join("");
    matched.push([T, U]);
    for (const [i, j] of d.sides) facts.push({ kind: "seg_eq", s: [seg(T[i], T[j]), seg(U[i], U[j])] });
    for (const i of d.angles) { const [j, k] = [0, 1, 2].filter((x) => x !== i); facts.push({ kind: "ang_eq", s: [ang(T[j], T[i], T[k]), ang(U[j], U[i], U[k])] }); }
  }
  const pts = tris.flatMap((t, i) => t.pts.map((p, j) => ({ id: name[i][j], at: p })));
  const objs = tris.flatMap((_, i) => [[0, 1], [1, 2], [0, 2]].map(([a, b]) => ({ kind: "seg" as const, a: name[i][a], b: name[i][b] })));
  if (seed) for (let i = facts.length - 1; i > 0; i--) { const k = Math.floor(r() * (i + 1)); [facts[i], facts[k]] = [facts[k], facts[i]]; }
  const state = { ...givens(pts, objs, facts), tris: tris.map((_, i) => name[i]).sort() };
  return { state, pairs: pairs.map(([a, b]) => [name[a], name[b]]), matched };
}

/** Foils per rule (review of batch 4): one always present, drawn congruent with three marks, so neither
 *  the look of the pair nor the count of its marks gives the answer; and one more drawn per seed. */
export const FOILS: Record<Criterion, { always: Pattern; extra: Pattern[] }> = {
  sas: { always: "ssa_c", extra: ["ssa", "ss", "aa", "ss_c"] },
  sss: { always: "sas", extra: ["ss", "ss_c", "aa"] },
  asa: { always: "aas", extra: ["aa", "aa_c", "ssa_c"] },
};
const drawRec = (c: Criterion, seed: number): Pattern[] => {
  const F = FOILS[c];
  if (seed === 0) return [c, F.always, F.extra[0]];
  const r = rng(seed * 31 + c.length);
  return [c, F.always, F.extra[Math.floor(r() * F.extra.length)]].sort(() => r() - 0.5);
};
const NOMASK = ["-op.circle", "-op.join", "-op.extend", "-op.mark"];
const allAnswered = (what: string) => strict((s: EState) => {
  if ((s.answers ?? []).some((a) => !a.sound)) return { ok: false, error: `A ${what} answer is wrong.` };
  return need((s.cands ?? []).every((c) => (s.answers ?? []).some((a) => a.cand === c.id)), "Not every question has an answer.");
});

function recItem(c: Criterion): Item<EState> {
  const giv = (seed: number) => ({ ...figure(drawRec(c, seed), seed).state, cands: [{ id: "q1", s: [], ask: `rec.${c}` }] });
  const ans = (seed: number) => { const s = giv(seed); const t = s.tris!; return t.flatMap((a, i) => t.slice(i + 1).map((b) => `${a}|${b}`)).find((x) => { const [T, U] = x.split("|"); return pairHas(s, T, U, c); })!; };
  const script = (seed: number): ScriptStep[] => [step(mv(`pick.${c}`, "q1", ans(seed)), true, g("Find the matching pair.", undefined, "Its marked parts sit in the places the rule needs."))];
  return {
    id: `rec-${c}-gate`, node: `gate:rec.${c}`, claim: `rec.${c}`, kind: "gate",
    prompt: `Equal marks are listed as statements. Pick the pair of triangles whose marked parts match ${c.toUpperCase()}.`,
    palette: [`rec.${c}`, ...NOMASK], budget: 1, goalLeaves: 1,
    givens: giv, grade: allAnswered("pair"), script: script(0), scriptFor: script, answersOf: ans,
  };
}

function judgeItem(c: Criterion): Item<EState> {
  const draw = (seed: number): Pattern[] => {
    if (seed === 0) return [FOILS[c].always, c, FOILS[c].extra[0]];
    // any mix of verdicts, all yes or all no included, so the count of yeses is no clue
    const r = rng(seed * 97 + c.length * 5), pool: Pattern[] = [c, c, FOILS[c].always, FOILS[c].always, ...FOILS[c].extra];
    return [0, 1, 2].map(() => pool[Math.floor(r() * pool.length)]);
  };
  const fig = (seed: number) => figure(draw(seed), seed);
  const giv = (seed: number) => { const f = fig(seed); return { ...f.state, cands: f.pairs.map((p, i) => ({ id: `q${i + 1}`, s: p, ask: `jdg.${c}` })) }; };
  const verdicts = (seed: number) => { const s = giv(seed); return (s.cands ?? []).map((q) => [q.id, pairHas(s, q.s[0], q.s[1], c) ? "yes" : "no"] as const); };
  const script = (seed: number): ScriptStep[] => verdicts(seed).map(([id, a]) => step(mv(`judge.${c}`, id, a), true, g("Decide for this pair.", undefined, a === "yes" ? "The marked parts are in the places the rule needs." : "The marked parts are not in the places the rule needs.")));
  return {
    id: `jdg-${c}-gate`, node: `gate:jdg.${c}`, claim: `jdg.${c}`, kind: "gate",
    prompt: `Equal marks are listed as statements. For each pair of triangles named, say whether the marked parts are ${c.toUpperCase()} data.`,
    palette: [`jdg.${c}`, ...NOMASK], budget: 3, goalLeaves: 3,
    givens: giv, grade: allAnswered("yes/no"), script: script(0), scriptFor: script,
    answersOf: (seed) => { const s = giv(seed); return verdicts(seed).map(([id, a]) => `${(s.cands ?? []).find((q) => q.id === id)!.s.join("|")}:${a}`).sort().join(" "); },
  };
}

/** Two isosceles triangles, each with the equal sides marked; the apex vertex is drawn per seed. */
function selfGivens(seed: number): EState {
  const r = rng(seed * 433 + 9), pts: { id: string; at: XY }[] = [], facts: { kind: "seg_eq"; s: string[] }[] = [], tris: string[] = [], objs: { kind: "seg"; a: string; b: string }[] = [];
  [0, 1].forEach((k) => {
    const L = LETTERS.slice(3 * k, 3 * k + 3), apex = seed ? Math.floor(r() * 3) : 0, h = 110 + 40 * r(), w = 60 + 30 * r();
    const at = { x: 170 + 300 * k, y: 260 }, raw = [{ x: 0, y: -h }, { x: -w, y: 40 }, { x: w, y: 40 }];
    const th = seed ? (r() - 0.5) * 1.2 : 0;
    const order = [apex, (apex + 1) % 3, (apex + 2) % 3]; // L[order[0]] is the apex
    order.forEach((li, n) => pts.push({ id: L[li], at: { x: at.x + rot(raw[n], th).x, y: at.y + rot(raw[n], th).y } }));
    const [A, B, C] = order.map((i) => L[i]);
    facts.push({ kind: "seg_eq", s: [seg(A, B), seg(A, C)] });
    objs.push({ kind: "seg", a: A, b: B }, { kind: "seg", a: B, b: C }, { kind: "seg", a: A, b: C });
    tris.push(L);
  });
  return { ...givens(pts, objs, facts), tris, cands: tris.map((t, i) => ({ id: `q${i + 1}`, s: [t], ask: "rec.self" })) };
}
const selfScript = (seed: number): ScriptStep[] => {
  const s = selfGivens(seed);
  return (s.cands ?? []).map((q) => step(mv("pick.self", q.id, recSelfDef.options(s, q.s).find((o) => recSelfDef.correct(s, q.s, o))!), true,
    g(`Match ${q.s[0]} with itself.`, undefined, "Keep the corner where the equal sides meet; swap the other two.")));
};
export const recSelfGate: Item<EState> = {
  id: "rec-self-gate", node: "gate:rec.self", claim: "rec.self", kind: "gate",
  prompt: "Each triangle has two sides marked equal (listed as statements). Match each triangle with itself, in another vertex order, so that two sides and the angle between them correspond equally.",
  palette: ["rec.self", ...NOMASK], budget: 2, goalLeaves: 2,
  givens: selfGivens, grade: allAnswered("matching"), script: selfScript(0), scriptFor: selfScript,
  answersOf: (seed) => selfScript(seed).map((st) => String(st.move.args[1])).join(" "),
};

export const asaSideGate: Item<EState> = {
  id: "asa-side-gate", node: "gate:inf.asa_side", claim: "inf.asa_side", kind: "gate",
  prompt: "Three statements about triangles ABC and DEF are given. State a pair of equal sides that follows, with its reason.",
  palette: ["inf.asa_side"], budget: 1, goalLeaves: 1,
  givens: (seed) => {
    const r = rng(seed * 17 + 1), d = pairFor("asa", seed ? r : () => 0.5);
    const T = place(d.T, { x: 170, y: 240 }, seed ? r() - 0.5 : 0, false), U = place(d.U, { x: 450, y: 240 }, seed ? r() * 6.28 : 0.6, seed ? r() < 0.5 : true);
    return givens([..."ABC"].map((id, i) => ({ id, at: T[i] })).concat([..."DEF"].map((id, i) => ({ id, at: U[i] }))),
      [["A", "B"], ["B", "C"], ["A", "C"], ["D", "E"], ["E", "F"], ["D", "F"]].map(([a, b]) => ({ kind: "seg" as const, a, b })),
      [{ kind: "ang_eq", s: ["BAC", "EDF"] }, { kind: "ang_eq", s: ["ABC", "DEF"] }, ["AB", "DE"]]);
  },
  grade: strict((s) => need(s.facts.some((f) => !f.given && !f.kind), "The statement that follows has not been made.")),
  script: [step(mv("infer.asa_side", "f1", "f2", "f3", "AC", "DF"), true, g("Say which sides the matched triangles make equal.", undefined,
    "The angles at A and B equal those at D and E, and AB = DE lies between them; so AC = DF."))],
};

export const TRIANGLE_GATES = [recItem("sas"), recItem("sss"), recItem("asa"), judgeItem("sas"), judgeItem("sss"), judgeItem("asa"), recSelfGate, asaSideGate];
