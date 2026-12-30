// What a player without the skill passes on a scored posing (theory/136). A posing is one stored problem
// (game/src/core/problems.ts pickSeed: an unmet problem first, then the least recalled), scored as one result
// (P, "The problem writer is free"). The best strategy that does not use the skill, on one posing: play at
// random (G14), at worst the problem's own rate g (every act it asks guessed), or give an answer chosen
// without the skill (an answer sheet: copying the example, the commonest answer, any fixed answer), right on
// at most the share of the posable problems that one answer passes, the posed problem being any of them.
// Remembering a problem's answer is bounded by how many problems a skill has (POOL_PROBLEMS, note 129 §3),
// not here.

/** What a player without the skill can do with an item's stored problems: per seed its answer class (its
 *  first stored solution's results on steps that are not constant), per class the answers (any stored
 *  solution's) some problem of the class accepts, per seed the problem's random-play rate, and whether an
 *  answer sheet is a skill-free strategy at all (not where every step is constant, theory/135, or a
 *  construction is copied, G4). */
export type Draw = { classes: number[]; accepts: number[][]; g: number[]; sheet: boolean;
  /** Per seed whose problem has prerequisites of its own (P, locked, "Made for this skill"): the skills beyond
   *  the item's skill and its prerequisites that the problem needs (content/<subject>/procedure/solved,
   *  procedure/decompose.py). It is posed only once the player has learned all of them; a seed not listed
   *  needs none. */
  needs?: Record<number, string[]> };

/** Which seeds can be posed to a player who has learned exactly the skills `learned` accepts. */
export const posable = (d: Draw, learned: (skill: string) => boolean) => (seed: number): boolean => (d.needs?.[seed] ?? []).every(learned);

/** Which seeds can be posed at the skill's lesson to a player who can be posed the worked example (seed 0) and
 *  has learned nothing more: those whose prerequisites are among its. For most skills the worked example needs
 *  nothing beyond the skill's own prerequisites, and these are the problems that need nothing either. */
export const atLesson = (d: Draw) => {
  const own = new Set(d.needs?.[0] ?? []);
  return (seed: number): boolean => (d.needs?.[seed] ?? []).every((k) => own.has(k));
};

/** The sets of skills one of which a player must have learned before any of the item's problems can be posed
 *  (design.md A5: a lesson opens once one of its problems is posable): the least of its problems' prerequisite
 *  sets, none containing another. Undefined where some problem needs nothing beyond the skill's own
 *  prerequisites, so the item opens with them. */
export function opening(d: Draw | undefined): string[][] | undefined {
  if (!d) return undefined;
  const sets = d.classes.map((_, s) => [...new Set(d.needs?.[s] ?? [])].sort());
  return least(sets);
}

/** The sets none of which contains another, each once, from `sets`; undefined where one is empty. */
export function least(sets: string[][]): string[][] | undefined {
  if (sets.some((x) => !x.length)) return undefined;
  const within = (a: string[], b: string[]) => a.every((k) => b.includes(k));
  const out: string[][] = [];
  for (const x of [...sets].sort((a, b) => a.length - b.length || a.join().localeCompare(b.join()))) {
    if (!out.some((y) => within(y, x))) out.push(x);
  }
  return out;
}

/** The most a player without the skill passes one posing of the item, posed from the seeds `open` accepts:
 *  the worst of the posable problems' own random-play rates and, where an answer sheet is a strategy, the
 *  share of the posable problems the best single answer passes. 1 where nothing is posable. */
export function posingRate(d: Draw, open: (seed: number) => boolean): number {
  const seeds = d.classes.map((_, s) => s).filter(open);
  if (!seeds.length) return 1;
  const own = Math.max(...seeds.map((s) => d.g[s]));
  if (!d.sheet) return Math.min(1, own);
  const hits = new Map<number, number>();
  for (const s of seeds) for (const a of d.accepts[d.classes[s]] ?? []) hits.set(a, (hits.get(a) ?? 0) + 1);
  return Math.min(1, Math.max(own, Math.max(0, ...hits.values()) / seeds.length));
}
