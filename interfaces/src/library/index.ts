// The component library: each skill's component, by subject and skill id (interfaces/README.md, "The library
// is kept apart from the skill graph"; note 169). A maker adds its component's module here; the orchestrator
// keeps the library in order. A subject is finished when every skill of its graph has an entry.
import type { AnyDef } from "./framework";
import { estimateProductVs } from "./grade4/estimate_product_vs-a-b-m";
import { productAB1 } from "./grade4/product-a-b-m1";

export const LIBRARY: Record<string, Record<string, AnyDef>> = {
  grade4: {
    "estimate_product_vs(a, b, m)": estimateProductVs,
    "product(a, b)#1": productAB1,
  },
};
