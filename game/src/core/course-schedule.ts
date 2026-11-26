// Review baskets for a fixed course and daily budget (theory/49).
import { S_MAX } from "./memory";
import { ROTATE_CERTIFIED_PERIOD, ROTATE_INCIDENCE_SCALE } from "./constants.generated";
import type { Action, Model, SimState } from "./planner";

export type CourseSchedule =
  | { regime: "outside" }
  | { regime: "hold"; maxima: number[] }
  | { regime: "rotate"; baskets: number[][]; gainLossUpper: number };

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
        // With a rest day between baskets every unit has review intervals
        // of 2..2*baskets.length. The per-incidence bound is 1/ROTATE_INCIDENCE_SCALE
        // for intervals up to ROTATE_CERTIFIED_PERIOD (49-course-bounds.py).
        const period = 2 * baskets.length;
        const roots = m.K.filter(units => units.length === 1).length;
        const gainLossUpper = period <= ROTATE_CERTIFIED_PERIOD
          ? m.K.reduce((sum, units) => sum + Math.min(ROTATE_INCIDENCE_SCALE, units.length), 0) / ROTATE_INCIDENCE_SCALE
          : (100 * m.N - Math.floor(100 * roots / (1 + 3 * period))) / 100;
        schedule = { regime: "rotate", baskets, gainLossUpper };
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
  const lesson = m.own.findIndex((u, i) => !st.learned[u] && m.PRE[i].every(p => st.learned[m.own[p]]));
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
