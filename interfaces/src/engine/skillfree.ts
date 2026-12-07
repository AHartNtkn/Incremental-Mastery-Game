// What a player without the skill passes on a scored posing (theory/136). Note 42's verdict is certified for
// a vote an absent unit passes with probability g, on every history and whatever the player does; at the
// scored item the player has just met the worked example and practice in the same interface, so the bound is
// against the best strategy that does not use the skill: on each member of a group, recall that problem's
// answer (the game's memory model, note 129 §3), give an answer chosen without the skill (an answer sheet:
// copying the example, the commonest answer, any fixed answer), or play at random (G14), mixed per member.
//
// The game draws each member's answer class uniformly from the classes it can still pose, then the
// least-recalled problem of that class (game/src/core/problems.ts scoredSeeds). Class draws are independent
// and a player who does not recall a problem knows nothing of its class, so a sheet is right on member i
// with probability at most m_i (the most classes one answer is right on, over the classes posable, as a
// share), and the best mix passes a group with probability at most Π_i (r_i + (1 − r_i)·max(m_i, g1)), r_i the
// member's recall and g1 one problem's random-play rate. A member whose problem is already in the group, or
// that no class can supply, adds nothing (factor 1).
//
// A step with a declared finite domain is posed whole (theory/145 §3): one problem asks every input of the
// domain, each `repeat` times, in the stored order, and is answered right only when every answer is right.
// Holding the right answer for every input is holding the step (theory/135 §2), and any other rule a player
// follows is wrong on some input the problem asks, so it fails. What remains is guessing answer by answer:
// at worst a player who has every input but one guesses that input's `repeat` answers, g1^repeat.

/** The draw law of an item's stored problems: per seed its answer class (its first stored solution's
 *  results on steps that are not constant), per class the answers (any stored solution's) some problem of
 *  the class accepts, one problem's random-play rate, and whether an answer sheet is a skill-free strategy
 *  at all (not where every step is constant, theory/135, or a construction is copied, G4). */
export type Draw = { classes: number[]; accepts: number[][]; g1: number; sheet: boolean; whole?: boolean;
  /** For a whole posing: how many times each input is asked (theory/145 §3). */
  repeat?: number;
  /** Per seed whose problem has prerequisites of its own (P, locked, "Made for this skill"): the skills beyond
   *  the item's skill and its prerequisites that the problem needs (content/<subject>/procedure/solved,
   *  procedure/prereqs.py). It is posed only once the player has learned all of them; a seed not listed
   *  needs none. The worked example's group (Item.members) needs nothing beyond the worked example's own. */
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

/** The draw restricted to the seeds `open` accepts, for the counts over its problems (freshWorst, freshSize,
 *  wholeRate): its seeds are renumbered, so it never names a problem. */
export function within(d: Draw, open: (seed: number) => boolean): Draw {
  return { classes: d.classes.filter((_, s) => open(s)), accepts: d.accepts, g1: d.g1, sheet: d.sheet, ...(d.whole ? { whole: true, repeat: d.repeat } : {}) };
}

/** A whole posing's skill-free rate (theory/145 §3): guessing the answers to one input, asked `repeat` times. */
export function wholeRate(d: Draw): number {
  return Math.min(1, d.g1 ** (d.repeat ?? 1));
}

/** How many times a whole posing asks each input so that guessing one input's answers passes at most `bound`. */
export const wholeRepeat = (g1: number, bound: number): number => (g1 >= 1 ? Infinity : Math.max(1, Math.ceil(Math.log(bound) / Math.log(g1) - 1e-9)));

/** The most a skill-free answer on one member passes, the member's class drawn uniformly from `avail`. */
export function memberRate(d: Draw, avail: readonly number[]): number {
  if (!avail.length) return 1;
  if (!d.sheet) return Math.min(1, d.g1);
  const hits = new Map<number, number>();
  for (const c of avail) for (const a of d.accepts[c] ?? []) hits.set(a, (hits.get(a) ?? 0) + 1);
  return Math.min(1, Math.max(d.g1, Math.max(0, ...hits.values()) / avail.length));
}

/** The skill-free pass rate of a fresh group of n (no member recalled), at its worst over the classes drawn:
 *  a class whose problems are all in the group leaves the classes posable, so the members after it are
 *  drawn from fewer. Exact (the worst sequence of classes) where the sequences are few; otherwise the
 *  product over members j of the worst rate after any j problems are used, which is never below it. */
export function freshWorst(d: Draw, n: number): number {
  if (d.whole) return n >= d.classes.length * (d.repeat ?? 1) ? wholeRate(d) : 1;
  const count = new Map<number, number>();
  for (const c of d.classes) count.set(c, (count.get(c) ?? 0) + 1);
  const ids = [...count.keys()].sort((a, b) => a - b);
  const memo = new Map<string, number>();
  let budget = 200_000;
  const go = (left: number[], k: number): number | undefined => {
    if (k === 0) return 1;
    const key = `${k}:${left.join(",")}`;
    const hit = memo.get(key);
    if (hit !== undefined) return hit;
    if (--budget < 0) return undefined;
    const avail = ids.filter((_, i) => left[i] > 0);
    if (!avail.length) return 1;
    const f = memberRate(d, avail);
    let worst = 0;
    for (let i = 0; i < ids.length; i++) if (left[i] > 0) {
      const next = left.slice(); next[i]--;
      const w = go(next, k - 1);
      if (w === undefined) return undefined;
      worst = Math.max(worst, f * w);
    }
    memo.set(key, worst);
    return worst;
  };
  const exact = go(ids.map((c) => count.get(c)!), n);
  if (exact !== undefined) return exact;
  // after j problems are used, the classes exhausted hold at most j problems; for each answer the worst is
  // to exhaust the classes it is not right on, the smallest first (exhausting one it is right on lowers
  // hits and posable alike, which never raises their ratio)
  const worstAfter = (j: number): number => {
    if (!d.sheet) return Math.min(1, d.g1);
    if (d.classes.length <= j) return 1;
    const answers = new Set(d.accepts.flat());
    let w = 0;
    for (const a of answers) {
      const off = ids.filter((c) => !(d.accepts[c] ?? []).includes(a)).map((c) => count.get(c)!).sort((x, y) => x - y);
      let used = 0, gone = 0;
      for (const m of off) { if (used + m > j) break; used += m; gone++; }
      const on = ids.length - off.length;
      w = Math.max(w, on / (ids.length - gone));
    }
    return Math.min(1, Math.max(d.g1, w));
  };
  let p = 1;
  for (let j = 0; j < n; j++) p *= worstAfter(j);
  return p;
}

/** The fewest members whose fresh group meets `bound` at its worst, or undefined where no group of the
 *  stored problems does (every distinct problem in it still leaves the rate above the bound). */
export function freshSize(d: Draw, bound: number): number | undefined {
  for (let n = 1; n <= d.classes.length; n++) if (freshWorst(d, n) <= bound) return n;
  return undefined;
}
