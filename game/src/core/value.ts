// A learned node's node-days: the daily integral of its units' joint recall, which the town's coin side
// collects (coins.ts, note 76 §3).

import { recall } from "./memory";
import { CELLS } from "./constants.generated";

/** One node's node-days over one day: ∫_0^1 ∏_{u∈K} r_u(age_u + t) dt by the midpoint rule with CELLS cells,
 *  for its units' stabilities `s` and ages `age` at the day's start. */
export function nodeDayFlat(s: number[], age: number[], cells = CELLS): number {
  let v = 0;
  for (let c = 0; c < cells; c++) {
    let p = 1;
    for (let k = 0; k < s.length; k++) p *= recall(s[k], age[k] + (c + 0.5) / cells);
    v += p / cells;
  }
  return v;
}
