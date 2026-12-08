// What a puzzle pays (note 76 Prop. 8; note 82 Rule R3; note 85 §1 rule B; design.md A9 "How puzzles pay"). One function per rule, nothing typed.
//
// - The player's solutions to a puzzle are points in its metric space, each metric scaled so its worst value
//   counted is 0 and its ideal 1. The puzzle's chart has one spoke per metric, in the order the puzzle lists
//   them, and each solution covers the polygon through its scaled scores on the spokes. The rate grows with
//   the area A all the solutions' polygons cover together (design.md A9 "How a puzzle is scored"), as a share
//   of the whole chart, so the gap is g = 1 − A: g = 1 before any solution counts, 0 at the ideal point.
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

/** The share of a radial chart that the polygons of `points` cover together (design.md A9 "How a puzzle is
 *  scored"). Spoke i is at angle 2πi/n; a point covers the polygon through its coordinates on the spokes. Exact:
 *  between spokes i and i + 1, the ray through the chord point (1 − s)·u_i + s·u_{i+1} meets a point's edge at
 *  distance 1/f(s), f(s) = (1 − s)/p_i + s/p_{i+1}, linear in s, so the union's edge is the least of these
 *  lines, and the part of it over [s₁, s₂] covers (s₂ − s₁)/(f(s₁) f(s₂)) of the sector. A point with a zero
 *  on either spoke covers nothing there. Needs three spokes or more: with fewer, a chart has no area. */
export function chartArea(points: number[][]): number {
  if (!points.length) return 0;
  const n = points[0].length;
  if (points.some((p) => p.length !== n)) throw new Error("every point needs the same number of metrics");
  if (n < 3) throw new Error(`a radial chart needs three spokes or more to have an area; this one has ${n}`);
  let total = 0;
  for (let i = 0; i < n; i++) {
    const j = (i + 1) % n;
    const lines = points.filter((p) => p[i] > 0 && p[j] > 0).map((p) => [1 / p[i], 1 / p[j]]);
    if (!lines.length) continue;
    const f = (l: number[], s: number) => (1 - s) * l[0] + s * l[1];
    const cuts = [0, 1];
    for (let a = 0; a < lines.length; a++) for (let b = a + 1; b < lines.length; b++) {
      const d0 = lines[a][0] - lines[b][0], d1 = lines[a][1] - lines[b][1];
      if (d0 * d1 < 0) cuts.push(d0 / (d0 - d1));
    }
    cuts.sort((x, y) => x - y);
    for (let k = 0; k + 1 < cuts.length; k++) {
      const s1 = cuts[k], s2 = cuts[k + 1];
      if (!(s2 > s1)) continue;
      const mid = (s1 + s2) / 2;
      const low = lines.reduce((m, l) => (f(l, mid) < f(m, mid) ? l : m));
      total += (s2 - s1) / (f(low, s1) * f(low, s2));
    }
  }
  return total / n;
}

export type MetricBounds = { worst: number; ideal: number }[];

/** The gap g = 1 − A of a set of solutions' scores: A the share of the puzzle's chart they cover together. */
export function gap(scores: number[][], bounds: MetricBounds): number {
  const pts = scores.map((s) => {
    if (s.length !== bounds.length) throw new Error(`a solution has ${s.length} scores; the puzzle has ${bounds.length} metrics`);
    return s.map((x, i) => scaled(x, bounds[i].worst, bounds[i].ideal));
  });
  return 1 - chartArea(pts);
}

/** Whether score a is at least as good as b on every metric (bounds give each metric's direction). */
const atLeast = (a: number[], b: number[], bounds: MetricBounds) => a.every((x, i) => (bounds[i].ideal > bounds[i].worst ? x >= b[i] : x <= b[i]));

/** The non-dominated solutions after adding one, kept so the save stays small. A solution no better anywhere
 *  than one already kept changes nothing: its polygon lies inside that one's. */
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
