// A problem's solution walked with the player's own hands (interfaces/README.md "The example uses the same tools",
// "After a failed problem"). A drop is spelled out when it has a line of its own, when it is a step of the problem's own
// skill, or when it is nobody's step. A step of another skill, which the player already has, is left to them without
// instructions: any drop is kept there, and the walk goes on once the table is as the solution leaves it. A player who
// can't get there may ask for those steps to be spelled out too.

import type { SolutionDrop } from "../../../interfaces/src/library/problems";
import type { Table } from "../../../interfaces/src/library/table";

/** Where a walk stands: the table, how many of the solution's drops are done, and up to which drop everything is
 *  spelled out because the player asked. */
export type Place = { t: Table; at: number; shown: number };

const canon = (v: unknown): unknown =>
  Array.isArray(v) ? v.map(canon)
    : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).filter(([, x]) => x !== undefined).sort(([a], [b]) => (a < b ? -1 : 1)).map(([k, x]) => [k, canon(x)]))
      : v;
/** Whether two tables hold the same things in the same places, however they came to. */
export const sameTable = (a: Table, b: Table) =>
  a === b || JSON.stringify(canon([a.parts, a.open, a.next])) === JSON.stringify(canon([b.parts, b.open, b.next]));

export const spelledOut = (steps: SolutionDrop[], skill: string, p: Place, i = p.at): boolean => {
  const s = steps[i];
  return !!s && (i < p.shown || !!s.move.say || s.skill === undefined || s.skill === skill);
};

/** Where the stretch of drops left to the player that begins at the walk's place ends. */
function stretchEnd(steps: SolutionDrop[], skill: string, p: Place): number {
  let j = p.at;
  while (j < steps.length && !spelledOut(steps, skill, p, j)) j++;
  return j;
}

/** The place after a drop that leaves `to`; undefined where the drop is spelled out and this is not it. */
export function stepTo(steps: SolutionDrop[], skill: string, p: Place, to: Table): Place | undefined {
  if (p.at >= steps.length) return undefined;
  if (spelledOut(steps, skill, p)) return sameTable(to, steps[p.at].drop.to) ? { ...p, t: to, at: p.at + 1 } : undefined;
  for (let j = stretchEnd(steps, skill, p); j > p.at; j--) if (sameTable(to, steps[j - 1].drop.to)) return { ...p, t: to, at: j };
  return { ...p, t: to };
}

/** The walk back where the solution last had it, with the steps left to the player spelled out. */
export const showStretch = (steps: SolutionDrop[], skill: string, p: Place): Place =>
  ({ t: steps[p.at].from, at: p.at, shown: stretchEnd(steps, skill, p) });
