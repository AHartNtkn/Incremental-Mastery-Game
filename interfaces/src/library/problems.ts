// A skill's problems, as its makers write them: content/<subject>/problems/<skill id>.json (procedure/
// content-creation.md, "A skill's problems"). Subject-free.
//
// A problem is a table (table.tsx) with a starting state, what the submitted state must read, and one right way there.
// The player may take any other way: only the end is judged.
import type { BoardProblem } from "../board/problem";
import { table, tableDrops, zoneAt, type Givens, type Kinds, type Table, type TableDrop } from "./table";

/** One drop of a solution. `piece` is the piece's full id on the table ("p0.num": part 0's piece "num"). A carried
 *  piece is let go at `at`, in canvas pixels; a piece that slides along a track instead takes the `slide`th of its
 *  places. `say` is shown with the step when a player walks the solution. */
export type Move = { piece: string; at?: [number, number]; slide?: number; say?: string };

export type Problem = {
  id: string;
  /** The line the player reads, where the table alone does not show what to make. */
  prompt?: string;
  /** What lies on the table at the start: part i is called "p<i>". */
  parts: { kind: string; givens?: Givens }[];
  /** The tool rail, where it is not the parts' own. */
  tools?: string[];
  /** The submitted state passes when every one of these reads so: the value on outlet `piece` of part `part`. */
  answer: { part: number; piece: string; value: string }[];
  /** Nothing but the answer may be there on the parts it names: for a problem that asks the player to find which
   *  thing to make, so that making them all does not pass. */
  only?: boolean;
  solution: Move[];
  /** The one thing about the skill that this problem is built around and the player notices by solving it, in one
   *  sentence ("Each problem has its own idea"). No two problems of a skill have the same. Never shown. */
  idea?: string;
  /** Why this problem is in the set: what it asks, and which wrong ways fail on it. Never shown. */
  why?: string;
};

export type SetOf<P> = {
  skill: string;
  /** Skills that must be learned too before this one is unlocked, because problems here need them
   *  (procedure/content-creation.md "Enough problems"). A skill that a solution's drops are recorded under is found
   *  without being named here; name one that no drop shows. */
  after?: string[];
  /** The worked example, walked with the player's own hands. */
  example: P;
  /** The lesson's easy problem and its medium one. */
  easy: P;
  medium: P;
  /** The hard problems, for the rest of the lesson and all reviews. Each exercises the whole skill. */
  pool: P[];
};
/** A skill's problems are done on a table, or on the board (../board/problem.ts). */
export type ProblemSet = SetOf<Problem>;
export type BoardSet = SetOf<BoardProblem>;
export const onBoard = (set: ProblemSet | BoardSet): set is BoardSet => "walk" in set.example;

export const startOf = (kinds: Kinds, p: Problem): Table => table(kinds, p.parts, p.tools);

/** The drop a solution's move stands for in this state. */
export function dropOf(kinds: Kinds, t: Table, m: Move): TableDrop | undefined {
  const all = tableDrops(kinds, t).filter((d) => d.piece === m.piece);
  if (m.slide !== undefined) return all.filter((d) => !d.zone)[m.slide];
  const carried = all.filter((d) => d.zone);
  const i = m.at ? zoneAt(carried.map((d) => d.zone!), ...m.at) : -1;
  return carried[i];
}

/** One drop of a problem's solution as it is made: the table before it, the drop, and the skill whose step it is
 *  (none for a drop that is nobody's). */
export type SolutionDrop = { move: Move; from: Table; drop: TableDrop; skill?: string };

/** The solution's drops, in order. Throws where a move can't be made. */
export function solutionDrops(kinds: Kinds, p: Problem): SolutionDrop[] {
  let from = startOf(kinds, p);
  return p.solution.map((move, i) => {
    const drop = dropOf(kinds, from, move);
    if (!drop) throw new Error(`problem ${p.id}: move ${i} (${move.piece}) can't be made`);
    const skill = skillOfLast(drop.to), made = { move, from, drop, ...(skill ? { skill } : {}) };
    from = drop.to;
    return made;
  });
}

/** The skill the last drop on a table was a step of, if any. */
export function skillOfLast(t: Table): string | undefined {
  const step = t.log[t.log.length - 1]?.step;
  return step && step !== "move" ? step.skill : undefined;
}

/** The state the solution leaves. Throws where a move can't be made. */
export const replay = (kinds: Kinds, p: Problem): Table => solutionDrops(kinds, p).at(-1)?.drop.to ?? startOf(kinds, p);

/** Every problem of a set. */
export const problemsOf = <P,>(set: SetOf<P>): P[] => [set.example, set.easy, set.medium, ...set.pool];

/** Every skill a set's problems need: those its solutions' drops are steps of, and those it names in `after`. */
export const skillsTaken = (kinds: Kinds, set: ProblemSet): string[] =>
  [...new Set([...(set.after ?? []), ...problemsOf(set).flatMap((p) => solutionDrops(kinds, p).flatMap((d) => d.skill ?? []))])];

/** The skills of a graph that can never be unlocked, because each waits, however indirectly, for itself. `waits`: per
 *  skill, the skills that must be learned before it. */
export function deadlocked(waits: Record<string, string[]>): string[] {
  const free = new Set<string>();
  for (let grew = true; grew; ) {
    grew = false;
    for (const [id, ws] of Object.entries(waits)) if (!free.has(id) && ws.every((w) => free.has(w))) { free.add(id); grew = true; }
  }
  return Object.keys(waits).filter((id) => !free.has(id));
}

/** What plays out on a table once it is submitted (table.tsx `Kind.submitted`), all its components together, one table
 *  after another; empty where none of them plays anything. */
export function playedOut(kinds: Kinds, t: Table): Table[] {
  const runs = t.parts.map((p) => (kinds[p.kind].submitted?.(p.s) ?? []) as object[]);
  return Array.from({ length: Math.max(0, ...runs.map((r) => r.length)) }, (_, k) =>
    ({ ...t, parts: t.parts.map((p, i) => (runs[i].length ? { ...p, s: runs[i][Math.min(k, runs[i].length - 1)] } : p)) }));
}

/** Whether a submitted state passes. */
export function passes(kinds: Kinds, p: Problem, t: Table): boolean {
  if (p.only && p.answer.some(({ part: i }) => {
    const part = t.parts[i];
    return !part || (kinds[part.kind].outlets?.(part.s) ?? []).some((o) => !p.answer.some((a) => a.part === i && a.piece === o.piece));
  })) return false;
  return p.answer.every((a) => {
    const part = t.parts[a.part];
    return !!part && !!kinds[part.kind].outlets?.(part.s).some((o) => o.piece === a.piece && String(o.value) === a.value);
  });
}
