// Solving a linear equation by moving terms.
//
// State: two lists of terms. Moves:
//   - reorder a term within its side,
//   - transpose a term to the other side (its sign must change),
//   - combine a term with a like term on its side,
//   - divide both sides by the coefficient of x (drag the x term onto "=").
//
// Lesson mode offers only legal moves and the interface carries out each
// move (the transposed term arrives with its new sign).
// Test mode also offers the classic illegal moves (combining unlike terms,
// dividing only part of a side), and after a transposition the player
// chooses the sign themselves.
//
// Every move records whether the equation still has its original
// solution, so a failure names the first move type that broke it.

import type { Move, Verdict } from "../common";

// # Rationals

export type Rat = { n: number; d: number };
const gcd = (a: number, b: number): number => (b === 0 ? Math.abs(a) : gcd(b, a % b));
export function rat(n: number, d = 1): Rat {
  if (d === 0) throw new Error("division by zero");
  const g = gcd(n, d) || 1;
  const s = d < 0 ? -1 : 1;
  return { n: (s * n) / g, d: (s * d) / g };
}
export const add = (a: Rat, b: Rat) => rat(a.n * b.d + b.n * a.d, a.d * b.d);
export const neg = (a: Rat) => rat(-a.n, a.d);
export const div = (a: Rat, b: Rat) => rat(a.n * b.d, a.d * b.n);
export const isZero = (a: Rat) => a.n === 0;
export const eq = (a: Rat, b: Rat) => a.n === b.n && a.d === b.d;
export const abs = (a: Rat) => rat(Math.abs(a.n), a.d);
export function showRat(a: Rat): string {
  return a.d === 1 ? `${a.n}` : `${a.n}/${a.d}`;
}

// # Terms and state

export type Term = { id: string; c: Rat; x: boolean };
export type Side = "lhs" | "rhs";
export type AlgState = {
  lhs: Term[];
  rhs: Term[];
  /** A^0, B^0 of the original equation, as lhs − rhs = A·x + B. */
  orig: [Rat, Rat];
  /** Test mode: a transposed term whose sign the player hasn't chosen yet. */
  pending?: string;
  log: Move[];
  nextId: number;
};

export const other = (s: Side): Side => (s === "lhs" ? "rhs" : "lhs");

export function linearForm(s: Pick<AlgState, "lhs" | "rhs">): [Rat, Rat] {
  let A = rat(0), B = rat(0);
  for (const t of s.lhs) t.x ? (A = add(A, t.c)) : (B = add(B, t.c));
  for (const t of s.rhs) t.x ? (A = add(A, neg(t.c))) : (B = add(B, neg(t.c)));
  return [A, B];
}

/** Same solution set as the original: (A, B) is a nonzero multiple of (A0, B0). */
export function equivalent(s: AlgState): boolean {
  const [A, B] = linearForm(s);
  const [A0, B0] = s.orig;
  // Cross-multiplication test for proportional vectors, plus nonzero.
  const cross = add(rat(A.n * B0.n, A.d * B0.d), neg(rat(B.n * A0.n, B.d * A0.d)));
  const nonzero = !(isZero(A) && isZero(B));
  return isZero(cross) && nonzero;
}

export function parseSide(src: string, startId: number): Term[] {
  // e.g. "3x + 5 - 2x" ; coefficients integers
  const out: Term[] = [];
  const re = /([+-]?)\s*(\d*)\s*(x?)/g;
  let m: RegExpExecArray | null;
  let id = startId;
  const clean = src.replace(/\s+/g, "");
  while ((m = re.exec(clean)) && m[0] !== "") {
    const sign = m[1] === "-" ? -1 : 1;
    const isX = m[3] === "x";
    const mag = m[2] === "" ? 1 : Number(m[2]);
    out.push({ id: `t${id++}`, c: rat(sign * mag), x: isX });
  }
  return out;
}

export function makeEquation(src: string): AlgState {
  const [l, r] = src.split("=");
  const lhs = parseSide(l, 0);
  const rhs = parseSide(r, lhs.length);
  const base = { lhs, rhs };
  return { lhs, rhs, orig: linearForm(base), log: [], nextId: lhs.length + rhs.length };
}

// # Moves

function locate(s: AlgState, id: string): [Side, number] {
  const i = s.lhs.findIndex((t) => t.id === id);
  if (i >= 0) return ["lhs", i];
  const j = s.rhs.findIndex((t) => t.id === id);
  if (j >= 0) return ["rhs", j];
  throw new Error(`no term ${id}`);
}

export function termText(t: Term): string {
  const m = abs(t.c);
  const mag = t.x ? (eq(m, rat(1)) ? "" : showRat(m)) : showRat(m);
  return `${mag}${t.x ? "x" : ""}`;
}
export function showSide(ts: Term[]): string {
  if (ts.length === 0) return "0";
  return ts.map((t, i) => (t.c.n < 0 ? (i === 0 ? "−" : " − ") : i === 0 ? "" : " + ") + termText(t)).join("");
}
export const showEq = (s: Pick<AlgState, "lhs" | "rhs">) => `${showSide(s.lhs)} = ${showSide(s.rhs)}`;

function logged(s: AlgState, kind: string, illegalKind?: string): AlgState {
  const ok = equivalent(s) && !illegalKind;
  return { ...s, log: [...s.log, { kind: illegalKind ?? kind, detail: `→ ${showEq(s)}`, ok }] };
}

/** Move a term to position k of a side. Crossing sides flips the sign in lesson mode. */
export function moveTerm(s: AlgState, id: string, to: Side, k: number, playerSign: boolean): AlgState {
  const [from, i] = locate(s, id);
  const t = s[from][i];
  const without = { ...s, [from]: s[from].filter((_, j) => j !== i) } as AlgState;
  const crossing = from !== to;
  const moved: Term = crossing && !playerSign ? { ...t, c: neg(t.c) } : t;
  const dest = [...without[to]];
  dest.splice(k, 0, moved);
  const next = { ...without, [to]: dest } as AlgState;
  if (!crossing) return k === i ? s : logged(next, "reorder");
  if (playerSign) return { ...next, pending: id };
  return logged(next, "transpose");
}

/** Test mode: the player sets the sign of the transposed term. */
export function chooseSign(s: AlgState, sign: 1 | -1): AlgState {
  if (!s.pending) return s;
  const [side, i] = locate(s, s.pending);
  const t = s[side][i];
  const c = sign === 1 ? abs(t.c) : neg(abs(t.c));
  const terms = s[side].map((u, j) => (j === i ? { ...u, c } : u));
  const next = { ...s, [side]: terms, pending: undefined } as AlgState;
  return logged(next, "transpose");
}

/** Combine dragged term `id` into term `into` on the same side. */
export function combine(s: AlgState, id: string, into: string): AlgState {
  const [side, i] = locate(s, id);
  const [side2, j] = locate(s, into);
  if (side !== side2) throw new Error("combine across sides");
  const a = s[side][i], b = s[side][j];
  const like = a.x === b.x;
  // Unlike terms: the classic error, 3x + 5 → 8x (coefficients added, x kept).
  const merged: Term = { id: a.id, c: add(a.c, b.c), x: a.x || b.x };
  const terms = s[side].filter((_, k) => k !== i).map((u) => (u.id === into ? merged : u));
  return logged({ ...s, [side]: terms } as AlgState, "combine like terms", like ? undefined : "ERROR combined unlike terms");
}

/** Divide by the coefficient of the dragged x term. Legal when it is alone on its side. */
export function divideBy(s: AlgState, id: string): AlgState {
  const [side, i] = locate(s, id);
  const a = s[side][i].c;
  const alone = s[side].length === 1;
  // Illegal variant: divide the x term and the other side, but not the rest of this side.
  const mine = s[side].map((u, k) => (k === i || alone ? { ...u, c: div(u.c, a) } : u));
  const theirs = s[other(side)].map((u) => ({ ...u, c: div(u.c, a) }));
  const next = { ...s, [side]: mine, [other(side)]: theirs } as AlgState;
  return logged(next, "divide both sides", alone ? undefined : "ERROR divided only part of a side");
}

export const canDivide = (s: AlgState, id: string, mode: "lesson" | "test") => {
  const [side, i] = locate(s, id);
  const t = s[side][i];
  if (!t.x || eq(t.c, rat(1)) || isZero(t.c)) return false;
  return mode === "test" || s[side].length === 1;
};

/** Drop zero terms after a move. */
export function tidy(s: AlgState): AlgState {
  return { ...s, lhs: s.lhs.filter((t) => !isZero(t.c)), rhs: s.rhs.filter((t) => !isZero(t.c)) };
}

// # Grading

export function gradeSolved(s: AlgState): Verdict {
  if (s.pending) return { pass: false, message: "Choose the sign of the term you just moved." };
  const firstBad = s.log.findIndex((m) => !m.ok);
  const isX1 = (ts: Term[]) => ts.length === 1 && ts[0].x && eq(ts[0].c, rat(1));
  const isConst = (ts: Term[]) => ts.length === 0 || (ts.length === 1 && !ts[0].x);
  const solved = (isX1(s.lhs) && isConst(s.rhs)) || (isX1(s.rhs) && isConst(s.lhs));
  if (!equivalent(s)) {
    const where = firstBad >= 0 ? ` It first went wrong at move ${firstBad + 1} (${s.log[firstBad].kind}).` : "";
    return { pass: false, message: `The equation no longer has the original solution.${where}` };
  }
  if (!solved) return { pass: false, message: "x isn't alone with coefficient 1 on one side yet." };
  const [A, B] = s.orig;
  return { pass: true, message: `x = ${showRat(div(neg(B), A))}.` };
}

export const algProblems = [
  { key: "a1", title: "3x + 5 = 20", src: "3x + 5 = 20" },
  { key: "a2", title: "5x − 7 = 2x + 8", src: "5x - 7 = 2x + 8" },
  { key: "a3", title: "4 − 2x = x + 10", src: "4 - 2x = x + 10" },
].map((p) => ({
  key: p.key,
  title: p.title,
  prompt: `Solve ${p.title} for x by moving terms.`,
  start: () => makeEquation(p.src),
  grade: gradeSolved,
}));
