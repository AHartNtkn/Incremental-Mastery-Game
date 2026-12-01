// Where a correction starts and which of its steps are explained (note 25 C5; decision 2026-11-24
// "Rules for composed skill tests (theory/25)": "Corrections resume from the maximal prefixes
// compatible with a valid method (up to reordering independent moves), choose the reference by
// repair cost, and explain every step whose scope contains the diagnosed unit").
//
// The valid methods are the item's posed script and its reorderings by independent moves: an item
// has one stored script per seed, so it is the only reference (C5b's choice among references is
// trivial). The attempt's kept commits are read off its log (undo withdraws the last kept commit).
// Each kept commit, in the attempt's order, joins the prefix when it is a sound move enabled on the
// state restored so far and has the key of a script step not yet matched; a commit that is unsound,
// or that consumes what an unsound commit made, is left out, and so is everything that depends on
// it. The result is an ideal of the attempt compatible with the script (C5a): the guide restores
// that state and directs the remaining script steps in the script's order. The restoration is
// checked by running the remaining steps from it: every one must be enabled and sound, and the
// item's grade must pass at the end. If not (a reordering the moves' labels do not survive), the
// prefix is shortened from its last commit until it does; the empty prefix is the whole script.
//
// Explanations (C5c): a step whose unit (or compact hole) the attempt's evidence diagnoses as
// wrong is a mandatory mark and is directed; every other step keeps the graph's default marking
// (annotate.ts, brainstorm 07 §8). The guide still never plays a step: restoring is not a step, it
// puts back the player's own sound commits, and the player makes every remaining move.

import type { Catalog } from "./session";
import type { Item, LogEntry, Move, ScriptStep, UnitId } from "./types";
import { annotated } from "./annotate";

export type Correction = {
  /** The player's own sound commits that are kept, in the attempt's order. */
  restore: Move[];
  /** The guide's script from the restored state: the unmatched script steps in script order. */
  script: ScriptStep[];
  /** Units whose wrong commits the attempt observed (the diagnosis the explanations cover). */
  diagnosed: UnitId[];
};

/** The commits standing at the end of an attempt, in order: accepted unit commits, less those undone. */
export function keptCommits(log: LogEntry[]): LogEntry[] {
  const kept: LogEntry[] = [];
  for (const e of log) {
    if (!e.accepted) continue;
    if (e.unit === "glue") {
      if (e.move.kind === "undo") kept.pop();
      continue;
    }
    kept.push(e);
  }
  return kept;
}

/** Units the attempt observed committing wrongly (their own commits and compact holes; note 79 §2.2's
 *  `right` where the session graded an act on its actual inputs). */
export function diagnosedUnits(log: LogEntry[]): UnitId[] {
  const out = new Set<UnitId>();
  for (const e of log) {
    if (!e.accepted || e.unit === "glue" || e.unscored) continue;
    if (!(e.right ?? e.verdict.ok)) for (const u of [e.unit, ...(e.holes ?? [])]) out.add(u);
  }
  return [...out];
}

export function correction<S>(catalog: Catalog<S>, item: Item<S>, seed: number, log: LogEntry[]): Correction {
  const posed = seed && item.at ? item.at(seed) : item;
  const full = annotated(catalog, item, seed);
  const diagnosed = diagnosedUnits(log);
  const key = (s: S, m: Move): string | undefined => {
    try {
      const spec = catalog.spec(m.kind);
      return spec.accepts(s, m) ? spec.key(s, m) : undefined;
    } catch {
      return undefined;
    }
  };
  // the greedy match of the attempt's kept commits against the script
  const match = (limit: number): { restore: Move[]; used: Set<number> } => {
    let s = posed.givens(seed);
    const restore: Move[] = [], used = new Set<number>();
    for (const e of keptCommits(log)) {
      if (restore.length >= limit) break;
      const k = key(s, e.move);
      if (k === undefined) continue;
      const spec = catalog.spec(e.move.kind);
      if (!spec.verdict(s, e.move).ok) continue;
      const j = full.findIndex((st, i) => !used.has(i) && st.move.kind === e.move.kind && key(s, st.move) === k);
      if (j < 0) continue;
      used.add(j);
      restore.push(e.move);
      s = spec.apply(s, e.move).state;
    }
    return { restore, used };
  };
  // the remaining script runs from the restored state to a passing end; on the way each step is marked:
  // a step whose unit or compact hole is diagnosed is directed (C5c)
  const runs = (restore: Move[], rest: ScriptStep[]): ScriptStep[] | undefined => {
    try {
      let s = posed.givens(seed);
      for (const m of restore) s = catalog.spec(m.kind).apply(s, m).state;
      const marked: ScriptStep[] = [];
      for (const st of rest) {
        const spec = catalog.spec(st.move.kind);
        if (!spec.accepts(s, st.move) || !spec.verdict(s, st.move).ok) return undefined;
        const hit = [spec.unit, ...(spec.holes?.(s, st.move) ?? [])].some((u) => diagnosed.includes(u));
        marked.push(hit ? { ...st, instructional: true } : st);
        s = spec.apply(s, st.move).state;
      }
      return posed.grade(s).ok ? marked : undefined;
    } catch {
      return undefined;
    }
  };
  for (let limit = Infinity; ; ) {
    const { restore, used } = match(limit);
    const rest = full.filter((_, i) => !used.has(i));
    const marked = runs(restore, rest);
    if (marked) return { restore, script: marked, diagnosed };
    // the empty prefix is the whole script, which runs by the item's own gates (G5); marked all the same
    if (!restore.length) return { restore, script: rest.map((st) => (diagnosed.includes(catalog.spec(st.move.kind).unit) ? { ...st, instructional: true } : st)), diagnosed };
    limit = restore.length - 1;
  }
}

/**
 * The units an attempt left undone where it stopped with no wrong commit (note 25 C6a and C6c: the score is
 * fixed "including errors or failure to respond"; note 43 Q3: "Timeouts count as failures"). At the restored
 * state of the attempt's correction, each remaining script step that was open (enabled and sound) was an
 * opportunity the player did not take; a kept right commit that no script step uses was a wasted move. Their
 * units are the failures the attempt observed. Empty when the attempt completed the script with nothing extra.
 */
export function leftUndone<S>(catalog: Catalog<S>, item: Item<S>, seed: number, log: LogEntry[]): UnitId[] {
  const c = correction(catalog, item, seed, log);
  const posed = seed && item.at ? item.at(seed) : item;
  let s = posed.givens(seed);
  for (const m of c.restore) s = catalog.spec(m.kind).apply(s, m).state;
  const out = new Set<UnitId>();
  for (const st of c.script) {
    const spec = catalog.spec(st.move.kind);
    try {
      if (spec.accepts(s, st.move) && spec.verdict(s, st.move).ok) out.add(spec.unit);
    } catch {
      /* not open at the restored state */
    }
  }
  const kept = keptCommits(log).filter((e) => !e.unscored && (e.right ?? e.verdict.ok));
  const restored = [...c.restore];
  for (const e of kept) {
    const k = restored.findIndex((m) => m.kind === e.move.kind && m.args.length === e.move.args.length && m.args.every((x, i) => String(x) === String(e.move.args[i])));
    if (k >= 0) restored.splice(k, 1);
    else out.add(e.unit);
  }
  return [...out];
}

