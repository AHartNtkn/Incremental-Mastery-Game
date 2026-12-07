import { describe, expect, it } from "vitest";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";
import { courseSchedule } from "./course-schedule";
import { S_MAX } from "./memory";
import { Model, planDay, SimState } from "./planner";

const stub = normalize(STUB);
const roots = (count: number) => new Model(Array.from({ length: count }, (_, i) => ({
  ...stub[0], id: String(i), unit: String(i), components: [], prereqs: [], lessonMin: 8.5, reviewMin: 2,
})));

describe("course guarantees on the daily model", () => {
  for (const [name, model, budget] of [
    ["L1", roots(5), 8.5],
    ["L2", roots(20), 15],
    ["L3", new Model(stub), 10],
  ] as const) {
    it(`${name} acquires lessons and covers every unit at the rotation's intervals`, () => {
      const state = SimState.from(model, {}, 0);
      // Plan after each adversarial acquisition, even when the due roots
      // compete for minutes and some learned prerequisites have gone stale.
      while (!state.learned.every(Boolean)) {
        expect(planDay(model, state, budget, 1, 2, 1).actions.map(a => a.kind)).toEqual(["lesson"]);
        const eligible = model.own.map((u, i) => i).filter(i =>
          !state.learned[model.own[i]] && model.BELOW[i].every(u => state.mastered[u]));
        // acquired, and mastered by a review in the 100 days before the next plan
        state.learned[model.own[eligible[eligible.length - 1]]] = 1;
        state.mastered[model.own[eligible[eligible.length - 1]]] = 1;
        state.t += 100;
      }
      const last = new Map<number, number>();
      for (let day = 0; day < 18; day++, state.t++) {
        const plan = planDay(model, state, budget, day, 2, 1);
        expect(plan.gainLossUpper).toBe(model.N); // note 49's rotation bound was for FSRS-4.5; re-asked (note 150)
        const touched = new Set(plan.actions.flatMap(a => model.K[a.node]));
        expect(plan.actions.reduce((sum, a) => sum + model.reviewMin[a.node], 0)).toBeLessThanOrEqual(budget);
        for (const u of touched) {
          const previous = last.get(u);
          if (previous !== undefined) {
            expect(day - previous).toBeGreaterThanOrEqual(2);
            expect(day - previous).toBeLessThanOrEqual(6);
          } else expect(day).toBeLessThan(6);
          last.set(u, day);
          state.last[u] = state.t + 1;
        }
      }
      expect(last.size).toBe(model.N);
      for (const day of last.values()) expect(day).toBeGreaterThanOrEqual(12);
    });
  }

  const path = new Model(Array.from({ length: 20 }, (_, i) => ({
    ...stub[0], id: String(i), unit: String(i),
    components: Array.from({ length: i }, (_, j) => String(j)),
    prereqs: i ? [String(i - 1)] : [], reviewMin: 1.5 + (i + 1) / 2, lessonMin: 8 + (i + 1) / 2,
  })));
  for (const [name, model, budget] of [
    ["H1", new Model(stub), 15], ["H2", path, 18],
  ] as const) {
    it(`${name} trains at positive age, then holds every unit daily`, () => {
      const state = SimState.from(model, {}, 0);
      const initial = planDay(model, state, budget, 1);
      // note 49's hold certificates were for FSRS-4.5's curve; re-asked (note 150)
      expect(initial.gainLossUpper).toBe(model.N);
      expect(initial.biasLossLog2Upper).toBeUndefined();
      expect(initial.actions.map(a => a.kind)).toEqual(["lesson"]);
      state.learned.fill(1);
      state.s.fill(10);
      expect(planDay(model, state, budget, 1).actions).toEqual([]);
      state.t++;
      const covered = (actions: typeof initial.actions) => new Set(actions.flatMap(a => model.K[a.node]));
      expect(covered(planDay(model, state, budget, 1).actions).size).toBe(model.N);
      state.s.fill(S_MAX);
      state.last.fill(state.t);
      const held = planDay(model, state, budget, 1);
      expect(covered(held.actions).size).toBe(model.N);
    });
  }

  it("reclassifies the same course when the budget changes", () => {
    const model = new Model(stub);
    expect(courseSchedule(model, 15).regime).toBe("hold");
    expect(courseSchedule(model, 10).regime).toBe("rotate");
    expect(courseSchedule(model, 9).regime).toBe("outside");
  });
});
