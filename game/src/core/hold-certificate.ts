import { S_MAX } from "./memory";
import type { Model, SimState } from "./planner";
import { HOLD_BASE_FLOOR as BASE_FLOOR, HOLD_BASE_REVIEWS as BASE_REVIEWS,
  HOLD_BASE_SUCCESS_BITS as BASE_SUCCESS_BITS } from "./constants.generated";

// Note 49's synchronized age-one reviews, specialized to the game's fixed
// difficulty 5 and recall curve. From s = .001, double the floor up to C.
// For t = min(2s, C), each success below t multiplies S by at least
// 1 + 285/(4(81t + 19)). Thus j = ceil(4(81t + 19)/285) successes suffice.
// The stage lengths' sum (BASE_REVIEWS) and the success bits b with
// product((1 + 19/(81s))^j) < 2^(2b) are computed in exact rationals by the
// game-constants stage; 49-course-bounds.py's assertions are the oracle.

/** Smallest j with s >= threshold * 2^-j. Doubling also works on subnormals. */
function extraStages(s: number, threshold: number): number {
  let j = 0;
  while (s < threshold) {
    s *= 2;
    j++;
  }
  return j;
}

function ceilLog2Integer(n: number): number {
  let bits = 0;
  for (let power = 1; power < n; power *= 2) bits++;
  return bits;
}

/** Log2 upper bound on the bias loss of note 49's regime-H continuation.
 * The caller checks the regime. The zero-loss full fresh cap uses -Infinity.
 * The bound uses N >= sum(G_v) and J >= 0 throughout. */
export function holdContinuationLossLog2(model: Model, st: SimState): number {
  let unlearned = 0, largestClosure = 0, fullFreshCap = true;
  let minStability = BASE_FLOOR, minFractionalStability = 4 * BASE_FLOOR;
  for (let v = 0; v < model.N; v++) {
    const u = model.own[v];
    largestClosure = Math.max(largestClosure, model.K[v].length);
    if (!st.learned[u]) {
      unlearned++;
      fullFreshCap = false;
      continue;
    }
    const s = st.s[u], age = st.t - st.last[u];
    if (!(s > 0 && s <= S_MAX)) throw new RangeError("Learned stability must be positive and capped");
    if (s !== S_MAX || age !== 0) fullFreshCap = false;
    minStability = Math.min(minStability, s);
    // A first sub-day lapse is at least min(S, 1)/4. Work with S itself:
    // S/4 need not be representable even when S is positive.
    if (age > 0 && age < 1) minFractionalStability = Math.min(minFractionalStability, s);
  }
  if (fullFreshCap) return -Infinity;

  const j = Math.max(extraStages(minStability, BASE_FLOOR),
                     extraStages(minFractionalStability, 4 * BASE_FLOOR));
  // Below .001 one success doubles S. At floor .001 * 2^-i,
  // R(S,1) >= 2^(-4-i/2). Sum the extra stage costs for i = 1..j.
  const successBits = BASE_SUCCESS_BITS + 4 * j + j * (j + 1) / 4;
  const growthBits = 1 + ceilLog2Integer(BASE_REVIEWS + j) + model.N * successBits;
  let acquisitionBits = 0;
  if (unlearned > 0) {
    // RHO = .9 >= 1/2. Any N+1 single-lesson attempts repeat a pick.
    // Its gates have age at most N, and R(d,N) >= R(d,1)/sqrt(N).
    acquisitionBits = largestClosure === 1 ? 1 + ceilLog2Integer(unlearned)
      : 1 + ceilLog2Integer((model.N + 1) * unlearned)
        + (largestClosure - 1) * (4 + (j + ceilLog2Integer(model.N)) / 2);
  }
  // Bound the sum of acquisition, one synchronization day and growth, then
  // charge at most N node-days per day. All exponent arithmetic is dyadic.
  return ceilLog2Integer(model.N) + 2 + Math.ceil(Math.max(acquisitionBits, growthBits));
}
