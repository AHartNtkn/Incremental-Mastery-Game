// The automated quality gates of brainstorm 08 §4, subject-free.
// Each gate returns pass/fail with findings; nothing here is waived silently.

import { annotated } from "./annotate";
import { enumerateRoutes, twoDistance, type Enumeration } from "./enumerate";
import { sameMove } from "./guide";
import { Session, type Catalog } from "./session";
import type { Item, Move } from "./types";

export type GateResult = { gate: string; item?: string; pass: boolean; findings: string[] };
export type Registry = { registry: Record<string, { role: string }>; base: string[]; problems: Record<string, Record<string, string[]>> };

const ok = (gate: string, findings: string[], item?: string): GateResult => ({ gate, item, pass: findings.length === 0, findings });

function rand(seed: number) {
  let a = seed >>> 0;
  return () => ((a = (a * 1664525 + 1013904223) >>> 0) / 4294967296);
}

/** G1: every move owned by exactly one registered unit; palettes and nodes resolve. */
export function g1Contract<S>(cat: Catalog<S>, items: Item<S>[], reg: Registry, pendingBase: string[]): GateResult {
  const f: string[] = [];
  const known = new Set([...Object.keys(reg.registry), ...reg.base]);
  for (const [unit, mod] of cat.modules) {
    if (!known.has(unit)) f.push(pendingBase.includes(unit) ? `${unit}: declared base here, not yet in the registry's BASE (pending DAG thread)` : `${unit}: not a registry production or base`);
    if (mod.role !== "base" && reg.registry[unit] && reg.registry[unit].role !== mod.role) f.push(`${unit}: role ${mod.role} but registry says ${reg.registry[unit].role}`);
    for (const sp of mod.moves) if (!sp.step) f.push(`${sp.kind}: no step label`);
  }
  for (const it of items) for (const u of it.palette) if (!cat.modules.has(u)) f.push(`${it.id}: palette unit ${u} has no module`);
  return ok("G1 contract", f);
}

/** Random sound walk used by G2, G3 and G9: commits drawn from the offers, sound ones only. */
function walk<S>(cat: Catalog<S>, item: Item<S>, seed: number, steps: number, wrongEvery = 0): Session<S>[] {
  const r = rand(seed);
  const lesson = new Session(cat, item, "lesson", () => 0, seed % 5);
  const test = new Session(cat, item, "test", () => 0, seed % 5);
  for (let i = 0; i < steps; i++) {
    const offers = test.offers();
    if (!offers.length) break;
    const pick = (want: boolean) => {
      const pool = offers.filter((m) => cat.spec(m.kind).verdict(test.state, m).ok === want);
      return pool.length ? pool[Math.floor(r() * pool.length)] : undefined;
    };
    const m = (wrongEvery && i % wrongEvery === wrongEvery - 1 && pick(false)) || pick(true);
    if (!m) break;
    if (cat.spec(m.kind).accepts(lesson.state, m)) lesson.commit(m); // a refused wrong move leaves the lesson behind
    test.commit(m);
  }
  return [lesson, test];
}

const canon = (ms: Move[]) => ms.map((m) => `${m.kind}(${m.args.join(",")})`).sort().join(";");

/** G2: lessons and tests offer the same moves and reach the same states. */
export function g2ModeBlind<S>(cat: Catalog<S>, items: Item<S>[], walks = 20): GateResult {
  const f: string[] = [];
  for (const sp of cat.specs.values()) {
    if (sp.offers.length > 1 || sp.apply.length > 2 || sp.verdict.length > 2 || sp.accepts.length > 2) f.push(`${sp.kind}: a move function takes an extra argument (mode?)`);
  }
  for (const it of items)
    for (let w = 0; w < walks; w++) {
      const r = rand(w + 1);
      const lesson = new Session(cat, it, "lesson", () => 0, w % 5), test = new Session(cat, it, "test", () => 0, w % 5);
      for (let i = 0; i < 6; i++) {
        const a = canon(lesson.offers()), b = canon(test.offers());
        if (a !== b) { f.push(`${it.id}: offers differ between lesson and test at step ${i} of walk ${w}`); break; }
        if (JSON.stringify(lesson.state) !== JSON.stringify(test.state)) { f.push(`${it.id}: states differ at step ${i}`); break; }
        const sound = test.offers().filter((m) => cat.spec(m.kind).verdict(test.state, m).ok);
        if (!sound.length) break;
        const m = sound[Math.floor(r() * sound.length)];
        lesson.commit(m); test.commit(m);
      }
    }
  return ok("G2 mode blindness", f);
}

/** G3: every unit effect comes from one commit of that unit; every other effect is floor or base. */
export function g3NoAutomation<S>(cat: Catalog<S>, items: Item<S>[], sources: Record<string, string>): GateResult {
  const f: string[] = [];
  const baseUnits = new Set(cat.base.map((b) => b.unit));
  const check = (s: Session<S>, label: string) => {
    for (const e of s.log) {
      if (!e.accepted || e.unit === "glue") continue;
      const sp = cat.spec(e.move.kind);
      for (const x of e.effects) {
        if (!sp.effects.includes(x.kind)) f.push(`${label}: ${sp.kind} produced undeclared effect ${x.kind}`);
        if (x.unit && x.unit !== e.unit) f.push(`${label}: ${sp.kind} (unit ${e.unit}) performed a step of ${x.unit}`);
        if (!x.unit && !baseUnits.has(e.unit)) f.push(`${label}: ${sp.kind} produced an unowned effect ${x.kind} outside base`);
      }
    }
  };
  for (const it of items) {
    const s = new Session(cat, it, "test", () => 0);
    for (const st of it.script) s.commit(st.move);
    check(s, `${it.id} script`);
    for (let w = 0; w < 10; w++) walk(cat, it, w + 100, 8, 3).forEach((x) => check(x, `${it.id} walk ${w}`));
  }
  // Only search and gates may call an oracle; sessions, the guide and views never do.
  for (const [path, src] of Object.entries(sources))
    if (/\.oracle\b|oracle\?\.\(/.test(src) && !/engine\/(enumerate|gates)\.ts$/.test(path) && !/\/kit\/|\/skills\//.test(path)) f.push(`${path}: calls an oracle`);
  const guideSrc = Object.entries(sources).find(([p]) => p.endsWith("engine/guide.ts"))?.[1] ?? "";
  if (/\.apply\(|from "\.\/session"/.test(guideSrc)) f.push("engine/guide.ts can reach apply or the session");
  return ok("G3 no automation", f);
}

/** G4: the annotated script replays and passes, on the canonical givens and on fresh ones. */
export function g4Solvable<S>(cat: Catalog<S>, it: Item<S>, fresh = 90): GateResult {
  const f: string[] = [];
  const steps = annotated(cat, it);
  steps.forEach((st, i) => { if (!st.goal || (st.instructional && !st.direction)) f.push(`step ${i}: missing goal or direction`); });
  for (let seed = 0; seed <= fresh; seed++) {
    const s = new Session(cat, it, "test", () => 0, seed);
    let broke = false;
    for (const [i, st] of it.script.entries()) {
      try {
        const r = s.commit(st.move);
        if (!r.verdict.ok) { f.push(`seed ${seed}, step ${i}: ${r.verdict.error}`); broke = true; break; }
      } catch (e) { f.push(`seed ${seed}, step ${i}: ${(e as Error).message}`); broke = true; break; }
    }
    if (!broke) { const v = s.submit(); if (!v.ok) f.push(`seed ${seed}: ${v.error}`); }
    if (f.length > 5) break;
  }
  if (it.script.length > it.budget) f.push(`script has ${it.script.length} moves, over the cap ${it.budget}`);
  return ok("G4 solvability", f, it.id);
}

/** G5: the guide never plays; goal first, direction after the delay; only the directed move advances it. */
export function g5Guide<S>(cat: Catalog<S>, it: Item<S>): GateResult {
  const f: string[] = [];
  let t = 0;
  const s = new Session(cat, it, "guide", () => t, 0, 1000);
  const before = JSON.stringify(s.state);
  t = 5000;
  if (JSON.stringify(s.state) !== before) f.push("state changed with no player move");
  t = 0;
  const g = s.guide!;
  for (const [i, st] of it.script.entries()) {
    const early = g.view(t + 10), late = g.view(t + 2000);
    if (!early.goal) f.push(`step ${i}: no goal at onset`);
    if (early.direction) f.push(`step ${i}: direction shown before the delay`);
    if (st.instructional && !late.direction) f.push(`step ${i}: no direction after the delay`);
    const wrong = s.offers().find((m) => !sameMove(m, st.move));
    if (wrong) {
      const r = s.commit(wrong);
      if (r.accepted) f.push(`step ${i}: guide accepted a move it did not direct`);
    }
    t += i % 2 ? 300 : 2500; // alternate unaided and directed commits
    const r = s.commit(st.move);
    if (!r.accepted) f.push(`step ${i}: directed move refused`);
    const rec = s.log[s.log.length - 1].guide!;
    if (rec.directed !== (i % 2 === 0 && st.instructional)) f.push(`step ${i}: directed flag wrong`);
  }
  if (!g.done) f.push("guide did not finish");
  if (!s.submit().ok) f.push("guided run does not pass");
  return ok("G5 guide never plays", f, it.id);
}

/** G7: exhaustive routes, no tie, claim forced, every other unit has a gate somewhere. */
export function g7Routes<S>(cat: Catalog<S>, it: Item<S>, e: Enumeration, realizedUnits: Set<string>): GateResult {
  const f: string[] = [];
  const baseUnits = new Set(cat.base.map((b) => b.unit));
  if (!e.exhausted) f.push(`search not exhausted: every route of at most ${e.depthCompleted} moves was checked, the cap is ${e.budget} (${e.states} states)`);
  if (!e.routes.length && e.exhausted) f.push("no successful route within the cap");
  const tied = e.possible.filter((u) => !e.forced.includes(u));
  if (tied.length) f.push(`tie: units on some routes but not all: ${tied.join(", ")}`);
  if (it.palette.includes(it.claim)) {
    const d = twoDistance(e, (r) => r.units.includes(it.claim));
    if (!d.forced && e.exhausted) f.push(`claim ${it.claim} not forced: d+ = ${d.dPlus}, d- = ${d.dMinus}, cap ${e.budget}`);
  }
  for (const u of e.forced) if (!baseUnits.has(u) && u !== it.claim && !realizedUnits.has(u)) f.push(`calls ${u}, whose gate is not realized`);
  return ok("G7 routes", f, it.id);
}

/** G8: at every step of the script, the step's own move has committable wrong options. */
export function g8WrongOptions<S>(cat: Catalog<S>, it: Item<S>): GateResult {
  const f: string[] = [];
  const s = new Session(cat, it, "test", () => 0);
  for (const [i, st] of it.script.entries()) {
    const sp = cat.spec(st.move.kind);
    const mod = cat.modules.get(sp.unit)!;
    const own = s.offers().filter((m) => m.kind === st.move.kind);
    if (!own.some((m) => sameMove(m, st.move))) f.push(`step ${i}: the right move is not among the offers`);
    if (mod.role === "execute") {
      // a cited tool is never unsound; what it must not do is give its placement away
      if (own.length < 2) f.push(`step ${i} (${sp.kind}): the only placement offered is the right one`);
    } else if (mod.role !== "base") {
      const wrong = own.filter((m) => !sp.verdict(s.state, m).ok);
      if (!wrong.length) f.push(`step ${i} (${sp.kind}): no committable wrong option`);
    }
    s.commit(st.move);
  }
  for (const mod of cat.modules.values())
    for (const menu of mod.menus ?? []) {
      if (menu.options.length < 2) f.push(`${mod.unit} menu ${menu.site}: fewer than two options`);
      for (const o of menu.options) if (o !== menu.options[0] && !menu.foils[o]) f.push(`${mod.unit} menu ${menu.site}: foil ${o} names no confusion`);
    }
  return ok("G8 wrong options", f, it.id);
}

/** G9: the log replays to the final state, and every entry has its fields. */
export function g9Log<S>(cat: Catalog<S>, items: Item<S>[]): GateResult {
  const f: string[] = [];
  for (const it of items)
    for (let w = 0; w < 10; w++) {
      const [, test] = walk(cat, it, w + 500, 8, 2);
      const replay = new Session(cat, it, "test", () => 0, (w + 500) % 5);
      for (const e of test.log) {
        if (e.release < e.onset || !e.unit || !e.step || e.offered < 0) f.push(`${it.id}: log entry ${e.seq} incomplete`);
        if (e.accepted && e.unit !== "glue") replay.commit(e.move);
      }
      if (JSON.stringify(replay.state) !== JSON.stringify(test.state)) f.push(`${it.id}: log replay differs from the final state (walk ${w})`);
    }
  return ok("G9 log complete", f);
}
