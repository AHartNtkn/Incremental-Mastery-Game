// The test fixture course's item modules: a small hand-written course the core tests run on (the game itself runs only
// real subjects, grade 4 being the demo). Its
// DAG, town and coin schedule are data in game/test-fixtures/stub/, assembled like
// any subject's (src/content/package.ts; the package is stub-package.ts, so
// this module, which the reference-path stage reads, imports no stage output). Its items are real engine modules, so
// the game exercises the same code path it will use with the real content. The
// breakdown here is a placeholder, not a skill analysis.

import { Catalog } from "../../../interfaces/src/engine/session";
import type { Item, MoveSpec, SkillModule } from "../../../interfaces/src/engine/types";
import type { Puzzle } from "../../../interfaces/src/engine/puzzle";
import { mulberry32 } from "../core/planner";
import dag from "../../test-fixtures/stub/dag.json";
import type { DagFile } from "./schema";
import type { ItemModule } from "./package";

/** Typed-number state: the question and the value entered (if any). */
export type NumState = { widget: "number"; q: string; expected: number; value: number | null };
/** Rectangle on a grid. */
export type RectState = { widget: "rect"; area: number; perim: number | null; w: number; h: number; max: number };
type S = NumState | RectState;

const rngFor = (seed: number) => mulberry32(seed * 7919 + 17);
const int = (r: () => number, lo: number, hi: number) => lo + Math.floor(r() * (hi - lo + 1));

type Gen = (seed: number) => { q: string; expected: number };
const GENS: Record<string, Gen> = {
  add: (seed) => {
    const r = rngFor(seed), a = int(r, 120, 899), b = int(r, 105, 999 - a > 105 ? 999 - a : 199);
    return { q: `${a} + ${b}`, expected: a + b };
  },
  sub: (seed) => {
    const r = rngFor(seed), a = int(r, 300, 999), b = int(r, 101, a - 50);
    return { q: `${a} − ${b}`, expected: a - b };
  },
  multf: (seed) => {
    const r = rngFor(seed), a = int(r, 3, 9), b = int(r, 3, 9);
    return { q: `${a} × ${b}`, expected: a * b };
  },
  mult1: (seed) => {
    const r = rngFor(seed), a = int(r, 23, 389), b = int(r, 3, 9);
    return { q: `${a} × ${b}`, expected: a * b };
  },
  divf: (seed) => {
    const r = rngFor(seed), a = int(r, 3, 9), b = int(r, 3, 9);
    return { q: `${a * b} ÷ ${a}`, expected: b };
  },
};

function numberModule(unit: string): SkillModule<S> {
  const spec: MoveSpec<S> = {
    kind: `answer.${unit}`, unit, step: "answer", effects: ["value"], maxDeps: 0,
    offers: () => [],
    accepts: (_s, m) => Number.isInteger(Number(m.args[0])),
    apply: (s, m) => ({ state: { ...(s as NumState), value: Number(m.args[0]) }, effects: [{ kind: "value", unit }] }),
    verdict: (s, m) => (Number(m.args[0]) === (s as NumState).expected ? { ok: true } : { ok: false, error: `${(s as NumState).q} is not ${m.args[0]}` }),
    deps: () => [], products: () => [], key: (_s, m) => `answer:${m.args[0]}`, describe: (_s, m) => `answer ${m.args[0]}`,
  };
  return {
    unit, role: "execute", node: unit, moves: [spec],
    annotations: { answer: { goal: "Work it out.", direction: "Enter {0}.", why: "That is the result." } },
    explain: (s, m) => `Not ${m.args[0]}. Look at ${(s as NumState).q} again.`,
  };
}

function rectModule(unit: string): SkillModule<S> {
  const spec: MoveSpec<S> = {
    kind: `resize.${unit}`, unit, step: "resize", effects: ["shape"], maxDeps: 0,
    offers: (s) => {
      const r = s as RectState, out = [];
      for (let w = 1; w <= r.max; w++) for (let h = 1; h <= r.max; h++) out.push({ kind: `resize.${unit}`, args: [w, h] });
      return out;
    },
    accepts: (s, m) => [0, 1].every((i) => Number.isInteger(Number(m.args[i])) && Number(m.args[i]) >= 1 && Number(m.args[i]) <= (s as RectState).max),
    apply: (s, m) => ({ state: { ...(s as RectState), w: Number(m.args[0]), h: Number(m.args[1]) }, effects: [{ kind: "shape", unit }] }),
    verdict: (s, m) => {
      const r = s as RectState, w = Number(m.args[0]), h = Number(m.args[1]);
      if (w * h !== r.area) return { ok: false, error: `area ${w * h}, not ${r.area}` };
      if (r.perim !== null && 2 * (w + h) !== r.perim) return { ok: false, error: `perimeter ${2 * (w + h)}, not ${r.perim}` };
      return { ok: true };
    },
    deps: () => [], products: () => [], key: (_s, m) => `rect:${m.args[0]}x${m.args[1]}`, describe: (_s, m) => `${m.args[0]} by ${m.args[1]}`,
  };
  return {
    unit, role: "execute", node: unit, moves: [spec],
    annotations: { resize: { goal: "Make the rectangle.", direction: "Drag the corner to {0} by {1}.", why: "Its area and sides now match." } },
    explain: (_s, m, v) => `That rectangle has ${v.error}.`,
  };
}

/** Area problems with a whole-number answer, from a seed. */
function rectGiven(seed: number, withPerim: boolean): RectState {
  const r = rngFor(seed);
  for (;;) {
    const w = int(r, 2, 9), h = int(r, 2, 9);
    if (w === h && withPerim) continue;
    // With a perimeter, the answer is unique up to orientation.
    return { widget: "rect", area: w * h, perim: withPerim ? 2 * (w + h) : null, w: 1, h: 1, max: 12 };
  }
}

const D = dag as unknown as DagFile;

function buildItems(): { catalog: Catalog<S>; items: Record<string, Item<S>> } {
  const modules: SkillModule<S>[] = [];
  const items: Record<string, Item<S>> = {};
  for (const [id, it] of Object.entries(D.items ?? {})) {
    const unit = it.node;
    const fmt = String(it.params?.gen ?? "");
    if (!modules.some((m) => m.unit === unit)) modules.push(it.format === "rect" ? rectModule(unit) : numberModule(unit));
    if (it.format === "rect") {
      const withPerim = fmt === "area_perim";
      const solve = (s: RectState) => {
        for (let w = 1; w <= s.max; w++) for (let h = 1; h <= s.max; h++) if (w * h === s.area && (s.perim === null || 2 * (w + h) === s.perim)) return [w, h];
        return [1, 1];
      };
      items[id] = {
        id, node: it.node, claim: unit, kind: it.kind === "lesson" ? "lesson" : "gate", palette: [unit], budget: 1, goalLeaves: 1, 
        prompt: withPerim ? "Draw a rectangle with the given area and perimeter." : "Draw a rectangle with the given area.",
        givens: (seed) => rectGiven(seed, withPerim),
        promptFor: (seed) => {
          const g = rectGiven(seed, withPerim);
          return withPerim ? `Draw a rectangle with area ${g.area} squares and perimeter ${g.perim}.` : `Draw a rectangle with area ${g.area} squares.`;
        },
        grade: (s) => {
          const r = s as RectState;
          if (r.w * r.h !== r.area) return { ok: false, error: `The area is ${r.w * r.h}; it must be ${r.area}.` };
          if (r.perim !== null && 2 * (r.w + r.h) !== r.perim) return { ok: false, error: `The perimeter is ${2 * (r.w + r.h)}; it must be ${r.perim}.` };
          return { ok: true };
        },
        script: [],
        scriptFor: (seed) => [{ move: { kind: `resize.${unit}`, args: solve(rectGiven(seed, withPerim)) }, instructional: true }],
      };
      items[id].script = items[id].scriptFor!(0);
    } else {
      const gen = GENS[fmt];
      const given = (seed: number): NumState => ({ widget: "number", ...gen(seed), value: null });
      items[id] = {
        id, node: it.node, claim: unit, kind: it.kind === "lesson" ? "lesson" : "gate", palette: [unit], budget: 1, goalLeaves: 1, 
        prompt: "Work it out.", givens: given, promptFor: (seed) => `Work out ${given(seed).q}.`,
        grade: (s) => ((s as NumState).value === (s as NumState).expected ? { ok: true } : { ok: false, error: (s as NumState).value === null ? "No answer entered." : `${(s as NumState).q} is not ${(s as NumState).value}.` }),
        script: [],
        scriptFor: (seed) => [{ move: { kind: `answer.${unit}`, args: [given(seed).expected] }, instructional: true, goal: `Work out ${given(seed).q}.` }],
      };
      items[id].script = items[id].scriptFor!(0);
    }
  }
  return { catalog: new Catalog<S>([], modules), items };
}

const built = buildItems();

export const STUB_LABEL = "stub (placeholder content)";
/** The stub's catalog, exported as every subject's item module exports it (game/tools/subjects.ts reads it). */
export const CATALOG = built.catalog;
/** The fixture's one puzzle: a field of 36 squares, fenced with as little fence and as few moves as can be. Three
 *  metrics, so the chart has an area and its trade-offs are exercised; a test fixture, not a chosen puzzle. */
const FIELD = 36, GRID = 12;
export const PUZZLES: Record<string, Puzzle<S>> = {
  field: {
    id: "field", prompt: `Fence a field of ${FIELD} squares with as little fence as you can.`, moves: ["resize.area"],
    givens: () => ({ widget: "rect", area: FIELD, perim: null, w: 1, h: 1, max: GRID }),
    solved: (s) => ((s as RectState).w * (s as RectState).h === FIELD ? { ok: true } : { ok: false, error: `The field must be ${FIELD} squares.` }),
    metrics: [
      { id: "fence", name: "fence", worst: 2 * (FIELD / 3 + 3), ideal: 4 * Math.sqrt(FIELD), of: (s) => 2 * ((s as RectState).w + (s as RectState).h) },
      { id: "moves", name: "moves", worst: 4, ideal: 1, of: (_s, moves) => moves.length },
      { id: "side", name: "longest side", worst: GRID, ideal: Math.sqrt(FIELD), of: (s) => Math.max((s as RectState).w, (s as RectState).h) },
    ],
    curated: [[24, 1, 6]],
    epsilon: 0.1,
  },
};

export const STUB_MODULE: ItemModule = {
  CATALOG: built.catalog, ITEMS: built.items, PUZZLES,
  show: (_id, s: S) => (s.widget === "number" ? `${s.q} = ${s.value ?? "?"}` : `${s.w} by ${s.h}`),
};

