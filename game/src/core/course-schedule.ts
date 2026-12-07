// Review baskets for a fixed course and daily budget (theory/49).
import { STABILITY_MIN, S_MAX, recall } from "./memory";
import { ROTATE_DEFICIT_TIGHT, ROTATE_DEFICIT_WIDE, ROTATE_GAP_TIGHT, ROTATE_GAP_WIDE } from "./constants.generated";
import type { Action, Model, SimState } from "./planner";

export type CourseSchedule =
  | { regime: "outside" }
  | { regime: "hold"; maxima: number[] }
  | { regime: "rotate"; baskets: number[][] };

const cache = new WeakMap<Model, { budget: number; schedule: CourseSchedule }>();

export function courseSchedule(m: Model, budget: number): CourseSchedule {
  const previous = cache.get(m);
  if (previous?.budget === budget) return previous.schedule;
  let schedule: CourseSchedule = { regime: "outside" };
  if (m.N && m.units.length === m.N && new Set(m.own).size === m.N
      && m.lessonMin.every(cost => cost <= budget) && m.reviewMin.every(cost => cost <= budget)) {
    const called = new Set(m.OLD.flat());
    const maxima = m.own.map((_, i) => i).filter(i => !called.has(m.own[i]));
    const covered = new Set(maxima.flatMap(i => m.K[i]));
    if (covered.size === m.N) {
      const baskets: number[][] = [];
      let used = 0;
      for (const i of maxima) {
        if (!baskets.length || used + m.reviewMin[i] > budget) {
          baskets.push([]);
          used = 0;
        }
        baskets[baskets.length - 1].push(i);
        used += m.reviewMin[i];
      }
      if (baskets.length === 1) schedule = { regime: "hold", maxima };
      else {
        schedule = { regime: "rotate", baskets };
      }
    }
  }
  cache.set(m, { budget, schedule });
  return schedule;
}

/** All offers use one affordable lesson until acquisition is complete.
 *  A hold course trains all units at age one, then covers them daily at cap.
 *  A rotating course gives every unit a positive-age review each cycle. */
export function courseActions(m: Model, st: SimState, schedule: Exclude<CourseSchedule, { regime: "outside" }>): Action[] {
  const lesson = m.own.findIndex((u, i) => !st.learned[u] && m.BELOW[i].every(v => st.mastered[v]));
  if (lesson >= 0) return [{ kind: "lesson", node: lesson }];
  if (schedule.regime === "hold") {
    const fresh = m.own.every(u => st.last[u] === st.t);
    if (fresh && m.own.some(u => st.s[u] < S_MAX)) return [];
    return schedule.maxima.map(node => ({ kind: "review", node }));
  }
  return basketAt(schedule, phaseOf(schedule, st.t)).map(node => ({ kind: "review", node }));
}

export type RotateSchedule = Extract<CourseSchedule, { regime: "rotate" }>;

/** The rotation's period P: a basket day and a rest day per basket. */
export const rotationPeriod = (schedule: RotateSchedule) => 2 * schedule.baskets.length;

/** The calendar phase of day t, in [0, P). */
export function phaseOf(schedule: RotateSchedule, t: number): number {
  const period = rotationPeriod(schedule);
  return ((Math.floor(t) % period) + period) % period;
}

/** The nodes reviewed on a day of the given phase: its basket on even phases, none on rest days. */
export const basketAt = (schedule: RotateSchedule, phase: number): number[] => (phase % 2 === 0 ? schedule.baskets[phase / 2] : []);

/** An upper bound on n - g, the long-run nodes per day lost against perfect recall when the planner repeats
 *  its day under this schedule (note 150's answer, archive/150-planner-certificates-on-fsrs6-revised-answer.md).
 *  Once acquired, every unit is retrieved at most `gap` days apart, so it keeps recall at least
 *  r = R(STABILITY_MIN, gap) and node v keeps at least r^k_v (equation (25)). A rotation's gaps are also at
 *  least two days, where the amortized certificates bound v's loss by alpha k_v (equations (22), (23)); each
 *  node takes the smaller loss (27). A hold day can follow a hold day, so only (25) applies there.
 *  No finite bound on the total deficit against the cap ceiling exists for any course (the answer's Q1). */
export function gainLossUpper(m: Model, schedule: CourseSchedule): number {
  if (schedule.regime === "outside") return m.N;
  const gap = schedule.regime === "hold" ? HOLD_GAP : rotationPeriod(schedule);
  const r = recall(STABILITY_MIN, gap);
  const alpha = schedule.regime === "hold" ? Infinity
    : gap <= ROTATE_GAP_TIGHT ? ROTATE_DEFICIT_TIGHT : gap <= ROTATE_GAP_WIDE ? ROTATE_DEFICIT_WIDE : Infinity;
  return m.K.reduce((loss, units) => loss + Math.min(1 - Math.pow(r, units.length), alpha * units.length), 0);
}

/** A hold course rests only on a day after every unit was reviewed, so its gaps are one or two days. */
const HOLD_GAP = rotationPeriod({ regime: "rotate", baskets: [[]] });
