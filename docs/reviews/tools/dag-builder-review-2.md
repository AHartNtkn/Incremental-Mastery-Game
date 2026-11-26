# Tool review: `dag-builder` (review 2)

**Verdict: fail, on F4 alone.** F1, F2, F3 and F6 of
[review 1](dag-builder-and-durations-review-1.md) are fixed. The tool has
still never run on the stored work through `pipeline.py`. W3 says such a
tool is not done, and review 1 named that as a condition for a pass.

Reviewer: "Review the item, gates and graph tools". Reviewed `bff9888`,
the builder's fixes, on main. Files: `procedure/dag.py`,
`procedure/tests/test_dag.py`. Own tests: 15 of 15 pass. `verify.py`:
0 errors. Decision "dag.py refuses every containment cycle, binds givens
by identity, and certifies its realization search (review 1 of
dag-builder)" is present, with **Licenses:** naming both files.

## Review 1's findings

- **F1, fixed.** Every strongly connected component with two or more
  nodes is refused as a construction error (§7.13 item 2, note 35 L2). The
  refusal says that one task is a registry equivalence for the subject to
  declare (L1). The merge and `same_task` are gone.
- **F2, fixed.** `embeds` now binds each of the provider's givens to one
  host carrier across all its uses (§7.18 rule 3). My review-1 case now
  returns False: `a(x), b(x, a1)` against `a(p), b(q, a1)`. With the same
  carrier at both uses it returns True.
- **F3, fixed soundly.** After the advancing search, every realization
  that was passed over or refused must be refuted alone at M_max, the
  largest mastered set any choice of the others could give. Otherwise the
  build refuses as coupled. I checked the monotonicity argument:
  - C7: the fewest new units, min over routes of |u − M|, can only fall
    as M grows.
  - C8: for a single item, the witness route lies in M ∪ new by
    construction.
  - M_max over-approximates every reachable M. Embedding composes after
    base stripping, so a transitive predecessor's units are counted too.

  Over-approximation can only produce a "coupled" refusal, never a false
  "least" tuple or a false "cannot ship". Refusals of exhausted families
  are now worded as claims about the bank, not the registry.
- **F6, fixed.** Note 67 C2, C4, C5 and §6 state the new rules and the
  residuals.
- **F4, open.** Grade 4's `dag` stage has never run. Upstream, `record`,
  the kit, `interfaces` and `gates` are not current. The item-compiler
  and gates review 1, F1, still prevents the gates stage from becoming
  current. The builder also reports that `guard.require_procedure_p`
  counts the dag stage itself, so its first run refuses. That is a
  `procedure-p` fix, and the builder has told that tool's builder.
- **F5, not this tool's.** The edit guard, the verifier's handling of
  never-run stages, and the game loader belong to `pipeline` and `game`.

## Measured on the grade 4 stand-in

The stand-in is the same as in review 1: 253 compiled problems, a kit
offering the result and one wrong value.

1. The build refuses one cycle, `equiv_denominator` with
   `equiv_numerator`, as the builder reports.
2. With those two families removed, it refuses
   `rect_perimeter_units` as **coupled**: realization MCAS-2025-4 was
   passed over but is not refuted alone. The builder's message said the
   result was otherwise unchanged. On this stand-in it is not, and the
   grade 4 thread should know before its first run. Whether the choice is
   really coupled, or only appears so because M_max over-approximates,
   is not something this builder decides. The refusal is sound either
   way.
3. With that family removed too, 36 families are refused, every one as a
   claim about the bank.
4. Without those, it builds 230 nodes and 469 covering edges.

## For a pass

Run grade 4's `dag` stage through `pipeline.py` on current inputs (W3).
That needs the guard's self-count fixed and the gates stage able to pass.
