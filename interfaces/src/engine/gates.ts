// The automated quality gates of brainstorm 08 §4, subject-free.
// Each gate returns pass/fail with findings; nothing here is waived silently.

import { annotated, scriptOf } from "./annotate";
import { enumerateRoutes, isDecisionEvent, type Enumeration } from "./enumerate";
import { sameMove } from "./guide";
import { MAX_GUESS } from "./presentation";
import { freshWorst } from "./skillfree";
import { Session, type Catalog } from "./session";
import type { Item, Move, Translation } from "./types";

export type GateResult = { gate: string; item?: string; pass: boolean; findings: string[]; data?: Record<string, unknown> };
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
  // Decision tokens of a registered production (the DAG build registers them from the traces).
  const event = (u: string) => /^(choose|judge-not)\[([^\]|]+)(\|[^\]]*)?\]$/.exec(u);
  for (const [unit, mod] of cat.modules) {
    const ev = event(unit);
    if (ev) {
      if (!reg.registry[ev[2]]) f.push(`${unit}: decision token of an unregistered production`);
      if (mod.role !== (ev[1] === "choose" ? "choose" : "recognize")) f.push(`${unit}: role ${mod.role}, a ${ev[1]} token is ${ev[1] === "choose" ? "choose" : "recognize"}`);
      for (const sp of mod.moves) if (!sp.step) f.push(`${sp.kind}: no step label`);
      continue;
    }
    if (!known.has(unit)) f.push(pendingBase.includes(unit) ? `${unit}: declared base here, not yet in the registry's BASE (pending DAG thread)` : `${unit}: not a registry production or base`);
    if (mod.role !== "base" && reg.registry[unit] && reg.registry[unit].role !== mod.role) f.push(`${unit}: role ${mod.role} but registry says ${reg.registry[unit].role}`);
    for (const sp of mod.moves) if (!sp.step) f.push(`${sp.kind}: no step label`);
  }
  for (const it of items) for (const x of it.palette.filter((x) => x.startsWith("-"))) {
    const u = x.slice(1);
    if (!cat.base.some((b) => b.unit === u)) f.push(`${it.id}: mask ${x} names a unit that is not base (only base moves are masked)`);
    if (it.palette.includes(u)) f.push(`${it.id}: ${u} is both listed and masked`);
  }
  for (const it of items) for (const u of it.palette.map((x) => x.replace(/^-/, ""))) if (!cat.modules.has(u)) f.push(`${it.id}: palette unit ${u} has no module`);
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
export function g2ModeBlind<S>(cat: Catalog<S>, items: Item<S>[], walks = 20, moduleSources: Record<string, string> = {}): GateResult {
  const f: string[] = [];
  // Modules must not be able to see the session mode at all: no reference to it anywhere in their source
  // (review P9). The one other thing named `mode` is a step type's gesture (drag or entry, §7.18 rule
  // 7d), fixed per step type by the translation record and the same in every session mode. Only its
  // whole forms are removed before the test: the field set from the record (`mode: tr.types[rule].mode`)
  // and the field set or typed as a gesture literal (`mode: "drag"`, `mode?: "drag" | "entry"`). A
  // `mode:` key with any other value, every other `mode`, the session's Mode type, a Session, and a
  // mode's name still fail (decisions "G2 looks for the session mode, not the gesture" and its review 3).
  const lit = `(?:"drag"|"entry"|'drag'|'entry')`;
  const gesture = (src: string) => src
    .replace(/\bmode\s*:\s*tr\.types\[\s*\w+\s*\]\.mode\b/g, "")
    .replace(new RegExp(`\\bmode\\??\\s*:\\s*${lit}(?:\\s*\\|\\s*${lit})*`, "g"), "");
  for (const [path, src] of Object.entries(moduleSources))
    if (/\bmode\b|\bMode\b|\bSession\b|["'](lesson|test|guide)["']/.test(gesture(src.replace(/\/\/.*$/gm, "").replace(/\/\*[\s\S]*?\*\//g, "")))) f.push(`${path}: refers to a mode`);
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

/** G3: every change a commit makes is read off the states (not the move's own report) and must be
 *  floor or base, or a step of the committing unit itself; statements only from statement moves. */
export function g3NoAutomation<S>(cat: Catalog<S>, items: Item<S>[], sources: Record<string, string>): GateResult {
  const f: string[] = [];
  const baseUnits = new Set(cat.base.map((b) => b.unit));
  if (!cat.audit) f.push("the catalog declares no state audit, so effects cannot be checked");
  const run = (it: Item<S>, pick: (s: Session<S>) => Move | undefined, label: string) => {
    const s = new Session(cat, it, "test", () => 0);
    for (let i = 0; i < 20; i++) {
      const m = pick(s);
      if (!m) break;
      const before = s.state;
      const r = s.commit(m);
      if (!r.accepted || !cat.audit) continue;
      const sp = cat.spec(m.kind);
      for (const x of cat.audit(before, s.state)) {
        if (x.unit && x.unit !== sp.unit) f.push(`${label}: ${sp.kind} (unit ${sp.unit}) made a change owned by ${x.unit}`);
        if (x.kind === "statement" && (baseUnits.has(sp.unit) || !sp.effects.includes("statement"))) f.push(`${label}: ${sp.kind} wrote a statement`);
      }
      for (const e of s.log[s.log.length - 1].effects) {
        if (!sp.effects.includes(e.kind)) f.push(`${label}: ${sp.kind} reported undeclared effect ${e.kind}`);
        if (e.unit && e.unit !== sp.unit) f.push(`${label}: ${sp.kind} reported a step of ${e.unit}`);
      }
    }
  };
  for (const it of items) {
    let k = 0;
    run(it, () => it.script[k++]?.move, `${it.id} script`);
    for (let w = 0; w < 10; w++) {
      const r = rand(w + 100);
      run(it, (s) => {
        const offers = s.offers();
        return offers.length ? offers[Math.floor(r() * offers.length)] : undefined;
      }, `${it.id} walk ${w}`);
    }
  }
  // Only search and the gates may call an oracle; everything else, kit and skills included, may not.
  // A module's oracle defined as forwarding to another oracle on the same state (a merged catalog's
  // dispatch to the item's own module) is that oracle, not a caller: it runs only when search or a
  // gate calls it (decision 2026-12-01 "G3: an oracle that forwards to another oracle is not a call").
  // The forward is matched by its whole form: nothing before it on the line may name an oracle (review 4, G3-1).
  const forward = /^\s*oracle\s*:\s*\(\s*(\w+)\s*\)\s*=>\s*(?:(?!oracle)[^\n])*\.oracle\??\.?\(\s*\1\s*\)\s*(\?\?\s*\[\])?\s*,?\s*$/gm;
  for (const [path, src] of Object.entries(sources))
    if (/\.oracle\s*\(|\.oracle\?\.\(|oracle\?\.\(|\boracle\(/.test(src.replace(forward, "")) && !/engine\/(enumerate|gates)\.ts$/.test(path)) f.push(`${path}: calls an oracle`);
  const guideSrc = Object.entries(sources).find(([p]) => p.endsWith("engine/guide.ts"))?.[1] ?? "";
  if (/\.apply\(|from "\.\/session"/.test(guideSrc)) f.push("engine/guide.ts can reach apply or the session");
  return ok("G3 no automation", f);
}

/** G4: the annotated script replays and passes, on the canonical givens and on fresh ones. */
/** `constant`: the subject's constant step types (theory/135 §3): every stored occurrence has one result, so
 *  the worked example's answer on such a step is the unit itself, not a copy of a problem (the project lead 12-02). */
export function g4Solvable<S>(cat: Catalog<S>, it: Item<S>, most = 90, constant: ReadonlySet<string> = new Set()): GateResult {
  // the fresh givens are the item's stored instances (a family stores about 10, P §7.3), not more: past
  // them `at` repeats, and a repeat proves nothing new
  const fresh = it.stored ? Math.min(most, it.stored) : most;
  const f: string[] = [];
  const steps = annotated(cat, it);
  steps.forEach((st, i) => { if (!st.goal || (st.instructional && !st.direction)) f.push(`step ${i}: missing goal or direction`); });
  for (let seed = 0; seed <= fresh; seed++) {
    const s = new Session(cat, it, "test", () => 0, seed);
    let broke = false;
    for (const [i, st] of scriptOf(it, seed).entries()) {
      try {
        const r = s.commit(st.move);
        if (!r.verdict.ok) { f.push(`seed ${seed}, step ${i}: ${r.verdict.error}`); broke = true; break; }
      } catch (e) { f.push(`seed ${seed}, step ${i}: ${(e as Error).message}`); broke = true; break; }
    }
    if (!broke) { const v = s.submit(); if (!v.ok) f.push(`seed ${seed}: ${v.error}`); }
    if (f.length > 5) break;
  }
  if (it.script.length > it.budget) f.push(`script has ${it.script.length} moves, over the cap ${it.budget}`);
  // A worked example copied into a test must not pass (review of batch 4). Copying is a guess, held to the
  // guess bound (theory/131). Construction scripts are exempt (copying the construction is doing it), and so is
  // a script whose every move is of a constant type (theory/135 §2: its answer is the same on every problem,
  // so carrying it from the example is holding the unit).
  // A player without the skill mixes these per member of a group, with recall of problems met before
  // (theory/136): on a fresh group as the game draws it (each member's answer class uniform over the classes
  // posable, game/src/core/problems.ts scoredSeeds), the best mix passes with at most freshWorst, held to
  // MAX_GUESS. The copy replay below is the same test on moves rather than answers: the worked example's
  // moves, replayed on each stored problem alone, pass a share of the classes, and a fresh group of n is
  // copied with that share to the n.
  const n = it.members?.length ?? 1;
  let unitCopy = false;
  const ex = it.one?.(0) ?? it;
  if (!ex.script.some((st) => cat.base.some((b) => b.unit === cat.spec(st.move.kind).unit)) && !ex.script.every((st) => constant.has(cat.spec(st.move.kind).unit))) {
    // The copy is the example's gesture, not its step (theory/139): its response dropped on the carriers it
    // picked. A copier sees carriers, not the steps they serve: a given carrier by its id (a point by its
    // letter, a fact card by its place), a product by the move that made it. A stored step's move hands its
    // inputs over with it, so on another problem the copy commits that move only where its inputs are the
    // carriers copied, and otherwise the act on those carriers.
    type Ref = { given: string } | { made: number; part: string };
    const refsOf = (s: Session<S>, made: Map<string, number>, m: Move): Ref[] | undefined =>
      cat.spec(m.kind).operands?.(s.state, m)?.map((id) => {
        if (!id.startsWith("product:")) return { given: id };
        const base = id.slice(8).replace(/#.*$/, "");
        return made.has(base) ? { made: made.get(base)!, part: id.slice(8 + base.length) } : { given: id };
      });
    const gestures: { move: Move; refs?: Ref[] }[] = [];
    {
      const s = new Session(cat, ex, "test", () => 0, 0), made = new Map<string, number>();
      for (const [i, st] of ex.script.entries()) {
        const before = s.state;
        gestures.push({ move: st.move, refs: refsOf(s, made, st.move) });
        s.commit(st.move);
        for (const p of cat.spec(st.move.kind).products(before, s.state, st.move)) made.set(p, i);
      }
    }
    const copiedAt = (seed: number) => {
      const s = new Session(cat, it.one?.(seed) ?? it, "test", () => 0, it.one ? 0 : seed);
      const made = new Map<number, string>();
      try {
        for (const [i, g] of gestures.entries()) {
          const spec = cat.spec(g.move.kind), before = s.state;
          let m = g.move;
          if (g.refs) {
            const ids = g.refs.map((r) => ("given" in r ? r.given : made.has(r.made) ? `product:${made.get(r.made)}${r.part}` : undefined));
            if (ids.some((x) => x === undefined)) return false;
            const own = spec.operands?.(before, m);
            if (!own || JSON.stringify(own) !== JSON.stringify(ids)) {
              m = { kind: m.kind, args: [`@${JSON.stringify(ids)}`, ...m.args.slice(1)] };
              if (!spec.accepts(before, m)) return false;
            }
          }
          s.commit(m);
          for (const p of spec.products(before, s.state, m)) made.set(i, p);
        }
        return s.submit().ok;
      } catch { return false; /* not committable on this seed */ }
    };
    // A step posed alone whose piece is its own step type (a card naming the step), copied onto every stored
    // problem: what the player commits, the card on the carriers shown, is the same wherever the step is posed
    // alone, so carrying it from the example is holding the unit (theory/139 §3, theory/135 §2)
    const scored = ex.script.filter((st) => !cat.base.some((b) => b.unit === cat.spec(st.move.kind).unit));
    const ownPiece = scored.length === 1 && String(scored[0].move.args[1]) === scored[0].move.kind;
    const copiedAll = () => { for (let seed = 1; seed <= fresh; seed++) if (!copiedAt(seed)) return false; return true; };
    if (ownPiece && copiedAll()) unitCopy = true;
    else if (it.draw) {
      const classes = new Set(it.draw.classes), copied = new Set<number>();
      for (let seed = 1; seed <= fresh; seed++) if (copiedAt(seed)) copied.add(it.draw.classes[seed]);
      // a whole posing holds every class, so copying passes it only where it passes every class (theory/137)
      const rate = it.draw.whole ? (copied.size === classes.size ? 1 : 0) : (copied.size / classes.size) ** n;
      if (rate > MAX_GUESS) f.push(`the worked example's moves pass ${copied.size} of ${classes.size} answer classes, so a fresh group of ${n} with probability ${rate.toFixed(3)}`);
    } else {
      let copied = 0;
      for (let seed = 1; seed <= fresh; seed++) if (copiedAt(seed)) copied++;
      if (copied > fresh * MAX_GUESS) f.push(`the worked example's moves pass ${copied} of ${fresh} other seeds`);
    }
  }
  // an answer sheet is not a skill-free strategy where the commit it carries is the unit (theory/135 §2)
  if (it.draw && !unitCopy) {
    const w = freshWorst(it.draw, n);
    if (w > MAX_GUESS) f.push(`a player without the skill passes a fresh group of ${n} with probability ${w.toFixed(3)} (theory/136)`);
  }
  // A recognition item must not have one answer pattern on every seed (review of batch 1): a pattern
  // learned from one worked example would pass every test.
  // Only recognitions of a type that is not constant are a pattern apart from the unit (theory/135 §3).
  if (it.palette.some((u) => cat.modules.get(u)?.role === "recognize" && !constant.has(u))) {
    if (!it.answersOf) f.push("a recognition item declares no answersOf (its right decisions per seed)");
    else if (new Set(Array.from({ length: fresh + 1 }, (_, seed) => it.answersOf!(seed))).size < 2 && !unitCopy) f.push("a recognition item has the same answers on every seed");
  }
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
  const steps = annotated(cat, it);
  for (const [i, st] of steps.entries()) {
    const early = g.view(t + 10), late = g.view(t + 2000);
    if (!early.goal) f.push(`step ${i}: no goal at onset`);
    if (early.direction) f.push(`step ${i}: direction shown before the delay`);
    if (st.instructional && !late.direction) f.push(`step ${i}: no direction after the delay`);
    const wrong = s.offers().find((m) => !sameMove(m, st.move) && cat.spec(m.kind).key(s.state, m) !== cat.spec(st.move.kind).key(s.state, st.move));
    if (wrong) {
      const r = s.commit(wrong);
      if (r.accepted) f.push(`step ${i}: guide accepted a move it did not direct`);
      const dir = annotated(cat, it)[i].direction;
      if (dir && r.explanation?.includes(dir)) f.push(`step ${i}: a refusal before the reveal showed the direction`);
    }
    t += i % 2 ? 300 : 2500; // alternate unaided and directed commits
    const r = s.commit(st.move);
    if (!r.accepted) f.push(`step ${i}: directed move refused`);
    const rec = s.log[s.log.length - 1].guide!;
    if (rec.directed !== (i % 2 === 0 && st.instructional)) f.push(`step ${i}: directed flag wrong`);
  }
  if (!g.done) f.push("guide did not finish");
  // A done walk offers no commit (theory/110 rule 5). Undo is free in a walk (decision 2026-12-01 "No limits
  // on tries or undo inside a lesson or walkthrough").
  if (s.offers().length) f.push("a done walk offers a commit");
  if (!s.submit().ok) f.push("guided run does not pass");
  return ok("G5 guide never plays", f, it.id);
}

/** G7: on the routes found, no tie, and every other unit has a gate somewhere. */
export function g7Routes<S>(cat: Catalog<S>, it: Item<S>, e: Enumeration, realizedUnits: Set<string>, preds?: Set<string>, predsOf?: (node: string) => Set<string>): GateResult {
  const f: string[] = [];
  // Palette rule (note 15 §7.15 item 10): base + strict predecessors + own unit.
  if (preds) for (const u of it.palette.filter((x) => !x.startsWith("-"))) {
    const n = cat.modules.get(u)?.node;
    // a unit called on every admitted route is a call of the item (its edge comes from these routes)
    // A unit called on every admitted route is a call of the item, so its edge comes from these routes.
    // Otherwise it must precede the item without this item's routes: in the committed DAG, or below
    // the node of a unit the item calls (an edge another item's routes make).
    const viaCall = e.exhausted && (e.forced.includes(u) || e.forced.some((c) => { const nc = cat.modules.get(c)?.node; return !!nc && nc !== it.node && (predsOf?.(nc).has(n!) ?? false); }));
    // A choice gate's claim names its menu: the options are the claim, not prior help.
    // Only options present purely as foils: not the picked one and on no admitted route (note 15
    // §7.15 item 10); the forcing test already shows no foil can be used to succeed.
    const cm = /^choose\[([^|\]]+)\|([^\]]*)\]$/.exec(it.claim);
    const menuOfClaim = cm && e.exhausted ? cm[2].split(",").filter((o) => o !== cm[1] && !e.possible.includes(o)) : [];
    // The same holds for the menu of a choice the item makes on every route: its foils are that choice
    // gate's distraction, not prior help (a problem that poses a realized pick, as sas-in-clutter).
    // The menu counted is the one the realized choice gate certified, which may be larger than the menu
    // at the commit (cards without a binding there); a card on no such menu needs its own edge (review of batch C).
    const menusCalled = e.exhausted ? e.forced.flatMap((c) => {
      const m = /^choose\[([^|\]]+)\|([^\]]*)\]$/.exec(c);
      if (!m) return [];
      const certified = certifyingMenus(m[1], m[2].split(","), realizedUnits);
      return certified.filter((o) => o !== m[1] && !e.possible.includes(o));
    }) : [];
    if (u !== it.claim && n && !preds.has(n) && !viaCall && !menuOfClaim.includes(u) && !menusCalled.includes(u)) f.push(`palette unit ${u} (node ${n}) is not a strict predecessor of ${it.node}`);
  }
  const baseUnits = new Set(cat.base.map((b) => b.unit));
  // The route search is bounded (§7.15 item 12 as amended 2026-12-01): a search that stopped early is
  // not a failure, and ties are judged on the routes it found.
  if (!e.routes.length && e.exhausted) f.push("no successful route within the cap");
  // order-dependent decision events are not units of the gate unless the claim is one (note 15 §7.15 item 11)
  const tied = e.possible.filter((u) => !e.forced.includes(u) && (!isDecisionEvent(u) || u === it.claim));
  if (tied.length) f.push(`tie: units on some routes but not all: ${tied.join(", ")}`);
  for (const u of e.forced) if (!baseUnits.has(u) && u !== it.claim && !isRealized(u, realizedUnits)) f.push(`calls ${u}, whose gate is not realized`);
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
    // at a choice gate every card on the shelf must have a committable binding, or the pick is posed on a smaller menu
    if (i === 0 && /^choose\[/.test(it.claim)) {
      for (const c of cat.visible(it.palette)) if (c.menu && !c.offers(s.state).length) f.push(`choice gate: the card ${c.unit} has no binding`);
      // a foil that concludes the same kind of statement and has a sound use, or the caption alone picks the card (review of authored batch B)
      const sound = (k: string) => (cat.modules.get(cat.spec(k).unit)?.oracle?.(s.state) ?? []).length > 0;
      // compare the kind of statement each card concludes (review of authored batch C), not its wording
      const pick = sp.concludes;
      if (!cat.visible(it.palette).some((c) => c.menu && c.unit !== sp.unit && c.concludes === pick && c.offers(s.state).length > 0 && sound(c.kind)))
        f.push("choice gate: no foil card concludes the same kind of statement with a sound use");
    }
    s.commit(st.move);
  }
  // The prompt must not name a statement the item asks the player to make (review P2).
  for (const st of it.script) {
    const a = st.move.args, n = a.length;
    if (cat.spec(st.move.kind).effects.includes("statement") && n >= 2) {
      const [x, y] = [String(a[n - 2]), String(a[n - 1])];
      if (it.kind === "gate" && !(it.goalNamed && /^choose\[/.test(it.claim)) && (it.prompt.includes(`${x} = ${y}`) || it.prompt.includes(`${y} = ${x}`))) f.push(`prompt names the statement ${x} = ${y}`);
    }
  }
  // Every menu the palette uses is declared, and every option names the confusion it detects.
  const decls = [...cat.modules.values()].flatMap((m) => m.menus ?? []);
  const groups = new Set(cat.visible(it.palette).map((x) => x.menu).filter((x): x is string => !!x));
  for (const gname of groups) {
    const d = decls.find((x) => x.site === gname);
    if (!d) { f.push(`menu ${gname} is not declared`); continue; }
    for (const u of cat.visible(it.palette).filter((x) => x.menu === gname).map((x) => x.unit))
      if (!d.options.includes(u)) f.push(`menu ${gname}: option ${u} not declared`);
    for (const o of d.options) if (!d.foils[o]) f.push(`menu ${gname}: option ${o} names no confusion it detects as a foil`);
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

/** A choice of X on menu M is realized by a realized pick of X on a menu containing M (note 15 §7.15 item 13). */
/** The menus of realized choice gates that certify the pick x on (a superset of) menu: their union. */
function certifyingMenus(x: string, menu: string[], realized: Set<string>): string[] {
  return [...new Set([...realized].flatMap((r) => {
    const n = /^choose\[([^\]|]+)\|([^\]]*)\]$/.exec(r);
    const opts = n ? n[2].split(",") : [];
    return n && n[1] === x && menu.every((o) => opts.includes(o)) ? opts : [];
  }))];
}

export function isRealized(u: string, realized: Set<string>): boolean {
  if (realized.has(u)) return true;
  const m = /^choose\[([^\]|]+)\|([^\]]*)\]$/.exec(u);
  if (!m) return false;
  const menu = m[2].split(",");
  return [...realized].some((r) => {
    const n = /^choose\[([^\]|]+)\|([^\]]*)\]$/.exec(r);
    return !!n && n[1] === m[1] && menu.every((x) => n[2].split(",").includes(x));
  });
}

/** Sentences in a player-facing string: runs ending in . ! or ? (or the end), ignoring empty runs. */
export function sentences(text: string): number {
  return text.split(/(?<=[.!?])\s+/).map((x) => x.trim()).filter((x) => /[\p{L}\p{N}]/u.test(x)).length;
}

/** G11: the parts of the presentation gate (note 15 §7.18 rule 13) the engine can observe.
 *  (a) every move spec of a step type the translation records declares that type's mode and template,
 *  and one template per type everywhere (rule 7d); (b) every commit on every admitted route is of a
 *  type the translation assigns a mode; (c) the prompt, for every checked seed, has at most two
 *  sentences. Carrier binding, display provenance and the rule 4 columns are not observed here. */
export function g11Presentation<S>(cat: Catalog<S>, item: Item<S>, e: Enumeration, tr: Translation | undefined, seeds = 5): GateResult {
  const f: string[] = [];
  if (!tr) return ok("G11 presentation", ["no translation record (content/<subject>/procedure/translation.json, note 15 §7.18 rule 14)"], item.id);
  const units = new Set<string>([...item.palette.map((x) => x.replace(/^-/, "")), ...cat.base.map((b) => b.unit)]);
  for (const sp of cat.visible(item.palette)) {
    if (!units.has(sp.unit)) continue;
    const want = tr.types[sp.unit];
    if (!want) { f.push(`${sp.kind}: step type ${sp.unit} has no mode in the translation record`); continue; }
    if (sp.mode !== want.mode) f.push(`${sp.kind}: commits by ${sp.mode ?? "an undeclared gesture"}, the translation assigns ${sp.unit} ${want.mode} (§7.18 rules 8, 13)`);
    if (sp.template !== want.template) f.push(`${sp.kind}: template ${sp.template ?? "none"}, the translation assigns ${want.template} (one template per type, §7.18 rule 7d)`);
  }
  for (const r of e.routes) for (const st of r.steps ?? []) if (!tr.types[st.rule]) f.push(`a commit of ${st.rule} on route (${r.moves.join("; ")}) has no assigned mode`);
  for (let k = 0; k < seeds; k++) {
    const p = item.promptFor ? item.promptFor(k) : item.prompt;
    if (sentences(p) > 2) f.push(`seed ${k}: the prompt has ${sentences(p)} sentences; at most two are visible at once (§7.18 rule 13)`);
  }
  return ok("G11 presentation", [...new Set(f)], item.id);
}
