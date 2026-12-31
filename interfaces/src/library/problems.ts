// A skill's problems, as its makers write them: content/<subject>/problems/<skill id>.json (procedure/
// content-creation.md, "A skill's problems"). Subject-free.
//
// A problem is a table (table.tsx) with a starting state, what the submitted state must read, and one right way there.
// The player may take any other way: only the end is judged.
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

export type ProblemSet = {
  skill: string;
  /** The worked example, walked with the player's own hands. */
  example: Problem;
  /** The lesson's fixed practice, easy to hard, in order. */
  practice: Problem[];
  /** The hard problems, for scored problems and reviews. Each exercises the whole skill. */
  pool: Problem[];
};

export const startOf = (kinds: Kinds, p: Problem): Table => table(kinds, p.parts, p.tools);

/** The drop a solution's move stands for in this state. */
export function dropOf(kinds: Kinds, t: Table, m: Move): TableDrop | undefined {
  const all = tableDrops(kinds, t).filter((d) => d.piece === m.piece);
  if (m.slide !== undefined) return all.filter((d) => !d.zone)[m.slide];
  const carried = all.filter((d) => d.zone);
  const i = m.at ? zoneAt(carried.map((d) => d.zone!), ...m.at) : -1;
  return carried[i];
}

/** The state the solution leaves. Throws where a move can't be made. */
export function replay(kinds: Kinds, p: Problem): Table {
  return p.solution.reduce((t, m, i) => {
    const d = dropOf(kinds, t, m);
    if (!d) throw new Error(`problem ${p.id}: move ${i} (${m.piece}) can't be made`);
    return d.to;
  }, startOf(kinds, p));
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
