// Forward proof by combining facts (propositional, three rules).
//
// State: cards, each holding a formula, and a goal. Moves:
//   - drop A onto A → B (or A → B onto A): derive B (modus ponens),
//   - drop A onto B, neither an implication: derive A ∧ B (∧ introduction),
//   - drag one side of a conjunction to the workspace: derive it (∧ elimination).
//
// Lesson mode offers only legal drops and previews what they derive.
// Test mode accepts any drop. An illegal drop still produces the
// conclusion a learner holding the misconception would draw, marked
// unsound, and the log names the misconception (e.g. affirming the
// consequent). A goal reached only through unsound cards doesn't pass.

import type { Move, Verdict } from "../common";

export type F =
  | { k: "atom"; name: string }
  | { k: "and" | "or" | "imp"; l: F; r: F };

// # Parsing and printing

export function parse(src: string): F {
  const toks = src.replace(/->/g, "→").replace(/&/g, "∧").replace(/\|/g, "∨").match(/[a-z]|[()∧∨→]/g) ?? [];
  let i = 0;
  const peek = () => toks[i];
  const imp = (): F => {
    const l = or();
    if (peek() === "→") {
      i++;
      return { k: "imp", l, r: imp() };
    }
    return l;
  };
  const or = (): F => {
    let l = and();
    while (peek() === "∨") {
      i++;
      l = { k: "or", l, r: and() };
    }
    return l;
  };
  const and = (): F => {
    let l = atom();
    while (peek() === "∧") {
      i++;
      l = { k: "and", l, r: atom() };
    }
    return l;
  };
  const atom = (): F => {
    const t = toks[i++];
    if (t === "(") {
      const f = imp();
      i++; // ")"
      return f;
    }
    if (!t || !/[a-z]/.test(t)) throw new Error(`parse error at ${t}`);
    return { k: "atom", name: t };
  };
  const f = imp();
  if (i !== toks.length) throw new Error("trailing input");
  return f;
}

const prec = { imp: 1, or: 2, and: 3, atom: 4 } as const;
const sym = { and: "∧", or: "∨", imp: "→" } as const;
export function show(f: F, outer = 0): string {
  if (f.k === "atom") return f.name;
  const p = prec[f.k];
  // → is right-associative; ∧ and ∨ left-associative.
  const lp = f.k === "imp" ? p + 1 : p;
  const rp = f.k === "imp" ? p : p + 1;
  const s = `${show(f.l, lp)} ${sym[f.k]} ${show(f.r, rp)}`;
  return p < outer ? `(${s})` : s;
}
export const same = (a: F, b: F) => show(a) === show(b);

// # State

export type Card = { id: string; f: F; sound: boolean; how: string };
export type LogicState = { cards: Card[]; goal: F; log: Move[]; nextId: number };

export function makeProof(hyps: string[], goal: string): LogicState {
  return {
    cards: hyps.map((h, i) => ({ id: `c${i}`, f: parse(h), sound: true, how: "given" })),
    goal: parse(goal),
    log: [],
    nextId: hyps.length,
  };
}

function derive(s: LogicState, f: F, sound: boolean, kind: string, how: string): LogicState {
  const ok = sound;
  const entry: Move = { kind, detail: `${how} ⊢ ${show(f)}`, ok };
  if (s.cards.some((c) => c.sound && same(c.f, f)) && sound)
    return { ...s, log: [...s.log, { ...entry, detail: entry.detail + " (already have it)" }] };
  const card: Card = { id: `c${s.nextId}`, f, sound, how };
  return { ...s, cards: [...s.cards, card], nextId: s.nextId + 1, log: [...s.log, entry] };
}

const card = (s: LogicState, id: string) => s.cards.find((c) => c.id === id)!;

export type DropResult = { state: LogicState; legal: boolean };

/** Drop card `x` onto card `y`. */
export function dropOn(s: LogicState, x: string, y: string): DropResult {
  const X = card(s, x), Y = card(s, y);
  const sound = X.sound && Y.sound;
  const how = `${show(X.f)}, ${show(Y.f)}`;
  const mp = (imp: Card, arg: Card) =>
    imp.f.k === "imp" && same(imp.f.l, arg.f) ? imp.f.r : null;
  const fwd = mp(Y, X) ?? mp(X, Y);
  if (fwd) return { state: derive(s, fwd, sound, "modus ponens", how), legal: true };
  if (X.f.k !== "imp" && Y.f.k !== "imp")
    return { state: derive(s, { k: "and", l: X.f, r: Y.f }, sound, "∧ introduction", how), legal: true };
  // Illegal drops: derive what the misconception would conclude, marked unsound.
  const [imp, arg] = Y.f.k === "imp" ? [Y, X] : [X, Y];
  if (imp.f.k !== "imp") throw new Error("unreachable");
  if (same(imp.f.r, arg.f))
    return { state: derive(s, imp.f.l, false, "ERROR affirming the consequent", how), legal: false };
  return { state: derive(s, imp.f.r, false, "ERROR antecedent doesn't match", how), legal: false };
}

/** Take one side of a conjunction out. */
export function andElim(s: LogicState, x: string, side: "l" | "r"): LogicState {
  const X = card(s, x);
  if (X.f.k !== "and") throw new Error("not a conjunction");
  return derive(s, X.f[side], X.sound, "∧ elimination", show(X.f));
}

export function gradeProof(s: LogicState): Verdict {
  if (s.cards.some((c) => c.sound && same(c.f, s.goal))) return { pass: true, message: `${show(s.goal)} is derived.` };
  if (s.cards.some((c) => same(c.f, s.goal)))
    return { pass: false, message: `${show(s.goal)} is on the board, but only through an invalid step.` };
  return { pass: false, message: `${show(s.goal)} isn't derived yet.` };
}

export const logicProblems = [
  { key: "l1", hyps: ["p", "p -> q", "q -> r"], goal: "r" },
  { key: "l2", hyps: ["p & q", "p -> r", "q -> s"], goal: "r & s" },
  { key: "l3", hyps: ["s", "p -> s", "s -> t"], goal: "t" },
].map((p) => {
  const title = `${p.hyps.map((h) => show(parse(h))).join(", ")} ⊢ ${show(parse(p.goal))}`;
  return {
    key: p.key,
    title,
    prompt: `Derive ${show(parse(p.goal))}. Drop a card onto another to combine them; drag one side of an ∧ card down to the workspace to take it out.`,
    start: () => makeProof(p.hyps, p.goal),
    grade: gradeProof,
  };
});
