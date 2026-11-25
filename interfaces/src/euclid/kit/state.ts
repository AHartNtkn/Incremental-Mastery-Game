// The Book I workspace: a figure (points, drawn objects, incidences made by
// construction) and a ledger of statements with their reasons. Floor only:
// nothing here creates a statement or marks a point by itself.

import { crossings, dist, near, type Shape, type XY } from "./geom";

export type Pt = { id: string; x: number; y: number; on: string[] };
export type Obj = { id: string; kind: "seg" | "circle" | "ext"; a: string; b: string };
/** A statement "seg = seg". Segments are named by sorted point ids, e.g. "AB". */
export type Fact = { id: string; s: [string, string]; rule: string; prem: string[]; sound: boolean; given?: boolean };
/** A statement the item asks the player to check, and the player's rejections of rules for it. */
export type Cand = { id: string; s: [string, string] };
export type Rejection = { cand: string; unit: string; sound: boolean };
export type EState = { pts: Pt[]; objs: Obj[]; facts: Fact[]; nObj: number; nFact: number; cited?: { unit: string; pts: string[] }[]; cands?: Cand[]; rejected?: Rejection[] };

/** What a commit actually changed, read off the two states (G3 audits this against the commit). */
export function audit(before: EState, after: EState): { kind: string; unit?: string }[] {
  const out: { kind: string; unit?: string }[] = [];
  for (const f of after.facts) if (!before.facts.some((g) => g.id === f.id)) out.push({ kind: "statement", unit: f.rule });
  for (const p of after.pts) {
    const q = before.pts.find((x) => x.id === p.id);
    if (!q) out.push({ kind: "point" });
    else if (q.on.length !== p.on.length) out.push({ kind: "incidence" });
  }
  for (const o of after.objs) if (!before.objs.some((x) => x.id === o.id)) out.push({ kind: "object" });
  for (const c of after.cited ?? []) if (!(before.cited ?? []).includes(c)) out.push({ kind: "citation", unit: c.unit });
  for (const r of after.rejected ?? []) if (!(before.rejected ?? []).includes(r)) out.push({ kind: "judgment", unit: r.unit });
  return out;
}

export const EXT_LEN = 40; // an extension runs this many times its segment's length (past any canvas)

export const seg = (p: string, q: string) => [p, q].sort().join("");
export const segPts = (s: string): [string, string] => [s[0], s[1]];
export const pairKey = (a: string, b: string) => [a, b].sort().join("=");

export function pt(s: EState, id: string): Pt {
  const p = s.pts.find((q) => q.id === id);
  if (!p) throw new Error(`no point ${id}`);
  return p;
}
export const hasPt = (s: EState, id: string) => s.pts.some((p) => p.id === id);
export const obj = (s: EState, id: string) => s.objs.find((o) => o.id === id);
export const fact = (s: EState, id: string) => s.facts.find((f) => f.id === id);
export const onObj = (s: EState, p: string, o: string) => hasPt(s, p) && pt(s, p).on.includes(o);

export function shape(s: EState, o: Obj): Shape {
  const a = pt(s, o.a), b = pt(s, o.b);
  if (o.kind === "circle") return { kind: "circle", c: a, r: dist(a, b) };
  const d = { x: b.x - a.x, y: b.y - a.y };
  if (o.kind === "seg") return { kind: "lin", p: a, d, t0: 0, t1: 1 };
  return { kind: "lin", p: b, d, t0: 0, t1: EXT_LEN };
}

/** Points that lie on a new object by its definition (no marking needed). */
export function definingPts(o: Obj): string[] {
  if (o.kind === "seg") return [o.a, o.b];
  if (o.kind === "circle") return [o.b];
  return [o.b];
}

const LABELS = "CDEFGHIJKLMNOPQRSTUVWXYZ";
export function nextLabel(s: EState): string {
  const used = new Set(s.pts.map((p) => p.id));
  for (const L of "AB" + LABELS) if (!used.has(L)) return L;
  throw new Error("out of labels");
}

export function addObj(s: EState, kind: Obj["kind"], a: string, b: string): { state: EState; id: string } {
  const id = `o${s.nObj + 1}`;
  const o: Obj = { id, kind, a, b };
  const def = new Set(definingPts(o));
  return {
    id,
    state: { ...s, nObj: s.nObj + 1, objs: [...s.objs, o], pts: s.pts.map((p) => (def.has(p.id) ? { ...p, on: [...p.on, id] } : p)) },
  };
}

export function addFact(s: EState, s1: string, s2: string, rule: string, prem: string[], sound: boolean): { state: EState; id: string } {
  const id = `f${s.nFact + 1}`;
  const pair = [s1, s2].sort() as [string, string];
  return { id, state: { ...s, nFact: s.nFact + 1, facts: [...s.facts, { id, s: pair, rule, prem, sound }] } };
}

export const hasFact = (s: EState, s1: string, s2: string, soundOnly = true) =>
  s.facts.some((f) => pairKey(f.s[0], f.s[1]) === pairKey(s1, s2) && (!soundOnly || f.sound));

/** Q strictly between P and R, read off the construction (base reading of incidence and order). */
export function between(s: EState, P: string, Q: string, R: string): boolean {
  if (new Set([P, Q, R]).size < 3) return false;
  for (const o of s.objs) {
    if (o.kind === "seg" && seg(o.a, o.b) === seg(P, R) && onObj(s, Q, o.id)) return true;
    if (o.kind === "ext" && o.b === Q && ((o.a === P && onObj(s, R, o.id)) || (o.a === R && onObj(s, P, o.id)))) return true;
  }
  return false;
}

/** Same drawn object (no repeats): same kind and same point set (circles: same centre and radius). */
export function sameObj(s: EState, k: Obj["kind"], a: string, b: string): boolean {
  return s.objs.some((o) => {
    if (o.kind !== k) return false;
    if (k === "seg") return seg(o.a, o.b) === seg(a, b);
    if (k === "ext") return o.a === a && o.b === b;
    return o.a === a && Math.abs(dist(pt(s, o.a), pt(s, o.b)) - dist(pt(s, a), pt(s, b))) < 1e-4;
  });
}

export type Crossing = { o1: string; o2: string; idx: number; xy: XY; existing?: string };
/** Crossings of two drawn objects that are not yet marked as lying on both. */
export function openCrossings(s: EState): Crossing[] {
  const out: Crossing[] = [];
  for (let i = 0; i < s.objs.length; i++)
    for (let j = i + 1; j < s.objs.length; j++) {
      const o1 = s.objs[i], o2 = s.objs[j];
      crossings(shape(s, o1), shape(s, o2)).forEach((xy, idx) => {
        const ex = s.pts.find((p) => near(p, xy));
        if (ex && ex.on.includes(o1.id) && ex.on.includes(o2.id)) return;
        out.push({ o1: o1.id, o2: o2.id, idx, xy, existing: ex?.id });
      });
    }
  return out;
}

const r4 = (v: number) => Math.round(v * 1e3) / 1e3;
export const ptKey = (s: EState, id: string) => {
  const p = pt(s, id);
  return `${r4(p.x)},${r4(p.y)}`;
};
export const objKey = (s: EState, id: string) => {
  const o = obj(s, id)!;
  return `${o.kind}(${ptKey(s, o.a)};${ptKey(s, o.b)})`;
};
export const segKey = (s: EState, sg: string) => [ptKey(s, sg[0]), ptKey(s, sg[1])].sort().join("|");
export const factKey = (s: EState, id: string) => {
  const f = fact(s, id)!;
  return [segKey(s, f.s[0]), segKey(s, f.s[1])].sort().join("=");
};

/** Every nameable segment (pair of points). */
export const allSegs = (s: EState) => {
  const ids = s.pts.map((p) => p.id).sort();
  const out: string[] = [];
  for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) out.push(ids[i] + ids[j]);
  return out;
};
