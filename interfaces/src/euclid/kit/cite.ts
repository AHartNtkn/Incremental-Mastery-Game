// Cited constructions in compact form (brainstorm 07 §3): the player drops a proved construction on
// its inputs and chooses among its possible results; that one commit is the tool's unit. The tool
// returns its declared output only (the figure and a citation record). What the construction gives
// is stated by the player in a separate commit, citing it as the reason (review P4).
// Subject content: the learner does not read this.

import type { Move, MoveSpec } from "../../engine/types";
import { near, type XY } from "./geom";
import type { InferenceDef } from "./ledger";
import { addObj, angKey, drawnThrough, hasPt, nextLabel, pt, ptKey, segKey, type EState, type FactKind } from "./state";

/** A tool input: a point, a drawn segment object (its two ends, sorted), a drawn length (two points on one drawn
 *  straight object, as AD on AB), or an angle between two drawn lines (end, vertex, end). */
export type CiteInput = "pt" | "seg" | "part" | "angle";
export const SIZE: Record<CiteInput, number> = { pt: 1, seg: 2, part: 2, angle: 3 };

/** One possible result: new points (in order), segments to draw (new points by index), and the existing
 *  objects each new point lies on by the construction (incidence read off the construction, not the picture). */
export type CiteResult = { pts: XY[]; segs: [number | string, number | string][]; on?: string[][];
  /** Existing points that lie on a drawn segment by the construction: [index into segs, point]. */
  through?: [number, string][] };

export type CiteDef = {
  unit: string;
  kind: string;
  /** What the commit draws, for the log. */
  caption: string;
  inputs: CiteInput[];
  /** How many results the player chooses among. */
  variants: number;
  /** The result of a variant, or null where it does not exist (or would land on an existing point). */
  place(s: EState, ins: string[][], variant: number): CiteResult | null;
  /** Inputs the construction cannot take (beyond being of the right type). */
  valid?(s: EState, ins: string[][]): boolean;
  /** Why these inputs misuse the construction (scoring only: the citation is committable and marked wrong). */
  misuse?(s: EState, ins: string[][]): string | null;
  /** The same result's variant when inputs are named in the other order (a relettering can swap a
   *  segment's ends, which flips variants read relative to that order). Default: unchanged. */
  reorder?(variant: number, swapped: boolean[]): number;
  /** What each input is, for the view's prompt (the greater, the less, ...). */
  roles?: string[];
  /** The points the citation record keeps: inputs and new points, in the order the statement rule reads them. */
  record(ins: string[][], made: string[], variant: number): string[];
};

const segObj = (s: EState, p: string, q: string) => s.objs.find((o) => o.kind === "seg" && [o.a, o.b].sort().join() === [p, q].sort().join());
const lineObj = (s: EState, p: string, q: string) => segObj(s, p, q) ?? s.objs.find((o) => o.kind !== "circle" && pt(s, p).on.includes(o.id) && pt(s, q).on.includes(o.id));

function inputValues(s: EState, k: CiteInput): string[][] {
  if (k === "pt") return s.pts.map((p) => [p.id]);
  if (k === "seg") return s.objs.filter((o) => o.kind === "seg").map((o) => [o.a, o.b].sort());
  if (k === "part") { const ids = s.pts.map((p) => p.id).sort(); return ids.flatMap((a, i) => ids.slice(i + 1).filter((b) => drawnThrough(s, a, b)).map((b) => [a, b])); }
  const ids = s.pts.map((p) => p.id).sort(), out: string[][] = [];
  for (const v of ids) {
    const arms = ids.filter((a) => a !== v && drawnThrough(s, v, a));
    for (let i = 0; i < arms.length; i++) for (let j = i + 1; j < arms.length; j++) {
      const [A, V, B] = [pt(s, arms[i]), pt(s, v), pt(s, arms[j])];
      const cross = (A.x - V.x) * (B.y - V.y) - (A.y - V.y) * (B.x - V.x);
      if (Math.abs(cross) > 1e-6 * Math.hypot(A.x - V.x, A.y - V.y) * Math.hypot(B.x - V.x, B.y - V.y)) out.push([arms[i], v, arms[j]]);
    }
  }
  return out;
}

function split(def: CiteDef, m: Move): { ins: string[][]; variant: number } | null {
  const a = m.args.map(String);
  const n = def.inputs.reduce((t, k) => t + SIZE[k], 0);
  if (a.length !== n + 1) return null;
  let i = 0;
  const ins = def.inputs.map((k) => { const x = a.slice(i, i + SIZE[k]); i += SIZE[k]; return x; });
  return { ins, variant: Number(a[n]) };
}

/** An input of this type exists in the figure (views check each tap with it). */
export function inputOk(s: EState, k: CiteInput, x: string[]): boolean {
  if (!x.every((p) => hasPt(s, p))) return false;
  if (k === "pt") return true;
  if (k === "seg") return x[0] < x[1] && !!segObj(s, x[0], x[1]);
  if (k === "part") return x[0] < x[1] && drawnThrough(s, x[0], x[1]);
  return x[0] < x[2] && inputValues(s, "angle").some((y) => y.join() === x.join());
}

function result(def: CiteDef, s: EState, ins: string[][], variant: number): CiteResult | null {
  if (!Number.isInteger(variant) || variant < 0 || variant >= def.variants) return null;
  if (def.valid && !def.valid(s, ins)) return null;
  const r = def.place(s, ins, variant);
  return r && r.pts.every((xy) => !s.pts.some((p) => near(p, xy))) ? r : null;
}

/** Cite tools by move kind, for views that build the citation. */
export const CITES: Record<string, CiteDef> = {};

export function citeSpec(def: CiteDef): MoveSpec<EState> {
  CITES[def.kind] = def;
  const combos = (s: EState): string[][][] => def.inputs.reduce<string[][][]>((acc, k) => acc.flatMap((c) => inputValues(s, k).map((v) => [...c, v])), [[]]);
  const accepts = (s: EState, m: Move) => {
    const sp = split(def, m);
    return !!sp && sp.ins.every((x, i) => inputOk(s, def.inputs[i], x)) && !!result(def, s, sp.ins, sp.variant);
  };
  return {
    kind: def.kind, unit: def.unit, step: "cite construction", bundle: ["drop tool on its inputs", "choose the result"],
    // Each construction gives its own figure, so which tool to use is a plan (the ch.* units), not a card
    // choice between rivals: no two tools conclude the same kind, and no pick among tools is graded.
    effects: ["draw", "citation"], maxDeps: 4, menu: "tools", concludes: `construction:${def.unit}`,
    offers: (s) => combos(s).flatMap((ins) => [...Array(def.variants).keys()].filter((v) => !!result(def, s, ins, v)).map((v) => ({ kind: def.kind, args: [...ins.flat(), v] }))),
    accepts,
    apply: (s, m) => {
      const { ins, variant } = split(def, m)!;
      const r = result(def, s, ins, variant)!;
      let t: EState = s;
      const made: string[] = [];
      r.pts.forEach((xy, i) => {
        const id = nextLabel(t);
        made.push(id);
        t = { ...t, pts: [...t.pts, { id, x: xy.x, y: xy.y, on: [...(r.on?.[i] ?? [])] }] };
      });
      const name = (x: number | string) => (typeof x === "number" ? made[x] : x);
      const ids = r.segs.map(([a, b]) => { const x = addObj(t, "seg", name(a), name(b)); t = x.state; return x.id; });
      for (const [k, p] of r.through ?? []) t = { ...t, pts: t.pts.map((q) => (q.id === p ? { ...q, on: [...q.on, ids[k]] } : q)) };
      t = { ...t, cited: [...(t.cited ?? []), { unit: def.unit, pts: def.record(ins, made, variant) }] };
      return { state: t, effects: [{ kind: "draw", unit: def.unit, detail: `${def.caption}: ${made.join(", ")}` }, { kind: "citation", unit: def.unit }] };
    },
    verdict: (s, m) => { const sp = split(def, m); const e = sp && def.misuse?.(s, sp.ins); return e ? { ok: false, error: e } : { ok: true }; },
    deps: (s, m) => {
      const { ins } = split(def, m)!;
      return ins.flatMap((x, i) => {
        const k = def.inputs[i];
        if (k === "pt") return [`pt:${x[0]}`];
        if (k === "seg") return [`obj:${segObj(s, x[0], x[1])!.id}`];
        if (k === "part") return [`obj:${lineObj(s, x[0], x[1])!.id}`];
        return [lineObj(s, x[1], x[0]), lineObj(s, x[1], x[2])].flatMap((o) => (o ? [`obj:${o.id}`] : []));
      });
    },
    products: (before, after) => {
      const made = after.pts.slice(before.pts.length);
      const objs = after.objs.slice(before.objs.length);
      return [...made.flatMap((p) => [`pt:${p.id}`, `cite:${p.id}`, ...p.on.filter((o) => before.objs.some((b) => b.id === o)).map((o) => `on:${p.id}:${o}`)]),
        ...objs.flatMap((o) => [`obj:${o.id}`, ...after.pts.filter((p) => p.on.includes(o.id)).map((p) => `on:${p.id}:${o.id}`)])];
    },
    key: (s, m) => {
      const { ins, variant } = split(def, m)!;
      const r = result(def, s, ins, variant)!;
      const ik = ins.map((x, i) => (def.inputs[i] === "pt" ? ptKey(s, x[0]) : def.inputs[i] !== "angle" ? segKey(s, x.join("")) : angKey(s, x.join(""))));
      const pk = r.pts.map((xy) => `${Math.round(xy.x * 1e3) / 1e3},${Math.round(xy.y * 1e3) / 1e3}`);
      return `${def.unit}(${ik.join(";")}⇒${pk.join(";")})`;
    },
    describe: (_s, m) => {
      const { ins, variant } = split(def, m)!;
      return `${def.caption} on ${ins.map((x) => x.join("")).join(", ")} (result ${variant + 1})`;
    },
  };
}

/** Where each variant's first new point lands, for views that let the player choose the result. */
export function citeChoices(def: CiteDef, s: EState, ins: string[][]): { variant: number; at: XY }[] {
  return [...Array(def.variants).keys()].flatMap((v) => { const r = result(def, s, ins, v); return r ? [{ variant: v, at: r.pts[0] }] : []; });
}

/** Stating what a cited construction gives. The premise is the constructed point; the citation record
 *  supplies the rest. Wrong options are the other parts among the record's points. */
export function citedStatement(o: {
  unit: string; kind: string; caption: string; concl: FactKind;
  /** Indices in the record of the constructed points, any of which can be the premise. */
  at: number[];
  gives(rec: string[]): string[][];
  parts(rec: string[]): string[];
}): InferenceDef {
  const rec = (s: EState, p: string) => (s.cited ?? []).find((c) => c.unit === o.unit && o.at.some((i) => c.pts[i] === p))?.pts;
  return {
    // its own shelf: only this card states what this construction gives, so no pick is graded
    unit: o.unit, kind: o.kind, slots: ["pt"], caption: o.caption, concl: o.concl, maxDeps: 1, menu: `cite:${o.unit}`,
    shape: (s, [p]) => !!rec(s, p),
    premiseError: (s, [p]) => (rec(s, p) ? null : `${p} was not made with this construction.`),
    follows: (s, [p]) => o.gives(rec(s, p)!),
    conclusionSegs: (s, [p]) => { const r = rec(s, p); return r ? o.parts(r) : []; },
    deps: (_s, [p]) => [`cite:${p}`],
  };
}

export const unit = (a: XY, b: XY): XY => { const L = Math.hypot(b.x - a.x, b.y - a.y); return { x: (b.x - a.x) / L, y: (b.y - a.y) / L }; };
export const along = (a: XY, d: XY, t: number): XY => ({ x: a.x + d.x * t, y: a.y + d.y * t });
export const rotate = (d: XY, deg: number): XY => { const r = (deg * Math.PI) / 180; return { x: d.x * Math.cos(r) - d.y * Math.sin(r), y: d.x * Math.sin(r) + d.y * Math.cos(r) }; };
