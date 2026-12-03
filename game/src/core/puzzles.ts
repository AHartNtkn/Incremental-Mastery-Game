// What a puzzle pays (note 76 Prop. 8; note 82 Rule R3; note 85 §1 rule B; decision 2026-11-26 "Coin levels per
// building, priced on the reference path, and puzzle bonuses summed"). One function per rule, nothing typed.
//
// - The player's solutions to a puzzle are points in its metric space. The rate is a bounded increasing
//   function of the hypervolume H of the region they dominate, from the reference point (each metric's worst
//   value counted) to the ideal point (note 76 Prop. 8: the hypervolume, not the convex hull the project lead first
//   named, because a hull adds nothing for a non-dominated point inside it, so a real trade-off would pay
//   nothing; the hypervolume is strictly monotone under Pareto dominance).
// - Measured in the box between the two points scaled to the unit cube, H* = 1, so the gap is g = 1 − H
//   (note 82 R3): g = 1 before any solution counts, 0 at the ideal point.
// - The puzzle's bonus is B_p(g) = B̄_p · log((1 + ε)/(g + ε)) / log((1 + ε)/(g_best + ε)), 0 < ε ≤ g_best where
//   g_best > 0 (note 85 §1), with B̄_p the coin schedule's step for the puzzle and g_best the gap of the curated
//   solutions. So B_p(1) = 0 and B_p(g_best) = B̄_p, and beating the curation pays more, up to the ideal point.
// - Income is Y = X · F with F = 1 + Σ_p B_p over the puzzles the player has opened (coins.ts).

/** A score scaled into the unit interval of its metric: 0 at the worst value counted or beyond it, 1 at the ideal. */
export function scaled(x: number, worst: number, ideal: number): number {
  if (worst === ideal) throw new Error(`a metric's worst and ideal values must differ (both ${worst})`);
  const v = (x - worst) / (ideal - worst);
  return Math.min(1, Math.max(0, v));
}

/** The volume of the union of the boxes [0, p] in the unit cube, for points p of the same dimension (exact, by
 *  slicing along the last coordinate: Hypervolume by Slicing Objectives, While, Hingston, Barone and Huband,
 *  IEEE TEC 10(1), 2006). Fronts here are a player's few solutions, so its cost is no concern. */
export function unionVolume(points: number[][]): number {
  if (!points.length) return 0;
  const d = points[0].length;
  if (points.some((p) => p.length !== d)) throw new Error("every point needs the same number of metrics");
  if (d === 1) return Math.max(...points.map((p) => p[0]));
  const sorted = [...points].sort((a, b) => b[d - 1] - a[d - 1]);
  let v = 0;
  for (let i = 0; i < sorted.length; i++) {
    const below = i + 1 < sorted.length ? sorted[i + 1][d - 1] : 0;
    const height = sorted[i][d - 1] - below;
    if (height > 0) v += height * unionVolume(sorted.slice(0, i + 1).map((p) => p.slice(0, d - 1)));
  }
  return v;
}

export type MetricBounds = { worst: number; ideal: number }[];

/** The gap g = 1 − H/H* of a set of solutions' scores (note 82 R3), H measured in the scaled unit box, so H* = 1. */
export function gap(scores: number[][], bounds: MetricBounds): number {
  const pts = scores.map((s) => {
    if (s.length !== bounds.length) throw new Error(`a solution has ${s.length} scores; the puzzle has ${bounds.length} metrics`);
    return s.map((x, i) => scaled(x, bounds[i].worst, bounds[i].ideal));
  });
  return 1 - unionVolume(pts);
}

/** Whether score a is at least as good as b on every metric (bounds give each metric's direction). */
const atLeast = (a: number[], b: number[], bounds: MetricBounds) => a.every((x, i) => (bounds[i].ideal > bounds[i].worst ? x >= b[i] : x <= b[i]));

/** The non-dominated solutions after adding one: what the hypervolume reads, kept so the save stays small.
 *  A solution no better anywhere than one already kept changes nothing (H is the same with or without it). */
export function addSolution(front: number[][], s: number[], bounds: MetricBounds): number[][] {
  if (front.some((f) => atLeast(f, s, bounds))) return front;
  return [...front.filter((f) => !atLeast(s, f, bounds)), s];
}

/** B_p(g) (note 85 §1): B̄_p · log((1 + ε)/(g + ε)) / log((1 + ε)/(g_best + ε)). Refuses ε outside 0 < ε ≤ g_best
 *  (g_best > 0), and a curation that counts nothing (g_best = 1), where no full-score step can be placed. */
export function puzzleBonus(step: number, g: number, gBest: number, epsilon: number): number {
  if (!(epsilon > 0) || (gBest > 0 && epsilon > gBest)) throw new Error(`ε = ${epsilon} must satisfy 0 < ε ≤ g_best = ${gBest} (note 85 §1)`);
  if (!(gBest < 1)) throw new Error("the curated solutions count nothing (g_best = 1), so the full-score step has no score to sit at");
  return (step * Math.log((1 + epsilon) / (g + epsilon))) / Math.log((1 + epsilon) / (gBest + epsilon));
}
