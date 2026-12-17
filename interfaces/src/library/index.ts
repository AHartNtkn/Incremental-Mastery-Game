// The component library: each skill's component, by subject and skill id (interfaces/README.md, "The library
// is kept apart from the skill graph"; note 169). A maker adds its component's module here; the orchestrator
// keeps the library in order. A subject is finished when every skill of its graph has an entry.
import type { AnyDef } from "./framework";
import { factors } from "./grade4/factors";
import { primeTestByFactors } from "./grade4/prime_test_by_factors";
import { primeTestByFactorPairs } from "./grade4/prime_test_by_factor_pairs";
import { factorPairs } from "./grade4/factor_pairs";
import { primesAmong } from "./grade4/primes_among";
import { completeSymmetric } from "./grade4/complete_symmetric";
import { equivScale } from "./grade4/equiv_scale";
import { drawAngle } from "./grade4/draw_angle";
import { productAB1 } from "./grade4/multiply";
import { composeUnits } from "./grade4/compose_units";
import { timeBefore } from "./grade4/time_before";

export const LIBRARY: Record<string, Record<string, AnyDef>> = {
  grade4: {
    "multiply": productAB1,
    "compose_units": composeUnits,
    "draw_angle": drawAngle,
    "complete_symmetric": completeSymmetric,
    "factor_pairs": factorPairs,
    "factors": factors,
    "prime_test_by_factors": primeTestByFactors,
    "prime_test_by_factor_pairs": primeTestByFactorPairs,
    "primes_among": primesAmong,
    "equiv_scale": equivScale,
    "time_before": timeBefore,
  },
};
