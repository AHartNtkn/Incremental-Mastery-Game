import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";
import { Model, SimState, lpReviewRates, mulberry32, nodeLearned, planDay } from "./planner";
import { maximize } from "./lp";
import { recall } from "./memory";

// The simulator's LP as it states it: variables y (tasks) and z_{u,h}, rows z_{u,h} <= h Σ_{a∋u} y_a.
function direct(m: Model, st: SimState, budget: number): number {
  const G = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512];
  const tasks = [...Array(m.N).keys()].filter((i) => nodeLearned(m, st, i) && m.reviewMin[i] <= budget);
  const comps = [...st.learned.keys()].filter((u) => st.learned[u]);
  const nz = tasks.length + comps.length * G.length;
  const c = new Array(nz).fill(0), A: number[][] = [], b: number[] = [];
  A.push([...tasks.map((i) => m.reviewMin[i]), ...new Array(nz - tasks.length).fill(0)]); b.push(budget);
  comps.forEach((u, k) => {
    const v = [...Array(m.N).keys()].filter((i) => nodeLearned(m, st, i) && m.K[i].includes(u)).length;
    G.forEach((h, g) => {
      const j = tasks.length + k * G.length + g;
      c[j] = (recall(st.s[u], h - 1) - recall(st.s[u], 2 * h - 1)) * v;
      const row = new Array(nz).fill(0);
      row[j] = 1;
      tasks.forEach((i, a) => { if (m.K[i].includes(u)) row[a] = -h; });
      A.push(row); b.push(0);
    });
  });
  return maximize(c, A, b, new Array(nz).fill(1)).value;
}

const randomState = (m: Model, seed: number) => {
  const rng = mulberry32(seed);
  const st = SimState.from(m, {}, 100);
  for (let u = 0; u < st.learned.length; u++) if (rng() < 0.8) { st.learned[u] = 1; st.s[u] = 0.5 + 40 * rng(); st.last[u] = 100 - 30 * rng(); }
  return st;
};

describe("the LP candidate (theory/08)", () => {
  it("reaches the optimum of the simulator's LP with its cutting planes", () => {
    const m = new Model(normalize(STUB));
    for (let seed = 1; seed <= 12; seed++) {
      const st = randomState(m, seed);
      for (const budget of [3, 6, 12]) {
        const { tasks, y } = lpReviewRates(m, st, budget);
        const comps = [...st.learned.keys()].filter((u) => st.learned[u]);
        const G = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512];
        let v = 0;
        for (const u of comps) {
          let Y = 0;
          tasks.forEach((i, a) => { if (m.K[i].includes(u)) Y += y[a]; });
          const cnt = [...Array(m.N).keys()].filter((i) => nodeLearned(m, st, i) && m.K[i].includes(u)).length;
          for (const h of G) v += (recall(st.s[u], h - 1) - recall(st.s[u], 2 * h - 1)) * cnt * Math.min(1, h * Y);
        }
        expect(v).toBeCloseTo(direct(m, st, budget), 7);
      }
    }
  });

  it("plans a grade 4 day with every unit learned in reasonable time", () => {
    const dag = JSON.parse(readFileSync("../content/grade4/dag.json", "utf8"));
    const m = new Model(normalize({ dag, catalog: null as never, items: {}, label: "grade4" } as never));
    const st = randomState(m, 3);
    const t0 = performance.now();
    lpReviewRates(m, st, 15);
    const lp = performance.now() - t0;
    console.log(`grade 4 LP: ${lp.toFixed(0)} ms`);
    expect(lp).toBeLessThan(1000);
    expect(planDay(m, st, 15, 1).actions.length).toBeGreaterThan(0);
  }, 120000);
});
