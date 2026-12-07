import { describe, expect, it } from "vitest";
import { Model, SimState, frontier } from "./planner";
import { lowerValue, upperValue, restValue, lessonScores, offerLessons, discInt, DELTA } from "./value";
import { lessonVerdict, mergeOutcomes } from "./lesson";
import { S0 } from "./memory";
import { normalize } from "../content/schema";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB);
const model = new Model(nodes);

function someState(): SimState {
  const st = SimState.from(model, {}, 100);
  // learn and master the roots (each reviewed since its lesson), at different ages
  frontier(model, st).forEach((i, k) => {
    const u = model.own[i];
    st.learned[u] = 1;
    st.mastered[u] = 1;
    st.s[u] = S0 * (1 + k);
    st.last[u] = 100 - 2 * k;
  });
  return st;
}

describe("note 41 terminal values", () => {
  it("quadrature: ∫_0^∞ e^{-δt} dt = 1/δ", () => {
    expect(discInt(() => 1, 0, Infinity)).toBeCloseTo(1 / DELTA, 6);
  });
  it("rest ≤ L ≤ U", () => {
    const st = someState();
    const L = lowerValue(model, st, 15, []);
    expect(L).toBeGreaterThanOrEqual(restValue(model, st) - 1e-9);
    expect(L).toBeLessThanOrEqual(upperValue(model, st, 15));
  });
  it("every offered lesson has lo ≤ hi, and offers are the best midpoints", () => {
    const st = someState();
    const all = lessonScores(model, st, 15, []);
    expect(all.length).toBeGreaterThan(0);
    for (const x of all) expect(x.lo).toBeLessThanOrEqual(x.hi);
    const [best] = offerLessons(model, st, 15, [], 1);
    for (const x of all) expect(best.lo + best.hi).toBeGreaterThanOrEqual(x.lo + x.hi);
  });
});

describe("note 42 lesson rule", () => {
  it("two agreeing votes decide; a split takes a third; majority wins", () => {
    expect(lessonVerdict([true])).toBe("more");
    expect(lessonVerdict([true, true])).toBe("pass");
    expect(lessonVerdict([false, false])).toBe("fail");
    expect(lessonVerdict([true, false])).toBe("more");
    expect(lessonVerdict([true, false, true])).toBe("pass");
    expect(lessonVerdict([false, true, false])).toBe("fail");
  });
  it("one update per unit: a failure on any item is a failure", () => {
    const o = mergeOutcomes(true, [{ pass: true, units: { a: true, b: true } }, { pass: false, units: { a: false } }]);
    expect(o.units).toEqual({ a: false, b: true });
  });
  it("the rule's error is 3e^2 - 2e^3 (0.028 at e = 0.10) and takes at most 3 scored items", () => {
    const e = 0.1;
    let wrong = 0, maxLen = 0;
    const go = (votes: boolean[], p: number): void => {
      const v = lessonVerdict(votes);
      if (v === "more") { go([...votes, true], p * (1 - e)); go([...votes, false], p * e); return; }
      maxLen = Math.max(maxLen, votes.length);
      if (v === "fail") wrong += p; // truth: holds; a sound vote has probability 1 - e
    };
    go([], 1);
    expect(wrong).toBeCloseTo(3 * e * e - 2 * e ** 3, 12);
    expect(wrong).toBeLessThan(0.0281);
    expect(maxLen).toBe(3);
  });
});

import { chooseReviewTree, minutePrice, reviewContinues, policyUtilities } from "./review";

describe("note 42 Q3 review length", () => {
  it("stops at the cap, and on a miss for a stop-on-miss tree", () => {
    expect(reviewContinues({ kind: "fixed", cap: 3, rate: 0, meanItems: 3 }, [true, false])).toBe(true);
    expect(reviewContinues({ kind: "stopOnMiss", cap: 3, rate: 0, meanItems: 2 }, [true, false])).toBe(false);
    expect(reviewContinues({ kind: "fixed", cap: 1, rate: 0, meanItems: 1 }, [true])).toBe(false);
  });
  it("chooses a tree within the cap with nonnegative value per minute", () => {
    const st = someState();
    const lambda = minutePrice(model, st, 15);
    expect(lambda).toBeGreaterThanOrEqual(0);
    for (let i = 0; i < model.N; i++) {
      if (!st.learned[model.own[i]]) continue;
      st.t += 3; // let some forgetting happen
      const tree = chooseReviewTree(model, st, i, 4, lambda);
      expect(tree.cap).toBeGreaterThanOrEqual(1);
      expect(tree.cap).toBeLessThanOrEqual(4);
      expect(tree.rate).toBeGreaterThanOrEqual(0);
    }
  });
  it("with no information to buy, one item suffices", () => {
    // a unit at the stability cap and age zero: every record leaves the same decision
    const u = policyUtilities({ s: [3650], age: [0] }, 2, 0);
    expect(u.length).toBe(1 + 2 * 14);
  });
});
